---
name: lib32-gnutls
version: 3.8.11
src: https://www.gnupg.org/ftp/gcrypt/gnutls/v3.8/gnutls-{version}.tar.xz
depends: [gnutls, lib32-nettle, lib32-p11-kit, lib32-zstd, lib32-brotli, lib32-libtasn1, lib32-glibc]
---
# Get Package

# Build

export CC+="gcc -m32" 
export CXX+="g++ -m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

./configure --prefix=/usr \
            --docdir=/usr/share/doc/gnutls-3.7.8 \
            --disable-rpath \
	    --with-included-libtasn1 \
	    --without-p11-kit \
            --with-included-unistring \
	    --libdir=/usr/lib32 \
	    --host=i686-pc-linux-gnu \

make 

# Install

mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
