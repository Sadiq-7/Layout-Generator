import unittest

from layout_generator import Building, LayoutGenerator


class LayoutGeneratorTests(unittest.TestCase):
    def test_valid_layout_with_mixed_towers(self):
        generator = LayoutGenerator()
        generator.buildings = [
            Building(10, 10, 30, 20, 'A'),
            Building(60, 10, 20, 20, 'B'),
        ]

        valid, reason = generator.validate_layout()

        self.assertTrue(valid, reason)

    def test_overlapping_buildings_are_rejected(self):
        generator = LayoutGenerator()
        generator.buildings = [
            Building(10, 10, 30, 20, 'A'),
            Building(30, 10, 20, 20, 'B'),
        ]

        valid, reason = generator.validate_layout()

        self.assertFalse(valid)
        self.assertIn("Too Close", reason)

    def test_neighbour_mix_requires_a_nearby_tower_b(self):
        generator = LayoutGenerator()
        generator.buildings = [
            Building(10, 10, 30, 20, 'A'),
            Building(130, 10, 20, 20, 'B'),
        ]

        valid, reason = generator.validate_layout()

        self.assertFalse(valid)
        self.assertEqual("Neighbour-Mix Violation", reason)


if __name__ == '__main__':
    unittest.main()
