<!-- oomp:reference:start -->
# Red Board Artemis Nano

[Definition](../../config/part_details/oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b6ff77a7022c0188a4c4eb54b48db747408c7c003d8165911c536cc951095371`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_sparkfun` · proposed · machine · 247 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J12](oomp_normalized/presentation/functional_blocks.html#B27) | Battery leads | V_BATT and ground reach J1 and MCP73831 U2. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B28) | Ground row | All positions share ground with the module and supply circuits. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B29) | Regulator enable | Ground and U3 VREG_EN with R1 to VIN. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B30) | Analog pair | U1 A0 and A1. A1 also reaches the J11 debug pattern. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B31) | GPIO and ADC | Break out U1 lines 4, 6, 7, 8, A2, A3 and A5. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B32) | Ground row | All positions share ground with the module and supply circuits. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B33) | Ground row | All positions share ground with the module and supply circuits. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B34) | Nano I/O | U1 lines 9-13 and A14-16 with reset, 3.3V, VIN and ground. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B35) | SWD programming | Access Artemis U1 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established. |
<!-- catalogue-blocks:end -->
