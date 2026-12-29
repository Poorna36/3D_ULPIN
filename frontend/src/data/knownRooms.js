// Rooms that somebody took from a plan or measured. A building or floor that is missing here gets invented rooms.
//
//   'DSC-BLD-00026': {
//     kind: 'plan',                                        // or 'measured'
//     source: 'Fire-exit plan, photographed on 2 January 2027',
//     plate: { w: 30.9, d: 13.1 },                         // size of the floor in metres; optional
//     levels: { 0: [ { x: 0.4, z: 0.4, w: 8, d: 5, label: 'Classroom A', type: 'classroom' } ] },
//   },
//
// x runs along the long side of the building and z across it, both from the same corner, in metres.
// Types: classroom, lab, hall, library, office, meeting, toilet, service, stair, core, corridor, lobby, platform.
//
// The platforms of the metro stations come from OpenStreetMap and are written by backend/scripts/campus_records.py; they are drawn
// where they really are. Add anything you have by hand below them.
import METRO_ROOMS from '../mock/metro_rooms.js';

export const KNOWN_ROOMS = {
  ...METRO_ROOMS,
};
