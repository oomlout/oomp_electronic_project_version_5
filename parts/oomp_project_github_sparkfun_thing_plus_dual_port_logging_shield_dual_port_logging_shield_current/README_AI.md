<!-- oomp:reference:start -->
# Dual Port Logging Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7d77f5861cce1df923e7d7b200dd60a8aa8878fdaecddae506deb02b636ba3fb`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_data_logger_sparkfun` · proposed · machine · 345 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B52) | Thing Plus I/O | SCLK, PICO and POCI serve storage. RXD0/TXD0 and CS require links. SCL and SDA reach J3. |
<!-- catalogue-blocks:end -->
