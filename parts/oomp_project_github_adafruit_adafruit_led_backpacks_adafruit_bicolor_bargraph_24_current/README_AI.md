<!-- oomp:reference:start -->
# Adafruit bicolor bargraph 24

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_bicolor_bargraph_24_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_bicolor_bargraph_24_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3710d21352a922534cb21d68025c1c536835d256656ef17401666bf346d8b598`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_adafruit` · proposed · machine · 74 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_bicolor_bargraph_24_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CN1](oomp_normalized/presentation/functional_blocks.html#B6) | I²C display | SCL and SDA reach the HT16K33 with 10k pulls to VDD. Pins 3 and 4 carry GND and VDD. |
<!-- catalogue-blocks:end -->
