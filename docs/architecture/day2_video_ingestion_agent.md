# Day 2: Video Ingestion Agent — LangGraph Architecture

```mermaid
graph TD
    A[Ingest: new video event] --> B[Analyze: CV metadata extraction]
    B --> C{Decide: reasoning node}
    C -->|activity low| D[Queue personalized VR content]
    C -->|no person detected| E[Alert care staff]
    C -->|normal| F[Log event only]
    D --> G[END]
    E --> G
    F --> G
```

Design rationale: graph-based orchestration chosen over conversational
multi-agent (AutoGen) for auditability and deterministic control paths,
required for safety-critical elderly care deployment. Analyze node is a
CV placeholder (real PyTorch model: Day 4). A privacy filter node will be
inserted between Analyze and Decide (Day 3, GDPR-by-design).