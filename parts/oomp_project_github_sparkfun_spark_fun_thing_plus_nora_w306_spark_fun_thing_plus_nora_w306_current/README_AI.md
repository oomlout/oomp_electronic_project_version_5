<!-- oomp:reference:start -->
# Spark Fun Thing Plus NORA W306

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5ff67804c50ff1981caa232d7a2fb168db397b1d693d8074e2ebf512cf1c6559`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_nora_w306_sparkfun` · proposed · machine · 306 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B49) | SWD debug | DNP probe row shares PA27/SWD_DATA and PB3/SWD_CLK with J1. Check reset and target reference. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B50) | Thing Plus I/O | PA25 and PA26 reach J3. PB18 to PB21 share J4. PA7 and PA8 carry log serial. PA27 and PB3 parallel J6. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D5](oomp_normalized/presentation/functional_blocks.html#B53)

Input side · JP1.2

Output side · J1.9
<!-- catalogue-blocks:end -->
