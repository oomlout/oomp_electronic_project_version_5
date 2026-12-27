<!-- oomp:reference:start -->
# Qwiic GPIO

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_gpio_qwiic_gpio_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_gpio_qwiic_gpio_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `02893bc5a86f7f7d01c3a1abb8445bd975863682e5ee86e59198f015b7ed6222`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_i2c_sparkfun` · proposed · machine · 76 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_gpio_qwiic_gpio_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J9](oomp_normalized/presentation/functional_blocks.html#B3) | Expander bus | SCL and SDA reach U3 and both Qwiic ports. I2C0 controls the pull-ups. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B12) | Interrupt | INT goes to U3 and J5. R6 uses INT0 for pull-up selection. |
<!-- catalogue-blocks:end -->
