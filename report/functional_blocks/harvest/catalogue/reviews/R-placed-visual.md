# Visual review of eight recovered legacy schematics

All eight boards passed the local presentation checks. I inspected all 15 PDF pages, the eight schematic previews with placement markers, and the matching tiles on [R03](../contacts/R03.png), [R04](../contacts/R04.png), [R08](../contacts/R08.png) and [R09](../contacts/R09.png). The [review record](R-placed-visual.json) lists each board, the file hashes, the placements by schematic stamp and the final verification times.

I matched all 116 viewer positions to the original KiCad symbols by stamp, reference, unit, orientation and coordinates. The pages use the original sheet dimensions, including US Letter for the RFD77402 sensor. On the Tiny FPGA programmer, the D+, D- and VUSB probes map to TP1, TP2 and TP3. Four J2 footprints correspond to one schematic connector.

The 430 plotted pad centres agreed with the mapped terminals. I checked 441 component pad positions against the legacy PCB files, including lands outside the terminal groups. The largest coordinate difference was 0.00005 mm. The checks also covered 410 viewer terminals, 446 PDF hierarchy links and 13 header rows with 54 pin assignments in both sets of board documentation.

**Source caveat for `dd607c`**. The Lumenati 3x3 schematic captions put C4 between U6 and U7 and C6 between U4 and U9. On the PCB, C4 is closest to U9 and U4, and C6 to U6 and U7. The PDF reports the two nearest distances for each and limits the pairing to physical proximity. This review makes no claim about exclusive bypass roles or assembly state.
