---
name: neptune
version: 0.5.1
src: https://github.com/Tucana-Linux/neptune/releases/download/{version}/neptune-{version}.tar.gz
depends: [python-packaging, pyyaml, python-rich, python-requests]
make_depends: [python-build, python-installer]
extra_src:
  - https://raw.githubusercontent.com/Tucana-Linux/neptune/refs/tags/$PKG_VER/doc/repositories.yaml
  - https://raw.githubusercontent.com/Tucana-Linux/neptune/refs/tags/$PKG_VER/doc/config.yaml
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check
mkdir -p doc
cd doc
cd ..

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl

# make inital directories
mkdir -p $PKG_DIR/var/lib/neptune/cache/depend
mkdir -p $PKG_DIR/var/lib/neptune/file-lists
mkdir -p $PKG_DIR/etc/neptune
mkdir -p $PKG_DIR/usr/share/doc/neptune/

# base config
cp /blfs/builds/$DIR/doc/config.yaml $PKG_DIR/etc/neptune
cp /blfs/builds/$DIR/doc/repositories.yaml $PKG_DIR/etc/neptune
