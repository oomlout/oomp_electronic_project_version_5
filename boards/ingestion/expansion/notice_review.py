"""Review retained upstream notices without importing acquisition code."""
from pathlib import Path

# The published README keeps both conflicting notices. The scope decision is
# limited to this exact public hardware packet, never a licence determination.
_POE_NOTICE = 'Review required. The README names TAPR OHL but the included licence file names CC BY-SA 3.0.'
_POE_FILES = {
    'working.brd': '107e4c4cec4f2d58a11ada6a69f305525f6d3bbb8091d64e164dfdfaba0f7e43',
    'working.sch': 'baf29a600855fb14c44a024af8b8799682cff4be8fc572732a61971fc9420020',
    'upstream/1-README.md': '1325e02c32978129e46d692c19428e190533a14fffcf28aa03b0aec44bea7f25',
    'upstream/2-Changes.txt': '01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b',
    'upstream/3-Contrib.txt': 'd62a9c2933d0709da549b295d844447608a6fed2b4b964aff0c5b89564f7503d',
    'upstream/4-License_CC_BY-SA.txt': '11aaa312c103aef1687a4b902c266afc92c8187ce8c4aa6a4573421b626665b2',
}


def reviewed_notice(key, source, credit, page):
    """Require the exact visible credit and independent evidence for conflicts."""
    if credit and credit not in page:
        return False
    if key != '69d912879f20' and not credit.startswith('Review required.'):
        return True
    return (key == '69d912879f20' and credit == _POE_NOTICE and credit in page.splitlines()
            and source.get('upstream_repository') == 'https://github.com/freetronics/POEXTRACT.git'
            and source.get('upstream_commit') == 'c809a131ff7a8efd3ea67076c96bf05c002ca65d'
            and len(source['files']) == len(_POE_FILES)
            and {r['path']: r['sha256'] for r in source['files']} == _POE_FILES
            and all(Path(p).name in page for p in _POE_FILES if p.startswith('upstream/')))


