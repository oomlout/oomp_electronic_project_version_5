# emonHP Mini Interface Board v1.1

A Raspberry Pi add-on board for the [OpenEnergyMonitor](https://openenergymonitor.org) emonHP
heat pump monitoring system. It adds an RFM69CW radio, two DS18B20 temperature sensor inputs,
a digital input, an OLED display header, a push button, a CH32V003 microcontroller that shows a
boot splash screen, and a USB-C power input for the Pi.

| Assembled on a Raspberry Pi 4 | Top | Bottom | Isometric |
|---|---|---|---|
| ![Assembled board](docs/images/emonhp_v1_photo.jpg) | ![Top view](docs/images/emonhp_v1_3d_top.png) | ![Bottom view](docs/images/emonhp_v1_3d_bottom.png) | ![Isometric view](docs/images/emonhp_v1_3d_iso.png) |

The top, bottom and isometric views are populated 3D renders with the copper
tracks showing through the solder mask (the OLED display is not modelled);
regenerate them with `scripts/3d/render.sh`.

The schematic is in [docs/emonhp_v1_schematic.pdf](docs/emonhp_v1_schematic.pdf).

## Used in the emonHP

Since February 2025, the emonHP datalogger has been a Raspberry Pi 4 fitted with this board, in
the emonHP-branded aluminium enclosure. Kits supplied before then used an emonPi2, which has the
same Raspberry Pi pinout and runs the same software.

- [emonHP documentation](https://docs.openenergymonitor.org/emonhp/index.html): installation,
  setup and troubleshooting
- [emonHP hardware](https://docs.openenergymonitor.org/emonhp/hardware.html): the board in the kit
- [emonHP technical guide](https://docs.openenergymonitor.org/emonhp/technical.html): emonHub
  configuration (`emonhp.default.emonhub.conf`) and the Raspberry Pi boot settings for this board

## Features

- **RFM69CW radio** on the Pi's SPI bus, with a right-angle SMA antenna connector.
- **2 × DS18B20 one-wire temperature inputs** (CN1, CN2) with a 4.7 kΩ pull-up. These are
  3-pin, 3.5 mm terminals: GND, data, 3.3 V.
- **Digital input** (CN3, silk "GND DIGITAL 3.3V"), for example for a DHW (hot water) signal.
- **OLED header** (J7): SDA, SCL, 3.3 V, GND, for a 4-pin I²C OLED module.
- **Push button** (S1) with a 10 kΩ pull-up.
- **CH32V003J4M6** 8-pin RISC-V microcontroller on the I²C bus. It drives the OLED to show a
  splash screen while the Raspberry Pi boots, before the Pi's own software takes over the
  display. J1 is its programming header (3.3 V, GND, SWIO). Its firmware is not yet in this
  repository.
- **USB-C power input** (USB PWR) that feeds the Pi's 5 V rail through the header.
- The board's 3.3 V comes from the Raspberry Pi.

## Raspberry Pi GPIO use

The board uses the first 26 pins of the Pi's 40-pin header.

| Signal | Pi pin | Pi GPIO |
|---|---|---|
| I²C SDA (OLED, CH32V003) | 3 | GPIO2 |
| I²C SCL (OLED, CH32V003) | 5 | GPIO3 |
| Push button | 7 | GPIO4 |
| DS18B20 one-wire | 11 | GPIO17 |
| Digital input (DHW) | 15 | GPIO22 |
| RFM69 SEL | 16 | GPIO23 |
| RFM69 MOSI | 19 | GPIO10 (SPI0 MOSI) |
| RFM69 MISO | 21 | GPIO9 (SPI0 MISO) |
| RFM69 IRQ | 22 | GPIO25 |
| RFM69 SCK | 23 | GPIO11 (SPI0 SCLK) |
| RFM69 RESET | 24 | GPIO8 |
| 5 V (USB-C input) | 2, 4 | – |
| 3.3 V | 1 | – |

## Repository layout

```
hardware/          KiCad 9 project (open emonhp_v1.kicad_pro)
  lib/             project symbol and footprint libraries
fabrication/       outputs for ordering boards
  emonhp_v1_gerbers.zip   Gerbers and Excellon drill files
  emonhp_v1_bom.csv       SMD assembly BOM (JLCPCB format)
  emonhp_v1_cpl.csv       SMD placement file (JLCPCB format)
docs/              schematic PDF, board renders, design notes
scripts/export.sh  regenerates fabrication/ and docs/ from the KiCad design
scripts/3d/        populated 3D render pipeline; render.sh regenerates docs/images/*_3d_*.png
```

## Opening and modifying the design

Open `hardware/emonhp_v1.kicad_pro` in [KiCad](https://www.kicad.org) 9 or later. The project's
symbol and footprint libraries are in `hardware/lib/` and are linked through the project library
tables, so nothing else needs installing.

After a change, regenerate the outputs:

    scripts/export.sh

## Manufacturing

| | |
|---|---|
| Layers | 2 |
| Size | 85 × 88 mm |
| Thickness | 1.6 mm |
| Finish | HASL |
| Solder mask / silkscreen | blue / white |
| Smallest via | 0.4 mm drill, 0.55 mm pad |

Upload `fabrication/emonhp_v1_gerbers.zip` to the PCB manufacturer. For SMD assembly, use
`emonhp_v1_bom.csv` and `emonhp_v1_cpl.csv`. The LCSC part number column is empty, so fill it in
for your assembler. The USB-C shell slots are drawn on the board outline layer (Edge.Cuts), so
they are milled with the outline.

The through-hole parts (screw terminals, Pi header, SMA connector, button, and the J1/J7
headers) are fitted by hand.

## Design notes

- **USB-C CC pins.** CC1/CC2 are not connected (no 5.1 kΩ pull-downs). This may present an
  issue with some USB-C supplies that only switch on 5 V when they detect a device, although
  it has not been a problem with boards in the field so far. See
  [docs/design-notes.md](docs/design-notes.md).
- **History.** Boards up to v1.1 were made from an Eagle 9.6 design. In December 2026 it was
  converted to KiCad, and the KiCad Gerbers were checked against the production Gerbers from
  May 2025. See [docs/design-notes.md](docs/design-notes.md) for the check and the remaining
  ERC/DRC items.

## License

- The hardware designs (schematics and CAD files) are licensed under the
  [Creative Commons Attribution-ShareAlike 3.0 Unported License](https://creativecommons.org/licenses/by-sa/3.0/)
  (see [LICENSE](LICENSE)).
- The hardware designs follow the terms of the OSHW (Open-source hardware) Statement of Principles 1.0.

## Disclaimer

```
OUR PRODUCTS AND ASSEMBLY KITS MAY BE USED BY EXPERIENCED, SKILLED USERS, AT THEIR OWN RISK. TO THE FULLEST EXTENT PERMISSIBLE BY THE APPLICABLE LAW, WE HEREBY DISCLAIM ANY AND ALL RESPONSIBILITY, RISK, LIABILITY AND DAMAGES ARISING OUT OF DEATH OR PERSONAL INJURY RESULTING FROM ASSEMBLY OR OPERATION OF OUR PRODUCTS.

Your safety is your own responsibility, including proper use of equipment and safety gear, and determining whether you have adequate skill and experience. OpenEnergyMonitor and Megni registered partnership disclaims all responsibility for any resulting damage, injury, or expense. It is your responsibility to make sure that your activities comply with applicable laws, including copyright. Always check the webpage associated with each unit before you get started. There may be important updates or corrections. All use of the instructions, kits, projects and suggestions given both by megni.co.uk, openenergymonitor.org and shop.openenergymonitor.org are to be used at your own risk. The technology (hardware , firmware and software) are constantly changing, documentation (including build guide and instructions) may not be complete or correct.

If you feel uncomfortable with assembling or using any part of the system, return it to us for a full refund.
```
