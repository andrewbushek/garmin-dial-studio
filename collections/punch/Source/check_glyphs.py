"""Verify Homenaje's BMFont atlases against the Garmin SDK 2-bit packing path.

Run python3 -B check_glyphs.py /path/to/sdk with Python 3, Pillow and a JDK.
Only a JSON report goes to standard output. No SDK files are distributed.
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import json
import re
import subprocess
import sys
import tempfile
from xml.etree import ElementTree as ET
from PIL import Image, ImageChops
from layouts import D

SRC = Path(__file__).resolve().parent
DIGITS = '0123456789'
NEEDED = {
    'time': DIGITS + ':', 'hours': DIGITS, 'minutes': DIGITS,
    'date': DIGITS + ' ABCDEFGHIJKLMNOPQRSTUVWXYZ',
    'steps': DIGITS + ',-k', 'miles': DIGITS + '.-',
    'battery': DIGITS + '%-', 'sunset': DIGITS + ':-', 'vo2': DIGITS + '-'
}

def check(ok, message):
    if not ok:
        raise ValueError(message)

def collect():
    groups = {}
    manifests = []
    for face, design in sorted(D.items()):
        folder = SRC / face / 'resources'
        needed = {'Rest': set(NEEDED['time']), 'Calendar': set(NEEDED['date'])}
        for field, x, y, key, color in design['fields']:
            needed.setdefault(key, set()).update(NEEDED[field])
        paths = {p.stem: p for p in folder.glob('*.fnt')}
        check(needed.keys() <= paths.keys(), f'{face} is missing {sorted(needed.keys() - paths.keys())}')
        resource_xml = folder / 'resources.xml'
        if resource_xml.is_file():
            declared = ET.parse(resource_xml).findall('.//font')
            check(len(declared) == len(paths) and
                  {n.get('id') for n in declared} == set(paths) and
                  all(n.get('filename') == n.get('id') + '.fnt' and n.get('antialias') == 'true'
                      for n in declared), f'{face} font declarations do not match its resources')
            manifests.append(face)
        for key, path in sorted(paths.items()):
            label = face + '/' + key
            png = path.with_suffix('.png')
            check(png.is_file(), f'{label} has no PNG')
            descriptor = path.read_bytes()
            pages = re.findall(r'^page\s+id=0\s+file="([^"]+)"', descriptor.decode(), re.M)
            check(pages == [png.name], f'{label} has an unexpected font page')
            digest = sha256(sha256(descriptor).digest() + sha256(png.read_bytes()).digest()).hexdigest()
            group = groups.setdefault(digest, dict(path=path, used_by=[], required=set()))
            group['used_by'].append(label)
            group['required'].update(needed.get(key, set()))
    check(groups, 'No face fonts found')
    return groups, manifests

def unpack(folder):
    result = {}
    for line in (folder/'sizes.txt').read_text().splitlines():
        n, width, height, stride = map(int, line.split())
        data = (folder/f'{n}.bin').read_bytes()
        check(chr(n) not in result and stride*4 >= width and len(data) >= stride*height,
              f'Invalid SDK bitmap for character {n}')
        pixels = bytes(85*((data[y*stride + x//4] >> ((x%4)*2)) & 3)
                       for y in range(height) for x in range(width))
        result[chr(n)] = Image.frombytes('L', (width, height), pixels)
    return result

def validate(group, output):
    path = group['path']
    label = group['used_by'][0]
    actual = unpack(output)
    with Image.open(path.with_suffix('.png')) as image:
        check(image.mode == 'RGB' and len({band.tobytes() for band in image.split()}) == 1,
              f'{label} must use opaque grayscale RGB')
        mask = image.getchannel('R').point([85*((3*v+127)//255) for v in range(256)])
    seen = set()
    levels = set()
    height = declared = None
    for line in path.read_text().splitlines():
        d = {k:int(v) for k,v in re.findall(r'([a-zA-Z]+)=(-?\d+)', line)}
        if line.startswith('common '):
            height = d['lineHeight']
            check((d['scaleW'],d['scaleH']) == mask.size and d['pages'] == 1,
                  f'{label} has inconsistent atlas dimensions')
        if line.startswith('chars '):
            declared = d['count']
        if not line.startswith('char '):
            continue
        char = chr(d['id'])
        glyph = f'{label} U+{ord(char):04X}'
        check(char in actual and char not in seen, f'{glyph} missing or duplicated')
        seen.add(char)
        x,y,w,h,dx,dy,adv = [d[n] for n in ('x','y','width','height','xoffset','yoffset','xadvance')]
        check(0 <= x <= mask.width-w and 0 <= y <= mask.height-h and
              0 <= dx <= adv-w and 0 <= dy <= height-h, f'{glyph} exceeds its bounds')
        expected = Image.new('L', (adv,height))
        expected.paste(mask.crop((x,y,x+w,y+h)), (dx,dy))
        pixels = actual[char]
        check(pixels.size == expected.size and ImageChops.difference(pixels,expected).getbbox() is None,
              f'{glyph} differs from the SDK output')
        check(bool(pixels.getbbox()) == (char != ' '), f'{glyph} unexpected blank or ink')
        levels.update(v for _,v in pixels.getcolors())
    check(seen == actual.keys() and len(seen) == declared, f'{label} character count mismatch')
    check(group['required'] <= seen, f'{label} lacks {sorted(group["required"] - seen)}')
    check(sorted(levels) == [0,85,170,255], f'{label} lost antialias levels')
    return dict(used_by=group['used_by'], characters=len(seen), coverage=sorted(levels))

def verify(sdk):
    groups, manifests = collect()
    jar = sdk/'bin'/'monkeybrains.jar'
    check(jar.is_file(), 'Supply the SDK root containing bin/monkeybrains.jar')
    with tempfile.TemporaryDirectory() as td:
        command = ['java','-cp',str(jar),str(SRC/'PixelReport.java'),td]
        command.extend(str(group['path']) for group in groups.values())
        run = subprocess.run(command, capture_output=True, text=True)
        if run.returncode:
            raise ValueError('The Garmin font export failed. Check the SDK and JDK versions.')
        fonts = {digest:validate(group, Path(td)/str(i))
                 for i,(digest,group) in enumerate(groups.items())}
    version = sdk/'bin'/'version.txt'
    return dict(status='PASS', scope='Homenaje bitmap fonts, SDK conversion only. No simulator or hardware test.',
                sdk=version.read_text().strip() if version.is_file() else 'unknown',
                projects=sorted(D), resource_xml_checked=manifests,
                app_font_files=sum(len(info['used_by']) for info in fonts.values()),
                unique_font_pairs=len(fonts),
                unique_app_glyphs=sum(info['characters'] for info in fonts.values()),
                fonts=fonts)

if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('sdk', type=Path)
    args = parser.parse_args()
    try:
        report = verify(args.sdk.expanduser().resolve())
    except ValueError as exc:
        print(json.dumps(dict(status='FAIL', reason=str(exc)), indent=2))
        sys.exit(1)
    except (OSError, KeyError, ET.ParseError, IndexError) as exc:
        print(json.dumps(dict(status='FAIL', reason=type(exc).__name__ + ' during font verification'), indent=2))
        sys.exit(1)
    print(json.dumps(report, indent=2))
