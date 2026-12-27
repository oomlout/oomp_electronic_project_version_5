<!-- oomp:reference:start -->
# Red Board Artemis ATP

[Definition](../../config/part_details/oomp_project_github_sparkfun_red_board_artemis_atp_red_board_artemis_atp_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_red_board_artemis_atp_red_board_artemis_atp_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4ec04740db083356a6c7cbcc4d8c5ffc66b738a8bb37dfc86dfdedf95d1421d9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_sparkfun` · proposed · machine · 391 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_artemis_atp_red_board_artemis_atp_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Paired SPI and I2C | Twenty lands expose D5-7 SPI, D39/40 I2C, AD12/13/32 plus ground and the JP16 option. I2C also reaches J4. |
| [JP23](oomp_normalized/presentation/functional_blocks.html#B3) | SPI and I2C | U4 D5-7 SPI, D39/40 shared with J4, AD12/13/32 and grounds. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B32) | Supply measurement | VDD and 3.3V also span JP12. A 3.3V trace crosses the pads. Check cut state. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B33) | UART0 | RXI-0 and TXO-0 reach U4 and U5. |
| [JP25](oomp_normalized/presentation/functional_blocks.html#B34) | GPIO and PDM | D3, D36-38 and D44 on U4. JP21/22 can link D36/37 to E1 data and clock. |
| [JP30](oomp_normalized/presentation/functional_blocks.html#B35) | Ground row | All five holes share U4 ground. |
| [JP26](oomp_normalized/presentation/functional_blocks.html#B36) | UART1 and GPIO | U4 D24/25 TX/RX plus AD35, D4, D22/23 and D27/28, shared with JP11. |
| [JP27](oomp_normalized/presentation/functional_blocks.html#B37) | Analog and SWO | U4 AD11/16/29/31/33/34 plus returns. AD33/SWO also reaches J2. |
| [JP28](oomp_normalized/presentation/functional_blocks.html#B38) | I/O access | U4 D8-10, D14/15, D18/19 and D26 also appear at JP19. |
| [JP29](oomp_normalized/presentation/functional_blocks.html#B39) | I/O access | U4 D0-2, D17, D41-43 and D45 also appear at JP20. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B40) | Paired digital row | Artemis UART1 and AD35, D4, D22/23 and D27/28 on paired contacts. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B41) | Paired analog row | Artemis AD11/16/29/31/33/34 with AD33 also reaching J2. Positions 7/8 grounded. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B42) | Paired I/O | Twin lands expose U4 D8-10, D14/15, D18/19 and D26. |
| [JP20](oomp_normalized/presentation/functional_blocks.html#B43) | Paired I/O | Twin lands expose U4 D0-2, D17, D41-43 and D45. |
| [JP24](oomp_normalized/presentation/functional_blocks.html#B44) | Power and reset | VIN, VDD, 5V and reset with returns. One position open. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B45) | Paired power row | Two lands per position for VIN, VDD, 5V, reset and returns. Both lands of position 8 have no assigned net. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B46) | SWD programming | Access Artemis U4 via SWD clock, data and reset with VDD and ground. No full JTAG path established. |
<!-- catalogue-blocks:end -->
