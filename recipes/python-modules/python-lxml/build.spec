---
name: python-lxml
version: 6.0.2
src: https://github.com/lxml/lxml/archive/lxml-{version}.tar.gz
depends: [python, cython, libxslt]
make_depends: [pygments, setuptools]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1
