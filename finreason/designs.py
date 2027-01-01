"""Problem designs for the computed track.

Each design draws round inputs, states them in the prompt, and computes the
answer from those stated inputs only. Each also computes the number a reader
gets by making one specific mistake. Those become diagnostic wrong answers.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from random import Random
from typing import Callable

COMPANIES = [
    "Larkin Therapeutics", "Ostrava Biosciences", "Fennimore Medical", "Calder Diagnostics",
    "Brightwater Pharma", "Ridgeline Health", "Tamsin Genetics", "Holloway Devices",
    "Quillan Oncology", "Marlowe Surgical", "Penhurst Labs", "Strand Biologics",
]


@dataclass
class Draft:
    prompt: str
    answer: float
    unit: str
    decimals: int
    steps: list[str]
    traps: list[tuple[str, float]]
    tolerance: float = 0.0
    meta: dict = field(default_factory=dict)


@dataclass
class Design:
    key: str
    topic: str
    difficulty: str
    skill: str
    fn: Callable[[Random], Draft]


DESIGNS: list[Design] = []


def design(key: str, topic: str, difficulty: str, skill: str):
    def wrap(fn):
        DESIGNS.append(Design(key, topic, difficulty, skill, fn))
        return fn
    return wrap


def name(r: Random) -> str:
    return r.choice(COMPANIES)


# ---------------------------------------------------------------- earnings

@design("core_revenue_surprise", "earnings", "medium", "Strip one-time items before calling a beat")
def core_revenue_surprise(r):
    c, product, partner = name(r), r.randrange(60, 90), r.randrange(2, 6)
    milestone, rebate = r.choice([8, 10, 12, 15]), r.choice([4, 5, 6])
    cons = product + partner - rebate + r.choice([-3, -2, 1, 2, 3])
    total = product + partner + milestone
    core = product - rebate + partner
    ans = (core / cons - 1) * 100
    return Draft(
        f"{c} reports quarterly revenue of ${total}M against consensus of ${cons}M. Product sales were ${product}M. "
        f"The filing says they include a ${rebate}M favorable adjustment to rebates booked in earlier periods. Partner "
        f"revenue was ${partner + milestone}M and includes a one-time ${milestone}M milestone payment. Consensus "
        "excluded both items. What was the revenue surprise on a like-for-like basis?",
        ans, "%", 1,
        [f"Core product sales: {product} - {rebate} = {product - rebate}", f"Core partner revenue: {partner}",
         f"Core total: {core}", f"{core} / {cons} - 1 = {ans:.1f}%"],
        [("used the headline revenue", (total / cons - 1) * 100),
         ("removed the milestone but kept the rebate adjustment", ((total - milestone) / cons - 1) * 100),
         ("removed the rebate adjustment but kept the milestone", ((total - rebate) / cons - 1) * 100)])


@design("tax_driven_beat", "earnings", "medium", "Separate a tax-rate beat from an operating beat")
def tax_driven_beat(r):
    c, pre, sh = name(r), r.randrange(200, 420, 10), r.choice([80, 100, 125, 160])
    guide, actual = r.choice([21, 22, 23, 24]), r.choice([12, 13, 14, 15])
    cons = round(pre * (1 - guide / 100) / sh + r.choice([-0.04, -0.03, 0.03, 0.05]), 2)
    at_guide, rep = pre * (1 - guide / 100) / sh, pre * (1 - actual / 100) / sh
    return Draft(
        f"{c} earned ${pre}M before tax on {sh}M diluted shares. Its tax rate was {actual}%, against guidance of {guide}%. "
        f"Consensus EPS was ${cons:.2f} and assumed the guided rate. By how much did EPS beat or miss consensus at the "
        "guided tax rate?",
        at_guide - cons, "$ per share", 3,
        [f"EPS at guided rate: {pre} x (1 - {guide}%) / {sh} = {at_guide:.3f}", f"Less consensus {cons:.2f}"],
        [("used the reported tax rate", rep - cons),
         ("reported the tax benefit as the surprise", rep - at_guide),
         ("reversed the sign", cons - at_guide)], 0.006)


@design("buyback_eps_growth", "earnings", "medium", "Separate buyback EPS growth from profit growth")
def buyback_eps_growth(r):
    c, ni0, g = name(r), r.randrange(200, 500, 20), r.choice([2, 3, 4, 5])
    sh0, cut = r.choice([100, 120, 150, 200]), r.choice([6, 8, 10])
    ni1, sh1 = ni0 * (1 + g / 100), sh0 * (1 - cut / 100)
    eps_g = (ni1 / sh1) / (ni0 / sh0) * 100 - 100
    share = (eps_g - g) / eps_g * 100
    return Draft(
        f"{c}'s net income rose from ${ni0}M to ${ni1:.1f}M. Average diluted shares fell from {sh0}M to {sh1:.1f}M. "
        "What percentage of EPS growth came from the lower share count, defined as EPS growth minus net income growth, "
        "divided by EPS growth?",
        share, "%", 0,
        [f"Net income growth: {g}%", f"EPS growth: {eps_g:.2f}%", f"({eps_g:.2f} - {g}) / {eps_g:.2f} = {share:.0f}%"],
        [("used the percentage cut in shares as the contribution", cut / eps_g * 100),
         ("reported the share from profit growth", g / eps_g * 100),
         ("reported EPS growth", eps_g)], 1.0)


@design("channel_stocking", "earnings", "hard", "Convert shipments into end demand")
def channel_stocking(r):
    c, weeks0, add = name(r), r.choice([2, 3]), r.choice([1, 1.5, 2])
    demand, price = r.randrange(2000, 4200, 100), r.choice([900, 1200, 1500, 1800])
    weeks1 = weeks0 + add
    ship = demand * 13 + demand * add
    rev, core = ship * price / 1e6, demand * 13 * price / 1e6
    return Draft(
        f"{c} sells one drug through wholesalers at a net price of ${price:,} a unit. It shipped {ship:,.0f} units in a "
        f"13-week quarter. Wholesaler stock rose from {weeks0} to {weeks1:g} weeks of end demand, and weekly end demand "
        "was constant. Opening and closing stock are both measured at that demand. What was the quarter's revenue on an "
        "end-demand basis?",
        core, "$M", 1,
        [f"Shipments = 13 weeks of demand + {add:g} weeks of stock = {13 + add:g} weeks",
         f"Weekly demand: {ship:,.0f} / {13 + add:g} = {demand:,}", f"{demand:,} x 13 x ${price:,} = ${core:.1f}M"],
        [("used reported shipments", rev),
         ("took the added weeks out of 13 rather than out of total shipments", rev * (13 - add) / 13),
         ("subtracted all closing stock", rev - demand * weeks1 * price / 1e6)], 0.15)


@design("implied_q4", "earnings", "medium", "Back out the quarter that guidance implies")
def implied_q4(r):
    c = name(r)
    q = [r.randrange(90, 120), r.randrange(100, 130), r.randrange(110, 140)]
    q4_last = r.randrange(112, 138)
    g = r.choice([-6, -4, -3, 2, 3, 5])
    mid = sum(q) + round(q4_last * (1 + g / 100))
    lo, hi = mid - 3, mid + 3
    imp = mid - sum(q)
    ans = (imp / q4_last - 1) * 100
    return Draft(
        f"{c} reported revenue of ${q[0]}M, ${q[1]}M and ${q[2]}M for the first three quarters. It raised full-year guidance "
        f"to ${lo}M-${hi}M. Fourth-quarter revenue last year was ${q4_last}M. What year-over-year growth does the midpoint "
        "imply for the fourth quarter?",
        ans, "%", 1,
        [f"Year to date: {sum(q)}", f"Midpoint: {mid}; implied Q4: {imp}", f"{imp} / {q4_last} - 1 = {ans:.1f}%"],
        [("used the top of the range", ((hi - sum(q)) / q4_last - 1) * 100),
         ("compared with the third quarter", (imp / q[2] - 1) * 100),
         ("used the bottom of the range", ((lo - sum(q)) / q4_last - 1) * 100)])


@design("organic_growth", "earnings", "medium", "Remove currency and acquisitions from growth")
def organic_growth(r):
    c, base = name(r), r.randrange(400, 900, 20)
    org, acq, fx = r.choice([2, 3, 4, 5]), r.choice([20, 30, 40]), r.choice([-16, -12, 12, 16])
    now = base * (1 + org / 100) + acq + fx
    word = "added" if fx > 0 else "reduced revenue by"
    return Draft(
        f"{c}'s revenue was ${now:.0f}M, up from ${base}M a year earlier. A business bought this year contributed ${acq}M. "
        f"Currency moves {word} ${abs(fx)}M. What was organic constant-currency growth?",
        (round(now) - acq - fx) / base * 100 - 100, "%", 1,
        [f"Organic revenue: {now:.0f} - {acq} - ({fx}) = {round(now) - acq - fx}", f"Divide by {base}"],
        [("used reported growth", (round(now) / base - 1) * 100),
         ("adjusted for currency with the wrong sign", ((round(now) - acq + fx) / base - 1) * 100),
         ("removed the acquisition only", ((round(now) - acq) / base - 1) * 100)])


# -------------------------------------------------------------- accounting

@design("dso_change", "accounting", "medium", "Measure receivable days on quarterly sales")
def dso_change(r):
    c, s0, g = name(r), r.randrange(200, 400, 20), r.choice([5, 8, 10])
    d0, d1 = r.choice([45, 50, 55]), r.choice([62, 66, 70])
    s1 = s0 * (1 + g / 100)
    ar0, ar1 = round(s0 * d0 / 90), round(s1 * d1 / 90)
    a = ar1 / s1 * 90 - ar0 / s0 * 90
    return Draft(
        f"{c}'s quarterly sales rose from ${s0}M to ${s1:.0f}M. Receivables rose from ${ar0}M to ${ar1}M. Using period-end "
        "receivables and a 90-day quarter, by how many days did days sales outstanding increase?",
        ar1 / round(s1) * 90 - ar0 / s0 * 90, "days", 1,
        [f"Before: {ar0} / {s0} x 90 = {ar0 / s0 * 90:.1f}", f"After: {ar1} / {s1:.0f} x 90 = {ar1 / round(s1) * 90:.1f}"],
        [("used 365 days on quarterly sales", a * 365 / 90),
         ("reported the percentage growth in receivables", (ar1 / ar0 - 1) * 100),
         ("held sales at the earlier level", (ar1 - ar0) / s0 * 90)], 0.3)


@design("capitalized_software", "accounting", "hard", "Undo capitalized development cost")
def capitalized_software(r):
    c, rev = name(r), r.randrange(300, 700, 20)
    ebit = round(rev * r.choice([0.14, 0.16, 0.18, 0.20]))
    cap, am = r.choice([24, 28, 32, 36]), r.choice([8, 10, 12])
    a = (ebit - cap + am) / rev * 100
    return Draft(
        f"{c} reports operating profit of ${ebit}M on revenue of ${rev}M. During the year it capitalized ${cap}M of software "
        f"development cost and recorded ${am}M of amortization on amounts capitalized before. A peer expenses all such cost. "
        "What is the operating margin on the peer's basis?",
        a, "%", 1,
        [f"Expense this year's cost: {ebit} - {cap}", f"Add back amortization: + {am}", f"Divide by {rev} = {a:.1f}%"],
        [("used the reported margin", ebit / rev * 100),
         ("did not add back amortization", (ebit - cap) / rev * 100),
         ("added the capitalized cost", (ebit + cap - am) / rev * 100)])


@design("factored_receivables", "accounting", "hard", "Remove receivable sales from operating cash flow")
def factored_receivables(r):
    c, ni = name(r), r.randrange(120, 260, 10)
    cfo = ni + r.choice([10, 20, 30])
    prev, now = r.choice([20, 30, 40]), r.choice([75, 90, 110])
    a = (cfo - (now - prev)) / ni * 100
    return Draft(
        f"{c} reports net income of ${ni}M and operating cash flow of ${cfo}M. It sells receivables to a bank. The balance "
        f"sold and still uncollected was ${prev}M at the start of the year and ${now}M at the end. Treating the program as "
        "borrowing, what was operating cash flow as a percentage of net income?",
        a, "%", 0,
        [f"Cash added by the program: {now} - {prev} = {now - prev}", f"({cfo} - {now - prev}) / {ni} = {a:.0f}%"],
        [("used reported cash flow", cfo / ni * 100),
         ("removed the whole closing balance", (cfo - now) / ni * 100),
         ("added the increase", (cfo + now - prev) / ni * 100)], 1.0)


@design("reserve_release", "accounting", "medium", "Find margin without a reserve release")
def reserve_release(r):
    c, rev, gm0 = name(r), r.randrange(300, 600, 20), r.choice([58, 60, 62])
    rel = r.choice([6, 8, 9, 12])
    gp = round(rev * (gm0 + r.choice([-1.2, -0.7, 0.5, 0.9])) / 100) + rel
    gp0r = gm0
    a = ((gp - rel) / rev * 100 - gp0r) * 100
    return Draft(
        f"{c}'s gross profit was ${gp}M on revenue of ${rev}M. Gross margin was {gm0:.1f}% a year ago, with no reserve changes. "
        f"Cost of sales this year was reduced by a ${rel}M release of an inventory reserve. By how many basis points did "
        "gross margin change without the release?",
        a, "bps", 0,
        [f"Gross profit without release: {gp - rel}", f"Margin: {(gp - rel) / rev * 100:.2f}%", f"Less {gm0:.1f}%"],
        [("used the reported margin", (gp / rev * 100 - gp0r) * 100),
         ("added the release again", ((gp + rel) / rev * 100 - gp0r) * 100),
         ("reported the release as the change", rel / rev * 1e4)], 3)


@design("sbc_fcf_yield", "accounting", "medium", "Charge stock compensation and leases to free cash flow")
def sbc_fcf_yield(r):
    c, cfo = name(r), r.randrange(300, 600, 20)
    capex, sbc, cap = r.choice([40, 50, 60]), r.choice([90, 110, 130]), r.randrange(6000, 12000, 500)
    a = (cfo - capex - sbc) / cap * 100
    return Draft(
        f"{c} has a market value of ${cap:,}M. Operating cash flow was ${cfo}M after adding back ${sbc}M of stock compensation. "
        f"Capital spending was ${capex}M. The company spends ${sbc}M a year on buybacks just to hold the share count flat. What "
        "is the free cash flow yield after treating stock compensation as a cash cost?",
        a, "%", 2,
        [f"{cfo} - {capex} - {sbc} = {cfo - capex - sbc}", f"Divide by {cap:,} = {a:.2f}%"],
        [("ignored stock compensation", (cfo - capex) / cap * 100),
         ("charged it twice, as compensation and as buybacks", (cfo - capex - 2 * sbc) / cap * 100),
         ("did not subtract capital spending", (cfo - sbc) / cap * 100)], 0.02)


@design("billings_growth", "accounting", "medium", "Use billings to see past deferred revenue")
def billings_growth(r):
    c, r0 = name(r), r.randrange(200, 360, 20)
    r1 = round(r0 * r.choice([1.15, 1.18, 1.2]))
    d0, d1, d2 = r.choice([60, 70]), r.choice([90, 100, 110]), r.choice([92, 98, 104])
    b0, b1 = r0 + d1 - d0, r1 + d2 - d1
    return Draft(
        f"{c} sells annual subscriptions. Revenue rose from ${r0}M to ${r1}M. Deferred revenue was ${d0}M, ${d1}M and ${d2}M at "
        "the last three year-ends, oldest first. What was growth in billings, defined as revenue plus the change in deferred "
        "revenue?",
        (b1 / b0 - 1) * 100, "%", 1,
        [f"Prior billings: {r0} + ({d1} - {d0}) = {b0}", f"Current billings: {r1} + ({d2} - {d1}) = {b1}"],
        [("used revenue growth", (r1 / r0 - 1) * 100),
         ("added the full deferred balance", ((r1 + d2) / (r0 + d1) - 1) * 100),
         ("subtracted the change in deferred revenue", ((r1 - d2 + d1) / (r0 - d1 + d0) - 1) * 100)])


# --------------------------------------------------------------- valuation

@design("rnpv_single_asset", "valuation", "hard", "Apply success odds only to what depends on success")
def rnpv_single_asset(r):
    c, peak = name(r), r.randrange(600, 1500, 100)
    p, t, cost, k = r.choice([45, 50, 55, 60]), r.choice([2, 3]), r.choice([60, 80, 100]), r.choice([10, 12])
    a = -cost + p / 100 * peak / (1 + k / 100) ** t
    return Draft(
        f"{c} is about to start a Phase 3 trial that costs ${cost}M, paid today. Results come in {t} years. With a {p}% "
        f"chance of success, the drug would then be worth ${peak}M at that date. Otherwise it is worth nothing. At a {k}% "
        "discount rate, what is the program worth today?",
        a, "$M", 0,
        [f"{p}% x {peak} = {p / 100 * peak:.0f}", f"Discount {t} years at {k}%", f"Subtract the certain trial cost of {cost}"],
        [("applied the success odds to the trial cost too", p / 100 * (peak / (1 + k / 100) ** t - cost)),
         ("did not apply the success odds", peak / (1 + k / 100) ** t - cost),
         ("did not discount", p / 100 * peak - cost)], 1.0)


@design("implied_growth", "valuation", "hard", "Solve for the growth the price implies")
def implied_growth(r):
    c, fcf = name(r), r.randrange(200, 500, 20)
    w, g = r.choice([8, 9, 10]), r.choice([3, 3.5, 4, 4.5, 5])
    ev = round(fcf * (1 + g / 100) / ((w - g) / 100), -1)
    a = (ev * w / 100 - fcf) / (ev + fcf) * 100
    return Draft(
        f"{c} has an enterprise value of ${ev:,.0f}M. Free cash flow over the last twelve months was ${fcf}M. At a {w}% cost of "
        "capital, what constant perpetual growth rate does the price imply, with next year's cash flow being the first one "
        "received?",
        a, "%", 2,
        ["EV = FCF x (1 + g) / (WACC - g)", "g = (EV x WACC - FCF) / (EV + FCF)", f"= {a:.2f}%"],
        [("treated trailing cash flow as next year's", w - fcf / ev * 100),
         ("reported the cash flow yield", fcf / ev * 100),
         ("added the yield to the cost of capital", w + fcf / ev * 100)], 0.06)


@design("wacc_market_weights", "valuation", "medium", "Weight capital at market value and tax the debt")
def wacc_market_weights(r):
    c, px, sh = name(r), r.choice([40, 50, 60]), r.choice([100, 120, 150])
    be, d = r.choice([1500, 2000]), r.choice([1500, 2000, 2500])
    ke, kd, t = r.choice([10, 11, 12]), r.choice([5, 6, 7]), r.choice([21, 25])
    e = px * sh

    def w(eq, tax=True):
        return (eq * ke + d * kd * (1 - t / 100 if tax else 1)) / (eq + d)
    return Draft(
        f"{c} has {sh}M shares at ${px}, book equity of ${be:,}M and debt of ${d:,}M that trades at par. Cost of equity is {ke}%, "
        f"the yield on its debt is {kd}% and the tax rate is {t}%. What is its after-tax weighted average cost of capital?",
        w(e), "%", 2,
        [f"Market equity: {sh} x {px} = {e:,}", f"After-tax debt cost: {kd * (1 - t / 100):.2f}%", f"WACC = {w(e):.2f}%"],
        [("used book equity weights", w(be)), ("did not tax-adjust the debt cost", w(e, False)),
         ("averaged the two costs equally", (ke + kd * (1 - t / 100)) / 2)], 0.03)


@design("treasury_stock_method", "valuation", "hard", "Dilute with the treasury stock method")
def treasury_stock_method(r):
    c, sh = name(r), r.choice([80, 100, 120])
    ev, net = r.randrange(3000, 6000, 200), r.choice([200, 300, 400])
    opt, k, px = r.choice([10, 12, 15]), r.choice([15, 20]), r.choice([35, 40, 45])
    eq = ev + net
    new = opt * (1 - k / px)
    return Draft(
        f"You value {c}'s operations at ${ev:,}M. It has net cash of ${net}M, {sh}M basic shares and {opt}M vested options with an "
        f"average exercise price of ${k}. The stock trades at ${px}. Using the treasury stock method at the current price, what is "
        "your value per share?",
        eq / (sh + new), "$", 2,
        [f"Equity value: {eq:,}", f"Net new shares: {opt} x (1 - {k}/{px}) = {new:.2f}M", f"{eq:,} / {sh + new:.2f}"],
        [("used basic shares", eq / sh), ("counted every option as a share", eq / (sh + opt)),
         ("subtracted net cash", (ev - net) / (sh + new))], 0.06)


@design("patent_cliff", "valuation", "hard", "Value cash flows that end")
def patent_cliff(r):
    c, cf, n, k = name(r), r.randrange(200, 500, 20), r.choice([6, 7, 8]), r.choice([9, 10, 11])
    tail = r.choice([10, 15, 20])
    i = k / 100
    ann = cf * (1 - (1 + i) ** -n) / i
    per = cf * tail / 100 / i / (1 + i) ** n
    return Draft(
        f"{c}'s only drug produces ${cf}M of free cash flow a year, flat, received at year-end. Its patent expires right after the "
        f"payment in year {n}. Assume for simplicity that cash flow from year {n + 1} on is {tail}% of today's level, forever. At a {k}% "
        "discount rate, what is the drug worth today?",
        ann + per, "$M", 0,
        [f"{n}-year annuity: {ann:.0f}", f"Tail perpetuity discounted {n} years: {per:.0f}", f"Total: {ann + per:.0f}"],
        [("valued it as a perpetuity at today's level", cf / i), ("ignored the tail", ann),
         ("did not discount the tail", ann + cf * tail / 100 / i)], 2)


@design("roic_terminal", "valuation", "expert", "Charge terminal growth with the reinvestment it needs")
def roic_terminal(r):
    c, nopat = name(r), r.randrange(300, 700, 50)
    g, roic, w = r.choice([3, 4]), r.choice([12, 15, 16, 20]), r.choice([8, 9, 10])
    a = nopat * (1 - g / roic) / ((w - g) / 100)
    return Draft(
        f"In the first year after your forecast, {c} earns ${nopat}M of after-tax operating profit. You assume {g}% growth forever "
        f"and a {roic}% return on new capital. The cost of capital is {w}%. What is terminal value at the start of that year, "
        "after the reinvestment needed to support the growth?",
        a, "$M", 0,
        [f"Reinvestment rate: {g}/{roic} = {g / roic * 100:.1f}%", f"Free cash flow: {nopat * (1 - g / roic):.1f}",
         f"Divide by {w - g}%"],
        [("assumed growth needs no reinvestment", nopat / ((w - g) / 100)),
         ("grew the first-year cash flow again", a * (1 + g / 100)),
         ("subtracted growth rather than the reinvestment rate", nopat * (1 - g / 100) / ((w - g) / 100))], 3)


@design("peak_sales", "valuation", "medium", "Build peak sales from patients to net price")
def peak_sales(r):
    c, pts = name(r), r.choice([60, 80, 120, 150])
    dx, elig, share = r.choice([60, 70, 80]), r.choice([40, 50]), r.choice([20, 25, 30])
    price, gtn, comp = r.choice([40, 60, 80]), r.choice([25, 30, 35]), r.choice([70, 75, 80])
    full = pts * dx * elig * share / 1e6 * price * (1 - gtn / 100) * comp / 100
    a = full
    return Draft(
        f"{c} is developing a drug for a disease with {pts},000 US patients. {dx}% are diagnosed, {elig}% of those are eligible and "
        f"you expect {share}% of eligible patients to use it at peak. List price is ${price},000 a year, rebates and discounts take "
        f"{gtn}% and patients take {comp}% of their doses. What are peak US net sales?",
        a, "$M", 0,
        [f"Treated patients: {pts * 1000 * dx * elig * share / 1e6:,.0f}", f"Net price after discounts: {price * (1 - gtn / 100):.1f}K",
         f"Times {comp}% of doses taken = {a:.0f}"],
        [("used list price", a / (1 - gtn / 100)), ("ignored missed doses", a / (comp / 100)),
         ("applied the share to all diagnosed patients", a / (elig / 100))], 1.0)


# ---------------------------------------------------------------- catalyst

@design("implied_probability", "catalyst", "medium", "Read approval odds from the price")
def implied_probability(r):
    c, px = name(r), r.randrange(30, 60)
    up, dn = px + r.choice([14, 18, 22]), px - r.choice([14, 18, 20])
    a = (px - dn) / (up - dn) * 100
    return Draft(
        f"{c} trades at ${px} the day before an FDA decision. You expect ${up} on approval and ${dn} on rejection. Ignoring risk "
        "premium and time value, what approval probability does the price imply?",
        a, "%", 0, [f"({px} - {dn}) / ({up} - {dn}) = {a:.0f}%"],
        [("gave the odds of rejection", 100 - a), ("divided by the upside only", min((px - dn) / (up) * 100, 99)),
         ("used the ratio of downside to current price", (px - dn) / px * 100)], 1.0)


@design("event_vol", "catalyst", "expert", "Separate event variance from ordinary variance")
def event_vol(r):
    c, days, iv, base = name(r), r.choice([10, 15, 20, 21]), r.choice([110, 120, 130, 140]), r.choice([45, 50, 55])
    tot = (iv / 100) ** 2 * days / 252
    b = (base / 100) ** 2 * (days - 1) / 252
    a = math.sqrt(tot - b) * 100
    return Draft(
        f"Options on {c} expire in {days} trading days and price in {iv}% annualized volatility. One of those days is a trial "
        f"readout. You estimate {base}% annualized volatility on each of the other days. Assuming independent daily returns and 252 "
        "trading days, what one-day standard deviation does the market imply for the readout?",
        a, "%", 1,
        [f"Total variance: {iv}%^2 x {days}/252 = {tot:.4f}", f"Less ordinary variance over {days - 1} days: {b:.4f}", "Square root"],
        [("subtracted volatilities instead of variances", iv * math.sqrt(days / 252) - base * math.sqrt((days - 1) / 252)),
         ("used the total move to expiry", math.sqrt(tot) * 100),
         ("scaled the option volatility to one day", iv / math.sqrt(252))], 0.3)


@design("conditional_phases", "catalyst", "medium", "Use the odds that remain after good news")
def conditional_phases(r):
    c, p2, p3, pa = name(r), r.choice([30, 35, 40]), r.choice([55, 60, 65]), r.choice([85, 90])
    val = r.randrange(800, 2000, 100)
    before, after = p2 * p3 * pa / 1e4, p3 * pa / 1e2
    return Draft(
        f"{c} has one drug in Phase 2. Typical success rates are {p2}% for Phase 2, {p3}% for Phase 3 and {pa}% for approval, each "
        f"given success in the step before. The drug is worth ${val}M today if approval were certain. Ignoring remaining costs, by "
        "how much should its value rise if Phase 2 succeeds?",
        (after - before) / 100 * val, "$M", 0,
        [f"Before: {before:.1f}% x {val} = {before / 100 * val:.0f}", f"After: {after:.1f}% x {val} = {after / 100 * val:.0f}"],
        [("gave the value after success, not the change", after / 100 * val),
         ("used the Phase 2 success rate as the change", p2 / 100 * val),
         ("valued the drug as if approved", (100 - before) / 100 * val)], 2)


@design("merger_spread", "catalyst", "hard", "Turn a merger spread into deal odds")
def merger_spread(r):
    c, offer = name(r), r.randrange(50, 90, 2)
    px, brk = offer - r.choice([3, 4, 5]), offer - r.choice([20, 24, 28])
    rf, m = r.choice([4, 5]), r.choice([4, 6, 8])
    fwd = px * (1 + rf / 100 * m / 12)
    a = (fwd - brk) / (offer - brk) * 100
    return Draft(
        f"{c} has agreed to be bought for ${offer} a share in cash. It trades at ${px}. The deal should close in {m} months and "
        f"pays no dividends before then. If it fails, you expect ${brk} at that date. With a simple annual risk-free rate of {rf}%, "
        "what closing probability makes the expected return equal the risk-free rate?",
        a, "%", 1,
        [f"Required value at close: {fwd:.2f}", f"({fwd:.2f} - {brk}) / ({offer} - {brk}) = {a:.1f}%"],
        [("ignored the time value of money", (px - brk) / (offer - brk) * 100),
         ("gave the probability of failure", 100 - a),
         ("charged a full year of interest", (px * (1 + rf / 100) - brk) / (offer - brk) * 100)], 0.25)


@design("bayes_interim", "catalyst", "expert", "Update success odds after a noisy interim signal")
def bayes_interim(r):
    c, prior, tp, fp = name(r), r.choice([30, 35, 40, 45]), r.choice([90, 95]), r.choice([45, 50, 55, 60])
    a = prior * tp / (prior * tp + (100 - prior) * fp) * 100
    return Draft(
        f"You give {c}'s Phase 3 trial a {prior}% chance of success. An independent committee just recommended continuing after an "
        f"interim look. Trials that go on to succeed get that recommendation {tp}% of the time. Trials that go on to fail get it "
        f"{fp}% of the time. What is the chance of success now?",
        a, "%", 0,
        [f"Succeed and continue: {prior * tp / 1e2:.1f}%", f"Fail and continue: {(100 - prior) * fp / 1e2:.1f}%", f"= {a:.0f}%"],
        [("used the recommendation rate as the answer", tp), ("did not update", prior),
         ("multiplied prior and rate without normalizing", prior * tp / 100)], 1.0)


@design("expected_return_position", "catalyst", "medium", "Weigh odds against asymmetric payoffs")
def expected_return_position(r):
    c, p, up, dn = name(r), r.choice([60, 65, 70, 75]), r.choice([20, 25, 30]), r.choice([45, 50, 55, 60])
    a = p / 100 * up - (1 - p / 100) * dn
    return Draft(
        f"{c} faces an FDA decision. You see a {p}% chance of approval. The stock should rise {up}% on approval and fall {dn}% on "
        "rejection. What is the expected return of a long position through the decision?",
        a, "%", 1, [f"{p}% x {up}% - {100 - p}% x {dn}% = {a:.1f}%"],
        [("weighted the upside only", p / 100 * up), ("used a 50/50 split", (up - dn) / 2),
         ("flipped the two probabilities", (1 - p / 100) * up - p / 100 * dn)], 0.1)


# --------------------------------------------------------------- portfolio

@design("event_position_size", "portfolio", "medium", "Size to the loss limit, not to conviction")
def event_position_size(r):
    c, nav, lim = name(r), r.randrange(200, 800, 50), r.choice([1, 1.25, 1.5])
    dn, prop = r.choice([50, 60, 65]), r.choice([4, 5])
    px = r.choice([20, 25, 40, 50])
    while (nav * lim * 1000) % (dn * px) > 1e-9:
        nav, dn, px = r.randrange(200, 800, 50), r.choice([50, 60, 65]), r.choice([20, 25, 40, 50])
    a = nav * lim / 100 / (dn / 100) / px
    return Draft(
        f"Your ${nav}M fund may lose at most {lim:g}% of net assets on any single event. {c} trades at ${px} and would fall {dn}% "
        f"if its trial fails. Your analyst proposes a {prop}% position. How many shares can you hold into the readout at most?",
        a, "million shares", 3,
        [f"Loss budget: {nav * lim / 100:.2f}M", f"Largest position: {nav * lim / 100 / (dn / 100):.2f}M", f"Divide by ${px}"],
        [("used the analyst's position", nav * prop / 100 / px),
         ("treated the loss budget as the position size", nav * lim / 100 / px),
         ("sized to the amount left after the fall", nav * lim / 100 / (1 - dn / 100) / px)], 0.003)


@design("beta_adjusted_net", "portfolio", "medium", "Measure net exposure in beta terms")
def beta_adjusted_net(r):
    nav = r.choice([400, 500, 800])
    L, S = r.choice([90, 100, 110]), r.choice([80, 85, 95])
    bl, bs = r.choice([1.2, 1.3, 1.4]), r.choice([0.7, 0.8, 0.9])
    a = L * bl - S * bs
    return Draft(
        f"A ${nav}M long/short fund is {L}% long with an average beta of {bl} and {S}% short with an average beta of {bs}. What is its "
        "beta-adjusted net exposure as a percentage of net assets?",
        a, "%", 1, [f"{L}% x {bl} - {S}% x {bs} = {a:.1f}%"],
        [("used dollar net exposure", L - S), ("applied the average beta to dollar net", (L - S) * (bl + bs) / 2),
         ("added the short exposure", L * bl + S * bs)], 0.1)


@design("idio_share", "portfolio", "hard", "Split risk in variance, not volatility")
def idio_share(r):
    tot, fac = r.choice([(10, 6), (13, 5), (10, 8), (15, 9), (8, 5), (12, 7)])
    a = (1 - fac ** 2 / tot ** 2) * 100
    return Draft(
        f"A risk model puts a long/short book's annual volatility at {tot}%. Common factors alone account for volatility of {fac}%, and "
        "stock-specific returns are uncorrelated with the factors. What share of total variance is stock-specific?",
        a, "%", 0, [f"Factor share: {fac}^2 / {tot}^2 = {fac ** 2 / tot ** 2 * 100:.1f}%", f"Remainder: {a:.0f}%"],
        [("took the ratio of volatilities", (1 - fac / tot) * 100), ("gave the factor share", 100 - a),
         ("compared stock-specific volatility with total", math.sqrt(tot ** 2 - fac ** 2) / tot * 100)], 1.0)


@design("vol_parity", "portfolio", "hard", "Equalize risk, not dollars")
def vol_parity(r):
    tot, v1, v2 = r.choice([10, 12, 15, 20]), r.choice([20, 24, 25]), r.choice([50, 60, 75])
    a = tot * (1 / v1) / (1 / v1 + 1 / v2)
    return Draft(
        f"You have ${tot}M to split between two uncorrelated longs: a large device company with {v1}% stock-specific volatility and a "
        f"biotech with {v2}%. You want each to contribute the same stock-specific risk. How much goes into the device company?",
        a, "$M", 2, [f"Weights are proportional to 1/{v1} and 1/{v2}", f"{tot} x {a / tot:.4f} = {a:.2f}"],
        [("split the dollars equally", tot / 2), ("weighted by volatility instead of its inverse", tot - a),
         ("used inverse variance", tot * (1 / v1 ** 2) / (1 / v1 ** 2 + 1 / v2 ** 2))], 0.05)


@design("min_var_hedge", "portfolio", "hard", "Size a hedge from correlation and volatility")
def min_var_hedge(r):
    c, pos = name(r), r.choice([20, 25, 30, 40])
    vs, ve, rho = r.choice([40, 45, 50]), r.choice([20, 25]), r.choice([0.4, 0.5, 0.6])
    h = rho * vs / ve
    return Draft(
        f"You are long ${pos}M of {c}, which has {vs}% volatility. You will short a biotech ETF with {ve}% volatility and a {rho} "
        "correlation to the stock. What dollar short in the ETF minimizes the variance of the pair?",
        pos * h, "$M", 1, [f"Hedge ratio: {rho} x {vs}/{ve} = {h:.2f}", f"{pos} x {h:.2f} = {pos * h:.1f}"],
        [("shorted the same dollar amount", pos), ("used correlation as the hedge ratio", pos * rho),
         ("used the volatility ratio without correlation", pos * vs / ve)], 0.1)


@design("half_kelly", "portfolio", "expert", "Apply Kelly to a loss below 100%")
def half_kelly(r):
    c, p, up, dn = name(r), r.choice([60, 65, 70]), r.choice([40, 50, 60]), r.choice([40, 50])
    a = (p / 100 / (dn / 100) - (1 - p / 100) / (up / 100)) * 100 / 2
    return Draft(
        f"A trade in {c} has a {p}% chance of gaining {up}% and a {100 - p}% chance of losing {dn}%. You want half the "
        "growth-optimal (Kelly) position, and leverage is allowed. What percentage of capital should you commit?",
        a, "%", 1,
        ["Kelly fraction = p / loss - (1 - p) / gain", f"= {p / 100}/{dn / 100} - {1 - p / 100:.2f}/{up / 100} = {2 * a:.1f}%", "Halve it"],
        [("used the full Kelly fraction", 2 * a),
         ("treated the loss as the whole stake", (p / 100 - (1 - p / 100) / (up / dn)) * 50),
         ("used expected return as the size", (p * up - (100 - p) * dn) / 100)], 0.3)


# -------------------------------------------------------------------- risk

@design("days_to_exit", "risk", "medium", "Use recent volume and the trading cap")
def days_to_exit(r):
    c, days = name(r), r.choice([20, 24, 25, 30, 32, 36, 40, 45])
    v3, v2w, cap = r.choice([8, 10, 12]), r.choice([4, 5, 6]), r.choice([15, 20, 25])
    pos = round(v2w * cap / 100 * days, 2)
    a = pos / (v2w * cap / 100)
    return Draft(
        f"You hold ${pos:g}M of {c}. Average daily volume was ${v3}M over three months but ${v2w}M over the last two weeks, and you expect "
        f"the lower level to last. Your desk will not exceed {cap}% of daily volume. How many trading days would a full exit take?",
        a, "days", 0, [f"Daily capacity: {v2w} x {cap}% = {v2w * cap / 100:.2f}M", f"{pos:g} / {v2w * cap / 100:.2f} = {a:.0f}"],
        [("used three-month volume", pos / (v3 * cap / 100)), ("assumed all of the volume", pos / v2w),
         ("used the volume left for others", pos / (v2w * (1 - cap / 100)))], 0.5)


@design("drawdown_recovery", "risk", "medium", "Compute the gain needed to recover")
def drawdown_recovery(r):
    a1, a2 = r.choice([10, 12, 15]), r.choice([8, 10, 14])
    v = (1 - a1 / 100) * (1 - a2 / 100)
    a = (1 / v - 1) * 100
    return Draft(
        f"A fund loses {a1}% in one quarter and {a2}% in the next. What return does it need from there to get back to its starting value?",
        a, "%", 1, [f"Value left: {v:.4f}", f"1 / {v:.4f} - 1 = {a:.1f}%"],
        [("added the two losses", a1 + a2), ("gave the combined loss", (1 - v) * 100),
         ("recovered from the sum of the losses", (1 / (1 - (a1 + a2) / 100) - 1) * 100)], 0.1)


@design("short_breakeven", "risk", "hard", "Charge borrow and dividends to a short")
def short_breakeven(r):
    c, px, m = name(r), r.choice([40, 50, 60, 80]), r.choice([6, 9])
    fee, div, reb = r.choice([12, 18, 24]), r.choice([0.25, 0.3, 0.4]), r.choice([3, 4])
    n = m // 3
    a = px - px * fee / 100 * m / 12 - div * n + px * reb / 100 * m / 12
    return Draft(
        f"You short {c} at ${px} and plan to hold for {m} months. The borrow fee is {fee}% a year and you earn {reb}% a year on the "
        f"sale proceeds, both on the initial price with simple interest. The stock pays ${div:.2f} a quarter and goes ex-dividend "
        f"{n} times while you hold it. At what share price do you break even?",
        a, "$", 2,
        [f"Borrow cost: {px * fee / 100 * m / 12:.2f}", f"Dividends owed: {div * n:.2f}", f"Interest earned: {px * reb / 100 * m / 12:.2f}"],
        [("ignored all carrying costs", float(px)), ("charged a full year of fees", px - px * fee / 100 - div * n + px * reb / 100),
         ("ignored dividends owed", a + div * n)], 0.03)


@design("two_asset_vol", "risk", "hard", "Combine a long and a short with correlation")
def two_asset_vol(r):
    wl, ws = r.choice([10, 12]), r.choice([8, 10])
    vl, vs, rho = r.choice([40, 45, 50]), r.choice([35, 40]), r.choice([0.3, 0.5, 0.6])
    var = (wl * vl) ** 2 + (ws * vs) ** 2 - 2 * rho * wl * vl * ws * vs
    a = math.sqrt(var) / 100
    return Draft(
        f"A book is long {wl}% of net assets in a stock with {vl}% volatility and short {ws}% in a stock with {vs}% volatility. Their "
        f"correlation is {rho}. What is the annual volatility of the pair, as a percentage of net assets?",
        a, "%", 2,
        [f"Long risk {wl * vl / 100:.2f}%, short risk {ws * vs / 100:.2f}%", "Subtract the covariance term because one side is short", f"= {a:.2f}%"],
        [("added the covariance as if both were long", math.sqrt((wl * vl) ** 2 + (ws * vs) ** 2 + 2 * rho * wl * vl * ws * vs) / 100),
         ("ignored correlation", math.sqrt((wl * vl) ** 2 + (ws * vs) ** 2) / 100),
         ("netted the two risks", abs(wl * vl - ws * vs) / 100)], 0.03)


@design("redemption_liquidity", "risk", "hard", "Meet redemptions without changing the mix")
def redemption_liquidity(r):
    nav, red = r.choice([300, 400, 500]), r.choice([20, 25, 30])
    liq, ill = r.choice([60, 65, 70]), 0
    ill = 100 - liq
    a = ill / 100 * nav / (nav * (1 - red / 100)) * 100
    return Draft(
        f"A ${nav}M fund holds {liq}% in liquid stocks and {ill}% in small caps that cannot be sold this quarter. Investors redeem {red}% "
        "of net assets, all paid from liquid stocks. What share of the remaining fund is in the illiquid names?",
        a, "%", 1, [f"Illiquid: {ill / 100 * nav:.0f}M", f"Remaining fund: {nav * (1 - red / 100):.0f}M", f"= {a:.1f}%"],
        [("assumed the mix does not change", float(ill)), ("added the redemption to the illiquid share", float(ill + red)),
         ("divided by liquid stocks left", ill / (liq - red) * 100)], 0.1)


# ------------------------------------------------------------- attribution

@design("brinson_selection", "attribution", "hard", "Separate stock selection from sector allocation")
def brinson_selection(r):
    wp, wb = r.choice([40, 45, 50]), r.choice([25, 30])
    rp, rb = r.choice([6, 7, 13, 14]), r.choice([9, 10, 11])
    tot = r.choice([4, 5])
    alloc = (wp - wb) / 100 * (rb - tot) * 100
    sel = wp / 100 * (rp - rb) * 100
    return Draft(
        f"Your fund held {wp}% in healthcare against {wb}% in the benchmark. Your healthcare stocks returned {rp}%, the benchmark's "
        f"returned {rb}% and the total benchmark returned {tot}%. What was your healthcare stock selection effect, using your portfolio "
        "weight so that interaction is included?",
        sel, "bps", 0, [f"{wp}% x ({rp}% - {rb}%) = {sel:.0f} bps", f"Allocation is separate: {alloc:.0f} bps"],
        [("gave the allocation effect", alloc), ("combined allocation and selection", alloc + sel),
         ("used the benchmark weight", wb / 100 * (rp - rb) * 100)], 1)


@design("years_to_significance", "attribution", "hard", "Judge how much history a claim needs")
def years_to_significance(r):
    al, te, t = r.choice([3, 4, 5]), r.choice([8, 10, 12]), 2
    a = (t * te / al) ** 2
    return Draft(
        f"A manager earns {al}% a year over the benchmark with {te}% tracking error. Assuming independent yearly returns and a stable "
        f"edge, how many years of history would give a t-statistic of {t}?",
        a, "years", 1, [f"Information ratio: {al}/{te} = {al / te:.3f}", f"({t} / {al / te:.3f})^2 = {a:.1f}"],
        [("did not square the ratio", t * te / al), ("used a t-statistic of 1", (te / al) ** 2),
         ("doubled the squared ratio", 2 * (te / al) ** 2)], 0.2)


@design("hit_rate_expectancy", "attribution", "medium", "Combine hit rate with win and loss size")
def hit_rate_expectancy(r):
    h, w, lo = r.choice([44, 46, 48, 54, 56]), r.choice([10, 12, 14]), r.choice([8, 9, 13])
    n = r.choice([50, 100, 150, 200])
    size = r.choice([1, 2])
    a = (h * w - (100 - h) * lo) / 100 * size / 100 * n * 100
    return Draft(
        f"A manager made {n} trades, each {size}% of capital. {h}% made money, gaining {w}% on average. The rest lost {lo}% on average. "
        "Without compounding, what did the trades add to or take from the fund, in basis points?",
        a, "bps", 0,
        [f"Average trade: {(h * w - (100 - h) * lo) / 100:.2f}%", f"Times {size}% size and {n} trades = {a:.0f} bps"],
        [("swapped the win and loss rates", ((100 - h) * w - h * lo) / 100 * size / 100 * n * 100),
         ("treated wins and losses as equally common", (w - lo) / 2 * size / 100 * n * 100),
         ("counted winners only", h * w / 100 * size / 100 * n * 100)], 2)


@design("net_of_fees", "attribution", "hard", "Apply fees and a high-water mark in order")
def net_of_fees(r):
    g0, g1 = r.choice([10, 12, 15]), r.choice([18, 20, 24])
    mf, pf = r.choice([1, 1.5, 2]), r.choice([15, 20])
    n0 = 100 * (1 - g0 / 100)
    before = n0 * (1 + g1 / 100) - n0 * mf / 100
    perf = max(0, before - 100) * pf / 100
    a = (before - perf) / n0 * 100 - 100
    wrong = ((n0 * (1 + g1 / 100) - n0 * mf / 100) - (n0 * g1 / 100 - n0 * mf / 100) * pf / 100) / n0 * 100 - 100
    return Draft(
        f"A fund's net asset value was at its high-water mark of 100, then fell to {n0:.0f} after all fees. In the next year it returned "
        f"{g1}% before fees. It charges a {mf:g}% management fee on the year's opening value and {pf}% of profit above the high-water "
        "mark, after the management fee. What was the investor's net return that year?",
        a, "%", 2,
        [f"After management fee: {before:.2f}", f"Performance fee: {pf}% x max(0, {before:.2f} - 100) = {perf:.2f}", f"Net return: {a:.2f}%"],
        [("charged the performance fee on all of the year's profit", wrong),
         ("ignored the performance fee and the management fee", float(g1)),
         ("measured the return from the high-water mark", before - perf - 100)], 0.03)


@design("false_discoveries", "attribution", "hard", "Count the false positives in a screen")
def false_discoveries(r):
    n, true, power, al = r.choice([200, 300, 400]), r.choice([10, 15, 20]), r.choice([60, 70, 80]), 5
    tp, fp = true * power / 100, (n - true) * al / 100
    a = fp / (tp + fp) * 100
    return Draft(
        f"An analyst tests {n} stock signals at the {al}% significance level. Suppose {true} truly work and the test detects a real one "
        f"{power}% of the time. Of the signals that pass, what percentage should you expect to be false?",
        a, "%", 0, [f"True passes: {tp:.1f}", f"False passes: {fp:.2f}", f"{fp:.2f} / {tp + fp:.2f} = {a:.0f}%"],
        [("used the significance level as the answer", float(al)), ("gave the share that is real", 100 - a),
         ("assumed every real signal is found", fp / (true + fp) * 100)], 1.0)


@design("alpha_after_beta", "attribution", "medium", "Remove market return before crediting skill")
def alpha_after_beta(r):
    c, ret, b, m, s, sb = name(r), r.choice([22, 25, 28]), r.choice([1.2, 1.3, 1.4]), r.choice([8, 10]), r.choice([5, 6]), r.choice([0.8, 1.0])
    a = ret - b * m - sb * s
    return Draft(
        f"{c} returned {ret}% while you held it. Its market beta is {b} and the market returned {m}%. It also has a {sb} exposure to a "
        f"healthcare factor that returned {s}% beyond the market. Ignoring the risk-free rate, what was its stock-specific return?",
        a, "%", 1, [f"Market: {b * m:.1f}%", f"Healthcare factor: {sb * s:.1f}%", f"{ret} - {b * m:.1f} - {sb * s:.1f} = {a:.1f}%"],
        [("subtracted the market return without beta", ret - m), ("ignored the healthcare factor", ret - b * m),
         ("used the raw return", float(ret))], 0.1)
