"""Serialize and restore a small config dict as a portable string."""

import base64
import json


def serialize_config(config):
    """Encode a config dict to an ASCII-safe string."""
    return base64.b64encode(json.dumps(config).encode("utf-8")).decode("ascii")


    def load_config(blob):
        """Decode a config string produced by :func:`serialize_config`."""
        decoded = base64.b64decode(blob)
        return json.loads(decoded.decode("utf-8"))
