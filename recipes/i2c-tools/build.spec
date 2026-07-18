---
name: i2c-tools
version: 4.4
src: https://www.kernel.org/pub/software/utils/i2c-tools/i2c-tools-{version}.tar.xz
depends: [perl]
make_depends: [python-build, python-installer, setuptools, wheel]
---
# Get Package

# Build
make EXTRA="eeprog"
cd py-smbus
python3 -m build --wheel --skip-dependency-check
cd ..

# Install
sudo make EXTRA="eeprog" PREFIX=$PKG_DIR/usr sbindir=$PKG_DIR/usr/bin install
