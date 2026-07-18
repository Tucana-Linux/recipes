---
name: go-md2man
version: 2.0.7
src: https://github.com/cpuguy83/go-md2man/archive/refs/tags/v{version}.tar.gz
depends: [libgcc]
make_depends: [go]
---
# Get Package

# Build

export GOFLAGS="-buildmode=pie -trimpath"

go build -o go-md2man
./go-md2man -in=go-md2man.1.md -out=go-md2man.1

# Install
install -Dm755 go-md2man $PKG_DIR/usr/bin/go-md2man
install -Dm755 go-md2man.1 $PKG_DIR/usr/share/man/man1/go-md2man.1
