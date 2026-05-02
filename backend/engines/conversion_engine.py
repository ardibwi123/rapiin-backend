import pypandoc

class ConversionEngine:

    def to_html(self, text):
        try:
            return pypandoc.convert_text(
                text,
                "html",
                format="markdown",
                extra_args=[
                    "--wrap=none"
                ]
            )
        except Exception as e:
            # fallback biar tidak blank
            return f"<pre>{text}</pre>"

    def to_docx(self, text, path):
        pypandoc.convert_text(
            text,
            "docx",
            format="markdown",
            outputfile=path,
            extra_args=[
                "--standalone"
            ]
        )   