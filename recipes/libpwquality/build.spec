---
name: libpwquality
version: 1.4.5
src: https://github.com/libpwquality/libpwquality/releases/download/libpwquality-{version}/libpwquality-{version}.tar.bz2
depends: [cracklib, pam]
---
# Get Package

# Build

./configure --prefix=/usr                      \
            --disable-static                   \
            --with-securedir=/usr/lib/security \
            --disable-python-bindings   

# Install
sudo make DESTDIR=$PKG_DIR install
cd python
python3 setup.py build
python3 setup.py install --root=$PKG_DIR --optimize=1
