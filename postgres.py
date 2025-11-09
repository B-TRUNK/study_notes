"""
Syetem-Configurations
---------------------
Check actual service name
-------------------------
sudo systemctl list-units --type=service | grep postgresql

*you should see something like:
-------------------------------
postgresql@16-main.service

sudo systemctl start postgresql@16-main
sudo systemctl status postgresql@16-main

Check if PostgreSQL cluster exists
----------------------------------
sudo -u postgres psql

**if no database found:
-----------------------
sudo pg_createcluster 16 main --start

Verify the binary location
--------------------------
which postgres

on ububtu:
----------
sudo apt install postgresql postgresql-contrib

sudo systemctl enable postgresql
sudo systemctl start postgresql
sudo systemctl status postgresql
****************************************************************
sudo systemctl start postgresql@16-main

Active: active (running)
CGroup: /system.slice/system-postgresql.slice/postgresql@16-main.service
             ├─1833 /usr/lib/postgresql/16/bin/postgres -D /var/lib/postgresql/1>
             ├─1874 "postgres: 16/main: checkpointer "
             ├─1875 "postgres: 16/main: background writer "
             ├─1986 "postgres: 16/main: walwriter "
             ├─1987 "postgres: 16/main: autovacuum launcher "
             └─1988 "postgres: 16/main: logical replication launcher "

pstree -p 1833 (background-processes)
postgres(1833)─┬─postgres(1874)
               ├─postgres(1875)
               ├─postgres(1986)
               ├─postgres(1987)
               └─postgres(1988)

****************************************************************



=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/


postgres :
	- is MVCC (multi version concurrency control)
	- granular access controls
	- asyncronous replication
	- hot backups. write ahead logging





"""
