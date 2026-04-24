import { Link } from "react-router-dom";

function Sidebar() {
  return (
    <div className="sidebar">
      <h2>Dropout AI</h2>

      <Link to="/dashboard">Dashboard</Link>
      <Link to="/students">Students</Link>
      <Link to="/upload">Upload</Link>
      <Link to="/analytics">Analytics</Link>
    </div>
  );
}

export default Sidebar;