# Reflection on AI-Assisted Debugging

## Introduction
In this project, I used an AI assistant to diagnose, explain, and fix five buggy code snippets across Python, JavaScript, and C (`bug1.py` through `bug5.js`). The bugs covered off-by-one errors, syntax issues, runtime exceptions, logical flaws, and data-type misuse. My goal was to evaluate how effectively an AI can act as a debugging partner and where human oversight remains essential.

## AI Strengths
The AI excelled at spotting clear structural and rule-based errors almost instantaneously. The easiest bugs for it to solve were `bug2.js` (syntax error) and `bug3.py` (runtime exception). In `bug2.js`, it immediately caught the missing parenthesis and brace in `if (user.isActive && user.age >= 18`. In `bug3.py`, it quickly diagnosed the `ZeroDivisionError` caused by `"Bob": []` and proposed a clean guard clause (`if len(scores) == 0:`). It also handled `bug1.py` well, suggesting idiomatic Python slicing (`return items[-n:]`) to replace the flawed loop. Overall, the AI made the initial diagnosis and drafting of fixes significantly faster.

## AI Weaknesses
While the AI did not produce completely broken code, it occasionally missed subtle real-world edge cases unless explicitly prompted. The hardest issues were the logical and type-coercion bugs (`bug4.c` and `bug5.js`). In `bug4.c`, the AI fixed the Gregorian calendar rule cleanly, but only after being steered toward century years like `1900`. In `bug5.js`, the AI correctly added `Number()` conversion and a numeric comparator `(a, b) => a - b` for `.sort()`, yet its initial fix left a subtle JavaScript floating-point precision artifact when multiplying by `1 + 0.1` (`305.80000000000007` instead of `305.8`).

## Human Role
My trust level in the AI’s suggestions was high for syntax and boilerplate fixes, but moderate for business logic and numerical accuracy. Human intuition was required in three critical areas: writing comprehensive verification assertions (`n=0`, `n=10`, century years), confirming that the test outputs matched the true domain requirements, and applying a manual tweak in `bug5_fixed.js` (`Math.round(subtotal * (1 + taxRate) * 100) / 100`) to ensure clean currency output.

## Conclusion
AI-assisted debugging noticeably accelerated the workflow by reducing the time spent hunting down syntax errors and recalling edge-case fixes. However, it works best as a fast collaborator rather than an autonomous replacement. Developers still need to design strong test cases, question subtle outputs, and apply final polish to ensure code is reliable in production.
