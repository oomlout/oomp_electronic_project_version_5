<!-- oomp:reference:start -->
# Spark Fun TLC5940 Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_led_driver_breakout_tlc5940_spark_fun_tlc5940_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_led_driver_breakout_tlc5940_spark_fun_tlc5940_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `14d4ba616993c724abb68e1fac761e7357de99c141b8483aa00b37949d70f359`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_led_driver_sparkfun` · proposed · machine · 143 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_led_driver_breakout_tlc5940_spark_fun_tlc5940_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP22](oomp_normalized/presentation/functional_blocks.html#B20) | Shift data input | SIN reaches U3 with SCLK, GSCLK, XLAT and BLANK. The row includes VCC and GND. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B21) | Driver mode and fault | VPRG reaches U3 and SJ2. XERR reaches U3 pin 22. |
| [JP20](oomp_normalized/presentation/functional_blocks.html#B22) | Driver mode and fault | VPRG reaches U3 and SJ2. XERR reaches U3 pin 22. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B23) | LED channel 0 | U3 OUT0 reaches R3 to VCC. Header also carries VCC and GND. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B24) | LED channel 6 | U3 OUT6 reaches R9 to VCC. Header also carries VCC and GND. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B25) | LED channel 10 | U3 OUT10 reaches R13 to VCC. Header also carries VCC and GND. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B26) | LED channel 14 | U3 OUT14 reaches R17 to VCC. Header also carries VCC and GND. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B27) | LED channel 3 | U3 OUT3 reaches R6 to VCC. Header also carries VCC and GND. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B28) | LED channel 7 | U3 OUT7 reaches R10 to VCC. Header also carries VCC and GND. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B29) | LED channel 11 | U3 OUT11 reaches R14 to VCC. Header also carries VCC and GND. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B30) | LED channel 15 | U3 OUT15 reaches R18 to VCC. Header also carries VCC and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B31) | LED channel 4 | U3 OUT4 reaches R7 to VCC. Header also carries VCC and GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B32) | LED channel 8 | U3 OUT8 reaches R11 to VCC. Header also carries VCC and GND. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B33) | LED channel 12 | U3 OUT12 reaches R15 to VCC. Header also carries VCC and GND. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B34) | LED channel 1 | U3 OUT1 reaches R4 to VCC. Header also carries VCC and GND. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B35) | LED channel 5 | U3 OUT5 reaches R8 to VCC. Header also carries VCC and GND. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B36) | LED channel 9 | U3 OUT9 reaches R12 to VCC. Header also carries VCC and GND. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B37) | LED channel 13 | U3 OUT13 reaches R16 to VCC. Header also carries VCC and GND. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B38) | LED channel 2 | U3 OUT2 reaches R5 to VCC. Header also carries VCC and GND. |
| [JP23](oomp_normalized/presentation/functional_blocks.html#B39) | Shift data output | SOUT reaches U3 with SCLK, GSCLK, XLAT and BLANK. The row includes VCC and GND. |
<!-- catalogue-blocks:end -->
