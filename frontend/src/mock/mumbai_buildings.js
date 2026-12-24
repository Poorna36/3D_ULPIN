// Demonstration records: Mumbai. Same content as src/ulpin3d/api/demo/store.py.
// Names, positions, heights and floor counts were compiled by the project team without recording the
// source, so they are UNVERIFIED (or SYNTHETIC) and NOT_ASSESSED. No rights, approvals or findings.

const mumbaiBuildings = [
  {
    "building_id": "MUM-BLD-00001",
    "name": "Lodha World One",
    "city": "mumbai",
    "lat": 18.9986,
    "lon": 72.8306,
    "ground_elevation": 8.5,
    "roof_elevation": 450,
    "height": 441.5,
    "floor_count": 117,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-a1b2c3d4e5f6",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00001-F00",
        "level_index": 0,
        "label": "Ground Grand Lobby",
        "z_min": 8.5,
        "z_max": 13.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00001-F01",
        "level_index": 1,
        "label": "Floor 1 — Banquet Atrium",
        "z_min": 13.5,
        "z_max": 18,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00001-F06",
        "level_index": 6,
        "label": "Podium Clubhouse & Pool",
        "z_min": 36,
        "z_max": 41.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00001-F40",
        "level_index": 40,
        "label": "Floor 40 — Sky Residences",
        "z_min": 160,
        "z_max": 163.8,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00001-F75",
        "level_index": 75,
        "label": "Floor 75 — Sky Lounge",
        "z_min": 290,
        "z_max": 294.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00001-F117",
        "level_index": 117,
        "label": "Floor 117 — Observatory",
        "z_min": 445,
        "z_max": 450,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00001-B1",
        "level_index": -1,
        "label": "Basement P1 (Valet)",
        "z_min": 4.5,
        "z_max": 8.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00001-B2",
        "level_index": -2,
        "label": "Basement P2 (Resident)",
        "z_min": 0.5,
        "z_max": 4.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00001-B3",
        "level_index": -3,
        "label": "Basement P3 (Services)",
        "z_min": -3.5,
        "z_max": 0.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000001",
    "canonical_rid": "IN-MH-MUM-0000-B0001-B00001-3",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0001-B00001-3",
        "z_range": [
          0,
          441.5
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0001-L00001-T",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "117 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0001-U00101-A",
        "z_range": [
          4,
          431.5
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0001-C00001-D",
        "z_range": [
          0,
          441.5
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0001-P00001-W",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0001-A00001-U",
        "z_range": [
          441.5,
          466.5
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00002",
    "name": "Lodha World View",
    "city": "mumbai",
    "lat": 18.9992,
    "lon": 72.8315,
    "ground_elevation": 8.5,
    "roof_elevation": 286.1,
    "height": 277.6,
    "floor_count": 73,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-c4d5e6f7a8b9",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00002-F00",
        "level_index": 0,
        "label": "Ground Podium Access",
        "z_min": 8.5,
        "z_max": 13,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00002-F01",
        "level_index": 1,
        "label": "Floor 1 Residences",
        "z_min": 13,
        "z_max": 16.8,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00002-F73",
        "level_index": 73,
        "label": "Floor 73 — Penthouse",
        "z_min": 281.5,
        "z_max": 286.1,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000002",
    "canonical_rid": "IN-MH-MUM-0000-B0002-B00001-N",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0002-B00001-N",
        "z_range": [
          0,
          277.6
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0002-L00001-C",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "73 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0002-U00101-U",
        "z_range": [
          4,
          267.6
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0002-C00001-X",
        "z_range": [
          0,
          277.6
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0002-P00001-F",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0002-A00001-D",
        "z_range": [
          277.6,
          302.6
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00003",
    "name": "Lodha World Crest",
    "city": "mumbai",
    "lat": 18.998,
    "lon": 72.8298,
    "ground_elevation": 8.5,
    "roof_elevation": 231.5,
    "height": 223,
    "floor_count": 57,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-d5e6f7a8b9c1",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00003-F00",
        "level_index": 0,
        "label": "Ground Floor Atrium",
        "z_min": 8.5,
        "z_max": 12.8,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00003-F57",
        "level_index": 57,
        "label": "Floor 57 Penthouse",
        "z_min": 227,
        "z_max": 231.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000003",
    "canonical_rid": "IN-MH-MUM-0000-B0003-B00001-6",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0003-B00001-6",
        "z_range": [
          0,
          223
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0003-L00001-W",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "57 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0003-U00101-D",
        "z_range": [
          4,
          213
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0003-C00001-G",
        "z_range": [
          0,
          223
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0003-P00001-8",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0003-A00001-X",
        "z_range": [
          223,
          248
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00004",
    "name": "Palais Royale (Worli Naka)",
    "city": "mumbai",
    "lat": 18.9942,
    "lon": 72.8265,
    "ground_elevation": 9,
    "roof_elevation": 329,
    "height": 320,
    "floor_count": 88,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-e6f7a8b9c0d2",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00004-F00",
        "level_index": 0,
        "label": "Ground Entrance Foyer",
        "z_min": 9,
        "z_max": 14.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00004-P14",
        "level_index": 14,
        "label": "Podium 14 (Transfer)",
        "z_min": 65,
        "z_max": 71,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00004-F50",
        "level_index": 50,
        "label": "Sky Gym & Amenity",
        "z_min": 195,
        "z_max": 200,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00004-F88",
        "level_index": 88,
        "label": "Rooftop Crown",
        "z_min": 324,
        "z_max": 329,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000004",
    "canonical_rid": "IN-MH-MUM-0000-B0004-B00001-Q",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0004-B00001-Q",
        "z_range": [
          0,
          320
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0004-L00001-F",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "88 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0004-U00101-X",
        "z_range": [
          4,
          310
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0004-C00001-0",
        "z_range": [
          0,
          320
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0004-P00001-S",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0004-A00001-G",
        "z_range": [
          320,
          345
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00005",
    "name": "Lokhandwala Minerva",
    "city": "mumbai",
    "lat": 18.9868,
    "lon": 72.8214,
    "ground_elevation": 8,
    "roof_elevation": 309,
    "height": 301,
    "floor_count": 78,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-f7a8b9c0d1e3",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00005-F00",
        "level_index": 0,
        "label": "Ground Lobby",
        "z_min": 8,
        "z_max": 13,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00005-P10",
        "level_index": 10,
        "label": "Podium Level 10",
        "z_min": 48,
        "z_max": 53,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00005-F78",
        "level_index": 78,
        "label": "Sky Villa Penthouse",
        "z_min": 304,
        "z_max": 309,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000005",
    "canonical_rid": "IN-MH-MUM-0000-B0005-B00001-9",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0005-B00001-9",
        "z_range": [
          0,
          301
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0005-L00001-8",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "78 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0005-U00101-G",
        "z_range": [
          4,
          291
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0005-C00001-J",
        "z_range": [
          0,
          301
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0005-P00001-B",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0005-A00001-0",
        "z_range": [
          301,
          326
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00006",
    "name": "The Park — Lodha Kiara",
    "city": "mumbai",
    "lat": 19.0068,
    "lon": 72.8228,
    "ground_elevation": 9,
    "roof_elevation": 277,
    "height": 268,
    "floor_count": 78,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-a8b9c0d1e2f4",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00006-F00",
        "level_index": 0,
        "label": "Ground Entrance Foyer",
        "z_min": 9,
        "z_max": 13.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00006-F05",
        "level_index": 5,
        "label": "Elevated Urban Park",
        "z_min": 27,
        "z_max": 32.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000006",
    "canonical_rid": "IN-MH-MUM-0000-B0006-B00001-T",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0006-B00001-T",
        "z_range": [
          0,
          268
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0006-L00001-S",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "78 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0006-U00101-0",
        "z_range": [
          4,
          258
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0006-C00001-2",
        "z_range": [
          0,
          268
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0006-P00001-V",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0006-A00001-J",
        "z_range": [
          268,
          293
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00007",
    "name": "Indiabulls Sky Forest",
    "city": "mumbai",
    "lat": 18.9965,
    "lon": 72.829,
    "ground_elevation": 8.5,
    "roof_elevation": 289.5,
    "height": 281,
    "floor_count": 60,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-b9c0d1e2f3a5",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00007-F00",
        "level_index": 0,
        "label": "Ground Floor Atrium",
        "z_min": 8.5,
        "z_max": 13.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000007",
    "canonical_rid": "IN-MH-MUM-0000-B0007-B00001-C",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0007-B00001-C",
        "z_range": [
          0,
          281
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0007-L00001-B",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "60 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0007-U00101-J",
        "z_range": [
          4,
          271
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0007-C00001-M",
        "z_range": [
          0,
          281
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0007-P00001-E",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0007-A00001-2",
        "z_range": [
          281,
          306
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00008",
    "name": "One Avighna Park",
    "city": "mumbai",
    "lat": 19.0018,
    "lon": 72.8395,
    "ground_elevation": 10,
    "roof_elevation": 256,
    "height": 246,
    "floor_count": 64,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-c0d1e2f3a4b6",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00008-F00",
        "level_index": 0,
        "label": "Ground Lobby",
        "z_min": 10,
        "z_max": 14.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00008-F09",
        "level_index": 9,
        "label": "Podium Sports Club",
        "z_min": 46,
        "z_max": 51,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000008",
    "canonical_rid": "IN-MH-MUM-0000-B0008-B00001-W",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0008-B00001-W",
        "z_range": [
          0,
          246
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0008-L00001-V",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "64 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0008-U00101-2",
        "z_range": [
          4,
          236
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0008-C00001-5",
        "z_range": [
          0,
          246
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0008-P00001-Y",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0008-A00001-M",
        "z_range": [
          246,
          271
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00009",
    "name": "Three Sixty West — Tower B (Residences)",
    "city": "mumbai",
    "lat": 19.0058,
    "lon": 72.819,
    "ground_elevation": 8,
    "roof_elevation": 380,
    "height": 372,
    "floor_count": 85,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-d1e2f3a4b5c7",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00009-F00",
        "level_index": 0,
        "label": "Ground Lobby & Driveway",
        "z_min": 8,
        "z_max": 13.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00009-F85",
        "level_index": 85,
        "label": "Sky Penthouse",
        "z_min": 374,
        "z_max": 380,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000009",
    "canonical_rid": "IN-MH-MUM-0000-B0009-B00001-F",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0009-B00001-F",
        "z_range": [
          0,
          372
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0009-L00001-E",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "85 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0009-U00101-M",
        "z_range": [
          4,
          362
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0009-C00001-P",
        "z_range": [
          0,
          372
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0009-P00001-H",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0009-A00001-5",
        "z_range": [
          372,
          397
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00010",
    "name": "Three Sixty West — Tower A (The Ritz-Carlton)",
    "city": "mumbai",
    "lat": 19.005,
    "lon": 72.8182,
    "ground_elevation": 8,
    "roof_elevation": 268,
    "height": 260,
    "floor_count": 52,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-e2f3a4b5c6d8",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00010-F00",
        "level_index": 0,
        "label": "Hotel Grand Lobby",
        "z_min": 8,
        "z_max": 14,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000010",
    "canonical_rid": "IN-MH-MUM-0000-B0010-B00001-N",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0010-B00001-N",
        "z_range": [
          0,
          260
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0010-L00001-C",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "52 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0010-U00101-U",
        "z_range": [
          4,
          250
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0010-C00001-X",
        "z_range": [
          0,
          260
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0010-P00001-F",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0010-A00001-D",
        "z_range": [
          260,
          285
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00011",
    "name": "Antilia (Altamount Road)",
    "city": "mumbai",
    "lat": 18.9648,
    "lon": 72.8081,
    "ground_elevation": 12,
    "roof_elevation": 185,
    "height": 173,
    "floor_count": 27,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-b7c8d9e0f1a2",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00011-F00",
        "level_index": 0,
        "label": "Ground Grand Foyer",
        "z_min": 12,
        "z_max": 18,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00011-P01",
        "level_index": 1,
        "label": "Podium Car Storage P1-P6",
        "z_min": 18,
        "z_max": 52,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00011-F07",
        "level_index": 7,
        "label": "Hanging Gardens Level",
        "z_min": 52,
        "z_max": 60,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00011-F12",
        "level_index": 12,
        "label": "Ballroom & Guest Suites",
        "z_min": 88,
        "z_max": 98,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00011-F27",
        "level_index": 27,
        "label": "Triple Helipad Deck",
        "z_min": 178,
        "z_max": 185,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00011-B1",
        "level_index": -1,
        "label": "Subterranean Vault & B1",
        "z_min": 6,
        "z_max": 12,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000011",
    "canonical_rid": "IN-MH-MUM-0000-B0011-B00001-6",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0011-B00001-6",
        "z_range": [
          0,
          173
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0011-L00001-W",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "27 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0011-U00101-D",
        "z_range": [
          4,
          163
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0011-C00001-G",
        "z_range": [
          0,
          173
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0011-P00001-8",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0011-A00001-X",
        "z_range": [
          173,
          198
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00012",
    "name": "The Imperial — Tower 1",
    "city": "mumbai",
    "lat": 18.9686,
    "lon": 72.8136,
    "ground_elevation": 10,
    "roof_elevation": 266,
    "height": 256,
    "floor_count": 60,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-f3a4b5c6d7e9",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00012-F00",
        "level_index": 0,
        "label": "Ground Lobby",
        "z_min": 10,
        "z_max": 14.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00012-F60",
        "level_index": 60,
        "label": "Floor 60 Penthouse",
        "z_min": 260,
        "z_max": 266,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000012",
    "canonical_rid": "IN-MH-MUM-0000-B0012-B00001-Q",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0012-B00001-Q",
        "z_range": [
          0,
          256
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0012-L00001-F",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "60 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0012-U00101-X",
        "z_range": [
          4,
          246
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0012-C00001-0",
        "z_range": [
          0,
          256
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0012-P00001-S",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0012-A00001-G",
        "z_range": [
          256,
          281
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00013",
    "name": "The Imperial — Tower 2",
    "city": "mumbai",
    "lat": 18.9692,
    "lon": 72.8142,
    "ground_elevation": 10,
    "roof_elevation": 266,
    "height": 256,
    "floor_count": 60,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-a4b5c6d7e8f0",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00013-F00",
        "level_index": 0,
        "label": "Ground Lobby",
        "z_min": 10,
        "z_max": 14.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000013",
    "canonical_rid": "IN-MH-MUM-0000-B0013-B00001-9",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0013-B00001-9",
        "z_range": [
          0,
          256
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0013-L00001-8",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "60 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0013-U00101-G",
        "z_range": [
          4,
          246
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0013-C00001-J",
        "z_range": [
          0,
          256
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0013-P00001-B",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0013-A00001-0",
        "z_range": [
          256,
          281
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00014",
    "name": "Nathani Heights (Mumbai Central)",
    "city": "mumbai",
    "lat": 18.9715,
    "lon": 72.8202,
    "ground_elevation": 9,
    "roof_elevation": 271,
    "height": 262,
    "floor_count": 72,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-b5c6d7e8f9a1",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00014-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 9,
        "z_max": 13,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000014",
    "canonical_rid": "IN-MH-MUM-0000-B0014-B00001-T",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0014-B00001-T",
        "z_range": [
          0,
          262
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0014-L00001-S",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "72 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0014-U00101-0",
        "z_range": [
          4,
          252
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0014-C00001-2",
        "z_range": [
          0,
          262
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0014-P00001-V",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0014-A00001-J",
        "z_range": [
          262,
          287
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00015",
    "name": "MMRDA Headquarters",
    "city": "mumbai",
    "lat": 19.0655,
    "lon": 72.8677,
    "ground_elevation": 9.5,
    "roof_elevation": 82.5,
    "height": 73,
    "floor_count": 20,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-c3d4e5f6a7b8",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00015-F00",
        "level_index": 0,
        "label": "Civic Reception & Atrium",
        "z_min": 9.5,
        "z_max": 14,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00015-F01",
        "level_index": 1,
        "label": "Metropolitan Planning Wing",
        "z_min": 14,
        "z_max": 18,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00015-F20",
        "level_index": 20,
        "label": "Commissioner Executive Board",
        "z_min": 78,
        "z_max": 82.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000015",
    "canonical_rid": "IN-MH-MUM-0000-B0015-B00001-C",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0015-B00001-C",
        "z_range": [
          0,
          73
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0015-L00001-B",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "20 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0015-U00101-J",
        "z_range": [
          4,
          63
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0015-C00001-M",
        "z_range": [
          0,
          73
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0015-P00001-E",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0015-A00001-2",
        "z_range": [
          73,
          98
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00016",
    "name": "Jio World Centre & NMACC",
    "city": "mumbai",
    "lat": 19.0628,
    "lon": 72.8654,
    "ground_elevation": 9,
    "roof_elevation": 94,
    "height": 85,
    "floor_count": 18,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-c6d7e8f9a0b2",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00016-F00",
        "level_index": 0,
        "label": "Grand Exhibition Concourse",
        "z_min": 9,
        "z_max": 16,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00016-F04",
        "level_index": 4,
        "label": "The Grand Theatre (NMACC)",
        "z_min": 30,
        "z_max": 42,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000016",
    "canonical_rid": "IN-MH-MUM-0000-B0016-B00001-W",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0016-B00001-W",
        "z_range": [
          0,
          85
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0016-L00001-V",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "18 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0016-U00101-2",
        "z_range": [
          4,
          75
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0016-C00001-5",
        "z_range": [
          0,
          85
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0016-P00001-Y",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0016-A00001-M",
        "z_range": [
          85,
          110
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00017",
    "name": "ICICI Bank Regional Headquarters (BKC)",
    "city": "mumbai",
    "lat": 19.0664,
    "lon": 72.8682,
    "ground_elevation": 9.5,
    "roof_elevation": 91.5,
    "height": 82,
    "floor_count": 21,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-d7e8f9a0b1c3",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00017-F00",
        "level_index": 0,
        "label": "Banking Atrium",
        "z_min": 9.5,
        "z_max": 14.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000017",
    "canonical_rid": "IN-MH-MUM-0000-B0017-B00001-F",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0017-B00001-F",
        "z_range": [
          0,
          82
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0017-L00001-E",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "21 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0017-U00101-M",
        "z_range": [
          4,
          72
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0017-C00001-P",
        "z_range": [
          0,
          82
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0017-P00001-H",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0017-A00001-5",
        "z_range": [
          82,
          107
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00018",
    "name": "One BKC Commercial Complex",
    "city": "mumbai",
    "lat": 19.0635,
    "lon": 72.8628,
    "ground_elevation": 9,
    "roof_elevation": 87,
    "height": 78,
    "floor_count": 19,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-e8f9a0b1c2d4",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00018-F00",
        "level_index": 0,
        "label": "Ground Commercial Lobby",
        "z_min": 9,
        "z_max": 13.8,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000018",
    "canonical_rid": "IN-MH-MUM-0000-B0018-B00001-8",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0018-B00001-8",
        "z_range": [
          0,
          78
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0018-L00001-Y",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "19 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0018-U00101-5",
        "z_range": [
          4,
          68
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0018-C00001-I",
        "z_range": [
          0,
          78
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0018-P00001-Z",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0018-A00001-P",
        "z_range": [
          78,
          103
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00019",
    "name": "Air India Building (Nariman Point)",
    "city": "mumbai",
    "lat": 18.9288,
    "lon": 72.8236,
    "ground_elevation": 4.5,
    "roof_elevation": 112.5,
    "height": 108,
    "floor_count": 23,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-f9a0b1c2d3e5",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00019-F00",
        "level_index": 0,
        "label": "Ground Marine Drive Foyer",
        "z_min": 4.5,
        "z_max": 9.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-BLD-00019-F23",
        "level_index": 23,
        "label": "Floor 23 — Centaur Crown",
        "z_min": 107,
        "z_max": 112.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000019",
    "canonical_rid": "IN-MH-MUM-0000-B0019-B00001-S",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0019-B00001-S",
        "z_range": [
          0,
          108
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0019-L00001-H",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "23 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0019-U00101-P",
        "z_range": [
          4,
          98
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0019-C00001-1",
        "z_range": [
          0,
          108
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0019-P00001-K",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0019-A00001-I",
        "z_range": [
          108,
          133
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-BLD-00020",
    "name": "Express Towers (Nariman Point)",
    "city": "mumbai",
    "lat": 18.9272,
    "lon": 72.8228,
    "ground_elevation": 4.5,
    "roof_elevation": 109.5,
    "height": 105,
    "floor_count": 25,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-a0b1c2d3e4f6",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "MUM-BLD-00020-F00",
        "level_index": 0,
        "label": "Ground Entrance Gallery",
        "z_min": 4.5,
        "z_max": 9,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000020",
    "canonical_rid": "IN-MH-MUM-0000-B0020-B00001-Q",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0020-B00001-Q",
        "z_range": [
          0,
          105
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0020-L00001-F",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "25 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0020-U00101-X",
        "z_range": [
          4,
          95
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0020-C00001-0",
        "z_range": [
          0,
          105
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0020-P00001-S",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0020-A00001-G",
        "z_range": [
          105,
          130
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-INF-00001",
    "name": "Mumbai Metro Line 3 — BKC Underground Station",
    "city": "mumbai",
    "lat": 19.0645,
    "lon": 72.866,
    "ground_elevation": 9,
    "roof_elevation": 9,
    "height": -18.5,
    "floor_count": 3,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-UG-d5e6f7a8b9c0",
    "data_label": "SYNTHETIC",
    "is_underground": true,
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "SYNTHETIC"
    },
    "floors": [
      {
        "floor_id": "MUM-INF-00001-U1",
        "level_index": -1,
        "label": "Concourse & Ticketing Mezzanine",
        "z_min": 2,
        "z_max": 9,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-INF-00001-U2",
        "level_index": -2,
        "label": "Plant & Auxiliary Substation",
        "z_min": -4,
        "z_max": 2,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-INF-00001-U3",
        "level_index": -3,
        "label": "Island Platform & Track Tunnel",
        "z_min": -9.5,
        "z_max": -4,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000021",
    "canonical_rid": "IN-MH-MUM-0000-B0021-B00001-9",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0021-B00001-9",
        "z_range": [
          0,
          -18.5
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0021-L00001-8",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "3 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0021-U00101-G",
        "z_range": [
          4,
          -28.5
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0021-C00001-J",
        "z_range": [
          0,
          -18.5
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0021-P00001-B",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0021-A00001-0",
        "z_range": [
          -18.5,
          6.5
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-INF-00002",
    "name": "Mumbai Metro Line 3 — Worli / Acharya Atre Chowk Station",
    "city": "mumbai",
    "lat": 19.0062,
    "lon": 72.828,
    "ground_elevation": 8.5,
    "roof_elevation": 8.5,
    "height": -20.2,
    "floor_count": 3,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-UG-b1c2d3e4f5a6",
    "data_label": "SYNTHETIC",
    "is_underground": true,
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "SYNTHETIC"
    },
    "floors": [
      {
        "floor_id": "MUM-INF-00002-U1",
        "level_index": -1,
        "label": "Subterranean Concourse",
        "z_min": 1.5,
        "z_max": 8.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-INF-00002-U2",
        "level_index": -2,
        "label": "Platform Deep Tunnel",
        "z_min": -11.7,
        "z_max": 1.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000022",
    "canonical_rid": "IN-MH-MUM-0000-B0022-B00001-T",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0022-B00001-T",
        "z_range": [
          0,
          -20.2
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0022-L00001-S",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "3 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0022-U00101-0",
        "z_range": [
          4,
          -30.2
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0022-C00001-2",
        "z_range": [
          0,
          -20.2
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0022-P00001-V",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0022-A00001-J",
        "z_range": [
          -20.2,
          4.800000000000001
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-INF-00003",
    "name": "Mumbai Coastal Road — Subsea Twin Tunnels",
    "city": "mumbai",
    "lat": 18.955,
    "lon": 72.806,
    "ground_elevation": 2,
    "roof_elevation": 2,
    "height": -25,
    "floor_count": 2,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-UG-c2d3e4f5a6b7",
    "data_label": "SYNTHETIC",
    "is_underground": true,
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "SYNTHETIC"
    },
    "floors": [
      {
        "floor_id": "MUM-INF-00003-U1",
        "level_index": -1,
        "label": "Northbound Undersea Bore",
        "z_min": -23,
        "z_max": -10,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-INF-00003-U2",
        "level_index": -2,
        "label": "Southbound Undersea Bore",
        "z_min": -23,
        "z_max": -10,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000023",
    "canonical_rid": "IN-MH-MUM-0000-B0023-B00001-C",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0023-B00001-C",
        "z_range": [
          0,
          -25
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0023-L00001-B",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "2 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0023-U00101-J",
        "z_range": [
          4,
          -35
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0023-C00001-M",
        "z_range": [
          0,
          -25
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0023-P00001-E",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0023-A00001-2",
        "z_range": [
          -25,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  },
  {
    "building_id": "MUM-INF-00004",
    "name": "Mumbai Metro Line 3 — CSMT Underground Terminal",
    "city": "mumbai",
    "lat": 18.94,
    "lon": 72.835,
    "ground_elevation": 5,
    "roof_elevation": 5,
    "height": -24,
    "floor_count": 3,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-MUM-UG-e3f4a5b6c7d8",
    "data_label": "SYNTHETIC",
    "is_underground": true,
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "SYNTHETIC"
    },
    "floors": [
      {
        "floor_id": "MUM-INF-00004-U1",
        "level_index": -1,
        "label": "Heritage Subway Concourse",
        "z_min": -2,
        "z_max": 5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "MUM-INF-00004-U2",
        "level_index": -2,
        "label": "Cross-Over Island Platform",
        "z_min": -19,
        "z_max": -2,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-MH-MUM-000024",
    "canonical_rid": "IN-MH-MUM-0000-B0024-B00001-W",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-MH-MUM-0000-B0000-S00001-5",
        "z_range": [
          -15,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Cadastral surface column between statutory subterranean limit and ground"
      },
      {
        "cls": "B",
        "name": "Sanctioned Building Envelope",
        "rid": "IN-MH-MUM-0000-B0024-B00001-W",
        "z_range": [
          0,
          -24
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-MH-MUM-0000-B0024-L00001-V",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "3 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-MH-MUM-0000-B0024-U00101-2",
        "z_range": [
          4,
          -34
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-MH-MUM-0000-B0024-C00001-5",
        "z_range": [
          0,
          -24
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-MH-MUM-0000-B0024-P00001-Y",
        "z_range": [
          -10,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Multi-level basement parking and mechanical rooms"
      },
      {
        "cls": "A",
        "name": "Airspace Development Lot",
        "rid": "IN-MH-MUM-0000-B0024-A00001-M",
        "z_range": [
          -24,
          1
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-MH-MUM-0000-B0000-T00001-F",
        "z_range": [
          -30,
          -15
        ],
        "status": "NOT_ASSESSED",
        "desc": "Deep underground rail corridor / utility tunnel"
      },
      {
        "cls": "E",
        "name": "Elevated Corridor / Viaduct",
        "rid": "IN-MH-MUM-0000-B0000-E00001-D",
        "z_range": [
          12,
          18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Elevated transit right-of-way"
      },
      {
        "cls": "I",
        "name": "Municipal Utility Network Segment",
        "rid": "IN-MH-MUM-0000-B0000-I00001-G",
        "z_range": [
          -3,
          0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Storm drain (raja kaluve) and municipal conduit"
      }
    ]
  }
];

export default mumbaiBuildings;
