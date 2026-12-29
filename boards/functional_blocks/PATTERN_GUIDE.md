# How to classify an OOMP board

[Live patterns](../../navigation/board_pattern/README.md) · [Assignments](../../config/functional_blocks/pattern_membership.yaml) · [Current harvest procedure](AGENTS.md)

Use one of the 24 purpose families. Within sensor, group by the measurement. A shield, an adapter and a breakout may sit together. A dedicated transducer interface belongs under sensor even if the sensing element is external. Record that explicitly, as with the [PMS7003 adapter](../../parts/board_pattern_sensor_environmental_particulate_matter/example/example_0001/README.md). A generic ADC stays in analog unless its inputs and intended use support a dedicated measurement.

Use `display/e_paper` for E Ink and e-paper, `lighting/addressable_led` for commandable light arrays and `interface/usb_uart` for USB serial bridges. Use `clock/realtime` for RTC modules and `drive/relay` for relay boards. Keep the processor family under MCU. Preserve USB type, I²C, SPI, host format and original vendor as separate evidence. Do not classify a controller as lighting merely because it has a status pixel.

Assign each short ID once in the membership file. Keep uncertain projects in `review`. Preserve harvested source names, example reservations and reviewed evidence. Run the [shared build](../build/catalogue/README.md) and compare the resulting pattern counts, links and MCP results.

Start with this sentence and fill in the three blanks.

> A user connects ___ to ___ so that ___.

The last blank describes the board’s main job. The other two describe its external contract. Write them before looking at the old category. A name like “NeoPixel FeatherWing” mixes a product line and a shape. “Turns a host data stream into individually controlled lights” is a testable description.

## Choose a sensor measurement

Use the [measurement definitions](../../config/functional_blocks/sensor_measurements.yaml) and [one assignment per board](../../config/functional_blocks/pattern_membership.yaml). Start with the physical quantity the user needs. Add a method only when it helps compare implementations. The [environmental](../../navigation/board_pattern/sensor/environmental/README.md) and [optical](../../navigation/board_pattern/sensor/optical/README.md) pages show the resulting groups.

- Compare BMP384 boards under atmospheric pressure and BME680 boards under multi-parameter environment. Keep temperature-only instruments under temperature. A temperature reference on a scale leaves the board under load cell.
- Compare light intensity, colour, spectral response and UV separately. Use optical → distance → time of flight for optical flight-time ranging. Keep ultrasonic ranging separate. Use heart rate for pulse monitors and temperature for infrared thermometers.
- Separate CO₂ measurement from estimated CO₂ equivalent. Use the [Winsen MQ guide](https://www.winsen-sensor.com/mq-sensor.html) to check nominal gas targets against the actual model. Cross-sensitivity means the category alone cannot establish selectivity.
- When evidence only supports the parent, assign there. Record disputed identities and external sensing heads. An inherited role can be absent when the element is external.
- On a move, keep the historical example number reserved. Regenerate the square index, pattern pages and navigation. Check both parent and leaf searches, the comparison table and the [address crosswalk](../../report/functional_blocks/pattern_moves.csv).

## What belongs where

| Question | Store it as | Example |
|---|---|---|
| What does the assembled board do for its user? | One primary board pattern | `lighting/addressable_led` |
| What smaller circuits perform that job? | Functional blocks and their children | Pixel chain, data access, bypass |
| What other capabilities can someone search for? | Secondary functions and relationships | Contains a pixel, exposes SPI, drives an external strip |
| How is the circuit implemented? | Design ID with its layout examples | Keep the existing OOMP ID, vendor and board of origin |
| What physical parts and terminals are involved? | References, units, pins, pads and nets | U1.4 on DI, U1.2 on DO |
| Who made it and what shape is it? | Filters | SparkFun, ring, shield, 12 pixels, revision |
| How certain are we? | Separate evidence and review fields | Proposed pattern, reviewed partition, disputed fitted part |

Keep the primary path vendor-neutral. A vendor filter must leave the same path selected. Keep original repository names and public OOMP IDs verbatim. A polished display name can be different. Keep a product name such as Qwiic as a connector or compatibility attribute when the evidence supports it.

## Decision tree

1. **Find the actual specimen.** Resolve the full ID and revision. Read the authored board YAML, source manifest, saved conversion, BOM and `analysis/functional_blocks.yaml`. Verify source hashes. Read the original sheets for disputed roles. Check alternate assembly and jumper options. A project title or a fitted-looking image is a search lead.
2. **Is there an electrical circuit?** A verified plate or jig can be non-electrical. Missing netlists, broken outlines and empty BOMs are evidence gaps. Keep them in the review queue. Record an isolated library sheet as such. Do not infer a complete host board.
3. **List the boundaries.** Start at the connectors, pads, physical inputs and outputs. Name every external port, its direction, return and voltage domain where known. Check pins at both ends. Follow series resistors, level translators, isolation, muxes and straps across sheets. A shared power rail alone says very little about purpose.
4. **Trace one end-to-end path for each candidate job.** Identify the input, required conversion or action, and output. For sensors the stimulus is physical. For lights the output can be light. For a bridge identify both interfaces. For an MCU look for programmable resources exposed to the user. Keep clock and data separate. Record actual symbol units, pads and net aliases for each transition.
5. **Choose the narrowest supported pattern.** Match a definition’s required roles, relationships and exclusions. Most boards should have one primary placement. If only the parent is proved, stop there. If two jobs remain equally plausible, record both candidates, what would distinguish them and a review reason. Do not create a new “mixed” category to avoid that decision.
6. **Apply the removal test.** If removing an indicator still leaves a fully useful controller, the indicator is a child block. If removing the pixels leaves a pair of connectors with no intended lighting output, the pixel chain defines the board. This is a diagnostic, always cross-check the boundary evidence.
7. **Separate form and protocol.** A ring, stick, shield and breakout can implement the same lighting purpose. Use a child pattern only if it changes a required role or an external electrical contract that a designer would choose between. An I²C sensor pattern must expose a working path for SDA and SCL. A second interface on the same board belongs in the filter index. Use a shared parent if neither interface is primary.
8. **Look for an existing path before creating one.** Search canonical names, synonyms and component families. Changing maker, board outline, quantity, product branding or PCB placement alone creates no new pattern. A proposed new pattern needs a plain-language definition, its differentiating requirement, an example and a counterexample. An uncommon function can have one example. Require review before allocation.
9. **Record the result.** Keep a separate claim for the identity of a fitted part. A WS2812B versus SK6812 conflict can leave the general pixel function supported. The original conflict stays visible. Preserve review state, raw evidence, original paths, designs and layout history. Only the lead approves catalogue changes.

## Qualifying from a set of modules

A board qualifies when every required role has a verified module and the required relationships hold. Compare the required set with the roles covered by this board. Extra modules are allowed. An input header can carry both data and power. Two independent headers may jointly provide supply and return. One repeated capacitor contributes one bypass role, however many instances are fitted.

1. Define the pattern once. List required roles, acceptable functional taxonomy prefixes, directions and links between roles. Keep optional modules separate. See [the two prototype rules](pattern_preview/patterns.yaml).
2. Bind each role to actual instances. Prove relationships on the same channel or circuit. A processor and a pixel on the same BOM cannot prove external pixel control. Record missing evidence as unknown and keep the candidate open.
3. Evaluate every plausible pattern independently. Retain all proved memberships for queries. A more specific child inherits its parent’s requirements. Show the most specific supported main purpose once in browse navigation. If two unrelated purposes qualify equally, keep both proofs for review.
4. Test by removing a required role and by adding an unrelated module. The first should break qualification unless an alternative instance still provides the role. The second should leave qualification intact.

### Drawing the square

Give each board one square. Divide it into the functional groups actually present. Expand a group in place to show child circuits, then components. Keep the same colour and position as siblings open. Omit absent modules. Preserve the full board pattern, module prefix and exact design IDs, including the original vendor and design suffix. A circuit’s location in the square describes its job. Its linked taxonomy describes its identity. Never rewrite an analog diode’s ID because it sits under Power.

Show the verified component ID inside its tile in the enlarged view. For unresolved references use the CAD value and explicit match status. Link board and block taxonomy segments to GitHub navigation using the stored path array. Read component levels from the electronics web.yaml taxonomy path. When parent navigation is unavailable, link those levels to a clearly scoped local component index. Link confirmed components to oom.lt and the selected circuit to its hosted explorer. Treat a grouped tile as a display choice until a reusable parent module is reviewed.

## A worked definition

**Addressable LED board** · `board_pattern_lighting_addressable_led`

A host can command the light from one or more individually addressable pixels on this board.

- Require an accessible command source, a proved path to the pixel data input, the pixel or chain, and a supply and return. For clocked devices, verify the clock path too. Trace any intermediate controller if the board exposes a higher-level bus.
- Require each claimed downstream pixel to be reachable. Follow DO to DI in signal order. A parallel set of identical data inputs is a fan-out. A ring shape does not imply a closed electrical loop.
- Record external data out, buffering, level shifting, current limiting and bypass where present. An open final output is valid. A single pixel is sufficient. Do not assume one bypass capacitor per pixel.
- Exclude a generic MCU with an onboard status pixel, an ordinary RGB LED with separate current channels, and a controller whose main output drives an external strip. A controller with onboard pixels needs a specific judgement about its principal output.
- Index by signal type, output access, pixel count, supply, physical shape, manufacturer and part family. Keep the same primary location across all makers.

| Board | Evidence | Proposed disposition |
|---|---|---|
| [SparkFun WS2812B](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ws2812_breakout_spark_funws2812b_breakout_current/functional_blocks.html#B3) · 9cb623 | JP1.2 → DI → U1.4. U1.2 → DO → JP2.2. C1 spans VCC and GND. | Addressable LED, one pixel, data out. The current shared header tag needs input and output direction on these individual ports. |
| 178a0c · NeoPixel Ring | JP1 → LED1. Eleven successive links reach LED12 and JP2. JP3 supplies VDD and JP4 is ground. | Same pattern, ring, twelve pixels. |
| 67295b · MEMENTO ring | SENSE2 reaches LED1 via R1. Eight odd-numbered devices end at LED15 with DO open. | Same pattern, no downstream port. |
| 7aa9d2 · LuMini | J2 carries CI and DI into D1. D20 has CO and DO at J4. | Same pattern, clocked data, twenty pixels. |
| 5fe10d · CH552 QT Py | IC1.8 drives LED1.1 on NEOPIX. LED1.3 is open. USB, boot and I/O serve the user-programmable MCU. | MCU breakout. Index the onboard pixel as a secondary feature. |
| f8ff1a · Pixel Shifter | JP4 brings in clock and data. JP1 provides true and inverted data. LED1 is on an optional branch. | Investigate level translation as the primary job. |
| 4eefaa · Qwiic LED Stick | Host I²C, a processor, onboard light output and an expansion port coexist. | Compare the intended host command interface and output before selecting the primary role. |

## Other frequent boundaries

| When the evidence shows | Choose or investigate | Watch for |
|---|---|---|
| A sensing element whose readings reach an external SDA/SCL pair | Sensor by measurement, with an I²C interface | An I²C configuration port on a different product |
| A USB bridge ending in accessible TX and RX | Interface, USB to UART | A USB programmer serving an onboard MCU only |
| A regulated rail exported as the product output | Power, regulator or converter | A sensor’s local 3.3 V regulator |
| Motor supply and logic drive a motor winding output | Drive, motor | An MCU that merely produces PWM |
| Pixel data generation, buffering and external strip outputs | Lighting, pixel controller | An onboard test LED |
| Broadly exposed programmable I/O and programming controls | MCU by processor family | A fixed-purpose sensor board containing firmware |

## Reusable evidence packet

This is a proposed review format. The current generator does not consume it. Store accepted definitions once in a versioned shared registry. Record board-specific proof beside the board’s authored configuration. Make all generated paths a projection of that evidence.

```yaml
project_id: oomp_project_github_sparkfun_ws2812_breakout_spark_funws2812b_breakout_current
primary_pattern: board_pattern_lighting_addressable_led
decision: proposed
reason: External data drives the onboard pixel, with a second header for onward data.
required_roles:
  command_input: [B1]
  light_output: [B3]
  power: [B1, B2]
optional_roles:
  data_output: [B2]
  bypass: [B4]
connections:
  - {from: JP1.2, net: DI, to: U1.4}
  - {from: U1.2, net: DO, to: JP2.2}
  - {net: VCC, contacts: [JP1.3, JP2.3, U1.1, C1.2]}
  - {net: GND, contacts: [JP1.1, JP2.1, U1.3, C1.1]}
facets:
  pixels: 1
  data_out: true
  form: breakout
excluded: [external_strip_controller, discrete_rgb_led]
uncertainty: U1 is named WS2812B in CAD. No confirmed OOMP component ID.
```

During integration bind the packet to the input digests, rule version and independent reviewer receipt. Re-resolve block IDs against the saved references and pins after repartitioning. Fail closed if those references no longer agree.

## Acceptance checklist

- [ ] The primary purpose, external interfaces, required roles and disqualifying evidence are recorded.
- [ ] Every claimed role is bound to real references and any required net paths are proved. A required role may be fulfilled by a port on a larger block.
- [ ] Count each electrical terminal once at a leaf. A shared supply may connect many blocks. A reference may implement several roles. Do not duplicate it to fill a diagram.
- [ ] Separate complete, partial, non-electrical and blocked status. Missing observations remain unknown. Keep unsupported details out of the illustration.
- [ ] Display the same board once under its primary pattern. A secondary search hit says “contains” or “drives”. A parent count deduplicates full board IDs across children.
- [ ] Each diagram level maps back to the same references and pins. Check a single example, a dense board, an open data output and a negative example.
- [ ] Check the hosted page in a browser, including the selected block, and open the standalone copy offline. Test the old IDs and links, the manufacturer filter and an unchanged rerun.
