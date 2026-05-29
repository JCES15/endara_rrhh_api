# Acceder a la consola de PostgreSQL
sudo -u postgres psql          # Linux / macOS
# En Windows: abrir pgAdmin o usar la consola psql desde el menú de inicio

# Dentro de la consola psql
CREATE USER endara_rrhh_user WITH PASSWORD 'endara_rrhh_pass';
CREATE DATABASE endara_rrhh_db OWNER endara_rrhh_user;
GRANT ALL PRIVILEGES ON DATABASE endara_rrhh_db TO endara_rrhh_user;
\q


