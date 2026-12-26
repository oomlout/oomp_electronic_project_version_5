# Using the OOMP sampling table

This is a sampling aid for designing exercises. It is not a set of verified electrical designs. The table lists all 3,208 IDs from the installed OOMP library manifest. No reference boards or benchmark solutions are included.

## How to choose candidates

1. For a first pass, filter on `status=complete` and `number_sets=match`. Exclude mechanical mounting parts from electrical layout quotas. This leaves 2,759 candidates across 513 layout pairs. Qualify each chosen component for its intended role before using it.
2. Select the primary component class for the exercise. Within it, group by `layout_pair`, then choose a suitable part. The category is the second element of the OOMP ID. Subdivide ICs by their actual function, and group optical, switching and other parts as described in the brief.
3. Where possible use a different circuit topology, pin function or fault when repeating a layout. Separately measure part ID diversity, functional diversity, package diversity and geometry diversity. Record both the number of exercises and the number of committed placements. Replaying the same circuit through two harnesses counts as one underlying exercise.
4. Review exceptions manually. A matching set of numbers cannot establish electrical compatibility. An extra pad may be a tab, shield or thermal pad. Intentional unnumbered mechanical features also occur. Use unresolved examples to teach inspection and calibrated uncertainty.

## Inventory

| Manifest status | Records | Treatment |
|---|---:|---|
| complete | 2,881 | Installed symbol and machine-solder footprint available for comparison |
| partial_approved | 51 | Inspect the approved scope and missing assets |
| needs_review | 142 | Keep out of positive examples until resolved |
| not_applicable | 134 | Exclude from part placement targets |

The 2,881 complete records yield 275 symbol pin layouts, 421 machine pad layouts and 628 combined layout pairs using the definitions below. Of those records, 2,784 have identical nonempty numbering sets. The remaining 97 include 59 connectors, 13 ICs and 25 mounting parts. The inspection flag is not a defect verdict.

| Example category | Complete IDs | Layout pairs |
|---|---:|---:|
| Resistor | 767 | 12 |
| Capacitor | 545 | 27 |
| LED | 166 | 11 |
| Connector | 393 | 194 |
| IC | 541 | 246 |
| Transistor | 182 | 19 |
| Diode | 131 | 30 |

## Fields and limitations

- `oomp_id`, `category`, `status` identify the part and its manifest classification. `symbol`, `machine_footprint` and `hand_footprint` are registered library names when present. A blank is unavailable.
- Only complete entries have computed layout fields. `pin_numbers` and `pad_numbers` count distinct nonempty identifiers. `physical_pads` counts pad records, including duplicates and unnumbered pads. `number_sets` compares the actual identifier sets.
- `pin_layout` groups sorted pin records by number, unit, style and local position including angle. `machine_pad_layout` groups sorted machine-solder pad records by number, type, shape, position, size, drill and layers. `layout_pair` combines these two keys. IDs use short SHA-256 prefixes for grouping.
- The groups are approximate. They ignore electrical names, ratings, body outlines, custom pad details, pin functions and hand-solder geometry. Inspect those separately. Do not use the keys to approve a substitute. Group close variants into the same split even if their layout keys differ slightly.

## Source

Derived from the installed OOMP KiCad library, 24 December 2026. Original checkout revision `c5ff43b25e2c4d5e1251b4f618f35b0ab81f9995`. Source files are the package manifest, `OOMP.kicad_sym` and `OOMP_MachineSolder.pretty`. Manifest SHA-256 is `e86777358cf186cf574bdf738de302d56215ce604ac0bf5366fa3b9a7db8ff27`. Recheck mappings after updating the library.
