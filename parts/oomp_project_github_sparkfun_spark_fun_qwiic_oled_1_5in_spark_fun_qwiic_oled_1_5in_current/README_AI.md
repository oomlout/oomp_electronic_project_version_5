<!-- oomp:reference:start -->
# SparkFun Qwiic OLED Display (1.5 in., 128x128)

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_qwiic_oled_1_5in_spark_fun_qwiic_oled_1_5in_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_qwiic_oled_1_5in_spark_fun_qwiic_oled_1_5in_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8ebd7d6693c532b9fc12e30b66ae3d32fc6333eed120b24ad4921ef7bebac51d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_spi_i2c_sparkfun` · proposed · machine · 96 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_oled_1_5in_spark_fun_qwiic_oled_1_5in_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J5](oomp_normalized/presentation/functional_blocks.html#B4) | Selectable OLED bus | SCL/SCK and SDA/SDI reach J4 and both Qwiic ports. D/C, CS and RST reach J4. Check JP6, JP7 and JP2. |

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- D2 — CAD specifies PMEG4005EJ. The BAT54W match is unsupported despite the shared SOD-323 package.
<!-- catalogue-blocks:end -->
