<!-- oomp:reference:start -->
# Adafruit TLC5947

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_tlc5947_pcb_adafruit_tlc5947_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_tlc5947_pcb_adafruit_tlc5947_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6d53542f7f2d6c710345452f51696b275766d433b8a15cf39da2e0a0a9d7ca95`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_led_driver_adafruit` · proposed · machine · 115 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tlc5947_pcb_adafruit_tlc5947_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B4) | LED channels 0–2 | IC1 OUT0 to OUT2 alternate with three contacts on the +24V net. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B5) | LED channels 3–5 | IC1 OUT3 to OUT5 alternate with three contacts on the +24V net. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B6) | LED channels 6–8 | IC1 OUT6 to OUT8 alternate with three contacts on the +24V net. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | LED channels 9–11 | IC1 OUT9 to OUT11 alternate with three contacts on the +24V net. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B8) | LED channels 12–14 | IC1 OUT12 to OUT14 alternate with three contacts on the +24V net. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B9) | LED channels 15–17 | IC1 OUT15 to OUT17 alternate with three contacts on the +24V net. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B10) | LED channels 18–20 | IC1 OUT18 to OUT20 alternate with three contacts on the +24V net. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B11) | LED channels 21–23 | IC1 OUT21 to OUT23 alternate with three contacts on the +24V net. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | Shift data input | SIN reaches IC1 with SCLK, XLAT and BLANK. The row includes +24V and GND. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B13) | Shift data output | SOUT reaches IC1 with SCLK, XLAT and BLANK. The row includes +24V and GND. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B14) | Logic supply | VCC reaches IC2 output and IC1 logic supply. |
<!-- catalogue-blocks:end -->
