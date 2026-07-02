import { useNavigate } from "react-router-dom";

export default function Navbar() {
  const navigate = useNavigate();

  const logout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  return (
    <nav className="navbar navbar-dark bg-dark px-4">
      <span className="navbar-brand fs-4">
        AI Interview Platform
      </span>

      <button
        className="btn btn-danger"
        onClick={logout}
      >
        Logout
      </button>
    </nav>
  );
}