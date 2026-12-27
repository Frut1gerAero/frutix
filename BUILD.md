# FRUTIX 1.0 "Citrus" — building the MATE edition

## Layout

```
auto/config                     — live-build settings (the core of the build)
auto/build, auto/clean          — wrappers for lb build / lb clean
config/archives/                — extra repositories (backports, priority 100)
config/package-lists/
  base.list.chroot              — base system, firmware, network, sound, Xorg
  services.list.chroot          — bluez, cups, avahi, modemmanager, fwupd (off by default)
  mate.list.chroot              — MATE, listed package by package
  apps.list.chroot              — Firefox ESR, mpv + Celluloid, fastfetch
  frutix-live.list.chroot       — user-setup, live-tools (without them there is no live user or autologin)
  installer.list.chroot         — Calamares (live session only)
  installer-*.list.binary       — grub-pc / grub-efi+shim / LUKS in /pool on the ISO (offline install);
                                  BIOS and UEFI are in separate files because grub-pc conflicts with grub-efi-amd64
config/hooks/normal/
  0100-frutix-disable-services  — runs systemctl disable for the heavier services
  0200-frutix-branding          — /etc/issue
  0300-frutix-dark-theme        — recompiles the GSettings schemas (dark theme)
  0310-frutix-terminal          — makes Alacritty the default terminal
  9900-frutix-sanity-check      — checks the image: if user-setup, the kernel, MATE, Calamares
                                  etc. are missing, the build stops with a clear error
config/includes.chroot/
  etc/calamares/                — settings.conf, modules, frutix branding
  usr/share/calamares/helpers/  — sources.list of the installed system (+contrib, non-free), LibreOffice download
  usr/share/applications/       — "Install FRUTIX" launcher
  usr/share/doc/frutix/README.md — user guide
config/bootloaders/             — GRUB (UEFI) and syslinux (BIOS) with FRUTIX entries
branding-src/frutix-logo.svg    — logo source
```

## Building

    sudo lb clean     # keeps the package cache; add --purge to delete it too
    sudo lb config
    sudo lb build

> **Do not resume** a failed build with `lb build` alone: with `--cache true`,
> live-build can restore the bootstrap from `cache/` over the finished `chroot/`
> and build an image of an empty system. Always start again from `lb clean`.

The result is `frutix-1.0-citrus-mate-amd64.hybrid.iso`; the log is `build.log`.

> `--distribution trixie` is the codename of the Debian base, not the name of FRUTIX.
> The name "FRUTIX 1.0 Citrus" is set by `--iso-*`, `--image-name`, the Calamares
> branding and the bootloader templates.

## How the installer's service choices work

1. A build hook disables the services, so they are off in the squashfs.
2. Calamares shows 5 `packagechooser` pages (Bluetooth, Printing, Mobile modem,
   Firmware updates, Office) with `method: legacy`. Each choice is saved in
   GlobalStorage as `packagechooser_<id>` = `<id>` or `none`.
3. `contextualprocess` reads these keys and runs `systemctl enable …` in the target
   system. If LibreOffice was selected, `contextualprocess@officeinstall` downloads
   it at the end of the installation.
4. `packages` removes the live packages, `calamares` and `calamares-settings-debian`;
   `shellprocess@cleanup` removes `/etc/calamares` and runs `apt-get autoremove`.

## Testing

See [README.md](README.md#testing-in-qemu) for the commands to run the image in QEMU.

QEMU is very slow without `/dev/kvm`. To enable it, run `sudo modprobe kvm_intel`
(or `kvm_amd`) and `sudo adduser $USER kvm`.

### Checklist

- [ ] The boot menu says "FRUTIX 1.0 Citrus", not "Debian" (UEFI and BIOS)
- [ ] The live session boots to MATE, with working network and sound
- [ ] `systemctl is-enabled bluetooth cups avahi-daemon ModemManager` → disabled
- [ ] Calamares starts from the launcher, with FRUTIX branding and 5 choice pages (4 services and office)
- [ ] Installation finishes without errors (log: `/root/.cache/calamares/session.log`
      in the live session, `/var/log/installer/` in the target)
- [ ] Bluetooth selected → `systemctl is-enabled bluetooth` = enabled in the installed system
- [ ] Not selected → disabled (also check printing, modem and fwupd)
- [ ] `dpkg -l calamares calamares-settings-debian` → not installed, and `/etc/calamares` is gone
- [ ] The installed system's GRUB entry is called FRUTIX
- [ ] Hardware: Wi-Fi, sound, suspend/resume, brightness

## Adding other desktops (XFCE, LXQt, i3, Sway)

Copy the project, replace `mate.list.chroot` with a package list for the new desktop,
and adjust `displaymanager.conf` and the greeter. The sanity check and the theme and
terminal hooks contain MATE-specific parts that need changing too. The rest of the
hooks, Calamares and the bootloader are shared.
