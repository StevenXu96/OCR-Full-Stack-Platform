import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { getRun } from '../api/ocr';

export default function RunDetail() {
  const { id } = useParams();
  const [run, setRun] = useState<any>(null);
  useEffect(() => {
    let poll: any;
    async function fetchOnce() {
      const data = await getRun(Number(id));
      setRun(data);
      if (data.status === 'PENDING' || data.status === 'RUNNING') {
        poll = setTimeout(fetchOnce, 2000);
      }
    }
    fetchOnce();
    return () => clearTimeout(poll);
  }, [id]);

  if (!run) return <div>Loading...</div>;
  return (
    <div style={{padding:20}}>
      <h2>Run #{run.id}</h2>
      <p>Status: {run.status}</p>
      {run.status === 'COMPLETED' && (
        <div>
          <h3>OCR Text</h3>
          <pre style={{whiteSpace:'pre-wrap'}}>{run.ocr_text}</pre>
          <h3>Preview</h3>
          <img src={`/api/v1/runs/${run.id}/artifact`} alt="uploaded" style={{maxWidth: '600px'}} />
        </div>
      )}
      {run.status === 'FAILED' && <div>Error: {run.error}</div>}
    </div>
  );
}
