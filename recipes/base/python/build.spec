---
name: python
version: 3.14.4
src: https://www.python.org/ftp/python/{version}/Python-{version}.tar.xz
depends: [bzip2, expat, libffi, zlib, openssl, sqlite, libxcrypt]
make_depends: [tk]
---
# Get Package

# Build
./configure --prefix=/usr        \
            --enable-shared      \
            --with-system-expat  \
            --with-system-ffi    \
            --with-tk \
            --enable-optimizations \
            --with-ensurepip=install \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
mkdir -p $PKG_DIR/etc
cp ../pip.conf $PKG_DIR/etc/pip.conf

# For some reason pip does not install by default even with ensurepip on
curl -sSL https://bootstrap.pypa.io/get-pip.py -o get-pip.py
python3 get-pip.py --ignore-installed --root=$PKG_DIR
rm get-pip.py

# Add python symlink
ln -sfv /usr/bin/python3 $PKG_DIR/usr/bin/python
