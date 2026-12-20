"""Optional, user-configured image source. No editor data is passed."""

from pathlib import Path
import subprocess
import sys

from PIL import Image


def generate(script):
    source = Path(script)
    if not source.is_absolute() or not source.is_file():
        raise ValueError('Expected an absolute script path')
    data = subprocess.check_output(
        [sys.executable, '-I', str(source)], cwd=str(source.parent))
    result = data.decode('utf-8').strip()
    if not result:
        return None
    path = Path(result)
    if (not path.is_absolute() or path.parent != source.parent
            or path.is_symlink() or not path.is_file()
            or path.suffix.lower() not in {'.png', '.jpg', '.jpeg', '.webp'}):
        raise ValueError('Invalid generator result')
    with Image.open(path, formats=['PNG', 'JPEG', 'WEBP']) as image:
        if image.width * image.height > 24000000:
            raise ValueError('Image too large')
        image.load()
    return str(path)
