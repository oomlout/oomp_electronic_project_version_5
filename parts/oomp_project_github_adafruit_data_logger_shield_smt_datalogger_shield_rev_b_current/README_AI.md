<!-- oomp:reference:start -->
# SMT Datalogger Shield Rev B

[Definition](../../config/part_details/oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_b_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_b_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `daec99442b69b6f306f8346cb50d7acfe65d161f23214993a57156a355ea9002`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_data_logger_rtc_adafruit` · proposed · machine · 168 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_b_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [M1](oomp_normalized/presentation/functional_blocks.html#B17) | Arduino logger buses | SCL and SDA serve the clock. MISO, MOSI and SCK share the rows with D10 to D13. |
| [CN1](oomp_normalized/presentation/functional_blocks.html#B18) | Card and clock | SD_CD and SD_WP reach the socket. SQW comes from the RTC. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B19) | Digital I/O | Digital contacts D0–7 reach the host. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Host buses | SCL/SDA and D10–13. Verify SJ3–6 for the card bus. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B21) | Card select | SD_CS reaches SJ6 and the buffer. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B22) | LED contacts | Two independent indicator resistor taps. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B23) | Power and control | Host power and reset row. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B24) | Analog row and RTC | SJ1 and SJ2 can link A4 and A5 to SDA and SCL. |
<!-- catalogue-blocks:end -->
