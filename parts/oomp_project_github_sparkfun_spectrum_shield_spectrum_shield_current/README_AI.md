<!-- oomp:reference:start -->
# Spectrum Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_spectrum_shield_spectrum_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spectrum_shield_spectrum_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e84da17740cd7f84f68902b3d8efa5c697dc2b425792fd777369a4335f16da63`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_shield_analyzer_sparkfun` · proposed · machine · 92 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spectrum_shield_spectrum_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [AUDIO_IN0](oomp_normalized/presentation/functional_blocks.html#B4) | Stereo input | LEFT and RIGHT reach C1 and C3 with a common ground. |
| [U1](oomp_normalized/presentation/functional_blocks.html#B5) | Arduino analyzer channels | ANALOG0 and ANALOG1 return measurements alongside RESET and STROBE. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | Digital I/O | JP2 exposes D6 and D7 on U1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Digital I/O | JP3 exposes D8–13 on U1. |
<!-- catalogue-blocks:end -->
