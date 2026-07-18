---
name: python-certifi
version: 2026.2.25
src: https://files.pythonhosted.org/packages/source/c/certifi/certifi-{version}.tar.gz
depends: [python]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1
