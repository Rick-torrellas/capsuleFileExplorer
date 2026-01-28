from src.dominio import FileSystemElement

class FileSystemPort:
    def get_structure(self, root_path: str, current_rel_path: str = "") -> FileSystemElement:
        raise NotImplementedError
