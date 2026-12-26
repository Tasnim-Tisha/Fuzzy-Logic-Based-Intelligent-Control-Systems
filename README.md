# Fuzzy Logic: Cruise Control and Smart Washing Machine

A Python project that uses fuzzy logic to choose a cruise speed for a car and a wash intensity for a washing machine.

Author: Tasnim Sikder Tisha (ID: 231-115-093)
Course: Artificial Intelligence (CSE 422)

## Files

- `fuzzy_smart_systems.py`: the code (no imports, only Python 3 needed)
- `README.md`: this file

## How to run

```
python fuzzy_smart_systems.py
```

Output:

```
Output Cruise Speed (9 rules, centroid): 65.20 km/h
Output Cruise Speed (3 rules, centroid): 76.79 km/h
Output Cruise Speed (3 rules, weighted average): 90.00 km/h
Washing intensity: 58.78 % (Normal wash)
```

To change the inputs, edit the test values near the bottom of the file.

## Cruise control

Inputs: speed limit (km/h), traffic (%), road (1 bad, 2 normal, 3 good), distance (m).

| Rule | IF | THEN |
|------|----|------|
| 1 | Traffic High AND Distance Close | Slow |
| 2 | Speed High AND Road Good AND Distance Far | Fast |
| 3 | Speed Medium AND Traffic Medium | Normal |
| 4 | Road Bad | Slow |
| 5 | Distance Close | Slow |
| 6 | Traffic Low AND Distance Far | Fast |
| 7 | Speed Low AND Traffic Low | Normal |
| 8 | Traffic Medium AND Distance Medium | Normal |
| 9 | Speed High AND Traffic Medium AND Road Normal | Normal |

The 3-rule versions use only rules 1, 2 and 3.

## Smart washing machine

Inputs: cloth (1 delicate, 2 normal, 3 heavy), load (kg), dirtiness (0 to 10), water hardness (ppm).

| Rule | IF | THEN |
|------|----|------|
| 1 | Heavy AND Large load AND Dirt High | Strong |
| 2 | Delicate AND Water Hard | Gentle |
| 3 | Normal AND Medium load AND Dirt Medium | Normal |
| 4 | Normal AND Large load AND Dirt High | Strong |
| 5 | Delicate AND Dirt Low | Gentle |
| 6 | Heavy AND Dirt Medium | Normal |
| 7 | Normal AND Water Hard | Normal |

## Method

1. Fuzzification: each input is converted to values between 0 and 1.
2. Rules: each rule's strength is the minimum of its conditions.
3. Defuzzification: the final value is the centroid (or a weighted average for the weighted version).
