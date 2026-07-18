---
name: python-pillow
version: 11.3.0
src: https://github.com/python-pillow/Pillow/archive/refs/tags/{version}.tar.gz
depends: [python]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1
