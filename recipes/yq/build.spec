---
name: yq
version: 4.52.4
src: https://github.com/mikefarah/yq/archive/refs/tags/v{version}.tar.gz
make_depends: [go]
---
# Get Package

# Build

go mod vendor
go build .

# Install
install -Dt $PKG_DIR/usr/bin yq
install -Dt $PKG_DIR/usr/share/licenses/$PACKAGE LICENSE

cp -rpv $PKG_DIR/* /
