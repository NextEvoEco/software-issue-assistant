import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom';
import { AppShell } from './components/AppShell';
import { FileListPage } from './pages/FileListPage';
import { FileUploadPage } from './pages/FileUploadPage';
import { IssueTraceSearchPage } from './pages/IssueTraceSearchPage';

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<AppShell />}>
          <Route path="/" element={<IssueTraceSearchPage />} />
          <Route path="/files" element={<FileListPage />} />
          <Route path="/files/upload" element={<FileUploadPage />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
