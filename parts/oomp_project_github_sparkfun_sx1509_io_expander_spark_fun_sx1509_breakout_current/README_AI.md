<!-- oomp:reference:start -->
# Spark Fun SX1509 Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_sx1509_io_expander_spark_fun_sx1509_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_sx1509_io_expander_spark_fun_sx1509_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a71775afb60e61816ac59b0c03004c69b4b19d1991a63fd0cc8f3cf4219cf31a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_i2c_sparkfun` · proposed · machine · 120 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sx1509_io_expander_spark_fun_sx1509_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | I/O controller | SCL and SDA reach U1 alongside INT and RESET. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Clock access | SCL and SDA reach U1 alongside OSCIO and RESET. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Bank 1 | Ports 0 to 7 reach U1. Check supply and ground jumper selections. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B17) | Bank 2 | Ports 8 to 15 reach U1. Check supply and ground jumper selections. |
<!-- catalogue-blocks:end -->
