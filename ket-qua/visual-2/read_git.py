"""Read one archived run in a temporary directory, with SHA-256 verification."""
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import contextmanager
import shutil, sys, hashlib, subprocess, json, zipfile, urllib.request

REPO = 'HieuNM1804/training-free-ZS-SBIR-visual2-evidence'
COMMIT = '62c19611f8c1a2e130c04219b4993626f733ca4d'
INDEX = '0c12aca8ea7f185a49a1486d386e1ae19068d9b95c8b92e7cae97a39c815ed82'

def fetch(name, expected):
    url = f'repos/{REPO}/contents/ket-qua/visual-2/{name}?ref={COMMIT}'
    token = subprocess.check_output(['gh','auth','token','--hostname','github.com'], text=True).strip()
    request = urllib.request.Request('https://api.github.com/' + url,
        headers={'Accept':'application/vnd.github.raw+json', 'User-Agent':'visual2-reader'})
    request.add_unredirected_header('Authorization', 'Bearer ' + token)
    with urllib.request.urlopen(request, timeout=120) as response:
        buf = response.read()
    if hashlib.sha256(buf).hexdigest() != expected:
        raise ValueError('SHA-256 mismatch for ' + name)
    return buf

@contextmanager
def open_run(key):
    files, members = json.loads(fetch('archive-index.json', INDEX))[key]
    with TemporaryDirectory(prefix='visual2-read-') as temp:
        root = Path(temp).resolve()
        def store(name, data):
            path = (root / name).resolve()
            if not path.is_relative_to(root):
                raise ValueError(name)
            path.parent.mkdir(exist_ok=True, parents=True)
            with path.open('xb') as f:
                f.write(data)
        for name, h in files.items():
            store(name, fetch(key + '/' + name, h))
        with zipfile.ZipFile(root / 'results.zip') as archive:
            for name, h in members.items():
                data = archive.read(name)
                if hashlib.sha256(data).hexdigest() != h:
                    raise ValueError(name)
                store(name, data)
        if key == 'V108/pilot1':
            for name, digest in {'split1/moves.csv': '38195338cc6adf7b13a07d098bc328402eecdab7eae139220447dbbac5de0577', 'split2/moves.csv': '848cb50deead263aa19964b0e0971d3cf849d71830911d5d4487197a6d2c22fd'}.items():
                if not (root / name).exists():
                    store(name, fetch(key + '/' + name, digest))
        yield root

@contextmanager
def audit_tree(local):
    receipts = list(local.glob('V*/*/receipt.sha256'))
    missing = [f.parent.relative_to(local) for f in receipts if not (f.parent / 'results.zip').exists()]
    if not missing:
        yield local
        return
    from concurrent.futures import ThreadPoolExecutor
    with TemporaryDirectory(prefix='visual2-audit-') as tmp:
        root = Path(tmp).resolve() / 'runs'
        shutil.copytree(local, root)
        index = json.loads(fetch('archive-index.json', INDEX))
        def restore(rel):
            key = rel.as_posix()
            files, members = index[key]
            dest = root / rel
            def fill(name, expected, read):
                path = (dest / name).resolve()
                if not path.is_relative_to(dest):
                    raise ValueError(name)
                data = path.read_bytes() if path.exists() else read()
                if hashlib.sha256(data).hexdigest() != expected:
                    raise ValueError(str(rel / name))
                if not path.exists():
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(data)
            for name, h in files.items():
                if name == 'results.zip':
                    fill(name, h, lambda: fetch(key + '/' + name, h))
            with zipfile.ZipFile(dest / 'results.zip') as archive:
                for name, h in members.items():
                    fill(name, h, lambda: archive.read(name))
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(restore, missing))
        yield root

if __name__ == '__main__':
    with open_run(sys.argv[1]) as root:
        print(sys.argv[1], 'SHA-256 OK', len(list(root.rglob('*.npz'))), 'NPZ')
