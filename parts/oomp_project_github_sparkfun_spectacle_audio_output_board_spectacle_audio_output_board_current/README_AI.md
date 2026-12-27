<!-- oomp:reference:start -->
# Spectacle Audio Output Board

[Definition](../../config/part_details/oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7f137382642ff383d04861147f4bfbc16c6b941358e3c11048592cddc4765eb4`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 272 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B43) | Decoder USB | USBN/USBP meet VS1000 U5 with 1M bias to 3.3V via R27/28. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B44) | Serial test | No-pop row connects U1 RXI and TXO with two returns and two open pads. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B45) | SWD programming | Access CY8C4146LQI-S422 U1 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established. |
<!-- catalogue-blocks:end -->
