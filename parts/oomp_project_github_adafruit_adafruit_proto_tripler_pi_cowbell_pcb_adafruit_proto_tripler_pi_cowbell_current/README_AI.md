<!-- oomp:reference:start -->
# Adafruit Proto Tripler Pi Cowbell

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_proto_tripler_pi_cowbell_pcb_adafruit_proto_tripler_pi_cowbell_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_proto_tripler_pi_cowbell_pcb_adafruit_proto_tripler_pi_cowbell_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `cfb642e6881b28284e64c828c4fc032ee6cb978d6ebbe3cdf199da96b75a9f3c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_pico_adafruit` · proposed · machine · 669 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proto_tripler_pi_cowbell_pcb_adafruit_proto_tripler_pi_cowbell_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP7](oomp_normalized/presentation/functional_blocks.html#B13) | Pico ADC and GPIO | IO18 to IO22 with VBUS. AD0 to AD2, VREF and VSYS share the host contacts. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B14) | Pico GPIO | IO0 to IO13 and common ground parallel the Pico contacts. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | Pico GPIO | IO1 to IO15 and common ground parallel the Pico contacts. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Pico ADC and GPIO | IO16 to IO22 without VBUS. AD0 to AD2, VREF and VSYS share the host contacts. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Pico GPIO | IO0 to IO15 and common ground parallel the Pico contacts. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | Pico ADC and GPIO | IO16 to IO22 with VBUS. AD0 to AD2, VREF and VSYS share the host contacts. |
| [CB1](oomp_normalized/presentation/functional_blocks.html#B19) | Pico expansion | IO0 to IO22 and AD0 to AD2 share three host sites. Check VBUS, VSYS, reset and enable. |
| [CB2](oomp_normalized/presentation/functional_blocks.html#B20) | Pico expansion | IO0 to IO22 and AD0 to AD2 share three host sites. Check VBUS, VSYS, reset and enable. |
| [CB3](oomp_normalized/presentation/functional_blocks.html#B21) | Pico expansion | IO0 to IO22 and AD0 to AD2 share three host sites. Check VBUS, VSYS, reset and enable. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED3](oomp_normalized/presentation/functional_blocks.html#B25)

Input side · R6.2 (22K, other side C1.2, C2.2, CB1.S15, CB1.S16, CB1.S25, CB1.S26, CB1.S35, CB1.S36, CB1.S45, CB1.S46, CB1.S5, CB1.S55, CB1.S56, CB1.S6, CB1.S65, CB1.S66, CB1.S75, CB1.S76, CB1.T15, CB1.T16, CB1.T25, CB1.T26, CB1.T35, CB1.T36, CB1.T45, CB1.T46, CB1.T5, CB1.T55, CB1.T56, CB1.T6, CB1.T65, CB1.T66, CB1.T75, CB1.T76, CB2.S15, CB2.S16, CB2.S25, CB2.S26, CB2.S35, CB2.S36, CB2.S45, CB2.S46, CB2.S5, CB2.S55, CB2.S56, CB2.S6, CB2.S65, CB2.S66, CB2.S75, CB2.S76, CB2.T15, CB2.T16, CB2.T25, CB2.T26, CB2.T35, CB2.T36, CB2.T45, CB2.T46, CB2.T5, CB2.T55, CB2.T56, CB2.T6, CB2.T65, CB2.T66, CB2.T75, CB2.T76, CB3.S15, CB3.S16, CB3.S25, CB3.S26, CB3.S35, CB3.S36, CB3.S45, CB3.S46, CB3.S5, CB3.S55, CB3.S56, CB3.S6, CB3.S65, CB3.S66, CB3.S75, CB3.S76, CB3.T15, CB3.T16, CB3.T25, CB3.T26, CB3.T35, CB3.T36, CB3.T45, CB3.T46, CB3.T5, CB3.T55, CB3.T56, CB3.T6, CB3.T65, CB3.T66, CB3.T75, CB3.T76, CONN1.1, ENA_SW0.A, JP1.13, JP1.18, JP1.3, JP1.8, JP2.13, JP2.18, JP2.3, JP2.8, JP5.13, JP5.18, JP5.3, JP5.8, JP6.12, JP6.17, JP6.2, JP6.7, JP7.13, JP7.18, JP7.3, JP7.8, JP8.1, JP8.11, JP8.16, JP8.6, LED2.C, LED3.4, R3.2, R5.1, SJ1.2, SW1.2, SW1.MT1, SW1.MT2, U1.2, X1.3, X1.SUPPORT1, X1.SUPPORT2, X3.1, X3.NC1, X3.NC2), SJ3.2

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
