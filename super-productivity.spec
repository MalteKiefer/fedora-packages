commit 68004106680b0fdb952c39a742666125ae61a312
Author: Malte Kiefer <malte.kiefer@kiefer-networks.de>
Date:   Thu Dec 31 04:28:27 2026 +0100

    Verify the jdownloader2 AUR snapshot

diff --git a/jdownloader2.spec b/jdownloader2.spec
index 77adefa..8664488 100644
--- a/jdownloader2.spec
+++ b/jdownloader2.spec
@@ -51,6 +51,7 @@ headless variant. JDownloader itself runs its own auto-updater on first
 launch, fetching JDownloader.jar into /opt/JDownloader.
 
 %prep
+echo 'bd67331aaedb5dfd689f137d7a437bde7574958870bab2aeb97ca32dba9aaac1  %{SOURCE0}' | sha256sum -c -
 %setup -q -n aur-%{aur_commit}
 # A broken download would stay as JDownloader.jar and never be fetched again
 sed -i 's|! curl -o JDownloader.jar \([^;]*\);|! { curl -fLo JDownloader.jar.part \1 \&\& mv JDownloader.jar.part JDownloader.jar; };|' functions.sh
@@ -153,6 +154,7 @@ gtk-update-icon-cache %{_datadir}/icons/hicolor &>/dev/null || :
 %changelog
 * Wed Dec 30 2026 Malte Kiefer - 2.0-25
 - Never keep a partly downloaded JAR
+- Verify the source checksum
 
 * Thu Dec 24 2026 Malte Kiefer - 2.0-24
 - Create the jdownloader user required by the service and wrappers
