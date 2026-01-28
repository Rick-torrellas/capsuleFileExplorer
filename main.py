import os
from dataclasses import dataclass, field
from typing import List
from src.template import HTML_TEMPLATE
from src.adappters import LocalFileSystemAdapter, ListDirectoryUseCase
from flask import Flask, render_template_string, send_from_directory, abort

# ==========================================
# PUERTOS (Ports / Interfaces)
# ==========================================

app = Flask(__name__)

# CONFIGURACIÓN DE RUTA: Carpeta padre del archivo actual
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@app.route('/')
def index():
    fs_adapter = LocalFileSystemAdapter()
    use_case = ListDirectoryUseCase(fs_adapter)
    file_tree = use_case.execute(ROOT_DIR)
    return render_template_string(HTML_TEMPLATE, tree=file_tree, root_path=ROOT_DIR)

# Adaptador para VISUALIZAR (abre en el navegador si es posible)
@app.route('/view/<path:filepath>')
def serve_file(filepath):
    full_path = os.path.join(ROOT_DIR, filepath)
    if not os.path.exists(full_path):
        abort(404)
    return send_from_directory(ROOT_DIR, filepath)

# Adaptador para DESCARGAR (fuerza el cuadro de diálogo "Guardar como")
@app.route('/download/<path:filepath>')
def download_file(filepath):
    full_path = os.path.join(ROOT_DIR, filepath)
    if not os.path.exists(full_path):
        abort(404)
    return send_from_directory(ROOT_DIR, filepath, as_attachment=True)

if __name__ == "__main__":
    print(f"--- HexaDrive Iniciado ---")
    print(f"Ruta Raíz: {ROOT_DIR}")
    app.run(debug=True)