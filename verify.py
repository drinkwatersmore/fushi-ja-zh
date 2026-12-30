"""Check the published Fushi package with only the Python standard library (3.10+)."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / 'Fushi-JA-ZH.zip'
BANKS = [f'term_bank_{i}.json' for i in range(1, 47)]
NOTICES = {'LICENSE.txt', 'LICENSE-MAIN.txt', 'LICENSE-SPOKEN.txt', 'TATOEBA.txt'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_node(node, stats):
    if isinstance(node, str):
        require(node and '\x00' not in node, 'Empty or invalid string')
        return
    if isinstance(node, list):
        require(node, 'Empty content list')
        for part in node:
            check_node(part, stats)
        return
    require(isinstance(node, dict), 'Invalid structured definition')
    require(node['tag'] in {'div', 'span', 'summary', 'details'}, 'Unknown tag')
    content = node['content']
    if node['tag'] == 'details':
        require(len(content) > 1 and content[0]['tag'] == 'summary', 'Invalid details')
    if node.get('data', {}).get('fc') == 'eg':
        require([x.get('lang') for x in content] == ['ja', 'zh'], 'Invalid example')
        stats['examples'] += 1
    check_node(content, stats)


def check(path, *, release=True):
    stats = Counter()
    pairs, forms, main_groups, spoken_groups, spoken_forms = set(), set(), set(), set(), set()
    with ZipFile(path) as z:
        names = z.namelist()
        require(len(set(names)) == len(names), 'Duplicate ZIP filenames')
        require(set(names) == set(BANKS) | NOTICES | {'index.json', 'styles.css'}, 'Unexpected ZIP layout')
        require(z.testzip() is None, 'CRC mismatch')
        info = json.loads(z.read('index.json'))
        require((info['format'], info['sourceLanguage'], info['targetLanguage']) == (3, 'ja', 'zh'), 'Index or language error')
        require(info['sequenced'] is True and info['title'] and info['attribution'], 'Missing metadata')
        for i, filename in enumerate(BANKS, 1):
            spoken = i == len(BANKS)
            raw = z.read(filename)
            if release:
                require('音调 '.encode() not in raw, 'Unexpected pitch table')
            rows = json.loads(raw)
            require(0 < len(rows) <= 8000, f'Invalid row count in {filename}')
            for word, reading, tags, rules, score, defs, group, end in rows:
                require(all(isinstance(x, str) for x in (word, reading, tags, rules, end)), 'Invalid string field')
                require(word.strip() and isinstance(score, (int, float)) and type(group) is int, 'Invalid term')
                key = word, reading
                require(key not in pairs, f'Duplicate word/reading pair {key}')
                pairs.add(key)
                if spoken:
                    require(word not in forms, f'Duplicate headword {word}')
                    require(reading and group > 0, 'Missing spoken reading or sequence')
                    spoken_forms.add(word)
                forms.add(word)
                if group > 0:
                    (spoken_groups if spoken else main_groups).add(group)
                require(len(defs) == 1 and defs[0]['type'] == 'structured-content', 'Invalid definition')
                check_node(defs[0]['content'], stats)
            stats['spoken' if spoken else 'main'] += len(rows)
        require(main_groups.isdisjoint(spoken_groups), 'Overlapping sequence numbers')
        listed = z.read('LICENSE-SPOKEN.txt').decode().split('Adapted entries (lookup spelling)\n')[-1].splitlines()
        require(len(set(listed)) == 360 and set(listed) <= spoken_forms, 'Spoken credit list mismatch')
    stats.update(records=len(pairs), headwords=len(forms))
    expected = dict(main=358038, spoken=1595, records=359633, headwords=342653, examples=69926)
    require(dict(stats) == expected, f'Counts differ from release {stats}')
    for key in [('食べる', 'たべる'), ('じろじろ見る', 'じろじろみる'), ('マジもん', 'まじもん'),
                ('マジモン', 'まじもん'), ('まじもん', 'まじもん'), ('まじモン', 'まじもん'),
                ('だよな', 'だよな'), ('食べちゃった', 'たべちゃった'), ('だって', 'だって')]:
        require(key in pairs, f'Missing sample {key}')
    return dict(stats)


if __name__ == '__main__':
    checksum, name = (ROOT / 'SHA256SUMS').read_text(encoding='utf-8').split()
    require(name == ARCHIVE.name, 'Wrong filename')
    require(sha256(ARCHIVE.read_bytes()).hexdigest() == checksum, 'SHA-256 mismatch')
    print(json.dumps(check(ARCHIVE), indent=2))
