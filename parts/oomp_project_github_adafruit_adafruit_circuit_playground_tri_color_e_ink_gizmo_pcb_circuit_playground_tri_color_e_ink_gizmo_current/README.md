# Circuit Playground Tri-color E-Ink Gizmo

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

OOMP matched **21 of 46 eligible references (45.7%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 59 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C8, C15 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7, C9, C10, C13, C16, C22, C23, C24 | 10 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0805_0_47_ohm`](https://oom.lt/electronic_resistor_0805_0_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D3 | MBR0530 | SOD-123 | Component family was inferred, but package size was not. |
| D4 | MBR0530 | SOD-123 | Component family was inferred, but package size was not. |
| D5 | MBR0530 | SOD-123 | Component family was inferred, but package size was not. |
| EINK2 | EINK_24PIN_154IN | EINK_154IN | No supported OOMP component family could be inferred. |
| L1 | 10uH | INDUCTOR_4X4MM_NR401 | Component family was inferred, but package size was not. |
| LEFT0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| Q5 | IRLML0100 | SOT23-3 | Component family was inferred, but package size was not. |
| RIGHT0 | JST PH 3 | JSTPH3 | PCB pad count or mounting type conflicts with the inferred part. |
| TP2 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP3 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP4 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP5 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP6 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP7 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP8 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP9 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP10 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP11 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP12 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP13 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| U5 | PAM8302AASCR | MSOP8_0.65MM | No supported OOMP component family could be inferred. |
| U$1 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |
| VR2 | 10K trim | TRIMPOT_BOURNS_3303W | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Circuit-Playground-Tri-Color-E-Ink-Gizmo-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_circuit_playground_tri_color_e_ink_gizmo_pcb_circuit_playground_tri_color_e_ink_gizmo_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [host_shield](../../navigation/board_pattern/host_shield/README.md) / [circuit_playground](../../navigation/board_pattern/host_shield/circuit_playground/README.md) / [eink](../../navigation/board_pattern/host_shield/circuit_playground/eink/README.md) / [adafruit](../../navigation/board_pattern/host_shield/circuit_playground/eink/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Circuit Playground Tri color E Ink Gizmo modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Display](#display-blocks) | [Audio](#audio-blocks) | [Connector](#connector-blocks) | [Analog](#analog-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Panel bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [display_bias](../../navigation/functional_block/power_supply/display_bias/README.md) / [adafruit](../../navigation/functional_block/power_supply/display_bias/adafruit/README.md) / [adaf_e11881](../../navigation/functional_block/power_supply/display_bias/adafruit/adaf_e11881/README.md) | Q5 IRLML0100 (unmatched) · L1 10uH (unmatched) · [R6 .47ohm](https://oom.lt/electronic_resistor_0805_0_47_ohm) · [D5 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [C6 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C8 10uF/25V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [D3 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D4 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [C7 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e11881](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e11881/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e11881_b11](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e11881_b11/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e11881_b12](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e11881_b12/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e11881_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e11881_b13/README.md) | [C3 10uF/10V+](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Panel connector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [eink](../../navigation/functional_block/display/eink/README.md) / [adafruit](../../navigation/functional_block/display/eink/adafruit/README.md) / [adaf_e11881](../../navigation/functional_block/display/eink/adafruit/adaf_e11881/README.md) | EINK2 EINK_24PIN_154IN (unmatched) · [C5 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C10 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C16 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C22 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C23 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C24 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [R7 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Speaker amplifier](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [adafruit](../../navigation/functional_block/audio/amplifier/adafruit/README.md) / [adaf_e11881](../../navigation/functional_block/audio/amplifier/adafruit/adaf_e11881/README.md) | U5 PAM8302AASCR (unmatched) · VR2 10K trim (unmatched) · [C13 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C9 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [adafruit](../../navigation/functional_block/connector/sew_tab/adafruit/README.md) / [adaf_e11881](../../navigation/functional_block/connector/sew_tab/adafruit/adaf_e11881/README.md) | TP10 SEWTAP_SMTNUTM3 (unmatched) · TP11 SEWTAP_SMTNUTM3 (unmatched) · TP12 SEWTAP_SMTNUTM3 (unmatched) · TP13 SEWTAP_SMTNUTM3 (unmatched) · TP2 SEWTAP_SMTNUTM3 (unmatched) · TP3 SEWTAP_SMTNUTM3 (unmatched) · TP4 SEWTAP_SMTNUTM3 (unmatched) · TP5 SEWTAP_SMTNUTM3 (unmatched) · TP6 SEWTAP_SMTNUTM3 (unmatched) · TP7 SEWTAP_SMTNUTM3 (unmatched) · TP8 SEWTAP_SMTNUTM3 (unmatched) · TP9 SEWTAP_SMTNUTM3 (unmatched) |
| [B7 · Audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [adafruit](../../navigation/functional_block/connector/audio/adafruit/README.md) / [adaf_e11881](../../navigation/functional_block/connector/audio/adafruit/adaf_e11881/README.md) | U$1 CON_MOLEX_2P (unmatched) |
| [B8 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_e11881](../../navigation/functional_block/connector/jst/adafruit/adaf_e11881/README.md) | LEFT0 JST PH 3 (unmatched) |
| [B9 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_e11881_b9](../../navigation/functional_block/connector/jst/adafruit/adaf_e11881_b9/README.md) | RIGHT0 JST PH 3 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_e11881](../../navigation/functional_block/analog/resistor/adafruit/adaf_e11881/README.md) | [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_e11881_b6](../../navigation/functional_block/analog/resistor/adafruit/adaf_e11881_b6/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Zener](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [zener](../../navigation/functional_block/protection/zener/README.md) / [adafruit](../../navigation/functional_block/protection/zener/adafruit/README.md) / [adaf_e11881](../../navigation/functional_block/protection/zener/adafruit/adaf_e11881/README.md) | [D1 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B15 · Zener](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [zener](../../navigation/functional_block/protection/zener/README.md) / [adafruit](../../navigation/functional_block/protection/zener/adafruit/README.md) / [adaf_e11881_b15](../../navigation/functional_block/protection/zener/adafruit/adaf_e11881_b15/README.md) | [D2 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e11881](../../navigation/functional_block/test/contact/adafruit/adaf_e11881/README.md) | TP1 TESTPOINTROUND1.5MMNO (unmatched) |
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e11881_b17](../../navigation/functional_block/test/contact/adafruit/adaf_e11881_b17/README.md) | TP14 TESTPOINTROUND1.5MMNO (unmatched) |
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e11881_b18](../../navigation/functional_block/test/contact/adafruit/adaf_e11881_b18/README.md) | TP15 TESTPOINTROUND1.5MMNO (unmatched) |
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e11881_b19](../../navigation/functional_block/test/contact/adafruit/adaf_e11881_b19/README.md) | TP16 TESTPOINTROUND1.5MMNO (unmatched) |
| [B20 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e11881_b20](../../navigation/functional_block/test/contact/adafruit/adaf_e11881_b20/README.md) | TP17 TESTPOINTROUND1.5MMNO (unmatched) |
| [B21 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e11881_b21](../../navigation/functional_block/test/contact/adafruit/adaf_e11881_b21/README.md) | TP18 TESTPOINTROUND1.5MMNO (unmatched) |
| [B22 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e11881_b22](../../navigation/functional_block/test/contact/adafruit/adaf_e11881_b22/README.md) | BUSY0 TPTP15SQ (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The SCL and SDA tabs carry SCK and MOSI. A3, A6 and A7 provide reset, select and D/C. A0 supplies speaker audio. A1 and A2 reach separate protected JST ports.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 120 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check Q5 IRLML0100 value against IRLML2060 symbol before reuse.
<!-- catalogue-blocks:end -->
