<!-- oomp:reference:start -->
# Double Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_feather_wing_proto_doubler_tripler_and_quad_double_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_feather_wing_proto_doubler_tripler_and_quad_double_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2b066ccb546b01721cc678c4c64ba9a9d37e3747d87a8e691d08d3082359f7a6`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_adafruit` · proposed · machine · 112 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_wing_proto_doubler_tripler_and_quad_double_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B1) | Shared Feather rows | Matching Feather positions share digital I/O, serial buses, battery and supply rails. |
| [MS2](oomp_normalized/presentation/functional_blocks.html#B2) | Shared Feather rows | Matching Feather positions share digital I/O, serial buses, battery and supply rails. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B4) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B6) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
<!-- catalogue-blocks:end -->
