---
name: systemd
version: 260.1
src: https://github.com/systemd/systemd/archive/v{version}/systemd-{version}.tar.gz
depends: [kbd, cryptsetup, pam, glibc, util-linux, libcap, acl, attr, libidn2, libseccomp, iptables, dbus, libgcrypt, p11-kit, libxcrypt]
make_depends: [gperf, pam, glibc, util-linux, libcap, acl, attr, gnu-efi, jinja]
---
# Get Package

# Build
sed -i -e 's/GROUP="render"/GROUP="video"/' \
       -e 's/GROUP="sgx", //' rules.d/50-udev-default.rules.in

mkdir build
cd build

meson setup --prefix=/usr                 \
      --buildtype=release           \
      -Ddefault-dnssec=no           \
      -Dfirstboot=false             \
      -Dinstall-tests=false         \
      -Ddev-kvm-mode=0660     \
      -Dfallback-hostname="tucana" \
      -Dman=enabled                    \
      -Dsysusers=true    \
      -Drpmmacrosdir=no             \
      -Dhomed=false                 \
      -Duserdb=true                 \
      -Ddefault-locale='C.UTF-8' \
      -Dlocalegen-path=/usr/bin/locale-gen \
      -Dmode=release                \
      -Dpam=true                    \
      -Dpamconfdir=/etc/pam.d       \
      -Dsbat-distro="tucana" \
      -Dsbat-distro-url="https://tucanalinux.org/" \
      ..      
      
ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
cp ../systemd-user $PKG_DIR/etc/pam.d/systemd-user

# Needed for steam to run
ln -s /usr/lib/libudev.so.1 $PKG_DIR/usr/lib/libudev.so.0
echo "KEYMAP=us" > $PKG_DIR/etc/vconsole.conf
