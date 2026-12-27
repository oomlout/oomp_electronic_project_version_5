<!-- oomp:reference:start -->
# Spark Fun STM32 Thing Plus

[Definition](../../config/part_details/oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4b1ba181a0e5714ac3006fdcb9374bfb3941a0a239974ec9bc9aded995678a3a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_stm32_sparkfun` · proposed · machine · 240 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B5) | Thing Plus power | SCL and SDA share J3. EN reaches U2. V_USB and V_BATT are distinct. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B24) | Thing Plus I/O | D0/RX and D1/TX join U4. CIPO, COPI and SCK are separate from FLASH. Check BOOT0 and reset. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B25) | SWD debug | SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe. |
<!-- catalogue-blocks:end -->
