FROM nginx:latest

RUN mkdir -p /etc/nginx/app/static/content

COPY /nginx_configuration/docker_conf/nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 9000
EXPOSE 8000

WORKDIR /etc/nginx
CMD ["nginx", "-g", "daemon off;"]