---
name: python-urllib3
version: 2.5.0
src: https://github.com/urllib3/urllib3/releases/download/{version}/urllib3-{version}.tar.gz
depends: [python, python-certifi]
make_depends: [python-hatch-vcs, python-build, python-installer, python-trove-classifiers]
---
# Get Package

# Build

python3 -m build -wn --skip-dependency-check

# Install
sudo python3 -m installer --destdir="$PKG_DIR" dist/*.whl
