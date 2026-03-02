CREATE TABLE new_categories (
    category_id   NUMBER PRIMARY KEY,
    category_name VARCHAR2(100) NOT NULL
);

CREATE TABLE new_product_information (
    product_id          NUMBER PRIMARY KEY,
    product_name        VARCHAR2(200) NOT NULL,
    product_description VARCHAR2(1000),
    category_id         NUMBER,
    list_price          NUMBER(10, 2),
    min_price           NUMBER(10, 2),
    CONSTRAINT fk_product_category FOREIGN KEY (category_id)
        REFERENCES new_categories(category_id)
);

CREATE TABLE new_warehouses (
    warehouse_id   NUMBER PRIMARY KEY,
    warehouse_name VARCHAR2(100) NOT NULL,
    location       VARCHAR2(200)
);

CREATE TABLE new_inventories (
    product_id   NUMBER,
    warehouse_id NUMBER,
    quantity     NUMBER DEFAULT 0,
    CONSTRAINT pk_inventories PRIMARY KEY (product_id, warehouse_id),
    CONSTRAINT fk_inv_product   FOREIGN KEY (product_id)   REFERENCES new_product_information(product_id),
    CONSTRAINT fk_inv_warehouse FOREIGN KEY (warehouse_id) REFERENCES new_warehouses(warehouse_id)
);