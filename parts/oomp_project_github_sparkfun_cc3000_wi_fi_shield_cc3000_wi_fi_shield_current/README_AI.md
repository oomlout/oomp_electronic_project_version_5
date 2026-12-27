<!-- oomp:reference:start -->
# CC3000 Wi Fi Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_cc3000_wi_fi_shield_cc3000_wi_fi_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_cc3000_wi_fi_shield_cc3000_wi_fi_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ad3b04a8a33fb0876fd878107b65fd237067a47763efd4a258447379badce621`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_wifi_sparkfun` · proposed · machine · 186 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_cc3000_wi_fi_shield_cc3000_wi_fi_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B15) | Serial access | GND to U2. WIFI_RX to U5. WIFI_TX to U5. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B16) | Supply rails | 3.3V to U1. 5V to U1. GND to U2. VIN to U2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B17) | Radio control | EN_5V and INT_3.3V share the row with digital host pins. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B18) | Shield buses | SCK, MOSI and MISO share JP4. SDA and SCL parallel U2. SD_CS and CS are separate. |
| [U2](oomp_normalized/presentation/functional_blocks.html#B19) | Arduino host | SDA and SCL reach JP3. MISO_3.3V, MOSI_5V and SCK_5V also reach JP4. Check enable and interrupt. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B20) | AVR programming | MISO_3.3V, MOSI_5V and SCK_5V alongside RESET, 5V and GND. |
<!-- catalogue-blocks:end -->
