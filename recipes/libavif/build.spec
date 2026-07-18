---
name: libavif
version: 1.4.1
src: https://github.com/AOMediaCodec/libavif/archive/v{version}/libavif-{version}.tar.gz
depends: [gdk-pixbuf, libaom]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DAVIF_CODEC_AOM=ON         \
      -DAVIF_LIBYUV=OFF \
      -DAVIF_BUILD_GDK_PIXBUF=ON  \
      -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

sudo
