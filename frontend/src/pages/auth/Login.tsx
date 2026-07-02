import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { login } from "../../services/authService";


export default function Login() {

    const navigate = useNavigate();

    const [email, setEmail] = useState("");

    const [password, setPassword] = useState("");

    const handleLogin = async () => {

        try {

            const data = await login({ email, password });

            localStorage.setItem(
                "token",
                data.access_token
            );

            navigate("/dashboard");

        } catch {

            alert("Invalid Credentials");

        }

    };

    return (
        <div className="container vh-100 d-flex justify-content-center align-items-center">

            <div className="card shadow p-5" style={{ width: 400 }}>

                <h2 className="mb-4 text-center">
                    AI Interview Platform
                </h2>

                <input
                    className="form-control mb-3"
                    placeholder="Email"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                />

                <input
                    type="password"
                    className="form-control mb-3"
                    placeholder="Password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                />

                <button
                    className="btn btn-primary"
                    onClick={handleLogin}
                >
                    Login
                </button>

            </div>

        </div>
    );
}