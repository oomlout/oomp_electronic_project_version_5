<!-- oomp:reference:start -->
# Adafruit Neo Key Feather Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_neo_key_feather_wing_pcb_adafruit_neo_key_feather_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_neo_key_feather_wing_pcb_adafruit_neo_key_feather_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c92971fbd13b598cf5276b416ce1462d0c813dc3a5155fa214275056cc6354d4`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_shield_keyboard_adafruit` · proposed · machine · 96 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_key_feather_wing_pcb_adafruit_neo_key_feather_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B3) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B5) | Feather keys and pixels | SJ1 and SJ2 select the keys. SJ3 can route J to the input of LED2. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B6) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Keys and pixels | SWITCHA and SWITCHB reach SW1 and SW2. NEO_IN feeds LED2 and NEO_OUT leaves LED1. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED2](oomp_normalized/presentation/functional_blocks.html#B9) → [LED1](oomp_normalized/presentation/functional_blocks.html#B8)

Input side · JP1.3, SJ3.2

Output side · JP1.4
<!-- catalogue-blocks:end -->
