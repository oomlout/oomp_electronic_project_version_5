<!-- oomp:reference:start -->
# ProtoShieldBasic

[Definition](../../config/part_details/oomp_project_github_freetronics_proto_shield_basic_proto_shield_basic_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_freetronics_proto_shield_basic_proto_shield_basic_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `702b3fb9366b3a5a6d3ef9a1e9295e7a3e10643e84fcad3f9c77aa1c9c331554`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_prototyping` · proposed · proposal · 126 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

MISO, SCK and MOSI are separately named from D11 to D13. Check external connections.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_freetronics_proto_shield_basic_proto_shield_basic_current/functional_blocks.html
<!-- catalogue-blocks:end -->
