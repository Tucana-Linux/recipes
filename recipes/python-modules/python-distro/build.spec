---
name: python-distro
version: 1.9.0
src: https://pypi.org/packages/source/d/distro/distro-{version}.tar.gz
depends: [python]
---
# Get Package

# Build

python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
