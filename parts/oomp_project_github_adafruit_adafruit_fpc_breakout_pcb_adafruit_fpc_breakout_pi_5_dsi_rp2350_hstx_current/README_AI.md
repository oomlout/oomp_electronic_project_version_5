<!-- oomp:reference:start -->
# Adafruit FPC Breakout Pi 5 DSI RP2350 HSTX

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_fpc_breakout_pcb_adafruit_fpc_breakout_pi_5_dsi_rp2350_hstx_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_fpc_breakout_pcb_adafruit_fpc_breakout_pi_5_dsi_rp2350_hstx_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `0809b6fc40510962a884530c95253e19711e0e110663e01cbe99b9e39aa239e4`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_flex_adafruit` · proposed · machine · 39 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fpc_breakout_pcb_adafruit_fpc_breakout_pi_5_dsi_rp2350_hstx_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | I²C access | Connect a controller to the clock and data pair · Exposes CAM_3V3, CAM_IO0, CAM_IO1, CAM_SCL, CAM_SDA, CK+, CK- and more · connects to CN1 22p BOTTOM 0.5mm FPC |
<!-- catalogue-blocks:end -->
