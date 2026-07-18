---
name: python3.11
version: 3.11.7
src: https://www.python.org/ftp/python/{version}/Python-{version}.tar.xz
depends: [bzip2, expat, libffi, zlib, openssl, sqlite, libxcrypt]
---
# This package is ONLY for building firefox
# As such, this will NOT be updated EVER
# The second that firefox updates to using python 3.12
# this will be removed
# this will also NOT be currencied

# Get Package

# Build

# Disable shared libraries and pip to prevent it from linking to anything
# Firefox has built-in modules so it shouldn't need any modules
# Also shouldn't need optimization
./configure --prefix=/usr/python3.11    \
            --disable-shared      \
            --with-system-expat  \
            --without-ensurepip \ 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
mkdir -p $PKG_DIR/usr/bin
ln -sfv /usr/python3.11/bin/python3.11 $PKG_DIR/usr/bin/python3.11
