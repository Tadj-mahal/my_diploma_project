import logging
from flask import Blueprint, request, jsonify, send_file
from sqlalchemy.sql.expression import func
from app.database import db
from app.models import ProjectMetadata, DocumentType, Document, Section, SectionContent, SectionLink
from app.utils.generate_document import generate_docx
from app.utils.generate_from_existing import generate_document_from_existing
import os
from flask import send_from_directory, current_app

logging.basicConfig(level=logging.INFO)
api = Blueprint('api', __name__)

@api.route('/documents', methods=['POST'])
def create_document():
    """Создает документ .docx с необходимым типом и названием, включая пустые разделы"""
    data = request.json
    new_doc = Document(name=data['name'], document_type=data['document_type'])
    db.session.add(new_doc)
    db.session.commit()

    # Находим разделы для данного типа документа
    sections = Section.query.filter_by(document_type=data['document_type']).all()

    for section in sections:
        section_content = SectionContent(document=new_doc.id, section=section.id, content=" ")
        db.session.add(section_content)

    db.session.commit()

    return jsonify({"id": new_doc.id, "name": new_doc.name}), 201

@api.route('/project_metadata', methods=['POST'])
def create_project_metadata():
    data = request.json
    metadata = ProjectMetadata(
        document_id=data['document_id'],
        software_name=data['software_name'],
        customer=data['customer'],
        developer=data['developer'],
        deadline=data['deadline']
    )
    db.session.add(metadata)
    db.session.commit()
    return jsonify({"message": "Metadata created", "id": metadata.id}), 201


@api.route('/project_metadata/<int:document_id>', methods=['GET'])
def get_project_metadata(document_id):
    metadata = ProjectMetadata.query.filter_by(document_id=document_id).first()
    if not metadata:
        return jsonify({"error": "Metadata not found"}), 404

    return jsonify({
        "document_id": metadata.document_id,
        "software_name": metadata.software_name,
        "customer": metadata.customer,
        "developer": metadata.developer,
        "deadline": metadata.deadline
    })


@api.route('/project_metadata/<int:document_id>', methods=['PUT'])
def update_project_metadata(document_id):
    metadata = ProjectMetadata.query.filter_by(document_id=document_id).first()
    if not metadata:
        return jsonify({"error": "Metadata not found"}), 404

    data = request.json
    metadata.software_name = data.get('software_name', metadata.software_name)
    metadata.customer = data.get('customer', metadata.customer)
    metadata.developer = data.get('developer', metadata.developer)
    metadata.deadline = data.get('deadline', metadata.deadline)

    db.session.commit()
    return jsonify({"message": "Metadata updated"})

@api.route('/documents/<int:document_id>/relations', methods=['GET'])
def get_document_relations(document_id):
    """Возвращает родительский документ и список документов, созданных на его основе"""

    # Получаем сам документ
    doc = Document.query.get(document_id)
    if not doc:
        return jsonify({"error": "Документ не найден"}), 404

    # Получаем родительский документ (если есть)
    parent = None
    if doc.parent_document_id:
        parent_doc = Document.query.get(doc.parent_document_id)
        if parent_doc:
            parent = {
                "id": parent_doc.id,
                "name": parent_doc.name,
                "document_type": parent_doc.document_type
            }

    # Получаем дочерние документы (созданные на его основе)
    children = Document.query.filter_by(parent_document_id=document_id).all()
    children_list = [
        {"id": child.id, "name": child.name, "document_type": child.document_type}
        for child in children
    ]

    return jsonify({
        "document_id": doc.id,
        "document_name": doc.name,
        "parent": parent,
        "children": children_list
    })


@api.route('/documents', methods=['GET'])
def get_documents():
    """Возврат всех документов"""
    documents = Document.query.all()
    return jsonify([{"id": d.id, "name": d.name, "document_type": d.document_type} for d in documents])

# 1. **Работа с типами документов**
@api.route('/document_types', methods=['GET'])
def get_document_types():
    """Возврат всех типов документов"""
    types = DocumentType.query.all()
    return jsonify([{"id": t.id, "name": t.name, "description": t.description} for t in types])

@api.route('/document_types', methods=['POST'])
def create_document_type():
    """Создание типа документа"""
    data = request.json
    new_type = DocumentType(name=data['name'], description=data.get('description'))
    db.session.add(new_type)
    db.session.commit()
    return jsonify({"id": new_type.id, "name": new_type.name}), 201

@api.route('/documents/<int:document_id>', methods=['DELETE'])
def delete_document(document_id):
    """Удаление документа, его разделов и метаданных"""
    document = Document.query.get(document_id)
    if not document:
        return jsonify({'error': 'Документ не найден'}), 404

    # Удаляем метаданные, если есть
    metadata = ProjectMetadata.query.filter_by(document_id=document_id).first()
    if metadata:
        db.session.delete(metadata)

    # Удаляем все связанные SectionContent
    section_contents = SectionContent.query.filter_by(document=document_id).all()
    for sc in section_contents:
        db.session.delete(sc)

    # Удаляем сам документ
    db.session.delete(document)

    db.session.commit()

    return jsonify({'message': 'Документ и связанные с ним данные успешно удалены'}), 200

@api.route('/sections', methods=['GET'])
def get_sections():
    """Возврат всех разделов"""
    sections = Section.query.all()
    return jsonify([{"id": s.id, "name": s.name, "parent_id": s.parent_id, "document_type": s.document_type} for s in sections])

@api.route('/sections', methods=['GET'])
def get_sections_by_document_id():
    """Возврат разделов и содержания документа"""
    sections = Section.query.all()
    return jsonify([{"id": s.id, "name": s.name, "parent_id": s.parent_id, "document_type": s.document_type} for s in sections])

@api.route("/document/<int:document_id>/sections_with_content", methods=["GET"])
def get_document_sections_with_content(document_id):
    try:
        section_contents = SectionContent.query.filter_by(document=document_id).all()
        section_ids = [sc.section for sc in section_contents]

        # Получаем тип документа
        doc = Document.query.get(document_id)
        if not doc:
            return jsonify({"error": "Документ не найден"}), 404

        # Получаем только разделы этого типа
        sections = (
            Section.query
            .filter(Section.id.in_(section_ids), Section.document_type == doc.document_type)
            .order_by(func.string_to_array(Section.section_number, '.').cast(db.ARRAY(db.Integer)))
            .all()
        )

        # Получаем номера всех разделов этого типа документа
        all_section_numbers = [
            s.section_number for s in Section.query.filter_by(document_type=doc.document_type).all()
        ]

        def is_parent(section_number):
            prefix = section_number + '.'
            return any(
                s != section_number and s.startswith(prefix)
                for s in all_section_numbers
            )

        sections_with_content = []
        for section in sections:
            section_content = next((sc for sc in section_contents if sc.section == section.id), None)

            if section_content:
                sections_with_content.append({
                    "section_id": section.id,
                    "section_name": section.name,
                    "section_number": section.section_number,
                    "content": section_content.content,
                    "has_subsections": is_parent(section.section_number)
                })

        return jsonify(sections_with_content)

    except Exception as e:
        return jsonify({"error": str(e)}), 500




# ****************В РАБОТЕ********************
@api.route('/sections/<int:document_id>', methods=['POST'])
def create_section(document_id):
    """Создание разделов документа"""
    data = request.json
    try:
        # Проверяем, существует ли документ с таким ID
        doc = Document.query.get(document_id)
        if not doc:
            return jsonify({"error": "Документ не найден"}), 404

        # Генерируем docx файл
        file_path = generate_docx(document_id)

        # Возвращаем файл пользователю
        new_section = Section(name=data['name'], parent_id=data.get('parent_id'), document_type=data['document_type'])
        return jsonify({"id": new_section.id, "name": new_section.name}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500       
# ****************В РАБОТЕ********************

@api.route('/section_content/<int:section_id>', methods=['PUT'])
def update_section_content(section_id):
    data = request.json
    new_content = data.get("content")
    document_id = data.get("document_id")

    if new_content is None or document_id is None:
        return jsonify({"error": "Нужно передать content и document_id"}), 400

    try:
        section_content = SectionContent.query.filter_by(
            section=section_id,
            document=document_id
        ).first()

        if not section_content:
            return jsonify({"error": "Раздел не найден"}), 404

        print(f"Старое: {section_content.content}")
        print(f"Новое: {new_content}")

        section_content.content = new_content
        db.session.flush()
        db.session.commit()

        print("Изменения сохранены")
        return jsonify({"message": "Контент успешно обновлен"}), 200

    except Exception as e:
        print(f"Ошибка при обновлении: {str(e)}")
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@api.route('/sections/content', methods=['POST'])
def create_section_content():
    """Наполнение раздела содержанием"""
    data = request.json
    new_content = SectionContent(document=data['document'], section=data['section'], content=data['content'])
    db.session.add(new_content)
    db.session.commit()
    return jsonify({"id": new_content.id, "document": new_content.document, "section": new_content.section}), 201

# 4. **Работа с связями между разделами**
@api.route('/section_links', methods=['GET'])
def get_section_links():
    links = SectionLink.query.all()
    return jsonify([{"id": l.id, "section_id_1": l.section_id_1, "section_id_2": l.section_id_2} for l in links])

@api.route('/section_links', methods=['POST'])
def create_section_link():
    data = request.json
    new_link = SectionLink(section_id_1=data['section_id_1'], section_id_2=data['section_id_2'])
    db.session.add(new_link)
    db.session.commit()
    return jsonify({"id": new_link.id, "section_id_1": new_link.section_id_1, "section_id_2": new_link.section_id_2}), 201

# Генерация документа
@api.route('/generate/<int:document_id>', methods=['GET'])
def generate_document(document_id):
    """Генерирует документ и возвращает файл .docx"""
    try:
        # Проверяем, существует ли документ с таким ID
        doc = Document.query.get(document_id)
        if not doc:
            return jsonify({"error": "Документ не найден"}), 404

        # Генерируем docx файл
        file_path = generate_docx(document_id)

        # Возвращаем файл пользователю
        return send_file(file_path, as_attachment=True)

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
# Генерация документа generate_document_from_existing

@api.route('/generate_from_existing', methods=['POST'])
def generate_from_existing():
    """Создает новый документ на основе существующего, включая разделы и их контент."""
    
    # Проверяем Content-Type
    if not request.is_json:
        return jsonify({"error": "Content-Type должен быть application/json"}), 415
    
    data = request.get_json()
    
    if not data:
        return jsonify({"error": "Ошибка парсинга JSON, проверьте формат запроса"}), 400
    
    source_document_id = data.get("source_document_id")
    new_document_name = data.get("new_document_name")
    new_document_type_id = data.get("new_document_type")  # ID типа документа
    
    # Проверка входных данных
    if not source_document_id or not new_document_name or not new_document_type_id:
        return jsonify({"error": "Необходимо указать source_document_id, new_document_name и new_document_type"}), 400

    try:
        source_document_id = int(source_document_id)  # Приводим ID к числу
        new_document_type_id = int(new_document_type_id)  # Приводим тип документа к числу
    except ValueError:
        return jsonify({"error": "source_document_id и new_document_type должны быть числами"}), 400

    logging.info(f"Создание документа: источник {source_document_id}, имя {new_document_name}, тип {new_document_type_id}")

    try:
        # Получаем тип документа по ID
        document_type = DocumentType.query.get(new_document_type_id)
        if not document_type:
            return jsonify({"error": f"Тип документа с ID {new_document_type_id} не найден"}), 404

        # Используем функцию для создания нового документа
        new_document_id = generate_document_from_existing(
            source_document_id=source_document_id, 
            new_document_name=new_document_name, 
            new_document_type=new_document_type_id
        )

        return jsonify({"message": "Документ успешно создан", "new_document_id": new_document_id})

    except Exception as e:
        logging.error(f"Ошибка при создании документа: {str(e)}")
        return jsonify({"error": f"Произошла ошибка при создании документа: {str(e)}"}), 500
    
    
# # Для того чтобы Flask обслуживал статические файлы React
# @api.route('/')
# def serve():
#     return send_from_directory(os.path.join(current_app.root_path, 'frontend/build'), 'index.html')

@api.route('/')
def index():
    return jsonify({"message": "API работает!"})

# Для статических файлов, таких как JS и CSS
@api.route('/static/<path:path>')
def serve_static(path):
    return send_from_directory(os.path.join(current_app.root_path, 'frontend/build/static'), path)
