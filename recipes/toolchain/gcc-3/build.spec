---
name: gcc
version: 15.2.0
src: https://gnu.mirror.constant.com/gcc/gcc-{version}/gcc-{version}.tar.xz
depends: [libgcc, glibc, zstd, mpc, mpfr, gmp, flex, isl]
subpackage:
  libgcc:
    depends: [glibc, isl]
  lib32-libgcc:
    depends: [lib32-glibc, glibc]
---
TARGET=$(gcc -dumpmachine)
# Get Package

# Build

#mstackrealign by default LFS multilib changeset 2b810385f93960acf29c4156e47b6cabec65c8cb
sed '/STACK_REALIGN_DEFAULT/s/0/(!TARGET_64BIT \&\& TARGET_SSE)/' \
      -i gcc/config/i386/i386.h

sed -e '/m64=/s/lib64/lib/' \
    -e '/m32=/s/m32=.*/m32=..\/lib32$(call if_multiarch,:i386-linux-gnu)/' \
    -i.orig gcc/config/i386/t-linux64

    
mkdir -v build
cd       build
LD=ld
CFLAGS="-O2" ../configure --prefix=/usr            \
             LD=ld                    \
             --enable-languages=c,c++,ada \
             --enable-multilib       \
             --with-multilib-list=m32,m64 \
             --enable-libada \
             --enable-default-pie \
	     --disable-fixincludes \
             --enable-default-ssp  \
             --enable-threads=posix \
             --disable-fixincludes \
             --with-system-zlib \

make BOOT_CFLAGS='-O2' STAGE1_CFLAGS='-O2' bootstrap 
#make check 

# Install

# GCC 

make DESTDIR=$PKG_DIR install

mkdir -p $PKG_DIR/usr/lib 

ln -v -sf ../usr/bin/cpp $PKG_DIR/usr/lib
ln -v -sf gcc $PKG_DIR/usr/bin/cc

# LTO
mkdir -p $PKG_DIR/usr/lib/bfd-plugins/
ln -sfv ../../libexec/gcc/$(gcc -dumpmachine)/$PKG_VER/liblto_plugin.so \
        $PKG_DIR/usr/lib/bfd-plugins/

chown -v -R root:root \
    $PKG_DIR/usr/lib/gcc/*linux-gnu/$PKG_VER/include{,-fixed}

# LIBGCC (Gcc Libraries)
mkdir -p $LIBGCC_DIR/usr/lib

# Libatomic
mv $PKG_DIR/usr/lib/libatomic.* $LIBGCC_DIR/usr/lib

#LibSTDCXX
mv $PKG_DIR/usr/lib/libstdc* $LIBGCC_DIR/usr/lib

#Jit
#mv $PKG_DIR/usr/lib/libgccjit* $LIBGCC_DIR/usr/lib

#libobjc (Currently Not In Tucana) 
#mv $PKG_DIR/usr/lib/libobjc* $LIBGCC_DIR/usr/lib

# LibGCC Files
mv $PKG_DIR/usr/lib/libgcc_s.so* $LIBGCC_DIR/usr/lib

#LibGOMP
mv $PKG_DIR/usr/lib/libgomp.so* $LIBGCC_DIR/usr/lib

#LibGO
#mv $PKG_DIR/usr/lib/libgo.so* $LIBGCC_DIR/usr/lib

#Libquadmath
mv $PKG_DIR/usr/lib/libquadmath.so* $LIBGCC_DIR/usr/lib
#Libtsan
mv $PKG_DIR/usr/lib/libtsan.so* $LIBGCC_DIR/usr/lib
#UbSan
mv $PKG_DIR/usr/lib/libubsan.so* $LIBGCC_DIR/usr/lib
#LibITM
mv $PKG_DIR/usr/lib/libitm.so.* $LIBGCC_DIR/usr/lib
#LSAN
mv $PKG_DIR/usr/lib/liblsan.so.* $LIBGCC_DIR/usr/lib
#LSAN
mv $PKG_DIR/usr/lib/libasan.so.* $LIBGCC_DIR/usr/lib
#SSP
mv $PKG_DIR/usr/lib/libssp.so.* $LIBGCC_DIR/usr/lib

# lib32-LibGCC

# LIBGCC (Gcc Libraries)
mkdir -p $LIBGCC_DIR2/usr/lib32

# Libatomic
mv $PKG_DIR/usr/lib32/libatomic.* $LIBGCC_DIR2/usr/lib32
#LibSTDCXX
mv $PKG_DIR/usr/lib32/libstdc* $LIBGCC_DIR2/usr/lib32

#Jit
#mv $PKG_DIR/usr/lib32/libgccjit* $LIBGCC_DIR2/usr/lib32

#libobjc (Currently Not In Tucana) 
#mv $PKG_DIR/usr/lib32/libobjc* $LIBGCC_DIR/usr/lib32

# LibGCC Files
mv $PKG_DIR/usr/lib32/libgcc_s.so* $LIBGCC_DIR2/usr/lib32

#LibGOMP
mv $PKG_DIR/usr/lib32/libgomp.so* $LIBGCC_DIR2/usr/lib32

#LibGO
#mv $PKG_DIR/usr/lib32/libgo.so* $LIBGCC_DIR2/usr/lib32

#Libquadmath
mv $PKG_DIR/usr/lib32/libquadmath.so* $LIBGCC_DIR2/usr/lib32
#UbSan
mv $PKG_DIR/usr/lib32/libubsan.so* $LIBGCC_DIR2/usr/lib32
#LibITM
mv $PKG_DIR/usr/lib32/libitm.so.* $LIBGCC_DIR2/usr/lib32
#ASAN
mv $PKG_DIR/usr/lib32/libasan.so.* $LIBGCC_DIR2/usr/lib32
#SSP
mv $PKG_DIR/usr/lib32/libssp.so.* $LIBGCC_DIR2/usr/lib32

# Package

echo "libgcc glibc zstd mpc mpfr gmp flex isl" > $PKG_DIR/depends
tar -cvapf $PACKAGE.tar.xz $PACKAGE
cp $PACKAGE.tar.xz /finished

echo "glibc isl" > $LIBGCC_DIR/depends
tar -cvapf $ALT_PACKAGE.tar.xz $ALT_PACKAGE
cp $ALT_PACKAGE.tar.xz /finished

echo "lib32-glibc glibc" > $LIBGCC_DIR2/depends
tar -cvapf $ALT_PACKAGE2.tar.xz $ALT_PACKAGE2
cp $ALT_PACKAGE2.tar.xz /finished
# Remove Temp Files
