/** Closed box as a triangulated solid, faces pointing outwards, in metres from the parcel origin. */
export function boxSolid({ width, depth, height, x = 0, y = 0, z = 0 }) {
  const vertices = [];
  for (const dx of [0, width]) for (const dy of [0, depth]) for (const dz of [0, height]) vertices.push([x + dx, y + dy, z + dz]);
  return {
    type: 'Solid',
    vertices,
    faces: [[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1],
      [2, 3, 7], [2, 7, 6], [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]],
  };
}

/** Signed volume of a triangulated solid; positive when the faces point outwards. */
export function signedVolume({ vertices, faces }) {
  return faces.reduce((sum, [a, b, c]) => {
    const [p, q, r] = [vertices[a], vertices[b], vertices[c]];
    return sum + (p[0] * (q[1] * r[2] - q[2] * r[1]) - p[1] * (q[0] * r[2] - q[2] * r[0]) + p[2] * (q[0] * r[1] - q[1] * r[0])) / 6;
  }, 0);
}
