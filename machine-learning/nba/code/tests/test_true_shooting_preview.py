import math
import unittest

from nba_player_similarity.preparation import FEATURES
from nba_player_similarity.true_shooting_preview import compare, estimates, scale_metrics


def player(pid, season, z=0):
    return dict(PLAYER_ID=str(pid), name=str(pid), season=season, games=1,
        cumulative_minutes=48, GAME_DATE="2026-11-01",
        z={k: z if k == "PTS" else 0 for k in FEATURES},
        per36={k: 1 for k in FEATURES})


class AdvancedPreview(unittest.TestCase):
    def test_three_metrics_and_complete_team_game(self):
        rows = [dict(PLAYER_ID=i, GAME_ID="1", TEAM_ID="T", MIN=48, PTS=20,
                     AST=6, TOV=2, FGA=12, FTA=4, REB=3) for i in range(1, 6)]
        row = estimates(rows, [player(1, "2026-27")])["1"]
        self.assertAlmostEqual(row["TS%"], 100*20/(2*(12+.44*4)))
        self.assertEqual(row["AST/TO"], 3)
        self.assertAlmostEqual(row["USG%"], 20)
        self.assertIsNone(estimates(rows[:-1], [player(1, "2026-27")])["1"]["USG%"])
        rows[0]["TOV"] = 0
        z = estimates(rows, [player(1, "2026-27")])["1"]
        self.assertIsNone(z["AST/TO"])
        self.assertGreater(z["USG%"], 0)

    def test_requires_all_three_and_changes_rank(self):
        raw = {"2026-27":{"1":{"TS%":55,"AST/TO":2,"USG%":20},
                          "4":{"TS%":60,"AST/TO":0,"USG%":25},
                          "5":{"TS%":50,"AST/TO":None,"USG%":26}}}
        self.assertNotIn(("2026-27","5"),scale_metrics(raw))
        p, old, new = player(1,"2026-27"),player(2,"2025-26"),player(3,"2024-25",.75)
        d = {("2026-27","1"):((55,0),(2,0),(20,0)),
             ("2025-26","2"):((65,2),(3,2),(30,2)),
             ("2024-25","3"):((55,0),(2,0),(20,0))}
        result = compare(p,[old,new],d)["comparisons"]
        self.assertEqual(result[0]["player_id"],"3")
        self.assertEqual([a["label"] for a in result[1]["advanced"]],["TS%","AST/TO","USG%"])
        self.assertTrue(math.isclose(result[1]["distance"]**2,sum(a["contribution"] for a in result[1]["advanced"])))
