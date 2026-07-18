---
name: sshfs
version: 3.7.5
src: https://github.com/libfuse/sshfs/releases/download/sshfs-{version}/sshfs-{version}.tar.xz
depends: [fuse3, glib, openssh]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
