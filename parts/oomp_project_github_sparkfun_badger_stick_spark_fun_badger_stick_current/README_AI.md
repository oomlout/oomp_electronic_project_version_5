<!-- oomp:reference:start -->
# Spark Fun Badger Stick

[Definition](../../config/part_details/oomp_project_github_sparkfun_badger_stick_spark_fun_badger_stick_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_badger_stick_spark_fun_badger_stick_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8b876cb5d2a8478d9c0c978d60965a9f62a0bc5d2de6910b8d1c88a24e006d34`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_sparkfun` · proposed · machine · 147 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_badger_stick_spark_fun_badger_stick_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | Additional analog inputs | A6 and A7 extend the A0 to A5 row on JP3. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | UART serial | Connect serial transmit and receive lines · Exposes GND, RXI, TXO · connects to U2 ATMEGA328P_TQFP |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B17) | SPI access | Access the synchronous serial bus · Exposes A0, A1, A2, A3, A4, A5, D10 and more · connects to U2 ATMEGA328P_TQFP |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | UART serial | Connect serial transmit and receive lines · Exposes 3.3V, 5V, D2, D3, D4, D5, D6 and more · connects to U2 ATMEGA328P_TQFP / C4 0.1uF |
<!-- catalogue-blocks:end -->
