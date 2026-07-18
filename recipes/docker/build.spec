---
name: docker
version: 1.0
depends: [tini, docker-cli, docker-moby]
---
# meta

# Get Package

# Build

# Install
mkdir -p $PKG_DIR
echo "tini docker-cli docker-moby" > $PKG_DIR/depends
echo "$PKG_VER" > $PKG_DIR/version
tar -cvapf $PACKAGE.tar.xz $PACKAGE
cp $PACKAGE.tar.xz /finished
