import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import DocumentList from "./components/DocumentList";
import DocumentDetails from "./components/DocumentDetails";
import SectionContentEditor from "./components/SectionContentEditor";

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<DocumentList />} />
        <Route path="/document/:id" element={<DocumentDetails />} />
        <Route path="/document/:id/section/:sectionId" element={<SectionContentEditor />} />
      </Routes>
    </Router>
  );
}

export default App;