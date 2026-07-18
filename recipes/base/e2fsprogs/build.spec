---
name: e2fsprogs
version: 1.47.4
src: https://github.com/tytso/e2fsprogs/archive/refs/tags/v{version}.tar.gz
---
# Get Package

# Build

mkdir -v build
cd       build
../configure --prefix=/usr           \
             --sysconfdir=/etc       \
             --enable-elf-shlibs     \
             --disable-libblkid      \
             --disable-libuuid       \
             --disable-uuidd         \
             --disable-fsck

make 

# Install
sudo make DESTDIR=$PKG_DIR install

rm -fv $PKG_DIR/usr/lib/{libcom_err,libe2p,libext2fs,libss}.a
gunzip -v $PKG_DIR/usr/share/info/libext2fs.info.gz
install-info --dir-file=$PKG_DIR/usr/share/info/dir $PKG_DIR/usr/share/info/libext2fs.info
