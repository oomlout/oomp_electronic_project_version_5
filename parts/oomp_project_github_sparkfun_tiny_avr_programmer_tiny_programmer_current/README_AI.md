<!-- oomp:reference:start -->
# Tiny Programmer

[Definition](../../config/part_details/oomp_project_github_sparkfun_tiny_avr_programmer_tiny_programmer_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_tiny_avr_programmer_tiny_programmer_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2ea435a3fd4e6bda25f3a6d76c61f132e6cc45654c120e1f642a0134afd87a70`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_programmer_avr_sparkfun` · partial · machine · 77 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Check reversed X1 symbol functions against USB-A-H physical pad orientation before reuse.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_tiny_avr_programmer_tiny_programmer_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Control and status | Use the control or status pins · Exposes 2, 3, GND, RST · connects to JP9 AVR_SPI_PRG_6PTH / JP12 M06SIP |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | SPI access | Access the synchronous serial bus · Exposes MISO, MOSI, SCK, VCC · connects to JP9 AVR_SPI_PRG_6PTH / JP12 M06SIP |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Control and status | Use the control or status pins · Exposes 2, 3, GND, RST · connects to JP9 AVR_SPI_PRG_6PTH / JP12 M06SIP |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B10) | SPI access | Access the synchronous serial bus · Exposes MISO, MOSI, SCK, VCC · connects to JP9 AVR_SPI_PRG_6PTH / JP12 M06SIP |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B13) | SPI access | Access the synchronous serial bus · Exposes GND, MISO, MOSI, RST, SCK, VCC · connects to JP9 AVR_SPI_PRG_6PTH / U1 ATTINY84 |
<!-- catalogue-blocks:end -->
