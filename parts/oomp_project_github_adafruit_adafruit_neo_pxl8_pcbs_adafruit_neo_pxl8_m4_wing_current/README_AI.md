<!-- oomp:reference:start -->
# Adafruit Neo PXL8 M4 Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_neo_pxl8_pcbs_adafruit_neo_pxl8_m4_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_neo_pxl8_pcbs_adafruit_neo_pxl8_m4_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4e505dd28cafe8d50fda141443ca6fdd4989727db9a05fbecd1f1ae0ce98e13a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_shield_parallel_adafruit` · proposed · machine · 156 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pxl8_pcbs_adafruit_neo_pxl8_m4_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B8) | Feather M4 pixel control | Check the four OPT links for signal selection before driving the parallel pixel channels. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B9) | Host SPI and GPIO | MOSI, MISO, SCK and A0–5 run to the Feather row. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Host G | G contact reaches MS1. Check the per-pin map for selection links. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B11) | Host TX | TX contact reaches MS1. Check the per-pin map for selection links. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B12) | Host RX | RX contact reaches MS1. Check the per-pin map for selection links. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B13) | Host RESET | RESET contact reaches MS1. Check the per-pin map for selection links. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | Power rails | Shared contacts on 3.3V. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | Host AREF | AREF contact reaches MS1. Check the per-pin map for selection links. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Host SDA | SDA contact reaches MS1. Check the per-pin map for selection links. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B17) | Host SCL | SCL contact reaches MS1. Check the per-pin map for selection links. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B18) | Host D5 | D5 contact reaches MS1. Check the per-pin map for selection links. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B19) | Host I/O and power | D6 and D9–13 share EN, USB and VBAT on MS1. |
| [NEO_OUT0](oomp_normalized/presentation/functional_blocks.html#B20) | Pixel outputs | NEO0–7 fan out from R2 and R1 to CN2 and CN1. |
<!-- catalogue-blocks:end -->
