---
name: fuse2
version: 2.9.9
src: https://src.fedoraproject.org/repo/pkgs/fuse/fuse-{version}.tar.gz/sha512/3d82fafd04f2924299bb09d2bb144935fa004a43fb9a6568e2e1cc5a60fded2efa1711029a0d7f12b3e6e4501f7217f2ee3545646d89da8dece083cb390f23e2/fuse-{version}.tar.gz
depends: [fuse3]
patches:
  - fuse2.patch
---
# Get Package

# Build
autoreconf -i
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

rm -rf $PKG_DIR/etc/init.d
rm -rf $PKG_DIR/dev
