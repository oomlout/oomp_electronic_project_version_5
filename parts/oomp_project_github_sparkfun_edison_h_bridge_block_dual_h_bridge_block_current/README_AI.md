<!-- oomp:reference:start -->
# Dual H Bridge Block

[Definition](../../config/part_details/oomp_project_github_sparkfun_edison_h_bridge_block_dual_h_bridge_block_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_edison_h_bridge_block_dual_h_bridge_block_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `fddbbc3f7678a1ea8f4d33b4feb713098873be5f4e56cc658d8811fe73c6c98b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_motor_sparkfun` · proposed · machine · 204 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_h_bridge_block_dual_h_bridge_block_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Motor supply | VIN and ground reach U1 motor power. Check SJ1 before using the VSYS feed. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Motor windings | Connect loads across A1/A2 and B1/B2 from U1. Each pair also feeds opposing LEDs. |
| [U3](oomp_normalized/presentation/functional_blocks.html#B8) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. PWM0/1 and GPIO drive U4. |
<!-- catalogue-blocks:end -->
