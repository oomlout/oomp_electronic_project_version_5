<!-- oomp:reference:start -->
# Adafruit EMC2101

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_emc2101_pcb_adafruit_emc2101_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_emc2101_pcb_adafruit_emc2101_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6953dc30397b565e87c4af165a94488a0d9a5ce0b4100d2b956b443c133e0e1f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_drive_fan_adafruit` · proposed · machine · 57 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_emc2101_pcb_adafruit_emc2101_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Fan controller | SCL and SDA reach X1. Pin 6 shares ALERT/TACH with JP2. VCC feeds U2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | Fan and diode | DP and DN reach X1 sense pins. FAN and ALERT/TACH have optional bias paths via SJ1 and SJ2. |
<!-- catalogue-blocks:end -->
