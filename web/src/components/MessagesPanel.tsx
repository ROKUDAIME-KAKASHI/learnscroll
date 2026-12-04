'use client';

import React, { useCallback, useEffect, useRef, useState } from 'react';
import { ChevronLeft, MessageCircle, SendHorizontal } from 'lucide-react';
import { timeAgo } from '@/lib/catalog';
import { api } from '@/lib/social';
import { Avatar } from '@/components/ui/Avatar';
import { Sheet } from '@/components/ui/Sheet';

interface Conversation {
  withId: string;
  withName: string;
  lastText: string;
  lastAt: string;
  lastFromMe: boolean;
  unread: number;
}

interface Message {
  id: string;
  fromId: string;
  toId: string;
  text: string;
  at: string;
  read: boolean;
}

interface Props {
  initial: { withId?: string; withName?: string };
  onClose: () => void;
  /** called after anything that changes unread counts (reading a thread, sending) */
  onChanged: () => void;
}

/** Inbox (list of conversations) and chat thread, as one sheet. Polls while open. */
export function MessagesPanel({ initial, onClose, onChanged }: Props) {
  const [open, setOpen] = useState<{ id: string; name: string } | null>(
    initial.withId ? { id: initial.withId, name: initial.withName ?? 'Message' } : null,
  );
  const fromList = !initial.withId;

  if (open) {
    return <Thread person={open} onBack={fromList ? () => { setOpen(null); onChanged(); } : null} onClose={onClose} onChanged={onChanged} />;
  }
  return <Inbox onOpen={(id, name) => setOpen({ id, name })} onClose={onClose} />;
}

function Inbox({ onOpen, onClose }: { onOpen: (id: string, name: string) => void; onClose: () => void }) {
  const [list, setList] = useState<Conversation[] | null>(null);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    let live = true;
    const load = () =>
      api<{ conversations: Conversation[] }>('/api/messages').then((d) => {
        if (!live) return;
        if (d) {
          setList(d.conversations);
          setFailed(false);
        } else setFailed(true);
      });
    load();
    const t = window.setInterval(() => document.visibilityState === 'visible' && load(), 15_000);
    return () => {
      live = false;
      window.clearInterval(t);
    };
  }, []);

  return (
    <Sheet title="Messages" onClose={onClose} height="min(72dvh, 620px)">
      {list === null ? (
        <p className="px-5 py-10 text-center text-sm text-ls-muted">{failed ? "Couldn't load your messages." : 'Loading…'}</p>
      ) : list.length === 0 ? (
        <div className="h-full flex flex-col items-center justify-center text-center px-8 py-12">
          <MessageCircle size={36} strokeWidth={1.6} className="text-ls-accent" />
          <p className="mt-3 font-display text-xl font-bold">No messages yet</p>
          <p className="text-sm text-ls-muted mt-1">Open someone&apos;s profile and tap Message to start a chat.</p>
        </div>
      ) : (
        <ul className="py-1">
          {list.map((c) => (
            <li key={c.withId}>
              <button
                type="button"
                onClick={() => onOpen(c.withId, c.withName)}
                className="w-full flex items-center gap-3 px-4 py-3 text-left hover:bg-white/5 cursor-pointer"
              >
                <Avatar name={c.withName} size={44} />
                <span className="flex-1 min-w-0">
                  <span className="flex items-baseline justify-between gap-2">
                    <span className={`truncate text-[15px] ${c.unread ? 'font-bold' : 'font-semibold'}`}>{c.withName}</span>
                    <span className="shrink-0 text-xs text-ls-muted">{timeAgo(c.lastAt)}</span>
                  </span>
                  <span className={`block truncate text-sm ${c.unread ? 'text-ls-text' : 'text-ls-muted'}`}>
                    {c.lastFromMe ? 'You: ' : ''}
                    {c.lastText}
                  </span>
                </span>
                {c.unread > 0 && (
                  <span className="shrink-0 min-w-5 h-5 px-1.5 rounded-full bg-ls-accent text-ls-ink text-[11px] font-bold flex items-center justify-center tabular-nums">
                    {c.unread}
                  </span>
                )}
              </button>
            </li>
          ))}
        </ul>
      )}
    </Sheet>
  );
}

function Thread({
  person,
  onBack,
  onClose,
  onChanged,
}: {
  person: { id: string; name: string };
  onBack: (() => void) | null;
  onClose: () => void;
  onChanged: () => void;
}) {
  const [messages, setMessages] = useState<Message[] | null>(null);
  const [meId, setMeId] = useState('');
  const [draft, setDraft] = useState('');
  const [error, setError] = useState('');
  const [sending, setSending] = useState(false);
  const [name, setName] = useState(person.name);
  const endRef = useRef<HTMLDivElement | null>(null);
  const lastKey = useRef('');

  const load = useCallback(async () => {
    const d = await api<{ with: { name: string }; messages: Message[]; meId: string }>(`/api/messages?with=${encodeURIComponent(person.id)}`);
    if (!d) {
      setMessages((m) => m ?? []);
      return;
    }
    setMeId(d.meId);
    setName(d.with.name);
    // keep the same array when nothing changed, so polling doesn't re-render or scroll
    setMessages((prev) => (prev && prev.length === d.messages.length && prev[prev.length - 1]?.id === d.messages[d.messages.length - 1]?.id ? prev : d.messages));
    onChanged();
  }, [person.id, onChanged]);

  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect -- initial fetch on mount
    load();
    const t = window.setInterval(() => document.visibilityState === 'visible' && load(), 5_000);
    return () => window.clearInterval(t);
  }, [load]);

  useEffect(() => {
    const key = `${messages?.length ?? 0}:${messages?.[messages.length - 1]?.id ?? ''}`;
    if (key !== lastKey.current) {
      lastKey.current = key;
      endRef.current?.scrollIntoView({ block: 'end' });
    }
  }, [messages]);

  const send = async (e?: React.FormEvent) => {
    e?.preventDefault();
    const text = draft.trim();
    if (!text || sending) return;
    setSending(true);
    setError('');
    const res = await api<{ message: Message }>('/api/messages', { body: { to: person.id, text } });
    setSending(false);
    if (!res) {
      setError("Couldn't send. Try again in a moment.");
      return;
    }
    setDraft('');
    setMessages((m) => [...(m ?? []), res.message]);
    onChanged();
  };

  return (
    <Sheet
      title={name}
      label={`Chat with ${name}`}
      onClose={onClose}
      height="min(80dvh, 660px)"
      footer={
        <div className="shrink-0 border-t border-ls-line bg-ls-surface pb-[max(8px,env(safe-area-inset-bottom))]">
          {error && <p className="px-4 pt-2 text-xs text-ls-danger">{error}</p>}
          <form onSubmit={send} className="flex items-center gap-3 px-4 pt-2.5">
            <input
              type="text"
              value={draft}
              onChange={(e) => setDraft(e.target.value)}
              placeholder={`Message ${name.split(' ')[0]}…`}
              maxLength={1000}
              aria-label="Message"
              className="flex-1 h-10 rounded-full border border-ls-line bg-ls-bg px-4 text-sm text-ls-text placeholder:text-ls-muted outline-none focus:border-ls-accent/70"
            />
            <button type="submit" disabled={!draft.trim() || sending} className="h-10 w-10 rounded-full bg-ls-accent text-ls-ink flex items-center justify-center disabled:opacity-35 cursor-pointer disabled:cursor-default" aria-label="Send">
              <SendHorizontal size={18} />
            </button>
          </form>
        </div>
      }
    >
      {onBack && (
        <button type="button" onClick={onBack} className="flex items-center gap-1 px-3 pt-3 text-sm font-semibold text-ls-muted hover:text-ls-text cursor-pointer">
          <ChevronLeft size={18} /> All messages
        </button>
      )}
      {messages === null ? (
        <p className="px-5 py-10 text-center text-sm text-ls-muted">Loading…</p>
      ) : messages.length === 0 ? (
        <div className="flex flex-col items-center text-center px-8 py-12">
          <Avatar name={name} size={56} />
          <p className="mt-3 font-display text-lg font-bold">{name}</p>
          <p className="text-sm text-ls-muted mt-1">Say hi. Only the two of you can see this chat.</p>
        </div>
      ) : (
        <ul className="px-4 py-3 space-y-1.5">
          {messages.map((m) => {
            const mine = m.fromId === meId;
            return (
              <li key={m.id} className={`flex ${mine ? 'justify-end' : 'justify-start'}`}>
                <div
                  className={`max-w-[80%] rounded-2xl px-3.5 py-2 text-sm leading-snug break-words whitespace-pre-wrap ${
                    mine ? 'bg-ls-accent text-ls-ink rounded-br-md' : 'bg-ls-raised rounded-bl-md'
                  }`}
                  title={new Date(m.at).toLocaleString()}
                >
                  {m.text}
                </div>
              </li>
            );
          })}
        </ul>
      )}
      <div ref={endRef} />
    </Sheet>
  );
}
