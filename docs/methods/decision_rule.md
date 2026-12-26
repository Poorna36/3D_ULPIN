# M1: a decision rule that knows its limits

Code: `backend/ulpin3d/validation/decision.py`. Measured in E3 and E4.

## Problem

A survey says a wall stands 2.90 m from the boundary, and 3.00 m are required. Is that a violation? It depends on how exact the survey is, and usual
rules get this wrong in two ways:

* **Fixed limits** treat the measurement as the truth. Buildings that keep the limit are accused, in our simulations in up to 100% of surveys.
* **"Within two standard errors is fine"** sounds careful but rewards bad surveys: the larger the error, the easier it is to pass.

## Rule

Let *y* be the measured value, *T* the limit and *u* the standard error of *y*. The probability that the true value keeps the limit is

p = Φ((T − y) / u)

following JCGM 106:2012, with every true value considered equally likely beforehand. Then

| Result | When |
|---|---|
| PASS | the rule is met with at least 95% probability |
| FAIL | a violation is proven with at least 95% probability |
| UNVERIFIABLE | neither |

For a two-sided limit such as "within ±15 cm", a violation has to be proven on one side. Otherwise a hopeless survey would "prove" violations, because the
chance of lying inside a narrow band is always small. Our own first version had this fault.

Exact data, such as two plans, has *u* = 0 and is compared directly. An unknown *u* always gives UNVERIFIABLE.

## What the evidence is worth

Each result carries two more numbers:

* **Smallest provable violation**: (z₀.₉₅ + z₀.₉₀) · u ≈ 2.93 u. A violation of this size is found with 90% certainty at 5% false alarms. Geodesy knows it as
  Baarda's minimal detectable bias.
* **Accuracy needed**: for an open case, the standard error with which a new survey would settle it, if it measured the same value.

So the answer is not "cannot tell" but "this survey could only prove 15 cm; one with an error of 6 cm would settle it".

| Standard error | Smallest provable violation |
|---|---|
| 2 cm | 6 cm |
| 5 cm | 15 cm |
| 10 cm | 29 cm |
| 1.5 m | 4.4 m, more than one storey |
| 5.9 m (a global satellite dataset, Asia) | 17 m |

## Where errors come from

`PositionError` separates the error of a single wall or floor from the error that shifts the whole survey. The second kind cancels between two objects of
the same survey, does not shrink with more points, and is never forgotten between two surveys. A wall that two flats of one survey share is one wall: it
cannot overlap itself.

The rule trusts these numbers. When the real error is twice the stated one, false alarms rise from 5% to 20.5% (E4), so the stated error has to come from check points and
not from the software alone.

## Many checks at once

A building has many storeys, walls and neighbours. If each were tested at 5%, a correct building would often be accused somewhere. The 5% are therefore
divided among the checks of one kind.

## What is new

Three-way decisions and probabilities of conformity are standard in metrology. A probability with an inconclusive result has been proposed for flat areas
(Subashini et al. 2026, not evaluated). We found no earlier work that reports the smallest provable violation for property rules, applies one rule to
overlap, storeys, outline, setback and area, and measures the result.
