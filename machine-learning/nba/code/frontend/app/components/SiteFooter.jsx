export function SiteFooter({ advancedPreview = false }) {
  return (
    <footer>
      <strong>HOW IT WORKS</strong>
      <p>
        {advancedPreview
          ? "Nine statistics standardized within each season. The six per-36 stats keep their original weight. True shooting, assist-to-turnover ratio, and estimated usage each have quarter weight."
          : "One record per player season, standardized within each season using six equally weighted statistics and Euclidean distance. Per-36 only. No playing-time cutoff."}
      </p>
      <span>
        2026–27 players compared with historical seasons. {advancedPreview
          ? "Players without all three advanced stats use the six per-36 stats. Position and age are not included."
          : "No shooting efficiency, position or age features."} Distance is not a probability or prediction.
      </span>
      <p>Statistics source: <a href="https://www.nba.com/stats">NBA.com</a>. Independent research project.</p>
    </footer>
  );
}
