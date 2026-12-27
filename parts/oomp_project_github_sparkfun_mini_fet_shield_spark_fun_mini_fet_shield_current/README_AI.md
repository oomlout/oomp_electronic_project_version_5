<!-- oomp:reference:start -->
# Spark Fun Mini FET Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_mini_fet_shield_spark_fun_mini_fet_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_mini_fet_shield_spark_fun_mini_fet_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8f3dcbcc833fb786528de6b8f6cad1511b37bf66137d4615e1bb19c6f873fc5a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_shield_mosfet_sparkfun` · proposed · machine · 120 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mini_fet_shield_spark_fun_mini_fet_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B7) | Arduino Mini gate control | Eight GPIO paths reach the gates of the four dual MOSFETs alongside VCC and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | Input supply | The C3 positive node and ground reach the boost input. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Power rails | Shared contacts on GND, VCC. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | Switched loads | Separate drain outputs from Q1 through Q4 reach this row. |
<!-- catalogue-blocks:end -->
