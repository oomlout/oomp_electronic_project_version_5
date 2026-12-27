<!-- oomp:reference:start -->
# Adafruit USB Host Feather Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6172af6af73d3b17cd0f0045da99f00a4b6b5c472174890b2ce6f7dcfcc74cb6`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_usb_host_adafruit` · proposed · machine · 162 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B7) | Feather host | Route SCK, MOSI, MISO, IRQ, CS and reset to U1. VBAT/VBUS feed VIN via diodes. RX/TX, SDA/SCL and GPIO continue to JP1/2. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | Feather control row | Reach host SDA/SCL, EN, VBAT, VBUS and GPIO including CS and IRQ to U1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Feather data row | Host SCK, MOSI and MISO reach U1. RX, TX and A-F pass to MS1. G maps to its NC contact. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B10) | USB host controls | CS, GPX and IRQ reach U1. 5V_EN controls the boost and can link to GPOUT0 through SJ1. |
<!-- catalogue-blocks:end -->
