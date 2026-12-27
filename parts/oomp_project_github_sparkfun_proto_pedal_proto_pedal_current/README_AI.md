<!-- oomp:reference:start -->
# Proto Pedal

[Definition](../../config/part_details/oomp_project_github_sparkfun_proto_pedal_proto_pedal_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_proto_pedal_proto_pedal_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a12790d2926ae2350460314ca69dfe888fd23ff7ce1cf3dab3fa5cb8a1b938b7`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_effects_sparkfun` · proposed · machine · 649 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_proto_pedal_proto_pedal_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP15](oomp_normalized/presentation/functional_blocks.html#B9) | Ground tie | Both holes join the pedal ground shared with JP2 and JP17. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B10) | Ground tie | Both holes join the pedal ground shared with JP2 and JP17. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B11) | Ground tie | Both holes join the pedal ground shared with JP2 and JP17. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B12) | Three paired holes | Three separate prototype nets reach JP25 by matching pin number. |
| [JP22](oomp_normalized/presentation/functional_blocks.html#B13) | Three paired holes | Three separate prototype nets reach JP26 by matching pin number. |
| [JP23](oomp_normalized/presentation/functional_blocks.html#B14) | Three paired holes | Three separate prototype nets reach JP27 by matching pin number. |
| [JP25](oomp_normalized/presentation/functional_blocks.html#B15) | Three paired holes | Three separate prototype nets reach JP21 by matching pin number. |
| [JP26](oomp_normalized/presentation/functional_blocks.html#B16) | Three paired holes | Three separate prototype nets reach JP22 by matching pin number. |
| [JP27](oomp_normalized/presentation/functional_blocks.html#B17) | Three paired holes | Three separate prototype nets reach JP23 by matching pin number. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B18) | Auxiliary rail | VCC, ground and VAUX link the two prototyping sites. VAUX has no onboard source. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B19) | Auxiliary rail | VCC, ground and VAUX link the two prototyping sites. VAUX has no onboard source. |
| [JP91](oomp_normalized/presentation/functional_blocks.html#B20) | Three paired holes | Three separate prototype nets reach JP95 by matching pin number. |
| [JP92](oomp_normalized/presentation/functional_blocks.html#B21) | Three paired holes | Three separate prototype nets reach JP96 by matching pin number. |
| [JP93](oomp_normalized/presentation/functional_blocks.html#B22) | Three paired holes | Three separate prototype nets reach JP97 by matching pin number. |
| [JP95](oomp_normalized/presentation/functional_blocks.html#B23) | Three paired holes | Three separate prototype nets reach JP91 by matching pin number. |
| [JP96](oomp_normalized/presentation/functional_blocks.html#B24) | Three paired holes | Three separate prototype nets reach JP92 by matching pin number. |
| [JP97](oomp_normalized/presentation/functional_blocks.html#B25) | Three paired holes | Three separate prototype nets reach JP93 by matching pin number. |
| [JP20](oomp_normalized/presentation/functional_blocks.html#B26) | VCC strip | Thirty VCC holes share the switched rail from Q1. |
| [JP24](oomp_normalized/presentation/functional_blocks.html#B27) | Ground strip | Thirty holes connect the prototype area to pedal ground. |
| [JP34](oomp_normalized/presentation/functional_blocks.html#B28) | Common strip | Thirty holes share one private prototype net. No assigned external signal. |
| [JP35](oomp_normalized/presentation/functional_blocks.html#B29) | Common strip | Thirty holes share one private prototype net. No assigned external signal. |
| [JP90](oomp_normalized/presentation/functional_blocks.html#B30) | Ground strip | Thirty holes connect the prototype area to pedal ground. |
| [JP94](oomp_normalized/presentation/functional_blocks.html#B31) | VCC strip | Thirty VCC holes share the switched rail from Q1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B32) | Pedal prototyping | VCC from Q1 and ground with seven individually open pads for an effects circuit. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B33) | Pedal prototyping | VCC from Q1 and ground with seven individually open pads for an effects circuit. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B34) | Pedal prototyping | VCC from Q1 and ground with seven individually open pads for an effects circuit. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B35) | Pedal prototyping | VCC from Q1 and ground with seven individually open pads for an effects circuit. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B36) | Pedal prototyping | VCC from Q1 and ground with seven individually open pads for an effects circuit. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B37) | Pedal prototyping | VCC from Q1 and ground with seven individually open pads for an effects circuit. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B38) | Pedal prototyping | VCC from Q1 and ground with seven individually open pads for an effects circuit. |
| [JP28](oomp_normalized/presentation/functional_blocks.html#B39) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP29](oomp_normalized/presentation/functional_blocks.html#B40) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP30](oomp_normalized/presentation/functional_blocks.html#B41) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP31](oomp_normalized/presentation/functional_blocks.html#B42) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP32](oomp_normalized/presentation/functional_blocks.html#B43) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP33](oomp_normalized/presentation/functional_blocks.html#B44) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP36](oomp_normalized/presentation/functional_blocks.html#B45) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP37](oomp_normalized/presentation/functional_blocks.html#B46) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP38](oomp_normalized/presentation/functional_blocks.html#B47) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP39](oomp_normalized/presentation/functional_blocks.html#B48) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP40](oomp_normalized/presentation/functional_blocks.html#B49) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP41](oomp_normalized/presentation/functional_blocks.html#B50) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP42](oomp_normalized/presentation/functional_blocks.html#B51) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP43](oomp_normalized/presentation/functional_blocks.html#B52) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP44](oomp_normalized/presentation/functional_blocks.html#B53) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP45](oomp_normalized/presentation/functional_blocks.html#B54) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP46](oomp_normalized/presentation/functional_blocks.html#B55) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP47](oomp_normalized/presentation/functional_blocks.html#B56) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP48](oomp_normalized/presentation/functional_blocks.html#B57) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP49](oomp_normalized/presentation/functional_blocks.html#B58) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP50](oomp_normalized/presentation/functional_blocks.html#B59) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP51](oomp_normalized/presentation/functional_blocks.html#B60) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP52](oomp_normalized/presentation/functional_blocks.html#B61) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP53](oomp_normalized/presentation/functional_blocks.html#B62) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP54](oomp_normalized/presentation/functional_blocks.html#B63) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP55](oomp_normalized/presentation/functional_blocks.html#B64) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP56](oomp_normalized/presentation/functional_blocks.html#B65) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP57](oomp_normalized/presentation/functional_blocks.html#B66) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP58](oomp_normalized/presentation/functional_blocks.html#B67) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP59](oomp_normalized/presentation/functional_blocks.html#B68) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP60](oomp_normalized/presentation/functional_blocks.html#B69) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP61](oomp_normalized/presentation/functional_blocks.html#B70) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP62](oomp_normalized/presentation/functional_blocks.html#B71) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP63](oomp_normalized/presentation/functional_blocks.html#B72) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP64](oomp_normalized/presentation/functional_blocks.html#B73) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP65](oomp_normalized/presentation/functional_blocks.html#B74) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP66](oomp_normalized/presentation/functional_blocks.html#B75) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP67](oomp_normalized/presentation/functional_blocks.html#B76) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP68](oomp_normalized/presentation/functional_blocks.html#B77) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP69](oomp_normalized/presentation/functional_blocks.html#B78) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP70](oomp_normalized/presentation/functional_blocks.html#B79) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP71](oomp_normalized/presentation/functional_blocks.html#B80) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP72](oomp_normalized/presentation/functional_blocks.html#B81) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP73](oomp_normalized/presentation/functional_blocks.html#B82) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP74](oomp_normalized/presentation/functional_blocks.html#B83) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP75](oomp_normalized/presentation/functional_blocks.html#B84) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP76](oomp_normalized/presentation/functional_blocks.html#B85) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP77](oomp_normalized/presentation/functional_blocks.html#B86) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP78](oomp_normalized/presentation/functional_blocks.html#B87) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP79](oomp_normalized/presentation/functional_blocks.html#B88) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP80](oomp_normalized/presentation/functional_blocks.html#B89) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP81](oomp_normalized/presentation/functional_blocks.html#B90) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP82](oomp_normalized/presentation/functional_blocks.html#B91) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP83](oomp_normalized/presentation/functional_blocks.html#B92) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP84](oomp_normalized/presentation/functional_blocks.html#B93) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP85](oomp_normalized/presentation/functional_blocks.html#B94) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP86](oomp_normalized/presentation/functional_blocks.html#B95) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP87](oomp_normalized/presentation/functional_blocks.html#B96) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP88](oomp_normalized/presentation/functional_blocks.html#B97) | Common strip | Five holes share one private prototype net. No assigned external signal. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B98) | Battery option | Battery leads reach JP2 ring and the JP4 switched sleeve contact. Check plug state. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B99) | External LED | LEDA comes through R4 from the S1 status pole. The second pin is ground. |
| [JP89](oomp_normalized/presentation/functional_blocks.html#B100) | Common strip | Five holes share one private prototype net. No assigned external signal. |
<!-- catalogue-blocks:end -->
