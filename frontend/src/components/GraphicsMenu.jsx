import { useEffect, useRef, useState } from 'react';
import { QUALITY_ORDER, QUALITY_PRESETS } from '../utils/graphicsQuality.js';
import { COMPUTE_MODES, describeMachines } from '../utils/computeMode.js';
import { getCompute } from '../mock/api.js';
import { ModelList } from './ModelList.jsx';
import './GraphicsMenu.css';

/**
 * Performance menu: the mode for models and graphics, and below it the graphics
 * presets for those who want to set them on their own.
 *
 * `quality` = { id, choice, source, detected } from resolveQuality(), `compute` =
 * { choice, source } from resolveCompute(). onChange(choice) sets the graphics
 * ('auto' or a preset id), onComputeChange(choice) the mode.
 */
export default function GraphicsMenu({ quality, onChange, compute, onComputeChange }) {
  const [server, setServer] = useState(null);
  const [details, setDetails] = useState(false);
  const [open, setOpen] = useState(false);
  const [frameMs, setFrameMs] = useState(null);
  const ref = useRef(null);

  useEffect(() => {
    if (!open) return undefined;
    const close = (e) => { if (!ref.current?.contains(e.target)) setOpen(false); };
    const esc = (e) => { if (e.key === 'Escape') setOpen(false); };
    document.addEventListener('pointerdown', close);
    document.addEventListener('keydown', esc);
    return () => { document.removeEventListener('pointerdown', close); document.removeEventListener('keydown', esc); };
  }, [open]);

  useEffect(() => {
    if (!open) return undefined;
    let current = true;
    getCompute(compute.choice).then(d => { if (current) setServer(d); }, () => { if (current) setServer(null); });
    return () => { current = false; };
  }, [open, compute.choice]);

  // Cost of a frame while the menu is open. The viewer renders on demand, so
  // frames per second would read low whenever the globe is idle; time per
  // frame reflects the preset's real cost.
  useEffect(() => {
    if (!open) return undefined;
    const viewer = window.__CESIUM_VIEWER__;
    if (!viewer || viewer.isDestroyed?.()) return undefined;
    const samples = [];
    let t0 = 0;
    const removePre = viewer.scene.preRender.addEventListener(() => { t0 = performance.now(); });
    const removePost = viewer.scene.postRender.addEventListener(() => {
      if (t0) samples.push(performance.now() - t0);
      if (samples.length > 60) samples.shift();
    });
    viewer.scene.requestRender();
    const timer = setInterval(() => {
      if (samples.length) setFrameMs(samples.reduce((a, b) => a + b, 0) / samples.length);
    }, 1000);
    return () => { removePre(); removePost(); clearInterval(timer); };
  }, [open]);

  const current = QUALITY_PRESETS[quality.id];
  const pick = (choice) => { onChange(choice); };
  const machines = describeMachines(quality.detected, server, compute.choice);

  return (
    <div className="gq" ref={ref}>
      <button type="button" className="gq-pill" aria-haspopup="menu" aria-expanded={open}
              onClick={() => setOpen(o => !o)} title="Performance: models and graphics">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"
             strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <rect x="2" y="4" width="20" height="13" rx="2" /><path d="M8 21h8M12 17v4" />
        </svg>
        <span>Performance: {COMPUTE_MODES[compute.choice].label}</span>
      </button>

      {open && (
        <div className="gq-menu" role="menu">
          <div className="gq-head">
            <strong>Performance</strong>
            {frameMs != null && (
              <span className={`gq-fps${frameMs > 33 ? ' is-low' : ''}`} title="Average time to draw a frame">
                {frameMs.toFixed(0)} ms / frame
              </span>
            )}
          </div>
          {Object.values(COMPUTE_MODES).map(m => (
            <button type="button" key={m.id} role="menuitemradio" aria-checked={compute.choice === m.id}
                    className={`gq-item${compute.choice === m.id ? ' is-active' : ''}`} onClick={() => onComputeChange(m.id)}>
              <span className="gq-title">{m.label}</span>
              <span className="gq-desc">{m.summary}</span>
            </button>
          ))}
          {machines.warning && <p className="gq-warn" role="status">{machines.warning} {server.choice.reason}</p>}
          {machines.screenWarning && <p className="gq-warn" role="status">{machines.screenWarning}</p>}
          <dl className="gq-machines">
            <dt>This screen</dt><dd>{machines.screen} → {current.label} graphics</dd>
            <dt>Server</dt><dd>{machines.server}</dd>
          </dl>
          <p className="gq-note">The mode changes speed and how good proposals are. Checks and IDs are the same in every mode.</p>

          <ModelList />

          <button type="button" className="gq-more" aria-expanded={details} onClick={() => setDetails(d => !d)}>
            {details ? 'Hide' : 'Show'} graphics settings
          </button>
          {details && <>
          <button type="button" role="menuitemradio" aria-checked={quality.choice === 'auto'}
                  className={`gq-item${quality.choice === 'auto' ? ' is-active' : ''}`} onClick={() => pick('auto')}>
            <span className="gq-title">Auto · {QUALITY_PRESETS[quality.detected.id].label}</span>
            <span className="gq-desc">Detected: {quality.detected.reason}</span>
          </button>
          {QUALITY_ORDER.map(id => {
            const p = QUALITY_PRESETS[id];
            const active = quality.choice === id;
            return (
              <button type="button" key={id} role="menuitemradio" aria-checked={active}
                      className={`gq-item${active ? ' is-active' : ''}`} onClick={() => pick(id)}>
                <span className="gq-title">{p.label}</span>
                <span className="gq-desc">{p.summary}</span>
              </button>
            );
          })}
          {quality.source === 'url' && (
            <p className="gq-note">Set by <code>?quality={quality.id}</code> in the address bar.</p>
          )}
          </>}
          <p className="gq-note">Applies immediately. Your choice is remembered on this device.</p>
        </div>
      )}
    </div>
  );
}
