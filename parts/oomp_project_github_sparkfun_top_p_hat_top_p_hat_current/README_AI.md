<!-- oomp:reference:start -->
# Top p HAT

[Definition](../../config/part_details/oomp_project_github_sparkfun_top_p_hat_top_p_hat_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_top_p_hat_top_p_hat_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6efda2e03c3e1a5264caca9094b0c834b29520ad722f12e857f0d26660874c53`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_display_audio_sparkfun` · proposed · machine · 235 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_top_p_hat_top_p_hat_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B19) | Pi host | SDA and SCL are shared. SCK, SDI and SDO reach J3. ADC-DAT, DAC-DAT, BCLK and DAC-LRC carry audio. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D1](oomp_normalized/presentation/functional_blocks.html#B23) → [D2](oomp_normalized/presentation/functional_blocks.html#B24) → [D3](oomp_normalized/presentation/functional_blocks.html#B25) → [D4](oomp_normalized/presentation/functional_blocks.html#B26) → [D5](oomp_normalized/presentation/functional_blocks.html#B27) → [D6](oomp_normalized/presentation/functional_blocks.html#B28)

Input side · TP7.P$1, U1.32

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
