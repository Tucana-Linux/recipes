---
name: libgsf
version: 1.14.56
src: https://download.gnome.org/sources/libgsf/1.14/libgsf-{version}.tar.xz
depends: [bzip2, libxml2, gdk-pixbuf]
---
# Get Package

# Build
autoreconf -fiv
./configure     --prefix=/usr \
    --sysconfdir=/etc \
    --localstatedir=/var \
    --disable-static \
    --enable-introspection \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
