---
name: go
version: 1.26.2
src: https://go.dev/dl/go{version}.src.tar.gz
depends: [glibc]
---
#ARCH_PKG=go
#ARCH_VAR=pkgver

# Get Package

# Build

export GOARCH=amd64
export GOAMD64=v1 # make sure we're building for the right x86-64 version
export GOROOT_FINAL=/usr/lib/go
export GOROOT_BOOTSTRAP=/opt/usr/lib/go
cd src
./make.bash -v 

# Install
mkdir -p $PKG_DIR/usr/bin
mkdir -p $PKG_DIR/usr/lib/go
mkdir -p $PKG_DIR/usr/share/doc/go
cd ../
cp -rpv bin pkg src lib misc api test $PKG_DIR/usr/lib/go

cp -rpv doc/* $PKG_DIR/usr/share/doc/go

ln -sfv /usr/lib/go/bin/go $PKG_DIR/usr/bin/go
ln -sfv /usr/lib/go/bin/gofmt $PKG_DIR/usr/bin/gofmt

cp go.env $PKG_DIR/usr/lib/go/
