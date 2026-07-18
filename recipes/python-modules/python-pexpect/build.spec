---
name: python-pexpect
version: 4.9.0
src: https://pypi.org/packages/source/p/pexpect/pexpect-{version}.tar.gz
depends: [python]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1
