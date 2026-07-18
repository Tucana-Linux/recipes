---
name: sqlite
version: 3530000
src: https://sqlite.org/$(date '+%Y')/sqlite-autoconf-{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build

./configure --prefix=/usr     \
            --disable-static  \
            --enable-fts5     \
            CPPFLAGS="-DSQLITE_ENABLE_FTS3=1            \
                      -DSQLITE_ENABLE_FTS4=1            \
                      -DSQLITE_ENABLE_COLUMN_METADATA=1 \
                      -DSQLITE_ENABLE_UNLOCK_NOTIFY=1   \
                      -DSQLITE_ENABLE_DBSTAT_VTAB=1     \
                      -DSQLITE_SECURE_DELETE=1          \
                      -DSQLITE_ENABLE_FTS3_TOKENIZER=1"

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
