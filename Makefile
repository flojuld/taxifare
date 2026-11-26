docker_build:
	docker build -t taxifare:api .

docker_run:
	docker run -p 8111:8000 taxifare:api
