---
name: base
version: 3.1
depends: [zlib, neptune, coreutils, util-linux, findutils, gettext, glibc, grep, sed, libgcc, iproute2, file, procps-ng, systemd, tar, xz, zstd, psmisc, gzip, bzip2, bash, shadow, pam, ca-certificates, p11-kit, wget, mkinitramfs, kmod, efibootmgr, grub, libffi, man-pages, man-db, less, ncurses, perl, perl-xml-parser, openssl, e2fsprogs, sudo, libunistring, diffutils, gawk, iana-etc]
make_depends: [coreutils]
extra_src:
  - mkinitramfs
---
# Credits
# The Linux From Scratch project <linuxfromscratch.org>
# Tucana would not be possible without them!
TUCANA_VERSION='3.1'

# Notes 
# To update
# If updates are pushed make sure to change the Tucana version

# Get Package

# Build

# Create essential folders
mkdir -pv $PKG_DIR/etc/sysconfig
mkdir -pv $PKG_DIR/etc/modprobe.d
mkdir -pv $PKG_DIR/usr/lib
mkdir -pv $PKG_DIR/usr/bin
mkdir -pv $PKG_DIR/usr/sbin
mkdir -pv $PKG_DIR/usr/bin
mkdir -pv $PKG_DIR/usr/local/bin
mkdir -pv $PKG_DIR/usr/local/include
mkdir -pv $PKG_DIR/var/lock
mkdir -pv $PKG_DIR/var/{cache,local,log,mail,opt,spool}
mkdir -pv $PKG_DIR/dev
mkdir -pv $PKG_DIR/proc
mkdir -pv $PKG_DIR/sys
mkdir -pv $PKG_DIR/mnt
mkdir -pv $PKG_DIR/media
mkdir -pv $PKG_DIR/boot
mkdir -pv $PKG_DIR/home
mkdir -pv $PKG_DIR/opt
mkdir -pv $PKG_DIR/usr/lib/firmware
mkdir -pv $PKG_DIR/lib64
install -dv -m 0750 $PKG_DIR/root
install -dv -m 1777 $PKG_DIR/tmp $PKG_DIR/var/tmp

# Create symlinks

ln -sfv /proc/self/mounts $PKG_DIR/etc/mtab

ln -sfv /run $PKG_DIR/var/run
ln -sfv /run/lock $PKG_DIR/var/lock
ln -sfv /usr/lib $PKG_DIR/lib

ln -sfv ../lib/ld-linux-x86-64.so.2 $PKG_DIR/lib64
ln -sfv ../lib/ld-linux-x86-64.so.2 $PKG_DIR/lib64/ld-lsb-x86-64.so.3

ln -sfv /usr/bin $PKG_DIR/bin
ln -sfv /usr/sbin $PKG_DIR/sbin

# Create /etc/hosts

cp ../hosts $PKG_DIR/etc/hosts

# Create /etc/group

cp ../group $PKG_DIR/etc/group

# Create /etc/passwd

cp ../passwd $PKG_DIR/etc/passwd

cp ../shadow $PKG_DIR/etc/shadow
chmod -v 600 $PKG_DIR/etc/shadow

touch $PKG_DIR/var/log/{btmp,lastlog,faillog,wtmp}
chgrp -v utmp $PKG_DIR/var/log/lastlog
chmod -v 664  $PKG_DIR/var/log/lastlog
chmod -v 600  $PKG_DIR/var/log/btmp

cp ../lsb-release $PKG_DIR/etc/lsb-release

cp ../os-release $PKG_DIR/etc/os-release

cp ../shells $PKG_DIR/etc/shells

# Create the early module load file
echo '
# This file is for loading modules in the early boot stages in the initramfs
EARLY_LOAD_MODULES=""' > $PKG_DIR/etc/early_load_modules.conf

# Install

cp ../backup $PKG_DIR/backup
