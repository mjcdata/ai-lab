# NBA game-log data dictionary

This describes all **32 fields** observed in the saved NBA regular-season player-game logs, fetched through [NBA Stats LeagueGameLog](https://github.com/swar/nba_api/blob/master/docs/nba_api/stats/endpoints/leaguegamelog.md) with the player setting. It does not list every field offered by other NBA endpoints. See [Stat definitions and formulas](STAT_DEFINITIONS.md) for the calculations that use these inputs.

**Audit:** 1,397,906 stored rows across 81 season files, 1946–47 through the partial 2026–27 snapshot (December 13, 2026). A row is intended to represent one player in one game; use season, player ID and game ID to check uniqueness. Coverage below counts raw, non-null values, not validated records or eligible player seasons.

| Source field | Unit or format | Meaning | Rows with a value |
| --- | --- | --- | ---: |
| `SEASON_ID` | Text ID | Season identifier kept as supplied. For example, `22026` identifies the 2026–27 regular season in this cache. | 1,397,906 |
| `PLAYER_ID` | Integer ID | Source identifier for the player. Use this rather than the name for joins. | 1,397,906 |
| `PLAYER_NAME` | Text | Player’s display name in the source. | 1,397,906 |
| `TEAM_ID` | Integer ID | Source identifier for the team the player represented in that game. | 1,397,906 |
| `TEAM_ABBREVIATION` | Text | Team abbreviation used for the game. | 1,397,906 |
| `TEAM_NAME` | Text | Team’s display name in the source. | 1,397,906 |
| `GAME_ID` | Text ID | Game identifier. Keep leading zeros; do not convert to an integer. | 1,397,906 |
| `GAME_DATE` | Date text | Game date in `YYYY-MM-DD` in the saved files. | 1,397,906 |
| `MATCHUP` | Text | Team and opponent label. Usually `vs.` for home and `@` for away. | 1,397,906 |
| `WL` | Code | Outcome from the player’s team’s perspective: `W` or `L`. | 1,397,880 |
| `MIN` | Minutes | Whole minutes in this cache. A reported zero can be unreliable when the player also has positive box-score counts. | 1,397,906 |
| `FGM` | Count | Field goals made (twos and threes). | 1,397,906 |
| `FGA` | Count | Field goals attempted (twos and threes). | 1,313,341 |
| `FG_PCT` | Fraction | Field-goal percentage as a decimal (0.50 is 50%). | 1,252,290 |
| `FG3M` | Count | Three-point field goals made. | 1,095,324 |
| `FG3A` | Count | Three-point field goals attempted. | 1,086,216 |
| `FG3_PCT` | Fraction | Three-point percentage as a decimal. | 555,139 |
| `FTM` | Count | Free throws made. | 1,397,906 |
| `FTA` | Count | Free throws attempted. | 1,394,910 |
| `FT_PCT` | Fraction | Free-throw percentage as a decimal. | 887,249 |
| `OREB` | Count | Offensive rebounds credited to the player. | 1,110,867 |
| `DREB` | Count | Defensive rebounds credited to the player. | 1,110,870 |
| `REB` | Count | Total rebounds credited to the player. | 1,309,216 |
| `AST` | Count | Passes credited with directly leading to a teammate’s made basket. | 1,296,277 |
| `STL` | Count | Steals credited to the player. | 1,129,099 |
| `BLK` | Count | Opponent field-goal attempts blocked by the player. | 1,142,820 |
| `TOV` | Count | Turnovers charged to the player. | 1,091,572 |
| `PF` | Count | Personal fouls charged to the player. | 1,359,249 |
| `PTS` | Points | Points scored from field goals and free throws. | 1,397,906 |
| `PLUS_MINUS` | Points | Team scoring margin while the player was on the floor. This is not Box Plus/Minus (BPM). | 744,563 |
| `FANTASY_PTS` | Fantasy points | Source-provided fantasy score; not a ranking input. | 1,074,300 |
| `VIDEO_AVAILABLE` | Flag | Source video-availability flag: 1 indicates available, 0 indicates not available as reported. | 1,397,906 |

## Coverage and interpretation

- **Missing is not zero.** Early seasons have substantial gaps in rebounds, assists, steals, blocks, turnovers and shot attempts. A non-null raw value is not proof of complete or reliable coverage for that season.
- **Three-pointers are era-specific.** The earliest observed three-point data are from 1979–80. Do not treat pre-three-point missing attempts as a player choosing not to shoot threes.
- **Percentages are game-level source values.** A percentage may be blank when there were no attempts. For season percentages, use eligible season totals rather than averaging game percentages.
- **Plus-minus is not impact modeling.** The oldest non-null plus-minus in this cache is 1996–97. Source fields do not include BPM, true shooting, assist-to-turnover ratio, or usage. The latter three are derived in the review; estimated usage uses team-game totals reconstructed from the player logs.
- See [Calculation and eligibility](README.md#calculation-and-eligibility) for how incomplete statistics, duplicate player-games and unreliable minutes affect which rows can be used.

Field names and availability reflect the audited files, not a promise about what any future refresh returns.
