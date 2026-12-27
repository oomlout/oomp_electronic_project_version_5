<!-- oomp:reference:start -->
# Spark Fun Micro Mod Input and Display Carrier

[Definition](../../config/part_details/oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `36451d826cf60c8b2c97d534ba1f4336c2df5731bd977be6151cc2486aff0257`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_spi_sparkfun` · proposed · machine · 296 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B17) | Host signals | RX1/TX1, A0/A1 and CAN-RX/TX reach J1 with V_USB, 3.3V and ground. CAN pins are logic, without a transceiver. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B18) | SWD programming | Access MicroMod J1 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D3](oomp_normalized/presentation/functional_blocks.html#B3) → [D4](oomp_normalized/presentation/functional_blocks.html#B3) → [D5](oomp_normalized/presentation/functional_blocks.html#B3) → [D6](oomp_normalized/presentation/functional_blocks.html#B3) → [D7](oomp_normalized/presentation/functional_blocks.html#B3) → [D8](oomp_normalized/presentation/functional_blocks.html#B3)

Input side · J1.42

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
