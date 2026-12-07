"""Enriquece editorial/capitulos.json con tablas comparativas, conclusiones parciales,
referencias estructuradas, mapa completo de las 19 figuras y citas literales comprobadas.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAP_FILE = ROOT / "editorial/capitulos.json"
TRANSCRIPT = ROOT.parent / "enahp-seniat-2036-context/02_FUENTES_PRIVADAS/transcripcion_maniglia.md"

caps = json.loads(CAP_FILE.read_text(encoding="utf-8"))

ENRICHMENTS = {
    0: {  # Cap 01
        "figuras": [1],
        "graficas": ["non_oil_pct", "non_oil_usd"],
        "tabla_comparativa": {
            "id": "Tabla 1.1",
            "titulo": "Horizonte fiscal no hidrocarburífero del Gobierno central (2021–2036)",
            "headers": ["Indicador", "Unidad", "2021 (Hist.)", "2024 (Hist.)", "2025 (Est.)", "2031 (Proy.)", "2036 (Proy.)"],
            "rows": [
                ["Ingresos no hidrocarburíferos", "% del PIB", "6,1 %", "10,7 %", "11,1 %", "15,2 %", "15,4 %"],
                ["Ingresos no hidrocarburíferos", "USD MMM eq.", "2,2", "8,9", "10,9", "30,5", "44,7"],
                ["PIB nominal", "USD MMM", "36,4", "83,5", "98,1", "200,9", "290,6"],
                ["PIB real no hidrocarburífero", "Índice (2012=100)", "25,6", "32,5", "34,7", "48,9", "63,0"],
            ],
            "nota": "Elaboración académica a partir del Plan Venezuela Renace (nov. 2026), tablas 27, 28 y 29, pp. 92–94. Naturaleza: datos históricos (2021–2024), estimación oficial (2025) y proyecciones oficiales (2031 y 2036). El agregado no hidrocarburífero corresponde al Gobierno central y no equivale exclusivamente a la recaudación del SENIAT."
        },
        "conclusiones": [
            "La entrevista del superintendente se comprende dentro de una arquitectura de cuatro niveles —Ejecutivo Nacional, Plan Venezuela Renace, gestión del SENIAT y lectura académica de la ENAHP–IUT— sin mezclar atribuciones ni jerarquías de evidencia.",
            "El Plan proyecta un incremento de 4,3 puntos porcentuales del PIB en los ingresos distintos de hidrocarburos entre 2025 (11,1 % estimado) y 2036 (15,4 % proyectado), lo que exige distinguir el desempeño económico agregado del alcance específico de la administración tributaria."
        ],
        "referencias": [
            "Entrevista al Ing. Román Maniglia, Noticias Venevisión, 02/12/2026, 00:00–00:42 y 24:35 (duración total 24:58).",
            "Plan Venezuela Renace, noviembre de 2026: párrs. 55 y 61 (pp. 25 y 27); políticas 1.8, 2.2 y 2.3; tablas 27, 28 y 29 (pp. 92–94).",
            "Orientación presidencial ante Consecomercio, 27/11/2026 (paráfrasis suministrada en el corpus)."
        ]
    },
    1: {  # Cap 02
        "figuras": [2, 3, 4],
        "graficas": ["enfoque4_digital"],
        "citas": [
            ["00:41", "la modernización, la digitalización y la automatización de todos los procesos tributarios de Venezuela", "Definición de MODA"],
            ["01:50", "Fiscalización no es igual a multar.", "Finalidad del cruce"],
            ["01:50", "Queremos crecer en recaudación a base de crecimiento económico", "Orientación recaudatoria"]
        ],
        "tabla_comparativa": {
            "id": "Tabla 2.1",
            "titulo": "Indicadores de bancarización y pagos digitales reportados en el Enfoque 4 (2025)",
            "headers": ["Indicador", "Valor reportado", "Universo / Denominador", "Estatus y cautela metodológica"],
            "rows": [
                ["Tasa de bancarización", "95 %", "Población / acceso bancario al cierre de 2025 (incluye billeteras y Patria)", "Mide acceso, no volumen de ventas gravadas."],
                ["Transacciones bancarias digitales", "98 %", "Total de transacciones bancarias en 2025", "Universo bancario; no equivale al total de la economía."],
                ["Operaciones de pago en efectivo", "11 %", "Total de operaciones de pago (en Bs y USD)", "Denominador distinto al 98 % bancario; no deben sumarse ni restarse."]
            ],
            "nota": "Elaboración académica a partir del Plan Venezuela Renace (nov. 2026), Enfoque 4, p. 27, líneas 691–693. Naturaleza: cifras reportadas en el documento oficial. La integración banca–SENIAT se describe como protocolo propuesto, no como despliegue técnico concluido."
        },
        "conclusiones": [
            "MODA articula tres operaciones administrativas diferenciadas —modernizar el trámite, digitalizar el soporte y automatizar cruces— cuya eficacia exige evitar la simple réplica digital de trámites redundantes.",
            "Aunque la digitalización de pagos (98 % en el sistema bancario) genera una huella rastreable, un abono financiero no constituye automáticamente una venta gravada: el contraste exige criterio tributario y soporte documental."
        ],
        "referencias": [
            "Entrevista al Ing. Román Maniglia, Noticias Venevisión, 02/12/2026, turnos 00:41, 01:22 y 01:50 (capítulo 00:42–03:18).",
            "Plan Venezuela Renace, noviembre de 2026: política 2.3 (párr. 61, p. 27) y Enfoque 4 (pp. 27–28, Providencia SNAT/2024/000121).",
            "Síntesis presidencial sobre simplificación y automatización, 16/08/2026 (paráfrasis suministrada)."
        ]
    },
    2: {  # Cap 03
        "figuras": [5, 16, 6],
        "graficas": ["vat_pct,income_pct,tariff_pct", "fiscal_comp_usd", "non_oil_real"],
        "tabla_comparativa": {
            "id": "Tabla 3.1",
            "titulo": "Composición proyectada de los ingresos distintos de hidrocarburos (2025 E vs. 2036 P)",
            "headers": ["Partida fiscal (Gobierno central)", "2025 E (% PIB)", "2036 P (% PIB)", "Dif. (pp)", "2025 E (USD MMM eq.)", "2036 P (USD MMM eq.)"],
            "rows": [
                ["IVA", "4,0 %", "6,5 %", "+2,5 pp", "3,9", "18,9"],
                ["Impuesto sobre la renta (ISLR)", "1,8 %", "3,2 %", "+1,4 pp", "1,7", "9,4"],
                ["Aranceles de importación", "2,1 %", "3,6 %", "+1,5 pp", "2,1", "10,5"],
                ["Otros ingresos no hidrocarburíferos", "3,2 %*", "2,1 %*", "-1,1 pp", "3,2", "6,0"],
                ["Total ingresos distintos de hidrocarburos", "11,1 %", "15,4 %", "+4,3 pp", "10,9", "44,7"]
            ],
            "nota": "Elaboración académica a partir del Plan Venezuela Renace (nov. 2026), tablas 28 y 29, pp. 93–94. *La partida «Otros» figura en Tabla 29 (línea 2516) como complemento del agregado no hidrocarburífero. Naturaleza: estimación oficial (2025) y proyección oficial (2036). Las proporciones del PIB no son alícuotas legales."
        },
        "conclusiones": [
            "La reducción de costos fijos de entrada (renovación del RIF, obligatoriedad y homologación de máquinas fiscales) alivia proporcionalmente más a pequeños comercios, incluso antes de cualquier modificación de alícuotas.",
            "La revisión anunciada del COT, la Ley del IVA y la Ley del ISLR permanece en fase de consulta y discusión al 6 de diciembre de 2026: no existen tasas nuevas publicadas ni garantías mecánicas de efecto recaudatorio sin expansión real de la actividad."
        ],
        "referencias": [
            "Entrevista al Ing. Román Maniglia, Noticias Venevisión, 02/12/2026, turnos 03:14, 04:16 y 04:42 (capítulo 03:18–06:11).",
            "Plan Venezuela Renace, noviembre de 2026: párrs. 55 y 61, políticas 1.8 y 2.2 (pp. 25 y 27); tablas 27, 28 y 29 (pp. 92–94).",
            "Síntesis presidenciales de Fedecámaras (08/10/2026) y Consecomercio (27/11/2026), paráfrasis suministradas."
        ]
    },
    3: {  # Cap 04
        "figuras": [7],
        "graficas": [],
        "tabla_comparativa": {
            "id": "Tabla 4.1",
            "titulo": "Alternativas de facturación y acceso digital descritas en la entrevista",
            "headers": ["Modalidad", "Estatus en la entrevista", "Costo / condición de uso", "Límite operativo señalado"],
            "rows": [
                ["SENIAT App", "Anunciada tras salida de las leyes (07:17, 09:03)", "Gratuita y opcional; incluye RIF, información y facturación", "Modo offline atiende falta de red, no ausencia total de energía en equipos."],
                ["Imprenta digital", "Mencionada como opción vigente/en expansión (17:14, 22:01)", "Expectativa declarada de 80 % menos costo de facturación", "Expectativa no auditada; depende del volumen y tipo de comercio."],
                ["Sistemas administrativos propios", "Reconocidos como compatibles (07:17)", "Opcional para comercios con plataforma instalada", "Requiere adecuación a normativa de facturación digital vigente."],
                ["Máquina fiscal", "No suspendida; sin obligatoriedad ni multa (03:14, 22:01)", "Uso voluntario para quien ya posea el equipo", "Elimina sanción por no usarla; no elimina el deber de facturar."]
            ],
            "nota": "Elaboración académica a partir de las declaraciones del Ing. Román Maniglia (02/12/2026, turnos 03:14, 07:17, 09:03, 17:14 y 22:01). Naturaleza: anuncios operativos y análisis académico; el lanzamiento de SENIAT App no ha sido verificado en operación."
        },
        "conclusiones": [
            "El carácter gratuito y opcional anunciado para SENIAT App busca reducir la barrera de adopción en comercios pequeños sin desplazar sistemas administrativos preexistentes.",
            "Aunque la facturación sin conexión mitiga interrupciones de internet, la intermitencia eléctrica y el soporte técnico inicial continúan condicionando el uso efectivo en el territorio."
        ],
        "referencias": [
            "Entrevista al Ing. Román Maniglia, Noticias Venevisión, 02/12/2026, turnos 06:11, 07:17, 09:00 y 09:03.",
            "Plan Venezuela Renace, noviembre de 2026: políticas 1.8, 1.10 y 2.3 (párrs. 55–56 y 61, pp. 25 y 27).",
            "Síntesis presidencial sobre automatización y reducción de trámites, 16/08/2026 (paráfrasis suministrada)."
        ]
    },
    4: {  # Cap 05
        "figuras": [8],
        "graficas": [],
        "tabla_comparativa": {
            "id": "Tabla 5.1",
            "titulo": "Dimensiones territoriales de la armonización tributaria",
            "headers": ["Nivel territorial", "Actores citados", "Planteamiento en el corpus", "Requisito para evaluación empírica"],
            "rows": [
                ["Nacional", "Ejecutivo Nacional y SENIAT", "Reforma anunciada de COT, IVA e ISLR y rebaja de cargas (04:42, 09:57).", "Publicación de textos legales y reglas de aplicación."],
                ["Estadal", "Gobernaciones", "Convocatoria a mesa de concertación mencionada en 09:57.", "Inventario de tasas, timbres y competencias estadales."],
                ["Municipal", "Alcaldías", "Inquietud de la audiencia por tributos altos y liquidaciones anuales (09:28).", "Comparación por base imponible, actividad y calendario por municipio."]
            ],
            "nota": "Elaboración académica a partir de la entrevista al Ing. Román Maniglia (02/12/2026, 09:28–11:05), Plan Venezuela Renace (política 2.2, p. 27) y síntesis de Fedecámaras (08/10/2026). Naturaleza: orientación de concertación anunciada; no existen series municipales en el corpus."
        },
        "conclusiones": [
            "Para el contribuyente formal, la presión efectiva resulta de la concurrencia de obligaciones nacionales, estadales y municipales, por lo que una reforma nacional requiere coordinación intergubernamental para aliviar la carga total.",
            "La expresión «empezar de cero» en 11:05 alude a abrir libros claros y construir cultura tributaria en 2027, sin anunciar amnistías, condonaciones ni un tabulador municipal aprobado."
        ],
        "referencias": [
            "Entrevista al Ing. Román Maniglia, Noticias Venevisión, 02/12/2026, turnos 09:28, 09:57, 11:00 y 11:05.",
            "Plan Venezuela Renace, noviembre de 2026: política 2.2 (párr. 61, p. 27).",
            "Síntesis presidenciales ante Fedecámaras (08/10/2026) y Consecomercio (27/11/2026), paráfrasis suministradas."
        ]
    },
    5: {  # Cap 06
        "figuras": [17],
        "graficas": ["inflation"],
        "tabla_comparativa": {
            "id": "Tabla 6.1",
            "titulo": "Trayectoria de inflación anual de cierre (Tabla 27) y delimitación monetaria",
            "headers": ["Período", "2019", "2022", "2024", "2025 (Est.)", "2026 (Proy.)", "2027 (Proy.)", "2028 (Proy.)", "2031–2036 (Proy.)"],
            "rows": [
                ["Inflación IPC (fin de período)", "9.585 %", "234 %", "48 %", "475 %", "309 %", "72 %", "32 %", "24 %"]
            ],
            "nota": "Elaboración académica a partir del Plan Venezuela Renace (nov. 2026), tabla 27, p. 92, línea 2443. Naturaleza: datos históricos (2019–2024), estimación oficial (2025) y proyecciones oficiales (2026–2036). Esta serie no mide la brecha cambiaria ni determina automáticamente el futuro valor de la Unidad Tributaria."
        },
        "conclusiones": [
            "Inflación, brecha cambiaria y Unidad Tributaria son tres variables conceptualmente distintas: mezclar una cifra puntual ambigua (3,7 % en 11:54) dentro de una serie anual de precios vulneraría el rigor estadístico.",
            "Si la trayectoria de desinflación proyectada en el Plan (de 475 % en 2025 E a 24 % desde 2031 P) llegara a materializarse, reduciría la erosión nominal de las escalas fiscales, pero el valor y la fórmula de la nueva Unidad Tributaria dependen del futuro COT."
        ],
        "referencias": [
            "Entrevista al Ing. Román Maniglia, Noticias Venevisión, 02/12/2026, turnos 11:21, 11:54, 12:53 y 12:54 (capítulo 11:28–13:29).",
            "Plan Venezuela Renace, noviembre de 2026: párr. 79 (p. 33) y tabla 27 (p. 92, línea 2443)."
        ]
    },
    6: {  # Cap 07
        "figuras": [10, 9, 18],
        "graficas": ["primary_usd"],
        "citas": [
            ["13:32", "no hace falta tener un fiscal dentro del comercio.", "Cambio del modo de actuación"],
            ["13:32", "el fiscal va a ser un fiscal que estará en el SENIAT, eh, asesorando, informando y ayudando al contribuyente.", "Función anunciada del fiscal asesor"],
            ["15:43", "la confianza se construye poco a poco con el tiempo.", "Cultura de pago y legitimidad"]
        ],
        "introduccion": "Una pregunta sobre recaudación desemboca en el núcleo institucional de esta investigación y del cierre del Programa Nacional de Formación (PNF) planteado por el Dr. Félix Naranjo Flores, Director General de la ENAHP–IUT. Concebido inicialmente hace aproximadamente tres meses con un fuerte componente de actuación de campo —perfil trabajado junto al profesor Miguel Ortiz—, el PNF debe situar ahora a sus participantes frente a la orientación anunciada por el Ing. Román Maniglia: un fiscal que asesora desde el SENIAT apoyado en interoperabilidad, bases de datos y atención institucional.",
        "tabla_comparativa": {
            "id": "Tabla 7.1",
            "titulo": "Contraste estructural: concepción inicial del PNF frente a la nueva orientación del fiscal asesor",
            "headers": ["Eje operativo", "Fiscal tributario de campo (diseño inicial PNF)", "Fiscal asesor desde el SENIAT (orientación anunciada)", "Implicación formativa ENAHP–IUT"],
            "rows": [
                ["Escenario principal", "Establecimientos comerciales y visitas presenciales.", "Sede institucional y canales digitales de atención (13:32).", "Entrenar atención remota/presencial estructurada."],
                ["Detección de alertas", "Verificación física directa de libros y deberes formales.", "Contraste de flujos financieros, banca, SAREN y declaraciones (01:50).", "Alfabetización de datos y conciliación contable-fiscal."],
                ["Manejo de diferencias", "Levantamiento en sitio y énfasis percibido como punitivo.", "Contacto, escucha, aclaración y acta sustitutiva; multa última opción (20:39, 20:52).", "Criterio profesional, comunicación clara y documentación probatoria."],
                ["Marco jurídico", "Potestades de fiscalización previstas en la ley.", "No se acredita derogación legal de facultades de control.", "Formación jurídica rigurosa y ética de reserva de datos."]
            ],
            "nota": "Elaboración académica de la ENAHP–IUT (Dr. Félix Naranjo Flores y Martin Morfe .°.) a partir de la entrevista al Ing. Román Maniglia (02/12/2026, 01:50, 13:32, 15:43 y 20:10–20:52) y los guiones de cierre del PNF. Naturaleza: orientación anunciada e interpretación académica."
        },
        "conclusiones": [
            "El protagonismo del fiscal asesor desde el SENIAT redefine el modo de actuación profesional —priorizando el cruce de información, la orientación y la rectificación asistida— sin eliminar jurídicamente las facultades de fiscalización.",
            "La mención de «1.400 millones» al cierre de noviembre (13:32) carece de especificación monetaria en la transcripción y por ello no se grafica; el saldo primario del sector público (Tabla 28) muestra la trayectoria macrofiscal agregada del Plan (déficit hasta 2030 y superávit desde 2031).",
            "Construir confianza y cultura de pago («pagar lo justo») exige coherencia en la atención institucional y transparencia presupuestaria verificable más allá de la explicación general del ingreso al Tesoro Nacional."
        ],
        "referencias": [
            "Entrevista al Ing. Román Maniglia, Noticias Venevisión, 02/12/2026, turnos 13:06, 13:32, 15:04 y 15:43 (capítulo 13:29–17:04).",
            "Plan Venezuela Renace, noviembre de 2026: política 2.3 (párr. 61, p. 27), Enfoque 4 (pp. 27–28) y tabla 28 (p. 93, línea 2490).",
            "Planteamiento institucional del Dr. Félix Naranjo Flores para el cierre del PNF (ENAHP–IUT) y referencia al perfil fiscal trabajado con el profesor Miguel Ortiz.",
            "Síntesis presidencial ante Consecomercio, 27/11/2026 (paráfrasis suministrada)."
        ]
    },
    7: {  # Cap 08
        "figuras": [11, 12],
        "graficas": [],
        "tabla_comparativa": {
            "id": "Tabla 8.1",
            "titulo": "Separación metodológica de los tres bloques del capítulo 08",
            "headers": ["Bloque temático", "Turno", "Magnitud o concepto anunciado", "Delimitación científica"],
            "rows": [
                ["Costos de facturación interna", "17:14", "Expectativa de 80 % menos costo vía imprenta digital; SENIAT App gratuita.", "Aplica a facturación comercial; no es rebaja tributaria ni costo aduanero."],
                ["Digitalización aduanera", "18:18", "Portal para 1T 2027: 90 % documentación digital, 10 % física al retiro.", "Proporción del soporte documental previsto; no mide tiempos portuarios."],
                ["Libros claros y discrepancias", "20:10–20:52", "Declarar ventas reales, acta sustitutiva ante errores y multa como última opción.", "Orientación de gestión; distinguir abonos no gravables antes de concluir omisión."]
            ],
            "nota": "Elaboración académica a partir de la entrevista al Ing. Román Maniglia (02/12/2026, 17:04–20:52) y Plan Venezuela Renace (políticas 1.9 y 2.3, pp. 25 y 27). Naturaleza: metas anunciadas y definiciones del entrevistado."
        },
        "conclusiones": [
            "El capítulo 08 reúne tres objetos analíticos distintos —costos de facturación comercial, digitalización documental aduanera (90 %/10 % para 1T 2027) y conciliación de «libros claros»— que requieren indicadores y expedientes docentes separados.",
            "La eliminación de requisitos duplicados que el propio SENIAT ya posee (como RIF e ISLR) constituye un caso ejemplar de modernización previa a la digitalización."
        ],
        "referencias": [
            "Entrevista al Ing. Román Maniglia, Noticias Venevisión, 02/12/2026, turnos 17:04, 17:14, 17:57, 18:18, 19:55, 20:10, 20:32, 20:39, 20:49 y 20:52.",
            "Plan Venezuela Renace, noviembre de 2026: políticas 1.9 y 2.3 (párrs. 56 y 61, pp. 25 y 27).",
            "Síntesis presidencial sobre simplificación y automatización, 16/08/2026 (paráfrasis suministrada)."
        ]
    },
    8: {  # Cap 09
        "figuras": [13],
        "graficas": ["exports,imports", "non_oil_exports,non_oil_imports", "tariff_usd"],
        "tabla_comparativa": {
            "id": "Tabla 9.1",
            "titulo": "Comercio exterior de bienes (Tabla 30) e ingresos por aranceles (Tablas 28 y 29)",
            "headers": ["Indicador", "Fuente / Unidad", "2021 (Hist.)", "2024 (Hist.)", "2025 (Est.)", "2031 (Proy.)", "2036 (Proy.)"],
            "rows": [
                ["Exportaciones totales de bienes", "Tabla 30 · USD MMM", "15,5", "25,1", "24,9", "58,7", "82,7"],
                ["Exportaciones no hidrocarburíferas", "Tabla 30 · USD MMM", "4,8", "6,7", "7,8", "12,8", "22,9"],
                ["Importaciones totales de bienes*", "Tabla 30 · USD MMM", "11,5", "17,2", "17,5", "53,2", "64,9"],
                ["Importaciones no hidrocarburíferas*", "Tabla 30 · USD MMM", "11,1", "14,5", "15,1", "50,9", "60,7"],
                ["Ingresos por aranceles de importación", "Tabla 28 · USD MMM eq.", "0,2", "1,4", "2,1", "7,7", "10,5"],
                ["Aranceles de importación (% PIB)", "Tabla 29 · % del PIB", "0,6 %", "1,7 %", "2,1 %", "3,8 %", "3,6 %"]
            ],
            "nota": "Elaboración académica a partir del Plan Venezuela Renace (nov. 2026), tablas 28, 29 y 30, pp. 93–95. *En la tabla 30 las importaciones se registran como débitos entre paréntesis; aquí se muestran en magnitud positiva para facilitar la comparación de escala. No confundir valor comercial importado con ingreso fiscal arancelario ni con volumen físico."
        },
        "conclusiones": [
            "Valor comercial de importaciones (64,9 USD MMM proyectados en 2036), ingresos fiscales por aranceles (10,5 USD MMM eq.) y revisión de alícuotas con Finanzas y COMEX son tres dimensiones distintas que no deben fundirse en una misma métrica.",
            "Las máquinas fiscales no están suspendidas ni prohibidas: el entrevistado aclara que se elimina la obligatoriedad y la multa asociada, manteniéndolas como opción voluntaria junto a los esquemas digitales."
        ],
        "referencias": [
            "Entrevista al Ing. Román Maniglia, Noticias Venevisión, 02/12/2026, turnos 21:13, 22:01, 22:55, 23:23 y 23:58.",
            "Plan Venezuela Renace, noviembre de 2026: tablas 28, 29 y 30 (pp. 93–95).",
            "Síntesis presidencial ante Consecomercio, 27/11/2026 (paráfrasis suministrada)."
        ]
    },
    9: {  # Cap 10
        "figuras": [19, 14, 15],
        "graficas": ["fdi", "gdp"],
        "tabla_comparativa": {
            "id": "Tabla 10.1",
            "titulo": "Indicadores macroeconómicos de horizonte (2019–2036) y agenda formativa PNF",
            "headers": ["Indicador", "Unidad / Fuente", "2019 (Hist.)", "2024 (Hist.)", "2025 (Est.)", "2026 (Proy.)", "2031 (Proy.)", "2036 (Proy.)"],
            "rows": [
                ["PIB nominal", "USD MMM · Tabla 27", "30,0", "83,5", "98,1", "122,5", "200,9", "290,6"],
                ["Inversión extranjera directa (IED), neta", "USD MMM · Tabla 30", "1,4", "-2,5", "-0,8", "2,6", "14,3", "14,8"]
            ],
            "nota": "Elaboración académica a partir del Plan Venezuela Renace (nov. 2026), tablas 27 y 30, pp. 92 y 95. Naturaleza: datos históricos (2019–2024), estimación oficial (2025) y proyecciones oficiales (2026–2036). La IED neta registra flujos netos de balanza de pagos y no equivale a compromisos contractuales individuales."
        },
        "conclusiones": [
            "El mensaje de cierre del superintendente remite al Plan Venezuela Renace como marco de certidumbre, pero la decisión de inversión requiere previsibilidad normativa y uniformidad verificable en la atención tributaria y aduanera.",
            "La respuesta académica de la ENAHP–IUT consiste en ampliar el Programa Nacional de Formación hacia nueve competencias integradas —datos, tributación, gestión de información, atención, comunicación, criterio, actualización normativa, ética/confidencialidad y formación permanente— manteniendo intacto el rigor jurídico."
        ],
        "referencias": [
            "Entrevista al Ing. Román Maniglia, Noticias Venevisión, 02/12/2026, turnos 23:59, 24:35 y 24:56.",
            "Plan Venezuela Renace, noviembre de 2026: párrs. 78–81 (pp. 33–34) y tablas 27 y 30 (pp. 92 y 95).",
            "Recomendaciones académicas de cierre del PNF, ENAHP–IUT (Dr. Félix Naranjo Flores y Martin Morfe .°.)."
        ]
    }
}

for idx, extra in ENRICHMENTS.items():
    caps[idx].update(extra)

# Validate every single literal quote against transcripcion_maniglia.md
transcript_text = TRANSCRIPT.read_text(encoding="utf-8")
for i, cap in enumerate(caps, 1):
    for ts, quote, label in cap["citas"]:
        assert quote in transcript_text, f"Cita NO encontrada literalmente en transcripción (Cap {i:02}, {ts}): {quote}"

CAP_FILE.write_text(json.dumps(caps, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"OK: {len(caps)} capítulos enriquecidos y todas las citas verificadas literalmente contra transcripcion_maniglia.md.")
