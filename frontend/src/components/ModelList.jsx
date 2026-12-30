import { useState } from 'react';
import { getModels } from '../mock/api.js';

/** Which models propose something in this project, and how much that is worth. The answer comes from ml/models/models.yaml. */
export function ModelList() {
  const [open, setOpen] = useState(false);
  const [answer, setAnswer] = useState(null);
  const [error, setError] = useState(null);

  const toggle = () => {
    setOpen(o => !o);
    if (!answer) getModels().then(d => { setAnswer(d); setError(null); }, setError);
  };

  return (
    <>
      <button type="button" className="gq-more" aria-expanded={open} onClick={toggle}>{open ? 'Hide' : 'Show'} models</button>
      {open && error && <p className="gq-warn" role="alert">{error.message}</p>}
      {open && answer && (
        <>
          {answer.models.map(m => (
            <div key={m.id} className="gq-item gq-model">
              <span className="gq-title">{m.name}{m.installed ? '' : ' · not installed'}</span>
              <span className="gq-desc">{m.task}. {m.kind}.</span>
              <span className="gq-desc">Measured: {m.measured}.</span>
              <span className="gq-desc">India: {m.india}.</span>
              {!m.installed && <span className="gq-desc">To install: <code>{m.to_install}</code></span>}
            </div>
          ))}
          <p className="gq-note">{answer.note}</p>
        </>
      )}
    </>
  );
}
