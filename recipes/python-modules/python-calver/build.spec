---
name: python-calver
version: 2025.10.20
src: https://github.com/di/calver/archive/{version}/python-calver-{version}.tar.gz
depends: [python]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
