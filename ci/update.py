#!/usr/bin/env python3
"""Find new upstream versions, update the specs and open one pull request each.

  update.py                 list outdated packages
  update.py --apply NAME    update the files of NAME in the working tree
  update.py --pr            open a pull request per outdated package (GitHub Actions)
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


def get(url):
    # The AUR blocks browser-like clients
    req = urllib.request.Request(url, headers={"User-Agent": "fedora-packages-update"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return r.read()


def sha256(url):
    return hashlib.sha256(get(url)).hexdigest()


def vkey(v):
    return [int(x) for x in re.findall(r"\d+", v)]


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
    "ente-photos": ("ente-io/photos-desktop", "v", "ente-{v}-x86_64.rpm"),
    "mongodb-compass": ("mongodb-js/compass", "v", "mongodb-compass-{v}.x86_64.rpm"),
    "rclone-ui": ("rclone-ui/rclone-ui", "v", "Rclone-UI-linux-x86_64.rpm"),
    "ente-auth": ("ente-io/ente", "auth-v", "ente-auth-v{v}-x86_64.rpm"),
    "ensu": ("ente-io/ente", "ensu-v", "Ensu-{v}-1.x86_64.rpm"),
    "inso": ("Kong/insomnia", "core@", "inso-linux-x64-{v}.tar.xz"),
    "ente-cli": ("ente-io/ente", "ente-cli-v", "ente-cli-v{v}-linux-amd64.tar.gz"),
    "mqttx-cli": ("emqx/MQTTX", "v", "mqttx-cli-linux-x64"),
    "appflowy": ("AppFlowy-IO/AppFlowy", "", "AppFlowy-{v}-linux-x86_64.rpm"),
    "flclash": ("concord-net/FlClash", "v", "FlClash-{v}-linux-amd64.rpm"),
    "goose-desktop": ("aaif-goose/goose", "v", "Goose-{v}-1.x86_64.rpm"),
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
    for asset in release["assets"]:
        m = re.fullmatch(r"Kelivo_linux_[\d.]+\+(\d+)\.rpm", asset["name"])
        if m:
            return release["tag_name"].lstrip("v"), m.group(1)
    raise RuntimeError("no Kelivo RPM in the latest release")


def apt_latest(url, package=None):
    stanzas = []
    for block in get(url).decode().split("\n\n"):
        fields = dict(re.findall(r"^(Version|SHA256): (\S+)", block, re.M))
        if "Version" in fields and (not package or f"Package: {package}" in block.splitlines()):
            stanzas.append(fields)
    return max(stanzas, key=lambda s: vkey(s["Version"]))


def aur_version(name):
    text = get(f"{AUR}/cgit/aur.git/plain/PKGBUILD?h={name}").decode()
    return re.search(r"^pkgver=(\S+)", text, re.M).group(1)


def escpr():
    data = json.loads(get("https://sources.debian.org/api/src/epson-inkjet-printer-escpr/"))
    return max((v["version"].split("-")[0] for v in data["versions"]), key=vkey), None


def brother(model):
    text = get(f"https://download.brother.com/pub/com/linux/linux/infs/{model}").decode()
    return re.search(r"^PRN_DRV_DEB=\w+-([\d.]+)-(\d+)\.i386\.deb", text, re.M).groups()


def lumo():
    # Lumo has no releases or tags, the version is only in the source tree
    url = "https://raw.githubusercontent.com/ProtonLumo/lumo-desktop/master/package.json"
    return json.loads(get(url))["version"], None


# Each source returns the latest upstream version and, if needed, extra data.
def claude_code():
    return get("https://downloads.claude.ai/claude-code-releases/latest").decode().strip(), None


def claude_desktop():
    s = apt_latest("https://downloads.claude.ai/claude-desktop/apt/stable/dists/stable/main/binary-amd64/Packages")
    return s["Version"], s["SHA256"]


def chatgpt():
    s = apt_latest("https://persistent.oaistatic.com/codex-app-prod/linux/deb/dists/stable/main/binary-amd64/Packages")
    return s["Version"], s["SHA256"]


def element():
    s = apt_latest("https://packages.element.io/debian/dists/default/main/binary-amd64/Packages", "element-desktop")
    return s["Version"], s["SHA256"]


def proton(feed):
    data = json.loads(get(f"https://proton.me/download/{feed}/version.json"))
    stable = [r["Version"] for r in data["Releases"] if r["CategoryName"] == "Stable"]
    return max(stable, key=vkey), None


def ghostty():
    # Releases are plain v* tags without a GitHub release
    refs = subprocess.run(["git", "ls-remote", "--tags", "https://github.com/ghostty-org/ghostty"],
                          capture_output=True, text=True, check=True).stdout
    return max(re.findall(r"refs/tags/v(\d+\.\d+\.\d+)$", refs, re.M), key=vkey), None


def veracrypt():
    return github_latest("veracrypt/VeraCrypt").removeprefix("VeraCrypt_"), None


def tutanota():
    text = get("https://app.tuta.com/desktop/latest-linux.yml").decode()
    return re.search(r"^version: (\S+)", text, re.M).group(1), None


def flutter():
    data = json.loads(get("https://storage.googleapis.com/flutter_infra_release/releases/releases_linux.json"))
    current = data["current_release"]["stable"]
    r = next(r for r in data["releases"] if r["hash"] == current and r["channel"] == "stable")
    return r["version"], r["dart_sdk_version"].split()[0]


def latest(repo, prefix):
    if prefix in ("", "v"):
        return github_latest(repo), None
    return github_tagged(repo, prefix), None


# Every repack follows its GitHub releases, the rest has a source of its own
SOURCES = {name: functools.partial(latest, repo, prefix) for name, (repo, prefix, _) in REPACKS.items()}
SOURCES.update({
    "kelivo": kelivo,
    "claude-code": claude_code,
    "claude-desktop": claude_desktop,
    "chatgpt-desktop": chatgpt,
    "element-desktop": element,
    "yazi": functools.partial(latest, "sxyazi/yazi", "v"),
    "obsidian": functools.partial(latest, "obsidianmd/obsidian-releases", "v"),
    "proton-authenticator": functools.partial(proton, "authenticator/linux"),
    "proton-pass": functools.partial(proton, "PassDesktop/linux/x64"),
    "proton-meet": functools.partial(proton, "meet/linux"),
    "lumo": lumo,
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
    return re.search(r"^Version:\s+(\S+)", text, re.M).group(1)


def outdated():
    """[(name, old, new, extra)] plus a list of problems."""
    found, problems = [], []
    for name, source in SOURCES.items():
        try:
            new, extra = source()
            old = spec_version((ROOT / f"{name}.spec").read_text(), name)
            if vkey(new) > vkey(old):
                found.append((name, old, new, extra))
        except Exception as e:  # one broken feed must not hide the others
            problems.append(f"{name}: {e}")
    try:
        text = (ROOT / "jdownloader2.spec").read_text()
        old = re.search(r"aur_commit (\w{40})", text).group(1)
        head = subprocess.run(["git", "ls-remote", f"{AUR}/jdownloader2.git", "HEAD"],
                              capture_output=True, text=True, check=True).stdout.split()[0]
        if head != old:
            found.append(("jdownloader2", old[:12], head[:12], head))
    except Exception as e:
        problems.append(f"jdownloader2: {e}")
    for name in MANUAL:
        try:
            new = aur_version(name)
            old = spec_version((ROOT / f"{name}.spec").read_text(), name)
            if vkey(new) > vkey(old):
                problems.append(f"{name}: {old} -> {new}, update by hand")
        except Exception as e:
            problems.append(f"{name}: {e}")
    return found, problems


def set_checksum(text, index, digest):
    text, n = re.subn(rf"echo '[0-9a-f]{{64}}  %\{{SOURCE{index}\}}'", f"echo '{digest}  %{{SOURCE{index}}}'", text)
    if n != 1:
        raise RuntimeError(f"checksum line for SOURCE{index} not found")
    return text


def apply(name, new, extra):
    """Update the working tree. Returns (changed paths, removed paths)."""
    path = ROOT / f"{name}.spec"
    text = path.read_text()
    changed, removed = [path.name], []
    release = 1
    note = f"Update to {new}"

    if name == "jdownloader2":
        text = re.sub(r"(aur_commit )\w{40}", rf"\g<1>{extra}", text)
        release = int(re.search(r"^Release:\s+(\d+)", text, re.M).group(1)) + 1
        new = spec_version(text, name)
        note = f"Update the AUR snapshot to {extra[:12]}"
    elif name == "flutter":
        text = re.sub(r"(flutter_version\s+)\S+", rf"\g<1>{new}", text)
        text = re.sub(r"(dart_version\s+)\S+", rf"\g<1>{extra}", text)
    else:
        old = spec_version(text, name)
        text = re.sub(r"(?m)^(Version:\s+)\S+", rf"\g<1>{new}", text)

    if name == "claude-code":
        manifest = json.loads(get(f"https://downloads.claude.ai/claude-code-releases/{new}/manifest.json"))
        text = set_checksum(text, 0, manifest["platforms"]["linux-x64"]["checksum"])
    elif name in ("claude-desktop", "chatgpt-desktop"):
        text = set_checksum(text, 0, extra)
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
    elif name == "mattermost-desktop":
        text = set_checksum(text, 0, sha256(f"https://releases.mattermost.com/desktop/{new}/mattermost-desktop-{new}-linux-x86_64.rpm"))
    elif name in ("veracrypt", "veracrypt-console"):
        base = f"https://github.com/veracrypt/VeraCrypt/releases/download/VeraCrypt_{new}/{name}-{new}"
        text = set_checksum(text, 0, sha256(f"{base}-Fedora-43-x86_64.rpm"))
        text = set_checksum(text, 1, sha256(f"{base}-Fedora-44-x86_64.rpm"))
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
        text = set_checksum(text, 0, sha256(f"https://release.files.ghostty.org/{new}/ghostty-{new}.tar.gz"))
    elif name == "yazi":
        assets = f"https://raw.githubusercontent.com/sxyazi/yazi/v{new}/assets"
        text = set_checksum(text, 0, sha256(f"https://github.com/sxyazi/yazi/releases/download/v{new}/yazi-x86_64-unknown-linux-gnu.zip"))
        text = set_checksum(text, 1, sha256(f"{assets}/yazi.desktop"))
        text = set_checksum(text, 2, sha256(f"{assets}/logo.png"))
    elif name == "tutanota-desktop":
        signature = ROOT / f"{name}-{new}.sig"
        verify_tutanota(new)
        signature.write_bytes(get("https://app.tuta.com/desktop/linux-sig.bin"))
        (ROOT / f"{name}-{old}.sig").unlink()
        changed.append(signature.name)
        removed.append(f"{name}-{old}.sig")

    text = re.sub(r"(?m)^(Release:\s+)\d+", rf"\g<1>{release}", text)
    day = datetime.date.today().strftime("%a %b %d %Y")
    entry = f"%changelog\n* {day} Malte Kiefer - {new}-{release}\n- {note}\n"
    text = text.replace("%changelog\n", entry + "\n", 1)
    path.write_text(text)
    return changed, removed


def verify_tutanota(version):
    """Fail early if the unversioned signature does not belong to this release."""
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


def gh(*args, stdin=None):
    return subprocess.run(["gh", *args], input=stdin, capture_output=True, text=True, check=True).stdout


def open_pr(name, old, new, extra):
    repo, base = os.environ["GITHUB_REPOSITORY"], os.environ.get("BASE_BRANCH", "main")
    branch = f"update/{name}-{new}"
    if gh("pr", "list", "--state", "all", "--head", branch, "--json", "number") .strip() != "[]":
        return None

    subprocess.run(["git", "reset", "--hard", "-q"], cwd=ROOT, check=True)
    subprocess.run(["git", "clean", "-qfd"], cwd=ROOT, check=True)
    changed, removed = apply(name, new, extra)

    head = gh("api", f"repos/{repo}/git/ref/heads/{base}", "--jq", ".object.sha").strip()
    subprocess.run(["gh", "api", "-X", "DELETE", f"repos/{repo}/git/refs/heads/{branch}"],
                   capture_output=True)  # leftover of a failed run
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
        body += f"\n\nReview the upstream diff first: {AUR}/cgit/aur.git/diff/?h=jdownloader2&id={extra}"
    url = gh("pr", "create", "--base", base, "--head", branch, "--title", title, "--body", body).strip()
    # Pull requests opened with GITHUB_TOKEN do not trigger workflows by themselves
    if manual:
        gh("workflow", "run", "pr-build.yml", "--ref", branch, "-f", f"specs={name}.spec")
    else:
        gh("workflow", "run", "update-merge.yml", "--ref", branch, "-f", f"specs={json.dumps([name + '.spec'])}")

    open_prs = json.loads(gh("pr", "list", "--json", "number,headRefName"))
    for pr in open_prs:
        ref = pr["headRefName"]
        if ref != branch and re.fullmatch(rf"update/{re.escape(name)}-[0-9a-f.]+", ref):
            gh("pr", "close", str(pr["number"]), "--delete-branch", "--comment", f"Superseded by {url}")
    return url


def main():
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
            except Exception as e:
                problems.append(f"{item[0]}: {getattr(e, 'stderr', None) or e}")
    else:
        for name, old, new, _ in found:
            print(f"{name}: {old} -> {new}")
    for p in problems:
        print(f"::warning::{p}")
    sys.exit(1 if problems and sys.argv[1:] == ["--pr"] else 0)


if __name__ == "__main__":
    main()
