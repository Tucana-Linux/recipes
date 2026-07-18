---
name: glm
version: 1.0.3
src: https://github.com/g-truc/glm/archive/{version}/glm-{version}.tar.gz
---
# Get Package

mkdir -p $PKG_DIR/usr/include
mkdir -p $PKG_DIR/usr/share/doc/glm-0.9.9.8
cp -r glm $PKG_DIR/usr/include/ &&
cp -r doc $PKG_DIR/usr/share/doc/glm-0.9.9.8
