# Flora ICSP header review

Both G12 Flora originals support JP1 as a physical ISP and SPI programming header. Both use a PINHD-2X3 symbol with the value ICSP and a 2X03 footprint rotated 90 degrees. Each has six through-holes on 2.54 mm centres with 1.016 mm drills. The programming block owns the pins.

| JP1 | Net | Destination on both boards |
|---|---|---|
| 1 | MISO | ATMEGA32U4-AU IC1 pin 11, PB3 |
| 2 | Unassigned | Physical pad present. Neither original file assigns a supply or other net. |
| 3 | SCK | IC1 pin 9, PB1 |
| 4 | MOSI | IC1 pin 10, PB2 |
| 5 | RST | IC1 pin 13 and BOOT switch pads 1 and 3 |
| 6 | GND | Board return including IC1 pins 5, 15, 23, 35 and 43 |

The original IC1 pin 10 text includes PDI/MISO. Both source files route that pad to the net named MOSI and JP1.4. The separate MISO net reaches JP1.1. Preserve the source label and the pin numbers.

The independent check expanded all Eagle gate connections and compared full signal groups against the original board. It also verified the hashes of every recorded input, the six saved pin assignments and named pad nets, all pad separations and every peer of the five connected contacts. The revised header lookup returns one JP1 entry per board under programming/isp, typed isp and spi, with a warning about pin 2. No assembly or continuity test was performed. The f05299 hold for the CN1 MiniB value versus Micro USB package still applies.

## Evidence

### [c3475d](../analysis/c3475d.json)

Checked 2026-12-27T02:47:51.593+00:00 in 0.531 seconds.

- Original schematic `f33af60b5a7223f70ffea9bf2f152d7ab5c1bef4306b00357467267befcf0cd2`
- Original PCB `4f78c6898bd1a6519a4305b3a8dab84009ca690d01dc36bedf26626c8007f116`
- Partition `7edcb65dbda809bff232477bed3f366b7a1bd061324cf7c121ef64f4ddf6362b`
- JP1 evidence `b87b9640a92b0b27d5ae5691ca395fffb58826136ac3dc7191e02d78d52c2bb8`

### [f05299](../analysis/f05299.json)

Checked 2026-12-27T02:47:52.021+00:00 in 0.428 seconds.

- Original schematic `6257a235fab9fe987efef29ebf34f62db44779763ef37cf0f6313433d569b039`
- Original PCB `e23f18df95088712010a5f0bd38a96fdad7972c797877fe4a68cfa300edd6941`
- Partition `e619fa0ce4bfdd840cdad8e56cf08424b5f510699f84ff7caaaf7a2838f03f9a`
- JP1 evidence `7a140bf9c1ac4562893876b9962a31473366cf102d25e92bd05433b49abb22d2`

The local evidence script was run from the repository root with `$env:PYTHONPATH='.'` and `.venv/Scripts/python.exe data_not_in_git/blocks_review/l_early/flora.py`. All inputs stayed read-only.
