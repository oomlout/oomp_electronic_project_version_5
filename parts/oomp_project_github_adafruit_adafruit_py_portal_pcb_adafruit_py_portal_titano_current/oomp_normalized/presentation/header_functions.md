# Adafruit Py Portal Titano · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm U4 ALS-PT21 versus PT26-21C footprint. Confirm U3 FAN5333BSX versus FAN5331 symbol.

## X3 · SWD debug

SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C3.1, C4.1, C8.1, C11.2, C12.2, C13.1, C14.2, C15.2, C18.1, FB1.1 (P$1), IC3.8 (VCC) and 28 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.1, C11.1, C12.1, C13.2 and 53 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.1, C11.1, C12.1, C13.2 and 53 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.1, C11.1, C12.1, C13.2 and 53 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.1, C11.1, C12.1, C13.2 and 53 more in the pin evidence |
| 4 | SWCLK | TP8.P$1, U$2.57 (PA30/I14/SERCOM1.2/SWCLK) |
| 2 | SWDIO | TP7.P$1, U$2.58 (PA31/I15/SERCOM1.3/SWDIO) |
| 6 | unconnected-(X3-SWO-Pad6) | — |
| 8 | unconnected-(X3-TDI-Pad8) | — |
| 10 | ~{RESET} | C17.2, R6.2, RESET0.B (S), RESET0.B' (S1), TP9.P$1, U$2.52 (~{RESET}) |
