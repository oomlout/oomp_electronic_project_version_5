<!-- oomp:reference:start -->
# Pioneer Kit Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5684880099073a0efa36044a7e33a44c213cbdf4bb23e1b04e029f0fc460afdf`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_sparkfun` · proposed · machine · 199 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B7) | Arduino shield | U2 connects host SPI to U1 via U3, UART to JP8 and I2C via U4 to J2. Analog, GPIO, reset and supplies reach JP4-7. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B8) | Analog row | A0 through A5 pass directly to U2. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | Digital and UART | D2-7 and RX/TX meet U2. S1 grounds D7. TX reaches JP8 via U3. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B10) | Host power | U2 VIN, IOREF, 5V, 3.3V, reset and returns plus an NC label. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B11) | SPI and I2C | U2 card lines include CS, CD, MOSI, MISO and SCK. SCL/SDA reach U4. Also exposes AREF, ground and D9 at S2. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B13) | XBee socket rows | DIN takes TX_LV from U3. DOUT reaches host RX. DIO5 drives LED2 and U5 supplies VCC. |
<!-- catalogue-blocks:end -->
