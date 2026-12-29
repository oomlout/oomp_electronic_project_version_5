"""Legacy names are leads and must retain all competing definitions."""
import pytest
from boards.ingestion.legacy_recovery.working import candidates,definitions
from boards.ingestion.legacy_recovery.download import selected


@pytest.mark.parametrize('header',['EESCHEMA-LIB Version 2.0','EESchema-LIBRARY Version 2.4'])
def test_alias(header):
    data=(header+'\r\nDEF ~Base U 0 40 Y Y 1 0 N\r\nALIAS A B\r\nENDDEF\r\n').encode()
    rows=list(definitions(data))
    assert [k for k,_,_ in rows]==['Base','A','B']
    assert {parent for _,parent,_ in rows}=={'Base'}
    assert len({sha for _,_,sha in rows})==1


def test_partial_and_conflicted():
    for raw in [b'<<<<<<< HEAD\nEESchema-LIBRARY Version 2.4',b'EESchema-LIBRARY Version 2.4\nDEF C C']:
        with pytest.raises(ValueError):
            list(definitions(raw))


def test_scoped_lookup():
    lookup={('A','C'):{'1','2'},('B','C'):{'3'}}
    assert candidates('A:C',['B'],lookup)=={'1','2'}
    assert candidates('C',['A','B'],lookup)=={'1','2','3'}
    assert not candidates('C',[],lookup)
    assert not candidates('x:C',['B'],lookup)


def test_ignore_footprints_and_example_caches():
    assert selected('library/conn.lib','library/')
    assert not selected('library/board-cache.lib','library/')
    assert not selected('library/model.step','library/')
    assert not selected('Footprint.pretty/a.lib','library/')
