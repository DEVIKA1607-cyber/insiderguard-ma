
```mermaid
flowchart TD
    A["Employee Activity Data<br/>CSV File"] --> B

    subgraph AGENTS["Multi-Agent AI System"]
        B["Agent 1: Data Collection Agent<br/>Collect and Validate Data"]
        B --> C["Agent 2: Behaviour Analysis Agent<br/>Isolation Forest Algorithm"]
        C --> D["Agent 3: Risk Assessment Agent<br/>Calculate Risk Score"]
        D --> E["Agent 4: Prevention Agent<br/>Generate Security Recommendations"]
    end

    E --> F["InsiderGuard AI Dashboard"]

    F --> G["Employee Monitoring"]
    F --> H["Security Alerts"]
    F --> I["Model Evaluation"]
    F --> J["Security Reports"]
```
