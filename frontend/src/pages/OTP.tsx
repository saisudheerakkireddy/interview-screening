import { useNavigate, useLocation } from "react-router-dom";
import { useState, useEffect } from "react";
import { api } from "../services/api";

export default function OTP() {
  const [otp, setOtp] = useState(["", "", "", "", "", ""]);
  const [timer, setTimer] = useState(120); // 2 minutes
  const [error, setError] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [resending, setResending] = useState(false);
  const navigate = useNavigate();
  const location = useLocation();
  const email: string = location.state?.email || "";

  useEffect(() => {
    const interval = setInterval(() => {
      setTimer((prev) => (prev > 0 ? prev - 1 : 0));
    }, 1000);
    return () => clearInterval(interval);
  }, []);

  const handleChange = (index: number, value: string) => {
    if (value.length > 1) value = value.slice(-1);
    const newOtp = [...otp];
    newOtp[index] = value;
    setOtp(newOtp);

    // Auto-focus next input
    if (value && index < 5) {
      const nextInput = document.getElementById(`otp-${index + 1}`);
      nextInput?.focus();
    }
  };

  const handleKeyDown = (index: number, e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === "Backspace" && !otp[index] && index > 0) {
      const prevInput = document.getElementById(`otp-${index - 1}`);
      prevInput?.focus();
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    if (!email) {
      setError("Email is missing. Please start from login/registration again.");
      return;
    }

    const otpCode = otp.join("").trim();
    if (otpCode.length !== 6) {
      setError("Please enter the full 6-digit OTP.");
      return;
    }

    setSubmitting(true);
    try {
      const response = await api.post("/api/auth/verify", {
        email,
        otp_code: otpCode,
      });
      localStorage.setItem("candidateToken", response.data.access_token);
      navigate("/test");
    } catch (err: any) {
      setError(err?.response?.data?.detail || "OTP verification failed.");
    } finally {
      setSubmitting(false);
    }
  };

  const handleResend = async () => {
    if (!email) {
      setError("Email is missing. Please go back and try again.");
      return;
    }

    setError("");
    setResending(true);
    try {
      await api.post("/api/auth/register", { name: "Returning User", email });
      setOtp(["", "", "", "", "", ""]);
      setTimer(120);
    } catch (err: any) {
      setError(err?.response?.data?.detail || "Could not resend OTP.");
    } finally {
      setResending(false);
    }
  };

  const formatTime = (seconds: number) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs < 10 ? "0" : ""}${secs}`;
  };

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-6">
      <div className="w-full max-w-md bg-white rounded-2xl border border-gray-200 shadow-sm p-8">
        <div className="mb-8 text-center">
          <div className="mx-auto mb-4 h-12 w-12 rounded-xl bg-blue-50 flex items-center justify-center">
            <svg className="h-6 w-6 text-blue-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M3 8l9 6 9-6M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
            </svg>
          </div>
          <h2 className="text-lg font-semibold text-gray-900">Check your email</h2>
          <p className="text-sm text-gray-500 mt-1">We sent a code to {email || "your@email.com"}</p>
        </div>

        <form className="space-y-6" onSubmit={handleSubmit}>
          <div className="flex justify-between gap-2">
            {otp.map((digit, index) => (
              <input
                key={index}
                id={`otp-${index}`}
                type="text"
                maxLength={1}
                value={digit}
                onChange={(e) => handleChange(index, e.target.value)}
                onKeyDown={(e) => handleKeyDown(index, e)}
                className="w-12 h-12 bg-gray-100 border border-gray-200 rounded-xl text-gray-900 text-lg font-semibold font-mono text-center outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent focus:bg-white transition-all duration-150"
              />
            ))}
          </div>

          <div className="text-center space-y-2">
            <p className="text-sm text-gray-500">
              OTP expires in: <span className="text-blue-500 font-mono">{formatTime(timer)}</span>
            </p>
            <button 
              type="button"
              onClick={handleResend}
              className="text-sm text-blue-500 hover:text-blue-600 font-medium hover:underline transition-colors duration-150 disabled:opacity-50 disabled:no-underline"
              disabled={timer > 0 || resending}
            >
              {resending ? "Resending..." : "Resend OTP"}
            </button>
          </div>

          {error && <p className="text-xs text-red-500 text-center">{error}</p>}

          <button
            disabled={submitting}
            className="w-full bg-blue-500 hover:bg-blue-600 text-white font-semibold py-3 px-6 rounded-xl transition-colors duration-150 shadow-sm hover:shadow-md disabled:opacity-70 disabled:cursor-not-allowed"
          >
            {submitting ? "VERIFYING..." : "VERIFY & CONTINUE"}
          </button>

          <p 
            className="text-center text-sm text-gray-500 hover:text-blue-600 cursor-pointer transition-colors duration-150"
            onClick={() => navigate("/")}
          >
            Back to login
          </p>
        </form>
      </div>
    </div>
  );
}