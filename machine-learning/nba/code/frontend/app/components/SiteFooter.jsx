export function SiteFooter({ trueShootingPreview = false }) {
  return (
    <footer>
      <strong>HOW IT WORKS</strong>
      <p>
        One record per player season, standardized within each season using six
        equally weighted statistics and Euclidean distance. Per-36 only. No playing-time cutoff.
      </p>
      <span>
        2026–27 players compared with historical seasons. {trueShootingPreview
          ? "True shooting is optional in this preview. Position and age are not included."
          : "No shooting efficiency, position or age features."} Distance is not a probability or prediction.
      </span>
      <p>Statistics source: <a href="https://www.nba.com/stats">NBA.com</a>. Independent research project.</p>
    </footer>
  );
}
