"""Serialize and restore a small config dict as a portable string."""

import base64
import io
import pickle




class RestrictedUnpickler(pickle.Unpickler):
    """Unpickler that only allows plain built-in data container types.

    This keeps the pickle format used by :func:`serialize_config` but blocks
    pickles that try to import or execute arbitrary globals.
    """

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
def serialize_config(config):
    """Encode a config dict to an ASCII-safe string."""
    return base64.b64encode(pickle.dumps(config)).decode("ascii")


    def load_config(blob):
        """Decode a config string produced by :func:`serialize_config`."""
        # CWE-502: Deserialization of Untrusted Data — use a restricted unpickler
        # that only allows simple built-in container and scalar types, so hostile
        # payloads cannot import or execute arbitrary code during load.
        payload = base64.b64decode(blob)
        return RestrictedUnpickler(io.BytesIO(payload)).load()
