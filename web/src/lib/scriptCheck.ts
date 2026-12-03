/**
 * Student video requests: the 7-part script format, a local (free, private) checker, and the
 * script.md export the video engine renders from.
 *
 * The checks mirror the engine's retention rules (free-explainer-engine/engine/scripting/retention.py)
 * plus safety rules. They can't verify facts: the team fact-checks a queued script before rendering it.
 * Shared by the Create screen (live feedback) and the API route (the server re-checks every submission).
 */

export interface ScriptStage {
  key: string;
  label: string;
  start: number; // seconds, matches the engine's 38-second 7-part template
  end: number;
  hint: string;
  placeholder: string;
  directionPlaceholder: string;
}

export const SCRIPT_STAGES: ScriptStage[] = [
  { key: 'hook', label: 'Hook', start: 0, end: 4, hint: 'A surprising claim, number or question. No intro.',
    placeholder: 'Astronauts on the Space Station are not weightless.', directionPlaceholder: 'Astronaut floating in the station with Earth below' },
  { key: 'relatable', label: 'Relatable Connection', start: 4, end: 9, hint: "Put it in the viewer's everyday life.",
    placeholder: 'Jump off a chair and for a split second you feel the same thing.', directionPlaceholder: 'Person jumping off a chair, a weightless moment' },
  { key: 'curiosity', label: 'Curiosity Build-up', start: 9, end: 14, hint: 'Ask the question the hook created.',
    placeholder: 'So if gravity is still pulling them, why do they float?', directionPlaceholder: 'Question mark over a floating water droplet' },
  { key: 'core', label: 'Core Explanation', start: 14, end: 23, hint: 'How it actually works, step by step.',
    placeholder: 'The station is falling toward Earth, and so is everyone inside it.', directionPlaceholder: 'Station and astronaut falling together, equal gravity arrows' },
  { key: 'reveal', label: 'The Big Reveal', start: 23, end: 29, hint: "Open with a turn: \"Here's the twist...\"",
    placeholder: "Here's the twist: it moves sideways so fast it keeps missing the ground.", directionPlaceholder: 'Cannonball fired faster and faster until it circles the planet' },
  { key: 'application', label: 'Real-World Application', start: 29, end: 34, hint: 'Where the viewer meets this in real life.',
    placeholder: 'Every satellite and the Moon do the exact same thing.', directionPlaceholder: 'Satellites and the Moon tracing orbits around Earth' },
  { key: 'closing', label: 'Strong Closing', start: 34, end: 38, hint: 'One quotable payoff line.',
    placeholder: 'Orbit is not escaping gravity. It is falling and missing.', directionPlaceholder: 'Next-episode card' },
];

export interface ScriptScene {
  narration: string;
  direction: string;
}

export interface ScriptDraft {
  title: string;
  topicId: string;
  scenes: ScriptScene[];
}

export interface ScriptCheck {
  ok: boolean;
  errors: string[];
  warnings: string[];
  hookScore: number;
  perScene: { words: number; maxWords: number }[];
}

/** topicId -> the engine's clip-id theme prefix (also picks the narrator persona) */
export const TOPIC_THEME: Record<string, string> = {
  'topic-coding': 'code', 'topic-finance': 'fin', 'topic-comms': 'comm', 'topic-ai': 'ai', 'topic-psych': 'psych',
  'topic-career': 'career', 'topic-productivity': 'prod', 'topic-design': 'design', 'topic-business': 'biz',
  'topic-health': 'health', 'topic-data': 'data', 'topic-writing': 'writing', 'topic-cars': 'cars',
  'topic-space': 'space', 'topic-history': 'hist', 'topic-art': 'art', 'topic-tech': 'tech', 'topic-math': 'math',
};

const MAX_WPS = 3.4;
const BANNED_OPENERS = [
  'in this video', 'today we', 'today i', 'have you ever wondered', 'did you know', "let's talk", 'lets talk',
  "let's dive", 'welcome', 'hi ', 'hey guys', 'hello', 'this video', 'in this episode', 'so today',
  'we are going to', "we're going to", "i'm going to",
];
const FILLER = ['basically', 'kind of', 'sort of', "it's important to note", 'it is important to note', 'interestingly',
  'needless to say', 'at the end of the day', 'as we all know'];
const CONTRAST = ['not', 'never', 'no', 'actually', 'but', 'yet', 'wrong', 'myth', 'instead', 'zero', 'only', 'nothing',
  'opposite', "isn't", "don't", "doesn't", "aren't", "won't", "can't", 'nobody', 'without'];
const STAKES = ['most', 'every', 'billion', 'million', 'thousand', '%', 'percent', 'fail', 'lose', 'save', 'faster',
  'secret', 'hidden', 'impossible', 'biggest', 'fastest', 'smallest', 'first', 'free'];
const TURN = ['but', "here's", 'here is', 'twist', 'turns out', 'actually', 'in fact', 'the real', 'instead', 'secret',
  "that's why", 'that is why', 'which means', '?'];
// not allowed in a public learning video (checked as whole words)
const UNSAFE = ['fuck', 'fucking', 'shit', 'bitch', 'bastard', 'asshole', 'dick', 'porn', 'porno', 'nude', 'nudes',
  'sexy', 'kill yourself', 'kys', 'suicide method', 'how to make a bomb', 'nazi', 'rape', 'cocaine', 'heroin', 'meth'];

const norm = (s: string) => s.toLowerCase().replace(/[‘’]/g, "'");
export const wordCount = (s: string) => (s.trim().match(/[A-Za-z0-9$%][A-Za-z0-9'’%,.$-]*/g) ?? []).length;

function hasTerm(text: string, term: string): boolean {
  const t = ` ${norm(text)} `;
  const esc = term.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const pre = /^[a-z]/.test(term) ? '(?<![a-z])' : '';
  const post = /[a-z]$/.test(term) ? '(?![a-z])' : '';
  return new RegExp(pre + esc + post).test(t);
}
const countTerms = (text: string, terms: string[]) => terms.filter((k) => hasTerm(text, k)).length;

function firstSentence(text: string): string {
  const parts = text.trim().split(/(?<=[.!?])\s+/);
  let out = parts[0] ?? '';
  if (wordCount(out) < 4 && parts.length > 1) out += ' ' + parts[1];
  return out.trim();
}

/** 0-100: how hard the hook grabs in the first ~2 seconds (same scoring as the engine). */
export function hookScore(text: string): number {
  const s = firstSentence(text);
  const low = norm(s);
  const n = wordCount(s);
  let score = 30;
  score += n >= 5 && n <= 16 ? 20 : n <= 20 ? 5 : -15;
  if (/\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|twelve|twice|double|triple|half|hundred|thousand|million|billion|trillion)\b/.test(low)) score += 15;
  score += Math.min(2, countTerms(s, CONTRAST)) * 8;
  score += Math.min(2, countTerms(s, STAKES)) * 5;
  if (s.endsWith('?')) score += 10;
  if (/\byou(r|'re)?\b/.test(low)) score += 8;
  if (BANNED_OPENERS.some((b) => low.startsWith(b))) score -= 35;
  if (/^(there (is|are)|it is|it's|this is)\b/.test(low)) score -= 10;
  score -= 6 * countTerms(s, FILLER);
  return Math.max(0, Math.min(100, score));
}

export function checkScript(draft: ScriptDraft): ScriptCheck {
  const errors: string[] = [];
  const warnings: string[] = [];
  const title = draft.title.trim();
  if (title.length < 6) errors.push('Give the video a title (at least 6 characters).');
  if (title.length > 80) errors.push('Keep the title under 80 characters.');
  if (!TOPIC_THEME[draft.topicId]) errors.push('Pick the topic this video belongs to.');

  const perScene = SCRIPT_STAGES.map((st, i) => {
    const sc = draft.scenes[i] ?? { narration: '', direction: '' };
    const words = wordCount(sc.narration);
    const maxWords = Math.floor((st.end - st.start) * MAX_WPS);
    if (!sc.narration.trim()) errors.push(`${st.label}: write the voiceover line.`);
    else if (words > maxWords) errors.push(`${st.label}: ${words} words won't fit in ${st.end - st.start}s. Cut it to ${maxWords} or fewer.`);
    if (i < SCRIPT_STAGES.length - 1 && wordCount(sc.direction) < 3) {
      errors.push(`${st.label}: describe what moves on screen (at least 3 words).`);
    }
    for (const sent of sc.narration.split(/(?<=[.!?])\s+/)) {
      if (wordCount(sent) > 24) warnings.push(`${st.label}: one sentence has ${wordCount(sent)} words. Split it (spoken lines work best under 20).`);
    }
    for (const f of FILLER) if (hasTerm(sc.narration, f)) warnings.push(`${st.label}: cut the filler "${f}".`);
    return { words, maxWords };
  });

  // safety: this becomes a public video
  const all = [title, ...draft.scenes.flatMap((s) => [s.narration, s.direction])].join(' \n ');
  const unsafe = UNSAFE.filter((w) => hasTerm(all, w));
  if (unsafe.length) errors.push('Remove language that is not allowed in a learning video.');
  if (/[\w.+-]+@[\w-]+\.[\w.]+/.test(all)) errors.push('Remove email addresses: the video is public.');
  if (/(\+?\d[\d\s-]{8,}\d)/.test(all.replace(/\d{1,3}(,\d{3})+/g, ''))) errors.push('Remove phone numbers: the video is public.');
  if (/https?:\/\/|www\./i.test(all)) errors.push('Remove links: videos explain the idea on screen instead.');
  if (/(^|\s)@\w{2,}/.test(all)) errors.push('Remove @handles: the video is public.');

  // retention (same rules as the engine)
  const hook = draft.scenes[0]?.narration ?? '';
  const hs = firstSentence(hook);
  const score = hook.trim() ? hookScore(hook) : 0;
  if (hook.trim()) {
    if (BANNED_OPENERS.some((b) => norm(hs).startsWith(b))) errors.push('Hook: start on the surprising claim itself, not an intro like "In this video".');
    if (wordCount(hs) > 20) errors.push(`Hook: ${wordCount(hs)} words is too long to land in 3-4 seconds. Cut it to 16 or fewer.`);
    if (score < 50) warnings.push(`Hook scores ${score}/100. Add a number, a contradiction ("not", "actually") or a direct question.`);
  }
  const middle = draft.scenes.slice(1, -1).map((s) => s.narration);
  if (middle.some((m) => m.trim()) && !middle.some((m) => countTerms(m, TURN) > 0)) {
    warnings.push("No twist in the middle. Open the Big Reveal with \"Here's the twist...\" or \"It turns out...\".");
  }
  const payoff = firstSentence(draft.scenes[SCRIPT_STAGES.length - 1]?.narration ?? '');
  if (wordCount(payoff) > 18) warnings.push('Closing: land the payoff in one short, quotable line (16 words or fewer).');

  return { ok: errors.length === 0, errors, warnings, hookScore: score, perScene };
}

const clean = (s: string, max: number) =>
  s.replace(/[\r\n]+/g, ' ').replace(/#+/g, '').replace(/\s+/g, ' ').trim().slice(0, max);

const ts = (sec: number) => `0:${String(sec).padStart(2, '0')}`;

/** The episode in the engine's script.md format (parsed by engine/scripting/director.py). */
export function toScriptMd(draft: ScriptDraft, clipId: string, author: string, submittedAt: string): string {
  const title = clean(draft.title, 80);
  const scenes = SCRIPT_STAGES.map((st, i) => ({
    st,
    narration: clean(draft.scenes[i]?.narration ?? '', 400).replace(/`/g, "'"),
    direction: clean(draft.scenes[i]?.direction ?? '', 300) || 'Next-episode card.',
  }));
  const vo = scenes.map(({ st, narration }) => `   - **${ts(st.start)}–${ts(st.end)} (${st.label})**: ${narration}`);
  const vd = scenes.map(({ st, direction }) => `   - \`${ts(st.start)}–${ts(st.end)}\`: ${direction}`);
  return [
    `# Student video request: ${clipId}`,
    '',
    `> Submitted ${submittedAt} by ${clean(author, 40) || 'a student'} from the LearnScroll app. Passed the local script check;`,
    '> the team fact-checks it and builds bespoke animations (`--scaffold`) before rendering.',
    '',
    '---',
    '',
    `## Episode 1 (\`${clipId}\`): ${title}`,
    '',
    `1. **Video title**: ${title}`,
    `2. **Central idea**: ${scenes[scenes.length - 1].narration}`,
    '3. **Target audience**: General audience (Beginner, 38 sec), student request.',
    '4. **Complete voiceover script with timestamps**:',
    ...vo,
    '5. **Scene-by-scene visual direction**:',
    ...vd,
    '6. **On-screen text and captions**: same lines as the voiceover (captions are generated automatically).',
    '',
  ].join('\n');
}

export interface SimpleRequestDraft {
  title: string;
  topicId: string;
  script: string;
}

export function checkSimpleRequest(draft: SimpleRequestDraft): { ok: boolean; errors: string[] } {
  const errors: string[] = [];
  const title = draft.title.trim();
  const script = draft.script.trim();
  if (!title && !script) {
    errors.push('Enter a topic or paste a full script.');
  } else if (title && title.length < 3 && !script) {
    errors.push('Topic is too short (at least 3 characters).');
  } else if (!title && script.length < 10) {
    errors.push('Please enter a topic or a longer script.');
  }
  const combined = `${title} ${script}`;
  if (UNSAFE.some((u) => hasTerm(combined, u))) {
    errors.push('Please keep the topic and script appropriate for a public learning feed.');
  }
  return { ok: errors.length === 0, errors };
}

export function toRequestBriefMd(
  draft: SimpleRequestDraft,
  clipId: string,
  author: string,
  submittedAt: string,
): string {
  const title = clean(draft.title, 120) || 'Untitled request';
  const scriptBody = draft.script.trim();
  return [
    `# Student video request: ${clipId}`,
    '',
    `> Submitted ${submittedAt} by ${clean(author, 40) || 'a student'} from the LearnScroll app.`,
    '> Process locally with `agy` CLI (`new-explainer-video` skill): structure into 7 scenes, build bespoke animations, and render.',
    '',
    `- **Title / Topic**: ${title}`,
    `- **Category**: ${draft.topicId || 'custom'}`,
    '',
    '## Submitted Script',
    '',
    scriptBody ? scriptBody : '_No full script provided — write the 7-part script locally from the topic above._',
    '',
  ].join('\n');
}

const LINK_RE = /(https?:\/\/|www\.|\b[a-z0-9-]+\.(com|net|org|io|in|co|ly|me|app|xyz)\b)/i;
const EMAIL_RE = /[\w.+-]+@[\w-]+\.[\w.]+/;
const PHONE_RE = /(\+?\d[\d\s-]{8,}\d)/;
const HANDLE_RE = /(^|\s)@[a-z0-9_.]{2,}/i;

/** Checks one collaborator's part: length, safety, and no links, contact details or @handles. */
export function checkContribution(text: string): { ok: boolean; errors: string[] } {
  const t = text.trim();
  const errors: string[] = [];
  if (t.length < 15) errors.push('Add a bit more: at least a full sentence.');
  if (t.length > 600) errors.push('Keep a part under 600 characters.');
  if (UNSAFE.some((u) => hasTerm(t, u))) errors.push('Please keep it appropriate for a public learning feed.');
  if (LINK_RE.test(t)) errors.push('Leave out links. Name the source instead (for example: "NASA, 2023").');
  if (EMAIL_RE.test(t) || PHONE_RE.test(t)) errors.push('Leave out emails and phone numbers.');
  if (HANDLE_RE.test(t)) errors.push('Leave out @handles.');
  return { ok: errors.length === 0, errors };
}

/** Checks the title and notes of a new collaboration. */
export function checkCollabStart(title: string, notes: string): { ok: boolean; errors: string[] } {
  const errors: string[] = [];
  if (title.trim().length < 5) errors.push('Give the collaboration a clear topic (at least 5 characters).');
  const combined = `${title} ${notes}`;
  if (UNSAFE.some((u) => hasTerm(combined, u))) errors.push('Please keep it appropriate for a public learning feed.');
  if (LINK_RE.test(combined)) errors.push('Leave out links.');
  if (EMAIL_RE.test(combined) || PHONE_RE.test(combined)) errors.push('Leave out emails and phone numbers.');
  return { ok: errors.length === 0, errors };
}
