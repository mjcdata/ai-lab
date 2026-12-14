# Advanced stats review
The real app keeps its existing player search and match cards. In the review,
true shooting, assist-to-turnover ratio, and estimated usage always affect the
rankings. They each get quarter weight and display inside “Why this comparison?”
The six per-36 features keep their existing weights. There is no toggle.

Usage is a box-score estimate, not exact on-court tracking. Team play totals
are reconstructed from complete-looking team-game lineups. Require usable
team totals for at least 95% of a player's minutes; do not use zero for a
missing metric or for a ratio with a zero denominator. On the December 13
snapshot, 462 of 490 current players and 18,337 of 19,134 historical profiles
can use all three advanced metrics. Older seasons have larger gaps.

From the NBA project directory, with existing raw caches and matching snapshot:

```sh
uv run --offline python -m nba_player_similarity.true_shooting_preview \
  --output code/frontend/public/true-shooting-preview.json
cd code/frontend
NEXT_PUBLIC_NBA_ADVANCED_PREVIEW=1 pnpm dev
```

Keep the complete snapshot player index. A player without all three advanced stats
gets the original six-stat matches with an explanation. Omit `--sample` for all
eligible players. The repeatable optional `--sample` is for local smoke checks only. Do not commit
that generated file or enable Git auto-deployment. When the review flag is
off, the deployed six-stat behavior does not change.
