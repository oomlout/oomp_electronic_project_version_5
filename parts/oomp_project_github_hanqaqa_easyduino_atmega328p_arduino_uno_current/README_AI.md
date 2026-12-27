<!-- oomp:reference:start -->
# ATmega328P Arduino Uno

[Definition](../../config/part_details/oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ba4ddc63307398abda8a1d7a4515d74f467bdb1eeb4a81be0f1b9a67e7fd1c3c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_atmega328p_hanqaqa` · proposed · machine · 173 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B18) | External input | Vin and ground provide access ahead of the supply chain. Check polarity. |
| [A1](oomp_normalized/presentation/functional_blocks.html#B19) | Uno expansion | PD0/PD1 also reach the CH340C. PB3 through PB5 share J3. PC0 to PC5 accompany AREF and both regulated rails. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B20) | AVR programming | PB3, PB4, PB5 and PC6 reset reach U2 alongside +5V and ground. |
<!-- catalogue-blocks:end -->
