<!-- oomp:reference:start -->
# Spark Fun XMega100 Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_xmega100_breakout_spark_fun_xmega100_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_xmega100_breakout_spark_fun_xmega100_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b7364ef12c87f2c6fb21ed1d087cdd8f393b8bfbb86273886ec2156d3259ea8a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_sparkfun` · proposed · machine · 214 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_xmega100_breakout_spark_fun_xmega100_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U6](oomp_normalized/presentation/functional_blocks.html#B3) | Ports D to F | Breaks out the odd U1 pins of PD, PE and PF with ground. |
| [U5](oomp_normalized/presentation/functional_blocks.html#B4) | Ports D to F | Breaks out the even U1 pins of PD, PE and PF with ground. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B5) | Port B | Direct access to U1 PB0 through PB7. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B6) | Port C | Direct access to U1 PC0 through PC7. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B7) | Port H | Direct access to U1 PH0 through PH7. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B8) | Port J | Direct access to U1 PJ0 through PJ7. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B9) | PDI and port A | PDI_CLK and PDI_DATA give programming access to U1 beside PA, PQ0/2, PR0 and ground. One open pad. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B10) | Port K and rails | Connect PK0-7, PQ1/3, PR1, VCC, AVCC and ground to U1. One open pad. |
<!-- catalogue-blocks:end -->
