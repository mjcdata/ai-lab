# NBA game-log data dictionary

This describes all **32 fields** observed in the saved NBA regular-season player-game logs, fetched through [NBA Stats LeagueGameLog](https://github.com/swar/nba_api/blob/master/docs/nba_api/stats/endpoints/leaguegamelog.md) with the player setting. It does not list every field offered by other NBA endpoints. See [Stat definitions and formulas](STAT_DEFINITIONS.md) for the calculations that use these inputs.

**Audit:** 1,395,301 stored rows across 81 season files, 1946–47 through the partial 2026–27 snapshot (November 22, 2026). A row is intended to represent one player in one game; use season, player ID and game ID to check uniqueness. Coverage below counts raw, non-null values, not validated records or eligible player seasons.

| Source field | Unit or format | Meaning | Rows with a value |
| --- | --- | --- | ---: |
| `SEASON_ID` | Text ID | Season identifier kept as supplied. For example, `22026` identifies the 2026–27 regular season in this cache. | 1,395,301 |
| `PLAYER_ID` | Integer ID | Source identifier for the player. Use this rather than the name for joins. | 1,395,301 |
| `PLAYER_NAME` | Text | Player’s display name in the source. | 1,395,301 |
| `TEAM_ID` | Integer ID | Source identifier for the team the player represented in that game. | 1,395,301 |
| `TEAM_ABBREVIATION` | Text | Team abbreviation used for the game. | 1,395,301 |
| `TEAM_NAME` | Text | Team’s display name in the source. | 1,395,301 |
| `GAME_ID` | Text ID | Game identifier. Keep leading zeros; do not convert to an integer. | 1,395,301 |
| `GAME_DATE` | Date text | Game date in `YYYY-MM-DD` in the saved files. | 1,395,301 |
| `MATCHUP` | Text | Team and opponent label. Usually `vs.` for home and `@` for away. | 1,395,301 |
| `WL` | Code | Outcome from the player’s team’s perspective: `W` or `L`. | 1,395,275 |
| `MIN` | Minutes | Whole minutes in this cache. A reported zero can be unreliable when the player also has positive box-score counts. | 1,395,301 |
| `FGM` | Count | Field goals made (twos and threes). | 1,395,301 |
| `FGA` | Count | Field goals attempted (twos and threes). | 1,310,736 |
| `FG_PCT` | Fraction | Field-goal percentage as a decimal (0.50 is 50%). | 1,249,826 |
| `FG3M` | Count | Three-point field goals made. | 1,092,719 |
| `FG3A` | Count | Three-point field goals attempted. | 1,083,611 |
| `FG3_PCT` | Fraction | Three-point percentage as a decimal. | 553,073 |
| `FTM` | Count | Free throws made. | 1,395,301 |
| `FTA` | Count | Free throws attempted. | 1,392,305 |
| `FT_PCT` | Fraction | Free-throw percentage as a decimal. | 885,793 |
| `OREB` | Count | Offensive rebounds credited to the player. | 1,108,262 |
| `DREB` | Count | Defensive rebounds credited to the player. | 1,108,265 |
| `REB` | Count | Total rebounds credited to the player. | 1,306,611 |
| `AST` | Count | Passes credited with directly leading to a teammate’s made basket. | 1,293,672 |
| `STL` | Count | Steals credited to the player. | 1,126,494 |
| `BLK` | Count | Opponent field-goal attempts blocked by the player. | 1,140,215 |
| `TOV` | Count | Turnovers charged to the player. | 1,088,967 |
| `PF` | Count | Personal fouls charged to the player. | 1,356,644 |
| `PTS` | Points | Points scored from field goals and free throws. | 1,395,301 |
| `PLUS_MINUS` | Points | Team scoring margin while the player was on the floor. This is not Box Plus/Minus (BPM). | 741,958 |
| `FANTASY_PTS` | Fantasy points | Source-provided fantasy score; not a ranking input. | 1,071,695 |
| `VIDEO_AVAILABLE` | Flag | Source video-availability flag: 1 indicates available, 0 indicates not available as reported. | 1,395,301 |

## Coverage and interpretation

- **Missing is not zero.** Early seasons have substantial gaps in rebounds, assists, steals, blocks, turnovers and shot attempts. A non-null raw value is not proof of complete or reliable coverage for that season.
- **Three-pointers are era-specific.** The earliest observed three-point data are from 1979–80. Do not treat pre-three-point missing attempts as a player choosing not to shoot threes.
- **Percentages are game-level source values.** A percentage may be blank when there were no attempts. For season percentages, use eligible season totals rather than averaging game percentages.
- **Plus-minus is not impact modeling.** The oldest non-null plus-minus in this cache is 1996–97. Source fields do not include BPM, true shooting, assist-to-turnover ratio, or usage. The latter three are derived in the review; estimated usage uses team-game totals reconstructed from the player logs.
- See [Calculation and eligibility](README.md#calculation-and-eligibility) for how incomplete statistics, duplicate player-games and unreliable minutes affect which rows can be used.

Field names and availability reflect the audited files, not a promise about what any future refresh returns.
