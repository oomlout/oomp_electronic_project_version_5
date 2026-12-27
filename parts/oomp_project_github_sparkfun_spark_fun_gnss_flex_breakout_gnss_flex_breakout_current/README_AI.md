<!-- oomp:reference:start -->
# GNSS Flex Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `41cff82559b10cbe723038346692908632004040ca4a93659c9ffbed9a3f6e89`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_breakout_sparkfun` · proposed · machine · 404 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B3) | GNSS timing row | PPS1/2, EVENT_A/B, PVT and RTK status and I2C repeat J11. CH342_EN controls both switches. Check supply selection. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B36) | GNSS serial row | Four serial pairs and three handshake pairs join J12. Verify U3 and U5 enable and JST access on J5 and J13. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B37) | GNSS right row | Four TX/RX pairs repeat J4. Channels 1 and 2 reach CH342 through U3 and U5. Check reset and ID. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B38) | GNSS left row | J10 reaches USB1 via TR2. SD clock, command, DAT0 and DAT3 join J1. I2C, events and PPS share J3. Verify VBACKUP. |
<!-- catalogue-blocks:end -->
