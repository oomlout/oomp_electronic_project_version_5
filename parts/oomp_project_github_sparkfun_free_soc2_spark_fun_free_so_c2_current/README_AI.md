<!-- oomp:reference:start -->
# Spark Fun Free So C2

[Definition](../../config/part_details/oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d6e1dd422694df969061ba33f01c585cbe407600fdd727facff3cbbe60218aa9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_psoc5_sparkfun` · proposed · machine · 476 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP7](oomp_normalized/presentation/functional_blocks.html#B57) | Arduino upper I/O | D8 to D13 reach U1. D11 to D13 share JP13. A4 and A5 repeat JP4. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B58) | Arduino analog | A0 through A5 reach U1. A4 and A5 are repeated at JP7. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B59) | Arduino digital | D0 through D7 reach U1. Confirm programmable pin functions. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B60) | Arduino power | Reset joins U1. Verify VDDIO_ARDUINO, V_IN, 5V and 3.3V separately. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B61) | PSoC port 12 | P12.0 to P12.3, P12.6 and P12.7 reach U1 alongside VDDIO and ground. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B62) | Arduino six-pin | D11, D12 and D13 join JP7 beside reset, VDDIO_ARDUINO and ground. Verify SPI configuration. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B63) | PSoC port 5 | P5.0 through P5.7 reach U1 alongside VDDIO and ground. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B64) | PSoC port 3 | P3.0 through P3.7 reach U1 alongside VDDIO and ground. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B65) | Debugger I/O | Debug P12.6 RX and P12.7 TX accompany P0, P1 and P3 I/O from U7. Verify VDDIO. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B66) | PSoC port 0 | P0.0 through P0.7 reach U1 alongside VDDIO and ground. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B67) | PSoC port 4 | P4.0 through P4.7 reach U1 alongside VDDIO and ground. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B68) | Debugger access | DEBUG_SWDCK_TCK, DEBUG_SWDIO_TMS, SWV_TDO and TDI reach U7 beside DEBUG_RESET. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B69) | SWD debug | DNP target row. P1.0 and P1.1 share U1 and U7. P1.3, P1.4, reset, ground and VDDIO complete the debug pattern. |
<!-- catalogue-blocks:end -->
