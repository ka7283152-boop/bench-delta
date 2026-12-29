# bench-delta

Fail a CI step when a benchmark slows down. Python 3.10+, no dependencies.

    python delta.py before.json after.json --limit 5
    python -m unittest

The example shows load improving by 10% and parse slowing by 4%. Both pass.
Use --limit 3 to see parse fail. The default tolerance is 5 percent.

Each JSON object maps unique benchmark names to arrays of positive timings.
Use identical names and units in both files. Lower is better. The tool
compares medians and reports percentage change relative to the baseline.
Exit 0 means pass, 1 means a slowdown exceeded the limit, 2 means invalid input.

Run on comparable hardware after warmup. A threshold flags changes for review
without testing statistical significance. For contributions, include a small
before/after pair and a test for the expected exit behavior.
