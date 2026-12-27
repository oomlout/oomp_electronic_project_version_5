<!-- oomp:reference:start -->
# CAP1203

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_capacitive_touch_slider_cap1203_cap1203_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_capacitive_touch_slider_cap1203_cap1203_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `1f47bede91b6d1694ea413a5f4f81d2ead7562284b206235d51c59ac8c12ab59`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_touch_sparkfun` · proposed · machine · 52 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_capacitive_touch_slider_cap1203_cap1203_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B2) | Touch bus | SCL and SDA reach U2 and both Qwiic sockets. INT is also exposed. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B8) | Electrodes | CS1 through CS3 reach U2 without a chip-select bus. |
<!-- catalogue-blocks:end -->
