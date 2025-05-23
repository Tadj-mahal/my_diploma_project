import React, { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import api from "../api";
import "./DocumentDetails.css";

const DocumentDetails = () => {
  const { id } = useParams();
  const [sections, setSections] = useState([]);
  const [newDocumentName, setNewDocumentName] = useState("");
  const [documentTypes, setDocumentTypes] = useState([]);
  const [selectedDocumentType, setSelectedDocumentType] = useState("");
  const [showMetadataModal, setShowMetadataModal] = useState(false);
  const [metadata, setMetadata] = useState({
    developer: "",
    customer: "",
    responsible_person: "",
    organization: "",
    approver: "",
    project_code: "",
    standard: "",
  });

  const navigate = useNavigate();

  useEffect(() => {
    api.get(`/document/${id}/sections_with_content`)
      .then((response) => setSections(response.data))
      .catch((error) => console.error("Ошибка загрузки разделов", error));

    api.get("/document_types")
      .then((response) => setDocumentTypes(response.data))
      .catch((error) => console.error("Ошибка загрузки типов документов", error));
  }, [id]);

  const createDocumentFromExisting = () => {
    if (!newDocumentName || !selectedDocumentType) {
      alert("Пожалуйста, укажите имя нового документа и выберите тип документа!");
      return;
    }

    api.post("/generate_from_existing", {
      source_document_id: id,
      new_document_name: newDocumentName,
      new_document_type: selectedDocumentType
    })
      .then((response) => {
        navigate(`/document/${response.data.new_document_id}`);
      })
      .catch((error) => console.error("Ошибка при создании документа", error));
  };

  const handleContentChange = (sectionId, content) => {
    const updatedSections = sections.map((section) =>
      section.section_id === sectionId ? { ...section, content } : section
    );
    setSections(updatedSections);
  };

  const saveContentChanges = (sectionId, content) => {
    api.put(`/section_content/${sectionId}`, {
        content,
        document_id: id
      })
      .then(() => console.log("Контент успешно обновлен"))
      .catch((error) => console.error("Ошибка при обновлении контента", error));
  };

  const handleDownload = () => {
    api.get(`/generate/${id}`, { responseType: 'blob' })
      .then((response) => {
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

  const fetchOrCreateMetadata = async () => {
    try {
      const response = await api.get(`/project_metadata/${id}`);
      setMetadata(response.data);
    } catch {
      const response = await api.post(`/project_metadata`, {
        document_id: id,
        developer: "",
        customer: "",
        responsible_person: "",
        organization: "",
        approver: "",
        project_code: "",
        standard: "",
      });
      setMetadata(response.data);
    }
    setShowMetadataModal(true);
  };

  const saveMetadata = async () => {
    try {
      await api.put(`/project_metadata/${id}`, metadata);
      alert("Метаданные успешно сохранены");
      setShowMetadataModal(false);
    } catch (error) {
      console.error("Ошибка при сохранении метаданных", error);
      alert("Ошибка сохранения");
    }
  };

  return (
    <div className="details-container">
      <h1>Разделы документа</h1>

      <button onClick={fetchOrCreateMetadata}>Показать метаданные проекта</button>

      <div className="create-section">
        <h3>Создать новый документ на основе текущего:</h3>
        <input
          type="text"
          placeholder="Имя нового документа"
          value={newDocumentName}
          onChange={(e) => setNewDocumentName(e.target.value)}
        />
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
        <button onClick={createDocumentFromExisting}>Создать документ</button>
      </div>

      <ul className="section-list">
        {sections.map((section) => (
          <li key={section.section_id} className="section-item">
            <div className="section-header">
              <strong>{section.section_name} ({section.section_number})</strong>
            </div>
            {!section.has_subsections && (
              <div className="editor-block">
                <textarea
                  value={section.content}
                  onChange={(e) => handleContentChange(section.section_id, e.target.value)}
                />
                <button onClick={() => saveContentChanges(section.section_id, section.content)}>
                  Сохранить изменения
                </button>
              </div>
            )}
          </li>
        ))}
      </ul>

      <button className="download-button" onClick={handleDownload}>
        Скачать документ
      </button>

      {showMetadataModal && (
        <div className="modal-overlay">
          <div className="modal">
            <h2>Метаданные проекта</h2>
            {Object.entries(metadata).map(([key, value]) => (
              key !== "document_id" && (
                <input
                  key={key}
                  type="text"
                  placeholder={key}
                  value={value}
                  onChange={(e) => setMetadata({ ...metadata, [key]: e.target.value })}
                  className="metadata-input"
                />
              )
            ))}
            <div className="modal-buttons">
              <button onClick={saveMetadata}>Сохранить</button>
              <button onClick={() => setShowMetadataModal(false)}>Закрыть</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default DocumentDetails;
