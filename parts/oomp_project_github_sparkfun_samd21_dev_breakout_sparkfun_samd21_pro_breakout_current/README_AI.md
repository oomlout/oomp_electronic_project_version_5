<!-- oomp:reference:start -->
# sparkfun samd21 pro breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_samd21_dev_breakout_sparkfun_samd21_pro_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_samd21_dev_breakout_sparkfun_samd21_pro_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `59108a6dfc405a50de8c276f156086aa2aa851d98aa9e5aec64a338e45849dee`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_samd21_sparkfun` · proposed · machine · 212 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_samd21_dev_breakout_sparkfun_samd21_pro_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP9](oomp_normalized/presentation/functional_blocks.html#B24) | Battery leads | GND to U1. VBAT to U1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B25) | VIN input | GND to U1. VIN to U1. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B26) | Debug and GPIO | SWCLK and SWDIO share JP6. PA13, PB22 and PB23 reach U4. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B27) | Arduino host | D0 and D1 are RXI and TXO. SPI_MISO, SPI_MOSI, SPI_SCK, SDA and SCL connect to U4. Check VIN and VUSB. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B28) | SWD debug | SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe. |
<!-- catalogue-blocks:end -->
