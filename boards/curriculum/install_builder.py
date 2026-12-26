"""Install a standalone copy of the offline curriculum builder on a dataset drive."""
import argparse
from pathlib import Path
import shutil
from boards.training.data import digest,release
from .shared import SOURCE

REPO=Path(__file__).resolve().parents[2]
BATCH="action_generate_fundamentals.bat"
INCLUDE={
    "boards/curriculum": "working.py shared.py",
    "boards/practice": "working.py session.py",
    "boards/training": "data.py index.py",
    "dataset_generator": "requirements.txt package.py views.py protocol.py loader.py",
    "dataset_generator/kipilot": "LICENSE.txt tools.json",
    "dataset_generator/fundamentals": "working.py examples.py tools.json CARD.md",
    "dataset_generator/fundamentals/seed": "recordings.json divider.png lowpass.png highpass.png",
}


def install(folder):
    release(folder,SOURCE)
    launcher=folder/BATCH
    if launcher.exists():
        raise FileExistsError(launcher)
    dest=folder/"fundamentals_builder"
    dest.mkdir()
    for directory,names in INCLUDE.items():
        (dest/directory).mkdir(parents=True,exist_ok=True)
        for name in names.split():
            src=REPO/directory/name
            dst=dest/directory/name
            shutil.copyfile(src,dst)
            if digest(src)!=digest(dst):
                raise ValueError("Copy mismatch "+name)
    with launcher.open("x",encoding="ascii",newline="\r\n") as f:
        f.write(Path(__file__).with_name(BATCH).read_text(encoding="ascii"))
    print("Installed",launcher)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("folder",type=Path)
    install(parser.parse_args().folder)
