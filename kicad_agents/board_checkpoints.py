"""Publish successful board snapshots in groups, independently of the user's staging area."""
from pathlib import Path
import os
import subprocess
import tempfile

from .work_queue import progress, queue_lock


BATCH_SIZE = 100
PENDING = 'refs/oomp-checkpoints/boards/'
READY = 'refs/oomp-checkpoints/ready'
MAIN = 'refs/heads/main'


class BoardCheckpoints:
    def __init__(self, root):
        self.root = Path(root).resolve()
        git_dir, common_dir = self.git('rev-parse', '--path-format=absolute', '--git-dir',
                                       '--git-common-dir').decode().splitlines()
        self.git_dir = Path(git_dir)
        self.directory = Path(common_dir)/'oomp-checkpoints'

    def git(self, *args, data=b'', index=None):
        env = os.environ.copy()
        if index is not None:
            env['GIT_INDEX_FILE'] = str(index)
        proc = subprocess.run(['git', *args],
                              creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                              cwd=self.root, env=env, input=data,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if proc.returncode:
            detail = (proc.stderr or proc.stdout).decode(errors='replace').strip()
            raise RuntimeError(f"Git checkpoint ({args[0]}) exited with {proc.returncode}: {detail}")
        return proc.stdout

    def oid(self, ref):
        return self.git('rev-parse', '--verify', ref).decode().strip()

    def pending(self):
        rows = self.git('for-each-ref', '--format=%(refname) %(objectname)', PENDING)
        return dict(line.split() for line in rows.decode().splitlines())

    def resume(self):
        with queue_lock(self.directory, wait=True):
            self.require_main()
            self.publish_if_ready(self.pending())

    def record(self, board, *, on_saved=None):
        board = Path(board).resolve()
        if board.parent != self.root/'parts' or not board.name.startswith('oomp_project_'):
            raise ValueError(f'Expected a project under parts: {board}')
        with queue_lock(self.directory, wait=True):
            pending = self.pending()
            if len(pending) >= BATCH_SIZE:
                self.publish_if_ready(pending)
                pending = self.pending()
            self.require_main()
            # Capture the successful output now. Later partial builds and user edits
            # cannot alter this snapshot. A private ref keeps its files reachable.
            path = 'parts/' + board.name
            with tempfile.TemporaryDirectory(dir=self.directory) as temp:
                index = Path(temp)/'index'
                self.git('read-tree', 'HEAD', index=index)
                self.git('--literal-pathspecs', 'add', '-A', '--', path, index=index)
                tree = self.git('write-tree', '--prefix=' + path + '/', index=index).decode().strip()
            ref = PENDING + board.name
            self.git('update-ref', ref, tree)
            if on_saved is not None:
                on_saved()
            pending[ref] = tree
            progress(f'GitHub checkpoint: {len(pending)}/{BATCH_SIZE} distinct boards | {board.name}', indent=4)
            self.publish_if_ready(pending)

    def require_main(self):
        if self.git('symbolic-ref', '--short', 'HEAD').strip() != b'main':
            raise RuntimeError('Board checkpoints target main. Run the launcher from the main checkout.')
        operations = ('MERGE_HEAD', 'CHERRY_PICK_HEAD', 'REVERT_HEAD', 'rebase-merge', 'rebase-apply', 'sequencer')
        if any((self.git_dir/name).exists() for name in operations):
            raise RuntimeError('Finish the active Git operation before publishing board checkpoints.')

    def replace_entries(self, tree, replacements):
        rows = self.git('ls-tree', '-z', tree).split(b'\0') if tree else []
        entries = {row.split(b'\t', 1)[1]: row for row in rows if row}
        for name, oid in replacements.items():
            name = name.encode()
            entries[name] = b'040000 tree ' + oid.encode() + b'\t' + name
        return self.git('mktree', '-z', data=b'\0'.join(entries.values()) + b'\0').decode().strip()

    def clear(self, pending, ready):
        refs = dict(pending)
        if ready:
            refs[READY] = ready
        commands = ''.join(f'delete {ref} {oid}\n' for ref, oid in refs.items())
        self.git('update-ref', '--stdin', data=commands.encode())

    def publish_if_ready(self, pending):
        if len(pending) < BATCH_SIZE:
            return
        self.require_main()
        head = self.oid('HEAD')
        ready = self.git('for-each-ref', '--format=%(objectname)', READY).decode().strip()
        remote = self.git('ls-remote', '--exit-code', 'origin', MAIN).decode().split()[0]
        if not ready:
            if head != remote:
                raise RuntimeError('Local main and origin/main differ. Sync main and rerun to publish the pending boards.')
            parts = self.git('ls-tree', head, '--', 'parts')
            subtrees = {ref.removeprefix(PENDING): tree for ref, tree in pending.items()}
            parts_tree = self.replace_entries(parts.split()[2] if parts else None, subtrees)
            tree = self.replace_entries(head, {'parts': parts_tree})
            if tree == self.oid('HEAD^{tree}'):
                self.clear(pending, None)
                progress(f'All {len(pending)} board snapshots already match origin/main.', indent=4)
                return
            ready = self.git('commit-tree', tree, '-p', head, '-m',
                             f'Checkpoint {len(pending)} completed boards').decode().strip()
            self.git('update-ref', READY, ready)
        parent = self.oid(ready + '^')
        if remote not in (parent, ready):
            # A push can succeed before its acknowledgement reaches the client.
            # A later merge on the server may already contain that checkpoint.
            self.git('fetch', '--no-tags', 'origin', MAIN)
            base = self.git('merge-base', ready, 'FETCH_HEAD').decode().strip()
            if base == ready:
                self.clear(pending, ready)
                progress(f'Confirmed checkpoint {ready[:12]} already on origin/main.', indent=4)
                return
            raise RuntimeError(f'Origin/main moved. Sync main including checkpoint {ready}, then rerun.')
        if head == parent:
            # Two-tree merge updates only checkpoint paths in the real index and
            # preserves unrelated staged edits. -i leaves working files untouched.
            self.git('read-tree', '-i', '-m', parent, ready)
            self.git('update-ref', '-m', 'Checkpoint completed boards', MAIN, ready, parent)
        elif head != ready and self.git('merge-base', head, ready).decode().strip() != ready:
            raise RuntimeError(f'Local main moved during checkpoint {ready}. Pending snapshots are retained.')
        if remote != ready:
            self.git('push', 'origin', ready + ':' + MAIN)
        self.clear(pending, ready)
        progress(f'Published {len(pending)} completed boards to origin/main | {ready[:12]}', indent=4)
