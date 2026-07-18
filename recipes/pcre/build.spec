---
name: pcre
version: 8.45
src: https://sourceforge.net/projects/pcre/files/pcre/{version}/pcre-{version}.tar.bz2
depends: [glibc]
---
#ARCH_PKG=pcre
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --prefix=/usr                     \
            --enable-unicode-properties       \
            --enable-pcre16                   \
            --enable-pcre32                   \
            --enable-pcregrep-libz            \
            --enable-pcregrep-libbz2          \
            --enable-pcretest-libreadline     \
            --disable-static      

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
