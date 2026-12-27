"""Rational checks for all endpoint/phase margins and bad input controls."""

from fractions import Fraction as F
from cross import certify
import json

if not __debug__:
    raise RuntimeError("Enable assertions")
data = json.load(open("chain.json"))
lev = data["levels"]
assert lev == sorted(set(lev)) and lev[0] == 26 and lev[-1] == 404
for a, b, c, d, r, s in data["rows"]:
    assert abs(a) + abs(c) + abs(d) < 1500000 and abs(b) + abs(r) + abs(s) < 4100000

# mu=sqrt(1+eta), eta<=1/1999
E = F(1, 1999)
assert 1 + E < F("1.001") ** 2 and 2 * (1 + E) < F("1.42") ** 2
assert F(".601") * F("1.42") < F(".86")


def tail(n):
    return F(".601") * (F(1, 3 * n**3) + E / n)


assert tail(4) < F(".00321")
assert (2 * F("3.14")) ** 2 * 10**9 > 198000**2
# ln(1+100^2)<10, as exp(1)>2.7
assert F("2.7") ** 10 > 10001
B = F(".86") * (5 + 5000 * E)
err = (2 * B + 2 * F("1.42") * F("1.5")) / 198000 + tail(100)
assert err < F(".0001")
assert F(".004") - tail(4) > F(".00078")
assert F(".0004") + err < F(".00078")
assert 2 * F(".0004") * 198000 / (F("1.42") * F(22, 7)) > 35
print("one-sided rate error <", float(err), "tail at four <", float(tail(4)))
# Corrupt each of the two targets for a known face; require rejection.
for i in (0, 1):
    try:
        certify((0, data["rows"][0], i, 1, 500, 0))
    except AssertionError as e:
        assert e.args[0][1] == i
    else:
        raise AssertionError("bad target accepted")
print("rejected both inflated face targets")
