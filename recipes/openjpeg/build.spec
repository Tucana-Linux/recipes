---
name: openjpeg
version: 2.5.4
src: https://github.com/uclouvain/openjpeg/archive/v{version}/openjpeg-{version}.tar.gz
---
# Get Package

# Build

mkdir -v build &&
cd       build &&

cmake -DCMAKE_BUILD_TYPE=Release \
      -DCMAKE_INSTALL_PREFIX=/usr \
      -DBUILD_STATIC_LIBS=OFF ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install

pushd ../doc &&
  for man in man/man?/* ; do
      install -v -D -m 644 $man $PKG_DIR/usr/share/$man
  done
popd

cp -rpv $PKG_DIR/* /
