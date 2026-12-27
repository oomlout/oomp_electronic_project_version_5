<!-- oomp:reference:start -->
# gyrator eq

[Definition](../../config/part_details/oomp_project_github_sparkfun_proto_pedal_gyrator_eq_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_proto_pedal_gyrator_eq_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5e6cc7740e2e38b48cca09842f53679f88e704c8fb37530bddad20d1e2ff3c63`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_equalizer_sparkfun` · proposed · machine · 69 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_proto_pedal_gyrator_eq_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B4) | Audio input | J1 couples through C2 to Q1 gate. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B5) | Audio output | C3 couples the output after R6 to J2. |
<!-- catalogue-blocks:end -->
