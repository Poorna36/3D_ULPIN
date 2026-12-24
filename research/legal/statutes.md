# Statute register

Checked on 24 December 2026. "Read" means the text of the provision itself was read; the link is the
copy that was used. Nothing here is legal advice, and the mapping from our object classes to these
statutes needs a lawyer's review.

## In force and used by the project

| Subject | Provision | What it says | How it was checked |
|---|---|---|---|
| Flats, Karnataka | **Karnataka Apartment (Ownership and Management) Act, 2026** (Karnataka Act 45 of 2026), ss. 2(cc), 3(2), 11 | Undivided share = private area of the flat / total private area of all flats, unless the declaration or deed says otherwise. Private area = RERA carpet area + external walls and exclusive balcony + 33% (or the percentage in the deed) of any terrace, garden or open space sold with the flat | Read in a [public copy of the Gazette](https://www.nammakaoma.in/KAOMA_Act_2026_Gazette.pdf) |
| | s. 14(1) | The declaration must contain the sanctioned plan, the number of storeys and basements, each flat's number, location in the building, private and carpet area, and its undivided share | Read, same copy |
| | s. 24(3), (4) | The association must keep the building in line with the sanctioned plan and act against violations and unauthorised construction | Read, same copy |
| | s. 66 | Repeals the Karnataka Apartment Ownership Act, 1972 and the Karnataka Ownership of Flats Act, 1972; accrued rights are saved | Read, same copy |
| | Commencement | 5 December 2026, notification UDD 112 MNU 2025 (P-13) of 1 December 2026 | [Secondary source](https://nammaward.in/wardpulse/karnataka-names-5-december-as-start-date-for-new-apartment-law); Gazette notice not seen |
| Flats, Maharashtra | **Maharashtra Apartment Ownership Act, 1970**, s. 6(1), (2) | Undivided share = the percentage written in the Declaration, which has a permanent character. **It is not computed from area** | Quoted by [Indian Kanoon](https://future.indiankanoon.org/doc/122067992/), seen as a search extract |
| Carpet area | Real Estate (Regulation and Development) Act, 2016, s. 2(k) | Net usable floor area, excluding external walls, service shafts, exclusive balcony or verandah and open terrace | [Haryana RERA document](https://haryanarera.gov.in/regulations/Sale_of_ApartmentsFloors_in_a_Real_Estate_Project_on_the_basis_of_Carpet_Area.pdf), seen as a search extract |
| Metro tunnels and viaducts | **Metro Railways (Construction of Works) Act, 1978**, ss. 6, 7, 10 | The Government can acquire land *or* "any right of user, or any right in the nature of easement" | Read in the [Tripura High Court copy](https://www.thc.nic.in/Central%20Governmental%20Acts/Metro%20Railways%20(Construction%20of%20Works)%20Act,%201978..pdf) |
| Building near a metro | same, s. 20(1) | Anyone developing along or on the alignment must first submit details to the metro administration and follow its conditions | Read, same copy |
| | same, s. 21(1)(a) | By notification, building can be prohibited above the alignment or within a distance "not exceeding twenty metres" on either side | Read, same copy |
| | same, s. 23(1) | The metro administration may *strengthen* buildings within a radius "not exceeding fifty metres" | Read, same copy |
| Building near Mumbai Metro Line 3 | MMRC public notice, reported as dated 30 November 2025 | Prior MMRC approval for redevelopment or construction in a 50 m influence zone on each side | [Press report](https://www.freepressjournal.in/mumbai/metro-3-mmrc-approval-made-mandatory-for-redevelopment-within-50-metre-zone); notice itself not seen |
| Airspace | **Bharatiya Vayuyan Adhiniyam, 2024** | Replaces the Aircraft Act, 1934 from 1 January 2025 | [AZB](https://www.azbpartners.com/bank/bharatiya-vayuyan-vidheyak/), [Indian Infrastructure](https://indianinfrastructure.com/2025/02/03/bharatiya-vayuyan-adhiniyam-2024-comes-into-force/); Act text not read |

## Cited by the project today, and wrong or unproven

| Where | What it says | Problem |
|---|---|---|
| `backend/core/grammar.py`, class U, C, P for Karnataka; `t4_admin.py`; 23 pilot records | Karnataka Apartment Ownership Act 1972 | Repealed (s. 66 above) |
| `grammar.py`, class T | RFCTLARR Act 2013, "Subterranean Easement Provisions", status ENACTED | No such provision was found. The metro basis is the right of user in the 1978 Act. Whether that right can carry a registrable 3D title is **ASSUMED** |
| `grammar.py`, class A | Aircraft Act 1934, STATUTORY_RESTRICTION | Act replaced. A height limit is a restriction, not a property right in air, so an airspace lot stays **ASSUMED** |
| `grammar.py`, class I | Indian Telegraph Act 1885, s. 10 | The Telecommunications Act 2023, s. 60 repeals it. No notification bringing s. 60 into force was found, so the status is **UNVERIFIED** |
| Validation console; Lodha World One record | "Metro Railways Act 1978, 50 m zone", "statutory 50 m clearance" | The Act's 50 m is about strengthening buildings. Its prohibition limit is 20 m. The 50 m approval zone comes from the MMRC notice |
| `t4_admin.py` | One share rule for both states | Karnataka computes from private area; Maharashtra uses the declared percentage |

## Still to do

- Official Gazette copies of the Karnataka commencement notice and the MMRC notice.
- Current text of the Maharashtra Act, s. 6, after the 2018 and 2023 amendments.
- Section-level reading for classes S, B and L (land revenue, planning and municipal Acts). They keep the
  status **UNVERIFIED** until then.
