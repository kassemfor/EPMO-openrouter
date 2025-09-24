import { useEffect, useMemo, useState } from 'react';
import { ViewMode, Gantt } from 'gantt-task-react';
import 'gantt-task-react/dist/index.css';
import dayjs from 'dayjs';
import { getProjectTasks } from '../../services/pmoService';
import { useParams } from 'react-router-dom';

function toGanttTasks(rows) {
  return rows.map((r) => ({
    id: r.id,
    name: r.name,
    start: new Date(r.start_date),
    end: new Date(r.end_date),
    type: 'task',
    progress: Number(r.progress ?? 0),
    dependencies: r.dependencies ? r.dependencies.split(',').map(s => s.trim()) : [],
    styles: {
      backgroundColor:
        r.status === 'done' ? '#16a34a' :
        r.status === 'blocked' ? '#dc2626' :
        r.status === 'in_progress' ? '#2563eb' :
        '#6b7280',
      progressColor: '#0ea5e9',
      progressSelectedColor: '#0284c7'
    }
  }));
}

const fallback = [
  { id: 't1', name: 'Initiation', start: dayjs().subtract(10, 'day').toDate(), end: dayjs().subtract(5, 'day').toDate(), type: 'task', progress: 100 },
  { id: 't2', name: 'Planning', start: dayjs().subtract(4, 'day').toDate(), end: dayjs().add(2, 'day').toDate(), type: 'task', progress: 60, dependencies: ['t1'] },
  { id: 't3', name: 'Execution', start: dayjs().add(3, 'day').toDate(), end: dayjs().add(18, 'day').toDate(), type: 'task', progress: 10, dependencies: ['t2'] }
];

export default function Schedule() {
  const { projectId } = useParams();
  const [tasks, setTasks] = useState([]);
  const [mode, setMode] = useState(ViewMode.Week);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let mounted = true;
    async function load() {
      try {
        if (!projectId) throw new Error('Missing projectId');
        const rows = await getProjectTasks(projectId);
        if (mounted) setTasks(rows.length ? toGanttTasks(rows) : fallback);
      } catch (e) {
        console.error('Failed to load tasks', e);
        setTasks(fallback);
      } finally {
        if (mounted) setLoading(false);
      }
    }
    load();
    return () => { mounted = false; };
  }, [projectId]);

  const columnWidth = useMemo(() => {
    switch (mode) {
      case ViewMode.Day: return 60;
      case ViewMode.Week: return 200;
      case ViewMode.Month: return 300;
      default: return 200;
    }
  }, [mode]);

  if (loading) return <div className="card">Loading schedule…</div>;

  return (
    <div className="card" style={{display:'grid', gap:12}}>
      <div style={{display:'flex', alignItems:'center', gap:8}}>
        <h1 style={{margin:0, fontSize:18, flex:1}}>Project Schedule</h1>
        <label>View:</label>
        <select value={mode} onChange={(e) => setMode(e.target.value)}>
          <option value={ViewMode.Day}>Day</option>
          <option value={ViewMode.Week}>Week</option>
          <option value={ViewMode.Month}>Month</option>
        </select>
      </div>

      <div style={{ background:'#fff', color:'#000', borderRadius:8, overflow:'auto' }}>
        <Gantt
          tasks={tasks}
          viewMode={mode}
          columnWidth={columnWidth}
          listCellWidth="220px"
          barProgressColor="#38bdf8"
          onClick={(task) => console.log('Task click', task)}
          onDateChange={(task) => console.log('Date change', task)}
          onProgressChange={(task) => console.log('Progress change', task)}
        />
      </div>
    </div>
  );
}
