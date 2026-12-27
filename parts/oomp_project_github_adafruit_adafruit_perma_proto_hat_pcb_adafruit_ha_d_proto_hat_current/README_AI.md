<!-- oomp:reference:start -->
# Adafruit Ha D Proto HAT

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_perma_proto_hat_pcb_adafruit_ha_d_proto_hat_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_perma_proto_hat_pcb_adafruit_ha_d_proto_hat_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6723d71d8181249970654a99d90f4d59e539fce0fa384e1e365d0dc5989fbc0f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_prototype_shield_adafruit` · proposed · machine · 81 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_perma_proto_hat_pcb_adafruit_ha_d_proto_hat_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B2) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B3) | Pi prototyping rows | GPIO, SCL, SDA, SPI, RXD and TXD reach prototype rows. The 5 V label has no peer. |
<!-- catalogue-blocks:end -->
