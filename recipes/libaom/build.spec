---
name: libaom
version: 3.13.3
src: https://storage.googleapis.com/aom-releases/libaom-{version}.tar.gz
make_depends: [nasm]
---
# Get Package

# Build

mkdir abuild
cd abuild

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DBUILD_SHARED_LIBS=1       \
      -DENABLE_DOCS=no            \
      -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
rm -v $PKG_DIR/usr/lib/libaom.a
sudo ninja install
rm -v /usr/lib/libaom.a
