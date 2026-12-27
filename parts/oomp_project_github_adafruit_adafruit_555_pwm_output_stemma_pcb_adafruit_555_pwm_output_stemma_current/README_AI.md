<!-- oomp:reference:start -->
# Adafruit 555 PWM Output STEMMA

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_555_pwm_output_stemma_pcb_adafruit_555_pwm_output_stemma_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_555_pwm_output_stemma_pcb_adafruit_555_pwm_output_stemma_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `75ebf8020d0debeaa2cfa19ed7525956c413210d07caee578ab0cdf055746fd7`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_clock_timer_adafruit` · proposed · machine · 61 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_555_pwm_output_stemma_pcb_adafruit_555_pwm_output_stemma_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | PWM output | Pin 1 takes SIGNAL from U1 after inversion. Pins 2 and 3 supply VIN and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | PWM output | Pin 1 takes SIGNAL from U1 after inversion. Pins 2 and 3 supply VIN and GND. |
<!-- catalogue-blocks:end -->
