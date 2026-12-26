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
    for i, label in enumerate(path, 1):
        yield label, NAV_URL + '/'.join(path[:i])


def trail(record, path):
    label = record.get('category', 'all categories').capitalize()
    return '**' + label + '** · ' + r'\_'.join(
        f'[{name}]({url})' for name, url in levels(path))
