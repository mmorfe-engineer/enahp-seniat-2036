"""Aplica la Adenda de Remediación R3.1 (OBS-07, OBS-08, OBS-09 y Control Editorial Transversal)
sobre editorial/capitulos.json y design/figuras.json, preservando todas las cifras verificadas
y comprobando cada cita literal contra transcripcion_maniglia.md.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAP_FILE = ROOT / "editorial/capitulos.json"
FIG_FILE = ROOT / "design/figuras.json"
TRANSCRIPT = ROOT.parent / "enahp-seniat-2036-context/02_FUENTES_PRIVADAS/transcripcion_maniglia.md"

caps = json.loads(CAP_FILE.read_text(encoding="utf-8"))

UPDATES = {
    0: {  # Cap 01 — OBS-07
        "introduccion": (
            "Esta investigación contextualiza las declaraciones del superintendente del SENIAT, "
            "Ing. Román Maniglia, dentro de las orientaciones del Ejecutivo Nacional —encabezado por la "
            "Presidenta Delcy Rodríguez— y del marco económico nacional del Plan Venezuela Renace 2026–2036. "
            "Desde esta perspectiva, la ENAHP–IUT examina cómo la evolución de la capacidad fiscal interna "
            "y el horizonte de recuperación económica redefinen la gestión tributaria y aduanera del país."
        ),
        "lectura_academica": (
            "Separa el marco macroeconómico del Gobierno central (tablas 28 y 29) de la gestión específica "
            "del SENIAT, evitando atribuir al organismo tributario el total de los ingresos no hidrocarburíferos."
        ),
        "formacion": (
            "En el Programa Nacional de Formación conviene fortalecer la lectura crítica de cuentas fiscales "
            "para distinguir con precisión registros de contribuyentes, base imponible efectiva e ingresos "
            "agregados del Gobierno central."
        ),
        "conclusiones": [
            "Las declaraciones del superintendente del SENIAT se inscriben en una arquitectura de cuatro planos —Ejecutivo Nacional, Plan Venezuela Renace, política tributaria y aduanera, e interpretación académica de la ENAHP–IUT— sin mezclar atribuciones ni jerarquías de evidencia.",
            "El Plan proyecta un incremento de 4,3 puntos porcentuales del PIB en los ingresos distintos de hidrocarburos entre 2025 (11,1 % estimado) y 2036 (15,4 % proyectado), lo que exige distinguir el desempeño económico agregado del alcance específico de la administración tributaria."
        ],
    },
    1: {  # Cap 02 — OBS-07 + transversal
        "introduccion": (
            "El superintendente del SENIAT, Ing. Román Maniglia, presenta MODA SENIAT como un programa de "
            "modernización, digitalización y automatización de todos los procesos tributarios. En el plano "
            "de la interoperabilidad con el sistema bancario nacional, el SAREN y otras instituciones, "
            "plantea contrastar flujos financieros y declaraciones para orientar al contribuyente y reducir "
            "barreras de entrada a la economía formal."
        ),
        "lectura_academica": (
            "Distingue la huella digital del sistema de pagos (Enfoque 4) de una integración operativa ya "
            "concluida y subraya que un abono bancario no constituye automáticamente una venta gravada."
        ),
        "formacion": (
            "Desde el fortalecimiento institucional se recomienda profundizar en el análisis de flujos "
            "financieros y registros administrativos para diferenciar hechos económicos gravados de "
            "movimientos no tributables antes de formular requerimientos al contribuyente."
        ),
    },
    2: {  # Cap 03 — OBS-07 + transversal
        "introduccion": (
            "El Ing. Román Maniglia sitúa la simplificación de trámites —en particular la eliminación del "
            "vencimiento periódico del RIF y de la obligatoriedad de las máquinas fiscales— como una "
            "condición previa para ampliar la formalidad en pequeños y medianos comercios. En paralelo, "
            "identifica la revisión en curso del Código Orgánico Tributario, la Ley del IVA y la Ley del "
            "ISLR a partir de mesas de consulta con sectores productivos y profesionales."
        ),
        "programa": (
            "El Plan Venezuela Renace contempla un sistema tributario simplificado y la modernización de "
            "los impuestos sobre valor agregado, renta y propiedad. En el discurso del superintendente, los "
            "instrumentos en revisión son el COT, el IVA y el ISLR, sin nuevas alícuotas definidas ni "
            "medidas anunciadas respecto al IGTF o a la contribución sobre pensiones."
        ),
        "lectura_academica": (
            "Distingue los costos fijos de cumplimiento que enfrentan las pequeñas empresas de las "
            "alícuotas legales, y registra las reformas del COT, IVA e ISLR como iniciativas en discusión."
        ),
        "formacion": (
            "Conviene reforzar en el PNF el análisis diferenciado entre costos fijos de cumplimiento, "
            "estructura de bases imponibles y seguimiento riguroso de las reformas normativas."
        ),
    },
    3: {  # Cap 04 — OBS-07 + transversal
        "introduccion": (
            "Frente al objetivo de ampliar la base de contribuyentes e incorporar a pequeños y medianos "
            "comerciantes —incluyendo las dificultades derivadas de la intermitencia eléctrica—, el Ing. "
            "Román Maniglia anuncia SENIAT App como una herramienta gratuita y opcional para facturar y "
            "acceder a servicios tributarios. Su puesta en marcha queda condicionada a la aprobación de las "
            "reformas legales e incorpora capacidad de operación sin conexión."
        ),
        "lectura_academica": (
            "Diferencia la gratuidad anunciada del servicio de los costos operativos reales de adopción "
            "(equipos, respaldo eléctrico, conectividad y alfabetización digital), sin presentar el anuncio "
            "como plataforma desplegada."
        ),
        "formacion": (
            "Se recomienda incorporar el dominio de los canales digitales de facturación y la orientación "
            "técnica diferenciada para contribuyentes con sistemas propios o condiciones limitadas de conectividad."
        ),
    },
    4: {  # Cap 05 — OBS-07 + transversal
        "introduccion": (
            "La coexistencia de tributos nacionales, estadales y municipales incide directamente sobre la "
            "carga que afronta el contribuyente formal. En este plano, el Ing. Román Maniglia plantea mesas "
            "de armonización tributaria con alcaldes y gobernadores para alinear el alivio de cargas con "
            "el proyecto nacional, y asocia la transición hacia 2027 con libros abiertos y una nueva "
            "cultura tributaria pro contribuyente."
        ),
        "lectura_academica": (
            "Advierte que no deben sumarse alícuotas territoriales con bases imponibles distintas y precisa "
            "que la concertación con alcaldías y gobernaciones es una orientación anunciada, no una tabla "
            "municipal vigente."
        ),
        "analisis": [
            [
                "Qué necesita saber un comercio con varias obligaciones",
                "Dos obligaciones pueden gravar bases diferentes, vencer en fechas distintas y recaer sobre la misma actividad. Sumar sus tasas nominales sin identificar las bases produciría un indicador sin significado económico. Además de los pagos, el comerciante soporta el costo de reunir documentos y atender cada calendario."
            ],
            [
                "Alcance de la transición hacia 2027",
                "En el turno de 11:05, el superintendente vincula la idea de empezar de cero con abrir los libros y construir una nueva cultura tributaria en 2027. Esa orientación no establece una amnistía, un programa de condonación ni una tabla municipal uniforme; ante cualquier consulta específica debe identificarse previamente la autoridad competente y el fundamento de cada cobro."
            ]
        ],
        "formacion": (
            "El PNF puede fortalecer la comprensión de competencias tributarias nacionales, estadales y "
            "municipales para orientar con rigor sobre concurrencia de obligaciones y autoridades competentes."
        ),
    },
    5: {  # Cap 06 — OBS-07 + transversal
        "introduccion": (
            "La referencia de cobros en euros, la brecha cambiaria y la reposición de inventarios plantean "
            "tensiones concretas en la valoración de las obligaciones fiscales. Frente a esta realidad "
            "monetaria, el Ing. Román Maniglia remite a la trayectoria de estabilización prevista en el "
            "Plan Venezuela Renace y anuncia la actualización de la unidad tributaria en el marco del "
            "nuevo Código Orgánico Tributario."
        ),
        "lectura_academica": (
            "Mantiene separadas inflación anual (Tabla 27), brecha cambiaria (sin serie comparable en el "
            "corpus) y Unidad Tributaria (en revisión normativa), excluyendo de los gráficos la mención "
            "ambigua de 3,7 %."
        ),
        "analisis": [
            [
                "Precios, cambio y capacidad de reposición",
                "La inflación mide la variación de un nivel de precios a lo largo del tiempo. Una brecha cambiaria compara referencias de cambio, generalmente para un mismo momento. Cuando una empresa cobra en bolívares y repone su mercancía con otra referencia puede enfrentar dificultades de caja aun si conoce sus ventas nominales; el corpus describe esta tensión sin aportar series cambiarias que permitan cuantificarla."
            ],
            [
                "Por qué el 3,7 % no entra en la gráfica",
                "En el turno de 11:54 se mencionan inflación, una brecha y porcentajes de enero y del cierre reciente. La atribución de cada cifra, su frecuencia y su base de comparación quedan ambiguas. Por eso el gráfico utiliza exclusivamente la serie identificada como inflación anual de cierre del Plan. Convertir el 3,7 % en un dato anual o una observación de brecha introduciría una clasificación que la evidencia no resuelve."
            ],
            [
                "Una unidad de cuenta requiere una regla",
                "En 12:54 el superintendente anuncia que la revisión de la unidad tributaria acompañaría al nuevo Código. No precisa valor, fórmula, calendario ni relación mecánica con el índice de precios. Para analizar efectos distributivos se necesitaría identificar primero qué obligaciones remiten a esa unidad y qué régimen de actualización llegaría a adoptarse."
            ]
        ],
        "formacion": (
            "Se recomienda fortalecer la alfabetización monetaria y fiscal para distinguir variaciones de "
            "precios, diferenciales cambiarios y unidades legales de cuenta al interpretar obligaciones tributarias."
        ),
    },
    6: {  # Cap 07 — OBS-07 + transversal
        "introduccion": (
            "La evolución de la recaudación y el sentido del control tributario constituyen el núcleo "
            "institucional de esta investigación y del cierre del Programa Nacional de Formación (PNF) "
            "planteado por el Dr. Félix Naranjo Flores, Director General de la ENAHP–IUT. Concebido "
            "inicialmente hace aproximadamente tres meses con un fuerte componente de actuación de campo "
            "—perfil trabajado junto al profesor Miguel Ortiz—, el PNF enfrenta ahora la orientación "
            "anunciada por el Ing. Román Maniglia: un fiscal que asesora desde el SENIAT apoyado en "
            "interoperabilidad, bases de datos y atención institucional."
        ),
        "lectura_academica": (
            "Examina el giro operativo hacia el fiscal asesor sin afirmar derogación legal de facultades "
            "de fiscalización, y excluye de graficación la mención de 1.400 millones por carecer de "
            "unidad monetaria en la transcripción."
        ),
        "analisis": [
            [
                "La información cambia el punto de partida",
                "En la explicación de 13:32, mezclar cuentas personales y del negocio dificulta identificar qué representa cada ingreso. Un fiscal asesor necesita reconstruir el hecho económico antes de sacar conclusiones. La distinción entre titular de la cuenta, origen del movimiento, comprobante y período permite formular requerimientos precisos y reduce el riesgo de exigir dos explicaciones para la misma operación."
            ],
            [
                "El contribuyente como interlocutor",
                "En una visita de campo el funcionario puede verificar directamente en el establecimiento qué ocurrió con una venta. En una atención apoyada en registros, esa información contextual debe recuperarse mediante diálogo técnico documentado. La tarea profesional consiste en identificar la diferencia observada, escuchar la explicación y valorar el soporte documental pertinente, sin que la orientación anunciada sustituya los procedimientos legalmente previstos."
            ],
            [
                "Qué dice la recaudación sobre la confianza",
                "El Ing. Román Maniglia asocia el crecimiento de los últimos cuatro meses con confianza y formalización, y reporta 1.400 millones al cierre de noviembre. La transcripción no identifica la moneda ni proporciona cuatro valores comparables, por lo que no cabe construir una serie ni estimar un efecto causal. El saldo primario del sector público presentado más abajo pertenece a otro ámbito: el balance agregado de ingresos y gastos públicos antes de intereses."
            ],
            [
                "Del Tesoro a los servicios públicos",
                "Respecto al destino de los recursos recaudados, el superintendente señala su ingreso a la cuenta del Tesoro Nacional y su asignación hacia funciones de gasto público que incluyen servicios esenciales, infraestructura y reconstrucción del Plan Venezuela Renace. Su analogía del condominio ilustra un problema de contribución colectiva, pero la trazabilidad específica de cada partida exige registros oficiales de ejecución presupuestaria."
            ]
        ],
        "formacion": (
            "La transformación del perfil exige integrar análisis de información financiera y tributaria, "
            "criterio jurídico, comunicación institucional y ética en el manejo confidencial de datos "
            "para acompañar la transición hacia el fiscal asesor."
        ),
    },
    7: {  # Cap 08 — OBS-07 + OBS-08 alignment
        "introduccion": (
            "Las declaraciones del Ing. Román Maniglia abarcan aquí tres frentes operativos que deben "
            "estudiarse por separado: la expectativa de reducción de costos de facturación interna, el "
            "anuncio de un portal de digitalización aduanera para el primer trimestre de 2027 y la "
            "definición de «libros claros» para gestionar discrepancias entre ventas declaradas y flujos "
            "financieros."
        ),
        "lectura_academica": (
            "Separa el ahorro esperado en facturación comercial (80 % vía imprenta digital) de la meta "
            "documental aduanera (90 % digital / 10 % físico) y de la gestión de discrepancias, evitando "
            "confundir trámites internos con operaciones aduaneras."
        ),
        "formacion": (
            "Se recomienda abordar de manera diferenciada la gestión documental aduanera y la conciliación "
            "tributaria interna, fortaleciendo las competencias de análisis de discrepancias y atención "
            "orientadora al contribuyente."
        ),
    },
    8: {  # Cap 09 — OBS-07 + transversal
        "introduccion": (
            "El comercio exterior y el régimen de facturación interna convergen en este tramo del "
            "discurso del Ing. Román Maniglia, por lo que requieren una separación analítica estricta. "
            "Este capítulo distingue el valor comercial de exportaciones e importaciones (Tabla 30), la "
            "evaluación interinstitucional de los aranceles junto con Finanzas y COMEX, la recaudación "
            "aduanera (Tablas 28 y 29) y la aclaración sobre el uso voluntario de las máquinas fiscales."
        ),
        "lectura_academica": (
            "Impide confundir el valor comercial en dólares de las importaciones con ingresos fiscales "
            "arancelarios o volumen físico de carga, y separa la política arancelaria del uso opcional de "
            "máquinas fiscales."
        ),
        "analisis": [
            [
                "Estructura de costos y revisión arancelaria",
                "Comparar precios internacionales de bienes importados —como vehículos— exige descomponer el valor de la mercancía, la partida arancelaria, la base imponible, los costos logísticos y otros tributos. El superintendente informa que los aranceles se evalúan junto con el Ministerio de Finanzas y COMEX, sin anunciar una rebaja cuantificada ni una estimación de traslado a precios finales."
            ],
            [
                "Qué se observa en las series de comercio",
                "Las exportaciones representan recursos recibidos por la venta de bienes al exterior y las importaciones representan compras externas. El atlas expresa estas últimas en magnitud positiva para comparar su escala, conservando la referencia al signo de débito de la tabla 30. Un aumento en valor monetario puede reflejar precio, cantidad o composición; evaluar la carga operativa aduanera exigiría registros físicos de operaciones."
            ],
            [
                "Uso opcional de máquinas fiscales y revisión tributaria",
                "El Ing. Román Maniglia aclara que las máquinas fiscales no están suspendidas ni prohibidas: se retira su obligatoriedad y la multa asociada, permitiendo continuar su uso voluntario junto con las alternativas digitales. Respecto a eventuales reducciones de alícuotas en IVA e ISLR, precisa que las opciones permanecen en evaluación junto a las solicitudes sectoriales, sin instrumentos promulgados al corte documental."
            ]
        ],
        "formacion": (
            "En ciencias fiscales y aduaneras conviene profundizar en la diferenciación entre valor "
            "aduanero, política arancelaria por tipo de bien (insumos, capital y finales), ingresos "
            "fiscales de frontera y deberes de facturación interna."
        ),
    },
    9: {  # Cap 10 — OBS-07 + OBS-09 (EXACT AUTHORIZED TEXT!)
        "introduccion": (
            "Frente a las expectativas de seguridad jurídica y carga tributaria de inversionistas locales "
            "y extranjeros, el Ing. Román Maniglia remite al Plan Venezuela Renace como marco conductor "
            "del horizonte económico nacional. A partir de esa orientación y del conjunto de declaraciones "
            "estudiadas, la ENAHP–IUT sintetiza las condiciones institucionales de previsibilidad y las "
            "nuevas competencias que demanda el fortalecimiento del Programa Nacional de Formación."
        ),
        "lectura_academica": (
            "Contextualiza las trayectorias macroeconómicas de IED neta y PIB nominal sin presentarlas "
            "como desembolsos comprometidos, y delimita las propuestas para el PNF como recomendaciones "
            "académicas estratégicas de la ENAHP–IUT."
        ),
        "analisis": [
            [
                "Del mensaje de confianza a las condiciones observables",
                "Una empresa que evalúa invertir necesita conocer con claridad sus obligaciones, sus canales de declaración y los mecanismos para aclarar discrepancias. Esas condiciones traducen la previsibilidad institucional en decisiones de costos y plazos. El mensaje de 24:35 expresa confianza en el Plan Venezuela Renace sin fijar garantías jurídicas específicas, regímenes tributarios particulares ni cronogramas de inversión privada."
            ],
            [
                "Qué registra una inversión neta",
                "El saldo de inversión extranjera directa en la balanza de pagos es una magnitud neta. Un valor negativo no significa que ninguna empresa invirtiera y una proyección positiva no constituye un proyecto desembolsado. El PIB nominal aporta escala para interpretar el entorno sin sustituir información sobre inversión individual, producción real o empleo."
            ],
            [
                "El fortalecimiento institucional exige nuevas competencias profesionales",
                [
                    "La actualización del Programa Nacional de Formación debe responder a las nuevas competencias profesionales que demanda la transformación de la administración tributaria y aduanera.",
                    "Desde la perspectiva del fortalecimiento institucional, se recomienda profundizar en el análisis de información tributaria y financiera, la interoperabilidad de datos, el criterio jurídico, la gestión de discrepancias y las capacidades de orientación y asesoramiento al contribuyente.",
                    "Esta evolución formativa permitirá adecuar progresivamente el perfil profesional del fiscal a las nuevas modalidades de actuación institucional anunciadas por el superintendente del SENIAT."
                ]
            ]
        ],
        "formacion": (
            "Desde el fortalecimiento institucional, se recomienda actualizar progresivamente el PNF en "
            "torno a nueve áreas de competencia: análisis de datos, competencias tributarias, gestión de "
            "información, atención institucional, comunicación, criterio profesional, actualización "
            "normativa, ética y confidencialidad, y formación permanente."
        ),
        "preguntas": [
            "¿Qué condiciones administrativas observables fortalecen la previsibilidad tributaria para el inversionista local y extranjero?",
            "¿Cómo se articulan el dominio jurídico tributario y el análisis de información financiera en el perfil del fiscal asesor?"
        ],
    },
}

for idx, patch in UPDATES.items():
    caps[idx].update(patch)

# Verify every single literal quote still matches transcripcion_maniglia.md verbatim
t_text = TRANSCRIPT.read_text(encoding="utf-8")
for i, c in enumerate(caps, 1):
    for ts, q, _ in c["citas"]:
        assert q in t_text, f"Cita Cap {i:02} ({ts}) no encontrada literalmente: {q}"

# Verify forbidden phrase from OBS-09 is completely absent across all chapters
serialized = json.dumps(caps, ensure_ascii=False)
assert "El desempeño puede evaluarse con un caso documentado" not in serialized, "Frase prohibida OBS-09 aún presente!"
assert "Una agenda formativa con criterios de desempeño" not in serialized, "Mancheta antigua OBS-09 aún presente!"
assert "La conductora de Noticias Venevisión" not in serialized, "Protagonismo periodístico Cap 01 aún presente!"

CAP_FILE.write_text(json.dumps(caps, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# Update design/figuras.json for OBS-08 (fig 12) and OBS-09 (figs 14 & 15)
figs = json.loads(FIG_FILE.read_text(encoding="utf-8"))
for f in figs:
    if f["id"] == 12:
        f["descripcion"] = (
            "Distingue los escenarios analíticos posibles ante una diferencia entre ventas declaradas y "
            "flujos financieros, diferenciando aclaración documental, posible rectificación y última "
            "instancia sancionatoria conforme a la normativa vigente."
        )
        f["lectura"] = (
            "Parte del contraste entre ventas declaradas y movimientos financieros, clasifica tres "
            "escenarios analíticos no automáticos e incorpora una orientación metodológica para el PNF."
        )
        f["naturaleza"] = "Orientación analítica e interpretación académica (no constituye resolución automática ni procedimiento vinculante)."
    elif f["id"] == 14:
        f["descripcion"] = (
            "Agrupa las nueve áreas de competencia recomendadas por la ENAHP–IUT en tres dominios "
            "estratégicos —análisis fiscal y de datos, atención institucional y gobernanza profesional— "
            "para el fortalecimiento del perfil del fiscal asesor."
        )
        f["lectura"] = (
            "Cada fila integra tres competencias complementarias junto con su eje formativo estratégico "
            "para la actualización progresiva del Programa Nacional de Formación."
        )
        f["implicacion"] = (
            "Amplía las capacidades analíticas, comunicacionales y éticas del funcionario sin sustituir "
            "el dominio del derecho tributario ni de la técnica contable."
        )
    elif f["id"] == 15:
        f["descripcion"] = (
            "Estructura en cuatro ejes estratégicos continuos la actualización recomendada por la "
            "ENAHP–IUT para adecuar progresivamente el Programa Nacional de Formación a las nuevas "
            "modalidades de actuación tributaria y aduanera."
        )
        f["lectura"] = (
            "Conecta la revisión del perfil inicial con la profundización en análisis de información e "
            "interoperabilidad, el criterio jurídico y atención al contribuyente, y la actualización continua."
        )
        f["implicacion"] = (
            "Orienta la evolución institucional del PNF sin establecer instrumentos específicos de "
            "evaluación curricular no definidos por los autores."
        )
        f["alt"] = (
            "Cuatro fases estratégicas continuas: 01 Revisión del perfil, 02 Análisis e interoperabilidad, "
            "03 Criterio y atención institucional, y 04 Actualización continua."
        )

FIG_FILE.write_text(json.dumps(figs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("OK: editorial/capitulos.json y design/figuras.json actualizados conforme a Adenda R3.1.")
