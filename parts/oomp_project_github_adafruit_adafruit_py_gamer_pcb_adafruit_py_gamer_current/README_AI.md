<!-- oomp:reference:start -->
# Adafruit Py Gamer

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_py_gamer_pcb_adafruit_py_gamer_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_py_gamer_pcb_adafruit_py_gamer_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `95fc7af15c4e2e910479fa9a2669e5a9f85183f5791f7dcaa6047494cf6c707b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_game_adafruit` · partial · machine · 443 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm light sensor U4. ALS-PT21 value conflicts with PT26-21C package.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_py_gamer_pcb_adafruit_py_gamer_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B48) | Feather expansion | RX, TX and A0 to A5 reach U$24. SPI shares X5. SCL_3V and SDA_3V reach Q4 before the JST side. Check EN and VBAT. |
| [X2](oomp_normalized/presentation/functional_blocks.html#B49) | SWD debug | SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B62) → [LED2](oomp_normalized/presentation/functional_blocks.html#B63) → [LED3](oomp_normalized/presentation/functional_blocks.html#B64) → [LED4](oomp_normalized/presentation/functional_blocks.html#B65) → [LED5](oomp_normalized/presentation/functional_blocks.html#B66)

Input side · U$24.32

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
