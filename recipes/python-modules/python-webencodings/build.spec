---
name: python-webencodings
version: 0.5.1
src: https://github.com/gsnedders/python-webencodings/archive/refs/tags/v{version}.tar.gz
depends: [python]
make_depends: [setuptools]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1
