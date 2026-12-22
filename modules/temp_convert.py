"""Temperature converter: /temp 20c, /temp 68f or /temp 300k gives the other two scales."""

from __future__ import annotations

import re

from kurooto.modules.base import Command, Incoming, Module

# A number (up to 12 digits on each side of the point), then c, f or k. A space and a degree sign are fine.
TEMP = re.compile(r"(?i)(?P<n>[+-]?(?:[0-9]{1,12}(?:\.[0-9]{1,12})?|\.[0-9]{1,12}))\s*°?\s*(?P<unit>[cfk])")

HINT = "Send a number with c, f or k, like /temp 20c, /temp 68f or /temp 300k."
IMPOSSIBLE = "A Kelvin value below zero is impossible."
ZERO_C = 273.15  # 0°C in Kelvin


def _short(value: float) -> str:
    """At most two decimals, without trailing zeros."""
    text = f"{value:.2f}".rstrip("0").rstrip(".")
    return "0" if text == "-0" else text


class TempConvert(Module):
    id = "temp_convert"
    title = "Temperature converter"
    description = (
        "Converts a temperature between Celsius, Fahrenheit and Kelvin when you send /temp with a number and its unit."
    )
    privacy = "Stays on this computer."

    def _temp(self, msg: Incoming, arg: str) -> str:
        m = TEMP.fullmatch(arg.strip())
        if not m:
            return HINT
        number = float(m["n"])
        unit = m["unit"].lower()
        if unit == "k":
            if number < 0:
                return f"{m['n']} K can't be converted. {IMPOSSIBLE} Send 0 or more, like /temp 300k."
            celsius = number - ZERO_C
            return f"{m['n']} K is {_short(celsius)}°C and {_short(celsius * 9 / 5 + 32)}°F."
        if unit == "c":
            celsius = number
            said, other = f"{m['n']}°C", f"{_short(number * 9 / 5 + 32)}°F"
        else:
            celsius = (number - 32) * 5 / 9
            said, other = f"{m['n']}°F", f"{_short(celsius)}°C"
        kelvin = celsius + ZERO_C
        reply = f"{said} is {other} and {_short(kelvin)} K."
        # The small margin keeps -459.67°F, which is exactly 0 K, from counting as below it.
        if kelvin < -1e-9:
            reply += f" {IMPOSSIBLE}"
        return reply

    def commands(self) -> list[Command]:
        return [Command("temp", "convert between Celsius, Fahrenheit and Kelvin", self._temp, usage="20c, 68f or 300k")]
