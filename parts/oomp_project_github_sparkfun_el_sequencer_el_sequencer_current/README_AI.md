<!-- oomp:reference:start -->
# EL Sequencer

[Definition](../../config/part_details/oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_el_sequencer_el_sequencer_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `eda3fab70baf8f3d847baedc79d8a0dbb6317d70e0906d1e166b2c33bae74503`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_sparkfun` · proposed · machine · 299 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B25) | FTDI serial | TXO, FTDI_RXI via R3/R4 and DTR via R5/R6 and C5 to U3. Includes 5VUSB and returns. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B26) | Analog row | ADC2-7 from U3 with VCC and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B27) | Battery pair | VBATT and ground shared with J1. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B28) | EL channel B | U10 switched terminal and HVGND also reach J5. Verify external supply and assembly. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B29) | EL channel C | U11 switched terminal and HVGND also reach J6. Verify external supply and assembly. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B30) | EL channel D | U12 switched terminal and HVGND also reach J7. Verify external supply and assembly. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B31) | EL channel E | U17 switched terminal and HVGND also reach J8. Verify external supply and assembly. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B32) | EL channel F | U18 switched terminal and HVGND also reach J9. Verify external supply and assembly. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B33) | EL channel G | U19 switched terminal and HVGND also reach J10. Verify external supply and assembly. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B34) | EL channel H | U20 switched terminal and HVGND also reach J11. Verify external supply and assembly. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B35) | Inverter feed | INV and logic ground shared with J2. Check U1 settings and SJ1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B36) | EL supply | HV and HVGND also reach J3. Separate from logic ground. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B37) | EL channel A | U9 switched terminal and HVGND also reach J4. Verify external supply and assembly. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B38) | Radio option | U3 SPI plus CSN, IRQ and CE/SLEEP with VCC and ground for the labelled nRF24L01 option. |
| [U4-DNP0](oomp_normalized/presentation/functional_blocks.html#B49) | XBee option | DNP labelled footprint. DIN/DOUT reach TXO/RXI, DTR shares CE/SLEEP and SJ2 can link DIO3 to DTR. Includes VCC and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B52) | AVR programming | MISO, MOSI and SCK plus reset, VCC and ground reach ATMEGA328P U3 for in-system programming. |
<!-- catalogue-blocks:end -->
