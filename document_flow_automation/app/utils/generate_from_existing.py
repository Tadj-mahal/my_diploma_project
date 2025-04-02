from app.database import db
from app.models import Document, Section, SectionContent, SectionLink

def generate_document_from_existing(source_document_id, new_document_name, new_document_type):
    """
    Создает новый документ на основе существующего, копируя все разделы того типа документа,
    который мы создаем, и дублируя описание в таблицу SectionContent.
    """
    # Получаем исходный документ
    source_doc = Document.query.get(source_document_id)
    if not source_doc:
        raise ValueError("Исходный документ не найден")
    
    # Создаем новый документ с указанным типом
    new_doc = Document(
        name=new_document_name,
        document_type=new_document_type,  # Указываем тип документа, который создаем
        parent_document_id=source_doc.id  # Ссылка на исходный документ
    )
    db.session.add(new_doc)
    db.session.commit()

    # Получаем разделы исходного документа, которые соответствуют выбранному типу
    linked_sections = db.session.query(Section).filter(Section.document_type == source_doc.document_type).all()

    section_mapping = {}

    for section in linked_sections:
        # Копируем раздел в таблицу section (создаем новый раздел для нового документа)
        new_section = Section(
            name=section.name,
            parent_id=section.parent_id,  # Устанавливаем новый parent_id, если есть
            document_type=new_doc.document_type,
            section_number=section.section_number  # Указываем номер раздела
        )
        db.session.add(new_section)
        db.session.commit()

        # Создаём связь между старым и новым разделом для дальнейшего использования
        section_mapping[section.id] = new_section.id

        # Дублируем содержание раздела в таблицу SectionContent
        content_entry = SectionContent.query.filter_by(section=section.id).first()
        if content_entry:
            new_content = SectionContent(
                section=new_section.id,
                document=new_doc.id,
                content=content_entry.content  # Дублируем описание раздела
            )
            db.session.add(new_content)
            db.session.commit()

    return new_doc.id
