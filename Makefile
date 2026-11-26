docker_build:
	docker build -t ${IMAGE_DOCKER_NAME} .

docker_run:
	docker run -p 8111:8000 ${IMAGE_DOCKER_NAME}
