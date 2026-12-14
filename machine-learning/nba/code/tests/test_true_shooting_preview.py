import math
import unittest

from nba_player_similarity.preparation import FEATURES
from nba_player_similarity.true_shooting_preview import compare, true_shooting


class TrueShootingPreview(unittest.TestCase):
    def test_season_totals_include_zero_attempt_games(self):
        self.assertAlmostEqual(true_shooting([
            dict(PLAYER_ID=1, PTS=10, FGA=5, FTA=2),
            dict(PLAYER_ID=1, PTS=0, FGA=0, FTA=0),
            dict(PLAYER_ID=2, PTS=2, FGA=None, FTA=2),
        ])["1"], 1000 / 11.76)
        self.assertEqual(true_shooting([dict(PLAYER_ID=3, PTS=0, FGA=0, FTA=0)]), {})

    def test_quarter_weight_can_change_rank_and_explains_distance(self):
        def profile(pid, season, z):
            return dict(PLAYER_ID=pid, name=pid, season=season, games=5,
                cumulative_minutes=60, GAME_DATE="2026-11-01",
                z={k: z if k == "PTS" else 0 for k in FEATURES},
                per36={k: 1 for k in FEATURES})
        target = profile("1", "2026-27", 0)
        base_match = profile("2", "2025-26", 0)
        ts_match = profile("3", "2024-25", 0.75)
        shooting = {("2026-27", "1"): (55, 0), ("2025-26", "2"): (65, 2),
                    ("2024-25", "3"): (55, 0)}
        self.assertEqual(compare(target, [base_match, ts_match], shooting, 0)["comparisons"][0]["player_id"], "2")
        result = compare(target, [base_match, ts_match], shooting)["comparisons"]
        self.assertEqual(result[0]["player_id"], "3")
        self.assertTrue(math.isclose(result[1]["distance"]**2, result[1]["trueShooting"]["contribution"]))
