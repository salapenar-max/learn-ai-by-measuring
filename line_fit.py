"""Fit a line, then show what a peeked-at point does to the result.

The training points sit on y = 2x. The held-out point is off that line on
purpose. The easy check is x = 0. A line through those training points
predicts 0 there. Write that answer down before you fit.

An honest fit leaves the held-out point out. A peeked fit puts it in.
Peeking makes the held-out error look smaller and breaks the easy check.
"""

from fractions import Fraction


TRAIN = ((1, 2), (2, 4), (3, 6), (4, 8))
HELD = (5, 11)
EASY_X = 0
EASY_Y = 0


def fit_line(points):
    count = len(points)
    sum_x = sum(Fraction(x) for x, _y in points)
    sum_y = sum(Fraction(y) for _x, y in points)
    sum_xx = sum(Fraction(x) * Fraction(x) for x, _y in points)
    sum_xy = sum(Fraction(x) * Fraction(y) for x, y in points)
    denom = count * sum_xx - sum_x * sum_x
    slope = (count * sum_xy - sum_x * sum_y) / denom
    intercept = (sum_y - slope * sum_x) / count
    return slope, intercept


def predict(slope, intercept, x):
    return slope * Fraction(x) + intercept


def max_abs_error(slope, intercept, points):
    if not points:
        return Fraction(0)
    return max(abs(predict(slope, intercept, x) - Fraction(y)) for x, y in points)


def report(name, points):
    slope, intercept = fit_line(points)
    train_error = max_abs_error(slope, intercept, TRAIN)
    held_error = abs(predict(slope, intercept, HELD[0]) - Fraction(HELD[1]))
    easy_error = abs(predict(slope, intercept, EASY_X) - Fraction(EASY_Y))
    print(name)
    print("slope", slope)
    print("intercept", intercept)
    print("train_max_abs_error", train_error)
    print("held_out_abs_error", held_error)
    print("easy_check_abs_error", easy_error)
    return train_error, held_error, easy_error


def main():
    honest_train, honest_held, honest_easy = report("honest", TRAIN)
    print()
    peek_train, peek_held, peek_easy = report("peeked", TRAIN + (HELD,))
    passed = (
        honest_train == 0
        and honest_held == 1
        and honest_easy == 0
        and peek_held < honest_held
        and peek_easy != 0
        and peek_train != 0
    )
    print()
    print("PASS" if passed else "FAIL")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
