.PHONY: srpm

SRCDIR   = $(HOME)/rpmbuild/SOURCES
SPECDIR  = $(dir $(spec))

srpm:
	mkdir -p $(SRCDIR)
	cp -f $(SPECDIR)*.patch $(SPECDIR)*.sig $(SPECDIR)*.tar.gz $(SRCDIR)/ 2>/dev/null || :
	# spectool exits 0 on a failed download, so look for its message
	for try in 1 2 3 4 5; do \
		log=$$(spectool -g -C $(SRCDIR) $(spec) 2>&1) || :; echo "$$log"; \
		case $$log in *"Download failed"*) [ $$try = 5 ] || sleep $$((try * 20));; *) break;; esac; \
	done
	rpmbuild -bs --define "_sourcedir $(SRCDIR)" --define "_srcrpmdir $(outdir)" $(spec)
