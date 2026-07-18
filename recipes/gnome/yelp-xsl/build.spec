---
name: yelp-xsl
version: 49.0
src: https://download.gnome.org/sources/yelp-xsl/{major}/yelp-xsl-{version}.tar.xz
make_depends: [itstool, libxslt, meson]
---
# Get Package

# Build

mkdir build
cd build
meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
