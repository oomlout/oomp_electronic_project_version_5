<!-- oomp:reference:start -->
# Ei Bot Board

[Definition](../../config/part_details/oomp_project_github_sparkfun_ei_bot_board_ei_bot_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_ei_bot_board_ei_bot_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b92ff258190f19507418f2bc896ef120196b87bc40c6b9dcb14da89969ab0d02`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_stepper_sparkfun` · proposed · machine · 330 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ei_bot_board_ei_bot_board_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B61) | Direction control | DIR_1, DIR_2 and ENABLE_1 share the driver controls. Check 5V_SVO and 3.3V. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B62) | Step control | STEP_1, STEP_2, ENABLE_2 and REF_RA0 share driver paths. Check 5V_SVO and 3.3V. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B63) | Servo I/O | 5V_SVO to J4. GND to IC1. RB0 to IC3. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B64) | Servo I/O | 5V_SVO to J4. GND to IC1. RB2 to IC3. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B65) | Servo I/O | 5V_SVO to J4. GND to IC1. RB3 to IC3. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B66) | Servo I/O | 5V_SVO to J4. GND to IC1. RB4 to IC3. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B67) | Servo I/O | 5V_SVO to J4. GND to IC1. RB5 to IC3. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B68) | Servo I/O | 5V_SVO to J4. GND to IC1. RB6 to IC3. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B69) | Servo I/O | 5V_SVO to J4. GND to IC1. RB7 to IC3. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B70) | Servo I/O | 5V_SVO to J4. GND to IC1. RB1 to IC3. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B71) | Stepper outputs | M2_OUT1A to IC2. M2_OUT1B to IC2. M2_OUT2A to IC2. M2_OUT2B to IC2. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B72) | Stepper outputs | M1_OUT1A to IC1. M1_OUT1B to IC1. M1_OUT2A to IC1. M1_OUT2B to IC1. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B79) | PIC programming | MCLR, RB6 and RB7 reach IC3. Check external loads at JP7 and JP8. |
<!-- catalogue-blocks:end -->
