<!-- oomp:reference:start -->
# Danger Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_danger_shield_danger_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_danger_shield_danger_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c32ea3f1b1fe5371f6b53c68494dff4b488f74519ae415dcb472f7bbf842df62`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_shield_sparkfun` · proposed · machine · 119 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_danger_shield_danger_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Serial cascade | U2 QH* feeds SERIAL_OUT. LATCH and CLOCK share U2 inputs. Pin 1 takes VCC. |
| [U1](oomp_normalized/presentation/functional_blocks.html#B10) | Shield host | A0 to A4 read controls and sensors. D3 feeds SG1. D4, D7 and D8 feed U2. D10 to D12 take buttons. |
<!-- catalogue-blocks:end -->
