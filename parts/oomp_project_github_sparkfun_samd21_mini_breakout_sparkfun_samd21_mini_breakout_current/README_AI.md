<!-- oomp:reference:start -->
# sparkfun samd21 mini breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_samd21_mini_breakout_sparkfun_samd21_mini_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_samd21_mini_breakout_sparkfun_samd21_mini_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `00cc46f4d44534dc3e3060ec0e4ff4e29b3caaea8b27132d20b1f1c27e9dbd09`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_samd21_sparkfun` · proposed · machine · 160 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_samd21_mini_breakout_sparkfun_samd21_mini_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B15) | I2C pair | SCL and SDA reach U1. Check external pull-ups and return. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B16) | SAMD serial I/O | D0/RXI and D1/TXO reach U1 alongside D2 to D9 and reset. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B17) | SAMD SPI and ADC | D10 to D13 are labelled SS, MOSI, MISO and SCK. A0 through A3 and AREF also reach U1. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B18) | SWD debug | SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe. |
<!-- catalogue-blocks:end -->
