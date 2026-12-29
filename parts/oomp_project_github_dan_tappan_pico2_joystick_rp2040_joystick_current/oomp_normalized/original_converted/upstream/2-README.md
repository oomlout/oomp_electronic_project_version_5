# 4 Axis USB Joystick

This is a simple USB Joystick written in [CircuitPython](https://circuitpython.org/), using the [Joystick_XL](https://github.com/fasteddy516/CircuitPython_JoystickXL) library.
Nothing particularly complex, most of the heavy lifting is done by Joystick_XL, but I'm making the repository public just in case anyone finds it useful

It should work with any  microcontroller that support USB and CircuitPython. It uses CircuitPython rather than MicroPython because it requires support for USB HID.

This uses the easily available Jh-D400X-R2 joystick ([Aliexpress](https://www.aliexpress.us/w/wholesale-Jh%2525252dD400X%2525252dR2-4-axis.html?spm=a2g0o.productlist.search.0), [Amazon](https://www.amazon.com/s?k=Jh-D400X-R2&crid=1CKJ3M0AV3JNP&sprefix=jh-d400x-r2%2Caps%2C95),...)

## Building

1. [Install CircuitPython](https://learn.adafruit.com/welcome-to-circuitpython/installing-circuitpython)
2. Clone the [Joystick_XL](https://github.com/fasteddy516/CircuitPython_JoystickXL) repository and copy the python files to the folder _lib/joystick_xl_ on the board filesystem
3. Clone this repository and copy _boot.py_. _code.py_, and _config.py_ to the board filesystem
4. Wire up the joystick

[config.py](config.py) supports several different variants 

### Hardwired Pico2 version
The original version of this was a simple 4 axis joystick with a single button, handwired to a Raspberry Pi Pico2, as follows:
<table>
<tr><td>GP3 (pin 5)</td><td>joystick button (blue wire)</td></tr>
<tr><td>3V3 (pin 36)</td><td>positive reference on joystick pots: red wire and left pot terminals</td></tr>
<tr><td>GND (pin 33)</td><td>other blue wire, black wire, and negative potentiometer reference (right pot terminals)</td></tr>
<tr><td>ADC2 (pin 34)</td><td>white wire</td></tr>
<tr><td>ADC1 (pin 32)</td><td>center terminal (wiper) on tilt pot</td></tr>
<tr><td>ADC0 (pin 31)</td><td>center terminal on pan pot</td></tr>
</table>

#### Homebrew 4 axis joystick
<img src="JoystickExternal.png" style="width:400px;"/>

#### Handwired board
<img src="JoystickInternal.png" style="width:400px;"/>

#### Pico2 Pinouts
<img src="Pico2Pinouts.png" style="width:600px;"/>

#### Joystick wiring
<img src="Joystick.png" style="width:400px;"/>

### PCB Version

As a follow-on I've built a couple PCB based versions. The latest uses the [Waveshare RP2040-Zero](https://www.waveshare.com/rp2040-zero.htm) microcontroller, which has the advantage over the Pico2 of supporting 4 ADC channels.

The KiCad files for the PCB are in the [KiCad](KiCad) folder.
You will need to download the RP2040-ZERO symbols from [SnapMagic](https://www.snapeda.com/parts/RP2040-ZERO/Waveshare%20Electronics/view-part/?ref=search&t=RP2040-Zero&ab_test_case=b)

#### RP2040-Zero Based controller PCB design
<img src="RP2040-PCB.png" style="width:400px;"/>

#### RP2040-Zero Based Controller
<img src="4axis.png" style="width:400px;"/>

## Use

I use this with my [VISCA Game Controller](https://github.com/DanTappan/VISCA-Game-Controller) app for controlling Ethernet connected PTZ cameras. 

Under normal use, the code does not export the CircuitPython filesystem to the connected computer. If you want to edit the code, you can cause it to export the filesystem by holding down the joystick button for 5 seconds after plugging in the USB connector. Alternatively, you can use (Thonny)[https://thonny.org/] and access the filesystem over the USB serial port.


