<!-- oomp:reference:start -->
# mini-motor-controller

[Definition](../../config/part_details/oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `cffa6f777985f30c69f0cdaee22fc9c0a44c65b16bd55663d3be460c10173604`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_drive_stepper` · proposed · proposal · 127 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify the sense resistance, current setting, mode straps and connector orientation against the selected motor. No motor tests were run.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/functional_blocks.html
<!-- catalogue-blocks:end -->
