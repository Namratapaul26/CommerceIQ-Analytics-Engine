-- FOREIGN KEYS
----------------------------------------------------------
-- ORDERS → CUSTOMERS
----------------------------------------------------------

ALTER TABLE raw.orders
ADD CONSTRAINT fk_orders_customer
FOREIGN KEY (customer_id)
REFERENCES raw.customers(customer_id);

----------------------------------------------------------
-- ORDER ITEMS → ORDERS
----------------------------------------------------------

ALTER TABLE raw.order_items
ADD CONSTRAINT fk_order_items_orders
FOREIGN KEY (order_id)
REFERENCES raw.orders(order_id);

----------------------------------------------------------
-- ORDER ITEMS → PRODUCTS
----------------------------------------------------------

ALTER TABLE raw.order_items
ADD CONSTRAINT fk_order_items_products
FOREIGN KEY (product_id)
REFERENCES raw.products(product_id);

----------------------------------------------------------
-- ORDER ITEMS → SELLERS
----------------------------------------------------------

ALTER TABLE raw.order_items
ADD CONSTRAINT fk_order_items_sellers
FOREIGN KEY (seller_id)
REFERENCES raw.sellers(seller_id);

----------------------------------------------------------
-- PAYMENTS → ORDERS
----------------------------------------------------------

ALTER TABLE raw.order_payments
ADD CONSTRAINT fk_payments_orders
FOREIGN KEY (order_id)
REFERENCES raw.orders(order_id);

----------------------------------------------------------
-- REVIEWS → ORDERS
----------------------------------------------------------

ALTER TABLE raw.order_reviews
ADD CONSTRAINT fk_reviews_orders
FOREIGN KEY (order_id)
REFERENCES raw.orders(order_id);

----------------------------------------------------------
-- PRODUCTS → PRODUCT CATEGORY
----------------------------------------------------------

ALTER TABLE raw.products
ADD CONSTRAINT fk_products_category
FOREIGN KEY (product_category_name)
REFERENCES raw.product_category_translation(product_category_name);




----------------------------------------------------------
-- CUSTOMERS
----------------------------------------------------------

CREATE INDEX idx_customer_city
ON raw.customers(customer_city);

CREATE INDEX idx_customer_state
ON raw.customers(customer_state);

CREATE INDEX idx_customer_segment
ON raw.customers(customer_segment);

----------------------------------------------------------
-- ORDERS
----------------------------------------------------------

CREATE INDEX idx_orders_customer
ON raw.orders(customer_id);

CREATE INDEX idx_orders_purchase
ON raw.orders(order_purchase_timestamp);

CREATE INDEX idx_orders_status
ON raw.orders(order_status);

----------------------------------------------------------
-- ORDER ITEMS
----------------------------------------------------------

CREATE INDEX idx_items_product
ON raw.order_items(product_id);

CREATE INDEX idx_items_seller
ON raw.order_items(seller_id);

----------------------------------------------------------
-- PRODUCTS
----------------------------------------------------------

CREATE INDEX idx_products_category
ON raw.products(product_category_name);

CREATE INDEX idx_products_brand
ON raw.products(brand);

----------------------------------------------------------
-- SELLERS
----------------------------------------------------------

CREATE INDEX idx_seller_city
ON raw.sellers(seller_city);

CREATE INDEX idx_seller_rating
ON raw.sellers(seller_rating);

----------------------------------------------------------
-- GEOLOCATION
----------------------------------------------------------

CREATE INDEX idx_geo_city
ON raw.geolocation(city);

CREATE INDEX idx_geo_pincode
ON raw.geolocation(pincode);


----------------------------------------------------------
-- REVIEWS
----------------------------------------------------------

ALTER TABLE raw.order_reviews
ADD CONSTRAINT chk_review_score
CHECK (review_score BETWEEN 1 AND 5);

----------------------------------------------------------
-- PRODUCTS
----------------------------------------------------------

ALTER TABLE raw.products
ADD CONSTRAINT chk_product_weight
CHECK (product_weight_g >= 0);

----------------------------------------------------------
-- PAYMENTS
----------------------------------------------------------

ALTER TABLE raw.order_payments
ADD CONSTRAINT chk_payment_value
CHECK (payment_value >= 0);

----------------------------------------------------------
-- ORDER ITEMS
----------------------------------------------------------

ALTER TABLE raw.order_items
ADD CONSTRAINT chk_selling_price
CHECK (selling_price >= 0);