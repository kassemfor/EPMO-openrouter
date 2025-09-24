import { Routes, Route, Link } from 'react-router-dom';
import Home from './pages/Home.jsx';
import ProjectsIndex from './pages/projects/Index.jsx';
import Schedule from './pages/projects/Schedule.jsx';

export default function AppRoutes() {
  return (
    <>
      <header className="header">
        <div><strong>EPMO Gantt</strong></div>
        <nav style={{display:'flex', gap:12}}>
          <Link to="/">Home</Link>
          <Link to="/projects">Projects</Link>
        </nav>
      </header>
      <main className="container">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/projects" element={<ProjectsIndex />} />
          <Route path="/projects/:projectId/schedule" element={<Schedule />} />
        </Routes>
      </main>
    </>
  );
}
