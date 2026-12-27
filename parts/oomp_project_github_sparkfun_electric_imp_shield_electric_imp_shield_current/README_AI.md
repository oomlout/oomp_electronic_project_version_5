<!-- oomp:reference:start -->
# electric imp shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_electric_imp_shield_electric_imp_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_electric_imp_shield_electric_imp_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e5f51a7a7f8d8def84f229731320b536bd986167889374cd3b73ff5bf546c63e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_shield_uart_sparkfun` · proposed · machine · 142 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_electric_imp_shield_electric_imp_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B11) | Arduino radio I/O | D0 to D13 provide digital and serial routing alongside A0 to A5, reset and supply rails. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | I²C access | SCL/SDA reach the Arduino. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Host breakout | Two contacts parallel positions 7 and 8 of JP3. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Power and control | 3.3V-A, 5V, VIN and reset reach the host. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B17) | Digital and serial | D0 and D1 can route RX and TX through SJ1/2 alongside D2–7. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B18) | Module contacts | PIN5 and PIN7 reach serial translators. CD and other module contacts share the row. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B19) | Arduino bus row | SCL/SDA and D8–13. D8 and D9 can reach RX and TX through SJ1/2. |
<!-- catalogue-blocks:end -->
