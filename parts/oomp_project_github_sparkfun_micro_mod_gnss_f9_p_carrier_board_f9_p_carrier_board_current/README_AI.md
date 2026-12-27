<!-- oomp:reference:start -->
# F9 P Carrier Board

[Definition](../../config/part_details/oomp_project_github_sparkfun_micro_mod_gnss_f9_p_carrier_board_f9_p_carrier_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_micro_mod_gnss_f9_p_carrier_board_f9_p_carrier_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4af3e6b363444dbd0117875bd760bb1dd922c8ab4df37cad3afa1325f0fb7659`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_carrier_gnss_sparkfun` · partial · machine · 375 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm J4 antenna connector. Its U.FL value conflicts with the SMA edge package.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_gnss_f9_p_carrier_board_f9_p_carrier_board_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J10](oomp_normalized/presentation/functional_blocks.html#B3) | Mode select I/O | RXI/SDI, TXO/SDO, SCL/SCK and SDA/CS share J6. Check SAFEBOOT, ZED_RESET, PPS and mode. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B39) | Processor I/O | A0, A1, D1 and G0/D2 reach processor socket J6. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B40) | Second UART | 3.3V to MEAS0. GND to U1. RXI2 to J6. TXO2 to J6. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B41) | SWD debug | SWDCK and SWDIO reach the MicroMod processor with reset, 3.3V and ground. |
<!-- catalogue-blocks:end -->
