.PHONY: srpm

SRCDIR   = $(HOME)/rpmbuild/SOURCES
SPECBASE = $(notdir $(spec))
SPECDIR  = $(dir $(spec))

srpm:
	mkdir -p $(SRCDIR)
	cp -f $(SPECDIR)*.patch $(SPECDIR)*.sig $(SRCDIR)/ 2>/dev/null || :
	spectool -g -C $(SRCDIR) $(spec) || :
ifeq ($(SPECBASE),epson-inkjet-printer-escpr.spec)
	rm -f $(SRCDIR)/epson-inkjet-printer-escpr-*.src.rpm
	curl --fail --user-agent Firefox -Lo $(SRCDIR)/epson-inkjet-printer-escpr-1.8.10-1.src.rpm \
		"https://download-center.epson.com/f/module/d3003be6-1230-4495-a683-b627604d565c/epson-inkjet-printer-escpr-1.8.10-1.src.rpm"
endif
ifeq ($(SPECBASE),epson-inkjet-printer-escpr2.spec)
	rm -f $(SRCDIR)/epson-inkjet-printer-escpr2-*.tar.gz
	curl --fail --user-agent Firefox -Lo $(SRCDIR)/epson-inkjet-printer-escpr2-1.2.44-1.tar.gz \
		"https://download-center.epson.com/f/module/9d94d78a-8f8c-44da-adbb-4b9026bcf218/epson-inkjet-printer-escpr2-1.2.44-1.tar.gz"
endif
	rpmbuild -bs --define "_sourcedir $(SRCDIR)" --define "_srcrpmdir $(outdir)" $(spec)
