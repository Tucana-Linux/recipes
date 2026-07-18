---
name: libcap
version: 2.78
src: https://www.kernel.org/pub/linux/libs/security/linux-privs/libcap2/libcap-{version}.tar.xz
depends: [glibc]
make_depends: [glibc]
---
# Get Package

# Build
export GOPATH="$DIR"
sed -i '/install -m.*STA/d' libcap/Makefile

make  prefix=/usr lib=lib GOFLAGS="-buildmode=pie -mod=readonly -modcacherw" GO_BUILD_FLAGS="-ldflags '-compressdwarf=false -linkmode=external'" 

# Install
make  DESTDIR=$PKG_DIR prefix=/usr lib=lib GOFLAGS="-buildmode=pie -mod=readonly -modcacherw" GO_BUILD_FLAGS="-ldflags '-compressdwarf=false -linkmode=external'" install

cp -rpv $PKG_DIR/* /
