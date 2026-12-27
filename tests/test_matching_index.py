from unittest.mock import patch
import yaml
from action_sync_component_catalog import compile_index
from kicad_agents.oomp_matching_agent import OompPartIndex


def test_candidate_ranking_cache_is_local_and_does_not_share_edits(tmp_path):
    from kicad_agents.oomp_matching_agent import _rank_candidates
    for code in ("100","220"):
        path=tmp_path/f"electronic_resistor_0603_{code}_ohm"/"working.yaml"
        path.parent.mkdir()
        path.write_text("{}")
    index=OompPartIndex(tmp_path)
    def part(ref,value="110",footprint="0603",symbol="R"):
        return dict(reference=ref,pcb=dict(value=value,library_id=footprint),
                    schematic=dict(units=[dict(library_id=symbol)]))
    with patch.object(index,"candidate_parts",wraps=index.candidate_parts) as candidate_parts:
        first=_rank_candidates(index,part("R1"),None,"resistor")
        first[0]["reasons"].append("local edit")
        second=_rank_candidates(index,part("R2"),None,"resistor")
        assert "local edit" not in second[0]["reasons"]
        second.clear()
        assert len(_rank_candidates(index,part("R3"),None,"resistor"))==2
        assert candidate_parts.call_count==1
        for item in (part("R1","220"),part("R1",footprint="0805"),part("R1",symbol="R_ALT")):
            _rank_candidates(index,item,None,"resistor")
        assert len(_rank_candidates(index,part("R1"),None,"resistor",1))==1
        _rank_candidates(index,part("R1"),"electronic_resistor_0603_110_ohm","resistor")
        _rank_candidates(index,part("R1"),None,"capacitor")
        assert candidate_parts.call_count==7
    assert not OompPartIndex(tmp_path)._rankings

def test_compiled_index_preserves_live_metadata_matching(tmp_path):
    rows={
        'electronic_resistor_0603_2200_ohm':{'taxonomy_2':'resistor','taxonomy_3':'0603'},
        'electronic_diode_sod_123_example':{'taxonomy_2':'diode','taxonomy_3':'sod_123',
            'generic_match':{'values':['example'],'symbols':['Device:D'],'footprints':['Diode_SMD:D_SOD-123']}},
        'electronic_ic_amplifier_operational_dual_soic_8_example':{'taxonomy_2':'ic','taxonomy_3':'amplifier',
            'taxonomy_4':'operational_dual','taxonomy_5':'soic_8',
            'generic_match':{'values':['exampleamp'],'symbols':['Amplifier_Operational:Generic'],'footprints':['Package_SO:SOIC-8']}},
        'mechanical_mounting_hole_3_mm':{'taxonomy_2':'mounting_hole'},
    }
    for identifier,data in rows.items():
        path=tmp_path/'electronics/parts'/identifier/'working.yaml'
        path.parent.mkdir(parents=True)
        path.write_text(yaml.safe_dump(data))
    original=OompPartIndex(tmp_path/'electronics/parts')
    index = compile_index(tmp_path/'electronics/parts',tmp_path/'project-cache/matching_index.json')
    with patch('project_config.COMPONENT_PARTS', tmp_path/'electronics/parts'), patch('action_sync_component_catalog.matching_index', return_value=index):
        compiled=OompPartIndex(tmp_path/'electronics/parts')
    assert original.parts==compiled.parts
    assert original.by_id==compiled.by_id
    assert original.generic_parts==compiled.generic_parts
    assert next(row for row in compiled.generic_parts if row["kind"]=="ic")["package"]=="soic_8"
    evidence={'value':'example','library_id':'Device:D','footprint':'Diode_SMD:D_SOD-123'}
    assert original.generic_matches(evidence)==compiled.generic_matches(evidence)


def test_ic_display_uses_package_after_function():
    from working_oomp_metadata import readable_name
    from component_taxonomy import package_token
    data=dict(taxonomy_1='electronic',taxonomy_2='ic',taxonomy_3='amplifier',
              taxonomy_4='operational_dual',taxonomy_5='soic_8',part_number_manufacturer='EXAMPLE')
    assert package_token(data)=='soic_8'
    assert readable_name(data)=='IC EXAMPLE SOIC 8'
