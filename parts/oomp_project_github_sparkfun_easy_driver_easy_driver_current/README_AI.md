<!-- oomp:reference:start -->
# Easy Driver

[Definition](../../config/part_details/oomp_project_github_sparkfun_easy_driver_easy_driver_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_easy_driver_easy_driver_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `21d47d297ed9b8259f782befb4adf924620b20fc9400acb2039c96db35449af3`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_stepper_sparkfun` · proposed · machine · 105 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_easy_driver_easy_driver_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B23) | Motor supply | V+ reaches IC1 and the IC2 regulator. GND returns both. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B24) | Logic rail | VCC and GND reach IC1. SJ1 can link VCC to 5V_ALT. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B25) | Mode and sleep | MS1 and SLEEP reach IC1 with R14 and R11 pull-ups. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B26) | Mode and enable | MS2 and ENABLE reach IC1 with R10 and R13 bias. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B27) | Decay and reset | PFD reaches R12 and R17. RESET has R15 to VCC. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B28) | Step and direction | DIR_IN and STEP_IN reach IC1 via R18 and R19. R20 and R21 bias the inputs. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B29) | Winding outputs | OUT1A, OUT1B, OUT2A and OUT2B connect to IC1. |
<!-- catalogue-blocks:end -->
