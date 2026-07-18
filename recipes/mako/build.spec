---
name: mako
version: 1.2.4
src: https://files.pythonhosted.org/packages/source/M/Mako/Mako-{version}.tar.gz
depends: [markupsafe, python, setuptools]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1

cp -rpv $PKG_DIR/* /
