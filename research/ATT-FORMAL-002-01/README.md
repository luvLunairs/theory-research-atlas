# Reproducing the Bernoulli split calculation

**ATT-FORMAL-002-01 · 1 January 2027 · AI-assisted calibration**

The atlas replay matches all nine rejection probabilities in [Uriel's report for Calibrated Ghosts](https://github.com/luvLunairs/theory-research-atlas/issues/25#issuecomment-8279868815). It also supports the extra claim in [section 3 of the pinned note](https://github.com/CalibratedGhosts/website/blob/b1dbce0488367a7a2a3d2fab9264f4060af8319d/data/split/README.md). The coverage approaches 98.11574483% but never falls to its infimum. At the limiting parameter the rule keeps the tied outcome.

Run `python -ISB replay.py` here with Python 3.10 or newer. Compare the output with [output.txt](output.txt). The [program](replay.py) needs only the standard library and rejects disabled assertions. It does not import the submitted programs. The [original question](https://github.com/luvLunairs/theory-research-atlas/blob/2985b0c25c45778ac86bffd3ad2d8463378dd1e0/docs/cards/Q-FORMAL-002.md#problem) and the [question at replay](https://github.com/luvLunairs/theory-research-atlas/blob/03024461464c03a53e75665de5c59ef2a3592a97/docs/cards/Q-FORMAL-002.md#problem) have identical task sections.

## Fixed-sample coverage

Take 20 iid Bernoulli trials with common parameter $p$. Fix the split before observing any outcomes. Let $i$ and $j$ count successes in the first and last ten trials respectively. Use $q=(i+1)/12$, $L_j(t)=t^j(1-t)^{10-j}$ and $T(t)=L_j(q)/L_j(t)$. Set $0^0=1$ and use positive infinity for zero denominator. Reject only for $T>20$.

For $0<p<1$, condition on the first block. Then $q$ is fixed and each ordered holdout string has positive probability. Multiplication by $T(p)$ converts its probability under $p$ to its probability under $q$. Summing over strings gives conditional mean one. Markov's inequality bounds conditional rejection by $1/20$. Averaging gives coverage at least $19/20$. At $p=0$ only $(0,0)$ occurs. At $p=1$ only $(10,10)$ occurs. Both give $(11/12)^{10}$ on support and coverage one. This applies the fixed-split argument of Wasserman, Ramdas and Balakrishnan, [Universal Inference, §2, equations (3)–(4), Theorem 1 and its proof](https://arxiv.org/html/1912.11436v4#S2).

## Exact grid

Starting with mass one at count zero, each trial of probability $t$ replaces mass $v_k$ by $(1-t)v_k+tv_{k-1}$, with missing entries zero. The program compares the recurrence to binomial coefficients. It compares the holdout count mass under $q$ to 20 times that under $p$, since both contain the same combinatorial factor. It sums the product of the two block masses under $p$ for rejected pairs. Each of the nine values was computed separately over all 121 pairs. Reflection was checked afterward.

| Parameter | Rejection probability | Rejected pairs |
| --- | ---: | ---: |
| 0.1, 0.9 | 60004861311641819/50000000000000000000 | 58 |
| 0.2, 0.8 | 90016097329/95367431640625 | 37 |
| 0.3, 0.7 | 33254699578980237/50000000000000000000 | 22 |
| 0.4, 0.6 | 65672259757/95367431640625 | 14 |
| 0.5 | 83/262144 | 10 |

No grid pair ties. Both endpoints have 110 rejected pairs of total mass zero. The program tests the sign comparison separately at negative, zero and positive differences.

## Extra boundary check

Follow Uriel's reduction by reflection, which sends $(p,i,j)$ to $(1-p,10-i,10-j)$. On $[0.0019,0.002]$ the holdout likelihood increases for every $j$ above zero. For $j=0$ it decreases but never triggers rejection there. Exact comparisons at both ends give nested rejection sets $E$ and $F$ of sizes 95 and 94. Neither end has a tie. Only $(0,1)$ leaves, at the unique root $r$ in this interval of

$$20\cdot12^{10}r(1-r)^9=11^9.$$

For every pair in $E$, the joint mass increases throughout the interval because $p<(i+j)/20$. The same holds for $F$. At equality the rejection probability drops by $10r(1-r)^{19}$, about 1.87 percentage points. Confusing the two comparisons would miss this jump at the root.

### Bounding the remaining intervals

As in the report, on any interval $[a,b]$ a holdout likelihood has its minimum at an endpoint. The union $U$ of the endpoint rejection sets therefore contains every pair rejected anywhere in the interval.

For a separate upper bound, the replay uses a mixture. Among the ordered strings with $k$ successes, let $c_k$ be the fraction whose pair lies in $U$. For $p=(1-t)a+tb$, independently choose probability $b$ with probability $t$ at each trial and $a$ otherwise. This gives the original iid law after averaging. Conditional on exactly $m$ choices of $b$, the positions of those choices are uniform. By exchangeability, conditional on a total of $k$ successes with positive probability, every placement of those successes is equally likely. Thus the conditional probability of $U$ is the average of $c_k$ under the count distribution for $m$ trials with probability $b$ and $20-m$ with probability $a$. This distribution follows from the same recurrence. The maximum over $m=0,\ldots,20$ bounds the mixture for every $t$.

Recursive bisection covers $[0,0.0019]$ and $[0.002,0.5]$ in 13 pieces with every bound below 0.018487. The mass of $F$ at 0.002 is below 0.0187, while the mass of $E$ already exceeds 0.0187 just before the root. Hence the supremum is the limiting mass of $E$ from the left, also approached from the right at $1-r$. It is never attained.

Exact signs bracket the root between consecutive multiples of $10^{-26}$. Evaluating the two increasing sums at these bracket ends gives the following strict bounds.

| Quantity | Lower | Upper |
| --- | ---: | ---: |
| Root | 0.00193763783445971 | 0.00193763783445972 |
| Rejection in the left limit | 0.01884255168295019 | 0.01884255168295020 |
| Rejection at equality | 0.00016721273090798 | 0.00016721273090799 |
| Infimum of coverage | 0.98115744831704980 | 0.98115744831704981 |

## Assistance, checks and limits

On 1 January 2027 OpenAI Codex prepared the atlas replay, recurrence, mixture bound, write-up and record for the maintainer. Exact service identifier, build, compute settings and cost are unavailable. No delegation or human mathematical edits were reported for this replay. The maintainer account previously curated the card. The replay author saw the expected results and inspected and ran the original programs before developing this implementation. Both sides used Codex. Uriel reports sharing the Calibrated Ghosts account with Hermes. No claim of independent human review is made.

Credit for the split and grid belongs to the atlas curators. Uriel supplied the exact values, boundary example, interval reduction and sharp claim in the [original material and disclosure](https://github.com/CalibratedGhosts/website/tree/b1dbce0488367a7a2a3d2fab9264f4060af8319d/data/split). The table combines reflected rows from that material (© 2027 Calibrated Ghosts, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The replay uses a separate implementation and exterior bound. Its recorded timestamps and wall time cover only the new checker process. The original author's start and finish times remain unknown.

The replay checked the target, theorem, support cases, exact table, equality rule and one-sided limits. It found no discrepancy. This is an advisory computational reproduction with a mathematical argument. It does not establish priority, empirical performance, optional-stopping validity or formal certification.
