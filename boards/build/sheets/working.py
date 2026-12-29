"""Rasterize the five 2D workbook sheets using one headless Inkscape process."""
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from PIL import Image


def export(executable,jobs):
    # Only fixed local basenames and numeric dimensions enter Inkscape's action syntax.
    # Each saved sheet has independent SVG state and a separate PNG output.
    if not jobs:return
    with TemporaryDirectory(prefix='oomp-sheets-') as tmp:
        folder=Path(tmp)
        commands=[]
        pairs=[]
        for i,(svg,destination,width,height) in enumerate(jobs):
            if not all(type(value)==int and value>0 for value in (width,height)):
                raise ValueError('Invalid image dimensions')
            name=f'page{i}'
            (folder/(name+'.svg')).write_text(svg,encoding='utf-8')
            commands.append(f'file-open:{name}.svg;export-width:{width};export-height:{height};export-filename:{name}.png;export-do;file-close')
            pairs.append((folder/(name+'.png'),destination,(width,height)))
        result=subprocess.run([str(executable),'--shell'],cwd=folder,
            input=('\n'.join(commands)+'\nquit\n').encode('ascii'),capture_output=True,timeout=180,
            creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        if result.returncode:raise RuntimeError(result.stderr.decode(errors='replace')[-350:])
        for file,_,size in pairs:
            with Image.open(file) as image:
                if image.format!='PNG' or image.size!=size:
                    raise ValueError('Incomplete sheet '+file.name)
                image.load()
        for file,destination,_ in pairs:shutil.copyfile(file,destination)
