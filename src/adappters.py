from src.dominio import FileSystemElement
from src.ports import FileSystemPort
import os


# ==========================================
# APLICACIÓN (Application Layer / Use Cases)
# ==========================================
class ListDirectoryUseCase:
    def __init__(self, fs_adapter: FileSystemPort):
        self.fs_adapter = fs_adapter

    def execute(self, root_path: str) -> FileSystemElement:
        return self.fs_adapter.get_structure(root_path)

# ==========================================
# INFRAESTRUCTURA (Infrastructure Layer)
# ==========================================

class LocalFileSystemAdapter(FileSystemPort):
    def get_structure(self, root_path: str, current_rel_path: str = "") -> FileSystemElement:
        name = os.path.basename(root_path) or root_path
        node = FileSystemElement(
            name=name, 
            path=root_path, 
            relative_path=current_rel_path, 
            is_dir=True
        )
        
        try:
            with os.scandir(root_path) as it:
                # Ordenar: Carpetas primero, luego archivos
                entries = sorted(list(it), key=lambda e: (not e.is_dir(), e.name.lower()))
                for entry in entries:
                    # Normalizar ruta relativa para URLs (asegurando slash forward)
                    rel_path = os.path.join(current_rel_path, entry.name).replace("\\", "/")
                    
                    if entry.is_dir():
                        node.children.append(self.get_structure(entry.path, rel_path))
                    else:
                        node.children.append(
                            FileSystemElement(
                                name=entry.name, 
                                path=entry.path, 
                                relative_path=rel_path,
                                is_dir=False
                            )
                        )
        except PermissionError:
            pass 
            
        return node