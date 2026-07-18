---
name: buildkit
version: 0.28.0
src: https://github.com/moby/buildkit/archive/refs/tags/v{version}.tar.gz
depends: [runc, containerd]
make_depends: [go, git]
---
# Get Package

# Build

sed -i 's:/usr/local:/usr:' \
  examples/systemd/{system,user}/*.service

mkdir build

export GOPATH=/blfs/builds/$DIR
go mod download

go build -v \
  -o build \
  ./cmd/...

# Install

install -vDm755 -t $PKG_DIR/usr/bin build/*

install -vDm644 -t $PKG_DIR/usr/share/doc/$PACKAGE README.md
cp -rpv docs/* $PKG_DIR/usr/share/doc/$PACKAGE/

install -vDm644 -t $PKG_DIR/usr/lib/systemd/system examples/systemd/system/*
install -vDm644 -t $PKG_DIR/usr/lib/systemd/user examples/systemd/user/*
