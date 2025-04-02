from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.oxml import OxmlElement, ns

def apply_gost_format(doc):
    """Применяет форматирование ГОСТ 7.32-2001 к документу"""

    # Устанавливаем размеры полей
    for section in doc.sections:
        section.left_margin = Pt(30)  # Левое поле 30 мм
        section.right_margin = Pt(10)  # Правое поле 10 мм
        section.top_margin = Pt(20)  # Верхнее поле 20 мм
        section.bottom_margin = Pt(20)  # Нижнее поле 20 мм

    # Устанавливаем нумерацию страниц
    for section in doc.sections:
        footer = section.footer
        paragraph = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
        paragraph.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        
        # Вставляем номер страницы с помощью стандартного метода
        run = paragraph.add_run()
        fldChar1 = OxmlElement("w:fldChar")
        fldChar1.set(ns.qn("w:fldCharType"), "begin")

        instrText = OxmlElement("w:instrText")
        instrText.set(ns.qn("xml:space"), "preserve")
        instrText.text = "PAGE"

        fldChar2 = OxmlElement("w:fldChar")
        fldChar2.set(ns.qn("w:fldCharType"), "end")

        run._r.append(fldChar1)
        run._r.append(instrText)
        run._r.append(fldChar2)

        # Добавляем пробел для корректного отображения
        run.add_text(" ")

