# Script → slides rules

## What each script element means
| In the .docx | Meaning | Slide action |
|---|---|---|
| `Section - 2.1: Title` | one lecture | one deck section; lecture divider slide (TITLE layout, dark) |
| **Bold** words | the concept keywords | become on-slide labels / node names |
| `<show this image …>` | instructor supplies / wants a visual shown | find in `assets/`, else placeholder |
| `<recreate this image for ppt>` / `(recreate …)` | redraw the instructor's diagram natively as editable shapes | build with shapes + connectors, not a flat screenshot |
| Quoted example ("What is the capital of France?") | a worked example | speech-bubble pair (User / Model) |
| "Let's understand with an example" | example slide(s) | one slide per example, animated step by step |
| Rhetorical questions ("Where do these models come from?") | a hook | question bubbles that appear first, answer on next click |
| Lists of examples (GPT-3.5 Instruct, Llama 2 …) | proof points | logo/chip row, max 6 |
| Greeting, "Don't worry if…", "See you in the demo" | delivery chatter | NOT on slides (keep in notes) |
| References block | sources | NOT on slides (optionally a last "References" slide only if the user asks) |
| Reviewer comments | feedback to the instructor | report to user; never on slides |

## Chunking
- **One idea per slide.** A paragraph that defines a term + gives an example = 2 slides (definition, example).
- Typical ratio from the reference: ~25 slides for one ~7-minute concept lecture (≈ 1 slide per 15–20 s of speech).
- Progressive build: when a concept has children, repeat the parent breadcrumb and add the next level (don't cram the whole tree on one slide).
- Keep script order. Never reorder the instructor's story.
- Start of every lecture: divider slide. End: optional "what's next" only if the script has one.

## Demo lectures (e.g. "Demonstration – …")
The instructor records the screen. Default = 1 agenda slide ("What we'll see": provider names, package names, class names as chips) + 1 recap slide (table: Provider | Package | Class | Env variable). Ask the user first; they may want none.

## Script quality flags (report, don't fix silently)
Contradictions between lectures, wrong/unclear term (e.g. "LLM" vs "Chat model" examples), version names that look unreleased or inconsistent, typos in package names/env vars (these are copied into slides verbatim — verify against the cited docs URL).
