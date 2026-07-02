import { Routes, Route } from "react-router-dom";

import Login from "../pages/auth/Login";
import Register from "../pages/auth/Register";
import Dashboard from "../pages/dashboard/Dashboard";

import ProtectedRoute from "../components/ProtectedRoute";
import InterviewSetup from "../pages/interview/InterviewSetup";
import LiveInterview from "../pages/interview/LiveInterview";
import Results from "../pages/interview/Results";
import InterviewHistory from "../pages/interview/InterviewHistory";
import ResumeUpload from "../pages/resume/ResumeUpload";
import CodingRound from "../pages/coding/CodingRound";
import VoiceInterview from "../pages/interview/VoiceInterview";
import FinalReport from "../pages/interview/FinalReport";
import Analytics from "../pages/dashboard/Analytics";
import Leaderboard from "../pages/dashboard/Leaderboard";

export default function AppRoutes() {
    return (
        <Routes>

            <Route
                path="/"
                element={<Login />}
            />

            <Route
                path="/register"
                element={<Register />}
            />

            <Route
                path="/dashboard"
                element={
                    <ProtectedRoute>
                        <Dashboard />
                    </ProtectedRoute>
                }
            />

            <Route
                path="/interview/setup"
                element={
                    <ProtectedRoute>
                        <InterviewSetup />
                    </ProtectedRoute>
                }
            />

            <Route
                path="/interview/result"
                element={
                    <ProtectedRoute>
                        <Results />
                    </ProtectedRoute>
                }
            />
            <Route
                path="/interview/live"
                element={
                    <ProtectedRoute>
                        <VoiceInterview />
                    </ProtectedRoute>
                }
            />
            <Route
                path="/interview/history"
                element={
                    <ProtectedRoute>
                        <InterviewHistory />
                    </ProtectedRoute>
                }
            />

            <Route
                path="/resume"
                element={
                    <ProtectedRoute>
                        <ResumeUpload />
                    </ProtectedRoute>
                }
            />

            <Route 
            path = "/interview/report"
            element = {
                <ProtectedRoute>
                    <FinalReport />
                </ProtectedRoute>
            }
            />
        <Route
            path="/coding"
            element={
                <ProtectedRoute>
                    <CodingRound />
                </ProtectedRoute>
            }
        />
        <Route
            path="/analytics"
            element={
                <ProtectedRoute>
                    <Analytics />
                </ProtectedRoute>
            }
        />
        <Route
            path="/leaderboard"
            element={
                <ProtectedRoute>
                    <Leaderboard />
                </ProtectedRoute>
            }
        />

    </Routes>
  );
}