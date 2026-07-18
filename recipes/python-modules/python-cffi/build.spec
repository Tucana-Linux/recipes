---
name: python-cffi
version: 2.0.0
src: https://files.pythonhosted.org/packages/source/c/cffi/cffi-{version}.tar.gz
depends: [python, libffi, python-pycparser]
make_depends: [setuptools, python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
