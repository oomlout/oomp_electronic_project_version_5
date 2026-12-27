<!-- oomp:reference:start -->
# Adafruit HT16 K33 breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_ht16_k33_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_ht16_k33_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `fe2034f15d0e834c2fd72a47f22a9d4ce6312eefe3b37d5202847b844af9ef90`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_adafruit` · proposed · machine · 76 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_ht16_k33_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | I²C and matrix rows | SCL, SDA and VDD reach U2. ANOD3–10 and A0–2 expose rows 3–10 and 2–0. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Matrix outputs | Pins 2–9 expose CATH0–7 from COM0–7. Pins 10–14 expose ANOD15–11. Pin 1 is ground. |
<!-- catalogue-blocks:end -->
