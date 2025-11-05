import React, { useState } from 'react';
import { createRun } from '../api/ocr';
import { useNavigate } from 'react-router-dom';

export default function UploadPage() {
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const nav = useNavigate();

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!file) return;
    setLoading(true);
    try {
      const run = await createRun(file);
      nav(`/runs/${run.id}`);
    } catch (err) {
      alert('Upload failed');
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{padding:20}}>
      <h1>OCR Upload</h1>
      <form onSubmit={onSubmit}>
        <input type="file" accept="image/*,application/pdf" onChange={e => setFile(e.target.files?.[0] ?? null)} />
        <button type="submit" disabled={!file || loading}>{loading ? 'Uploading...' : 'Upload'}</button>
      </form>
    </div>
  );
}
