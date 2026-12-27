<!-- oomp:reference:start -->
# adalogger featherwing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_adalogger_feather_wing_pcb_adalogger_featherwing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_adalogger_feather_wing_pcb_adalogger_featherwing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `007b0f074a6fa02434324f8c4c126b83be8d95ad8cf4d9837a00704457e3b203`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_memory_rtc_adafruit` · proposed · machine · 100 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_adalogger_feather_wing_pcb_adalogger_featherwing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | RTC and select | SCL and SDA reach IC1. CS may reach SD_CS via SJ1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Feather I/O | SPI, RX, TX and analog contacts pass directly to MS1 along with reset and power. |
| [INT1](oomp_normalized/presentation/functional_blocks.html#B8) | RTC alert | IC1 INT1/CLK reaches this pad. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Host battery | VBAT goes directly to MS1. |
| [SDCS0](oomp_normalized/presentation/functional_blocks.html#B10) | Card select | SD_CS goes to X4 and R3. SJ1 may link it to GPIO10. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B11) | Feather host | I²C reaches IC1. SPI reaches X4 with selectable CS. RX and TX pass through JP2. |
<!-- catalogue-blocks:end -->
