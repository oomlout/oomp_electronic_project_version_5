"""Run only against disposable fixture folders."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from .handoff import apply,code,replay,sha,append_memberships,relative


class Transfer(TestCase):
    def test_ownership(self):
        with TemporaryDirectory() as work:
            root=Path(work).resolve()
            src=root/'stage'
            dst=root/'destination'
            name='boards/test/working.py'
            for directory,data in ((src,b'y=1\n'),(dst,b'y=0\n')):
                (directory/name).parent.mkdir(parents=True)
                (directory/name).write_bytes(data)
            approved={name:dict(live=sha(b'y=0\n'))}
            plan=code(src,dst,approved)
            def busy(root):
                raise ValueError('busy')
            journal=root/'journal'
            with self.assertRaises(ValueError):apply(plan,dst,journal,busy)
            self.assertFalse(journal.exists())
            (dst/name).write_bytes(b'y=2\n')
            with self.assertRaises(ValueError):apply(plan,dst,journal,lambda _:None)
            with self.assertRaises(ValueError):code(src,dst,approved)
            self.assertEqual((dst/name).read_bytes(),b'y=2\n')
            (dst/name).write_bytes(b'y=0\n')
            apply(plan,dst,journal,lambda _:None)
            self.assertEqual((journal/'before'/name).read_bytes(),b'y=0\n')
            self.assertEqual(code(src,dst,approved),{})
            (dst/name).write_bytes(b'y=0\n')
            replay(journal,dst,lambda _:None)
            self.assertEqual((dst/name).read_bytes(),b'y=1\n')
            (dst/name).write_bytes(b'y=7\n')
            with self.assertRaises(ValueError):replay(journal,dst,lambda _:None)
            for bad in ('../file','boards/../file','.git/index','C:/file','/other'):
                with self.assertRaises(ValueError):relative(bad,dst)

    def test_sealed_transfer(self):
        with TemporaryDirectory() as work:
            dest=Path(work).resolve()
            source=dest/'data_not_in_git/next_catalogue'
            journal=source/'journal'
            name='parts/board/a'
            (source/name).parent.mkdir(parents=True)
            (source/name).write_bytes(b'original')
            def interrupted(_):
                if (journal/'changes.json').exists():raise RuntimeError('interrupted')
            with self.assertRaises(RuntimeError):
                apply({name:(None,b'original')},dest,journal,interrupted,staged={name:sha(b'original')})
            self.assertFalse((journal/'after'/name).exists())
            self.assertFalse((dest/name).exists())
            (source/name).write_bytes(b'changed')
            with self.assertRaisesRegex(ValueError,'Damaged transfer'):
                replay(journal,dest,lambda _:None)
            (source/name).write_bytes(b'original')
            replay(journal,dest,lambda _:None)
            self.assertEqual((dest/name).read_bytes(),b'original')
            (dest/name).write_bytes(b'edit')
            self.assertEqual((source/name).read_bytes(),b'original')

    def test_membership(self):
        raw=b'# Comment\nadapter: ["aa0011",\n  "112233"]\nsensor: []\n'
        change={'ab1234':['board_pattern','adapter'],'112244':['board_pattern','sensor']}
        new=append_memberships(raw,change)
        self.assertEqual(append_memberships(new,change),new)
        self.assertTrue(new.startswith(raw[:34]))
        with self.assertRaises(ValueError):append_memberships(new,{'ab1234':['board_pattern','sensor']})
        with self.assertRaises(ValueError):append_memberships(new,{'abcdef':['board_pattern','invented']})

