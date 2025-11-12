# ДЗ Kubernetes

## Требования

- `Docker`
- `kubectl` (утилита для управления kubernetes)
- `minikube` для локального запуска

## Сборка образов

### Запуск Minikube
minikube start

### Установка Docker env для Minikube
eval $(minikube docker-env)

### Сбор образов
docker build -t backend:latest ./backend <br>
docker build -t frontend:latest ./frontend

### Проверка наличия образов
docker images | grep -E "backend|frontend"

### Деплой приложения в kubernetes
kubectl apply -f k8s/

### Проверка
kubectl get pods

### Получаем порт и открываем URL в браузере
minikube service frontend --url

### Очистка и остановка
kubectl delete -f k8s/ <br>
minikube stop
