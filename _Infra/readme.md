# Список базовых собственных образов

Установка
```shell
 sudo docker build -f python.Dockerfile -t api_2025:1.0 . 
 sudo docker build -f proxy.Dockerfile -t proxy_2025:1.0 . 
```

Проверка
```shell
sudo docker images
REPOSITORY                  TAG           IMAGE ID       CREATED          SIZE
proxy_2025                  1.0           09cbe322535c   5 seconds ago    152MB
api_2025                    1.0           d6ea51d7149d   33 seconds ago   48.9MB
```
