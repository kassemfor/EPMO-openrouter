import { useState } from 'react';
import { useNavigate } from 'react-router-dom';

export default function ProjectsIndex() {
  const [pid, setPid] = useState('');
  const nav = useNavigate();

  return (
    <div className="card">
      <h3>Open a Project Schedule</h3>
      <p>Paste a Project UUID (from your Supabase public.projects table) and open its Gantt schedule.</p>
      <div style={{display:'flex', alignItems:'center', gap:8}}>
        <input className="input" placeholder="Project UUID" value={pid} onChange={(e)=>setPid(e.target.value)} />
        <button className="btn" onClick={()=> pid && nav(`/projects/${pid}/schedule`)}>Open Schedule</button>
      </div>
      <p style={{marginTop:12, color:'#95a1c5'}}>
        Tip: If no tasks exist for the project, the page will show fallback tasks to demonstrate the Gantt.
      </p>
    </div>
  );
}
