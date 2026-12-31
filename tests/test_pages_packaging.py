from tools import package_pages

def test_publication_excludes_both_downloads_but_preserves_sources(tmp_path,monkeypatch):
    source=tmp_path/'source'; source.mkdir()
    files={
        'index.html':b'<h1>Saved index</h1>',
        '.nojekyll':b'',
        'usage/index.html':b'<h1>Saved usage</h1>',
        'usage/index.json':b'{}',
        'parts/oomp_project_demo/board_explorer.html':b'<h1>Saved explorer</h1>',
        'parts/oomp_project_demo/data/interactivehtmlbom/ibom.html':b'<h1>Saved BOM</h1>',
    }
    for name,data in files.items():
        path=source/name; path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(data)
    cad=source/'parts/oomp_project_demo/data/kicad_file.kicad_pcb'
    cad.write_bytes(b'preserved CAD')
    monkeypatch.setattr(package_pages,'ROOT',source)
    output=tmp_path/'published'
    package_pages.package(output)
    assert {path.relative_to(output).as_posix() for path in output.rglob('*') if path.is_file()}=={
        name for name in files if not name.endswith(('/ibom.html','/board_explorer.html'))}
    for name,data in files.items():
        assert (source/name).read_bytes()==data
        if not name.endswith(('/ibom.html','/board_explorer.html')):
            assert (output/name).read_bytes()==data
    assert cad.read_bytes()==b'preserved CAD'

    # Migrated board downloads also stay in the repository.
    board = source/'parts/oomp_project_demo'
    presentation = board/'oomp_normalized/presentation'
    presentation.mkdir(parents=True)
    (source/'tools').mkdir()
    (source/'tools/pages_404.html').write_text('legacy bookmark handler')
    (presentation/'board_explorer.html').write_bytes(b'new explorer')
    (presentation/'ibom.html').write_bytes(b'new BOM')
    (board/'data/interactivehtmlbom/ibom.html').unlink()
    migrated = tmp_path/'migrated'
    package_pages.package(migrated)
    assert not list(migrated.rglob('board_explorer.html'))
    assert (presentation/'board_explorer.html').read_bytes()==b'new explorer'
    assert not list(migrated.rglob('ibom.html'))
    assert (migrated/'404.html').read_text() == 'legacy bookmark handler'
    assert (presentation/'ibom.html').read_bytes()==b'new BOM'


def test_pages_checkout_excludes_downloads():
    workflow = (package_pages.ROOT/'.github/workflows/pages.yml').read_text()
    assert 'ibom.html' not in workflow
    assert 'board_explorer.html' not in workflow
    assert 'functional_blocks.html' in workflow


def test_github_links_preserve_other_boards_and_manual_edits(tmp_path):
    from kicad_agents.normalized_readme import github_viewer_links
    from project_config import PROJECT_URL, PAGES_URL
    old = f'{PAGES_URL}/parts/demo/data/interactivehtmlbom/ibom.html'
    other = old.replace('/demo/', '/other/')
    content = f'Notes\r\n[Interactive BOM]({old}) · [Other]({other})\r\n'
    assert github_viewer_links(content, 'demo',tmp_path) == content
    (tmp_path/'ibom.html').write_bytes(b'BOM')
    after = github_viewer_links(content, 'demo',tmp_path)
    target = f'{PROJECT_URL}/blob/main/parts/demo/oomp_normalized/presentation/ibom.html'
    assert after == f'Notes\r\n[Interactive BOM on GitHub]({target}) · [Other]({other})\r\n'
    assert github_viewer_links(after, 'demo',tmp_path) == after


def test_active_processor_link_repair_respects_manual_changes(tmp_path):
    from hashlib import sha256
    from boards.documentation.bom_links.working import follow
    from kicad_agents.work_queue import load_json, save_json
    from project_config import PAGES_URL
    name = 'oomp_project_github_example'
    board = tmp_path/'parts'/name
    config = tmp_path/'config/part_details'/name
    (config/'original').mkdir(parents=True)
    (config/'working.yaml').write_text('id: example')
    (config/'original/source_manifest.yaml').write_text('format: kicad')
    media = board/'oomp_normalized/presentation'
    media.mkdir(parents=True)
    (media/'ibom.html').write_bytes(b'local BOM')
    (media/'board_explorer.html').write_bytes(b'local explorer')
    page = board/'README.md'
    url = f'{PAGES_URL}/parts/{name}/data/interactivehtmlbom/ibom.html'
    page.write_text(f'[Interactive BOM]({url}) · [Board explorer]({PAGES_URL}/parts/{name}/board_explorer.html)',
                    encoding='utf8')
    ledger = board/'data_not_in_git/published_sha256.json'
    receipt = tmp_path/'data_not_in_git/processing/build/abc123abc123.json'
    save_json(receipt,dict(phase='build',key=receipt.stem,id=name))
    save_json(ledger,{'README.md':'stale'})
    follow(tmp_path)
    assert url in page.read_text(encoding='utf8')
    save_json(ledger,{'README.md':sha256(page.read_bytes()).hexdigest(),'other':1})
    follow(tmp_path)
    updated = page.read_text(encoding='utf8')
    assert 'github.com/' in updated and url not in updated
    assert '/oomp_normalized/presentation/board_explorer.html' in updated
    assert PAGES_URL not in updated
    assert load_json(ledger)=={'README.md':sha256(page.read_bytes()).hexdigest(),'other':1}
