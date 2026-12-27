<!-- oomp:reference:start -->
# ESP32S3

[Definition](../../config/part_details/oomp_project_github_hanqaqa_easyduino_esp32s3_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_hanqaqa_easyduino_esp32s3_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `933e02f88c326e69afa4d13fa50beed2170495428de00b191609f7a8b6d92ad0`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_esp32_hanqaqa` · proposed · machine · 211 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_hanqaqa_easyduino_esp32s3_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B21) | DevKitC expansion | GPIO43 and GPIO44 share U3 serial. USB2 shares J2. GPIO0 and EN reach boot and reset circuitry. Verify VBUS. |
<!-- catalogue-blocks:end -->
