import { Link } from 'react-router-dom';

export default function Home() {
  return (
    <div className="card">
      <h2>Welcome to the EPMO Gantt Demo</h2>
      <p>
        This app renders a Gantt schedule for a given project from Supabase
        <code> public.project_tasks </code>. If no tasks are found, it shows fallback
        sample tasks.
      </p>
      <p>
        Go to <Link to="/projects">Projects</Link> to open a schedule by Project UUID.
      </p>
    </div>
  );
}
