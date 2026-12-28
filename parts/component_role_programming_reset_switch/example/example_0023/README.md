<!-- atlas-category:start -->
# Reset switch · Adafruit Proto Tripler Pi Cowbell

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0023 · 14819a

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_proto_tripler_pi_cowbell_pcb_adafruit_proto_tripler_pi_cowbell_current/README.md) · [Board pattern](../../../board_pattern_passive_adapter_pico/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_proto_tripler_pi_cowbell_pcb_adafruit_proto_tripler_pi_cowbell_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW1 | RA Tact | 1 → ~{RESET}, 2 → GND, MT1 → GND, MT2 → GND | Switch connects reset to GND | [B23](../../../functional_block_input_switch/example/example_0048/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
