<!-- oomp:reference:start -->
# STM32F103 Bluepill

[Definition](../../config/part_details/oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ef2f3de3455b2cf6b0ccf5ed027c73cc582e1f4bb87e120acb760c6145977d97`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_stm32_hanqaqa` · proposed · machine · 160 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | Bluepill USB and I/O | USB_D+ and USB_D- share J1. PA8 to PA10, PA15 and selected PB lines reach U2 beside 3.3V and 5V. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B13) | Bluepill reset and I/O | NRST, PA0 to PA7, selected PB pins and PC13 to PC15 reach U2. Check oscillator loading and VBAT. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B14) | SWD debug | SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe. |
<!-- catalogue-blocks:end -->
