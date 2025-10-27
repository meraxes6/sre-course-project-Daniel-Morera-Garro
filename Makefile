APP_NAME=metrics-app
APP_VERSION=0.1.0
IMAGE=$(APP_NAME):$(APP_VERSION)

.PHONY: docker-build docker-run fmt

docker-build:
\tdocker build -t $(IMAGE) .

docker-run:
\tdocker run --rm -p 8000:8000 $(IMAGE)

fmt:
\tautopep8 -i app/*.py || true

