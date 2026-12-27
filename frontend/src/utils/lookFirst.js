// Which finding should an examiner look at first? The server sorts them (POST /api/findings/order); without it, severity decides.

const RANK = { FAIL: 0, WARN: 1, UNVERIFIABLE: 2 };

/** What the order depends on, and what a decision is stored with. */
export const factsOf = (finding, tier) => ({ tier, predicate: finding.rule_id || '', status: finding.severity });

/** All open findings of all tiers, the most severe first. */
export function openFindings(tiers) {
  return (tiers || []).flatMap((t) => t.findings.map((f) => ({ ...f, tier: t.tier })))
    .sort((a, b) => (RANK[a.severity] ?? 3) - (RANK[b.severity] ?? 3));
}

export const orderRequest = (findings) => ({ findings: findings.map((f) => ({ finding_id: f.finding_id, ...factsOf(f, f.tier) })) });

/** The findings in the order of the server's answer. Findings that it does not name stay behind the others. */
export function inOrder(findings, answer) {
  if (!answer) return findings;
  const place = new Map(answer.finding_ids.map((k, i) => [k, i]));
  return [...findings].sort((a, b) => (place.get(a.finding_id) ?? Infinity) - (place.get(b.finding_id) ?? Infinity) || 0);
}

/** One sentence about how the order came about. */
export function howSorted(answer) {
  if (!answer) return 'Sorted by severity.';
  if (answer.learned) return `Order learned from ${answer.decisions} decisions of examiners. It changes no result.`;
  return `Sorted by severity. After ${answer.decisions_needed} decisions of examiners the order is learned from them. So far: ${answer.decisions}.`;
}
