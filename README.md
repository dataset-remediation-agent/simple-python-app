# simple-python-app

A deliberately-vulnerable, minimal Python toolkit used as a **fast** end-to-end
test target for the Mend Developer remediation agent. Everything is standard
library, so the unit suite runs in well under a second.

## Layout

| Module | Function(s) | Planted vulnerability |
| --- | --- | --- |
| `app/database.py` | `get_user_by_username` | **CWE-89** SQL Injection (string-formatted query) |
| `app/shell_utils.py` | `count_lines` | **CWE-78** OS Command Injection (`shell=True`) |
| `app/config_store.py` | `load_config` | **CWE-502** Deserialization of Untrusted Data (`pickle.loads`) |
| `app/calc.py` | `evaluate` | **CWE-94** Code Injection (`eval`) |

`app/main.py` is the command-line entry point: `sys.argv` is the untrusted
source whose value flows into each sink above.

Each function has unit tests under `tests/` that assert its **business logic**
(what it should do), not the vulnerable implementation detail — so a correct
remediation keeps the suite green.

## Run the tests

```bash
pip install pytest
pytest -q
```
