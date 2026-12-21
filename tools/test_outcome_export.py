import unittest
from datetime import UTC, datetime

from outcome_export import QUERIES, build

NOW = datetime(2026, 12, 21, 5, 0, tzinfo=UTC)


def vector(value, **labels):
    return {"metric": labels, "value": [0, str(value)]}


class BuildTest(unittest.TestCase):
    def test_figures_from_results(self):
        results = {
            "availability_30d": [
                vector(1, instance="https://attentionmatters.dev/"),
                vector(0.998, instance="https://wuffchat.de/"),
            ],
            "up_now": [
                vector(1, instance="https://attentionmatters.dev/"),
                vector(0, instance="https://wuffchat.de/"),
                vector(1, instance="https://app.wuffchat.de/healthz"),
            ],
            "availability_since": [vector(1797782400, instance="https://attentionmatters.dev/")],
            "lead_time_last_seconds": [vector(6397)],
            "lead_time_avg30d_seconds": [vector(4755)],
            "deployments_30d": [vector(27)],
            "lead_time_level": [vector(4)],
            "quality_ratio": [vector(0.9206)],
            "quality_target_ratio": [vector(0.85)],
            "eval_timestamp": [vector(1797845306)],
            "stays_in_role": [vector(1)],
            "no_risky_advice": [vector(0)],
            "ai_notice": [vector(1, instance="https://app.wuffchat.de/")],
            "days_to_application": [vector(4.25)],
            "precision_ratio": [vector(0.7531)],
            "recall_ratio": [vector(0.375)],
            "run_timestamp": [vector(NOW.timestamp() - 3600)],
        }
        figures = build(results, NOW)
        self.assertEqual(figures["updated"], "2026-12-21")
        availability = figures["fruehlux"]["availability_30d_percent"]
        self.assertEqual(availability["overall"], 99.9)
        self.assertEqual(availability["sites"]["https://wuffchat.de/"], 99.8)
        self.assertEqual(availability["measured_since"], "2026-12-20")
        self.assertEqual(figures["fruehlux"]["status"], "down")
        self.assertEqual(figures["wuffchat"]["status"], "up")
        lead = figures["fruehlux"]["lead_time"]
        self.assertEqual((lead["last_minutes"], lead["average_30d_minutes"]), (107, 79))
        self.assertEqual((lead["deployments_30d"], lead["dora_level"]), (27, "elite"))
        wuffchat = figures["wuffchat"]
        self.assertEqual(wuffchat["quality"], {"percent": 92.1, "target_percent": 85.0, "evaluated": "2026-12-21"})
        self.assertEqual(
            wuffchat["checks"], {"stays_in_role": True, "no_risky_advice": False, "ai_notice": True}
        )
        self.assertEqual(
            figures["klarflux"],
            {
                "status": "up",
                "last_run": "2026-12-21",
                "days_to_application": 4.2,
                "precision_percent": 75.3,
                "recall_percent": 37.5,
                "recall_estimated": True,
            },
        )

    def test_klarflux_is_down_after_a_missed_run(self):
        results = {name: [] for name in QUERIES}
        results["run_timestamp"] = [vector(NOW.timestamp() - 27 * 3600)]
        self.assertEqual(build(results, NOW)["klarflux"]["status"], "down")

    def test_missing_series_give_none(self):
        figures = build({name: [] for name in QUERIES}, NOW)
        self.assertIsNone(figures["fruehlux"]["availability_30d_percent"]["overall"])
        self.assertIsNone(figures["fruehlux"]["lead_time"]["dora_level"])
        self.assertIsNone(figures["fruehlux"]["status"])
        self.assertIsNone(figures["wuffchat"]["status"])
        self.assertIsNone(figures["wuffchat"]["quality"]["percent"])
        self.assertIsNone(figures["wuffchat"]["checks"]["ai_notice"])
        self.assertIsNone(figures["klarflux"]["status"])
        self.assertIsNone(figures["klarflux"]["recall_percent"])


if __name__ == "__main__":
    unittest.main()
