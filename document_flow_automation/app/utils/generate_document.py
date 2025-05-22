import os
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from sqlalchemy.sql.expression import func
from app.database import db
from app.models import Document as DocModel, Section, SectionContent, ProjectMetadata, DocumentType
from app.utils.formatting import apply_gost_format  # Применение ГОСТ форматирования

DOCS_DIR = os.path.join(os.getcwd(), "generated_docs")
os.makedirs(DOCS_DIR, exist_ok=True)

def generate_title_page(doc, metadata, document_type):
    """Добавляет титульный лист по ГОСТ 19.104-78"""
    mm = 2.835  # 1 мм = 2.835 пунктов
    third_width = 190 * mm / 3

    def add_paragraph(text, size=14, bold=False, align='left', space_after=0):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(size)
        run.bold = bold
        if align == 'center':
            p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        elif align == 'left':
            p.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
        elif align == 'right':
            p.alignment = WD_PARAGRAPH_ALIGNMENT.RIGHT
        p.paragraph_format.space_after = Pt(space_after)
        return p

    # Имитация позиций блоков на листе
    add_paragraph("Наименование ведомства, в систему которого входит организация, разработавшая документ (по требованию заказчика)", size=12, align='left', space_after=10)
    
    add_paragraph(f"УТВЕРЖДАЮ {metadata.developer or ''}", size=14, bold=False, align='left', space_after=10)
    add_paragraph(f"УТВЕРЖДАЮ {metadata.customer or ''}", size=14, bold=False, align='left', space_after=10)

    add_paragraph(f"{metadata.software_name or 'ПОЛНОЕ НАИМЕНОВАНИЕ ПРОГРАММЫ'}", size=16, bold=True, align='center', space_after=10)
    add_paragraph(f"{document_type or 'Обозначение документа и вид носителя'}", size=14, align='center', space_after=10)

    add_paragraph("Объём документа: ___ стр.", size=12, align='center', space_after=10)
    add_paragraph("Должность и подпись исполнителя", size=12, align='left', space_after=10)
    add_paragraph("Год подписания: _______", size=12, align='center', space_after=10)
    add_paragraph("Изм. №1, №2", size=12, align='right', space_after=5)
    add_paragraph("Литера А", size=12, align='right', space_after=10)
    add_paragraph("Отметка об учёте и хранении (Поле 8)", size=10, align='left', space_after=20)

    # Добавить разрыв страницы
    doc.add_page_break()


def generate_docx(document_id):
    """Создает документ .docx на основе данных из БД с титульным листом"""
    doc_entry = DocModel.query.get(document_id)
    if not doc_entry:
        raise ValueError("Документ с таким ID не найден")

    doc = Document()

    # Получаем метаданные
    metadata = ProjectMetadata.query.filter_by(document_id=document_id).first()
    if not metadata:
        metadata = ProjectMetadata(document_id=document_id, customer="", developer="", software_name="")
        db.session.add(metadata)
        db.session.commit()

    document_type = (
        db.session.query(DocumentType.name)
        .join(DocModel, DocumentType.id == DocModel.document_type)
        .filter(DocModel.id == document_id)
        .scalar()
    )
    
    generate_title_page(doc, metadata, document_type)

    sections = (
        Section.query
        .join(SectionContent, Section.id == SectionContent.section)
        .filter(SectionContent.document == document_id)
        .order_by(func.string_to_array(Section.section_number, '.').cast(db.ARRAY(db.Integer)))
        .all()
    )

    contents = {sc.section: sc.content for sc in SectionContent.query.filter_by(document=document_id).all()}

    for section in sections:
        section_title = f"{section.section_number} {section.name}"
        heading = doc.add_paragraph()
        run = heading.add_run(section_title)
        run.bold = True
        run.font.size = Pt(16)
        run.font.name = "Times New Roman"
        heading.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT

        content = contents.get(section.id, "").strip()
        if content:
            para = doc.add_paragraph(content)
            para.paragraph_format.space_after = Pt(10)
            para.paragraph_format.first_line_indent = Cm(1.5)
            para.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
            run = para.runs[0]
            run.font.size = Pt(14)
            run.font.name = "Times New Roman"

    apply_gost_format(doc)

    filename = f"{doc_entry.name}.docx"
    file_path = os.path.join(DOCS_DIR, filename)
    doc.save(file_path)

    return file_path