import os
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from sqlalchemy.sql.expression import func
from app.database import db
from app.models import Document as DocModel, Section, SectionContent
from app.utils.formatting import apply_gost_format  # Импортируем форматирование

DOCS_DIR = os.path.join(os.getcwd(), "generated_docs")
os.makedirs(DOCS_DIR, exist_ok=True)

def generate_docx(document_id):
    """Создает документ .docx на основе данных из БД"""

    doc_entry = DocModel.query.get(document_id)
    if not doc_entry:
        raise ValueError("Документ с таким ID не найден")

    doc = Document()

    # Получаем разделы ТОЛЬКО для текущего документа
    sections = (
        Section.query
        .join(SectionContent, Section.id == SectionContent.section)
        .filter(SectionContent.document == document_id)
        .order_by(func.string_to_array(Section.section_number, '.').cast(db.ARRAY(db.Integer)))
        .all()
    )

    # Получаем содержание разделов
    contents = {sc.section: sc.content for sc in SectionContent.query.filter_by(document=document_id).all()}

    for section in sections:
        # Формируем заголовок раздела
        section_title = f"{section.section_number} {section.name}"
        heading = doc.add_paragraph()
        run = heading.add_run(section_title)
        run.bold = True
        run.font.size = Pt(16)  # Размер заголовков 16 пт
        run.font.name = "Times New Roman"
        heading.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT

        # Добавляем описание, если оно есть
        content = contents.get(section.id, "").strip()
        if content:
            para = doc.add_paragraph(content)
            para.paragraph_format.space_after = Pt(10)  # Полуторный интервал
            para.paragraph_format.first_line_indent = Pt(15)  # Отступ 1.5 см
            para.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
            run = para.runs[0]
            run.font.size = Pt(14)  # Размер шрифта для описания 14 пт
            run.font.name = "Times New Roman"

    # Применяем форматирование по ГОСТу
    apply_gost_format(doc)

    filename = f"{doc_entry.name}.docx"
    file_path = os.path.join(DOCS_DIR, filename)
    doc.save(file_path)

    return file_path
