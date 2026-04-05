import { useEffect } from "react";

interface TimerProps {
  timeLeft: number;
  onTick: (nextTime: number) => void;
  onExpire: () => void;
  className?: string;
}

export default function Timer({ timeLeft, onTick, onExpire, className = "" }: TimerProps) {
  useEffect(() => {
    if (timeLeft <= 0) return;

    const interval = setInterval(() => {
      const nextTime = timeLeft - 1;
      onTick(nextTime);
      if (nextTime <= 0) {
        onExpire();
      }
    }, 1000);

    return () => clearInterval(interval);
  }, [timeLeft, onTick, onExpire]);

  const minutes = String(Math.floor(timeLeft / 60)).padStart(2, "0");
  const seconds = String(timeLeft % 60).padStart(2, "0");
  const isLowTime = timeLeft < 60;

  return (
    <div
      className={`px-4 py-2 rounded-lg font-mono text-lg font-semibold ${
        isLowTime ? "bg-red-50 text-red-500 animate-pulse" : "bg-blue-50 text-blue-500"
      } ${className}`}
    >
      {minutes}:{seconds}
    </div>
  );
}