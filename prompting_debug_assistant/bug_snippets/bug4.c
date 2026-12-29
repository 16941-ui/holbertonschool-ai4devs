#include <stdio.h>

/**
 * Checks if a given year is a leap year.
 * Returns 1 if true, 0 if false.
 */
int is_leap_year(int year) {
    // Bug: Logical error in boolean precedence and century rule.
    // Years divisible by 100 are NOT leap years unless divisible by 400.
    if (year % 4 == 0 || year % 400 == 0) {
        return 1;
    }
    return 0;
}

int main() {
    int test_years[] = {2000, 1900, 2024, 2023};
    int size = sizeof(test_years) / sizeof(test_years[0]);

    for (int i = 0; i < size; i++) {
        printf("%d is leap year: %d\n", test_years[i], is_leap_year(test_years[i]));
    }
    return 0;
}
