<!-- oomp:reference:start -->
# Spark Fun Free So C2 load

[Definition](../../config/part_details/oomp_project_github_sparkfun_digital_load_spark_fun_free_so_c2_load_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_digital_load_spark_fun_free_so_c2_load_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `25e01794056649e184be6808b32cb9b6559d726aceb0f35be41eeaa3b364cff8`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_analog_load_sparkfun` · proposed · machine · 116 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_digital_load_spark_fun_free_so_c2_load_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP7](oomp_normalized/presentation/functional_blocks.html#B3) | Host row 7 | D8 to D13, SCL and SDA contacts. No local device on these signal lines. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B4) | Load signals | A1 drives Q1. A0 senses the divider and A2 the source. Pin 4 is GND-ISO. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B5) | Host row 5 | D0 to D7 contacts. No local device on these signal lines. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B6) | Host row 6 | Host rails and RESET contacts. No local device on these signal lines. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B7) | Host row 10 | P12 contacts. No local device on these signal lines. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B8) | Host row 11 | P5 contacts. No local device on these signal lines. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B9) | Host row 12 | P3 shares P3.0 to P3.6 with J2. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B10) | Host row 8 | P0 contacts. No local device on these signal lines. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B11) | Host row 9 | P4 contacts. No local device on these signal lines. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | Control port | P3.0 to P3.6 reach JP12. Pin 8 takes VR1 wiper instead of P3.7. |

HS1 · PRT-9576 heatsink with two 2.54 mm mounting holes and no electrical pin.
<!-- catalogue-blocks:end -->
