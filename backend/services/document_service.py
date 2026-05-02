import tempfile
import os
import json
import base64
import pypandoc
import re

def remove_cite(text: str) -> str:
    text = re.sub(r"\[cite_start\]", "", text)
    text = re.sub(r"\[cite:\s*\d+(,\s*\d+)*\]", "", text)
    return text

class DocumentService:

    def convert_to_html(self, content: str):
        try:
            content = remove_cite(content)
            html = pypandoc.convert_text(
                content,
                format="gfm+tex_math_dollars",
                to="html5",
                extra_args=["--standalone"]
            )

            return {
                "status": "success",
                "content": html
            }

        except Exception as e:
            return {
                "status": "error",
                "message": str(e)
            }

    def convert_to_docx(self, content: str):
        try:
            
            # 🔥 VALIDASI PANDOC
            try:
                
                pypandoc.get_pandoc_version()
                content = remove_cite(content)
            except Exception:
                raise Exception("Pandoc belum terinstall atau tidak terdeteksi")

            with tempfile.NamedTemporaryFile(delete=False, suffix=".docx") as tmp:
                path = tmp.name

            # 🔥 CONVERT
            pypandoc.convert_text(
                content,
                to="docx",
                format="gfm+tex_math_dollars",
                outputfile=path,
                extra_args=["--standalone"]
            )

            # 🔥 VALIDASI FILE
            if not os.path.exists(path) or os.path.getsize(path) == 0:
                raise Exception("File DOCX gagal dibuat")

            with open(path, "rb") as f:
                encoded = base64.b64encode(f.read()).decode()

            os.remove(path)

            # 🔥 FIX: JANGAN pakai json.dumps
            return {
                "status": "success",
                "content": encoded
            }

        except Exception as e:
            return {
                "status": "error",
                "message": str(e)
            }