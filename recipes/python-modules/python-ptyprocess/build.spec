---
name: python-ptyprocess
version: 0.7.0
src: https://pypi.org/packages/source/p/ptyprocess/ptyprocess-{version}.tar.gz
depends: [python]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1
