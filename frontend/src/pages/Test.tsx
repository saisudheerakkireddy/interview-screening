import { useState, useEffect, useCallback } from "react";
import { useNavigate } from "react-router-dom";
import Timer from "../components/Timer";
import QuestionCard from "../components/QuestionCard";
import { api } from "../services/api";

interface Question {
  id: number;
  category: string;
  topic: string;
  question_type: string;
  question_text: string;
  option_a: string;
  option_b: string;
  option_c: string;
  option_d: string;
}

export default function Test() {
  const navigate = useNavigate();
  const [questions, setQuestions] = useState<Question[]>([]);
  const [sessionId, setSessionId] = useState<number | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [error, setError] = useState<string>("");
  
  const [answers, setAnswers] = useState<Record<number, string>>({});
  const [flags, setFlags] = useState<Record<number, boolean>>({});
  
  const [currentQuestionIdx, setCurrentQuestionIdx] = useState<number>(0);
  
  const [timeLeft, setTimeLeft] = useState<number>(3600); // 60 mins default countdown
  const [loading, setLoading] = useState(true);

  const formatDuration = (seconds: number): string => {
    const safeSeconds = Math.max(0, seconds);
    const hours = Math.floor(safeSeconds / 3600);
    const minutes = Math.floor((safeSeconds % 3600) / 60);
    const secs = safeSeconds % 60;
    return [hours, minutes, secs].map((value) => String(value).padStart(2, "0")).join(":");
  };

  const saveAnswer = useCallback(
    async (qId: number, selectedOption: string, isFlagged: boolean) => {
      if (!sessionId) return;
      try {
        await api.post(
          `/api/test/save-answer?session_id=${sessionId}`,
          {
            question_id: qId,
            selected_option: selectedOption || null,
            is_flagged: isFlagged,
          },
          { headers: { "X-Auth-Role": "candidate" } },
        );
      } catch {
        // Keep local state even when autosave fails.
      }
    },
    [sessionId],
  );

  const handleOptionSelect = (qId: number, value: string) => {
    setAnswers((prev) => ({ ...prev, [qId]: value }));
    saveAnswer(qId, value, flags[qId] || false);
  };

  const handleFlagToggle = (qId: number) => {
    const newFlag = !flags[qId];
    setFlags((prev) => ({ ...prev, [qId]: newFlag }));
    saveAnswer(qId, answers[qId] || "", newFlag);
  };

  const handleSubmit = useCallback(async () => {
    if (isSubmitting) return;
    if (!sessionId) return;
    setIsSubmitting(true);
    try {
      const res = await api.post(
        `/api/test/submit?session_id=${sessionId}`,
        {},
        { headers: { "X-Auth-Role": "candidate" } },
      );

      const resultData = {
        ...res.data,
        time_taken: formatDuration(3600 - timeLeft),
      };
      navigate("/result", { state: { resultData, sessionId } });
    } catch (err: any) {
      setError(err?.response?.data?.detail || "Failed to submit test.");
    } finally {
      setIsSubmitting(false);
    }
  }, [formatDuration, isSubmitting, navigate, sessionId, timeLeft]);

  const handleEndExam = () => {
    if (isSubmitting) return;
    const confirmed = window.confirm("Are you sure you want to end the exam now? Your test will be submitted.");
    if (!confirmed) return;
    handleSubmit();
  };

  useEffect(() => {
    const initTest = async () => {
      try {
        const startRes = await api.post("/api/test/start", {}, { headers: { "X-Auth-Role": "candidate" } });
        const sid = startRes.data?.session_id;
        if (!sid) {
          throw new Error("Session was not created.");
        }
        setSessionId(sid);
        setTimeLeft(Number(startRes.data?.timer_duration) || 3600);

        const questionsRes = await api.get("/api/test/questions", { headers: { "X-Auth-Role": "candidate" } });
        const fetched = Array.isArray(questionsRes.data) ? questionsRes.data : [];

        // Remove malformed/empty rows so candidates only see valid questions.
        const validQuestions = fetched.filter(
          (q: Question) =>
            q?.id &&
            q?.question_text &&
            (q.question_type === "subjective" || q.option_a || q.option_b || q.option_c || q.option_d),
        );

        setQuestions(validQuestions);
      } catch (err: any) {
        setError(err?.response?.data?.detail || "Unable to load questions. Please login again.");
      } finally {
        setLoading(false);
      }
    };
    initTest();
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 p-8 text-sm font-medium text-gray-500">
        Loading secure test environment...
      </div>
    );
  }
  if (questions.length === 0) {
    return (
      <div className="min-h-screen bg-gray-50 p-8 text-sm font-medium text-gray-500">
        {error || "No questions populated by Admin."}
      </div>
    );
  }

  const currentQ = questions[currentQuestionIdx];
  const isLastQuestion = currentQuestionIdx === questions.length - 1;
  
  return (
    <div className="min-h-screen bg-gray-50">
      <header className="sticky top-0 bg-white border-b border-gray-200 px-6 py-3 flex justify-between items-center shadow-sm z-10">
        <p className="text-sm font-medium text-gray-700">
          Question {currentQuestionIdx + 1} of {questions.length}
        </p>
        <div className="flex items-center gap-3">
          <button
            onClick={handleEndExam}
            disabled={isSubmitting}
            className="bg-white hover:bg-red-50 text-red-600 font-medium py-2 px-4 rounded-lg border border-red-200 transition-colors duration-150 disabled:opacity-60 disabled:cursor-not-allowed"
          >
            End Exam
          </button>
          <Timer timeLeft={timeLeft} onTick={setTimeLeft} onExpire={handleSubmit} />
        </div>
      </header>

      <main className="max-w-2xl mx-auto py-8 px-6">
        <div className="flex items-center justify-between mb-6">
          <p className="text-sm text-gray-500">
            Topic: <span className="text-gray-700 font-medium">{currentQ?.topic || "General"}</span>
          </p>
          <button
            onClick={handleSubmit}
            disabled={isSubmitting}
            className="text-blue-500 hover:bg-blue-50 font-medium py-2 px-4 rounded-lg transition-colors duration-150 disabled:opacity-60"
          >
            {isSubmitting ? "Submitting..." : "Submit Test"}
          </button>
        </div>

        {currentQ ? (
          <>
            <QuestionCard
              question={currentQ}
              topic={currentQ.topic || "General"}
              questionNumber={currentQuestionIdx + 1}
              totalQuestions={questions.length}
              selectedAnswer={answers[currentQ.id] || ""}
              isFlagged={flags[currentQ.id] || false}
              onAnswerChange={(value) => handleOptionSelect(currentQ.id, value)}
              onToggleFlag={() => handleFlagToggle(currentQ.id)}
            />

            <div className="flex justify-between mt-8">
              <button
                disabled={currentQuestionIdx === 0}
                onClick={() => setCurrentQuestionIdx((prev) => prev - 1)}
                className="bg-white hover:bg-gray-50 text-gray-700 font-medium py-3 px-6 rounded-xl border border-gray-200 transition-colors duration-150 disabled:opacity-40 disabled:cursor-not-allowed"
              >
                Previous
              </button>

              <button
                onClick={isLastQuestion ? handleSubmit : () => setCurrentQuestionIdx((prev) => prev + 1)}
                disabled={isSubmitting}
                className="bg-blue-500 hover:bg-blue-600 text-white font-semibold py-3 px-6 rounded-xl transition-colors duration-150 shadow-sm hover:shadow-md disabled:opacity-70 disabled:cursor-not-allowed"
              >
                {isSubmitting ? "Submitting..." : isLastQuestion ? "Submit" : "Next"}
              </button>
            </div>
          </>
        ) : (
          <div className="bg-white rounded-2xl border border-gray-200 shadow-sm p-6 text-center">
            <p className="text-sm text-gray-500">No questions found for this topic.</p>
          </div>
        )}
      </main>
    </div>
  );
}