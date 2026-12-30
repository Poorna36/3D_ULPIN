/** Height of a building in words. `height_basis` says where it comes from: stated by a source, estimated from space, or assumed from the floors. */
export function heightText(b) {
  const metres = `${Math.abs(b.height).toFixed(0)} m`;
  return b.height_basis === 'satellite' || b.height_basis === 'assumed' ? `about ${metres}` : metres;
}

/** Floors for a label, such as "9F". An estimate shows what else would fit the height: "about 5F (3 to 6)". */
export const floorsText = (building, unit = 'F') => {
  const [fewest, most] = building?.floors_range || [];
  return most ? `about ${building.floor_count}${unit} (${fewest} to ${most})` : `${building?.floor_count || 1}${unit}`;
};

/** [bottom, top] of a floor in metres above the street, below it negative. Without heights in the record, from the usual storey. */
export const floorSpan = (building, floor, place, storey) => (floor?.z_min != null && floor.z_max != null
  ? [floor.z_min, floor.z_max].map((z) => +(z - (building?.ground_elevation || 0)).toFixed(1) || 0)
  : [storey * Math.max(0, place), storey * (Math.max(0, place) + 1)]);
