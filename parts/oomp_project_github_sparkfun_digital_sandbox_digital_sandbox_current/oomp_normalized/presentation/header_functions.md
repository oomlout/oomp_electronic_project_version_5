# Digital Sandbox · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Analog pair

A4 and A5 reach U2 with GND and U7 output. No named bus pair is established by these nets.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A4 | U2.27 (PC4(ADC4/SDA)) |
| 4 | A5 | U2.28 (PC5(ADC5/SCL)) |
| 1 | GND | C2.2, C3.C (-), C4.2, C5.2, C6.2, C7.2, C8.2, C9.C (-), C10.2, C11.2, C12.1, C13.1 and 39 more in the pin evidence |
| 2 | Net-(U7-OUT) | C11.1, U7.5 (OUT) |

## JP2 · Switched load

One pin reaches Q2 drain and another D5 anode. Check VCC and load return before attaching hardware.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | Net-(D5-PadA) | D5.A, F1.2 |
| 1 | Net-(Q2-D) | D5.C, Q2.3 (D) |
| 2 | VCC | C3.A (+), C4.1, C6.1, C8.1, F2.2, J1.2, Q2.2 (S), R2.2, R7.1, R27.2, S2.3, S2.6 and 11 more in the pin evidence |

## J1 · AVR programming

D11, D12 and D13 share the AVR programming row with RST, GND and VCC.

[Highlight B46](functional_blocks.html#B46) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D11 | U$5.AB (BLU), U2.15 (PB3(MOSI/OC2)) |
| 1 | D12 | R23.2, S5.A2 (1), U2.16 (PB4(MISO)) |
| 3 | D13 | R5.2, U2.17 (PB5(SCK)) |
| 6 | GND | C2.2, C3.C (-), C4.2, C5.2, C6.2, C7.2, C8.2, C9.C (-), C10.2, C11.2, C12.1, C13.1 and 39 more in the pin evidence |
| 5 | RST | C1.2, R2.1, S1.1, U2.29 (PC6(/RESET)) |
| 2 | VCC | C3.A (+), C4.1, C6.1, C8.1, F2.2, JP2.2, Q2.2 (S), R2.2, R7.1, R27.2, S2.3, S2.6 and 11 more in the pin evidence |
