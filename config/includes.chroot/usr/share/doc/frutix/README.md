# FRUTIX 1.0 «Citrus» — MATE

FRUTIX — лёгкая система на базе Debian 13 (trixie) с рабочим столом MATE.

Мы **не решаем за вас**, какие службы вам нужны. Всё установлено,
но часть служб по умолчанию **выключена**, чтобы не тратить память
и не открывать лишних сетевых портов. Ниже — что выключено и как включить.

## Что выключено по умолчанию

| Возможность             | Службы                                                    | Пакеты                          |
|-------------------------|-----------------------------------------------------------|---------------------------------|
| Bluetooth               | `bluetooth.service`                                       | bluez, blueman                  |
| Печать                  | `cups.service`, `cups.socket`, `cups.path`, `cups-browsed.service` | cups, cups-browsed, system-config-printer |
| Поиск устройств в сети  | `avahi-daemon.service`, `avahi-daemon.socket`             | avahi-daemon                    |
| 3G/4G/LTE-модемы        | `ModemManager.service`                                    | modemmanager                    |
| Обновление прошивок     | `fwupd-refresh.timer` (`fwupd-refresh.service`)           | fwupd                           |

Если при установке вы отметили нужный пункт на страницах «Bluetooth»,
«Печать», «Модем» или «Прошивки» — служба уже включена.
(Пункт «Печать» включает также Avahi — он нужен для поиска сетевых принтеров.)

## Как включить службу

Откройте терминал (Alacritty, Ctrl+Alt+T) и выполните нужную команду.
`--now` означает «включить автозапуск и запустить прямо сейчас».

**Bluetooth**

    sudo systemctl enable --now bluetooth.service

После этого значок Bluetooth (blueman) появится при следующем входе;
можно запустить сразу: «Меню → Параметры → Менеджер Bluetooth».

**Печать (CUPS) и поиск принтеров в сети**

    sudo systemctl enable --now cups.socket cups.path cups.service
    sudo systemctl enable --now cups-browsed.service
    sudo systemctl enable --now avahi-daemon.socket avahi-daemon.service

Принтеры настраиваются в «Меню → Администрирование → Параметры печати».

**Мобильный модем**

    sudo systemctl enable --now ModemManager.service

Подключение — через значок сети (NetworkManager) → «Мобильное широкополосное».

**Проверка обновлений прошивок**

    sudo systemctl enable --now fwupd-refresh.timer
    fwupdmgr get-updates

## Как снова выключить

    sudo systemctl disable --now <служба>

Например: `sudo systemctl disable --now bluetooth.service`.

## Как проверить состояние

    systemctl is-enabled bluetooth.service
    systemctl status bluetooth.service

## Live-режим

В Live-сеансе службы тоже выключены. Их можно включить командой
`sudo systemctl start <служба>` — до перезагрузки (изменения в Live не сохраняются).

## Что ещё стоит знать

- Видеоплеер — **Celluloid** (графическая оболочка mpv) вместо VLC.
- LibreOffice не входит в образ. Его можно выбрать в установщике на странице
  «Офис» — тогда он скачается из интернета в конце установки (журнал:
  `/var/log/frutix-office-install.log`). Установить позже:
  `sudo apt install libreoffice-writer libreoffice-calc libreoffice-impress libreoffice-gtk3`.
- Источники пакетов: `/etc/apt/sources.list` (Debian trixie: main, contrib,
  non-free, non-free-firmware).
