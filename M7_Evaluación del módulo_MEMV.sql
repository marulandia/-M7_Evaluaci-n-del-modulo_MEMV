USE producto;

SELECT *
FROM productos_producto;

SELECT p.*
FROM productos_producto p
JOIN productos_categoria c
    ON p.categoria_id = c.id
WHERE c.nombre = 'Electrónica';

SELECT p.*
FROM productos_producto p
JOIN productos_producto_etiquetas pe
    ON p.id = pe.producto_id
JOIN productos_etiqueta e
    ON pe.etiqueta_id = e.id
WHERE e.nombre = 'Smart';

SELECT *
FROM productos_producto
ORDER BY precio ASC;

SELECT COUNT(*) AS total_productos
FROM productos_producto p
JOIN productos_categoria c
    ON p.categoria_id = c.id
WHERE c.nombre = 'Deportes';

