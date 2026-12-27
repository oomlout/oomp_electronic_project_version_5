<!-- oomp:reference:start -->
# Spark Fun Thing Plus ESP32 WROOM C

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c98997308ea2baf4cb8a39b66c565588c05ee28dda5dc2b935d3b2ef22067993`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_esp32_sparkfun` · proposed · machine · 222 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J5](oomp_normalized/presentation/functional_blocks.html#B23) | Thing Plus I/O | TP_RX and TP_TX are separate from CH340. TP_SDA and TP_SCL reach J3. J2 shares SCK, POCI and PICO. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D5](oomp_normalized/presentation/functional_blocks.html#B25)

Input side · TP3.1, U2.24

Output side · TP2.1
<!-- catalogue-blocks:end -->
