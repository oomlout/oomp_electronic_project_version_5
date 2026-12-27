<!-- oomp:reference:start -->
# Tapestry

[Definition](../../config/part_details/oomp_project_github_sparkfun_tsunami_tapestry_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_tsunami_tapestry_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e73182e1dc236426577516d31b95a46701dc111e4816d6ef24f9c9e3a4313331`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 436 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_tsunami_tapestry_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B48) | Audio channels | AIN1/2 and AOUT1/2/3 stereo pairs reach U2 via 1 uF capacitors with ground and 3.3V_A. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B49) | Control extension | RXD, TXD, MIN and MOUT reach U1. UIA0 to UIA3 and UID0 to UID11 share the row with VIN and 3.3V. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B75) | Cortex debug | U1 shares SWCLK/TCK and SWDIO/TMS. TDI, TDO and NRESET are also wired. |
| [TP2](oomp_normalized/presentation/functional_blocks.html#B90) | Codec test row | BCLK, LRCK, MCLK, TDMI, TDMO and APDN reach U1 and U2 with a ground return. |
| [TP3](oomp_normalized/presentation/functional_blocks.html#B91) | SD test row | SDCLK, SDCMD and SDD0 join U1 and JP5. This row exposes one data line and ground. |
| [TP1](oomp_normalized/presentation/functional_blocks.html#B92) | Trigger test | DBUG reaches U1 and the second contact is ground. Trigger is the source value. |
<!-- catalogue-blocks:end -->
