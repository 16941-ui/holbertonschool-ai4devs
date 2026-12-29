# Bug Reports

## Bug Report – bug1.py
- **File Name**: `bug_snippets/bug1.py` (fixed in `bug_fixes/bug1_fixed.py`)
- **Summary**: Off-by-one and boundary errors when returning the last `n` items of a list.
- **Root Cause**: The function returned `items[1:]` when `n >= len(items)` (dropping the first element), and the `for` loop ran over `range(start_index, len(items) - 1)`, omitting the final element of the list.
- **Resolution (AI suggestion + manual edits)**:
  - *AI Suggestion*: Remove the faulty boundary slice and use Python negative slicing `return items[-n:]` after checking `if n <= 0: return []`.
  - *Manual Edits*: Added `assert` statements for standard and edge cases (`n=0`, `n=3`, `n=5`, `n=10`) to verify the fix automatically.
  - **Before**:
    ```python
    if n >= len(items):
        return items[1:]
    for i in range(start_index, len(items) - 1):
        result.append(items[i])
    ```
  - **After**:
    ```python
    if n <= 0:
        return []
    return items[-n:]
    ```
- **Lesson Learned**: Always test boundary and edge cases (`n == 0`, `n == len(items)`, `n > len(items)`) and prefer built-in Python slicing over manual index arithmetic to avoid off-by-one errors.

## Bug Report – bug2.js
- **File Name**: `bug_snippets/bug2.js` (fixed in `bug_fixes/bug2_fixed.js`)
- **Summary**: `SyntaxError` preventing the user-filtering script from executing.
- **Root Cause**: The `if` statement inside the `.filter()` callback was missing both its closing parenthesis `)` and its opening curly brace `{`.
- **Resolution (AI suggestion + manual edits)**:
  - *AI Suggestion*: Restore the missing `)` and `{` in `if (user.isActive && user.age >= 18) {`.
  - *Manual Edits*: None needed; verified output directly with `console.log`.
  - **Before**:
    ```javascript
    if (user.isActive && user.age >= 18
        return true;
    }
    ```
  - **After**:
    ```javascript
    if (user.isActive && user.age >= 18) {
        return true;
    }
    ```
- **Lesson Learned**: Use a linter or editor with real-time syntax checking to catch unmatched parentheses and braces before runtime.

## Bug Report – bug3.py
- **File Name**: `bug_snippets/bug3.py` (fixed in `bug_fixes/bug3_fixed.py`)
- **Summary**: `ZeroDivisionError` runtime exception when calculating average scores for a student with no recorded scores.
- **Root Cause**: The function divided `total` by `len(scores)` without checking whether `scores` was empty (`"Bob": []`).
- **Resolution (AI suggestion + manual edits)**:
  - *AI Suggestion*: Add a guard condition `if len(scores) == 0:` to assign `0.0` and skip division when a student has no scores.
  - *Manual Edits*: Added an `assert` check in `__main__` to confirm the dictionary output matches expectations without crashing.
  - **Before**:
    ```python
    avg = total / len(scores)
    averages[student] = round(avg, 2)
    ```
  - **After**:
    ```python
    if len(scores) == 0:
        averages[student] = 0.0
        continue
    ```
- **Lesson Learned**: Always validate denominators before division and handle empty collections explicitly instead of assuming non-empty input data.

## Bug Report – bug4.c
- **File Name**: `bug_snippets/bug4.c` (fixed in `bug_fixes/bug4_fixed.c`)
- **Summary**: Logical error in leap year calculation causing century years like `1900` to be misclassified as leap years.
- **Root Cause**: The condition `year % 4 == 0 || year % 400 == 0` omitted the Gregorian calendar rule excluding century years divisible by `100` unless they are also divisible by `400`.
- **Resolution (AI suggestion + manual edits)**:
  - *AI Suggestion*: Update the boolean condition to `(year % 4 == 0 && year % 100 != 0) || (year % 400 == 0)`.
  - *Manual Edits*: None needed; compiled and verified across `{2000, 1900, 2024, 2023}`.
  - **Before**:
    ```c
    if (year % 4 == 0 || year % 400 == 0) {
        return 1;
    }
    ```
  - **After**:
    ```c
    if ((year % 4 == 0 && year % 100 != 0) || (year % 400 == 0)) {
        return 1;
    }
    ```
- **Lesson Learned**: Double-check domain rules (like calendar edge cases) and test representative inputs for every branch of a compound boolean condition.

## Bug Report – bug5.js
- **File Name**: `bug_snippets/bug5.js` (fixed in `bug_fixes/bug5_fixed.js`)
- **Summary**: Incorrect sorting order and string concatenation during price total calculation due to data-type and library misuse.
- **Root Cause**: Calling `prices.sort()` without a comparator sorts elements lexicographically as strings, and having a string element (`"5"`) in `itemPrices` caused `+=` in `getTotalCost` to concatenate strings instead of adding numbers.
- **Resolution (AI suggestion + manual edits)**:
  - *AI Suggestion*: Convert all elements with `Number()` before sorting/summing and pass the numeric comparator `(a, b) => a - b` to `.sort()`.
  - *Manual Edits*: Added `Math.round(... * 100) / 100` to eliminate floating-point precision artifacts (`305.80000000000007` → `305.8`).
  - **Before**:
    ```javascript
    return prices.sort();
    // ...
    subtotal += prices[i];
    return subtotal * (1 + taxRate);
    ```
  - **After**:
    ```javascript
    return prices.map(Number).sort((a, b) => a - b);
    // ...
    subtotal += Number(prices[i]);
    return Math.round(subtotal * (1 + taxRate) * 100) / 100;
    ```
- **Lesson Learned**: Never rely on default `.sort()` for numbers in JavaScript, always normalize external input types before arithmetic, and account for IEEE-754 floating-point precision in currency calculations.
