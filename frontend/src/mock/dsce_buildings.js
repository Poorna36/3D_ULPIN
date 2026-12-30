// A college campus. Written by backend/scripts/campus_records.py; do not edit. Same content as backend/ulpin3d/api/demo/campus.py.
// Outlines: (c) OpenStreetMap contributors, ODbL 1.0. `floors_basis` says whether a person told us the floors, and their height is then
// assumed, or whether both come from the height Google measured from satellite pictures of June 2023 (Open Buildings 2.5D Temporal,
// CC BY 4.0), divided by 3.52 m per floor. `floors_range` then holds the fewest and the most floors that fit that height.

// Buildings nobody told us about and the satellite could not measure either, because they are too small or the estimate is not clear.
// They have an outline and nothing else: no height, no floors and no ID.
export const OUTLINES = [
 {
  "number": 2,
  "osm": "way/348137462",
  "name": "Block 2",
  "lat": 12.908924,
  "lon": 77.565411,
  "footprint": [
   [
    77.5653754,
    12.9089771
   ],
   [
    77.5654702,
    12.9089515
   ],
   [
    77.5654474,
    12.908871
   ],
   [
    77.5653526,
    12.9088965
   ]
  ],
  "height": null
 },
 {
  "number": 3,
  "osm": "way/348137190",
  "name": "Block 3",
  "lat": 12.909007,
  "lon": 77.565586,
  "footprint": [
   [
    77.5655675,
    12.9090525
   ],
   [
    77.5656332,
    12.9090254
   ],
   [
    77.5656053,
    12.9089612
   ],
   [
    77.5655397,
    12.9089883
   ]
  ],
  "height": null
 },
 {
  "number": 4,
  "osm": "way/348137396",
  "name": "Block 4",
  "lat": 12.909208,
  "lon": 77.565619,
  "footprint": [
   [
    77.5656138,
    12.9092365
   ],
   [
    77.5656496,
    12.9092094
   ],
   [
    77.5656252,
    12.9091787
   ],
   [
    77.5655894,
    12.9092058
   ]
  ],
  "height": null
 },
 {
  "number": 8,
  "osm": "way/1271077556",
  "name": "Block 8",
  "lat": 12.909324,
  "lon": 77.566558,
  "footprint": [
   [
    77.5665028,
    12.9093883
   ],
   [
    77.5666308,
    12.9093696
   ],
   [
    77.5666139,
    12.9092597
   ],
   [
    77.5664859,
    12.9092784
   ]
  ],
  "height": null
 },
 {
  "number": 9,
  "osm": "way/1270560981",
  "name": "Block 9",
  "lat": 12.908516,
  "lon": 77.566655,
  "footprint": [
   [
    77.5665349,
    12.9085705
   ],
   [
    77.5667709,
    12.9085773
   ],
   [
    77.5667744,
    12.908461
   ],
   [
    77.5665384,
    12.9084542
   ]
  ],
  "height": null
 },
 {
  "number": 22,
  "osm": "way/347600050",
  "name": "Block 22",
  "lat": 12.90829,
  "lon": 77.566286,
  "footprint": [
   [
    77.5662333,
    12.9083611
   ],
   [
    77.5663376,
    12.9083625
   ],
   [
    77.5663396,
    12.9082194
   ],
   [
    77.5662354,
    12.908218
   ]
  ],
  "height": null
 },
 {
  "number": 23,
  "osm": "way/347600042",
  "name": "Block 23",
  "lat": 12.908383,
  "lon": 77.566423,
  "footprint": [
   [
    77.566389,
    12.9084488
   ],
   [
    77.5664689,
    12.9084418
   ],
   [
    77.5664576,
    12.9083177
   ],
   [
    77.5663776,
    12.9083247
   ]
  ],
  "height": null
 }
];

// Every building of the campus in OpenStreetMap, so that the map layer of the neighbourhood can leave them out.
export const OSM_WAYS = [347171763, 347171767, 347171772, 347171797, 347171800, 347171840, 347171960, 347172250, 347172290, 347172431, 347172446, 347431264, 347431305, 347591682, 347591706, 347591729, 347591751, 347599940, 347600042, 347600050, 347600054, 347600060, 347600065, 347600074, 347600084, 348137190, 348137396, 348137462, 442048031, 1208265154, 1270560968, 1270560973, 1270560974, 1270560975, 1270560981, 1270560982, 1271077556];

export const PARCELS = [
 {
  "parcel_id": "DSCE campus",
  "source_parcel_id": "outline from OpenStreetMap, not a land parcel",
  "country": "India",
  "city": "dsce",
  "coordinates": [
   [
    77.565095,
    12.908715
   ],
   [
    77.565774,
    12.909462
   ],
   [
    77.565846,
    12.909459
   ],
   [
    77.566337,
    12.909438
   ],
   [
    77.566357,
    12.909437
   ],
   [
    77.566783,
    12.909423
   ],
   [
    77.566841,
    12.909444
   ],
   [
    77.56688,
    12.909486
   ],
   [
    77.568053,
    12.909469
   ],
   [
    77.568435,
    12.909171
   ],
   [
    77.568483,
    12.909118
   ],
   [
    77.568566,
    12.909026
   ],
   [
    77.568368,
    12.908245
   ],
   [
    77.568288,
    12.908039
   ],
   [
    77.567987,
    12.907627
   ],
   [
    77.567936,
    12.907308
   ],
   [
    77.566713,
    12.906099
   ],
   [
    77.565929,
    12.906669
   ],
   [
    77.565438,
    12.907078
   ],
   [
    77.565152,
    12.907399
   ],
   [
    77.565009,
    12.907606
   ],
   [
    77.564972,
    12.907706
   ],
   [
    77.564944,
    12.907808
   ],
   [
    77.564925,
    12.907913
   ],
   [
    77.564915,
    12.908019
   ],
   [
    77.564914,
    12.908125
   ],
   [
    77.564923,
    12.908228
   ],
   [
    77.56494,
    12.90833
   ],
   [
    77.564966,
    12.908431
   ],
   [
    77.565001,
    12.908529
   ],
   [
    77.565044,
    12.908624
   ]
  ],
  "elevation_reference": 910.0,
  "source": "Campus outline from OpenStreetMap, not a land parcel",
  "status": "NOT_ASSESSED",
  "data_provenance": "PROXY"
 }
];

const dsceBuildings = [
 {
  "building_id": "DSC-BLD-00001",
  "name": "Block 1",
  "city": "dsce",
  "lat": 12.908636,
  "lon": 77.565358,
  "ground_elevation": 910.0,
  "roof_elevation": 928.5,
  "height": 18.5,
  "floor_count": 5,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   3,
   6
  ],
  "source": "Outline: OpenStreetMap way/347600065. Floors: about 5, probably 3 to 6, estimated, because nobody told us this block: 18.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 19 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00001",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00001-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.7,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00001-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.7,
    "z_max": 917.4,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00001-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 917.4,
    "z_max": 921.1,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00001-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 921.1,
    "z_max": 924.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00001-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 924.8,
    "z_max": 928.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0001",
  "canonical_rid": "INKABLRDSCE001-B0001-B00001-5",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 46.7,
   "d": 17.6,
   "bearing": 9.1
  },
  "footprint": [
   [
    77.5652071,
    12.9083662
   ],
   [
    77.5652234,
    12.9084668
   ],
   [
    77.5652524,
    12.9084623
   ],
   [
    77.5653118,
    12.908828
   ],
   [
    77.5654627,
    12.9088047
   ],
   [
    77.5654016,
    12.9084288
   ],
   [
    77.5653318,
    12.9084395
   ],
   [
    77.5653171,
    12.9083492
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347600065",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00005",
  "name": "Block 5",
  "city": "dsce",
  "lat": 12.908709,
  "lon": 77.565583,
  "ground_elevation": 910.0,
  "roof_elevation": 922.5,
  "height": 12.5,
  "floor_count": 4,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   3,
   6
  ],
  "source": "Outline: OpenStreetMap way/347600084. Floors: about 4, probably 3 to 6, estimated, because nobody told us this block: 12.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 13 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00005",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00005-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.1,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00005-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.1,
    "z_max": 916.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00005-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 916.2,
    "z_max": 919.4,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00005-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 919.4,
    "z_max": 922.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0005",
  "canonical_rid": "INKABLRDSCE001-B0005-B00001-L",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 35.6,
   "d": 27.2,
   "bearing": 9.0
  },
  "footprint": [
   [
    77.5655607,
    12.9089207
   ],
   [
    77.5658088,
    12.9088822
   ],
   [
    77.5657923,
    12.908781
   ],
   [
    77.5656548,
    12.9088023
   ],
   [
    77.5656277,
    12.9086363
   ],
   [
    77.565817,
    12.9086069
   ],
   [
    77.5657978,
    12.9084892
   ],
   [
    77.5654979,
    12.9085356
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347600084",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00006",
  "name": "Block 6",
  "city": "dsce",
  "lat": 12.908763,
  "lon": 77.56595,
  "ground_elevation": 910.0,
  "roof_elevation": 945.0,
  "height": 35.0,
  "floor_count": 10,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   5,
   13
  ],
  "source": "Outline: OpenStreetMap way/347599940. Floors: about 10, probably 5 to 13, estimated, because nobody told us this block: 35 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 35 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00006",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00006-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00006-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.5,
    "z_max": 917.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00006-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 917.0,
    "z_max": 920.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00006-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 920.5,
    "z_max": 924.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00006-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 924.0,
    "z_max": 927.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00006-F05",
    "level_index": 5,
    "label": "Fifth Floor",
    "z_min": 927.5,
    "z_max": 931.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00006-F06",
    "level_index": 6,
    "label": "Sixth Floor",
    "z_min": 931.0,
    "z_max": 934.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00006-F07",
    "level_index": 7,
    "label": "Seventh Floor",
    "z_min": 934.5,
    "z_max": 938.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00006-F08",
    "level_index": 8,
    "label": "Floor 8",
    "z_min": 938.0,
    "z_max": 941.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00006-F09",
    "level_index": 9,
    "label": "Floor 9",
    "z_min": 941.5,
    "z_max": 945.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0006",
  "canonical_rid": "INKABLRDSCE001-B0006-B00001-4",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 38.5,
   "d": 22.3,
   "bearing": 8.1
  },
  "footprint": [
   [
    77.5658661,
    12.9089259
   ],
   [
    77.5660768,
    12.9088969
   ],
   [
    77.5660252,
    12.9085407
   ],
   [
    77.5658979,
    12.9085582
   ],
   [
    77.5659064,
    12.908617
   ],
   [
    77.5658231,
    12.9086285
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347599940",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00007",
  "name": "Block 7",
  "city": "dsce",
  "lat": 12.908931,
  "lon": 77.566444,
  "ground_elevation": 910.0,
  "roof_elevation": 930.0,
  "height": 20.0,
  "floor_count": 6,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   4,
   7
  ],
  "source": "Outline: OpenStreetMap way/347171763. Floors: about 6, probably 4 to 7, estimated, because nobody told us this block: 20 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 20 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00007",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00007-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.3,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00007-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.3,
    "z_max": 916.7,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00007-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 916.7,
    "z_max": 920.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00007-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 920.0,
    "z_max": 923.3,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00007-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 923.3,
    "z_max": 926.6,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00007-F05",
    "level_index": 5,
    "label": "Fifth Floor",
    "z_min": 926.6,
    "z_max": 930.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0007",
  "canonical_rid": "INKABLRDSCE001-B0007-B00001-O",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 56.0,
   "d": 31.4,
   "bearing": 5.2
  },
  "footprint": [
   [
    77.566461,
    12.9091208
   ],
   [
    77.5664712,
    12.9092328
   ],
   [
    77.5666219,
    12.9092197
   ],
   [
    77.5666167,
    12.9091627
   ],
   [
    77.5665795,
    12.909166
   ],
   [
    77.5665625,
    12.9089819
   ],
   [
    77.5666146,
    12.9089774
   ],
   [
    77.5666063,
    12.9088871
   ],
   [
    77.5665538,
    12.9088917
   ],
   [
    77.5665365,
    12.9087042
   ],
   [
    77.5665734,
    12.9087009
   ],
   [
    77.5665679,
    12.9086412
   ],
   [
    77.5662529,
    12.9086688
   ],
   [
    77.5662806,
    12.90897
   ],
   [
    77.5662883,
    12.9090014
   ],
   [
    77.5662999,
    12.9090313
   ],
   [
    77.5663173,
    12.9090584
   ],
   [
    77.5663399,
    12.9090816
   ],
   [
    77.5663666,
    12.9091001
   ],
   [
    77.5663963,
    12.909113
   ],
   [
    77.5664279,
    12.90912
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347171763",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00010",
  "name": "Block 10",
  "city": "dsce",
  "lat": 12.909193,
  "lon": 77.567083,
  "ground_elevation": 910.0,
  "roof_elevation": 919.5,
  "height": 9.5,
  "floor_count": 3,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   3,
   5
  ],
  "source": "Outline: OpenStreetMap way/347172250. Floors: about 3, probably 3 to 5, estimated, because nobody told us this block: 9.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 10 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00010",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00010-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00010-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.2,
    "z_max": 916.3,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00010-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 916.3,
    "z_max": 919.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0010",
  "canonical_rid": "INKABLRDSCE001-B0010-B00001-P",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 22.7,
   "d": 20.2,
   "bearing": 94.9
  },
  "footprint": [
   [
    77.5669873,
    12.9092928
   ],
   [
    77.5671955,
    12.9092752
   ],
   [
    77.5671793,
    12.9090929
   ],
   [
    77.5669711,
    12.9091105
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347172250",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00011",
  "name": "Block 11",
  "city": "dsce",
  "lat": 12.909008,
  "lon": 77.567221,
  "ground_elevation": 910.0,
  "roof_elevation": 922.0,
  "height": 12.0,
  "floor_count": 3,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   2,
   5
  ],
  "source": "Outline: OpenStreetMap way/347171960. Floors: about 3, probably 2 to 5, estimated, because nobody told us this block: 12 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 12 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00011",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00011-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 914.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00011-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 914.0,
    "z_max": 918.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00011-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 918.0,
    "z_max": 922.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0011",
  "canonical_rid": "INKABLRDSCE001-B0011-B00001-I",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 53.2,
   "d": 50.4,
   "bearing": 88.4
  },
  "footprint": [
   [
    77.5675065,
    12.9090744
   ],
   [
    77.5674148,
    12.909074
   ],
   [
    77.5674332,
    12.909254
   ],
   [
    77.5672244,
    12.9092715
   ],
   [
    77.5672032,
    12.90906
   ],
   [
    77.5670131,
    12.9090596
   ],
   [
    77.5669219,
    12.9090321
   ],
   [
    77.5669437,
    12.9089841
   ],
   [
    77.5669608,
    12.9089343
   ],
   [
    77.5669728,
    12.9088831
   ],
   [
    77.5669797,
    12.9088315
   ],
   [
    77.5669815,
    12.9087795
   ],
   [
    77.5669782,
    12.9087275
   ],
   [
    77.567516,
    12.9087354
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347171960",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00012",
  "name": "Block 12",
  "city": "dsce",
  "lat": 12.90853,
  "lon": 77.567833,
  "ground_elevation": 910.0,
  "roof_elevation": 918.0,
  "height": 8.0,
  "floor_count": 2,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   2,
   4
  ],
  "source": "Outline: OpenStreetMap way/347171800. Floors: about 2, probably 2 to 4, estimated, because nobody told us this block: 8 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 8 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00012",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00012-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 914.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00012-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 914.0,
    "z_max": 918.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0012",
  "canonical_rid": "INKABLRDSCE001-B0012-B00001-1",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 40.8,
   "d": 16.1,
   "bearing": 91.0
  },
  "footprint": [
   [
    77.5676468,
    12.9086054
   ],
   [
    77.5680225,
    12.9085989
   ],
   [
    77.5680199,
    12.9084537
   ],
   [
    77.5676442,
    12.9084602
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347171800",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00013",
  "name": "Block 13",
  "city": "dsce",
  "lat": 12.908654,
  "lon": 77.56836,
  "ground_elevation": 910.0,
  "roof_elevation": 932.0,
  "height": 22.0,
  "floor_count": 6,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   3,
   7
  ],
  "source": "Outline: OpenStreetMap way/347171772. Floors: about 6, probably 3 to 7, estimated, because nobody told us this block: 22 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 22 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00013",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00013-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.7,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00013-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.7,
    "z_max": 917.3,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00013-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 917.3,
    "z_max": 921.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00013-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 921.0,
    "z_max": 924.7,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00013-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 924.7,
    "z_max": 928.4,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00013-F05",
    "level_index": 5,
    "label": "Fifth Floor",
    "z_min": 928.4,
    "z_max": 932.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0013",
  "canonical_rid": "INKABLRDSCE001-B0013-B00001-L",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 32.9,
   "d": 31.9,
   "bearing": 100.2
  },
  "footprint": [
   [
    77.5681545,
    12.9088458
   ],
   [
    77.5684513,
    12.9087934
   ],
   [
    77.5683891,
    12.9084585
   ],
   [
    77.568064,
    12.9085158
   ],
   [
    77.5680798,
    12.9086008
   ],
   [
    77.568053,
    12.9086055
   ],
   [
    77.5680625,
    12.9086567
   ],
   [
    77.5680959,
    12.9086508
   ],
   [
    77.5681061,
    12.9087053
   ],
   [
    77.5681645,
    12.908695
   ],
   [
    77.5681559,
    12.908649
   ],
   [
    77.5681972,
    12.9086418
   ],
   [
    77.56819,
    12.9086034
   ],
   [
    77.5682821,
    12.9085872
   ],
   [
    77.5683103,
    12.9087394
   ],
   [
    77.5681403,
    12.9087694
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347171772",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00014",
  "name": "Block 14",
  "city": "dsce",
  "lat": 12.908991,
  "lon": 77.568346,
  "ground_elevation": 910.0,
  "roof_elevation": 930.5,
  "height": 20.5,
  "floor_count": 6,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   4,
   7
  ],
  "source": "Outline: OpenStreetMap way/347171797. Floors: about 6, probably 4 to 7, estimated, because nobody told us this block: 20.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 21 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00014",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00014-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.4,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00014-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.4,
    "z_max": 916.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00014-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 916.8,
    "z_max": 920.3,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00014-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 920.3,
    "z_max": 923.7,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00014-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 923.7,
    "z_max": 927.1,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00014-F05",
    "level_index": 5,
    "label": "Fifth Floor",
    "z_min": 927.1,
    "z_max": 930.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0014",
  "canonical_rid": "INKABLRDSCE001-B0014-B00001-4",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 38.5,
   "d": 19.6,
   "bearing": 100.3
  },
  "footprint": [
   [
    77.568188,
    12.9091095
   ],
   [
    77.568537,
    12.909047
   ],
   [
    77.5685041,
    12.9088723
   ],
   [
    77.568155,
    12.9089348
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347171797",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00015",
  "name": "Sagar Hospital",
  "city": "dsce",
  "lat": 12.907884,
  "lon": 77.565125,
  "ground_elevation": 910.0,
  "roof_elevation": 939.5,
  "height": 29.5,
  "floor_count": 8,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   4,
   9
  ],
  "source": "Outline: OpenStreetMap way/442048031. Floors: about 8, probably 4 to 9, estimated, because nobody told us this block: 29.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 30 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00015",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00015-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.7,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00015-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.7,
    "z_max": 917.4,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00015-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 917.4,
    "z_max": 921.1,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00015-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 921.1,
    "z_max": 924.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00015-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 924.8,
    "z_max": 928.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00015-F05",
    "level_index": 5,
    "label": "Fifth Floor",
    "z_min": 928.5,
    "z_max": 932.1,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00015-F06",
    "level_index": 6,
    "label": "Sixth Floor",
    "z_min": 932.1,
    "z_max": 935.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00015-F07",
    "level_index": 7,
    "label": "Seventh Floor",
    "z_min": 935.8,
    "z_max": 939.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0015",
  "canonical_rid": "INKABLRDSCE001-B0015-B00001-O",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 75.1,
   "d": 21.9,
   "bearing": 175.7
  },
  "footprint": [
   [
    77.5652441,
    12.9082504
   ],
   [
    77.5652093,
    12.9079654
   ],
   [
    77.5652227,
    12.9077406
   ],
   [
    77.5653004,
    12.9075079
   ],
   [
    77.565228,
    12.9074713
   ],
   [
    77.5651851,
    12.9074635
   ],
   [
    77.5651261,
    12.9074791
   ],
   [
    77.5650456,
    12.9078033
   ],
   [
    77.5650242,
    12.9079837
   ],
   [
    77.5650698,
    12.9082321
   ],
   [
    77.56511,
    12.9082556
   ],
   [
    77.5651798,
    12.9082713
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/442048031",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00016",
  "name": "Block 16",
  "city": "dsce",
  "lat": 12.907817,
  "lon": 77.565442,
  "ground_elevation": 910.0,
  "roof_elevation": 924.0,
  "height": 14.0,
  "floor_count": 4,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   3,
   6
  ],
  "source": "Outline: OpenStreetMap way/347600054. Floors: about 4, probably 3 to 6, estimated, because nobody told us this block: 14 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 14 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00016",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00016-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00016-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.5,
    "z_max": 917.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00016-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 917.0,
    "z_max": 920.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00016-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 920.5,
    "z_max": 924.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0016",
  "canonical_rid": "INKABLRDSCE001-B0016-B00001-H",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 23.9,
   "d": 19.4,
   "bearing": 94.4
  },
  "footprint": [
   [
    77.5653387,
    12.9079125
   ],
   [
    77.5655586,
    12.9078958
   ],
   [
    77.5655446,
    12.9077211
   ],
   [
    77.5653248,
    12.9077378
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347600054",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00017",
  "name": "Block 17",
  "city": "dsce",
  "lat": 12.908233,
  "lon": 77.565534,
  "ground_elevation": 910.0,
  "roof_elevation": 923.0,
  "height": 13.0,
  "floor_count": 4,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   3,
   6
  ],
  "source": "Outline: OpenStreetMap way/347600074. Floors: about 4, probably 3 to 6, estimated, because nobody told us this block: 13 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 13 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00017",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00017-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00017-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.2,
    "z_max": 916.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00017-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 916.5,
    "z_max": 919.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00017-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 919.8,
    "z_max": 923.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0017",
  "canonical_rid": "INKABLRDSCE001-B0017-B00001-Z",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 30.5,
   "d": 20.7,
   "bearing": 92.4
  },
  "footprint": [
   [
    77.5656906,
    12.9083581
   ],
   [
    77.5656819,
    12.9081579
   ],
   [
    77.5653801,
    12.9081702
   ],
   [
    77.5653858,
    12.9083012
   ],
   [
    77.5655007,
    12.9082966
   ],
   [
    77.5655037,
    12.9083658
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347600074",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00018",
  "name": "Block 18",
  "city": "dsce",
  "lat": 12.908091,
  "lon": 77.56555,
  "ground_elevation": 910.0,
  "roof_elevation": 918.5,
  "height": 8.5,
  "floor_count": 2,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   2,
   4
  ],
  "source": "Outline: OpenStreetMap way/1270560968. Floors: about 2, probably 2 to 4, estimated, because nobody told us this block: 8.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 9 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00018",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00018-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 914.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00018-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 914.2,
    "z_max": 918.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0018",
  "canonical_rid": "INKABLRDSCE001-B0018-B00001-K",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 17.0,
   "d": 15.5,
   "bearing": 91.9
  },
  "footprint": [
   [
    77.5654843,
    12.9081339
   ],
   [
    77.5654793,
    12.9079861
   ],
   [
    77.5656443,
    12.9079808
   ],
   [
    77.5656466,
    12.9080506
   ],
   [
    77.5656167,
    12.9080515
   ],
   [
    77.5656193,
    12.9081296
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/1270560968",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00019",
  "name": "Block 19",
  "city": "dsce",
  "lat": 12.907578,
  "lon": 77.565593,
  "ground_elevation": 910.0,
  "roof_elevation": 930.5,
  "height": 20.5,
  "floor_count": 6,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   4,
   7
  ],
  "source": "Outline: OpenStreetMap way/347600060. Floors: about 6, probably 4 to 7, estimated, because nobody told us this block: 20.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 21 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00019",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00019-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.4,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00019-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.4,
    "z_max": 916.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00019-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 916.8,
    "z_max": 920.3,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00019-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 920.3,
    "z_max": 923.7,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00019-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 923.7,
    "z_max": 927.1,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00019-F05",
    "level_index": 5,
    "label": "Fifth Floor",
    "z_min": 927.1,
    "z_max": 930.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0019",
  "canonical_rid": "INKABLRDSCE001-B0019-B00001-3",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 63.4,
   "d": 26.0,
   "bearing": 79.8
  },
  "footprint": [
   [
    77.5652911,
    12.9076463
   ],
   [
    77.5658782,
    12.9077502
   ],
   [
    77.565885,
    12.9077141
   ],
   [
    77.5658569,
    12.9077091
   ],
   [
    77.5658942,
    12.9075091
   ],
   [
    77.5653351,
    12.9074101
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347600060",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00020",
  "name": "Block 20",
  "city": "dsce",
  "lat": 12.907602,
  "lon": 77.566084,
  "ground_elevation": 910.0,
  "roof_elevation": 928.5,
  "height": 18.5,
  "floor_count": 5,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   3,
   6
  ],
  "source": "Outline: OpenStreetMap way/1270560975. Floors: about 5, probably 3 to 6, estimated, because nobody told us this block: 18.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 19 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00020",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00020-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.7,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00020-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.7,
    "z_max": 917.4,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00020-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 917.4,
    "z_max": 921.1,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00020-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 921.1,
    "z_max": 924.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00020-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 924.8,
    "z_max": 928.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0020",
  "canonical_rid": "INKABLRDSCE001-B0020-B00001-1",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 25.3,
   "d": 22.7,
   "bearing": 170.7
  },
  "footprint": [
   [
    77.5659329,
    12.9077616
   ],
   [
    77.565977,
    12.9074974
   ],
   [
    77.5662192,
    12.9075357
   ],
   [
    77.5661926,
    12.9076948
   ],
   [
    77.5660272,
    12.9076686
   ],
   [
    77.5660097,
    12.9077737
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/1270560975",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00021",
  "name": "Block 21",
  "city": "dsce",
  "lat": 12.907837,
  "lon": 77.566173,
  "ground_elevation": 910.0,
  "roof_elevation": 929.0,
  "height": 19.0,
  "floor_count": 5,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   3,
   6
  ],
  "source": "Outline: OpenStreetMap way/347591706. Floors: about 5, probably 3 to 6, estimated, because nobody told us this block: 19 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 19 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00021",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00021-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00021-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.8,
    "z_max": 917.6,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00021-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 917.6,
    "z_max": 921.4,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00021-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 921.4,
    "z_max": 925.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00021-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 925.2,
    "z_max": 929.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0021",
  "canonical_rid": "INKABLRDSCE001-B0021-B00001-L",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 31.0,
   "d": 24.3,
   "bearing": 81.9
  },
  "footprint": [
   [
    77.5660154,
    12.9079269
   ],
   [
    77.5662981,
    12.9079662
   ],
   [
    77.56633,
    12.9077481
   ],
   [
    77.5660473,
    12.9077088
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347591706",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00024",
  "name": "Block 24",
  "city": "dsce",
  "lat": 12.907664,
  "lon": 77.566476,
  "ground_elevation": 910.0,
  "roof_elevation": 919.5,
  "height": 9.5,
  "floor_count": 3,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   3,
   5
  ],
  "source": "Outline: OpenStreetMap way/347591682. Floors: about 3, probably 3 to 5, estimated, because nobody told us this block: 9.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 10 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00024",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00024-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00024-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.2,
    "z_max": 916.3,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00024-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 916.3,
    "z_max": 919.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0024",
  "canonical_rid": "INKABLRDSCE001-B0024-B00001-H",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 49.4,
   "d": 19.9,
   "bearing": 81.3
  },
  "footprint": [
   [
    77.5662366,
    12.9077197
   ],
   [
    77.5666866,
    12.9077876
   ],
   [
    77.5667149,
    12.9076093
   ],
   [
    77.5662649,
    12.9075414
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347591682",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00025",
  "name": "Block 25",
  "city": "dsce",
  "lat": 12.90834,
  "lon": 77.566757,
  "ground_elevation": 910.0,
  "roof_elevation": 950.0,
  "height": 40.0,
  "floor_count": 11,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   6,
   14
  ],
  "source": "Outline: OpenStreetMap way/1270560982. Floors: about 11, probably 6 to 14, estimated, because nobody told us this block: 40 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 40 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00025",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00025-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.6,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00025-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.6,
    "z_max": 917.3,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00025-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 917.3,
    "z_max": 920.9,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00025-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 920.9,
    "z_max": 924.6,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00025-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 924.6,
    "z_max": 928.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00025-F05",
    "level_index": 5,
    "label": "Fifth Floor",
    "z_min": 928.2,
    "z_max": 931.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00025-F06",
    "level_index": 6,
    "label": "Sixth Floor",
    "z_min": 931.8,
    "z_max": 935.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00025-F07",
    "level_index": 7,
    "label": "Seventh Floor",
    "z_min": 935.5,
    "z_max": 939.1,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00025-F08",
    "level_index": 8,
    "label": "Floor 8",
    "z_min": 939.1,
    "z_max": 942.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00025-F09",
    "level_index": 9,
    "label": "Floor 9",
    "z_min": 942.8,
    "z_max": 946.4,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00025-F10",
    "level_index": 10,
    "label": "Floor 10",
    "z_min": 946.4,
    "z_max": 950.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0025",
  "canonical_rid": "INKABLRDSCE001-B0025-B00001-Z",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 14.0,
   "d": 13.0,
   "bearing": 86.7
  },
  "footprint": [
   [
    77.5666891,
    12.9083952
   ],
   [
    77.5668182,
    12.9084026
   ],
   [
    77.5668252,
    12.9082852
   ],
   [
    77.5666962,
    12.9082778
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/1270560982",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00026",
  "name": "Block 26",
  "city": "dsce",
  "lat": 12.908254,
  "lon": 77.567439,
  "ground_elevation": 910.0,
  "roof_elevation": 917.2,
  "height": 7.2,
  "floor_count": 2,
  "floors_basis": "told",
  "height_basis": "assumed",
  "source": "Outline: OpenStreetMap way/347591751. Floors: told by a person who knows the campus, not measured. Height: 3.6 m per floor, assumed. Satellite, June 2023: about 9 m",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00026",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00026-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.6,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00026-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.6,
    "z_max": 917.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0026",
  "canonical_rid": "INKABLRDSCE001-B0026-B00001-K",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 30.9,
   "d": 13.1,
   "bearing": 1.0
  },
  "footprint": [
   [
    77.5673805,
    12.9083953
   ],
   [
    77.5675016,
    12.9083934
   ],
   [
    77.5674968,
    12.9081137
   ],
   [
    77.5673757,
    12.9081156
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347591751",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00027",
  "name": "Block 27",
  "city": "dsce",
  "lat": 12.90762,
  "lon": 77.567708,
  "ground_elevation": 910.0,
  "roof_elevation": 942.0,
  "height": 32.0,
  "floor_count": 9,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   4,
   12
  ],
  "source": "Outline: OpenStreetMap way/347171767. Floors: about 9, probably 4 to 12, estimated, because nobody told us this block: 32 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 32 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00027",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00027-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.6,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00027-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.6,
    "z_max": 917.1,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00027-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 917.1,
    "z_max": 920.7,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00027-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 920.7,
    "z_max": 924.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00027-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 924.2,
    "z_max": 927.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00027-F05",
    "level_index": 5,
    "label": "Fifth Floor",
    "z_min": 927.8,
    "z_max": 931.4,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00027-F06",
    "level_index": 6,
    "label": "Sixth Floor",
    "z_min": 931.4,
    "z_max": 934.9,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00027-F07",
    "level_index": 7,
    "label": "Seventh Floor",
    "z_min": 934.9,
    "z_max": 938.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00027-F08",
    "level_index": 8,
    "label": "Floor 8",
    "z_min": 938.5,
    "z_max": 942.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0027",
  "canonical_rid": "INKABLRDSCE001-B0027-B00001-3",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 37.3,
   "d": 33.1,
   "bearing": 102.9
  },
  "footprint": [
   [
    77.5678383,
    12.9076772
   ],
   [
    77.5679154,
    12.9076601
   ],
   [
    77.5678684,
    12.9074584
   ],
   [
    77.567786,
    12.9074767
   ],
   [
    77.5677679,
    12.9074613
   ],
   [
    77.5677033,
    12.9074401
   ],
   [
    77.5676352,
    12.9074446
   ],
   [
    77.5675741,
    12.9074742
   ],
   [
    77.5675293,
    12.9075243
   ],
   [
    77.5675075,
    12.9075873
   ],
   [
    77.5675122,
    12.9076536
   ],
   [
    77.5675425,
    12.9077131
   ],
   [
    77.5675939,
    12.9077568
   ],
   [
    77.5676585,
    12.9077781
   ],
   [
    77.5677265,
    12.9077735
   ],
   [
    77.5677876,
    12.907744
   ],
   [
    77.5678325,
    12.9076939
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347171767",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00028",
  "name": "Block 28",
  "city": "dsce",
  "lat": 12.908186,
  "lon": 77.567757,
  "ground_elevation": 910.0,
  "roof_elevation": 918.5,
  "height": 8.5,
  "floor_count": 2,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   2,
   4
  ],
  "source": "Outline: OpenStreetMap way/347591729. Floors: about 2, probably 2 to 4, estimated, because nobody told us this block: 8.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 9 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00028",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00028-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 914.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00028-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 914.2,
    "z_max": 918.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0028",
  "canonical_rid": "INKABLRDSCE001-B0028-B00001-N",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 47.0,
   "d": 21.7,
   "bearing": 1.2
  },
  "footprint": [
   [
    77.5678611,
    12.9083964
   ],
   [
    77.5678518,
    12.9079713
   ],
   [
    77.5676521,
    12.9079755
   ],
   [
    77.5676614,
    12.9084006
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347591729",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00029",
  "name": "Block 29",
  "city": "dsce",
  "lat": 12.907861,
  "lon": 77.567869,
  "ground_elevation": 910.0,
  "roof_elevation": 925.0,
  "height": 15.0,
  "floor_count": 4,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   2,
   5
  ],
  "source": "Outline: OpenStreetMap way/347172290. Floors: about 4, probably 2 to 5, estimated, because nobody told us this block: 15 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 15 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00029",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00029-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00029-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.8,
    "z_max": 917.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00029-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 917.5,
    "z_max": 921.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00029-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 921.2,
    "z_max": 925.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0029",
  "canonical_rid": "INKABLRDSCE001-B0029-B00001-6",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 51.0,
   "d": 13.2,
   "bearing": 100.5
  },
  "footprint": [
   [
    77.567649,
    12.9079622
   ],
   [
    77.568111,
    12.9078779
   ],
   [
    77.5680884,
    12.9077602
   ],
   [
    77.5676264,
    12.9078445
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347172290",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00030",
  "name": "Block 30",
  "city": "dsce",
  "lat": 12.908083,
  "lon": 77.568052,
  "ground_elevation": 910.0,
  "roof_elevation": 918.5,
  "height": 8.5,
  "floor_count": 2,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   2,
   4
  ],
  "source": "Outline: OpenStreetMap way/347172431. Floors: about 2, probably 2 to 4, estimated, because nobody told us this block: 8.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 9 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00030",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00030-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 914.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00030-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 914.2,
    "z_max": 918.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0030",
  "canonical_rid": "INKABLRDSCE001-B0030-B00001-4",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 29.4,
   "d": 14.0,
   "bearing": 11.4
  },
  "footprint": [
   [
    77.5680157,
    12.9082256
   ],
   [
    77.5681423,
    12.9082009
   ],
   [
    77.5680887,
    12.90794
   ],
   [
    77.5679622,
    12.9079646
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347172431",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00031",
  "name": "Block 31",
  "city": "dsce",
  "lat": 12.908387,
  "lon": 77.568209,
  "ground_elevation": 910.0,
  "roof_elevation": 919.0,
  "height": 9.0,
  "floor_count": 3,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   3,
   5
  ],
  "source": "Outline: OpenStreetMap way/347171840. Floors: about 3, probably 3 to 5, estimated, because nobody told us this block: 9 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 9 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00031",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00031-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00031-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.0,
    "z_max": 916.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00031-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 916.0,
    "z_max": 919.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0031",
  "canonical_rid": "INKABLRDSCE001-B0031-B00001-O",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 33.3,
   "d": 26.5,
   "bearing": 100.7
  },
  "footprint": [
   [
    77.5680684,
    12.9085032
   ],
   [
    77.5683831,
    12.908445
   ],
   [
    77.5683586,
    12.9083189
   ],
   [
    77.5683047,
    12.9083288
   ],
   [
    77.5682814,
    12.9082089
   ],
   [
    77.5680206,
    12.9082572
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347171840",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00032",
  "name": "Block 32",
  "city": "dsce",
  "lat": 12.908118,
  "lon": 77.56825,
  "ground_elevation": 910.0,
  "roof_elevation": 917.0,
  "height": 7.0,
  "floor_count": 2,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   2,
   4
  ],
  "source": "Outline: OpenStreetMap way/347172446. Floors: about 2, probably 2 to 4, estimated, because nobody told us this block: 7 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 7 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00032",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00032-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00032-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.5,
    "z_max": 917.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0032",
  "canonical_rid": "INKABLRDSCE001-B0032-B00001-H",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 14.6,
   "d": 14.5,
   "bearing": 13.5
  },
  "footprint": [
   [
    77.5682009,
    12.9081996
   ],
   [
    77.5683373,
    12.9081674
   ],
   [
    77.5682851,
    12.908037
   ],
   [
    77.5681708,
    12.9080686
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347172446",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00033",
  "name": "Block 33",
  "city": "dsce",
  "lat": 12.907118,
  "lon": 77.565556,
  "ground_elevation": 910.0,
  "roof_elevation": 925.0,
  "height": 15.0,
  "floor_count": 4,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   2,
   5
  ],
  "source": "Outline: OpenStreetMap way/1270560974. Floors: about 4, probably 2 to 5, estimated, because nobody told us this block: 15 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 15 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00033",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00033-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00033-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.8,
    "z_max": 917.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00033-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 917.5,
    "z_max": 921.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00033-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 921.2,
    "z_max": 925.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0033",
  "canonical_rid": "INKABLRDSCE001-B0033-B00001-Z",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 28.7,
   "d": 24.7,
   "bearing": 178.3
  },
  "footprint": [
   [
    77.5654264,
    12.9072839
   ],
   [
    77.5654292,
    12.9071922
   ],
   [
    77.5655625,
    12.9071961
   ],
   [
    77.5654769,
    12.9071075
   ],
   [
    77.5655502,
    12.9070403
   ],
   [
    77.5656357,
    12.9071288
   ],
   [
    77.565641,
    12.9069584
   ],
   [
    77.5657272,
    12.9069609
   ],
   [
    77.5657194,
    12.9072149
   ],
   [
    77.5656376,
    12.9072901
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/1270560974",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00034",
  "name": "Block 34",
  "city": "dsce",
  "lat": 12.907286,
  "lon": 77.565882,
  "ground_elevation": 910.0,
  "roof_elevation": 918.0,
  "height": 8.0,
  "floor_count": 2,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   2,
   4
  ],
  "source": "Outline: OpenStreetMap way/1270560973. Floors: about 2, probably 2 to 4, estimated, because nobody told us this block: 8 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 8 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00034",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00034-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 914.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00034-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 914.0,
    "z_max": 918.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0034",
  "canonical_rid": "INKABLRDSCE001-B0034-B00001-K",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 24.3,
   "d": 17.8,
   "bearing": 82.8
  },
  "footprint": [
   [
    77.5657639,
    12.9073529
   ],
   [
    77.5659888,
    12.9073845
   ],
   [
    77.565995,
    12.907219
   ],
   [
    77.5657821,
    12.9071927
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/1270560973",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00035",
  "name": "Block 35",
  "city": "dsce",
  "lat": 12.90705,
  "lon": 77.566169,
  "ground_elevation": 910.0,
  "roof_elevation": 926.5,
  "height": 16.5,
  "floor_count": 5,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   3,
   6
  ],
  "source": "Outline: OpenStreetMap way/347431305. Floors: about 5, probably 3 to 6, estimated, because nobody told us this block: 16.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 17 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00035",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00035-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.3,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00035-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.3,
    "z_max": 916.6,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00035-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 916.6,
    "z_max": 919.9,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00035-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 919.9,
    "z_max": 923.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00035-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 923.2,
    "z_max": 926.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0035",
  "canonical_rid": "INKABLRDSCE001-B0035-B00001-3",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 68.2,
   "d": 48.0,
   "bearing": 175.4
  },
  "footprint": [
   [
    77.5660716,
    12.9073164
   ],
   [
    77.5660762,
    12.9071499
   ],
   [
    77.5659809,
    12.9071474
   ],
   [
    77.5659862,
    12.9069532
   ],
   [
    77.5659486,
    12.9069448
   ],
   [
    77.5659133,
    12.9069295
   ],
   [
    77.5658863,
    12.9069115
   ],
   [
    77.5658626,
    12.9068896
   ],
   [
    77.5658428,
    12.9068642
   ],
   [
    77.5658275,
    12.906836
   ],
   [
    77.5662714,
    12.9065677
   ],
   [
    77.5664033,
    12.9065673
   ],
   [
    77.566404,
    12.9067586
   ],
   [
    77.5663532,
    12.9067588
   ],
   [
    77.5663553,
    12.9073589
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347431305",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00036",
  "name": "Block 36",
  "city": "dsce",
  "lat": 12.907098,
  "lon": 77.567585,
  "ground_elevation": 910.0,
  "roof_elevation": 940.5,
  "height": 30.5,
  "floor_count": 9,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   4,
   10
  ],
  "source": "Outline: OpenStreetMap way/347431264. Floors: about 9, probably 4 to 10, estimated, because nobody told us this block: 30.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 31 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00036",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00036-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.4,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00036-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.4,
    "z_max": 916.8,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00036-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 916.8,
    "z_max": 920.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00036-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 920.2,
    "z_max": 923.6,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00036-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 923.6,
    "z_max": 927.0,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00036-F05",
    "level_index": 5,
    "label": "Fifth Floor",
    "z_min": 927.0,
    "z_max": 930.3,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00036-F06",
    "level_index": 6,
    "label": "Sixth Floor",
    "z_min": 930.3,
    "z_max": 933.7,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00036-F07",
    "level_index": 7,
    "label": "Seventh Floor",
    "z_min": 933.7,
    "z_max": 937.1,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00036-F08",
    "level_index": 8,
    "label": "Floor 8",
    "z_min": 937.1,
    "z_max": 940.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0036",
  "canonical_rid": "INKABLRDSCE001-B0036-B00001-N",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 70.9,
   "d": 15.2,
   "bearing": 43.1
  },
  "footprint": [
   [
    77.5673107,
    12.9069102
   ],
   [
    77.5677566,
    12.9073783
   ],
   [
    77.5678594,
    12.9072853
   ],
   [
    77.5674134,
    12.9068172
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/347431264",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 },
 {
  "building_id": "DSC-BLD-00037",
  "name": "Block 37",
  "city": "dsce",
  "lat": 12.90651,
  "lon": 77.566978,
  "ground_elevation": 910.0,
  "roof_elevation": 926.5,
  "height": 16.5,
  "floor_count": 5,
  "floors_basis": "estimated",
  "height_basis": "satellite",
  "floors_range": [
   3,
   6
  ],
  "source": "Outline: OpenStreetMap way/1208265154. Floors: about 5, probably 3 to 6, estimated, because nobody told us this block: 16.5 m divided by 3.52 m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about 17 m, estimated by Google from satellite pictures of June 2023, and mostly a few metres too low (experiment E12)",
  "confidence": "UNVERIFIED",
  "validation_status": "NOT_ASSESSED",
  "data_label": "UNVERIFIED",
  "prototype_3d_id": "3D-IN-DSC-00037",
  "provenance": {
   "source_dataset": "OpenStreetMap, ODbL 1.0",
   "crs": "EPSG:4326",
   "status": "UNVERIFIED"
  },
  "floors": [
   {
    "floor_id": "DSC-BLD-00037-F00",
    "level_index": 0,
    "label": "Ground Floor",
    "z_min": 910.0,
    "z_max": 913.3,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00037-F01",
    "level_index": 1,
    "label": "First Floor",
    "z_min": 913.3,
    "z_max": 916.6,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00037-F02",
    "level_index": 2,
    "label": "Second Floor",
    "z_min": 916.6,
    "z_max": 919.9,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00037-F03",
    "level_index": 3,
    "label": "Third Floor",
    "z_min": 919.9,
    "z_max": 923.2,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   },
   {
    "floor_id": "DSC-BLD-00037-F04",
    "level_index": 4,
    "label": "Fourth Floor",
    "z_min": 923.2,
    "z_max": 926.5,
    "confidence": "UNVERIFIED",
    "status": "NOT_ASSESSED"
   }
  ],
  "parent_ulpin": "INKABLRDSCE001",
  "bld_seq": "B0037",
  "canonical_rid": "INKABLRDSCE001-B0037-B00001-6",
  "cls": "B",
  "use": "college",
  "plate": {
   "w": 51.9,
   "d": 21.4,
   "bearing": 77.6
  },
  "footprint": [
   [
    77.5668387,
    12.9063144
   ],
   [
    77.5667113,
    12.9062673
   ],
   [
    77.566376,
    12.90647
   ],
   [
    77.5664324,
    12.9065497
   ],
   [
    77.5667395,
    12.9063693
   ],
   [
    77.5671163,
    12.9066974
   ],
   [
    77.5671861,
    12.9066294
   ]
  ],
  "footprint_source": {
   "dataset": "OpenStreetMap",
   "osm": "way/1208265154",
   "attribution": "ODbL 1.0, (c) OpenStreetMap contributors"
  }
 }
];

export default dsceBuildings;
