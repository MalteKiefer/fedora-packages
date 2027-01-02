#!/usr/bin/env python3
"""Find new upstream versions, update the specs and open one pull request each.

  update.py                 list outdated packages
  update.py --apply NAME    update the files of NAME in the working tree
  update.py --pr            open a pull request per outdated package (GitHub Actions)
  update.py --verify        check the vendor signatures of the pinned versions
"""
import base64
import datetime
import functools
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUR = "https://aur.archlinux.org"

# Vendor signing keys. The fingerprint is the trust anchor, the URL only delivers the key.
ANTHROPIC = "31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE"
OPENAI = "3BFA0E4AE8B8CC16A2D9BA684A3B4A566C4660E4"
ELEMENT = "12D4CD600C2240A9F4A82071D7B0B66941D01538"
VERACRYPT = "5069A233D55A0EEB174A5FC3821ACD02680D16DE"
# minisign public key from https://ghostty.org/docs/install/build
GHOSTTY = "RWQlAjJC23149WL2sEpT/l0QKy7hMIFhYdQOFy0Z7z7PbneUgvlsnYcV"


def get(url):
    # The AUR blocks browser-like clients
    req = urllib.request.Request(url, headers={"User-Agent": "fedora-packages-update"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return r.read()


def sha256(url):
    return hashlib.sha256(get(url)).hexdigest()


def vkey(v):
    return [int(x) for x in re.findall(r"\d+", v)]


def check_version(version):
    # rpm runs %(...) while parsing a spec, so nothing from a feed goes in unchecked
    if not re.fullmatch(r"[0-9][0-9A-Za-z.+~_]*", version):
        raise ValueError(f"unexpected version {version!r}")
    return version


def gpg_verify(data, signature, key_url, fingerprint):
    """Raise unless signature is a good signature of data by the pinned key."""
    with tempfile.TemporaryDirectory() as tmp:
        for name, content in (("key", get(key_url)), ("data", data), ("sig", signature)):
            pathlib.Path(tmp, name).write_bytes(content)
        gpg = ["gpg", "--batch", "--homedir", tmp]
        subprocess.run([*gpg, "--import", f"{tmp}/key"], check=True, capture_output=True)
        result = subprocess.run([*gpg, "--status-fd", "1", "--verify", f"{tmp}/sig", f"{tmp}/data"],
                                capture_output=True, text=True, check=False)
    status = [line.split() for line in result.stdout.splitlines() if line.startswith("[GNUPG:] ")]
    # VALIDSIG ends with the fingerprint of the primary key, GOODSIG rules out expiry and revocation
    if (result.returncode or not any(f[1] == "GOODSIG" for f in status)
            or not any(f[1] == "VALIDSIG" and f[-1] == fingerprint for f in status)):
        raise RuntimeError(f"no good signature by {fingerprint}: {result.stderr.strip()}")


def github_latest(repo):
    return github_release(repo)["tag_name"].lstrip("v")


def github_tagged(repo, prefix):
    # Repositories with several products tag each one with its own prefix
    versions = [r["tag_name"][len(prefix):] for r in github_api(f"repos/{repo}/releases?per_page=100")
                if r["tag_name"].startswith(prefix) and not r["prerelease"]]
    return max((v for v in versions if re.fullmatch(r"[\d.]+", v)), key=vkey)


def github_release(repo):
    return github_api(f"repos/{repo}/releases/latest")


def github_api(path):
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    req = urllib.request.Request(f"https://api.github.com/{path}", headers=headers)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


# Repacks of a file from a GitHub release: repository, tag prefix, file name
REPACKS = {
    "localsend": ("localsend/localsend", "v", "LocalSend-{v}-linux-x86-64.rpm"),
    "openidea": ("l0ng-ai/openidea", "v", "OpenIDEA-{v}-1.x86_64.rpm"),
    "gopeed": ("GopeedLab/gopeed", "v", "Gopeed-v{v}-linux-amd64.rpm"),
    "throne": ("throneproj/Throne", "", "Throne-{v}-fedora-amd64.rpm"),
    "serverbox": ("lollipopkit/ServerBox", "v", "ServerBox_v{v}_x86_64.rpm"),
    "kelivo": ("Chevey339/kelivo", "v", "Kelivo_linux_{v}%2B{build}.rpm"),
    "teledrive": ("Mahmud0808/TeleDrive", "v", "teledrive-{v}.x86_64.rpm"),
    "anytype": ("anyproto/anytype-ts", "v", "anytype-{v}.x86_64.rpm"),
    "bruno": ("usebruno/bruno", "v", "bruno_{v}_x86_64_linux.rpm"),
    "cherry-studio": ("CherryHQ/cherry-studio", "v", "Cherry-Studio-{v}-linux-x64.rpm"),
    "clash-verge": ("clash-verge-rev/clash-verge-rev", "v", "Clash.Verge-{v}-1.x86_64.rpm"),
    "drawio": ("jgraph/drawio-desktop", "v", "drawio-x86_64-{v}.rpm"),
    "ferdium": ("ferdium/ferdium-app", "v", "Ferdium-linux-{v}-x86_64.rpm"),
    "heroic": ("Heroic-Games-Launcher/HeroicGamesLauncher", "v", "Heroic-{v}-linux-x86_64.rpm"),
    "super-productivity": ("super-productivity/super-productivity", "v", "superProductivity-x86_64.rpm"),
    "youtube-music": ("pear-devs/pear-desktop", "v", "youtube-music-{v}.x86_64.rpm"),
    "opencode-desktop": ("anomalyco/opencode", "v", "opencode-desktop-linux-x86_64.rpm"),
    "cc-switch": ("farion1231/cc-switch", "v", "CC-Switch-v{v}-Linux-x86_64.rpm"),
    "siyuan": ("siyuan-note/siyuan", "v", "siyuan-{v}-linux.rpm"),
    "vesktop": ("Vencord/Vesktop", "v", "vesktop-{v}.x86_64.rpm"),
    "yaak": ("mountain-loop/yaak", "v", "yaak-{v}-1.x86_64.rpm"),
    "electerm": ("electerm/electerm", "v", "electerm-{v}-linux-x86_64.rpm"),
    "marktext": ("marktext/marktext", "v", "marktext-linux-{v}.rpm"),
    "hiddify": ("hiddify/hiddify-app", "v", "Hiddify-rpm-x64.rpm"),
    "balena-etcher": ("balena-io/etcher", "v", "balena-etcher-{v}-1.x86_64.rpm"),
    "insomnia": ("Kong/insomnia", "core@", "Insomnia.Core-{v}.rpm"),
    "ytdownloader": ("aandrew-me/ytDownloader", "v", "YTDownloader_Linux.rpm"),
    "freelens": ("freelensapp/freelens", "v", "Freelens-{v}-linux-amd64.rpm"),
    "gitify": ("gitify-app/gitify", "v", "gitify-{v}.x86_64.rpm"),
    "mqttx": ("emqx/MQTTX", "v", "MQTTX-{v}.x86_64.rpm"),
    "ente-photos": ("ente/photos-desktop", "v", "ente-{v}-x86_64.rpm"),
    "mongodb-compass": ("mongodb-js/compass", "v", "mongodb-compass-{v}.x86_64.rpm"),
    "mongodb-compass-readonly": ("mongodb-js/compass", "v", "mongodb-compass-readonly-{v}.x86_64.rpm"),
    "mongodb-compass-isolated": ("mongodb-js/compass", "v", "mongodb-compass-isolated-{v}.x86_64.rpm"),
    "rclone-ui": ("rclone-ui/rclone-ui", "v", "Rclone-UI-linux-x86_64.rpm"),
    "ente-auth": ("ente/ente", "auth-v", "ente-auth-v{v}-x86_64.rpm"),
    "ensu": ("ente/ente", "ensu-v", "Ensu-{v}-1.x86_64.rpm"),
    "inso": ("Kong/insomnia", "core@", "inso-linux-x64-{v}.tar.xz"),
    "ente-cli": ("ente/ente", "ente-cli-v", "ente-cli-v{v}-linux-amd64.tar.gz"),
    "mqttx-cli": ("emqx/MQTTX", "v", "mqttx-cli-linux-x64"),
    "appflowy": ("AppFlowy-IO/AppFlowy", "", "AppFlowy-{v}-linux-x86_64.rpm"),
    "flclash": ("concord-net/FlClash", "v", "FlClash-{v}-linux-amd64.rpm"),
    "goose-desktop": ("aaif-goose/goose", "v", "Goose-{v}-1.x86_64.rpm"),
    "goose-desktop-vulkan": ("aaif-goose/goose", "v", "Goose-{v}-1.x86_64-vulkan.rpm"),
    "sniffnet": ("GyulyVGC/sniffnet", "v", "Sniffnet_LinuxRPM_x86_64.rpm"),
    "nuclear": ("nukeop/nuclear", "player@", "Nuclear-{v}-1.x86_64.rpm"),
    "zettlr": ("Zettlr/Zettlr", "v", "Zettlr-{v}-x86_64.rpm"),
    "ipscan": ("angryip/ipscan", "", "ipscan-{v}-1.x86_64.rpm"),
    "deltachat-desktop": ("deltachat/deltachat-desktop", "v", "deltachat-desktop-{v}.x86_64.rpm"),
    "handy": ("cjpais/Handy", "v", "Handy-{v}-1.x86_64.rpm"),
    "rustdesk": ("rustdesk/rustdesk", "", "rustdesk-{v}-0.x86_64.rpm"),
    "zen-browser": ("zen-browser/desktop", "", "zen.linux-x86_64.tar.xz"),
    "starship": ("starship/starship", "v", "starship-x86_64-unknown-linux-musl.tar.gz"),
    "protonmail-bridge": ("ProtonMail/proton-bridge", "v", "protonmail-bridge-{v}-1.x86_64.rpm"),
    "rio": ("raphamorim/rio", "v", "rioterm-{v}-1.x86_64_wayland.rpm"),
    "rio-x11": ("raphamorim/rio", "v", "rioterm-{v}-1.x86_64_x11.rpm"),
    "waveterm": ("wavetermdev/waveterm", "v", "waveterm-linux-x86_64-{v}.rpm"),
    "tabby": ("Eugeny/tabby", "v", "tabby-{v}-linux-x64.rpm"),
    "orca-ide": ("stablyai/orca", "v", "orca-ide-{v}.x86_64.rpm"),
    "aeri": ("grapedjuice/aeri", "v", "aeri-{v}-1.x86_64.rpm"),
    "motty": ("t8y2/motty", "v", "motty-{v}-1.x86_64.rpm"),
}
# No checksummed license file next to the asset in the spec
NO_LICENSE = {"aeri", "protonmail-bridge", "serverbox"}

# License file in the source repository, if it is not called LICENSE
LICENSE_FILES = {
    "anytype": "LICENSE.md",
    "bruno": "license.md",
    "ferdium": "LICENSE.md",
    "heroic": "COPYING",
    "youtube-music": "license",
    "hiddify": "LICENSE.md",
    "sniffnet": "LICENSE-MIT",
    "rustdesk": "LICENCE",
}


def kelivo():
    # The file name carries a build number besides the version
    release = github_release("Chevey339/kelivo")
    builds = [m.group(1) for asset in release["assets"]
              if (m := re.fullmatch(r"Kelivo_linux_[\d.]+\+(\d+)\.rpm", asset["name"]))]
    if not builds:
        raise RuntimeError("no Kelivo RPM in the latest release")
    return release["tag_name"].lstrip("v"), max(builds, key=int)


def apt_latest(dist, key_url, fingerprint, package=None):
    """Latest version of an apt repository, anchored in its signed Release file."""
    release = get(f"{dist}/Release")
    gpg_verify(release, get(f"{dist}/Release.gpg"), key_url, fingerprint)
    index = "main/binary-amd64/Packages"
    wanted = re.search(rf"(?m)^ ([0-9a-f]{{64}}) +\d+ {index}$", release.decode()).group(1)
    data = get(f"{dist}/{index}")
    if hashlib.sha256(data).hexdigest() != wanted:
        raise RuntimeError("Packages does not match the signed Release file")
    stanzas = []
    for block in data.decode().split("\n\n"):
        fields = dict(re.findall(r"^(Version|SHA256): (\S+)", block, re.MULTILINE))
        if "Version" in fields and (not package or f"Package: {package}" in block.splitlines()):
            stanzas.append(fields)
    latest_stanza = max(stanzas, key=lambda s: vkey(s["Version"]))
    return latest_stanza["Version"], latest_stanza["SHA256"]


def aur_version(name):
    text = get(f"{AUR}/cgit/aur.git/plain/PKGBUILD?h={name}").decode()
    return re.search(r"^pkgver=(\S+)", text, re.MULTILINE).group(1)


def escpr():
    data = json.loads(get("https://sources.debian.org/api/src/epson-inkjet-printer-escpr/"))
    return max((v["version"].split("-")[0] for v in data["versions"]), key=vkey), None


def brother(model):
    text = get(f"https://download.brother.com/pub/com/linux/linux/infs/{model}").decode()
    return re.search(r"^PRN_DRV_DEB=\w+-([\d.]+)-(\d+)\.i386\.deb", text, re.MULTILINE).groups()


def lumo():
    # Lumo has no releases or tags, the version is only in the source tree
    url = "https://raw.githubusercontent.com/ProtonLumo/lumo-desktop/master/package.json"
    return json.loads(get(url))["version"], None


# Each source returns the latest upstream version and, if needed, extra data.
def claude_code():
    return get("https://downloads.claude.ai/claude-code-releases/latest").decode().strip(), None


def claude_desktop():
    return apt_latest("https://downloads.claude.ai/claude-desktop/apt/stable/dists/stable",
                      "https://downloads.claude.ai/claude-desktop/key.asc", ANTHROPIC)


def chatgpt():
    return apt_latest("https://persistent.oaistatic.com/codex-app-prod/linux/deb/dists/stable",
                      "https://persistent.oaistatic.com/codex-app-prod/linux/repository-signing-key.gpg", OPENAI)


def element():
    return apt_latest("https://packages.element.io/debian/dists/default",
                      "https://packages.element.io/debian/element-io-archive-keyring.gpg", ELEMENT, "element-desktop")


def proton_releases(feed):
    data = json.loads(get(f"https://proton.me/download/{feed}/version.json"))
    # Proton stages releases to a few users first and may halt them
    return [r for r in data["Releases"] if r["CategoryName"] == "Stable"
            and r.get("RolloutPercentage", r.get("RolloutProportion")) == 1]


def proton(feed):
    return max((r["Version"] for r in proton_releases(feed)), key=vkey), None


def proton_authenticator():
    # The feed publishes the checksum of every file
    release = max(proton_releases("authenticator/linux"), key=lambda r: vkey(r["Version"]))
    digest = next(f["Sha512CheckSum"] for f in release["File"] if f["Url"].endswith("_amd64.deb"))
    return release["Version"], digest


def obsidian():
    # GitHub publishes the digest of every asset. Mobile-only releases have no deb.
    debs = {}
    for release in github_api("repos/obsidianmd/obsidian-releases/releases?per_page=30"):
        version = release["tag_name"].lstrip("v")
        for asset in release["assets"]:
            if not release["prerelease"] and asset["name"] == f"obsidian_{version}_amd64.deb":
                debs[version] = asset["digest"]
    version = max(debs, key=vkey)
    return version, (debs[version] or "").removeprefix("sha256:")


def ghostty():
    # Releases are plain v* tags without a GitHub release
    refs = subprocess.run(["git", "ls-remote", "--tags", "https://github.com/ghostty-org/ghostty"],
                          capture_output=True, text=True, check=True).stdout
    return max(re.findall(r"refs/tags/v(\d+\.\d+\.\d+)$", refs, re.MULTILINE), key=vkey), None


def veracrypt():
    return github_latest("veracrypt/VeraCrypt").removeprefix("VeraCrypt_"), None


def tutanota():
    text = get("https://app.tuta.com/desktop/latest-linux.yml").decode()
    return re.search(r"^version: (\S+)", text, re.MULTILINE).group(1), None


def flutter():
    data = json.loads(get("https://storage.googleapis.com/flutter_infra_release/releases/releases_linux.json"))
    current = data["current_release"]["stable"]
    r = next(r for r in data["releases"] if r["hash"] == current and r["channel"] == "stable")
    return r["version"], (check_version(r["dart_sdk_version"].split()[0]), r["sha256"])


def latest(repo, prefix):
    if prefix in ("", "v"):
        return github_latest(repo), None
    return github_tagged(repo, prefix), None


# Every repack follows its GitHub releases, the rest has a source of its own
SOURCES = {name: functools.partial(latest, repo, prefix) for name, (repo, prefix, _) in REPACKS.items()}
SOURCES.update({
    "kelivo": kelivo,
    # Anytype publishes alpha and beta builds as ordinary releases, their tags have a suffix
    "anytype": lambda: (github_tagged("anyproto/anytype-ts", "v"), None),
    # The GitHub release comes before Proton releases it for Linux
    "protonmail-bridge": functools.partial(proton, "bridge/linux/x86/v1"),
    "claude-code": claude_code,
    "claude-desktop": claude_desktop,
    "chatgpt-desktop": chatgpt,
    "element-desktop": element,
    "yazi": functools.partial(latest, "sxyazi/yazi", "v"),
    "obsidian": obsidian,
    "proton-authenticator": proton_authenticator,
    "proton-pass": functools.partial(proton, "PassDesktop/linux/x64"),
    "proton-meet": functools.partial(proton, "meet/linux"),
    "lumo": lumo,
    "coffer": functools.partial(latest, "MalteKiefer/coffer", "v"),
    "brother-mfc-l3750cdw": functools.partial(brother, "MFCL3750CDW"),
    "brother-mfc-l3770cdw": functools.partial(brother, "MFCL3770CDW"),
    "ghostty": ghostty,
    "grok-build": lambda: (get("https://x.ai/cli/stable").decode().strip(), None),
    "veracrypt": veracrypt,
    "veracrypt-console": veracrypt,
    "mattermost-desktop": functools.partial(latest, "mattermost/desktop", "v"),
    "tutanota-desktop": tutanota,
    "flutter": flutter,
    "epson-inkjet-printer-escpr": escpr,
})
# Vendor drivers whose source cannot be fetched by a runner: report only
MANUAL = ["epson-inkjet-printer-escpr2"]


def spec_version(text, name):
    if name == "flutter":
        return re.search(r"flutter_version\s+(\S+)", text).group(1)
    return re.search(r"^Version:\s+(\S+)", text, re.MULTILINE).group(1)


def newer_build(name, text, extra):
    """A new package revision of the version we already have."""
    if name == "kelivo":
        current = re.search(r"upstream_build\s+(\d+)", text)
    elif name.startswith("brother-"):
        current = re.search(r"-%\{version\}-(\d+)\.i386\.deb", text)
    else:
        return False
    return int(extra) > int(current.group(1))


def outdated():
    """[(name, old, new, extra)] plus a list of problems."""
    found, problems = [], []
    for name, source in SOURCES.items():
        try:
            new, extra = source()
            check_version(new)
            text = (ROOT / f"{name}.spec").read_text()
            old = spec_version(text, name)
            if vkey(new) > vkey(old):
                found.append((name, old, new, extra))
            elif vkey(new) < vkey(old):
                print(f"::warning::{name}: upstream is at {new}, we ship {old}. Withdrawn release?")
            elif newer_build(name, text, extra):
                print(f"::warning::{name} {new}: upstream has package revision {extra}, update by hand")
        except Exception as e:  # noqa: BLE001, one broken feed must not hide the others
            problems.append(f"{name}: {e}")
    try:
        text = (ROOT / "jdownloader2.spec").read_text()
        old = re.search(r"aur_commit (\w{40})", text).group(1)
        head = subprocess.run(["git", "ls-remote", f"{AUR}/jdownloader2.git", "HEAD"],
                              capture_output=True, text=True, check=True).stdout.split()[0]
        if not re.fullmatch(r"[0-9a-f]{40}", head):
            raise ValueError(f"unexpected commit {head!r}")
        if head != old:
            found.append(("jdownloader2", old[:12], head[:12], head))
    except Exception as e:  # noqa: BLE001
        problems.append(f"jdownloader2: {e}")
    for name in MANUAL:
        try:
            new = aur_version(name)
            old = spec_version((ROOT / f"{name}.spec").read_text(), name)
            if vkey(new) > vkey(old):
                problems.append(f"{name}: {old} -> {new}, update by hand")
        except Exception as e:  # noqa: BLE001
            problems.append(f"{name}: {e}")
    return found, problems


def set_checksum(text, index, digest):
    if not re.fullmatch(r"[0-9a-f]{64}(?:[0-9a-f]{64})?", digest):
        raise RuntimeError(f"not a checksum: {digest!r}")
    # sha256 or sha512, the length of the line in the spec has to match
    line = rf"echo '[0-9a-f]{{{len(digest)}}}  %\{{SOURCE{index}\}}'"
    text, n = re.subn(line, f"echo '{digest}  %{{SOURCE{index}}}'", text)
    if n != 1:
        raise RuntimeError(f"checksum line for SOURCE{index} not found")
    return text


def claude_code_checksum(version):
    base = f"https://downloads.claude.ai/claude-code-releases/{version}"
    data = get(f"{base}/manifest.json")
    gpg_verify(data, get(f"{base}/manifest.json.sig"), "https://downloads.claude.ai/keys/claude-code.asc", ANTHROPIC)
    manifest = json.loads(data)
    if manifest["version"] != version:
        raise RuntimeError(f"signed manifest is for {manifest['version']}, not {version}")
    return manifest["platforms"]["linux-x64"]["checksum"]


def ghostty_checksum(version):
    url = f"https://release.files.ghostty.org/{version}/ghostty-{version}.tar.gz"
    data = get(url)
    with tempfile.TemporaryDirectory() as tmp:
        pathlib.Path(tmp, "source").write_bytes(data)
        pathlib.Path(tmp, "source.minisig").write_bytes(get(f"{url}.minisig"))
        subprocess.run(["minisign", "-V", "-P", GHOSTTY, "-m", f"{tmp}/source", "-x", f"{tmp}/source.minisig"],
                       check=True, capture_output=True)
    return hashlib.sha256(data).hexdigest()


# Oldest release the packages are built for
OLDEST_FEDORA = 43


def veracrypt_builds(name, version):
    """The two oldest supported Fedora releases upstream built this version for."""
    assets = github_api(f"repos/veracrypt/VeraCrypt/releases/tags/VeraCrypt_{version}")["assets"]
    pattern = rf"{name}-{re.escape(version)}-Fedora-(\d+)-x86_64\.rpm"
    builds = sorted(int(m.group(1)) for a in assets if (m := re.fullmatch(pattern, a["name"])) and int(m.group(1)) >= OLDEST_FEDORA)
    # Without it the oldest chroot would unpack the binary of a newer release
    if not builds or builds[0] != OLDEST_FEDORA:
        raise RuntimeError(f"no Fedora {OLDEST_FEDORA} RPM of {name} {version}")
    return builds[0], builds[1] if len(builds) > 1 else builds[0]


def veracrypt_checksum(url):
    data = get(url)
    gpg_verify(data, get(f"{url}.sig"), "https://amcrypto.jp/VeraCrypt/VeraCrypt_PGP_public_key.asc", VERACRYPT)
    return hashlib.sha256(data).hexdigest()


def apply(name, new, extra):
    """Update the working tree. Returns (changed paths, removed paths)."""
    path = ROOT / f"{name}.spec"
    text = path.read_text()
    changed, removed = [path.name], []
    release = 1
    note = f"Update to {new}"

    if name == "jdownloader2":
        text = re.sub(r"(aur_commit )\w{40}", rf"\g<1>{extra}", text)
        release = int(re.search(r"^Release:\s+(\d+)", text, re.MULTILINE).group(1)) + 1
        new = spec_version(text, name)
        note = f"Update the AUR snapshot to {extra[:12]}"
    elif name == "flutter":
        dart, digest = extra
        text = re.sub(r"(flutter_version\s+)\S+", rf"\g<1>{new}", text)
        text = re.sub(r"(dart_version\s+)\S+", rf"\g<1>{dart}", text)
        text = set_checksum(text, 0, digest)
    else:
        old = spec_version(text, name)
        text = re.sub(r"(?m)^(Version:\s+)\S+", rf"\g<1>{new}", text)

    if name == "claude-code":
        text = set_checksum(text, 0, claude_code_checksum(new))
    elif name in ("claude-desktop", "chatgpt-desktop", "obsidian", "proton-authenticator"):
        text = set_checksum(text, 0, extra)
    elif name == "jdownloader2":
        text = set_checksum(text, 0, sha256(f"{AUR}/cgit/aur.git/snapshot/aur-{extra}.tar.gz"))
    elif name == "flutter":
        pass  # done above, with the version
    elif name.startswith("brother-"):
        # extra is Brother's package revision in the file name
        text, n = re.subn(r"(?m)^(Source0:\s+(\S+-%\{version\}-))\d+(\.i386\.deb)$", rf"\g<1>{extra}\g<3>", text)
        url = re.search(r"(?m)^Source0:\s+(\S+)", text).group(1).replace("%{version}", new)
        if n != 1:
            raise RuntimeError("Source0 line not found")
        text = set_checksum(text, 0, sha256(url))
    elif name == "epson-inkjet-printer-escpr":
        url = f"https://deb.debian.org/debian/pool/main/e/{name}/{name}_{new}.orig.tar.gz"
        text = set_checksum(text, 0, sha256(url))
    elif name == "element-desktop":
        tag = f"https://raw.githubusercontent.com/element-hq/element-web/v{new}"
        text = set_checksum(text, 0, extra)
        text = set_checksum(text, 1, sha256(f"{tag}/LICENSE-AGPL-3.0"))
        text = set_checksum(text, 2, sha256(f"{tag}/LICENSE-GPL-3.0"))
    elif name == "proton-pass":
        text = set_checksum(text, 0, sha256(f"https://proton.me/download/pass/linux/proton-pass-{new}-1.x86_64.rpm"))
    elif name == "proton-meet":
        text = set_checksum(text, 0, sha256(f"https://proton.me/download/meet/linux/{new}/ProtonMeet-desktop.rpm"))
    elif name == "lumo":
        text = set_checksum(text, 0, sha256(f"https://proton.me/download/lumo/linux/{new}/Lumo-{new}-1.x86_64.rpm"))
    elif name == "coffer":
        text = set_checksum(text, 0, sha256(f"https://github.com/MalteKiefer/coffer/archive/refs/tags/v{new}/coffer-{new}.tar.gz"))
    elif name == "mattermost-desktop":
        text = set_checksum(text, 0, sha256(f"https://releases.mattermost.com/desktop/{new}/mattermost-desktop-{new}-linux-x86_64.rpm"))
    elif name in ("veracrypt", "veracrypt-console"):
        base = f"https://github.com/veracrypt/VeraCrypt/releases/download/VeraCrypt_{new}/{name}-{new}"
        for index, (macro, build) in enumerate(zip(("fedora_low", "fedora_high"), veracrypt_builds(name, new))):
            text, n = re.subn(rf"(%global\s+{macro}\s+)\d+", rf"\g<1>{build}", text)
            if n != 1:
                raise RuntimeError(f"%global {macro} not found")
            text = set_checksum(text, index, veracrypt_checksum(f"{base}-Fedora-{build}-x86_64.rpm"))
    elif name == "grok-build":
        text = set_checksum(text, 0, sha256(f"https://x.ai/cli/grok-{new}-linux-x86_64.zst"))
    elif name in REPACKS:
        repo, prefix, asset = REPACKS[name]
        if name == "kelivo":
            text = re.sub(r"(%global\s+upstream_build\s+)\d+", rf"\g<1>{extra}", text)
        url = f"https://github.com/{repo}/releases/download/{prefix}{new}/{asset.format(v=new, build=extra)}"
        text = set_checksum(text, 0, sha256(url))
        if name not in NO_LICENSE:
            text = set_checksum(text, 1, sha256(f"https://raw.githubusercontent.com/{repo}/{prefix}{new}/{LICENSE_FILES.get(name, 'LICENSE')}"))
    elif name == "ghostty":
        # A new release may require another Zig or arocc: the pull request build shows it
        text = set_checksum(text, 0, ghostty_checksum(new))
    elif name == "yazi":
        assets = f"https://raw.githubusercontent.com/sxyazi/yazi/v{new}/assets"
        text = set_checksum(text, 0, sha256(f"https://github.com/sxyazi/yazi/releases/download/v{new}/yazi-x86_64-unknown-linux-gnu.zip"))
        text = set_checksum(text, 1, sha256(f"{assets}/yazi.desktop"))
        text = set_checksum(text, 2, sha256(f"{assets}/logo.png"))
    elif name == "tutanota-desktop":
        signature = ROOT / f"{name}-{new}.sig"
        signature.write_bytes(verify_tutanota(new))
        (ROOT / f"{name}-{old}.sig").unlink()
        changed.append(signature.name)
        removed.append(f"{name}-{old}.sig")
    else:
        raise RuntimeError(f"no checksum rule for {name}")

    text = re.sub(r"(?m)^(Release:\s+)\d+", rf"\g<1>{release}", text)
    day = datetime.date.today().strftime("%a %b %d %Y")
    entry = f"%changelog\n* {day} Malte Kiefer - {new}-{release}\n- {note}\n"
    text = text.replace("%changelog\n", entry + "\n", 1)
    path.write_text(text)
    return changed, removed


def verify_tutanota(version):
    """The unversioned signature, if it belongs to this release."""
    tag = f"tutanota-desktop-release-{version}"
    with tempfile.TemporaryDirectory() as tmp:
        files = {
            "app": f"https://github.com/tutao/tutanota/releases/download/{tag}/tutanota-desktop-linux.AppImage",
            "sig": "https://app.tuta.com/desktop/linux-sig.bin",
            "key": f"https://github.com/tutao/tutanota/raw/{tag}/tutao-pub.pem",
        }
        for key, url in files.items():
            pathlib.Path(tmp, key).write_bytes(get(url))
        subprocess.run(["openssl", "dgst", "-sha512", "-verify", f"{tmp}/key",
                        "-signature", f"{tmp}/sig", f"{tmp}/app"], check=True)
        return pathlib.Path(tmp, "sig").read_bytes()


def gh(*args, stdin=None):
    return subprocess.run(["gh", *args], input=stdin, capture_output=True, text=True, check=True).stdout


def start_merge(name, branch):
    gh("workflow", "run", "update-merge.yml", "--ref", branch, "-f", f"specs={json.dumps([name + '.spec'])}")


def retry_merge(name, branch):
    """Start the test and merge run again if none is on its way, but not forever."""
    runs = json.loads(gh("run", "list", "--workflow", "update-merge.yml", "--branch", branch, "--json", "status"))
    if any(run["status"] != "completed" for run in runs):
        return
    if len(runs) >= 3:
        raise RuntimeError(f"{branch}: not merged after {len(runs)} runs, fix or close the pull request")
    start_merge(name, branch)


def open_pr(name, old, new, extra):
    repo, base = os.environ["GITHUB_REPOSITORY"], os.environ.get("BASE_BRANCH", "main")
    branch = f"update/{name}-{new}"
    # Filter by owner: a pull request from a fork must not be able to block an update
    prs = json.loads(gh("api", "-X", "GET", f"repos/{repo}/pulls", "-f", "state=all",
                        "-f", f"head={repo.split('/')[0]}:{branch}"))
    if prs:
        # A closed pull request stays closed, the AUR snapshot waits for a person
        if name != "jdownloader2" and any(pr["state"] == "open" for pr in prs):
            retry_merge(name, branch)
        return None

    subprocess.run(["git", "reset", "--hard", "-q"], cwd=ROOT, check=True)
    subprocess.run(["git", "clean", "-qfd"], cwd=ROOT, check=True)
    changed, removed = apply(name, new, extra)

    # Branch from the checked out commit: the files below are whole copies of its files
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                          check=True).stdout.strip()
    subprocess.run(["gh", "api", "-X", "DELETE", f"repos/{repo}/git/refs/heads/{branch}"],
                   capture_output=True, check=False)  # leftover of a failed run
    gh("api", f"repos/{repo}/git/refs", "-f", f"ref=refs/heads/{branch}", "-f", f"sha={head}")
    title = f"Update {name} to {new}"
    # createCommitOnBranch makes GitHub sign the commit
    query = {
        "query": "mutation($input: CreateCommitOnBranchInput!) { createCommitOnBranch(input: $input) { commit { oid } } }",
        "variables": {"input": {
            "branch": {"repositoryNameWithOwner": repo, "branchName": branch},
            "expectedHeadOid": head,
            "message": {"headline": title},
            "fileChanges": {
                "additions": [{"path": p, "contents": base64.b64encode((ROOT / p).read_bytes()).decode()} for p in changed],
                "deletions": [{"path": p} for p in removed],
            },
        }},
    }
    gh("api", "graphql", "--input", "-", stdin=json.dumps(query))
    body = f"{name}: `{old}` -> `{new}`\n\nThe package is built, installed and tested on Fedora 43, 44 and 45. "
    # The AUR snapshot can change anything, so a person has to read it first
    manual = name == "jdownloader2"
    body += "Merging submits it to COPR." if manual else "If all pass, it is merged and submitted to COPR."
    if name == "jdownloader2":
        body += f"\n\nReview the upstream diff first: {AUR}/cgit/aur.git/diff/?h=jdownloader2&id={extra}&id2={old}"
    url = gh("pr", "create", "--base", base, "--head", branch, "--title", title, "--body", body).strip()
    # Pull requests opened with GITHUB_TOKEN do not trigger workflows by themselves
    if manual:
        gh("workflow", "run", "pr-build.yml", "--ref", branch, "-f", f"specs={name}.spec")
    else:
        start_merge(name, branch)

    open_prs = json.loads(gh("pr", "list", "--limit", "200", "--json", "number,headRefName,isCrossRepository"))
    for pr in open_prs:
        ref = pr["headRefName"]
        if pr["isCrossRepository"]:
            continue
        if ref != branch and re.fullmatch(rf"update/{re.escape(name)}-[0-9a-f.]+", ref):
            gh("pr", "close", str(pr["number"]), "--delete-branch", "--comment", f"Superseded by {url}")
    return url


def checksums(text):
    return re.findall(r"echo '[0-9a-f]+  %\{SOURCE\d\}'", text)


def verify():
    """Check the vendor signatures and that they cover what the specs pin."""
    for source in (claude_desktop, chatgpt, element):
        print(f"{source.__name__}: {source()[0]} is signed")
    for name in ("claude-code", "ghostty", "veracrypt", "veracrypt-console"):
        path = ROOT / f"{name}.spec"
        before = path.read_text()
        version = spec_version(before, name)
        apply(name, version, None)
        after = path.read_text()
        path.write_text(before)
        if checksums(after) != checksums(before):
            raise RuntimeError(f"{name}: the pinned checksum is not the signed one")
        print(f"{name}: {version} is signed")


def main():
    if sys.argv[1:] == ["--verify"]:
        verify()
        return
    found, problems = outdated()
    if sys.argv[1:2] == ["--apply"]:
        for name, _, new, extra in found:
            if name == sys.argv[2]:
                print(*apply(name, new, extra))
    elif sys.argv[1:] == ["--pr"]:
        for item in found:
            try:
                url = open_pr(*item)
                print(f"{item[0]}: {url or 'pull request exists'}")
            except Exception as e:  # noqa: BLE001
                problems.append(f"{item[0]}: {getattr(e, 'stderr', None) or e}")
    else:
        for name, old, new, _ in found:
            print(f"{name}: {old} -> {new}")
    for p in problems:
        print(f"::warning::{p}")
    sys.exit(1 if problems and sys.argv[1:] == ["--pr"] else 0)


if __name__ == "__main__":
    main()
