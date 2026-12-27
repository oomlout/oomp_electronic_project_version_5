<!-- oomp:reference:start -->
# Adafruit Hallowing M4

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_hallowing_m4_pcb_adafruit_hallowing_m4_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_hallowing_m4_pcb_adafruit_hallowing_m4_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b811ef655ce445ae113ab695c14d426daedcbfc0e4d9c64ee192d488d7c53439`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_wearable_adafruit` · partial · machine · 340 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm light sensor U4. ALS-PT21 value and PT26-21C package disagree.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_hallowing_m4_pcb_adafruit_hallowing_m4_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS2](oomp_normalized/presentation/functional_blocks.html#B42) | Feather host | SCL_3V and SDA_3V reach IC2. SCK, MISO, MOSI, RX and TX reach the SAMD. D13 also carries JACDAC. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED2](oomp_normalized/presentation/functional_blocks.html#B50) → [LED1](oomp_normalized/presentation/functional_blocks.html#B49) → [LED3](oomp_normalized/presentation/functional_blocks.html#B51) → [LED4](oomp_normalized/presentation/functional_blocks.html#B52)

Input side · U$63.39

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
