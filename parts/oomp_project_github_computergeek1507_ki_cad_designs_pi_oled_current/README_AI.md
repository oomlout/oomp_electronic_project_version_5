<!-- oomp:reference:start -->
# PiOled

[Definition](../../config/part_details/oomp_project_github_computergeek1507_ki_cad_designs_pi_oled_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_computergeek1507_ki_cad_designs_pi_oled_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4daad9ac2490793fb7d6a47ae8b92238bedf5674596177e22f317fe3d0b33a3e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_adapter_display` · proposed · proposal · 61 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Check JP1 and JP2 against the display pin order. The original uses distinct +3.3VP and +3V3 names.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_computergeek1507_ki_cad_designs_pi_oled_current/functional_blocks.html
<!-- catalogue-blocks:end -->
