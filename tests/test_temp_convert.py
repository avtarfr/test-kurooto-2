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

    def test_celsius_to_fahrenheit_and_kelvin(self):
        self.assertIn("20°C is 68°F and 293.15 K.", self.k.say("/temp 20c"))

    def test_fahrenheit_to_celsius_and_kelvin(self):
        self.assertIn("68°F is 20°C and 293.15 K.", self.k.say("/temp 68f"))

    def test_kelvin_to_celsius_and_fahrenheit(self):
        self.assertIn("300 K is 26.85°C and 80.33°F.", self.k.say("/temp 300k"))
        self.assertIn("0 K is -273.15°C and -459.67°F.", self.k.say("/temp 0k"))

    def test_a_kelvin_value_below_zero_is_impossible(self):
        reply = self.k.say("/temp -5k")
        self.assertIn("A Kelvin value below zero is impossible.", reply)
        self.assertNotIn("°C", reply)

    def test_celsius_or_fahrenheit_below_zero_kelvin_is_pointed_out(self):
        for said in ("/temp -300c", "/temp -500f"):
            with self.subTest(said=said):
                self.assertIn("A Kelvin value below zero is impossible.", self.k.say(said))

    def test_exactly_zero_kelvin_is_not_pointed_out(self):
        for said in ("/temp -273.15c", "/temp -459.67f", "/temp 0k"):
            with self.subTest(said=said):
                self.assertNotIn("impossible", self.k.say(said))

    def test_decimals_and_negative_numbers(self):
        self.assertIn("-12.5°C is 9.5°F and 260.65 K.", self.k.say("/temp -12.5c"))
        self.assertIn("-4°F is -20°C and 253.15 K.", self.k.say("/temp -4f"))
        self.assertIn("98.6°F is 37°C and 310.15 K.", self.k.say("/temp 98.6f"))
        self.assertIn("100°F is 37.78°C and 310.93 K.", self.k.say("/temp 100f"))

    def test_capitals_spaces_and_the_degree_sign(self):
        self.assertIn("20°C is 68°F", self.k.say("/temp 20 °C"))
        self.assertIn("68°F is 20°C", self.k.say("/temp 68 F"))
        self.assertIn("300 K is 26.85°C", self.k.say("/temp 300 K"))

    def test_a_missing_or_unclear_number_or_unit_gets_the_hint(self):
        for said in ("/temp", "/temp 20", "/temp k", "/temp warm", "/temp 20x", "/temp 12,5c", "/temp 20c 68f"):
            with self.subTest(said=said):
                self.assertIn("/temp 20c, /temp 68f or /temp 300k", self.k.say(said))

    def test_a_number_too_long_to_use_gets_the_hint(self):
        self.assertIn("/temp 20c, /temp 68f or /temp 300k", self.k.say("/temp " + "9" * 400 + "c"))


if __name__ == "__main__":
    unittest.main()
