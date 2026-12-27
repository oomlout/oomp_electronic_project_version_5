<!-- oomp:reference:start -->
# SparkFun Thing Plus - ESP32-C5

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f3f75a3e18c32179596dfbb7513fc461987fbe23279e9736ff0d2e97ebdcca9e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_esp32_sparkfun` · proposed · machine · 220 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U3](oomp_normalized/presentation/functional_blocks.html#B34) | Thing Plus I/O | IO23 and IO24 carry SDA and SCL. IO11 and IO12 carry UART. J4 shares PICO, POCI and SCK. Check JP11. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D2](oomp_normalized/presentation/functional_blocks.html#B37)

Input side · JP12.1

Output side · JP11.1
<!-- catalogue-blocks:end -->
