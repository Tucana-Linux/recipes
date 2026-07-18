---
name: curl
version: 8.19.0
src: https://curl.se/download/curl-{version}.tar.xz
depends: [libpsl, brotli, mitkrb, nghttp2]
---
# Get Package

# Build

./configure --prefix=/usr                           \
            --disable-static                        \
            --with-openssl                          \
            --enable-threaded-resolver              \
            --with-ca-path=/etc/ssl/certs \
            --disable-ldap \
            --disable-ldaps

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

install -v -d -m755 /pkgs/curl/usr/share/doc/curl &&
cp -v -R docs/*     /pkgs/curl/usr/share/doc/curl
