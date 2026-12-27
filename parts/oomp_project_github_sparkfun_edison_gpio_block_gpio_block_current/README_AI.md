<!-- oomp:reference:start -->
# GPIO Block

[Definition](../../config/part_details/oomp_project_github_sparkfun_edison_gpio_block_gpio_block_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_edison_gpio_block_gpio_block_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7e1407c96b387c880d44ebfcb31d711ad7dd26bd346d561fe48b8d92c47345d9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_level_translation_sparkfun` · proposed · machine · 205 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_gpio_block_gpio_block_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | UART and PWM row | U4 translates UART1 TX/RX and RTS/CTS plus PWM0-3 labelled lines. Reference selected by SJ1. 1.8V and 3.3V exposed. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | GPIO row | U1 translates GP14/15 and GP44-49 at the SJ1 reference. Includes VSYS and ground. |
| [U3](oomp_normalized/presentation/functional_blocks.html#B6) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. U1 and U4 translate GP and UART1 contacts. |
<!-- catalogue-blocks:end -->
