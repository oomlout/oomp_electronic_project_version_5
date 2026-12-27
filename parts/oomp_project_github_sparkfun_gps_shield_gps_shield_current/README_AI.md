<!-- oomp:reference:start -->
# GPS Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_gps_shield_gps_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_gps_shield_gps_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `22a81bcf2e12e9854b5473528f8aef42b343b6aeff73531bc786b4f4444491ed`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gps_shield_uart_sparkfun` · proposed · machine · 285 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gps_shield_gps_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B18) | Arduino GPS serial | HW_RX and HW_TX share the rows with D8_SW_RX and D9_SW_TX for serial routing. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B19) | Control contacts | CD reaches the card detect contact. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B20) | Control contacts | HV_CS reaches SJ6 and U3. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B21) | Switched serial | The two S2 contacts run through SJ4/5 to D8_SW_RX and D9_SW_TX. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B22) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B23) | Power and control | IOREF, RESET, 5V and 3.3VIN reach J1. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B24) | Serial access | HW_RX and HW_TX share host digital lines and reach S2. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B25) | GPS interface | GPS_RX/TX, FIX, reset and PPS reach U2. V_BATT reaches the backup branch. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B26) | Selectable rail | All ten contacts share the SJ1 selected rail. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B27) | Ground access | Shared contacts on GND. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B28) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B29) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B30) | Host digital row | D8/D9 are switched serial. D10–13 can feed SPI through the card links. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B31) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B32) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B33) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B34) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B35) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B36) | Unassigned lands | No signal assigned to these contacts in the source. |
<!-- catalogue-blocks:end -->
