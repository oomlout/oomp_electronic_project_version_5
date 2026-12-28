# PCB/cuff

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i_cufflinks_icufflinks_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i_cufflinks_icufflinks_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

## Component matching

OOMP matched **0 of 3 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 12 footprints. The last render placed 0 component models. Check model coverage for IC1, LED1, R1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | ATTINY10-MAHR | UDFN-8 | No supported OOMP component family could be inferred. |
| LED1 | LEDSMLK34 | SMLK34 | Component family was inferred, but package size was not. |
| R1 | R-US_R0805 | R0805 | The component value could not be normalized into an OOMP ID. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **81 DRC violations** (4 errors and 77 warnings) and **2 unconnected items**. 9 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_iCufflinks)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fafdc) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i_cufflinks_icufflinks_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [wearable](../../navigation/board_pattern/wearable/README.md) / [indicator](../../navigation/board_pattern/wearable/indicator/README.md) / [example_0001](../board_pattern_wearable_indicator/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="iCufflinks modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0410/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0456/README.md) |

**Still to verify** · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. Verify the enclosure outline before using these placements.

[Activity](#circuit-1) | [Microcontroller](#circuit-2) | [Test contacts](#circuit-3)

<a name="circuit-1"></a>
### Activity · LED1 · LEDSMLK34

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fafdc&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0175](../functional_block_indicator_activity/example/example_0175/README.md) | LED1 LEDSMLK34 (unmatched) · R1 R-US_R0805 (unmatched) |

<a name="circuit-2"></a>
### Microcontroller · IC1 · ATTINY10-MAHR

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fafdc&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny10](../../navigation/functional_block/controller/microcontroller/attiny10/README.md) / [example_0001](../functional_block_controller_microcontroller_attiny10/example/example_0001/README.md) | IC1 ATTINY10-MAHR (unmatched) |

<a name="circuit-3"></a>
### Test contacts · 6 × TPTP10R

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Test contacts · GND0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fafdc&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0242](../functional_block_test_contact/example/example_0242/README.md) | GND0 TPTP10R (unmatched) |
| [B4 · Test contacts · PB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fafdc&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0243](../functional_block_test_contact/example/example_0243/README.md) | PB2 TPTP10R (unmatched) |
| [B5 · Test contacts · RST0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fafdc&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0244](../functional_block_test_contact/example/example_0244/README.md) | RST0 TPTP10R (unmatched) |
| [B6 · Test contacts · TPICLK0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fafdc&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0245](../functional_block_test_contact/example/example_0245/README.md) | TPICLK0 TPTP10R (unmatched) |
| [B7 · Test contacts · TPIDATA0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fafdc&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0246](../functional_block_test_contact/example/example_0246/README.md) | TPIDATA0 TPTP10R (unmatched) |
| [B8 · Test contacts · VCC0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fafdc&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0247](../functional_block_test_contact/example/example_0247/README.md) | VCC0 TPTP10R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Exported TPIDATA0 shares B0 with the LED branch. TPICLK0 accesses B1. RST0 and both supply contacts are separate. Original binary pin mappings remain unverified. Converted edge is a fragment outside the electrical pads.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 16 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. Verify the enclosure outline before using these placements.
<!-- catalogue-blocks:end -->
