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

OOMP matched **25 of 46 eligible references (54.3%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 59 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C8, C15 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7, C9, C10, C13, C16, C22, C23, C24 | 10 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4, D5 | 3 | [`electronic_diode_schottky_sod_123_onsemi_mbr0530t1g`](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0805_0_47_ohm`](https://oom.lt/electronic_resistor_0805_0_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U5 | 1 | [`electronic_ic_amplifier_class_d_mono_msop_8_diodes_incorporated_pam8302aascr`](https://oom.lt/electronic_ic_amplifier_class_d_mono_msop_8_diodes_incorporated_pam8302aascr) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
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
| U$1 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |
| VR2 | 10K trim | TRIMPOT_BOURNS_3303W | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Circuit-Playground-Tri-Color-E-Ink-Gizmo-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_circuit_playground_tri_color_e_ink_gizmo_pcb_circuit_playground_tri_color_e_ink_gizmo_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [e_paper](../../navigation/board_pattern/display/e_paper/README.md) / [example_0015](../board_pattern_display_e_paper/example/example_0015/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Circuit Playground Tri color E Ink Gizmo modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0891/README.md) · [SPI](../interface_digital_spi/example/example_0389/README.md) |

**Still to verify** · Check Q5 IRLML0100 value against IRLML2060 symbol before reuse.

[Display bias](#circuit-1) | [E paper](#circuit-2) | [Amplifier](#circuit-3) | [Sew tabs](#circuit-4) | [Resistor](#circuit-5) | [Audio](#circuit-6) | [Power and data · JST PH](#circuit-7) | [V+ rail bypass](#circuit-8) | [3.3V rail bypass](#circuit-9) | [Zener](#circuit-10) | [Test contacts](#circuit-11)

<a name="circuit-1"></a>
### Display bias · Q5 · IRLML0100

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Display bias · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [display_bias](../../navigation/functional_block/power_supply/display_bias/README.md) / [example_0012](../functional_block_power_supply_display_bias/example/example_0012/README.md) | Q5 IRLML0100 (unmatched) · L1 10uH (unmatched) · [R6 .47ohm](https://oom.lt/electronic_resistor_0805_0_47_ohm) · [D5 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) · [C6 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C8 10uF/25V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [D3 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) · [D4 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) · [C7 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-2"></a>
### E paper · EINK2 · EINK_24PIN_154IN

| Circuit and taxonomy | Components |
|---|---|
| [B2 · E paper · EINK2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [e_paper](../../navigation/functional_block/display/e_paper/README.md) / [example_0015](../functional_block_display_e_paper/example/example_0015/README.md) | EINK2 EINK_24PIN_154IN (unmatched) · [C5 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C10 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C16 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C22 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C23 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C24 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [R7 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-3"></a>
### Amplifier · U5 · PAM8302AASCR

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Amplifier · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0033](../functional_block_audio_amplifier/example/example_0033/README.md) | [U5 PAM8302AASCR](https://oom.lt/electronic_ic_amplifier_class_d_mono_msop_8_diodes_incorporated_pam8302aascr) · VR2 10K trim (unmatched) · [C13 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C9 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) |

<a name="circuit-4"></a>
### Sew tabs · TP10 · SEWTAP_SMTNUTM3

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Sew tabs · TP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0022](../functional_block_connector_sew_tab/example/example_0022/README.md) | TP10 SEWTAP_SMTNUTM3 (unmatched) · TP11 SEWTAP_SMTNUTM3 (unmatched) · TP12 SEWTAP_SMTNUTM3 (unmatched) · TP13 SEWTAP_SMTNUTM3 (unmatched) · TP2 SEWTAP_SMTNUTM3 (unmatched) · TP3 SEWTAP_SMTNUTM3 (unmatched) · TP4 SEWTAP_SMTNUTM3 (unmatched) · TP5 SEWTAP_SMTNUTM3 (unmatched) · TP6 SEWTAP_SMTNUTM3 (unmatched) · TP7 SEWTAP_SMTNUTM3 (unmatched) · TP8 SEWTAP_SMTNUTM3 (unmatched) · TP9 SEWTAP_SMTNUTM3 (unmatched) |

<a name="circuit-5"></a>
### Resistor · 2 × 1K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0310](../functional_block_analog_resistor/example/example_0310/README.md) | [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0311](../functional_block_analog_resistor/example/example_0311/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Audio · U$1 · CON_MOLEX_2P

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Audio · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0022](../functional_block_connector_audio/example/example_0022/README.md) | U$1 CON_MOLEX_2P (unmatched) |

<a name="circuit-7"></a>
### Power and data · JST PH · 2 × 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power and data · JST PH · LEFT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0071](../functional_block_connector_jst/example/example_0071/README.md)<br>LEFT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | LEFT0 JST PH 3 (unmatched) |
| [B9 · Power and data · JST PH · RIGHT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0072](../functional_block_connector_jst/example/example_0072/README.md)<br>RIGHT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | RIGHT0 JST PH 3 (unmatched) |

<a name="circuit-8"></a>
### V+ rail bypass · 2 × 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · V+ rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0727](../functional_block_power_supply_bypass/example/example_0727/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · V+ rail bypass · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0728](../functional_block_power_supply_bypass/example/example_0728/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-9"></a>
### 3.3V rail bypass · 10uF · 10uF/10V+

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0729](../functional_block_power_supply_bypass/example/example_0729/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0730](../functional_block_power_supply_bypass/example/example_0730/README.md) | [C3 10uF/10V+](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-10"></a>
### Zener · 2 × 3.6V

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Zener · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [zener](../../navigation/functional_block/protection/zener/README.md) / [example_0002](../functional_block_protection_zener/example/example_0002/README.md) | D1 3.6V (unmatched) |
| [B15 · Zener · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [zener](../../navigation/functional_block/protection/zener/README.md) / [example_0003](../functional_block_protection_zener/example/example_0003/README.md) | D2 3.6V (unmatched) |

<a name="circuit-11"></a>
### Test contacts · 6 × TESTPOINTROUND1.5MMNO · TPTP15SQ

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0363](../functional_block_test_contact/example/example_0363/README.md) | TP1 TESTPOINTROUND1.5MMNO (unmatched) |
| [B17 · Test contacts · TP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0364](../functional_block_test_contact/example/example_0364/README.md) | TP14 TESTPOINTROUND1.5MMNO (unmatched) |
| [B18 · Test contacts · TP15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0365](../functional_block_test_contact/example/example_0365/README.md) | TP15 TESTPOINTROUND1.5MMNO (unmatched) |
| [B19 · Test contacts · TP16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0366](../functional_block_test_contact/example/example_0366/README.md) | TP16 TESTPOINTROUND1.5MMNO (unmatched) |
| [B20 · Test contacts · TP17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0367](../functional_block_test_contact/example/example_0367/README.md) | TP17 TESTPOINTROUND1.5MMNO (unmatched) |
| [B21 · Test contacts · TP18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0368](../functional_block_test_contact/example/example_0368/README.md) | TP18 TESTPOINTROUND1.5MMNO (unmatched) |
| [B22 · Test contacts · BUSY0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e11881&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0369](../functional_block_test_contact/example/example_0369/README.md) | BUSY0 TPTP15SQ (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The SCL and SDA tabs carry SCK and MOSI. A3, A6 and A7 provide reset, select and D/C. A0 supplies speaker audio. A1 and A2 reach separate protected JST ports.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 120 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check Q5 IRLML0100 value against IRLML2060 symbol before reuse.
<!-- catalogue-blocks:end -->
