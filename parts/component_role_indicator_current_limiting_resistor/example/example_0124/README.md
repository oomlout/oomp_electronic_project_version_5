<!-- atlas-category:start -->
# LED current-limiting resistor · Conway Game of Life 1.3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0124 · 27263e

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_conway_game_of_life_kit_conway_game_of_life_1_3_current/README.md) · [Board pattern](../../../board_pattern_lighting_matrix/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_conway_game_of_life_kit_conway_game_of_life_1_3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | R-US_0207/10 | 1 → Net-(IC1-(CLKO/ICP1)PB0), 2 → Net-(LED1-PadA) | Only LED1 and R1 share Net-(LED1-PadA) | [B1](../../../functional_block_indicator_activity/example/example_0043/README.md) |
| R10 | R-US_0207/10 | 1 → Net-(IC1-PD1(TXD)), 2 → Net-(LED10-PadA) | Only LED10 and R10 share Net-(LED10-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0051/README.md) |
| R11 | R-US_0207/10 | 1 → Net-(IC1-PD2(INT0)), 2 → Net-(LED11-PadA) | Only LED11 and R11 share Net-(LED11-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0052/README.md) |
| R12 | R-US_0207/10 | 1 → Net-(IC1-PD3(OC2B/INT1)), 2 → Net-(LED12-PadA) | Only LED12 and R12 share Net-(LED12-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0053/README.md) |
| R13 | R-US_0207/10 | 1 → Net-(IC1-PD4(XCK/T0)), 2 → Net-(LED13-PadA) | Only LED13 and R13 share Net-(LED13-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0054/README.md) |
| R14 | R-US_0207/10 | 1 → Net-(IC1-PD5(OC0B/T1)), 2 → Net-(LED14-PadA) | Only LED14 and R14 share Net-(LED14-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0055/README.md) |
| R15 | R-US_0207/10 | 1 → Net-(IC1-PD6(OC0A/AIN0)), 2 → Net-(LED15-PadA) | Only LED15 and R15 share Net-(LED15-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0056/README.md) |
| R16 | R-US_0207/10 | 1 → Net-(IC1-PD7(AIN1)), 2 → Net-(LED16-PadA) | Only LED16 and R16 share Net-(LED16-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0057/README.md) |
| R2 | R-US_0207/10 | 1 → Net-(IC1-(OC1A)PB1), 2 → Net-(LED2-PadA) | Only LED2 and R2 share Net-(LED2-PadA) | [B9](../../../functional_block_indicator_activity/example/example_0058/README.md) |
| R3 | R-US_0207/10 | 1 → Net-(IC1-(SS/OC1B)PB2), 2 → Net-(LED3-PadA) | Only LED3 and R3 share Net-(LED3-PadA) | [B10](../../../functional_block_indicator_activity/example/example_0044/README.md) |
| R4 | R-US_0207/10 | 1 → MOSI, 2 → Net-(LED4-PadA) | Only LED4 and R4 share Net-(LED4-PadA) | [B11](../../../functional_block_indicator_activity/example/example_0045/README.md) |
| R5 | R-US_0207/10 | 1 → MISO, 2 → Net-(LED5-PadA) | Only LED5 and R5 share Net-(LED5-PadA) | [B12](../../../functional_block_indicator_activity/example/example_0046/README.md) |
| R6 | R-US_0207/10 | 1 → SCK, 2 → Net-(LED6-PadA) | Only LED6 and R6 share Net-(LED6-PadA) | [B13](../../../functional_block_indicator_activity/example/example_0047/README.md) |
| R7 | R-US_0207/10 | 1 → Net-(IC1-(XTAL1/TOSC1)PB6), 2 → Net-(LED7-PadA) | Only LED7 and R7 share Net-(LED7-PadA) | [B14](../../../functional_block_indicator_activity/example/example_0048/README.md) |
| R8 | R-US_0207/10 | 1 → Net-(IC1-(XTAL2/TOSC2)PB7), 2 → Net-(LED8-PadA) | Only LED8 and R8 share Net-(LED8-PadA) | [B15](../../../functional_block_indicator_activity/example/example_0049/README.md) |
| R9 | R-US_0207/10 | 1 → Net-(IC1-PD0(RXD)), 2 → Net-(LED9-PadA) | Only LED9 and R9 share Net-(LED9-PadA) | [B16](../../../functional_block_indicator_activity/example/example_0050/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
