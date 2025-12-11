FROM mysql:8.0

#Set environment variables for mysql
ENV MYSQL_ROOT_PASSWORD=demopassword
ENV MYSQL_DATABASE=demodb

#copy initialization script to docker image
COPY init.sql /docker-entrypoint-initdb.d/

#Expose mysql port
EXPOSE 3307
