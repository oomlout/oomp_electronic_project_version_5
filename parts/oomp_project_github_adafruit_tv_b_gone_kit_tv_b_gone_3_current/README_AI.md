<!-- oomp:reference:start -->
# TV-B-Gone 3

[Definition](../../config/part_details/oomp_project_github_adafruit_tv_b_gone_kit_tv_b_gone_3_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_tv_b_gone_kit_tv_b_gone_3_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3ae054f8be9cbc2f9cfdb7a19bbd9a85dbd76e7118d3977597dd220aed04072b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_remote_control_infrared_adafruit` · partial · machine · 69 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

missing pad -0.1 | split or absent net GND at -0.1 | terminal difference GND [('-0', '1'), ('HYPHEN0', '1')] | Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | PCB electrical contacts without schematic membership | Binary Eagle. Verify HYPHEN0 and -0 ground references and original terminal sets.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_tv_b_gone_kit_tv_b_gone_3_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [HYPHEN0](oomp_normalized/presentation/functional_blocks.html#B6) | Ground access | Connect the common return · Exposes GND |
| [+0](oomp_normalized/presentation/functional_blocks.html#B7) | Power rails | Exposes VCC |
| [-0](oomp_normalized/presentation/functional_blocks.html#B8) | Ground access | Connect the common return · Exposes GND |
<!-- catalogue-blocks:end -->
