<!-- oomp:reference:start -->
# XBEE3 Thing Plus

[Definition](../../config/part_details/oomp_project_github_sparkfun_xbee3_thing_plus_xbee3_thing_plus_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_xbee3_thing_plus_xbee3_thing_plus_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2225a6aa5d1d975f1fa2586dc15a72b7ed4d89c2dbb860bb804cc7418683c015`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_xbee_sparkfun` · proposed · machine · 162 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_xbee3_thing_plus_xbee3_thing_plus_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B14) | Digital I/O | Connect external digital inputs or outputs · Exposes D1, D7, D8, D9, D10, D11, D12 and more · connects to U1 XBEE3_Micro / J3 QWIIC_CONNECTORJS-1MM |
| [J2](oomp_normalized/presentation/functional_blocks.html#B15) | SPI access | Access the synchronous serial bus · Exposes 3.3V, A0, A2, A3, D4, D5, D6 and more · connects to U1 XBEE3_Micro / U4 CP210X |
<!-- catalogue-blocks:end -->
