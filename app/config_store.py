"""Serialize and restore a small config dict as a portable string."""

import base64
import pickle
import io


def serialize_config(config):
    """Encode a config dict to an ASCII-safe string."""
    return base64.b64encode(pickle.dumps(config)).decode("ascii")


    class RestrictedUnpickler(pickle.Unpickler):
        """Unpickler that only allows basic built-in container and scalar types."""
    
        ALLOWED_CLASSES = {
            "builtins.dict",
            "builtins.list",
            "builtins.set",
            "builtins.tuple",
            "builtins.str",
            "builtins.int",
            "builtins.float",
            "builtins.bool",
        }
    
        def find_class(self, module, name):
            if f"{module}.{name}" in self.ALLOWED_CLASSES:
                return super().find_class(module, name)
            raise pickle.UnpicklingError(f"Global '{module}.{name}' is not allowed")
    
    
    def load_config(blob):
        """Decode a config string produced by :func:`serialize_config`."""
        data = base64.b64decode(blob)
        return RestrictedUnpickler(io.BytesIO(data)).load()
