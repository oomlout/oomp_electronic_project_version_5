# From board pattern to component role

**Proposed GitHub README structure** · [Board pattern](board_pattern/README.md) → [Functional block](functional_block/README.md) → [Component role](component_role/README.md) → [Matched part](https://oom.lt/electronic_resistor_0402_10000_ohm)

Both QT Py boards use the same 10 kΩ resistor for reset. On the CH552 it pulls the signal down. On the CH32 it pulls the signal up. A useful block page should explain that difference before asking the reader to look up the resistor.

## What exists today

| Layer | What the catalogue records | What a reader still needs |
|---|---|---|
| [Board pattern](../../../../navigation/board_pattern/README.md) | The overall job of the board, such as an MCU breakout. The harvest records a path on 1,873 boards. | A short definition, required circuits, how they connect, and why an example qualifies. |
| [Functional block](../../../../docs/functional_blocks/README.md) | 36,572 instances across 32 top-level functions. Each instance can carry a design path, references, pins, nets and layout. | What the circuit does, how to recognise it, and which implementation choices matter. |
| [Design and layout](../../../../parts/functional_block_power_supply_linear_regulator_ap2112k/example/example_0026/README.md) | 27,736 distinct design paths. 3,229 occur on more than one board. One design can have several placements. | A comparison that says what stayed electrically the same and what changed. |
| Component role | Some nested records already name a job, such as reset bias. Other records stop at a broad term such as resistor or capacitor. | A reusable definition, a wiring test, an example and a counterexample. |
| Physical part | References, values, footprints and OOMP matches or candidates. | A way to look up how the same part is used in different circuits. |

Counts come from the [square index](../../squares/index.js) and [reconciliation table](../../harvest/catalogue/reconciliation/boards.csv). The 1,883 boards comprise 1,639 complete, 230 partial and 14 non-electrical records. The ten earlier boards contribute block examples. Their pattern fields in the square index are empty. The [earlier definitions](../../../../config/functional_blocks/board_patterns.yaml) include separately curated examples.

### How much classification is automatic?

The [harvest classifier](../../../../boards/functional_blocks/catalogue/partition/working.py) produces 598 distinct assigned paths under 113 first-level names. Of those paths, 595 end in a maker. The [path audit](../patterns/pattern-paths.csv) leaves 472 distinct paths after stripping that suffix alone. Most assignments have yet to be tested against explicit module requirements.

The [two prototype rules](../../../../boards/functional_blocks/pattern_preview/patterns.yaml) cover three examples. Their proposed placement can differ from the recorded one. SparkFun’s WS2812B remains under `lighting/sparkfun` in the harvest. The prototype places it with the ring under `lighting/addressable_led`.

Keep one primary browse path for each supported purpose, retain every evidenced secondary capability and preserve the existing IDs as aliases. Use maker and form factor as filters. When a board meets multiple independent definitions, record all qualifying patterns and review the primary placement.

## How to read the proposed pages

| Start here | First question | Then follow |
|---|---|---|
| [MCU breakout](board_pattern/README.md) | What must the assembled board do? | The circuit that supplies a capability |
| [Reset circuit](functional_block/README.md) | What signal changes, and what makes it change? | A generic job within the circuit |
| [Reset bias resistor](component_role/README.md) | Why is this resistor here? | The exact board reference, pins and matched part |
| [Example records](examples.yaml) | What evidence should the generator keep? | Proposed definitions and bindings |

Put the explanation and one compact comparison at the top of each README. Keep the full ID accessible. Use ordinary Markdown links and headings, including links back up the hierarchy. Put the long reference list, evidence files and generation history further down or in README_AI.md. All three example pages work without scripts or images.

## Where to store the definitions

| Proposed path | Authoritative content |
|---|---|
| `config/functional_blocks/component_roles/<role_id>/working.yaml` | Name, purpose, valid component families, connection tests, exclusions and uncertainty rules. |
| `config/functional_blocks/block_definitions/<block_id>/working.yaml` | Purpose, ports, required or optional roles, alternative implementations and child circuits. |
| `config/part_details/<project_id>/working.yaml` | Reviewed exceptions or manual role bindings above the generated CAD marker. |
| `parts/component_role_<…>/` | Generated working.yaml, README.md and README_AI.md with examples and reverse links. |
| `navigation/component_role/<…>/README.md` | Generated role index. Link back to every block family using the role. |

Keep the reusable role separate from the board instance. The block definition owns necessity and quantity. The instance owns its reference, pins, nets, direction, evidence and confidence. The electronics library owns the component specification. A role adds meaning to an existing assignment without taking ownership of any pins.

## Suggested first pass

[Start with twelve roles across five families](starter_roles.yaml). Each proposed role includes a purpose, a recognition check and an exclusion.

| Circuit | Proposed roles | What to check first |
|---|---|---|
| [Reset](functional_block/README.md) | Reset switch, [reset bias resistor](component_role/README.md) | Which rail sets the resting state and what happens when the switch closes? |
| Power supply | Regulating element, input bypass capacitor, output bypass capacitor | Which side of the regulator does each capacitor serve? Check local placement too. |
| Indicator | Indicator LED, LED current-limiting resistor | Does the same current flow through both parts? |
| I²C | Bus pull-up resistor, address strap | Is the component on SDA or SCL, or on an address-select input? |
| USB | Receptacle, USB-C CC termination resistor, data-line protection device | Which pins are connected? Does this connector carry data or just power? |

### Trial order

1. Start with reset bias. There are **312 reset blocks on 307 boards**. Check both pull directions, switches with internal bias, and networks without enough evidence to assign a role.
2. Try input and output bypass on **840 linear regulator blocks across 723 boards**. The Adafruit B6 input capacitors and separate B11 output-rail capacitor test cross-block references. Shared rails alone cannot establish local intent.
3. Try CC termination on **471 USB connector blocks across 429 boards**. First identify the connector type. Require the actual CC-to-return path before attributing a resistor to that job.

These are review populations. The examples do not imply that every instance contains the proposed role. No new public IDs have been allocated.
