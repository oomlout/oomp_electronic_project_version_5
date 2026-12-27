<!-- oomp:reference:start -->
# Adafruit proto pi plate

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_prototyping_pi_plate_pcb_adafruit_proto_pi_plate_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_prototyping_pi_plate_pcb_adafruit_proto_pi_plate_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `16fecf9e6ddec3c99f7ebd4222d169a4907da9ad7e2a8a8dd3323b92d0f0a462`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_prototype_adafruit` · proposed · machine · 113 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_prototyping_pi_plate_pcb_adafruit_proto_pi_plate_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CN4](oomp_normalized/presentation/functional_blocks.html#B1) | Spare contacts | Four independent paths parallel CN3 without a host assignment. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B2) | Pi serial buses | SDA and SCL parallel J1. RXD and TXD parallel J2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Pi GPIO | GPIO4 and GPIO17 through GPIO25 as assigned on JP1. Check exact pin order. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B4) | Pi SPI | MISO, MOSI, SCLK and both selects parallel J3 with both supply rails. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B5) | SOIC breakout | Each row maps eight separate pins on the isolated U$2 prototype site. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B6) | SOIC breakout | Each row maps eight separate pins on the isolated U$2 prototype site. |
| [U$1](oomp_normalized/presentation/functional_blocks.html#B7) | Pi host | SCL and SDA reach J1. RXD and TXD reach J2. MISO, MOSI, SCLK and both selects reach J3. |
<!-- catalogue-blocks:end -->
