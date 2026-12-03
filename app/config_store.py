"""Serialize and restore a small config dict as a portable string."""

import base64
import json


def serialize_config(config):
    """Encode a config dict to an ASCII-safe string."""
    # Use JSON for data-only serialization and base64 for ASCII-safe transport.
    json_blob = json.dumps(config).encode("utf-8")
    return base64.b64encode(json_blob).decode("ascii")


def load_config(blob):
    """Decode a config string produced by :func:`serialize_config`."""
    # JSON deserialization is data-only and avoids arbitrary code execution.
    json_blob = base64.b64decode(blob).decode("utf-8")
    return json.loads(json_blob)
