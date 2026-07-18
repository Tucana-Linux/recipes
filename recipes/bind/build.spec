---
name: bind
version: 9.20.22
src: https://ftp.isc.org/isc/bind9/{version}/bind-{version}.tar.xz
depends: [liburuc, libuv, json-c, libcap, nghttp2]
---
#ARCH_VAR=pkgver
#ARCH_PKG=bind
# Get Package

# Build

./configure --prefix=/usr           \
            --sysconfdir=/etc       \
            --localstatedir=/var    \
            --mandir=/usr/share/man \
            --disable-static 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
mkdir -p $PKG_DIR/srv/named/etc/
cat >> $PKG_DIR/srv/named/etc/named.conf << "EOF"
options {
    directory "/etc/named";
    pid-file "/var/run/named.pid";
    statistics-file "/var/run/named.stats";

};
zone "." {
    type hint;
    file "root.hints";
};
zone "0.0.127.in-addr.arpa" {
    type master;
    file "pz/127.0.0";
};

// Bind 9 now logs by default through syslog (except debug).
// These are the default logging rules.

logging {
    category default { default_syslog; default_debug; };
    category unmatched { null; };

  channel default_syslog {
      syslog daemon;                      // send to syslog's daemon
                                          // facility
      severity info;                      // only send priority info
                                          // and higher
  };

  channel default_debug {
      file "named.run";                   // write to named.run in
                                          // the working directory
                                          // Note: stderr is used instead
                                          // of "named.run"
                                          // if the server is started
                                          // with the '-f' option.
      severity dynamic;                   // log at the server's
                                          // current debug level
  };

  channel default_stderr {
      stderr;                             // writes to stderr
      severity info;                      // only send priority info
                                          // and higher
  };

  channel null {
      null;                               // toss anything sent to
                                          // this channel
  };
};
EOF
mkdir -p /srv/named/etc/
cp ../named.conf /srv/named/etc/named.conf
mkdir -p  $PKG_DIR/srv/named/etc/named/pz
cp ../127.0.0 $PKG_DIR/srv/named/etc/named/pz/127.0.0

cp ../root.hints $PKG_DIR/srv/named/etc/named/root.hints

# Install systemd unit
if [[ ! -d tucana-pkgs-extra ]]; then
   git clone https://github.com/Tucana-Linux/tucana-pkgs-extra.git
fi
cd tucana-pkgs-extra
install -Dm644 bind/systemd/named.service $PKG_DIR/usr/lib/systemd/system/named.service

sudo
