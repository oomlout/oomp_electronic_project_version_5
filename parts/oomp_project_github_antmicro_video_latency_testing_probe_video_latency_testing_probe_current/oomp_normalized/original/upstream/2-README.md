# Video Latency Testing Probe

Copyright (c) 2024-2025 [Antmicro](https://www.antmicro.com)

![](img/video-latency-tester-probe-render.png)

## Overview

This project includes PCB design files for a small-sized probe that can be used for performing latency testing in video systems that combine cameras, displays and light sources. 
The probe includes two light-sensing elements and an accelerometer combined with an RP2040 MCU.
The MCU can be programmed with firmware that reacts to the light pulses detected by the light-sensing elements, measures the time elapsed between pulses, collects the readouts and passes them to the PC or drives triggering signals for external equipment.
By combining the IMU readouts, the probe can be used on a platform that moves with respect to the light sources.
The mechanical outline for the probe has been optimized so that the probe can also be installed in extended reality (XR) glasses for measuring the XR display latency responses. 
The PCB design files were prepared in KiCad 9.x

## Key features

* OPT4001DTSR digital photo sensor
* TEMT6000X01 analog photo sensor
* ICM-20948 IMU
* RP2040 MCU

## Project structure

The main directory contains KiCad PCB project files, a LICENSE, and a README.
The remaining files are stored in the following directories:

* `img` contains graphics for this README
* `doc` contains PDF schematic of the board

## Related designs 

The Video Latency Testing Probe can be used with a series of open hardware video characterization accessories created by Antmicro: 

* [Programmable LED Panel Board](https://github.com/antmicro/programmable-led-panel) 
* [Infrared Irradiance Probe](https://github.com/antmicro/infrared-irradiance-probe) 
* [Flickerless LED driver](https://github.com/antmicro/flickerless-led-driver)

## Licensing

This project is published under the [Apache-2.0](LICENSE) license.
