# Pull base image for python (images can be found on dockerhub)
FROM python:3.8-slim 

#Set working directory in our image
WORKDIR /app

# Copy the current directory contents at /app in the image
COPY . /app

#Run the app (this will run when the container is initialized)
CMD [ "python", "app.py" ]