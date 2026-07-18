---
name: python-installer
version: 1.0.0
src: https://github.com/pypa/installer/archive/refs/tags/{version}.tar.gz
depends: [python, python-flit-core, python-build]
---
# Get Package

# Build

python3 -m build -wn --skip-dependency-check

# Install
python3 -m installer --destdir="$PKG_DIR" dist/*.whl
