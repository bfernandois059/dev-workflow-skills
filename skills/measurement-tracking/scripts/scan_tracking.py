#!/usr/bin/env python3
"""Inventario de la medición instalada en un repositorio.

Enumera, leyendo solo archivos, dónde el repositorio carga o llama a plataformas de
medición y publicidad, dónde instala Google Tag Manager, dónde publica en el
dataLayer, dónde maneja el consentimiento y qué identificadores y variables de
entorno usa.

    python3 scripts/scan_tracking.py [RAIZ]          # informe Markdown
    python3 scripts/scan_tracking.py [RAIZ] --json   # mismo contenido en JSON

Límites, que el informe repite:

- Es solo lectura y no usa la red.
- Ve el repositorio, no el sitio: plugins de CMS, campos de código de un builder o
  etiquetas inyectadas por el hosting no aparecen aquí.
- Todo resultado es una PISTA para verificar, no un veredicto: una coincidencia
  puede estar muerta, y un patrón escrito de otra forma no aparece.
- Nunca imprime valores de variables de entorno: solo nombres y ubicaciones.
"""

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

SKIP_DIRS = {
    "node_modules", ".git", ".next", ".nuxt", ".svelte-kit", ".vercel", ".netlify",
    "dist", "build", "out", "coverage", ".turbo", ".cache", "vendor", "__pycache__",
    ".venv", "venv", ".astro",
}
TEXT_EXT = {
    ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".vue", ".svelte", ".astro",
    ".html", ".htm", ".php", ".liquid", ".twig", ".hbs", ".njk", ".md", ".mdx",
    ".json", ".toml", ".yaml", ".yml",
}
ENV_FILE = re.compile(r"^\.env(\..+)?$")
MAX_BYTES = 1_500_000

# (categoría, etiqueta, patrón)
PATTERNS = [
    ("direct", "gtag.js cargado directo", re.compile(r"googletagmanager\.com/gtag/js")),
    ("direct", "llamada a gtag()", re.compile(r"\bgtag\s*\(\s*['\"](?:config|event|js|set)['\"]")),
    ("direct", "Meta Pixel (fbevents.js)", re.compile(r"connect\.facebook\.net/[^\"'\s]*/fbevents\.js")),
    ("direct", "llamada a fbq()", re.compile(r"\bfbq\s*\(\s*['\"](?:init|track|trackCustom|consent)['\"]")),
    ("direct", "analytics.js / ga() heredado", re.compile(r"google-analytics\.com/analytics\.js|\bga\s*\(\s*['\"](?:create|send)['\"]")),
    ("direct", "paquete de analítica directa", re.compile(
        r"['\"](?:react-ga4?|react-facebook-pixel|vue-gtag|@analytics/google-analytics|"
        r"nextjs-google-analytics)['\"]")),
    ("direct", "GoogleAnalytics de @next/third-parties", re.compile(r"<GoogleAnalytics\b")),
    ("direct", "otras plataformas de etiquetas", re.compile(
        r"snap\.licdn\.com|analytics\.tiktok\.com|static\.hotjar\.com|clarity\.ms/tag|"
        r"bat\.bing\.com/bat\.js")),
    ("gtm", "snippet o script de GTM", re.compile(r"googletagmanager\.com/gtm\.js|googletagmanager\.com/ns\.html")),
    ("gtm", "GoogleTagManager de @next/third-parties", re.compile(r"<GoogleTagManager\b|sendGTMEvent\s*\(")),
    ("gtm", "paquete de GTM", re.compile(r"['\"](?:react-gtm-module|@gtm-support/[\w-]+)['\"]")),
    ("datalayer", "publicación en dataLayer", re.compile(r"\bdataLayer\s*\.\s*push\s*\(")),
    ("consent", "Consent Mode (gtag consent)", re.compile(r"['\"]consent['\"]\s*,\s*['\"](?:default|update)['\"]")),
    ("consent", "estados de Consent Mode", re.compile(r"\b(?:analytics_storage|ad_storage|ad_user_data|ad_personalization)\b")),
    ("pageview", "vista de página explícita", re.compile(r"['\"](?:page_view|PageView)['\"]")),
    ("pageview", "escucha de navegación del cliente", re.compile(
        r"\busePathname\s*\(|\brouter\.events\.on\s*\(|astro:page-load|popstate|pushState")),
    ("privacy", "URL completa enviada como dato", re.compile(
        r"(?:page_location|page_path|url)\s*:\s*(?:window\.)?location\.(?:href|search)|"
        r"(?:page_location|page_path)\s*:\s*document\.URL")),
]
ID_PATTERNS = [
    ("contenedor GTM", re.compile(r"\bGTM-[A-Z0-9]{4,10}\b")),
    ("etiqueta de Google (GA4)", re.compile(r"\bG-[A-Z0-9]{6,12}\b")),
    ("etiqueta de Google Ads", re.compile(r"\bAW-\d{6,12}\b")),
    ("etiqueta de Google (GT-)", re.compile(r"\bGT-[A-Z0-9]{6,12}\b")),
]
ENV_NAME = re.compile(
    r"\b((?:NEXT_PUBLIC_|PUBLIC_|VITE_|NUXT_PUBLIC_|REACT_APP_)?\w*"
    r"(?:GTM|GA4?|GOOGLE_ANALYTICS|MEASUREMENT|PIXEL|META|FB|GOOGLE_ADS|ADS|TAG|CONSENT|TRACKING|ANALYTICS)\w*)\b"
)
ENV_LINE = re.compile(r"^\s*(?:export\s+)?([A-Z][A-Z0-9_]*)\s*=")

CATEGORY_TITLES = {
    "direct": "Cargas o llamadas directas a plataformas",
    "gtm": "Google Tag Manager",
    "datalayer": "dataLayer",
    "consent": "Consentimiento",
    "pageview": "Vistas de página y navegación",
    "privacy": "Posibles fugas de URL",
}


def iter_files(root):
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts[:-1]):
            continue
        if not path.is_file():
            continue
        if path.suffix.lower() in TEXT_EXT or ENV_FILE.match(path.name):
            try:
                if path.stat().st_size > MAX_BYTES:
                    continue
            except OSError:
                continue
            yield path


def scan(root):
    hits = defaultdict(list)
    ids = defaultdict(set)
    env = defaultdict(set)
    for path in iter_files(root):
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        rel = str(path.relative_to(root))
        is_env = bool(ENV_FILE.match(path.name))
        for lineno, line in enumerate(text.splitlines(), 1):
            if is_env:
                m = ENV_LINE.match(line)
                if m and ENV_NAME.search(m.group(1)):
                    env[m.group(1)].add(f"{rel}:{lineno}")
                continue
            for cat, label, pat in PATTERNS:
                if pat.search(line):
                    hits[cat].append({"label": label, "where": f"{rel}:{lineno}"})
            for label, pat in ID_PATTERNS:
                for m in pat.finditer(line):
                    ids[f"{label} {m.group(0)}"].add(f"{rel}:{lineno}")
            for m in re.finditer(r"process\.env\.(\w+)|import\.meta\.env\.(\w+)", line):
                name = m.group(1) or m.group(2)
                if ENV_NAME.search(name):
                    env[name].add(f"{rel}:{lineno}")
    return hits, ids, env


def signals(hits):
    out = []
    if hits.get("direct") and hits.get("gtm"):
        out.append("Hay cargas directas y GTM a la vez: posible doble emisor.")
    elif hits.get("direct"):
        out.append("Hay cargas directas y no se encontró GTM: la medición no está centralizada.")
    if (hits.get("direct") or hits.get("gtm")) and not hits.get("consent"):
        out.append("No se encontró manejo de Consent Mode: comprobar si las etiquetas esperan autorización.")
    labels = {h["label"] for h in hits.get("pageview", [])}
    if "vista de página explícita" in labels:
        out.append("Hay vistas de página explícitas: comprobar en GA4 y Meta que no se sumen a las automáticas.")
    if hits.get("privacy"):
        out.append("Se envía la URL del navegador como dato: comprobar que se sanea antes.")
    return out


def to_markdown(root, hits, ids, env):
    lines = [f"# Inventario de medición — `{root}`", ""]
    lines += [
        "> Solo lectura, sin red. Ve el repositorio, no el sitio desplegado ni la consola.",
        "> Cada línea es una pista para verificar, no un veredicto.",
        "",
    ]
    sig = signals(hits)
    if sig:
        lines += ["## Señales", ""] + [f"- {s}" for s in sig] + [""]
    for cat, title in CATEGORY_TITLES.items():
        items = hits.get(cat, [])
        lines += [f"## {title}", ""]
        if not items:
            lines += ["_Sin coincidencias._", ""]
            continue
        grouped = defaultdict(list)
        for h in items:
            grouped[h["label"]].append(h["where"])
        for label, wheres in grouped.items():
            shown = ", ".join(f"`{w}`" for w in wheres[:12])
            more = f" y {len(wheres) - 12} más" if len(wheres) > 12 else ""
            lines.append(f"- **{label}** ({len(wheres)}): {shown}{more}")
        lines.append("")
    lines += ["## Identificadores", ""]
    if ids:
        for k in sorted(ids):
            lines.append(f"- {k}: " + ", ".join(f"`{w}`" for w in sorted(ids[k])[:8]))
    else:
        lines.append("_Sin identificadores en el repositorio (pueden venir de variables de entorno)._")
    lines += ["", "## Variables de entorno relacionadas (solo nombres)", ""]
    if env:
        for k in sorted(env):
            lines.append(f"- `{k}`: " + ", ".join(f"`{w}`" for w in sorted(env[k])[:8]))
    else:
        lines.append("_Sin variables relacionadas._")
    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"No es un directorio: {root}", file=sys.stderr)
        return 2
    hits, ids, env = scan(root)
    if args.json:
        print(json.dumps({
            "root": str(root),
            "signals": signals(hits),
            "hits": hits,
            "ids": {k: sorted(v) for k, v in ids.items()},
            "env": {k: sorted(v) for k, v in env.items()},
        }, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(root, hits, ids, env))
    return 0


if __name__ == "__main__":
    sys.exit(main())
