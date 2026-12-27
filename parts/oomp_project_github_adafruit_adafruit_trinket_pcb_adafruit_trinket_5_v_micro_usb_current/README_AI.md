<!-- oomp:reference:start -->
# Adafruit Trinket 5 V micro USB

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_5_v_micro_usb_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_5_v_micro_usb_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `0da953332caf85a37e779a422196e6ab038a25c259324b49ba3f70eced2bdd71`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_adafruit` · proposed · machine · 67 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_5_v_micro_usb_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CN3](oomp_normalized/presentation/functional_blocks.html#B8) | Control and status | Use the control or status pins · Exposes B3, B4, GND, RESET · connects to U1 ATtiny85-MU / Q1 reset |
| [CN4](oomp_normalized/presentation/functional_blocks.html#B9) | ATtiny85 I/O and supply | Access B0, B1 and B2 alongside the logic supply. Check this variant for the rail voltage. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Supply input | Feed the input rail · Exposes VBUS |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Battery access | Access the battery connections · Exposes VBAT |
<!-- catalogue-blocks:end -->
