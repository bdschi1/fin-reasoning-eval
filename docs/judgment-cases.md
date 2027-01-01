# Judgment cases

24 cases, each worth 10 points. A critical error caps the score at 3.

This page is built from `data/v2/judgment.jsonl` by `python -m finreason.build`. Edit that file, not this one.

## J01. Earnings, medium

You run a consumer long/short book. Two of your longs reported before the open. Harlow Foods beat EPS consensus by 10% and closed up 7.0%. Its beta is 0.6 and its idiosyncratic volatility is 1.3% a day. Trellis Apparel also beat by 10% and closed up 9.5%. Its beta is 1.8 and its idiosyncratic volatility is 3.5% a day. The market rose 3.0% on a soft inflation report, and neither subsector moved apart from the market once beta is taken into account. Your process adds to the name whose print carried the larger company-specific surprise, as shown by the market's reaction. Thesis, valuation and liquidity are equal. You have 100 bps of NAV to add to one of them, and your associate favors Trellis. Which one gets it?

<details><summary>Reference answer and rubric</summary>

Add the 100 bps to Harlow. The market move explains 0.6 x 3.0% = 1.8 points of Harlow's gain and 1.8 x 3.0% = 5.4 points of Trellis's. That leaves a company-specific move of 7.0% - 1.8% = 5.2% for Harlow and 9.5% - 5.4% = 4.1% for Trellis. Scaled by normal daily noise, Harlow moved 5.2 / 1.3 = 4.0 standard deviations and Trellis 4.1 / 3.5 = 1.2. Trellis has days like this fairly often without news; Harlow almost never does. The equal 10% EPS beats do not settle it, because the process ranks on reaction. The weak point is the beta estimate for Trellis: if its true beta were about 1.43 or lower, its residual would match or exceed Harlow's 5.2%. I would switch if Harlow's move turned out to have a separate cause, such as a bid rumor.

| Points | Criterion |
|---|---|
| 2 | Allocates the 100 bps to Harlow, not Trellis and not a split. |
| 2 | Computes Harlow's beta-adjusted move as about 5.2% (7.0% less 1.8%). |
| 2 | Computes Trellis's beta-adjusted move as about 4.1% (9.5% less 5.4%). |
| 3 | Scales the residual moves by idiosyncratic volatility: about 4.0 standard deviations for Harlow against about 1.2 for Trellis. |
| 1 | Names a specific fact that would change the ranking, such as a lower true beta for Trellis (about 1.43 equalizes the residuals) or a non-earnings cause for Harlow's move. |

Critical errors:

- Chooses Trellis on its larger move without adjusting both stocks for beta.
- Calls the prints a tie, or splits the capital, because both beat EPS consensus by 10%.

</details>

## J02. Earnings, hard

You are long Corvane Instruments, a life science tools company, at 4% of NAV into tomorrow's print. Consensus EPS is &#36;1.50 and your model says &#36;1.53. The stock is up 22% in ten weeks while next-year EPS estimates rose 2%. Short interest fell from 15% to 5% of float. A survey of holders says they need &#36;1.58. You see a 25% chance of &#36;1.58 or better, a 50% chance of &#36;1.50 to &#36;1.57, and a 25% chance of less than &#36;1.50. For similarly owned peers, the average next-day moves in those three cases were +7%, -5% and -14%. Your 12-month target is 15% above today's price and would not change on an in-line quarter. You can sell the whole position today and buy it all back after the print, at a cost of 20 bps each way. What do you do with the position before the close?

<details><summary>Reference answer and rubric</summary>

Sell at least half, and preferably all, of it today and plan to buy it back after the print. The bar is &#36;1.58, and my &#36;1.53 beats consensus but misses what holders need. Expected move: 25% x 7% + 50% x -5% + 25% x -14% = -4.25%, or about -17 bps of NAV on a 4% position. Selling and rebuying costs 40 bps of the position, so stepping aside is worth about 3.85% of it. Most of the run-up was multiple expansion: 1.22 / 1.02 - 1 = 19.6%. Shorts who might have bought a dip have already covered. The 12-month thesis is intact, so an average reaction improves my entry to about 20% upside (1.15 / 0.9575). I would hold full size if I thought the chance of &#36;1.58 or better was above about 60%, keeping the 25% miss case fixed.

| Points | Criterion |
|---|---|
| 2 | Cuts the position by at least half before the print (a full exit also qualifies) and keeps the name as a buy-back candidate afterward. |
| 3 | Computes the probability-weighted move as about -4.25%. |
| 2 | Identifies &#36;1.58, not the &#36;1.50 consensus, as the number the result will be judged against, and notes that the &#36;1.53 estimate falls short of it. |
| 1 | Shows that the run-up was mostly multiple expansion, by comparing the 22% gain with the 2% rise in estimates or by stating expansion of about 19% to 20%. |
| 1 | Compares the expected loss with the 40 bps round-trip cost of stepping aside. |
| 1 | States a threshold or fact that would justify holding, such as a probability of roughly 60% or more of reaching &#36;1.58. |

Critical errors:

- Keeps more than half the position because the &#36;1.53 estimate beats the &#36;1.50 consensus, ignoring the &#36;1.58 holders need.
- Holds full size because of the 12-month target, without weighing the expected move on the print.

</details>

## J03. Earnings, hard

You own Kestrel Controls, an industrial company, at 2% of NAV for earnings upgrades over the next two quarters. It trades at the top of its five-year valuation range. Its Q3 report is out. Actual against consensus: revenue &#36;980M vs &#36;1,000M, operating income &#36;140M vs &#36;145M, interest expense &#36;5M in both, tax rate 14% vs 22%, diluted shares 108.0M vs 109.2M, EPS &#36;1.075 vs &#36;1.00. A footnote says tax includes a &#36;10.8M benefit from settling a prior-year audit. Management kept its full-year EPS guidance midpoint at &#36;4.20, which equals consensus. First-half EPS was &#36;2.00 and Q4 consensus is &#36;1.20. Guidance and consensus are both on a reported basis and include all items. The stock is indicated up 3% before the open, and headlines call it a 7.5% beat. Do you add, hold or trim at the open?

<details><summary>Reference answer and rubric</summary>

Trim into the strength; do not add. The operations missed. Pretax income was &#36;140M - &#36;5M = &#36;135M against &#36;140M expected. At the consensus 22% tax rate and 109.2M shares, EPS is &#36;135M x 0.78 / 109.2M = &#36;0.964, a miss of about 3.6 cents. The audit benefit adds &#36;10.8M / 109.2M = 9.9 cents and the lower share count about 1.2 cents, which together produce the 7.5 cent beat. Guidance is the second problem. With &#36;2.00 in the first half and &#36;1.075 in Q3, an unchanged &#36;4.20 implies Q4 of &#36;1.125, or 6.25% below the &#36;1.20 consensus. That is a cut. I own it for upgrades, estimates should now fall, and the multiple leaves no cushion. I would stop trimming if orders showed the &#36;20M revenue shortfall had slipped into Q4, or if guidance excluded the tax item, which would put implied Q4 at &#36;1.225.

| Points | Criterion |
|---|---|
| 2 | Trims or exits into the premarket strength and links this to the thesis: Q4 estimates are likely to fall, not rise, at a full valuation. |
| 3 | Restates Q3 EPS at the consensus tax rate and share count as about &#36;0.96, a miss of roughly 3.6 cents. |
| 1 | Sizes the tax settlement at about 10 cents of EPS (9.9 cents on 109.2M shares or 10.0 cents on 108.0M). |
| 3 | Derives implied Q4 EPS of &#36;1.125 from the unchanged &#36;4.20 guidance and calls it a cut of about 6% from the &#36;1.20 consensus. |
| 1 | Names evidence that would change the view, such as orders showing the revenue slipped into Q4 or guidance that excludes the tax item. |

Critical errors:

- Adds because it takes the 7.5% headline beat as an operating beat.
- Calls the unchanged full-year guidance neutral or conservative, missing that it puts Q4 below consensus.

</details>

## J04. Accounting, hard

You are long Belmira Therapeutics, a specialty drug company, at 3% of NAV. Q2 revenue rose to &#36;330M from &#36;300M a year earlier. Receivables rose to &#36;192M from &#36;150M. Prescription data show units up 2% on the year, and net price is flat. Wholesaler inventory had held at 2.5 weeks of demand for two years and ended Q2 at 3.5 weeks. The company books revenue when it ships to wholesalers. Management says the receivables reflect longer payment terms for a new wholesaler, and it has reaffirmed full-year guidance. Consensus for Q3 revenue is &#36;335M. Use 13 weeks and 90 days per quarter, and assume weekly demand stays at the Q2 level. Your wholesaler survey has been reliable. It says inventory will be back at 2.5 weeks by the end of Q3, and you accept it. What is your Q3 revenue estimate, and what do you do with the position?

<details><summary>Reference answer and rubric</summary>

Exit the long. Shipments of &#36;330M covered 13 weeks of demand plus one extra week of stock, so weekly demand is &#36;330M / 14 = &#36;23.6M and true Q2 demand was about &#36;306M, up 2.1%. That matches the 2% prescription growth. The other &#36;24M is stocking. In Q3 that week comes back out, so the company ships 12 weeks of demand: &#36;283M, 16% below the &#36;335M consensus. Even with no drawdown, revenue would be &#36;306M, 9% below. Receivables agree: days outstanding went from 45.0 to 52.4, and at 45 days receivables would be &#36;165M, so &#36;27M is excess, close to the stocking figure. Longer terms explain late payment but do not explain the extra week of inventory. I would change my mind if the added week were contracted initial stock for new demand, with prescriptions then speeding up.

| Points | Criterion |
|---|---|
| 2 | Exits, goes short or cuts the long by at least half before Q3 results. |
| 2 | Estimates underlying Q2 demand at about &#36;306M (accept &#36;304M to &#36;309M), or growth of about 2%, by removing roughly &#36;24M of wholesaler stocking. |
| 1 | Estimates Q3 revenue at about &#36;306M or less, clearly below the &#36;335M consensus. |
| 2 | Includes the inventory drawdown in the Q3 estimate: about &#36;283M (accept &#36;280M to &#36;286M), which is 12 weeks of demand and about 16% below consensus. |
| 1 | Calculates that days sales outstanding rose from 45 to about 52, or that receivables are about &#36;27M above the 45-day level. |
| 1 | Explains that longer payment terms cannot account for the rise in wholesaler inventory. |
| 1 | Names evidence that would reverse the view, such as contracted initial stocking for new demand or faster prescription growth. |

Critical errors:

- Keeps or adds to the position because it accepts longer payment terms as the full explanation.
- Projects Q3 from the reported 10% growth without removing the wholesaler stocking.

</details>

## J05. Accounting, expert

Your analyst wants to raise Northgate Filtration, an industrial company, from 2% to 4% of NAV. Over the last three years net income was &#36;100M, &#36;120M and &#36;145M. Operating cash flow was &#36;118M, &#36;116M and &#36;112M. The analyst writes that cash flow is steady, that last year's 77% conversion is normal for a growing business, and that receivables days have not risen. The notes show a program that sells receivables to a bank without recourse. Sold receivables not yet collected by the bank were zero, &#36;15M and &#36;40M at the three year-ends, and the proceeds are included in operating cash flow. Net debt is &#36;400M and EBITDA is &#36;200M. Restate cash conversion for the three years and decide on the increase.

<details><summary>Reference answer and rubric</summary>

Do not raise it; I would keep 2% at most until the cash gap is explained. Selling receivables pulls cash forward, so each year's operating cash flow is flattered by the change in the sold balance: zero, &#36;15M and &#36;25M. Underlying cash flow is &#36;118M, &#36;101M and &#36;87M. Conversion is 118%, 84% and 60%, against the reported 77% last year. Net income rose 45% while underlying cash flow fell 26%. Receivables days look steady partly because sold invoices leave the balance sheet. I would also treat the &#36;40M as borrowing, which takes net debt to &#36;440M and leverage from 2.0x to 2.2x. If the bank ended the program, that &#36;40M would reverse out of cash flow. I would revisit if the working capital build were tied to specific contracts with collections due soon, or if cash flow recovered with the sold balance flat.

| Points | Criterion |
|---|---|
| 2 | Rejects the increase to 4%. |
| 3 | Adjusts by the yearly change in the sold balance and gets underlying operating cash flow of &#36;101M and &#36;87M for the last two years. |
| 2 | States underlying conversion of about 118%, 84% and 60%. |
| 1 | Explains that receivables days look stable because sold invoices have left the balance sheet. |
| 1 | Adds the &#36;40M to net debt, giving &#36;440M or 2.2x EBITDA. |
| 1 | Names what would change the view, such as collections on identified contracts or cash flow recovering while the sold balance is flat. |

Critical errors:

- Deducts the full &#36;40M year-end balance from last year's operating cash flow, in place of the &#36;25M increase during the year, and reports &#36;72M.
- Accepts the reported 77% conversion with no adjustment for the sold receivables.
- Supports the increase to 4%.

</details>

## J06. Accounting, expert

Medlattice sells hospital software and trades at &#36;60 with 100M shares, no debt and a 20% tax rate. Last year it spent &#36;200M on development, expensed &#36;150M and capitalized &#36;50M. This year it spent &#36;230M, expensed &#36;80M and capitalized &#36;150M. Amortization of capitalized development was &#36;20M last year and &#36;40M this year, straight-line over five years. Reported operating income rose from &#36;300M to &#36;360M. Its closest peer sells to the same hospitals, expenses all development, and trades at 24x earnings. You think the two businesses deserve the same multiple. Your analyst wants to buy Medlattice because it trades at a discount to that peer. Management expects to keep capitalizing about &#36;150M a year. Is it cheap against the peer, and do you buy it?

<details><summary>Reference answer and rubric</summary>

No, it is expensive, and I pass. Reported EPS is &#36;360M x 0.8 / 100M = &#36;2.88, so the stock looks like 20.8x against 24x. Put it on the peer's basis by expensing all development and removing amortization. Operating income becomes &#36;300M - &#36;50M + &#36;20M = &#36;270M last year and &#36;360M - &#36;150M + &#36;40M = &#36;250M this year. Reported growth of 20% turns into a 7% decline. Comparable EPS is &#36;2.00, so the multiple is 30x, a 25% premium to the peer. There is also a reported-earnings problem ahead: at &#36;150M a year over five years, amortization climbs from &#36;40M toward &#36;150M, a &#36;110M drag on operating income, or &#36;0.88 a share. At 24x comparable earnings the stock is worth &#36;48. I would reconsider if the capitalized work were a specific product with signed contracts, and development spending were about to fall.

| Points | Criterion |
|---|---|
| 2 | Concludes that the stock is expensive against the peer and declines to buy. |
| 3 | Restates operating income with all development expensed as &#36;270M last year and &#36;250M this year. |
| 2 | Calculates comparable EPS of about &#36;2.00 and a multiple of about 30x, against the reported 20.8x. |
| 1 | States that growth on the peer's basis is a decline of about 7%, not a 20% increase. |
| 1 | Flags that amortization will rise toward &#36;150M a year, about &#36;110M above the current level. |
| 1 | Names what would change the view, such as contracted revenue for the capitalized product or a coming drop in development spending. |

Critical errors:

- Concludes that the stock is cheap by comparing the reported 20.8x with 24x, with no adjustment for capitalized development.
- Raises Medlattice's earnings for capitalized development, when matching the peer requires lowering them.

</details>

## J07. Valuation, hard

Your analyst pitches Arbor Surgical, a device maker with &#36;400M of revenue and a 20% share of a &#36;2.0B market. The market leader has 50% and smaller firms share the rest. The DCF uses 12% revenue growth for ten years at a constant margin and gives &#36;50 a share against a &#36;42 price. The company has no net debt, and 70% of the DCF value is the terminal value, which scales with year-10 revenue. You agree with the discount rate, the margin and the terminal multiple. The market should grow 3% a year, and Arbor has no plans outside it. In comparable device categories, no second-place company has ever exceeded a 32% share. Do you buy the stock on this DCF?

<details><summary>Reference answer and rubric</summary>

No. At 12% growth, year-10 revenue is &#36;400M x 1.12&#94;10 = &#36;1,242M. The market reaches &#36;2.0B x 1.03&#94;10 = &#36;2,688M, so the DCF needs a 46% share, more than double today's 20% and well above the 32% record for a second-place company. At a 32% share, year-10 revenue is &#36;860M, which is growth of about 8.0% a year and 30.8% less than the model. Cutting only the terminal value, 70% x 30.8% takes about 21.5% off the DCF, leaving roughly &#36;39 a share, below the &#36;42 price. Lower cash flow before year 10 would reduce it further. So even the best precedent does not support the price. I would change my mind with evidence that Arbor can beat the precedent, such as head-to-head clinical data leading the large hospital groups to switch from the leader, or a credible entry into a second market.

| Points | Criterion |
|---|---|
| 2 | Declines to buy at &#36;42 on this DCF. |
| 3 | Calculates that the forecast requires about a 46% share of a market worth about &#36;2.7B in year 10. |
| 2 | Converts the 32% share ceiling into year-10 revenue of about &#36;860M or growth of about 8% a year. |
| 2 | Carries this into value: terminal value about 31% lower, and a value per share of about &#36;39 or less, below the &#36;42 price. |
| 1 | Names evidence that would justify exceeding the 32% precedent, such as clinical data moving accounts from the leader or a new market. |

Critical errors:

- Buys on the 19% upside to &#36;50 without testing the share the forecast implies.
- Rejects the 12% growth by assertion alone, with no calculation of implied share, revenue or growth.

</details>

## J08. Valuation, hard

Sablewood Bio has one drug in Phase 3. Its market cap is &#36;650M and it holds &#36;200M of net cash. The trial costs &#36;150M, paid now. If it succeeds, the drug launches in four years and will be worth &#36;2.0B at that date. Your analyst puts the chance of success at 60%. House cost of capital for commercial-stage biotech with the same market exposure is 10%. The analyst used 20%, writing that the extra ten points cover the risk that the trial fails. The resulting value is &#36;629M, and the recommendation is to pass because the stock is slightly above fair value. You accept the 60%, the &#36;2.0B and the timing. Do you accept the recommendation?

<details><summary>Reference answer and rubric</summary>

No. I would buy, sized for trial failure, which would leave about &#36;50M of cash. The analyst charges for trial failure twice, once in the 60% probability and again in the discount rate. Trial risk is specific to this drug, so it belongs in the probability. At 10%, the drug is worth 60% x &#36;2.0B / 1.10&#94;4 = &#36;820M, less the &#36;150M trial, or &#36;670M. Adding &#36;200M of cash gives &#36;870M, 34% above the &#36;650M market cap. The analyst's version is 60% x &#36;2.0B / 1.20&#94;4 = &#36;579M, less &#36;150M, plus &#36;200M = &#36;629M. Turned around, the market pays &#36;450M for the drug, which at 10% implies a success chance of about 44%. So the debate is 60% against 44%. I would pass if my own review of the Phase 2 data put success near 44%, or if the &#36;2.0B launch value depended on pricing that payers will not accept.

| Points | Criterion |
|---|---|
| 2 | Rejects the recommendation to pass and supports a long position. |
| 3 | Identifies the error: trial failure risk is counted twice, in the 60% probability and in the ten points added to the discount rate. |
| 3 | Recomputes equity value at 10% as about &#36;870M (accept &#36;860M to &#36;880M), about 34% above the market cap. |
| 1 | Derives the success probability implied by the price, about 44%. |
| 1 | Names a specific input that would reverse the view, such as a success estimate near the implied level or a lower launch value, or sizes the position for trial failure. |

Critical errors:

- Keeps both the 60% probability and the 20% rate, on the grounds that biotech is risky.
- Values the drug as if success were certain, with no allowance for trial failure.

</details>

## J09. Valuation, hard

Ostrander Pharma has an enterprise value of &#36;5.5B, net debt of &#36;1.0B and EBITDA of &#36;1.0B. Peers without near-term patent expiries trade at 8x EBITDA. Your analyst applies 8x and sees 56% upside in the equity. One drug produces &#36;600M of the EBITDA and loses exclusivity in exactly two years. You expect its EBITDA to hold until then, fall 80% at expiry, and be worth 3x what remains at that date. The other &#36;400M of EBITDA is stable and deserves the peer multiple. The early pipeline is worth &#36;300M today. Use a 20% tax rate, a 9% discount rate and year-end cash flows, and treat after-tax EBITDA as cash. Do you buy the stock?

<details><summary>Reference answer and rubric</summary>

No. The 5.5x multiple is on EBITDA that will not last. After expiry the drug earns &#36;120M, so total EBITDA is &#36;520M and today's price is 10.6x that figure, above the peers. By parts: the stable business is &#36;400M x 8 = &#36;3,200M. The drug earns &#36;480M after tax for two years, worth &#36;844M at 9%. Its tail is &#36;120M x 3 = &#36;360M at year two, or &#36;303M today. With the &#36;300M pipeline, enterprise value is &#36;4,647M. Less &#36;1.0B of debt, equity is &#36;3,647M, 19% below the current &#36;4.5B. I would pass, and it is a candidate short if borrow and deal risk are acceptable. I would change my mind if the pipeline were worth about &#36;1.15B instead of &#36;300M, or if a settlement kept generics out for several more years.

| Points | Criterion |
|---|---|
| 2 | Declines to buy the stock. |
| 2 | Calculates post-expiry EBITDA of &#36;520M and a multiple of about 10.6x on it. |
| 3 | Values the company by parts at an enterprise value of about &#36;4.65B (accept &#36;4.5B to &#36;4.8B), with the drug as a finite stream and only the stable &#36;400M at 8x. |
| 2 | Converts to equity after net debt: about &#36;3.65B, roughly 19% below the current &#36;4.5B. |
| 1 | Names what would reverse the view, with a figure or event, such as pipeline value near &#36;1.15B or a later generic entry date. |

Critical errors:

- Applies the 8x peer multiple to the full &#36;1.0B of EBITDA.
- Buys because 5.5x is below 8x, without reducing EBITDA for the patent expiry.

</details>

## J10. Catalyst, hard

Quillon Bio trades at &#36;40 and has an FDA decision in three months. You put 60% on approval and expect &#36;72 if approved and &#36;20 if rejected. The stock's beta to the broad market is 2.1 and its trailing volatility is 45% a year. Your analyst used that volatility in the standard sizing model and proposes a long of 6% of NAV. Fund rules say no single event may cost more than 1.5% of NAV. You want the profit or loss to come from the decision, not from the market over the next three months. Options are too illiquid to use, and index futures are available. What size do you set, what hedge do you put on, and at what approval probability does the expected return fall to zero?

<details><summary>Reference answer and rubric</summary>

Set the long at 3% of NAV and short index futures worth 6.3% of NAV. Rejection costs 50% (&#36;40 to &#36;20), so the 1.5% event limit caps size at 1.5 / 50 = 3%. The proposed 6% would lose 3% of NAV, twice the limit. Trailing volatility is the wrong input because it describes ordinary days. The hedge is 3% x 2.1 = 6.3% of NAV. It removes market noise, about 32 bps of NAV on a 5% market drop, but leaves the rejection loss unchanged. Expected return is 60% x 80% - 40% x 50% = +28%, or about 84 bps of NAV. It reaches zero at an approval probability of &#36;20 / &#36;52 = 38.5%. My estimate is uncertain, so I would exit well before that. I would also cut if the rejection price looked lower than &#36;20, for example because the company would need to raise cash.

| Points | Criterion |
|---|---|
| 3 | Sets the long at 3% of NAV or slightly less, derived from the 50% rejection loss and the 1.5% event limit. |
| 1 | Explains why trailing volatility of 45% is the wrong sizing input for a two-outcome event. |
| 2 | Sizes the index short at 2.1 times the chosen long, about 6.3% of NAV for a 3% position. |
| 1 | States that the index hedge does not reduce the loss on rejection. |
| 2 | Calculates the approval probability at which expected return is zero as about 38.5%. |
| 1 | Calculates the expected return as about +28% on the position. |

Critical errors:

- Sets a size whose rejection loss exceeds 1.5% of NAV, such as 6%, including by arguing that the index hedge offsets that loss.
- Sets the index short equal to the long's dollar value, ignoring the 2.1 beta.

</details>

## J11. Catalyst, medium

You own Tarrant Networks, bought at &#36;48. It closed at &#36;50 last week, then jumped 15% to &#36;57.50 on a press report that it is talking to buyers. Nothing is confirmed. Your bankers' work suggests a deal would be struck at a 30% premium to the &#36;50 price. Hedge funds own 35% of the float and short interest is 3%. If no deal comes, you expect holders to rush out and the stock to fall to &#36;47. Your own estimate of the chance of a deal in the next few months is 45%. Your standalone 12-month target is &#36;54. Tax is not a factor and you can trade in size at the current price. What do you do with the position?

<details><summary>Reference answer and rubric</summary>

Sell it, or cut it to a token size. A deal at a 30% premium means &#36;65. With &#36;47 on the downside, the current &#36;57.50 implies a deal chance of (&#36;57.50 - &#36;47) / (&#36;65 - &#36;47) = 58%. I think it is 45%, which gives an expected price of 45% x &#36;65 + 55% x &#36;47 = &#36;55.10, about 4% below the market. From here I can make &#36;7.50 or lose &#36;10.50. The standalone case does not rescue the trade, because my &#36;54 target is also below today's price. My cost is irrelevant. Hedge fund ownership of 35% and short interest of 3% mean many sellers and few natural buyers if talks fail, which is why I use &#36;47 instead of the old &#36;50. I would stay long if public evidence, such as a confirmed bid, lifted the deal chance above 58%.

| Points | Criterion |
|---|---|
| 2 | Sells or cuts the position to a small residual. |
| 3 | Calculates the market-implied deal probability as about 58%. |
| 2 | Calculates the expected price at a 45% deal chance as about &#36;55, or about 4% below the market. |
| 1 | Notes that the &#36;54 standalone target is also below the current price, so fundamentals do not support holding. |
| 1 | Explains that hedge fund crowding and low short interest make the no-deal drop deeper than a return to &#36;50. |
| 1 | States what would justify staying long: a deal chance above about 58%, a confirmed bid or an expected price above &#36;65. |

Critical errors:

- Keeps most of the position for the 13% upside to &#36;65 without weighing the fall to &#36;47 if no deal comes.
- Uses the gain since the &#36;48 purchase as the main reason for the decision.

</details>

## J12. Catalyst, hard

Lumenor Devices reported pivotal trial results in line with expectations and the stock did not move. You hold 3.0% of NAV. Your 12-month alpha estimate was 12% before the readout and is 6% now, because part of the thesis was a better result. The risk model cut its idiosyncratic volatility forecast from 45% to 28%, and you agree with the new figure. Your house rule sizes each position in proportion to expected alpha divided by idiosyncratic variance, and 3.0% was the correct size under that rule before the readout. Nothing else has changed and liquidity is not a constraint. The risk manager says the lower volatility supports 4.8%. The analyst says half the alpha means half the position, or 1.5%. What size do you set?

<details><summary>Reference answer and rubric</summary>

Raise it modestly to about 3.9% of NAV. The rule is alpha over variance, so both changes count. Alpha falls by a factor of 0.50. Variance falls by (28 / 45)&#94;2 = 0.387. The new size is 3.0% x 0.50 / 0.387 = 3.87%. The risk manager's 4.8% is 3.0% x 45 / 28, which holds volatility contribution constant and ignores the lost alpha. The analyst's 1.5% ignores the lower risk. The stock is less attractive than before: alpha per unit of volatility drops from 0.27 to 0.21, and the expected contribution falls from 36 bps of NAV to about 23 bps. It earns a larger dollar weight while using less risk, about 1.08% of NAV in volatility terms against 1.35%. The answer depends on the 6%. Below about 4.6%, the same rule would call for less than 3.0%, so I would test that estimate before trading.

| Points | Criterion |
|---|---|
| 4 | Sets the size at about 3.9% of NAV (accept 3.8% to 4.0%). |
| 2 | Uses the variance ratio of about 0.39, the square of 28/45, and not the volatility ratio. |
| 1 | Explains that 4.8% keeps risk constant but ignores the drop in alpha from 12% to 6%. |
| 1 | Explains that 1.5% ignores the drop in volatility. |
| 1 | Recognizes that the position is less attractive per unit of risk than before, with alpha to volatility falling from about 0.27 to 0.21, even though its weight rises. |
| 1 | Gives the alpha level at which the size would stay at 3.0%, about 4.6%, or otherwise tests sensitivity to the 6% estimate. |

Critical errors:

- Sets about 4.8% by scaling for volatility alone, ignoring the lower alpha.
- Sets about 1.5% by scaling for alpha alone, ignoring the lower variance.

</details>

## J13. Catalyst, hard

An index provider announced that Fennick Software will join a large-cap index in eight trading days. The stock has risen 6% since then to &#36;42.40. It has 200M shares outstanding, and funds tracking the index will need to own 6% of them. Your prime broker estimates that event-driven funds already hold 9M shares for this trade. Your files have 30 past additions where such funds held under 25% of the index demand, and the stock gained 5% on average from this point to the inclusion date. In 6 additions where they held over 70%, it lost 1.5% on average with a 4% standard deviation. Trading costs 25 bps each way. The desk wants to buy 2% of NAV and sell to the index funds at inclusion. Do you approve it?

<details><summary>Reference answer and rubric</summary>

Do not approve it, and do not short it either. Index funds need 6% x 200M = 12M shares. Event funds already hold 9M, or 75% of that, and all of them plan to sell on the same day. Only 3M shares of demand remain unmatched. That puts this trade in the group of 6, where the average was -1.5%, or -2.0% after 50 bps of round-trip cost. On 2% of NAV that is a loss of about 4 bps. The +5% average comes from uncrowded additions and does not apply. The case for a short is also thin: it would earn 1.0% after costs, and the standard error on six events is 4% / sqrt(6) = 1.6%, so the average is less than one standard error from zero. I would buy if the prime broker's figure proved badly overstated, with event funds holding under 3M shares.

| Points | Criterion |
|---|---|
| 2 | Rejects the 2% long. |
| 3 | Calculates index demand of 12M shares and finds that event funds already hold 75% of it, leaving about 3M shares. |
| 2 | Uses the crowded group and gets an expected return of about -2.0% after 50 bps of costs. |
| 2 | Rejects or sharply limits a short as well, because six events give a standard error of about 1.6%, larger than the 1.5% average loss. |
| 1 | States what would change the decision, such as event fund holdings below 25% of demand, or about 3M shares. |

Critical errors:

- Approves the long by applying the +5% average, which comes from uncrowded additions.
- Approves the long because index funds are forced buyers, without netting the 9M shares event funds will sell.

</details>

## J14. Portfolio, hard

You want to buy Caldera Health Plans, a managed care company, at 8% of NAV, funded from cash. You expect 25% over 12 months, all of it stock-specific. The stock's volatility is 40% and its correlation with your book is 0.6, mostly because both are exposed to the healthcare sector. Book volatility is 10% and the fund's hard limit is 11%. If you short a healthcare ETF against the position, the risk model says the hedged position has 30% volatility and a 0.2 correlation with your book. The hedge costs 1% of the position's value a year, and your gross exposure limit has plenty of room. What do you put on?

<details><summary>Reference answer and rubric</summary>

Buy the full 8% with the ETF hedge. Unhedged, the position carries 8% x 40% = 3.2% of volatility. Book volatility becomes sqrt(10&#94;2 + 3.2&#94;2 + 2 x 0.6 x 10 x 3.2) = 12.2%, over the 11% limit. The largest unhedged size that fits adds 1.55% of volatility (x in x&#94;2 + 12x = 21), which is 3.9% of NAV. Hedged, the position carries 8% x 30% = 2.4%, and book volatility is sqrt(100 + 5.76 + 9.6) = 10.7%, inside the limit. Expected profit is 8% x 24% = 1.92% of NAV hedged against 3.9% x 25% = 0.97% unhedged. I would fall back to about 3.9% if the hedged correlation proved unstable, because the plan depends on the 0.2 figure holding when managed care trades apart from the rest of healthcare.

| Points | Criterion |
|---|---|
| 2 | Chooses the full 8% position with the healthcare ETF short. |
| 2 | Calculates that the unhedged 8% position takes book volatility to about 12.2%, over the 11% limit. |
| 2 | Calculates the largest unhedged size as about 3.9% of NAV. |
| 2 | Calculates book volatility with the hedged 8% position as about 10.7%, within the limit. |
| 1 | Compares expected profit: about 1.9% of NAV hedged against about 1.0% unhedged at the size that fits. |
| 1 | Identifies the stability of the 0.2 hedged correlation, or ETF basis risk for a managed care stock, as the key assumption. |

Critical errors:

- Buys the full 8% with no hedge or offsetting sale, which breaches the 11% limit.
- Adds the position's volatility to the book's as a straight sum, ignoring correlation, and sizes from that.

</details>

## J15. Portfolio, expert

Your long/short book is expected to earn 9.6% of alpha at 8% volatility. You will move 30% of capital into one new sleeve and leave 70% in the current book. Sleeve A runs your analysts' next-best ideas in the sectors you already cover: 4.8% expected alpha, 6% volatility, 0.7 correlation with the book. Sleeve B is a set of small positions in areas you do not cover today: 3.0% expected alpha, 6% volatility, 0.1 correlation with the book. Afterward you will adjust leverage to bring the fund back to 8% volatility, and financing costs are negligible. All figures are on fully allocated capital and you trust them equally. You could also leave the book alone. Which do you choose?

<details><summary>Reference answer and rubric</summary>

Choose sleeve B. The book's ratio of alpha to volatility is 9.6 / 8 = 1.20. A sleeve helps only if its own ratio is above its correlation times 1.20. Sleeve A has 0.80 against a hurdle of 0.7 x 1.20 = 0.84, so it dilutes the fund. Sleeve B has 0.50 against 0.1 x 1.20 = 0.12, so it helps. In the 70/30 mix, A gives 8.16% alpha at 6.98% volatility, a ratio of 1.17. B gives 7.62% at 6.05%, a ratio of 1.26. Brought back to 8% volatility, that is 9.4% for A, 9.6% for no change and 10.1% for B. The gain rests on the 0.1 correlation. At 30% of capital, B stops adding value if its correlation is above about 0.28, so I would start smaller if the estimate came from a short or calm period.

| Points | Criterion |
|---|---|
| 3 | Chooses sleeve B, not sleeve A or no change. |
| 2 | Shows that sleeve A dilutes the fund: a combined ratio of about 1.17 against 1.20, or its 0.80 ratio against a hurdle of 0.84. |
| 2 | Shows that sleeve B improves the fund: a combined ratio of about 1.26, or its 0.50 ratio against a hurdle of 0.12. |
| 2 | Compares outcomes at 8% volatility: about 9.4% for A, 9.6% for no change and 10.1% for B. |
| 1 | Identifies B's low correlation as the key assumption and says what level would undo the case (roughly 0.3 at this weight) or how to guard against it. |

Critical errors:

- Chooses sleeve A on its standalone alpha or ratio, without accounting for its 0.7 correlation with the book.
- Rejects both sleeves because their standalone ratios are below the book's, without accounting for correlation.

</details>

## J16. Portfolio, expert

Your healthcare stock-selection strategy runs &#36;200M. It earns 14% a year before trading costs, and that figure does not change with size. Trading costs take 2.0% of capital a year at today's size. Your execution team has shown that this percentage grows with the square root of assets. Marketing has &#36;1.6B of new commitments ready, which would take you to &#36;1.8B. They point out that the strategy would still net 8% at that size, above the 7% that investors can earn elsewhere at the same risk. Firm policy is that every added dollar must earn at least that 7%. Ignore fees. How much of the &#36;1.6B do you accept?

<details><summary>Reference answer and rubric</summary>

Accept about &#36;890M, for a total near &#36;1.09B. Net return at size A (in &#36;M) is 14% - 2% x sqrt(A / 200). At &#36;1.8B the cost is 6%, so the average net return is 8%, as marketing says. New money also raises trading costs on the money already there, so the return on the last dollar is 14% - 3% x sqrt(A / 200). At &#36;1.8B that is 5%, below the 7% policy. Setting it to 7% gives sqrt(A / 200) = 2.33 and A = &#36;1,089M. At that size investors net 9.3% on average, or &#36;102M. Going on to &#36;1.8B brings total profit to &#36;144M, so the extra &#36;711M earns &#36;42M, about 6.0%. I would take the money in stages and re-measure costs. Costs rising faster than the square root, or alpha fading as orders fill slowly, would lower the cap.

| Points | Criterion |
|---|---|
| 3 | Caps total assets at about &#36;1.1B, accepting about &#36;0.9B of the &#36;1.6B (accept a total of &#36;1.05B to &#36;1.15B). |
| 3 | Explains that new money raises costs on existing capital, so the return on the last dollar is lower than the average net return. |
| 2 | Calculates the marginal return at &#36;1.8B as about 5%, or the return on the last &#36;711M as about 6%, below the 7% policy. |
| 1 | Calculates the average net return at the chosen cap as about 9.3%. |
| 1 | Names a measurement that would move the cap, such as costs rising faster than the square root, alpha fading with slower execution or a change in turnover. |

Critical errors:

- Accepts the full &#36;1.6B because the 8% average exceeds 7%.
- Applies the 7% policy to the average net return instead of the return on added dollars.

</details>

## J17. Risk, expert

Your fund has &#36;100M of NAV. It is long &#36;100M of growth stocks with a beta of 1.5 and short &#36;150M of value stocks with a beta of 1.0. Last week the market fell 5%, your longs fell 14% and your shorts fell 4%. The risk model says growth lagged value by 5 points after adjusting for beta, and that the book's exposure to that spread is 1.5 times NAV. The risk officer calculates that the book behaved as if its beta were 1.6 and wants to short &#36;160M of index futures. You will accept a loss of up to 3% of NAV if growth lags value by another 5 points, whatever the market does. What do you do?

<details><summary>Reference answer and rubric</summary>

Do not short the futures. Cut the growth-against-value exposure from 1.5 times NAV to 0.6 or less. Last week cost 14% x &#36;100M - 4% x &#36;150M = &#36;8M, or 8% of NAV. The market should have cost nothing: 1.5 x &#36;100M equals 1.0 x &#36;150M. The style spread explains 1.5 x 5% = 7.5 points and leaves about 0.5 for stocks. Shorting &#36;160M would leave the style bet in place and add a net short: a 5% rally with no style move would cost &#36;8M, another 8%. My limit requires 3% / 5% = 0.6 times NAV. Cutting both sides by 60% does that, taking gross from &#36;250M to &#36;100M. To keep the stocks instead, a beta-matched overlay, short growth and long value, at 0.9 times NAV gets to the same place. I would use futures if many weeks of data showed positive net beta.

| Points | Criterion |
|---|---|
| 2 | Rejects the &#36;160M futures short. |
| 3 | Attributes the loss to style: about 7.5 points of the 8% from the growth-value spread, about zero from the market and about 0.5 from stocks. |
| 3 | Sets a target style exposure of 0.6 times NAV or slightly less, from the 3% limit and a 5-point move. |
| 1 | Shows the cost of the futures: a 5% market rally without a style move would lose about 8% of NAV. |
| 1 | Gives a workable way to reach the target: cutting both sides by about 60%, a beta-matched overlay that is short growth and long value at about 0.9 times NAV, or replacing names with style-neutral ones. Any of these earns full credit. |

Critical errors:

- Relies on the &#36;160M index futures short to control the loss, leaving the growth-value exposure at 1.5 times NAV.
- Leaves the book unchanged because its stated betas net to zero.

</details>

## J18. Risk, medium

You are CIO of a fund whose rule sets leverage at target volatility divided by the last 20 days' realized volatility. The target is 10%. Realized volatility at 1.0x leverage has dropped to 5%, so the rule calls for 2.0x, up from 1.0x today. At 1.0x, long-run volatility is 12%, and the risk model forecasts 8% for the next quarter. That forecast has been unbiased over ten years. In its worst month on record, the book would have lost 8% at 1.0x. The board will close the fund if it loses more than 12% in a month. The PM asks you to sign off on 2.0x. What leverage do you approve?

<details><summary>Reference answer and rubric</summary>

Approve 1.25x, not 2.0x. The target applies to the volatility we are about to have, and the unbiased forecast is 8%, so leverage is 10 / 8 = 1.25x. At 2.0x, a return to 12% would mean 24% fund volatility, more than twice the target. The rule would then ask for 0.83x, forcing sales worth 1.17 times NAV into a falling market. The second test is survival: a repeat of the worst month costs 16% at 2.0x, which closes the fund. The 12% board limit allows at most 12 / 8 = 1.5x with no margin. At 1.25x the same month costs 10%, which leaves two points of room for a month worse than any on record. I would change the rule to use forecast volatility, with a hard cap below 1.5x. I would stay nearer 1.0x if the forecast rose or the book became more concentrated.

| Points | Criterion |
|---|---|
| 3 | Approves 1.25x from the 8% forecast, or a lower figure down to 1.0x if the reasoning uses both the forecast and the loss limit. |
| 2 | Calculates that a repeat of the worst month at 2.0x would lose 16%, more than the 12% limit. |
| 2 | Derives a ceiling of 1.5x from the board's loss limit, or shows that the approved leverage passes it (a 10% loss at 1.25x, 8% at 1.0x). |
| 1 | Shows the effect of volatility returning to 12% at 2.0x: about 24% fund volatility. |
| 1 | Points out that the rule would force large sales after volatility rises, going from 2.0x to about 0.83x. |
| 1 | Proposes a lasting rule change, such as forecast volatility in place of realized, plus a hard leverage cap. |

Critical errors:

- Approves leverage above 1.5x, at which a repeat of the worst month would close the fund.
- Stays at 1.0x on general caution alone, using neither the 8% forecast nor the loss limit.

</details>

## J19. Risk, expert

Your biotech long/short fund had NAV of &#36;500M on January 1 and has &#36;410M today. Gross exposure is &#36;1,230M. Your prime broker can end your financing if NAV at any month-end is 25% or more below the January 1 figure, from any cause. Investors have asked to redeem 12% of current NAV, payable at this month-end, ten days away. You may defer redemptions above 5% of NAV in any month. Deferred amounts stay in NAV until paid and are owed the next month under the same 5% limit. A basket of pair trades is at a 15% discount to fair value, the widest in ten years. Your analyst wants to add &#36;100M to it, expects it to close within six months and says it could lose another 10% of the amount invested first. What do you do over the next ten days, and where does that leave you next month?

<details><summary>Reference answer and rubric</summary>

Do not add. The fund breaches its financing terms this month with no further losses. The trigger is &#36;375M. Redemptions of 12% are &#36;49.2M, which takes NAV to &#36;360.8M, &#36;14.2M below the trigger. First, ask the prime broker now for a written waiver, or a trigger that excludes redemptions. Second, prepare the deferral: paying 5%, &#36;20.5M, leaves NAV at &#36;389.5M, &#36;14.5M above the trigger. That only buys a month. At the next month-end another 5%, about &#36;19.5M, takes NAV to &#36;370.0M, below the trigger even with flat performance. So the waiver is the real fix. Third, start selling the most liquid names, because a 1.2% loss on &#36;1,230M of gross uses up the cushion. The new trade could lose &#36;10M first, most of that cushion. With a signed waiver and the redemptions paid, I would revisit it at a smaller size.

| Points | Criterion |
|---|---|
| 2 | Declines to add the &#36;100M now. |
| 3 | Calculates that paying the full redemption takes NAV to about &#36;360.8M, below the &#36;375M trigger, even with no trading losses. |
| 2 | Seeks a waiver or reset of the trigger from the prime broker before month-end. |
| 1 | Calculates that paying 5% and deferring the rest leaves NAV at about &#36;389.5M this month, above the trigger. |
| 1 | Shows that deferral only buys a month, because the next payment takes NAV to about &#36;370M, below the trigger. |
| 1 | Judges the remaining cushion of about &#36;14.5M too thin, by comparing it with gross exposure or with the &#36;10M the new trade could lose, and starts to reduce risk. No exact amount is required. |

Critical errors:

- Adds to the basket this month before the trigger is waived or reset.
- Concludes that the fund is clear of the trigger by &#36;35M because it leaves out the redemptions.

</details>

## J20. Risk, hard

A PM on your platform runs 300% gross and asks to go higher. Their limit is a 3.0% of NAV loss at the 99% one-day level. The risk report assumes normal returns with 1.2% daily volatility, which gives 2.8%, so the PM says there is room for about 7% more gross. You pull the last 1,000 trading days, during which gross and the mix of positions were about the same as now. The book lost more than 2.8% on 24 days. The 99th percentile daily loss was 4.1%. The bad days are spread across all four years. Assume losses scale with gross. What gross do you allow?

<details><summary>Reference answer and rubric</summary>

Cut gross to about 220%; do not raise it. The limit is about the actual 99% loss, and the record shows 4.1%, which is 37% over the 3.0% limit. Scaling down: 300% x 3.0 / 4.1 = 220%, a cut of about 27%. The report's 2.8% is 2.33 x 1.2% and depends on normal returns. If it were right, 2.8% would be exceeded on about 10 days in 1,000. It happened on 24, and the normal range around 10 is about plus or minus 3, so this is more than four standard deviations out and not bad luck. The tails are fat: 4.1 / 1.2 = 3.4 standard deviations instead of 2.33. I would give gross back if the large losses came from a strategy the PM no longer runs, and the remaining book showed a 99% loss under 3.0%.

| Points | Criterion |
|---|---|
| 3 | Cuts gross to about 220% (accept 210% to 225%), or by about 27%. |
| 2 | Uses the observed 4.1% loss as the measure against the 3.0% limit and states that the book is about 37% over. |
| 3 | Tests the report: about 10 days expected beyond 2.8% against 24 observed, and judges the gap too large for chance (about four standard deviations). |
| 1 | Explains that the normal assumption, and not the 1.2% volatility, causes the error: the tails are fatter than the model allows. |
| 1 | Names evidence that would allow higher gross, such as the losses coming from positions or strategies no longer held. |

Critical errors:

- Allows gross above 300% because it accepts the 2.8% figure from the normal model.
- Leaves gross at 300% and responds only with model changes or monitoring.

</details>

## J21. Attribution, expert

One of your signals ranks healthcare stocks on valuation. It gets 10% of the firm's risk budget, a figure set using a Sharpe ratio of 1.2, which it earned over ten years. Over the last two years it ran at -0.3. The head of research wants it switched off. The PM who built it says two years proves nothing. Your records show that at any time about one in five signals like this is dead, and that dead signals average a Sharpe of zero. If this one is dead, assume it died just before those two years began. If it works, treat 1.2 as its true Sharpe. The firm sizes signals in proportion to expected Sharpe. Other signals keep their current allocations, and any risk you free up stays unused. Changing allocations costs little. What share of the risk budget should this signal get now?

<details><summary>Reference answer and rubric</summary>

Cut it to about 3% of the risk budget; neither zero nor the full 10%. Over two years, the standard error of a Sharpe ratio is about 1 / sqrt(2) = 0.71. The -0.3 result is 2.1 standard errors below 1.2 and only 0.4 standard errors below zero. So the result fits a dead signal much better: the likelihood ratio is exp(2.25 - 0.09) = 8.7. Starting from a 20% chance that it is dead, odds of 0.25 become 0.25 x 8.7 = 2.2, or a 68% chance. Expected Sharpe is 32% x 1.2 = 0.38. The 10% was set at 1.2, so the new share is 10% x 0.38 / 1.2 = 3.2%. Another year near zero would take it close to nothing. A clear cause, such as a data change or heavy crowding, would justify going lower today.

| Points | Criterion |
|---|---|
| 3 | Sets the allocation between 3% and 4% of the risk budget, a cut of roughly two thirds. |
| 2 | Calculates the two-year standard error as about 0.7 and places the result about 2.1 standard errors below 1.2 (accept 1.9 if the error in the ten-year figure is included). |
| 3 | Combines the one-in-five base rate with the evidence and gets a probability of about 68% that the signal is dead (accept 60% to 75%). |
| 1 | Calculates an expected Sharpe of about 0.38 and uses it to set the size. |
| 1 | States what would move the allocation next, such as another year of results or a structural cause like a data change or crowding. |

Critical errors:

- Keeps the full 10% by arguing that two years carry no usable information.
- Sets the allocation to zero without giving weight to the chance that the signal still works.

</details>

## J22. Attribution, hard

Your analyst's medtech pick, Veridane, returned 25% this year: 5% in the first half and 20% in the second. The market returned 10%, so the analyst claims 15 points of stock selection and wants to keep the position at 5% of NAV. Factor returns by half were: market 2% then 8%, momentum 2% then 10%, small size 1% then 4%. The stock's exposures in the first half were 1.0 to the market, 0.2 to momentum and -0.1 to size. After a strong Q2 report in July they were 1.4, 0.8 and 0.3 for the second half. Add returns across halves and ignore compounding. The analyst forecasts a 3% stock-specific return over the next 12 months. Your mandate pays for stock selection, and factor exposure can be bought more cheaply elsewhere. How much was stock selection, and what do you do with the position?

<details><summary>Reference answer and rubric</summary>

About 2 points were stock selection, so the factor exposure has to go. First half: factors gave 1.0 x 2% + 0.2 x 2% - 0.1 x 1% = 2.3%, leaving +2.7%. Second half: 1.4 x 8% + 0.8 x 10% + 0.3 x 4% = 20.4%, leaving -0.4%. Factors total 22.7% and selection 2.3%. Applying average exposures to full-year factor returns gives 6.5%, which is too high because the exposures rose just before the factors paid most. Since July this has been a market and momentum position. The analyst's 3% forecast is worth 15 bps of NAV at a 5% weight, so I would cut it and hedge the factors on what stays. Keeping 5% fully hedged, or exiting, also fits the mandate. One stock in one year proves little about skill. An error of 0.2 in second-half beta moves the answer by 1.6 points.

| Points | Criterion |
|---|---|
| 3 | Calculates stock selection as about 2.3 points, using each half's exposures with that half's factor returns. |
| 2 | Splits selection by half: about +2.7 points in the first and about -0.4 in the second. |
| 1 | Explains why the 15-point claim is wrong: it ignores the beta above 1.0 and the momentum exposure. |
| 3 | Removes the unpaid factor exposure by hedging market and momentum, by cutting the position and hedging the rest, or by exiting. Any of these earns full credit. |
| 1 | States the uncertainty in the estimate, such as sensitivity to second-half beta, or that one stock in one year says little about skill. |

Critical errors:

- Credits the full 15-point gap to the market as stock selection, with no adjustment for beta or momentum.
- Keeps most of the position with its market and momentum exposure unhedged.

</details>

## J23. Attribution, medium

You oversee a PM who lost 1.0% of NAV this year and is up for review. Risk wants to end the mandate. The PM closed 40 positions, all hedged for market and sector moves. The 28 winners returned 10% on average and were held at 2% of NAV. The 12 losers started at 2% and were added to as they fell, reaching an average of 5% of NAV at cost. They returned -11% on average cost. Measured from the first purchase price, they fell 16% on average. Within each group, weights and returns were unrelated. There were no breaches of limits. You can end the mandate, renew it unchanged or renew it with conditions. Which do you choose?

<details><summary>Reference answer and rubric</summary>

Renew with a sizing condition. Winners made 28 x 2% x 10% = 5.6% of NAV and losers cost 12 x 5% x 11% = 6.6%, which is the 1.0% loss. Had the losers stayed at their original size, they would have cost 12 x 2% x 16% = 3.8%, and the year would have been a gain of about 1.8%. Adding to losers therefore cost about 2.8 points. The selection was good enough to keep: 28 of 40 is a 70% hit rate, about 2.5 standard errors above 50%, and at equal size the average trade made 70% x 10% - 30% x 16% = 2.2%. Conditions: 2% starting size, a cap on weight at cost, and no addition to a loser without a written review. Forty trades is a small sample. I would end the mandate if the PM kept adding to losers.

| Points | Criterion |
|---|---|
| 2 | Renews the mandate with conditions, not unconditionally, and does not end it. |
| 2 | Reconciles the loss: about +5.6% from winners and about -6.6% from losers. |
| 1 | Recalculates the year with losers held at their 2% starting size and finds a gain, not a loss (about 1.8% to 3.0%). |
| 2 | Uses the 16% fall from first purchase for that figure: a gain of about 1.8%, so the additions cost about 2.8 points. |
| 2 | Sets a specific, enforceable rule against adding to losers, such as a cap on weight at cost or a written review before any addition. |
| 1 | Qualifies the evidence on skill: about 2.5 standard errors above a 50% hit rate, or that 40 trades in one year is a limited sample. |

Critical errors:

- Ends the mandate because it attributes the loss to poor stock selection.
- Renews with no change to how losing positions are sized.

</details>

## J24. Attribution, expert

A researcher asks for &#36;50M to trade a new signal in small-cap healthcare stocks. Over a five-year backtest it shows a Sharpe ratio of 1.2 at 10% volatility, before trading costs. The data are point-in-time and include delisted stocks. The researcher tested 100 largely unrelated versions and is presenting the best one. Each month 40% of the book is replaced. Selling an old position and buying its replacement costs 1.5% of the value replaced, both trades included. The researcher proposes a one-year live trial at full size, with the result deciding whether to continue. There is no economic explanation for the signal beyond the backtest. Do you fund it?

<details><summary>Reference answer and rubric</summary>

No. Luck could explain the backtest, and costs remove most of it anyway. With five years of data the standard error of a Sharpe ratio is 1 / sqrt(5) = 0.45. The best of 100 worthless, unrelated signals would be expected to show about 2.5 standard errors, or 1.12. The reported 1.2 barely exceeds that, and at least one worthless version would reach it about 31% of the time. Costs are 40% x 1.5% x 12 = 7.2% a year against 12% gross, leaving 4.8%, or a Sharpe of 0.48 before any allowance for selection. The live trial would not settle it: over one year the standard error is 1.0, twice the signal we hope to see. I would reconsider with an economic reason, rules fixed in advance, a good result in unused data, and turnover low enough to keep costs below a third of gross return.

| Points | Criterion |
|---|---|
| 2 | Declines to fund the strategy at any live size for now. |
| 3 | Adjusts for 100 tries: the best worthless version would be expected to show a Sharpe of about 1.1, or there is roughly a 30% chance that one reaches 1.2 by luck. |
| 3 | Calculates trading costs of about 7.2% a year, leaving about 4.8% net or a Sharpe of about 0.48. |
| 1 | Shows that a one-year trial is uninformative because its standard error is about 1.0. |
| 1 | Sets specific conditions for another look, such as untouched data with rules fixed in advance, an economic reason or lower turnover. |

Critical errors:

- Funds the strategy because it treats the 1.2 Sharpe as significant without adjusting for the 100 versions tested.
- Rejects it mainly for look-ahead or survivorship bias, which the prompt rules out.

</details>
