# True shooting preview

This review uses the existing NBA Similarity page, search, match cards and
per-36 table. The only new control sits under the selected player. The site
still defaults to the six existing stats. True shooting adds 0.25 times its
squared, season-standardized difference. The explanation shows the actual
percentages and the weighted contribution. Seasons without usable true
shooting are not eligible in the new mode.

From the NBA project directory, with the approved local raw cache and
its matching snapshot already present:

```sh
uv run --offline python -m nba_player_similarity.true_shooting_preview \
  --output code/frontend/public/true-shooting-preview.json
cd code/frontend
NEXT_PUBLIC_NBA_TS_PREVIEW=1 pnpm dev
```

The optional repeatable `--sample 'Darius Acuff Jr.'` limits local review
data to selected players. The snapshot ID must match the baseline, and
the control is absent when the preview environment flag is unset. Do not
commit generated files or enable Git-triggered deployment.
