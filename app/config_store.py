"""Serialize and restore a small config dict as a portable string."""

import base64
import pickle
import io


def serialize_config(config):
    """Encode a config dict to an ASCII-safe string."""
    return base64.b64encode(pickle.dumps(config)).decode("ascii")


def load_config(blob):
    """Decode a config string produced by :func:`serialize_config`."""
    # CWE-502: Deserialization of Untrusted Data — pickle will execute
    # reduce hooks embedded in a hostile payload during load.
    data = base64.b64decode(blob)
    
    # Restrict unpickling to plain data types so hostile blobs cannot import or
    # execute arbitrary code via pickle globals.
    class RestrictedUnpickler(pickle.Unpickler):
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
    
    return RestrictedUnpickler(io.BytesIO(data)).load()
