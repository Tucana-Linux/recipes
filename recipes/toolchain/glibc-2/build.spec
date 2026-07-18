---
name: glibc
version: 2.42
src: https://gnu.mirror.constant.com/glibc/glibc-{version}.tar.xz
depends: [linux-api-headers]
patches:
  - https://www.linuxfromscratch.org/patches/lfs/development/glibc-$PKG_VER-fhs-1.patch
extra_src:
  - $ALT_URL
---
# Not actually a seperate package just the time zone info
ALT_URL=https://www.iana.org/time-zones/repository/releases/tzdata2024a.tar.gz

# Get Package

# Build
sed '/width -=/s/workend - string/number_length/' \
    -i stdio-common/vfprintf-process-arg.c
mkdir -v build
cd       build
echo "rootsbindir=/usr/sbin" > configparms
../configure                             \
      --prefix=/usr                      \
      --build=$(../scripts/config.guess) \
      --disable-werror \
      --enable-stack-protector=strong  \
      --enable-kernel=5.4                \
      --enable-multi-arch                \
      --disable-nscd \
      --with-headers=/usr/include  libc_cv_slibdir=/usr/lib

make 

# Install
sed '/test-installation/s@$(PERL)@echo not running@' -i ../Makefile
# This is NOT installed on the host system, use mercury-update to update this package
#sudo make install
# Assuming that the host system already has its timezone info
sudo make DESTDIR=$PKG_DIR install
# Time zone stuff
tar -xvf ../../tzdata*.tar.gz
mkdir -pv $PKG_DIR/usr/share/zoneinfo/{posix,right}

for tz in etcetera southamerica northamerica europe africa antarctica  \
          asia australasia backward; do
    zic -L /dev/null   -d $PKG_DIR/usr/share/zoneinfo       ${tz}
    zic -L /dev/null   -d $PKG_DIR/usr/share/zoneinfo/posix ${tz}
    zic -L leapseconds -d $PKG_DIR/usr/share/zoneinfo/right ${tz}
done

cp -v zone.tab zone1970.tab iso3166.tab $PKG_DIR/usr/share/zoneinfo
# This is for daylight savings **sigh**... if the Sunshine Protection act passes, this will need to be changed... remind me then.
zic -d $PKG_DIR/usr/share/zoneinfo -p America/New_York

# Fix bug in ldd script
sed '/RTLDLIST=/s@/usr@@g' -i $PKG_DIR/usr/bin/ldd

# ld.so.conf
cat >> $PKG_DIR/etc/ld.so.conf << "EOF"
# Add an include directory
include /etc/ld.so.conf.d/*.conf

EOF

mkdir -p $PKG_DIR/etc/ld.so.conf.d

# Locales
cd ..
install -dm755 $PKG_DIR/usr/lib/locale
install -m644 posix/gai.conf $PKG_DIR/etc/gai.conf
cp ../locale-gen $PKG_DIR/usr/bin/locale-gen
chmod +x $PKG_DIR/usr/bin/locale-gen
sed -e '1,3d' -e 's|/| |g' -e 's|\\| |g' -e 's|^|#|g' localedata/SUPPORTED >> $PKG_DIR/etc/locale.gen
make -C $(pwd)/localedata objdir=$(pwd)/build \
    DESTDIR=$(pwd)/locales install-locale-files
# Install C.utf8 by default
cp -r locales/usr/lib/locale/C.utf8 -t $PKG_DIR/usr/lib/locale
sed -i '/#C\.UTF-8 /d' $PKG_DIR/etc/locale.gen

# Final package
