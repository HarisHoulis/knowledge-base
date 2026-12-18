---
domain: python-backend
subdomain: pyodide-packaging
concept: pyodide-wheels-for-python-libraries
title: ijson-pyodide 3.6.0.post1: A Stop-Gap WebAssembly Wheel for ijson
sources:
  - title: "ijson-pyodide 3.6.0.post1"
    url: "https://simonwillison.net/2026/Dec/18/ijson-pyodide/"
    author: "Simon Willison"
    date: "2026-12-18"
---

# ijson-pyodide 3.6.0.post1: A Stop-Gap WebAssembly Wheel for ijson

Simon Willison announced the release of ijson-pyodide 3.6.0.post1, a Pyodide/WebAssembly wheel for the ijson Python streaming JSON parser library. The upstream ijson project does not yet publish a WebAssembly/Pyodide wheel on PyPI, so this package was published as a stop-gap until the maintainers ship their own.

The post shows how to depend on the stop-gap wheel conditionally in pyproject.toml, using environment markers to select ijson on non-emscripten platforms and ijson-pyodide on emscripten: "ijson; sys_platform != 'emscripten'" and "ijson-pyodide; sys_platform == 'emscripten'".

Willison notes that since Datasette plugins now work in Datasette Lite, he keeps encountering dependencies like this that need a Pyodide wheel. The release follows a similar earlier effort, re2-pyodide, mentioned as "the other day".

- ijson lacks an official WebAssembly/Pyodide wheel on PyPI, so ijson-pyodide 3.6.0.post1 was published as a stop-gap.
- Conditional dependencies in pyproject.toml can select ijson-pyodide only on emscripten via sys_platform environment markers.
- Datasette plugins working in Datasette Lite is driving the need for more Pyodide wheels.