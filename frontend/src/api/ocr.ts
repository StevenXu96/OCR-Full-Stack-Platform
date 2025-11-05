export async function createRun(file: File) {
  const form = new FormData();
  form.append('file', file);
  const res = await fetch('/api/v1/runs', { method: 'POST', body: form });
  if (!res.ok) throw new Error('Upload failed');
  return res.json();
}

export async function getRun(id: number) {
  const res = await fetch(`/api/v1/runs/${id}`);
  if (!res.ok) throw new Error('Run not found');
  return res.json();
}
