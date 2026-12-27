<!-- oomp:reference:start -->
# Adafruit DAC7578 P Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_dac7578_breakout_pcb_adafruit_dac7578_p_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_dac7578_breakout_pcb_adafruit_dac7578_p_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3edcd1f5b33406f608be4af676b1db602651a3f8a4d17e2493fd4f1be412527d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_analog_dac_adafruit` · proposed · machine · 73 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_dac7578_breakout_pcb_adafruit_dac7578_p_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | DAC control | SCL and SDA reach X1 with LDAC and CLR on pins 5 and 6. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | DAC outputs | Pin 1 reaches VREFIN. VOUTA to VOUTH occupy pins 2 to 9. Pin 10 is GND. |

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- FB1 — Ferrite value does not establish 600 ohm impedance or 500 mA current rating.
<!-- catalogue-blocks:end -->
