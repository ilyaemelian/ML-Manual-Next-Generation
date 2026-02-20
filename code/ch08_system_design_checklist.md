# Chapter 8: Operator vs. Architect — Self-Assessment Checklist

From "Machine Learning: Manual for the Next Generation" by Ilya Emelianov (2026)

## The Four Planes of ML Engineering Seniority

For each plane, rate yourself honestly: **O** (Operator) or **A** (Architect).

### Plane 1: Problem Definition
- [ ] Can I reframe a business problem into a formal ML task?
- [ ] Do I question whether ML is needed at all?
- [ ] Can I define the cost of different error types (false positive vs. false negative)?
- [ ] Do I identify stakeholders and their success metrics?

### Plane 2: Data & Model
- [ ] Can I diagnose data leakage before training?
- [ ] Do I check for distribution drift between train and production data?
- [ ] Can I explain *why* my model generalizes (not just *that* it does)?
- [ ] Do I understand inductive biases of different model families?

### Plane 3: Production
- [ ] Can I design a retraining pipeline triggered by drift detection?
- [ ] Do I monitor input/output distributions, not just accuracy?
- [ ] Can I implement canary deployments and safe rollbacks?
- [ ] Do I design for graceful degradation when the model fails?

### Plane 4: Architecture
- [ ] Can I design a system with multiple models and services?
- [ ] Do I build fallback mechanisms (rules, heuristics, human-in-the-loop)?
- [ ] Can I estimate and optimize inference cost at scale?
- [ ] Do I architect for observability from day one?

## Scoring

- **12+ A's**: You think like an architect. This book will sharpen your edge.
- **8–11 A's**: You're transitioning. Focus on Planes 3–4.
- **4–7 A's**: Strong operator. Part II of this book is your upgrade path.
- **0–3 A's**: Start with Chapter 8 and work through every exercise.

---

*Exercise from Chapter 8: Operators vs. Architects*
