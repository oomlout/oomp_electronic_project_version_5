# Wave C correction review

Ten corrections pass the scoped electrical review. Six require explicit exceptions. The [per-board evidence](C-corrections.json) records each decision, source fingerprints, affected pins, nested roles and reuse limits. This review does not approve assembly, ratings or continuity.

I recomputed the 16 requested partitions twice from the queue using `partition(row, inspect(row), decisions.get(short, {}))`. Both passes produced identical `ledger.hash_object(d)` values. I used the in-memory results independently of the saved catalogue analyses. Checks covered 782 terminal assignments, 198 diagram links and 182 original PCB groups with 745 distinct assigned contacts.

I expanded packaged EAGLE pinrefs to all pads on 13 boards. The remaining three had matching original and converted KiCad text after line-ending normalization. I compared original pad assignments with saved schematic exports and routing groups. The first comparison counted duplicate J4.GND and J4.VBUS pads on eea23a as separate logical terminals. The rerun retained both physical instances of each and verified their common nets. The DS3231 export is the sole remaining terminal difference.

| Short IDs | Disposition and limits |
| --- | --- |
| 90f004, a43686, 7970c5 | Accept illumination as a sensor subcircuit. Both Flora designs use INT on Q3.1. The third uses JP1.7 LED_EN and adds R5 with value TBD. |
| 69f007, b6a500, 0cc5a5 | Accept TMP102, ADXL345 and MPU6050 from the EAGLE devicesets. Retain the original device suffixes in the evidence. |
| 522cc1, f7782f | Accept the resistor pairs and shared VDDIO link. Preserve the different resistor values and separate supply links. |
| 256672 | Accept the J1 auxiliary header split, J2/J4/J5 primary group and R1/R7/J3 pull-ups. |
| 4dc7a7 | Accept U1.7 CS0 through R6 to the single-pad TO_CAP_PLATE net with assigned copper. |
| 31610c, a4c0ba | Retain the SCD4X family and assembly exception. Product ID paste selects different variants while U1 remains SCD40/1 on both. |
| 17f708, eea23a | Keep the LIS3DHTR match as a candidate and the fingerprint device unresolved. Project markings and component fields disagree. |
| 2bef46 | Retain the U3 MIC5219 3.3V value and the 2.8V output net as conflicting evidence. |
| 4afe56 | Retain the [eight exported NC pin differences](C-alias.md) on IC2.5–12. Both original files and the converted PCB assign GND. |
