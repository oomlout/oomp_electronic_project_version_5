# Hardware/SparkFun_Artemis

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_spark_fun_artemis_spark_fun_artemis_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **18 of 25 eligible references (72.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 84 other references. The PCB contains 87 footprints. The last render placed 14 component models. Check model coverage for L1, L2, L3, C11, C1, U1, A1, L4, Y1, J22, J38.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_470_nano_farad`](https://oom.lt/electronic_capacitor_0402_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| C2 | 1 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5, C8, C16 | 4 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C12, C13, C14, C15 | 5 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7 | 2 | [`electronic_capacitor_0402_6_pico_farad`](https://oom.lt/electronic_capacitor_0402_6_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C11 | 1 | [`electronic_capacitor_0402_47_nano_farad`](https://oom.lt/electronic_capacitor_0402_47_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| C18 | 1 | [`electronic_capacitor_0402_0_5_pico_farad`](https://oom.lt/electronic_capacitor_0402_0_5_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L1 | 1 | [`electronic_inductor_0805_2_2_micro_henry`](https://oom.lt/electronic_inductor_0805_2_2_micro_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| L2 | 1 | [`electronic_inductor_0805_1_micro_henry`](https://oom.lt/electronic_inductor_0805_1_micro_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R2 | 1 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | 2.4GHZ-3.2X1.6MM | ANT-2.4GHZ-8.0X1.0MM | No supported OOMP component family could be inferred. |
| J22 | PAD.35X.35 | MODULE_MINI_PAD | No supported OOMP component family could be inferred. |
| J38 | PAD.35X.35 | MODULE_MINI_PAD | No supported OOMP component family could be inferred. |
| L3 | 2.7nH/?%/900mA/70mOhm | 0402-TIGHT | No supported OOMP component family could be inferred. |
| L4 | 2nH/?%/200mA/300mOhm | 0402-TIGHT | No supported OOMP component family could be inferred. |
| U1 | AMBIQ-APOLLO3KBR | BGA-81-5X5MM | No supported OOMP component family could be inferred. |
| Y1 | 32MHz | CRYSTAL-SMD-2.0X1.6MM | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Artemis)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_artemis_spark_fun_artemis_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [apollo3](../../navigation/board_pattern/mcu/apollo3/README.md) / [example_0001](../board_pattern_mcu_apollo3/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Artemis modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SWD](../interface_programming_swd/example/example_0057/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0375/README.md) |

**Still to verify** · A1 value says 3.2 by 1.6 mm while the source footprint is 8 by 1 mm. Confirm antenna fit.

[Crystal](#circuit-1) | [Antenna](#circuit-2) | [Microcontroller](#circuit-3) | [Reference filter](#circuit-4) | [Resistor](#circuit-5) | [Contact](#circuit-6) | [Inductor](#circuit-7)

<a name="circuit-1"></a>
### Crystal · Y1 · 32MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0121](../functional_block_clock_crystal/example/example_0121/README.md) | Y1 32MHz (unmatched) · [C6 6pF](https://oom.lt/electronic_capacitor_0402_6_pico_farad) · [C7 6pF](https://oom.lt/electronic_capacitor_0402_6_pico_farad) |

<a name="circuit-2"></a>
### Antenna · A1 · 2.4GHZ-3.2X1.6MM

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Antenna · A1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [radio](../../navigation/functional_block/radio/README.md) / [antenna](../../navigation/functional_block/radio/antenna/README.md) / [example_0001](../functional_block_radio_antenna/example/example_0001/README.md) | A1 2.4GHZ-3.2X1.6MM (unmatched) · L4 2nH/?%/200mA/300mOhm (unmatched) · L3 2.7nH/?%/900mA/70mOhm (unmatched) · C17 DNP (unmatched) · [C18 0.5pF](https://oom.lt/electronic_capacitor_0402_0_5_pico_farad) |

<a name="circuit-3"></a>
### Microcontroller · U1 · AMBIQ-APOLLO3KBR

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [apollo3](../../navigation/functional_block/controller/microcontroller/apollo3/README.md) / [example_0001](../functional_block_controller_microcontroller_apollo3/example/example_0001/README.md)<br>↳ Local bypass · C11 47nF · DVDD to GND<br>↳ Local bypass · C12 1.0uF · VDD to GND<br>↳ Local bypass · C13 1.0uF · VDD to GND<br>↳ Local bypass · C14 1.0uF · VDD to GND<br>↳ Local bypass · C15 1.0uF · VDD to GND<br>↳ Local bypass · C16 2.2uF · VDD to GND | U1 AMBIQ-APOLLO3KBR (unmatched) · [C12 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C13 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C14 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C15 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C16 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) · [C3 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) · [C5 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) · [C8 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) · [C2 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) · [C11 47nF](https://oom.lt/electronic_capacitor_0402_47_nano_farad) |

<a name="circuit-4"></a>
### Reference filter · C1 · 0.47uF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Reference filter · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0013](../functional_block_analog_reference_filter/example/example_0013/README.md) | [C1 0.47uF](https://oom.lt/electronic_capacitor_0402_470_nano_farad) |

<a name="circuit-5"></a>
### Resistor · R2 · 0

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0801](../functional_block_analog_resistor/example/example_0801/README.md) | [R2 0](https://oom.lt/electronic_resistor_0402_0_ohm) |

<a name="circuit-6"></a>
### Contact · 57 × PAD.4X.6 · 2 × PAD.35X.35

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Contact · J22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0189](../functional_block_connector_contact/example/example_0189/README.md) | J22 PAD.35X.35 (unmatched) |
| [B7 · Contact · J38](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0245](../functional_block_connector_contact/example/example_0245/README.md) | J38 PAD.35X.35 (unmatched) |
| [B8 · Contact · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0246](../functional_block_connector_contact/example/example_0246/README.md) | J1 PAD.4X.6 (unmatched) |
| [B9 · Contact · J10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0247](../functional_block_connector_contact/example/example_0247/README.md) | J10 PAD.4X.6 (unmatched) |
| [B10 · Contact · J11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0190](../functional_block_connector_contact/example/example_0190/README.md) | J11 PAD.4X.6 (unmatched) |
| [B11 · Contact · J12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0191](../functional_block_connector_contact/example/example_0191/README.md) | J12 PAD.4X.6 (unmatched) |
| [B12 · Contact · J13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0192](../functional_block_connector_contact/example/example_0192/README.md) | J13 PAD.4X.6 (unmatched) |
| [B13 · Contact · J14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0193](../functional_block_connector_contact/example/example_0193/README.md) | J14 PAD.4X.6 (unmatched) |
| [B14 · Contact · J15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0194](../functional_block_connector_contact/example/example_0194/README.md) | J15 PAD.4X.6 (unmatched) |
| [B15 · Contact · J16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0195](../functional_block_connector_contact/example/example_0195/README.md) | J16 PAD.4X.6 (unmatched) |
| [B16 · Contact · J17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0196](../functional_block_connector_contact/example/example_0196/README.md) | J17 PAD.4X.6 (unmatched) |
| [B17 · Contact · J18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0197](../functional_block_connector_contact/example/example_0197/README.md) | J18 PAD.4X.6 (unmatched) |
| [B18 · Contact · J19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0198](../functional_block_connector_contact/example/example_0198/README.md) | J19 PAD.4X.6 (unmatched) |
| [B19 · Contact · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0199](../functional_block_connector_contact/example/example_0199/README.md) | J2 PAD.4X.6 (unmatched) |
| [B20 · Contact · J20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0200](../functional_block_connector_contact/example/example_0200/README.md) | J20 PAD.4X.6 (unmatched) |
| [B21 · Contact · J21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0201](../functional_block_connector_contact/example/example_0201/README.md) | J21 PAD.4X.6 (unmatched) |
| [B22 · Contact · J23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0202](../functional_block_connector_contact/example/example_0202/README.md) | J23 PAD.4X.6 (unmatched) |
| [B23 · Contact · J24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0203](../functional_block_connector_contact/example/example_0203/README.md) | J24 PAD.4X.6 (unmatched) |
| [B24 · Contact · J25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0204](../functional_block_connector_contact/example/example_0204/README.md) | J25 PAD.4X.6 (unmatched) |
| [B25 · Contact · J26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0205](../functional_block_connector_contact/example/example_0205/README.md) | J26 PAD.4X.6 (unmatched) |
| [B26 · Contact · J27](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0206](../functional_block_connector_contact/example/example_0206/README.md) | J27 PAD.4X.6 (unmatched) |
| [B27 · Contact · J28](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0207](../functional_block_connector_contact/example/example_0207/README.md) | J28 PAD.4X.6 (unmatched) |
| [B28 · Contact · J29](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0208](../functional_block_connector_contact/example/example_0208/README.md) | J29 PAD.4X.6 (unmatched) |
| [B29 · Contact · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0209](../functional_block_connector_contact/example/example_0209/README.md) | J3 PAD.4X.6 (unmatched) |
| [B30 · Contact · J30](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0210](../functional_block_connector_contact/example/example_0210/README.md) | J30 PAD.4X.6 (unmatched) |
| [B31 · Contact · J31](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0211](../functional_block_connector_contact/example/example_0211/README.md) | J31 PAD.4X.6 (unmatched) |
| [B32 · Contact · J32](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0212](../functional_block_connector_contact/example/example_0212/README.md) | J32 PAD.4X.6 (unmatched) |
| [B33 · Contact · J33](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0213](../functional_block_connector_contact/example/example_0213/README.md) | J33 PAD.4X.6 (unmatched) |
| [B34 · Contact · J34](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0214](../functional_block_connector_contact/example/example_0214/README.md) | J34 PAD.4X.6 (unmatched) |
| [B35 · Contact · J35](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0215](../functional_block_connector_contact/example/example_0215/README.md) | J35 PAD.4X.6 (unmatched) |
| [B36 · Contact · J36](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0216](../functional_block_connector_contact/example/example_0216/README.md) | J36 PAD.4X.6 (unmatched) |
| [B37 · Contact · J37](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0217](../functional_block_connector_contact/example/example_0217/README.md) | J37 PAD.4X.6 (unmatched) |
| [B38 · Contact · J39](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0218](../functional_block_connector_contact/example/example_0218/README.md) | J39 PAD.4X.6 (unmatched) |
| [B39 · Contact · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0219](../functional_block_connector_contact/example/example_0219/README.md) | J4 PAD.4X.6 (unmatched) |
| [B40 · Contact · J40](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0220](../functional_block_connector_contact/example/example_0220/README.md) | J40 PAD.4X.6 (unmatched) |
| [B41 · Contact · J41](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0221](../functional_block_connector_contact/example/example_0221/README.md) | J41 PAD.4X.6 (unmatched) |
| [B42 · Contact · J42](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0222](../functional_block_connector_contact/example/example_0222/README.md) | J42 PAD.4X.6 (unmatched) |
| [B43 · Contact · J43](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0223](../functional_block_connector_contact/example/example_0223/README.md) | J43 PAD.4X.6 (unmatched) |
| [B44 · Contact · J44](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0224](../functional_block_connector_contact/example/example_0224/README.md) | J44 PAD.4X.6 (unmatched) |
| [B45 · Contact · J45](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0225](../functional_block_connector_contact/example/example_0225/README.md) | J45 PAD.4X.6 (unmatched) |
| [B46 · Contact · J46](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0226](../functional_block_connector_contact/example/example_0226/README.md) | J46 PAD.4X.6 (unmatched) |
| [B47 · Contact · J47](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0227](../functional_block_connector_contact/example/example_0227/README.md) | J47 PAD.4X.6 (unmatched) |
| [B48 · Contact · J48](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0228](../functional_block_connector_contact/example/example_0228/README.md) | J48 PAD.4X.6 (unmatched) |
| [B49 · Contact · J49](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0229](../functional_block_connector_contact/example/example_0229/README.md) | J49 PAD.4X.6 (unmatched) |
| [B50 · Contact · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0230](../functional_block_connector_contact/example/example_0230/README.md) | J5 PAD.4X.6 (unmatched) |
| [B51 · Contact · J50](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0231](../functional_block_connector_contact/example/example_0231/README.md) | J50 PAD.4X.6 (unmatched) |
| [B52 · Contact · J51](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0232](../functional_block_connector_contact/example/example_0232/README.md) | J51 PAD.4X.6 (unmatched) |
| [B53 · Contact · J52](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0233](../functional_block_connector_contact/example/example_0233/README.md) | J52 PAD.4X.6 (unmatched) |
| [B54 · Contact · J53](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0234](../functional_block_connector_contact/example/example_0234/README.md) | J53 PAD.4X.6 (unmatched) |
| [B55 · Contact · J54](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0235](../functional_block_connector_contact/example/example_0235/README.md) | J54 PAD.4X.6 (unmatched) |
| [B56 · Contact · J55](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0236](../functional_block_connector_contact/example/example_0236/README.md) | J55 PAD.4X.6 (unmatched) |
| [B57 · Contact · J56](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0237](../functional_block_connector_contact/example/example_0237/README.md) | J56 PAD.4X.6 (unmatched) |
| [B58 · Contact · J57](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0238](../functional_block_connector_contact/example/example_0238/README.md) | J57 PAD.4X.6 (unmatched) |
| [B59 · Contact · J58](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0239](../functional_block_connector_contact/example/example_0239/README.md) | J58 PAD.4X.6 (unmatched) |
| [B60 · Contact · J59](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0240](../functional_block_connector_contact/example/example_0240/README.md) | J59 PAD.4X.6 (unmatched) |
| [B61 · Contact · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B61)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0241](../functional_block_connector_contact/example/example_0241/README.md) | J6 PAD.4X.6 (unmatched) |
| [B62 · Contact · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B62)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0242](../functional_block_connector_contact/example/example_0242/README.md) | J7 PAD.4X.6 (unmatched) |
| [B63 · Contact · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B63)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0243](../functional_block_connector_contact/example/example_0243/README.md) | J8 PAD.4X.6 (unmatched) |
| [B64 · Contact · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B64)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0244](../functional_block_connector_contact/example/example_0244/README.md) | J9 PAD.4X.6 (unmatched) |

<a name="circuit-7"></a>
### Inductor · 1.0μH · 2.2μH

| Circuit and taxonomy | Components |
|---|---|
| [B65 · Inductor · L2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B65)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0057](../functional_block_power_supply_inductor/example/example_0057/README.md) | [L2 1.0μH](https://oom.lt/electronic_inductor_0805_1_micro_henry) |
| [B66 · Inductor · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=67fd51&block=B66)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0058](../functional_block_power_supply_inductor/example/example_0058/README.md) | [L1 2.2μH](https://oom.lt/electronic_inductor_0805_2_2_micro_henry) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J2 and J10 take SWD, J7 boot, J50 reset and J3/J9 UART. J34/J35 break out XI/XO separately from the loaded 32 MHz crystal. RFIOP feeds A1 through L3 and L4.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

66 blocks · 185 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

A1 value says 3.2 by 1.6 mm while the source footprint is 8 by 1 mm. Confirm antenna fit.
<!-- catalogue-blocks:end -->
