---
name: nginx
version: 1.29.8
src: https://nginx.org/download/nginx-{version}.tar.gz
depends: [glib, pcre, zlib, openssl]
---
# Get Package

# Build
# attempting to clone debian and arch's locations
# all credit to arch for these options
./configure \
    --prefix=/etc/nginx \
    --conf-path=/etc/nginx/nginx.conf \
    --sbin-path=/usr/bin/nginx \
    --pid-path=/run/nginx.pid \
    --lock-path=/run/lock/nginx.lock \
    --user=http \
    --group=http \
    --http-log-path=/var/log/nginx/access.log \
    --error-log-path=stderr \
    --http-client-body-temp-path=/var/lib/nginx/client-body \
    --http-proxy-temp-path=/var/lib/nginx/proxy \
    --http-fastcgi-temp-path=/var/lib/nginx/fastcgi \
    --http-scgi-temp-path=/var/lib/nginx/scgi \
    --http-uwsgi-temp-path=/var/lib/nginx/uwsgi \
    --with-cc-opt="$CFLAGS $CPPFLAGS" \
    --with-ld-opt="$LDFLAGS" \
    --with-compat \
    --with-debug \
    --with-file-aio \
    --with-http_addition_module \
    --with-http_auth_request_module \
    --with-http_dav_module \
    --with-http_degradation_module \
    --with-http_flv_module \
    --with-http_gunzip_module \
    --with-http_gzip_static_module \
    --with-http_mp4_module \
    --with-http_random_index_module \
    --with-http_realip_module \
    --with-http_secure_link_module \
    --with-http_slice_module \
    --with-http_ssl_module \
    --with-http_stub_status_module \
    --with-http_sub_module \
    --with-http_v2_module \
    --with-http_v3_module \
    --with-pcre-jit \
    --with-stream \
    --with-stream_realip_module \
    --with-stream_ssl_module \
    --with-stream_ssl_preread_module \
    --with-threads

make 

# Install
sudo make DESTDIR=$PKG_DIR install
mkdir -p $PKG_DIR/var/lib/nginx
install -dm700 $PKG_DIR/var/lib/nginx/proxy

chmod -R 755 $PKG_DIR/var/log/nginx

mkdir -p $PKG_DIR/usr/share/nginx
mv $PKG_DIR/etc/nginx/html $PKG_DIR/usr/share/nginx
rm -r $PKG_DIR/run
install -Dm644 objs/nginx.8 $PKG_DIR/usr/share/man/man8/nginx.8
rm $PKG_DIR/etc/nginx/*.default

mkdir -p $PKG_DIR/usr/lib/systemd/system
cp ../nginx.service $PKG_DIR/usr/lib/systemd/system/nginx.service
