<!-- oomp:reference:start -->
# Spark Fun CAN Bus Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ada7e36e37d8bb69bc9f5d896fc2b204560067b179c4e4304dabea40c1fb434b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_can_bus_sparkfun` · proposed · machine · 177 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B15) | Arduino R3 host | SPI selects U4 or the card. UART or D4/5 can route to the GPS socket via SJ1/2. Also reaches joystick, LEDs, LCD, A0, reset and rails. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | LCD option | DNP polarized row for U2 D6 labelled LCD with 5V and ground. Protocol unspecified. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B18) | CAN access | DNP breakout of U5 CANH and CANL with 5V and ground. |
<!-- catalogue-blocks:end -->
