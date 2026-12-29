# Fix Validation Report

## Bug 1 – bug1_fixed.py
- **Input**: `sample = ["a", "b", "c", "d", "e"]`, `n=3` and `n=5`
- **Expected Output**: `["c", "d", "e"]` and `["a", "b", "c", "d", "e"]`
- **Actual Output**: `["c", "d", "e"]` and `["a", "b", "c", "d", "e"]` ✅
- **Notes**: Also tested edge cases `n=0` (returns `[]`) and `n=10` (returns full list). All assertions pass. No manual tweaks needed beyond AI suggestion.

## Bug 2 – bug2_fixed.js
- **Input**: `[{ name: "Alice", isActive: true, age: 25 }, { name: "Bob", isActive: false, age: 30 }, { name: "Charlie", isActive: true, age: 16 }]`
- **Expected Output**: `["Alice"]`
- **Actual Output**: `["Alice"]` ✅
- **Notes**: Adding the missing `)` and `{` resolved the `SyntaxError` completely. No manual tweaks needed.

## Bug 3 – bug3_fixed.py
- **Input**: `{"Alice": [90, 85, 92], "Bob": [], "Charlie": [78, 81, 74]}`
- **Expected Output**: `{"Alice": 89.0, "Bob": 0.0, "Charlie": 77.67}`
- **Actual Output**: `{"Alice": 89.0, "Bob": 0.0, "Charlie": 77.67}` ✅
- **Notes**: Adding the `if len(scores) == 0:` guard prevented the `ZeroDivisionError`. All assertions pass.

## Bug 4 – bug4_fixed.c
- **Input**: `test_years = {2000, 1900, 2024, 2023}`
- **Expected Output**: `2000: 1`, `1900: 0`, `2024: 1`, `2023: 0`
- **Actual Output**: `2000: 1`, `1900: 0`, `2024: 1`, `2023: 0` ✅
- **Notes**: Compiled and ran cleanly. Updating the boolean condition properly excludes century years not divisible by 400.

## Bug 5 – bug5_fixed.js
- **Input**: `itemPrices = [100, 20, "5", 150, 3]`, `taxRate = 0.1`
- **Expected Output**: Sorted `[3, 5, 20, 100, 150]`, Total `305.8`
- **Actual Output**: Sorted `[3, 5, 20, 100, 150]`, Total `305.8` ✅
- **Notes**: Manual tweak added `Math.round(... * 100) / 100` to avoid JavaScript floating-point precision artifacts (`305.80000000000007`).
