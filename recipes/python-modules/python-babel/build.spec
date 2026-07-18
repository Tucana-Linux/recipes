---
name: python-babel
version: 2.18.0
src: https://files.pythonhosted.org/packages/source/B/Babel/babel-{version}.tar.gz
depends: [python-pytz]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
