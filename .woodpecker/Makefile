VERSION=$(shell date --iso)
BASE=bengalos-support-site

all:
	./run-docker.sh build --base $(BASE) --version 0.0.$(VERSION)

push:
	./run-docker.sh push --base $(BASE) --version 0.0.$(VERSION)
