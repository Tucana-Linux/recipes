---
name: python-imagesize
version: 2.0.0
src: https://files.pythonhosted.org/packages/source/i/imagesize/imagesize-{version}.tar.gz
depends: [python]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
