---
name: python-pluggy
version: 1.6.0
src: https://files.pythonhosted.org/packages/source/p/pluggy/pluggy-{version}.tar.gz
depends: [python, setuptools-scm, python-packaging]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
