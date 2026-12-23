
# Document Flow Automation System

[English](#english) | [Русский](#русский)

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?logo=react&logoColor=61DAFB)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?logo=postgresql&logoColor=white)
![REST API](https://img.shields.io/badge/REST-API-green)

## English

### Project Overview

Document Flow Automation System is a web-based application developed as part of a Bachelor's thesis in Applied Informatics.

The project aims to automate the creation, management, and synchronization of interconnected technical documents.

Traditional document management often requires manual duplication of information across multiple documents. This can lead to inconsistencies, outdated information, and human errors.

The developed system addresses these problems by establishing relationships between document sections, automating document generation, and tracking changes.

### Key Features

- Creation and management of structured documents.
- Hierarchical organization of document sections.
- Generation of new documents based on existing ones.
- Establishment of relationships between document sections.
- Synchronization of interconnected document content.
- Document version control and change tracking.
- Comparison and restoration of document versions.
- Automatic generation of Microsoft Word (.docx) files.
- Project metadata management.
- Automatic generation of document title pages.
- REST API for interaction with the backend.
- Web-based user interface.

### Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Flask |
| Frontend | React, JavaScript |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database migrations | Flask-Migrate |
| Document generation | python-docx |
| API | REST API |
| Configuration | python-dotenv |

### System Architecture

The application follows a client-server architecture consisting of three main components:

- **Frontend:** provides a user interface for document management, content editing, and interaction with the system.
- **Backend:** implements business logic, document generation, section relationships, version control, and REST API endpoints.
- **Database:** stores documents, sections, relationships, project metadata, and version history.

### Installation and Setup

#### Prerequisites

Make sure the following software is installed:

- Python 3
- Node.js and npm
- PostgreSQL
- Git

#### 1. Clone the repository

```bash
git clone https://github.com/Tadj-mahal/my_diploma_project.git
cd my_diploma_project/document_flow_automation
```

#### 2. Create a Python virtual environment

```bash
python -m venv venv
```

Activate the virtual environment.

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

#### 3. Install backend dependencies

```bash
pip install -r requirements.txt
```

#### 4. Configure the database

Create a PostgreSQL database:

```sql
CREATE DATABASE document_flow;
```

Configure the database connection using the application's configuration file or environment variables.

Example connection URI:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/document_flow
```

Replace the credentials with your PostgreSQL username and password.

Apply database migrations if required:

```bash
flask db upgrade
```

Initialize the reference data, including document types, section templates, and relationships between sections, if required by the application.

#### 5. Start the backend

```bash
flask run
```

Default backend address:

http://localhost:5000

#### 6. Start the frontend

Open a separate terminal:

```bash
cd frontend
npm install
npm start
```

Default frontend address:

http://localhost:3000

### Project Documentation

The complete project specification, including requirements, system architecture, database design, implementation details, and algorithms, is available in the Bachelor's thesis.

The full documentation is written in Russian.

[Read the full Bachelor's thesis (.docx)](https://github.com/Tadj-mahal/my_diploma_project/blob/main/diploma_docs/Ziganshin%20DD%20Applied%20Inf%20Bachelor.docx)

### Academic Background

This project was developed as part of a Bachelor's degree in Applied Informatics.

**Thesis topic:** Development of an Electronic Document Management System with Automated Change Analysis.

The project demonstrates the practical application of backend development, relational database design, REST API development, frontend development, and document processing automation.

---

## Русский

### Описание проекта

Document Flow Automation System — веб-приложение, разработанное в рамках выпускной квалификационной работы бакалавра по направлению «Прикладная информатика».

Цель проекта заключается в автоматизации процессов создания, управления и синхронизации взаимосвязанных технических документов.

При традиционном подходе к ведению документации одинаковая информация зачастую дублируется в нескольких документах. Это приводит к возникновению несоответствий, появлению неактуальных данных и ошибок, связанных с человеческим фактором.

Разработанная система позволяет решать данные проблемы посредством установления связей между разделами документов, автоматизации их формирования и отслеживания изменений.

### Основные возможности

- Создание и управление структурированными документами.
- Иерархическая организация разделов документов.
- Создание новых документов на основе существующих.
- Установление связей между разделами документов.
- Синхронизация содержимого взаимосвязанных разделов.
- Управление версиями документов и отслеживание изменений.
- Сравнение и восстановление версий документов.
- Автоматическая генерация файлов Microsoft Word (.docx).
- Управление метаданными проекта.
- Автоматическое формирование титульных листов.
- REST API для взаимодействия с серверной частью.
- Веб-интерфейс для работы с системой.

### Стек технологий

| Компонент | Технология |
|---|---|
| Серверная часть | Python, Flask |
| Клиентская часть | React, JavaScript |
| База данных | PostgreSQL |
| ORM | SQLAlchemy |
| Миграции базы данных | Flask-Migrate |
| Генерация документов | python-docx |
| API | REST API |
| Конфигурация | python-dotenv |

### Архитектура системы

Приложение реализовано на основе клиент-серверной архитектуры и состоит из трех основных компонентов:

- **Frontend** — пользовательский интерфейс для управления документами, редактирования содержимого и взаимодействия с системой.
- **Backend** — реализация бизнес-логики, генерации документов, управления связями между разделами, версионирования и REST API.
- **Database** — хранение документов, разделов, связей, метаданных проектов и истории версий.

### Установка и запуск

#### Необходимое программное обеспечение

- Python 3
- Node.js и npm
- PostgreSQL
- Git

#### 1. Клонирование репозитория

```bash
git clone https://github.com/Tadj-mahal/my_diploma_project.git
cd my_diploma_project/document_flow_automation
```

#### 2. Создание виртуального окружения

```bash
python -m venv venv
```

Активация виртуального окружения.

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

#### 3. Установка зависимостей серверной части

```bash
pip install -r requirements.txt
```

#### 4. Настройка базы данных

Создайте базу данных PostgreSQL:

```sql
CREATE DATABASE document_flow;
```

Настройте подключение к базе данных в конфигурационном файле приложения или через переменные окружения.

Пример строки подключения:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/document_flow
```

Укажите собственные учетные данные PostgreSQL.

При необходимости выполните миграции:

```bash
flask db upgrade
```

При необходимости выполните первоначальное заполнение базы данных типами документов, шаблонами разделов и связями между ними.

#### 5. Запуск серверной части

```bash
flask run
```

Адрес серверной части по умолчанию:

http://localhost:5000

#### 6. Запуск клиентской части

В отдельном терминале выполните:

```bash
cd frontend
npm install
npm start
```

Адрес клиентской части по умолчанию:

http://localhost:3000

### Документация проекта

Полная спецификация проекта, включая требования к системе, описание архитектуры, структуру базы данных, алгоритмы работы и особенности реализации, представлена в тексте выпускной квалификационной работы.

Вся документация представлена на русском языке.

[Ознакомиться с полной документацией проекта (.docx)](https://github.com/Tadj-mahal/my_diploma_project/blob/main/diploma_docs/Ziganshin%20DD%20Applied%20Inf%20Bachelor.docx)

### Информация о выпускной квалификационной работе

Проект разработан в рамках выпускной квалификационной работы бакалавра по направлению «Прикладная информатика».

**Тема ВКР:** «Разработка системы электронного документооборота с автоматическим исследованием изменений».

Проект демонстрирует практическое применение технологий серверной и клиентской разработки, проектирования реляционных баз данных, разработки REST API и автоматизации обработки документов.
