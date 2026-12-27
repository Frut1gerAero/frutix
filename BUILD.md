# FRUTIX 1.0 «Citrus» — сборка MATE-редакции

## Структура

```
auto/config                     — параметры live-build (ядро сборки)
auto/build, auto/clean          — обёртки lb build / lb clean
config/archives/                — доп. репозитории (backports, приоритет 100)
config/package-lists/
  base.list.chroot              — ядро системы, прошивки, сеть, звук, Xorg
  services.list.chroot          — bluez, cups, avahi, modemmanager, fwupd (выключены)
  mate.list.chroot              — MATE, перечислен вручную
  apps.list.chroot              — Firefox ESR, mpv + Celluloid, fastfetch
  frutix-live.list.chroot       — user-setup, live-tools (без них нет пользователя user и автовхода)
  installer.list.chroot         — Calamares (только Live)
  installer-*.list.binary       — grub-pc / grub-efi+shim / LUKS в /pool на ISO (офлайн-установка);
                                  BIOS и UEFI в разных файлах — grub-pc конфликтует с grub-efi-amd64
config/hooks/normal/
  0100-frutix-disable-services  — systemctl disable для «тяжёлых» служб
  0200-frutix-branding          — /etc/issue
  0300-frutix-dark-theme        — перекомпиляция схем GSettings (тёмная тема)
  0310-frutix-terminal          — Alacritty как терминал по умолчанию
  9900-frutix-sanity-check      — проверка образа: нет user-setup, ядра, MATE,
                                  Calamares и т.п. → сборка падает с понятной ошибкой
config/includes.chroot/
  etc/calamares/                — settings.conf, модули, брендинг frutix
  usr/share/calamares/helpers/  — sources.list установленной системы (+contrib, non-free)
  usr/share/applications/       — ярлык «Установить FRUTIX»
  usr/share/doc/frutix/README.md — README для пользователя
config/bootloaders/             — GRUB (UEFI) и syslinux (BIOS) с пунктами «FRUTIX»
branding-src/frutix-logo.svg    — исходник логотипа
```

## Сборка

    sudo lb clean     # кэш пакетов сохраняется; с --purge удаляется и он
    sudo lb config
    sudo lb build

> Упавшую сборку **не продолжайте** голым `lb build`: при `--cache true` live-build
> может восстановить bootstrap из `cache/` поверх готового `chroot/` и собрать
> образ из пустой системы. Всегда начинайте с `lb clean`.

Результат: `frutix-1.0-citrus-mate-amd64.hybrid.iso`, лог — `build.log`.

> `--distribution trixie` — это кодовое имя Debian-основы, а не имя FRUTIX.
> Имя «FRUTIX 1.0 Citrus» задано через `--iso-*`, `--image-name`, брендинг
> Calamares и шаблоны загрузчика.

## Как работает выбор служб в установщике

1. Хук сборки отключает службы → в squashfs они выключены.
2. Calamares показывает 5 страниц `packagechooser` (Bluetooth, Печать, Модем,
   Прошивки, Офис), `method: legacy` → выбор пишется в GlobalStorage как
   `packagechooser_<id>` = `<id>` или `none`.
3. `contextualprocess` по этим ключам делает `systemctl enable …` в целевой системе;
   LibreOffice, если выбран, скачивает `contextualprocess@officeinstall` в конце установки.
4. `packages` удаляет live-пакеты, `calamares` и `calamares-settings-debian`;
   `shellprocess@cleanup` удаляет `/etc/calamares` и делает `apt-get autoremove`.

## Тестирование

Команды для запуска образа в QEMU — в [README.md](README.md#testing-in-qemu).

Без `/dev/kvm` QEMU работает очень медленно: `sudo modprobe kvm_intel`
(или `kvm_amd`) и `sudo adduser $USER kvm`.

### Чек-лист

- [ ] Меню загрузки показывает «FRUTIX 1.0 Citrus», а не «Debian» (UEFI и BIOS)
- [ ] Live загружается в MATE, есть сеть и звук
- [ ] `systemctl is-enabled bluetooth cups avahi-daemon ModemManager` → disabled
- [ ] Calamares запускается с ярлыка, брендинг FRUTIX, 5 страниц выбора (4 службы и офис)
- [ ] Установка завершается без ошибок (лог: `/root/.cache/calamares/session.log`
      в Live, `/var/log/installer/` в цели)
- [ ] Выбран Bluetooth → в установленной системе `systemctl is-enabled bluetooth` = enabled
- [ ] Не выбран → disabled (проверить и печать/модем/fwupd)
- [ ] `dpkg -l calamares calamares-settings-debian` → не установлены, `/etc/calamares` нет
- [ ] GRUB установленной системы называется FRUTIX
- [ ] Железо: Wi-Fi, звук, сон/пробуждение, яркость

## Добавление других DE (XFCE, LXQt, i3, Sway)

Скопировать проект, заменить `mate.list.chroot` на свой список DE и
поправить `displaymanager.conf`/greeter. Хуки, Calamares и загрузчик общие.
