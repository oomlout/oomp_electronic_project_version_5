<!-- oomp:reference:start -->
# Adafruit Fruit Jam

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `39675b61bcc60b43cfb2bae9522e9b23d453adee82fdd4f7fc4e74e84133a2d7`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_computer_adafruit` · partial · machine · 612 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm U2 AP2112K versus LP2985, D3 1N4148 versus Schottky, and U9 ESP32-C6-MINI fit on ESP32-PICO-MINI lands.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [ESP_BOOT0](oomp_normalized/presentation/functional_blocks.html#B57) | ESP boot tap | I2S_ESP_IRQ reaches both X4 and U9. Verify boot state before driving this contact. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B58) | USB host pair | USBH_D+ and USBH_D- join X4 and the upstream port on X6. This pair omits power. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B59) | Expansion socket | SPI and I2C join X4. D8/TX1 and D9/RX1 share the ESP path via R28 on receive. D+3 and D-3 reach X6. Check rail and reset pins. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED2](oomp_normalized/presentation/functional_blocks.html#B74) → [LED1](oomp_normalized/presentation/functional_blocks.html#B73) → [LED3](oomp_normalized/presentation/functional_blocks.html#B75) → [LED4](oomp_normalized/presentation/functional_blocks.html#B76) → [LED5](oomp_normalized/presentation/functional_blocks.html#B77)

Input side · X4.40

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
