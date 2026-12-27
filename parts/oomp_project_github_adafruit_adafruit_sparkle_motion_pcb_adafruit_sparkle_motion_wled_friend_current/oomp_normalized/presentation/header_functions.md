# Adafruit Sparkle Motion WLED Friend · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm IC2 microphone fit. ICS-43434 uses the SPH0645LM4H footprint.

## JP3 · Optional pixel I/O

DNP. S4 reaches IC4 via R16. IO9, IO10 and IO18 share 3.3V and ground access.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C11.1, C13.2, C14.1, C15.1, CONN1.2 (V+), IC1.1 (VIO), IC1.3 (VDD5), IC1.6 (V3), IC2.5 (VDD), L1.P$2 (2), LED1.2 (VDD) and 8 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C14.2 and 75 more in the pin evidence |
| 3 | IO9 | X4.25 (IO9) |
| 4 | IO10 | X4.26 (IO10) |
| 5 | IO18 | X4.30 (IO18) |
| 6 | S4 | R16.2 |
