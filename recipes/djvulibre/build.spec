---
name: djvulibre
version: 3.5.29
src: https://sourceforge.net/projects/djvu/files/DjVuLibre/{version}/djvulibre-{version}.tar.gz
depends: [libjpeg-turbo, libtiff, hicolor-icons, libgcc]
---
# Get Package

# Build

./configure --prefix=/usr --sysconfdir=/etc --localstatedir=/var

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
