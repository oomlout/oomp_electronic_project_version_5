<!-- oomp:reference:start -->
# Logomatic

[Definition](../../config/part_details/oomp_project_github_sparkfun_logomatic_logomatic_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_logomatic_logomatic_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `35eeb1180248fb908768ff261575890a6ad450e5dbe291c23164864d4a49e1cf`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_data_logger_storage_sparkfun` · partial · machine · 219 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm U4 LPC213X versus LPC 2148 legend. R18 to R20 are beyond the 60.96 mm outline.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_logomatic_logomatic_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B33) | External SPI | CS1, MISO1, MOSI1 and SCK1 access the second U4 port independently of J1. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B34) | Second serial port | RXI-1 and TXO-1 reach U4 alongside RAW, USB_VIN and VCC. Keep the supplies distinct. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B35) | Logger channels | P1 through P8 and STOP reach U4 with a common return. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B36) | Serial loader | RXI-0 and TXO-0 join U4 with BSL and reset. Check VCC. |
<!-- catalogue-blocks:end -->
