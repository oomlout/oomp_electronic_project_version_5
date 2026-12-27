# Hardware/Proto_Pedal

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **9 of 17 eligible references (52.9%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 126 other references. The PCB contains 126 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C in | DUAL-CAP | Component family was inferred, but package size was not. |
| C2 | C out | DUAL-CAP | Component family was inferred, but package size was not. |
| JP2 | INPUT JACK | AUDIO-JACK-.25-INCH-HORIZ-PTH | No supported OOMP component family could be inferred. |
| JP4 | POWER_JACK_TIP_NEGATIVE | POWER-BARRELJACK-PTH-LOCK-FIXED | No supported OOMP component family could be inferred. |
| JP17 | OUTPUT JACK | AUDIO-JACK-.25-INCH-HORIZ-PTH | No supported OOMP component family could be inferred. |
| Q1 | 2.5A/30V | SOT23-3 | Component family was inferred, but package size was not. |
| R4 | BRT | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-3PDT | STOMP-SWITCH-3PDT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Proto_Pedal)


<!-- catalogue-blocks:start -->
## Functional blocks

The three S1 poles select FX_IN, FX_OUT and status. TP7 labelled Out Ring is ground. TP3 reaches the output ring. JP34 and JP35 are independent strips, separate from VCC and ground.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

106 blocks · 649 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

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
