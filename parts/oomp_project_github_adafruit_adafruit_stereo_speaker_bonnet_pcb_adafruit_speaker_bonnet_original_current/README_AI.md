<!-- oomp:reference:start -->
# Adafruit Speaker Bonnet Original

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_stereo_speaker_bonnet_pcb_adafruit_speaker_bonnet_original_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_stereo_speaker_bonnet_pcb_adafruit_speaker_bonnet_original_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d940405a42358f9981cfd2b636a30b3412c0f41a4e14199ba3ae041ee7749b93`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_amplifier_adafruit` · proposed · machine · 143 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_stereo_speaker_bonnet_pcb_adafruit_speaker_bonnet_original_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B6) | Audio and host | BCLK, LRCLK and DIN share both amplifiers. SPI, RXD, TXD, SCL and SDA pass from RPI1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | 5.0V taps | All assigned contacts share 5.0V. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | 3.3V taps | All assigned contacts share 3.3V. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B9) | GND taps | All assigned contacts share GND. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B10) | Pi interface | BCLK, LRCLK and DIN feed both amplifiers. SPI, UART and I²C also reach CONN1. |
<!-- catalogue-blocks:end -->
