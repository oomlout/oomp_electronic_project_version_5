<!-- oomp:reference:start -->
# Red Board Turbo

[Definition](../../config/part_details/oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `bcfc1f1878b1b98a71929836ae8eb9c03460b7af1c784954834550e626695607`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_arduino_sparkfun` · proposed · machine · 229 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP7](oomp_normalized/presentation/functional_blocks.html#B24) | Arduino shield | D0/RXI, D1/TXO, D2 to D13, SPI clock and data, SCL and SDA, A0 to A5, reset, VIN and VUSB. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B26) | SWD programming | LED/SWCLK and RX_LED/SWDIO reach U4 with reset, 3.3V and ground. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D7](oomp_normalized/presentation/functional_blocks.html#B29)

Input side · JP6.4, U4.45

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
