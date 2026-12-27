<!-- oomp:reference:start -->
# Adafruit Newxie Nine Controller Board - No Displays Included

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_newxie_nine_controller_board_pcb_adafruit_newxie_nine_controller_board_rev_a_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_newxie_nine_controller_board_pcb_adafruit_newxie_nine_controller_board_rev_a_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2a03d34550184b67da27f6ec26cdb3e04f66d51487e9b4021236bf81beff7af8`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_spi_adafruit` · partial · machine · 390 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify ESP32-S3-MINI-1-N4R2 fit against the ESP32-S2-MINI-1 footprint.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_newxie_nine_controller_board_pcb_adafruit_newxie_nine_controller_board_rev_a_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B33) | Display 1 | Paired contacts carry SCK and MOSI, DC, CS1, BL1, 3.3V and ground. RCS1 pulls select up and RBL1 pulls BL down. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B34) | Display 2 | Paired contacts carry SCK and MOSI, DC, CS2, BL2, 3.3V and ground. RCS2 pulls select up and RBL2 pulls BL down. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B35) | Display 3 | Paired contacts carry SCK and MOSI, DC, CS3, BL3, 3.3V and ground. RCS3 pulls select up and RBL3 pulls BL down. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B36) | Display 4 | Paired contacts carry SCK and MOSI, DC, CS4, BL4, 3.3V and ground. RCS4 pulls select up and RBL4 pulls BL down. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B37) | Display 5 | Paired contacts carry SCK and MOSI, DC, CS5, BL5, 3.3V and ground. RCS5 pulls select up and RBL5 pulls BL down. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B38) | Display 6 | Paired contacts carry SCK2 and MOSI2, DC, CS6, BL6, 3.3V and ground. RCS6 pulls select up and RBL6 pulls BL down. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B39) | Display 7 | Paired contacts carry SCK2 and MOSI2, DC, CS7, BL7, 3.3V and ground. RCS7 pulls select up and RBL7 pulls BL down. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B40) | Display 8 | Paired contacts carry SCK2 and MOSI2, DC, CS8, BL8, 3.3V and ground. RCS8 pulls select up and RBL8 pulls BL down. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B41) | Display 9 | Paired contacts carry SCK2 and MOSI2, DC, CS9, BL9, 3.3V and ground. RCS9 pulls select up and RBL9 pulls BL down. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B43)

Input side · U1.38

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
