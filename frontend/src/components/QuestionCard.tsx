interface Question {
  id: number;
  topic: string;
  question_type: string;
  question_text: string;
  option_a: string | null;
  option_b: string | null;
  option_c: string | null;
  option_d: string | null;
}

interface QuestionCardProps {
  question: Question;
  topic: string;
  questionNumber: number;
  totalQuestions: number;
  selectedAnswer: string;
  isFlagged: boolean;
  onAnswerChange: (value: string) => void;
  onToggleFlag: () => void;
}

export default function QuestionCard({
  question,
  topic,
  questionNumber,
  totalQuestions,
  selectedAnswer,
  isFlagged,
  onAnswerChange,
  onToggleFlag,
}: QuestionCardProps) {
  const optionMap = [
    { label: "A", value: question.option_a },
    { label: "B", value: question.option_b },
    { label: "C", value: question.option_c },
    { label: "D", value: question.option_d },
  ].filter((option) => Boolean(option.value));

  return (
    <div className="bg-white rounded-2xl border border-gray-200 shadow-sm p-6">
      <div className="flex justify-between items-start mb-6 pb-6 border-b border-gray-200">
        <div>
          <span className="inline-flex items-center px-3 py-1 rounded-lg text-xs font-medium bg-blue-50 text-blue-600">
            {topic}
          </span>
          <h2 className="text-lg font-semibold text-gray-900 mt-2">
            Question {questionNumber} <span className="text-gray-500 font-medium">of {totalQuestions}</span>
          </h2>
        </div>

        <button
          onClick={onToggleFlag}
          className={`text-sm font-medium py-2 px-4 rounded-lg transition-colors duration-150 ${
            isFlagged
              ? "bg-amber-50 text-amber-500 border border-amber-200"
              : "text-blue-500 hover:bg-blue-50 border border-gray-200"
          }`}
        >
          <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4 inline mr-1.5" fill={isFlagged ? "currentColor" : "none"} viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 21v-4m0 0V5a2 2 0 012-2h6.5l1 1H21l-3 6 3 6h-8.5l-1-1H5a2 2 0 00-2 2zm9-13.5V9" />
          </svg>
          {isFlagged ? "Flagged for review" : "Flag question"}
        </button>
      </div>

      <div className="text-lg font-medium text-gray-900 leading-relaxed mb-6">
        {question.question_text}
      </div>

      <div className="space-y-3">
        {question.question_type === "subjective" ? (
          <div>
            <textarea
              className="w-full min-h-56 bg-gray-100 border border-gray-200 rounded-xl py-3 px-4 text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent focus:bg-white transition-all duration-150 font-mono text-sm resize-y"
              placeholder="// Write your multi-line technical explanation or logic block here..."
              value={selectedAnswer}
              onChange={(e) => onAnswerChange(e.target.value)}
              spellCheck="false"
            />
          </div>
        ) : (
          <div className="space-y-3">
            {optionMap.map((option) => {
              const optionText = option.value as string;
              const isSelected = selectedAnswer === optionText;
              return (
                <label
                  key={option.label}
                  className={isSelected
                    ? "w-full text-left p-3 rounded-xl border-2 border-blue-500 bg-blue-50 text-sm text-blue-700 font-medium transition-all duration-150 cursor-pointer block"
                    : "w-full text-left p-3 rounded-xl border border-gray-200 text-sm text-gray-700 hover:border-blue-300 hover:bg-blue-50/30 transition-all duration-150 cursor-pointer block"}
                >
                  <div className="flex items-start">
                    <input
                      type="radio"
                      name={`q-${question.id}`}
                      value={optionText}
                      checked={isSelected}
                      onChange={() => onAnswerChange(optionText)}
                      className="mt-0.5 h-4 w-4 text-blue-500 border-gray-300 focus:ring-blue-500"
                    />
                    <div className="ml-3">
                      <span className={`block mb-1 ${isSelected ? "text-blue-700" : "text-gray-500"}`}>Option {option.label}</span>
                      <span className={isSelected ? "text-blue-700" : "text-gray-700"}>{optionText}</span>
                    </div>
                  </div>
                </label>
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
}