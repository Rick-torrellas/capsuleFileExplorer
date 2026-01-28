HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>HexaDrive Explorer</title>
    <style>
        body { 
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; 
            background-color: #f9fafb; 
            padding: 40px; 
            color: #1f2937;
            margin: 0;
        }
        .container { 
            max-width: 1000px; 
            margin: auto; 
            background: white; 
            padding: 40px; 
            border-radius: 16px; 
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1); 
        }
        h1 { color: #111827; margin-bottom: 8px; font-size: 2rem; }
        .root-info { 
            background: #f3f4f6; 
            padding: 12px 16px; 
            border-radius: 8px; 
            color: #4b5563; 
            font-family: 'SFMono-Regular', Consolas, monospace;
            font-size: 0.85em; 
            margin-bottom: 32px;
            border: 1px solid #e5e7eb;
        }
        
        ul { list-style: none; padding-left: 24px; border-left: 2px solid #f3f4f6; }
        li { margin: 4px 0; }
        
        .item-row {
            display: flex;
            align-items: center;
            padding: 6px 8px;
            border-radius: 6px;
            transition: background 0.15s;
        }
        .item-row:hover { background: #f9fafb; }

        details summary { 
            cursor: pointer; 
            outline: none;
            display: flex;
            align-items: center;
            list-style: none;
        }
        summary::-webkit-details-marker { display: none; }

        .folder-icon { color: #fbbf24; margin-right: 10px; font-size: 1.2em; }
        .file-icon { color: #60a5fa; margin-right: 10px; font-size: 1.1em; }
        
        .file-name { 
            text-decoration: none; 
            color: #374151; 
            flex-grow: 1;
            font-size: 0.95rem;
        }
        .file-name:hover { color: #2563eb; text-decoration: underline; }

        .download-link {
            text-decoration: none;
            color: #9ca3af;
            font-size: 1.2em;
            padding: 2px 8px;
            border-radius: 4px;
            transition: all 0.2s;
        }
        .download-link:hover {
            color: #059669;
            background: #ecfdf5;
        }

        summary::before {
            content: "▶";
            display: inline-block;
            width: 18px;
            font-size: 0.7em;
            transition: transform 0.2s;
            color: #d1d5db;
        }
        details[open] > summary::before { transform: rotate(90deg); }
    </style>
</head>
<body>
    <div class="container">
        <h1>HexaDrive Explorer</h1>
        <div class="root-info">📂 <strong>Explorando:</strong> {{ root_path }}</div>
        
        {% macro render_tree(element) %}
            {% if element.is_dir %}
                <li>
                    <details>
                        <summary class="item-row">
                            <span class="folder-icon">📁</span>
                            <span style="font-weight: 500;">{{ element.name }}</span>
                        </summary>
                        {% if element.children %}
                            <ul>
                                {% for child in element.children %}
                                    {{ render_tree(child) }}
                                {% endfor %}
                            </ul>
                        {% else %}
                            <ul><li><small style="color:#9ca3af; margin-left: 20px;"><i>Vacío</i></small></li></ul>
                        {% endif %}
                    </details>
                </li>
            {% else %}
                <li class="item-row">
                    <span class="file-icon">📄</span>
                    <a href="/view/{{ element.relative_path }}" class="file-name" target="_blank">{{ element.name }}</a>
                    <a href="/download/{{ element.relative_path }}" class="download-link" title="Descargar archivo">📥</a>
                </li>
            {% endif %}
        {% endmacro %}
        
        <ul style="border:none; padding-left: 0;">
            {{ render_tree(tree) }}
        </ul>
    </div>
</body>
</html>
"""
