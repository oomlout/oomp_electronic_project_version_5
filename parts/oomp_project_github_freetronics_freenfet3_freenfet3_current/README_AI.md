<!-- oomp:reference:start -->
# FREENFET3

[Definition](../../config/part_details/oomp_project_github_freetronics_freenfet3_freenfet3_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_freetronics_freenfet3_freenfet3_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4445b6382e9f4660bb7489aa8bc6908fef0c1bc59cb35caa343857664a14e23c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_drive_mosfet` · proposed · proposal · 58 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

The D1, D2 and D3 labels denote drain contacts. Verify pinout and external load protection.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_freetronics_freenfet3_freenfet3_current/functional_blocks.html
<!-- catalogue-blocks:end -->
