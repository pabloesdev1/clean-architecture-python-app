CREATE TYPE purchaseorderstatus AS ENUM (
    'PENDING',
    'APPROVED',
    'CANCELLED',
    'RECEIVED'
);

CREATE TYPE stockmovementtype AS ENUM (
    'RESTOCK'
);

CREATE TABLE IF NOT EXISTS  "public"."users" (
    "id" uuid NOT NULL PRIMARY KEY,
    "name" varchar(255) NOT NULL,
    "email" varchar(255) NOT NULL,
    "password_hash" varchar(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS  "public"."products" (
    "id" uuid NOT NULL PRIMARY KEY,
    "name" varchar(255) NOT NULL,
    "description" varchar,
    "price" numeric(10,2) NOT NULL,
    "category" varchar(100) NOT NULL,
    "reorder_level" integer NOT NULL,
    "available_quantity" integer NOT NULL,
    "reserved_quantity" integer NOT NULL,
    "created_at" timestamp NOT NULL,
    "updated_at" timestamp,
    "created_by_id" uuid,
    "updated_by_id" uuid
);

CREATE TABLE IF NOT EXISTS  "public"."stock_movements" (
    "id" uuid NOT NULL PRIMARY KEY,
    "product_id" uuid NOT NULL,
    "quantity" integer NOT NULL,
    "movement_type" stockmovementtype NOT NULL,
    "created_at" timestamp NOT NULL,
    "updated_at" timestamp,
    "created_by_id" uuid,
    "updated_by_id" uuid
);

CREATE TABLE IF NOT EXISTS "public"."purchase_orders" (
    "id" uuid NOT NULL PRIMARY KEY,
    "supplier_id" integer NOT NULL,
    "status" purchaseorderstatus NOT NULL,
    "created_at" timestamp NOT NULL,
    "updated_at" timestamp,
    "created_by_id" uuid,
    "updated_by_id" uuid
);

CREATE TABLE IF NOT EXISTS "public"."purchase_order_lines" (
    "id" uuid NOT NULL PRIMARY KEY,
    "purchase_order_id" uuid NOT NULL,
    "product_id" uuid NOT NULL,
    "quantity" integer NOT NULL,
    "unit_price" numeric(10,2) NOT NULL,
    "created_at" timestamp NOT NULL,
    "updated_at" timestamp,
    "created_by_id" uuid,
    "updated_by_id" uuid
);

INSERT INTO "users" ("id", "name", "email", "password_hash") VALUES
('7f366f92-8379-45c9-bf5e-8507026bbf12', 'Test', 'test@gmail.com', '$2b$12$TlsTm66GNSGnoj.4AYXjnuu7Digf.vqOXD17GZGV7s9ZxchHnR22O');

INSERT INTO "products" ("id", "name", "description", "price", "category", "reorder_level", "available_quantity", "reserved_quantity", "created_at", "updated_at", "created_by_id", "updated_by_id") VALUES
('4192c9e9-a206-47c5-bbc5-d6ad8d99b7e6',	'Product 1',	'producto de prueba',	200.00,	'Sin Categoria',	20,	150,	0,	'2026-08-07 06:53:09.359497',	NULL,	NULL,	NULL);

INSERT INTO "products" ("id", "name", "description", "price", "category", "reorder_level", "available_quantity", "reserved_quantity", "created_at", "updated_at", "created_by_id", "updated_by_id") VALUES
('4292c9e9-a206-47c5-bbc5-d6ad8d99b7e6',	'Product 2',	'producto de prueba',	150.00,	'Sin Categoria',	10,	300,	0,	'2026-08-07 06:53:09.359497',	NULL,	NULL,	NULL);

INSERT INTO "products" ("id", "name", "description", "price", "category", "reorder_level", "available_quantity", "reserved_quantity", "created_at", "updated_at", "created_by_id", "updated_by_id") VALUES
('4392c9e9-a206-47c5-bbc5-d6ad8d99b7e6',	'Product 3',	'producto de prueba',	20.00,	'Sin Categoria',	20,	200,	0,	'2026-08-07 06:53:09.359497',	NULL,	NULL,	NULL);