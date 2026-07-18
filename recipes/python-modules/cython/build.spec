---
name: cython
version: 3.2.4
src: https://github.com/cython/cython/releases/download/{version}/Cython-{version}.tar.gz
depends: [python]
make_depends: [python-build, python-installer, setuptools, wheel]
---
# Get Package

# Build

python3 -m build --wheel --no-isolation

# Install
python3 -m installer --destdir=$PKG_DIR dist/*.whl
