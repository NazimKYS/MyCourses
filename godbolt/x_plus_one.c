/* Is x + 1 > x always true?  Slide "Three models, three answers".
 * Same function, three compiler settings (GCC 14.2, x86-64):
 *   -O0            -> returns 1 without comparing (overflow is UB)
 *   -O2            -> returns 1 without comparing
 *   -O2 -fwrapv    -> a real comparison with 2147483647 (wrap-around is defined)
 */
int always(int x) { return x + 1 > x; }

/* Unsigned integers DO wrap around in C: here the compiler must compare. */
int always_u(unsigned x) { return x + 1 > x; }
