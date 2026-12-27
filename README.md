# FRUTIX 1.0 "Citrus"

FRUTIX is a lightweight desktop distribution based on Debian 13 (trixie) with
the MATE desktop. It ships as a live ISO with a graphical installer.

**We don't decide for you, we tell you.** Bluetooth, printing, modem support
and firmware updates are installed but switched off, so they use no memory and
open no network ports. You turn on what you need, during installation or later.

This repository contains the [live-build](https://live-team.pages.debian.net/live-manual/)
configuration that produces the ISO.

## What's inside

| Component       | Choice                                                    |
|-----------------|-----------------------------------------------------------|
| Base            | Debian 13 (trixie), amd64, Debian's standard kernel       |
| Desktop         | MATE on Xorg, dark BlackMATE theme                        |
| Login screen    | LightDM                                                   |
| Terminal        | Alacritty (Ctrl+Alt+T)                                    |
| Browser         | Firefox ESR                                               |
| Video           | Celluloid (mpv)                                           |
| Everyday tools  | Caja, Pluma, Atril, Eye of MATE, Engrampa, MATE Calculator |
| Sound           | PipeWire                                                  |
| Network         | NetworkManager                                            |
| Installer       | Calamares                                                 |
| Default locale  | English (`en_US.UTF-8`), US keyboard                      |

Common Wi-Fi, graphics and sound firmware is included, as is Intel and AMD
microcode. LibreOffice is not in the ISO, but the installer can download it.

## Requirements

- 64-bit x86 (amd64) computer with UEFI or BIOS
- at least 1 GB of RAM and 10 GB of disk space (enforced by the installer)
- internet access only if you want the installer to add LibreOffice

## Try it and install it

1. Write the ISO to a USB stick. **This erases the stick**, so check the device
   name with `lsblk` first:

       sudo dd if=frutix-1.0-citrus-mate-amd64.hybrid.iso of=/dev/sdX bs=4M status=progress conv=fsync

2. Boot from the stick and choose **FRUTIX 1.0 Citrus - Live (MATE)**. The live
   session logs in automatically, and changes made in it are lost on reboot.
3. Open **Install FRUTIX** and follow the steps. The installer asks separately
   about Bluetooth, printing, modems, firmware updates and LibreOffice.

If LibreOffice can't be downloaded, the installation still completes. The log
is in `/var/log/frutix-office-install.log`.

## Enabling services later

| Feature           | Command                                                                  |
|-------------------|--------------------------------------------------------------------------|
| Bluetooth         | `sudo systemctl enable --now bluetooth.service`                          |
| Printing          | `sudo systemctl enable --now cups.socket cups.path cups.service`         |
| Network printers  | `sudo systemctl enable --now cups-browsed.service avahi-daemon.socket avahi-daemon.service` |
| Mobile modems     | `sudo systemctl enable --now ModemManager.service`                       |
| Firmware updates  | `sudo systemctl enable --now fwupd-refresh.timer`                        |

To turn one off again, use `sudo systemctl disable --now` with the same units.

The full [user guide](config/includes.chroot/usr/share/doc/frutix/README.md)
(in Russian) is also installed at `/usr/share/doc/frutix/README.md`.

## Building the ISO

You need a Debian 13 system with root access and an internet connection:

    sudo apt install live-build
    sudo lb clean      # keeps downloaded packages; add --purge to delete them too
    sudo lb config
    sudo lb build

The result is `frutix-1.0-citrus-mate-amd64.hybrid.iso`, about 1.3 GB.

If a build fails, start again from `lb clean`. Don't resume with `lb build` alone:
it can restore the cached base system over the finished one and produce an empty image.

### Testing in QEMU

    sudo apt install qemu-system-x86 qemu-utils ovmf
    qemu-img create -f qcow2 frutix-disk.qcow2 25G
    qemu-system-x86_64 -enable-kvm -cpu host -m 4096 -smp 4 \
      -bios /usr/share/ovmf/OVMF.fd \
      -drive file=frutix-disk.qcow2,if=virtio \
      -cdrom frutix-1.0-citrus-mate-amd64.hybrid.iso -boot d

Remove the `-bios` line to test BIOS boot. This needs access to `/dev/kvm`;
without it, drop `-enable-kvm -cpu host` and expect it to be very slow.

### Project layout

| Path                      | Purpose                                             |
|---------------------------|-----------------------------------------------------|
| `auto/config`             | live-build settings                                 |
| `config/package-lists/`   | packages, grouped by purpose                        |
| `config/hooks/normal/`    | disabled services, branding, theme, terminal, final image check |
| `config/includes.chroot/` | files copied into the system, including Calamares settings |
| `config/bootloaders/`     | GRUB and syslinux menus                             |
| `branding-src/`           | logo source and rendering script                    |

[BUILD.md](BUILD.md) (in Russian) covers the build and the test checklist in more detail.

## Status

MATE is the first edition. XFCE, LXQt, i3 and Sway editions are planned.
