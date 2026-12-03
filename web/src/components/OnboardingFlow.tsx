'use client';

import React, { useState } from 'react';
import { ArrowLeft, Check, Shuffle } from 'lucide-react';
import { useApp } from '@/lib/store';
import { TopicIcon } from '@/lib/topicIcons';
import { Wordmark } from '@/components/ui/Wordmark';
import type { TopicLevel, UserTopic } from '@/types/learnscroll';

const GOALS = [
  { n: 5, label: 'Light', note: 'About 3 minutes a day' },
  { n: 10, label: 'Recommended', note: 'About 6 minutes a day' },
  { n: 15, label: 'Deep', note: 'About 9 minutes a day' },
] as const;

/** Two steps: pick interests (or everything), then a daily goal. Levels can be tuned later on the profile. */
export function OnboardingFlow() {
  const { topics, state, completeOnboarding } = useApp();
  const [step, setStep] = useState<1 | 2>(1);
  const [everything, setEverything] = useState(true);
  const [picked, setPicked] = useState<Set<string>>(() => new Set());
  const [dailyGoal, setDailyGoal] = useState<5 | 10 | 15>(state.user?.dailyGoal ?? 10);

  const toggle = (id: string) => {
    setEverything(false);
    setPicked((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  };

  const canContinue = everything || picked.size > 0;

  const finish = () => {
    const ids = everything ? topics.map((t) => t.id) : [...picked];
    const userTopics: UserTopic[] = ids.map((topicId) => ({ topicId, level: 'beginner' as TopicLevel }));
    completeOnboarding(userTopics, dailyGoal);
  };

  return (
    <div className="min-h-dvh bg-ls-bg text-ls-text flex flex-col">
      {/* top bar + progress */}
      <header className="sticky top-0 z-20 bg-ls-bg">
        <div className="h-[52px] px-4 flex items-center justify-between max-w-[600px] mx-auto">
          {step === 2 ? (
            <button type="button" onClick={() => setStep(1)} className="cursor-pointer" aria-label="Back">
              <ArrowLeft size={26} />
            </button>
          ) : (
            <span className="w-[26px]" />
          )}
          <Wordmark className="text-[22px]" />
          <span className="w-[26px] text-right text-sm text-ls-muted tabular-nums">{step}/2</span>
        </div>
        <div className="h-[2px] bg-ls-line">
          <div className="h-full deck-ring transition-all duration-300" style={{ width: step === 1 ? '50%' : '100%' }} />
        </div>
      </header>

      <main className="flex-1 w-full max-w-[600px] mx-auto px-5 pt-6 pb-32">
        {step === 1 ? (
          <>
            <h1 className="font-display text-[28px] font-extrabold tracking-[-0.02em] leading-tight">What do you want to learn?</h1>
            <p className="mt-1.5 text-[15px] text-ls-muted">
              Hi {state.user?.displayName?.split(' ')[0] || 'there'}. Pick a few topics, or watch everything. You can change this anytime.
            </p>

            <div className="mt-6 grid grid-cols-3 sm:grid-cols-4 gap-x-3 gap-y-5">
              <Interest
                label="Everything"
                on={everything}
                onClick={() => {
                  setEverything(true);
                  setPicked(new Set());
                }}
                icon={<Shuffle className="h-7 w-7" />}
                tint="#ffffff"
              />
              {topics.map((t) => (
                <Interest
                  key={t.id}
                  label={t.name}
                  on={!everything && picked.has(t.id)}
                  onClick={() => toggle(t.id)}
                  icon={<TopicIcon name={t.icon} className="h-7 w-7" />}
                  tint={t.accentColor}
                />
              ))}
            </div>
          </>
        ) : (
          <>
            <h1 className="font-display text-[28px] font-extrabold tracking-[-0.02em] leading-tight">How many lessons a day?</h1>
            <p className="mt-1.5 text-[15px] text-ls-muted">
              Your feed shows &ldquo;You&apos;re all caught up&rdquo; after this many. Finishing keeps your streak going.
            </p>
            <div className="mt-6 rounded-[22px] bg-ls-surface border border-ls-line overflow-hidden">
              {GOALS.map((g, i) => (
                <button
                  key={g.n}
                  type="button"
                  onClick={() => setDailyGoal(g.n)}
                  aria-pressed={dailyGoal === g.n}
                  className={`w-full flex items-center gap-4 px-4 py-4 text-left hover:bg-white/5 cursor-pointer ${i > 0 ? 'border-t border-ls-line' : ''}`}
                >
                  <span className="flex-1">
                    <span className="block text-[15px] font-semibold">
                      {g.n} lessons <span className="font-normal text-ls-muted">· {g.label}</span>
                    </span>
                    <span className="block text-sm text-ls-muted">{g.note}</span>
                  </span>
                  <span
                    className={`h-6 w-6 rounded-full border-2 flex items-center justify-center ${dailyGoal === g.n ? 'bg-ls-accent text-ls-ink border-ls-accent' : 'border-ls-faint'}`}
                    aria-hidden="true"
                  >
                    {dailyGoal === g.n && <Check size={14} strokeWidth={3} />}
                  </span>
                </button>
              ))}
            </div>
            <p className="mt-4 text-sm text-ls-muted">
              {everything ? `Topics: everything (${topics.length})` : `Topics: ${picked.size} picked`}
            </p>
          </>
        )}
      </main>

      {/* sticky action */}
      <footer className="fixed bottom-0 inset-x-0 bg-ls-bg/95 backdrop-blur border-t border-ls-line pb-[max(12px,env(safe-area-inset-bottom))]">
        <div className="max-w-[600px] mx-auto px-5 pt-3">
          <button
            type="button"
            disabled={!canContinue}
            onClick={() => (step === 1 ? setStep(2) : finish())}
            className="w-full h-12 rounded-full bg-ls-accent text-ls-ink hover:bg-ls-accent-hover text-[15px] font-semibold disabled:opacity-40 cursor-pointer disabled:cursor-default"
          >
            {step === 1 ? (everything || picked.size === 0 ? 'Next' : `Next · ${picked.size} picked`) : 'Start watching'}
          </button>
        </div>
      </footer>
    </div>
  );
}

function Interest({
  label,
  on,
  onClick,
  icon,
  tint,
}: {
  label: string;
  on: boolean;
  onClick: () => void;
  icon: React.ReactNode;
  tint: string;
}) {
  return (
    <button type="button" onClick={onClick} aria-pressed={on} className="flex flex-col items-center gap-2 cursor-pointer group">
      <span className={`relative rounded-[26px] p-[3px] transition ${on ? 'deck-ring' : 'bg-ls-raised group-hover:bg-[#262a35]'}`}>
        <span className="block rounded-[23px] bg-ls-bg p-[3px]">
          <span
            className="h-[74px] w-[74px] rounded-[20px] flex items-center justify-center transition-transform group-active:scale-95"
            style={{ background: `${tint}1f`, color: tint }}
          >
            {icon}
          </span>
        </span>
        {on && (
          <span className="absolute -bottom-1 -right-1 h-6 w-6 rounded-full bg-ls-accent text-ls-ink border-2 border-ls-bg flex items-center justify-center">
            <Check size={13} strokeWidth={3} />
          </span>
        )}
      </span>
      <span className={`text-xs text-center leading-tight line-clamp-2 ${on ? 'font-semibold' : 'text-ls-muted'}`}>{label}</span>
    </button>
  );
}
