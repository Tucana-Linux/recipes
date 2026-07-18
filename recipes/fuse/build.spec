---
name: fuse3
version: 3.18.2
src: https://github.com/libfuse/libfuse/releases/download/fuse-{version}/fuse-{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build

sed -i '/^udev/,$ s/^/#/' util/meson.build 
mkdir build
cd build

meson setup --prefix=/usr --buildtype=release .. 

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
chmod u+s $PKG_DIR/usr/bin/fusermount3 
mkdir -p $PKG_DIR/etc/
cp ../fuse.conf $PKG_DIR/etc/fuse.conf
sudo ninja install
