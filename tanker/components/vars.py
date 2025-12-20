
from flask import session, has_request_context
import json

def _resolve_user_var(val):
    return val.get() if isinstance(val, SessionVar) else val

class UserVarMixin:
    def _resolve(self, val):
        return _resolve_user_var(val)
    def _resolve_dict(self, d):
        if not isinstance(d, dict):
            return d
        return {k: self._resolve(v) for k, v in d.items()}

class SessionVar:
    def __init__(self, name, default=None):
        self.name = name
        self.default = default

    def get(self):
        if has_request_context():
            return session.get(self.name, self.default)
        return self.default

    def set(self, value):
        if has_request_context():
            session[self.name] = value

class IntVar(SessionVar):
    def get(self):
        val = super().get()
        try:
            return int(val)
        except (TypeError, ValueError):
            return self.default

class StringVar(SessionVar):
    def get(self):
        val = super().get()
        if val is None:
            return self.default
        return str(val)

class DictVar(SessionVar):
    def get(self):
        val = super().get()
        if isinstance(val, dict):
            return val
        try:
            return json.loads(val)
        except Exception:
            return self.default or {}
    def set(self, value):
        if has_request_context():
            if isinstance(value, dict):
                session[self.name] = json.dumps(value)
            else:
                session[self.name] = value
