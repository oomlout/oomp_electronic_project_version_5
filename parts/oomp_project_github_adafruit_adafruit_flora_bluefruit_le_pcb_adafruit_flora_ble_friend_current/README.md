# Adafruit Flora BLE Friend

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

OOMP matched **9 of 12 eligible references (75.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| DFU0 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, nominal geometry. Representative family only. | awaiting render |
| R1, R2, R4 | 3 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| SW1 | EG1319 | EG1390 | No supported OOMP component family could be inferred. |
| U1 | MBT40 | BLE_MODULE_RAYTAC_MDBT40 | No supported OOMP component family could be inferred. |
| Y1 | 32.768kHz (535-9166-2-ND) | CRYSTAL_CYL_2X6MM_SMT | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Flora-Bluefruit-LE-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_flora_bluefruit_le_pcb_adafruit_flora_ble_friend_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [bluetooth](../../navigation/board_pattern/radio/bluetooth/README.md) / [example_0002](../board_pattern_radio_bluetooth/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Flora BLE Friend modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0441/README.md) · [SWD](../interface_programming_swd/example/example_0130/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0694/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0772/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0765/README.md) |

**Still to verify** · Verify SW1 value EG1319 against the EG1390 footprint and U1 MBT40 against the MDBT40 package.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Mode](#circuit-1) | [Boot](#circuit-2) | [Sew tabs](#circuit-3) | [Activity](#circuit-4) | [Crystal](#circuit-5) | [Radio](#circuit-6) | [Test contacts](#circuit-7)

<a name="circuit-1"></a>
### Mode · SW1 · EG1319

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Mode · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0034](../functional_block_configuration_mode/example/example_0034/README.md) | SW1 EG1319 (unmatched) · [R4 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |

<a name="circuit-2"></a>
### Boot · DFU0 · KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Boot · DFU0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0017](../functional_block_programming_boot/example/example_0017/README.md) | [DFU0 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) · [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-3"></a>
### Sew tabs · GND0 · SEWTAP-2.0IN

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Sew tabs · GND0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0020](../functional_block_connector_sew_tab/example/example_0020/README.md) | GND0 SEWTAP-2.0IN (unmatched) · RX0 SEWTAP-2.0IN (unmatched) · TP1 SEWTAP-2.0IN (unmatched) · TX0 SEWTAP-2.0IN (unmatched) · UNK3V3IN0 SEWTAP-2.0IN (unmatched) |

<a name="circuit-4"></a>
### Activity · BLUE · RED

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0294](../functional_block_indicator_activity/example/example_0294/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0805_blue) · [R2 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |
| [B5 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0295](../functional_block_indicator_activity/example/example_0295/README.md) | [D1 RED](https://oom.lt/electronic_led_0805_red) · [R1 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |

<a name="circuit-5"></a>
### Crystal · Y1 · 32.768kHz (535-9166-2-ND)

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0057](../functional_block_clock_crystal/example/example_0057/README.md) | Y1 32.768kHz (535-9166-2-ND) (unmatched) |

<a name="circuit-6"></a>
### Radio · U1 · MBT40

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [bluetooth](../../navigation/functional_block/communication/radio/bluetooth/README.md) / [example_0004](../functional_block_communication_radio_bluetooth/example/example_0004/README.md)<br>↳ Local bypass · C1 1uF · 3.3V to GND (inferred, 2.30 mm)<br>↳ Local bypass · C2 1uF · 3.3V to GND (inferred, 2.62 mm) | U1 MBT40 (unmatched) |
| [B8 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0713](../functional_block_power_supply_bypass/example/example_0713/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B9 · Local bypass for U1 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0714](../functional_block_power_supply_bypass/example/example_0714/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-7"></a>
### Test contacts · FCTRST · SWCLK + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0341](../functional_block_test_contact/example/example_0341/README.md) | TP5 FCTRST (unmatched) |
| [B11 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0342](../functional_block_test_contact/example/example_0342/README.md) | TP2 SWCLK (unmatched) |
| [B12 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4e9a3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0343](../functional_block_test_contact/example/example_0343/README.md) | TP3 SWDIO (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

RXI and TXO reach U1 P0.11 and P0.09. Y1 spans XL1 and XL2. Implicit power pins DCC and DEC2 are singletons on pads 15 and 41.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 78 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify SW1 value EG1319 against the EG1390 footprint and U1 MBT40 against the MDBT40 package.
<!-- catalogue-blocks:end -->
