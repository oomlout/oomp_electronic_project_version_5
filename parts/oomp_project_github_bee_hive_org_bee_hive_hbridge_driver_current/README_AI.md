<!-- oomp:reference:start -->
# hbridge_driver

[Definition](../../config/part_details/oomp_project_github_bee_hive_org_bee_hive_hbridge_driver_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_bee_hive_org_bee_hive_hbridge_driver_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b10ee487dff1f408806f5a8257fc41896b2634b86c3ea99191a731015d7c63d2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_drive_mosfet` · proposed · proposal · 80 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

The external load and switching timing are unknown. Review legacy zone fills and translated settings before reuse. The Q3 and Q4 symbols use IRLZ44N with IRFZ24NPBF values. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_bee_hive_org_bee_hive_hbridge_driver_current/functional_blocks.html
<!-- catalogue-blocks:end -->
