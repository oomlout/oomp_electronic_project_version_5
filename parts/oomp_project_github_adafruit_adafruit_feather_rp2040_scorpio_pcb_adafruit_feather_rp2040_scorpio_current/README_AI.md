<!-- oomp:reference:start -->
# Adafruit Feather RP2040 Scorpio

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_feather_rp2040_scorpio_pcb_adafruit_feather_rp2040_scorpio_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_feather_rp2040_scorpio_pcb_adafruit_feather_rp2040_scorpio_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5ab42a748485de0c2ec86958e9eb041e077695dd47b983a1c9fa9136170e4104`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_feather_adafruit` · proposed · machine · 279 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_rp2040_scorpio_pcb_adafruit_feather_rp2040_scorpio_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B3) | Feather bus | SCL and SDA reach the controller. Other contacts expose GPIO, EN, VBAT and VBUS. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B25) | Feather serial I/O | SCK, MOSI, MISO, RX and TX reach the controller. A0 to A3 share the row with reset.  |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B26) | Pixel channels | NEO0 to NEO7 reach U4 through R15 and R14 with eight ground returns. Check SJ1 and SJ2. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B29)

Input side · IC1.6, JP1.1

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
