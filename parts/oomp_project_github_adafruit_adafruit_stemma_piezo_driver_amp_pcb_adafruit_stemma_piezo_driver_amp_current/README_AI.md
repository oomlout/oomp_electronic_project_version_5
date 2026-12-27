<!-- oomp:reference:start -->
# Adafruit STEMMA Piezo Driver Amp

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_stemma_piezo_driver_amp_pcb_adafruit_stemma_piezo_driver_amp_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_stemma_piezo_driver_amp_pcb_adafruit_stemma_piezo_driver_amp_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8f71ffe1a89d744f25f6157623449ec0a7da073d6d7d177a372304ac0b2c6fa8`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_drive_piezo_adafruit` · proposed · machine · 56 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_stemma_piezo_driver_amp_pcb_adafruit_stemma_piezo_driver_amp_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Piezo control | SIGNAL feeds X1. VIN and GND also reach X4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Piezo outputs | VO+ and VO- share X2. SIGNAL goes to X1 alongside VIN and GND. |
<!-- catalogue-blocks:end -->
