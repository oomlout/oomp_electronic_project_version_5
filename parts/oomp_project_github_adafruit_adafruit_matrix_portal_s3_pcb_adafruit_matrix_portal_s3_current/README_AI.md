<!-- oomp:reference:start -->
# Adafruit Matrix Portal S3

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_matrix_portal_s3_pcb_adafruit_matrix_portal_s3_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_matrix_portal_s3_pcb_adafruit_matrix_portal_s3_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7b5da21c944a13c1ab261a3509d77b11085f44810ea7244cf08c7911ecb0245a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_controller_adafruit` · partial · machine · 278 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm both buffer variants. The 74AHCT245 value conflicts with 74LCX245 symbols in the +5V path. Confirm U2 AP2112K versus LP2985.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_matrix_portal_s3_pcb_adafruit_matrix_portal_s3_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Serial and I/O | RXI, TXO, TXD0, BOOT0 and reset share this row with A1 through A4. Verify boot state. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B21) | RGB matrix | CLK and six color paths reach U5. LAT and OE reach U1. Verify M1_E8 and M1_E16 mapping. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B22) | RGB matrix | CLK and six color paths reach U5. LAT and OE reach U1. Verify M1_E8 and M1_E16 mapping. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B31)

Input side · U3.4

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
