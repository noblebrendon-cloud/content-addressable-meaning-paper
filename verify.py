"""Verify the named v1.0 files and reproduce the published results offline."""
from hashlib import sha256
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

BASE = Path(__file__).resolve().parent
STEM = 'Content-Addressable-Meaning-Paper-v1.0'
DIGESTS = {
    '.pdf': '94a616d856a82429ba45f8fed4de57ea70f8e61cba26ca250005daca3445539b',
    '.zip': '03c121df610b5b7b2a84ec2ba8ecc43da8f09e1ab19f37d163769ee39bfab5e3',
}


def verify():
    for suffix, expected in DIGESTS.items():
        path = BASE / (STEM + suffix)
        if sha256(path.read_bytes()).hexdigest() != expected:
            raise SystemExit('Unexpected SHA-256 for ' + path.name)
    with TemporaryDirectory() as work, ZipFile(BASE / (STEM + '.zip')) as archive:
        # The digest check above pins the entire reviewed inventory.
        if archive.read(STEM + '/' + STEM + '.pdf') != (BASE / (STEM + '.pdf')).read_bytes():
            raise SystemExit('PDF copies differ')
        archive.extractall(work)
        run([sys.executable, '-I', '-B', 'reproduce.py'], cwd=Path(work) / STEM, check=True)


if __name__ == '__main__':
    verify()
