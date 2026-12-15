# Why the guidance is small

Two 2026 preprints shaped v1.3.0:

- [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988): LLM-generated repository
  context files slightly lowered task success, and context files raised cost by about
  20%. Developer-written files helped a little on average. The authors advise minimal
  requirements. Agents did follow the files, so each needless rule adds work.
- [SkillsBench](https://arxiv.org/abs/2602.12670): curated skills helped overall, most
  with 2-3 at a time. Comprehensive ones scored below no skill (a small sample), and
  the gain in software engineering was modest.

Neither paper tested this project. They justify these rules, not a claim that
Setup & Start improves results; that still needs the trials in [MEASUREMENT.md](MEASUREMENT.md).

Rules for changes:

1. Add a line only for a mistake an agent actually made, and prefer replacing a line.
2. Put task-specific guidance in a pack, never in `SKILL.md`.
3. Enforce with code or tests what can be enforced, instead of adding prose.
4. `tests/test_guidance_size.py` caps the always-loaded text. Raise it only with trial evidence.
