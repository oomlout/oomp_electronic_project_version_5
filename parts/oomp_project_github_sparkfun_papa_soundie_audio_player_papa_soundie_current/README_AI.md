<!-- oomp:reference:start -->
# Papa Soundie

[Definition](../../config/part_details/oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b746aaa9562eb3a160db960a5bbdf1344d22e07e63c0baf2db138ff939d9a054`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 241 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J12](oomp_normalized/presentation/functional_blocks.html#B42) | AVR reset | Single RST pin reaches U1 and S1. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B43) | Decoder USB | USBN and USBP route directly to VS1000D U2 without power pins. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B44) | Decoder UART | VS_RX and VS_TX access U2 separately from U1 serial. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B45) | Stereo output | L_AC and R_AC share J1 after R6/C9 and R7/C10 from U2. The source describes amplified loads. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B46) | Regulated rail | U3 VCC and ground supply U1 and the card. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B47) | ADC breakout | Access A0 and A1 on U1. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B48) | RAW supply | RAW feeds U3 and U2 with ground return. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B49) | I2C breakout | SDA/SCL labelled on U1 PC4/5 with VCC and ground. No onboard I2C peripheral. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B50) | Controller SPI | Expose U1 MOSI, MISO, SCK, D9 and D10 separately from U2 storage buses. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B51) | Serial programming | RXI/TXO reach U1. DTR reaches RST via C8. RAW supplies U3 and U2. |
<!-- catalogue-blocks:end -->
