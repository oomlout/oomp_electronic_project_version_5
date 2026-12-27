<!-- oomp:reference:start -->
# Spark Fun Blynk Board ESP8266

[Definition](../../config/part_details/oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b792d2e0df42466ac24549208864f9adb50c858e9114225cc69ff3ad0559929a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_wireless_sparkfun` · proposed · machine · 254 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP11](oomp_normalized/presentation/functional_blocks.html#B42) | U0TXO contact | DNP. U0TXO shares the clip pad at JP10. Pair with JP9 for serial. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B43) | GPIO5 contact | DNP. GPIO5 shares the clip pad at JP12. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B44) | GPIO12 contact | DNP. GPIO12 shares the clip pad at JP16. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B45) | GPIO13 contact | DNP. GPIO13 shares the clip pad at JP18. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B46) | ADC-IN contact | DNP. ADC-IN shares the clip pad at JP20. |
| [JP23](oomp_normalized/presentation/functional_blocks.html#B47) | GPIO15 contact | DNP. GPIO15 shares the clip pad at JP22. |
| [JP25](oomp_normalized/presentation/functional_blocks.html#B48) | GPIO16 contact | DNP. GPIO16 shares the clip pad at JP24. |
| [JP27](oomp_normalized/presentation/functional_blocks.html#B49) | 0/BUTTON contact | DNP. 0/BUTTON shares the clip pad at JP26. |
| [JP28](oomp_normalized/presentation/functional_blocks.html#B50) | Reset contact | DNP. RESET reaches U2. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B51) | VIN contact | DNP. VIN shares the clip pad at JP2. |
| [JP30](oomp_normalized/presentation/functional_blocks.html#B52) | Sensor bus | DNP. 2/SDA and 14/SCL reach U6 alongside VCC and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B53) | VCC contact | DNP. VCC shares the clip pad at JP4. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B54) | GND contact | DNP. GND shares the clip pad at JP6. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B55) | U0RXI contact | DNP. U0RXI shares the clip pad at JP8. Pair with JP11 for serial. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D4](oomp_normalized/presentation/functional_blocks.html#B57)

Input side · U2.16

Output side · JP14.3
<!-- catalogue-blocks:end -->
