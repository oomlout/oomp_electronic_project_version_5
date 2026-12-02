# Adafruit 2-axis joystick breakout

<img src="images/pcb_studio.png" alt="Studio render of Adafruit 2-axis joystick breakout with the placed OOMP models" width="640">

A breakout for a through-hole joystick with a five-pin header and four corner mounting holes.

## Workbook snapshot

**Assembly completeness · 50/100** &nbsp; `█████░░░░░`

| Milestone | Progress |
| --- | ---: |
| Parts identified in OOMP | 1 / 2 |
| 3D models placed | 1 / 2 |

**Next milestone** · Match the part at `U1` (JOYSTICKPTH).

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_2_axis_joystick_breakout_board_with_mounting_holes_2_axis_joystick_current/board_explorer.html) · [Upstream design](https://github.com/adafruit/2-axis-joystick-breakout-board-with-mounting-holes/blob/master/joystick.brd)

## Board details

| Board record | Saved detail |
| --- | --- |
| Board dimensions | 38.10 × 38.10 mm (KiCad Edge.Cuts) |
| Placements by side | 2 front · 0 back |
| Extracted design | 2 schematic symbols · 7 PCB footprints · 7 component records |
| Mounting and locating holes | 8 total · 4 identified in OOMP |
| Upstream revision | `master` · current |

<details>
<summary>Assembly score and outstanding placements</summary>

Each eligible placement earns one point for an accepted OOMP match and one for a placed 3D model. The score scales those points to 100. The placement report excludes 5 footprints from both milestones, including holes and other non-populated features.

| Reference(s) | Component | Open work |
| --- | --- | --- |
| U1 | JOYSTICKPTH | Identify the OOMP part |

[Placement report](data/blender/coverage.json)

</details>

<details>
<summary>Bill of materials · 2 groups</summary>

| References | Qty | Component | Footprint | OOMP identity |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | Connector Header PH2.54-1X5P-H25 | `joystick-import-fps:1X05` | `electronic_connector_header_2_54_mm_pitch_through_hole_5_pin` |
| U1 | 1 | JOYSTICKPTH | `joystick-import-fps:JOYSTICK` | Unmatched |

</details>

<details>
<summary>Mechanical details · 8 holes</summary>

Hole centres are in millimetres from the board drawing’s upper-left origin. X increases to the right and Y increases downward.

| Hole | Reference | Drill | Role | Board X, Y | KiCad X, Y | OOMP match |
| --- | --- | --- | --- | --- | --- | --- |
| MH1 | U1 | diameter 1.397 mm · plated | shield mount | 11.430, 12.383 | 11.430, -25.718 | unmatched |
| MH2 | U1 | diameter 1.397 mm · plated | shield mount | 11.430, 25.718 | 11.430, -12.383 | unmatched |
| MH4 | U1 | diameter 1.397 mm · plated | shield mount | 26.670, 12.383 | 26.670, -25.718 | unmatched |
| MH3 | U1 | diameter 1.397 mm · plated | shield mount | 26.670, 25.718 | 26.670, -12.383 | unmatched |
| MH5 | UNK_HOLE_0 | diameter 3.2 mm · unplated | mounting | 3.810, 34.290 | 3.810, -3.810 | matched |
| MH6 | UNK_HOLE_1 | diameter 3.2 mm · unplated | mounting | 3.810, 3.810 | 3.810, -34.290 | matched |
| MH7 | UNK_HOLE_2 | diameter 3.2 mm · unplated | mounting | 34.290, 3.810 | 34.290, -34.290 | matched |
| MH8 | UNK_HOLE_3 | diameter 3.2 mm · unplated | mounting | 34.290, 34.290 | 34.290, -3.810 | matched |

[Mechanical drawing](data/generated_data/src/board_mechanical.svg)

</details>

<details>
<summary>Main nets and design review</summary>

| Net | Pads | Connected references |
| --- | ---: | --- |
| `N$2` | 4 | JP1, U1 |
| `N$1` | 3 | JP1, U1 |
| `N$3` | 2 | JP1, U1 |
| `N$4` | 2 | JP1, U1 |
| `N$5` | 2 | JP1, U1 |

- 1 physical component records are not yet matched to an OOMP part.

</details>
