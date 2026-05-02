import re
from latex2mathml.converter import convert

class MathEngine:

    def render(self, latex, block=False):
        try:
            latex = re.sub(r"\s+", " ", latex)
            mathml = convert(latex)

            if block:
                return f"<div style='text-align:center'>{mathml}</div>"
            return f"<span>{mathml}</span>"

        except:
            return f"<b>[MATH ERROR: {latex}]</b>"