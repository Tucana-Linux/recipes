---
name: wheel
version: 0.46.3
src: https://pypi.org/packages/source/w/wheel/wheel-{version}.tar.gz
depends: [python]
make_depends: [python-packaging]
---
# Get Package

# Build

python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
