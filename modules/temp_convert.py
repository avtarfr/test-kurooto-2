"""Temperature converter: /temp 20c gives Fahrenheit, /temp 68f gives Celsius."""

from __future__ import annotations

import re

from kurooto.modules.base import Command, Incoming, Module

# A number (up to 12 digits on each side of the point), then c or f. A space and a degree sign are fine.
TEMP = re.compile(r"(?i)(?P<n>[+-]?(?:[0-9]{1,12}(?:\.[0-9]{1,12})?|\.[0-9]{1,12}))\s*°?\s*(?P<unit>[cf])")

HINT = "Send a number with c or f, like /temp 20c or /temp 68f."


def _short(value: float) -> str:
    """At most two decimals, without trailing zeros."""
    text = f"{value:.2f}".rstrip("0").rstrip(".")
    return "0" if text == "-0" else text


class TempConvert(Module):
    id = "temp_convert"
    title = "Temperature converter"
    description = "Converts a temperature between Celsius and Fahrenheit when you send /temp with a number and its unit."
    privacy = "Stays on this computer."

    def _temp(self, msg: Incoming, arg: str) -> str:
        m = TEMP.fullmatch(arg.strip())
        if not m:
            return HINT
        number = float(m["n"])
        if m["unit"].lower() == "c":
            return f"{m['n']}°C is {_short(number * 9 / 5 + 32)}°F."
        return f"{m['n']}°F is {_short((number - 32) * 5 / 9)}°C."

    def commands(self) -> list[Command]:
        return [Command("temp", "convert between Celsius and Fahrenheit", self._temp, usage="20c or 68f")]
