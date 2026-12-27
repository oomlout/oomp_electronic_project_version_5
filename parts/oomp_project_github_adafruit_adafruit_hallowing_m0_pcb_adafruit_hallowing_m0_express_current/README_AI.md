<!-- oomp:reference:start -->
# Adafruit Hallowing M0 Express

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_hallowing_m0_pcb_adafruit_hallowing_m0_express_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_hallowing_m0_pcb_adafruit_hallowing_m0_express_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d8b4515713d6c89b3ff976a97927ae4c65afdf23fcd17ddae8f86f3b2326e5cf`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_wearable_adafruit` · partial · machine · 310 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm light sensor U4. ALS-PT21 value and PT26-21C package disagree.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_hallowing_m0_pcb_adafruit_hallowing_m0_express_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B38) | Feather host | SDA and SCL reach the accelerometer. MISO, MOSI, SCK, TX and RX reach the SAMD. Check shared pins. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B45)

Input side · U$4.21

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
