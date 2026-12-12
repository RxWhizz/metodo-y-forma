"""Genera las dos versiones de la gráfica de muestra (antes y después).

Ambas salen de los MISMOS datos sintéticos y de la MISMA escala y área de
trazado, así que cada punto queda en la misma coordenada en las dos figuras.
Solo cambian tipografía, ejes, rejilla, colores, marcadores y leyenda.

Uso (desde la raíz del repositorio):
    python herramientas/generar_graficas.py
"""
from pathlib import Path

# --- Datos sintéticos (inventados para la demostración; no son de un cliente) ---
TIEMPO = [0, 5, 10, 15, 20, 30, 40, 50, 60]  # min
SERIES = {
    "Control":     [0.05, 0.11, 0.17, 0.21, 0.26, 0.30, 0.33, 0.35, 0.36],
    "Tratamiento": [0.04, 0.20, 0.37, 0.50, 0.61, 0.74, 0.82, 0.86, 0.88],
}

# --- Escala y área de trazado compartidas ---
W, H = 480, 340
X0, X1 = 72, 448      # píxeles del eje x
Y0, Y1 = 286, 34      # píxeles del eje y (abajo, arriba)
XMIN, XMAX = 0, 60
YMIN, YMAX = 0.0, 1.0


def px(x):
    return X0 + (x - XMIN) / (XMAX - XMIN) * (X1 - X0)


def py(y):
    return Y0 + (y - YMIN) / (YMAX - YMIN) * (Y1 - Y0)


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def puntos(nombre):
    return [(t, v, px(t), py(v)) for t, v in zip(TIEMPO, SERIES[nombre])]


def polilinea(nombre):
    return " ".join(f"{f(x)},{f(y)}" for _, _, x, y in puntos(nombre))


def marca_datos(serie, t, v):
    return f'data-serie="{serie}" data-x="{t}" data-y="{v}"'


def antes():
    s = []
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
             f'role="img" aria-labelledby="t d">')
    s.append('<title id="t">Gráfica antes de la edición</title>')
    s.append('<desc id="d">Versión original con datos sintéticos: ejes sin unidades, '
             'texto pequeño y leyenda encima de los datos.</desc>')
    s.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
    s.append(f'<rect x="{X0}" y="{Y1}" width="{X1 - X0}" height="{Y0 - Y1}" '
             'fill="#e9e9e9" stroke="#000" stroke-width="1"/>')
    g = 'font-family="Arial, sans-serif" font-size="9" fill="#9a9a9a"'
    # Rejilla densa
    for i in range(0, 11):
        y = py(i / 10)
        s.append(f'<line x1="{X0}" x2="{X1}" y1="{f(y)}" y2="{f(y)}" stroke="#fff" stroke-width="1"/>')
        s.append(f'<text x="{X0 - 4}" y="{f(y + 3)}" text-anchor="end" {g}>{i / 10:.2f}</text>')
    for t in range(0, 61, 5):
        x = px(t)
        s.append(f'<line x1="{f(x)}" x2="{f(x)}" y1="{Y1}" y2="{Y0}" stroke="#fff" stroke-width="1"/>')
        s.append(f'<text x="{f(x)}" y="{Y0 + 11}" text-anchor="middle" {g}>{t}</text>')
    s.append(f'<text x="{(X0 + X1) / 2}" y="{H - 22}" text-anchor="middle" {g}>t</text>')
    s.append(f'<text x="22" y="{(Y0 + Y1) / 2}" text-anchor="middle" {g}>Y</text>')
    s.append(f'<text x="{(X0 + X1) / 2}" y="22" text-anchor="middle" {g}>Figura 1</text>')
    colores = {"Control": "#00c000", "Tratamiento": "#ff0000"}
    for nombre, color in colores.items():
        s.append(f'<polyline points="{polilinea(nombre)}" fill="none" stroke="{color}" stroke-width="1"/>')
        for t, v, x, y in puntos(nombre):
            s.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="3" fill="{color}" {marca_datos(nombre, t, v)}/>')
    # Leyenda en caja, encima de los datos
    lx, ly = X0 + 8, Y1 + 8
    s.append(f'<rect x="{lx}" y="{ly}" width="74" height="34" fill="#fff" stroke="#000" stroke-width="0.6"/>')
    for i, (nombre, color) in enumerate(colores.items()):
        yy = ly + 12 + i * 13
        s.append(f'<circle cx="{lx + 9}" cy="{yy - 3}" r="3" fill="{color}"/>')
        s.append(f'<text x="{lx + 17}" y="{yy}" {g}>serie{i + 1}</text>')
    s.append('</svg>')
    return "\n".join(s) + "\n"


def despues():
    s = []
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
             f'role="img" aria-labelledby="t d">')
    s.append('<title id="t">Gráfica después de la edición</title>')
    s.append('<desc id="d">Mismos datos sintéticos y misma escala: tiempo en minutos de 0 a 60 '
             'y respuesta en unidades arbitrarias de 0 a 1. Tratamiento con círculos azules, '
             'control con cuadrados naranjas, etiquetados al final de cada línea.</desc>')
    s.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
    fam = 'font-family="Helvetica Neue, Arial, sans-serif"'
    tick = f'{fam} font-size="13" fill="#3b4250"'
    # Rejilla suave solo en valores clave
    for v in (0.5, 1.0):
        y = py(v)
        s.append(f'<line x1="{X0}" x2="{X1}" y1="{f(y)}" y2="{f(y)}" stroke="#e3e5ea" stroke-width="1"/>')
    for v in (0.0, 0.5, 1.0):
        y = py(v)
        etiqueta = f"{v:.1f}".replace(".", ",") if v else "0"
        s.append(f'<text x="{X0 - 8}" y="{f(y + 4.5)}" text-anchor="end" {tick}>{etiqueta}</text>')
    for t in (0, 15, 30, 45, 60):
        x = px(t)
        s.append(f'<line x1="{f(x)}" x2="{f(x)}" y1="{Y0}" y2="{Y0 + 5}" stroke="#3b4250" stroke-width="1"/>')
        s.append(f'<text x="{f(x)}" y="{Y0 + 21}" text-anchor="middle" {tick}>{t}</text>')
    # Ejes
    s.append(f'<line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="#3b4250" stroke-width="1.2"/>')
    s.append(f'<line x1="{X0}" x2="{X0}" y1="{Y1}" y2="{Y0}" stroke="#3b4250" stroke-width="1.2"/>')
    lab = f'{fam} font-size="14" font-weight="600" fill="#1b2230"'
    s.append(f'<text x="{(X0 + X1) / 2}" y="{H - 8}" text-anchor="middle" {lab}>Tiempo (min)</text>')
    s.append(f'<text transform="translate(20 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle" {lab}>'
             'Respuesta (u. a.)</text>')
    estilos = {"Tratamiento": ("#1f5f8b", "circulo"), "Control": ("#b8541a", "cuadrado")}
    for nombre, (color, forma) in estilos.items():
        s.append(f'<polyline points="{polilinea(nombre)}" fill="none" stroke="{color}" '
                 'stroke-width="2" stroke-linejoin="round"/>')
        for t, v, x, y in puntos(nombre):
            md = marca_datos(nombre, t, v)
            if forma == "circulo":
                s.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="4.5" fill="{color}" stroke="#fff" '
                         f'stroke-width="1.2" {md}/>')
            else:
                s.append(f'<rect x="{f(x - 4)}" y="{f(y - 4)}" width="8" height="8" fill="{color}" '
                         f'stroke="#fff" stroke-width="1.2" {md}/>')
        _, _, xf, yf = puntos(nombre)[-1]
        s.append(f'<text x="{f(xf - 4)}" y="{f(yf - 12)}" text-anchor="end" {fam} font-size="13" '
                 f'font-weight="600" fill="{color}">{nombre}</text>')
    s.append('</svg>')
    return "\n".join(s) + "\n"


def tabla_html():
    filas = "\n".join(
        f"          <tr><td>{t}</td><td>{f'{c:.2f}'.replace('.', ',')}</td>"
        f"<td>{f'{r:.2f}'.replace('.', ',')}</td></tr>"
        for t, c, r in zip(TIEMPO, SERIES["Control"], SERIES["Tratamiento"])
    )
    return filas


if __name__ == "__main__":
    raiz = Path(__file__).resolve().parent.parent
    (raiz / "assets/img/grafica-antes.svg").write_text(antes(), encoding="utf-8")
    (raiz / "assets/img/grafica-despues.svg").write_text(despues(), encoding="utf-8")
    print("Gráficas generadas. Filas para la tabla de datos del index.html:")
    print(tabla_html())
