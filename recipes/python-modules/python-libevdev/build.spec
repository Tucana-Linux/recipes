---
name: python-libevdev
version: 0.11
src: https://gitlab.freedesktop.org/libevdev/python-libevdev/-/archive/{version}/python-libevdev-{version}.tar.gz
depends: [python, libevdev]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
