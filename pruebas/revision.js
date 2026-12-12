/* Revisión rápida de la landing. Pégalo en la consola del navegador con la
   página abierta (local o publicada). Devuelve un objeto con los resultados. */
(async () => {
  const IG = 'https://www.instagram.com/metodologia_y_forma/';
  const r = {};

  r.scrollHorizontal = document.documentElement.scrollWidth > innerWidth;

  // Recursos y enlaces locales
  const urls = new Set();
  document.querySelectorAll('img[src], link[href], script[src]').forEach(el => {
    const u = el.src || el.href;
    if (u && u.startsWith(location.origin)) urls.add(u);
  });
  r.recursosRotos = [];
  for (const u of urls) {
    const res = await fetch(u, { cache: 'no-store' });
    if (!res.ok) r.recursosRotos.push(u + ' → ' + res.status);
  }
  r.imagenesSinCargar = [...document.images].filter(i => !i.complete || !i.naturalWidth).map(i => i.src);
  r.imagenesSinAlt = [...document.images].filter(i => !i.hasAttribute('alt')).length;
  r.anclasRotas = [...document.querySelectorAll('a[href^="#"]')]
    .map(a => a.getAttribute('href')).filter(h => h.length > 1 && !document.getElementById(h.slice(1)));

  // Enlaces externos: solo Instagram, sin correo ni teléfono
  const externos = [...document.querySelectorAll('a[href]')].filter(a => !a.getAttribute('href').startsWith('#'));
  r.enlacesExternos = [...new Set(externos.map(a => a.href))];
  r.todosAInstagram = externos.every(a => a.href === IG && a.target === '_blank' && /noopener/.test(a.rel));
  r.botonesPrincipales = [...document.querySelectorAll('a.boton')].map(a => [a.textContent.trim().replace(/\s+/g, ' '), a.href]);
  r.correoOTelefono = /mailto:|tel:|wa\.me|@[a-z0-9-]+\.(com|mx|net)/i.test(document.documentElement.outerHTML);

  // Portada: botón visible sin desplazarse
  const cta = document.querySelector('.portada .boton').getBoundingClientRect();
  r.ctaVisibleAlCargar = cta.bottom <= innerHeight && cta.top >= 0;

  // Gráficas: mismos puntos en ambas versiones
  const pts = async f => {
    const t = await (await fetch(f, { cache: 'no-store' })).text();
    const d = new DOMParser().parseFromString(t, 'image/svg+xml');
    return [...d.querySelectorAll('[data-serie]')].map(e => {
      const x = e.tagName === 'rect' ? +e.getAttribute('x') + 4 : +e.getAttribute('cx');
      const y = e.tagName === 'rect' ? +e.getAttribute('y') + 4 : +e.getAttribute('cy');
      return `${e.dataset.serie}|${e.dataset.x}|${e.dataset.y}|${x.toFixed(1)}|${y.toFixed(1)}`;
    }).sort();
  };
  const a = await pts('assets/img/grafica-antes.svg');
  const b = await pts('assets/img/grafica-despues.svg');
  r.puntosAntes = a.length;
  r.puntosDespues = b.length;
  r.mismosPuntos = a.length > 0 && JSON.stringify(a) === JSON.stringify(b);
  r.etiquetasDatosSinteticos = [...document.querySelectorAll('#muestra .sello')].filter(s => s.textContent.trim() === 'Datos sintéticos').length;

  // Tabla coincide con los datos de las gráficas
  const filas = [...document.querySelectorAll('#muestra tbody tr')].map(tr => [...tr.cells].map(c => c.textContent.replace(',', '.')));
  const deTabla = filas.flatMap(([t, c, tr]) => [`Control|${+t}|${+c}`, `Tratamiento|${+t}|${+tr}`]).sort();
  r.tablaCoincide = JSON.stringify(deTabla) === JSON.stringify(a.map(s => s.split('|').slice(0, 3).join('|')).sort());

  // Formularios (no debe haber)
  r.formularios = document.forms.length;
  return r;
})();
