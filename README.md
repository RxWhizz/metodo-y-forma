# Método y Forma: landing page

Página de una sola sección para **Método y Forma**, un servicio de asesoría de tesis y edición de figuras científicas para estudiantes de licenciatura y posgrado en México y Latinoamérica.

- Sitio publicado: https://rxwhizz.github.io/metodo-y-forma/
- Contacto: todos los botones llevan al Instagram [@metodologia_y_forma](https://www.instagram.com/metodologia_y_forma/).

Está hecha con HTML y CSS estáticos. La página no usa JavaScript (solo la prueba de `pruebas/` lo usa), frameworks, fuentes externas ni rastreadores, y no necesita compilarse.

## Estructura

```
index.html                    Todo el contenido de la página
assets/css/estilos.css        Estilos (colores y fuentes en :root)
assets/img/favicon.svg        Ícono de la pestaña
assets/img/apple-touch-icon.png  Ícono para iPhone/iPad (180×180)
assets/img/og.png             Imagen para compartir en redes (1200×630)
assets/img/grafica-antes.svg  Muestra "Antes" (generada)
assets/img/grafica-despues.svg  Muestra "Después" (generada)
herramientas/generar_graficas.py  Genera las dos gráficas desde los mismos datos
herramientas/og.html          Plantilla de la imagen para compartir
herramientas/icono.html       Plantilla del apple-touch-icon
pruebas/revision.js           Revisión automática en la consola del navegador
```

Todas las rutas son relativas, así que el sitio funciona tanto en la raíz de un dominio como en una subcarpeta (por ejemplo, `/metodo-y-forma/`). Las únicas URL absolutas son `canonical`, `og:url` y `og:image`, porque las redes sociales las necesitan así. Si cambias de dominio, actualízalas en el `<head>` de `index.html`.

## Ver la página en tu computadora

Abre `index.html` con doble clic, o levanta un servidor local:

```
python -m http.server 8000
```

y abre http://localhost:8000/.

## Editar el contenido

- **Textos:** edítalos directamente en `index.html`. Cada sección está marcada con un comentario (`<!-- 1. Portada -->`, `<!-- 2. Servicios -->`, etc.).
- **Enlace de contacto:** busca `https://www.instagram.com/metodologia_y_forma/` y reemplázalo en todos los lugares donde aparece (botón de portada, botón de contacto y pie de página).
- **Colores y tipografía:** cambia las variables al inicio de `assets/css/estilos.css` (`--tinta`, `--papel`, `--acento`, `--serif`, `--sans`…).
- **Servicios:** cada servicio es un `<li class="servicio">` dentro de `<ol class="servicios">`. La numeración (01, 02…) se pone sola.

### Reglas del contenido

- No publicar correo ni teléfono personal; el contacto es solo por mensaje directo en Instagram.
- No inventar precios, testimonios, clientes ni resultados.
- La muestra de antes y después usa **datos sintéticos** y debe seguir rotulada así.

## Cambiar la gráfica de muestra

Las dos versiones salen del mismo script, así que siempre tienen los mismos puntos y la misma escala:

1. Edita `TIEMPO` y `SERIES` en `herramientas/generar_graficas.py`.
2. Ejecuta `python herramientas/generar_graficas.py` desde la raíz del repositorio.
3. El script imprime las filas de la tabla «Ver los datos sintéticos»: pégalas en el `<tbody>` de `index.html`.
4. Actualiza el texto alternativo (`alt`) de la imagen «Después» si cambiaron los valores finales.

Solo cambia el estilo en las funciones `antes()` y `despues()`. No toques los datos en una sola de ellas.

## Regenerar la imagen para compartir y el ícono

Las imágenes se generan con Edge o Chrome en modo sin ventana (en Windows, ajusta la ruta del navegador):

```
msedge --headless=new --hide-scrollbars --window-size=1200,630 --screenshot=assets/img/og.png herramientas/og.html
msedge --headless=new --hide-scrollbars --window-size=180,180 --screenshot=assets/img/apple-touch-icon.png herramientas/icono.html
```

Algunos navegadores requieren la ruta absoluta (`file:///…`) del HTML. Facebook y WhatsApp guardan en caché la vista previa; para refrescarla, usa el [depurador de Facebook](https://developers.facebook.com/tools/debug/).

## Probar

1. Abre la página (en local o publicada) a 360 px de ancho y a ancho de escritorio.
2. Pega el contenido de `pruebas/revision.js` en la consola del navegador. Debe devolver:
   - `scrollHorizontal: false`
   - `recursosRotos: []`
   - `anclasRotas: []`
   - `todosAInstagram: true`
   - `correoOTelefono: false`
   - `mismosPuntos: true` (18 y 18)
   - `tablaCoincide: true`
   - `ctaVisibleAlCargar: true`
3. Recorre la página con la tecla Tab: el primer elemento es «Saltar al contenido» y todos los enlaces muestran un contorno de foco visible.

## Desplegar

### GitHub Pages (actual)

La página se publica desde la rama `main`, carpeta raíz (`/`). Cada `git push` a `main` la actualiza en uno o dos minutos:

```
git add .
git commit -m "Describe el cambio"
git push
```

Para configurarlo en otro repositorio, ve a **Settings → Pages → Build and deployment**, elige *Deploy from a branch*, selecciona `main` y `/ (root)`. El archivo `.nojekyll` evita que GitHub procese el sitio con Jekyll.

### Otro hosting

Sube el contenido del repositorio tal cual a Netlify, Cloudflare Pages o cualquier hosting con cPanel; no hace falta ninguna configuración. Después actualiza las URL absolutas del `<head>`.
