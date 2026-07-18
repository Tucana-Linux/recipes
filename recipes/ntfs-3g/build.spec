---
name: ntfs-3g
version: 2022.10.3
src: https://tuxera.com/opensource/ntfs-3g_ntfsprogs-{version}.tgz
depends: [fuse2]
---
#HOLD_TUCANA
#NO_CURRENCY

# Get Package

# Build

./configure --prefix=/usr        \
            --disable-static     \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
mkdir -p $PKG_DIR/usr/sbin $PKG_DIR/usr/share/man/man8
ln -sv ../bin/ntfs-3g $PKG_DIR/usr/sbin/mount.ntfs &&
ln -sv ntfs-3g.8 $PKG_DIR/usr/share/man/man8/mount.ntfs.8
