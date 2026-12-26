"""Run from the self-contained builder next to the original KiCad release."""
import argparse
from pathlib import Path
import tempfile
from threading import Event, Thread
import time

from boards.training.data import files, read, release
from .working import HERE, build, prepare
from dataset_generator.fundamentals.examples import TOOLS, recorded, scenario
from dataset_generator.fundamentals.working import validate

SOURCE = "7e0c5be191b471c63345c9e76435c46c75a91f2fbea73628b4f95364c032500d"
PROJECTS = 3750


def run(root, check):
    design = release(root, SOURCE)
    source = read(design/"provenance/build.json")
    print(f"Design input: {design} ({source['examples']:,} conversations)")
    for name,_ in files(design):
        if not (design/name).is_file():
            raise FileNotFoundError(design/name)
    for tool in read(design/"kipilot/tools.json"):
        name = tool["function"]["name"]
        if name in TOOLS and TOOLS[name] != tool:
            raise ValueError("Conflicting tool: "+name)
    seed = HERE/"seed"
    traces = read(seed/"recordings.json")
    samples = list(recorded(traces,seed))
    for i in (0,1,2,8,9):
        samples.extend(scenario(i,traces))
    for row in samples:
        validate(row)
    with tempfile.TemporaryFile(dir=root) as test:
        test.write(b"KiCad build write check")
        test.flush()
    print(f"Preflight passed. Checked {len(samples)} examples in memory and verified output access.")
    if check:
        print("Check only. No dataset written.")
        return
    course = root/time.strftime("course-%Y%m%d-%H%M%S")
    basics = course.with_name(course.name+"-basics")
    print("Step 1 of 2 - Building fundamentals:",basics)
    build(basics,PROJECTS,seed)
    print("Step 2 of 2 - Verifying sources and preparing the training bundle:",course)
    prepare(design,basics,course)
    print("Complete. Training plan:",course/"setup/curriculum.json")
    print("No training, registration or upload was started.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    start = time.monotonic()
    done = Event()
    def heartbeat():
        while not done.wait(30):
            print(f"[{time.strftime('%H:%M:%S')}] KiCad builder running | {int(time.monotonic()-start)} s elapsed",flush=True)
    Thread(target=heartbeat,daemon=True).start()
    try:
        run(Path(__file__).resolve().parents[3],args.check)
    finally:
        done.set()


if __name__=="__main__":
    main()
