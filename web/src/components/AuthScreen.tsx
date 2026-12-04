'use client';

import React, { useState } from 'react';
import { ArrowRight, CheckCheck, Clapperboard, Eye, EyeOff, Loader2, Target } from 'lucide-react';
import { useApp, type AccountInfo, type SyncedState } from '@/lib/store';
import { AppMark, Wordmark } from '@/components/ui/Wordmark';

const PROMISES = [
  { icon: <CheckCheck size={18} />, title: 'A daily set that ends', body: 'Five to fifteen short lessons, then you are done.' },
  { icon: <Target size={18} />, title: 'One quick check', body: 'A single question after a lesson, for XP, never guilt.' },
  { icon: <Clapperboard size={18} />, title: 'Make lessons together', body: 'Request a topic or collaborate on one, and get credit.' },
];

type Mode = 'signup' | 'signin';

/** Sign up / sign in with a real account, or look around as a guest. */
export function AuthScreen({ initialMode = 'signup' }: { initialMode?: Mode }) {
  const { signInWithAccount, signInDemo } = useApp();
  const [mode, setMode] = useState<Mode>(initialMode);
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [showPw, setShowPw] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const [offerSignup, setOfferSignup] = useState(false);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError('');
    try {
      const res = await fetch(mode === 'signup' ? '/api/auth/signup' : '/api/auth/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(mode === 'signup' ? { name, email, password } : { email, password }),
      });
      const d = (await res.json()) as { user?: AccountInfo; state?: SyncedState | null; error?: string };
      if (!res.ok || !d.user) {
        setError(d.error ?? 'Something went wrong. Try again.');
        // a failed sign-in is often someone who never made an account: offer that right here
        setOfferSignup(mode === 'signin' && res.status === 401);
        return;
      }
      signInWithAccount(d.user, d.state ?? null);
    } catch {
      setError('Could not reach the server. Check your connection.');
    } finally {
      setBusy(false);
    }
  };

  // same rules as the server, spelled out so a grey button never leaves people guessing
  const emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.trim());
  const missing: string[] = [];
  if (mode === 'signup' && name.trim().length < 2) missing.push('your name (2+ letters)');
  if (!emailOk) missing.push('a full email address, like you@school.edu');
  if (mode === 'signup' && password.length < 8) {
    missing.push(password.length ? `a longer password (${8 - password.length} more character${8 - password.length === 1 ? '' : 's'})` : 'a password (8+ characters)');
  }
  if (mode === 'signin' && !password) missing.push('your password');
  const canSubmit = missing.length === 0;
  const touched = Boolean(name || email || password);

  return (
    <div className="min-h-dvh bg-ls-bg ls-dots text-ls-text flex items-center">
      <div className="w-full max-w-[1000px] mx-auto px-5 py-10 grid md:grid-cols-[1.1fr_1fr] gap-10 md:gap-16 items-center">
        <section>
          <div className="flex items-center gap-2.5">
            <AppMark size={36} />
            <Wordmark className="text-[28px]" />
          </div>
          <h1 className="mt-8 font-display text-[40px] md:text-[56px] font-extrabold leading-[0.98] tracking-[-0.035em]">
            Scroll less.
            <br />
            <span className="text-ls-accent">Learn</span> more.
          </h1>
          <p className="mt-4 text-[17px] text-ls-muted max-w-md leading-relaxed">
            Thirty-second explainers on the things you are curious about, in a feed that knows when to stop.
          </p>
          <ul className="mt-8 space-y-3.5 hidden sm:block">
            {PROMISES.map((p) => (
              <li key={p.title} className="flex gap-3">
                <span className="h-9 w-9 rounded-[12px] bg-ls-raised text-ls-accent flex items-center justify-center shrink-0">{p.icon}</span>
                <span>
                  <span className="block text-[15px] font-semibold">{p.title}</span>
                  <span className="block text-sm text-ls-muted">{p.body}</span>
                </span>
              </li>
            ))}
          </ul>
        </section>

        <section className="rounded-[28px] bg-ls-surface border border-ls-line p-6 md:p-8 shadow-[0_20px_60px_rgba(0,0,0,0.4)]">
          <div className="grid grid-cols-2 rounded-full bg-ls-bg border border-ls-line p-1 text-sm font-semibold" role="tablist">
            {(
              [
                ['signup', 'Create account'],
                ['signin', 'Sign in'],
              ] as const
            ).map(([k, label]) => (
              <button
                key={k}
                type="button"
                role="tab"
                aria-selected={mode === k}
                onClick={() => {
                  setMode(k);
                  setError('');
                  setOfferSignup(false);
                }}
                className={`h-10 rounded-full cursor-pointer transition-colors ${mode === k ? 'bg-ls-text text-ls-ink' : 'text-ls-muted hover:text-ls-text'}`}
              >
                {label}
              </button>
            ))}
          </div>

          <form onSubmit={submit} className="mt-6 space-y-3">
            {mode === 'signup' && (
              <Field label="Your name" hint="Shown on lessons you make and collaborations you join.">
                <input
                  type="text"
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  placeholder="What should we call you?"
                  autoComplete="name"
                  maxLength={40}
                  className={inputCls}
                />
              </Field>
            )}
            <Field label="Email">
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="you@school.edu"
                autoComplete="email"
                className={inputCls}
              />
            </Field>
            <Field label="Password" hint={mode === 'signup' ? 'At least 8 characters.' : undefined}>
              <span className="relative block">
                <input
                  type={showPw ? 'text' : 'password'}
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  autoComplete={mode === 'signup' ? 'new-password' : 'current-password'}
                  className={`${inputCls} pr-12`}
                />
                <button
                  type="button"
                  onClick={() => setShowPw((v) => !v)}
                  className="absolute right-2 top-1/2 -translate-y-1/2 h-8 w-8 rounded-full flex items-center justify-center text-ls-muted hover:text-ls-text cursor-pointer"
                  aria-label={showPw ? 'Hide password' : 'Show password'}
                >
                  {showPw ? <EyeOff size={17} /> : <Eye size={17} />}
                </button>
              </span>
            </Field>
            {error && (
              <div className="text-sm text-ls-danger" role="alert">
                <p>{error}</p>
                {offerSignup && (
                  <button
                    type="button"
                    onClick={() => {
                      setMode('signup');
                      setError('');
                      setOfferSignup(false);
                    }}
                    className="mt-1.5 font-semibold text-ls-accent underline underline-offset-2 cursor-pointer"
                  >
                    New here? Create an account with this email
                  </button>
                )}
              </div>
            )}
            {touched && !canSubmit && (
              <p className="text-xs text-ls-muted">Still needed: {missing.join(', ')}.</p>
            )}
            <button
              type="submit"
              disabled={!canSubmit || busy}
              className="w-full h-12 rounded-full bg-ls-accent text-ls-ink hover:bg-ls-accent-hover text-[15px] font-bold disabled:opacity-40 cursor-pointer disabled:cursor-default inline-flex items-center justify-center gap-2"
            >
              {busy && <Loader2 size={17} className="animate-spin" />}
              {mode === 'signup' ? 'Create account' : 'Sign in'}
            </button>
          </form>

          <div className="my-6 flex items-center gap-3 text-xs font-semibold uppercase tracking-wider text-ls-faint">
            <span className="h-px flex-1 bg-ls-line" /> or <span className="h-px flex-1 bg-ls-line" />
          </div>

          <button
            type="button"
            onClick={signInDemo}
            className="w-full h-12 rounded-full bg-ls-raised hover:bg-[#262a35] text-[15px] font-semibold inline-flex items-center justify-center gap-2 cursor-pointer"
          >
            Look around as a guest <ArrowRight size={17} />
          </button>
          <p className="mt-2.5 text-xs text-ls-muted text-center">
            Guests can watch and take quizzes. Progress stays on this device, and requests and collaborations need an account.
          </p>
        </section>
      </div>
    </div>
  );
}

const inputCls =
  'w-full h-12 rounded-2xl border border-ls-line bg-ls-bg px-4 text-[15px] outline-none placeholder:text-ls-faint focus:border-ls-accent/70';

function Field({ label, hint, children }: { label: string; hint?: string; children: React.ReactNode }) {
  return (
    <label className="block">
      <span className="block text-xs font-semibold text-ls-muted mb-1.5">{label}</span>
      {children}
      {hint && <span className="block mt-1 text-xs text-ls-faint">{hint}</span>}
    </label>
  );
}
