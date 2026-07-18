---
name: pyparsing
version: 3.3.2
src: https://github.com/pyparsing/pyparsing/releases/download/{version}/pyparsing-{version}.tar.gz
depends: [python, python-flit-core]
make_depends: [python-packaging]
---
# Get Package

# Build

  python3 -m build -nw

# Install
python3 -m installer --destdir="$PKG_DIR" dist/*.whl
