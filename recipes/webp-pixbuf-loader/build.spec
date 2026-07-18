---
name: webp-pixbuf-loader
version: 0.2.7
src: https://github.com/aruiz/webp-pixbuf-loader/archive/{version}/webp-pixbuf-loader-{version}.tar.gz
depends: [gdk-pixbuf, libwebp]
---
# Get Package

# Build

# Fix libwebp dependency
sed -i 's|>1\.3|>=1\.3|g' meson.build 

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

sudo
