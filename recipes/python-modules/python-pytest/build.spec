---
name: python-pytest
version: 9.0.3
src: https://files.pythonhosted.org/packages/source/p/pytest/pytest-{version}.tar.gz
depends: [python-packaging, python-pluggy]
make_depends: [setuptools, python-packaging, python-pluggy, wheel, setuptools-scm, python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
