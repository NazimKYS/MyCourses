/* Three implementations of avg, for the slide "Three ways to write avg".
 * Paste into https://godbolt.org (language C, x86-64 gcc, enable "Execute the code"),
 * Shared as https://godbolt.org/z/9fveEo7de (\godboltthree in courseV5.tex).
 * The tests below are ordinary inputs on purpose: they reveal the rounding
 * difference, not the overflow (kept for Lab 2).
 */
#include <stdio.h>

int avg_A(int a, int b) { return (a + b) / 2; }
int avg_B(int a, int b) { return a + (b - a) / 2; }
int avg_C(int a, int b) { return (int)(((long long)a + b) / 2); }

static void test(int a, int b) {
    int ra = avg_A(a, b), rb = avg_B(a, b), rc = avg_C(a, b);
    int ok = (a <= ra && ra <= b) && (a <= rb && rb <= b) && (a <= rc && rc <= b);
    printf("a=%5d b=%5d | A=%5d B=%5d C=%5d | %s%s\n", a, b, ra, rb, rc,
           ok ? "all between a and b" : "OUT OF RANGE",
           (ra == rb && rb == rc) ? "" : "   <-- different!");
}

int main(void) {
    test(2, 4);
    test(-6, 10);
    test(0, 0);
    test(7, 8);
    test(-3, 0);
    test(-100, -1);
    return 0;
}
