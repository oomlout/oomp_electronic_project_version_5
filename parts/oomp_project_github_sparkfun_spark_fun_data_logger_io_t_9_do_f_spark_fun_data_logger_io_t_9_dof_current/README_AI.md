<!-- oomp:reference:start -->
# Spark Fun Data Logger Io T 9 DOF

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `24844af9d3fc32e9ce4a2f964c49be4c0df2fe011a8b7765ca83f052278e228b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_data_logger_esp32_sparkfun` · proposed · machine · 344 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J5](oomp_normalized/presentation/functional_blocks.html#B4) | Qwiic access | QWIIC_SCL and QWIIC_SDA accompany 3.3V_SW and GND. Check power and switch state. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B43) | SPI expansion | ESP18/SCK, ESP19/POCI and ESP23/PICO reach U1. ESP33 has no select label. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B44) | Power access | V_BATT, 3.3V and 5V are distinct. Confirm source and ground. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B45) | ESP32 I/O | ESP16/RXD and ESP17/TXD share this row with boot, reset, A0, A3 and LED lines. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D2](oomp_normalized/presentation/functional_blocks.html#B48)

Input side · RGB0.1

Output side · TP1.1
<!-- catalogue-blocks:end -->
