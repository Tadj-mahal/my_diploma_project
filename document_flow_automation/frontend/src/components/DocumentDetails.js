import React, { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import api from "../api";

const DocumentDetails = () => {
  const { id } = useParams(); // Получаем id документа из URL
  const [sections, setSections] = useState([]);
  const [newDocumentName, setNewDocumentName] = useState(""); // Для имени нового документа
  const [documentTypes, setDocumentTypes] = useState([]); // Для типов документов
  const [selectedDocumentType, setSelectedDocumentType] = useState(""); // Для выбранного типа документа
  const navigate = useNavigate(); // Для навигации после создания нового документа

  useEffect(() => {
    api.get(`/document/${id}/sections_with_content`) // Запрашиваем разделы документа
      .then((response) => setSections(response.data))
      .catch((error) => console.error("Ошибка загрузки разделов", error));

    // Загружаем типы документов
    api.get("/document_types")
      .then((response) => setDocumentTypes(response.data))
      .catch((error) => console.error("Ошибка загрузки типов документов", error));
  }, [id]);

  const createDocumentFromExisting = () => {
    if (!newDocumentName || !selectedDocumentType) {
      alert("Пожалуйста, укажите имя нового документа и выберите тип документа!");
      return;
    }

    // Отправляем запрос для создания нового документа на основе текущего
    api.post("/generate_from_existing", {
      source_document_id: id,
      new_document_name: newDocumentName,
      new_document_type: selectedDocumentType
    })
      .then((response) => {
        console.log("Документ успешно создан", response.data);
        // Перенаправляем на страницу нового документа
        navigate(`/document/${response.data.new_document_id}`);
      })
      .catch((error) => console.error("Ошибка при создании документа", error));
  };

  const handleContentChange = (sectionId, content) => {
    // Обработчик изменений контента
    const updatedSections = sections.map((section) =>
      section.section_id === sectionId ? { ...section, content } : section
    );
    setSections(updatedSections);
  };

  const saveContentChanges = (sectionId, content) => {
    // Отправляем изменения в БД
    api.put(`/section_content/${sectionId}`, { content })
      .then((response) => console.log("Контент успешно обновлен", response.data))
      .catch((error) => console.error("Ошибка при обновлении контента", error));
  };

  const handleDownload = () => {
    // Отправляем запрос для генерации документа и его скачивания
    api.get(`/generate/${id}`, { responseType: 'blob' })
      .then((response) => {
        // Создание ссылки для скачивания файла
        const url = window.URL.createObjectURL(new Blob([response.data]));
        const link = document.createElement('a');
        link.href = url;
        link.setAttribute('download', `${newDocumentName || 'document'}.docx`);
        document.body.appendChild(link);
        link.click();
        link.remove();
      })
      .catch((error) => console.error("Ошибка при скачивании документа", error));
  };

  return (
    <div>
      <h1>Разделы документа</h1>

      <div>
        <h3>Создать новый документ на основе текущего:</h3>
        <input
          type="text"
          placeholder="Имя нового документа"
          value={newDocumentName}
          onChange={(e) => setNewDocumentName(e.target.value)}
        />

        {/* Выпадающий список для выбора типа документа */}
        <select
          value={selectedDocumentType}
          onChange={(e) => setSelectedDocumentType(e.target.value)}
        >
          <option value="">Выберите тип документа</option>
          {documentTypes.map((type) => (
            <option key={type.id} value={type.id}>
              {type.name}
            </option>
          ))}
        </select>

        <button onClick={createDocumentFromExisting}>Создать новый документ</button>
      </div>

      <ul>
        {sections.map((section) => (
          <li key={section.section_id}>
            <div>
              <strong>{section.section_name} ({section.section_number})</strong>
            </div>
            <div>
              {/* Если у раздела нет подразделов, отображаем поле для редактирования */}
              {!section.has_subsections && (
                <div>
                  <textarea
                    value={section.content}
                    onChange={(e) => handleContentChange(section.section_id, e.target.value)}
                  />
                  <button onClick={() => saveContentChanges(section.section_id, section.content)}>
                    Сохранить изменения
                  </button>
                </div>
              )}
            </div>
          </li>
        ))}
      </ul>

      {/* Кнопка для скачивания документа */}
      <button onClick={handleDownload}>Скачать документ</button>
    </div>
  );
};

export default DocumentDetails;
