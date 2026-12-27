/** Height of a building in words. `height_basis` says where it comes from: stated by a source, estimated from space, or assumed from the floors. */
export function heightText(b) {
  const metres = `${Math.abs(b.height).toFixed(0)} m`;
  return b.height_basis === 'satellite' || b.height_basis === 'assumed' ? `about ${metres}` : metres;
}
