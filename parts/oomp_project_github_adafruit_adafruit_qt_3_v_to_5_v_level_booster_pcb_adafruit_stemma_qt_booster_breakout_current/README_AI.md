<!-- oomp:reference:start -->
# Adafruit STEMMA QT Booster Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_qt_3_v_to_5_v_level_booster_pcb_adafruit_stemma_qt_booster_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_qt_3_v_to_5_v_level_booster_pcb_adafruit_stemma_qt_booster_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `58a8e3e19912a78078e97580b232753095f65b861639ece178a1cf43b20e1698`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_i2c_adafruit` · proposed · machine · 59 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_3_v_to_5_v_level_booster_pcb_adafruit_stemma_qt_booster_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B2) | 5V bus | SCL_5V and SDA_5V share the matching QT socket. Check SJ2 before use. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B3) | LV bus | SCL_LV and SDA_LV share the matching QT socket. Check SJ2 before use. |
<!-- catalogue-blocks:end -->
