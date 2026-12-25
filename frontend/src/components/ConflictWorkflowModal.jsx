import { useState } from 'react';

// Worked examples of how the checks reason. The numbers are invented for teaching and no example
// refers to a real building, owner or corridor.
const SCENARIOS = [
  {
    id: 'drain',
    name: 'Storm drain under a basement',
    subtitle: 'A utility corridor crosses private space and no right for it is recorded',
    classes: ['P (parking level)', 'I (utility)'],
    basis: 'Whether an easement exists is a legal question. The check can only say that none is recorded.',
    steps: [
      'Find utility objects (class I) whose box touches the basement.',
      'Compute the shared volume. Example: 14.2 m³, with an error of 1.1 m³.',
      'Compare with the limit of 0 m³: the overlap is real even after allowing for the error.',
      'Look for a recorded easement between the two objects: none found.',
    ],
    result: 'FAIL',
    why: 'The overlap is larger than its measurement error and no right explains it. An examiner decides what follows.',
  },
  {
    id: 'metro',
    name: 'New tower beside a metro tunnel',
    subtitle: 'Mumbai Metro Line 3 has a 50 m approval zone on each side',
    classes: ['B (building)', 'T (tunnel)'],
    basis: 'MMRC public notice, reported November 2025. Section 21 of the 1978 Act separately allows a ban on building within at most 20 m.',
    steps: [
      'Measure the shortest distance from the foundation to the tunnel. Example: 48.2 m.',
      'The tunnel position comes from a plan, with an example error of 3 m.',
      'The probability that the true distance is under 50 m is 73%.',
    ],
    result: 'UNVERIFIABLE',
    why: 'The evidence cannot tell on which side of the limit the building lies. A tunnel survey would settle it.',
  },
  {
    id: 'stack',
    name: 'Two tunnels below one parcel',
    subtitle: 'Why a flat map is not enough',
    classes: ['S (surface parcel)', 'T (upper tunnel)', 'T (lower tunnel)'],
    basis: 'No legal rule is being tested. The example shows the geometry.',
    steps: [
      'Both tunnels fall inside the same parcel on a 2D map.',
      'Compare their heights. Example: 16 m and 32 m below ground.',
      'Compute the shared volume of the two solids: 0 m³.',
    ],
    result: 'PASS',
    why: 'The tunnels are separate objects with their own IDs, although the 2D map shows one spot.',
  },
];

const BADGE = { PASS: 'valid', FAIL: 'invalid', UNVERIFIABLE: 'review' };

export default function ConflictWorkflowModal({ onClose }) {
  const [selected, setSelected] = useState(SCENARIOS[0].id);
  const s = SCENARIOS.find(x => x.id === selected);
  const small = { fontSize: '11px', color: 'var(--text-secondary)' };

  return (
    <div className="modal-backdrop anim-fade-in" onClick={onClose}>
      <div className="modal-container glass anim-scale-up" onClick={e => e.stopPropagation()} style={{ maxWidth: '820px', width: '92vw' }}>
        <div className="modal-header">
          <div>
            <span className="badge badge-draft">TEACHING EXAMPLES, INVENTED NUMBERS</span>
            <h2 style={{ margin: '6px 0 0 0', fontSize: '18px' }}>How a 3D property conflict is checked</h2>
          </div>
          <button className="btn-icon" onClick={onClose} title="Close">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <line x1="18" y1="6" x2="6" y2="18"/>
              <line x1="6" y1="6" x2="18" y2="18"/>
            </svg>
          </button>
        </div>

        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(180px, 1fr))', gap: '8px', margin: '16px 0' }}>
          {SCENARIOS.map(x => (
            <button key={x.id} className={`card ${selected === x.id ? 'card--active' : ''}`} onClick={() => setSelected(x.id)}
                    style={{ textAlign: 'left', padding: '10px', cursor: 'pointer',
                      border: `1px solid ${selected === x.id ? '#e5e5e5' : 'rgba(255,255,255,0.08)'}` }}>
              <span className={`badge badge-${BADGE[x.result]}`} style={{ fontSize: '9px' }}>{x.result}</span>
              <div style={{ fontWeight: 600, fontSize: '12px', marginTop: '6px', lineHeight: 1.25 }}>{x.name}</div>
            </button>
          ))}
        </div>

        <div className="card">
          <h3 style={{ margin: 0, fontSize: '16px' }}>{s.name}</h3>
          <div style={{ ...small, fontSize: '12px', marginTop: '2px' }}>{s.subtitle}</div>
          <div style={{ display: 'flex', gap: '4px', flexWrap: 'wrap', margin: '12px 0' }}>
            {s.classes.map(c => <span key={c} className="badge badge-primary" style={{ fontSize: '10px' }}>{c}</span>)}
          </div>
          <ol style={{ fontSize: '12px', lineHeight: 1.6, paddingLeft: '18px', margin: '0 0 12px' }}>
            {s.steps.map(step => <li key={step}>{step}</li>)}
          </ol>
          <div style={{ fontSize: '12px', lineHeight: 1.5 }}>
            <span className={`badge badge-${BADGE[s.result]}`}>{s.result}</span> {s.why}
          </div>
          <div style={{ ...small, marginTop: '10px' }}><strong>Basis:</strong> {s.basis}</div>
        </div>
      </div>
    </div>
  );
}
