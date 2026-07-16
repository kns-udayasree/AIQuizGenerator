# Spec — AI-Powered Quiz Generator Application

## Goal
Build an intelligent system that transforms any PowerPoint (.pptx) file into an interactive, scored multiple-choice quiz powered by AI.

## Problem Statement
Educators and students struggle to quickly generate meaningful practice quizzes from existing study material. This project addresses that gap by building an AI application that takes a PowerPoint file as input and automatically generates a fully interactive MCQ quiz.

### Key Pain Points
1. **Manual Effort** — Creating quiz questions from slides is tedious and time-consuming for educators.
2. **No Feedback Loop** — Students answer questions but receive no explanation of why their answers are incorrect.
3. **One-size-fits-all** — Existing tools rarely support adaptive difficulty levels tailored to learner needs.

## Objective
- Accept a `.pptx` file as AI input source
- Let users choose number of questions (5–30)
- Support three difficulty levels: Simple, Medium, Complex
- Generate well-formed MCQs using AI (4 options each)
- Deliver an interactive quiz interface
- Score answers and explain why wrong options are incorrect

## Scope

### In Scope
- PPT/PPTX file upload
- AI MCQ generation
- Difficulty level filtering
- Timed interactive quiz UI
- Score + detailed AI feedback

### Out of Scope
- Video/Audio files
- Essay/open-ended questions
- User authentication system
- Multi-language support

## Application Workflow

1. **Upload PPT** — User uploads `.pptx` file
2. **Configure Quiz** — Select question count & difficulty
3. **AI Generates MCQs** — AI reads slides, crafts questions + 4 options
4. **Take Quiz** — Student answers each question interactively
5. **Results & Feedback** — Score + correct answers + AI explains errors

## Key Technical Considerations
- Parse PowerPoint content using `python-pptx` or similar libraries to extract slide text
- Leverage an LLM (e.g., Claude, GPT) via API to generate MCQs with varied difficulty from extracted text
- Build an intuitive React or HTML/CSS front-end with real-time quiz interaction and feedback display

## Functional Requirements

### FR-01: PPT File Input
- Accept `.pptx` uploads via file picker
- Extract all text content from each slide
- Display slide count and content preview

### FR-02: Quiz Configuration
- Input: number of questions (min 5, max 30)
- Dropdown: Simple / Medium / Complex difficulty
- 'Generate Quiz' button to trigger AI processing

### FR-03: MCQ Generation
- AI generates questions relevant to slide content
- Each question has exactly 4 options (A–D)
- One correct answer; distractors are plausible

### FR-04: Quiz Interface
- Display one question at a time (or paginated)
- Allow single-answer selection per question
- Submit/Next button to progress through quiz

### FR-05: Scoring & Feedback
- Show final score (X / Total) upon completion
- Highlight correct answer vs. student selection
- AI-generated explanation for each wrong answer

### FR-06: UX Requirements
- Clean, mobile-friendly responsive UI
- Loading indicator during AI generation
- Option to retake quiz or upload new PPT

## Pipeline

1. Load API key (e.g., OPENAI_API_KEY or OPENROUTER_API_KEY) from `.env`.
2. Accept `.pptx` file upload via front-end.
3. Parse slides with `python-pptx` to extract text content.
4. Send extracted text + quiz config (count, difficulty) to LLM API.
5. Parse LLM response into structured MCQ format (JSON).
6. Render quiz UI with one question at a time.
7. On completion, compute score and request AI explanation for wrong answers.
8. Display results: score, correct answers, and per-question feedback.

## Input
- `.pptx` file (uploaded via file picker)
- Question count (integer, 5–30)
- Difficulty level (Simple / Medium / Complex)

## Output
- Interactive quiz with MCQs (4 options each)
- Final score (X / Total)
- Per-question feedback: correct answer highlighted, AI explanation for wrong answers

## Models (LLM Backend)
- OpenAI GPT-4 / GPT-3.5-turbo (via API)
- Or OpenRouter models (e.g., deepseek-r1, qwen) as alternative

## Error Handling
- Wrap each API call in try/except; on failure, log it and show user-friendly error.
- Validate `.pptx` file format before parsing.
- Handle empty slides gracefully (skip or warn).
- If AI response is malformed, retry or fall back to a default message.

## Evaluation Criteria

| Area | Weight | Success Criterion |
|---|---|---|
| PPT Parsing & Input | 15% | Accurate text extraction from all slides |
| AI MCQ Generation | 25% | Relevant, well-formed questions at correct difficulty |
| Quiz UI / UX | 20% | Responsive, intuitive, and error-free interface |
| Scoring Accuracy | 15% | Correct score computation and answer display |
| AI Feedback Quality | 15% | Clear, meaningful explanations for wrong answers |
| Code Quality & Docs | 10% | Clean code, README, inline comments |

## Deliverables
- Source code (GitHub repository)
- Working demo / deployed URL
- Project report (PDF)
- 5-minute video demo

## Done When
- User can upload a `.pptx`, configure quiz settings, and receive an interactive MCQ quiz.
- Quiz displays one question at a time with single-answer selection.
- Final score is computed correctly with per-question AI feedback.
- One failing API call does not break the entire flow.
- No API key appears in the source code.