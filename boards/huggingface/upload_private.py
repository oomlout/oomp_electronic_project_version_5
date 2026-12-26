"""Offline by default. Only --upload plus explicit confirmation can create a new private dataset."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import argparse
import hashlib
import re

FOLDER=Path(__file__).resolve().parent/"oomp-kicad-design"
EXPECTED="235de022ca6172e3c54263c448b242ed90ec5ecfd0bc2f8874e6af59d78db251"


def check(folder):
    raw=(folder/"SHA256SUMS").read_bytes()
    if hashlib.sha256(raw).hexdigest()!=EXPECTED:
        raise ValueError("Manifest differs from the reviewed release")
    entries={n:h for h,n in (line.split("  ",1) for line in raw.decode().splitlines())}
    entries["SHA256SUMS"]=EXPECTED
    actual={f.relative_to(folder).as_posix() for f in folder.rglob("*") if f.is_file()}
    if set(entries)!=actual:
        raise ValueError("Unexpected or missing file. Use the clean publication directory.")
    def verify(name):
        path=folder/name
        if not path.resolve().is_relative_to(folder.resolve()) or hashlib.sha256(path.read_bytes()).hexdigest()!=entries[name]:
            raise ValueError(f"Content changed for {name}")
    with ThreadPoolExecutor(5) as pool:
        for i,_ in enumerate(pool.map(verify,entries),1):
            if i%20==0:
                print(f"Checked {i}/{len(entries)} files",flush=True)
    return list(entries)


def publish(api,repo,folder,names):
    api.create_repo(repo_id=repo,repo_type="dataset",private=True,exist_ok=False)
    info=api.repo_info(repo_id=repo,repo_type="dataset")
    if info.private is not True or info.id.casefold()!=repo.casefold():
        raise RuntimeError("Private destination not confirmed. Stopped before uploading.")
    return api.upload_folder(repo_id=repo,repo_type="dataset",folder_path=folder,
         allow_patterns=names,commit_message="OOMP KiCad Design • 131,062 conversations and 72,795 image inputs")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upload",action="store_true")
    args=parser.parse_args()
    if not args.upload:
        print("Checking local files only.")
        check(FOLDER)
    else:
        try:
            from huggingface_hub import HfApi, get_token
        except ImportError:
            raise SystemExit("Install huggingface_hub in Python 3.12. See UPLOAD.md.")
        if not get_token():
            raise SystemExit("Sign in first with hf auth login. See UPLOAD.md.")
        repo=input("New private Hugging Face dataset (owner/name) > ").strip()
        if not re.fullmatch(r"[\w.-]+/[\w.-]+",repo,re.ASCII):
            raise SystemExit("Expected owner/name")
        print(f"Destination https://huggingface.co/datasets/{repo}")
        print("Review LICENSE.md and your authority to share these files before uploading.")
        if input("Type UPLOAD to verify the release, create a new private dataset and upload > ").strip()!="UPLOAD":
            raise SystemExit("Cancelled. No files sent.")
        names=check(FOLDER)
        print(publish(HfApi(endpoint="https://huggingface.co",token=True),repo,FOLDER,names))
        print("Open the dataset page to review the viewer and confirm its visibility.")
