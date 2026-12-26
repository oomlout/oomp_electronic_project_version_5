"""Write the Hub card, navigable examples and publication-only provenance."""
import csv
from pathlib import Path
import shutil
import pyarrow.parquet as pq
import yaml
from PIL import Image,ImageDraw
from dataset_generator.views import font
from dataset_generator.package import write_json,SPLITS
from dataset_generator.fundamentals.working import checksums
from dataset_generator.protocol import SUBSETS
from .audit import audit, BASIC, DESIGN, DEST, LAB, SOURCE, SECTIONS, read, digest, PIN

HERE=Path(__file__).parent
LABELS=("Fundamentals","Starter workflows","Read schematics","Repair schematics","Read boards",
        "Repair boards","Map signals to pads","Review designs","KiPilot workflows")
CONFIGS={"all":["*"],"practice":BASIC,"design":SUBSETS,**{name:[name] for name in SECTIONS}}


def stage(course):
    """Cache the exact course metadata and practice release before auditing."""
    training=course/"training-input"
    practice=course.with_name(course.name+"-basics")
    if digest(training/"SHA256SUMS")!=PIN:
        raise ValueError("Different course. Update edition-specific documentation and source pins first.")
    if not (DESIGN/"SHA256SUMS").is_file() or not (practice/"SHA256SUMS").is_file():
        raise FileNotFoundError("Both the published board edition and matching practice release are required")
    if DEST.exists() or SOURCE.exists():
        raise FileExistsError("Use a fresh publication workspace or rebuild from the existing local inputs")
    SOURCE.mkdir(parents=True)
    shutil.copyfile(training/"SHA256SUMS",SOURCE/"combined.sha256")
    shutil.copyfile(training/"kipilot/tools.json",SOURCE/"tools.json")
    shutil.copyfile(course/"setup/curriculum.json",SOURCE/"curriculum.json")
    shutil.copytree(practice,LAB)
    shutil.copytree(DESIGN/"data",DEST/"data")


def chart(stats):
    image=Image.new("RGB",(1360,836),"#102335")
    d=ImageDraw.Draw(image)
    def text(x,y,t,size,shade="#f5fbff",bold=False,anchor="la"):
        d.text((x,y),t,font=font(size,bold),fill=shade,anchor=anchor)
    text(60,40,"KiCad   /   Training conversations",46,bold=True)
    text(62,111,"75,016 practice exercises",26,"#69e7ca",True)
    text(505,111,"131,062 examples from saved designs",26,"#92c5ff",True)
    text(1295,112,"ALL SPLITS",19,"#c2d5df",True,"ra")
    for i,(key,title) in enumerate(zip(SECTIONS,LABELS)):
        y=187+i*62
        count=sum(stats["subsets"][key].values())
        text(62,y,title,25)
        d.rounded_rectangle((395,y+3,1135,y+26),radius=5,fill="#263e50")
        d.rounded_rectangle((395,y+3,395+round(740*count/42000),y+26),radius=5,
                            fill="#69e7ca" if i<2 else "#92c5ff")
        text(1295,y,f"{count:,}",25,bold=True,anchor="ra")
    d.line((62,757,1295,757),fill="#426070",width=2)
    text(62,776,"206,078 conversations     /     48 tasks     /     80,298 image inputs",24,"#d6e9f2",True)
    image.save(DEST/"preview/coverage.png")


def copy_materials():
    paths={
        DESIGN:["preview/overview.png","preview/schematic.png","preview/copper.png","examples/route_gap.json",
                "examples/route_gap_tools.json","examples/verify_release.py","examples/loader.py",
                "provenance/boards.jsonl","provenance/board_counts.csv","provenance/excluded.jsonl"],
        LAB:["preview/divider.png","preview/lowpass.png","preview/highpass.png"],
    }
    for root,files in paths.items():
        for f in files:
            shutil.copyfile(root/f,DEST/f)
    for root,name in [(LAB,"practice"),(DESIGN,"design")]:
        shutil.copyfile(root/"provenance/build.json",DEST/f"provenance/{name}_build.json")
    for src,name in [(LAB/"preview/recordings.json","recordings.json"),
                     (LAB/"provenance/boards.jsonl","practice.jsonl"),(SOURCE/"curriculum.json","curriculum.json")]:
        shutil.copyfile(src,DEST/"provenance"/name)
    with (DESIGN/"provenance/sources.csv").open(encoding="utf8",newline="") as inp, (DEST/"provenance/sources.csv").open("w",encoding="utf8",newline="") as out:
        rows=csv.DictReader(inp)
        w=csv.DictWriter(out,fieldnames=["source_owner",*rows.fieldnames,"license_family"])
        w.writeheader()
        for row in rows:
            row.update(source_owner=row["repository"].split("/")[3],rights_status="publisher-declared",license_family="CC BY-SA")
            w.writerow(row)
    for name in ("DATA_FORMAT.md","SOURCES.md","LICENSE.md"):
        shutil.copyfile(HERE/name,DEST/name)
    sample=next((DEST/"data/starter_workflows").glob("train-00000.parquet"))
    first=next(pq.ParquetFile(sample).iter_batches(batch_size=32)).to_pylist()
    for task,stem in [("basic_from_zero","from_zero"),("basic_recorded_build","divider")]:
        row=next(r for r in first if r["task"]==task)
        if row["images"] or row["split"]!="train":
            raise ValueError(task)
        write_json(DEST/f"examples/{stem}.json",row)


def card(stats):
    meta=dict(language=["en"],license="other",license_name="cc-by-sa-and-apache-2.0",license_link="LICENSE.md",
              size_categories=["100K<n<1M"],pretty_name="OOMP KiCad Curriculum",tags=[
              "kicad","pcb","schematics","electronics","mcp","tool-calling","multimodal",
              "synthetic","instruction-tuning","kipilot"],configs=[])
    for name,patterns in CONFIGS.items():
        conf=dict(config_name=name,data_files=[])
        if name=="all":
            conf["default"]=True
        for s in SPLITS:
            paths=[f"data/{p}/{s}-*.parquet" for p in patterns]
            conf["data_files"].append(dict(split=s,path=paths[0] if len(paths)==1 else paths))
        meta["configs"].append(conf)
    lines=["| Configuration | Train | Validation | Test | Total |","|---|---:|---:|---:|---:|"]
    for k in (*SECTIONS,"all"):
        data=stats["subsets"].get(k,{s:v["rows"] for s,v in stats["splits"].items()})
        lines.append("| `"+k+"` | "+" | ".join(f"{n:,}" for n in [*(data[s] for s in SPLITS),sum(data.values())])+" |")
    contents=(HERE/"CARD.md").read_text("utf8").replace("{{table}}","\n".join(lines))
    fields=dict(shared=stats["shared_pngs"],duplicates=stats["cross_split_dialogues_with_images"],
            val=stats["splits"]["validation"]["flagged"],test=stats["splits"]["test"]["flagged"],
            unique=stats["unique_pngs"],calls=sum(stats["tool_calls"].values()),
            **{"images"+k:v for k,v in stats["images_per_record"].items()})
    for k,v in fields.items():
        contents=contents.replace("{{"+k+"}}",f"{v:,}")
    if "{{" in contents:
        raise ValueError("Unfilled field")
    (DEST/"README.md").write_text("---\n"+yaml.safe_dump(meta,sort_keys=False)+"---\n"+contents,encoding="utf8")


def finish():
    stats=read(DEST/"provenance/statistics.json")
    copy_materials()
    chart(stats)
    card(stats)
    checksums(DEST)
    uploader=(HERE.parent/"upload_private.py").read_text("utf8")
    uploader=uploader.replace("oomp-kicad-design",DEST.name).replace(
        "235de022ca6172e3c54263c448b242ed90ec5ecfd0bc2f8874e6af59d78db251",digest(DEST/"SHA256SUMS"))
    uploader=uploader.replace("OOMP KiCad Design • 131,062 conversations and 72,795 image inputs",
        "OOMP KiCad Curriculum • 206,078 conversations and 80,298 image inputs").replace("UPLOAD.md","UPLOAD_CURRICULUM.md")
    (DEST.parent/"upload_curriculum_private.py").write_text(uploader,encoding="utf8")
    batch=(HERE.parent/"upload_private.bat").read_text("utf8").replace("upload_private.py","upload_curriculum_private.py")
    (DEST.parent/"upload_curriculum_private.bat").write_text(batch,encoding="ascii",newline="\r\n")
    shutil.copyfile(HERE/"UPLOAD_CURRICULUM.md",DEST.parent/"UPLOAD_CURRICULUM.md")


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--course",type=Path,help="Stage this edition from a completed course in a fresh workspace")
    args=parser.parse_args()
    if args.course:
        stage(args.course)
    audit()
    finish()
