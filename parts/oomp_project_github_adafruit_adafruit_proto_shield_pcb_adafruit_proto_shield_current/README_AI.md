<!-- oomp:reference:start -->
# Adafruit Proto Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_proto_shield_pcb_adafruit_proto_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_proto_shield_pcb_adafruit_proto_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a7ca68120201a6792a956547597ef26c4d13766f279acabc34ef52de2f2e6735`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_prototype_shield_adafruit` · proposed · machine · 128 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proto_shield_pcb_adafruit_proto_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [M1](oomp_normalized/presentation/functional_blocks.html#B3) | Arduino prototyping rows | Analog and digital positions fan out to prototyping contacts alongside power and ground. |
| [U$1](oomp_normalized/presentation/functional_blocks.html#B21) | Digital I/O | Host digital row. Check individual D pins against M1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B22) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B23) | Power and control | Host rails, reset and the reserved contact reach M1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B24) | Digital I/O | Host digital row. Check individual D pins against M1. |
<!-- catalogue-blocks:end -->
