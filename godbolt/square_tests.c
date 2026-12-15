/* "Let's test it": square on ordinary inputs (slide in "Is this function correct?").
 * Every test passes: the result is the mathematical square, never negative.
 * Then remove the // in front of the last two values and run again.
 */
#include <stdio.h>

int square(int x) { return x * x; }

static void test(int x) {
    int r = square(x);
    long long expected = (long long)x * x;          /* computed without overflow */
    printf("x=%7d | square=%11d | %s\n", x, r,
           r == expected ? "ok (= x*x, >= 0)" : "WRONG");
}

int main(void) {
    int tests[] = {
        0, 1, -1, 3, -4, 12, -1000,
        // 65536,
        // 46341,
    };
    for (int i = 0; i < (int)(sizeof tests / sizeof tests[0]); i++)
        test(tests[i]);
    return 0;
}
