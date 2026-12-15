PHOSH_TOOLS=../phosh-site/tools
VENV=$(shell echo "$${VIRTUAL_ENV:-.venv}")


SVG_IMAGES= \
	docs/images/PhoshFeedbackIcons.png \
	$(NULL)

FRAMED_IMAGES= \
	docs/bengalos/images/framed-bazaar-curated.png \
	docs/bengalos/images/framed-bazaar-install.png \
	docs/bengalos/images/framed-first-boot.png \
	docs/bengalos/images/framed-update-done.png \
	$(NULL)

run: $(VENV)/bin/zensical
	$(VENV)/bin/zensical build
	$(VENV)/bin/zensical serve

publish: $(VENV)/bin/zensical
	$(VENV)/bin/zensical build --strict
	rsync --delete -e ssh -rv  site/* $(REMOTE)

lint:
	mdl --ignore-front-matter -s .mdl.rb docs/
	mdl -r ~MD041,~MD046 -s .mdl.rb includes/

check: lint
	mypy *.py

linkcheck:
	linkchecker --no-warnings http://localhost:8000

images: $(SVG_IMAGES) $(FRAMED_IMAGES)

docs/images/%.png: images/%.svg
	inkscape --batch-process -o "$@" "$<"

docs/bengalos/images/framed-%.png: images/bengalos/%.png
	$(PHOSH_TOOLS)/templates/add-frame -t $(PHOSH_TOOLS)/templates/smartphone-frame-fp5-like.svg -o docs/bengalos/images $<
	optipng $<

$(VENV)/bin/zensical: requirements.txt requirements-dev.txt
	$(MAKE) setup
	[ -e "$@" ] && touch "$@"

setup:
	python3 -m venv $(VENV)
	$(VENV)/bin/pip install -r requirements.txt $(PIP_INSTALL_EXTRA)

setup_lazy: $(VENV)/bin/zensical

setup_dev:
	@$(MAKE) PIP_INSTALL_EXTRA="-r requirements-dev.txt" setup

setup_dev_lazy:
	@$(MAKE) PIP_INSTALL_EXTRA="-r requirements-dev.txt" setup_lazy

clean:
	rm -rf site/
