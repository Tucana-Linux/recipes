---
name: pam
version: 1.7.2
src: https://github.com/linux-pam/linux-pam/releases/download/v{version}/Linux-PAM-{version}.tar.xz
depends: [glibc, libnsl, libxcrypt]
extra_src:
  - https://anduin.linuxfromscratch.org/BLFS/Linux-PAM/Linux-PAM-$PKG_VER-docs.tar.xz
---
# This package does not get installed 

# Get Package

# Build
mkdir build
cd build
meson setup ..        \
  --prefix=/usr       \
  --buildtype=release \
  -D docdir=/usr/share/doc/Linux-PAM

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
install -v -m755 -d $PKG_DIR/etc/pam.d

chmod -v 4755 $PKG_DIR/usr/sbin/unix_chkpwd

install -vdm755 /etc/pam.d &&
cat > $PKG_DIR/etc/pam.d/system-account << "EOF" &&
# Begin /etc/pam.d/system-account

account   required    pam_unix.so

# End /etc/pam.d/system-account

EOF

cat > $PKG_DIR/etc/pam.d/system-auth << "EOF" &&
# Begin /etc/pam.d/system-auth

auth      required    pam_unix.so

# End /etc/pam.d/system-auth
EOF

cp ../system-session $PKG_DIR/etc/pam.d/system-session
cp ../system-password $PKG_DIR/etc/pam.d/system-password

cp ../other $PKG_DIR/etc/pam.d/other
