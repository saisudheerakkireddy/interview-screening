import { useEffect, useMemo, useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../services/api";

type Question = {
  id: number;
  category?: string | null;
  topic?: string | null;
  question_type?: string | null;
  question_text?: string | null;
  option_a?: string | null;
  option_b?: string | null;
  option_c?: string | null;
  option_d?: string | null;
  correct_answer?: string | null;
};

export default function AdminQuestionBank() {
  const navigate = useNavigate();

  const [questions, setQuestions] = useState<Question[]>([]);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState("");
  const [query, setQuery] = useState("");
  const [selectedTopic, setSelectedTopic] = useState("All");

  useEffect(() => {
    const load = async () => {
      try {
        setLoadError("");
        const res = await api.get("/api/admin/questions", {
          headers: { "X-Auth-Role": "admin" },
        });
        setQuestions(res.data);
      } catch {
        setQuestions([]);
        setLoadError("Unable to fetch questions. Make sure backend is running on port 8000 and admin auth is valid.");
      } finally {
        setLoading(false);
      }
    };

    load();
  }, []);

  const topics = useMemo(() => {
    const unique = Array.from(new Set(questions.map((q) => q.topic || q.category).filter(Boolean)));
    return ["All", ...unique] as string[];
  }, [questions]);

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return questions.filter((item) => {
      const topic = item.topic || item.category || "";
      const topicMatch = selectedTopic === "All" || topic === selectedTopic;
      const textMatch =
        !q ||
        (item.question_text || "").toLowerCase().includes(q) ||
        (item.correct_answer || "").toLowerCase().includes(q) ||
        (item.option_a || "").toLowerCase().includes(q) ||
        (item.option_b || "").toLowerCase().includes(q) ||
        (item.option_c || "").toLowerCase().includes(q) ||
        (item.option_d || "").toLowerCase().includes(q);
      return topicMatch && textMatch;
    });
  }, [questions, query, selectedTopic]);

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white border-b border-gray-200 px-6 py-4 flex justify-between items-center">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Question Bank</h1>
          <p className="text-sm text-gray-500 mt-1">Browse and search interview questions</p>
        </div>
        <button
          onClick={() => navigate("/admin/dashboard")}
          className="text-blue-500 hover:bg-blue-50 font-medium py-2 px-4 rounded-lg transition-colors duration-150"
        >
          Back to Dashboard
        </button>
      </header>

      <main className="max-w-6xl mx-auto py-8 px-6">
        <div className="bg-white rounded-2xl border border-gray-200 shadow-sm p-6 mb-6">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
            <input
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search question text, option, or answer"
              className="md:col-span-2 w-full bg-gray-100 border border-gray-200 rounded-xl py-3 px-4 text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent focus:bg-white transition-all duration-150"
            />
            <select
              value={selectedTopic}
              onChange={(e) => setSelectedTopic(e.target.value)}
              className="w-full bg-gray-100 border border-gray-200 rounded-xl py-3 px-4 text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent focus:bg-white transition-all duration-150"
            >
              {topics.map((topic) => (
                <option key={topic} value={topic}>
                  {topic}
                </option>
              ))}
            </select>
          </div>
          <p className="text-xs text-gray-500 mt-3">
            Showing {filtered.length} of {questions.length} questions
          </p>
        </div>

        <div className="bg-white rounded-2xl border border-gray-200 shadow-sm p-6">
          {loading ? (
            <p className="text-sm text-gray-500">Loading question bank...</p>
          ) : loadError ? (
            <p className="text-sm text-red-600">{loadError}</p>
          ) : filtered.length === 0 ? (
            <p className="text-sm text-gray-500">No questions found for this filter.</p>
          ) : (
            <div className="space-y-4">
              {filtered.map((q) => (
                <div key={q.id} className="border border-gray-200 rounded-xl p-4">
                  <div className="flex items-center justify-between mb-2">
                    <span className="inline-flex items-center px-3 py-1 rounded-lg text-xs font-medium bg-blue-50 text-blue-600">
                      {q.topic || q.category || "Uncategorized"}
                    </span>
                    <span className="text-xs text-gray-500">#{q.id}</span>
                  </div>
                  <p className="text-sm font-medium text-gray-900 mb-3">{q.question_text}</p>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-sm text-gray-700">
                    <p>A. {q.option_a}</p>
                    <p>B. {q.option_b}</p>
                    <p>C. {q.option_c}</p>
                    <p>D. {q.option_d}</p>
                  </div>
                  <p className="mt-3 text-sm">
                    <span className="font-medium text-gray-900">Correct answer:</span>{" "}
                    <span className="text-green-700">{q.correct_answer || "-"}</span>
                  </p>
                </div>
              ))}
            </div>
          )}
        </div>
      </main>
    </div>
  );
}
