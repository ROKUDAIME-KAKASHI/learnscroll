# LearnScroll

**Scroll less. Learn more.**

Thirty-second explainer videos about the things you're curious about, in a feed that knows when to stop.

Live: https://learnscroll-eight.vercel.app

---

## The problem

- Students spend hours a day on Reels and Shorts. The format works, but what they're watching doesn't teach them much.
- Good explainers exist, but they're long (10–60 min), scattered, or locked behind courses.
- When you're curious about something ("why is the sky blue?", "how do continents form?"), there's no quick, accurate, visual answer made for you.

---

## The idea

A **short-video learning feed**, like Instagram Reels but every video is a 30–40 second lesson:

- **Watch:** a vertical, swipeable feed of animated explainers on topics you choose.
- **Ask:** type any topic, and the studio makes a new lesson for you.
- **Share the credit:** your lesson goes public with your name on it, so everyone learns from what you asked.
- **Stop:** the daily feed ends ("you're all caught up"), so learning doesn't turn into doomscrolling.

---

## How it works for a student

1. **Sign up** and pick topics (science, tech, money, history, design, psychology and more).
2. **Today:** a short daily set of lessons, with a streak and XP.
3. **Watch:** the full reel feed. Sound plays on the reel you're on, with captions, a quick-check quiz, and buttons to click, boost, save, share and comment.
4. **Create:** request a lesson, or start a **collaboration** where friends add the hook, explanation, example, facts and visual idea.
5. **Track it live:** the request shows each step while it's made (writing the script, building animations, recording the voice, rendering), then it's published.
6. **Get notified** when your lesson is live, or when someone likes it, comments, follows you or messages you.

---

## Social features

- **Profiles like Instagram:** tap any name to see that person's lessons (newest first), followers, lessons made together, views and average quality.
- **Follow** creators you learn from.
- **Public comments** on every lesson.
- **Direct messages** between users.
- **Notifications** for likes, comments, follows, messages and published lessons.
- **Explore:** search lessons, creators and topics.

---

## What makes each lesson good

Each lesson is built from code-drawn animation, not stock footage or AI-generated video clips.

- **Script:** 7 timed scenes with a hook, the core idea, a real example and a takeaway. Facts are checked first.
- **Animation:** every scene gets its own custom-built animation, such as diagrams, charts, timelines and comparisons.
- **Voice:** natural narration, with a narrator persona for each theme.
- **Captions:** word-by-word captions synced to the voice.
- **Quality score:** each lesson earns a 0–100 score from what learners actually do (watching to the end, "this clicked", saves, quiz answers). Better lessons rise.

---

## How a request becomes a video

```
Student types a topic on the website
        │
        ▼
Request saved in the cloud (Vercel + Neon Postgres)
        │
        ▼
Studio PC picks it up automatically (up to 2 at a time)
        │
        ├─ 1. AI writes and fact-checks a 7-scene script   (fast model)
        ├─ 2. AI builds a custom animation for every scene (strong model)
        ├─ 3. Voice recorded, captions timed
        ├─ 4. Video rendered (one render at a time)
        │
        ▼
Uploaded to cloud storage → published to everyone, with credit
        │
        ▼
"Your lesson is live" notification
```

A new lesson currently takes **about 5 minutes** from when the studio starts it.

---

## Technology

| Part | Built with |
|---|---|
| Web app | Next.js 16, React, Tailwind CSS, hosted on Vercel |
| Database | Neon Postgres: accounts, requests, comments, follows, messages, notifications |
| Video storage | Vercel Blob |
| Video studio | Python engine on our own PC: HyperFrames rendering, Kokoro voice, Whisper captions |
| AI agent | Antigravity CLI (Gemini) writes scripts and animation code |
| Admin | Dashboard for requests, lessons, reports and people, with a review switch |

Watching and the community run in the cloud, and the heavy video work runs on our own machine. Running costs stay close to zero.

---

## Safety and quality control

- Student request text is treated as untrusted, so the AI only uses it as lesson material.
- Facts are checked before scripting. Anything unsafe or untrue is left out.
- An optional **review mode** lets the team approve requests before they're made.
- **Reports** from viewers go to the admin dashboard, where a lesson can be hidden from the feed for everyone.
- Accounts use hashed passwords, secure sessions and rate limits on posting.

---

## The market

| Product | What it does | How LearnScroll differs |
|---|---|---|
| Gauth AI Course (ByteDance) | AI video lessons for homework | Lessons are private to each student; there's no public, credited feed |
| ScrollEd | TikTok-style feed made from your own PDFs | Each feed is private; there's no request-to-public lesson |
| Seekho (India) | Short skill videos in regional languages | Videos are made by hand; there are no requests or collaborations |
| StudyFetch / Scholarly | Topic in, long AI video out | Videos run 10–60 min; there's no swipe feed or social features |
| YouTube Shorts / Reels | Competing for the same attention | Built for entertainment, not learning; the feed never ends |

**Where LearnScroll stands out:**
1. A request or collaboration becomes a **public lesson with your name on it**.
2. A **daily feed that ends**, so learning doesn't turn into doomscrolling.
3. **Precise code-drawn animation**, so diagrams are accurate and nothing looks AI-glitchy.
4. Made for **curious students in India**, in English, covering general knowledge and not only exams.

---

## Business model (planned)

Watching stays free. Making lessons, which costs us time and AI usage, is the paid part.

| | Free | Plus (~₹99/mo) | Pro (~₹299/mo) |
|---|---|---|---|
| Watch, comment, follow, message | Unlimited | Unlimited | Unlimited |
| Lesson requests | 3 / month | 15 / month, faster queue | 50 / month, fastest queue |
| Collaborations started | 1 / month | Unlimited | Unlimited |
| Extras | — | Choice of voice, offline notebook, downloads | Longer lessons and series, script editing, analytics, class spaces |

---

## Where we are now

- ✅ Live web app with accounts, feed, reels, profiles, comments, messages and notifications
- ✅ Requests and collaborations turn into published videos automatically
- ✅ 80+ lessons in the library, plus lessons requested by students
- ✅ Admin dashboard with moderation
- ✅ Studio makes 2 lessons at once, with live progress shown

## What's next

- Faster generation with reusable animation templates and parallel scene rendering
- Mobile app (installable web app first)
- Plus / Pro plans with UPI payments
- Regional languages (Hindi, Tamil, Telugu voices)
- Class spaces for teachers and clubs
- Moving video generation to a commercial AI API account before charging

---

## Summary

**LearnScroll turns curiosity into 30-second lessons.** Anyone can ask, the studio makes the lesson, and everyone learns from it, in a feed that ends when you're done.
