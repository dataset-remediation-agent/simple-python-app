"""Serialize and restore a small config dict as a portable string."""

import io
import base64
import pickle




class RestrictedUnpickler(pickle.Unpickler):
    """Unpickler that only allows simple built-in container and scalar types."""

    _ALLOWED_BUILTINS = {"dict", "list", "set", "tuple", "str", "int", "float", "bool"}

    def find_class(self, module, name):
        if module == "builtins" and name in self._ALLOWED_BUILTINS:
            return super().find_class(module, name)
        raise ValueError(f"global '{module}.{name}' is not allowed")


def restricted_loads(data):
    """Safely load a pickle payload produced by :func:`serialize_config`."""
    return RestrictedUnpickler(io.BytesIO(data)).load()
def serialize_config(config):
    """Encode a config dict to an ASCII-safe string."""
    return base64.b64encode(pickle.dumps(config)).decode("ascii")


def load_config(blob):
    """Decode a config string produced by :func:`serialize_config`."""
    # CWE-502: Deserialization of Untrusted Data — pickle will execute
    # reduce hooks embedded in a hostile payload during load.
    decoded = base64.b64decode(blob)
    return restricted_loads(decoded)
