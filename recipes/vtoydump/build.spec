---
name: vtoydump
version: 1
src: https://github.com/ventoy/vtoydump.git
depends: [mkinitramfs]
make_depends: [bash, gcc, linux-tucana]
---
# Get Package

git clone $URL

# Build

chmod +x build.sh
./build.sh
mkdir -p $PKG_DIR/usr/bin/
cp vtoydump $PKG_DIR/usr/bin

# Install
