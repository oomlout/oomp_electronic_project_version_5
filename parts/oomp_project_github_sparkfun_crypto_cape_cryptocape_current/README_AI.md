<!-- oomp:reference:start -->
# cryptocape

[Definition](../../config/part_details/oomp_project_github_sparkfun_crypto_cape_cryptocape_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_crypto_cape_cryptocape_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e613c6dcb4ddee05914291d57bb2aae16fe0f11ff41ba43c1d9fd214c12c1248`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_security_sparkfun` · proposed · machine · 289 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_crypto_cape_cryptocape_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP14](oomp_normalized/presentation/functional_blocks.html#B16) | RTC outputs | RTC1 provides 32KHZ and SQW contacts. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B17) | Write protect | A shunt can ground the U3 write protect pin. Check fitted state. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B18) | I2C2 access | I2C2_SCL to AES1. I2C2_SDA to AES1. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B19) | Host serial | D0 and D1 reach the host. Check both JP3 and JP4 before expecting a UART connection through to U2. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B20) | Analog access | A0 to U2. A1 to U2. A2 to U2. A3 to U2. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B21) | GPIO access | D2 to D10 connect to U2 alongside 3.3V and GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B22) | UART links | One data line per shunt. D0 and D1 are separate from the primed U2 nets unless linked. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B23) | UART links | One data line per shunt. D0 and D1 are separate from the primed U2 nets unless linked. |
| [U$2](oomp_normalized/presentation/functional_blocks.html#B24) | BeagleBone cape | I2C2_SCL and I2C2_SDA reach RTC1. D0 and D1 depend on JP3 and JP4 links to U2. Check SYS_RESET. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B25) | AVR programming | MISO, MOSI, SCK and AT328P_RST go to U2. Verify target 3.3V and GND. |
<!-- catalogue-blocks:end -->
