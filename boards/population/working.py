"""Populate parts_source, board metadata and normalized original inputs."""
from boards.definitions.working import create, read, update_inputs
from boards.definitions.sources.working import materialize
import yaml


def populate(root, project_parts, filter_text='', navigation_changes=None, *, identifiers=None, records=None):
    from action_generate import project_identifier, finalize_record, navigation_fields, write_record
    import working_oomp_populate_project
    import working_oomp_metadata
    options = [dict(item) for item in records] if records is not None else []
    if records is None:
        working_oomp_populate_project.main(options=options)
    # Materialize accepted new harvest records only in projects using the new schema.
    base=root/"config/part_details"
    if base.is_dir():
        for option in options:
            key=project_identifier(option)
            if identifiers is not None and key not in identifiers or filter_text and filter_text not in key:
                continue
            source=base/key/"working.yaml"
            if not source.is_file():
                create(root/"config",option)
            elif option.get("project_products") and read(source).get("project_products")!=option["project_products"]:
                update_inputs(source,{"project_products":option["project_products"]})
    working_oomp_metadata.add_readable_metadata(options)
    seen=set(); selected=[]
    for option in options:
        identifier=project_identifier(option)
        if identifier in seen: raise ValueError('Duplicate project ID: '+identifier)
        seen.add(identifier)
        if identifiers is not None and identifier not in identifiers: continue
        if filter_text and filter_text not in identifier: continue
        directory=project_parts/identifier
        directory.mkdir(parents=True,exist_ok=True)
        source=root/'parts_source'/identifier/'working.yaml'
        source.parent.mkdir(parents=True,exist_ok=True)
        write_record(source, option)
        existing=directory/'working.yaml'
        data=yaml.safe_load(existing.read_text(encoding='utf-8')) if existing.exists() else {}
        data=data or {}
        previous_navigation = navigation_fields(data)
        data.update(option)
        data.pop('definition_source',None)
        finalize_record(data,identifier)
        if navigation_changes is not None and navigation_fields(data) != previous_navigation:
            navigation_changes.add(identifier)
        write_record(existing, data)
        materialize(directory)
        selected.append(directory)
    if base.is_dir():
        return selected
    # Historical records remain valid saved build inputs even when the active
    # definitions have collapsed to a single current version.
    for directory in sorted(project_parts.glob('oomp_project_*')):
        identifier=directory.name
        if identifiers is not None and identifier not in identifiers: continue
        if identifier in seen or (filter_text and filter_text not in identifier): continue
        working=directory/'working.yaml'
        if not working.is_file(): continue
        data=yaml.safe_load(working.read_text(encoding='utf-8')) or {}
        if data.get('taxonomy_1')!='oomp' or data.get('taxonomy_2')!='project':
            raise ValueError('Invalid preserved project record: '+identifier)
        finalize_record(data,identifier)
        data['definition_source']='preserved_working_record'
        write_record(working, data)
        selected.append(directory)
    return selected

