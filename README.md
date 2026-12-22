# Temperature converter

Converts a temperature between Celsius, Fahrenheit and Kelvin when you send `/temp` with a number and its unit.

- `/temp 20c` gives it in Fahrenheit and Kelvin: 20°C is 68°F and 293.15 K.
- `/temp 68f` gives it in Celsius and Kelvin: 68°F is 20°C and 293.15 K.
- `/temp 300k` gives it in Celsius and Fahrenheit: 300 K is 26.85°C and 80.33°F.
- A Kelvin value below zero is pointed out as impossible. `/temp -5k` isn't converted, and `/temp -300c` is converted with that warning.
- Decimals and negative numbers work, such as `/temp -12.5c`. Use a point for decimals.
- If the number or unit is missing or unclear, you get a short hint on how to send it.

Answers are rounded to two decimals. It has no settings.

It reaches nothing on the internet and starts no programs.

## Add it

In Kurooto: Plugins, Add by link, and this repository's address.
