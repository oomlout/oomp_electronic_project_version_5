# Adafruit Floppy FeatherWing

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_floppy_feather_wing_pcb_adafruit_floppy_feather_wing_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_floppy_feather_wing_pcb_adafruit_floppy_feather_wing_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **15 of 17 eligible references (88.2%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 76 other references. The PCB contains 59 footprints. The last render placed 8 component models. Check model coverage for R3, R2, IC1, R4, U2, U1, SW1, X1, MS1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC1 | 1 | [`electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1`](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R4 | 3 | [`electronic_resistor_array_4_x_0603_convex_2200_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_2200_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | unmatched |
| R5 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SW1 | 1 | [`electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101`](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| U1, U2 | 2 | [`electronic_ic_logic_octal_bus_transceiver_tri_state_ssop_20_texas_instruments_sn74ahct245dbr`](https://oom.lt/electronic_ic_logic_octal_bus_transceiver_tri_state_ssop_20_texas_instruments_sn74ahct245dbr) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| X1 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **266 DRC violations** (78 errors and 188 warnings) and **33 unconnected items**. 9 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_Floppy_FeatherWing_PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_floppy_feather_wing_pcb_adafruit_floppy_feather_wing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [storage](../../navigation/board_pattern/storage/README.md) / [floppy](../../navigation/board_pattern/storage/floppy/README.md) / [example_0001](../board_pattern_storage_floppy/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Floppy Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0423/README.md) · [SPI](../interface_digital_spi/example/example_0188/README.md) · [UART](../interface_digital_uart/example/example_0223/README.md) |
| [Form factor](../form_factor/README.md) | [FeatherWing](../form_factor_feather_wing/example/example_0013/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0383/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0328/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Charge pump](#circuit-1) | [Resistor network](#circuit-2) | [Rail bias](#circuit-3) | [I²C header](#circuit-4) | [Floppy](#circuit-5) | [I²C header](#circuit-6) | [Power and data header](#circuit-7) | [Terminal](#circuit-8) | [Switch](#circuit-9) | [Bus transceiver](#circuit-10) | [5.0V rail bypass](#circuit-11) | [3.3V rail bypass](#circuit-12)

<a name="circuit-1"></a>
### Charge pump · IC1 · AP3602

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charge pump · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [example_0007](../functional_block_power_supply_charge_pump/example/example_0007/README.md) | [IC1 AP3602](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Resistor network · 3 × 2.2K pack

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor network · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0114](../functional_block_configuration_resistor_network/example/example_0114/README.md) | [R2 2.2K pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_2200_ohm_8_pin) |
| [B3 · Resistor network · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0115](../functional_block_configuration_resistor_network/example/example_0115/README.md) | [R3 2.2K pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_2200_ohm_8_pin) |
| [B4 · Resistor network · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0116](../functional_block_configuration_resistor_network/example/example_0116/README.md) | [R4 2.2K pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_2200_ohm_8_pin) |

<a name="circuit-3"></a>
### Rail bias · R5 · 2.2K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0290](../functional_block_analog_rail_bias/example/example_0290/README.md) | [R5 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |

<a name="circuit-4"></a>
### I²C header · MS1 · 30 pads

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · I²C header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0007](../functional_block_connector_feather/example/example_0007/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) | MS1 FEATHERWING (unmatched) |

<a name="circuit-5"></a>
### Floppy · FDD1 · FLOPPY_IDC_SMT

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Floppy · FDD1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [floppy](../../navigation/functional_block/connector/floppy/README.md) / [example_0001](../functional_block_connector_floppy/example/example_0001/README.md) | FDD1 FLOPPY_IDC_SMT (unmatched) |

<a name="circuit-6"></a>
### I²C header · JP1 · 12 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0533](../functional_block_connector_header/example/example_0533/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-7"></a>
### Power and data header · JP3 · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0534](../functional_block_connector_header/example/example_0534/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-8"></a>
### Terminal · X1 · 3.5mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Terminal · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0061](../functional_block_connector_terminal/example/example_0061/README.md) | X1 3.5mm (unmatched) |

<a name="circuit-9"></a>
### Switch · SW1 · RA_SLIDE

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0165](../functional_block_input_switch/example/example_0165/README.md) | [SW1 RA_SLIDE](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) |

<a name="circuit-10"></a>
### Bus transceiver · 2 × 74AHCT245

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Bus transceiver · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [example_0001](../functional_block_logic_bus_transceiver/example/example_0001/README.md) | [U1 74AHCT245](https://oom.lt/electronic_ic_logic_octal_bus_transceiver_tri_state_ssop_20_texas_instruments_sn74ahct245dbr) |
| [B13 · Bus transceiver · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [example_0002](../functional_block_logic_bus_transceiver/example/example_0002/README.md)<br>↳ Local bypass · C2 1uF · 3.3V to GND (inferred, 1.55 mm) | [U2 74AHCT245](https://oom.lt/electronic_ic_logic_octal_bus_transceiver_tri_state_ssop_20_texas_instruments_sn74ahct245dbr) |
| [B17 · Local bypass for U2 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0752](../functional_block_power_supply_bypass/example/example_0752/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-11"></a>
### 5.0V rail bypass · 10uF · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · 5.0V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0425](../functional_block_power_supply_bypass/example/example_0425/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B16 · 5.0V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0453](../functional_block_power_supply_bypass/example/example_0453/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-12"></a>
### 3.3V rail bypass · C4 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c5d7&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Check 74AHCT245 vs 74LCX245. IC1 supplies 5.0V. SW1 changes the WRGATE path.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 177 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B6) | Feather floppy drive I/O | Read and write data share the rows with step, direction, gate, select and drive status. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | Floppy data row | Read, write, ready and track signals share the host row with SCL/SDA. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Floppy control row | Motor, density, index and select share the host row with SPI and RX/TX. |
<!-- catalogue-blocks:end -->
