---
name: python-setproctitle
version: 1.3.7
src: https://pypi.org/packages/source/s/setproctitle/setproctitle-{version}.tar.gz
depends: [python]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1
