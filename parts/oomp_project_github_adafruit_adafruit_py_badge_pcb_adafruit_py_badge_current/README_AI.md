<!-- oomp:reference:start -->
# Adafruit Py Badge

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_py_badge_pcb_adafruit_py_badge_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_py_badge_pcb_adafruit_py_badge_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b625a52749e516721fa828f03fd6c0f9ccac064a58a20ad59baf33fb63966288`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_wearable_adafruit` · partial · machine · 422 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm light sensor U4. ALS-PT21 value and PT26-21C package disagree.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_py_badge_pcb_adafruit_py_badge_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B44) | Feather host | SDA and SCL reach the accelerometer. MISO, MOSI, SCK, TX and RX reach the SAMD. Check shared pins. |
| [X2](oomp_normalized/presentation/functional_blocks.html#B45) | SWD debug | SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B60) → [LED2](oomp_normalized/presentation/functional_blocks.html#B61) → [LED3](oomp_normalized/presentation/functional_blocks.html#B62) → [LED4](oomp_normalized/presentation/functional_blocks.html#B63) → [LED5](oomp_normalized/presentation/functional_blocks.html#B64)

Input side · R9.1 (DNP, other side LED2.3, LED3.1), U$24.32

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
