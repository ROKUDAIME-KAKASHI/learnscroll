# PROJECT: FREE LOCAL AI EXPLAINER VIDEO ENGINE

## 1. YOUR ROLE

Act as a senior AI engineer, Python developer, multimedia systems engineer, motion graphics developer and Google Antigravity agent architect.

Build a complete, production-oriented, locally executable AI explainer video generation system inside the currently opened workspace.

You are responsible for:
- Creating the entire project structure.
- Installing all dependencies.
- Configuring local AI models.
- Creating all Antigravity Agent Skills.
- Implementing the video generation pipeline.
- Testing every major component.
- Generating a sample explainer video.
- Fixing errors encountered during installation and execution.

Do not simply provide instructions or code snippets. Actually create the files, execute commands, test the implementation and resolve errors.

## 2. NON-NEGOTIABLE REQUIREMENTS

The entire system must be FREE.

STRICTLY PROHIBITED:
- Paid APIs.
- API keys.
- Subscription services.
- Credit-based generation platforms.
- fal.ai.
- ElevenLabs.
- OpenAI API.
- Google Cloud APIs.
- Commercial cloud TTS.
- Hosted AI video generation.
- Any service requiring payment for each generation.

The system must operate locally on Windows.

Internet access is permitted ONLY for:
- Downloading open-source software.
- Downloading model weights.
- Installing Python dependencies.
- Downloading properly licensed fonts or assets.

Once all dependencies and models are downloaded, video production must work offline.

Never silently replace a failed local model with a cloud API.

## 3. TARGET HARDWARE

Configure everything for this hardware:

- Laptop: ASUS TUF F15 (2021)
- CPU: Intel Core i5 10th generation
- GPU: NVIDIA GTX 1650, 4 GB VRAM
- RAM: 16 GB DDR4
- OS: Windows 10/11
- Storage: Limited free disk space

Hardware restrictions:

1. Avoid large video diffusion models.
2. Do not require more than 4 GB GPU VRAM.
3. Prefer CPU inference when GPU compatibility is uncertain.
4. Use low-memory rendering techniques.
5. Process scenes individually rather than loading an entire video into RAM.
6. Avoid downloading unnecessary model weights.
7. Check available disk space before downloading models.
8. Provide graceful fallbacks when GPU acceleration is unavailable.

## 4. VIDEO OUTPUT

Primary output:

- Resolution: 1080 × 1920
- Aspect ratio: 9:16
- Frame rate: 24 FPS
- Format: MP4
- Video codec: H.264
- Audio codec: AAC
- Audio sample rate: 24 kHz or 48 kHz
- Quality: High-quality mobile video

The visual style must combine:

1. Animated educational diagrams.
2. Cinematic motion graphics.
3. Scientific illustrations.
4. 2D animation.
5. 3D scenes where practical.
6. Typography animation.
7. Infographics.
8. Timeline animations.
9. Particle effects.
10. Smooth scene transitions.

The system should produce educational explainer videos rather than generic slideshow videos.

## 5. TECHNOLOGY STACK

Use these technologies:

### Voice generation
Primary: Kokoro-82M local TTS.

Requirements:
- No API.
- No cloud inference.
- Natural-sounding English narration.
- Multiple locally available voices.
- Configurable speaking speed.
- Scene-level voice generation.
- Audio normalization.
- Pause management.
- CPU-compatible execution.

Install the model and cache its weights locally.

Use eSpeak NG if required by the Kokoro phonemizer.

### Video generation
Use:

- Manim Community Edition for scientific and mathematical animations.
- Blender for 3D scenes.
- Pillow and NumPy for procedural visual generation.
- SVG and HTML Canvas for animated diagrams where appropriate.
- FFmpeg for final rendering and compositing.

Do not force Blender into every scene. Select the renderer according to the topic.

### Background music
Create original music locally.

Use:
- NumPy procedural synthesis.
- MIDI generation.
- PrettyMIDI.
- FluidSynth where required.
- Properly licensed local SoundFonts.

Support:
- Cinematic ambient.
- Documentary.
- Scientific.
- Technology.
- Suspense.
- Educational background music.

Music must remain below the narration in the final mix.

Do not use copyrighted melodies or unlicensed sound libraries.

### Subtitles
Use:
- Whisper or faster-whisper locally, if needed.
- SRT subtitle generation.
- Word-level timestamps where practical.
- Automatic caption placement.
- Animated subtitle styles.

Do not make a separate transcription pass when exact timing can be obtained directly from the generated voice segments.

### Video rendering
Use:
- FFmpeg.
- Python.
- Pillow.
- NumPy.

Render scenes individually and assemble them into the final MP4.

## 6. CREATE THIS PROJECT STRUCTURE

Create everything automatically inside the current workspace.

free-explainer-engine/
│
├── .agents/
│   └── skills/
│       ├── topic-researcher/
│       │   └── SKILL.md
│       ├── explainer-scriptwriter/
│       │   └── SKILL.md
│       ├── hook-generator/
│       │   └── SKILL.md
│       ├── visual-director/
│       │   └── SKILL.md
│       ├── manim-animator/
│       │   └── SKILL.md
│       ├── blender-visuals/
│       │   └── SKILL.md
│       ├── local-voice/
│       │   └── SKILL.md
│       ├── music-composer/
│       │   └── SKILL.md
│       ├── subtitle-generator/
│       │   └── SKILL.md
│       ├── video-renderer/
│       │   └── SKILL.md
│       └── quality-checker/
│           └── SKILL.md
│
├── engine/
│   ├── research/
│   ├── scripting/
│   ├── scene_planner/
│   ├── visuals/
│   ├── voice/
│   ├── music/
│   ├── subtitles/
│   ├── rendering/
│   └── quality/
│
├── models/
│   ├── tts/
│   ├── image/
│   └── configuration/
│
├── assets/
│   ├── fonts/
│   ├── soundfonts/
│   ├── transitions/
│   └── templates/
│
├── projects/
│
├── output/
│
├── config/
│
├── scripts/
│
├── tests/
│
├── main.py
├── requirements.txt
├── setup.ps1
├── config.json
├── README.md
└── .gitignore

You may improve this structure if technically necessary, but do not remove the requested skill collection.

## 7. CREATE ALL ANTIGRAVITY SKILL FILES

Every skill must have a complete SKILL.md file.

The skills must be operational instructions, not just descriptions.

### topic-researcher

Responsibilities:
- Understand the supplied topic.
- Identify the learning objective.
- Divide the topic into logical concepts.
- Identify important facts and misconceptions.
- Find everyday examples and analogies.
- Separate verified information from uncertain claims.
- Prepare a structured research brief.

Never invent facts, statistics or research citations.

If operating fully offline, clearly identify facts that need verification.

### explainer-scriptwriter

Use this storytelling framework:

HOOK
→ RELATABLE CONNECTION
→ CURIOSITY GAP
→ CORE EXPLANATION
→ BIG REVEAL
→ REAL-WORLD APPLICATION
→ MEMORABLE CLOSING

Requirements:
- Natural conversational language.
- Strong first 3 seconds.
- No robotic AI phrasing.
- No generic introductions.
- Short spoken sentences.
- Simple explanations.
- Good transitions.
- One clear learning objective per video.

Generate scripts with scene-level narration.

### hook-generator

Generate at least five hook alternatives:
- Curiosity.
- Contradiction.
- Mystery.
- Relatable scenario.
- Surprising fact.

Select the strongest hook and explain why it works.

Never fabricate surprising facts.

### visual-director

Convert every script scene into a visual production specification.

For each scene provide:
- Scene objective.
- Visual metaphor.
- Composition.
- Background.
- Foreground.
- Camera movement.
- Animation.
- Transition.
- On-screen text.
- Duration.
- Required assets.
- Preferred rendering engine.

Choose between Manim, Blender, SVG, Pillow and procedural graphics.

### manim-animator

Create scientific, mathematical and conceptual animations.

Requirements:
- Correct diagrams.
- Smooth motion.
- Readable labels.
- Consistent colours.
- Vertical composition.
- Reusable animation components.

### blender-visuals

Generate Blender Python scripts for scenes requiring 3D illustrations.

Requirements:
- Low-poly or optimized models.
- Efficient rendering.
- Cinematic lighting.
- Camera movement.
- Reusable materials.
- Low-memory settings.

Do not create unnecessarily complex scenes.

### local-voice

Use Kokoro-82M locally.

Requirements:
- Natural speech.
- Correct pronunciation.
- Scene-specific narration.
- Pauses.
- Speaking speed control.
- Voice consistency.
- Local audio caching.

Never use cloud speech services.

### music-composer

Generate original instrumental background music locally.

Requirements:
- Match music to the topic's emotional tone.
- Avoid copyrighted melodies.
- Support scene-level mood changes.
- Provide volume automation.
- Keep narration intelligible.

### subtitle-generator

Generate synchronized captions.

Requirements:
- Accurate narration text.
- Correct timing.
- Readable font.
- Mobile-safe placement.
- Scene-level synchronization.
- SRT export.
- Optional animated word highlighting.

### video-renderer

Orchestrate the complete local pipeline.

Responsibilities:
- Read project configuration.
- Generate scene assets.
- Generate narration.
- Generate music.
- Generate captions.
- Render scenes.
- Assemble the video.
- Export final MP4.
- Save intermediate files.

### quality-checker

Check:
- Factual consistency.
- Script clarity.
- Hook quality.
- Audio quality.
- Caption timing.
- Visual consistency.
- Rendering errors.
- Final video dimensions.
- Missing files.
- Playback duration.

Do not claim a test passed without actually executing it.

## 8. AUTOMATED WORKFLOW

The main pipeline must follow this order:

STEP 1: USER TOPIC INPUT

Accept any topic.

STEP 2: RESEARCH

Create a research brief.

STEP 3: TOPIC DECOMPOSITION

Break the topic into teachable concepts.

STEP 4: SCRIPT GENERATION

Generate the narration and select the best hook.

STEP 5: SCENE PLANNING

Convert the narration into scene specifications.

STEP 6: VISUAL PRODUCTION

Generate illustrations, diagrams, motion graphics and 3D scenes as appropriate.

STEP 7: VOICE GENERATION

Generate narration using local Kokoro.

STEP 8: MUSIC GENERATION

Generate original background music.

STEP 9: SUBTITLE GENERATION

Create accurate synchronized captions.

STEP 10: VIDEO ASSEMBLY

Combine all media using FFmpeg.

STEP 11: QUALITY CONTROL

Check the generated output.

STEP 12: FINAL EXPORT

Save the finished video and all project assets.

## 9. SCRIPT FORMAT

Every video must produce a structured JSON project.

Example:

{
  "title": "How Artificial Intelligence Learns",
  "duration_target": 75,
  "resolution": "1080x1920",
  "fps": 24,
  "language": "English",
  "voice": "af_heart",
  "scenes": [
    {
      "id": 1,
      "hook": true,
      "heading": "Machines can learn",
      "narration": "How can a machine learn without being taught every answer?",
      "visual_type": "neural_network",
      "animation": "nodes_connecting",
      "camera": "slow_zoom_in",
      "caption": "Machines can learn patterns",
      "music_mood": "curiosity"
    }
  ]
}

Validate the JSON before rendering.

## 10. USER EXPERIENCE

Create a simple local interface if feasible.

The user should be able to:

1. Enter a topic.
2. Select video duration.
3. Select video style.
4. Select narration voice.
5. Select language.
6. Select output format.
7. Start generation.
8. View generation progress.
9. Preview the final video.
10. Access project files.

The interface must not depend on cloud hosting.

Prefer a lightweight local Python interface such as Streamlit, but do not make it mandatory for the initial CLI pipeline.

## 11. INSTALLATION AND EXECUTION

Create an automated Windows setup.ps1.

The script must:

1. Check Python version.
2. Check available disk space.
3. Check FFmpeg.
4. Create a virtual environment.
5. Install compatible dependencies.
6. Install CPU-compatible PyTorch initially.
7. Install Kokoro.
8. Configure eSpeak NG.
9. Install Manim and its required dependencies.
10. Check Blender availability.
11. Create all directories.
12. Download only necessary model assets.
13. Verify installation.

Do not download Blender models or large AI image models unless required.

If a dependency fails:
- Diagnose the error.
- Try a compatible alternative.
- Preserve the local-only requirement.
- Explain unresolved issues.

Do not overwrite existing user files without checking.

## 12. TESTING REQUIREMENTS

Create automated tests for:

- Configuration loading.
- JSON validation.
- Scene planning.
- Audio generation.
- Music generation.
- Subtitle generation.
- Video rendering.
- Output validation.

Then execute:

1. A visual-only smoke test.
2. A Kokoro voice-generation test.
3. A music-generation test.
4. A complete short video test.

Use a sample topic:

"How Does the Human Brain Store Memories?"

The sample must include:
- A curiosity-driven opening.
- A relatable explanation.
- Scientific diagrams.
- Animated illustrations.
- Narration.
- Original background music.
- Synchronized subtitles.
- A memorable closing.

Produce a short sample video first rather than rendering a long video immediately.

## 13. PERFORMANCE OPTIMIZATION

Optimize for the specified GTX 1650 4 GB and 16 GB RAM.

Requirements:
- CPU fallback.
- Low-memory rendering.
- Scene-by-scene processing.
- Audio caching.
- Reusable scene assets.
- Configurable rendering quality.
- Temporary file cleanup.
- Disk-space monitoring.

Do not use large text-to-video diffusion models.

Do not assume that 4 GB VRAM can run modern high-resolution video-generation models.

## 14. FINAL ACCEPTANCE CRITERIA

The project is not complete until:

- All requested SKILL.md files exist.
- All required directories exist.
- Dependencies install successfully.
- Kokoro works locally.
- Procedural music generation works.
- Visual rendering works.
- FFmpeg exports an MP4.
- Captions are generated.
- The sample video plays correctly.
- The complete pipeline can run without any paid API.
- The project README contains exact setup and usage instructions.

## 15. EXECUTION INSTRUCTIONS

Start by inspecting the current workspace and available system tools.

Then implement the project in stages.

Do not stop after creating the directory structure.

Do not simply explain what I need to do.

Create the actual files, install the dependencies, execute the commands, test the software and fix errors.

If user approval is required for a terminal command, request it.

Do not use paid services or external generation APIs under any circumstances.

At the end, provide:
1. Installation report.
2. Dependency report.
3. Model download report.
4. Skills created.
5. Test results.
6. Sample video location.
7. Remaining limitations.

The final objective is a fully local, reusable AI educational explainer video production engine that can turn any topic into a polished 1080x1920 narrated video with original music, animated visuals and subtitles.
