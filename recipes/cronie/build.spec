---
name: cronie
version: 1.7.2
src: https://github.com/cronie-crond/cronie/releases/download/cronie-{version}/cronie-{version}.tar.gz
depends: [pam, bash]
make_depends: [inotify-tools]
---
# Get Package

# Build

./configure \
		--prefix=/usr \
		--sysconfdir=/etc \
		--localstatedir=/var \
		--enable-anacron \
		--with-inotify \
		--with-pam
 

make 

# Install
sudo make DESTDIR=$PKG_DIR install

# thanks arch 
chmod u+s $PKG_DIR/usr/bin/crontab
install -d $PKG_DIR/var/spool/{ana,}cron
install -d $PKG_DIR/etc/cron.{d,hourly,daily,weekly,monthly}

mkdir -p $PKG_DIR/etc/default
cp ../anacron $PKG_DIR/etc/default/anacron
cp ../cron-deny $PKG_DIR/etc/cron-deny
cp ../crontab $PKG_DIR/etc/crontab

install -Dm0644 contrib/anacrontab $PKG_DIR/etc/anacrontab
install -Dm0644 contrib/0hourly $PKG_DIR/etc/cron.d/0hourly
install -Dm0755 contrib/0anacron $PKG_DIR/etc/cron.hourly/0anacron

install -Dm0644 contrib/cronie.systemd $PKG_DIR/usr/lib/systemd/system/cronie.service
install -Dm0644 crond.sysconfig $PKG_DIR/etc/sysconfig/crond
install -Dm0644 pam/crond $PKG_DIR/etc/pam.d/crond

cp ../backup $PKG_DIR/backup
