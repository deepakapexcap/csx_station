def _load_env(path):
    env = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                k, _, v = line.partition('=')
                env[k.strip()] = v.strip()
    return env

_env = _load_env("/home/admin/api_key.env")

api_key    = _env["CSX_API_KEY"]
secret_key = _env["CSX_SECRET_KEY"]
