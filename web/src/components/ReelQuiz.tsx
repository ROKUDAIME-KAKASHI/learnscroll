'use client';

import React from 'react';
import { Check, ChevronDown, RotateCcw, Target, X } from 'lucide-react';
import type { Quiz } from '@/types/learnscroll';

export const QUIZ_XP_CORRECT = 15;
export const QUIZ_XP_TRY = 5;

interface ReelQuizProps {
  quiz: Quiz;
  accent: string;
  /** index the student picked in this attempt; undefined = not answered yet, null = skipped */
  picked: number | null | undefined;
  onPick: (index: number) => void;
  onSkip: () => void;
  onNext: () => void;
  onReplay: () => void;
}

/**
 * "Quick check" card shown over a reel when it finishes: one question about what was just said.
 * Recalling the answer (retrieval practice) is what makes a short video stick.
 */
export function ReelQuiz({ quiz, accent, picked, onPick, onSkip, onNext, onReplay }: ReelQuizProps) {
  const answered = picked !== undefined && picked !== null;
  const correct = answered && picked === quiz.correctOptionIndex;

  return (
    <div
      className="absolute inset-0 z-30 flex items-end sm:items-center justify-center bg-black/55 backdrop-blur-[3px] animate-[quiz-in_0.28s_ease-out]"
      role="dialog"
      aria-modal="true"
      aria-labelledby={`quiz-q-${quiz.id}`}
    >
      <div className="w-full sm:w-[92%] max-h-[88%] overflow-y-auto rounded-t-[28px] sm:rounded-[24px] bg-ls-surface/95 border border-ls-line shadow-2xl px-5 pt-5 pb-[max(20px,env(safe-area-inset-bottom))]">
        <div className="flex items-center justify-between mb-3">
          <span
            className="inline-flex items-center gap-1.5 rounded-full px-2.5 py-1 text-[11px] font-bold uppercase tracking-wider text-slate-950"
            style={{ background: accent }}
          >
            <Target className="h-3.5 w-3.5" aria-hidden="true" /> Quick check
          </span>
          <span className="text-[11px] font-semibold text-white/55 tabular-nums">+{QUIZ_XP_CORRECT} XP</span>
        </div>

        <h3 id={`quiz-q-${quiz.id}`} className="font-display text-[19px] font-bold leading-snug text-ls-text">
          {quiz.question}
        </h3>

        <div className="mt-4 flex flex-col gap-2.5">
          {quiz.options.map((opt, i) => {
            const isPicked = picked === i;
            const isRight = i === quiz.correctOptionIndex;
            let style = 'border-white/15 bg-white/[0.06] hover:bg-white/[0.12] text-white';
            if (answered && isRight) style = 'border-ls-accent bg-ls-accent/15 text-white';
            else if (answered && isPicked) style = 'border-ls-danger bg-ls-danger/15 text-white';
            else if (answered) style = 'border-white/10 bg-white/[0.03] text-white/45';
            return (
              <button
                key={i}
                type="button"
                disabled={answered}
                onClick={() => onPick(i)}
                className={`flex items-start gap-3 rounded-2xl border px-4 py-3 text-left text-sm font-medium leading-snug transition ${style} ${answered ? 'cursor-default' : 'cursor-pointer active:scale-[0.98]'}`}
              >
                <span
                  className={`mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded-full border text-[11px] font-bold ${
                    answered && isRight
                      ? 'border-ls-accent bg-ls-accent text-ls-ink'
                      : answered && isPicked
                        ? 'border-ls-danger bg-ls-danger text-ls-ink'
                        : 'border-white/35 text-white/70'
                  }`}
                  aria-hidden="true"
                >
                  {answered && isRight ? <Check className="h-3 w-3" /> : answered && isPicked ? <X className="h-3 w-3" /> : String.fromCharCode(65 + i)}
                </span>
                <span>{opt}</span>
              </button>
            );
          })}
        </div>

        {answered ? (
          <div className="mt-4" aria-live="polite">
            <p className={`text-sm font-bold ${correct ? 'text-ls-accent' : 'text-ls-danger'}`}>
              {correct ? `Nailed it! +${QUIZ_XP_CORRECT} XP` : `Not quite. +${QUIZ_XP_TRY} XP for trying`}
            </p>
            <p className="mt-1 text-[13px] leading-relaxed text-white/75">{quiz.explanation}</p>
            <div className="mt-4 flex gap-2.5">
              <button
                type="button"
                onClick={onReplay}
                className="inline-flex flex-1 items-center justify-center gap-1.5 rounded-full border border-white/25 px-4 py-2.5 text-sm font-semibold text-white cursor-pointer hover:bg-white/10"
              >
                <RotateCcw className="h-4 w-4" aria-hidden="true" /> Watch again
              </button>
              <button
                type="button"
                onClick={onNext}
                className="inline-flex flex-1 items-center justify-center gap-1.5 rounded-full bg-ls-accent px-4 py-2.5 text-sm font-bold text-ls-ink cursor-pointer"
              >
                Next reel <ChevronDown className="h-4 w-4" aria-hidden="true" />
              </button>
            </div>
          </div>
        ) : (
          <div className="mt-4 flex items-center justify-between">
            <button type="button" onClick={onReplay} className="text-xs font-semibold text-white/60 hover:text-white cursor-pointer">
              Rewatch first
            </button>
            <button type="button" onClick={onSkip} className="text-xs font-semibold text-white/60 hover:text-white cursor-pointer">
              Skip
            </button>
          </div>
        )}
      </div>
    </div>
  );
}
