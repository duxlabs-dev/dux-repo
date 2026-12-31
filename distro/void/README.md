# Void Linux packaging

XBPS templates for the Dux Labs tools that aren't yet in the Void repositories.
Each builds from source from its upstream release.

| Package | Binary | Upstream | Description |
| --- | --- | --- | --- |
| `dux-gop` | `dgop` | [duxlabs-dev/dux-gop](https://github.com/duxlabs-dev/dux-gop) | System monitor / telemetry CLI |
| `dux-search` | `dsearch` | [duxlabs-dev/dux-search](https://github.com/duxlabs-dev/dux-search) | Fast filesystem search |
| `dux-calendar` | `dcal` | [duxlabs-dev/dux-calendar](https://github.com/duxlabs-dev/dux-calendar) | Calendar app (Local, Google, CalDAV, iCloud) |
| `dux-files` | `dfiles` | [duxlabs-dev/dux-files](https://github.com/duxlabs-dev/dux-files) | File manager |
| `dux-edit` | `dedit` | [duxlabs-dev/dux-edit](https://github.com/duxlabs-dev/dux-edit) | Text and document editor |
| `dux-music` | `dmusic` | [duxlabs-dev/dux-music](https://github.com/duxlabs-dev/dux-music) | Music player (local files, Subsonic, Jellyfin, YouTube Music) |
| `dux-icons` | `dux-icons` | [duxlabs-dev/dux-icons](https://github.com/duxlabs-dev/dux-icons) | Icon theme generator (Material colors) |
| `dux-qt-runtime` | `libdux-qt-runtime.so.0` | [duxlabs-dev/dux-qt-runtime](https://github.com/duxlabs-dev/dux-qt-runtime) | Quickshell QML runtime shared library (`-devel` split) |
| `dux-greeter` | `dms-greeter` | [duxlabs-dev/dux-greeter](https://github.com/duxlabs-dev/dux-greeter) | greetd login screen (stable release) |
| `dux-greeter-git` | `dms-greeter` | [duxlabs-dev/dux-greeter](https://github.com/duxlabs-dev/dux-greeter) | greetd login screen (master snapshot) |

`dux-gop` and `dux-search` integrate with Dux Shell; `dux-calendar` is a
standalone app. The `dms` / `dms-git` Void packages live in the
[Dux Shell repo](https://github.com/duxlabs-dev/dux-shell/tree/master/distro/void).

`run-xbps.yml` builds every package here (`run-qt-rebuild-void.yml` bumps `dux-qt-runtime` when Void moves qt6), the greeter from a fresh
`dux-greeter` clone (`distro/scripts/void/void-build.sh`), and publishes them
all to `https://void.duxlabs.dev/dux-repo/current`.

In `dux-repo/current` the old names (`dgop`, `danksearch`, `dankcalendar`,
`dms-greeter`, `dms-greeter-git`) are transitional meta packages:
`xbps-install -Su` moves existing installs to the new names.

While `LEGACY_MIRROR` is on, the same run also builds the old names as real
packages from `legacy/srcpkgs` and publishes only those: the tools (plus the
never-renamed `dux-files`) to `danklinux/current` and the greeter to
`dms/current`, so installs from before
the rebrand keep updating. `dms/current` is shared with the Dux Shell
publisher; both use `publish-void-r2.sh` with an ETag guard so one cannot
overwrite the other's index.
Each run starts with `distro/scripts/void/void-update.sh`, which bumps the tool
templates in `srcpkgs` and `legacy/srcpkgs` to the latest GitHub release and
commits them; the greeters are re-versioned at build time.

## Distribution

Until these packages are officially merged upstream in the Void Linux
repositories, you can install them from our Cloudflare R2-backed XBPS
repository at `void.duxlabs.dev`.

> **Repository migration:** the former GitHub Pages repository will be frozen
> for 14 days at cutover. Its retirement date will be announced when the
> snapshot is frozen. Replace any existing `avengemedia.github.io` entry with
> the URL below.
>
> Existing installs: run `dms migrate dux`.

### Using the Self-Hosted Repository

Add the repository configuration to your system:

```sh
echo "repository=https://void.duxlabs.dev/dux-repo/current" | sudo tee /etc/xbps.d/dux.conf
```

Synchronize repositories and install the package(s):

```sh
sudo xbps-install -S dux-gop dux-search dux-calendar dux-files
```

The greeter comes from the same repository:

```sh
sudo xbps-install -S dux-greeter
```

*Note: On the first sync, `xbps-install` will output our signing key fingerprint and ask you to type `y` to trust and import it. Verify that the key matches our official signing fingerprint.*

## Build from Source

In a [void-packages](https://github.com/void-linux/void-packages) checkout, copy
each `srcpkgs/<pkg>` directory in, then:

```sh
./xbps-src pkg dux-gop
./xbps-src pkg dux-search
./xbps-src pkg dux-calendar
sudo xbps-install --repository=hostdir/binpkgs dux-calendar
```


To lint a template, use `xlint srcpkgs/dux-calendar/template` (from the `xtools`
package). These are Go packages and need Go ≥ 1.25 in the build environment.
