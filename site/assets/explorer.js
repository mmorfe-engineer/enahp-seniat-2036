(() => {
  'use strict';
  const byId = (id) => document.getElementById(id);
  const indicator = byId('series-select');
  if (!indicator) return;
  const start = byId('atlas-start');
  const end = byId('atlas-end');
  const chart = byId('series-chart');
  const format = new Intl.NumberFormat('es-VE', { maximumFractionDigits: 2 });
  const sourceNames = {
    27: 'Indicadores económicos y financieros seleccionados',
    28: 'Resumen de las operaciones del sector público (miles de millones de USD-eq.)',
    29: 'Resumen de las operaciones del sector público (% del PIB)',
    30: 'Balanza de pagos (miles de millones de USD)'
  };
  const related = {
    non_oil_pct: 1, non_oil_usd: 1, vat_pct: 3, income_pct: 3, tariff_pct: 3,
    vat_usd: 3, income_usd: 3, other_usd: 3, non_oil_real: 3, inflation: 6,
    primary_usd: 7, exports: 9, imports: 9, non_oil_exports: 9, non_oil_imports: 9,
    tariff_usd: 9, fdi: 10, gdp: 10
  };
  const chapterNames = {
    1: 'Contexto de la entrevista', 3: 'Reforma y cargas fiscales',
    6: 'Unidad tributaria', 7: 'Recaudación y fiscal asesor',
    9: 'Comercio y aranceles', 10: 'Inversión y crecimiento'
  };
  const interpretation = {
    non_oil_pct: 'La relación con el PIB permite situar los ingresos del gobierno central distintos de hidrocarburos en el tamaño de la economía. Engloba varias partidas fiscales.',
    non_oil_usd: 'El agregado reúne ingresos del gobierno central distintos de hidrocarburos. Su valor en dólares equivalentes permite comparar montos a través del tiempo.',
    vat_pct: 'El cociente expresa qué parte del PIB representan los ingresos por IVA. Su variación puede acompañar cambios tanto en el numerador como en el producto.',
    income_pct: 'La serie relaciona los ingresos por impuesto sobre la renta con el PIB. Para evaluar una reforma de alícuotas haría falta además su texto normativo.',
    tariff_pct: 'El denominador es el PIB de Venezuela. La magnitud de una alícuota aduanera exigiría conocer la base imponible y la disposición aplicable.',
    vat_usd: 'El monto de IVA ofrece una referencia para estudiar la composición de los ingresos. El Plan lo expresa en dólares equivalentes.',
    income_usd: 'Esta partida recoge el monto de ingresos por impuesto sobre la renta. Su lectura junto al IVA distingue dos fuentes de ingresos del gobierno central.',
    tariff_usd: 'Esta partida mide el ingreso fiscal por aranceles de importación. La tabla 30 registra, por separado, el valor de los bienes importados.',
    other_usd: 'El renglón «Otros» forma parte de los ingresos distintos de hidrocarburos. El desglose publicado en esta fila se limita al agregado.',
    primary_usd: 'Los valores negativos indican déficit primario y los positivos, superávit primario del sector público. El cruce del cero en el tramo proyectado pertenece al escenario del Plan.',
    exports: 'La serie mide el valor en dólares de las exportaciones de bienes. Para distinguir precios y cantidades se requeriría una descomposición adicional.',
    imports: 'La balanza de pagos registra las importaciones como débitos. El atlas presenta su magnitud positiva para comparar el valor anual de las compras externas.',
    non_oil_exports: 'La fila «No hidrocarburos» pertenece a las exportaciones de bienes. Presenta el componente no hidrocarburífero del total exportado.',
    non_oil_imports: 'La fila «No hidrocarburos», bajo importaciones de bienes, permite aislar este componente. La presentación conserva su magnitud y recupera el signo contable en la ficha de fuente.',
    inflation: 'El indicador compara el IPC al cierre de cada año con el cierre anterior. Acotar los años ayuda a leer cambios pequeños tras períodos de inflación elevada.',
    gdp: 'El producto se expresa a precios corrientes en dólares. Para examinar la evolución real de la actividad, el Plan publica índices de volumen por separado.',
    non_oil_real: 'El año 2012 fija el índice en 100. La comparación entre niveles describe la trayectoria real de la actividad no hidrocarburífera.',
    fdi: 'La balanza de pagos registra un flujo neto anual de inversión directa. Evaluar sus determinantes requeriría información adicional sobre las operaciones que componen ese saldo.'
  };
  const urls = {};
  const initial = new URLSearchParams(location.search);
  let series;
  let visible = [];
  let active = 0;
  let drawScheduled = false;
  const nature = year => year < 2025 ? 'Histórico' : year === 2025 ? 'Estimación' : 'Proyección';
  const officialNature = year => year < 2025 ? 'Histórico' : nature(year) + ' oficial';

  function element(tag, value) {
    const node = document.createElement(tag);
    if (value !== undefined) node.textContent = value;
    return node;
  }
  function svgElement(tag, attrs, value) {
    const node = document.createElementNS('http://www.w3.org/2000/svg', tag);
    for (const [name, v] of Object.entries(attrs)) node.setAttribute(name, v);
    if (value !== undefined) node.textContent = value;
    return node;
  }
  function unitDifference(unit) {
    if (unit.startsWith('%')) return 'puntos porcentuales';
    if (unit.startsWith('Índice')) return 'puntos de índice';
    return unit.toLocaleLowerCase('es');
  }
  function setMetric(label, value, suffix) {
    const box = element('div');
    box.append(element('small', label), element('strong', value), element('span', suffix));
    return box;
  }
  function chooseYears(first, last) {
    const years = series[indicator.value].points.map(([year]) => year);
    for (const select of [start, end]) {
      select.replaceChildren(...years.map(year => new Option(String(year), String(year))));
    }
    const lower = years.includes(Number(first)) ? Number(first) : years[0];
    const upper = years.includes(Number(last)) ? Number(last) : years.at(-1);
    start.value = String(Math.min(lower, upper));
    end.value = String(Math.max(lower, upper));
  }
  function numberRange(values) {
    const low = Math.min(0, ...values);
    const high = Math.max(0, ...values);
    const rough = (high - low || 1) / 4;
    const base = 10 ** Math.floor(Math.log10(rough));
    const step = [1, 2, 2.5, 5, 10].find(factor => factor * base >= rough) * base;
    const min = Math.floor(low / step) * step;
    const max = Math.max(min + step, Math.ceil(high / step) * step);
    return { min, max, step };
  }
  function drawChart() {
    if (!visible.length) return;
    const data = series[indicator.value];
    const w = Math.max(220, Math.round(chart.getBoundingClientRect().width));
    const h = w < 450 ? 220 : 270;
    const left = 46, right = w - 13, top = 13, bottom = h - 30;
    const { min, max, step } = numberRange(visible.map(point => point[1]));
    const x = i => visible.length === 1 ? (left + right) / 2 : left + i * (right - left) / (visible.length - 1);
    const y = v => bottom - (v - min) * (bottom - top) / (max - min);
    const svg = svgElement('svg', {
      viewBox: '0 0 ' + w + ' ' + h, role: 'slider', tabindex: 0,
      'aria-label': data.name + '. Recorrer los años con las flechas',
      'aria-valuemin': visible[0][0], 'aria-valuemax': visible.at(-1)[0]
    });
    for (let v = min; v <= max + step / 2; v += step) {
      svg.append(svgElement('line', {x1:left, x2:right, y1:y(v), y2:y(v), class: v === 0 ? 'zero' : 'grid'}),
        svgElement('text', {x:left-7, y:y(v)+4, 'text-anchor':'end', class:'axis-label'}, format.format(v)));
    }
    let lastLabel = -Infinity;
    visible.forEach(([year, value], i) => {
      const cx = x(i), cy = y(value);
      if (i > 0) {
        svg.append(svgElement('line', {
          x1:x(i-1), x2:cx, y1:y(visible[i-1][1]), y2:cy,
          stroke:year > 2025 ? '#167883' : '#27336b', 'stroke-width':2.6,
          'stroke-dasharray':year > 2025 ? '6 4' : year === 2025 ? '2 3' : 'none'
        }));
      }
      const final = i === visible.length - 1;
      if (i === 0 || final || (cx - lastLabel >= 70 && right - cx >= 55 && (year % 2 === 0 || year === 2025))) {
        svg.append(svgElement('text', {x:cx, y:bottom+21, class:'axis-label',
          'text-anchor':final && i > 0 ? 'end' : i === 0 && visible.length > 1 ? 'start' : 'middle'}, year));
        lastLabel = cx;
      }
    });
    visible.forEach(([year, value], i) => {
      const cx = x(i), cy = y(value);
      const mark = year === 2025 ? svgElement('rect', {
        x:cx-4, y:cy-4, width:8, height:8, transform:'rotate(45 '+cx+' '+cy+')',
        fill:'#ecc64a', stroke:'#17243a', 'stroke-width':1.5
      }) : svgElement('circle', {
        cx, cy, r:3.8, fill:year < 2025 ? '#27336b' : 'white',
        stroke:year < 2025 ? '#27336b' : '#167883', 'stroke-width':2
      });
      svg.append(mark);
    });
    const cursor = svgElement('circle', {r:8, fill:'none', stroke:'#b72038', 'stroke-width':2, visibility:'hidden'});
    const tip = svgElement('g', {visibility:'hidden', 'aria-hidden':'true', 'pointer-events':'none'});
    const tipBox = svgElement('rect', {height:23, rx:2, fill:'#17243a'});
    const tipLabel = svgElement('text', {x:6, y:16, fill:'white', 'font-size':13});
    tip.append(tipBox, tipLabel);
    svg.append(cursor, tip);
    const readout = byId('atlas-readout');
    function show(i, announce) {
      active = Math.max(0, Math.min(i, visible.length - 1));
      const [year, value] = visible[active];
      const description = year + ' · ' + nature(year) + ' · ' + format.format(value) + ' ' + data.unit;
      cursor.setAttribute('cx', x(active));
      cursor.setAttribute('cy', y(value));
      cursor.setAttribute('visibility', announce ? 'visible' : 'hidden');
      tip.setAttribute('visibility', announce ? 'visible' : 'hidden');
      if (announce) {
        tipLabel.textContent = year + ' · ' + format.format(value);
        const width = Math.ceil(tipLabel.getComputedTextLength()) + 12;
        tipBox.setAttribute('width', width);
        const tx = Math.min(w-width, Math.max(0, x(active) - width/2));
        const ty = y(value) < 38 ? y(value) + 11 : y(value) - 34;
        tip.setAttribute('transform', 'translate('+tx+' '+ty+')');
      }
      svg.setAttribute('aria-valuenow', year);
      svg.setAttribute('aria-valuetext', description);
      readout.textContent = announce ? description : 'Toque un punto o recorra los años con las flechas del teclado.';
    }
    function atPointer(event) {
      const bounds = svg.getBoundingClientRect();
      const position = (event.clientX - bounds.left) * w / bounds.width;
      show(Math.round((position-left) * (visible.length-1) / (right-left)), true);
    }
    svg.addEventListener('pointermove', atPointer);
    svg.addEventListener('pointerdown', atPointer);
    svg.addEventListener('pointerleave', () => { if (document.activeElement !== svg) show(active, false); });
    svg.addEventListener('blur', () => show(active, false));
    svg.addEventListener('focus', () => show(active, true));
    svg.addEventListener('keydown', event => {
      const keys = {ArrowLeft:active-1, ArrowDown:active-1, ArrowRight:active+1,
        ArrowUp:active+1, Home:0, End:visible.length-1, PageUp:active+5, PageDown:active-5};
      if (Object.hasOwn(keys, event.key)) {
        event.preventDefault();
        show(keys[event.key], true);
      }
    });
    const hadFocus = chart.contains(document.activeElement);
    chart.replaceChildren(svg);
    show(active, false);
    if (hadFocus) svg.focus({preventScroll:true});
  }
  function csvCell(value) {
    const string = String(value);
    return /[",\r\n]/.test(string) ? '"' + string.replaceAll('"', '""') + '"' : string;
  }
  function downloads(data) {
    const rows = visible.map(([year, value]) => ({
      serie:indicator.value, indicador:data.name, anio:year, valor:value, unidad:data.unit,
      naturaleza:officialNature(year), tabla:data.table, pagina:data.page, linea_fuente_txt:data.line,
      fila_original:data.original, transformacion:data.transform === 'directa' ? 'transcripción directa' : data.transform
    }));
    const headers = Object.keys(rows[0]);
    const csv = [headers, ...rows.map(row => headers.map(k => row[k]))].map(row => row.map(csvCell).join(',')).join('\r\n');
    for (const [ext, content, type] of [
      ['csv', '\ufeff'+csv+'\r\n', 'text/csv;charset=utf-8'], ['json', JSON.stringify(rows, null, 2)+'\n', 'application/json']
    ]) {
      if (urls[ext]) URL.revokeObjectURL(urls[ext]);
      urls[ext] = URL.createObjectURL(new Blob([content], {type}));
      const a = byId('atlas-'+ext);
      a.href = urls[ext];
      a.download = indicator.value+'-'+start.value+'-'+end.value+'.'+ext;
    }
  }
  function render(updateAddress) {
    const key = indicator.value;
    const d = series[key];
    visible = d.points.filter(([year]) => year >= Number(start.value) && year <= Number(end.value));
    for (const o of start.options) o.disabled = Number(o.value) > Number(end.value);
    for (const o of end.options) o.disabled = Number(o.value) < Number(start.value);
    active = 0;
    const [firstYear, firstValue] = visible[0];
    const [lastYear, lastValue] = visible.at(-1);
    const diff = lastValue - firstValue;
    const period = firstYear === lastYear ? String(firstYear) : firstYear+'–'+lastYear;
    byId('series-title').textContent = d.name;
    byId('series-unit').textContent = d.unit+' · '+period;
    const metrics = [setMetric(String(firstYear), format.format(firstValue), nature(firstYear))];
    if (visible.length > 1) {
      metrics.push(setMetric(String(lastYear), format.format(lastValue), nature(lastYear)),
        setMetric('Diferencia', (diff > 0 ? '+' : '')+format.format(diff), unitDifference(d.unit)));
    }
    byId('atlas-metrics').replaceChildren(...metrics);
    byId('atlas-reading').textContent = interpretation[key];
    byId('series-source').textContent = 'Fuente: Plan Venezuela Renace, noviembre de 2026, tabla '+d.table+', p. '+d.page+'.';
    const sourceLink = element('a', 'Consultar fila y signo original');
    sourceLink.href = '#atlas-source';
    sourceLink.addEventListener('click', () => { byId('atlas-source').open = true; });
    byId('series-source').append(' ', sourceLink);
    byId('atlas-caption').textContent = d.name+' · '+d.unit+' · '+period+'. Fuente: Venezuela Renace, tabla '+d.table+', p. '+d.page+'.';
    byId('series-table').replaceChildren(...visible.map(([year, value]) => {
      const tr = element('tr'), th = element('th', year);
      th.scope = 'row';
      tr.append(th, element('td', nature(year)), element('td', format.format(value)));
      return tr;
    }));
    const positive = d.transform === 'magnitud positiva';
    byId('atlas-source-description').textContent = sourceNames[d.table]+'. Fila «'+d.original+'», línea '+d.line+
      ' del texto suministrado. Valores del período con el signo de la fuente, en '+d.unit+'. '+
      (positive ? 'En el Plan, los paréntesis indican débitos. La gráfica y los archivos de series presentan su valor absoluto.' : 'La extracción conserva el signo de cada celda.');
    byId('atlas-source-row').replaceChildren(...visible.map(([year, value]) => {
      const pair = element('div');
      pair.append(element('dt', year), element('dd', format.format(positive ? -value : value)));
      return pair;
    }));
    const n = related[key], num = String(n).padStart(2,'0');
    const link = element('a', 'Cap. '+num+' · '+chapterNames[n]);
    link.href = 'capitulos/'+num+'.html';
    const li = element('li');
    li.append(link);
    byId('atlas-chapters').replaceChildren(li);
    byId('atlas-status').textContent = visible.length+' observaciones · '+period;
    byId('atlas-status').className = 'atlas-visually-hidden';
    byId('atlas-figure').hidden = false;
    byId('atlas-detail').hidden = false;
    drawChart();
    downloads(d);
    if (updateAddress) {
      const url = new URL(location.href);
      url.searchParams.set('serie', key);
      url.searchParams.set('desde', start.value);
      url.searchParams.set('hasta', end.value);
      history.replaceState(null, '', url);
    }
  }
  async function init() {
    try {
      const response = await fetch('datos/series.json');
      if (!response.ok) throw new Error('HTTP '+response.status);
      series = await response.json();
      indicator.replaceChildren();
      for (const table of [29,28,27,30]) {
        const group = element('optgroup');
        group.label = 'Tabla '+table+' · '+sourceNames[table];
        for (const [key, data] of Object.entries(series)) {
          if (data.table === table) group.append(new Option(data.name+' · '+data.unit, key));
        }
        indicator.append(group);
      }
      const requested = initial.get('serie');
      indicator.value = Object.hasOwn(series, requested) ? requested : 'non_oil_pct';
      chooseYears(initial.get('desde'), initial.get('hasta'));
      [indicator,start,end].forEach(select => { select.disabled = false; });
      indicator.addEventListener('change', () => { chooseYears(null, null); render(true); syncCategoryPills(); });
      start.addEventListener('change', () => render(true));
      end.addEventListener('change', () => render(true));
      const catGroups = {
        non_oil_pct: ['non_oil_pct', 'non_oil_usd', 'other_usd'],
        vat_pct: ['vat_pct', 'income_pct', 'tariff_pct', 'vat_usd', 'income_usd'],
        inflation: ['inflation'],
        primary_usd: ['primary_usd'],
        exports: ['exports', 'imports', 'non_oil_exports', 'non_oil_imports'],
        tariff_usd: ['tariff_usd', 'tariff_pct'],
        fdi: ['fdi', 'gdp', 'non_oil_real']
      };
      const catButtons = [...document.querySelectorAll('.cat-pill')];
      function syncCategoryPills() {
        const cur = indicator.value;
        catButtons.forEach(btn => {
          const list = catGroups[btn.dataset.serie] || [];
          btn.setAttribute('aria-pressed', String(list.includes(cur)));
        });
      }
      catButtons.forEach(btn => {
        btn.addEventListener('click', () => {
          if (Object.hasOwn(series, btn.dataset.serie)) {
            indicator.value = btn.dataset.serie;
            chooseYears(null, null);
            render(true);
            syncCategoryPills();
          }
        });
      });
      render(false);
      syncCategoryPills();
      let chartWidth = chart.clientWidth;
      new ResizeObserver(() => {
        if (drawScheduled || chart.clientWidth === chartWidth) return;
        drawScheduled = true;
        requestAnimationFrame(() => { chartWidth = chart.clientWidth; drawChart(); drawScheduled = false; });
      }).observe(chart);
    } catch {
      byId('atlas-status').className = '';
      byId('atlas-status').textContent = 'No se pudo cargar el explorador. Los enlaces de la base completa permiten consultar los valores en CSV y JSON.';
    }
  }
  init();
})();
