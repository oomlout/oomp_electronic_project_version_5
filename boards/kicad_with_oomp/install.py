"""Install the small builder beside its future releases. The V1 data stays in place."""
import argparse
import hashlib
from pathlib import Path
from boards.curriculum.install_builder import INCLUDE,REPO

EXTRA={
    "boards/kicad_with_oomp":"working.py",
    "dataset_generator/kicad_with_oomp":"dialogue.py evidence.py layout.py parts.py research.py release.py kipilot_extra.json sft.md preferences.md RIGHTS.md"
}


def install(path):
    inputs={k:v for k,v in INCLUDE.items() if k not in ("boards/curriculum","boards/training")}
    inputs.update(EXTRA)
    entries={Path("builder")/d/f:(REPO/d/f).read_bytes() for d,names in inputs.items() for f in names.split()}
    entries[Path("README.md")]=Path(__file__).with_name("README.md").read_bytes()
    entries[Path("generate_kicad_with_oomp.bat")]=(REPO/"action_generate_kicad_with_oomp.bat").read_text(
        encoding="ascii").replace("\n","\r\n").encode("ascii")
    for name,data in entries.items():
        target=path/name
        if target.exists() and target.read_bytes()!=data:
            raise FileExistsError(f"Use a new folder for changed code: {name}")
    for name,data in entries.items():
        target=path/name
        target.parent.mkdir(parents=True,exist_ok=True)
        if not target.exists():
            with target.open("xb") as file:
                file.write(data)
        if target.read_bytes()!=data:
            raise ValueError(target)
    print("Installed",path/"generate_kicad_with_oomp.bat")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("path",type=Path)
    install(parser.parse_args().path)
