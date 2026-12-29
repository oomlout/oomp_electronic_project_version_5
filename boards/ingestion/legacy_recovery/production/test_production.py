import pytest
from boards.functional_blocks.catalogue.intake.working import floating_legacy_contact
from boards.ingestion.legacy_recovery.production.library import eligible


def test_legacy_unit_net():
    net='Net-(U1-Pad30)'
    label='unconnected-(U1B-P0.1_IO-Pad30)'
    pin=dict(unit='B',pin='30',name='P0.1_IO',net=label)
    proof={net:('U1','30')}
    signals={net:[dict(kind='pad',reference='U1',number='30')]}
    def inspect(p=pin,orig=proof,converted=proof):
        return floating_legacy_contact(p,'U1',[net],signals,{label:1},orig,converted)
    assert inspect()
    assert not inspect(orig={})
    assert not inspect(converted={})
    assert not inspect(dict(pin,unit='A'))
    assert not inspect(dict(pin,name='P0.2_IO'))
    signals[net].append(dict(kind='via'))
    assert not inspect()


def test_refuse_unvalidated_sources():
    assert not eligible(dict(status='candidate'))
    assert not eligible(dict(status='connectivity_conflict'))
    assert not eligible(dict(status='pin_match',pins=3,numbered_pads=4))
