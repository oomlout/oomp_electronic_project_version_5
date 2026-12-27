<!-- oomp:reference:start -->
# Adafruit AT42 QT1070 Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_standalone_capacitive_sensor_pcb_adafruit_at42_qt1070_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_standalone_capacitive_sensor_pcb_adafruit_at42_qt1070_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8509e509e55f6aa66354e18f6bf98f9c320577f2c098b543a3b30edeb3c27de5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_adafruit` · proposed · machine · 58 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_standalone_capacitive_sensor_pcb_adafruit_at42_qt1070_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Touch status outputs | Pin 1 carries VDD. Pins 2–6 expose GO and OUT1–4 at IC1 and LED1–5 cathodes. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Touch electrode inputs | Pins 1–5 run through R5–R1 to IC1 IN4, IN3, IN2, IN1 and G_IN. Pin 6 is GND. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.2 | GO | IC1.3 (G_OUT), LED1.C | — | 18.14 |
| JP1.3 | OUT1 | IC1.8 (OUT1), LED2.C | — | 20.58 |
| JP1.4 | OUT2 | IC1.7 (OUT2), LED3.C | — | 16.30 |
| JP1.5 | OUT3 | IC1.6 (OUT3), LED4.C | — | 8.70 |
| JP1.6 | OUT4 | IC1.5 (OUT4), LED5.C | — | 19.39 |
| JP3.1 | Net-(JP3-Pad1) | — | R5 10K to Net-(IC1-IN4) | 2.48 |
| JP3.2 | Net-(JP3-Pad2) | — | R4 10K to Net-(IC1-IN3) | 2.53 |
| JP3.3 | Net-(JP3-Pad3) | — | R3 10K to Net-(IC1-IN2) | 2.48 |
| JP3.4 | Net-(JP3-Pad4) | — | R2 10K to Net-(IC1-IN1) | 2.48 |
| JP3.5 | Net-(JP3-Pad5) | — | R1 10K to Net-(IC1-G_IN) | 2.48 |
<!-- catalogue-blocks:end -->
