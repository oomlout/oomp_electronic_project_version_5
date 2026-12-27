"""Explainable suggestions. Authored mcp.types replace all inferred tags."""
import re

RULES = {
    "mechanical": r"front plate|backplate|back plate|retention plate|alignment jig|mounting plate",
    "storage": r"micro ?sd|psram|hyperram|eeprom|flash memory|data logger|logomatic",
    "clock": r"clock generator|real time clock|\brtc\b|ds32[0-9]|pcf85",
    "prototyping": r"permaproto|proto ?board|breadboard|protosnap|proto snap",
    "logic_analyzer": r"logic ?analy[sz]er|logic ?sniffer|openbench ?logic",
    "single_board_computer": r"single board computer|\bsbc\b|\b(embedded linux|allwinner|beaglebone black|pocketbeagle)\b",
    "protocol_tool": r"bus ?pirate|protocol analy[sz]er|debugger|jtag|pic ?kit|programmer|swd probe",
    "sensor_breakout": r"sensor|acceleromet|gyroscop|magnetomet|temperature|humidity|proximity|pressure|thermocouple|thermistor|air quality|ambient light|time of flight|imu\b|baromet|gas detect|load cell|strain gauge|photodiode|heart rate|pulse ox|lightning detect|\b(?:adxl|bme|bmp|sht|tmp|lis[23]|lsm[69]|mma8|mpu[69]|bno0|vl53|tsl[2-9]|apds|aht[12]|dht[12]|sgp[34]|bh17|veml|mlx9|hmc5|ina2|mq[0-9])",
    "motor_driver": r"motor|servo|stepper|h bridge|drv88|tb6612",
    "power": r"charger|regulator|power supply|powerboost|battery|power delivery|buck |boost converter|lipoly|lipo |fuel gauge|dc dc|power switch",
    "display": r"lcd|oled|display|e ?ink|tft|epaper|seven segment|7 segment",
    "radio": r"lora|rfm[0-9]|xbee|zigbee|radio|gps|gnss|bluetooth|nrf24|uwb|rfid|nfc\b",
    "audio": r"audio|microphone|sound|amplifier|speaker|midi|mp3|synthesizer",
    "lighting": r"neopixel|dotstar|led matrix|rgb led|led driver|led strip",
    "input": r"keypad|keyboard|joystick|button|rotary encoder|touch pad|potentiometer",
    "interface": r"usb|uart|rs ?[24][38][25]|can bus|i2c mux|level shifter|ethernet|ftdi|hdmi|serial|transceiver|multiplexer",
    "shield": r"shield|bonnet|featherwing|feather wing|\bhat\b|cape\b|carrier board",
    "microcontroller": r"microcontroller|arduino|easyduino|bareduino|feather |trinket|metro |qt py|itsybitsy|circuit playground|dev board|thing plus|micromod processor|red ?board|rp2040|rp2350|esp32|esp8266|samd[25]|atmega|attiny|nrf528|stm32",
    "adapter": r"adapter|adaptor|interposer|converter|extender|connector|socket|proto board",
    "breakout": r"break ?out|qwiic|stemma|\bbob\b|cobbler",
}
RULES["microcontroller"] += r"|micro mod .*processor|micro mod teensy|pro micro|grand central|pico dev|mcume|artemis|teensy|\bubw32"
RULES["sensor_breakout"] += r"|9 dof|icm ?20|pmsa00|scd ?4|vcnl4|geiger counter|open pir|max318|mcp960|magnetic imaging"
RULES["radio"] += r"|rtk |u blox|si47[01]|beacon|st25 dv"
RULES["power"] += r"|mintyboost|mpm3610|mcp738|tps610|ideal diode|ltc4150"
RULES["interface"] += r"|logic level|terminal block|txb0108|tca4307|iso1540|mcp2221|dvi|pmod"
RULES["audio"] += r"|i2 ?s dac|sparkpunk|tsunami|\bmic\b"
RULES["display"] += r"|large digit|alphanumeric|7seg|bargraph|led backpack|8x8 backpack"
RULES["lighting"] += r"|led sequin|led ring|tlc5947|is31 |wled"
RULES["input"] += r"|neo ?key|trellis|gamepad|tca8418"
RULES["motor_driver"] += r"|solenoid driver|easy driver|tmc2209|l6470"
TYPES = [*RULES, "simple_breakout", "other"]
LEVELS = ("simple","moderate","complex","advanced")


def normal(text):
    return re.sub("[^a-z0-9]+"," ",str(text).casefold()).strip()


def classify(info, components):
    manual = (info.get("mcp") or {}).get("types")
    if manual is not None:
        if not isinstance(manual,list) or not manual or not all(isinstance(t,str) and re.fullmatch("[a-z][a-z0-9_]{0,47}",t) for t in manual):
            raise ValueError("mcp.types must be a list of lowercase type names")
        settings = info["mcp"]
        return dict(types=list(dict.fromkeys(manual)), source="authored",
                    evidence=dict(settings.get("evidence",{}), note=settings.get("note","")))
    title = normal(" ".join(str(info.get(k,"")) for k in
                    ("project_board_name","project_github_repository","project_file_basename","holder_id")))
    chips = normal(" ".join(str(c.get("value","")) for c in components if re.match(r"^(U|IC|A)\d",str(c["reference"]))))
    evidence = {}
    for tag,pattern in RULES.items():
        match = re.search(pattern,title)
        if match:
            evidence[tag] = "title or holder: "+match[0].strip()
        elif tag in ("sensor_breakout","microcontroller","motor_driver") and (match:=re.search(pattern,chips)):
            evidence[tag] = "IC marking: "+match[0]
    if "single_board_computer" in evidence and ("shield" in evidence or " for " in title):
        del evidence["single_board_computer"]
    if "sensor_breakout" in evidence:
        evidence.setdefault("breakout","sensor module")
    if len(components) <= 12 and ("breakout" in evidence or "adapter" in evidence) and not (
            {"microcontroller","single_board_computer","shield","logic_analyzer"} & evidence.keys()):
        evidence["simple_breakout"] = f"small module, {len(components)} component rows"
        evidence.setdefault("breakout","small adapter")
    if "microcontroller" in evidence and "shield" not in evidence and "protocol_tool" not in evidence and (
            re.search("feather |thing plus|red ?board|arduino|circuit playground|metro |qt py|itsybitsy|trinket",title)):
        evidence = {"microcontroller":evidence["microcontroller"], **evidence}
    return dict(types=list(evidence) or ["other"],source="inferred",evidence=evidence)


def complexity(count, summary):
    measures = {"components": (count, (12,35,90)), "tracks":(summary.get("tracks"),(100,400,1200)),
                "vias":(summary.get("vias"),(10,50,160)), "layer_count":(summary.get("layer_count"),(2,4,6))}
    points = {k:sum(n>limit for limit in limits) for k,(n,limits) in measures.items() if n is not None}
    score = sum(points.values())
    level = LEVELS[sum(score >= cut for cut in (3,6,9))] if summary else LEVELS[points["components"]]
    return dict(level=level, score=score, points=points, provisional=not bool(summary))
