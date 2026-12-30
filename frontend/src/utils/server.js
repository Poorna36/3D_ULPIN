// Where the server is. VITE_BACKEND_URL is read when the site is built:
//   an address   that server
//   same         the server that delivers this site, see ULPIN_SITE in .env.example
//   none         a site without a server, such as the public demo. It never tries to reach one, not even on the visitor's own computer
//   (empty)      http://localhost:8000
export function serverAddress(setting) {
  if (setting === 'none') return null;
  return setting === 'same' ? '' : setting || 'http://localhost:8000';
}

export const NO_SERVER = 'This demo page has no server, so nothing was computed. Run the project on your own computer for checks, IDs and uploads.';
export const SERVER = serverAddress(import.meta.env?.VITE_BACKEND_URL);
export const HAS_SERVER = SERVER !== null;

/** `fetch` for a path of the server. Without a server it fails at once and sends nothing. */
export const askServer = (path, options) => (HAS_SERVER ? fetch(`${SERVER}${path}`, options) : Promise.reject(new Error(NO_SERVER)));
