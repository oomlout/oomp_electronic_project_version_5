<!-- oomp:reference:start -->
# Metro Mini 328 STEMMA QT

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `010cbe016fe9895a3b935b5b9f8c96dde28fea19cf8fdb13467cf4ceba435e03`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_adafruit` · proposed · machine · 168 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [AD0](oomp_normalized/presentation/functional_blocks.html#B4) | I²C access | Connect a controller to the clock and data pair · Exposes AD0, AD1, AD2, AD3, AD4/SDA, AD5/SCL · connects to U2 ATMEGA328P / CONN1 STEMMA_I2C_QT |
| [AD1](oomp_normalized/presentation/functional_blocks.html#B15) | SPI access | Access the synchronous serial bus · Exposes IO8, IO9, MISO, MOSI, SCK, SS · connects to U2 ATMEGA328P |
| [IOL0](oomp_normalized/presentation/functional_blocks.html#B16) | Digital I/O and serial | IO0 reaches RXD through R11. TXD and IO2 to IO7 are also exposed. |
| [POWER1](oomp_normalized/presentation/functional_blocks.html#B17) | Control and status | Use the control or status pins · Exposes +5V, 3.3V, AREF, GND, RESET, VBUS, VIN · connects to U2 ATMEGA328P / RESET0 KMR2 |
<!-- catalogue-blocks:end -->
