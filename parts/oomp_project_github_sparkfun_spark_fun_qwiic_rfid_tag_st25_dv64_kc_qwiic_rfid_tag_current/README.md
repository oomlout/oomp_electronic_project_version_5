# Hardware/Qwiic_RFID_Tag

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

OOMP matched **10 of 14 eligible references (71.4%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_4_7_pico_farad`](https://oom.lt/electronic_capacitor_0603_4_7_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H3, H4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Qwiic | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J2 | Qwiic | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| L1 | PCB_4UH_INDUCTOR-1X0.5 | PCB_4UH_INDUCTOR_1X0.5 | No supported OOMP component family could be inferred. |
| U1 | ST25DV64KC | SO08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_RFID_Tag_ST25DV64KC)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292f56) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_rfid_tag_st25_dv64_kc_qwiic_rfid_tag_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [nfc](../../navigation/board_pattern/radio/nfc/README.md) / [i2c](../../navigation/board_pattern/radio/nfc/i2c/README.md) / [example_0002](../board_pattern_radio_nfc_i2c/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic RFID Tag modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0177/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0045/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0073/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0131/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0153/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0153/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Radio](#circuit-1) | [Output pullup](#circuit-2) | [I²C · JST](#circuit-3) | [Pullups · I²C](#circuit-4) | [Indicator](#circuit-5) | [Radio](#circuit-6)

<a name="circuit-1"></a>
### Radio · L1 · PCB_4UH_INDUCTOR-1X0.5

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Radio · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292f56&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [antenna](../../navigation/functional_block/communication/radio/antenna/README.md) / [example_0005](../functional_block_communication_radio_antenna/example/example_0005/README.md) | L1 PCB_4UH_INDUCTOR-1X0.5 (unmatched) · [C2 4.7pF](https://oom.lt/electronic_capacitor_0603_4_7_pico_farad) |

<a name="circuit-2"></a>
### Output pullup · R4 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Output pullup · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292f56&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [example_0008](../functional_block_configuration_output_pullup/example/example_0008/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · JP2 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-3"></a>
### I²C · JST · J1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292f56&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0042](../functional_block_connector_i2c_qwiic/example/example_0042/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J1 Qwiic (unmatched) · J2 Qwiic (unmatched) · [J3 CONN_06NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-4"></a>
### Pullups · I²C · R1 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292f56&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0264](../functional_block_communication_i2c_pullups/example/example_0264/README.md) | [R1 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · JP1 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-5"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292f56&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0355](../functional_block_indicator_status_power/example/example_0355/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP3 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-6"></a>
### Radio · U1 · ST25DV64KC

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292f56&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [nfc](../../navigation/functional_block/communication/radio/nfc/README.md) / [st25dv](../../navigation/functional_block/communication/radio/nfc/st25dv/README.md) / [example_0002](../functional_block_communication_radio_nfc_st25dv/example/example_0002/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND (inferred, 2.34 mm) | U1 ST25DV64KC (unmatched) |
| [B7 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292f56&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 connects AC0 and AC1 across the PCB coil and C2. J3 exposes VEH and GPO. JP2 links the GPO pull-up.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 45 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
