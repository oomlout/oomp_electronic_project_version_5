<!-- oomp:reference:start -->
# WiFly Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_wi_fly_shield_wifly_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_wi_fly_shield_wifly_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ec6831005755d22565c56b192afd09c5ebbdf5b1a0fec9f584990be8f1476e39`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_shield_uart_sparkfun` · partial · machine · 151 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_wi_fly_shield_wifly_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B17) | Arduino radio interface | SPI clock and data accompany CS. RX and TX have no peers. Verify D7 and D8 separately. |
<!-- catalogue-blocks:end -->
