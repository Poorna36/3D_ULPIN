import { useEffect, useState } from 'react';
import { exportBuilding } from '../mock/api.js';

const FORMATS = [['cityjson', 'CityJSON 2.0'], ['ladm', 'LADM classes (JSON)']];

export default function CadastreExportModal({ building, onClose }) {
  const [format, setFormat] = useState('cityjson');
  const [result, setResult] = useState({ key: null, text: '', error: null });
  const [copied, setCopied] = useState(false);
  const id = building?.building_id;
  const key = `${id}:${format}`;

  useEffect(() => {
    if (!id) return undefined;
    let current = true;
    exportBuilding(id, format)
      .then(doc => current && setResult({ key, text: JSON.stringify(doc, null, 2), error: null }))
      .catch(error => current && setResult({ key, text: '', error }));
    return () => { current = false; };
  }, [id, format, key]);

  if (!building) return null;
  const loading = result.key !== key;

  const copy = () => {
    navigator.clipboard.writeText(result.text).catch(() => {});
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };
  const download = () => {
    const url = URL.createObjectURL(new Blob([result.text], { type: 'application/json' }));
    const a = document.createElement('a');
    a.href = url;
    a.download = format === 'cityjson' ? `${id}.city.json` : `${id}-ladm.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div className="modal-backdrop anim-fade-in" onClick={onClose}>
      <div className="modal-container glass anim-scale-up" onClick={e => e.stopPropagation()} style={{ maxWidth: '820px', width: '92vw' }}>
        <div className="modal-header">
          <h2 style={{ margin: 0, fontSize: '18px' }}>Export {building.name}</h2>
          <button className="btn-icon" onClick={onClose} title="Close">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <line x1="18" y1="6" x2="6" y2="18"/>
              <line x1="6" y1="6" x2="18" y2="18"/>
            </svg>
          </button>
        </div>

        <div style={{ display: 'flex', gap: '8px', flexWrap: 'wrap', alignItems: 'center', margin: '12px 0' }}>
          {FORMATS.map(([value, name]) => (
            <button key={value} className={`btn ${format === value ? 'btn-primary' : 'btn-ghost'}`} onClick={() => setFormat(value)} style={{ fontSize: '12px' }}>
              {name}
            </button>
          ))}
          <span style={{ flex: 1 }} />
          <button className="btn" onClick={copy} disabled={loading || !result.text} style={{ fontSize: '11px' }}>{copied ? 'Copied' : 'Copy'}</button>
          <button className="btn btn-primary" onClick={download} disabled={loading || !result.text} style={{ fontSize: '11px' }}>Download</button>
        </div>

        <p style={{ fontSize: '12px', color: 'var(--text-secondary)', margin: '0 0 10px' }}>
          Contains only what this record holds: the outline, height and labels. No rights are linked.
        </p>
        {result.error && !loading
          ? <div className="card" role="alert" style={{ fontSize: '12px' }}>{result.error.message}</div>
          : (
            <pre className="mono" style={{ margin: 0, padding: '12px', background: 'rgba(0,0,0,0.5)', borderRadius: '6px', fontSize: '11px',
              maxHeight: '420px', overflowY: 'auto', border: '1px solid var(--border)', color: '#e5e5e5', lineHeight: 1.5 }}>
              {loading ? 'Loading…' : result.text}
            </pre>
          )}
      </div>
    </div>
  );
}
