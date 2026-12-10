# binary search. relies on the "mediant", fraction halfway in between two fractions
from fractions import Fraction


def get_mediant(a: Fraction, b: Fraction) -> Fraction:
    return Fraction(a.numerator + b.numerator, a.denominator + b.denominator)


target = Fraction(3, 7)
mediant = Fraction(0, 1)
start_l, start_r = Fraction(0, 1), Fraction(1, 1)
while True:
    old_mediant = mediant
    mediant = get_mediant(start_l, start_r)
    if mediant.denominator > 1_000_000:
        print(old_mediant.numerator)
        break
    if mediant >= target:
        start_r = mediant
    else:
        start_l = mediant
