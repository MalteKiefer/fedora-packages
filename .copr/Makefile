.PHONY: srpm

SRCDIR   = $(HOME)/rpmbuild/SOURCES
SPECDIR  = $(dir $(spec))

srpm:
	mkdir -p $(SRCDIR)
	cp -f $(SPECDIR)*.patch $(SPECDIR)*.sig $(SPECDIR)*.tar.gz $(SRCDIR)/ 2>/dev/null || :
	spectool -g -C $(SRCDIR) $(spec) || :
	rpmbuild -bs --define "_sourcedir $(SRCDIR)" --define "_srcrpmdir $(outdir)" $(spec)
