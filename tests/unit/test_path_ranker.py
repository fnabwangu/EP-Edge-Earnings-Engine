from unittest import TestCase

from packages.propagation.path_ranker import PathRanker, PropagationConfig, PropagationPath


class TestPathRanker(TestCase):
    def test_applies_depth_decay_and_sorts_by_impact(self) -> None:
        ranker = PathRanker(
            PropagationConfig(
                max_depth=4,
                minimum_path_confidence=0.35,
                minimum_economic_impact=0.10,
                decay_by_order={1: 0.70, 2: 0.49, 3: 0.34, 4: 0.24},
            )
        )
        paths = [
            PropagationPath(
                path_id="p1",
                depth=1,
                source_shock=1.0,
                edge_transmission=0.9,
                exposure=1.0,
                timing_fit=1.0,
                evidence_strength=1.0,
                confidence=0.9,
                nodes=("NVDA", "HBM", "MU"),
                target_company="MU",
            ),
            PropagationPath(
                path_id="p2",
                depth=2,
                source_shock=1.0,
                edge_transmission=0.9,
                exposure=1.0,
                timing_fit=1.0,
                evidence_strength=1.0,
                confidence=0.9,
                nodes=("NVDA", "POWER", "VRT"),
                target_company="VRT",
            ),
        ]

        ranked = ranker.rank(paths)

        self.assertEqual([item.path.path_id for item in ranked], ["p1", "p2"])
        self.assertAlmostEqual(ranked[0].impact, 0.63)
        self.assertAlmostEqual(ranked[1].impact, 0.441)

    def test_filters_cycles_low_confidence_and_depth(self) -> None:
        ranker = PathRanker(
            PropagationConfig(
                max_depth=2,
                minimum_path_confidence=0.5,
                minimum_economic_impact=0.10,
                decay_by_order={1: 0.70, 2: 0.49},
            )
        )
        paths = [
            PropagationPath(
                path_id="low_conf",
                depth=1,
                source_shock=1,
                edge_transmission=1,
                exposure=1,
                timing_fit=1,
                evidence_strength=1,
                confidence=0.1,
                nodes=("A", "B"),
                target_company="B",
            ),
            PropagationPath(
                path_id="too_deep",
                depth=3,
                source_shock=1,
                edge_transmission=1,
                exposure=1,
                timing_fit=1,
                evidence_strength=1,
                confidence=0.9,
                nodes=("A", "B", "C", "D"),
                target_company="D",
            ),
            PropagationPath(
                path_id="cycle",
                depth=2,
                source_shock=1,
                edge_transmission=1,
                exposure=1,
                timing_fit=1,
                evidence_strength=1,
                confidence=0.9,
                nodes=("A", "B", "A"),
                target_company="A",
            ),
        ]

        self.assertEqual(ranker.rank(paths), [])
