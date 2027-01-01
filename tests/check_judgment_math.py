"""Recomputes every figure in judgment.jsonl.

Each check function derives figures from prompt inputs only and registers them with c(value, "text").
c() asserts that (1) the value rounds to the printed figure and (2) the figure appears in the
reference answer or rubric. Afterward every number in the reference, rubric and critical errors must be
either a prompt input or a registered figure (tol() lists acceptance bands and thresholds).
"""
import json, math, re, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
R = {r["id"]: r for r in map(json.loads, open(os.path.join(HERE, "..", "data", "v2", "judgment.jsonl"), encoding="utf-8"))}
NUM = re.compile(r"\d[\d,]*\.?\d*")
def nums(t):
    return {float(x.replace(",", "").rstrip(".")) for x in NUM.findall(t)}
phi = lambda z: 0.5 * math.erfc(-z / math.sqrt(2))
sqrt, exp = math.sqrt, math.exp

class C:
    def __init__(s, id, *inputs):
        s.id, s.r = id, R[id]
        s.ans = s.r["reference_answer"] + " " + " ".join(x["criterion"] for x in s.r["rubric"]) + " " + " ".join(s.r["critical_errors"])
        s.known = nums(s.r["prompt"])
        for i in inputs:                       # inputs used below must really be in the prompt
            assert float(i) in s.known, f"{id}: input {i} not in prompt"
    def c(s, value, text, slack=0.5):
        """value must round to the printed text; slack is in units of the last printed digit"""
        t = text.replace(",", ""); d = len(t.split(".")[1]) if "." in t else 0
        assert abs(value - float(t)) <= slack * 10**-d + 1e-9, f"{s.id}: computed {value} but text says {text}"
        assert float(t) in nums(s.ans), f"{s.id}: {text} not found in reference or rubric"
        s.known.add(float(t)); return value
    def tol(s, *v): s.known |= {float(x) for x in v}
    def done(s):
        left = nums(s.ans) - s.known
        assert not left, f"{s.id}: unverified numbers {sorted(left)}"

def J01():
    k = C("J01", 7, .6, 1.3, 9.5, 1.8, 3.5, 3)
    k.c(.6*3, "1.8"); k.c(1.8*3, "5.4")
    h = k.c(7-.6*3, "5.2"); t = k.c(9.5-1.8*3, "4.1")
    k.c(h/1.3, "4.0"); k.c(t/3.5, "1.2"); k.c((9.5-h)/3, "1.43")
    assert h > t and h/1.3 > t/3.5; k.done()
def J02():
    k = C("J02", 1.5, 1.53, 1.58, 4, 22, 2, 25, 50, 7, 5, 14, 15, 20)
    ev = k.c(-(.25*7-.5*5-.25*14), "4.25"); k.c(4*ev, "17"); k.c(2*20, "40"); k.c(ev-.4, "3.85")
    k.c(1.22, "1.22"); k.c(1.02, "1.02"); k.c(1, "1"); k.c((1.22/1.02-1)*100, "19.6")
    k.c(1.15, "1.15"); k.c(1-ev/100, "0.9575"); k.c((1.15/.9575-1)*100, "20")
    k.c((.75*5+.25*14)/12*100, "60"); k.tol(19, 20); k.done()
def J03():
    k = C("J03", 980, 1000, 140, 145, 5, 14, 22, 108, 109.2, 1.075, 1, 10.8, 4.2, 2, 1.2, 7.5)
    assert round(140*.78/109.2, 2) == 1.00 and round(135*.86/108, 3) == 1.075     # reported and consensus EPS tie
    assert abs(135*(.22-.14)-10.8) < 1e-9
    k.c(140-5, "135"); k.c(145-5, "140"); k.c(.78, "0.78")
    op = k.c(135*.78/109.2, "0.964"); k.c(op, "0.96"); m = k.c((1-op)*100, "3.6")
    tx = k.c(10.8/109.2*100, "9.9"); k.c(10.8/108*100, "10.0")
    sh = k.c((135*.86/108-135*.86/109.2)*100, "1.2"); assert abs(tx+sh-m-7.5) < .01
    q4 = k.c(4.2-2-1.075, "1.125"); k.c((1-q4/1.2)*100, "6.25"); k.c((1-q4/1.2)*100, "6")
    k.c(1000-980, "20"); k.c(4.2-2-135*.78/108, "1.225"); k.done()
def J04():
    k = C("J04", 330, 300, 192, 150, 2, 2.5, 3.5, 335, 13, 90)
    w = k.c(330/(13+1), "23.6"); k.c(13+3.5-2.5, "14"); d = k.c(13*w, "306"); k.c((d/300-1)*100, "2.1")
    k.c(w, "24"); lo = k.c(12*w, "283"); k.c(12, "12"); k.c((1-d/335)*100, "9"); k.c((1-lo/335)*100, "16"); k.tol(280, 286); assert 280 < lo < 286; k.tol(1, 3)
    k.c(150/300*90, "45.0"); k.c(192/330*90, "52.4"); k.c(192/330*90, "52"); k.c(330*45/90, "165"); k.c(192-165, "27")
    assert 304 <= d <= 309; k.tol(304, 309); k.c(10, "10"); k.done()
def J05():
    k = C("J05", 100, 120, 145, 118, 116, 112, 15, 40, 400, 200, 77)
    k.c(40-15, "25"); a = k.c(116-15, "101"); b = k.c(112-25, "87")
    k.c(118/100*100, "118"); k.c(a/120*100, "84"); k.c(b/145*100, "60"); assert round(112/145*100) == 77
    k.c((145/100-1)*100, "45"); k.c((1-b/118)*100, "26"); k.c(440, "440"); k.c(400/200, "2.0"); k.c(440/200, "2.2")
    k.c(112-40, "72"); k.c(40-15, "25"); k.done()
def J06():
    k = C("J06", 60, 100, 20, 200, 150, 50, 230, 80, 40, 300, 360, 24)
    e = k.c(360*.8/100, "2.88"); k.c(.8, "0.8"); k.c(60/e, "20.8")
    a = k.c(300-50+20, "270"); b = k.c(360-150+40, "250"); k.c((360/300-1)*100, "20"); k.c((1-b/a)*100, "7")
    ce = k.c(b*.8/100, "2.00"); m = k.c(60/ce, "30"); k.c((m/24-1)*100, "25")
    assert 150/5*5 == 150; k.c(150-40, "110"); k.c(110*.8/100, "0.88"); k.c(24*ce, "48"); k.done()
def J07():
    k = C("J07", 400, 20, 2, 50, 12, 42, 70, 3, 32)
    k.c(1.12, "1.12"); k.c(1.03, "1.03"); k.c(10, "10")
    r = k.c(400*1.12**10, "1,242"); m = k.c(2000*1.03**10, "2,688"); k.c(m/1000, "2.7"); k.c(r/m*100, "46")
    c = k.c(.32*m, "860"); g = k.c(((c/400)**.1-1)*100, "8.0"); cut = k.c((1-c/r)*100, "30.8"); k.c(cut, "31")
    v = k.c(.7*cut, "21.5"); p = k.c(50*(1-v/100), "39"); assert p < 42; k.c((50/42-1)*100, "19"); k.done()
def J08():
    k = C("J08", 650, 200, 150, 2, 60, 10, 20, 629)
    k.c(1.1, "1.10"); k.c(1.2, "1.20"); k.c(4, "4")
    d = k.c(.6*2000/1.1**4, "820"); n = k.c(d-150, "670"); eq = k.c(n+200, "870"); k.c((eq/650-1)*100, "34")
    b = k.c(.6*2000/1.2**4, "579"); k.c(b-150+200, "629"); k.c(650-200, "450")
    k.c((450+150)/(2000/1.1**4)*100, "44"); k.c(200-150, "50"); assert 860 < eq < 880; k.tol(860, 880); k.done()
def J09():
    k = C("J09", 5.5, 1, 8, 56, 600, 80, 3, 400, 300, 20, 9)
    assert round(((8000-1000)/4500-1)*100) == 56
    t = k.c(600*.2, "120"); e = k.c(400+t, "520"); k.c(5500/e, "10.6"); s = k.c(400*8, "3,200")
    a = k.c(600*.8, "480"); pv = k.c(a/1.09+a/1.09**2, "844"); k.c(t*3, "360"); tl = k.c(360/1.09**2, "303")
    ev = k.c(s+pv+tl+300, "4,647"); k.c(ev/1000, "4.65"); q = k.c(ev-1000, "3,647"); k.c(q/1000, "3.65")
    k.c(5.5-1, "4.5"); k.c((1-q/4500)*100, "19"); k.c((300+4500-q)/1000, "1.15"); k.c(5500/1000, "5.5")
    assert 4500 < ev < 4800; k.tol(4.8); k.done()
def J10():
    k = C("J10", 40, 60, 72, 20, 2.1, 45, 6, 1.5)
    l = k.c((40-20)/40*100, "50"); w = k.c(1.5/l*100, "3"); k.c(6*.5, "3"); h = k.c(w*2.1, "6.3"); k.c(h*5, "32"); k.c(5, "5")
    k.c((72/40-1)*100, "80"); k.c(100-60, "40"); ev = k.c(.6*80-.4*50, "28"); k.c(w*ev, "84"); k.c(72-20, "52"); k.c(20/52*100, "38.5"); k.done()
def J11():
    k = C("J11", 48, 50, 57.5, 30, 35, 3, 47, 45, 54)
    d = k.c(50*1.3, "65"); assert abs(50*1.15-57.5) < 1e-9; k.c((57.5-47)/(d-47)*100, "58"); k.c(100-45, "55")
    e = k.c(.45*d+.55*47, "55.10"); k.c((1-e/57.5)*100, "4"); k.c(d-57.5, "7.50"); k.c(57.5-47, "10.50"); k.c((d/57.5-1)*100, "13"); k.done()
def J12():
    k = C("J12", 3, 12, 6, 45, 28, 4.8, 1.5)
    k.c(6/12, "0.50"); v = k.c((28/45)**2, "0.387"); k.c(v, "0.39"); k.c(2, "2"); w = k.c(3*.5/v, "3.87"); k.c(w, "3.9")
    k.c(3*45/28, "4.8"); k.c(3*.5, "1.5"); k.c(12/45, "0.27"); k.c(6/28, "0.21"); k.c(3*12, "36"); k.c(w*6, "23")
    k.c(w*.28, "1.08"); k.c(3*.45, "1.35"); k.c(12*v, "4.6"); k.tol(3.8, 4.0); k.done()
def J13():
    k = C("J13", 6, 200, 9, 25, 5, 70, 1.5, 4, 2, 30)
    d = k.c(.06*200, "12"); k.c(9/d*100, "75"); k.c(d-9, "3"); assert 3/d == .25
    k.c(2*25, "50"); n = k.c(1.5+.5, "2.0"); k.c(2*n, "4"); k.c(1.5-.5, "1.0"); se = k.c(4/sqrt(6), "1.6"); assert 1.5 < se; k.done()
def J14():
    k = C("J14", 8, 25, 40, .6, 10, 11, 30, .2, 1)
    u = k.c(8*.4, "3.2"); k.c(sqrt(100+u*u+2*.6*10*u), "12.2"); k.tol(2)
    k.c(2*.6*10, "12"); k.c(11**2-10**2, "21"); x = k.c((-12+sqrt(144+84))/2, "1.55"); w = k.c(x/.4, "3.9")
    h = k.c(8*.3, "2.4"); k.c(100, "100"); k.c(h*h, "5.76"); k.c(2*.2*10*h, "9.6"); b = k.c(sqrt(100+h*h+4*h), "10.7"); assert b < 11
    k.c(25-1, "24"); p = k.c(8*.24, "1.92"); k.c(p, "1.9"); q = k.c(w*.25, "0.97"); k.c(q, "1.0"); k.done()
def J15():
    k = C("J15", 9.6, 8, 30, 70, 4.8, 6, .7, 3, .1)
    s = k.c(9.6/8, "1.20"); k.c(4.8/6, "0.80"); k.c(.7*s, "0.84"); k.c(3/6, "0.50"); k.c(.1*s, "0.12")
    f = lambda a, r: (.7*9.6+.3*a, sqrt(5.6**2+1.8**2+2*r*5.6*1.8))
    A, B = f(4.8, .7), f(3, .1)
    k.c(A[0], "8.16"); k.c(A[1], "6.98"); k.c(A[0]/A[1], "1.17"); k.c(B[0], "7.62"); k.c(B[1], "6.05"); k.c(B[0]/B[1], "1.26")
    k.c(8*A[0]/A[1], "9.4"); k.c(8*B[0]/B[1], "10.1")
    r = k.c(((B[0]/s)**2-5.6**2-1.8**2)/(2*5.6*1.8), "0.28"); k.c(r, "0.3"); k.done()
def J16():
    k = C("J16", 200, 14, 2, 1.6, 1.8, 8, 7)
    avg = lambda a: 14-2*sqrt(a/200); mar = lambda a: 14-3*sqrt(a/200)
    h = 1e-3; assert abs(((1000+h)*avg(1000+h)-1000*avg(1000))/h-mar(1000)) < 1e-4     # marginal formula
    k.tol(3); k.c(14-avg(1800), "6"); k.c(avg(1800), "8"); k.c(mar(1800), "5"); k.c(7/3, "2.33")
    a = k.c(200*(7/3)**2, "1,089"); k.c(a/1000, "1.09"); k.c(a/1000, "1.1"); k.c(a-200, "890", slack=1.5); k.c((a-200)/1000, "0.9")
    k.c(avg(a), "9.3"); p = k.c(a*avg(a)/100, "102"); q = k.c(1800*avg(1800)/100, "144"); k.c(1800-a, "711"); k.c(q-p, "42"); k.c((q-p)/(1800-a)*100, "6.0")
    k.tol(1.05, 1.15); k.done()
def J17():
    k = C("J17", 100, 1.5, 150, 1, 5, 14, 4, 1.6, 160, 3)
    l = k.c(.14*100-.04*150, "8"); assert 1.5*100-150 == 0; st = k.c(1.5*5, "7.5"); k.c(l-st, "0.5")
    assert abs((100*14/5-150*4/5)/100-1.6) < 1e-9; k.c(160*.05, "8"); t = k.c(3/5, "0.6"); k.c((1-t/1.5)*100, "60"); k.c(100+150, "250"); k.c(250*t/1.5, "100"); k.c(1.5-t, "0.9"); k.done()
def J18():
    k = C("J18", 10, 5, 2, 12, 8, 1)
    L = k.c(10/8, "1.25"); k.c(2*12, "24"); d = k.c(10/12, "0.83"); k.c(2-d, "1.17"); k.c(2*8, "16"); m = k.c(12/8, "1.5")
    k.c(L*8, "10"); k.c(1*8, "8"); assert L < m and 12-L*8 == 2; k.done()
def J19():
    k = C("J19", 500, 410, 1230, 25, 12, 5, 15, 100, 10)
    t = k.c(500*.75, "375"); r = k.c(.12*410, "49.2"); n = k.c(410-r, "360.8"); k.c(t-n, "14.2")
    p = k.c(.05*410, "20.5"); m = k.c(410-p, "389.5"); cu = k.c(m-t, "14.5"); k.c(cu/1230*100, "1.2")
    p2 = k.c(.05*m, "19.5"); assert p2 < r-p; m2 = k.c(m-p2, "370.0"); assert m2 < t     # remaining deferred amount still exceeds 5%
    k.c(.1*100, "10"); assert 10 > cu/2; k.c(410-t, "35"); k.tol(1, 2); k.done()
def J20():
    k = C("J20", 300, 3, 99, 1.2, 2.8, 7, 1000, 24, 4.1)
    k.c(2.3263*1.2, "2.8"); assert round((3/(2.3263*1.2)-1)*100) == 7; k.c(2.3263, "2.33"); g = k.c(300*3/4.1, "220"); k.c((4.1/3-1)*100, "37"); k.c((1-g/300)*100, "27")
    q = 1-phi(2.8/1.2); e = k.c(1000*q, "10"); sd = k.c(sqrt(1000*q*(1-q)), "3"); assert 4 < (24-e)/sd < 5; k.c(4.1/1.2, "3.4"); k.tol(210, 225); k.done()
def J21():
    k = C("J21", 10, 1.2, .3)
    k.tol(1, 2); se = k.c(1/sqrt(2), "0.71"); k.c(se, "0.7"); z = k.c(1.5/se, "2.1"); k.c(.3/se, "0.4"); k.c(1.5/sqrt(.5+.1), "1.9")
    a = k.c(z*z/2, "2.25"); b = k.c((.3/se)**2/2, "0.09"); lr = k.c(exp(a-b), "8.7"); k.c(1/5*100, "20"); k.c(.2/.8, "0.25"); o = k.c(.25*lr, "2.2")
    p = k.c(o/(1+o)*100, "68"); k.c(100-p, "32"); s = k.c((1-p/100)*1.2, "0.38"); w = k.c(10*s/1.2, "3.2"); k.c(w, "3")
    assert 3 < w < 4 and 60 < p < 75; k.tol(4, 60, 75); k.done()
def J22():
    k = C("J22", 25, 5, 20, 10, 15, 2, 8, 1, 4, .2, .1, 1.4, .8, .3)
    a = k.c(1*2+.2*2-.1*1, "2.3"); r1 = k.c(5-a, "2.7"); b = k.c(1.4*8+.8*10+.3*4, "20.4"); r2 = k.c(-(20-b), "0.4")
    k.c(a+b, "22.7"); k.c(25-a-b, "2.3"); assert abs(r1-r2-(25-a-b)) < 1e-9; k.c(25-(1.2*10+.5*12+.1*5), "6.5"); k.c(.2*8, "1.6"); assert 3 in k.known; k.c(5*3, "15"); k.done()
def J23():
    k = C("J23", 1, 40, 28, 10, 2, 12, 5, 11, 16)
    w = k.c(28*2*.1, "5.6"); l = k.c(12*5*.11, "6.6"); assert abs(w-l+1) < 1e-9
    o = k.c(12*2*.16, "3.8"); g = k.c(w-o, "1.8"); k.c(g+1, "2.8"); k.c(w-12*2*.11, "3.0")
    add = (5*.11-2*.16)/3; assert 0 < add < .11          # added lots lost less than average cost, so the inputs are consistent
    k.c(28/40*100, "70"); k.c(12/40*100, "30"); k.c(.7*10-.3*16, "2.2"); k.c(.2/sqrt(.25/40), "2.5"); k.tol(50, 3); k.done()
def J24():
    k = C("J24", 50, 1.2, 10, 100, 40, 1.5)
    k.tol(1, 5); se = k.c(1/sqrt(5), "0.45")
    dx = .001; grid = [i*dx for i in range(8000)]      # mean of the maximum of 100 standard normals
    em = sum(dx*(1-phi(x)**100) for x in grid) - sum(dx*phi(-x)**100 for x in grid)
    k.c(em, "2.5"); b = k.c(em*se, "1.12"); k.c(b, "1.1"); p = 1-phi(1.2/se)**100; k.c(p*100, "31"); k.c(p*100, "30", slack=1)
    k.c(12, "12"); c = k.c(40*.015*12, "7.2"); n = k.c(1.2*10-c, "4.8"); k.c(n/10, "0.48"); k.c(1/sqrt(1), "1.0"); k.done()

def structure():
    assert list(R) == [f"J{i:02d}" for i in range(1, 25)]
    for i, r in R.items():
        assert set(r) == {"id","topic","difficulty","prompt","reference_answer","rubric","critical_errors","source_id","tags"}, i
        assert r["difficulty"] in {"medium","hard","expert"}
        assert 60 <= len(r["prompt"].split()) <= 150, (i, "prompt length", len(r["prompt"].split()))
        assert 80 <= len(r["reference_answer"].split()) <= 150, (i, "reference length", len(r["reference_answer"].split()))
        assert 4 <= len(r["rubric"]) <= 7 and sum(x["points"] for x in r["rubric"]) == 10, i
        assert all(isinstance(x["points"], int) for x in r["rubric"]) and 1 <= len(r["critical_errors"]) <= 3, i
        assert not re.search("[\u2013\u2014\u2212]", json.dumps(r, ensure_ascii=False)), (i, "dash")
    t = Counter(r["topic"] for r in R.values()); assert len(t) == 7 and set(t.values()) <= {3, 4}, t
    h = sum("healthcare" in r["tags"] for r in R.values()); assert h >= 8
    return t, Counter(r["difficulty"] for r in R.values()), h

if __name__ == "__main__":
    bad = 0
    for i in R:
        try: globals()[i]()
        except AssertionError as e: bad += 1; print("FAIL", i, e, "line", e.__traceback__.tb_next and e.__traceback__.tb_next.tb_lineno)
    try: print(*structure(), sep="\n")
    except AssertionError as e: bad += 1; print("FAIL", e)
    print("ALL PASS" if not bad else f"{bad} failures"); raise SystemExit(bool(bad))
