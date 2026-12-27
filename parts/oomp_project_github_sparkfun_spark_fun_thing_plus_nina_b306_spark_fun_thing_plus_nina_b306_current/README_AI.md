<!-- oomp:reference:start -->
# Spark Fun Thing Plus NINA B306

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2257cb5ab5b355398e636e7c6f9f9d4077532381d128e4e99255e9abd3597c2a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_nina_b306_sparkfun` · proposed · machine · 289 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B29) | SWD debug | SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B30) | Thing Plus I/O | IO42 and IO43 share J6. IO48, IO50 and IO52 reach J4. IO5 and IO7 are labelled from both serial perspectives. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D1](oomp_normalized/presentation/functional_blocks.html#B31)

Input side · U2.34

Output side · TP2.1
<!-- catalogue-blocks:end -->
