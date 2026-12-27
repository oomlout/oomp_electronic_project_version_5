<!-- oomp:reference:start -->
# Spark Fun Micro Mod Function Board Blues Notecarrier

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_cellular_function_board_blues_wireless_notecarrier_spark_fun_micro_mod_function_board_blues_notecarrier_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_cellular_function_board_blues_wireless_notecarrier_spark_fun_micro_mod_function_board_blues_notecarrier_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d06eeb82da1a7e3d3a92f974546c09daf264f51f904f1eb7fdf856b8c8c8735f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_carrier_notecard_sparkfun` · proposed · machine · 246 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_cellular_function_board_blues_wireless_notecarrier_spark_fun_micro_mod_function_board_blues_notecarrier_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B38) | Auxiliary serial | AUX_RX is MCU_TX. AUX_TX is MCU_RX. Check AUX_EN before use. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D10](oomp_normalized/presentation/functional_blocks.html#B42)

Input side · J2.57, J6.48

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
