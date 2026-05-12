# url-shortener

Acortador de URLs por línea de comandos escrito en Python.
Guarda los enlaces en un archivo JSON local. Sin dependencias externas.

## Requisitos

- Python 3.6+

## Uso

**Acortar una URL:**
```bash
python url_short.py shorten https://www.youtube.com
```

**Resolver un código:**
```bash
python url_short.py resolve cuTuDP
```

**Listar todos los enlaces:**
```bash
python url_short.py list
```

## Estructura

```
urlsh/
├── url_short.py   # Script principal
└── links.json     # Base de datos local (se crea automáticamente)
```
