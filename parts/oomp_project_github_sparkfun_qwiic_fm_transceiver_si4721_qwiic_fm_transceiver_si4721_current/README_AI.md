<!-- oomp:reference:start -->
# Qwiic FM Transceiver Si4721

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_fm_transceiver_si4721_qwiic_fm_transceiver_si4721_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_fm_transceiver_si4721_qwiic_fm_transceiver_si4721_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6aac4ef5094fac046b78163d7887e234f6636575a34a3e71f4f49b645ff830de`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_fm_sparkfun` · proposed · machine · 110 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_fm_transceiver_si4721_qwiic_fm_transceiver_si4721_current/functional_blocks.html

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- L2 — The design specifies a 2.5k ferrite. The 600 ohm match conflicts.
- L3 — The design specifies a 2.5k ferrite. The 600 ohm match conflicts.
<!-- catalogue-blocks:end -->
