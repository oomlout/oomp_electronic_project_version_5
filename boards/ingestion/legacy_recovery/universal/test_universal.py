"""Local fixtures contain only minimal parser test tokens."""
import pytest
from boards.ingestion.legacy_recovery.universal.index import modern,sha
from boards.ingestion.legacy_recovery.universal.upstream import parse


def test_offsets_and_nested_units():
    data=br'''(kicad_sch (lib_symbols
      (symbol "Example:A" (property "Value" "test (foo) \"") (symbol "A_1_1" (pin input)))
      (symbol "Example:B" (extends "A")))
      (symbol (lib_id "Example:A") (uuid "x")))'''
    records=list(modern(data))
    assert [x[0] for x in records]==['Example:A','Example:B']
    for key,value,digest,lo,hi in records:
        assert sha(data[lo:hi])==digest and data[lo:hi].startswith(b'(symbol "Example:')


def test_malformed():
    with pytest.raises(ValueError):list(modern(b'(kicad_sch (lib_symbols (symbol "A"))'))
    with pytest.raises(ValueError):parse('https://github.com/example/repo/blob/main/file.lib')


def test_no_value_expansion():
    row=list(modern(b'(kicad_symbol_lib (symbol "example" (property "Value" "X"))) ',True))
    assert len(row)==1 and row[0][:2]==('example','X')
