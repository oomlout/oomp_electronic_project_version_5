<!-- oomp:reference:start -->
# Spark Fun MOSFET Power Controller

[Definition](../../config/part_details/oomp_project_github_sparkfun_mosfet_power_controller_spark_fun_mosfet_power_controller_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_mosfet_power_controller_spark_fun_mosfet_power_controller_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `35082db142a5169de516a0997251f9a3e50d73e52a64b009dd5fa4016dc8b6c4`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_drive_load_switch_sparkfun` · proposed · machine · 26 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mosfet_power_controller_spark_fun_mosfet_power_controller_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Load supply | Pin 2 is V_BATT. Pin 1 returns via Q1 and shares BH4. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B4) | Trigger | Pin 2 drives R1 from TRIG+. Pin 1 is GND. |
<!-- catalogue-blocks:end -->
