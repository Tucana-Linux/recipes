---
name: libelf
version: 0.194
src: https://sourceware.org/ftp/elfutils/{version}/elfutils-{version}.tar.bz2
depends: [glibc, zlib]
subpackage:
  elfutils:
    depends: [libelf]
---
#ARCH_PKG=elfutils
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --prefix=/usr                \
            --disable-debuginfod         \
	    --sysconfdir=/etc \
	    --program-prefix="eu-" \
            --enable-libdebuginfod=dummy

make 

# Install
sudo make DESTDIR=$ELFUTILS_DIR install

# libelf
mkdir -p $PKG_DIR/etc/profile.d
mkdir -p $PKG_DIR/usr/{include,lib}
mv $ELFUTILS_DIR/usr/lib/* $PKG_DIR/usr/lib/
mv $ELFUTILS_DIR/usr/include/* $PKG_DIR/usr/include/
mv $ELFUTILS_DIR/etc/profile.d/* $PKG_DIR/etc/profile.d
# manpages in main elfutils package

install -vm644 config/libelf.pc $PKG_DIR/usr/lib/pkgconfig
rm $PKG_DIR/usr/lib/libelf.a

# libelf

# elfutils

cp -rpv $PKG_DIR/* /
cp -rpv $ELFUTILS_DIR/* /
