# OSM-L System on Module for BMC

Copyright (c) 2025 [Antmicro](https://www.antmicro.com)

[![image](https://img.shields.io/badge/View%20on-Antmicro%20System%20Designer-332d37?style=flat-square)](https://designer.antmicro.com/library/devices/bmc-reference-osm)
[![image](https://img.shields.io/badge/View%20on-Antmicro%20Open%20Hardware%20Portal-332d37?style=flat-square)](https://openhardware.antmicro.com/boards/bmc-reference-osm)

![](img/osm-photo.png)

## Overview

This project includes open hardware PCB design files for a System on Module (SoM) integrating Lattice CertusPro-NX FPGA and NXP i.MX943 Application Processor (AP), along with local storage, clocking and power management circuitry.
The SoM has a small (45x45mm) mechanical outline and follows the [OSM-L](https://sget.org/standards/osm/) standard specified by the SGet group.

The PCB design files were prepared in [KiCad](kicad.org/download) 9.x

## SoM key features

* Lattice CertusPro-NX [LFCPNX-100-8CBG256C](https://openhardware.antmicro.com/components/lattice-semiconductor-lfcpnx-100-8cbg256c/?view=front-iso&tab=footprint) FPGA
* NXP i.MX943 [MIMX94398DVMMAA](https://openhardware.antmicro.com/components/nxp-mimx94398dvmmaa/?view=front-iso) AP
* 8GB LPDDR4 (Micron [MT53E2G32D4DE-046](https://openhardware.antmicro.com/components/micron-technology-mt53e2g32d4de-046-aut-c/?view=front-iso)) memory connected to the AP
* 256MB NOR QSPI Flash memory (Micron [MT35XU512ABA1G12-0AAT](https://openhardware.antmicro.com/components/micron-technology-mt35xu512aba1g12-0aat/?view=front-iso&tab=footprint)) shared by the AP and the FPGA
* 4 separate 128MB NOR QSPI Flash (Micron [MT25QU01GBBB8E12-0SIT](https://openhardware.antmicro.com/components/micron-technology-mt25qu01gbbb8e12-0sit/?view=front-iso&tab=footprint)) memories accessible to the FPGA
* NXP [PPF9455AVSA4ES](https://openhardware.antmicro.com/components/nxp-ppf9455avsa4es/?view=front-iso&tab=footprint) PMIC for power regulation and power sequencing
* Texas Instruments [TMP1075NDRLR](https://openhardware.antmicro.com/components/texas-instruments-tmp1075ndrlr/?view=front-iso&tab=footprint) on-board temperature sensor

### SoM interfaces

The SoM interfaces exposed from the AP:

* PCIe x1 (Root Complex) 
* PCIe x1 (Endpoint)
* USB 3.x
* LVDS for video output
* SDIO (8-bit) for external storage
* I2C
* 3x Ethernet (RGMII, SGMII, NC-SI)
* 3x UART

The SoM interfaces exposed from the FPGA:

* QSPI
* LTPI
* 2x SPI
* 11x I2C 
* 7x I3C

The relevant physical pins for the FPGA interfaces outlined above are electrically connected to the FPGA banks.
The actual function of a particular interface will then depend on the RTL design synthesised for the FPGA.
Both the FPGA and the AP are connected with a JTAG chain exposed on the SoM pins.
For more details related to the physical interface mapping, refer to the relevant PCB schematic sheets.

## Reference application

The OSM has been designed as a part of an open source Board Management Controller (BMC) reference design.
In this application scenario it complements the following [DC-SCM carrier board](https://github.com/antmicro/dc-scm-osm-l-carrier-card). 
The SoM itself, however, can be used for any other application purpose which calls for a compact-sized processing module. 

## Project structure

The main directory contains KiCad PCB project files, a LICENSE and a README.
The remaining files are stored in the following directories: 

* `doc` - contains board schematic
* `img` contains graphics for this README

## Licensing

This project is published under the [Apache-2.0](LICENSE) license.
