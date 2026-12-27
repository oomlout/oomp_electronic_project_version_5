<!-- oomp:reference:start -->
# Adafruit Fun House

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_fun_house_pcb_adafruit_fun_house_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_fun_house_pcb_adafruit_fun_house_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a58412ebb1efd0e1c679c7ba5f27fb5728d393e8cce28773829dcc0e05f0a31a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_multisensor_adafruit` · partial · machine · 319 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm U1 sensor. DPS3 value on a BMP280_COMBO device is insufficient to identify the fitted part.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fun_house_pcb_adafruit_fun_house_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B36) | PIR sensor | PIR_SENSE shares both sites. R14 returns it to GND. Check connector choice. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B37) | PIR sensor | PIR_SENSE shares both sites. R14 returns it to GND. Check connector choice. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[DS0](oomp_normalized/presentation/functional_blocks.html#B41) → [DS1](oomp_normalized/presentation/functional_blocks.html#B42) → [DS2](oomp_normalized/presentation/functional_blocks.html#B43) → [DS3](oomp_normalized/presentation/functional_blocks.html#B44) → [DS4](oomp_normalized/presentation/functional_blocks.html#B45)

Input side · U3.17

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
