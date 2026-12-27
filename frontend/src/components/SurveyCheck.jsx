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

/** Storeys in an uploaded point cloud, compared with the planned floor heights. Nothing is stored. */
export function ScanForm({ onSubmit, loading, answer, disabled }) {
  const [kind, setKind] = useState('scan');
  const [file, setFile] = useState(null);
  const [planned, setPlanned] = useState('');
  const submit = (e) => {
    e.preventDefault();
    onSubmit(file, SURVEYS[kind], planned);
  };
  const name = { ...small, display: 'block', marginBottom: '4px' };
  const field = { width: '100%', fontSize: '12px', padding: '6px 10px' };
  const floors = (answer?.levels || []).filter((v) => v.kind === 'floor');
  return (
    <div className="card" style={{ marginTop: '18px' }}>
      <div style={{ fontWeight: 600, fontSize: '13px' }}>Find the storeys in a scan</div>
      <p style={{ ...small, margin: '4px 0 0' }}>
        Upload a scan of the inside of one building (LAS or LAZ). It is read, answered and forgotten. Tested on simulated scans only.
      </p>
      <form onSubmit={submit} style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px', marginTop: '10px' }}>
        <div>
          <label style={name} htmlFor="scan-file">Point cloud</label>
          <input id="scan-file" type="file" accept=".las,.laz" required onChange={e => setFile(e.target.files[0] || null)} style={{ fontSize: '12px', width: '100%' }} />
        </div>
        <div>
          <label style={name} htmlFor="scan-kind">Scanner</label>
          <select id="scan-kind" className="input-search" style={field} value={kind} onChange={e => setKind(e.target.value)}>
            {['scan', 'phone'].map((k) => <option key={k} value={k}>{SURVEYS[k].name} (assumed error {metres(SURVEYS[k].face)})</option>)}
          </select>
        </div>
        <div style={{ gridColumn: 'span 2' }}>
          <label style={name} htmlFor="scan-plan">Planned floor heights in metres (optional)</label>
          <input id="scan-plan" className="input-search" style={field} value={planned} placeholder="0, 3.0, 6.0, 9.0" onChange={e => setPlanned(e.target.value)} />
        </div>
        <button type="submit" className="btn btn-primary" disabled={disabled || loading || !file} style={{ gridColumn: 'span 2', fontSize: '12px' }}>
          {loading ? 'Reading the scan…' : 'Find the storeys'}
        </button>
      </form>
      {answer && (
        <div className="anim-fade-in" style={{ marginTop: '12px', fontSize: '12px' }}>
          <strong>{answer.note}</strong>
          {answer.floors > 0 && (
            <table style={{ width: '100%', marginTop: '8px', fontSize: '11px', textAlign: 'left' }}>
              <thead><tr><th>Floor</th><th>Height in the scan</th><th>Above the one below</th><th>Error</th></tr></thead>
              <tbody>
                {floors.map((v, k) => (
                  <tr key={v.z}>
                    <td>{k}</td><td>{v.z.toFixed(2)} m</td><td>{k ? `${(v.z - floors[k - 1].z).toFixed(2)} m` : '–'}</td>
                    <td>{v.sigma == null ? 'not known' : `${(v.sigma * 100).toFixed(1)} cm`}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
          {answer.tier_result && <Tier tier={answer.tier_result} open />}
        </div>
      )}
    </div>
  );
}
