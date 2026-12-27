# Hardware/MyoWare_Proto_Shield

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **21 of 21 eligible references (100.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP18, JP19 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4, JP5, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP13, JP14, JP15, JP16, JP17 | 15 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP20, JP21 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

Every eligible reference has an accepted OOMP match.

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MyoWare_Proto_Shield)


<!-- catalogue-blocks:start -->
## Functional blocks

Overlapping outline copies. JP13 to JP15 each join only pins 1 and 2. The two shield pairs carry raw and processed paths separately.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 132 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP10](oomp_normalized/presentation/functional_blocks.html#B1) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B2) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B3) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B4) | REFERENCE pair | Only pins 1 and 2 share REFERENCE. Other positions are unassigned. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B5) | END pair | Only pins 1 and 2 share END. Other positions are unassigned. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B6) | MID pair | Only pins 1 and 2 share MID. Other positions are unassigned. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B7) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B8) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B10) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B11) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B12) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B13) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B14) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B15) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B16) | Processed row | VCC, GND and SIG pass between JP18 and JP19. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B17) | Processed row | VCC, GND and SIG pass between JP18 and JP19. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B18) | Raw contacts | RAW_EMG, SHIELD_PWR and GND pass between JP1 and JP2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B19) | Raw contacts | RAW_EMG, SHIELD_PWR and GND pass between JP1 and JP2. |
<!-- catalogue-blocks:end -->
