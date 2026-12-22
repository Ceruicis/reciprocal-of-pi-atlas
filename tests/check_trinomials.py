"""Numerical regression for eight trinomial families and the IV/V batches. Requires mpmath.

Read the displayed TeX, including coefficient lists and isolating intervals.
These numerical tests supplement the symbolic checks in notes/.
"""
import json
import math
import operator
import re
from functools import lru_cache
from pathlib import Path

from mpmath import mp

FAMILIES = {"SVI", "SVIII", "SX", "ZT", "FT", "GT", "BT", "WN"}


def sequence(step):
    values = [1]

    def term(k):
        while len(values) <= k:
            n = len(values) - 1
            values.append(step(n, values[n], values[n - 1] if n else 0))
        return values[k]

    return term


def apery(a, b, c):
    return sequence(lambda n, u, v: ((a*n*(n+1) + b)*u + c*n*n*v) // (n+1)**2)


kernels = {
    "Z_n": apery(12, 4, -32),
    "f_n": apery(7, 2, 8),
    "g_n": apery(10, 3, -9),
    r"\beta_n": apery(11, 3, 1),
    "w_n": apery(9, 3, -27),
    "K_n": sequence(lambda n, u, v: (3*n+1)*(3*n+2)*(3*n+3)*u // ((n+1)*(2*n+1)*(2*n+2))),
    "J_n": sequence(lambda n, u, v: (4*n+2)*u // (n+1)),
}


@lru_cache(maxsize=4)
def trinomial(b, c):
    return sequence(lambda n, u, v: ((2*n+1)*b*u - n*(b*b-4*c)*v) / (n+1))


def expression(tex):
    """Parse the small arithmetic vocabulary of these rows into a function of the parameters."""
    src = tex.replace(r"\binom{2n}{n}", "J_n").replace(r"\binom{3n}{n}", "K_n").replace("P(n)", "p").replace(r"\cdot", "*")
    src = re.sub(r"\\(?:left|right|big)", "", src).replace("[", "(").replace("]", ")")
    tokens = re.findall(r"[UR]_\{n-1\}|T_\{[23]n\}|\\beta_n|[PZfgwURTJK]_n|\\[a-z]+|\d+(?:\.\d+)?|\S", src)
    tokens.append("")

    def pop(expected=None):
        token = tokens.pop(0)
        if expected is not None and token != expected:
            raise ValueError((tex, expected, token))
        return token

    def combine(op, a, b):
        return lambda env: op(a(env), b(env))

    def atom():
        key = pop()
        if key in ("(", "{"):
            a = add()
            pop(")" if key == "(" else "}")
            return a
        if key == r"\frac":
            return combine(operator.truediv, atom(), atom())
        if key == r"\sqrt":
            a = atom()
            return lambda e: mp.sqrt(a(e))
        if key in ("T_n", "T_{2n}", "T_{3n}", "P_n"):
            pop("(")
            b = add()
            if key == "P_n":
                c = lambda e: (b(e)**2 - 1)/4
            else:
                pop(",")
                c = add()
            pop(")")
            index = 3 if key == "T_{3n}" else 2 if key == "T_{2n}" else 1
            return lambda e: trinomial(b(e), c(e))(index*e["n"])
        if key in kernels:
            return lambda e: kernels[key](e["n"])
        if key and key[0].isdigit():
            number = mp.mpf(key)
            return lambda e: number
        return lambda e: e[key]

    def power():
        a = atom()
        if tokens[0] == "^":
            pop()
            return combine(operator.pow, a, atom())
        return a

    def product():
        a = power()
        while tokens[0] not in ("", "+", "-", "}", ")", ","):
            sign = pop() if tokens[0] in ("*", "/") else "*"
            a = combine(operator.mul if sign == "*" else operator.truediv, a, power())
        return a

    def add():
        sign = pop() if tokens[0] in ("+", "-") else "+"
        a = product()
        if sign == "-":
            a = combine(operator.sub, lambda e: 0, a)
        while tokens[0] in ("+", "-"):
            a = combine(operator.add if pop() == "+" else operator.sub, a, product())
        return a

    result = add()
    pop("")
    return result


def parameters(row):
    env, varying = {r"\pi": mp.pi}, {}
    for line in row.get("defs", []):
        if line.startswith("P_n(x)") or line.startswith(r"P(n)=\sum"):
            continue
        if "=0," in line and "<" in line:
            poly, interval = line.split(r"=0,\quad ")
            lo, key, hi = interval.split("<")
            a, b = mp.mpf(lo), mp.mpf(hi)
            f = expression(poly)
            root = mp.findroot(lambda x: f({key: x}), (a, b))
            assert a < root < b and abs(f({key: root})) < mp.mpf("1e-100"), row["id"]
            env[key] = root
            continue
        if line.startswith(r"|\rho|="):
            if "h" in env:
                env["H"] = abs(env["h"])
            rate = expression(line.split("=")[1].replace("|h|", "H"))(env)
            assert abs(rate/row["rho"] - 1) < 1.e-13, row["id"]
            continue
        line = line.replace(r"\begin{aligned}", "").replace(r"\end{aligned}", "")
        line = line.replace("\\\\", "").replace("&", "").strip()
        for part in re.split(r",\\q?quad\s*", line):
            if part == "C>0" or part.endswith("_{-1}=0"):
                continue
            key, rhs = part.split("=")
            value = expression(rhs)
            if key.startswith(r"\frac"):
                assert abs(expression(key)(env) - value(env)) < mp.mpf("1e-100"), row["id"]
            elif key == "C^2":
                env["C"] = mp.sqrt(value(env))
            elif key in ("U_n", "R_n", "P(n)"):
                varying["p" if key == "P(n)" else key] = value
            else:
                env[key] = value(env)
    if "p_0" in env:
        coeffs = [env["p_" + str(i)] for i in range(3, -1, -1)]
        varying["p"] = lambda e: mp.polyval(coeffs, e["n"])
    return env, varying


def check(row):
    env, varying = parameters(row)
    lhs, rhs = row["eq"].removeprefix(r"\sum_{n=0}^{\infty}").split("=")
    term, target = expression(lhs), expression(rhs)(env)
    boundary = row.get("boundary", False)
    count = 3600 if boundary else 16 + math.ceil(-92/math.log10(row["rho"]))
    total, tail = mp.zero, []
    for n in range(count):
        env["n"] = n
        for name, formula in varying.items():
            if name in ("U_n", "R_n"):
                env[name[0] + "_{n-1}"] = env.get(name, 0)
            env[name] = formula(env)
        total += term(env)
        if boundary and n >= count - 180:
            tail.append(total)
    if boundary:
        # Accelerate the sequence of partial sums only for the three oscillatory cases.
        total = mp.shanks(tail)[-1][-1]
    error = abs(total/target - 1)
    assert error < mp.mpf("1e-50"), (row["id"], error)
    return error


if __name__ == "__main__":
    mp.dps = 142
    text = (Path(__file__).resolve().parents[1] / "atlas.js").read_text(encoding="utf8")
    data = json.loads(text.removeprefix("window.ATLAS=").strip().removesuffix(";"))
    rows = [r for f in data if f["id"] in FAMILIES for r in f["items"]]
    ivg = [r for f in data if f["id"] == "SIV" for r in f["items"] if "ivg" in r]
    assert len(ivg) == 18
    rows.extend(ivg)
    pairs = [r for f in data for r in f["items"] if "pairing" in r]
    sun = (Path(__file__).resolve().parents[1] / "sun.js").read_text(encoding="utf8")
    records = json.loads(sun.split("=", 1)[1].strip().removesuffix(";"))["records"]
    alternatives = [r["entry"]["trinomial"] for r in records if "trinomial" in r.get("entry", {})]
    assert len(pairs) == 40 and len(alternatives) == 7
    rows.extend(pairs + alternatives)
    for boundary in (False, True):
        errors = [check(r) for r in rows if bool(r.get("boundary")) == boundary]
        print(len(errors), "boundary" if boundary else "direct", "checks. Largest relative residual",
              mp.nstr(max(errors), 6))
