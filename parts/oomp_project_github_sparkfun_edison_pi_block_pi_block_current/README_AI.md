<!-- oomp:reference:start -->
# Pi Block

[Definition](../../config/part_details/oomp_project_github_sparkfun_edison_pi_block_pi_block_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_edison_pi_block_pi_block_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8506d9a7beb17b80942c21eded7d4324156f141551c25fb36b436d6661b2d6f5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_adapter_sparkfun` · proposed · machine · 297 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_pi_block_pi_block_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U3](oomp_normalized/presentation/functional_blocks.html#B12) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. SPI2, UART1, GPIO and I2C1 translate to JP1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | Pi expansion | U1 carries HV_SCL/SDA. U7 carries SPI with CE0/1 and RXI/TXO. U6 drives GPIO. 3.3V_LOCAL, 5V and ground reach the row. |
<!-- catalogue-blocks:end -->
