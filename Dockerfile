# A imagem do site (nicska.app). A site/ já vem gerada por gerar.py: o deploy não tem build.
FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY seguranca.conf /etc/nginx/seguranca.conf
COPY site/ /usr/share/nginx/html/
EXPOSE 80
