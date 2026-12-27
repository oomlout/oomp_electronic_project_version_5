<!-- oomp:reference:start -->
# ESP32

[Definition](../../config/part_details/oomp_project_github_hanqaqa_easyduino_esp32_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_hanqaqa_easyduino_esp32_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `0a93568e6ad0f5d713e319fa3bef144e21762a6361f49e5d57ea461282a36fd9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_hanqaqa` · proposed · machine · 178 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_hanqaqa_easyduino_esp32_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U4](oomp_normalized/presentation/functional_blocks.html#B12) | DevKitC access | Access U2 GPIO and EN, including boot GPIO0, UART GPIO1/3 shared with U1 and supply rails. Six SD-labelled pins stay open. |
<!-- catalogue-blocks:end -->
