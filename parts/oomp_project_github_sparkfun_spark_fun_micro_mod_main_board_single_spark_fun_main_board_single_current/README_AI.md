<!-- oomp:reference:start -->
# Spark Fun Main Board Single

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b3b266a9fd619514b3d14f16bb859e455fd72c98e97b9336d08ee5876b4a8e4d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_carrier_micromod_sparkfun` · proposed · machine · 312 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J13](oomp_normalized/presentation/functional_blocks.html#B36) | Processor reset | ~{RESET} to J1. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B37) | Ground contact | GND to U1. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B38) | Battery supply | GND to U1. V_BATT to U2. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B39) | Serial selection | RX1/2S2 and TX1/1S2 share U1. Check SEL before using the pair. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B40) | SWD debug | SWDCK and SWDIO reach the MicroMod processor with reset, 3.3V and ground. |
<!-- catalogue-blocks:end -->
