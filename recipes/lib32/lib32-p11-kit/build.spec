---
name: lib32-p11-kit
version: 0.26.2
src: https://github.com/p11-glue/p11-kit/releases/download/{version}/p11-kit-{version}.tar.xz
depends: [p11-kit]
make_depends: [coreutils, systemd, meson, libffi, libtasn1]
---
# Get Package
export CC="gcc -m32"
export CXX="g++ -m32"
export PKG_CONFIG_PATH="i686-pc-linux-gnu-pkg-config"

# Build

sed '20,$ d' -i trust/trust-extract-compat &&
cat >> trust/trust-extract-compat << "EOF"
# Copy existing anchor modifications to /etc/ssl/local
/usr/libexec/make-ca/copy-trust-modifications

# Update trust stores
/usr/sbin/make-ca -r
EOF

mkdir p11-build
cd p11-build

meson setup --prefix=/usr       \
      --buildtype=release \
      -Dtrust_paths=/etc/pki/anchors \
      --libdir=/usr/lib32

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
