<!-- oomp:reference:start -->
# AirSeneor

[Definition](../../config/part_details/oomp_project_github_wangyeee_open_hardware_air_seneor_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_wangyeee_open_hardware_air_seneor_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `bc4419a0a082312c2ed919ac5efdb644d267ae91b1adc04100bce4a6cc2ae770`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_environmental_atmospheric_pressure` · proposed · proposal · 179 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify the MS4525DO pressure range and port configuration. The sensor names alone do not establish calibration. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_wangyeee_open_hardware_air_seneor_current/functional_blocks.html
<!-- catalogue-blocks:end -->
