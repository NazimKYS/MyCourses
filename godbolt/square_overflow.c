/* Lab 2: square on the inputs found by the solver.
 * Compiled with -fsanitize=undefined: the overflow is reported at run time.
 * 46340 * 46340 = 2147395600 fits in an int; 46341 * 46341 = 2147488281 does not.
 */
#include <stdio.h>

int square(int x) { return x * x; }

static void test(int x) {
    int r = square(x);
    long long expected = (long long)x * x;          /* the mathematical square */
    printf("x=%7d | square=%11d | expected=%11lld | %s\n", x, r, expected,
           r == expected ? "ok" : (r < 0 ? "BUG: negative!" : "BUG: wrong but positive"));
}

int main(void) {
    test(46340);     /* the largest input that works                   */
    test(46341);     /* the solver's input: the square becomes negative */
    test(100000);    /* overflows too, yet the result is positive       */
    return 0;
}
