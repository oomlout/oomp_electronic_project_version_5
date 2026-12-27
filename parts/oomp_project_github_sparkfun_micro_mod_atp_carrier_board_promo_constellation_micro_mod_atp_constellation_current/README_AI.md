<!-- oomp:reference:start -->
# Micro Mod ATP Constellation

[Definition](../../config/part_details/oomp_project_github_sparkfun_micro_mod_atp_carrier_board_promo_constellation_micro_mod_atp_constellation_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_micro_mod_atp_carrier_board_promo_constellation_micro_mod_atp_constellation_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d4f3197c0a047adda4d5c7017ee65efe1ee4b78296d10ac848084f2dab4ee8a9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_carrier_micromod_sparkfun` · proposed · machine · 294 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_atp_carrier_board_promo_constellation_micro_mod_atp_constellation_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B20) | Supply and reset | VIN, 3.3V, reset and GND are duplicated on both rows. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B21) | Supply and reset | VIN, 3.3V, reset and GND are duplicated on both rows. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B22) | USB host | USBHOST_N and USBHOST_P reach the processor. Check D4 and host power. |
| [J22](oomp_normalized/presentation/functional_blocks.html#B23) | SPI control | SCK and CS only. Data contacts are on J12 and J13. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B24) | SPI and SD | SPI1 shares DAT0 to DAT3. CIPO and COPI need primary SCK and CS from J22. |
| [J15](oomp_normalized/presentation/functional_blocks.html#B25) | Analog and I/O | A0 and A1 accompany G0, G1, PWM0, PWM1 and G9/G10 differential ADC labels. |
| [J18](oomp_normalized/presentation/functional_blocks.html#B26) | GPIO access | G2 through G8 and G11 reach the processor socket. |
| [J23](oomp_normalized/presentation/functional_blocks.html#B27) | Audio and TX | I2S_CLK, SDI, SDO and WS join MCLK. TX1, RTS1 and CTS1 lack RX1 on this row. |
| [J26](oomp_normalized/presentation/functional_blocks.html#B28) | CAN logic and RX | CAN_RXI and CAN_TXO require a transceiver. RX1 and RX2 are receive lines only. D0 and D1 are separate. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B29) | Analog and I/O | A0 and A1 accompany G0, G1, PWM0, PWM1 and G9/G10 differential ADC labels. |
| [J17](oomp_normalized/presentation/functional_blocks.html#B30) | GPIO access | G2 through G8 and G11 reach the processor socket. |
| [J24](oomp_normalized/presentation/functional_blocks.html#B31) | Audio and TX | I2S_CLK, SDI, SDO and WS join MCLK. TX1, RTS1 and CTS1 lack RX1 on this row. |
| [J25](oomp_normalized/presentation/functional_blocks.html#B32) | CAN logic and RX | CAN_RXI and CAN_TXO require a transceiver. RX1 and RX2 are receive lines only. D0 and D1 are separate. |
| [J21](oomp_normalized/presentation/functional_blocks.html#B33) | Secondary I2C | SCL1 and SDA1 share both rows with 3.3V and GND. |
| [J16](oomp_normalized/presentation/functional_blocks.html#B34) | Secondary I2C | SCL1 and SDA1 share both rows with 3.3V and GND. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B35) | Primary I2C | SCL and SDA accompany I2C_INT, 3.3V and GND. The rows parallel one another. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B36) | Primary I2C | SCL and SDA accompany I2C_INT, 3.3V and GND. The rows parallel one another. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B37) | SPI and SD | Both SPI groups reach this row. DAT0 through DAT3 share contacts. Check processor mode. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B38) | SWD debug | SWDCK and SWDIO reach the MicroMod processor with reset, 3.3V and ground. |
<!-- catalogue-blocks:end -->
