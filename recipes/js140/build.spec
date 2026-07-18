---
name: js140
version: 140.3.0esr
src: https://archive.mozilla.org/pub/firefox/releases/{version}/source/firefox-{version}.source.tar.xz
depends: [libgcc, readline, bash, zlib, icu]
make_depends: [cbindgen, libgcc, readline, bash, zlib, clang, llvm, python, rustc, zip, git]
---
REFORMAT=$(echo $PKG_VER | sed 's/esr//g')

# Get Package

# Build
mkdir obj &&
cd    obj &&

../js/src/configure --prefix=/usr            \
                    --with-intl-api          \
                    --with-system-zlib       \
                    --with-system-icu        \
                    --disable-jemalloc       \
                    --disable-debug-symbols  \
                    --enable-readline    

make 

# Install

make DESTDIR=$PKG_DIR install
rm $PKG_DIR/usr/lib/*.ajs
sed -i '/@NSPR_CFLAGS@/d' $PKG_DIR/usr/bin/js140-config
sed '$i#define XP_UNIX' -i $PKG_DIR/usr/include/mozjs-140/js-config.h
cd $PKG_DIR
cd ..
