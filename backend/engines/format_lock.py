import re

class FormatLockEngine:

    def __init__(self):
        self.map = {}

    def lock(self, text):
        def repl(m):
            key = f"__LOCK_{len(self.map)}__"
            self.map[key] = m.group(0)
            return key

        return re.sub(r"( {2,}|\n{2,}|\t+)", repl, text)

    def unlock(self, text):
        for k, v in self.map.items():
            text = text.replace(k, v)
        return text