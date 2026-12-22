"""Cross-check the DC and HO rows by direct summation. Requires mpmath."""
from pathlib import Path
import json
import re
from mpmath import mp

mp.dps = 62
data = (Path(__file__).resolve().parents[1] / "atlas.js").read_text(encoding="utf8")
families = json.loads(data.removeprefix("window.ATLAS=").strip().removesuffix(";"))

def real(s):
    return mp.mpf(s)

def constant(s):
    """Interpret just the products, fractions, radicals and sines in this table."""
    if s.isdigit():
        return real(s)
    if r"\sin" in s:
        a, b = s.split(r"\sin")
        nums = re.findall(r"\d+", b)
        assert len(nums) == 2
        return constant(a) * mp.sinpi(real(nums[0]) / real(nums[1]))
    f = re.fullmatch(r"\\frac\{(.*)\}\{(\d+)\}", s)
    if f:
        return constant(f[1]) / real(f[2])
    scale = mp.one
    for v in s.replace(r" \cdot ", " ").split():
        root = re.fullmatch(r"\\sqrt(?:\[(\d+)\])?\{(\d+)\}", v)
        power = re.fullmatch(r"(\d+)\^\{\\frac\{(\d+)\}\{(\d+)\}\}", v)
        if root:
            scale *= mp.root(real(root[2]), int(root[1] or 2))
        elif power:
            scale *= mp.power(real(power[1]), real(power[2])/real(power[3]))
        else:
            assert v.isdigit(), v
            scale *= real(v)
    return scale

def check(r):
    a = list(map(real, r["A"].split(",")))
    b = [mp.one]*3 + list(map(real, r["B"].split(",")))
    p = list(map(int, r["P"].split(",")))[::-1]
    target = constant(r["C"]) / mp.pi
    q = real(r["q"])
    term, total = mp.one, mp.zero
    for n in range(150000):
        increment = term * mp.polyval(p, n)
        total += increment
        if n > 6 and abs(increment) < target * (1 - abs(q)) * mp.mpf("1e-36"):
            break
        term *= q * mp.fprod(t+n for t in a) / mp.fprod(t+n for t in b)
    else:
        raise ArithmeticError(r["id"])
    err = abs(total/target-1)
    assert err < mp.mpf("1e-31"), (r["id"], err)
    return err

if __name__ == "__main__":
    errors = [check(r) for f in families for r in f["items"] if "P" in r and not r.get("square")]
    print(len(errors), "numerical checks. Largest relative residual", mp.nstr(max(errors), 6))
