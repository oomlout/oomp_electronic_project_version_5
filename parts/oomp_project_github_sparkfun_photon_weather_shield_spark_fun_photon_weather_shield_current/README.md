# Hardware/SparkFun_Photon_Weather_Shield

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

OOMP matched **20 of 36 eligible references (55.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C8 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C6, C7 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R17 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R12, R13, R14, R15, R16 | 6 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C13 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C14 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D5 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D6 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D7 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D8 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D9 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D10 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| JP5-DNP0 | 5.5x2.1mm Barrel | POWER_JACK_SMD | No supported OOMP component family could be inferred. |
| JP6-DNP0 | M023.5MM | SCREWTERMINAL-3.5MM-2 | No supported OOMP component family could be inferred. |
| JP7 | RJ11 | RJ11-6 | No supported OOMP component family could be inferred. |
| JP8 | RJ11 | RJ11-6 | No supported OOMP component family could be inferred. |
| JP9 | PHOTON_TEMPLATE_WIDE_LOCKING | SPARK_PHOTON_TEMPLATE_WIDE_LOCKING | No supported OOMP component family could be inferred. |
| U1 | 3.3V MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | HTU21D | HTU21D | No supported OOMP component family could be inferred. |
| U3 | MPL3115A2LGA8 | LGA8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Photon_Weather_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_shield](../../navigation/board_pattern/sensor_shield/README.md) / [i2c](../../navigation/board_pattern/sensor_shield/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_shield/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Photon Weather Shield modules">](oomp_normalized/presentation/module_square.svg)

[Protection](#protection-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Weather input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [sparkfun](../../navigation/functional_block/protection/transient_suppression/sparkfun/README.md) / [spar_6d244f](../../navigation/functional_block/protection/transient_suppression/sparkfun/spar_6d244f/README.md) | [D5 250mA/100V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [D6 250mA/100V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B2 · Weather input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [sparkfun](../../navigation/functional_block/protection/transient_suppression/sparkfun/README.md) / [spar_6d244f_b2](../../navigation/functional_block/protection/transient_suppression/sparkfun/spar_6d244f_b2/README.md) | [D7 250mA/100V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [D8 250mA/100V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [R13 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Weather input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [sparkfun](../../navigation/functional_block/protection/transient_suppression/sparkfun/README.md) / [spar_6d244f_b3](../../navigation/functional_block/protection/transient_suppression/sparkfun/spar_6d244f_b3/README.md) | [D9 250mA/100V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [D10 250mA/100V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [R14 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_6d244f](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_6d244f/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ1 JUMPER-PAD-3-NC_BY_TRACE (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · 3.3V MIC5205](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/README.md) / [spar_6d244f](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/spar_6d244f/README.md) | U1 3.3V MIC5205 (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C14 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7342c3](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7342c3/README.md) | [C8 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · HTU21D](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [htu21d](../../navigation/functional_block/sensor/environmental/htu21d/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/htu21d/sparkfun/README.md) / [spar_6d244f](../../navigation/functional_block/sensor/environmental/htu21d/sparkfun/spar_6d244f/README.md) | U2 HTU21D (unmatched) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B7 · MPL3115A2LGA8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [mpl3115a2](../../navigation/functional_block/sensor/environmental/mpl3115a2/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/mpl3115a2/sparkfun/README.md) / [spar_6d244f](../../navigation/functional_block/sensor/environmental/mpl3115a2/sparkfun/spar_6d244f/README.md) | U3 MPL3115A2LGA8 (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_6d244f](../../navigation/functional_block/analog/capacitor/sparkfun/spar_6d244f/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_6d244f_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_6d244f_b9/README.md) | [C13 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6d244f](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6d244f/README.md) | [R12 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6d244f_b11](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6d244f_b11/README.md) | [R15 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6d244f_b12](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6d244f_b12/README.md) | [R16 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6d244f_b13](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6d244f_b13/README.md) | [R1 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6d244f_b14](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6d244f_b14/README.md) | [R17 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_6d244f](../../navigation/functional_block/configuration/strap/sparkfun/spar_6d244f/README.md) | SJ3 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |
| [B16 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_6d244f_b16](../../navigation/functional_block/configuration/strap/sparkfun/spar_6d244f_b16/README.md) | SJ2 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_6d244f](../../navigation/functional_block/connector/contact/sparkfun/spar_6d244f/README.md) | JP5-DNP0 5.5x2.1mm Barrel (unmatched) |
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_6d244f_b18](../../navigation/functional_block/connector/contact/sparkfun/spar_6d244f_b18/README.md) | JP6-DNP0 M023.5MM (unmatched) |
| [B19 · I²C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_6d244f](../../navigation/functional_block/connector/header/sparkfun/spar_6d244f/README.md) | [JP1 I2C Port](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B20 · Serial access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_6d244f_b20](../../navigation/functional_block/connector/header/sparkfun/spar_6d244f_b20/README.md) | [JP4 Serial1 Port](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B21 · Moisture input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_6d244f_b21](../../navigation/functional_block/connector/header/sparkfun/spar_6d244f_b21/README.md) | [JP3 Soil Moisture](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B22 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_6d244f_b22](../../navigation/functional_block/connector/header/sparkfun/spar_6d244f_b22/README.md) | [JP2 Soil/Water Temp](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B23 · Photon](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [photon](../../navigation/functional_block/connector/host/photon/README.md) / [sparkfun](../../navigation/functional_block/connector/host/photon/sparkfun/README.md) / [spar_6d244f](../../navigation/functional_block/connector/host/photon/sparkfun/spar_6d244f/README.md) | JP9 PHOTON_TEMPLATE_WIDE_LOCKING (unmatched) |
| [B24 · Modular](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [sparkfun](../../navigation/functional_block/connector/modular/sparkfun/README.md) / [spar_6d244f](../../navigation/functional_block/connector/modular/sparkfun/spar_6d244f/README.md) | JP7 RJ11 (unmatched) |
| [B25 · Modular](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [sparkfun](../../navigation/functional_block/connector/modular/sparkfun/README.md) / [spar_6d244f_b25](../../navigation/functional_block/connector/modular/sparkfun/spar_6d244f_b25/README.md) | JP8 RJ11 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP5-DNP0 and JP6-DNP0 are optional supplies. SJ2 selects input. RAIN, WDIR and WSPEED each have paired clamps. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 153 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B19) | I²C access | SCL/SDA share both sensors. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B20) | Serial access | RXI and TXO reach the Photon. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B21) | Moisture input | SOIL_MOIST and SOIL_MOIST_POWER share a ground contact. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B22) | Control contacts | SOIL_TEMP has a 3.3V pull-up via R1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B23) | Photon weather sensors | SCL, SDA, RXI and TXO accompany rain, wind and soil sensor signals. |
<!-- catalogue-blocks:end -->
