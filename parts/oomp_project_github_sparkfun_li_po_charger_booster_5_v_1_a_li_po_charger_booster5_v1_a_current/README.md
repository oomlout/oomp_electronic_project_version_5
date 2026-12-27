# Hardware/LiPoChargerBooster5V1A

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

OOMP matched **20 of 28 eligible references (71.4%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J3, J5, J7 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP7 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4 | 2 | [`electronic_resistor_0603_750000_ohm`](https://oom.lt/electronic_resistor_0603_750000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RPROG0 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3A/40V/500mV | SMA-DIODE | Component family was inferred, but package size was not. |
| D2 | 3A/40V/500mV | SMA-DIODE | Component family was inferred, but package size was not. |
| J1 | AMP FCI 10103594-0001LF | USB-MICROB-PTH | No supported OOMP component family could be inferred. |
| J4 | JST | JST-2-SMD | Component family was inferred, but package size was not. |
| L1 | 2.2UH3A | INDUCTOR_4X4MM | No supported OOMP component family could be inferred. |
| S2 | SWITCH-DPDT-SMD-AYZ0202 | SWITCH_DPDT_SMD_AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | PAM2401 | MSOP8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LiPo_Charger_Booster_5V_1A)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [battery](../../navigation/board_pattern/battery/README.md) / [charger_boost](../../navigation/board_pattern/battery/charger_boost/README.md) / [sparkfun](../../navigation/board_pattern/battery/charger_boost/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Li Po Charger Booster5 V1 A modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Protection](#protection-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Test](#test-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Battery charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/spar_4dc58d/README.md) | U1 MCP73831 (unmatched) · [C9 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [C10 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B7 · Charge program](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [sparkfun](../../navigation/functional_block/battery/charge_program/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/battery/charge_program/sparkfun/spar_4dc58d/README.md) | [RPROG0 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Boost stage](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [pam2401](../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/sparkfun/spar_4dc58d/README.md) | U2 PAM2401 (unmatched) · L1 2.2UH3A (unmatched) · [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C1 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C2 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B3 · Feedback divider](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [divider](../../navigation/functional_block/power_supply/feedback/divider/README.md) / [sparkfun](../../navigation/functional_block/power_supply/feedback/divider/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/power_supply/feedback/divider/sparkfun/spar_4dc58d/README.md) | [R4 750K](https://oom.lt/electronic_resistor_0603_750000_ohm) · [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B16 · Enable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [sparkfun](../../navigation/functional_block/power_supply/enable/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/power_supply/enable/sparkfun/spar_4dc58d/README.md) | [R2 750K](https://oom.lt/electronic_resistor_0603_750000_ohm) |
| [B17 · Load switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/load_switch/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/power_supply/load_switch/sparkfun/spar_4dc58d/README.md) | S2 SWITCH-DPDT-SMD-AYZ0202 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Charge status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [charge](../../navigation/functional_block/indicator/status/charge/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/charge/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/indicator/status/charge/sparkfun/spar_4dc58d/README.md) | [D4 BLUE](https://oom.lt/electronic_led_0603_blue) · [R9 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/indicator/status/power/sparkfun/spar_4dc58d/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R6 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Output diodes](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [shunt_diode](../../navigation/functional_block/protection/shunt_diode/README.md) / [sparkfun](../../navigation/functional_block/protection/shunt_diode/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/protection/shunt_diode/sparkfun/spar_4dc58d/README.md) | D1 3A/40V/500mV (unmatched) · D2 3A/40V/500mV (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resistor network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [sparkfun](../../navigation/functional_block/configuration/resistor_network/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/configuration/resistor_network/sparkfun/spar_4dc58d/README.md) | R3 DNP (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/connector/battery/sparkfun/spar_4dc58d/README.md) | J4 JST (unmatched) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/connector/header/sparkfun/spar_4dc58d/README.md) | [J6 CONN_01](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4dc58d_b11](../../navigation/functional_block/connector/header/sparkfun/spar_4dc58d_b11/README.md) | [J5 CONN_02](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B12 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4dc58d_b12](../../navigation/functional_block/connector/header/sparkfun/spar_4dc58d_b12/README.md) | [J2 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B13 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4dc58d_b13](../../navigation/functional_block/connector/header/sparkfun/spar_4dc58d_b13/README.md) | [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B14 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4dc58d_b14](../../navigation/functional_block/connector/header/sparkfun/spar_4dc58d_b14/README.md) | [J7 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B15 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/connector/usb/sparkfun/spar_4dc58d/README.md) | J1 AMP FCI 10103594-0001LF (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_4dc58d](../../navigation/functional_block/test/contact/sparkfun/spar_4dc58d/README.md) | TP1 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J4.2 reaches S2 and J4.1 ground. J7 spans the switch. D1 and D2 each have anodes at ground and cathodes at VCC. R3 on RSET is marked DNP. TP1 shares STAT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 82 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `5VIN` | supply | 5 | B1, B15, B12, B4 | 11.38 |
| `EN` | control | 3 | B10, B16, B2 | 16.28 |
| `GND` | return | 19 | B2, B1, B5, B15, B12, B13, B9, B11, B3, B8, B6, B7 | 3.78 |
| `Net-(L1-2)` | switch_node | 2 | B2 | 3.79 |
| `Net-(TP1-1)` | control | 3 | B4, B18, B1 | 13.46 |
| `Net-(U1-PROG)` | control | 2 | B7, B1 | 3.57 |
| `Net-(U2-FB)` | feedback | 3 | B3, B2 | 4.54 |
| `VBATT` | supply | 9 | B2, B1, B14, B16, B17 | 46.73 |
| `VCC` | supply | 8 | B2, B5, B6, B11, B3 | 19.12 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
