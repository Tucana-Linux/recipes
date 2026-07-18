---
name: p11-kit
version: 0.26.2
src: https://github.com/p11-glue/p11-kit/releases/download/{version}/p11-kit-{version}.tar.xz
depends: [coreutils, systemd]
make_depends: [coreutils, systemd, meson, libffi, libtasn1]
---
# Get Package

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
      -Dtrust_paths=/etc/pki/anchors 

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
ln -sfv /usr/libexec/p11-kit/trust-extract-compat \
        $PKG_DIR/usr/bin/update-ca-certificates
