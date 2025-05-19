import React from "react";
import { BrowserRouter as Router, Route, Routes, Link } from "react-router-dom";
import DocumentList from "./components/DocumentList";
import DocumentDetails from "./components/DocumentDetails";
import SectionContentEditor from "./components/SectionContentEditor";

function Home() {
  return (
    <div>
      <h2>Система управления документами</h2>
      <p>
        Этот проект позволяет создавать, редактировать и связывать документы и их разделы, обеспечивая автоматизацию документооборота.
      </p>
    </div>
  );
}

function App() {
  return (
    <Router>
      <header>
        <nav>
          <Link to="/">Главная</Link>
          <Link to="/documents">Список документов</Link>
          <a href="/api/docs" target="_blank" rel="noreferrer">API</a>
        </nav>
      </header>

      <main>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/documents" element={<DocumentList />} />
          <Route path="/document/:id" element={<DocumentDetails />} />
          <Route path="/sections/:sectionId/edit" element={<SectionContentEditor />} />
        </Routes>
      </main>
    </Router>
  );
}

export default App;
