"""Shared role colours and GitHub links for actual taxonomy levels."""
from project_config import PROJECT_URL
from ..common.working import CONFIG, read

CATEGORIES = read(CONFIG/'categories.yaml')
ROLES = {path: name for name, row in CATEGORIES.items() for path in row['paths']}
if len(ROLES) != sum(len(row['paths']) for row in CATEGORIES.values()):
    raise ValueError('Duplicate category assignment')
NAV_URL = PROJECT_URL.rstrip('/') + '/tree/main/navigation/'


def category(path):
    """Use the longest configured path, without splitting underscores."""
    while path:
        if path in ROLES:
            name = ROLES[path]
            return dict(category=name, color=CATEGORIES[name]['color'])
        path = path.rpartition('/')[0]
    raise ValueError('Missing functional category')


def levels(path):
    from ..examples.working import MAKERS, lookup
    if path and path[0]=="board_pattern" and path[-1] in MAKERS:
        path=path[:-1]
    stop = next((i for i, item in enumerate(path) if item in MAKERS), len(path)) if path[0]=='functional_block' else len(path)
    address = lookup().get('_'.join(path)) if stop < len(path) else None
    for i, label in enumerate(path, 1):
        if i>stop and address:
            yield label, PROJECT_URL.rstrip('/') + '/tree/main/parts/' + address
        else:
            yield label, NAV_URL + '/'.join(path[:min(i,stop)])


def trail(record, path):
    label = record.get('category', 'all categories').capitalize()
    return '**' + label + '** · ' + r'\_'.join(
        f'[{name}]({url})' for name, url in levels(path))
