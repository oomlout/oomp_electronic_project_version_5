<!-- oomp:reference:start -->
# SparkFun IoT RedBoard - RP2350

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e6d99aeaf3e4088d205f0021a89f1ca46eeec66d02f38e42fd05209eb8f7f686`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_rp2350_sparkfun` · proposed · machine · 511 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B4) | Shared buses | IO4/5 share the I2C pair with J13 and J11. IO20 to IO23 carry SPI with IO34 and IO35 alongside. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B57) | Battery rail | VBATT and ground parallel J7 and the battery monitor. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B58) | Analog row | A0 to A5 reach U1 and the corresponding H1 contacts. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B59) | Power and reset | VIN, 5V, 3.3V and reset repeat H1. RGB_DOUT reaches D4. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B60) | Digital row | IO0 TX and IO1 RX join U1. IO28 through IO33 repeat H1. IO28 and IO29 also reach J11. |
| [H1](oomp_normalized/presentation/functional_blocks.html#B61) | RedBoard expansion | 32 through-hole contacts repeat J1, J2, J8 and J9. IO0/1 carry serial, IO4/5 share I2C and IO20 to IO23 expose SPI. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B62) | SWD debug | SW.CLK and SW.DIO share J12. R11 and R12 couple clock and data to U1. Ground is the third contact. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B64) | USB solder pads | Four solder lands repeat J4 USBC+, USBC-, supply and ground. Check D2 protection. No fitted header is established. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D4](oomp_normalized/presentation/functional_blocks.html#B67)

Input side · U1.80

Output side · H1.NC/LEDO, J1.1
<!-- catalogue-blocks:end -->
