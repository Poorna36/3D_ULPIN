# Identifiers

An object has four names with four jobs. **None of them is an official ULPIN.**

| Name | Example | Changes when | Job |
|---|---|---|---|
| ID (RID) | `MH2700010001AA-B0001-U00001-2` | never | Permanent name in the registry |
| Natural key | `EW5IB7VCK7C75ZHM` | the shape or place really changes | Recognise an object from its geometry |
| Spatial address | `SA-32643-10M-…` | the place changes | Which grid cells an object touches |
| Public ID | `MH-7Q3KD9XW2A-3` | never | To be shown to anybody |

Why a name and a key: the Department of Land Resources computes the 2D ULPIN from coordinates, so it changes when a parcel is divided, and it reveals the
location. A permanent ID plus a key that follows the shape keeps both advantages.

## ID

`parcel ULPIN (14) - building (B + 4) - class (1) + number (5) - check character`

Building and number use Crockford's base 32, without I, L, O and U. The number is the next free one of its class in the building.

The check character follows ISO 7064 MOD 37,36. It catches every single wrong character and 99.84% of swaps of two neighbours: 72 of 45,360 possible
cases go unnoticed (experiment E1).

## Public ID

The other three names lead to the place: the ID holds the number of the parcel, which the Department computes from its coordinates. Its concept paper advises against
showing that number in public and suggests a random number with the code of the state. The public ID is that: state, ten random characters, check character.

`GET /public/{public_id}` answers with the kind of object, its status, the office, the date and the data label. It never names the parcel, the building, the place, the
shape or a right, and there is no public way back to the ID.

## Classes

| | Object | Legal basis in our register |
|---|---|---|
| S | Column of a land parcel | Unverified |
| B | Building | Unverified |
| L | Storey | Unverified |
| U | Unit: flat, shop, office | Enacted |
| C | Common area | Enacted |
| P | Parking, storage | Unverified |
| A | Airspace above a building | Assumed |
| T | Tunnel, basement lot | Assumed |
| E | Elevated corridor | Assumed |
| I | Utility segment | Unverified |

"Enacted" means we read a provision that covers such an object. "Assumed" means we found no law that lets it be registered on its own. Sources and
dates are in `backend/data/reference/statutes.yaml`; a lawyer has to review the mapping.

## Natural key

See [natural_key.md](../methods/natural_key.md). The registry stores the key together with what a later survey needs to recompute it.

## Spatial address

The cells of 100 m, 10 m and 1 m that the object's bounding box touches, numbered along a Morton curve and prefixed with the map zone. A level that
would need too many cells is left out and named, never cut short.

## Continuity

When a new shape arrives for a registered object, their common volume decides:

| Result | When |
|---|---|
| CONTINUE | They share at least 90% of their joint volume, with the same class and parent. The ID stays, a new version is added |
| SPLIT | The new shape is a part of the old one (at least 90% inside, at most 60% of it) |
| MERGE | The new shape swallows the old one, or several |
| NEW | They hardly overlap (below 5%) |
| AMBIGUOUS | Everything else, and every shape that is not a closed solid. Nothing is written until an examiner decides |

The limits 90, 60 and 5% are our own choice.
