"""D09.Q04: Recursive exponentiation and squaring (reference solution)

Idea: x^n = (x^(n//2))^2, times x when n is odd. Compute the half **once** and square it;
calling the function twice would give O(n) again.

Dry run 2^10: half = 2^5; 2^5 = (2^2)^2 * 2; so 4 recursive steps instead of 10.

Complexity: power O(n) time and stack; fast_power O(log n) both.
Note: with floats, rounding can differ slightly between the two versions.
Java comparison: Math.pow works on doubles; BigInteger.pow squares like this.

Run the tests:
    uv run pytest tests/dsa/d09/test_d09_q04_power.py --target=solutions -v
Run this file:
    uv run python -m dsa.solutions.d09_recursion.d09_q04_power
"""


def power(base: float, exponent: int) -> float:
    """Return base to the exponent with linear recursion."""
    if exponent < 0:
        return 1 / power(base, -exponent)
    return 1 if exponent == 0 else base * power(base, exponent - 1)


def fast_power(base: float, exponent: int) -> float:
    """Return base to the exponent by repeated squaring."""
    if exponent < 0:
        return 1 / fast_power(base, -exponent)
    if exponent == 0:
        return 1
    half = fast_power(base, exponent // 2)
    square = half * half
    return square * base if exponent % 2 else square


if __name__ == "__main__":
    print(power(2, 10), fast_power(2, -2))
