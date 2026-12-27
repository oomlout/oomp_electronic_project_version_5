# Adafruit DS3231 Pi RTC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Clock output

Access the timing signal · Exposes 32KHZ, SQW · connects to IC2 DS3231/SO

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 32KHZ | IC2.1 (32KHZ) |
| 1 | SQW | IC2.3 (SQW/INT) |
