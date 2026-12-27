<!-- oomp:reference:start -->
# Adafruit Relay Feather Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_relay_feather_wing_pcbs_adafruit_relay_feather_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_relay_feather_wing_pcbs_adafruit_relay_feather_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4c98659f0e23475ba7fd033fd0b482af88f5849ce3f4b726ac736093a1254ed2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_drive_relay_adafruit` · proposed · machine · 89 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_relay_feather_wing_pcbs_adafruit_relay_feather_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B3) | Feather bus | SCL, SDA and GPIO contacts share MS1 alongside EN and USB. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Feather I/O | SPI, RX, TX and analog contacts pass directly to MS1 along with reset and power. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Relay control | R1 feeds Q1 base from this contact. R2 returns it to GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B6) | Battery tap | VBAT passes directly to MS1. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B7) | Feather host | Power feeds relay and SW1 reaches reset. Bus pins pass through JP1 and JP4. |
<!-- catalogue-blocks:end -->
