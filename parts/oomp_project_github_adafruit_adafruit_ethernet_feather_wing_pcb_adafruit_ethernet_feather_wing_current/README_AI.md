<!-- oomp:reference:start -->
# Adafruit Ethernet Feather Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_ethernet_feather_wing_pcb_adafruit_ethernet_feather_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_ethernet_feather_wing_pcb_adafruit_ethernet_feather_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3dd5edb37a7870207b893b26b1fdc5726eabd61bb1af11652abbec0dc5340948`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_shield_ethernet_adafruit` · proposed · machine · 196 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ethernet_feather_wing_pcb_adafruit_ethernet_feather_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B18) | Feather Ethernet controller | MISO_MCU, MOSI and SCK carry Ethernet controller traffic alongside power and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B19) | SPI and control | MISO_MCU is gated through IC1. SCK and MOSI go to the W5500. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Ethernet control | CS, IRQ and RESET reach the W5500. SJ4 can connect CS to the host. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B21) | Feather supply | VBAT and USB reach MS1 on separate nets. |
<!-- catalogue-blocks:end -->
