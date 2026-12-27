<!-- oomp:reference:start -->
# Raspberry Pi Pico 2040

[Definition](../../config/part_details/oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `63160fa964ca0003754dc2973b95e98178ac06b1292476c2397bf1cdb21f8f65`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_rp2040_hanqaqa` · proposed · machine · 227 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B19) | Pico low GPIO | GPIO0 through GPIO15 reach U2 interleaved with ground contacts. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B20) | Pico ADC and GPIO | GPIO16 through GPIO22 and GPIO26 through GPIO29 reach U2. Verify ADC0 to ADC3 loading and VBUS, VCC and 3.3V. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B21) | SWD debug | SWCLK and SWD join U2 and J6. Ground is the third contact. |
<!-- catalogue-blocks:end -->
