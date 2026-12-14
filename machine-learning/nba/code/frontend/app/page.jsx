"use client";
import { useEffect, useRef, useState } from "react";
import { SiteHeader } from "./components/SiteHeader";
import { Headline } from "./components/Headline";
import { SiteFooter } from "./components/SiteFooter";
import { PlayerSearch } from "./components/PlayerSearch";
import { ComparisonResults } from "./components/ComparisonResults";
import { searchPlayers, loadComparisons, loadTrueShooting } from "../lib/data";

export default function Home() {
  const [query, setQuery] = useState("");
  const [players, setPlayers] = useState([]);
  const [searchStatus, setSearchStatus] = useState("ready");
  const [searchError, setSearchError] = useState("");
  const [selected, setSelected] = useState(null);
  const mode = "per36";
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const previewEnabled = process.env.NEXT_PUBLIC_NBA_TS_PREVIEW === "1";
  const [usingTrueShooting, setUsingTrueShooting] = useState(false);
  const [shooting, setShooting] = useState(null);
  const [shootingNotice, setShootingNotice] = useState("");
  const [retry, setRetry] = useState(0);
  const resultHeadingRef = useRef(null);
  const focusOnResultRef = useRef(false);
  useEffect(() => {
    const controller = new AbortController();
    setSearchStatus("loading");
    setSearchError("");
    setPlayers([]);
    if (!query.trim()) {
      setSearchStatus("ready");
      return () => controller.abort();
    }
    searchPlayers(query, controller.signal)
      .then((data) => {
        if (!controller.signal.aborted) {
          setPlayers(data.players);
          setSearchStatus("ready");
        }
      })
      .catch((err) => {
        if (!controller.signal.aborted && err.name !== "AbortError") {
          setSearchError(err.message);
          setSearchStatus("error");
        }
      });
    return () => controller.abort();
  }, [query, retry]);
  useEffect(() => {
    if (!selected) return;
    const controller = new AbortController();
    setLoading(true);
    setError("");
    setResult(null);
    loadComparisons(selected.player_id, mode, controller.signal)
      .then(setResult)
      .catch((err) => {
        if (err.name !== "AbortError") setError(err.message);
      })
      .finally(() => {
        if (!controller.signal.aborted) setLoading(false);
      });
    return () => controller.abort();
  }, [selected, mode, retry]);
  useEffect(() => {
    if (!usingTrueShooting || !result) return;
    const controller = new AbortController();
    setShootingNotice("Loading true shooting…");
    loadTrueShooting(result.reference.PLAYER_ID, controller.signal)
      .then(data => {
        if (controller.signal.aborted) return;
        setShooting(data ? { playerId: result.reference.PLAYER_ID, data } : null);
        setShootingNotice(data ? "" : "True shooting is unavailable for this player. Showing the original matches.");
      })
      .catch(error => {
        if (error.name !== "AbortError" && !controller.signal.aborted) {
          setShootingNotice("Could not load true shooting. Showing the original matches.");
        }
      });
    return () => controller.abort();
  }, [result, usingTrueShooting]);
  const shootingResult = usingTrueShooting && shooting?.playerId === result?.reference.PLAYER_ID
    ? shooting?.data : null;
  const shownResult = shootingResult ? {
    ...result,
    comparisons: shootingResult.comparisons,
    candidate_count: shootingResult.candidateCount,
  } : result;
  useEffect(() => {
    const heading = resultHeadingRef.current;
    if (!result || !heading || !focusOnResultRef.current) return;
    focusOnResultRef.current = false;
    heading.focus({ preventScroll: true });
    if (window.matchMedia("(max-width: 650px)").matches) {
      const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      heading.scrollIntoView({ behavior: reducedMotion ? "instant" : "smooth", block: "start" });
    }
  }, [result]);
  return (
    <main>
      <SiteHeader />
      <Headline />
      <div className="workspace">
        <PlayerSearch
          query={query}
          onQueryChange={(value) => {
            focusOnResultRef.current = false;
            setQuery(value);
          }}
          players={players}
          searchStatus={searchStatus}
          searchError={searchError}
          selected={selected}
          onSelect={(player) => {
            focusOnResultRef.current = true;
            setSelected({ ...player });
          }}
          onRetry={() => setRetry((n) => n + 1)}
        />
        <ComparisonResults
          selected={selected}
          resultHeadingRef={resultHeadingRef}
          mode={mode}
          result={shownResult}
          previewEnabled={previewEnabled}
          usingTrueShooting={usingTrueShooting}
          onToggleTrueShooting={setUsingTrueShooting}
          shootingNotice={usingTrueShooting && !shootingResult ? shootingNotice : ""}
          loading={loading}
          error={error}
          onRetry={() => {
            focusOnResultRef.current = true;
            setRetry((n) => n + 1);
          }}
        />
      </div>
      <SiteFooter trueShootingPreview={previewEnabled} />
    </main>
  );
}
