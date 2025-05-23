import logging
from app.database import db
from app.models import Document, Section, SectionContent, SectionLink, ProjectMetadata

def generate_document_from_existing(source_document_id, new_document_name, new_document_type):
    logging.info(f"Создание нового документа на основе документа {source_document_id}.")

    source_doc = Document.query.get(source_document_id)
    if not source_doc:
        raise ValueError("Исходный документ не найден")

    new_doc = Document(
        name=new_document_name,
        document_type=new_document_type,
        parent_document_id=source_doc.id
    )
    db.session.add(new_doc)
    db.session.commit()
    logging.info(f"Новый документ '{new_document_name}' создан с ID {new_doc.id}")

    # Копируем метаданные, если они есть
    source_metadata = ProjectMetadata.query.filter_by(document_id=source_doc.id).first()
    if source_metadata:
        new_metadata = ProjectMetadata(
            document_id=new_doc.id,
            software_name=source_metadata.software_name,
            customer=source_metadata.customer,
            developer=source_metadata.developer,
            deadline=source_metadata.deadline
        )
        db.session.add(new_metadata)
        logging.info(f"Метаданные скопированы в документ {new_doc.id}")

    sections_for_new_doc = Section.query.filter_by(document_type=new_document_type).all()
    section_ids_new = {s.id for s in sections_for_new_doc}

    links = SectionLink.query.filter(
        (SectionLink.section_id_1.in_(section_ids_new)) |
        (SectionLink.section_id_2.in_(section_ids_new))
    ).all()

    logging.info(f"Найдено {len(links)} связей с участием новых разделов.")

    section_content_map = {}

    for link in links:
        pairs = [
            (link.section_id_1, link.section_id_2),
            (link.section_id_2, link.section_id_1)
        ]
        for new_sec_id, old_sec_id in pairs:
            if new_sec_id in section_ids_new and new_sec_id not in section_content_map:
                content_entry = SectionContent.query.filter_by(
                    section=old_sec_id,
                    document=source_doc.id
                ).first()
                if content_entry:
                    section_content_map[new_sec_id] = content_entry.content
                    logging.info(f"Раздел {new_sec_id} получит контент от {old_sec_id}")
                    break

    for section in sections_for_new_doc:
        content = section_content_map.get(section.id, " ")
        sc = SectionContent(
            document=new_doc.id,
            section=section.id,
            content=content
        )
        db.session.add(sc)

    db.session.commit()
    return new_doc.id
