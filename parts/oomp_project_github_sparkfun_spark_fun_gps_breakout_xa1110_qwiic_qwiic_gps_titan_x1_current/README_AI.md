<!-- oomp:reference:start -->
# Qwiic GPS Titan X1

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_gps_breakout_xa1110_qwiic_qwiic_gps_titan_x1_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_gps_breakout_xa1110_qwiic_qwiic_gps_titan_x1_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `1c0a740fbd2c3e658e418d06b0f9f5c96f1882544a2729bd09e02fb785e4472c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_i2c_uart_sparkfun` · proposed · machine · 84 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_gps_breakout_xa1110_qwiic_qwiic_gps_titan_x1_current/functional_blocks.html

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- FB1 — The 600 ohm value does not establish a 500 mA rating. Verify the exact part against the device attributes.
<!-- catalogue-blocks:end -->
