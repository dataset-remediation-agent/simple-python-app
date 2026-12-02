"""Serialize and restore a small config dict as a portable string."""

import base64
import pickle
import io


def serialize_config(config):
    """Encode a config dict to an ASCII-safe string."""
    return base64.b64encode(pickle.dumps(config)).decode("ascii")


    class _RestrictedUnpickler(pickle.Unpickler):
        """Unpickler that only restores simple built-in container and scalar types.
    
        This keeps the pickle wire format but prevents loading globals that could
        trigger code execution when deserialized from untrusted data.
        """
    
        _ALLOWED_CLASSES = {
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
            if f"{module}.{name}" in self._ALLOWED_CLASSES:
                return super().find_class(module, name)
            raise pickle.UnpicklingError(f"Global '{module}.{name}' is not allowed in config")
    
    
    def load_config(blob):
        """Decode a config string produced by :func:`serialize_config`."""
        # Use a restricted unpickler so that only simple data structures can be
        # restored from the untrusted blob.
        data = base64.b64decode(blob)
        return _RestrictedUnpickler(io.BytesIO(data)).load()
