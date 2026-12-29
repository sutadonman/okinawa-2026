#!/usr/bin/env python3
"""Give the plush parts of a Bob GLB a fuzzy fabric texture for real-time viewers.

Bob writes fur only into renders; this adds what a game engine or web viewer can show instead:
a tiling normal map of short, slightly clumped pile on every fur material, plus soft sheen.
Run tools/glb_uv.py on the GLB first (it adds the UVs the map needs).

usage: plush_tex.py IN.glb OUT.glb [--size 512] [--strength 0.9]
"""
import argparse, io, json, struct
import numpy as np
from PIL import Image

FUR = {'blue', 'orange', 'white', 'cyan', 'wing_blue'}
FELT = {'beak', 'feet'}


def read_glb(path):
    data = open(path, 'rb').read()
    off, doc, binary = 12, None, b''
    while off < len(data):
        size, kind = struct.unpack_from('<II', data, off)
        if kind == 0x4E4F534A:
            doc = json.loads(data[off + 8:off + 8 + size])
        elif kind == 0x004E4942:
            binary = bytes(data[off + 8:off + 8 + size])
        off += 8 + size
    return doc, bytearray(binary)


def write_glb(path, doc, binary):
    js = json.dumps(doc, separators=(',', ':')).encode()
    js += b' ' * (-len(js) % 4)
    binary += b'\0' * (-len(binary) % 4)
    total = 12 + 8 + len(js) + 8 + len(binary)
    with open(path, 'wb') as f:
        f.write(struct.pack('<III', 0x46546C67, 2, total))
        f.write(struct.pack('<II', len(js), 0x4E4F534A) + js)
        f.write(struct.pack('<II', len(binary), 0x004E4942) + binary)


def band(n, rng, lo, hi):
    """Tileable noise with features between lo and hi pixels across (filtered in Fourier space)."""
    f = np.fft.fftfreq(n)
    r = np.sqrt(f[:, None] ** 2 + f[None, :] ** 2) + 1e-9
    keep = np.exp(-((np.log(r) - np.log(2 / (lo + hi))) ** 2) / (2 * 0.45 ** 2))
    h = np.real(np.fft.ifft2(np.fft.fft2(rng.standard_normal((n, n))) * keep))
    return (h - h.mean()) / h.std()


def pile_normal_map(n, seed=7):
    rng = np.random.default_rng(seed)
    # fibre tips (a few pixels), small tufts, and a gentle unevenness of the pile
    h = 0.3 * band(n, rng, 2, 5) + 0.6 * band(n, rng, 12, 30) + 0.35 * band(n, rng, 60, 160)
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / 2
    gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) / 2
    k = 3.5
    nx, ny, nz = -k * gx, -k * gy, np.ones_like(h)
    l = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
    rgb = np.stack([nx / l, ny / l, nz / l], -1) * 0.5 + 0.5
    img = Image.fromarray((rgb * 255 + 0.5).clip(0, 255).astype(np.uint8), 'RGB')
    buf = io.BytesIO()
    img.save(buf, 'PNG', optimize=True)
    return buf.getvalue()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('dst')
    ap.add_argument('--size', type=int, default=512)
    ap.add_argument('--strength', type=float, default=0.9)
    a = ap.parse_args()
    doc, binary = read_glb(a.src)
    png = pile_normal_map(a.size)
    binary += b'\0' * (-len(binary) % 4)
    doc.setdefault('bufferViews', []).append({'buffer': 0, 'byteOffset': len(binary), 'byteLength': len(png)})
    binary += png
    doc['buffers'][0]['byteLength'] = len(binary)
    doc.setdefault('images', []).append({'bufferView': len(doc['bufferViews']) - 1, 'mimeType': 'image/png', 'name': 'plush_pile_normal'})
    doc.setdefault('samplers', []).append({'magFilter': 9729, 'minFilter': 9987, 'wrapS': 10497, 'wrapT': 10497})
    doc.setdefault('textures', []).append({'source': len(doc['images']) - 1, 'sampler': len(doc['samplers']) - 1})
    tex = len(doc['textures']) - 1
    done = []
    for m in doc['materials']:
        name = m.get('name', '')
        if name in FUR or name in FELT:
            m['normalTexture'] = {'index': tex, 'scale': a.strength if name in FUR else 0.35}
            pbr = m.setdefault('pbrMetallicRoughness', {})
            pbr['roughnessFactor'] = 1.0
            sheen = m.setdefault('extensions', {}).setdefault('KHR_materials_sheen', {})
            base = pbr.get('baseColorFactor', [1, 1, 1, 1])[:3]
            sheen['sheenColorFactor'] = [c * 0.7 for c in base] if name in FUR else [c * 0.5 for c in base]
            sheen['sheenRoughnessFactor'] = 0.75 if name in FUR else 0.5
            done.append(name)
    used = doc.setdefault('extensionsUsed', [])
    if 'KHR_materials_sheen' not in used:
        used.append('KHR_materials_sheen')
    write_glb(a.dst, doc, binary)
    print(f'{a.dst}: pile texture on {", ".join(done)} ({len(png)} bytes PNG)')


if __name__ == '__main__':
    main()
