# UPS LCD

This writes the current battery charge level and output load of an APC Back-UPS to an Adafruit LCD backpack.

## Prerequisites

You need to install and configure `apcupsd`.

## Systemd integration

As root:
```Shell
useradd -r -s /bin/bash -m -d /opt/upslcd -G dialout upslcd
cp -r /home/pi/ups-lcd /opt/upslcd/
chown --recursive upslcd:upslcd /opt/upslcd/ups-lcd/
su -l
cp /opt/upslcd/ups-lcd/ups-lcd.service /etc/systemd/system/
chown root:root /etc/systemd/system/ups-lcd.service
chmod 644 /etc/systemd/system/ups-lcd.service
systemctl daemon-reload
systemctl restart ups-lcd
systemctl enable ups-lcd
```
