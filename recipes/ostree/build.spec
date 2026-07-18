---
name: ostree
version: 2026.1
src: https://github.com/ostreedev/ostree/releases/download/v{version}/libostree-{version}.tar.xz
depends: [avahi, bash, curl, fuse3, libgcc, glib, gpgme, libarchive, libgpg-error, which, systemd, zlib, xz]
---
# Get Package

# Build
autoreconf -i
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
