<!-- oomp:reference:start -->
# Purpletooth Jamboree

[Definition](../../config/part_details/oomp_project_github_sparkfun_purpletooth_jamboree_purpletooth_jamboree_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_purpletooth_jamboree_purpletooth_jamboree_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `02cf9dd7773ffd24c46ac5d37f8280c4fba0abc6714088c9a3b5e9c5546a5ee0`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_bluetooth_sparkfun` · partial · machine · 322 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm D4 to D6. BA340A values conflict with the B340A device designation.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_purpletooth_jamboree_purpletooth_jamboree_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP21](oomp_normalized/presentation/functional_blocks.html#B62) | Mute link | The pads expose the active-low mute input of U3 and ground. |
| [JP22](oomp_normalized/presentation/functional_blocks.html#B63) | Reset tap | Ground and U1 reset repeat S8. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B64) | Regulator enable | VREGEN and 3.3V parallel S1 at U1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B65) | PIO button | S2 parallels this contact. R28 reaches U1 PIO_0 from the switched side. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B66) | PIO button | S3 parallels this contact. R29 reaches U1 PIO_1 from the switched side. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B67) | PIO button | S4 parallels this contact. R30 reaches U1 PIO_2 from the switched side. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B68) | PIO button | S5 parallels this contact. R31 reaches U1 PIO_4 from the switched side. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B69) | PIO button | S6 parallels this contact. R32 reaches U1 PIO_5 from the switched side. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B70) | Stereo input | L_IN and R_IN parallel JP14 and feed the BC127 mic paths. Check S7. |
| [JP20](oomp_normalized/presentation/functional_blocks.html#B71) | Stereo output | L_OUT and R_OUT join U3 and JP13. Both channels share ground. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B72) | Touch channels | CAP_SENSE 1 to 4 reach U1. No supply or return is on the row. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B73) | BC127 access | AIO_1, PIO_3, PIO_6 and PIO_7 reach U1. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B74) | PCM or SPI | U1 CLK, IN, OUT and SYNC share the MOSI, MISO, clock and select paths. Verify SPI/PCM mode. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B75) | BC127 analog pairs | Stereo MIC and SPKR pairs reach U1 with MIC_BIAS_A and ground. S7 selects mic bias or ground. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B76) | LED controls | LED_0 through LED_2 reach U1 alongside 3.3V contacts. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B77) | Power distribution | The contacts repeat U1 supply and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B78) | FTDI serial | 5V_RX, 5V_TX, CTS and RTS share the two rows. Check DTR versus handshake pin names and V_FTDI. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B79) | FTDI serial | 5V_RX, 5V_TX, CTS and RTS share the two rows. Check DTR versus handshake pin names and V_FTDI. |
<!-- catalogue-blocks:end -->
