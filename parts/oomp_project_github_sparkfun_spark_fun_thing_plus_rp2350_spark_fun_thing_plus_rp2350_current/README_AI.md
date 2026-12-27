<!-- oomp:reference:start -->
# SparkFun Thing Plus - RP2350 (Ding and Dent)

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6bc6b043e831c2515a8c0467d05e480fb55adc4cba332fbae87607d461d7cd63`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_rp2350_sparkfun` · proposed · machine · 333 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J5](oomp_normalized/presentation/functional_blocks.html#B34) | SWD debug | SWCLK, SWDIO and GND only. No reset or target rail in this row. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B35) | Thing Plus I/O | SCL and SDA reach J3. PICO, POCI and SCK share J6. RX, TX and LED_OUT are separate. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[U7](oomp_normalized/presentation/functional_blocks.html#B38)

Input side · U1.18

Output side · J1.13
<!-- catalogue-blocks:end -->
