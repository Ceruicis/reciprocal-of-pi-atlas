"""Compare the displayed Sun series with the four registers and supplements.

Run from the repository root with Python 3.10+, SymPy and python-flint.
The readers below reuse the Python definitions in the bundled proof notes.
"""
from collections import Counter
from math import comb
from pathlib import Path
import json
import math
import re

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
NOTES = ROOT / "notes"


def data(name):
    text = (ROOT / name).read_text(encoding="utf8")
    return json.loads(text.split("=", 1)[1].strip().removesuffix(";"))


def snippet(name):
    text = (NOTES / ("sun_" + name + "_zh.md")).read_text(encoding="utf8")
    return text.split(chr(96) * 3 + "python")[1].split(chr(96) * 3)[0]


def references():
    env = {}
    exec(snippet("public_1pi_checks").split("def mfloat")[0], env)
    rows = env["readrows"](NOTES)
    # Conjugation and normalization are specified independently of the site.
    table = snippet("irrational_check")
    duals = snippet("irrational_duals")
    params = dict(S=sp, r=sp.sqrt, T=sp.Rational)
    exec("def get16()" + table.split("def get16()")[1].split("scale=")[0], params)
    exec(re.search("^ds=.*", table, re.M)[0], params)
    exec(duals.split("for tag,d,row in others()")[0], params)
    for tag, _, (s, m, a, b, c) in params["others"]():
        rows.append(("", tag, "U"+str(s), [], str(m), [str(a), str(b)], str(c), "", "", 0, "1"))
    for kernel, x, m, p, c, h in (
        ("I", ["1", "16"], "-256", ["26", "5"], "16", "1/(n+1)"),
        ("I", ["8", "-2"], "256", ["2", "-1"], "4*(sqrt(8+6*sqrt(2))-4*2**(1/4))", "1/(n+1)"),
        ("IT", [], "260", ["48", "11"], "39*sqrt(65)/8", "1"),
        ("H2", [], "1048576", ["168", "76", "14", "1"], "80/3", "1"),
    ):
        rows.append(("", "", kernel, x, m, p, c, "", "", 0, h))
    assert len(rows) == 494
    return rows, env["num"], env["norm"]


def expand(row, tex):
    """Substitute the printed parameters before reading a TeX arithmetic expression."""
    defs = dict(s.split("=", 1) for s in row.get("defs", []) if "=" in s)
    for _ in range(4):
        new = re.sub(r"\\[a-z]+|p_\d|P\(n\)|[a-z]",
                     lambda m: "(" + defs[m[0]] + ")" if m[0] in defs else m[0], tex)
        if tex == new:
            return tex.replace(r"\left", "").replace(r"\right", "")
        tex = new
    raise ValueError(tex)


def kernel_tex(k, x):
    """Check the outer factors and the arguments of the inner finite sums."""
    c = r"\binom{2n}{n}"
    if k in ("cU", "cV", "cY", "cZ"):
        s, half = sp.Rational(1, int(x[0])), sp.Rational(1, 2)
        a, b = {"cU": (s, s), "cV": (half, s), "cY": (s/2, half-s/2), "cZ": (s/2, half+s/2)}[k]
        return f"D_n({a},{b})"
    if k in ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "Z", "be"):
        if k == "VIII":
            return f"T_n({x[0]},1)T_n({x[1]},{x[2]})^2"
        if k == "IX":
            return c + f"T_n({x[0]},{x[1]})T_n({x[2]},{x[3]})"
        outer = {"I": c+"^2", "II": c+r"\binom{3n}{n}", "III": c+r"\binom{4n}{2n}",
                 "VI": "", "VII": c, "be": r"\beta_n", "Z": "Z_n"}
        prefix = outer[{"IV": "I", "V": "II"}.get(k, k)]
        index = {"IV": "{2n}", "V": "{3n}"}.get(k, "n")
        return prefix + "T_" + index + "(" + ",".join(x) + ")" + {"VI": "^3", "VII": "^2"}.get(k, "")
    if not x:
        return {"IT": c+"a_n^*", "o": "a_n", "Y": "f_n^{(4)}", "Do": "D_n",
                "Cf": c+"F_n", "t": "t_n", "A3": "A_n"}[k]
    term = {"A": "A_n(X)", "B": "Z_n(X)", "D": "D_n(X)", "f+": "f_n^+(X)", "f-": "f_n^-(X)",
            "F": "F_n(X)", "P": "p_n(X)", "C": "A_n(X,1)", "W": "W_n(X)", "S": "S_n(1,X)",
            "g": "g_n(X)", "Db": "a_n(1/X)"}[k]
    return ("" if k in ("W", "S", "Db") else c) + term.replace("X", x[0])


def same(a, b, label):
    assert sp.simplify(a-b) == 0, (label, a, b)


def check_new(no, r, ref, num):
    _, _, k, x, m, p, c, _, _, _, h = ref
    var = sp.Symbol("n")
    w = sp.Poly.from_list(list(map(sp.sympify, p)), var).as_expr()*sp.sympify(h)
    parse = lambda s: num(expand(r, s))
    if k == "H2":
        assert r["eq"] == (r"\sum_{n=0}^{\infty}\frac{\binom{2n}{n}^7}{2^{20n}}" + "\n" + r"R(n)=\frac{80}{3\pi}")
        assert r["defs"] == ["R(n)=P(n)(16H_{2n}^{(2)}-5H_n^{(2)})+8(6n+1)"]
        return
    if k == "G12":
        assert (r["A"], r["B"], r["q"], r["P"], r["C"]) == ("1/2,1/2,1/2,1/2,1/2", "5/6,7/6", "-1/27", "1,10,28", "3")
        return
    if k.startswith("U"):
        d = int(k[1])
        assert r["A"] == f"1/{d},1/2,{d-1}/{d}" and not r["B"]
        scale = {3: 108, 4: 256, 6: 1728}[d]
        same(parse(r["argument"])*sp.sympify(m), scale, no)
        same(parse(r["weight"]), w, no)
        rhs = r["rhs"]
    else:
        lhs, rhs = r["eq"].rsplit("=", 1)
        weight, kernel, power = lhs.removeprefix(r"\sum_{n=0}^{\infty}").splitlines()
        assert kernel == kernel_tex(k, x), (no, kernel)
        assert power.endswith("^n")
        same(parse(power[:-2])*sp.sympify(m), 1, no)
        same(parse(weight), w, no)
        a, b = sp.fraction(sp.cancel(w))
        assert (sp.degree(a, var), sp.degree(b, var)) == (r["degree"], r.get("denDegree", 0)), no
    same(parse(rhs)*sp.pi, sp.sympify(c), no)

def check_shared(no, record, ref):
    expected = {118: "SC06", 119: "SC02", 124: "SC11", 320: "SC05", 399: "DC060",
                400: "DC134", 420: "CY3-05", 461: "CY4-06", 465: "WN-R",
                479: "CY3-04", 483: "CY4-05"}
    for lo, hi, code in [(250, 273, "ZT"), (274, 285, "FT"), (286, 297, "GT"),
                         (298, 298, "BT"), (299, 303, "WN")]:
        if lo <= no <= hi:
            expected[no] = code + str(no - lo + 1).zfill(2)
    old_id = expected.get(no, ref[1].split("]")[0][1:])
    assert record["id"] == old_id, (no, old_id)
    # Four radical expressions have different parameters in the cyclic table.
    if no in (420, 461, 479, 483):
        a, b = map(sp.sympify, ref[5])
        if no in (420, 479):
            h = (-1+(1 if no == 420 else -1)*sp.sqrt(13))/3
            d = 15*(22-27*h)/2
            q, c0, c1 = (3/d)**3, 34-35*h, 6*(124-135*h)
            value = (-2 if no == 420 else 1)*d/sp.sqrt(3*(1-3/d))
            scale = 1728
        else:
            h = (-1 if no == 461 else 1)*sp.sqrt(6)/3
            d = 12*(336*h+275)
            q, c0, c1 = (4/d)**2, 3*(2151*h+1742)/5, 168*(156*h+127)
            value = (-3 if no == 461 else 1)*d/sp.sqrt(1-4/d)
            scale = 256
        same(q*sp.sympify(ref[4]), scale, no)
        same(a*c0, b*c1, no)
        ratio = value*a/(sp.sympify(ref[6])*c1)
        same(ratio**2, 1, no)
        assert ratio.evalf(45) > 0


def check_supplement(no, row):
    """Direct, high precision checks of the additional 28 values."""
    import mpmath as mp
    mp.mp.dps = 105
    val = lambda s: mp.mpf(str(sp.N(sp.sympify(s), 105)))
    _, _, kernel, x, m, coeff, c, *_ = row
    a, b = map(val, coeff[:2])
    step = 1/val(m)
    total, power = mp.mpf(0), mp.mpf(1)
    for j in range(350):
        cn = comb(2*j, j)
        weight = a*j+b
        if kernel == "U3":
            u = cn**2*comb(3*j, j)
        elif kernel == "U4":
            u = cn**2*comb(4*j, 2*j)
        elif kernel == "U6":
            u = cn*comb(3*j, j)*comb(6*j, 3*j)
        elif kernel == "I":
            t, y = map(int, x)
            u = cn**2*sum(comb(j, 2*k)*comb(2*k, k)*t**(j-2*k)*y**k for k in range(j//2+1))
            weight /= j+1
        elif kernel == "IT":
            if j == 0:
                terms = []
            tn = sum(comb(j, 2*k)*comb(2*k, k)*16**k for k in range(j//2+1))
            terms.append((-1)**j * cn * tn)
            u = cn*sum(comb(j, k)*v for k, v in enumerate(terms))
        else:
            assert kernel == "H2"
            h2 = lambda n: mp.fsum(mp.mpf(1)/(k*k) for k in range(1, n+1))
            u = cn**7
            weight = (168*j**3+76*j**2+14*j+1)*(16*h2(2*j)-5*h2(j))+8*(6*j+1)
        total += u*power*weight
        power *= step
    assert abs(total*mp.pi/val(c)-1) < mp.mpf("1e-68"), no


def main():
    old = {r["id"]: r for f in data("atlas.js") for r in f["items"]}
    rows, num, norm = references()
    collection = data("sun.js")
    counts = Counter()
    for i, (pub, ref) in enumerate(zip(collection["records"], rows), 1):
        assert pub["no"] == i
        if "entry" in pub:
            row = pub["entry"]
            check_new(i, row, ref, num)
            counts["new"] += 1
        else:
            row = old[pub["id"]]
            check_shared(i, pub, ref)
            counts["linked"] += 1
        k = ref[2]
        if k in ("IT", "H2", "o"):
            growth = {"IT": 140, "H2": 4**7, "o": 24+8*math.sqrt(10)}[k]
        else:
            growth = norm(k, ref[3])
        rate = growth/abs(float(sp.N(sp.sympify(ref[4]), 50)))
        assert math.isclose(rate, row["rho"], rel_tol=1e-11), (i, rate, row["rho"])
        if i > 466:
            check_supplement(i, ref)
    assert counts == {"new": 368, "linked": 126}, counts
    print("368 new series, 126 linked IDs, 494 convergence rates, 28 supplemental sums")


if __name__ == "__main__":
    main()
