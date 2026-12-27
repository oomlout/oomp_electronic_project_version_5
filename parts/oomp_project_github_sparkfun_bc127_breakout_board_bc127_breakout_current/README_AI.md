<!-- oomp:reference:start -->
# BC127 Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_bc127_breakout_board_bc127_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_bc127_breakout_board_bc127_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b65ae172d74d784fb4716a6da64c5025c76cd2bf58482b81d8ec265bd7e63acf`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_bluetooth_sparkfun` · proposed · machine · 162 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_bc127_breakout_board_bc127_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Battery | V_BAT feeds D4 and the R11 sense path. GND returns to U1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B17) | Speaker pairs | Both SPKR pairs run directly to U1 with 3.3V and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B18) | Mic pairs | Both MIC pairs, MIC_BIAS_A and ground reach U1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B19) | Digital ports | RX/TX, CTS/RTS and USB_P/N reach U1. SPI and PCM share four pins under SPI/PCM control. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B20) | Module I/O | AIO_1, CAP_SENSE_1 to 4, LED outputs and PIO_0 to 7 reach U1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B21) | FTDI serial | TX and RTS use Q1 and Q2. RX and CTS go through R8 and R9. V_FTDI feeds D5. |
<!-- catalogue-blocks:end -->
