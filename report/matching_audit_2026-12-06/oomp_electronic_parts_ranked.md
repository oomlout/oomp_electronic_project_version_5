# Ranked parts to add to OOMP Electronic

The 6 December 2026 audit covered 904 published board reports. The first six candidates cover **137 placed references**. Counts come from the saved run before the matcher fixes. Each board folder counts once per candidate, including separately maintained variants of a design.

Priority reflects confidence in the part identity first, then the number of boards that could reuse the record, then the number of placements. The counts measure potential coverage. Confirm each numbered pad against the board symbol before accepting a match.

## First catalogue additions

| Rank | Part | Boards | Placements | What to check when adding it |
|---:|---|---:|---:|---|
| 1 | **MCP73831T-2ACI/OT** battery charger | 49 | 49 | The boards give the full ordering code and five-lead SOT-23 footprint. Confirm the charge option and pin map. A further 33 boards specify only MCP73831 and need variant evidence. |
| 2 | **DMG2305UX-7** P-channel MOSFET | 24 | 37 | The exact code is in the SparkFun symbol name. Map gate, source and drain to the three SOT-23 pads. |
| 3 | **PRTR5V0U2F** USB protection array | 19 | 20 | Capture the SOT886 footprint and pin map. The existing PRTR5V0U2X entry uses SOT-143. |
| 4 | **MBT3904DW1T1** dual NPN transistor | 14 | 15 | Verify both transistor pinouts in SC70-6 and retain the ordering suffix. |
| 5 | **NCP1117ST50T3G** 5 V regulator | 8 | 8 | Verify the output pin and tab connection on the SOT-223 reflow footprint. |
| 6 | **XC6222B331MR-G** 3.3 V regulator | 6 | 8 | Verify enable polarity and all five pins on the SOT-23-5 footprint. |

Manufacturer references for the two leading parts. [Microchip MCP73831](https://www.microchip.com/en-us/product/mcp73831) · [Diodes DMG2305UX datasheet](https://www.diodes.com/datasheet/download/DMG2305UX.pdf)

## Next candidates, pending variant identification

| Rank | Candidate | Boards | Placements | Evidence needed |
|---:|---|---:|---:|---|
| 7 | **CUSB31-CFM2AX-01-X** USB-C receptacle | 61 | 61 | Find the supplier drawing for this Adafruit land pattern. Compare contacts, shell stakes and cutout with existing OOMP receptacles. |
| 8 | **KMR2** tactile switch | 58 | 73 | Establish force, grounding option and land pattern. The count excludes RKB2, slim and conflicting 6 mm records. |
| 9 | **MIC5225**, fixed 3.3 V | 38 | 38 | Resolve the ordering suffix and confirm the five-lead pinout. Count other output voltages separately. |
| 10 | **4UCON 20329** micro-USB connector | 34 | 34 | Compare the original and V2 lands with the drawing and the existing RocketScream connector. |
| 11 | **SK6805**, 1515 addressable LED | 28 | 28 | Verify the emitting face, data direction, pad order and complete ordering code. |
| 12 | **MBR120**, SOD-123 | 24 | 28 | Verify the suffix, polarity and termination. The count covers the SOD-123 sites only. |
| 13 | **DMG2307L** MOSFET | 18 | 18 | Resolve the ordering suffix and check gate, source and drain. |
| 14 | **DMG3415U**, SOT-23 | 16 | 21 | Start with explicit −7 examples and compare rotated footprints. Count the DFN version separately. |
| 15 | **MAX17048** battery gauge | 15 | 15 | Check package dimensions and the exposed pad across the DFN variants. |

The USB-C land-pattern name is present in the original board source. The KMR2 ordering table distinguishes actuation force and grounding options. [Adafruit source schematic](https://github.com/adafruit/Adafruit-USB-C-Downstream-Breakout/blob/master/Adafruit%20USB%20Type%20C%20Downstream%20Breakout%20rev%20B.sch) · [C&K KMR2 datasheet](https://www.littelfuse.com/assetdocs/littelfuse-ck-tactile-kmr2-series-datasheet?assetguid=f782bfc7-b600-4ab5-8c8d-a2a094a642e3)

## Existing catalogue records needing attention

The AP2127K-3.3 already has an OOMP record and a footprint-qualified matcher rule. For the 25 BAT20J placements, reconcile the manufacturer field first. The SparkFun symbol specifies a 23 V, 1 A diode, ST documents BAT20J with those ratings in SOD-323, and the current OOMP ID names Infineon. [STMicroelectronics BAT20J datasheet](https://www.st.com/resource/en/datasheet/bat20j.pdf)
