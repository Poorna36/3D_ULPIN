"""H4: which finding should an examiner look at first?

By default findings are sorted by severity, then by how strong the evidence is. After enough real decisions a small
model learns which findings examiners confirm. It changes only the order, never a verdict. Whether it helps is measured
in experiment E9.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple

import numpy as np

from ulpin3d.validation.explain import ExplainObject

SEVERITY = {"FAIL": 3.0, "WARN": 2.0, "UNVERIFIABLE": 1.0, "PASS": 0.0}
TIERS = ("T0", "T1", "T2", "T3", "T4")
MIN_DECISIONS = 200          # with 50 decisions the learned order was worse than sorting by severity (experiment E9)


@dataclass
class RankedFinding:
    finding: ExplainObject
    score: float
    rank: int


def _excess(f: ExplainObject) -> float:
    """Size beyond the limit in standard errors. Exact data has no error, so any excess counts as very strong."""
    if f.limit is None:
        return 0.0
    beyond = abs(f.magnitude) - abs(f.limit)
    return beyond / f.sigma if f.sigma else math.copysign(20.0, beyond) if beyond else 0.0


def features(f: ExplainObject) -> List[float]:
    return [SEVERITY[f.status], *(float(f.tier == t) for t in TIERS), math.log1p(abs(f.magnitude)),
            float(np.clip(_excess(f), -20, 20)), 1.0 - (f.probability if f.probability is not None else 0.5),
            float(f.sigma is None), math.log1p(f.sigma or 0.0)]


class FindingRanker:
    def __init__(self, seed: int = 0):
        self.seed = seed
        self._model = None

    @property
    def learned(self) -> bool:
        return self._model is not None

    def learn(self, decisions: Sequence[Tuple[ExplainObject, bool]], at_least: int = MIN_DECISIONS) -> bool:
        """Learn from (finding, confirmed by an examiner). Returns False when there is too little to learn from.

        Only experiment E9 lowers `at_least`: it measures what too few decisions do.
        """
        answers = [bool(c) for _, c in decisions]
        if len(answers) < at_least or min(answers.count(True), answers.count(False)) < 5:
            return False
        from sklearn.linear_model import LogisticRegression
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler
        self._model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=self.seed))
        self._model.fit(np.array([features(f) for f, _ in decisions]), answers)
        return True

    def scores(self, findings: Sequence[ExplainObject]) -> np.ndarray:
        if self._model is not None and findings:
            return self._model.predict_proba(np.array([features(f) for f in findings]))[:, 1]
        return np.array([SEVERITY[f.status] + 0.5 * (1 + math.tanh(_excess(f) / 5)) * 0.99 for f in findings])

    def rank(self, findings: Sequence[ExplainObject], limit: Optional[int] = None) -> List[RankedFinding]:
        score = self.scores(findings)
        order = np.argsort(-score, kind="stable")[:limit]
        return [RankedFinding(findings[i], round(float(score[i]), 4), n) for n, i in enumerate(order, 1)]
