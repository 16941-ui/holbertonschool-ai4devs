# Fix Validation Report

## Bug 1 – bug1_fixed.py
- **Test Case 1**:
  - **Input**: `sample = ["a", "b", "c", "d", "e"]`, `n = 3`
  - **Expected Output**: `["c", "d", "e"]`
  - **Actual Output**: `["c", "d", "e"]`
  - **Status**: ✅ Fix confirmed (PASS)
- **Test Case 2**:
  - **Input**: `sample = ["a", "b", "c", "d", "e"]`, `n = 5`
  - **Expected Output**: `["a", "b", "c", "d", "e"]`
  - **Actual Output**: `["a", "b", "c", "d", "e"]`
  - **Status**: ✅ Fix confirmed (PASS)
- **Test Case 3 (Edge cases)**:
  - **Input**: `sample = ["a", "b", "c", "d", "e"]`, `n = 0` and `n = 10`
  - **Expected Output**: `[]` and `["a", "b", "c", "d", "e"]`
  - **Actual Output**: `[]` and `["a", "b", "c", "d", "e"]`
  - **Status**: ✅ Fix confirmed (PASS)
- **Manual Tweaks**: None needed beyond AI suggestion.
- **Validation Summary**: ✔ Fix works as expected. All Python `assert` checks passed with exit code `0`.

## Bug 2 – bug2_fixed.js
- **Test Case 1**:
  - **Input**: `[{ name: "Alice", isActive: true, age: 25 }, { name: "Bob", isActive: false, age: 30 }, { name: "Charlie", isActive: true, age: 16 }]`
  - **Expected Output**: `["Alice"]`
  - **Actual Output**: `["Alice"]`
  - **Status**: ✅ Fix confirmed (PASS)
- **Manual Tweaks**: None needed beyond AI suggestion.
- **Validation Summary**: ✔ Fix works as expected. Script executes with no `SyntaxError` and logs `["Alice"]`.

## Bug 3 – bug3_fixed.py
- **Test Case 1**:
  - **Input**: `{"Alice": [90, 85, 92], "Bob": [], "Charlie": [78, 81, 74]}`
  - **Expected Output**: `{"Alice": 89.0, "Bob": 0.0, "Charlie": 77.67}`
  - **Actual Output**: `{"Alice": 89.0, "Bob": 0.0, "Charlie": 77.67}`
  - **Status**: ✅ Fix confirmed (PASS)
- **Manual Tweaks**: None needed beyond AI suggestion.
- **Validation Summary**: ✔ Fix works as expected. Empty score list no longer raises `ZeroDivisionError`; Python `assert` check passed with exit code `0`.

## Bug 4 – bug4_fixed.c
- **Test Case 1**:
  - **Input**: `year = 2000`
  - **Expected Output**: `2000 is leap year: 1`
  - **Actual Output**: `2000 is leap year: 1`
  - **Status**: ✅ Fix confirmed (PASS)
- **Test Case 2**:
  - **Input**: `year = 1900`
  - **Expected Output**: `1900 is leap year: 0`
  - **Actual Output**: `1900 is leap year: 0`
  - **Status**: ✅ Fix confirmed (PASS)
- **Test Case 3**:
  - **Input**: `year = 2024`
  - **Expected Output**: `2024 is leap year: 1`
  - **Actual Output**: `2024 is leap year: 1`
  - **Status**: ✅ Fix confirmed (PASS)
- **Test Case 4**:
  - **Input**: `year = 2023`
  - **Expected Output**: `2023 is leap year: 0`
  - **Actual Output**: `2023 is leap year: 0`
  - **Status**: ✅ Fix confirmed (PASS)
- **Manual Tweaks**: None needed beyond AI suggestion.
- **Validation Summary**: ✔ Fix works as expected. Century year rule is now handled correctly and output matches all expected values.

## Bug 5 – bug5_fixed.js
- **Test Case 1 (Sorting)**:
  - **Input**: `itemPrices = [100, 20, "5", 150, 3]`
  - **Expected Output**: `[3, 5, 20, 100, 150]`
  - **Actual Output**: `[3, 5, 20, 100, 150]`
  - **Status**: ✅ Fix confirmed (PASS)
- **Test Case 2 (Total Cost)**:
  - **Input**: `itemPrices = [100, 20, "5", 150, 3]`, `taxRate = 0.1`
  - **Expected Output**: `305.8`
  - **Actual Output**: `305.8`
  - **Status**: ✅ Fix confirmed (PASS)
- **Manual Tweaks**: Added `Math.round(... * 100) / 100` to avoid JavaScript floating-point precision artifacts (`305.80000000000007`).
- **Validation Summary**: ✔ Fix works as expected. Numeric sorting and addition produce accurate results without string concatenation.
