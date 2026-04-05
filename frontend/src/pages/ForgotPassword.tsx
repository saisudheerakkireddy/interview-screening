import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

export default function ForgotPassword() {
  const [email, setEmail] = useState("");
  const navigate = useNavigate();

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    // Mocking sending email
    alert(`Reset instructions sent to ${email}`);
    navigate("/");
  };

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-6">
      <div className="w-full max-w-md bg-white rounded-2xl border border-gray-200 shadow-sm p-8">
        <div className="text-center mb-8">
          <h1 className="text-xl font-bold text-gray-900">Interview Assessment Platform</h1>
          <p className="text-sm text-gray-500 mt-1">Recover your account access</p>
        </div>

        <h2 className="text-lg font-semibold text-gray-900 mb-6">Forgot Password</h2>
        <p className="text-sm text-gray-500 mb-6">
            Enter your email address to receive password reset instructions.
        </p>

        <form className="space-y-4" onSubmit={handleSubmit}>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1.5">Email Address</label>
            <input
              type="email"
              className="w-full bg-gray-100 border border-gray-200 rounded-xl py-3 px-4 text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent focus:bg-white transition-all duration-150"
              placeholder="john@example.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>

          <button className="w-full mt-4 bg-blue-500 hover:bg-blue-600 text-white font-semibold py-3 px-6 rounded-xl transition-colors duration-150 shadow-sm hover:shadow-md">
            SEND RESET INSTRUCTIONS
          </button>

          <p className="text-center mt-6 text-sm text-gray-500">
            Remember your password?{" "}
            <Link to="/" className="text-blue-500 hover:text-blue-600 font-medium underline-offset-2 hover:underline transition-colors">
              Sign In
            </Link>
          </p>
        </form>
      </div>
    </div>
  );
}
