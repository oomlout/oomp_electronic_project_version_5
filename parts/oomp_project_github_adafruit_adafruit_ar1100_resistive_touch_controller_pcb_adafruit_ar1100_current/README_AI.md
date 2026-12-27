<!-- oomp:reference:start -->
# Adafruit AR1100

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_ar1100_resistive_touch_controller_pcb_adafruit_ar1100_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_ar1100_resistive_touch_controller_pcb_adafruit_ar1100_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `fde75cb6b0610d6b7563845cb3c7f5cd9ae3cdbbc3f0a2d0d1599c2587c58a33`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_touch_controller_usb_adafruit` · proposed · machine · 60 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ar1100_resistive_touch_controller_pcb_adafruit_ar1100_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CN1](oomp_normalized/presentation/functional_blocks.html#B7) | Touch contacts | X+, X−, Y+ and Y− share IC1 and the flex socket. |
| [CN2](oomp_normalized/presentation/functional_blocks.html#B8) | Serial access | RX and TX reach IC1. +5V feeds D3. |
<!-- catalogue-blocks:end -->
