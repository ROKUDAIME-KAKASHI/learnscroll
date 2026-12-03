# LearnScroll: System Construction Handbook

*Working title. A short-form learning feed where you choose what you watch, the feed ends, and every video adds to something.*

## 1. How to use this handbook

This document has two jobs. First, it is your own blueprint: product vision, scope, architecture, data model, and build order. Second, it contains copy-paste prompts (Sections 14 and 15) that you can give to an AI coding tool such as Claude Code, Cursor, or Claude in chat to build the app phase by phase.

Rules for working with it:

- Build in the phase order in Section 13. Do not skip ahead to social features.
- Give the AI the Master Prompt first, then one Phase Prompt at a time.
- After every phase, test on a real phone before moving on.
- Keep the "Out of scope" list in Section 3 visible. Most failed apps die from scope creep.

## 2. Product brief

**One-line pitch:** Scrolling that leaves you smarter instead of drained.

**Problem:** People want to escape random dopamine-driven feeds but still enjoy short, snackable video. Existing learning apps feel like homework. Existing social apps feel like a trap.

**Solution:** A short-video feed built only from learning content the user chose, with a clear daily end point, tiny quizzes, and visible progress.

**Long-term audience:** Anyone who wants to replace mindless scrolling with learning.

**Launch audience (important):** Start narrow. Recommended: students and early-career people in India who want practical skills. Launch topics: Coding basics, Personal finance, Communication skills.

**Design principles**

1. **Choice first.** The feed only draws from topics the user selected.
2. **Finite by design.** A daily set with a visible end. No infinite scroll.
3. **Satisfying, not manipulative.** Use small wins and progress, never fake urgency, guilt notifications, or dark patterns.
4. **Short with depth.** 30 to 60 second clips, with a "Go deeper" link to the full source.
5. **Credit always.** Every clip shows its creator and source.
6. **Measure return, not downloads.** The key metric is whether people come back tomorrow and finish their set.

## 3. MVP scope

**In scope (v1)**

- Sign up and log in (email and Google)
- Onboarding: pick topics and daily goal (5, 10, or 15 clips)
- Daily feed: a finite vertical video feed from chosen topics
- Micro-quiz after some clips (1 question, multiple choice)
- Save/bookmark clips
- Progress screen: streak, clips watched, topics explored, quiz accuracy
- "Go deeper" button linking to the original full video
- Creator credit and license info on every clip
- Report button on every clip
- Admin panel (simple) to upload clips, tag them, track license, and approve

**Out of scope (v1)**

- Comments, likes, follows, DMs, user uploads
- Live streaming
- AI-generated recommendations (use simple rules first)
- Payments and subscriptions
- Multi-language UI (English only, add later)
- Web version (mobile app first)

## 4. Users and core flows

**Persona A: Aman, 20, college student.** Spends 2 hours a day on reels, feels guilty, wants to learn coding and money basics.

**Persona B: Priya, 25, working professional.** Wants to improve communication and understand investing in short breaks.

**Flow 1: First launch** Welcome screen, then sign up, then pick 1 to 5 topics, then pick level (beginner, intermediate) per topic, then pick daily goal, then land on Today's Set.

**Flow 2: Daily session** Open app, see "Today: 0 of 10", swipe through clips, answer occasional quiz, reach "You're done for today" screen with a recap (what you learned, streak, optional "Watch 5 more" button).

**Flow 3: Go deeper** Tap "Go deeper" on a clip, see the full source video or a related longer playlist, return to the feed where you left off.

**Flow 4: Review** Open Saved or Progress, see bookmarked clips and a topic map showing what you have covered.

## 5. Feature specification

### 5.1 Onboarding

- Topic grid with icons. Minimum 1 selected, maximum 5.
- Per-topic level selection.
- Daily goal selector with default 10.
- All choices editable later in Settings.

### 5.2 Daily feed

- Vertical full-screen video, one clip at a time, swipe up for next.
- Autoplay with captions on by default (many people watch muted).
- Overlay: title, creator name, source link, topic tag, level tag.
- Action buttons: Save, Go deeper, Report.
- Progress bar at top showing position in today's set.
- The set is generated once per day (or on demand when goal is raised) and ends. After the last clip, show the completion screen.

### 5.3 Micro-quiz

- Appears after roughly one in three clips.
- One multiple-choice question with 3 or 4 options.
- Instant feedback with a one-line explanation.
- Can be skipped. Skipping is never punished.
- Results feed into the progress screen and into the next day's selection.

### 5.4 Progress

- Streak counter (only counts days the user finished their goal).
- Streak freeze: one free "rest day" per week so the streak is forgiving.
- Topic map: each topic shows clips watched and a simple level bar.
- Weekly summary: clips watched, quiz accuracy, new concepts.

### 5.5 Notifications

- One optional daily reminder at a time chosen by the user.
- No guilt copy, no more than one notification per day.
- Easy to turn off in Settings.

### 5.6 Settings

Topics, levels, daily goal, reminder time, captions, data export, account deletion.

## 6. Content system

Content is the product. Build the pipeline before the polish.

**Content sources (in priority order)**

1. Creators who gave written permission to clip with credit and a link back.
2. Creative Commons (CC BY or CC BY-SA) videos that allow edits.
3. Open-course material (for example NPTEL). Verify the exact license on each course.
4. Public domain or government educational material.
5. Your own original videos.

**Avoid for monetized use:** anything marked NC (non-commercial) or ND (no derivatives). If the app earns money later, these are not safe.

**Clip pipeline**

1. Collect a source video and record its license, URL, creator, and date checked in the license tracker.
2. Watch it and mark 3 to 5 standalone ideas, 30 to 60 seconds each.
3. Cut with ffmpeg, CapCut, or DaVinci Resolve.
4. Add captions, a hook title, and a credit overlay.
5. Write one quiz question for the clip (optional but recommended).
6. Tag topic, subtopic, level, and language.
7. Upload through the admin panel. Status starts as Draft.
8. A second review (you or a teammate) checks accuracy and license, then marks it Approved.

**License tracker fields:** source URL, creator name, license type, allows edits (yes/no), allows commercial use (yes/no), credit text, proof link or screenshot, date checked, permission email (if any).

**Quality rule:** No clip goes live without a license record and an accuracy check. For finance topics, add a short "educational, not financial advice" note.

**Target for launch:** 150 to 300 approved clips across the three topics, at least 40 per topic per level.

## 7. Feed logic (v1 is rules, not AI)

The daily set is built with simple, explainable rules:

1. Take approved clips from the user's selected topics and levels.
2. Exclude clips already watched.
3. Split the daily goal across topics, weighted toward the topic the user engaged with most in the last 7 days.
4. Mix in about 20 percent from adjacent topics or a slightly higher level if quiz accuracy in that topic is above 80 percent.
5. Order clips so no two from the same source video appear back to back.
6. Insert quiz slots after roughly every third clip.
7. If the pool runs low for a topic, show "More coming soon" and fill from other chosen topics.

Later versions can add personalization, but only after you have real usage data.

## 8. Technical architecture

**Recommended stack (fast to build, cheap to run)**

- **Mobile app:** React Native with Expo (or Flutter if you prefer). One codebase for Android and iOS. Start with Android first if your audience is mainly in India.
- **Backend and database:** Supabase (PostgreSQL, authentication, storage, row-level security). Alternative: Firebase.
- **Video hosting and streaming:** Mux, Cloudflare Stream, or Bunny Stream for adaptive streaming. Avoid serving raw files from basic storage, since that is slow and costly at scale.
- **Admin panel:** A simple web page (Next.js or a Retool-style tool) connected to the same database.
- **Video processing:** ffmpeg scripts run locally at first. Automate later.
- **Analytics:** PostHog or Firebase Analytics for events and retention.
- **Crash reporting:** Sentry.
- **Notifications:** Expo Notifications or Firebase Cloud Messaging.

**System overview**

The mobile app talks to Supabase (auth, database, edge functions). Video files live on the streaming provider and the app plays them through signed or public playback URLs. The admin panel writes clips and metadata to the same database. A scheduled function builds each user's daily set. Analytics events flow to PostHog.

## 9. Data model

Use these tables as a starting point.

**users**: id, email, display\_name, created\_at, daily\_goal, reminder\_time, timezone

**topics**: id, name, slug, icon, description

**user\_topics**: user\_id, topic\_id, level (beginner, intermediate, advanced)

**sources**: id, title, url, creator\_name, license\_type, allows\_edits, allows\_commercial, credit\_text, proof\_url, date\_checked, permission\_notes

**clips**: id, source\_id, topic\_id, subtopic, title, hook\_text, level, duration\_seconds, video\_playback\_id, thumbnail\_url, caption\_url, language, status (draft, approved, rejected, removed), created\_at

**quizzes**: id, clip\_id, question, option\_a, option\_b, option\_c, option\_d, correct\_option, explanation

**daily\_sets**: id, user\_id, date, goal\_count, completed\_at

**daily\_set\_items**: id, daily\_set\_id, clip\_id, position, watched\_at, completed (bool)

**quiz\_attempts**: id, user\_id, quiz\_id, selected\_option, is\_correct, answered\_at

**saved\_clips**: user\_id, clip\_id, saved\_at

**reports**: id, user\_id, clip\_id, reason, notes, created\_at, resolved\_at

**streaks**: user\_id, current\_streak, longest\_streak, last\_completed\_date, freezes\_used\_this\_week

Security: enable row-level security so users can only read and write their own rows. Only admins can write clips, sources, and quizzes.

## 10. API and backend functions

- `POST /auth/signup`, `POST /auth/login` (handled by Supabase Auth)
- `GET /topics` list topics
- `PUT /me/topics` save topic and level selections
- `GET /daily-set` return today's set, creating it if it does not exist
- `POST /daily-set/extend` add more clips on request ("Watch 5 more")
- `POST /clips/{id}/watched` mark a clip watched
- `POST /quizzes/{id}/answer` record an answer and return correctness and explanation
- `POST /clips/{id}/save` and `DELETE /clips/{id}/save`
- `POST /clips/{id}/report`
- `GET /progress` return streak, topic stats, weekly summary
- Admin: `POST /admin/sources`, `POST /admin/clips`, `PATCH /admin/clips/{id}/status`, `GET /admin/reports`

## 11. Screens

1. Splash and welcome
2. Sign up and log in
3. Topic picker
4. Level and daily goal picker
5. Today's Set (the vertical feed)
6. Quiz card (inline in the feed)
7. Completion screen (recap, streak, optional "Watch 5 more")
8. Saved clips
9. Progress and topic map
10. Clip detail with credit, license, and "Go deeper"
11. Settings
12. Report dialog

**Visual direction:** calm and clean, not neon and noisy. Dark and light modes. Large readable captions. Smooth swipe with no jarring autoplay jumps. The completion screen should feel rewarding, with a short recap and a clear "see you tomorrow".

## 12. Metrics, safety, and legal

**North-star metric:** percentage of users who finish their daily set on day 2, day 7, and day 30.

**Supporting metrics:** daily active users, sets completed per user per week, quiz accuracy, clips saved, reports per 1,000 views, onboarding completion rate.

**Moderation:** All clips are admin-approved before going live. Reports go to an admin queue. Removed clips disappear from all feeds immediately.

**Legal and policy checklist**

- Privacy policy and terms of service before launch
- Comply with India's DPDP Act for personal data (consent, deletion on request)
- Complete license records for every clip
- A takedown process and contact email for creators and rights holders
- Age gate if you allow users under 18, with parental consent rules as required
- "Not financial advice" disclaimer on finance content
- Check Play Store and App Store policies on user data and content

This handbook is not legal advice. Have a lawyer review your terms, privacy policy, and content licensing before you launch publicly.

## 13. Build phases

**Phase 0: Content and validation (1 to 2 weeks).** Collect licensed sources, cut 50 clips, and test the experience as a simple Telegram channel or private link with 10 friends. Confirm people finish a daily set.

**Phase 1: Foundation (week 1 to 2).** Project setup, authentication, database tables, topic seed data, admin panel to add sources and clips.

**Phase 2: Core experience (week 3 to 4).** Onboarding, daily set generation, vertical feed with video playback, completion screen.

**Phase 3: Engagement (week 5).** Micro-quizzes, save/bookmark, progress screen, streaks with forgiving freeze, optional reminder notification.

**Phase 4: Polish and safety (week 6).** Report flow, credits and license display, settings, account deletion, analytics events, crash reporting, performance tuning.

**Phase 5: Private beta (week 7 to 8).** Release to 50 to 100 real users. Watch retention and where people drop off. Fix, then decide what to add.

**Phase 6: After beta.** Only now consider creator uploads, comments, personalization, more languages, and monetization.

## 14. Master Prompt (paste this first into your AI coding tool)

> You are a senior mobile and backend engineer helping me build **LearnScroll**, a short-form learning video app. It is an Instagram-Reels-style vertical feed, but the user chooses topics, the feed is finite (a daily set that ends), and each clip can be followed by a micro-quiz. The goal is to replace mindless scrolling with learning.
>
> **Core principles:** choice first, finite feed (no infinite scroll), no manipulative dark patterns, always credit the creator and source, clips are 30 to 60 seconds with a "Go deeper" link to the full source.
>
> **Stack:** React Native with Expo (TypeScript) for the mobile app; Supabase for authentication, PostgreSQL, storage, and edge functions; a video streaming provider (Mux or Cloudflare Stream) for playback; a simple Next.js admin panel; PostHog for analytics; Sentry for crash reporting.
>
> **v1 scope:** email and Google sign-in; onboarding (topic picker, level, daily goal of 5, 10, or 15); daily set feed; micro-quiz after about every third clip; save clips; progress screen with streak and topic stats; report button; creator credit and license display; admin panel to upload clips, track licenses, tag and approve content.
>
> **Not in v1:** comments, likes, follows, user uploads, live video, payments, AI recommendations, web app.
>
> **Data model:** users, topics, user\_topics, sources, clips, quizzes, daily\_sets, daily\_set\_items, quiz\_attempts, saved\_clips, reports, streaks. Use row-level security so users only access their own data and only admins can write content tables.
>
> **Feed logic:** rules-based. Pull approved clips from the user's topics and levels, exclude watched clips, weight toward the most engaged topic, mix about 20 percent adjacent or slightly harder content when quiz accuracy is above 80 percent, avoid consecutive clips from the same source video, and insert quiz slots.
>
> **How we will work:** we build in phases. For each phase I will give you a prompt. Before writing code, summarize your plan and list any assumptions or questions. Write clean, typed, commented code with a clear folder structure. After each phase, give me exact steps to run and test it, plus a short checklist of what should work. Never add features outside the current phase. Ask before choosing between significant alternatives. Confirm you understand, and wait for the Phase 1 prompt.

## 15. Phase prompts

**Phase 1: Foundation**

> Phase 1. Set up the Expo TypeScript project with a clear folder structure, connect Supabase, and implement authentication (email and Google). Create the SQL migrations for all tables in the data model with row-level security policies. Seed the topics table with Coding Basics, Personal Finance, and Communication Skills. Build the admin panel (Next.js) with admin-only login, a form to add a source with all license fields, a form to add a clip linked to a source (with topic, level, title, hook text, video playback ID, thumbnail, caption file), a form to add one quiz per clip, and an approve/reject status control. Give me the run steps and a test checklist.

**Phase 2: Core experience**

> Phase 2. Build onboarding: topic picker (1 to 5), per-topic level, daily goal selector, saved to the database. Implement the daily set generation function following the feed logic rules. Build the vertical full-screen feed with swipe, autoplay, captions on by default, and an overlay showing title, creator, source, topic, and level. Add a top progress bar for position in the set. When the set ends, show the completion screen with a recap, the streak placeholder, and an optional "Watch 5 more" button that extends the set. Mark clips watched as the user moves through. Give me run steps and a test checklist.

**Phase 3: Engagement**

> Phase 3. Add inline micro-quizzes with instant feedback and an explanation, skippable without penalty, saving attempts. Add save/bookmark and a Saved screen. Build the Progress screen with streak (counts only days when the daily goal was finished, with one free rest day per week), clips watched per topic, quiz accuracy, and a weekly summary. Add one optional daily reminder notification at a user-chosen time. Feed quiz accuracy back into the daily set logic. Give me run steps and a test checklist.

**Phase 4: Polish and safety**

> Phase 4. Add the report dialog and an admin report queue. Show creator credit, license type, and source link on every clip, plus the "Go deeper" button. Build the Settings screen (topics, level, goal, reminder, captions, data export, account deletion). Integrate PostHog events (onboarding\_completed, set\_started, clip\_watched, quiz\_answered, set\_completed, clip\_saved, report\_submitted) and Sentry. Optimize video loading by preloading the next clip. Add loading, empty, and error states everywhere. Give me run steps and a test checklist.

**Phase 5: Beta readiness**

> Phase 5. Review the whole app for bugs, performance, accessibility (font sizes, contrast, screen-reader labels), and security (RLS audit, no exposed keys). Prepare a build for Android internal testing, and write a short privacy policy and terms of service draft template I can have reviewed by a lawyer. Provide a pre-launch checklist.

## 16. Decisions you still need to make

1. **Content approach:** your own videos, creator partnerships, open-licensed clips, or a mix?
2. **Android first or both platforms?**
3. **Monetization plan:** free with later subscription, ads (which conflicts with your "no dopamine tricks" promise), or creator marketplace?
4. **Brand name:** check name availability on the Play Store, domains, and trademark databases.
5. **Who reviews content accuracy** for each topic?

## 17. Final advice

The biggest risks are not technical. They are content supply, licensing, and getting people to come back tomorrow. Spend your first two weeks on content and a manual test before building anything heavy. If 10 people finish a daily set for a week with a simple Telegram prototype, you have a real product worth coding.
