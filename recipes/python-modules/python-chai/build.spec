---
name: python-chai
version: 1.1.2
src: https://files.pythonhosted.org/packages/source/c/chai/chai-{version}.tar.gz
depends: [python]
make_depends: [setuptools, python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
