# Connector classification

[Browse connectors](../../../navigation/functional_block/connector/README.md) · [Physical headers](../../../navigation/functional_block/connector/header/README.md) · [JST](../../../navigation/functional_block/connector/jst/README.md) · [All header signals](../../../navigation/functional_block/connector/header/BY_FUNCTION.md)

Each board, block and reference has one main use and a physical format. Both views link to the same permanent numbered example. Count connector references once, even if one block contains multiple sockets or a header exposes several interfaces.

## Decide what it does

Read the saved header assignments, pin nets and footprint. Apply the first supported purpose.

1. An Arduino shield uses a recognizable full shield arrangement. A Nano or a single strip is insufficient. The recorded pitch is the spacing within a bank. The nonstandard break between banks remains part of the footprint.
2. Use power for rails and returns, and ground for return-only access. Never infer voltage, direction or current capacity from a pitch.
3. Prefer a dedicated programming interface such as SWD or ISP. Use GPIO for general digital breakout pins. Use I²C, SPI or another named bus when one bus explains the connection.
4. For other mixed signal lines, use `power_and_data` if a supply is present and `data` otherwise. Data here includes analog and control signals. Ground alone does not count as a supply. Avoid guessing from an anonymous net. Use the pin evidence to resolve uncertainties.
5. Leave unassigned, ambiguous and unrelated headers in `unclassified`. Keep all the additional recorded roles on the board.

## Measure the physical format

Use the pitch between neighbouring contact centres. A 2 × 5 debug header can be found under [SWD / header / 1_27_mm / dual_row](../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md). Numeric levels use decimal underscores consistently. A single row uses the pitch directly. Multiple rows have a separate level. The contact count is shown in the example table.

Exclude mounting tabs, alternate lands and duplicate castellated lands from row counts. Keep unconnected signal positions. Do not infer pitch on a single pad or force an irregular footprint onto a grid. JST requires footprint or part evidence. Only show a series when named in that evidence. A measured 1 mm pitch alone cannot identify a JST SH connector.

## Reproduce and query

Follow the [square rebuild](../squares/README.md). The index under `circuits[short].connectors[block]` keeps the reference, use, source signal types, footprint, series, pitch, row arrangement, contact count and full navigation path. No additional design IDs are allocated.

In MCP, call `search_board_patterns` with `functions=["connector/gpio/header/2_54_mm/dual_row"]` and group by board. Inspect the matching block with `get_board_blocks`. Check the returned connector reference against the pins before reusing a footprint.
