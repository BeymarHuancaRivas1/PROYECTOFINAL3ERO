
window.Odontograma = window.Odontograma || (function () {
  const CARAS_TXT = { V: 'Vestibular', L: 'Lingual / Palatino', M: 'Mesial', D: 'Distal', O: 'Oclusal / Incisal' };
  const CARA_EST = { '': 'Sano', caries: 'Caries', obturado: 'Obturado', sellante: 'Sellante', defectuosa: 'Rest. defectuosa' };
  const PIEZA_EST = { '': 'Presente', ausente: 'Ausente', extraccion: 'Extracción indicada', corona: 'Corona',
    endodoncia: 'Endodoncia (TC)', implante: 'Implante', protesis: 'Prótesis', erupcion: 'En erupción' };
  const CODIGO = { ausente: 'AU', extraccion: 'EX', corona: 'CO', endodoncia: 'TC', implante: 'IM', protesis: 'PR', erupcion: 'ER' };
  const CARA_TOOLS = ['caries', 'obturado', 'sellante', 'defectuosa'];
  const COLOR_CARA = { caries: '#D92D20', obturado: '#1D5FBF', sellante: '#2E7D5B', defectuosa: '#D08A12' };

  function nombrePieza(n) {
    const q = Math.floor(n / 10), p = n % 10, temp = q >= 5;
    const perm = ['', 'Incisivo central', 'Incisivo lateral', 'Canino', 'Primer premolar', 'Segundo premolar', 'Primer molar', 'Segundo molar', 'Tercer molar'];
    const tmp = ['', 'Incisivo central', 'Incisivo lateral', 'Canino', 'Primer molar', 'Segundo molar'];
    const lado = { 1: 'superior derecho', 2: 'superior izquierdo', 3: 'inferior izquierdo', 4: 'inferior derecho' }[temp ? q - 4 : q];
    return `${(temp ? tmp : perm)[p]} ${lado}${temp ? ' (temporal)' : ''}`;
  }


  function regionACara(n, r) {
    const q = Math.floor(n / 10), sup = [1, 2, 5, 6].includes(q), izqGrafico = [1, 4, 5, 8].includes(q);
    if (r === 'center') return 'O';
    if (r === 'top') return sup ? 'V' : 'L';
    if (r === 'bottom') return sup ? 'L' : 'V';
    if (r === 'right') return izqGrafico ? 'M' : 'D';
    if (r === 'left') return izqGrafico ? 'D' : 'M';
  }
  function caraARegion(n, c) {
    for (const r of ['top', 'bottom', 'left', 'right', 'center']) if (regionACara(n, r) === c) return r;
  }

  function init(uid) {
    const root = document.getElementById(uid);
    if (!root) return;
    const editable = root.dataset.editable === '1';
    let data = {};
    try { data = JSON.parse(document.getElementById(uid + '-data').textContent) || {}; } catch (e) { data = {}; }
    const input = root.querySelector('[data-odo-input]');
    let tool = 'caries', sel = null;
    const $ = s => root.querySelector(s);

    function get(n) { return data[n] || (data[n] = { estado: '', caras: {}, obs: '' }); }
    function limpiar() {
      for (const k of Object.keys(data)) {
        const d = data[k];
        if (!d.estado && !d.obs && (!d.caras || !Object.keys(d.caras).length)) delete data[k];
      }
    }
    function sync() { limpiar(); if (input) input.value = JSON.stringify(data); }

    function pintar(el) {
      const n = +el.dataset.n, d = data[n] || { estado: '', caras: {} };
      el.querySelectorAll('[data-r]').forEach(p => {
        const v = d.caras && d.caras[regionACara(n, p.dataset.r)];
        // Estilos en línea: así también se ven al exportar a PDF
        p.style.fill = v ? COLOR_CARA[v] : '#fff';
        p.style.stroke = '#8C96A3';
        p.style.strokeWidth = '1.2';
        p.dataset.v = v || '';
      });
      const g = el.querySelector('.mark');
      const e = d.estado;
      g.innerHTML =
        e === 'ausente' ? '<path d="M4 4L36 36M36 4L4 36" stroke="#6B7785" stroke-width="3"/>' :
        e === 'extraccion' ? '<path d="M4 4L36 36M36 4L4 36" stroke="#D92D20" stroke-width="3"/>' :
        e === 'corona' ? '<circle cx="20" cy="20" r="18.5" fill="none" stroke="#1D5FBF" stroke-width="2.5"/>' :
        e === 'implante' ? '<circle cx="20" cy="20" r="18.5" fill="none" stroke="#2E7D5B" stroke-width="2.5" stroke-dasharray="4 3"/>' :
        e === 'endodoncia' ? '<path d="M20 4V36" stroke="#1D5FBF" stroke-width="3"/>' :
        e === 'protesis' ? '<path d="M1 6H39M1 34H39" stroke="#1D5FBF" stroke-width="2.5"/>' :
        e === 'erupcion' ? '<path d="M20 34V8M13 15L20 8L27 15" stroke="#2C6E9B" stroke-width="2.5" fill="none"/>' : '';
      const code = el.querySelector('[data-code]');
      if (code) {
        code.textContent = CODIGO[e] || '';
        code.style.color = e === 'extraccion' ? '#D92D20' : (e === 'erupcion' ? '#2C6E9B' : '#1D5FBF');
      }
      el.title = `Pieza ${n} · ${nombrePieza(n)}${d.obs ? ' · ' + d.obs : ''}`;
    }

    function panel() {
      const empty = $('[data-p-empty]'), body = $('[data-p-body]');
      if (!body) return;
      if (!sel) { empty.classList.remove('hidden'); body.classList.add('hidden'); return; }
      empty.classList.add('hidden'); body.classList.remove('hidden');
      const d = data[sel] || { estado: '', caras: {}, obs: '' };
      $('[data-p-num]').textContent = sel;
      $('[data-p-name]').textContent = nombrePieza(sel);
      const alerta = d.estado === 'extraccion' || Object.values(d.caras || {}).includes('caries');
      $('[data-p-box]').classList.toggle('warn', alerta);
      const caras = $('[data-p-caras]');
      caras.innerHTML = '';
      for (const c of ['O', 'M', 'D', 'V', 'L']) {
        const v = (d.caras || {})[c] || '';
        const row = document.createElement('div');
        row.className = 'flex between';
        row.style.marginBottom = '6px';
        if (editable) {
          row.innerHTML = `<span class="small">${CARAS_TXT[c]}</span><select class="input" style="width:140px;padding:5px 8px;font-size:12.5px">${Object.entries(CARA_EST).map(([k, t]) => `<option value="${k}" ${k === v ? 'selected' : ''}>${t}</option>`).join('')}</select>`;
          row.querySelector('select').onchange = ev => {
            const dd = get(sel);
            if (ev.target.value) dd.caras[c] = ev.target.value; else delete dd.caras[c];
            refrescar();
          };
        } else {
          row.innerHTML = `<span class="small">${CARAS_TXT[c]}</span><span class="badge ${v ? (v === 'caries' ? 'b-rose' : v === 'obturado' ? 'b-blue' : v === 'sellante' ? 'b-green' : 'b-amber') : 'b-gray'}">${CARA_EST[v]}</span>`;
        }
        caras.appendChild(row);
      }
      if (editable) {
        $('[data-p-estado]').value = d.estado || '';
        $('[data-p-obs]').value = d.obs || '';
      } else {
        $('[data-p-estado-txt]').textContent = PIEZA_EST[d.estado || ''];
        $('[data-p-obs-txt]').textContent = d.obs || 'Sin observaciones';
      }
    }

    function refrescar() {
      root.querySelectorAll('.tooth').forEach(el => {
        pintar(el);
        el.classList.toggle('sel', +el.dataset.n === sel);
      });
      panel(); sync();
    }

    root.querySelectorAll('.tooth').forEach(el => {
      if (!editable) el.classList.add('ro');
      el.addEventListener('click', ev => {
        const n = +el.dataset.n;
        sel = n;
        if (editable && tool !== 'seleccionar') {
          const d = get(n);
          const r = ev.target.dataset && ev.target.dataset.r;
          if (tool === 'borrar') {
            // Sobre una superficie pintada borra esa cara; en otro caso limpia toda la pieza
            const c = r ? regionACara(n, r) : null;
            if (c && d.caras[c]) delete d.caras[c]; else { d.estado = ''; d.caras = {}; }
          } else if (CARA_TOOLS.includes(tool)) {
            if (r) {
              const c = regionACara(n, r);
              d.caras[c] = d.caras[c] === tool ? undefined : tool;
              if (!d.caras[c]) delete d.caras[c];
            }
          } else {
            d.estado = d.estado === tool ? '' : tool;
          }
        }
        refrescar();
      });
    });

    root.querySelectorAll('[data-tool]').forEach(b => b.addEventListener('click', () => {
      tool = b.dataset.tool;
      root.querySelectorAll('[data-tool]').forEach(x => x.classList.toggle('active', x === b));
    }));
    if (editable) {
      const est = $('[data-p-estado]'), obs = $('[data-p-obs]');
      est && est.addEventListener('change', () => { if (sel) { get(sel).estado = est.value; refrescar(); } });
      obs && obs.addEventListener('input', () => { if (sel) { get(sel).obs = obs.value; sync(); const el = root.querySelector(`.tooth[data-n="${sel}"]`); el && pintar(el); } });
    }
    refrescar();
  }

  return { init, nombrePieza };
})();
