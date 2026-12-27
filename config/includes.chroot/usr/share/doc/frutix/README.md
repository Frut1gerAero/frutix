# FRUTIX 1.0 "Citrus" — MATE

FRUTIX is a lightweight system based on Debian 13 (trixie) with the MATE desktop.

We **don't decide for you** which services you need. Everything is installed,
but some services are **off** by default, to save memory and avoid opening
unnecessary network ports. This guide lists what is off and how to turn it on.

## What is off by default

| Feature                  | Services                                                  | Packages                        |
|--------------------------|-----------------------------------------------------------|---------------------------------|
| Bluetooth                | `bluetooth.service`                                       | bluez, blueman                  |
| Printing                 | `cups.service`, `cups.socket`, `cups.path`, `cups-browsed.service` | cups, cups-browsed, system-config-printer |
| Network device discovery | `avahi-daemon.service`, `avahi-daemon.socket`             | avahi-daemon                    |
| 3G/4G/LTE modems         | `ModemManager.service`                                    | modemmanager                    |
| Firmware updates         | `fwupd-refresh.timer` (`fwupd-refresh.service`)           | fwupd                           |

If you enabled a feature on the "Bluetooth", "Printing", "Mobile modem" or
"Firmware updates" page during installation, its service is already on.
(Enabling printing also turns on Avahi, which is needed to find network printers.)

## How to turn a service on

Open a terminal (Alacritty, Ctrl+Alt+T) and run the command you need.
`--now` means "start automatically at boot, and also start right now".

**Bluetooth**

    sudo systemctl enable --now bluetooth.service

The Bluetooth icon (blueman) will appear the next time you log in. To open it
right away, go to System → Preferences → Hardware → Bluetooth Manager.

**Printing (CUPS) and network printer discovery**

    sudo systemctl enable --now cups.socket cups.path cups.service
    sudo systemctl enable --now cups-browsed.service
    sudo systemctl enable --now avahi-daemon.socket avahi-daemon.service

Set up printers in System → Administration → Print Settings.

**Mobile modem**

    sudo systemctl enable --now ModemManager.service

To connect, click the network icon (NetworkManager) and choose your mobile
broadband connection.

**Checking for firmware updates**

    sudo systemctl enable --now fwupd-refresh.timer
    fwupdmgr get-updates

## How to turn a service off again

    sudo systemctl disable --now <service>

For example: `sudo systemctl disable --now bluetooth.service`.

## How to check a service

    systemctl is-enabled bluetooth.service
    systemctl status bluetooth.service

## Live mode

These services are off in the live session too. You can start one with
`sudo systemctl start <service>`. It stays on until you reboot, because changes
made in the live session are not saved.

## Good to know

- The video player is **Celluloid** (a graphical interface for mpv) instead of VLC.
- LibreOffice is not included in the image. You can select it on the "Office"
  page of the installer, and it will be downloaded from the internet at the end
  of the installation (log: `/var/log/frutix-office-install.log`). To install it later:
  `sudo apt install libreoffice-writer libreoffice-calc libreoffice-impress libreoffice-gtk3`.
- Package sources are listed in `/etc/apt/sources.list` (Debian trixie: main,
  contrib, non-free, non-free-firmware).
