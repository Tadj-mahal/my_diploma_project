import logging
from app.database import db
from app.models import Document, Section, SectionContent, SectionLink

def generate_document_from_existing(source_document_id, new_document_name, new_document_type):
    """
    Создает новый документ, добавляет в него разделы, относящиеся к новому типу, 
    и переносит контент для разделов, имеющих связь в SectionLink (в обоих направлениях).
    """
    logging.info(f"Создание нового документа на основе документа {source_document_id}.")

    # Получаем исходный документ
    source_doc = Document.query.get(source_document_id)
    if not source_doc:
        raise ValueError("Исходный документ не найден")

    # Создаем новый документ
    new_doc = Document(
        name=new_document_name,
        document_type=new_document_type,
        parent_document_id=source_doc.id
    )
    db.session.add(new_doc)
    db.session.commit()
    logging.info(f"Новый документ '{new_document_name}' создан с ID {new_doc.id}")

    # Получаем разделы для нового типа документа
    sections_for_new_doc = db.session.query(Section).filter(
        Section.document_type == new_document_type
    ).all()

    if not sections_for_new_doc:
        logging.warning(f"Для типа {new_document_type} нет доступных разделов.")

    section_mapping = {}  # Сопоставление старых разделов с новыми

    for section in sections_for_new_doc:
        logging.info(f"Добавляем раздел {section.id} в документ {new_doc.id}")

        # Создаем новую запись в SectionContent (пока без контента)
        new_section_content = SectionContent(
            document=new_doc.id,
            section=section.id,
            content=None  # Контент пока не заполняем
        )
        db.session.add(new_section_content)
        db.session.commit()

        section_mapping[section.id] = new_section_content.id

    # Найдём все связи, где раздел либо в section_id_1, либо в section_id_2
    linked_sections = db.session.query(SectionLink).filter(
        (SectionLink.section_id_1.in_(section_mapping.keys())) |
        (SectionLink.section_id_2.in_(section_mapping.keys()))
    ).all()

    logging.info(f"Найдено {len(linked_sections)} связанных разделов.")

    for link in linked_sections:
        if link.section_id_1 in section_mapping:
            source_section_id, target_section_id = link.section_id_2, link.section_id_1
        else:
            source_section_id, target_section_id = link.section_id_1, link.section_id_2

        logging.info(f"Перенос контента из {source_section_id} в {target_section_id}")

        # Проверяем, есть ли контент у исходного раздела
        content_entry = SectionContent.query.filter_by(
            section=source_section_id, document=source_doc.id
        ).first()

        if content_entry:
            logging.info(f"Контент найден: {content_entry.content[:30]}...")  # Логируем часть контента
            
            if target_section_id in section_mapping:
                new_content = SectionContent(
                    section=target_section_id, 
                    document=new_doc.id,
                    content=content_entry.content
                )
                db.session.add(new_content)
                db.session.commit()
                logging.info(f"Контент для раздела {target_section_id} успешно перенесён.")
            else:
                logging.warning(f"Целевой раздел {target_section_id} не найден в новом документе.")
        else:
            logging.warning(f"Контент для раздела {source_section_id} не найден.")

    return new_doc.id
