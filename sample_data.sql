-- Categories
INSERT INTO new_categories VALUES (1,  'Laptops');
INSERT INTO new_categories VALUES (2,  'Monitors');
INSERT INTO new_categories VALUES (3,  'Keyboards');
INSERT INTO new_categories VALUES (4,  'Mouses and Mouse Pads');
INSERT INTO new_categories VALUES (5,  'CPUs');
INSERT INTO new_categories VALUES (6,  'Hard Disks');
INSERT INTO new_categories VALUES (7,  'Memories');
INSERT INTO new_categories VALUES (8,  'Mobile Phones');
INSERT INTO new_categories VALUES (9,  'Printers');
INSERT INTO new_categories VALUES (10, 'Cables');

-- Warehouses
INSERT INTO new_warehouses VALUES (1, 'Main Warehouse',  'New York, USA');
INSERT INTO new_warehouses VALUES (2, 'West Coast Hub',  'Los Angeles, USA');
INSERT INTO new_warehouses VALUES (3, 'EU Distribution', 'Amsterdam, Netherlands');

-- Products
INSERT INTO new_product_information VALUES (101, 'ProBook Laptop 15',       'High-performance 15-inch laptop with Intel i7, 16GB RAM, 512GB SSD',    1, 1299.99, 1099.99);
INSERT INTO new_product_information VALUES (102, 'UltraSlim Laptop 13',     'Lightweight 13-inch laptop, Intel i5, 8GB RAM, 256GB SSD',              1,  899.99,  749.99);
INSERT INTO new_product_information VALUES (103, 'WorkStation Laptop 17',   '17-inch laptop for professionals, Intel i9, 32GB RAM, 1TB SSD',          1, 2199.99, 1899.99);
INSERT INTO new_product_information VALUES (201, '27" 4K Monitor',          '27-inch UHD IPS display, 144Hz refresh rate, HDR support',              2,  599.99,  499.99);
INSERT INTO new_product_information VALUES (202, '24" FHD Monitor',         '24-inch Full HD monitor, 75Hz, eye-care technology',                    2,  249.99,  199.99);
INSERT INTO new_product_information VALUES (301, 'Mechanical Keyboard Pro', 'Full-size mechanical keyboard with RGB backlighting, Cherry MX switches',3,  129.99,   99.99);
INSERT INTO new_product_information VALUES (302, 'Wireless Slim Keyboard',  'Compact wireless keyboard, Bluetooth 5.0, 12-month battery life',        3,   59.99,   44.99);
INSERT INTO new_product_information VALUES (401, 'Ergonomic Mouse',         'Wireless ergonomic mouse, 2400 DPI, 6 programmable buttons',            4,   49.99,   39.99);
INSERT INTO new_product_information VALUES (402, 'Gaming Mouse Pad XL',     'Extended mouse pad 900x400mm, non-slip rubber base',                    4,   29.99,   22.99);
INSERT INTO new_product_information VALUES (501, 'Intel Core i7 Processor', 'Intel Core i7-13700K, 16 cores, 5.4GHz boost, LGA1700 socket',          5,  419.99,  369.99);
INSERT INTO new_product_information VALUES (601, '1TB SSD Hard Disk',       'Samsung 1TB NVMe SSD, PCIe 4.0, 7000MB/s read speed',                  6,  109.99,   89.99);
INSERT INTO new_product_information VALUES (602, '2TB HDD',                 'Seagate 2TB 7200RPM SATA hard drive',                                   6,   69.99,   54.99);
INSERT INTO new_product_information VALUES (701, '16GB DDR5 RAM',           'Corsair 16GB DDR5-5200 CL38 desktop memory module',                     7,   79.99,   64.99);
INSERT INTO new_product_information VALUES (801, 'SmartPhone X12',          '6.7-inch AMOLED, 256GB, 108MP camera, 5G enabled',                      8,  999.99,  849.99);
INSERT INTO new_product_information VALUES (901, 'LaserJet Printer Pro',    'Monochrome laser printer, 40ppm, duplex printing, WiFi',                 9,  329.99,  279.99);
INSERT INTO new_product_information VALUES (1001,'USB-C 2m Cable',          'Braided USB-C to USB-C cable, 100W fast charging, 2 meters',            10,   19.99,   14.99);

-- Inventories
INSERT INTO new_inventories VALUES (101,  1, 25);
INSERT INTO new_inventories VALUES (101,  2, 10);
INSERT INTO new_inventories VALUES (102,  1, 40);
INSERT INTO new_inventories VALUES (102,  3, 15);
INSERT INTO new_inventories VALUES (103,  1,  8);
INSERT INTO new_inventories VALUES (201,  1, 30);
INSERT INTO new_inventories VALUES (201,  2, 20);
INSERT INTO new_inventories VALUES (202,  1, 55);
INSERT INTO new_inventories VALUES (202,  3, 25);
INSERT INTO new_inventories VALUES (301,  1, 60);
INSERT INTO new_inventories VALUES (302,  1, 45);
INSERT INTO new_inventories VALUES (302,  2, 30);
INSERT INTO new_inventories VALUES (401,  1, 80);
INSERT INTO new_inventories VALUES (402,  1, 70);
INSERT INTO new_inventories VALUES (501,  1, 20);
INSERT INTO new_inventories VALUES (601,  1, 90);
INSERT INTO new_inventories VALUES (601,  2, 50);
INSERT INTO new_inventories VALUES (602,  1,120);
INSERT INTO new_inventories VALUES (701,  1,100);
INSERT INTO new_inventories VALUES (701,  3, 40);
INSERT INTO new_inventories VALUES (801,  1, 35);
INSERT INTO new_inventories VALUES (801,  2, 18);
INSERT INTO new_inventories VALUES (901,  1, 22);
INSERT INTO new_inventories VALUES (1001, 1,200);
INSERT INTO new_inventories VALUES (1001, 3, 80);

COMMIT;