<!-- oomp:reference:start -->
# Adafruit VS1053 Headphone Feather Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_headphone_feather_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_headphone_feather_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `01ef06f0e8968259497982d8d30eb90a318c9f256baf15eedb15a1f9edc21a48`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_shield_spi_adafruit` · proposed · machine · 186 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_headphone_feather_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B19) | Feather codec and card bus | MISO, MOSI and SCLK accompany MP3CS, XDCS, SD_CS and the DREQ handshake. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Codec control | DREQ, MP3CS, XDCS and SD_CS control the codec and card. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B21) | SPI and control | SCLK, MOSI and MISO serve the codec and card. MP3_RX is a separate receive line. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B22) | Control contacts | MP3RST reaches U1 and RST0. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B23) | Stereo outputs | JP2 carries R_OUT and JP4 carries L_OUT, each with AGND. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B24) | Stereo outputs | JP2 carries R_OUT and JP4 carries L_OUT, each with AGND. |
<!-- catalogue-blocks:end -->
