# Component variant review

Checked 514 placements across 310 boards. 380 qualify for family matching, including 265 with probable geometry. 126 need more evidence and 8 have net disagreements.

Probable geometry allows up to 0.30 mm per pad centre on each local axis and 40% per pad dimension. The CSVs show the largest absolute differences across all signal pads. Wiring, pin order, front-side placement and catalogue evidence must also pass.

These matches identify a representative family. Check the order code and mechanical fit before selecting a part.

## Connectors, diodes and ICs

[Package results](packages.csv) · [Reference dimensions and hashes](../../config/component_matching/variants/working.yaml)

| Family | Placements | Family matches | Review | Net conflicts | Largest offset (mm) | Largest dimension change |
|---|---:|---:|---:|---:|---:|---:|
| [4UCONN-20329](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) | 76 | 74 | 1 | 1 | 0 | 0.0% |
| [PMEG4005EJ](https://oom.lt/electronic_diode_schottky_sod_323f_nexperia_pmeg4005ej_115) | 33 | 0 | 32 | 1 | 0.05 | 66.0% |
| [NSR0320](https://oom.lt/electronic_diode_schottky_sod_323_onsemi_nsr0320mw2t1g) | 27 | 0 | 27 | 0 | 0.11 | 58.7% |
| [BAS16](https://oom.lt/electronic_diode_switching_sod_323_vishay_bas16ws_e3_08) | 8 | 3 | 5 | 0 | 0.05 | 38.3% |
| [PMEG2020AEA](https://oom.lt/electronic_diode_schottky_sod_323_nexperia_pmeg2020aea_115) | 8 | 0 | 8 | 0 | 0.1 | 100.0% |
| [AR1100](https://oom.lt/electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss) | 6 | 6 | 0 | 0 | 0.1178 | 33.2% |
| [W25Q32FV](https://oom.lt/electronic_ic_memory_serial_flash_32_megabit_soic_8_wide_winbond_w25q32fvssig) | 4 | 0 | 4 | 0 | 0.3363 | 6.2% |
| [MBR0540](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) | 1 | 1 | 0 | 0 | 0.0025 | 19.6% |

Only the alternate MBR0540 and NSR0320 footprints enter this review. USB measurements cover the five signal contacts. The shell pattern is checked separately. Board edge clearance and mechanical fit remain unverified.

## Switches

![Measured copper and recommended lands](contact_sheet.png)

[Placement results](placements.csv) · [Review guide](../../boards/matching/variants/AGENTS.md) · [Matching policy](../../config/component_matching/switch/working.yaml)

The pilot checks 351 placements on 248 boards. Of these, 296 qualify for a family match, 49 need more evidence and 6 have net disagreements. The 23 measured layouts form 65 wiring groups.

Grey circles show the non-plated pad envelope. AYZ0202 locating drills are 0.85 mm. EG1390 allows 0.9 ± 0.1 mm. EVQ-Q2 uses a 1.0 mm minimum land width.

Family matches identify a representative switch. Confirm the fitted order, force, height and ratings before purchase.

| Family | Placements | Layouts | Wiring groups | Family matches | Review | Net conflicts |
|---|---:|---:|---:|---:|---:|---:|
| [KMR2](#kmr2) | 145 | 7 | 8 | 133 | 12 | 0 |
| [EVQ-Q2](#evq_q2) | 80 | 2 | 5 | 70 | 5 | 5 |
| [AYZ0202](#ayz0202) | 81 | 9 | 33 | 52 | 28 | 1 |
| [RKB2](#rkb2) | 18 | 1 | 1 | 18 | 0 | 0 |
| [EG1390](#eg1390) | 27 | 4 | 18 | 23 | 4 | 0 |

## Net disagreements

Check aliases, reused symbols and terminal numbering before inferring a wiring fault.

- [adafruit_adafruit_tpl5111_reset_enable_timer_pcb_adafruit_tpl5111_reset_enable_timer_current · SW1](evq_q2/029de0b650ad/README.md) · A · VBAT → VDD, A' · VBAT → VDD
- [adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current · RESET0](evq_q2/029de0b650ad/README.md) · A · GND → RESET, B · RESET → GND
- [adafruit_adafruit_mpr121_capacitive_touch_shield_pcb_adafruit_mpr121_capacitive_touch_shield_original_current · SW2](evq_q2/8a3e0e205083/README.md) · A · GND → ~{RESET}, B · ~{RESET} → GND
- [adafruit_adafruit_music_maker_mp3_shield_pcb_adafruit_music_maker_mp3_shield_current · SW2](evq_q2/8a3e0e205083/README.md) · A · GND → ~{RESET}, B · ~{RESET} → GND
- [adafruit_data_logger_shield_smt_datalogger_shield_rev_b_current · RESET0](evq_q2/8a3e0e205083/README.md) · A · GND → RESET, B · RESET → GND
- [sparkfun_lily_twinkle_proto_snap_spark_fun_proto_snap_lily_twinkle_current · S1](ayz0202/704d69d6f7fe/README.md) · 1 · VCC → V+

<a id="kmr2"></a>
## KMR2

[KMR221NGLFS](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) · C&K B-12 · PDF page 2

| Layout | Placements | Wiring groups | Drawing comparison | Family matches |
|---|---:|---:|---|---:|
| [01 · BTN_KMR2_4.6X2.8](kmr2/baea3f7502d4/README.md) | 92 | 2 | probable | 90 |
| [02 · KMR2](kmr2/29c5a8d71882/README.md) | 24 | 1 | probable | 24 |
| [03 · BTN_KMR2_4.6X2.8](kmr2/922ecb4146a2/README.md) | 19 | 1 | nominal | 18 |
| [04 · BTN_KMR2_4.6X2.8](kmr2/373c79313b45/README.md) | 6 | 1 | probable | 0 |
| [05 · Buttons_Switches_SMD:SW_SPST_KMR2](kmr2/77346f4b93e5/README.md) | 2 | 1 | probable | 0 |
| [06 · BTN_KMR2_SLIM](kmr2/11ab8e8a7c3e/README.md) | 1 | 1 | probable | 1 |
| [07 · KMR2](kmr2/97acf6774062/README.md) | 1 | 1 | probable | 0 |

<a id="evq_q2"></a>
## EVQ-Q2

[EVQ-Q2K02W](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) · Panasonic No. 3 · PDF page 3

| Layout | Placements | Wiring groups | Drawing comparison | Family matches |
|---|---:|---:|---|---:|
| [01 · EVQ-Q2_SMALLER](evq_q2/029de0b650ad/README.md) | 46 | 2 | probable | 41 |
| [02 · EVQ-Q2](evq_q2/8a3e0e205083/README.md) | 34 | 3 | minimum met | 29 |

<a id="ayz0202"></a>
## AYZ0202

[AYZ0202AGRL](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) · C&K J-47 · PDF page 2

| Layout | Placements | Wiring groups | Drawing comparison | Family matches |
|---|---:|---:|---|---:|
| [01 · AYZ0202](ayz0202/704d69d6f7fe/README.md) | 44 | 15 | nominal | 28 |
| [02 · SWITCH_DPDT_SMD_AYZ0202](ayz0202/d550b58df6dd/README.md) | 13 | 5 | nominal | 8 |
| [03 · AYZ0202](ayz0202/ec10eddfe31a/README.md) | 10 | 4 | nominal | 4 |
| [04 · SWITCH_DPDT_SMD_AYZ0202](ayz0202/fc453f2f2c25/README.md) | 7 | 3 | probable | 6 |
| [05 · SWITCH_DPDT_SMD_AYZ0202](ayz0202/2dff25feb1cc/README.md) | 3 | 2 | nominal | 3 |
| [06 · SWITCH_DPDT_SMD_AYZ0202](ayz0202/19a2d80ce215/README.md) | 1 | 1 | probable | 1 |
| [07 · SWITCH_DPDT_SMD_AYZ0202](ayz0202/6124db29ce01/README.md) | 1 | 1 | nominal | 0 |
| [08 · UBW32_MX460_v262:AYZ0202](ayz0202/8e307cb2da62/README.md) | 1 | 1 | nominal | 1 |
| [09 · AYZ0202](ayz0202/cbcad5c183ea/README.md) | 1 | 1 | nominal | 1 |

<a id="rkb2"></a>
## RKB2

[RKB2SJG250SMTRLFS](https://oom.lt/electronic_switch_tactile_surface_mount_ck_rkb2sjg250smtrlfs) · C&K B-176 · PDF page 4

| Layout | Placements | Wiring groups | Drawing comparison | Family matches |
|---|---:|---:|---|---:|
| [01 · BTN_RKB2_4.6X2.8](rkb2/2f19f6da5a95/README.md) | 18 | 1 | probable | 18 |

<a id="eg1390"></a>
## EG1390

[EG1390B](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_e_switch_eg1390b) · E-Switch EG1390 · PDF page 1

| Layout | Placements | Wiring groups | Drawing comparison | Family matches |
|---|---:|---:|---|---:|
| [01 · EG1390](eg1390/569339354bf3/README.md) | 23 | 14 | nominal | 19 |
| [02 · EG1390](eg1390/7893a34490b5/README.md) | 2 | 2 | nominal | 2 |
| [03 · EG1390](eg1390/3c84fa9f7e7f/README.md) | 1 | 1 | nominal | 1 |
| [04 · EG1390](eg1390/7e394e10be05/README.md) | 1 | 1 | nominal | 1 |
