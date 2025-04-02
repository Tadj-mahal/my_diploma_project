import React, { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../api";

const DocumentList = () => {
  const [documents, setDocuments] = useState([]);

  useEffect(() => {
    api.get("/documents") // Теперь запросы идут на http://127.0.0.1:5000/api/documents
      .then((response) => setDocuments(response.data))
      .catch((error) => console.error("Ошибка загрузки документов", error));
  }, []);

  return (
    <div>
      <h1>Список документов</h1>
      <ul>
        {documents.map((doc) => (
          <li key={doc.id}>
            <Link to={`/document/${doc.id}`}>{doc.name}</Link>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default DocumentList;
