<!-- oomp:reference:start -->
# Adafruit Music Maker MP3 Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_music_maker_mp3_shield_pcb_adafruit_music_maker_mp3_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_music_maker_mp3_shield_pcb_adafruit_music_maker_mp3_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `9586af854ff8c0192bf4c78c44069ba4f96e2563ddc8661d69e863b6dcbb6fdb`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_adafruit` · partial · machine · 344 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

U4 specifies TS2012 on an AUDIOAMP_TPA2012D2 symbol. Confirm the fitted WQFN20 variant and pinout.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_music_maker_mp3_shield_pcb_adafruit_music_maker_mp3_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$41](oomp_normalized/presentation/functional_blocks.html#B38) | Arduino shield | ICSP data and clock use SJ2 to SJ4. D11 to D13 use SJ5 to SJ7. Reset goes to SW2. SCL and SDA only pass through. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B40) | Digital extension | D11 to D13 can drive the SPI path via SJ5 to SJ7. SCL and SDA are pass-through contacts only. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B41) | Request and select | DREQ comes from U1. SDCS_5V reaches CN1 through U5. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B42) | Codec control | RX_5V feeds D1 and TX comes from U1. Select and reset use U5. SD_DETECT reaches CN1. SHUTDOWN reaches U4. |
| [MP3GPIO0](oomp_normalized/presentation/functional_blocks.html#B43) | Codec GPIO | GPIO1 through GPIO7 reach U1 and 100k pulls to GND. The opposite row carries 3.3V. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B44) | Codec inputs | MICN, MICP and LINE2 reach U1 and shunt capacitors C23 to C25. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B45) | Analog extension | A0 to A5 pass through from the shield. A4/SDA and A5/SCL have no local I²C target. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B46) | D0 to D7 | SJ8 to SJ11 can link D7, D6, D4 and D3 to CS, XDCS, SDCS and DREQ. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B47) | Arduino rails | Host VIN, +5V, 3V, IOREF, grounds, reset and reserved contact. U2 draws from +5V. |
<!-- catalogue-blocks:end -->
