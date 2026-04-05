import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { api } from "../services/api";

export default function Register() {
  const [form, setForm] = useState({
    name: "",
    email: "",
  });
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setLoading(true);

    try {
      await api.post("/api/auth/register", {
        name: form.name.trim(),
        email: form.email.trim(),
      });
      navigate("/otp", { state: { email: form.email.trim() } });
    } catch (err: any) {
      setError(err?.response?.data?.detail || "Unable to register. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-6">
      <div className="w-full max-w-md bg-white rounded-2xl border border-gray-200 shadow-sm p-8">
        <div className="text-center mb-8">
          <h1 className="text-xl font-bold text-gray-900">Interview Assessment Platform</h1>
          <p className="text-sm text-gray-500 mt-1">Create your candidate profile</p>
        </div>

        <h2 className="text-lg font-semibold text-gray-900 mb-6">Candidate Registration</h2>

        <form className="space-y-4" onSubmit={handleSubmit}>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1.5">Full Name</label>
            <input
              className="w-full bg-gray-100 border border-gray-200 rounded-xl py-3 px-4 text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent focus:bg-white transition-all duration-150"
              placeholder="John Doe"
              value={form.name}
              onChange={(e) =>
                setForm({ ...form, name: e.target.value })
              }
              required
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1.5">Email Address</label>
            <input
              type="email"
              className="w-full bg-gray-100 border border-gray-200 rounded-xl py-3 px-4 text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent focus:bg-white transition-all duration-150"
              placeholder="john@example.com"
              value={form.email}
              onChange={(e) =>
                setForm({ ...form, email: e.target.value })
              }
              required
            />
          </div>

          {error && <p className="text-xs text-red-500 mt-1">{error}</p>}

          <button
            disabled={loading}
            className="w-full mt-4 bg-blue-500 hover:bg-blue-600 text-white font-semibold py-3 px-6 rounded-xl transition-colors duration-150 shadow-sm hover:shadow-md disabled:opacity-70 disabled:cursor-not-allowed"
          >
            {loading ? "SENDING OTP..." : "REGISTER & SEND OTP"}
          </button>

          <p className="text-center mt-6 text-sm text-gray-500">
            Already registered?{" "}
            <Link to="/" className="text-blue-500 hover:text-blue-600 font-medium underline-offset-2 hover:underline transition-colors">
              Sign In
            </Link>
          </p>
        </form>
      </div>
    </div>
  );
}