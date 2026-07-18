---
name: python-protobuf
version: 7.34.1
src: https://files.pythonhosted.org/packages/source/p/protobuf/protobuf-{version}.tar.gz
depends: [glibc, protobuf]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1
