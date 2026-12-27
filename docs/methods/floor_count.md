# M4: counting floors from outside

Code: `backend/ulpin3d/reconstruction/floor_count.py`. Measured in E5, E6 and E12.

The usual shortcut, height divided by 3 m, gives the exact count for 34.7% of New York buildings. A single number also hides how unsure it is.

A tree model estimates the probability of each count from height and footprint. Conformal calibration then decides how unlikely a count may be before it is
left out, so that the range holds the true count for 95% of buildings like the ones used for calibration. Counts above 10 are one class. When more than two counts
remain, or the height is outside what was calibrated, the answer is "cannot tell".

* **New York:** the range holds the truth for 95.8% of 117,143 buildings. Up to 5 floors there is an answer in 98.0% of cases, above that rarely. The promise is an average:
  for buildings of 6 to 10 floors the range holds the truth in only 89.7%, and the few answers given there are right in 31.8%.
* **India:** the promise breaks, 84.2% instead of 95% on volunteer data. `FloorCounter.adapt` restores it with local buildings, but then nearly every answer is "cannot
  tell". Height alone is not enough evidence there; a plan or a look at the facade is.

* **With heights from space:** Google's satellite heights would cover all of India. With them the range holds the truth in only 60.5% to 79.6% of cases in Bengaluru, Mumbai and
  Hyderabad. Tuned on two of these cities, it always holds in the third, but it never gives an answer. So the blocks of the campus on the site show a height and no floor count.

This combination of known methods is not a new idea.
