# Board ingestion · 26 December 2026

**916 new board references** from 840 repositories, covering 392 Adafruit and 524 SparkFun designs. Each has preserved originals, a board README, AI notes, a printable reference, drawings, a contact sheet, part counts and routing data. The queue is empty. Three failed builds passed after correcting converted footprint references.

| Evidence from this run | Count |
| --- | ---: |
| Original files checked against manifests | 3,480 |
| Eagle / native KiCad designs | 903 / 13 |
| Distinct PCB source hashes | 914 |
| Definitions with linked product details | 505 |
| Complete reference packages | 916 |
| Connector positions in the published tables | 35,999 |
| Layer images | 13,378 |
| Verified schematic packages | 902 |
| Accepted OOMP matches | 13,163 of 19,516 |
| Component placements still without an accepted match | 6,353 |

Each placement counts separately. The guide can show plated contacts and test pads without listing them as purchases. The source IDs preserve both pairs of byte-identical PCB designs. A verified schematic package confirms readable files and consistent exports. It does not establish circuit correctness.

## Source limits

**No schematic supplied**

- [Big Red Box prototyping board](../parts/oomp_project_github_sparkfun_sparkfun_big_red_box_proto_board_big_red_box_proto_board_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_sparkfun_sparkfun_big_red_box_proto_board_big_red_box_proto_board_current/original/source_manifest.yaml)
- [Shield Card](../parts/oomp_project_github_sparkfun_stupid_arduinos_shield_card_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_sparkfun_stupid_arduinos_shield_card_current/original/source_manifest.yaml)

**Legacy sheets preserved in the original files**

- [TinyFPGA-A programmer](../parts/oomp_project_github_adafruit_adafruit_circuit_python_jtag_tiny_fpga_a_programmer_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_adafruit_adafruit_circuit_python_jtag_tiny_fpga_a_programmer_current/original/source_manifest.yaml)
- [Feather iCE40](../parts/oomp_project_github_adafruit_feather_ice40_pcb_feather_ice40_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_adafruit_feather_ice40_pcb_feather_ice40_current/original/source_manifest.yaml)
- [Feather RISC-V](../parts/oomp_project_github_adafruit_feather_risc_v_pcb_feather_five_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_adafruit_feather_risc_v_pcb_feather_five_current/original/source_manifest.yaml)
- [Lumenati 3x3](../parts/oomp_project_github_sparkfun_lumenati_3x3_lumenati_3x3_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_sparkfun_lumenati_3x3_lumenati_3x3_current/original/source_manifest.yaml)
- [Lumenati 4-pack](../parts/oomp_project_github_sparkfun_lumenati_4_pack_lumenati_4_pack_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_sparkfun_lumenati_4_pack_lumenati_4_pack_current/original/source_manifest.yaml)
- [Lumenati 8-pack](../parts/oomp_project_github_sparkfun_lumenati_8_pack_lumenati_8_pack_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_sparkfun_lumenati_8_pack_lumenati_8_pack_current/original/source_manifest.yaml)
- [Lumenati 8-Stick](../parts/oomp_project_github_sparkfun_lumenati_8_stick_lumenati_8_stick_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_sparkfun_lumenati_8_stick_lumenati_8_stick_current/original/source_manifest.yaml)
- [Lumenati 90L](../parts/oomp_project_github_sparkfun_lumenati_90_l_lumenati_90_l_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_sparkfun_lumenati_90_l_lumenati_90_l_current/original/source_manifest.yaml)
- [Lumenati 90R](../parts/oomp_project_github_sparkfun_lumenati_90_r_lumenati_90_r_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_sparkfun_lumenati_90_r_lumenati_90_r_current/original/source_manifest.yaml)
- [RFD77402](../parts/oomp_project_github_sparkfun_qwiic_distance_rfd77402_rfd77402_to_f_sensor_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_sparkfun_qwiic_distance_rfd77402_rfd77402_to_f_sensor_current/original/source_manifest.yaml)
- [RedBoard Edge](../parts/oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/original/source_manifest.yaml)
- [Micro-ATX](../parts/oomp_project_github_sparkfun_stupid_arduinos_micro_atx_current/README.md) · [Source manifest](../config/part_details/oomp_project_github_sparkfun_stupid_arduinos_micro_atx_current/original/source_manifest.yaml)

## Reading the drawings

The [Wombat map](../parts/oomp_project_github_sparkfun_proto_board_wombat_pth_spark_fun_protoboard_pth_current/oomp_normalized/presentation/images/pinout.pdf) shows 1,124 isolated plated holes. Its schematic exists and contains no components or nets. Wombat, Big Red Box, the SIK DIP breadboard and the PCB ruler have no assigned connector pins. The [Christmas Kit drawing](../parts/oomp_project_github_sparkfun_through_hole_christmas_kit_christmas_kit_current/oomp_normalized/presentation/images/dimensions_a4.pdf) uses the approximate outer boundary of the original artwork. It is unsuitable for milling.

[Five connector guide examples](pinout_trace_examples.pdf) show the newer trace layout. The vector audit verified 15,454 callouts on 1,029 pages across 355 populated guides. Earlier drawings retain their previous styles. Only the two pilot builds included Blender and manufacturing exports. No production batch ran.

[Terra runbook](../boards/ingestion/README.md) · [All reference packages](board_assets.md) · [Layer coverage](mcp_assets.md) · [Schematic coverage](mcp_schematics.md)

[Ranked component review priorities](ingestion_missing_component_priorities.md) · [Complete candidate evidence](oomp_electronic_component_candidates.yaml)


[Legacy schematic recovery findings](legacy_schematic_recovery.md)

