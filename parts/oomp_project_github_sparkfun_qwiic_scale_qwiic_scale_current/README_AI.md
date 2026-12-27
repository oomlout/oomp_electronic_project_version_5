<!-- oomp:reference:start -->
# Qwiic Scale

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_scale_qwiic_scale_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_scale_qwiic_scale_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `19774e8e6a29cdaa15b768e524aa40de4a9ed7b1c18f767ea4891a246c5917ec`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_analog_adc_sparkfun` · proposed · machine · 72 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_scale_qwiic_scale_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B3) | Scale control | SCL and SDA reach U1 and both Qwiic sockets with 3.3V and ground. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B8) | ADC alert | INT and VDDA reach U1 directly. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Bridge B | B+ and B- reach U1 directly. J1 selects the C11 branch. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Bridge A | A+ and A- share J7. VDDA and GND supply excitation. |
<!-- catalogue-blocks:end -->
