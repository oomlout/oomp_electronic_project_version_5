<!-- oomp:reference:start -->
# ch55x Reboot Tool

[Definition](../../config/part_details/oomp_project_github_adafruit_ch55xduino_ch55x_reboot_tool_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_ch55xduino_ch55x_reboot_tool_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `eea7f7ee27a27be3135e4d9fb1237092a9095019b24082e36123216e0b2854a0`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_programmer_usb_adafruit` · proposed · machine · 136 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_ch55xduino_ch55x_reboot_tool_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B11) | Port 1 and reset | P1.1, P1.4–7 and RST reach U2. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | Digital I/O | P3.0–4 reach U2. P3.3 also drives LED2. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Digital I/O | P3.0 and P3.1 reach U2 alongside ground. |
<!-- catalogue-blocks:end -->
