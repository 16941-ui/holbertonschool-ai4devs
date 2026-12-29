# Bug Snippets Descriptions

## Bug 1 – bug1.py
**Intended Behavior**: Return the last `n` items of a given list.  
**Issue Type**: Off-by-one / loop logic error.  
**Notes**: The function fails when `n >= len(items)` (drops the first item) and the `for` loop stops at `len(items) - 1`, omitting the very last element of the list.

## Bug 2 – bug2.js
**Intended Behavior**: Filter an array of user objects to return the names of users who are both active and at least 18 years old.  
**Issue Type**: Syntax error.  
**Notes**: The `if` statement is missing both a closing parenthesis `)` and an opening curly brace `{`, causing a `SyntaxError` before the script can execute.

## Bug 3 – bug3.py
**Intended Behavior**: Calculate and round the average score for each student from a dictionary mapping student names to lists of scores.  
**Issue Type**: Runtime exception.  
**Notes**: When a student has an empty list of scores (like `"Bob": []`), dividing by `len(scores)` raises a `ZeroDivisionError`.

## Bug 4 – bug4.c
**Intended Behavior**: Determine whether a given year is a leap year (returning `1` for true and `0` for false) following Gregorian calendar rules.  
**Issue Type**: Logical error.  
**Notes**: The condition incorrectly classifies century years not divisible by 400 (e.g., `1900`) as leap years because it omits the `year % 100 != 0` check.

## Bug 5 – bug5.js
**Intended Behavior**: Sort an array of item prices in ascending numerical order and calculate the total cost including tax.  
**Issue Type**: Misuse of data types or libraries.  
**Notes**: `Array.prototype.sort()` is called without a numeric comparator, causing lexicographical sorting (e.g., `100` before `20`). Additionally, a string element (`"5"`) in the array causes string concatenation during addition in `getTotalCost`, leading to incorrect arithmetic.
