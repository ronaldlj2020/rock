# Buscador del TC peruano desde tu PC

Este repositorio incluye un comando simple para buscar en la web del Tribunal Constitucional del Perú (`tc.gob.pe`) desde terminal.

## Requisitos

- Python 3.10+

## Uso rápido

```bash
python3 tc_buscar.py "precedente vinculante"
```

También puedes abrir la búsqueda directamente en navegador:

```bash
python3 tc_buscar.py "hábeas corpus" --abrir
```

Limitar cantidad de resultados:

```bash
python3 tc_buscar.py "amparo" --limite 5
```

## Qué hace

- Construye una URL de búsqueda tipo `https://www.tc.gob.pe/?s=<consulta>`.
- Si no usas `--abrir`, descarga la página de resultados y extrae títulos/enlaces principales para mostrarlos en consola.
- Si el sitio no responde, te muestra la URL para abrirla manualmente.

