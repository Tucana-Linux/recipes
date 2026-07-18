---
name: meson
version: 1.10.2
src: https://github.com/mesonbuild/meson/releases/download/{version}/meson-{version}.tar.gz
depends: [ninja, python]
make_depends: [setuptools]
---
# Get Package

# Build

pip3 wheel -w dist --no-cache-dir --no-build-isolation --no-deps $PWD

# Install
python3 setup.py install --root=$PKG_DIR --optimize=1

cp -rpv $PKG_DIR/* /
