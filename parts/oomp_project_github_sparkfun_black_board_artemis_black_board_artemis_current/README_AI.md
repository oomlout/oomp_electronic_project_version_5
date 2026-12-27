<!-- oomp:reference:start -->
# Black Board Artemis

[Definition](../../config/part_details/oomp_project_github_sparkfun_black_board_artemis_black_board_artemis_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_black_board_artemis_black_board_artemis_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5a3a49875c213163cefb7285b0038e678e0052ce6d70776389fa5a0b05b92c0f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_sparkfun` · proposed · machine · 301 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_black_board_artemis_black_board_artemis_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Paired SPI and I2C | Twenty lands expose D11-13 SPI, D14/15 I2C and D8-10 plus ground and the JP16 option. I2C also reaches J4. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B31) | Supply measurement | VDD and the D4/D5 cathode node span JP15. Verify the link before measuring current. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B32) | UART0 | RXI-0 and TXO-0 reach U1 and U5. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B33) | Paired digital row | Artemis UART1 and D2/A6 and D3-7 on paired contacts. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B34) | Paired analog row | Artemis A0-5. A3 also reaches the debug pattern. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B35) | Paired power row | Two lands per position for VIN, VDD, 5V, reset and returns. Both lands of position 8 have no assigned net. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B36) | SWD programming | Access Artemis U1 via SWD clock, data and reset with VDD and ground. No full JTAG path established. |
<!-- catalogue-blocks:end -->
