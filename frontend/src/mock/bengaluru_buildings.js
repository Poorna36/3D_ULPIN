// Demonstration records: Bengaluru. Same content as src/ulpin3d/api/demo/store.py.
// Names, positions, heights and floor counts were compiled by the project team without recording the
// source, so they are UNVERIFIED (or SYNTHETIC) and NOT_ASSESSED. No rights, approvals or findings.

const bengaluruBuildings = [
  {
    "building_id": "BLR-BLD-00001",
    "name": "Vishweshwariah Towers",
    "city": "bengaluru",
    "lat": 12.98346,
    "lon": 77.59558,
    "ground_elevation": 916.0,
    "roof_elevation": 1001.0,
    "height": 85.0,
    "floor_count": 25,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-a3f9c2d1e4b7",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00001-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 920.5,
        "z_max": 924,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "BLR-BLD-00001-F01",
        "level_index": 1,
        "label": "Floor 1",
        "z_min": 924,
        "z_max": 927.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "BLR-BLD-00001-F02",
        "level_index": 2,
        "label": "Floor 2",
        "z_min": 927.5,
        "z_max": 931,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "BLR-BLD-00001-B1",
        "level_index": -1,
        "label": "Basement (Parking)",
        "z_min": 917,
        "z_max": 920.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000001",
    "canonical_rid": "IN-KA-BLR-0000-B0001-B00001-8",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0001-B00001-8",
        "z_range": [
          0,
          85.0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0001-L00001-Y",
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
        "rid": "IN-KA-BLR-0000-B0001-U00101-5",
        "z_range": [
          4,
          75.0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0001-C00001-I",
        "z_range": [
          0,
          85.0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0001-P00001-Z",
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
        "rid": "IN-KA-BLR-0000-B0001-A00001-P",
        "z_range": [
          85.0,
          110.0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00002",
    "name": "Prestige Khoday Tower",
    "city": "bengaluru",
    "lat": 12.9832,
    "lon": 77.59391,
    "ground_elevation": 916.0,
    "roof_elevation": 961.0,
    "height": 45.0,
    "floor_count": 15,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-c8e2a5f0d391",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00002-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 918.2,
        "z_max": 921.7,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "BLR-BLD-00002-F01",
        "level_index": 1,
        "label": "Floor 1",
        "z_min": 921.7,
        "z_max": 925.2,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000002",
    "canonical_rid": "IN-KA-BLR-0000-B0002-B00001-S",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0002-B00001-S",
        "z_range": [
          0,
          45.0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0002-L00001-H",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "15 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0002-U00101-P",
        "z_range": [
          4,
          35.0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0002-C00001-1",
        "z_range": [
          0,
          45.0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0002-P00001-K",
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
        "rid": "IN-KA-BLR-0000-B0002-A00001-I",
        "z_range": [
          45.0,
          70.0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00003",
    "name": "Bengaluru GPO Complex",
    "city": "bengaluru",
    "lat": 12.98205,
    "lon": 77.59539,
    "ground_elevation": 916.0,
    "roof_elevation": 956.0,
    "height": 40.0,
    "floor_count": 6,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-d2f4e6a8c012",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00003-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 916,
        "z_max": 919.8,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "BLR-BLD-00003-B1",
        "level_index": -1,
        "label": "Basement P1",
        "z_min": 912.5,
        "z_max": 916,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "BLR-BLD-00003-B2",
        "level_index": -2,
        "label": "Basement P2",
        "z_min": 909,
        "z_max": 912.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000003",
    "canonical_rid": "IN-KA-BLR-0000-B0003-B00001-B",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0003-B00001-B",
        "z_range": [
          0,
          40.0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0003-L00001-Z",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "6 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0003-U00101-8",
        "z_range": [
          4,
          30.0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0003-C00001-L",
        "z_range": [
          0,
          40.0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0003-P00001-3",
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
        "rid": "IN-KA-BLR-0000-B0003-A00001-1",
        "z_range": [
          40.0,
          65.0
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00004",
    "name": "Mantri Pinnacle",
    "city": "bengaluru",
    "lat": 12.9245,
    "lon": 77.6234,
    "ground_elevation": 892,
    "roof_elevation": 1012,
    "height": 120,
    "floor_count": 34,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-f1b7e3a90c44",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00004-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 892,
        "z_max": 895.5,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000004",
    "canonical_rid": "IN-KA-BLR-0000-B0004-B00001-V",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0004-B00001-V",
        "z_range": [
          0,
          120
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0004-L00001-K",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "34 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0004-U00101-S",
        "z_range": [
          4,
          110
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0004-C00001-4",
        "z_range": [
          0,
          120
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0004-P00001-N",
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
        "rid": "IN-KA-BLR-0000-B0004-A00001-L",
        "z_range": [
          120,
          145
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00005",
    "name": "RMZ Eco World Tower A",
    "city": "bengaluru",
    "lat": 12.9362,
    "lon": 77.6328,
    "ground_elevation": 888,
    "roof_elevation": 1008,
    "height": 120,
    "floor_count": 32,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-e5a1c3f7b209",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00005-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 888,
        "z_max": 891.8,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "BLR-BLD-00005-F01",
        "level_index": 1,
        "label": "Floor 1",
        "z_min": 891.8,
        "z_max": 895.6,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000005",
    "canonical_rid": "IN-KA-BLR-0000-B0005-B00001-E",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0005-B00001-E",
        "z_range": [
          0,
          120
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0005-L00001-3",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "32 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0005-U00101-B",
        "z_range": [
          4,
          110
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0005-C00001-O",
        "z_range": [
          0,
          120
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0005-P00001-6",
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
        "rid": "IN-KA-BLR-0000-B0005-A00001-4",
        "z_range": [
          120,
          145
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00006",
    "name": "Salarpuria Sattva Knowledge Court",
    "city": "bengaluru",
    "lat": 12.9446,
    "lon": 77.632,
    "ground_elevation": 891,
    "roof_elevation": 986,
    "height": 95,
    "floor_count": 28,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-b3d1e9f2a056",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00006-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 891,
        "z_max": 894.4,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000006",
    "canonical_rid": "IN-KA-BLR-0000-B0006-B00001-Y",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0006-B00001-Y",
        "z_range": [
          0,
          95
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0006-L00001-N",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "28 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0006-U00101-V",
        "z_range": [
          4,
          85
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0006-C00001-7",
        "z_range": [
          0,
          95
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0006-P00001-Q",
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
        "rid": "IN-KA-BLR-0000-B0006-A00001-O",
        "z_range": [
          95,
          120
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00007",
    "name": "Sobha City Tower 1",
    "city": "bengaluru",
    "lat": 12.9718,
    "lon": 77.55,
    "ground_elevation": 930,
    "roof_elevation": 1060,
    "height": 130,
    "floor_count": 36,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-a7c2d4e8f130",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00007-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 930,
        "z_max": 933.6,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "BLR-BLD-00007-B1",
        "level_index": -1,
        "label": "Car Park B1",
        "z_min": 926.4,
        "z_max": 930,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000007",
    "canonical_rid": "IN-KA-BLR-0000-B0007-B00001-7",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0007-B00001-7",
        "z_range": [
          0,
          130
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0007-L00001-X",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "36 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0007-U00101-4",
        "z_range": [
          4,
          120
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0007-C00001-H",
        "z_range": [
          0,
          130
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0007-P00001-0",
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
        "rid": "IN-KA-BLR-0000-B0007-A00001-Y",
        "z_range": [
          130,
          155
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00008",
    "name": "Embassy Manyata Tech Park Block E",
    "city": "bengaluru",
    "lat": 13.0452,
    "lon": 77.6188,
    "ground_elevation": 900,
    "roof_elevation": 985,
    "height": 85,
    "floor_count": 22,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-c4f6a8b0d222",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00008-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 900,
        "z_max": 903.9,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000008",
    "canonical_rid": "IN-KA-BLR-0000-B0008-B00001-R",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0008-B00001-R",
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
        "rid": "IN-KA-BLR-0000-B0008-L00001-G",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "22 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0008-U00101-O",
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
        "rid": "IN-KA-BLR-0000-B0008-C00001-Z",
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
        "rid": "IN-KA-BLR-0000-B0008-P00001-J",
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
        "rid": "IN-KA-BLR-0000-B0008-A00001-H",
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
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00009",
    "name": "RGA Tech Park Tower 1",
    "city": "bengaluru",
    "lat": 12.9567,
    "lon": 77.641,
    "ground_elevation": 885,
    "roof_elevation": 955,
    "height": 70,
    "floor_count": 18,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-e0c2b4f6a334",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00009-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 885,
        "z_max": 888.9,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000009",
    "canonical_rid": "IN-KA-BLR-0000-B0009-B00001-A",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0009-B00001-A",
        "z_range": [
          0,
          70
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0009-L00001-0",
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
        "rid": "IN-KA-BLR-0000-B0009-U00101-7",
        "z_range": [
          4,
          60
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0009-C00001-K",
        "z_range": [
          0,
          70
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0009-P00001-2",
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
        "rid": "IN-KA-BLR-0000-B0009-A00001-Z",
        "z_range": [
          70,
          95
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00010",
    "name": "Prestige Tech Titan — Tower 1",
    "city": "bengaluru",
    "lat": 12.9698,
    "lon": 77.7499,
    "ground_elevation": 870,
    "roof_elevation": 1000,
    "height": 130,
    "floor_count": 36,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-f2a0b6c8d446",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00010-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 870,
        "z_max": 873.6,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "BLR-BLD-00010-B1",
        "level_index": -1,
        "label": "Basement",
        "z_min": 866.4,
        "z_max": 870,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000010",
    "canonical_rid": "IN-KA-BLR-0000-B0010-B00001-S",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0010-B00001-S",
        "z_range": [
          0,
          130
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0010-L00001-H",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "36 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0010-U00101-P",
        "z_range": [
          4,
          120
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0010-C00001-1",
        "z_range": [
          0,
          130
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0010-P00001-K",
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
        "rid": "IN-KA-BLR-0000-B0010-A00001-I",
        "z_range": [
          130,
          155
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00011",
    "name": "ITPB - Block N",
    "city": "bengaluru",
    "lat": 12.981,
    "lon": 77.7295,
    "ground_elevation": 868,
    "roof_elevation": 938,
    "height": 70,
    "floor_count": 18,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-b8d0a2c4e558",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00011-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 868,
        "z_max": 871.9,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000011",
    "canonical_rid": "IN-KA-BLR-0000-B0011-B00001-B",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0011-B00001-B",
        "z_range": [
          0,
          70
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0011-L00001-Z",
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
        "rid": "IN-KA-BLR-0000-B0011-U00101-8",
        "z_range": [
          4,
          60
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0011-C00001-L",
        "z_range": [
          0,
          70
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0011-P00001-3",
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
        "rid": "IN-KA-BLR-0000-B0011-A00001-1",
        "z_range": [
          70,
          95
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00012",
    "name": "Cessna Business Park Tower 2",
    "city": "bengaluru",
    "lat": 12.9632,
    "lon": 77.715,
    "ground_elevation": 872,
    "roof_elevation": 952,
    "height": 80,
    "floor_count": 20,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-c6e0a2f4b660",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00012-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 872,
        "z_max": 876,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000012",
    "canonical_rid": "IN-KA-BLR-0000-B0012-B00001-V",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0012-B00001-V",
        "z_range": [
          0,
          80
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0012-L00001-K",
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
        "rid": "IN-KA-BLR-0000-B0012-U00101-S",
        "z_range": [
          4,
          70
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0012-C00001-4",
        "z_range": [
          0,
          80
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0012-P00001-N",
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
        "rid": "IN-KA-BLR-0000-B0012-A00001-L",
        "z_range": [
          80,
          105
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00013",
    "name": "Infosys Electronic City Phase 2",
    "city": "bengaluru",
    "lat": 12.8458,
    "lon": 77.6644,
    "ground_elevation": 860,
    "roof_elevation": 912,
    "height": 52,
    "floor_count": 14,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-d4b2e0f6a772",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00013-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 860,
        "z_max": 863.7,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000013",
    "canonical_rid": "IN-KA-BLR-0000-B0013-B00001-E",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0013-B00001-E",
        "z_range": [
          0,
          52
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0013-L00001-3",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "14 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0013-U00101-B",
        "z_range": [
          4,
          42
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0013-C00001-O",
        "z_range": [
          0,
          52
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0013-P00001-6",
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
        "rid": "IN-KA-BLR-0000-B0013-A00001-4",
        "z_range": [
          52,
          77
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00014",
    "name": "Wipro EC Phase 1 Block A",
    "city": "bengaluru",
    "lat": 12.8398,
    "lon": 77.678,
    "ground_elevation": 855,
    "roof_elevation": 900,
    "height": 45,
    "floor_count": 12,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-e2c4a6f8b884",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00014-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 855,
        "z_max": 858.8,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000014",
    "canonical_rid": "IN-KA-BLR-0000-B0014-B00001-Y",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0014-B00001-Y",
        "z_range": [
          0,
          45
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0014-L00001-N",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "12 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0014-U00101-V",
        "z_range": [
          4,
          35
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0014-C00001-7",
        "z_range": [
          0,
          45
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0014-P00001-Q",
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
        "rid": "IN-KA-BLR-0000-B0014-A00001-O",
        "z_range": [
          45,
          70
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00015",
    "name": "Embassy Springs Tower B",
    "city": "bengaluru",
    "lat": 13.048,
    "lon": 77.59,
    "ground_elevation": 905,
    "roof_elevation": 1035,
    "height": 130,
    "floor_count": 36,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-f0e2c4a6b996",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00015-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 905,
        "z_max": 908.6,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      },
      {
        "floor_id": "BLR-BLD-00015-B1",
        "level_index": -1,
        "label": "Basement",
        "z_min": 901.4,
        "z_max": 905,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000015",
    "canonical_rid": "IN-KA-BLR-0000-B0015-B00001-7",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0015-B00001-7",
        "z_range": [
          0,
          130
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0015-L00001-X",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "36 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0015-U00101-4",
        "z_range": [
          4,
          120
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0015-C00001-H",
        "z_range": [
          0,
          130
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0015-P00001-0",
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
        "rid": "IN-KA-BLR-0000-B0015-A00001-Y",
        "z_range": [
          130,
          155
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00016",
    "name": "Karle Town Centre Tower 1",
    "city": "bengaluru",
    "lat": 13.032,
    "lon": 77.5808,
    "ground_elevation": 908,
    "roof_elevation": 1058,
    "height": 150,
    "floor_count": 42,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-a2d4c6b8e0aa",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00016-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 908,
        "z_max": 911.6,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000016",
    "canonical_rid": "IN-KA-BLR-0000-B0016-B00001-R",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0016-B00001-R",
        "z_range": [
          0,
          150
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0016-L00001-G",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "42 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0016-U00101-O",
        "z_range": [
          4,
          140
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0016-C00001-Z",
        "z_range": [
          0,
          150
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0016-P00001-J",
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
        "rid": "IN-KA-BLR-0000-B0016-A00001-H",
        "z_range": [
          150,
          175
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00017",
    "name": "Prestige Falcon City Tower A",
    "city": "bengaluru",
    "lat": 12.8812,
    "lon": 77.5746,
    "ground_elevation": 895,
    "roof_elevation": 1015,
    "height": 120,
    "floor_count": 32,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-b4f6d8a0c2bb",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00017-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 895,
        "z_max": 898.8,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000017",
    "canonical_rid": "IN-KA-BLR-0000-B0017-B00001-A",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0017-B00001-A",
        "z_range": [
          0,
          120
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0017-L00001-0",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "32 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0017-U00101-7",
        "z_range": [
          4,
          110
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0017-C00001-K",
        "z_range": [
          0,
          120
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0017-P00001-2",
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
        "rid": "IN-KA-BLR-0000-B0017-A00001-Z",
        "z_range": [
          120,
          145
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00018",
    "name": "Meenakshi Towers Jayanagar",
    "city": "bengaluru",
    "lat": 12.9258,
    "lon": 77.5855,
    "ground_elevation": 910,
    "roof_elevation": 980,
    "height": 70,
    "floor_count": 18,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-c0e2a4b6d8cc",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00018-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 910,
        "z_max": 913.9,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000018",
    "canonical_rid": "IN-KA-BLR-0000-B0018-B00001-U",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0018-B00001-U",
        "z_range": [
          0,
          70
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0018-L00001-J",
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
        "rid": "IN-KA-BLR-0000-B0018-U00101-Z",
        "z_range": [
          4,
          60
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0018-C00001-3",
        "z_range": [
          0,
          70
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0018-P00001-M",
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
        "rid": "IN-KA-BLR-0000-B0018-A00001-K",
        "z_range": [
          70,
          95
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-INF-00001",
    "name": "Namma Metro — MG Road Underground",
    "city": "bengaluru",
    "lat": 12.9752,
    "lon": 77.607,
    "ground_elevation": 920,
    "roof_elevation": 920,
    "height": -8,
    "floor_count": 1,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-UG-e8d2c1a04f55",
    "data_label": "SYNTHETIC",
    "is_underground": true,
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "SYNTHETIC"
    },
    "floors": [
      {
        "floor_id": "BLR-INF-00001-U1",
        "level_index": -1,
        "label": "Underground Volume",
        "z_min": 912,
        "z_max": 920,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000019",
    "canonical_rid": "IN-KA-BLR-0000-B0019-B00001-D",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0019-B00001-D",
        "z_range": [
          0,
          -8
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0019-L00001-2",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "1 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0019-U00101-K",
        "z_range": [
          4,
          -18
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0019-C00001-N",
        "z_range": [
          0,
          -8
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0019-P00001-5",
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
        "rid": "IN-KA-BLR-0000-B0019-A00001-3",
        "z_range": [
          -8,
          17
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-INF-00002",
    "name": "Namma Metro — Indiranagar Underground Station",
    "city": "bengaluru",
    "lat": 12.9784,
    "lon": 77.6408,
    "ground_elevation": 914,
    "roof_elevation": 914,
    "height": -6.5,
    "floor_count": 1,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-UG-f9c1d0b3a066",
    "data_label": "SYNTHETIC",
    "is_underground": true,
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "SYNTHETIC"
    },
    "floors": [
      {
        "floor_id": "BLR-INF-00002-U1",
        "level_index": -1,
        "label": "Underground Platform",
        "z_min": 907.5,
        "z_max": 914,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000020",
    "canonical_rid": "IN-KA-BLR-0000-B0020-B00001-V",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0020-B00001-V",
        "z_range": [
          0,
          -6.5
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0020-L00001-K",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "1 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0020-U00101-S",
        "z_range": [
          4,
          -16.5
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0020-C00001-4",
        "z_range": [
          0,
          -6.5
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0020-P00001-N",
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
        "rid": "IN-KA-BLR-0000-B0020-A00001-L",
        "z_range": [
          -6.5,
          18.5
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00019",
    "name": "The Leela Palace Hotel",
    "city": "bengaluru",
    "lat": 12.9622,
    "lon": 77.6472,
    "ground_elevation": 895,
    "roof_elevation": 965,
    "height": 70,
    "floor_count": 19,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-a6b8c0d2e4dd",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00019-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 895,
        "z_max": 898.7,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000021",
    "canonical_rid": "IN-KA-BLR-0000-B0021-B00001-E",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0021-B00001-E",
        "z_range": [
          0,
          70
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0021-L00001-3",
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
        "rid": "IN-KA-BLR-0000-B0021-U00101-B",
        "z_range": [
          4,
          60
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0021-C00001-O",
        "z_range": [
          0,
          70
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0021-P00001-6",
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
        "rid": "IN-KA-BLR-0000-B0021-A00001-4",
        "z_range": [
          70,
          95
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00020",
    "name": "ITC Windsor Hotel",
    "city": "bengaluru",
    "lat": 12.9608,
    "lon": 77.586,
    "ground_elevation": 921,
    "roof_elevation": 981,
    "height": 60,
    "floor_count": 16,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-b2d4e6c8a0ee",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00020-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 921,
        "z_max": 924.8,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000022",
    "canonical_rid": "IN-KA-BLR-0000-B0022-B00001-Y",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0022-B00001-Y",
        "z_range": [
          0,
          60
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0022-L00001-N",
        "z_range": [
          0,
          4
        ],
        "status": "NOT_ASSESSED",
        "desc": "16 vertical storey slabs"
      },
      {
        "cls": "U",
        "name": "Apartment / Commercial Units",
        "rid": "IN-KA-BLR-0000-B0022-U00101-V",
        "z_range": [
          4,
          50
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0022-C00001-7",
        "z_range": [
          0,
          60
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0022-P00001-Q",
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
        "rid": "IN-KA-BLR-0000-B0022-A00001-O",
        "z_range": [
          60,
          85
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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
    "building_id": "BLR-BLD-00021",
    "name": "Bagmane Tech Park Tower 3",
    "city": "bengaluru",
    "lat": 12.9907,
    "lon": 77.6428,
    "ground_elevation": 898,
    "roof_elevation": 968,
    "height": 70,
    "floor_count": 18,
    "source": "Compiled by the project team; original source not recorded",
    "confidence": "UNVERIFIED",
    "validation_status": "NOT_ASSESSED",
    "prototype_3d_id": "3D-IN-BLR-c4e6f8a2b0ff",
    "data_label": "UNVERIFIED",
    "provenance": {
      "source_dataset": "Compiled by the project team; original source not recorded",
      "crs": "EPSG:4326",
      "status": "UNVERIFIED"
    },
    "floors": [
      {
        "floor_id": "BLR-BLD-00021-F00",
        "level_index": 0,
        "label": "Ground Floor",
        "z_min": 898,
        "z_max": 901.9,
        "confidence": "UNVERIFIED",
        "status": "NOT_ASSESSED"
      }
    ],
    "parent_ulpin": "IN-KA-BLR-000023",
    "canonical_rid": "IN-KA-BLR-0000-B0023-B00001-7",
    "cls": "B",
    "classes_10": [
      {
        "cls": "S",
        "name": "Surface Parcel Column",
        "rid": "IN-KA-BLR-0000-B0000-S00001-A",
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
        "rid": "IN-KA-BLR-0000-B0023-B00001-7",
        "z_range": [
          0,
          70
        ],
        "status": "NOT_ASSESSED",
        "desc": "Sanctioned physical building envelope"
      },
      {
        "cls": "L",
        "name": "Level / Storey Slabs",
        "rid": "IN-KA-BLR-0000-B0023-L00001-X",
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
        "rid": "IN-KA-BLR-0000-B0023-U00101-4",
        "z_range": [
          4,
          60
        ],
        "status": "NOT_ASSESSED",
        "desc": "Residential & commercial spatial units"
      },
      {
        "cls": "C",
        "name": "Common Areas (Lobbies/Stairs)",
        "rid": "IN-KA-BLR-0000-B0023-C00001-H",
        "z_range": [
          0,
          70
        ],
        "status": "NOT_ASSESSED",
        "desc": "Fire exits, service shafts, and entrance lobbies"
      },
      {
        "cls": "P",
        "name": "Accessory Parking Vaults",
        "rid": "IN-KA-BLR-0000-B0023-P00001-0",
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
        "rid": "IN-KA-BLR-0000-B0023-A00001-Y",
        "z_range": [
          70,
          95
        ],
        "status": "NOT_ASSESSED",
        "desc": "Transferable development air-right volume above roof"
      },
      {
        "cls": "T",
        "name": "Subterranean Infrastructure Lot",
        "rid": "IN-KA-BLR-0000-B0000-T00001-K",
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
        "rid": "IN-KA-BLR-0000-B0000-E00001-I",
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
        "rid": "IN-KA-BLR-0000-B0000-I00001-L",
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

export default bengaluruBuildings;
