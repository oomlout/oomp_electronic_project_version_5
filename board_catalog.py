"""Locations and category selection for the editable board catalogue."""
import re
from pathlib import Path


CONFIG_DIR = Path(__file__).resolve().parent / "config"


def definition_files(directory):
    """One GitHub owner per folder, one group of related repositories per file."""
    return sorted(Path(directory).glob("*/*.yaml"))


def board_category(project):
    name = project["github_repository"].replace("_", " ").replace("-", " ").casefold()
    for category, pattern in (
        ("displays", r"display|oled|tft|lcd|matrix|neopixel|dotstar"),
        ("sensors", r"sensor|accelerometer|gyroscope|magnetometer|thermo|temperature|humidity|pressure|proximity|distance|air quality|load cell|time of flight|imu\b"),
        ("power", r"power|batter|charger|regulator|buck|boost|lipo|solar"),
        ("audio", r"audio|speaker|microphone|synth|midi|sound"),
        ("communications", r"radio|lora|bluetooth|ethernet|wifi|wi fi|gnss|gps|can bus"),
        ("controllers", r"controller|arduino|duino|feather|esp32|rp2040|rp2350|teensy|trinket|itsybitsy|micromod|redboard"),
        ("interfaces", r"breakout|adapter|adaptor|shield|connector|converter|multiplexer|driver"),
    ):
        if re.search(pattern, name):
            return category
    return "general"
