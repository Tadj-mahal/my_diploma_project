import React, { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../api";
import "./DocumentList.css";

const DocumentList = () => {
  const [documents, setDocuments] = useState([]);
  const [showModal, setShowModal] = useState(false);
  const [newDocName, setNewDocName] = useState("");
  const [newDocType, setNewDocType] = useState("");
  const [documentTypes, setDocumentTypes] = useState([]);

  useEffect(() => {
    fetchDocuments();
    api.get("/document_types")
      .then((response) => setDocumentTypes(response.data))
      .catch((error) => console.error("Ошибка загрузки типов документов", error));
  }, []);

  const fetchDocuments = () => {
    api.get("/documents")
      .then((response) => setDocuments(response.data))
      .catch((error) => console.error("Ошибка загрузки документов", error));
  };

  const handleCreateDocument = () => {
    if (!newDocName || !newDocType) {
      alert("Заполните название и выберите тип документа");
      return;
    }

    api.post("/documents", {
      name: newDocName,
      document_type: newDocType,
    })
      .then(() => {
        fetchDocuments();
        setShowModal(false);
        setNewDocName("");
        setNewDocType("");
      })
      .catch((error) => console.error("Ошибка при создании документа", error));
  };

  return (
    <div className="document-list-container">
      <h1>Список документов</h1>
      <button className="create-button" onClick={() => setShowModal(true)}>Создать документ</button>

      <div className="document-cards">
        {documents.map((doc) => (
          <div key={doc.id} className="document-card">
            <h3>{doc.name}</h3>
            <p>Тип документа: {doc.document_type}</p>
            <Link to={`/document/${doc.id}`} className="view-button">Перейти</Link>
          </div>
        ))}
      </div>

      {showModal && (
        <div className="modal-overlay">
          <div className="modal">
            <h2>Создание нового документа</h2>
            <input
              type="text"
              placeholder="Название документа"
              value={newDocName}
              onChange={(e) => setNewDocName(e.target.value)}
            />
            <select value={newDocType} onChange={(e) => setNewDocType(e.target.value)}>
              <option value="">Выберите тип документа</option>
              {documentTypes.map((type) => (
                <option key={type.id} value={type.id}>{type.name}</option>
              ))}
            </select>
            <div className="modal-buttons">
              <button onClick={handleCreateDocument}>Создать</button>
              <button className="cancel-button" onClick={() => setShowModal(false)}>Отмена</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default DocumentList;
