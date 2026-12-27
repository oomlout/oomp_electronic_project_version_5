<!-- oomp:reference:start -->
# Proto Screwshield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_proto_screwshield_pcb_proto_screwshield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_proto_screwshield_pcb_proto_screwshield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `904cb94d38d685c5104397ec1aa049518c974ca222561bbe50e5a1848de7dac7`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_prototype_shield_adafruit` · proposed · machine · 109 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proto_screwshield_pcb_proto_screwshield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$1](oomp_normalized/presentation/functional_blocks.html#B3) | Arduino prototyping rows | Analog and digital positions fan out to prototyping contacts alongside power and ground. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B4) | LED contact | LED0 anode reaches JP9. |
| [W0](oomp_normalized/presentation/functional_blocks.html#B5) | Host breakout | Four auxiliary contacts map individually to CN1. |
| [X0](oomp_normalized/presentation/functional_blocks.html#B6) | Host breakout | Four auxiliary contacts map individually to CN1. |
| [Y0](oomp_normalized/presentation/functional_blocks.html#B7) | Host breakout | Four auxiliary contacts map individually to CN1. |
| [Z0](oomp_normalized/presentation/functional_blocks.html#B8) | Host breakout | Four auxiliary contacts map individually to CN1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Host breakout | The host lines run to the 3.5 mm rows. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B10) | Power and control | 3V, VCC, VIN and RESET reach the power row. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | Host breakout | The host lines run to the 3.5 mm rows. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | Host breakout | The host lines run to the 3.5 mm rows. |
<!-- catalogue-blocks:end -->
