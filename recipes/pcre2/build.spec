---
name: pcre2
version: 10.47
src: https://github.com/PCRE2Project/pcre2/releases/download/pcre2-{version}/pcre2-{version}.tar.bz2
depends: [libgcc, bash, bzip2, zlib]
---
# Get Package

# Build

./configure --prefix=/usr                       \
            --enable-unicode                    \
            --enable-jit                        \
            --enable-pcre2-16                   \
            --enable-pcre2-32                   \
            --enable-pcre2grep-libz             \
            --enable-pcre2grep-libbz2           \
            --enable-pcre2test-libreadline      \
            --disable-static 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
