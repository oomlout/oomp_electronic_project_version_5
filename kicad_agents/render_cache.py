"""Content checks for the normalized board renderer. No external tools are launched here."""
import hashlib
import json
from pathlib import Path
import shutil

from . import oomp_assembly
from .work_queue import load_json


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def executable(command):
    return Path(shutil.which(command) or command)


class StaleMatches(ValueError):
    """The placement decisions and published matches disagree."""


def decisions(references):
    return digest({ref: [oomp_assembly.approved({'oomp': row}), row.get('status') == 'not_applicable']
                   for ref, row in references.items()})


def placement_key(components):
    """The same placement fingerprint during matching and scene preparation."""
    placements = []
    identifiers = set()
    for component in components:
        footprint = component.get('pcb')
        if not footprint:
            continue
        ref = component['reference']
        approved = oomp_assembly.approved(component)
        match = component.get('oomp') or {}
        excluded = (str(footprint.get('value', '')).strip().upper() in ('DNF', 'DNP')
                    or footprint.get('is_mounting_hole') or match.get('status') == 'not_applicable')
        placements.append((ref, footprint.get('uuid'), approved, bool(excluded)))
        if approved and not excluded:
            identifiers.add(approved)

    return digest(sorted(placements, key=lambda row: row[0])), identifiers


def placement_inputs(analysis, models, bindings, files):
    """Resolve only parts that can affect placement on this PCB."""
    components = load_json(analysis)['components']
    placement_hash, identifiers = placement_key(components)
    assets = {}
    resolved = {}
    for identifier in sorted(identifiers):
        master, selected, paths, reason = oomp_assembly.part_model(models, identifier, bindings.get(identifier))
        # Include absent candidates so adding a previously missing model invalidates the scene.
        for path in paths:
            assets[str(path)] = files.get(path)
        # Changes to a fallback footprint or a display description alone should
        # not invalidate the selected model and its transform.
        resolved[identifier] = (reason or master, [(node, files.get(path)) for node, path, _ in selected])
    matched = decisions({c['reference']: c['oomp'] for c in components})
    return placement_hash, digest(resolved), assets, matched


def render_inputs(root, pcb, analysis, matches, models, blender, kicad, files, previous):
    """Avoid reparsing large workbooks and footprints when all dependencies still match."""
    bindings = analysis.parents[1] / 'blender/model_bindings.json'
    assembly = [root / 'kicad_agents' / name for name in
                ('oomp_assembly.py', 'pad_registration.py', 'kicad_sexpr.py', 'kicad_processing_agent.py')]
    assembly.append(executable(kicad))
    studio = [root / 'styles/blender_studio.json', root / 'kicad_agents/blender_studio.py', executable(blender)]
    lookup = digest([files.get(analysis), files.get(bindings), str(models),
                     [str(p) for p in oomp_assembly.library_roots()], files.get(assembly[0])])
    saved = previous.get('dependencies', {})
    assets = {path: files.get(path) for path in saved['paths']} if saved.get('lookup') == lookup else None
    if assets is None or digest(assets) != saved['asset_hash']:
        placement_hash, model_hash, assets, matched = placement_inputs(analysis, models, load_json(bindings, {}), files)
    else:
        placement_hash = previous['inputs']['placements']
        model_hash = previous['inputs']['models']
        matched = saved['matched']
    if matched != decisions(matches['references']):
        raise StaleMatches('Saved analysis disagrees with matches. Run action_match_only.bat first.')
    dependencies = {'lookup': lookup, 'asset_hash': digest(assets), 'paths': sorted(assets), 'matched': matched}
    inputs = {
        'pcb': files.get(pcb),
        'placements': placement_hash,
        'models': model_hash,
        'assembly': digest([files.get(p) for p in assembly]),
        'studio': digest([files.get(p) for p in studio]),
    }
    return inputs, dependencies, [*assembly, *studio, bindings], set(assets.values())


def existing_scene_matches(scene, coverage, inputs, paths, model_hashes, matches):
    """One-time migration of scenes built before render checkpoints existed."""
    if not coverage or coverage.get('board_sha256') != inputs['pcb']:
        return False
    timestamp = scene.stat().st_mtime_ns
    if any(p.is_file() and p.stat().st_mtime_ns > timestamp for p in paths):
        return False
    for row in coverage['placements']:
        ref = row['reference']
        decision = matches['references'].get(ref)
        if row.get('oomp_id') != oomp_assembly.approved({'oomp': decision}):
            return False
        if any(m['sha256'] not in model_hashes for m in row.get('models', [])):
            return False
    return True


def cached_assembly(scratch, previous, coverage_hash, files):
    """Locate a GLB from this renderer or a pre-checkpoint setup run."""
    if previous.get('assembly_path'):
        glb = scratch / previous['assembly_path']
        if (glb.is_file() and glb.resolve().is_relative_to(scratch.resolve())
                and files.get(glb) == previous.get('assembly_hash')):
            return glb
        return None
    for run in sorted(scratch.glob('*-*'), key=lambda p: p.stat().st_mtime_ns, reverse=True):
        if files.get(run / 'workbook/data/blender/coverage.json') == coverage_hash:
            for glb in (run / 'cache/assembly.glb', run / 'cache/workbook/assembly.glb'):
                if glb.is_file() and glb.stat().st_size:
                    return glb
    return None
