import { useState } from 'react';
import { boxSolid } from '../utils/geometry.js';

/** Assumed standard errors in metres, to try out. `datum` is the error that shifts the whole survey at once. */
const SURVEYS = {
  scan: { name: 'Laser scan inside the building', evidence: 'E3', face: 0.02, datum: 0.02 },
  phone: { name: 'Phone scan inside the building', evidence: 'E3', face: 0.10, datum: 0.10 },
  drone: { name: 'Drone photos from outside', evidence: 'E1', face: 0.05, datum: 0.03 },
};

const small = { fontSize: '11px', color: 'var(--text-secondary)' };
const BADGE = { PASS: 'valid', FAIL: 'invalid', WARN: 'review', UNVERIFIABLE: 'draft' };
const metres = (v) => (v < 1 ? `${(v * 100).toFixed(0)} cm` : `${v.toFixed(1)} m`);

export function Finding({ finding: f }) {
  return (
    <div style={{ padding: '6px 0', borderTop: '1px solid var(--border)', fontSize: '11px' }}>
      <span className={`badge badge-${BADGE[f.status]}`} style={{ marginRight: '8px' }}>{f.status}</span>
      <span className="mono">{f.predicate}</span>
      <div style={{ marginTop: '3px' }}>{f.recommendation}</div>
      {f.sigma > 0 && f.unit === 'm' && (
        <div style={small}>
          Error of this value: {metres(f.sigma)}. Smallest violation it could prove: {metres(f.smallest_provable)}.
        </div>
      )}
    </div>
  );
}

export function Tier({ tier, open = tier.status !== 'PASS' }) {
  return (
    <details className="card" open={open} style={{ marginTop: '10px', padding: '8px 12px' }}>
      <summary style={{ cursor: 'pointer', fontSize: '12px' }}>
        <strong>{tier.tier}</strong>{' '}
        <span className={`badge badge-${BADGE[tier.status]}`}>{tier.status}</span>
        <span style={{ ...small, marginLeft: '8px' }}>{tier.findings.length} checks</span>
      </summary>
      {tier.findings.map(f => <Finding key={f.finding_id} finding={f} />)}
    </details>
  );
}

/** Survey evidence for a registered object: what was seen, and how exact the survey is. */
export function SurveyForm({ rid, onSubmit, loading, box, BoxFields, onBox }) {
  const [kind, setKind] = useState('scan');
  const survey = SURVEYS[kind];
  const submit = (e) => {
    e.preventDefault();
    onSubmit(rid, {
      evidence_class: survey.evidence, source: `Sandbox: ${survey.name}`, data_provenance: 'SYNTHETIC', geometry: boxSolid(box),
      position_error: { xy: survey.face, z: survey.face, datum_xy: survey.datum, datum_z: survey.datum, source: kind },
    });
  };
  return (
    <form onSubmit={submit} style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px', marginTop: '10px' }}>
      <div style={{ gridColumn: 'span 2' }}>
        <label style={{ ...small, display: 'block', marginBottom: '4px' }}>Survey</label>
        <select className="input-search" style={{ width: '100%', fontSize: '12px', padding: '6px 10px' }} value={kind} onChange={e => setKind(e.target.value)}>
          {Object.entries(SURVEYS).map(([key, s]) => (
            <option key={key} value={key}>{s.name} (assumed error {metres(s.face)}, evidence class {s.evidence})</option>
          ))}
        </select>
      </div>
      <BoxFields box={box} onChange={onBox} />
      <button type="submit" className="btn btn-primary" disabled={loading || !rid} style={{ gridColumn: 'span 2', fontSize: '12px' }}>
        {loading ? 'Comparing…' : 'Compare what the survey saw with the registered shape'}
      </button>
    </form>
  );
}
