# Circuit diagrams

The [magnetic tile ADC](../../../parts/functional_block_analog_adc/example/example_0001/README.md) and the [AP2112K regulator](../../../parts/functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/example_0002/README.md) illustrate the two evidence levels.

Start with a reconciled board analysis. The square builder verifies its SHA-256 and board identity. Each circuit keeps the technical family ID and its permanent example number. The maker and original design key remain provenance. Layouts stay under the same example. Each numbered circuit diagram identifies the board it illustrates. Read the table for placement-specific differences.

## What a capacitor belongs to

- **Recorded** means the IC and capacitor already share a harvested block. Require a single supply role on the same rail and ground. An explicit regulator IN or OUT pin identifies the side. The connection is derived from the recorded nets.
- **Inferred** means a separate two-pin bypass capacitor has an unambiguous nearby supply pad on the same net with the same ground. The nearest candidate must be a primary IC at most 3.5 mm away. A competing candidate must be more than 1.3 times as far away. Missing positions, ties and competing support ICs prevent attribution. This is a placement heuristic, not confirmation of design intent.
- Leave other bypass capacitors at rail level. A bypass alone does not qualify a board for the broad power supply filter. Its precise bypass family remains searchable.
- Do not change pin ownership, source design IDs, historical review status or raw evidence. An example's `bypass` array references the original source blocks. Compare `reference`, `owner`, `supply_pin`, `rail`, `return_net`, `basis` and optional `distance_mm`. The MCP board block detail returns these relationships in `view=children`.

## Rebuild

Use the [numbered examples procedure](../examples/README.md). Run the square index before both publishers. It provides one shared set of group names, support assignments and example addresses for board READMEs, circuit diagrams and the interactive square. Verify with `python -m boards.functional_blocks.squares.check` and `python -m pytest tests/test_functional_block_circuits.py`. No CAD conversion or publishing is required.
