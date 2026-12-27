<!-- oomp:reference:start -->
# Adafruit Qualia Driver

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_qualia_driver_pcb_adafruit_qualia_driver_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_qualia_driver_pcb_adafruit_qualia_driver_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c1d5c15b04075b331c9c96f488955d619b3806a300854f6f360f2b916aa74818`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_displayport_adafruit` · proposed · machine · 242 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qualia_driver_pcb_adafruit_qualia_driver_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [ISP1](oomp_normalized/presentation/functional_blocks.html#B32) | AVR programming | MISO, MOSI, SCLK and RST reach IC1. D2 connects VCC to the ISP supply contact. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B33) | Brightness control | PWM reaches the panel backlight driver and R14 connects it to IC1 MISO. |
<!-- catalogue-blocks:end -->
