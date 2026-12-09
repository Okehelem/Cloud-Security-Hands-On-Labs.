# Illustrative secure cloud architecture
New conceptual design, not a diagram of the original lab.
```mermaid
flowchart LR
 U[Authorized users] --> I[Identity and MFA]
 I --> A[Application tier]
 A --> D[Private data tier]
 D --> B[Encrypted backup]
 I --> L[Central logs]
 A --> L
 D --> L
 L --> M[Alert triage]
```
Validate least privilege, network isolation, encryption, log retention and restoration before production use. Provider-specific controls require separate testing.
