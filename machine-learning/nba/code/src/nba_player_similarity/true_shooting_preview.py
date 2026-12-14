"""Create a local review artifact with three always-on advanced metrics."""
import argparse
import hashlib
import heapq
import json
import math
from collections import defaultdict
from pathlib import Path
from statistics import fmean, pstdev

from nba_player_similarity.preparation import number
from nba_player_similarity.seasonal import CURRENT, FEATURES, load

WEIGHT=0.25
BASE_KEYS=("PTS","FGA","FTA","AST","TOV","MIN")

def plays(values):
    return values["FGA"]+0.44*values["FTA"]+values["TOV"]

def estimates(rows, eligible):
    players=defaultdict(list)
    teams=defaultdict(list)
    for row in rows:
        values={k:number(row.get(k)) for k in BASE_KEYS+("REB",)}
        values={k:(v if v is not None and math.isfinite(v) and v>=0 else None) for k,v in values.items()}
        key=str(row.get("GAME_ID")),str(row.get("TEAM_ID"))
        player=str(row["PLAYER_ID"])
        values["pid"]=player
        players[player].append((key,values))
        teams[key].append(values)
    good={}
    games=defaultdict(list)
    for key, members in teams.items():
        games[key[0]].append(key)
        if key[1] in ("None","") or len({x["pid"] for x in members})!=len(members) or len(members)<5:
            continue
        if any(x[k] is None for x in members for k in ("MIN","FGA","FTA","TOV")):
            continue
        totals={k:sum(x[k] for x in members) for k in ("MIN","FGA","FTA","TOV")}
        overtime=max(0,round((totals["MIN"]-240)/25))
        if abs(totals["MIN"]-(240+25*overtime))>8 or totals["MIN"]<=0 or plays(totals)<=0:
            continue
        good[key]=(plays(totals),totals["MIN"]/5, sum(x["REB"] for x in members) if all(x["REB"] is not None for x in members) else None)
    result={}
    for p in eligible:
        pid=p["PLAYER_ID"]
        subset=players[pid]
        if not subset or any(row[k] is None for _,row in subset for k in BASE_KEYS):
            continue
        totals={k:sum(row[k] for _,row in subset) for k in BASE_KEYS}
        exposure=2*(totals["FGA"]+0.44*totals["FTA"])
        ts=100*totals["PTS"]/exposure if exposure>0 else None
        ast=totals["AST"]/totals["TOV"] if totals["TOV"]>0 else None
        covered=[(key,r) for key,r in subset if key in good and r["MIN"]>0]
        minutes=sum(r["MIN"] for _,r in covered)
        usage=reb=None
        if minutes>0 and minutes>=0.95*totals["MIN"]:
            team_share=sum(good[key][0]*r["MIN"]/good[key][1] for key,r in covered)
            usage=100*sum(plays(r) for _,r in covered)/team_share if team_share>0 else None
            # Require both teams' valid rebound totals for a rebound opportunity estimate.
            rb=[(k,r) for k,r in covered if r["REB"] is not None and len(games[k[0]])==2 and all(x in good and good[x][2] is not None for x in games[k[0]])]
            if sum(r["MIN"] for _,r in rb)>=0.95*totals["MIN"]:
                possible=sum(sum(good[x][2] for x in games[k[0]])*r["MIN"]/good[k][1] for k,r in rb)
                if possible>0:reb=100*sum(r["REB"] for _,r in rb)/possible
        result[pid]={"TS%":ts,"AST/TO":ast,"USG%":usage,"REB%":reb}
    return result

def prepare(data, snapshots):
    pointer=json.loads((snapshots/"current.json").read_bytes())
    snapshot=pointer["snapshot_id"]
    mb=(snapshots/"releases"/snapshot/"manifest.json").read_bytes()
    if hashlib.sha256(mb).hexdigest()!=pointer["manifest_sha256"]:
        raise ValueError("Snapshot manifest integrity check failed")
    model,hashes=load(data)
    if hashes!=json.loads(mb)["source_sha256"]:
        raise ValueError("Raw caches must match the reviewed baseline snapshot")
    by_year=defaultdict(list)
    for p in model.records:
        by_year[p["season"]].append(p)
    advanced={}
    coverage={}
    for season, players in by_year.items():
        values=estimates(json.loads((data/"raw"/f"{season}.json").read_bytes()),players)
        advanced[season]=values
        ratio=[v for v in values.values() if v["TS%"] is not None and v["AST/TO"] is not None]
        coverage[season]=dict(baseline=len(players),core=len(ratio),usage=sum(v["USG%"] is not None for v in ratio),rebound=sum(v["REB%"] is not None for v in ratio))
    return snapshot,model,advanced,coverage

METRICS=("TS%","AST/TO","USG%")

def scale_metrics(advanced):
    normalized={}
    for season, values in advanced.items():
        eligible={pid:v for pid,v in values.items() if all(v[k] is not None for k in METRICS)}
        if len(eligible)<2:
            continue
        mean={k:fmean(v[k] for v in eligible.values()) for k in METRICS}
        scale={k:pstdev(v[k] for v in eligible.values()) for k in METRICS}
        for pid, v in eligible.items():
            normalized[(season,pid)]=tuple((v[k],(v[k]-mean[k])/scale[k] if scale[k] else 0.0) for k in METRICS)
    return normalized

def compare(target,candidates,normalized):
    player=target["PLAYER_ID"]
    a=normalized[(target["season"],player)]
    def scored():
        for p in candidates:
            if p["PLAYER_ID"]==player:
                continue
            b=normalized[(p["season"],p["PLAYER_ID"])]
            advanced_parts=tuple(WEIGHT*(x[1]-y[1])**2 for x,y in zip(a,b))
            base=math.fsum((target["z"][k]-p["z"][k])**2 for k in FEATURES)
            yield (base+math.fsum(advanced_parts),p["season"],p["PLAYER_ID"],p,b,advanced_parts)
    nearest=heapq.nsmallest(5,scored(),key=lambda i:i[:3])
    return {
        "candidateCount":sum(p["PLAYER_ID"]!=player for p in candidates),
        "comparisons":[{
            "player_id":pid,"season":season,"name":p["name"],"distance":math.sqrt(total),
            "checkpoint":{k:p[k] for k in ("games","cumulative_minutes","GAME_DATE")},
            "advanced":[{"label":label,"reference":x[0],"comparison":y[0],"contribution":delta}
                        for label,x,y,delta in zip(METRICS,a,b,parts)],
            "features":{k:{
                "reference":target["per36"][k],"comparison":p["per36"][k],
                "difference":p["per36"][k]-target["per36"][k],
                "reference_z":target["z"][k],"comparison_z":p["z"][k],
                "squared_distance_contribution":(p["z"][k]-target["z"][k])**2,
            } for k in FEATURES},
        } for total,season,pid,p,b,parts in nearest],
    }

def generate(data,snapshots,sample=()):
    snapshot,model,advanced,coverage=prepare(data,snapshots)
    profiles=scale_metrics(advanced)
    candidates=[p for p in model.records if p["season"]<CURRENT and (p["season"],p["PLAYER_ID"]) in profiles]
    if len(candidates)<5:
        raise ValueError("Fewer than five eligible historical profiles")
    chosen=set(sample)
    return {"snapshotId":snapshot,"weight":WEIGHT,"metrics":METRICS,"coverage":coverage,"players":{
        pid:compare(target,candidates,profiles) for pid,target in model.latest.items()
        if (CURRENT,pid) in profiles and (not chosen or target["name"] in chosen)
    }}

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data",type=Path,default=Path("data"))
    parser.add_argument("--snapshots",type=Path,default=Path("artifacts/snapshots"))
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--sample",action="append",default=[])
    args=parser.parse_args()
    result=generate(args.data,args.snapshots,args.sample)
    args.output.write_text(json.dumps(result,ensure_ascii=False,separators=(",",":"),allow_nan=False),encoding="utf-8")
