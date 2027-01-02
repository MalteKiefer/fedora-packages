# fedora-packages

[![COPR build](https://github.com/MalteKiefer/fedora-packages/actions/workflows/copr-build.yml/badge.svg)](https://github.com/MalteKiefer/fedora-packages/actions/workflows/copr-build.yml)
[![Update check](https://github.com/MalteKiefer/fedora-packages/actions/workflows/update-check.yml/badge.svg)](https://github.com/MalteKiefer/fedora-packages/actions/workflows/update-check.yml)
[![COPR](https://img.shields.io/badge/COPR-maltekiefer%2Ffedora--extras-294172)](https://copr.fedorainfracloud.org/coprs/maltekiefer/fedora-extras/)

RPM spec files for software that is not in the Fedora or RPM Fusion repositories,
or not packaged there in this form. The packages are built in the COPR project
[`maltekiefer/fedora-extras`](https://copr.fedorainfracloud.org/coprs/maltekiefer/fedora-extras/).

This is a personal packaging project. It is not affiliated with or endorsed by
Fedora or by any of the software vendors.

## Installation

```bash
sudo dnf copr enable maltekiefer/fedora-extras
```

```bash
sudo dnf install <package>
```

Updates arrive with `sudo dnf upgrade`. To remove the repository again:

```bash
sudo dnf copr remove maltekiefer/fedora-extras
```

## Supported systems

Fedora 43, 44, 45 and Rawhide. Most packages are `x86_64` only. The Epson drivers
also build for `aarch64`, and `jdownloader2` is `noarch`.

## Packages

Most packages repackage the official upstream release with a pinned checksum.

### AI tools

| Package | Description | License |
|---|---|---|
| [`cc-switch`](https://github.com/farion1231/cc-switch) | Configuration manager for AI coding tools | MIT |
| [`chatgpt-desktop`](https://chatgpt.com/download) | ChatGPT desktop app (`chatgpt`) | Proprietary |
| [`cherry-studio`](https://cherryai.com) | Client for several AI model providers (`CherryStudio`) | AGPL-3.0-only |
| [`claude-code`](https://github.com/anthropics/claude-code) | Agentic coding tool for the terminal (`claude`) | Proprietary |
| [`claude-desktop`](https://claude.com/download) | Claude desktop app | Proprietary |
| [`ensu`](https://ente.io) | Local LLM chat app by Ente (`Ensu`) | AGPL-3.0-only |
| [`goose-desktop`](https://github.com/aaif-goose/goose) | Desktop app of the goose AI agent (`goose-desktop`) | Apache-2.0 |
| [`goose-desktop-vulkan`](https://github.com/aaif-goose/goose) | Desktop app of the goose AI agent with Vulkan (`goose-desktop`) | Apache-2.0 |
| [`grok-build`](https://github.com/xai-org/grok-build) | xAI coding agent for the terminal (`grok`) | Apache-2.0 |
| [`handy`](https://handy.computer) | Offline speech to text | MIT |
| [`kelivo`](https://github.com/Chevey339/kelivo) | LLM chat client | AGPL-3.0-only |
| [`lumo`](https://lumo.proton.me) | Desktop client for Proton's AI assistant (`lumo-desktop`) | GPL-3.0-only |
| [`opencode-desktop`](https://opencode.ai) | Desktop app of the opencode AI coding agent (`opencode`) | MIT |
| [`openidea`](https://github.com/l0ng-ai/openidea) | IDE for running several coding agents in parallel | Apache-2.0 |
| [`orca-ide`](https://orca.dev) | IDE for running several coding agents in parallel | MIT |

### Terminals and shell

| Package | Description | License |
|---|---|---|
| [`electerm`](https://electerm.html5beta.com) | Terminal with SSH, SFTP and serial client | MIT |
| [`ghostty`](https://ghostty.org) | Fast terminal emulator with native UI | MIT |
| [`motty`](https://motty.page) | SSH, SFTP, VNC and RDP client | Apache-2.0 |
| [`rio`](https://rioterm.com) | Hardware accelerated terminal emulator | MIT |
| [`rio-x11`](https://rioterm.com) | Hardware accelerated terminal emulator, X11 build (`rio`) | MIT |
| [`starship`](https://starship.rs) | Cross shell prompt | ISC |
| [`tabby`](https://tabby.sh) | Terminal with SSH and serial client | MIT |
| [`waveterm`](https://waveterm.dev) | Terminal with inline previews and editor | Apache-2.0 |
| [`yazi`](https://github.com/sxyazi/yazi) | Terminal file manager | MIT |

### Privacy and security

| Package | Description | License |
|---|---|---|
| [`clash-verge`](https://www.clashverge.dev) | Proxy client based on Mihomo | GPL-3.0-only |
| [`coffer`](https://github.com/MalteKiefer/coffer) | Scheduled, encrypted backups with restic | MIT |
| [`ente-auth`](https://ente.io/auth) | End-to-end encrypted 2FA authenticator (`enteauth`) | AGPL-3.0-only |
| [`flclash`](https://github.com/concord-net/FlClash) | Proxy client based on the Concord core (`FlClash`) | GPL-3.0-only |
| [`hiddify`](https://hiddify.com) | Proxy client based on sing-box | Hiddify Extended GPL 3.0 |
| [`ipscan`](https://angryip.org) | Angry IP Scanner, a network scanner | GPL-2.0-or-later |
| [`proton-authenticator`](https://proton.me/authenticator) | 2FA app with sync and backup | GPL-3.0-or-later |
| [`proton-pass`](https://proton.me/pass) | Password manager | GPL-3.0-or-later AND MIT |
| [`protonmail-bridge`](https://proton.me/mail/bridge) | Local IMAP and SMTP bridge for Proton Mail | GPL-3.0-or-later |
| [`sniffnet`](https://sniffnet.net) | Network traffic monitor (group `sniffnet`) | MIT OR Apache-2.0 |
| [`tutanota-desktop`](https://tuta.com/secure-email) | Desktop client for Tuta Mail | GPL-3.0-or-later |
| [`veracrypt`](https://veracrypt.jp) | Disk encryption | Apache-2.0 AND TrueCrypt-3.0 |
| [`veracrypt-console`](https://veracrypt.jp) | Disk encryption, command line only (`veracrypt`) | Apache-2.0 AND TrueCrypt-3.0 |

### Communication and remote access

| Package | Description | License |
|---|---|---|
| [`deltachat-desktop`](https://delta.chat) | Messenger that works over e-mail | GPL-3.0-or-later |
| [`element-desktop`](https://element.io) | Matrix client | AGPL-3.0-only OR GPL-3.0-only |
| [`ferdium`](https://ferdium.org) | Messaging services in one window | Apache-2.0 |
| [`localsend`](https://localsend.org) | Send files over the local network (`localsend_app`) | Apache-2.0 |
| [`mattermost-desktop`](https://mattermost.com) | Mattermost client | Apache-2.0 |
| [`proton-meet`](https://proton.me/meet) | Video conferencing client | GPL-3.0-or-later AND MIT |
| [`rustdesk`](https://rustdesk.com) | Remote desktop client and server | AGPL-3.0-only |
| [`serverbox`](https://github.com/lollipopkit/ServerBox) | Server monitoring with SSH and SFTP | AGPL-3.0-only |
| [`teledrive`](https://github.com/Mahmud0808/TeleDrive) | Telegram channel as cloud drive | Apache-2.0 |
| [`throne`](https://throneproj.github.io) | Proxy configuration manager (sing-box), command line `thronectl` | GPL-3.0-or-later |
| [`vesktop`](https://vesktop.dev) | Discord client with Vencord preinstalled | GPL-3.0-or-later |

### Desktop and development

| Package | Description | License |
|---|---|---|
| [`aeri`](https://aerimusic.app) | YouTube Music client (`ytm-rs`) | GPL-3.0-only AND Apache-2.0 |
| [`anytype`](https://anytype.io) | Local-first knowledge base | Any Source Available 1.0 |
| [`appflowy`](https://appflowy.com) | Notes, wikis and projects in one workspace | AGPL-3.0-only |
| [`balena-etcher`](https://etcher.balena.io) | Write OS images to USB drives | Apache-2.0 |
| [`bruno`](https://www.usebruno.com) | API client | MIT |
| [`drawio`](https://www.drawio.com) | Diagram editor | GPL-3.0-only |
| [`ente-cli`](https://ente.io) | Command line client for Ente | AGPL-3.0-only |
| [`ente-photos`](https://ente.io) | End-to-end encrypted photo storage | AGPL-3.0-only |
| [`flutter`](https://flutter.dev) | Flutter SDK including Dart | BSD-3-Clause |
| [`freelens`](https://freelens.app) | Graphical interface for Kubernetes clusters | MIT |
| [`gitify`](https://gitify.io) | GitHub notifications in the system tray | MIT |
| [`gopeed`](https://gopeed.com) | Download manager | GPL-3.0-only |
| [`heroic`](https://heroicgameslauncher.com) | Launcher for Epic, GOG and Amazon games | GPL-3.0-only |
| [`inso`](https://insomnia.rest) | Command line tool of the Insomnia API client | Apache-2.0 |
| [`insomnia`](https://insomnia.rest) | API client for REST, GraphQL and gRPC | Apache-2.0 |
| [`jdownloader2`](https://jdownloader.org) | Download manager (`jdownloader`) | GPL-3.0-or-later AND Proprietary |
| [`marktext`](https://github.com/marktext/marktext) | Markdown editor with live preview | MIT |
| [`mongodb-compass`](https://www.mongodb.com/products/compass) | Graphical interface for MongoDB | SSPL-1.0 |
| [`mongodb-compass-isolated`](https://www.mongodb.com/products/compass) | Graphical interface for MongoDB, isolated edition | SSPL-1.0 |
| [`mongodb-compass-readonly`](https://www.mongodb.com/products/compass) | Graphical interface for MongoDB, readonly edition | SSPL-1.0 |
| [`mqttx`](https://mqttx.app) | MQTT 5.0 desktop client | Apache-2.0 |
| [`mqttx-cli`](https://mqttx.app) | Command line MQTT client | Apache-2.0 |
| [`nuclear`](https://nuclearplayer.com) | Music player for free sources (`nuclear-music-player`) | AGPL-3.0-only |
| [`obsidian`](https://obsidian.md) | Markdown knowledge base | Proprietary |
| [`rclone-ui`](https://github.com/rclone-ui/rclone-ui) | Graphical interface for rclone (`rcui`) | Apache-2.0 |
| [`siyuan`](https://b3log.org/siyuan) | Personal knowledge base and notes | AGPL-3.0-or-later |
| [`super-productivity`](https://super-productivity.com) | To-do list and time tracker (`superproductivity`) | MIT |
| [`yaak`](https://yaak.app) | API client (`yaak-app-client`) | MIT |
| [`youtube-music`](https://github.com/pear-devs/pear-desktop) | Pear Desktop, a YouTube Music client | MIT |
| [`ytdownloader`](https://ytdn.netlify.app) | Download videos and audio from many sites | GPL-3.0-only |
| [`zen-browser`](https://zen-browser.app) | Firefox based web browser | MPL-2.0 |
| [`zettlr`](https://zettlr.com) | Markdown editor for academic writing | GPL-3.0-only |

### Printer drivers

| Package | Description | License |
|---|---|---|
| [`brother-mfc-l3750cdw`](https://support.brother.com/g/s/id/linux/en/index.html) | LPR and CUPS driver for the MFC-L3750CDW | GPL-2.0-or-later AND Brother EULA |
| [`brother-mfc-l3770cdw`](https://support.brother.com/g/s/id/linux/en/index.html) | LPR and CUPS driver for the MFC-L3770CDW | GPL-2.0-or-later AND Brother EULA |
| [`epson-inkjet-printer-escpr`](http://support.epson.net/linux/Printer/LSB_distribution_pages/en/escpr.php) | Epson ESC/P-R driver | GPL-2.0-or-later |
| [`epson-inkjet-printer-escpr2`](https://support.epson.net/linux/Printer/LSB_distribution_pages/en/escpr2.php) | Epson ESC/P-R 2 driver | GPL-2.0-or-later AND LGPL-2.1-only AND Epson EULA |

## Package notes

**flutter.** Flutter writes into its SDK while it runs, so only members of the
`flutter` group can use it. Log in again after adding yourself:

```bash
sudo usermod -aG flutter "$USER"
```

**throne.** For headless use a service and a web interface are included
(`throne.service`, `throne-web.service`). Neither is enabled by default.

**rustdesk.** Unattended access needs the service:

```bash
sudo systemctl enable --now rustdesk
```

**jdownloader2.** A systemd unit for headless use is included
(`jdownloader.service`). It needs a MyJDownloader login first: run
`sudo JDownloaderHeadless` in a terminal (several times if needed) until the
login is configured, stop it with Ctrl+C, then:

```bash
sudo systemctl enable --now jdownloader
```

Only root and members of the group `jdownloader` use the installation in
`/opt/JDownloader`, other users get their own copy in `~/.jd`. JDownloader
updates itself in both places.

**sniffnet.** Only root and members of the group `sniffnet` can run it. Log in
again after adding yourself:

```bash
sudo usermod -aG sniffnet "$USER"
```

**rio and rio-x11.** `rio` is the Wayland build, `rio-x11` the X11 build. Install one of the two
(`sudo dnf swap rio rio-x11`). Both conflict with `python3-rasterio`, which ships `/usr/bin/rio` too.

**goose-desktop and goose-desktop-vulkan.** Install one of the two, they conflict.

**veracrypt and veracrypt-console.** Install one of the two, they conflict.
Dismount all volumes before removing them.

**Coming from a vendor package.** `aeri`, `appflowy`, `chatgpt-desktop`,
`cherry-studio`, `drawio`, `ente-auth`, `ente-photos`, `flclash`,
`goose-desktop`, `goose-desktop-vulkan`, `localsend`, `mqttx`,
`opencode-desktop`, `openidea`, `rclone-ui`, `rio`, `rio-x11`, `siyuan`,
`super-productivity` and `tabby` conflict with the package of the vendor,
which has a different name. Remove that one first, or use `dnf swap`.

**Command names.** `aeri` installs `ytm-rs`, `grok-build` installs `grok`.
`orca-ide` is named like upstream, because `orca` is the screen reader in Fedora.

**Updaters.** Updates come through `dnf`. Built-in updaters are disabled where
the package allows it. `obsidian` and `protonmail-bridge` still update
themselves by default: turn automatic updates off in their settings (bridge
command line: `updates autoupdates disable`). Never run `mqttx-cli update`. Other apps, for
example `aeri`, `ente-auth`, `flclash`, `gopeed`, `heroic`, `kelivo`,
`mattermost-desktop`, `mongodb-compass`, `mongodb-compass-readonly`, `mqttx`,
`nuclear`, `proton-authenticator`, `tabby`, `ytdownloader` and `zettlr`, can
still announce new versions: turn the check off where the app has a setting for
it and do not install the offered download.

## Automation

| Workflow | Runs | Purpose |
|---|---|---|
| [`pr-build.yml`](.github/workflows/pr-build.yml) | pull requests, weekly | Builds, installs and tests the affected packages on Fedora 43, 44 and 45. The weekly run covers all packages, Rawhide included. |
| [`copr-build.yml`](.github/workflows/copr-build.yml) | push to `main` | Submits changed specs to COPR. |
| [`update-check.yml`](.github/workflows/update-check.yml) | every 6 hours | Looks for new upstream releases and opens one pull request per new version. |
| [`update-merge.yml`](.github/workflows/update-merge.yml) | each update pull request | Builds, installs and tests the update on Fedora 43, 44 and 45. If all pass, merges it and submits it to COPR. `jdownloader2` is merged by hand. |

`epson-inkjet-printer-escpr2` is checked against the AUR but updated by hand. The
update check fails while a newer version is waiting.

## Contributing

Issues and pull requests are welcome.

A new package needs:

1. `<name>.spec` in the repository root.
2. A smoke test in `ci/tests/<name>.sh`. Graphical apps use `gui <command>`.
3. An entry in `SOURCES` of [`ci/update.py`](ci/update.py) so new versions are
   detected, plus a checksum rule. `REPACKS` covers a GitHub release asset as
   `Source0` with the license of the repository as `Source1`. Anything else needs
   its own branch in `apply()`. Add the package to `LICENSE_FILES` if the
   license file is not called `LICENSE`, or to `NO_LICENSE` if the spec has no
   `Source1`.
4. A row in the package table above.

To build a package like the CI does, run this as root in a disposable Fedora
container with `make`, `rpm-build`, `rpmdevtools` and `dnf5-plugins` installed:

```bash
ci/build.sh <name>.spec /tmp/out
```

## Licensing

The spec files, scripts and workflows in this repository are released under the
[MIT License](LICENSE).

That does not cover third party material: each packaged program keeps its
upstream license, shown in the tables above, and proprietary software is subject
to the terms of its vendor. The same applies to third party files kept in this
repository, such as patches, source archives and signatures.
