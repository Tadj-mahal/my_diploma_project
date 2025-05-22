from app.database import db

class ProjectMetadata(db.Model):
    __tablename__ = 'project_metadata'

    id = db.Column(db.Integer, primary_key=True)
    document_id = db.Column(db.Integer, db.ForeignKey('documents.id'), nullable=False, unique=True)

    software_name = db.Column(db.String(255), nullable=False)  # Наименование ПО
    customer = db.Column(db.String(255), nullable=False)       # Заказчик
    developer = db.Column(db.String(255), nullable=False)      # Исполнитель
    deadline = db.Column(db.Date, nullable=False)              # Сроки выполнения работ

    document = db.relationship('Document', backref=db.backref('project_metadata', uselist=False))
    
class DocumentType(db.Model):
    __tablename__ = 'document_types'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)

class Document(db.Model):
    __tablename__ = 'documents'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    document_type = db.Column(db.Integer, db.ForeignKey('document_types.id'), nullable=False)
    parent_document_id = db.Column(db.Integer, db.ForeignKey('documents.id'), nullable=True)  # Добавляем ссылку на родительский документ
    parent_document = db.relationship('Document', remote_side=[id], backref='children')

class Section(db.Model):
    __tablename__ = 'sections'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    parent_id = db.Column(db.Integer, db.ForeignKey('sections.id'), nullable=True)
    document_type = db.Column(db.Integer, db.ForeignKey('document_types.id'), nullable=False)
    section_number = db.Column(db.String(255), nullable=True)  # Новое поле

class SectionContent(db.Model):
    __tablename__ = 'section'
    id = db.Column(db.Integer, primary_key=True)
    document = db.Column(db.Integer, db.ForeignKey('documents.id'), nullable=False)
    section = db.Column(db.Integer, db.ForeignKey('sections.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)

class SectionLink(db.Model):
    __tablename__ = 'section_links'
    id = db.Column(db.Integer, primary_key=True)
    section_id_1 = db.Column(db.Integer, db.ForeignKey('sections.id'), nullable=False)
    section_id_2 = db.Column(db.Integer, db.ForeignKey('sections.id'), nullable=False)