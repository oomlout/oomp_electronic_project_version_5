<!-- oomp:reference:start -->
# Lu Mini 8 X8

[Definition](../../config/part_details/oomp_project_github_sparkfun_lumini_8x8_lu_mini_8_x8_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_lumini_8x8_lu_mini_8_x8_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4771b7863b0236da78c3c8516f132923549405399d5c0c29cc6cd3c6083cf4d5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_matrix_sparkfun` · proposed · machine · 422 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lumini_8x8_lu_mini_8_x8_current/functional_blocks.html

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D1](oomp_normalized/presentation/functional_blocks.html#B21) → [D2](oomp_normalized/presentation/functional_blocks.html#B32) → [D3](oomp_normalized/presentation/functional_blocks.html#B43) → [D4](oomp_normalized/presentation/functional_blocks.html#B54) → [D5](oomp_normalized/presentation/functional_blocks.html#B65) → [D6](oomp_normalized/presentation/functional_blocks.html#B76) → [D7](oomp_normalized/presentation/functional_blocks.html#B82) → [D8](oomp_normalized/presentation/functional_blocks.html#B83) → [D9](oomp_normalized/presentation/functional_blocks.html#B84) → [D10](oomp_normalized/presentation/functional_blocks.html#B22) → [D11](oomp_normalized/presentation/functional_blocks.html#B23) → [D12](oomp_normalized/presentation/functional_blocks.html#B24) → [D13](oomp_normalized/presentation/functional_blocks.html#B25) → [D14](oomp_normalized/presentation/functional_blocks.html#B26) → [D15](oomp_normalized/presentation/functional_blocks.html#B27) → [D16](oomp_normalized/presentation/functional_blocks.html#B28) → [D17](oomp_normalized/presentation/functional_blocks.html#B29) → [D18](oomp_normalized/presentation/functional_blocks.html#B30) → [D19](oomp_normalized/presentation/functional_blocks.html#B31) → [D20](oomp_normalized/presentation/functional_blocks.html#B33) → [D21](oomp_normalized/presentation/functional_blocks.html#B34) → [D22](oomp_normalized/presentation/functional_blocks.html#B35) → [D23](oomp_normalized/presentation/functional_blocks.html#B36) → [D24](oomp_normalized/presentation/functional_blocks.html#B37) → [D25](oomp_normalized/presentation/functional_blocks.html#B38) → [D26](oomp_normalized/presentation/functional_blocks.html#B39) → [D27](oomp_normalized/presentation/functional_blocks.html#B40) → [D28](oomp_normalized/presentation/functional_blocks.html#B41) → [D29](oomp_normalized/presentation/functional_blocks.html#B42) → [D30](oomp_normalized/presentation/functional_blocks.html#B44) → [D31](oomp_normalized/presentation/functional_blocks.html#B45) → [D32](oomp_normalized/presentation/functional_blocks.html#B46) → [D33](oomp_normalized/presentation/functional_blocks.html#B47) → [D34](oomp_normalized/presentation/functional_blocks.html#B48) → [D35](oomp_normalized/presentation/functional_blocks.html#B49) → [D36](oomp_normalized/presentation/functional_blocks.html#B50) → [D37](oomp_normalized/presentation/functional_blocks.html#B51) → [D38](oomp_normalized/presentation/functional_blocks.html#B52) → [D39](oomp_normalized/presentation/functional_blocks.html#B53) → [D40](oomp_normalized/presentation/functional_blocks.html#B55) → [D41](oomp_normalized/presentation/functional_blocks.html#B56) → [D42](oomp_normalized/presentation/functional_blocks.html#B57) → [D43](oomp_normalized/presentation/functional_blocks.html#B58) → [D44](oomp_normalized/presentation/functional_blocks.html#B59) → [D45](oomp_normalized/presentation/functional_blocks.html#B60) → [D46](oomp_normalized/presentation/functional_blocks.html#B61) → [D47](oomp_normalized/presentation/functional_blocks.html#B62) → [D48](oomp_normalized/presentation/functional_blocks.html#B63) → [D49](oomp_normalized/presentation/functional_blocks.html#B64) → [D50](oomp_normalized/presentation/functional_blocks.html#B66) → [D51](oomp_normalized/presentation/functional_blocks.html#B67) → [D52](oomp_normalized/presentation/functional_blocks.html#B68) → [D53](oomp_normalized/presentation/functional_blocks.html#B69) → [D54](oomp_normalized/presentation/functional_blocks.html#B70) → [D55](oomp_normalized/presentation/functional_blocks.html#B71) → [D56](oomp_normalized/presentation/functional_blocks.html#B72) → [D57](oomp_normalized/presentation/functional_blocks.html#B73) → [D58](oomp_normalized/presentation/functional_blocks.html#B74) → [D59](oomp_normalized/presentation/functional_blocks.html#B75) → [D60](oomp_normalized/presentation/functional_blocks.html#B77) → [D61](oomp_normalized/presentation/functional_blocks.html#B78) → [D62](oomp_normalized/presentation/functional_blocks.html#B79) → [D63](oomp_normalized/presentation/functional_blocks.html#B80) → [D64](oomp_normalized/presentation/functional_blocks.html#B81)

Input side · J11.P$1, J11.P$2, J12.P$1, J12.P$2

Output side · J15.P$1, J15.P$2, J16.P$1, J16.P$2
<!-- catalogue-blocks:end -->
