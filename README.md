# CLI Inventory Tracker

This is cli application is build simple python main menu and test it with PostgreSQL !!

# Databse 

To initializae db and seed with data

```
psql -U postgres -h localhost -f init.sql
psql -U postgres -d inventory -c "\copy products(name, quantity) FROM 'products.csv' CSV HEADER"
```