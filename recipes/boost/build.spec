---
name: boost
version: 1.88.0
src: https://github.com/boostorg/boost/releases/download/boost-{version}/boost-{version}-b2-nodocs.tar.xz
depends: [which, icu]
---
#HOLD_TUCANA

# Get Package

# Build
./bootstrap.sh --prefix=$PKG_DIR/usr --with-python=python3 &&
./b2 stage  threading=multi

# Install
./b2 install threading=multi

cp -rpv $PACKAGE/* /
