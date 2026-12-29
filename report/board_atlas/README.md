# Documentation survey

[Browse boards](catalogue.md) · [CSV](boards.csv) · [Full evidence](boards.json) · [Counts](summary.json) · [Pilot contact sheet](contact.png)

1,947 boards. Verification is limited to the stated document or identity check. The survey cannot establish circuit correctness, manufacturability or human approval.

| Area | missing | partial | inferred | verified | not applicable |
|---|---:|---:|---:|---:|---:|
| identification | 0 | 0 | 0 | 1,947 | 0 |
| mechanical | 4 | 0 | 0 | 1,943 | 0 |
| electrical | 22 | 819 | 1,106 | 0 | 0 |
| explanation | 0 | 0 | 1,947 | 0 | 0 |
| illustrations | 0 | 1,942 | 5 | 0 | 0 |
| review | 1,947 | 0 | 0 | 0 | 0 |

Applicability is recorded separately for drawings that depend on a sheet or outline. A pending block pair can leave explanation missing or partial.

## Evidence coverage

- Matching original source sets — 1,947 boards
- Nonempty BOM — 1,911 boards
- Connector rows — 1,898 boards
- Schematic sheets — 1,896 boards
- Nonempty layer plots — 1,947 boards
- Consistent CAD, routing and layer hash fields — 1,947 boards
- Functional block pair available — 1,947 boards
- Pilot guides — 5 boards
- Authored MCP functions — 3 boards
- Original files checked — 6,043
- Sheet annotations not applicable — 60 boards
- Outline overlays not applicable — 4 boards

## Exceptions to inspect first

- [Adafruit tftcaptouchshield](../../parts/oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tftcaptouchshield_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect both faces for edge contacts and custom connectors.
- [Adafruit tfttouchshield](../../parts/oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tfttouchshield_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect both faces for edge contacts and custom connectors.
- [Tiny FPGA A Programmer](../../parts/oomp_project_github_adafruit_adafruit_circuit_python_jtag_tiny_fpga_a_programmer_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [Adafruit Fruit Jam Front Plate](../../parts/oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_front_plate_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [iCufflinks](../../parts/oomp_project_github_adafruit_adafruit_i_cufflinks_icufflinks_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect both faces for edge contacts and custom connectors.
- [525floppy](../../parts/oomp_project_github_adafruit_adafruit_learning_system_guides_525floppy_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [calculator2](../../parts/oomp_project_github_adafruit_adafruit_learning_system_guides_calculator2_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors.
- [calculator2 rounded](../../parts/oomp_project_github_adafruit_adafruit_learning_system_guides_calculator2_rounded_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors.
- [CP Solenoid3](../../parts/oomp_project_github_adafruit_adafruit_learning_system_guides_cp_solenoid3_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect both faces for edge contacts and custom connectors.
- [Adafruit LED Sequin](../../parts/oomp_project_github_adafruit_adafruit_led_sequin_pcb_adafruit_led_sequin_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect both faces for edge contacts and custom connectors.
- [Adafruit MEMENTO Backplate](../../parts/oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_backplate_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [Adafruit Neo Pixel Ring 60 Quarter](../../parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_60_quarter_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect both faces for edge contacts and custom connectors.
- [adafruit minty permaproto](../../parts/oomp_project_github_adafruit_adafruit_perma_proto_pcb_adafruit_minty_permaproto_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [RGB LCD Shield](../../parts/oomp_project_github_adafruit_adafruit_rgb_lcd_shield_pcb_rgb_lcd_shield_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect both faces for edge contacts and custom connectors.
- [RGB LCD Shield Rev B](../../parts/oomp_project_github_adafruit_adafruit_rgb_lcd_shield_pcb_rgb_lcd_shield_rev_b_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect both faces for edge contacts and custom connectors.
- [20 pin SOIC+TSSOP](../../parts/oomp_project_github_adafruit_adafruit_smt_breakout_pcbs_20_pin_soic_tssop_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect both faces for edge contacts and custom connectors.
- [10x10](../../parts/oomp_project_github_adafruit_adafruit_swirly_grid_pcb_10x10_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [13x16](../../parts/oomp_project_github_adafruit_adafruit_swirly_grid_pcb_13x16_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [2x10](../../parts/oomp_project_github_adafruit_adafruit_swirly_grid_pcb_2x10_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [2x1](../../parts/oomp_project_github_adafruit_adafruit_swirly_grid_pcb_2x1_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [2x5](../../parts/oomp_project_github_adafruit_adafruit_swirly_grid_pcb_2x5_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [5x10](../../parts/oomp_project_github_adafruit_adafruit_swirly_grid_pcb_5x10_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [5x5](../../parts/oomp_project_github_adafruit_adafruit_swirly_grid_pcb_5x5_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [Adafruit Dot Star 2020 8x8 Matrix](../../parts/oomp_project_github_adafruit_dot_star_2020_8x8_matrix_pcb_adafruit_dot_star_2020_8x8_matrix_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect both faces for edge contacts and custom connectors.
- [feather ice40](../../parts/oomp_project_github_adafruit_feather_ice40_pcb_feather_ice40_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [feather five](../../parts/oomp_project_github_adafruit_feather_risc_v_pcb_feather_five_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [Ideal Diode](../../parts/oomp_project_github_adafruit_kicad_libraries_ideal_diode_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect Edge.Cuts and recover a dimensioned drawing with a matching hash. Inspect both faces for edge contacts and custom connectors.
- [Minimal P4](../../parts/oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect Edge.Cuts and recover a dimensioned drawing with a matching hash. Resolve the parent of the isolated sheet. Inspect both faces for edge contacts and custom connectors.
- [joystick](../../parts/oomp_project_github_adafruit_mcume_joystick_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [mcume1](../../parts/oomp_project_github_adafruit_mcume_mcume1_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect Edge.Cuts and recover a dimensioned drawing with a matching hash. Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [mcume2](../../parts/oomp_project_github_adafruit_mcume_mcume2_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [mcume3](../../parts/oomp_project_github_adafruit_mcume_mcume3_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect Edge.Cuts and recover a dimensioned drawing with a matching hash. Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [mcume4](../../parts/oomp_project_github_adafruit_mcume_mcume4_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [mcume5](../../parts/oomp_project_github_adafruit_mcume_mcume5_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [mcume](../../parts/oomp_project_github_adafruit_mcume_mcume_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [mcumev1](../../parts/oomp_project_github_adafruit_mcume_mcumev1_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [mcumev2psram](../../parts/oomp_project_github_adafruit_mcume_mcumev2psram_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [mcumev3mini](../../parts/oomp_project_github_adafruit_mcume_mcumev3mini_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [mcumev4minkeys7789](../../parts/oomp_project_github_adafruit_mcume_mcumev4minkeys7789_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Resolve blank pin nets against the schematic.
- [mcumev4minkeys9341](../../parts/oomp_project_github_adafruit_mcume_mcumev4minkeys9341_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Resolve blank pin nets against the schematic.
- [mcumev5 VGA](../../parts/oomp_project_github_adafruit_mcume_mcumev5_vga_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [mcumevall](../../parts/oomp_project_github_adafruit_mcume_mcumevall_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [mcume](../../parts/oomp_project_github_adafruit_mcume_pcb_wrover_mcume_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [teensyextender](../../parts/oomp_project_github_adafruit_mcume_teensyextender_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Resolve blank pin nets against the schematic.
- [teensyextenderv2](../../parts/oomp_project_github_adafruit_mcume_teensyextenderv2_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [picodvi](../../parts/oomp_project_github_adafruit_pico_dvi_picodvi_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [picodvi pmod](../../parts/oomp_project_github_adafruit_pico_dvi_picodvi_pmod_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [pmod hyperram](../../parts/oomp_project_github_adafruit_pico_dvi_pmod_hyperram_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [pmod qspi psram](../../parts/oomp_project_github_adafruit_pico_dvi_pmod_qspi_psram_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [pico dev](../../parts/oomp_project_github_adafruit_u2if_pico_dev_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [pico dev](../../parts/oomp_project_github_adafruit_u2if_pico_dev_pico_dev_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [pico hub75](../../parts/oomp_project_github_adafruit_u2if_pico_hub75_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [protector](../../parts/oomp_project_github_byrantech_laptop_protector_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect both faces for edge contacts and custom connectors.
- [NAND Cat](../../parts/oomp_project_github_electrolama_nandcat_nand_cat_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [Spark Fun APDS 9960 RGB and Gesture Sensor 2](../../parts/oomp_project_github_sparkfun_apds_9960_rgb_and_gesture_sensor_spark_fun_apds_9960_rgb_and_gesture_sensor_2_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [Spark Fun APDS 9960 RGB and Gesture Sensor](../../parts/oomp_project_github_sparkfun_apds_9960_rgb_and_gesture_sensor_spark_fun_apds_9960_rgb_and_gesture_sensor_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [Spark Fun Blackberry Trackballer Mounting PCB](../../parts/oomp_project_github_sparkfun_blackberry_trackballer_breakout_spark_fun_blackberry_trackballer_mounting_pcb_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [Lumenati 3x3](../../parts/oomp_project_github_sparkfun_lumenati_3x3_lumenati_3x3_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [Lumenati 4 pack](../../parts/oomp_project_github_sparkfun_lumenati_4_pack_lumenati_4_pack_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [Lumenati 8 pack](../../parts/oomp_project_github_sparkfun_lumenati_8_pack_lumenati_8_pack_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [Lumenati 8 Stick](../../parts/oomp_project_github_sparkfun_lumenati_8_stick_lumenati_8_stick_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [Lumenati 90 L](../../parts/oomp_project_github_sparkfun_lumenati_90_l_lumenati_90_l_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [Lumenati 90 R](../../parts/oomp_project_github_sparkfun_lumenati_90_r_lumenati_90_r_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [Spark Fun Protoboard PTH](../../parts/oomp_project_github_sparkfun_proto_board_wombat_pth_spark_fun_protoboard_pth_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [RFD77402 To F Sensor](../../parts/oomp_project_github_sparkfun_qwiic_distance_rfd77402_rfd77402_to_f_sensor_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [Red Board Edge](../../parts/oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Resolve blank pin nets against the schematic.
- [SIK DIP board](../../parts/oomp_project_github_sparkfun_solder_able_breadboard_sik_dip_board_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [Spark Fun Ruler](../../parts/oomp_project_github_sparkfun_spark_fun_pcb_ruler_spark_fun_ruler_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [Spark Fun RTK Facet Retention Plate](../../parts/oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_retention_plate_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [Sticker Alignment Jig Sticker](../../parts/oomp_project_github_sparkfun_spark_fun_rtk_reference_station_sticker_alignment_jig_sticker_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [Ground Plate](../../parts/oomp_project_github_sparkfun_spark_fun_satellite_transceiver_swarm_m138_ground_plate_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [Big Red Box Proto Board](../../parts/oomp_project_github_sparkfun_sparkfun_big_red_box_proto_board_big_red_box_proto_board_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Inspect both faces for edge contacts and custom connectors. Check the component list against PCB footprints.
- [Micro ATX](../../parts/oomp_project_github_sparkfun_stupid_arduinos_micro_atx_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export.
- [Shield Card](../../parts/oomp_project_github_sparkfun_stupid_arduinos_shield_card_current/oomp_normalized/analysis/documentation_status.yaml) — Locate the parent schematic and check the terminal export. Resolve blank pin nets against the schematic.
- [vectrex-led](../../parts/oomp_project_github_technobly_vectrex_cartridge_vectrex_led_current/oomp_normalized/analysis/documentation_status.yaml) — Inspect both faces for edge contacts and custom connectors.
