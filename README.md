# Dux Labs Package Repository

[![GitHub stars](https://img.shields.io/github/stars/duxlabs-dev/dux-repo?style=for-the-badge&labelColor=101418&color=ffd700)](https://github.com/duxlabs-dev/dux-repo/stargazers)
[![GitHub License](https://img.shields.io/github/license/duxlabs-dev/dux-repo?style=for-the-badge&labelColor=101418&color=b9c8da)](https://github.com/duxlabs-dev/dux-repo/blob/master/LICENSE)
[![OBS Build](https://img.shields.io/badge/OBS-building-success?style=for-the-badge&labelColor=101418&color=73ba25&logo=opensuse)](https://build.opensuse.org/project/show/home:duxlabs-dev:dux-repo)
[![Ko-Fi donate](https://img.shields.io/badge/donate-kofi?style=for-the-badge&logo=ko-fi&logoColor=ffffff&label=ko-fi&labelColor=101418&color=f16061)](https://ko-fi.com/duxlabs)

Package recipes and build scripts for Dux Labs apps and their dependencies.

We publish the apps and dependencies in `dux-repo`. DMS has separate channels for releases (`dms`) and nightly builds (`dms-git`). The packaging for the shell lives in [dux-shell](https://github.com/duxlabs-dev/dux-shell/tree/master/distro).

## Install

See the [package guide](https://duxlabs.dev/docs/repo/) for your distro or the [DMS install guide](https://duxlabs.dev/docs/dms/installation) for the shell.

## Usage

If a package builds on one distro but fails on another, start with the recipes below. The workflows run the [update scripts](distro/scripts) and publish the packages.

| Distro | Packaging | Workflow |
| --- | --- | --- |
| Fedora | [RPM specs](distro/fedora) | [Copr](.github/workflows/run-copr.yml) |
| Ubuntu | [Debian source packages](distro/ubuntu) | [Launchpad PPA](.github/workflows/run-ppa.yml) |
| Debian | [Debian source packages](distro/debian) | [Open Build Service](.github/workflows/run-obs-v2.yml) |
| openSUSE | [RPM specs](distro/opensuse) | [Open Build Service](.github/workflows/run-obs-v2.yml) |
| Void Linux | [XBPS templates](distro/void/srcpkgs) | [XBPS](.github/workflows/run-xbps.yml) |
| Arch Linux | [AUR update script](distro/scripts/aur/aur-update.sh) | [AUR](.github/workflows/run-aur.yml) |

Debian and openSUSE share [obs-packages.yaml](distro/config/obs-packages.yaml). It tells OBS which distros to build each package for and where to get the source.

### Updates and rebuilds

The workflows check for updates every six hours. Stable packages generally follow upstream releases. The `-git` builds track upstream commits. On the AUR we only bump `pkgrel` for `-git` packages when a rebuild is needed.

Sometimes we rebuild a package without changing the upstream version. For example, `dux-qt-runtime` uses private Qt APIs. When a distro updates Qt, we rebuild the runtime against it. We check for those updates hourly on [Fedora](.github/workflows/run-qt-rebuild.yml), [Debian and Ubuntu](.github/workflows/run-qt-rebuild-deb.yml) and [Void](.github/workflows/run-qt-rebuild-void.yml).

## Contributing

Packaging PRs are welcome. If a package fails to build or install, [open an issue](https://github.com/duxlabs-dev/dux-repo/issues) with the distro, release, architecture, package version and the error. For bugs in the software itself, use the upstream repo.

## License

[MIT](LICENSE) · Copyright © 2025–2027 Dux Labs. The software we package keeps its upstream licenses.
