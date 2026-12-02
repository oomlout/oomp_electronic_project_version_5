# Easyduino ESP32

<img src="images/pcb_studio.png" alt="Studio render of Easyduino ESP32 with the placed OOMP models" width="640">

An ESP32-WROOM-32E development board with a USB-C connector, an AMS1117 3.3 V regulator and two rows of header pads.

## Workbook snapshot

**Assembly completeness · 95/100** &nbsp; `█████████▌`

| Milestone | Progress |
| --- | ---: |
| Parts identified in OOMP | 28 / 29 |
| 3D models placed | 27 / 29 |

**Next milestone** · Add an OOMP placement footprint for `J1` (USB_C_Receptacle_USB2.0).

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_hanqaqa_easyduino_esp32_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_hanqaqa_easyduino_esp32_current/data/interactivehtmlbom/ibom.html) · [Upstream design](https://github.com/Hanqaqa/Easyduino/tree/master/ESP32)

## Board details

| Board record | Saved detail |
| --- | --- |
| Placement span | 28.52 × 55.11 mm (placed component extents) |
| Placements by side | 29 front · 0 back |
| Extracted design | 64 schematic symbols · 29 PCB footprints · 64 component records |
| Mounting and locating holes | 2 total · 2 identified in OOMP |
| Upstream revision | `master` · current |

<details>
<summary>Assembly score and outstanding placements</summary>

Each eligible placement earns one point for an accepted OOMP match and one for a placed 3D model. The score scales those points to 100.

| Reference(s) | Component | Open work |
| --- | --- | --- |
| J1 | USB_C_Receptacle_USB2.0 | No OOMP footprint for placement |
| U4 | ESP32-DevKitC | Identify the OOMP part |

[Placement report](data/blender/coverage.json)

</details>

<details>
<summary>Bill of materials · 15 groups</summary>

| References | Qty | Component | Footprint | OOMP identity |
| --- | ---: | --- | --- | --- |
| C1 | 1 | Capacitor 1 uF 0402 (1u) | `Capacitor_SMD:C_0402_1005Metric` | `electronic_capacitor_0402_1_micro_farad` |
| C2, C3, C4, C6, C9, C10 | 6 | Capacitor 100 nF 0402 (100n) | `Capacitor_SMD:C_0402_1005Metric` | `electronic_capacitor_0402_100_nano_farad` |
| C5, C7, C8 | 3 | Capacitor 22 uF 10 V Tantalum 3216 AVX A (22u) | `Capacitor_Tantalum_SMD:CP_EIA-3216-10_Kemet-I` | `electronic_capacitor_3216_avx_a_tantalum_22_micro_farad_10_volt` |
| D1 | 1 | Diode SP0503BAHTG SOT-143 (SP0503BAHT) | `Package_TO_SOT_SMD:SOT-143` | `electronic_diode_tvs_array_sot_143_littelfuse_sp0503bahtg` |
| D2 | 1 | LED SZYY0402B 0402 (LED) | `LED_SMD:LED_0402_1005Metric` | `electronic_led_0402_blue` |
| J1 | 1 | Connector USB-C TYPE-C 16PIN 2MD(073) (USB_C_Receptacle_USB2.0) | `Connector_USB:USB_C_Receptacle_G-Switch_GT-USB-7010ASV` | `electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073` |
| Q1, Q2 | 2 | Transistor SS8050 SOT 23 (SS8050) | `Package_TO_SOT_SMD:SOT-23W` | `electronic_transistor_sot_23_bipolar_npn_25_volt_1_5_amp_jsmsemi_ss8050` |
| R1, R4, R5, R7 | 4 | Resistor 10000 Ohm 0402 (10k) | `Resistor_SMD:R_0402_1005Metric` | `electronic_resistor_0402_10000_ohm` |
| R2, R3, R8 | 3 | Resistor 5100 Ohm 0402 (5.1k) | `Resistor_SMD:R_0402_1005Metric` | `electronic_resistor_0402_5100_ohm` |
| R6 | 1 | Resistor 2000 Ohm 0402 (2k) | `Resistor_SMD:R_0402_1005Metric` | `electronic_resistor_0402_2000_ohm` |
| SW1, SW2 | 2 | Switch TS-1088-AR02016 TACTILE (SW_Push) | `Button_Switch_SMD:SW_Push_SPST_NO_Alps_SKRK` | `electronic_switch_tactile_surface_mount_xunpu_ts_1088_ar02016` |
| U1 | 1 | USB-Serial CP2102N-A01-GQFN28R (CP2102N-Axx-xQFN28) | `Package_DFN_QFN:QFN-28-1EP_5x5mm_P0.5mm_EP3.35x3.35mm` | `electronic_ic_converter_usb_to_serial_converter_qfn_28_5_mm_x_5_mm_silicon_labs_cp2102n_a01_gqfn28r` |
| U2 | 1 | IC ESP32-WROOM-32E-N8 ESP32 WROOM 32E (ESP32-WROOM-E) | `Espressif:ESP32-WROOM-32E` | `electronic_ic_microcontroller_wifi_bluetooth_8_mb_flash_esp32_wroom_32e_espressif_esp32_wroom_32e_n8` |
| U3 | 1 | Regulator AMS1117-3.3 3.3V SOT-223 (AMS1117-3.3) | `Package_TO_SOT_SMD:SOT-223-3_TabPin2` | `electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3` |
| U4 | 1 | ESP32-DevKitC | `Espressif:ESP32-DevKitC` | Unmatched |

</details>

<details>
<summary>Mechanical details · 2 holes</summary>

Hole centres are in millimetres from the board drawing’s upper-left origin. X increases to the right and Y increases downward.

| Hole | Reference | Drill | Role | Board X, Y | KiCad X, Y | OOMP match |
| --- | --- | --- | --- | --- | --- | --- |
| MH1 | J1 | diameter 0.65 mm · unplated | locating | 11.426, 48.300 | 142.970, 111.500 | matched |
| MH2 | J1 | diameter 0.65 mm · unplated | locating | 17.206, 48.300 | 148.750, 111.500 | matched |

[Mechanical drawing](data/generated_data/src/board_mechanical.svg)

</details>

<details>
<summary>Main nets and design review</summary>

| Net | Pads | Connected references |
| --- | ---: | --- |
| `GND` | 43 | C1, C2, C3, C4, C5, C6, C7, C8, C9, C10, D1, D2, J1, R2, R3, R7, SW1, SW2, U1, U2, U3, U4 |
| `VBUS` | 14 | C1, C2, C7, D1, J1, R6, R8, U1, U3, U4 |
| `+3.3V` | 8 | C5, C6, C8, R1, U2, U3, U4 |
| `/EN` | 7 | C4, C9, Q1, R1, SW1, U2, U4 |
| `/GPIO0` | 5 | C10, Q2, SW2, U2, U4 |
| `/USB_D+` | 4 | D1, J1, U1 |
| `/USB_D-` | 4 | D1, J1, U1 |
| `/GPIO1` | 3 | U1, U2, U4 |
| `/GPIO3` | 3 | U1, U2, U4 |
| `/~{DTR}` | 3 | Q2, R4, U1 |
| `/~{RTS}` | 3 | Q1, R5, U1 |
| `/CC1` | 2 | J1, R2 |
| `/CC2` | 2 | J1, R3 |
| `/GPIO12` | 2 | U2, U4 |
| `/GPIO13` | 2 | U2, U4 |
| `/GPIO14` | 2 | U2, U4 |
| `/GPIO15` | 2 | U2, U4 |
| `/GPIO16` | 2 | U2, U4 |
| `/GPIO17` | 2 | U2, U4 |
| `/GPIO18` | 2 | U2, U4 |

- 1 physical component records are not yet matched to an OOMP part.
- The extractor reports 2 named-net comparisons that differ between schematic and PCB data.

</details>
