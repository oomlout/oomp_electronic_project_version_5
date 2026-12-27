<!-- oomp:reference:start -->
# Big Easy Driver

[Definition](../../config/part_details/oomp_project_github_sparkfun_big_easy_driver_big_easy_driver_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_big_easy_driver_big_easy_driver_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `51eb6c75e1598dacdf5b96dd5d8dd22492973042a15f53514694e96e9dae9e63`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_stepper_sparkfun` · proposed · machine · 134 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_big_easy_driver_big_easy_driver_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B25) | Motor supply | Pin 2 feeds D1 to V+. Pin 1 is GND. JP7 shares the pair. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B26) | Enable and mode | ENABLE and MS1 reach IC1 and JP13. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B27) | Stepper modes | MS2, MS3, RESET and SLEEP reach IC1 and JP11. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B28) | Step and direction | DIR_IN and STEP_IN reach IC1 via R14 and R15. VCC and GND are separate contacts. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B29) | Winding outputs | COILA± and COILB± reach IC1 and parallel JP5. |
<!-- catalogue-blocks:end -->
