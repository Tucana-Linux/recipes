---
name: python-pytz
version: 2026.1
src: https://pypi.org/packages/source/p/pytz/pytz-{version}.tar.gz
depends: [python]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1
