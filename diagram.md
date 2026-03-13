```mermaid
sequenceDiagram
    participant User
    participant Vapi_AI
    participant Python_Server

    User->>Vapi_AI: "Check Order 102"
    Vapi_AI->>Python_Server: POST /check_status (ID: call_123)

    Note right of Python_Server: Logic Layer
    Python_Server->>Python_Server: Detects "Delayed"
    Python_Server->>Python_Server: Generates UUID "SORRY-EF9E"

    Python_Server-->>Vapi_AI: Returns { toolCallId: "call_123", result: "Code SORRY-EF9E" }
    Vapi_AI->>User: "I've generated code SORRY-EF9E for you."
```
