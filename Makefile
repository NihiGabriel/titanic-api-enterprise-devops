dev:
	./restart.sh

prod:
	docker-compose -f docker/docker-compose.prod.yml up -d --build

down:
	docker-compose -f docker/docker-compose.dev.yml down
.PHONY: dev clean k8s-logs
clean:
	kind delete cluster --name titanic-api

k8s-logs:
	kubectl logs -l app=titanic-api -f
