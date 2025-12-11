# Instructions
1. pip install uv
2. uv init
3. Navigate to the folder where your project is located and create a Dockerfile
4. Populate dockerfile as portrayed in this example
5. In the terminal go to the path where your dockerfile is located and run: 
```console
docker build -t "your image name" . (this will build my IMAGE) 
```

6. Now, let us run the container by typing:
```console
docker run --name your_container_name your_image_name
```

You can run interactive containers by typing: 
```console
docker run -it --name your_container_name your_image_name /bin/sh
```

To get images list is: 
```console
docker image ls
```
To remove image is docker rmi your_image_id

7. To expose a port when running a container use
```console
docker run -p local_port:container_port --name your_container your_image
```

## Networks

1. Before creating a container you need to create a network for it
```console
docker network create your_network_name
```

For attaching the network to a docker run you should apply this:
```console
docker run -dp 3307:3306 --name mysql_isra_container --network your_network_name your_image_name
```


When running a container including network the structure is as follows:

```console
docker run -dp 5000:5000 --name your_container_name --network your_network_name your_image_name

```
