# ae-rp2040_to_pico_a

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_kenyahiro_mini48_keyboard_ae_rp2040_to_pico_a_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_kenyahiro_mini48_keyboard_ae_rp2040_to_pico_a_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 10 eligible references (60.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 14 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | CUHS20S30 | Diode_SMD:D_SOD-323_HandSoldering | Component family was inferred, but package size was not. |
| J1 | 5077CR-16SMC2-BK-TR | usb-c:NELTRON_5077CR-16SMC2-BK-TR | Component family was inferred, but package size was not. |
| U1 | ~ | ae-rp2040:AE-RP2040 | No supported OOMP component family could be inferred. |
| U2 | Pico | my_pico:pico_no_dbg_smd_th_p0.85 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/kenyahiro/mini48-keyboard)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d583d4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_kenyahiro_mini48_keyboard_ae_rp2040_to_pico_a_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [carrier](../../navigation/board_pattern/adapter/carrier/README.md) / [example_0020](../board_pattern_adapter_carrier/example/example_0020/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ae-rp2040_to_pico_a modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0372/README.md) |

[AE-RP2040 interface](#circuit-1) | [Pico-compatible pinout](#circuit-2) | [USB-C and test contacts](#circuit-3) | [Supply links](#circuit-4)

<a name="circuit-1"></a>
### AE-RP2040 interface · U1 · AE-RP2040

| Circuit and taxonomy | Components |
|---|---|
| [B1 · AE-RP2040 interface · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d583d4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [board_to_board](../../navigation/functional_block/connector/board_to_board/README.md) / [example_0008](../functional_block_connector_board_to_board/example/example_0008/README.md) | U1 ~ (unmatched) |

<a name="circuit-2"></a>
### Pico-compatible pinout · U2 · Pico

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pico-compatible pinout · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d583d4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [example_0006](../functional_block_connector_gpio_header/example/example_0006/README.md) | U2 Pico (unmatched) |

<a name="circuit-3"></a>
### USB-C and test contacts · J1 · 5077CR-16SMC2-BK-TR

| Circuit and taxonomy | Components |
|---|---|
| [B3 · USB-C and test contacts · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d583d4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [type_c](../../navigation/functional_block/connector/usb/type_c/README.md) / [example_0022](../functional_block_connector_usb_type_c/example/example_0022/README.md) | J1 5077CR-16SMC2-BK-TR (unmatched) · [R1 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) · [R2 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) · TP1 TestPoint (unmatched) · TP2 TestPoint (unmatched) |

<a name="circuit-4"></a>
### Supply links · D1 · CUHS20S30

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Supply links · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d583d4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [selection](../../navigation/functional_block/power_supply/selection/README.md) / [example_0001](../functional_block_power_supply_selection/example/example_0001/README.md) | D1 CUHS20S30 (unmatched) · JP1 SolderJumper_2_Bridged (unmatched) · JP2 SolderJumper_2_Bridged (unmatched) |

### Circuit diagrams

[AE-RP2040 interface](oomp_normalized/presentation/modules/B1.svg) · [Pico-compatible pinout](oomp_normalized/presentation/modules/B2.svg) · [USB-C and test contacts](oomp_normalized/presentation/modules/B3.svg) · [Supply links](oomp_normalized/presentation/modules/B4.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[USB data](oomp_normalized/presentation/classifications/interface_digital_usb.svg)

[Source at ebbe7d2e68](https://github.com/kenyahiro/mini48-keyboard/tree/ebbe7d2e68e2b18c20bec9cfa96b5d8e7a5e675a) · [Source manifest](../../config/part_details/oomp_project_github_kenyahiro_mini48_keyboard_ae_rp2040_to_pico_a_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 2 placements, 0 missing models and 0 placements to review. 4 footprints remain unmatched.

Original design from [kenyahiro/mini48-keyboard](https://github.com/kenyahiro/mini48-keyboard). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_kenyahiro_mini48_keyboard_ae_rp2040_to_pico_a_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_kenyahiro_mini48_keyboard_ae_rp2040_to_pico_a_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The adapter maps AE-RP2040 signals onto a Pico footprint, with separate USB-C input and power links.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 102 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Do not infer USB data continuity to either module. The exported data pair terminates at test contacts. Check jumper defaults before use.
<!-- catalogue-blocks:end -->
