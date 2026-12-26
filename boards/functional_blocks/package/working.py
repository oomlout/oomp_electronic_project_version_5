"""Package generated references for offline review. Run after --check."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from collections import Counter
from ..common.working import REPORT, ROOT, LIB, CONFIG, read, save
from ..working import load, pictures
from project_config import PAGES_URL
import pymupdf as pdf


def main():
    results=load()
    stats=read(REPORT/'survey.yaml')
    index=read(LIB/'index.yaml')
    summary=Counter(read(LIB/name/'working.yaml')['kind'] for name in index['parts'])
    print(summary)
    lines=['# Functional block pilot','','[Original pilots](boards.pdf) · [Wave A](wave_a.pdf) · [Eight comparisons](comparisons.pdf) · [All 65 details and ten overviews](pilot.pdf) · [Library](../../functional_block_parts/README.md) · [Build and review](../../boards/functional_blocks/README.md)',
        '', '![Five board diagrams](boards.png)','',
        '| Project | Block sheets | Source references |',
        '|---|---|---|']
    lines.insert(2,'[Wave A findings](harvest/wave_a/README.md) · [Sensor diagrams](wave_a.pdf) · [Search records](block_search.json) · [Component backlog](harvest/wave_a/missing_components.yaml)')
    lines.insert(2,f'[Explore the ten boards and compare modules]({PAGES_URL.rstrip("/")}/functional_blocks/index.html)')
    combined=pdf.open()
    for data,base,*_ in results:
        k=data['short']
        path='../../'+base.relative_to(ROOT).as_posix()
        hosted=f'{PAGES_URL.rstrip("/")}/parts/{data["project_id"]}/functional_blocks.html'
        lines.append(f'| [{data["title"]}]({hosted}) | [Contact sheet]({k}.png) · [Details]({path}/presentation/functional_block_details.pdf) | [YAML]({path}/analysis/functional_blocks.yaml) |')
        for suffix in ('functional_blocks','functional_block_details'):
            with pdf.open(base/'presentation'/f'{suffix}.pdf') as src:
                combined.insert_pdf(src)
    save(REPORT/'pilot.pdf',combined.tobytes(garbage=4,deflate=True,no_new_id=True))
    lines+=['','## Related implementations','','![Comparison sheets](pairs.png)','',
        'The Serial Basic regulator repeats with a different placement. Adafruit uses a related circuit with larger capacitors. The XBee supply uses the same design twice. The USB filter reverses the numbering of a two-terminal resistor.',
        '', '## Collection screening','',
        f'The [project table](survey.csv) covers {stats["projects"]:,} boards and {stats["physical_rows"]:,} physical BOM rows. It includes {stats["netlists"]:,} schematic netlists and {stats["routing_reports"]:,} routing summaries. [Totals](survey.yaml) include candidate tags and pin-based motifs. Ten boards have block assignments.',
        '', 'A repeated marking or shared net is a lead for review. [Design notes](../../boards/functional_blocks/NOTES.md) explain limits, uncertain device names and shared packages.']
    save(REPORT/'README.md','\n'.join(lines)+'\n')
    files=[*pictures(results),*(base/'analysis/functional_blocks.yaml' for _,base,*_ in results),
           *[REPORT/n for n in ('README.md','pilot.pdf','survey.csv','survey.yaml','outputs.json')],
           *CONFIG.glob('*.yaml'),LIB/'index.yaml',LIB/'README.md',
           *(LIB/name/'working.yaml' for name in index['parts']),
           *Path(__file__).resolve().parents[1].rglob('*.py'),*Path(__file__).resolve().parents[1].glob('*.md'),
           ROOT/'tests/test_functional_blocks.py']
    modules=[ROOT/'parts'/pid for pid in index['parts']]
    pages=[REPORT/'index.html',*(base/'presentation/functional_blocks.html' for _,base,*_ in results),
           *(p/'index.html' for p in modules if (p/'index.html').is_file())]
    sheets=[f for f in REPORT.glob('interactive_*') if f.suffix in ('.pdf','.png')]
    files.extend([*pages,*sheets,*(f for p in modules for f in p.rglob('*') if f.is_file()
                       and f.suffix in ('.yaml','.md','.webp'))])
    files.extend(f for f in Path(__file__).resolve().parents[1].joinpath('web').iterdir() if f.suffix in ('.js','.css','.html'))
    files.extend([ROOT/'tests/test_functional_blocks_web.py',ROOT/'navigation/README.md',*(ROOT/'navigation/functional_block').rglob('README.md')])
    for folder in (ROOT/'parts').glob('board_pattern*'):
        files.extend(p for p in folder.iterdir() if p.suffix in ('.md','.yaml'))
    files.extend((ROOT/'navigation/board_pattern').rglob('README.md'))
    for ex in read(ROOT/'parts/board_pattern/working.yaml')['examples']:
        files.extend([ROOT/ex['drawing'],ROOT/ex['schematic'],ROOT/'parts'/ex['project_id']/'README.md'])
    files.extend([REPORT/'block_search.json',REPORT/'harvest_plan.md',REPORT/'wave_a_goal.txt',REPORT/'sensor_harvest_candidates.csv',
                  ROOT/'.codex/agents/board-harvester.toml',ROOT/'boards/functional_blocks/harvest_note.yaml',
                  ROOT/'mcp_server/functions/search_functional_blocks/working.py'])
    files.extend(f for f in (REPORT/'harvest/wave_a').rglob('*') if f.is_file() and f.suffix in ('.md','.yaml','.png'))
    for data,base,*_ in results:
        if 'routing' in data:
            files.extend([base.parent/'README.md',base.parent/'README_AI.md'])
    files=list(dict.fromkeys(files))
    with ZipFile(REPORT/'interactive_html.zip','w',ZIP_DEFLATED) as z:
        for file in pages+sheets:
            name=file.name
            if file.name=='functional_blocks.html':
                name='boards/'+file.parents[2].name+'.html'
            elif file.parent!=REPORT:
                name='modules/'+file.parent.name+'.html'
            z.write(file,name)
    out=REPORT/'functional_blocks_pilot.zip'
    with ZipFile(out,'w',ZIP_DEFLATED) as z:
        for f in files:
            z.write(f,f.relative_to(ROOT).as_posix())
    with ZipFile(out) as z:
        if z.testzip() is not None:
            raise ValueError('ZIP validation failed')
        print(len(z.namelist()),'files,',len(combined),'pages,',out.stat().st_size,'bytes')


if __name__=='__main__':
    main()
