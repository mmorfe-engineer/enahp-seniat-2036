# Auditoría de las series económicas

El atlas publica las 18 series suministradas. La conciliación local coteja las 304 observaciones con el texto integral de *Venezuela Renace*, noviembre de 2026. El resultado fue de 304 coincidencias después de aplicar la convención de signo que el kit documenta para las importaciones.

## Procedencia y clasificación

| Tabla del Plan | Página impresa | Contenido en el atlas | Cobertura | Series | Observaciones |
| --- | ---: | --- | --- | ---: | ---: |
| 27 | 92 | PIB nominal, PIB real no hidrocarburífero e inflación IPC al cierre | 2019–2036 | 3 | 54 |
| 28 | 93 | Ingresos distintos de hidrocarburos, IVA, ISLR, aranceles, otros ingresos y saldo primario del sector público, en miles de millones de USD equivalentes | 2021–2036 | 6 | 96 |
| 29 | 94 | Ingresos distintos de hidrocarburos, IVA, ISLR y aranceles, como porcentajes del PIB | 2021–2036 | 4 | 64 |
| 30 | 95 | Exportaciones e importaciones de bienes, sus componentes no hidrocarburíferos e inversión extranjera directa neta, en miles de millones de USD | 2019–2036 | 5 | 90 |

Los encabezados de las cuatro tablas identifican los años hasta 2024 como históricos, 2025 como estimación y 2026–2036 como proyecciones. El segundo nivel del encabezado deja vacía la celda del año 2025. El rótulo «Est. 2025» del primer nivel resuelve su fecha y naturaleza. El conjunto contiene 88 valores históricos, 18 estimaciones y 198 proyecciones.

## Controles y decisiones

1. El localizador de cada serie contiene número de tabla, folio impreso, rótulo del renglón y número de línea del TXT. Se comprueba que el renglón del inventario de extracción coincide literalmente con esa línea, que la cabecera precedente es la tabla correcta y que el siguiente folio impreso corresponde a la página declarada.
2. La lectura de celdas elimina los delimitadores y el formato Markdown. El cotejo usa números decimales. Se conservan las unidades originales, el índice con base 2012 y el porcentaje del PIB como denominador fiscal.
3. En la tabla 30 los débitos de importación se imprimen entre paréntesis. La base R2 presenta su magnitud positiva en 36 observaciones repartidas entre importaciones totales e importaciones no hidrocarburíferas. El atlas permite consultar el signo original junto a la gráfica. El saldo primario y la IED conservan sus valores negativos. Las 268 demás observaciones corresponden a transcripción directa.
4. El campo «Otros» pertenece al agregado de ingresos distintos de hidrocarburos. Las dos filas denominadas «No hidrocarburos» de la tabla 30 se identifican por su posición bajo exportaciones o importaciones. La celda de unidad del IPC de fin de período está vacía en el texto, pero cada valor de esa fila lleva el símbolo de porcentaje.
5. El atlas calcula la diferencia entre dos extremos mediante sustracción, en la unidad del indicador. Las diferencias entre porcentajes se expresan en puntos porcentuales y las de índices en puntos de índice. Seleccionar un solo año presenta únicamente su valor. La figura usa escala lineal, con cero de referencia, y distingue los tres estados por su forma y por el estilo del trazo.
6. Esta auditoría establece correspondencia con la edición suministrada. La evaluación independiente de los supuestos económicos de las proyecciones quedaría fuera del corpus autorizado.

## Reproducir

Desde la raíz del repositorio:

```sh
python3 tests/test_datos.py
```

La prueba local encuentra el directorio de contexto hermano por defecto. Para comprobar otra ubicación, ejecute:

```sh
ENAHP_CONTEXT=/ruta/al/contexto python3 tests/test_datos.py
```

Sin el directorio de contexto, CI verifica los hashes públicos y la correspondencia entre CSV y JSON, e identifica la prueba privada como omitida. Definir explícitamente una ruta incorrecta produce un error.

| Archivo verificado | SHA-256 |
| --- | --- |
| CSV público del kit | `5877a2e8046b87c55903f34e181833d274cee2d5deecac26d8ecea66a7e84338` |
| JSON público del kit | `085acae894a796a6453b39238861f7040a2e51f39ffe05f65d10913bd580f109` |
| Texto integral del Plan, custodia privada | `f6603bb81cc0de0e62fa312fb0bb6ed93db22159c05eb9201c801b6dad887b78` |

## Formatos y acceso

[El CSV completo](../site/datos/series.csv) contiene un registro por serie y año. Expone el valor, la unidad, la naturaleza, la procedencia y la transformación. [El JSON completo](../site/datos/series.json) conserva el formato original del kit. Cada entrada incluye la lista ordenada de pares año–valor y los metadatos de serie. Ambos archivos conservan los bytes conciliados de la base R2.

[El explorador](../site/datos.html) produce descargas filtradas en CSV y JSON con los mismos campos por observación. Admite el enlace relativo `datos.html?serie=imports&desde=2024&hasta=2026`. El enlace «Consultar fila y signo original» presenta para esa selección los valores con signo y la localización del renglón en el documento de control. La fuente íntegra permanece en custodia privada.

La prueba de navegador recorre todos los indicadores, compara valores positivos y negativos, comprueba rangos de un año, prueba el teclado y verifica el contenido de las cuatro descargas.
