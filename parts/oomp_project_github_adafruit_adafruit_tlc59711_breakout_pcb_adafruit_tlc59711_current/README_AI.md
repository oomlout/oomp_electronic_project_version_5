<!-- oomp:reference:start -->
# adafruit tlc59711

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_tlc59711_breakout_pcb_adafruit_tlc59711_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_tlc59711_breakout_pcb_adafruit_tlc59711_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f6e8e006c88ad0f73c39386f6972ab77792f96dd2d5c0050aa115a3eed78be21`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_led_driver_adafruit` · proposed · machine · 67 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tlc59711_breakout_pcb_adafruit_tlc59711_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | RGB group 0 | Red, green and blue sinks for group 0 alternate with +15V contacts. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | RGB group 1 | Red, green and blue sinks for group 1 alternate with +15V contacts. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B5) | RGB group 3 | Red, green and blue sinks for group 3 alternate with +15V contacts. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B6) | RGB group 2 | Red, green and blue sinks for group 2 alternate with +15V contacts. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Serial input | SCKI and SDTI feed IC1 with both +15V and VCC present. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | Serial output | SCKO and SDTO leave IC1 alongside both power rails. |
<!-- catalogue-blocks:end -->
