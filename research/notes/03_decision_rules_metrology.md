# Deciding pass or fail when measurements are uncertain

**Sources:** JCGM 106:2012 (definitions, sections 7 and 8); ILAC-G8:09/2019 (sections 1 to 5);
Pendrill 2014 (key sections); Proszynski 2015 on Baarda's minimal detectable bias (abstract).

**What the standards give us**
- Conformance probability for a limit T, estimate y and standard uncertainty u: p = Phi((T - y)/u) for an
  upper limit. For p = 0.95 the estimate must sit 1.64 u inside the limit (JCGM 106, table 1).
- JCGM 106, figure 6: when the 95% interval crosses the limit, "the conformity cannot be decided without
  knowledge of the PDF for Y".
- Guarded rejection "is often employed when one wants clear evidence that a limit has been exceeded prior
  to taking a negative action". That is exactly the situation of accusing an owner of a violation.
- ILAC-G8 defines non-binary results: pass, conditional pass, conditional fail, fail. It lists the risk for
  each guard band: a band equal to U gives under 2.5% false acceptance; simple acceptance up to 50%.

**What geodesy gives us**
- Baarda's *minimal detectable bias* is the smallest error that a test with a chosen false-alarm rate and
  power can find. Our "smallest provable violation" is the same idea applied to a legal limit:
  (z(1-alpha) + z(power)) x u.

**What it means for us:** the parts of M1 are standard. The contribution is putting them to work on 3D
property checks, and reporting the result to the examiner.
