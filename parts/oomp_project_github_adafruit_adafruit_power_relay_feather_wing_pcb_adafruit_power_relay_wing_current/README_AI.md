<!-- oomp:reference:start -->
# Adafruit Power Relay Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_power_relay_feather_wing_pcb_adafruit_power_relay_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_power_relay_feather_wing_pcb_adafruit_power_relay_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `1bc9bc5b4d5bbe0e0ebafd978b6c1248f5d36e0e1fc6fe04fe2cdff1653e4c54`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_drive_relay_adafruit` · proposed · machine · 78 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_relay_feather_wing_pcb_adafruit_power_relay_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Relay control | R1 feeds Q1 base from this contact. R2 returns it to GND. |
| [MS2](oomp_normalized/presentation/functional_blocks.html#B15) | Feather host | Relay control can use selectable GPIO, SCK or MOSI links. SW1 reaches reset. |
<!-- catalogue-blocks:end -->
