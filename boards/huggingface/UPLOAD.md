# Publish OOMP KiCad Design

**Upload only the contents of `oomp-kicad-design` to the root of a Hugging Face dataset repository.** Leave this guide, the optional uploader, local caches, training launchers and the original training release outside the repository. Do not upload a ZIP as the only dataset file.

## Before sharing

1. Review [the dataset card](oomp-kicad-design/README.md), [the worked example](oomp-kicad-design/preview/overview.png) and the [license notice](oomp-kicad-design/LICENSE.md). The training release remains separate and unchanged.
2. Confirm you may share the material with the chosen destination. The [source index](oomp-kicad-design/provenance/sources.csv) covers 712 repositories. The complete set has **not been cleared for public redistribution**. Resolve rights, attribution and any required exclusions before making a public release. Private storage still transfers the files to a third party.
3. To check the data without connecting to the Hub, run `py -3.12 upload_private.py` in this directory. The script verifies the manifest, rejects unexpected files and checks every file. The reference manifest SHA-256 is `235de022ca6172e3c54263c448b242ed90ec5ecfd0bc2f8874e6af59d78db251`.

## Option A • New private repository

Use a Hugging Face account with permission to create datasets in the destination namespace. Sign in via `hf auth login` with write access. On the generator computer the CLI is already installed inside the isolated environment. In PowerShell run

```powershell
& 'C:\gh\oomp_electronic_project_version_5\data_not_in_git\dataset-env\Scripts\hf.exe' auth login
```

On another Windows computer install `huggingface_hub` for Python 3.12 with `py -3.12 -m pip install huggingface_hub` and run `hf auth login`. Keep credentials out of the upload folder.

Open [upload_private.bat](upload_private.bat) and enter a new repository ID in the form `YOUR_ACCOUNT/oomp-kicad-design`. Check the destination before typing `UPLOAD`. The helper checks the package, requests a **new private dataset**, verifies visibility and sends only the 220 listed files. It refuses an existing repository. The offline checks do not test your account, available quota or actual Hub connectivity.

## Option B • Existing private repository

If a previous upload stopped after repository creation, confirm the exact owner, dataset type and private visibility on the Hub before retrying. From the directory containing this guide run the following commands with the actual repository ID. The CLI uploads to the selected repository without changing its existing visibility.

```powershell
py -3.12 upload_private.py
if ($LASTEXITCODE -eq 0) {
    hf upload YOUR_ACCOUNT/oomp-kicad-design .\oomp-kicad-design . --repo-type dataset --private
}
```

## After upload

- Confirm the intended visibility and check the dataset card, links and two preview graphics.
- Select `all` and verify 104,526 training rows, 13,240 validation rows and 13,296 test rows. Check each of the seven named subsets. The combined configuration reuses the same shards.
- Try the streaming sample from the card with the real repository ID. Record the Hub commit SHA for reproducibility. A local load test cannot verify the hosted viewer.
- Do not point the original queued training jobs at this publication directory. Their own manifest pins the original training release.

See [Hugging Face's dataset configuration guide](https://huggingface.co/docs/hub/datasets-manual-configuration) and [CLI upload guide](https://huggingface.co/docs/huggingface_hub/guides/cli#hf-upload).
