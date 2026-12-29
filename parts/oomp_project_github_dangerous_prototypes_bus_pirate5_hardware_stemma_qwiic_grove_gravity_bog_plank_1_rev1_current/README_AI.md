<!-- oomp:reference:start -->
# Bus Pirate multi-bus adapter 1 REV1

[Definition](../../config/part_details/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_stemma_qwiic_grove_gravity_bog_plank_1_rev1_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_stemma_qwiic_grove_gravity_bog_plank_1_rev1_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3d288ccf41dcbf1bca7c464e00f61308b6cc5731e37bc36981b0e685e9d37d26`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_adapter_i2c` · proposed · proposal · 73 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

VOUT is a shared rail. Verify its voltage at the host before connecting a peripheral. MP marks grounded attachment tabs.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_stemma_qwiic_grove_gravity_bog_plank_1_rev1_current/functional_blocks.html
<!-- catalogue-blocks:end -->
