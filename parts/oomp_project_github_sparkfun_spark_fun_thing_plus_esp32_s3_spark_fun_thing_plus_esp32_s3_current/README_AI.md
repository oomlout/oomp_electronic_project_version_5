<!-- oomp:reference:start -->
# SparkFun Thing Plus - ESP32-S3

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `38dbc5e1b5ebdc0f622ec8591afb2f30244c49ccfe7c8545d302fa5eb0cce3fc`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_esp32_sparkfun` · proposed · machine · 247 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U10](oomp_normalized/presentation/functional_blocks.html#B29) | Thing Plus I/O | ESP8/ESP9 join J4. ESP11 to ESP13 expose SPI separately from SDIO. ESP43/ESP44 carry serial. Check VBATT and VUSB. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D6](oomp_normalized/presentation/functional_blocks.html#B32)

Input side · U3.44

Output side · TP1.1
<!-- catalogue-blocks:end -->
