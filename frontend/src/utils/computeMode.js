/**
 * Performance mode: Auto, Normal GPU or High-end GPU.
 *
 * Two machines are involved. The graphics card of this device draws the globe;
 * the server runs the models. Both are detected on their own, and both are shown.
 * Neither falls back silently.
 *
 * Choice order: ?compute=<mode> in the URL, then the saved choice, then Auto.
 * The choice travels with every survey job, so it never changes for other users.
 */
export const COMPUTE_MODES = {
  auto: { id: 'auto', label: 'Auto', summary: 'Uses High-end only where the hardware allows it.' },
  normal: { id: 'normal', label: 'Normal GPU', summary: 'Runs on any computer: small models, graphics that suit this device.' },
  high: { id: 'high', label: 'High-end GPU', summary: 'Large models on a server with an NVIDIA card of 8 GB or more, and Ultra graphics on this screen.' },
};
const STORAGE_KEY = 'tesseract.computeMode';

export function resolveCompute(search = typeof window !== 'undefined' ? window.location.search : '', storage = globalThis.localStorage) {
  const url = new URLSearchParams(search).get('compute');
  if (url && COMPUTE_MODES[url]) return { choice: url, source: 'url' };
  try {
    const saved = storage?.getItem(STORAGE_KEY);
    if (saved && COMPUTE_MODES[saved]) return { choice: saved, source: 'saved' };
  } catch { /* private mode */ }
  return { choice: 'auto', source: 'auto' };
}

export function saveCompute(choice, storage = globalThis.localStorage) {
  try { storage?.setItem(STORAGE_KEY, choice); } catch { /* private mode */ }
}

/**
 * Graphics that belong to a mode. Auto and Normal keep the automatic choice, which never picks Ultra. High-end uses
 * Ultra, but only on a card the automatic choice rates High: on a weaker one the page would hardly move.
 */
export const graphicsFor = (choice, detected) => (choice === 'high' && detected === 'high' ? 'ultra' : 'auto');

/** One line about each machine. `server` is the answer of GET /api/compute, or null when it cannot be reached. */
export function describeMachines(detected, server, choice) {
  const cards = server?.hardware?.gpus?.map(g => (g.memory_gb ? `${g.name}, ${g.memory_gb} GB` : g.name)).join('; ');
  return {
    screen: detected.gpu || 'no graphics card found',
    screenWarning: choice === 'high' && detected.id !== 'high'
      ? `This screen cannot run Ultra graphics (${detected.reason}). You can still force it below.` : '',    server: !server ? 'not reachable' : `${cards || 'no graphics card'} → ${server.choice.label}`,
    warning: server?.choice?.warning || '',
  };
}
