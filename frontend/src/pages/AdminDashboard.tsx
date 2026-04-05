import React, { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import UploadQuestions from "../components/UploadQuestions";
import { api } from "../services/api";

const AdminDashboard: React.FC = () => {
  const navigate = useNavigate();
  const [candidates, setCandidates] = useState<any[]>([]);
  const [dashboard, setDashboard] = useState({
    total_candidates: 0,
    active_sessions: 0,
    avg_score: 0,
    flagged_count: 0,
  });
  const [categories, setCategories] = useState<any[]>([]);
  const [newCategoryName, setNewCategoryName] = useState("");
  const [newCategoryDesc, setNewCategoryDesc] = useState("");
  const [timerMinutes, setTimerMinutes] = useState("60");

  const [selectedSessionId, setSelectedSessionId] = useState<number | null>(null);
  const [reportData, setReportData] = useState<any>(null);
  const [loadingReport, setLoadingReport] = useState(false);

  const buildDashboardStats = (candidateRows: any[]) => {
    const totalCandidates = candidateRows.length;
    const completed = candidateRows.filter((c) => c.status === "completed");
    const activeSessions = candidateRows.filter((c) => c.status === "in_progress").length;
    const avgScore =
      completed.length > 0
        ? completed.reduce((sum, c) => sum + (typeof c.latest_score === "number" ? c.latest_score : 0), 0) /
          completed.length
        : 0;

    setDashboard({
      total_candidates: totalCandidates,
      active_sessions: activeSessions,
      avg_score: avgScore,
      flagged_count: 0,
    });
  };

  const loadDashboard = async () => {
    try {
      const res = await api.get("/api/admin/dashboard", { headers: { "X-Auth-Role": "admin" } });
      const candidateRows = Array.isArray(res.data) ? res.data : [];
      setCandidates(candidateRows);
      buildDashboardStats(candidateRows);
    } catch {
      setCandidates([]);
      setDashboard({
        total_candidates: 0,
        active_sessions: 0,
        avg_score: 0,
        flagged_count: 0,
      });
    }
  };

  const loadCategories = async () => {
    try {
      const res = await api.get("/api/admin/categories", { headers: { "X-Auth-Role": "admin" } });
      setCategories(res.data);
    } catch {
      setCategories([]);
    }
  };

  useEffect(() => {
    loadDashboard();
    loadCategories();
  }, []);

  const createCategory = async () => {
    if (!newCategoryName.trim()) return;
    await api.post(
      "/api/admin/categories",
      { name: newCategoryName, description: newCategoryDesc },
      { headers: { "X-Auth-Role": "admin" } },
    );
    setNewCategoryName("");
    setNewCategoryDesc("");
    loadCategories();
  };

  const viewReport = async (sessionId: number) => {
    setLoadingReport(true);
    setSelectedSessionId(sessionId);

    try {
      const res = await api.get(`/api/admin/candidate-report/${sessionId}`, { headers: { "X-Auth-Role": "admin" } });
      setReportData(res.data);
    } finally {
      setLoadingReport(false);
    }
  };

  const closeReport = () => {
    setSelectedSessionId(null);
    setReportData(null);
  };

  const handleLogout = () => {
    localStorage.removeItem("adminToken");
    navigate("/admin");
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white border-b border-gray-200 px-6 py-4 flex justify-between items-center">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Admin Dashboard</h1>
          <p className="text-sm text-gray-500 mt-1">Manage candidates and assessment settings</p>
        </div>
        <button
          onClick={handleLogout}
          className="text-blue-500 hover:bg-blue-50 font-medium py-2 px-4 rounded-lg transition-colors duration-150"
        >
          Logout
        </button>
      </header>

      <main className="max-w-6xl mx-auto py-8 px-6">
        {!selectedSessionId && (
          <>
            <div className="flex justify-end mb-4">
              <button
                onClick={() => navigate("/admin/questions")}
                className="bg-white hover:bg-gray-50 text-gray-700 font-medium py-2.5 px-4 rounded-xl border border-gray-200 transition-colors duration-150"
              >
                View Question Bank
              </button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
              <div className="bg-white rounded-2xl border border-gray-200 p-5 text-center">
                <p className="text-2xl font-bold text-blue-500 font-mono">{dashboard.total_candidates}</p>
                <p className="text-xs text-gray-500 mt-1 font-medium uppercase tracking-wide">Total Candidates</p>
              </div>
              <div className="bg-white rounded-2xl border border-gray-200 p-5 text-center">
                <p className="text-2xl font-bold text-blue-500 font-mono">{dashboard.active_sessions}</p>
                <p className="text-xs text-gray-500 mt-1 font-medium uppercase tracking-wide">Active Sessions</p>
              </div>
              <div className="bg-white rounded-2xl border border-gray-200 p-5 text-center">
                <p className="text-2xl font-bold text-blue-500 font-mono">{dashboard.avg_score.toFixed(1)}%</p>
                <p className="text-xs text-gray-500 mt-1 font-medium uppercase tracking-wide">Average Score</p>
              </div>
            </div>

            <div className="bg-white rounded-2xl border border-gray-200 shadow-sm p-6 mb-8">
              <h2 className="text-lg font-semibold text-gray-900 mb-4">Candidates</h2>
              <div className="overflow-x-auto">
                <table className="w-full border-collapse">
                  <thead>
                    <tr>
                      <th className="text-xs font-semibold text-gray-500 uppercase tracking-wider py-3 px-4 text-left bg-gray-50">Name</th>
                      <th className="text-xs font-semibold text-gray-500 uppercase tracking-wider py-3 px-4 text-left bg-gray-50">Email</th>
                      <th className="text-xs font-semibold text-gray-500 uppercase tracking-wider py-3 px-4 text-left bg-gray-50">Status</th>
                      <th className="text-xs font-semibold text-gray-500 uppercase tracking-wider py-3 px-4 text-left bg-gray-50">Score</th>
                      <th className="text-xs font-semibold text-gray-500 uppercase tracking-wider py-3 px-4 text-left bg-gray-50">Actions</th>
                    </tr>
                  </thead>
                  <tbody>
                    {candidates.map((c) => (
                      <tr key={c.candidate_id}>
                        <td className="py-3 px-4 text-sm text-gray-700 border-t border-gray-100">{c.name}</td>
                        <td className="py-3 px-4 text-sm text-gray-700 border-t border-gray-100">{c.email}</td>
                        <td className="py-3 px-4 text-sm text-gray-700 border-t border-gray-100">
                          <span className={c.status === "completed"
                            ? "inline-flex items-center px-3 py-1 rounded-lg text-xs font-medium bg-green-50 text-green-600"
                            : "inline-flex items-center px-3 py-1 rounded-lg text-xs font-medium bg-amber-50 text-amber-500"}
                          >
                            {c.status}
                          </span>
                        </td>
                        <td className="py-3 px-4 text-sm text-gray-700 border-t border-gray-100 font-mono">
                          {c.latest_score !== null ? `${c.latest_score.toFixed(1)}%` : "N/A"}
                        </td>
                        <td className="py-3 px-4 text-sm text-gray-700 border-t border-gray-100">
                          {c.latest_session_id ? (
                            <button
                              onClick={() => viewReport(c.latest_session_id)}
                              className="text-blue-500 hover:bg-blue-50 font-medium py-2 px-4 rounded-lg transition-colors duration-150"
                            >
                              View Report
                            </button>
                          ) : (
                            <span className="text-xs text-gray-400">No sessions</span>
                          )}
                        </td>
                      </tr>
                    ))}
                    {candidates.length === 0 && (
                      <tr>
                        <td colSpan={5} className="py-3 px-4 text-sm text-gray-700 border-t border-gray-100 text-center">
                          No candidate sessions recorded yet.
                        </td>
                      </tr>
                    )}
                  </tbody>
                </table>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-8">
              <div className="bg-white rounded-2xl border border-gray-200 shadow-sm p-6">
                <h2 className="text-lg font-semibold text-gray-900 mb-4">Upload Questions</h2>
                <div className="border-2 border-dashed border-gray-300 rounded-xl p-8 text-center hover:border-blue-400 transition-all duration-200 mb-4">
                  <p className="text-sm text-gray-500">Use the uploader below to import a question bank.</p>
                </div>
                <UploadQuestions />
              </div>

              <div className="bg-white rounded-2xl border border-gray-200 shadow-sm p-6">
                <h2 className="text-lg font-semibold text-gray-900 mb-4">Categories</h2>
                <ul className="space-y-3 mb-6">
                  {categories.map((cat) => (
                    <li key={cat.id} className="flex items-center justify-between border border-gray-200 rounded-xl p-3">
                      <div>
                        <p className="text-sm font-medium text-gray-900">{cat.name}</p>
                        <p className="text-sm text-gray-500">{cat.description || "No description"}</p>
                      </div>
                      <span className="inline-flex items-center px-3 py-1 rounded-lg text-xs font-medium bg-gray-100 text-gray-600">
                        Active
                      </span>
                    </li>
                  ))}
                </ul>

                <div className="border-t border-gray-200 pt-4">
                  <h3 className="text-sm font-semibold text-gray-900 mb-3">Create Category</h3>
                  <div className="space-y-3">
                    <input
                      value={newCategoryName}
                      onChange={(e) => setNewCategoryName(e.target.value)}
                      placeholder="Category name"
                      className="w-full bg-gray-100 border border-gray-200 rounded-xl py-3 px-4 text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent focus:bg-white transition-all duration-150"
                    />
                    <textarea
                      value={newCategoryDesc}
                      onChange={(e) => setNewCategoryDesc(e.target.value)}
                      placeholder="Description (optional)"
                      className="w-full bg-gray-100 border border-gray-200 rounded-xl py-3 px-4 text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent focus:bg-white transition-all duration-150"
                    />
                    <button
                      onClick={createCategory}
                      className="w-full bg-white hover:bg-gray-50 text-gray-700 font-medium py-3 px-6 rounded-xl border border-gray-200 transition-colors duration-150"
                    >
                      Save Category
                    </button>
                  </div>
                </div>
              </div>
            </div>

            <div className="bg-white rounded-2xl border border-gray-200 shadow-sm p-6">
              <h2 className="text-lg font-semibold text-gray-900 mb-4">Timer Settings</h2>
              <div className="flex flex-col md:flex-row gap-3">
                <input
                  value={timerMinutes}
                  onChange={(e) => setTimerMinutes(e.target.value)}
                  className="w-full bg-gray-100 border border-gray-200 rounded-xl py-3 px-4 text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent focus:bg-white transition-all duration-150"
                  placeholder="Duration in minutes"
                />
                <button className="bg-white hover:bg-gray-50 text-gray-700 font-medium py-3 px-6 rounded-xl border border-gray-200 transition-colors duration-150">
                  Save
                </button>
              </div>
            </div>
          </>
        )}

        {selectedSessionId && (
          <div className="bg-white rounded-2xl border border-gray-200 shadow-sm p-6 mt-8">
            {loadingReport ? (
              <div className="text-center py-8 text-sm text-gray-500">Generating AI critique analysis...</div>
            ) : reportData ? (
              <div>
                <div className="flex justify-between items-center mb-6 border-b border-gray-200 pb-4">
                  <button
                    onClick={closeReport}
                    className="text-blue-500 hover:bg-blue-50 font-medium py-2 px-4 rounded-lg transition-colors duration-150"
                  >
                    Back to Dashboard
                  </button>
                  <button
                    onClick={() => window.print()}
                    className="bg-white hover:bg-gray-50 text-gray-700 font-medium py-3 px-6 rounded-xl border border-gray-200 transition-colors duration-150"
                  >
                    Export PDF
                  </button>
                </div>

                <div className="mb-6">
                  <h3 className="text-lg font-semibold text-gray-900">Candidate Assessment Report</h3>
                  <p className="text-sm text-gray-500 mt-1">
                    {reportData.candidate.name} ({reportData.candidate.email})
                  </p>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
                  <div className="bg-white rounded-2xl border border-gray-200 p-5 text-center">
                    <p className="text-2xl font-bold text-blue-500 font-mono">{reportData.session.score.toFixed(1)}%</p>
                    <p className="text-xs text-gray-500 mt-1 font-medium uppercase tracking-wide">Final Score</p>
                  </div>
                  <div className="bg-white rounded-2xl border border-gray-200 p-5 text-center">
                    <p className="text-2xl font-bold text-blue-500 font-mono">
                      {Math.round((new Date(reportData.session.end_time).getTime() - new Date(reportData.session.start_time).getTime()) / 60000)} mins
                    </p>
                    <p className="text-xs text-gray-500 mt-1 font-medium uppercase tracking-wide">Time Elapsed</p>
                  </div>
                </div>

                <div className="bg-white rounded-2xl border border-gray-200 shadow-sm p-6 mb-6">
                  <h4 className="text-lg font-semibold text-gray-900 mb-3">Gemini AI Critique</h4>
                  <p className="text-sm text-gray-700 whitespace-pre-wrap leading-relaxed">{reportData.ai_critique}</p>
                </div>

                <div className="bg-white rounded-2xl border border-gray-200 shadow-sm p-6">
                  <h4 className="text-lg font-semibold text-gray-900 mb-4">Detailed Answer Breakdown</h4>
                  <div className="space-y-4">
                    {reportData.breakdown.map((item: any, idx: number) => (
                      <div key={item.question_id} className="border border-gray-200 rounded-xl p-4">
                        <p className="text-sm font-medium text-gray-900 mb-3">
                          {idx + 1}. {item.question_text}
                        </p>
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                          <div className="bg-gray-50 border border-gray-200 rounded-xl p-3">
                            <p className="text-xs text-gray-500 mb-1 font-medium uppercase tracking-wide">Candidate Answer</p>
                            <p className={item.is_correct ? "text-green-600 text-sm font-medium" : "text-red-600 text-sm font-medium"}>
                              {item.chosen_answer || "Skipped"}
                            </p>
                          </div>
                          <div className="bg-blue-50 border border-blue-100 rounded-xl p-3">
                            <p className="text-xs text-blue-600 mb-1 font-medium uppercase tracking-wide">Correct Schema</p>
                            <p className="text-sm text-gray-700">{item.correct_answer}</p>
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            ) : null}
          </div>
        )}
      </main>
    </div>
  );
};

export default AdminDashboard;
