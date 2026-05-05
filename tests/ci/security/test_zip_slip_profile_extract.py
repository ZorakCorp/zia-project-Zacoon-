"""Regression tests for safe unpacking of bundled Chromium extensions (.crx / ZIP)."""

import zipfile
from pathlib import Path

import pytest

from browser_use.browser.profile import _safe_zip_extractall


def test_safe_zip_extractall_accepts_normal_layout(tmp_path: Path):
	dest = tmp_path / 'ext'
	dest.mkdir()
	zpath = tmp_path / 'good.zip'
	with zipfile.ZipFile(zpath, 'w') as zf:
		zf.writestr('manifest.json', '{}')
		zf.writestr('subdir/file.txt', 'hi')

	with zipfile.ZipFile(zpath, 'r') as zf:
		_safe_zip_extractall(zf, dest)

	assert (dest / 'manifest.json').read_text() == '{}'
	assert (dest / 'subdir' / 'file.txt').read_text() == 'hi'


@pytest.mark.parametrize(
	'bad_member',
	[
		'../../../outside.txt',
		'/absolute.txt',
	],
)
def test_safe_zip_extractall_rejects_traversal(tmp_path: Path, bad_member: str):
	dest = tmp_path / 'ext'
	dest.mkdir()
	zpath = tmp_path / 'evil.zip'
	with zipfile.ZipFile(zpath, 'w') as zf:
		zf.writestr(bad_member, 'x')

	with zipfile.ZipFile(zpath, 'r') as zf:
		with pytest.raises(ValueError):
			_safe_zip_extractall(zf, dest)
