# GradeX-Smvec
Degree Audit and Schedule Optimizer Agent
 Problem: Course prerequisite trees and timetables make degree planning error-prone.
 Build: An agent that:
 Ingests curriculum rules, prerequisites, course catalog, and semester timetables.
 Generates multi-semester plans satisfying constraints (credits, prerequisites, conflicts,
electives) and adapts to what-if changes.
 Agentic behaviors: Constraint planning, tool use (parser for PDF/CSV catalogs), memory of
student history, what-if simulation.
 Data: Program curriculum PDFs, timetable CSVs/ICS, synthetic student transcripts/goals.
 Constraints: Explainable plans (why each course is placed), handles changes/overloads, warns
about risks (capacity, clashes).
 Deliverables: Planner UI or CLI, constraint engine, explanation module, export (calendar/CSV),
scenario comparison.
 Evaluation: Constraint satisfaction rate, optimality proxies (on-time graduation, balanced
load), explanation clarity, robustness to catalog updates.
General Guidance for this Problem:
 Must include: RAG or tool-use, explicit planning/memory, and a simple UI.
 Ethics/privacy: No PII storage without consent, citations for retrieved content, safety filters.
 Stretch goals: Multi-agent collaboration, offline/edge inference, multilingual support,
evaluation harnesses with automated scoring.
