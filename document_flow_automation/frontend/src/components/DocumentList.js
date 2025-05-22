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

  const [newDocId, setNewDocId] = useState(null);
  const [showMetadataModal, setShowMetadataModal] = useState(false);

  const [softwareName, setSoftwareName] = useState("");
  const [customer, setCustomer] = useState("");
  const [developer, setDeveloper] = useState("");
  const [deadline, setDeadline] = useState("");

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
      .then((response) => {
        const docId = response.data.id;
        setNewDocId(docId);
        setShowModal(false);
        setShowMetadataModal(true);
        setNewDocName("");
        setNewDocType("");
      })
      .catch((error) => console.error("Ошибка при создании документа", error));
  };

  const handleSubmitMetadata = () => {
    api.post("/project_metadata", {
      document_id: newDocId,
      software_name: softwareName,
      customer,
      developer,
      deadline,
    }).then(() => {
      setShowMetadataModal(false);
      fetchDocuments();
    }).catch(err => console.error("Ошибка при сохранении метаданных", err));
  };

  const handleSkipMetadata = () => {
    api.post("/project_metadata", {
      document_id: newDocId,
      software_name: "",
      customer: "",
      contractor: "",
      deadline: "",
    }).then(() => {
      setShowMetadataModal(false);
      fetchDocuments();
    }).catch(err => console.error("Ошибка при пропуске метаданных", err));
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

      {showMetadataModal && (
        <div className="modal-overlay">
          <div className="modal">
            <h2>Метаданные проекта</h2>
            <input
              type="text"
              placeholder="Наименование ПО"
              value={softwareName}
              onChange={(e) => setSoftwareName(e.target.value)}
            />
            <input
              type="text"
              placeholder="Заказчик"
              value={customer}
              onChange={(e) => setCustomer(e.target.value)}
            />
            <input
              type="text"
              placeholder="Исполнитель"
              value={developer}
              onChange={(e) => setDeveloper(e.target.value)}
            />
            <input
              type="text"
              placeholder="Сроки выполнения работ"
              value={deadline}
              onChange={(e) => setDeadline(e.target.value)}
            />
            <div className="modal-buttons">
              <button onClick={handleSubmitMetadata}>Далее</button>
              <button className="cancel-button" onClick={handleSkipMetadata}>Пропустить</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default DocumentList;
