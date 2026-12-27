<!-- oomp:reference:start -->
# Adafruit MAX98306

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_max98306_class_d_amp_pcb_adafruit_max98306_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_max98306_class_d_amp_pcb_adafruit_max98306_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c2def5d3e110d28225994c6f0b2cad7aa1ce43b53d2ed13896cbb739688f3f4a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_adafruit` · proposed · machine · 56 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_max98306_class_d_amp_pcb_adafruit_max98306_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Gain straps | Even pads reach GAIN1. Pins 1 and 5 use 100k to VDD and GND. Pins 3 and 7 are direct. Shunts unknown. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B3) | Stereo inputs and gain | IN_LEFT± and IN_RIGHT± couple via C2–5. GAIN2 reaches GAIN1 via R1. SHUTDOWN pulls to VDD. |
<!-- catalogue-blocks:end -->
