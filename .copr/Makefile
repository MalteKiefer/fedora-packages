.PHONY: srpm

SRCDIR   = $(HOME)/rpmbuild/SOURCES
SPECDIR  = $(dir $(spec))

srpm:
	mkdir -p $(SRCDIR)
	cp -f $(SPECDIR)*.patch $(SPECDIR)*.sig $(SPECDIR)*.tar.gz $(SRCDIR)/ 2>/dev/null || :
	# spectool exits 0 on an HTTP error, so look for its message. -f drops a partial file
	for try in 1 2 3 4 5; do \
		log=$$(timeout 900 spectool -g -f -C $(SRCDIR) $(spec) 2>&1) && ok=1 || ok=; echo "$$log"; \
		case $$log in *"Download failed"*) ok=;; esac; \
		[ -z "$$ok" ] || break; \
		[ $$try != 5 ] || exit 1; \
		sleep $$((try * 20)); \
	done
	rpmbuild -bs --define "_sourcedir $(SRCDIR)" --define "_srcrpmdir $(outdir)" $(spec)
