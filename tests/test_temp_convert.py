import unittest
from pathlib import Path

from kurooto.selfbuild.testing import Plugin

HERE = Path(__file__).resolve().parents[1]


class TempConvertTest(unittest.TestCase):
    def setUp(self):
        self.k = Plugin(HERE)
        self.addCleanup(self.k.close)

    def test_it_loads_with_exactly_its_card(self):
        self.assertEqual(self.k.errors(), [])

    def test_celsius_to_fahrenheit(self):
        self.assertIn("20°C is 68°F.", self.k.say("/temp 20c"))

    def test_fahrenheit_to_celsius(self):
        self.assertIn("68°F is 20°C.", self.k.say("/temp 68f"))

    def test_decimals_and_negative_numbers(self):
        self.assertIn("-12.5°C is 9.5°F.", self.k.say("/temp -12.5c"))
        self.assertIn("-4°F is -20°C.", self.k.say("/temp -4f"))
        self.assertIn("98.6°F is 37°C.", self.k.say("/temp 98.6f"))
        self.assertIn("100°F is 37.78°C.", self.k.say("/temp 100f"))

    def test_capitals_spaces_and_the_degree_sign(self):
        self.assertIn("20°C is 68°F.", self.k.say("/temp 20 °C"))
        self.assertIn("68°F is 20°C.", self.k.say("/temp 68 F"))

    def test_a_missing_or_unclear_number_or_unit_gets_the_hint(self):
        for said in ("/temp", "/temp 20", "/temp c", "/temp warm", "/temp 20k", "/temp 12,5c", "/temp 20c 68f"):
            with self.subTest(said=said):
                self.assertIn("/temp 20c or /temp 68f", self.k.say(said))

    def test_a_number_too_long_to_use_gets_the_hint(self):
        self.assertIn("/temp 20c or /temp 68f", self.k.say("/temp " + "9" * 400 + "c"))


if __name__ == "__main__":
    unittest.main()
