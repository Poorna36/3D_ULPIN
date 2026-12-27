"""
Demonstration records of the pilot cities. Every record is UNVERIFIED (or SYNTHETIC) and NOT_ASSESSED, and none carries rights,
approvals or findings.

- Bengaluru, Mumbai and Hyderabad: open data that every record names, see cities.py. Only the underground examples of Bengaluru and
  Mumbai are in this file.
- Rotterdam and Singapore: compiled by the project team without recording the source.
- The college campus: see campus.py.
frontend/src/mock/*_buildings.js holds the same records; backend/tests/regression/test_demo_records.py checks that.
"""
from typing import Dict, List
import json

BUILDINGS_DB: Dict[str, List[dict]] = json.loads('''{
  "bengaluru": [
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
      "cls": "B"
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
      "cls": "B"
    }
  ],
  "mumbai": [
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
      "cls": "B"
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
      "cls": "B"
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
      "cls": "B"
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
      "cls": "B"
    }
  ],
  "netherlands": [
    {
      "building_id": "NLD-BLD-00001",
      "name": "De Rotterdam",
      "city": "netherlands",
      "lat": 51.9038,
      "lon": 4.4871,
      "ground_elevation": -0.5,
      "roof_elevation": 148.6,
      "height": 149.1,
      "floor_count": 44,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-e1f2a3b4c5d6",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00001-F00",
          "level_index": 0,
          "label": "Ground Lobby & Waterfront Plaza",
          "z_min": -0.5,
          "z_max": 4.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00001-F01",
          "level_index": 1,
          "label": "Floor 1 — Conference Centre",
          "z_min": 4.2,
          "z_max": 8,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00001-F02",
          "level_index": 2,
          "label": "Floor 2 — Commercial Office",
          "z_min": 8,
          "z_max": 11.8,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00001-F03",
          "level_index": 3,
          "label": "Floor 3 — West Tower Office",
          "z_min": 11.8,
          "z_max": 15.6,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00001-F25",
          "level_index": 25,
          "label": "Floor 25 — Skybridge Connection",
          "z_min": 92,
          "z_max": 95.8,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00001-F44",
          "level_index": 44,
          "label": "Floor 44 — Penthouse Suites",
          "z_min": 145,
          "z_max": 149.1,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00001-B1",
          "level_index": -1,
          "label": "Basement Parking P1",
          "z_min": -4.5,
          "z_max": -0.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00002",
      "name": "Maastoren",
      "city": "netherlands",
      "lat": 51.9067,
      "lon": 4.493,
      "ground_elevation": 0,
      "roof_elevation": 164.7,
      "height": 164.7,
      "floor_count": 44,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-b8c9d0e1f2a3",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00002-F00",
          "level_index": 0,
          "label": "Ground Floor Atrium",
          "z_min": 0,
          "z_max": 4.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00002-F01",
          "level_index": 1,
          "label": "Floor 1 — Deloitte HQ",
          "z_min": 4.5,
          "z_max": 8.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00002-F44",
          "level_index": 44,
          "label": "Floor 44 — Roof Plant",
          "z_min": 160,
          "z_max": 164.7,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00002-B1",
          "level_index": -1,
          "label": "Basement Parking P1",
          "z_min": -4,
          "z_max": 0,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00003",
      "name": "Montevideo Tower",
      "city": "netherlands",
      "lat": 51.9022,
      "lon": 4.4839,
      "ground_elevation": -0.2,
      "roof_elevation": 152.1,
      "height": 152.3,
      "floor_count": 43,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-c3d4e5f6a7b8",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00003-F00",
          "level_index": 0,
          "label": "Ground Floor — Health Club",
          "z_min": -0.2,
          "z_max": 3.8,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00003-F01",
          "level_index": 1,
          "label": "Floor 1 — Loft Residences",
          "z_min": 3.8,
          "z_max": 7.6,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00003-F43",
          "level_index": 43,
          "label": "Floor 43 — 'M' Spire Suites",
          "z_min": 147,
          "z_max": 152.1,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00004",
      "name": "New Orleans Tower",
      "city": "netherlands",
      "lat": 51.9016,
      "lon": 4.4856,
      "ground_elevation": -0.3,
      "roof_elevation": 158,
      "height": 158.3,
      "floor_count": 45,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-d4e5f6a7b8c9",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00004-F00",
          "level_index": 0,
          "label": "Ground — LantarenVenster Cinema",
          "z_min": -0.3,
          "z_max": 4.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00004-F01",
          "level_index": 1,
          "label": "Floor 1 — Auditorium Foyer",
          "z_min": 4.5,
          "z_max": 8.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00005",
      "name": "World Port Center",
      "city": "netherlands",
      "lat": 51.9017,
      "lon": 4.4827,
      "ground_elevation": -0.1,
      "roof_elevation": 123,
      "height": 123.1,
      "floor_count": 32,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-e5f6a7b8c9d0",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00005-F00",
          "level_index": 0,
          "label": "Ground — Port Control Lobby",
          "z_min": -0.1,
          "z_max": 4.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00005-F01",
          "level_index": 1,
          "label": "Floor 1 — Port Authority",
          "z_min": 4.2,
          "z_max": 8,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00006",
      "name": "Hotel New York (HAL Monument)",
      "city": "netherlands",
      "lat": 51.9009,
      "lon": 4.483,
      "ground_elevation": 0.1,
      "roof_elevation": 22.1,
      "height": 22,
      "floor_count": 4,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-f6a7b8c9d0e1",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00006-F00",
          "level_index": 0,
          "label": "Grand Oyster Bar & Lobby",
          "z_min": 0.1,
          "z_max": 5.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00006-F01",
          "level_index": 1,
          "label": "Floor 1 — Historical Rooms",
          "z_min": 5.2,
          "z_max": 10.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00006-F02",
          "level_index": 2,
          "label": "Floor 2 — Boardrooms",
          "z_min": 10.5,
          "z_max": 16,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00006-F03",
          "level_index": 3,
          "label": "Floor 3 — Turret Suites",
          "z_min": 16,
          "z_max": 22.1,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00007",
      "name": "Boston & Seattle Towers",
      "city": "netherlands",
      "lat": 51.9027,
      "lon": 4.4892,
      "ground_elevation": -0.2,
      "roof_elevation": 69.8,
      "height": 70,
      "floor_count": 23,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-a7b8c9d0e1f2",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00007-F00",
          "level_index": 0,
          "label": "Ground — Retail & Plinth",
          "z_min": -0.2,
          "z_max": 3.8,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00007-F01",
          "level_index": 1,
          "label": "Floor 1 — Waterfront Living",
          "z_min": 3.8,
          "z_max": 7.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00008",
      "name": "Gebouw Delftse Poort (NN Tower)",
      "city": "netherlands",
      "lat": 51.9231,
      "lon": 4.4715,
      "ground_elevation": 0.5,
      "roof_elevation": 151.9,
      "height": 151.4,
      "floor_count": 41,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-b8c9d0e1f2a4",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00008-F00",
          "level_index": 0,
          "label": "Ground — Central Station Concourse",
          "z_min": 0.5,
          "z_max": 5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00008-F01",
          "level_index": 1,
          "label": "Floor 1 — NN Corporate Center",
          "z_min": 5,
          "z_max": 9,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00008-F41",
          "level_index": 41,
          "label": "Floor 41 — Glass Apex Plant",
          "z_min": 147,
          "z_max": 151.9,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00009",
      "name": "Millennium Tower (Rotterdam Marriott)",
      "city": "netherlands",
      "lat": 51.9224,
      "lon": 4.4735,
      "ground_elevation": 0.4,
      "roof_elevation": 131.4,
      "height": 131,
      "floor_count": 34,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-c9d0e1f2a3b5",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00009-F00",
          "level_index": 0,
          "label": "Ground — Hotel Lobby & Weena Entrance",
          "z_min": 0.4,
          "z_max": 4.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00009-F01",
          "level_index": 1,
          "label": "Floor 1 — Ballroom & Dining",
          "z_min": 4.5,
          "z_max": 8.8,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00010",
      "name": "Markthal Rotterdam",
      "city": "netherlands",
      "lat": 51.92,
      "lon": 4.4858,
      "ground_elevation": 0.2,
      "roof_elevation": 40.2,
      "height": 40,
      "floor_count": 10,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-f7a8b9c0d1e2",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00010-F00",
          "level_index": 0,
          "label": "Market Hall & Fresh Produce Ground",
          "z_min": 0.2,
          "z_max": 5.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00010-F01",
          "level_index": 1,
          "label": "Arch Row 1 — Apartments",
          "z_min": 5.5,
          "z_max": 9.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00010-F02",
          "level_index": 2,
          "label": "Arch Row 2 — Apartments",
          "z_min": 9.5,
          "z_max": 13.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00010-F09",
          "level_index": 9,
          "label": "Arch Apex Penthouse Units",
          "z_min": 35,
          "z_max": 40.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00010-B1",
          "level_index": -1,
          "label": "Supermarket & Parking B1",
          "z_min": -4.5,
          "z_max": 0.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00011",
      "name": "Cooltoren",
      "city": "netherlands",
      "lat": 51.9161,
      "lon": 4.4792,
      "ground_elevation": 0.1,
      "roof_elevation": 154.1,
      "height": 154,
      "floor_count": 50,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-d0e1f2a3b4c6",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00011-F00",
          "level_index": 0,
          "label": "Ground — Baankwartier Entrance",
          "z_min": 0.1,
          "z_max": 4,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00011-F01",
          "level_index": 1,
          "label": "Floor 1 — Lower Tier Residences",
          "z_min": 4,
          "z_max": 7.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00011-F25",
          "level_index": 25,
          "label": "Floor 25 — Mid-Tier Balconies",
          "z_min": 75,
          "z_max": 78.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00011-F50",
          "level_index": 50,
          "label": "Floor 50 — Crown Penthouses",
          "z_min": 150,
          "z_max": 154.1,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00012",
      "name": "World Trade Center Rotterdam",
      "city": "netherlands",
      "lat": 51.9205,
      "lon": 4.4812,
      "ground_elevation": 0.3,
      "roof_elevation": 93.3,
      "height": 93,
      "floor_count": 23,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-e1f2a3b4c5d7",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00012-F00",
          "level_index": 0,
          "label": "Beursplein Historic Exchange Hall",
          "z_min": 0.3,
          "z_max": 6,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00012-F01",
          "level_index": 1,
          "label": "Floor 1 — WTC International Trade",
          "z_min": 6,
          "z_max": 10,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00013",
      "name": "Timmerhuis (OMA)",
      "city": "netherlands",
      "lat": 51.9221,
      "lon": 4.482,
      "ground_elevation": 0.3,
      "roof_elevation": 40.3,
      "height": 40,
      "floor_count": 9,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-f2a3b4c5d6e8",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00013-F00",
          "level_index": 0,
          "label": "Ground — Museum Rotterdam & Public Atrium",
          "z_min": 0.3,
          "z_max": 5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00013-F01",
          "level_index": 1,
          "label": "Floor 1 — Municipal Offices",
          "z_min": 5,
          "z_max": 9.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00014",
      "name": "Stadhuis Rotterdam (City Hall)",
      "city": "netherlands",
      "lat": 51.923,
      "lon": 4.4795,
      "ground_elevation": 0.4,
      "roof_elevation": 35.4,
      "height": 35,
      "floor_count": 4,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-a3b4c5d6e7f9",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00014-F00",
          "level_index": 0,
          "label": "Ground — Monumental Courtyard & Vestibule",
          "z_min": 0.4,
          "z_max": 7,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00014-F01",
          "level_index": 1,
          "label": "Floor 1 — Mayor & Council Chamber",
          "z_min": 7,
          "z_max": 15,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00014-F02",
          "level_index": 2,
          "label": "Floor 2 — Committee Rooms",
          "z_min": 15,
          "z_max": 23,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00014-F03",
          "level_index": 3,
          "label": "Floor 3 — Bell Tower Base",
          "z_min": 23,
          "z_max": 35.4,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00015",
      "name": "Grote of Sint-Laurenskerk",
      "city": "netherlands",
      "lat": 51.9213,
      "lon": 4.4842,
      "ground_elevation": 0.2,
      "roof_elevation": 65.2,
      "height": 65,
      "floor_count": 6,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-b4c5d6e7f8a0",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00015-F00",
          "level_index": 0,
          "label": "Gothic Nave & Organ Hall",
          "z_min": 0.2,
          "z_max": 18,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00015-F01",
          "level_index": 1,
          "label": "Tower Bellfry & Carillon",
          "z_min": 18,
          "z_max": 42,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00015-F02",
          "level_index": 2,
          "label": "Tower Lookout Platform",
          "z_min": 42,
          "z_max": 65.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00016",
      "name": "Erasmus MC Tower",
      "city": "netherlands",
      "lat": 51.9113,
      "lon": 4.469,
      "ground_elevation": 0.2,
      "roof_elevation": 120.2,
      "height": 120,
      "floor_count": 30,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-c5d6e7f8a9b1",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00016-F00",
          "level_index": 0,
          "label": "Ground — Central Passage & Emergency",
          "z_min": 0.2,
          "z_max": 5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00016-F01",
          "level_index": 1,
          "label": "Floor 1 — Diagnostic Imaging",
          "z_min": 5,
          "z_max": 9.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00016-F30",
          "level_index": 30,
          "label": "Floor 30 — Rooftop Helipad & Plant",
          "z_min": 115,
          "z_max": 120.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00017",
      "name": "Depot Boijmans Van Beuningen",
      "city": "netherlands",
      "lat": 51.9142,
      "lon": 4.4732,
      "ground_elevation": 0.3,
      "roof_elevation": 39.8,
      "height": 39.5,
      "floor_count": 6,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-d6e7f8a9b0c2",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00017-F00",
          "level_index": 0,
          "label": "Ground — Mirror Atrium & Restorer Labs",
          "z_min": 0.3,
          "z_max": 6.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00017-F01",
          "level_index": 1,
          "label": "Floor 1 — Classical Art Vaults",
          "z_min": 6.5,
          "z_max": 13,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00017-F05",
          "level_index": 5,
          "label": "Floor 5 — Rooftop Birch Forest Pavilion",
          "z_min": 32,
          "z_max": 39.8,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00018",
      "name": "Het Nieuwe Instituut",
      "city": "netherlands",
      "lat": 51.9135,
      "lon": 4.472,
      "ground_elevation": 0.2,
      "roof_elevation": 18.2,
      "height": 18,
      "floor_count": 3,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-e7f8a9b0c1d3",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00018-F00",
          "level_index": 0,
          "label": "Ground — Design Gallery & Pond Terrace",
          "z_min": 0.2,
          "z_max": 6,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00018-F01",
          "level_index": 1,
          "label": "Floor 1 — State National Architecture Archive",
          "z_min": 6,
          "z_max": 12,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00018-F02",
          "level_index": 2,
          "label": "Floor 2 — Research Labs & Library",
          "z_min": 12,
          "z_max": 18.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00019",
      "name": "Euromast Spire",
      "city": "netherlands",
      "lat": 51.9054,
      "lon": 4.4666,
      "ground_elevation": 1,
      "roof_elevation": 186,
      "height": 185,
      "floor_count": 6,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-f8a9b0c1d2e4",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00019-F00",
          "level_index": 0,
          "label": "Ground — Parkhaven Pavilion",
          "z_min": 1,
          "z_max": 6,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00019-F01",
          "level_index": 1,
          "label": "Crow's Nest Restaurant (96m)",
          "z_min": 94,
          "z_max": 102,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00019-F02",
          "level_index": 2,
          "label": "Main Viewing Platform (112m)",
          "z_min": 110,
          "z_max": 115,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00019-F03",
          "level_index": 3,
          "label": "Euroscoop Rotating Glass Cabin (185m)",
          "z_min": 175,
          "z_max": 186,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-BLD-00020",
      "name": "De Hoge Heren (Twin Towers)",
      "city": "netherlands",
      "lat": 51.91,
      "lon": 4.4818,
      "ground_elevation": 0.2,
      "roof_elevation": 102.2,
      "height": 102,
      "floor_count": 34,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-RTD-a9b0c1d2e3f5",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "NLD-BLD-00020-F00",
          "level_index": 0,
          "label": "Ground — Scheepvaartkwartier Plinth",
          "z_min": 0.2,
          "z_max": 4,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-BLD-00020-F01",
          "level_index": 1,
          "label": "Floor 1 — Harbour View Apartments",
          "z_min": 4,
          "z_max": 7.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-INF-00001",
      "name": "Maastunnel — Car & Bicycle Tubes",
      "city": "netherlands",
      "lat": 51.906,
      "lon": 4.479,
      "ground_elevation": 0,
      "roof_elevation": 0,
      "height": -25,
      "floor_count": 1,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-UG-TUN-h9i0j1k2l3m4",
      "data_label": "SYNTHETIC",
      "is_underground": true,
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "SYNTHETIC"
      },
      "floors": [
        {
          "floor_id": "NLD-INF-00001-U1",
          "level_index": -1,
          "label": "Sub-river Immersed Tube",
          "z_min": -25,
          "z_max": 0,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "NLD-INF-00002",
      "name": "Rotterdam Metro — Wilhelminaplein Station",
      "city": "netherlands",
      "lat": 51.907,
      "lon": 4.489,
      "ground_elevation": 0,
      "roof_elevation": 0,
      "height": -16,
      "floor_count": 2,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-NLD-UG-MET-i0j1k2l3m4n5",
      "data_label": "SYNTHETIC",
      "is_underground": true,
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "SYNTHETIC"
      },
      "floors": [
        {
          "floor_id": "NLD-INF-00002-U1",
          "level_index": -1,
          "label": "Concourse & Ticket Hall",
          "z_min": -8,
          "z_max": 0,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "NLD-INF-00002-U2",
          "level_index": -2,
          "label": "Line D/E Track Platforms",
          "z_min": -16,
          "z_max": -8,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    }
  ],
  "singapore": [
    {
      "building_id": "SGP-BLD-00001",
      "name": "Marina Bay Financial Centre — Tower 3",
      "city": "singapore",
      "lat": 1.279,
      "lon": 103.8549,
      "ground_elevation": 3.2,
      "roof_elevation": 248.2,
      "height": 245,
      "floor_count": 50,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-MBF-b2c9d4e1f803",
      "data_label": "UNVERIFIED",
      "bim_enabled": true,
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00001-F00",
          "level_index": 0,
          "label": "Podium Grand Lobby & Retail Concourse",
          "z_min": 3.2,
          "z_max": 8.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED",
          "strata_units": [
            {
              "unit_id": "Example 00-R",
              "name": "Ground Banking Atrium & Retail Wing",
              "gross_area_sqm": 480,
              "net_internal_area_sqm": 442,
              "ceiling_height": 5.3,
              "rooms": [
                {
                  "name": "Main Banking Hall",
                  "area_sqm": 240
                },
                {
                  "name": "Client Lounge & Concierge",
                  "area_sqm": 110
                },
                {
                  "name": "Safe Deposit Vault",
                  "area_sqm": 92
                }
              ]
            }
          ]
        },
        {
          "floor_id": "SGP-BLD-00001-F01",
          "level_index": 1,
          "label": "Floor 1 — Financial & Advisory Suites",
          "z_min": 8.5,
          "z_max": 13,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED",
          "strata_units": [
            {
              "unit_id": "Example 01-A",
              "name": "Suite 01-A (Corner Wealth Advisory)",
              "gross_area_sqm": 168.4,
              "net_internal_area_sqm": 154.2,
              "ceiling_height": 3.8,
              "rooms": [
                {
                  "name": "Private Advisory Suite",
                  "area_sqm": 42
                },
                {
                  "name": "Executive Boardroom",
                  "area_sqm": 38.5
                },
                {
                  "name": "Trading Workstations",
                  "area_sqm": 54.7
                },
                {
                  "name": "Server Vault",
                  "area_sqm": 19
                }
              ]
            },
            {
              "unit_id": "Example 01-B",
              "name": "Suite 01-B (Trading & Tech Hub)",
              "gross_area_sqm": 215,
              "net_internal_area_sqm": 198.6,
              "ceiling_height": 3.8,
              "rooms": [
                {
                  "name": "Open Collaborative Floor",
                  "area_sqm": 112
                },
                {
                  "name": "Conference Alpha",
                  "area_sqm": 44.6
                },
                {
                  "name": "Pantry & Breakout",
                  "area_sqm": 26
                },
                {
                  "name": "Data Center (UPS Redundant)",
                  "area_sqm": 16
                }
              ]
            }
          ]
        },
        {
          "floor_id": "SGP-BLD-00001-F25",
          "level_index": 25,
          "label": "Floor 25 — Sky Terrace & Wellness Garden",
          "z_min": 118,
          "z_max": 122.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED",
          "strata_units": [
            {
              "unit_id": "Example 25-S",
              "name": "Sky Terrace",
              "gross_area_sqm": 320,
              "net_internal_area_sqm": 298,
              "ceiling_height": 4.5,
              "rooms": [
                {
                  "name": "Landscaped Sky Lounge",
                  "area_sqm": 180
                },
                {
                  "name": "Observation Walkway",
                  "area_sqm": 85
                },
                {
                  "name": "Service Plant Buffer",
                  "area_sqm": 33
                }
              ]
            }
          ]
        },
        {
          "floor_id": "SGP-BLD-00001-F50",
          "level_index": 50,
          "label": "Floor 50 — Executive Penthouse Boardroom",
          "z_min": 243,
          "z_max": 248.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED",
          "strata_units": [
            {
              "unit_id": "Example 50-P",
              "name": "Apex Executive Penthouse Suite",
              "gross_area_sqm": 385,
              "net_internal_area_sqm": 362,
              "ceiling_height": 4.8,
              "rooms": [
                {
                  "name": "Global Boardroom (360° Marina Panorama)",
                  "area_sqm": 160
                },
                {
                  "name": "Private Dining Salon",
                  "area_sqm": 78
                },
                {
                  "name": "Executive Chairman Office",
                  "area_sqm": 82
                },
                {
                  "name": "Helipad Access Lobby",
                  "area_sqm": 42
                }
              ]
            }
          ]
        },
        {
          "floor_id": "SGP-BLD-00001-B1",
          "level_index": -1,
          "label": "Basement 1 — Subterranean MRT Concourse Link",
          "z_min": -1.5,
          "z_max": 3.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED",
          "strata_units": [
            {
              "unit_id": "Example B1-1",
              "name": "Underground Link",
              "gross_area_sqm": 420,
              "net_internal_area_sqm": 395,
              "ceiling_height": 4.2,
              "rooms": [
                {
                  "name": "Subterranean Pedestrian Concourse",
                  "area_sqm": 280
                },
                {
                  "name": "Faregate & Ticketing Hub",
                  "area_sqm": 75
                },
                {
                  "name": "District Cooling Distribution Vault",
                  "area_sqm": 40
                }
              ]
            }
          ]
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00002",
      "name": "Marina Bay Financial Centre — Tower 1",
      "city": "singapore",
      "lat": 1.2801,
      "lon": 103.8533,
      "ground_elevation": 3.2,
      "roof_elevation": 189.2,
      "height": 186,
      "floor_count": 33,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-MBF-a1c8e3f2b405",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00002-F00",
          "level_index": 0,
          "label": "Ground Banking Atrium",
          "z_min": 3.2,
          "z_max": 8.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00002-F33",
          "level_index": 33,
          "label": "Floor 33 — Roof Plant",
          "z_min": 181,
          "z_max": 186,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00003",
      "name": "Marina Bay Financial Centre — Tower 2",
      "city": "singapore",
      "lat": 1.2806,
      "lon": 103.8541,
      "ground_elevation": 3.2,
      "roof_elevation": 242.2,
      "height": 239,
      "floor_count": 50,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-MBF-c3e0f5a4d617",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00003-F00",
          "level_index": 0,
          "label": "Ground Lobby",
          "z_min": 3.2,
          "z_max": 8,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00004",
      "name": "Marina Bay Sands — Towers & SkyPark",
      "city": "singapore",
      "lat": 1.2834,
      "lon": 103.8607,
      "ground_elevation": 3,
      "roof_elevation": 203,
      "height": 200,
      "floor_count": 57,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-MBS-e4f1a2b3c4d5",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00004-F00",
          "level_index": 0,
          "label": "Hotel Grand Atrium (Tower 1-3)",
          "z_min": 3,
          "z_max": 12,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00004-F22",
          "level_index": 22,
          "label": "Floor 22 Guest Suites",
          "z_min": 78,
          "z_max": 81.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00004-F57",
          "level_index": 57,
          "label": "Cantilevered Sands SkyPark Deck",
          "z_min": 195,
          "z_max": 203,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00004-B1",
          "level_index": -1,
          "label": "Shoppes at Marina Bay Sands B1",
          "z_min": -3,
          "z_max": 3,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00005",
      "name": "Marina One — West Tower (Commercial)",
      "city": "singapore",
      "lat": 1.277,
      "lon": 103.8528,
      "ground_elevation": 3,
      "roof_elevation": 143,
      "height": 140,
      "floor_count": 30,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-MRO-f5a2b3c4d5e6",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00005-F00",
          "level_index": 0,
          "label": "Green Heart Central Plaza",
          "z_min": 3,
          "z_max": 8.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00005-F30",
          "level_index": 30,
          "label": "Floor 30 Commercial Office",
          "z_min": 135,
          "z_max": 140,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00006",
      "name": "Marina One — East Tower (Residences)",
      "city": "singapore",
      "lat": 1.2776,
      "lon": 103.8538,
      "ground_elevation": 3,
      "roof_elevation": 143,
      "height": 140,
      "floor_count": 34,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-MRO-a6b3c4d5e6f7",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00006-F00",
          "level_index": 0,
          "label": "Residential Foyer",
          "z_min": 3,
          "z_max": 7.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00007",
      "name": "Ocean Financial Centre",
      "city": "singapore",
      "lat": 1.283,
      "lon": 103.8525,
      "ground_elevation": 2.8,
      "roof_elevation": 247.8,
      "height": 245,
      "floor_count": 43,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-OFC-b7c4d5e6f7a8",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00007-F00",
          "level_index": 0,
          "label": "Solar Wall Main Lobby",
          "z_min": 2.8,
          "z_max": 8,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00008",
      "name": "Guoco Tower (Tanjong Pagar Centre)",
      "city": "singapore",
      "lat": 1.2764,
      "lon": 103.8457,
      "ground_elevation": 4,
      "roof_elevation": 287.7,
      "height": 283.7,
      "floor_count": 68,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-GCT-c8d5e6f7a8b9",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00008-F00",
          "level_index": 0,
          "label": "Ground Urban Park & Atrium",
          "z_min": 4,
          "z_max": 9.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00008-F01",
          "level_index": 1,
          "label": "Offices Level 1",
          "z_min": 9.5,
          "z_max": 14,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00008-F39",
          "level_index": 39,
          "label": "Floor 39 Wallich Residence",
          "z_min": 165,
          "z_max": 169,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00008-F68",
          "level_index": 68,
          "label": "Super Penthouse (Summit)",
          "z_min": 279,
          "z_max": 283.7,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00008-B1",
          "level_index": -1,
          "label": "Direct MRT Concourse B1",
          "z_min": -2,
          "z_max": 4,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00009",
      "name": "One Raffles Place — Tower 1",
      "city": "singapore",
      "lat": 1.2842,
      "lon": 103.8512,
      "ground_elevation": 2.8,
      "roof_elevation": 283.8,
      "height": 281,
      "floor_count": 63,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-ORP-d4f0a8c2b119",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00009-F00",
          "level_index": 0,
          "label": "Ground Floor Atrium",
          "z_min": 2.8,
          "z_max": 7.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00009-F63",
          "level_index": 63,
          "label": "Floor 63 Rooftop Bar",
          "z_min": 275,
          "z_max": 281,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00010",
      "name": "One Raffles Place — Tower 2",
      "city": "singapore",
      "lat": 1.2847,
      "lon": 103.8518,
      "ground_elevation": 2.8,
      "roof_elevation": 211.8,
      "height": 209,
      "floor_count": 38,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-ORP-e9f6a7b8c9d0",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00010-F00",
          "level_index": 0,
          "label": "Ground Lobby",
          "z_min": 2.8,
          "z_max": 7.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00011",
      "name": "Republic Plaza",
      "city": "singapore",
      "lat": 1.2832,
      "lon": 103.8506,
      "ground_elevation": 2.8,
      "roof_elevation": 282.8,
      "height": 280,
      "floor_count": 66,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-RPZ-f0a7b8c9d0e1",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00011-F00",
          "level_index": 0,
          "label": "Ground 4-Storey Atrium",
          "z_min": 2.8,
          "z_max": 14.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00011-F66",
          "level_index": 66,
          "label": "Floor 66 Sky Club",
          "z_min": 274,
          "z_max": 280,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00012",
      "name": "UOB Plaza One",
      "city": "singapore",
      "lat": 1.2855,
      "lon": 103.851,
      "ground_elevation": 2.8,
      "roof_elevation": 282.8,
      "height": 280,
      "floor_count": 67,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-UOB-a1b8c9d0e1f2",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00012-F00",
          "level_index": 0,
          "label": "Singapore River Promenade Lobby",
          "z_min": 2.8,
          "z_max": 8.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00013",
      "name": "CapitaSpring (88 Market St)",
      "city": "singapore",
      "lat": 1.2843,
      "lon": 103.85,
      "ground_elevation": 3,
      "roof_elevation": 283,
      "height": 280,
      "floor_count": 51,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-CPS-b2c9d0e1f2a3",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00013-F00",
          "level_index": 0,
          "label": "Ground Public Atrium",
          "z_min": 3,
          "z_max": 9,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00013-F17",
          "level_index": 17,
          "label": "Green Oasis Sky Garden L17",
          "z_min": 98,
          "z_max": 104,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00013-F20",
          "level_index": 20,
          "label": "Green Oasis Sky Garden L20",
          "z_min": 114,
          "z_max": 120,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00013-F51",
          "level_index": 51,
          "label": "1-Arden Rooftop Urban Farm",
          "z_min": 274,
          "z_max": 280,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00014",
      "name": "CapitaGreen",
      "city": "singapore",
      "lat": 1.282,
      "lon": 103.8508,
      "ground_elevation": 3,
      "roof_elevation": 245,
      "height": 242,
      "floor_count": 40,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-CPG-c3d0e1f2a3b4",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00014-F00",
          "level_index": 0,
          "label": "Botanical Double-Skin Lobby",
          "z_min": 3,
          "z_max": 8.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00015",
      "name": "Asia Square — Tower 1",
      "city": "singapore",
      "lat": 1.2785,
      "lon": 103.8511,
      "ground_elevation": 3.2,
      "roof_elevation": 232.2,
      "height": 229,
      "floor_count": 43,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-ASQ-d4e1f2a3b4c5",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00015-F00",
          "level_index": 0,
          "label": "The Cube Covered Square",
          "z_min": 3.2,
          "z_max": 9,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00016",
      "name": "Asia Square — Tower 2 (The Westin)",
      "city": "singapore",
      "lat": 1.279,
      "lon": 103.852,
      "ground_elevation": 3.2,
      "roof_elevation": 224.2,
      "height": 221,
      "floor_count": 46,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-ASQ-e5f2a3b4c5d6",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00016-F00",
          "level_index": 0,
          "label": "Hotel & Office Grand Lobby",
          "z_min": 3.2,
          "z_max": 9,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00017",
      "name": "The Pinnacle@Duxton (Towers 1A-1G)",
      "city": "singapore",
      "lat": 1.2772,
      "lon": 103.8415,
      "ground_elevation": 6,
      "roof_elevation": 162,
      "height": 156,
      "floor_count": 50,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-PIN-f6a3b4c5d6e7",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00017-F00",
          "level_index": 0,
          "label": "Ground Plaza & Food Court",
          "z_min": 6,
          "z_max": 10.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00017-F26",
          "level_index": 26,
          "label": "Skybridge 1 (500m Loop)",
          "z_min": 86,
          "z_max": 90.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00017-F50",
          "level_index": 50,
          "label": "Skybridge 2 (Viewing Deck)",
          "z_min": 156,
          "z_max": 162,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00018",
      "name": "Singapore Land Authority (SLA) — Revenue House",
      "city": "singapore",
      "lat": 1.3182,
      "lon": 103.8446,
      "ground_elevation": 12,
      "roof_elevation": 110,
      "height": 98,
      "floor_count": 24,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-SLA-a7b4c5d6e7f8",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00018-F00",
          "level_index": 0,
          "label": "SLA Land Titles Customer Service",
          "z_min": 12,
          "z_max": 17.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-BLD-00018-F24",
          "level_index": 24,
          "label": "Chief Executive Cadastral Suite",
          "z_min": 104,
          "z_max": 110,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-BLD-00019",
      "name": "Victoria Concert Hall (Heritage Air-Rights)",
      "city": "singapore",
      "lat": 1.2882,
      "lon": 103.852,
      "ground_elevation": 3.5,
      "roof_elevation": 57.5,
      "height": 54,
      "floor_count": 4,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-VCH-b8c5d6e7f8a9",
      "data_label": "UNVERIFIED",
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "UNVERIFIED"
      },
      "floors": [
        {
          "floor_id": "SGP-BLD-00019-F00",
          "level_index": 0,
          "label": "Heritage Concert Foyer",
          "z_min": 3.5,
          "z_max": 12,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-INF-00001",
      "name": "Bayfront MRT Underground Interchange (Circle & Downtown Lines)",
      "city": "singapore",
      "lat": 1.2818,
      "lon": 103.859,
      "ground_elevation": 3,
      "roof_elevation": 3,
      "height": -22.5,
      "floor_count": 4,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-UG-MRT-c5a1e7f02d88",
      "data_label": "SYNTHETIC",
      "is_underground": true,
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "SYNTHETIC"
      },
      "floors": [
        {
          "floor_id": "SGP-INF-00001-U1",
          "level_index": -1,
          "label": "Underground Mezzanine & Concourse",
          "z_min": -2.5,
          "z_max": 3,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-INF-00001-U2",
          "level_index": -2,
          "label": "Circle Line Upper Platform",
          "z_min": -9.5,
          "z_max": -2.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-INF-00001-U3",
          "level_index": -3,
          "label": "Downtown Line Lower Platform",
          "z_min": -19.5,
          "z_max": -9.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-INF-00002",
      "name": "Raffles Place MRT Subterranean 4-Tier Complex",
      "city": "singapore",
      "lat": 1.2838,
      "lon": 103.8515,
      "ground_elevation": 2.8,
      "roof_elevation": 2.8,
      "height": -28,
      "floor_count": 4,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-UG-MRT-d6b2f8a13e99",
      "data_label": "SYNTHETIC",
      "is_underground": true,
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "SYNTHETIC"
      },
      "floors": [
        {
          "floor_id": "SGP-INF-00002-U1",
          "level_index": -1,
          "label": "Underground Shopping Concourse",
          "z_min": -3,
          "z_max": 2.8,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-INF-00002-U2",
          "level_index": -2,
          "label": "Upper Cross-Platform Deck",
          "z_min": -14,
          "z_max": -3,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-INF-00002-U3",
          "level_index": -3,
          "label": "Lower Cross-Platform Deck",
          "z_min": -25.2,
          "z_max": -14,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-INF-00003",
      "name": "Marina Bay Underground Pedestrian Network (UPN)",
      "city": "singapore",
      "lat": 1.2782,
      "lon": 103.8533,
      "ground_elevation": 3.2,
      "roof_elevation": 3.2,
      "height": -7.5,
      "floor_count": 1,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-UG-UPN-e7c3a9b24f00",
      "data_label": "SYNTHETIC",
      "is_underground": true,
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "SYNTHETIC"
      },
      "floors": [
        {
          "floor_id": "SGP-INF-00003-U1",
          "level_index": -1,
          "label": "Air-Conditioned Pedestrian Spine",
          "z_min": -4.3,
          "z_max": 3.2,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-INF-00004",
      "name": "Marina Bay Common Services Tunnel (CST)",
      "city": "singapore",
      "lat": 1.2795,
      "lon": 103.854,
      "ground_elevation": 3,
      "roof_elevation": 3,
      "height": -16,
      "floor_count": 2,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-UG-CST-f8d4b0c35a11",
      "data_label": "SYNTHETIC",
      "is_underground": true,
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "SYNTHETIC"
      },
      "floors": [
        {
          "floor_id": "SGP-INF-00004-U1",
          "level_index": -1,
          "label": "Electrical 66kV & Telecom Chute",
          "z_min": -6,
          "z_max": 3,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-INF-00004-U2",
          "level_index": -2,
          "label": "District Cooling & Potable Mains",
          "z_min": -13,
          "z_max": -6,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    },
    {
      "building_id": "SGP-INF-00005",
      "name": "Jurong Rock Caverns (Subterranean Liquid Storage)",
      "city": "singapore",
      "lat": 1.258,
      "lon": 103.712,
      "ground_elevation": 2.5,
      "roof_elevation": 2.5,
      "height": -130,
      "floor_count": 3,
      "source": "Compiled by the project team; original source not recorded",
      "confidence": "UNVERIFIED",
      "validation_status": "NOT_ASSESSED",
      "prototype_3d_id": "3D-SGP-UG-JRC-a9e5c1d46b22",
      "data_label": "SYNTHETIC",
      "is_underground": true,
      "provenance": {
        "source_dataset": "Compiled by the project team; original source not recorded",
        "crs": "EPSG:4326",
        "status": "SYNTHETIC"
      },
      "floors": [
        {
          "floor_id": "SGP-INF-00005-U1",
          "level_index": -1,
          "label": "Vertical Access Shaft (-60m)",
          "z_min": -60,
          "z_max": 2.5,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-INF-00005-U2",
          "level_index": -2,
          "label": "Operation Gallery & Pump Room",
          "z_min": -100,
          "z_max": -60,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        },
        {
          "floor_id": "SGP-INF-00005-U3",
          "level_index": -3,
          "label": "Deep Hydrocarbon Storage Cavern",
          "z_min": -127.5,
          "z_max": -100,
          "confidence": "UNVERIFIED",
          "status": "NOT_ASSESSED"
        }
      ]
    }
  ]
}''')

PARCELS_DB: Dict[str, List[dict]] = json.loads('''{
  "bengaluru": [],
  "mumbai": [],
  "netherlands": [
    {
      "parcel_id": "NLD-PRC-301",
      "source_parcel_id": "hand-drawn",
      "country": "Netherlands",
      "city": "netherlands",
      "coordinates": [
        [
          4.4852,
          51.9022
        ],
        [
          4.4888,
          51.9022
        ],
        [
          4.4888,
          51.9052
        ],
        [
          4.4852,
          51.9052
        ]
      ],
      "elevation_reference": -0.5,
      "source": "Rectangle drawn by the project team, not a survey",
      "status": "NOT_ASSESSED",
      "data_provenance": "PROXY"
    },
    {
      "parcel_id": "NLD-PRC-302",
      "source_parcel_id": "hand-drawn",
      "country": "Netherlands",
      "city": "netherlands",
      "coordinates": [
        [
          4.4815,
          51.9005
        ],
        [
          4.4845,
          51.9005
        ],
        [
          4.4845,
          51.903
        ],
        [
          4.4815,
          51.903
        ]
      ],
      "elevation_reference": -0.2,
      "source": "Rectangle drawn by the project team, not a survey",
      "status": "NOT_ASSESSED",
      "data_provenance": "PROXY"
    },
    {
      "parcel_id": "NLD-PRC-303",
      "source_parcel_id": "hand-drawn",
      "country": "Netherlands",
      "city": "netherlands",
      "coordinates": [
        [
          4.47,
          51.9215
        ],
        [
          4.4745,
          51.9215
        ],
        [
          4.4745,
          51.9245
        ],
        [
          4.47,
          51.9245
        ]
      ],
      "elevation_reference": 0.4,
      "source": "Rectangle drawn by the project team, not a survey",
      "status": "NOT_ASSESSED",
      "data_provenance": "PROXY"
    },
    {
      "parcel_id": "NLD-PRC-304",
      "source_parcel_id": "hand-drawn",
      "country": "Netherlands",
      "city": "netherlands",
      "coordinates": [
        [
          4.484,
          51.9185
        ],
        [
          4.488,
          51.9185
        ],
        [
          4.488,
          51.9215
        ],
        [
          4.484,
          51.9215
        ]
      ],
      "elevation_reference": 0.2,
      "source": "Rectangle drawn by the project team, not a survey",
      "status": "NOT_ASSESSED",
      "data_provenance": "PROXY"
    }
  ],
  "singapore": [
    {
      "parcel_id": "SGP-PRC-401",
      "source_parcel_id": "hand-drawn",
      "country": "Singapore",
      "city": "singapore",
      "coordinates": [
        [
          103.852,
          1.2785
        ],
        [
          103.8565,
          1.2785
        ],
        [
          103.8565,
          1.282
        ],
        [
          103.852,
          1.282
        ]
      ],
      "elevation_reference": 3.2,
      "source": "Rectangle drawn by the project team, not a survey",
      "status": "NOT_ASSESSED",
      "data_provenance": "PROXY"
    },
    {
      "parcel_id": "SGP-PRC-402",
      "source_parcel_id": "hand-drawn",
      "country": "Singapore",
      "city": "singapore",
      "coordinates": [
        [
          103.844,
          1.275
        ],
        [
          103.8475,
          1.275
        ],
        [
          103.8475,
          1.2785
        ],
        [
          103.844,
          1.2785
        ]
      ],
      "elevation_reference": 4,
      "source": "Rectangle drawn by the project team, not a survey",
      "status": "NOT_ASSESSED",
      "data_provenance": "PROXY"
    },
    {
      "parcel_id": "SGP-PRC-403",
      "source_parcel_id": "hand-drawn",
      "country": "Singapore",
      "city": "singapore",
      "coordinates": [
        [
          103.8495,
          1.2825
        ],
        [
          103.853,
          1.2825
        ],
        [
          103.853,
          1.286
        ],
        [
          103.8495,
          1.286
        ]
      ],
      "elevation_reference": 2.8,
      "source": "Rectangle drawn by the project team, not a survey",
      "status": "NOT_ASSESSED",
      "data_provenance": "PROXY"
    },
    {
      "parcel_id": "SGP-PRC-404",
      "source_parcel_id": "hand-drawn",
      "country": "Singapore",
      "city": "singapore",
      "coordinates": [
        [
          103.8395,
          1.2755
        ],
        [
          103.8435,
          1.2755
        ],
        [
          103.8435,
          1.279
        ],
        [
          103.8395,
          1.279
        ]
      ],
      "elevation_reference": 6,
      "source": "Rectangle drawn by the project team, not a survey",
      "status": "NOT_ASSESSED",
      "data_provenance": "PROXY"
    }
  ]
}''')


# ------------------------------------------------------------------------------
# Real building outlines (Overture Maps) for pilot buildings that have one.
# Generated by backend/scripts/fetch_pilot_footprints.py; buildings without a confident
# match keep no footprint (validation then reports the geometry as unverifiable).
# ------------------------------------------------------------------------------
def _attach_real_footprints() -> int:
    from ulpin3d.paths import REFERENCE
    path = REFERENCE / "pilot_footprints_overture.geojson"
    if not path.exists():
        return 0
    by_id = {f["properties"]["building_id"]: f for f in json.loads(path.read_text()).get("features", [])}
    attached = 0
    for buildings in BUILDINGS_DB.values():
        for b in buildings:
            f = by_id.get(b.get("building_id"))
            if not f or b.get("footprint"):
                continue
            ring = f["geometry"]["coordinates"][0]
            b["footprint"] = [[round(x, 7), round(y, 7)] for x, y in ring[:-1]]
            p = f["properties"]
            b["footprint_source"] = {
                "dataset": "Overture Maps buildings",
                "overture_id": p.get("overture_id"),
                "upstream": [s.get("dataset") for s in (p.get("sources") or [])],
                "match": p.get("match"),
                "distance_m": p.get("distance_m"),
                "attribution": p.get("attribution"),
            }
            attached += 1
    return attached


FOOTPRINTS_ATTACHED = _attach_real_footprints()


# A college campus with outlines of its own, see campus.py
def _add_campus() -> None:
    from ulpin3d.api.demo import campus
    if campus.OUTLINES.exists():
        records = campus.load()
        BUILDINGS_DB[campus.CITY], PARCELS_DB[campus.CITY] = records["buildings"], records["parcels"]


_add_campus()


# Three Indian cities from open data, see cities.py. The underground examples follow behind the buildings.
def _add_cities() -> None:
    from ulpin3d.api.demo import cities
    for city in cities.names():
        records = cities.load(city)
        BUILDINGS_DB[city] = records["buildings"] + BUILDINGS_DB.get(city, [])
        PARCELS_DB[city] = records["parcels"]


_add_cities()
