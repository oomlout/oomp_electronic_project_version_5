<!-- oomp:reference:start -->
# Level-Shifter-4_v11

[Definition](../../config/part_details/oomp_project_github_watterott_level_shifter_level_shifter_4_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_watterott_level_shifter_level_shifter_4_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `54b4bd30366f4cef73fc8a18b036f1851a4554adcb8b5780769432d555431499`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_level_translation` · proposed · proposal · 40 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Each three-pin bank carries two signals and a rail. Check the common ground connection externally.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_level_shifter_level_shifter_4_current/functional_blocks.html
<!-- catalogue-blocks:end -->
