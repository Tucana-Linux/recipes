---
name: nodejs
version: 25.9.0
src: https://nodejs.org/dist/v{version}/node-v{version}.tar.xz
depends: [c-ares, which, icu, libuv, nghttp2]
---
# Get Package

# Build
# icu76 fix
sed '/pkgicu/s/icu-i18n/& icu-uc/' -i configure.py
./configure --prefix=/usr          \
            --shared-cares         \
            --shared-libuv         \
            --shared-openssl       \
            --shared-nghttp2       \
            --shared-zlib          \
            --with-intl=system-icu

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
