# Gigachat Seed Hunter

This tool attempts to recover the seed used by Python's `random` module in Gigachat by brute-forcing timestamps.

## Background

Gigachat used Python's `random.choices()` to generate 12-character passwords containing letters, digits, and punctuation. The generator was seeded with `int(datetime.now().timestamp())` — a Unix timestamp with second precision.

Since the timestamp range is limited, we can brute-force all possible seeds within a reasonable time window and compare the generated passwords against known examples.

## How it works

1. Define the target passwords (5 passwords, each 12 characters)
2. Define the approximate generation time as a starting point
3. Scan timestamps within ±1 hour window
4. For each timestamp, seed `random` and generate 5 passwords
5. Compare with targets — if all match, the seed is found

## Usage

```python
python seedhunter.py
