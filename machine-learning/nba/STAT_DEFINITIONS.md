# NBA Similarity stat definitions

The live baseline uses the six per-36 stats below. The advanced review adds true
shooting, assist-to-turnover ratio, and estimated usage. All three count
automatically in the review rankings; they are not on the main stats table. For the inputs, see the [NBA game-log data dictionary](DATA_DICTIONARY.md).

## The six original stats

For each stat, **per 36 = 36 × total stat ÷ total minutes played**. Use player-season
totals, not an average of individual game rates.

| Stat | What it counts |
| --- | --- |
| PTS | Points scored, including field goals and free throws. |
| AST | Passes credited with directly leading to a teammate's made basket. |
| REB | Offensive plus defensive rebounds credited to the player. |
| STL | Steals credited for taking possession away from the opponent. |
| BLK | Opponent field-goal attempts the player blocks. |
| TOV | Times the player is charged with losing possession. |

## The three advanced stats

| Stat | Formula used here | What it tells you |
| --- | --- | --- |
| True shooting percentage (TS%) | `100 × PTS ÷ [2 × (FGA + 0.44 × FTA)]` | Scoring efficiency across two-pointers, threes, and free throws. FGA is field-goal attempts; FTA is free-throw attempts. The 0.44 factor estimates how many plays the free throws used. |
| Assist-to-turnover ratio (AST/TO) | `total AST ÷ total TOV` | Assists per turnover. A result of 2.0 means two assists per turnover. Zero turnovers makes the ratio undefined, not zero. |
| Estimated usage percentage (USG%) | `100 × player plays used ÷ expected team plays while the player was on the floor` | How much of the offense the player finishes, rather than how often they score. It is not a measure of touches. |

For usage, `plays used = FGA + 0.44 × FTA + TOV` for both the player and
the team. For each eligible game, estimate the team's plays during the player's
minutes as `team plays used × player minutes ÷ (sum of team player minutes ÷ 5)`.
Add those estimates across games for the denominator and add the player's plays
from the **same games** for the numerator. Reconstruct team totals from the
saved box scores; reject duplicate or incomplete-looking team games. The team
minutes must be within eight minutes of the expected total for regulation plus
overtime. Covered games must account for at least 95% of the player's season
minutes. This is a box-score estimate, not directly tracked on-court possessions.

## How the stats affect matches

Each stat is standardized within its own season: `z = (value − season mean) ÷
season population standard deviation`. The six original stats use their
original eligible pool. The three advanced stats use player-seasons with all
three values available. A stat with zero standard deviation is assigned a
standardized value of zero for that season.

The ranking uses `distance = √Σ(weight × (player z − match z)²)`. The
six per-36 stats each have weight 1.0; the three new stats each have weight
0.25 in the review. Lower distance means a closer statistical match, not a
better player. Missing inputs or zero denominators are not filled with zero.
The full current player index stays searchable. Players missing an advanced stat get their original six-stat ranking, with a note explaining why. The nine-stat ranking leaves profiles with an undefined or unavailable advanced
stat out of its rankings.

Sources: [NBA Stats Glossary](https://www.nba.com/stats/help/glossary) for stat
definitions and [Basketball-Reference glossary](https://www.basketball-reference.com/about/glossary.html)
for the box-score approach to usage. The formula above states exactly how this
repository estimates usage from its cached data.
