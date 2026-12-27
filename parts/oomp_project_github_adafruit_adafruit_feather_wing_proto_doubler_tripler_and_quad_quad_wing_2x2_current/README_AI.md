<!-- oomp:reference:start -->
# Quad Wing 2x2

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_feather_wing_proto_doubler_tripler_and_quad_quad_wing_2x2_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_feather_wing_proto_doubler_tripler_and_quad_quad_wing_2x2_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `466c8adda6f9e53319779ddc9072e86eb62d7d94e0dfb90c814871abf8b5124b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_adafruit` · proposed · machine · 224 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_wing_proto_doubler_tripler_and_quad_quad_wing_2x2_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B1) | Shared Feather rows | Matching Feather positions share digital I/O, serial buses, battery and supply rails. |
| [MS2](oomp_normalized/presentation/functional_blocks.html#B2) | Shared Feather rows | Matching Feather positions share digital I/O, serial buses, battery and supply rails. |
| [MS3](oomp_normalized/presentation/functional_blocks.html#B3) | Shared Feather rows | Matching Feather positions share digital I/O, serial buses, battery and supply rails. |
| [MS4](oomp_normalized/presentation/functional_blocks.html#B4) | Shared Feather rows | Matching Feather positions share digital I/O, serial buses, battery and supply rails. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B6) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B8) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B11) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B12) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
<!-- catalogue-blocks:end -->
