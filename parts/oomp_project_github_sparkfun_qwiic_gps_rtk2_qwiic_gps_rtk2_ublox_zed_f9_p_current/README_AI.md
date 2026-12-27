<!-- oomp:reference:start -->
# Qwiic GPS RTK2 ublox ZED-F9P

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_gps_rtk2_qwiic_gps_rtk2_ublox_zed_f9_p_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_gps_rtk2_qwiic_gps_rtk2_ublox_zed_f9_p_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c03ab3cf4a7693a76c6915955e3bb8729ef9957a2c9875246181bef83060fedc`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_breakout_sparkfun` · proposed · machine · 242 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_gps_rtk2_qwiic_gps_rtk2_ublox_zed_f9_p_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J7](oomp_normalized/presentation/functional_blocks.html#B2) | Mode select I/O | RX and TX share SPI data. SCL also serves as clock and SDA as select. Check mode and any links. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B2) | Shared I2C | SCL and SDA share clock and chip select in SPI mode. Check mode before attaching the bus. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B34) | Timing and control | FENCE_STAT to FENCE0. INT to R18. PPS_STAT to PPS_LED0. RTK_STAT to R24. ~{RESET} to R19. ~{SAFE} to R20. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B35) | Second UART | 3.3V to U2. GND to U2. RX2 to J7. TX2 to J7. |
<!-- catalogue-blocks:end -->
