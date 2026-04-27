#!/usr/bin/env python3
"""Buscador simple para contenidos del Tribunal Constitucional del Perú (tc.gob.pe)."""

from __future__ import annotations

import argparse
import html
import re
import sys
import urllib.parse
import urllib.request
import webbrowser

TC_SEARCH_BASE = "https://www.tc.gob.pe/?s="


def build_search_url(query: str) -> str:
    return f"{TC_SEARCH_BASE}{urllib.parse.quote_plus(query)}"


def clean_text(value: str) -> str:
    value = re.sub(r"<[^>]+>", "", value)
    value = html.unescape(value)
    return " ".join(value.split())


def parse_results(page_html: str) -> list[tuple[str, str]]:
    """Extrae pares (titulo, url) de una página de resultados de WordPress."""
    pattern = re.compile(
        r"<h2[^>]*class=[\"']entry-title[^>]*>\s*<a[^>]*href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>",
        flags=re.IGNORECASE | re.DOTALL,
    )

    results: list[tuple[str, str]] = []
    for url, raw_title in pattern.findall(page_html):
        title = clean_text(raw_title)
        if title and url:
            results.append((title, url))
    return results


def fetch_results(query: str, timeout: int = 20) -> list[tuple[str, str]]:
    search_url = build_search_url(query)
    request = urllib.request.Request(
        search_url,
        headers={
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) tc-buscar/1.0",
            "Accept-Language": "es-PE,es;q=0.9,en;q=0.8",
        },
    )

    with urllib.request.urlopen(request, timeout=timeout) as response:
        body = response.read().decode("utf-8", errors="replace")

    return parse_results(body)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Busca contenido en la web del TC peruano desde la terminal."
    )
    parser.add_argument("query", help="Texto a buscar, por ejemplo: hábeas corpus")
    parser.add_argument(
        "--abrir",
        action="store_true",
        help="Abre la búsqueda en el navegador en vez de imprimir resultados.",
    )
    parser.add_argument(
        "--limite",
        type=int,
        default=10,
        help="Número máximo de resultados a mostrar (por defecto: 10).",
    )

    args = parser.parse_args()
    search_url = build_search_url(args.query)

    if args.abrir:
        print(f"Abriendo: {search_url}")
        webbrowser.open(search_url)
        return 0

    try:
        results = fetch_results(args.query)
    except Exception as exc:  # noqa: BLE001
        print("No se pudo consultar la web del TC.", file=sys.stderr)
        print(f"Error: {exc}", file=sys.stderr)
        print(f"Prueba abrir manualmente: {search_url}", file=sys.stderr)
        return 1

    if not results:
        print("No se encontraron resultados en la página del TC.")
        print(f"URL consultada: {search_url}")
        return 0

    limit = max(args.limite, 1)
    print(f"Resultados para: {args.query}\n")
    for idx, (title, url) in enumerate(results[:limit], start=1):
        print(f"{idx:>2}. {title}")
        print(f"    {url}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
