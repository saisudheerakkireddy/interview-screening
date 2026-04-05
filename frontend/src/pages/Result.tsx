import { useLocation, useNavigate } from 'react-router-dom';

export default function Result() {
  const location = useLocation();
  const navigate = useNavigate();
  const state = location.state as { resultData: any, sessionId: number } | null;

  const handlePrint = () => {
    window.print();
  };

  if (!state || !state.resultData) {
    return (
      <div className="min-h-screen flex flex-col justify-center items-center bg-gray-50 p-6">
        <div className="bg-white p-10 rounded-2xl shadow-sm border border-gray-200 text-center max-w-md w-full">
          <div className="w-16 h-16 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-6">
            <svg className="w-8 h-8 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
               <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
          <h2 className="text-2xl font-bold text-gray-900 mb-2">No Results Detected</h2>
          <p className="text-gray-500 text-sm mb-8 leading-relaxed">We couldn't find active test results for your session. It may have expired or not submitted properly.</p>
          <button onClick={() => navigate("/")} className="w-full bg-blue-600 text-white font-medium py-3 rounded-xl hover:bg-blue-700 transition">Return to Home</button>
        </div>
      </div>
    );
  }

  const { score, total_questions, correct_answers, message } = state.resultData;
  const attempted = state.resultData.attempted_answers ?? total_questions;
  const wrongAnswers = state.resultData.wrong_answers ?? Math.max(0, attempted - correct_answers);
  const unanswered = state.resultData.unanswered_questions ?? Math.max(0, total_questions - attempted);
  const passed = score >= 50;
  const timeTaken = state.resultData.time_taken || state.resultData.time_elapsed || "N/A";

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-6">
      <div className="w-full max-w-lg bg-white rounded-2xl border border-gray-200 shadow-sm p-6">
        <div className="text-center mb-8">
          <p className="text-sm text-gray-500 uppercase tracking-wider">Your Score</p>
          <h1 className="text-5xl font-bold font-mono text-blue-500 mt-2">{score.toFixed(1)}%</h1>
          <p className="text-sm text-gray-500 mt-2">{message || "Test Assessment Completed"}</p>
          <div className="mt-4">
            <span className={passed
              ? "inline-flex items-center px-3 py-1 rounded-lg text-xs font-medium bg-green-50 text-green-600"
              : "inline-flex items-center px-3 py-1 rounded-lg text-xs font-medium bg-red-50 text-red-600"}
            >
              {passed ? "Pass" : "Needs Improvement"}
            </span>
          </div>
        </div>

        <div className="bg-white rounded-2xl border border-gray-200 p-5 mb-6">
          <div className="grid grid-cols-2 gap-4">
            <div className="bg-white rounded-2xl border border-gray-200 p-5 text-center">
              <p className="text-2xl font-bold text-blue-500 font-mono">{attempted}</p>
              <p className="text-xs text-gray-500 mt-1 font-medium uppercase tracking-wide">Questions Attempted</p>
            </div>
            <div className="bg-white rounded-2xl border border-gray-200 p-5 text-center">
              <p className="text-2xl font-bold text-blue-500 font-mono">{correct_answers}</p>
              <p className="text-xs text-gray-500 mt-1 font-medium uppercase tracking-wide">Correct</p>
            </div>
            <div className="bg-white rounded-2xl border border-gray-200 p-5 text-center">
              <p className="text-2xl font-bold text-blue-500 font-mono">{wrongAnswers}</p>
              <p className="text-xs text-gray-500 mt-1 font-medium uppercase tracking-wide">Wrong</p>
            </div>
            <div className="bg-white rounded-2xl border border-gray-200 p-5 text-center">
              <p className="text-2xl font-bold text-blue-500 font-mono">{unanswered}</p>
              <p className="text-xs text-gray-500 mt-1 font-medium uppercase tracking-wide">Unanswered</p>
            </div>
            <div className="bg-white rounded-2xl border border-gray-200 p-5 text-center">
              <p className="text-2xl font-bold text-blue-500 font-mono">{String(timeTaken)}</p>
              <p className="text-xs text-gray-500 mt-1 font-medium uppercase tracking-wide">Time Taken</p>
            </div>
          </div>
        </div>

        <div className="flex gap-3">
          <button
            onClick={() => navigate("/")}
            className="flex-1 bg-blue-500 hover:bg-blue-600 text-white font-semibold py-3 px-6 rounded-xl transition-colors duration-150 shadow-sm hover:shadow-md"
          >
            Go Home
          </button>
          <button
            onClick={handlePrint}
            className="bg-white hover:bg-gray-50 text-gray-700 font-medium py-3 px-6 rounded-xl border border-gray-200 transition-colors duration-150"
          >
            Print
          </button>
        </div>
      </div>
    </div>
  );
}