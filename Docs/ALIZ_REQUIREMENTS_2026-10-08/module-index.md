# Célmodul → követelmények → hiányok

Ez visszafelé kereshető logikai célmodulindex. A felsorolt célútvonal nem állítja, hogy a mappa vagy funkció elkészült. A hasonló célnevek szerződés-tervezéskor egységesítendők; a jelenlegi kód pontos helye a részletes sorokban szerepel.

| Tervezett modul | Követelményazonosítók | Állapotmegoszlás |
| --- | --- | --- |
| `Aliz` | [ALIZ-D65-01](architecture.md#aliz-d65-01), [ALIZ-D65-02](architecture.md#aliz-d65-02), [ALIZ-D65-20](architecture.md#aliz-d65-20), [ALIZ-D65-22](architecture.md#aliz-d65-22) | Részleges alap: 2, Passzív váz: 2 |
| `Capabilities` | [ALIZ-D10-01](architecture.md#aliz-d10-01), [ALIZ-D10-03](architecture.md#aliz-d10-03), [ALIZ-D10-04](architecture.md#aliz-d10-04), [ALIZ-D65-12](architecture.md#aliz-d65-12) | Részleges alap: 3, Passzív váz: 1 |
| `Capabilities/Dependencies` | [ALIZ-D19-06](foundation.md#aliz-d19-06) | Részleges alap: 1 |
| `Capabilities/Development` | [ALIZ-D19-09](foundation.md#aliz-d19-09) | Részleges alap: 1 |
| `Capabilities/Distribution` | [ALIZ-D19-08](foundation.md#aliz-d19-08), [ALIZ-D19-09](foundation.md#aliz-d19-09), [ALIZ-D62-01](foundation.md#aliz-d62-01), [ALIZ-D62-04](foundation.md#aliz-d62-04), [ALIZ-D62-12](foundation.md#aliz-d62-12), [ALIZ-D63-20](foundation.md#aliz-d63-20) | Hiányzik / nincs igazolt implementáció: 2, Részleges alap: 4 |
| `Capabilities/Distribution/Audit` | [ALIZ-D62-14](foundation.md#aliz-d62-14) | Részleges alap: 1 |
| `Capabilities/Distribution/Manifest` | [ALIZ-D62-05](foundation.md#aliz-d62-05) | Részleges alap: 1 |
| `Capabilities/Distribution/Readiness` | [ALIZ-D62-13](foundation.md#aliz-d62-13) | Hiányzik / nincs igazolt implementáció: 1 |
| `Capabilities/Distribution/Signing` | [ALIZ-D62-09](foundation.md#aliz-d62-09) | Hiányzik / nincs igazolt implementáció: 1 |
| `Capabilities/Distribution/Updates` | [ALIZ-D62-06](foundation.md#aliz-d62-06) | Részleges alap: 1 |
| `Capabilities/ExternalRuntime` | [ALIZ-D01-05](architecture.md#aliz-d01-05), [ALIZ-D03-01](architecture.md#aliz-d03-01), [ALIZ-D03-05](architecture.md#aliz-d03-05), [ALIZ-D03-08](architecture.md#aliz-d03-08), [ALIZ-D03-09](architecture.md#aliz-d03-09), [ALIZ-D09-08](architecture.md#aliz-d09-08), [ALIZ-D10-02](architecture.md#aliz-d10-02), [ALIZ-D13-07](foundation.md#aliz-d13-07), [ALIZ-D15-03](foundation.md#aliz-d15-03), [ALIZ-D17-09](foundation.md#aliz-d17-09), [ALIZ-D61-11](foundation.md#aliz-d61-11), [ALIZ-D65-13](architecture.md#aliz-d65-13), [ALIZ-D65-20](architecture.md#aliz-d65-20), [ALIZ-D65-24](architecture.md#aliz-d65-24), [ALIZ-D65-25](architecture.md#aliz-d65-25) | Részleges alap: 3, Passzív váz: 12 |
| `Capabilities/ExternalRuntime/Channels` | [ALIZ-D09-09](architecture.md#aliz-d09-09) | Hiányzik / nincs igazolt implementáció: 1 |
| `Capabilities/ExternalRuntime/Contracts` | [ALIZ-D01-04](architecture.md#aliz-d01-04), [ALIZ-D03-02](architecture.md#aliz-d03-02), [ALIZ-D03-07](architecture.md#aliz-d03-07), [ALIZ-D65-15](architecture.md#aliz-d65-15), [ALIZ-D65-16](architecture.md#aliz-d65-16) | Részleges alap: 2, Passzív váz: 3 |
| `Capabilities/ExternalRuntime/Execution` | [ALIZ-D03-03](architecture.md#aliz-d03-03) | Passzív váz: 1 |
| `Capabilities/ExternalRuntime/Hermes` | [ALIZ-D65-21](architecture.md#aliz-d65-21), [ALIZ-D65-26](architecture.md#aliz-d65-26) | Passzív váz: 2 |
| `Capabilities/ExternalRuntime/Nodes` | [ALIZ-D03-03](architecture.md#aliz-d03-03) | Passzív váz: 1 |
| `Capabilities/ExternalRuntime/OpenClaw` | [ALIZ-D65-21](architecture.md#aliz-d65-21) | Passzív váz: 1 |
| `Capabilities/ExternalRuntime/Policy` | [ALIZ-D62-07](foundation.md#aliz-d62-07), [ALIZ-D65-17](architecture.md#aliz-d65-17) | Passzív váz: 2 |
| `Capabilities/ExternalRuntime/ResultVerifier` | [ALIZ-D65-19](architecture.md#aliz-d65-19) | Hiányzik / nincs igazolt implementáció: 1 |
| `Capabilities/ExternalRuntime/Results` | [ALIZ-D65-18](architecture.md#aliz-d65-18) | Passzív váz: 1 |
| `Capabilities/Native` | [ALIZ-D13-03](foundation.md#aliz-d13-03), [ALIZ-D18-07](foundation.md#aliz-d18-07), [ALIZ-D19-02](foundation.md#aliz-d19-02), [ALIZ-D65-14](architecture.md#aliz-d65-14) | Megvalósított, szűk hatókörben: 1, Részleges alap: 3 |
| `Capabilities/Native/FileWorkflow` | [ALIZ-D63-15](foundation.md#aliz-d63-15) | Részleges alap: 1 |
| `Capabilities/Registry` | [ALIZ-D14-03](foundation.md#aliz-d14-03), [ALIZ-D19-01](foundation.md#aliz-d19-01), [ALIZ-D19-02](foundation.md#aliz-d19-02), [ALIZ-D19-03](foundation.md#aliz-d19-03), [ALIZ-D19-08](foundation.md#aliz-d19-08), [ALIZ-D62-08](foundation.md#aliz-d62-08) | Részleges alap: 6 |
| `Capabilities/Resolver` | [ALIZ-D14-03](foundation.md#aliz-d14-03), [ALIZ-D15-07](foundation.md#aliz-d15-07), [ALIZ-D19-07](foundation.md#aliz-d19-07), [ALIZ-D62-08](foundation.md#aliz-d62-08) | Részleges alap: 4 |
| `Capabilities/Sandbox` | [ALIZ-D62-07](foundation.md#aliz-d62-07) | Passzív váz: 1 |
| `Cognition` | [ALIZ-D01-09](architecture.md#aliz-d01-09), [ALIZ-D06-05](architecture.md#aliz-d06-05), [ALIZ-D09-06](architecture.md#aliz-d09-06), [ALIZ-D12-24](architecture.md#aliz-d12-24), [ALIZ-D15-05](foundation.md#aliz-d15-05), [ALIZ-D65-02](architecture.md#aliz-d65-02), [ALIZ-D65-12](architecture.md#aliz-d65-12) | Részleges alap: 5, Passzív váz: 2 |
| `Cognition/Attention` | [ALIZ-D12-03](architecture.md#aliz-d12-03) | Részleges alap: 1 |
| `Cognition/Background/hypothesis_review.py` | [ALIZ-D50-01](language-b.md#aliz-d50-01), [ALIZ-D50-02](language-b.md#aliz-d50-02), [ALIZ-D50-03](language-b.md#aliz-d50-03), [ALIZ-D50-04](language-b.md#aliz-d50-04), [ALIZ-D50-05](language-b.md#aliz-d50-05), [ALIZ-D50-06](language-b.md#aliz-d50-06), [ALIZ-D50-07](language-b.md#aliz-d50-07), [ALIZ-D50-08](language-b.md#aliz-d50-08) | Hiányzik / nincs igazolt implementáció: 5, Részleges alap: 2, Passzív váz: 1 |
| `Cognition/Channels` | [ALIZ-D12-05](architecture.md#aliz-d12-05) | Részleges alap: 1 |
| `Cognition/Clarification` | [ALIZ-D12-16](architecture.md#aliz-d12-16) | Részleges alap: 1 |
| `Cognition/Confidence` | [ALIZ-D63-13](foundation.md#aliz-d63-13) | Részleges alap: 1 |
| `Cognition/Decision` | [ALIZ-D12-14](architecture.md#aliz-d12-14) | Részleges alap: 1 |
| `Cognition/Evidence` | [ALIZ-D18-05](foundation.md#aliz-d18-05) | Részleges alap: 1 |
| `Cognition/Experience` | [ALIZ-D12-19](architecture.md#aliz-d12-19) | Részleges alap: 1 |
| `Cognition/Goals` | [ALIZ-D12-11](architecture.md#aliz-d12-11), [ALIZ-D14-01](foundation.md#aliz-d14-01) | Részleges alap: 2 |
| `Cognition/Ingress` | [ALIZ-D61-09](foundation.md#aliz-d61-09) | Passzív váz: 1 |
| `Cognition/Integration` | [ALIZ-D12-01](architecture.md#aliz-d12-01), [ALIZ-D12-13](architecture.md#aliz-d12-13) | Részleges alap: 2 |
| `Cognition/Options` | [ALIZ-D14-09](foundation.md#aliz-d14-09), [ALIZ-D18-03](foundation.md#aliz-d18-03) | Részleges alap: 2 |
| `Cognition/Outcome` | [ALIZ-D12-18](architecture.md#aliz-d12-18) | Részleges alap: 1 |
| `Cognition/Perception` | [ALIZ-D12-02](architecture.md#aliz-d12-02) | Részleges alap: 1 |
| `Cognition/Reasoning` | [ALIZ-D17-07](foundation.md#aliz-d17-07), [ALIZ-D20-05](foundation.md#aliz-d20-05), [ALIZ-D59-06](foundation.md#aliz-d59-06) | Részleges alap: 3 |
| `Cognition/Reasoning/Causal` | [ALIZ-D12-08](architecture.md#aliz-d12-08) | Részleges alap: 1 |
| `Cognition/Reasoning/Prediction` | [ALIZ-D12-09](architecture.md#aliz-d12-09) | Részleges alap: 1 |
| `Cognition/Reflection` | [ALIZ-D12-15](architecture.md#aliz-d12-15) | Részleges alap: 1 |
| `Cognition/Significance` | [ALIZ-D12-12](architecture.md#aliz-d12-12) | Részleges alap: 1 |
| `Cognition/Social` | [ALIZ-D12-06](architecture.md#aliz-d12-06), [ALIZ-D12-23](architecture.md#aliz-d12-23) | Részleges alap: 2 |
| `Cognition/TaskFrame` | [ALIZ-D14-02](foundation.md#aliz-d14-02), [ALIZ-D63-03](foundation.md#aliz-d63-03) | Részleges alap: 2 |
| `Cognition/Values` | [ALIZ-D12-10](architecture.md#aliz-d12-10), [ALIZ-D13-08](foundation.md#aliz-d13-08), [ALIZ-D14-09](foundation.md#aliz-d14-09), [ALIZ-D18-06](foundation.md#aliz-d18-06), [ALIZ-D18-08](foundation.md#aliz-d18-08) | Részleges alap: 5 |
| `Cognition/Verification` | [ALIZ-D63-08](foundation.md#aliz-d63-08) | Részleges alap: 1 |
| `Cognition/WorkingMemory` | [ALIZ-D12-04](architecture.md#aliz-d12-04) | Részleges alap: 1 |
| `Cognition/WorldModel` | [ALIZ-D12-07](architecture.md#aliz-d12-07) | Részleges alap: 1 |
| `Commerce` | [ALIZ-D62-01](foundation.md#aliz-d62-01), [ALIZ-D62-12](foundation.md#aliz-d62-12) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 1 |
| `Commerce/Audit` | [ALIZ-D62-14](foundation.md#aliz-d62-14) | Részleges alap: 1 |
| `Commerce/Catalog` | [ALIZ-D62-03](foundation.md#aliz-d62-03) | Hiányzik / nincs igazolt implementáció: 1 |
| `Commerce/ComplianceEvidence` | [ALIZ-D62-11](foundation.md#aliz-d62-11) | Hiányzik / nincs igazolt implementáció: 1 |
| `Commerce/Entitlement` | [ALIZ-D62-10](foundation.md#aliz-d62-10) | Hiányzik / nincs igazolt implementáció: 1 |
| `Commerce/PaymentAdapters` | [ALIZ-D62-10](foundation.md#aliz-d62-10) | Hiányzik / nincs igazolt implementáció: 1 |
| `Commerce/PaymentIntent` | [ALIZ-D62-02](foundation.md#aliz-d62-02) | Részleges alap: 1 |
| `Commerce/PaymentPolicy` | [ALIZ-D62-02](foundation.md#aliz-d62-02) | Részleges alap: 1 |
| `Commerce/Pricing` | [ALIZ-D62-03](foundation.md#aliz-d62-03) | Hiányzik / nincs igazolt implementáció: 1 |
| `Commerce/Purchase` | [ALIZ-D62-04](foundation.md#aliz-d62-04) | Részleges alap: 1 |
| `Commerce/Readiness` | [ALIZ-D62-13](foundation.md#aliz-d62-13) | Hiányzik / nincs igazolt implementáció: 1 |
| `Commerce/WalletBoundary` | [ALIZ-D62-02](foundation.md#aliz-d62-02) | Részleges alap: 1 |
| `Core/Audit` | [ALIZ-D18-07](foundation.md#aliz-d18-07), [ALIZ-D63-18](foundation.md#aliz-d63-18) | Részleges alap: 2 |
| `Core/Authorization/ScopedGrants` | [ALIZ-D17-06](foundation.md#aliz-d17-06) | Részleges alap: 1 |
| `Core/Contracts` | [ALIZ-D10-03](architecture.md#aliz-d10-03), [ALIZ-D12-14](architecture.md#aliz-d12-14) | Részleges alap: 2 |
| `Core/CoreKernel` | [ALIZ-D01-01](architecture.md#aliz-d01-01), [ALIZ-D01-08](architecture.md#aliz-d01-08), [ALIZ-D08-09](architecture.md#aliz-d08-09), [ALIZ-D09-02](architecture.md#aliz-d09-02), [ALIZ-D11-04](architecture.md#aliz-d11-04), [ALIZ-D12-17](architecture.md#aliz-d12-17), [ALIZ-D13-03](foundation.md#aliz-d13-03), [ALIZ-D13-04](foundation.md#aliz-d13-04), [ALIZ-D14-06](foundation.md#aliz-d14-06), [ALIZ-D15-01](foundation.md#aliz-d15-01), [ALIZ-D15-04](foundation.md#aliz-d15-04), [ALIZ-D15-05](foundation.md#aliz-d15-05), [ALIZ-D17-02](foundation.md#aliz-d17-02), [ALIZ-D17-05](foundation.md#aliz-d17-05), [ALIZ-D18-01](foundation.md#aliz-d18-01), [ALIZ-D19-04](foundation.md#aliz-d19-04), [ALIZ-D20-12](foundation.md#aliz-d20-12), [ALIZ-D59-01](foundation.md#aliz-d59-01), [ALIZ-D61-11](foundation.md#aliz-d61-11), [ALIZ-D63-02](foundation.md#aliz-d63-02), [ALIZ-D63-04](foundation.md#aliz-d63-04), [ALIZ-D63-14](foundation.md#aliz-d63-14), [ALIZ-D65-01](architecture.md#aliz-d65-01), [ALIZ-D65-11](architecture.md#aliz-d65-11), [ALIZ-D65-22](architecture.md#aliz-d65-22) | Megvalósított, szűk hatókörben: 3, Részleges alap: 18, Passzív váz: 4 |
| `Core/DataAccess` | [ALIZ-D18-04](foundation.md#aliz-d18-04), [ALIZ-D63-06](foundation.md#aliz-d63-06) | Részleges alap: 2 |
| `Core/DataEgress` | [ALIZ-D18-04](foundation.md#aliz-d18-04), [ALIZ-D63-06](foundation.md#aliz-d63-06) | Részleges alap: 2 |
| `Core/Lifecycle` | [ALIZ-D63-07](foundation.md#aliz-d63-07) | Részleges alap: 1 |
| `Core/OperationContract` | [ALIZ-D65-14](architecture.md#aliz-d65-14) | Részleges alap: 1 |
| `Core/Policy` | [ALIZ-D01-07](architecture.md#aliz-d01-07), [ALIZ-D62-01](foundation.md#aliz-d62-01) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 1 |
| `Core/ProviderBoundary` | [ALIZ-D12-24](architecture.md#aliz-d12-24) | Részleges alap: 1 |
| `Core/Risk` | [ALIZ-D18-06](foundation.md#aliz-d18-06) | Részleges alap: 1 |
| `Core/SelfModel` | [ALIZ-D01-03](architecture.md#aliz-d01-03), [ALIZ-D03-06](architecture.md#aliz-d03-06), [ALIZ-D12-06](architecture.md#aliz-d12-06) | Részleges alap: 3 |
| `Core/SystemGraph` | [ALIZ-D09-10](architecture.md#aliz-d09-10) | Részleges alap: 1 |
| `Core/action_authorization.py` | [ALIZ-D26-06](language-a.md#aliz-d26-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Core/core.py` | [ALIZ-D22-11](language-a.md#aliz-d22-11), [ALIZ-D22-12](language-a.md#aliz-d22-12) | Megvalósított, szűk hatókörben: 2 |
| `Development` | [ALIZ-D01-05](architecture.md#aliz-d01-05) | Részleges alap: 1 |
| `Development/Alpha` | [ALIZ-D09-11](architecture.md#aliz-d09-11) | Részleges alap: 1 |
| `Distribution` | [ALIZ-D09-04](architecture.md#aliz-d09-04), [ALIZ-D09-11](architecture.md#aliz-d09-11) | Részleges alap: 2 |
| `Governance/Compliance` | [ALIZ-D04-01](architecture.md#aliz-d04-01), [ALIZ-D04-03](architecture.md#aliz-d04-03), [ALIZ-D04-05](architecture.md#aliz-d04-05), [ALIZ-D04-07](architecture.md#aliz-d04-07) | Hiányzik / nincs igazolt implementáció: 3, Részleges alap: 1 |
| `Governance/Compliance/Release` | [ALIZ-D04-06](architecture.md#aliz-d04-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Governance/Compliance/Risk` | [ALIZ-D04-04](architecture.md#aliz-d04-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Governance/Requirements` | [ALIZ-D09-01](architecture.md#aliz-d09-01), [ALIZ-D09-13](architecture.md#aliz-d09-13), [ALIZ-D65-23](architecture.md#aliz-d65-23), [ALIZ-D65-27](architecture.md#aliz-d65-27) | Hiányzik / nincs igazolt implementáció: 3, Részleges alap: 1 |
| `Governance/Resources` | [ALIZ-D03-04](architecture.md#aliz-d03-04), [ALIZ-D03-08](architecture.md#aliz-d03-08), [ALIZ-D03-10](architecture.md#aliz-d03-10), [ALIZ-D04-02](architecture.md#aliz-d04-02), [ALIZ-D05-01](architecture.md#aliz-d05-01), [ALIZ-D05-16](architecture.md#aliz-d05-16), [ALIZ-D10-04](architecture.md#aliz-d10-04), [ALIZ-D65-24](architecture.md#aliz-d65-24), [ALIZ-D65-25](architecture.md#aliz-d65-25) | Hiányzik / nincs igazolt implementáció: 3, Részleges alap: 4, Passzív váz: 2 |
| `Governance/Resources/Adapters` | [ALIZ-D05-09](architecture.md#aliz-d05-09) | Részleges alap: 1 |
| `Governance/Resources/Dependencies` | [ALIZ-D05-06](architecture.md#aliz-d05-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Governance/Resources/Evaluations` | [ALIZ-D05-10](architecture.md#aliz-d05-10) | Hiányzik / nincs igazolt implementáció: 1 |
| `Governance/Resources/Health` | [ALIZ-D05-15](architecture.md#aliz-d05-15) | Részleges alap: 1 |
| `Governance/Resources/Licenses` | [ALIZ-D05-04](architecture.md#aliz-d05-04), [ALIZ-D05-07](architecture.md#aliz-d05-07), [ALIZ-D05-14](architecture.md#aliz-d05-14) | Hiányzik / nincs igazolt implementáció: 3 |
| `Governance/Resources/Lifecycle` | [ALIZ-D05-13](architecture.md#aliz-d05-13) | Részleges alap: 1 |
| `Governance/Resources/Proposals` | [ALIZ-D05-11](architecture.md#aliz-d05-11) | Részleges alap: 1 |
| `Governance/Resources/Provenance` | [ALIZ-D05-08](architecture.md#aliz-d05-08) | Passzív váz: 1 |
| `Governance/Resources/Registry` | [ALIZ-D05-03](architecture.md#aliz-d05-03), [ALIZ-D05-05](architecture.md#aliz-d05-05) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 1 |
| `Governance/Resources/Staging` | [ALIZ-D05-12](architecture.md#aliz-d05-12) | Részleges alap: 1 |
| `Governance/Resources/Workflow` | [ALIZ-D05-02](architecture.md#aliz-d05-02) | Részleges alap: 1 |
| `Identity` | [ALIZ-D06-03](architecture.md#aliz-d06-03), [ALIZ-D10-01](architecture.md#aliz-d10-01), [ALIZ-D65-22](architecture.md#aliz-d65-22) | Részleges alap: 2, Passzív váz: 1 |
| `Identity/BirthState` | [ALIZ-D06-01](architecture.md#aliz-d06-01), [ALIZ-D06-06](architecture.md#aliz-d06-06), [ALIZ-D09-07](architecture.md#aliz-d09-07) | Részleges alap: 3 |
| `Identity/Continuity` | [ALIZ-D16-06](foundation.md#aliz-d16-06) | Részleges alap: 1 |
| `Identity/CoreIdentity` | [ALIZ-D09-03](architecture.md#aliz-d09-03), [ALIZ-D13-01](foundation.md#aliz-d13-01), [ALIZ-D13-02](foundation.md#aliz-d13-02), [ALIZ-D15-02](foundation.md#aliz-d15-02), [ALIZ-D15-09](foundation.md#aliz-d15-09), [ALIZ-D16-01](foundation.md#aliz-d16-01), [ALIZ-D16-02](foundation.md#aliz-d16-02), [ALIZ-D16-08](foundation.md#aliz-d16-08), [ALIZ-D17-01](foundation.md#aliz-d17-01), [ALIZ-D65-03](architecture.md#aliz-d65-03) | Részleges alap: 10 |
| `Identity/CoreIdentity/EvolvingSelf` | [ALIZ-D16-11](foundation.md#aliz-d16-11) | Részleges alap: 1 |
| `Identity/CoreIdentity/FundamentalIdentity` | [ALIZ-D18-12](foundation.md#aliz-d18-12) | Részleges alap: 1 |
| `Identity/CoreIdentity/InstanceIdentity` | [ALIZ-D16-10](foundation.md#aliz-d16-10) | Részleges alap: 1 |
| `Identity/CoreIdentity/OwnerRelationshipIdentity` | [ALIZ-D17-10](foundation.md#aliz-d17-10) | Részleges alap: 1 |
| `Identity/CoreIdentity/PresentationPersonality` | [ALIZ-D16-12](foundation.md#aliz-d16-12) | Passzív váz: 1 |
| `Identity/EvolvingSelf` | [ALIZ-D12-22](architecture.md#aliz-d12-22), [ALIZ-D16-04](foundation.md#aliz-d16-04), [ALIZ-D16-07](foundation.md#aliz-d16-07) | Részleges alap: 3 |
| `Identity/Initialization` | [ALIZ-D16-03](foundation.md#aliz-d16-03), [ALIZ-D21-03](foundation.md#aliz-d21-03) | Részleges alap: 2 |
| `Identity/Lifecycle` | [ALIZ-D16-09](foundation.md#aliz-d16-09) | Részleges alap: 1 |
| `Identity/Migration` | [ALIZ-D09-12](architecture.md#aliz-d09-12), [ALIZ-D15-08](foundation.md#aliz-d15-08), [ALIZ-D16-05](foundation.md#aliz-d16-05), [ALIZ-D16-06](foundation.md#aliz-d16-06) | Részleges alap: 4 |
| `Identity/Presentation` | [ALIZ-D15-09](foundation.md#aliz-d15-09), [ALIZ-D16-07](foundation.md#aliz-d16-07) | Részleges alap: 2 |
| `Identity/Query` | [ALIZ-D16-08](foundation.md#aliz-d16-08) | Részleges alap: 1 |
| `Identity/Roles` | [ALIZ-D17-02](foundation.md#aliz-d17-02) | Részleges alap: 1 |
| `Identity/SelfModel` | [ALIZ-D13-06](foundation.md#aliz-d13-06), [ALIZ-D14-08](foundation.md#aliz-d14-08), [ALIZ-D15-06](foundation.md#aliz-d15-06), [ALIZ-D18-03](foundation.md#aliz-d18-03), [ALIZ-D19-01](foundation.md#aliz-d19-01), [ALIZ-D19-03](foundation.md#aliz-d19-03), [ALIZ-D19-05](foundation.md#aliz-d19-05), [ALIZ-D59-11](foundation.md#aliz-d59-11) | Részleges alap: 8 |
| `Interaction` | [ALIZ-D03-05](architecture.md#aliz-d03-05), [ALIZ-D09-05](architecture.md#aliz-d09-05) | Passzív váz: 2 |
| `Interaction/Approval` | [ALIZ-D01-07](architecture.md#aliz-d01-07) | Részleges alap: 1 |
| `Interaction/Speech` | [ALIZ-D11-01](architecture.md#aliz-d11-01), [ALIZ-D11-04](architecture.md#aliz-d11-04) | Részleges alap: 2 |
| `Interaction/Teaching` | [ALIZ-D02-06](architecture.md#aliz-d02-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge` | [ALIZ-D06-07](architecture.md#aliz-d06-07), [ALIZ-D08-07](architecture.md#aliz-d08-07), [ALIZ-D12-05](architecture.md#aliz-d12-05), [ALIZ-D13-05](foundation.md#aliz-d13-05), [ALIZ-D65-02](architecture.md#aliz-d65-02), [ALIZ-D65-12](architecture.md#aliz-d65-12) | Részleges alap: 5, Passzív váz: 1 |
| `Knowledge/Concepts` | [ALIZ-D07-10](architecture.md#aliz-d07-10), [ALIZ-D65-07](architecture.md#aliz-d65-07) | Részleges alap: 1, Passzív váz: 1 |
| `Knowledge/Concepts/Adapters/wikidata.py` | [ALIZ-D40-04](language-a.md#aliz-d40-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Concepts/Concepts` | [ALIZ-D22-02](language-a.md#aliz-d22-02), [ALIZ-D31-02](language-a.md#aliz-d31-02) | Passzív váz: 2 |
| `Knowledge/Concepts/Concepts/registry.py` | [ALIZ-D40-01](language-a.md#aliz-d40-01) | Passzív váz: 1 |
| `Knowledge/Concepts/ExternalMappings/registry.py` | [ALIZ-D40-08](language-a.md#aliz-d40-08) | Passzív váz: 1 |
| `Knowledge/Concepts/Relations` | [ALIZ-D31-03](language-a.md#aliz-d31-03), [ALIZ-D32-11](language-a.md#aliz-d32-11) | Hiányzik / nincs igazolt implementáció: 1, Passzív váz: 1 |
| `Knowledge/Concepts/Relations/registry.py` | [ALIZ-D40-07](language-a.md#aliz-d40-07) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Concepts/Relations/semantic_relations.py` | [ALIZ-D41-02](language-b.md#aliz-d41-02), [ALIZ-D41-03](language-b.md#aliz-d41-03), [ALIZ-D41-07](language-b.md#aliz-d41-07), [ALIZ-D56-05](language-b.md#aliz-d56-05), [ALIZ-D57-01](language-b.md#aliz-d57-01) | Hiányzik / nincs igazolt implementáció: 2, Passzív váz: 3 |
| `Knowledge/Conflicts` | [ALIZ-D14-05](foundation.md#aliz-d14-05) | Részleges alap: 1 |
| `Knowledge/Contracts` | [ALIZ-D08-06](architecture.md#aliz-d08-06), [ALIZ-D20-03](foundation.md#aliz-d20-03) | Részleges alap: 2 |
| `Knowledge/Dependencies` | [ALIZ-D20-06](foundation.md#aliz-d20-06), [ALIZ-D59-08](foundation.md#aliz-d59-08), [ALIZ-D63-10](foundation.md#aliz-d63-10) | Részleges alap: 3 |
| `Knowledge/Epistemics` | [ALIZ-D20-05](foundation.md#aliz-d20-05) | Részleges alap: 1 |
| `Knowledge/Evidence` | [ALIZ-D59-07](foundation.md#aliz-d59-07), [ALIZ-D63-08](foundation.md#aliz-d63-08) | Részleges alap: 2 |
| `Knowledge/Foundation` | [ALIZ-D06-01](architecture.md#aliz-d06-01), [ALIZ-D06-02](architecture.md#aliz-d06-02), [ALIZ-D06-03](architecture.md#aliz-d06-03), [ALIZ-D07-01](architecture.md#aliz-d07-01), [ALIZ-D07-10](architecture.md#aliz-d07-10), [ALIZ-D07-12](architecture.md#aliz-d07-12), [ALIZ-D09-07](architecture.md#aliz-d09-07), [ALIZ-D21-03](foundation.md#aliz-d21-03), [ALIZ-D63-09](foundation.md#aliz-d63-09) | Részleges alap: 9 |
| `Knowledge/Foundation/00` | [ALIZ-D13-01](foundation.md#aliz-d13-01), [ALIZ-D13-08](foundation.md#aliz-d13-08), [ALIZ-D14-01](foundation.md#aliz-d14-01), [ALIZ-D14-07](foundation.md#aliz-d14-07), [ALIZ-D15-01](foundation.md#aliz-d15-01), [ALIZ-D16-01](foundation.md#aliz-d16-01), [ALIZ-D21-01](foundation.md#aliz-d21-01) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 6 |
| `Knowledge/Foundation/Action` | [ALIZ-D07-08](architecture.md#aliz-d07-08) | Részleges alap: 1 |
| `Knowledge/Foundation/Constitution` | [ALIZ-D18-02](foundation.md#aliz-d18-02) | Részleges alap: 1 |
| `Knowledge/Foundation/Contracts` | [ALIZ-D21-05](foundation.md#aliz-d21-05) | Részleges alap: 1 |
| `Knowledge/Foundation/Digital` | [ALIZ-D07-07](architecture.md#aliz-d07-07) | Részleges alap: 1 |
| `Knowledge/Foundation/Epistemics` | [ALIZ-D07-03](architecture.md#aliz-d07-03) | Részleges alap: 1 |
| `Knowledge/Foundation/Human` | [ALIZ-D07-06](architecture.md#aliz-d07-06) | Részleges alap: 1 |
| `Knowledge/Foundation/Logic` | [ALIZ-D07-04](architecture.md#aliz-d07-04) | Részleges alap: 1 |
| `Knowledge/Foundation/NegativeKnowledge` | [ALIZ-D07-11](architecture.md#aliz-d07-11) | Részleges alap: 1 |
| `Knowledge/Foundation/Release` | [ALIZ-D07-13](architecture.md#aliz-d07-13) | Részleges alap: 1 |
| `Knowledge/Foundation/SelfSystem` | [ALIZ-D07-02](architecture.md#aliz-d07-02) | Részleges alap: 1 |
| `Knowledge/Foundation/World` | [ALIZ-D07-05](architecture.md#aliz-d07-05) | Részleges alap: 1 |
| `Knowledge/Ingestion` | [ALIZ-D02-02](architecture.md#aliz-d02-02), [ALIZ-D02-08](architecture.md#aliz-d02-08), [ALIZ-D08-01](architecture.md#aliz-d08-01), [ALIZ-D08-02](architecture.md#aliz-d08-02), [ALIZ-D08-03](architecture.md#aliz-d08-03), [ALIZ-D08-09](architecture.md#aliz-d08-09), [ALIZ-D65-10](architecture.md#aliz-d65-10) | Részleges alap: 6, Passzív váz: 1 |
| `Knowledge/Language` | [ALIZ-D59-02](foundation.md#aliz-d59-02), [ALIZ-D61-02](foundation.md#aliz-d61-02), [ALIZ-D61-10](foundation.md#aliz-d61-10), [ALIZ-D65-07](architecture.md#aliz-d65-07) | Passzív váz: 4 |
| `Knowledge/Language/Common` | [ALIZ-D22-02](language-a.md#aliz-d22-02) | Passzív váz: 1 |
| `Knowledge/Language/Common/dialogue` | [ALIZ-D23-08](language-a.md#aliz-d23-08), [ALIZ-D24-05](language-a.md#aliz-d24-05), [ALIZ-D24-09](language-a.md#aliz-d24-09) | Hiányzik / nincs igazolt implementáció: 2, Passzív váz: 1 |
| `Knowledge/Language/Common/grammar` | [ALIZ-D37-10](language-a.md#aliz-d37-10) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/Common/lexical_semantics.py` | [ALIZ-D41-01](language-b.md#aliz-d41-01), [ALIZ-D41-04](language-b.md#aliz-d41-04), [ALIZ-D41-05](language-b.md#aliz-d41-05), [ALIZ-D41-06](language-b.md#aliz-d41-06), [ALIZ-D41-07](language-b.md#aliz-d41-07), [ALIZ-D41-11](language-b.md#aliz-d41-11), [ALIZ-D43-08](language-b.md#aliz-d43-08), [ALIZ-D43-09](language-b.md#aliz-d43-09), [ALIZ-D45-01](language-b.md#aliz-d45-01), [ALIZ-D45-06](language-b.md#aliz-d45-06), [ALIZ-D47-07](language-b.md#aliz-d47-07), [ALIZ-D47-11](language-b.md#aliz-d47-11), [ALIZ-D49-01](language-b.md#aliz-d49-01), [ALIZ-D49-08](language-b.md#aliz-d49-08), [ALIZ-D57-01](language-b.md#aliz-d57-01), [ALIZ-D57-02](language-b.md#aliz-d57-02), [ALIZ-D57-03](language-b.md#aliz-d57-03), [ALIZ-D57-04](language-b.md#aliz-d57-04), [ALIZ-D57-08](language-b.md#aliz-d57-08), [ALIZ-D57-10](language-b.md#aliz-d57-10), [ALIZ-D58-01](language-b.md#aliz-d58-01) | Hiányzik / nincs igazolt implementáció: 11, Passzív váz: 10 |
| `Knowledge/Language/Common/linguistic_concepts` | [ALIZ-D33-01](language-a.md#aliz-d33-01), [ALIZ-D33-02](language-a.md#aliz-d33-02) | Hiányzik / nincs igazolt implementáció: 1, Passzív váz: 1 |
| `Knowledge/Language/Common/multilingual` | [ALIZ-D32-11](language-a.md#aliz-d32-11) | Passzív váz: 1 |
| `Knowledge/Language/Common/pragmatics` | [ALIZ-D33-04](language-a.md#aliz-d33-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/Common/resource_registry.py` | [ALIZ-D41-07](language-b.md#aliz-d41-07), [ALIZ-D41-08](language-b.md#aliz-d41-08), [ALIZ-D41-11](language-b.md#aliz-d41-11), [ALIZ-D42-07](language-b.md#aliz-d42-07), [ALIZ-D43-08](language-b.md#aliz-d43-08), [ALIZ-D43-11](language-b.md#aliz-d43-11), [ALIZ-D44-03](language-b.md#aliz-d44-03), [ALIZ-D44-11](language-b.md#aliz-d44-11), [ALIZ-D45-08](language-b.md#aliz-d45-08), [ALIZ-D45-09](language-b.md#aliz-d45-09), [ALIZ-D45-10](language-b.md#aliz-d45-10), [ALIZ-D46-06](language-b.md#aliz-d46-06), [ALIZ-D46-08](language-b.md#aliz-d46-08), [ALIZ-D46-09](language-b.md#aliz-d46-09), [ALIZ-D47-09](language-b.md#aliz-d47-09), [ALIZ-D47-11](language-b.md#aliz-d47-11), [ALIZ-D48-07](language-b.md#aliz-d48-07), [ALIZ-D48-08](language-b.md#aliz-d48-08), [ALIZ-D49-07](language-b.md#aliz-d49-07), [ALIZ-D49-11](language-b.md#aliz-d49-11), [ALIZ-D49-13](language-b.md#aliz-d49-13), [ALIZ-D51-10](language-b.md#aliz-d51-10), [ALIZ-D51-15](language-b.md#aliz-d51-15), [ALIZ-D52-21](language-b.md#aliz-d52-21), [ALIZ-D55-07](language-b.md#aliz-d55-07), [ALIZ-D56-06](language-b.md#aliz-d56-06), [ALIZ-D56-09](language-b.md#aliz-d56-09), [ALIZ-D57-10](language-b.md#aliz-d57-10), [ALIZ-D58-03](language-b.md#aliz-d58-03), [ALIZ-D58-08](language-b.md#aliz-d58-08) | Hiányzik / nincs igazolt implementáció: 26, Részleges alap: 2, Passzív váz: 2 |
| `Knowledge/Language/Common/semantics` | [ALIZ-D33-03](language-a.md#aliz-d33-03) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/Common/speech` | [ALIZ-D29-12](language-a.md#aliz-d29-12), [ALIZ-D30-14](language-a.md#aliz-d30-14) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/Common/syntax_semantics` | [ALIZ-D39-01](language-a.md#aliz-d39-01) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/Common/uncertainty` | [ALIZ-D25-01](language-a.md#aliz-d25-01), [ALIZ-D25-07](language-a.md#aliz-d25-07), [ALIZ-D25-09](language-a.md#aliz-d25-09), [ALIZ-D26-10](language-a.md#aliz-d26-10) | Hiányzik / nincs igazolt implementáció: 3, Részleges alap: 1 |
| `Knowledge/Language/Conflicts` | [ALIZ-D61-07](foundation.md#aliz-d61-07) | Passzív váz: 1 |
| `Knowledge/Language/Layers` | [ALIZ-D61-05](foundation.md#aliz-d61-05) | Passzív váz: 1 |
| `Knowledge/Language/Personal` | [ALIZ-D22-09](language-a.md#aliz-d22-09), [ALIZ-D61-08](foundation.md#aliz-d61-08) | Részleges alap: 1, Passzív váz: 1 |
| `Knowledge/Language/Personal/dialogue_patterns` | [ALIZ-D24-08](language-a.md#aliz-d24-08) | Részleges alap: 1 |
| `Knowledge/Language/Personal/normalization` | [ALIZ-D27-04](language-a.md#aliz-d27-04), [ALIZ-D28-05](language-a.md#aliz-d28-05) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/Personal/pronunciation` | [ALIZ-D30-16](language-a.md#aliz-d30-16) | Részleges alap: 1 |
| `Knowledge/Language/Personal/repair_patterns` | [ALIZ-D26-07](language-a.md#aliz-d26-07) | Részleges alap: 1 |
| `Knowledge/Language/Registries` | [ALIZ-D59-04](foundation.md#aliz-d59-04) | Passzív váz: 1 |
| `Knowledge/Language/hu` | [ALIZ-D22-02](language-a.md#aliz-d22-02) | Passzív váz: 1 |
| `Knowledge/Language/hu/closed_class` | [ALIZ-D36-03](language-a.md#aliz-d36-03), [ALIZ-D37-05](language-a.md#aliz-d37-05) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/hu/curriculum` | [ALIZ-D33-02](language-a.md#aliz-d33-02) | Passzív váz: 1 |
| `Knowledge/Language/hu/curriculum/01_1` | [ALIZ-D33-08](language-a.md#aliz-d33-08) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/dialogue` | [ALIZ-D24-06](language-a.md#aliz-d24-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/grammar` | [ALIZ-D31-06](language-a.md#aliz-d31-06), [ALIZ-D37-10](language-a.md#aliz-d37-10) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/hu/grammar/constructions` | [ALIZ-D39-02](language-a.md#aliz-d39-02), [ALIZ-D39-05](language-a.md#aliz-d39-05) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/hu/grammar/features` | [ALIZ-D36-03](language-a.md#aliz-d36-03), [ALIZ-D37-03](language-a.md#aliz-d37-03), [ALIZ-D37-09](language-a.md#aliz-d37-09) | Hiányzik / nincs igazolt implementáció: 3 |
| `Knowledge/Language/hu/grammar/paradigms` | [ALIZ-D34-02](language-a.md#aliz-d34-02), [ALIZ-D36-03](language-a.md#aliz-d36-03), [ALIZ-D37-04](language-a.md#aliz-d37-04), [ALIZ-D37-09](language-a.md#aliz-d37-09) | Hiányzik / nincs igazolt implementáció: 4 |
| `Knowledge/Language/hu/grammar/parts_of_speech` | [ALIZ-D36-02](language-a.md#aliz-d36-02), [ALIZ-D37-01](language-a.md#aliz-d37-01), [ALIZ-D37-02](language-a.md#aliz-d37-02) | Hiányzik / nincs igazolt implementáció: 3 |
| `Knowledge/Language/hu/grammar/syntax` | [ALIZ-D38-01](language-a.md#aliz-d38-01), [ALIZ-D39-09](language-a.md#aliz-d39-09) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/hu/grammar/syntax_mappings` | [ALIZ-D39-06](language-a.md#aliz-d39-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/manifests/dialogue_resources.json` | [ALIZ-D23-07](language-a.md#aliz-d23-07), [ALIZ-D24-07](language-a.md#aliz-d24-07) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/hu/manifests/foundations.json` | [ALIZ-D33-01](language-a.md#aliz-d33-01) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/manifests/lexical_resources.json` | [ALIZ-D40-05](language-a.md#aliz-d40-05) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/manifests/morphology_resources.json` | [ALIZ-D34-06](language-a.md#aliz-d34-06), [ALIZ-D35-05](language-a.md#aliz-d35-05) | Hiányzik / nincs igazolt implementáció: 1, Passzív váz: 1 |
| `Knowledge/Language/hu/manifests/normalization_resources.json` | [ALIZ-D27-09](language-a.md#aliz-d27-09), [ALIZ-D28-09](language-a.md#aliz-d28-09) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/hu/manifests/pos_resources.json` | [ALIZ-D36-01](language-a.md#aliz-d36-01), [ALIZ-D37-07](language-a.md#aliz-d37-07) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 1 |
| `Knowledge/Language/hu/manifests/pos_sources.json` | [ALIZ-D36-06](language-a.md#aliz-d36-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/manifests/speech_resources.json` | [ALIZ-D29-11](language-a.md#aliz-d29-11), [ALIZ-D30-19](language-a.md#aliz-d30-19) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 1 |
| `Knowledge/Language/hu/manifests/syntax_resources.json` | [ALIZ-D38-06](language-a.md#aliz-d38-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/manifests/uncertainty_resources.json` | [ALIZ-D25-08](language-a.md#aliz-d25-08), [ALIZ-D26-13](language-a.md#aliz-d26-13) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/hu/morphology` | [ALIZ-D35-01](language-a.md#aliz-d35-01) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/morphology/case_suffixes` | [ALIZ-D37-06](language-a.md#aliz-d37-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/morphology/cases` | [ALIZ-D34-02](language-a.md#aliz-d34-02) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/morphology/concepts` | [ALIZ-D34-01](language-a.md#aliz-d34-01) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/morphology/derivational` | [ALIZ-D34-03](language-a.md#aliz-d34-03), [ALIZ-D37-06](language-a.md#aliz-d37-06) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/hu/morphology/inflectional` | [ALIZ-D37-06](language-a.md#aliz-d37-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/morphology/irregular_forms` | [ALIZ-D37-04](language-a.md#aliz-d37-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/morphology/schemas/morpheme.schema.json` | [ALIZ-D37-08](language-a.md#aliz-d37-08) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/morphology/verbal_particles` | [ALIZ-D37-05](language-a.md#aliz-d37-05) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/normalization` | [ALIZ-D28-05](language-a.md#aliz-d28-05), [ALIZ-D28-12](language-a.md#aliz-d28-12) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/hu/orthography` | [ALIZ-D27-03](language-a.md#aliz-d27-03), [ALIZ-D28-04](language-a.md#aliz-d28-04) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/hu/phonology` | [ALIZ-D30-15](language-a.md#aliz-d30-15) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/pronunciation` | [ALIZ-D30-10](language-a.md#aliz-d30-10) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/speech` | [ALIZ-D30-11](language-a.md#aliz-d30-11), [ALIZ-D30-14](language-a.md#aliz-d30-14) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/hu/speech/disfluencies` | [ALIZ-D30-15](language-a.md#aliz-d30-15) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/hu/uncertainty` | [ALIZ-D26-09](language-a.md#aliz-d26-09), [ALIZ-D26-10](language-a.md#aliz-d26-10) | Hiányzik / nincs igazolt implementáció: 2 |
| `Knowledge/Language/language_registry.json` | [ALIZ-D32-07](language-a.md#aliz-d32-07) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/lexeme_registry.py` | [ALIZ-D31-02](language-a.md#aliz-d31-02), [ALIZ-D40-01](language-a.md#aliz-d40-01) | Passzív váz: 2 |
| `Knowledge/Language/license_registry.json` | [ALIZ-D22-04](language-a.md#aliz-d22-04), [ALIZ-D40-03](language-a.md#aliz-d40-03), [ALIZ-D40-11](language-a.md#aliz-d40-11) | Hiányzik / nincs igazolt implementáció: 3 |
| `Knowledge/Language/licenses` | [ALIZ-D23-07](language-a.md#aliz-d23-07), [ALIZ-D25-08](language-a.md#aliz-d25-08), [ALIZ-D27-09](language-a.md#aliz-d27-09), [ALIZ-D29-11](language-a.md#aliz-d29-11) | Hiányzik / nincs igazolt implementáció: 3, Részleges alap: 1 |
| `Knowledge/Language/licenses/multilingual` | [ALIZ-D31-09](language-a.md#aliz-d31-09) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/manifests/multilingual_resources.json` | [ALIZ-D32-08](language-a.md#aliz-d32-08) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/manifests/wordnet_resources.json` | [ALIZ-D40-02](language-a.md#aliz-d40-02) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/resource_registry.json` | [ALIZ-D22-04](language-a.md#aliz-d22-04), [ALIZ-D31-09](language-a.md#aliz-d31-09), [ALIZ-D33-07](language-a.md#aliz-d33-07), [ALIZ-D40-11](language-a.md#aliz-d40-11) | Hiányzik / nincs igazolt implementáció: 3, Passzív váz: 1 |
| `Knowledge/Language/schemas/construction.schema.json` | [ALIZ-D39-05](language-a.md#aliz-d39-05) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/schemas/semantic_relation.schema.json` | [ALIZ-D40-07](language-a.md#aliz-d40-07) | Hiányzik / nincs igazolt implementáció: 1 |
| `Knowledge/Language/sense_registry.py` | [ALIZ-D31-02](language-a.md#aliz-d31-02), [ALIZ-D32-02](language-a.md#aliz-d32-02), [ALIZ-D40-01](language-a.md#aliz-d40-01) | Passzív váz: 3 |
| `Knowledge/Language/terminology` | [ALIZ-D31-07](language-a.md#aliz-d31-07) | Részleges alap: 1 |
| `Knowledge/Language/verification.py` | [ALIZ-D40-09](language-a.md#aliz-d40-09) | Részleges alap: 1 |
| `Knowledge/Normative` | [ALIZ-D18-09](foundation.md#aliz-d18-09), [ALIZ-D20-07](foundation.md#aliz-d20-07), [ALIZ-D63-05](foundation.md#aliz-d63-05) | Részleges alap: 3 |
| `Knowledge/Normative/Contracts` | [ALIZ-D18-11](foundation.md#aliz-d18-11) | Részleges alap: 1 |
| `Knowledge/Provenance` | [ALIZ-D20-02](foundation.md#aliz-d20-02) | Részleges alap: 1 |
| `Knowledge/SystemModel` | [ALIZ-D15-06](foundation.md#aliz-d15-06), [ALIZ-D19-05](foundation.md#aliz-d19-05) | Részleges alap: 2 |
| `Knowledge/Versions` | [ALIZ-D20-11](foundation.md#aliz-d20-11), [ALIZ-D21-09](foundation.md#aliz-d21-09), [ALIZ-D59-03](foundation.md#aliz-d59-03), [ALIZ-D61-05](foundation.md#aliz-d61-05), [ALIZ-D61-07](foundation.md#aliz-d61-07), [ALIZ-D63-18](foundation.md#aliz-d63-18) | Részleges alap: 4, Passzív váz: 2 |
| `Language` | [ALIZ-D11-04](architecture.md#aliz-d11-04), [ALIZ-D12-24](architecture.md#aliz-d12-24), [ALIZ-D15-05](foundation.md#aliz-d15-05), [ALIZ-D61-10](foundation.md#aliz-d61-10), [ALIZ-D65-06](architecture.md#aliz-d65-06), [ALIZ-D65-12](architecture.md#aliz-d65-12) | Részleges alap: 2, Passzív váz: 4 |
| `Language/Context` | [ALIZ-D63-03](foundation.md#aliz-d63-03), [ALIZ-D63-12](foundation.md#aliz-d63-12), [ALIZ-D63-13](foundation.md#aliz-d63-13) | Részleges alap: 3 |
| `Language/Contracts` | [ALIZ-D61-09](foundation.md#aliz-d61-09) | Passzív váz: 1 |
| `Language/Contracts/skill_contract.py` | [ALIZ-D22-01](language-a.md#aliz-d22-01), [ALIZ-D22-05](language-a.md#aliz-d22-05) | Hiányzik / nincs igazolt implementáció: 1, Passzív váz: 1 |
| `Language/Contracts/structured_meaning.py` | [ALIZ-D22-06](language-a.md#aliz-d22-06), [ALIZ-D33-05](language-a.md#aliz-d33-05), [ALIZ-D39-04](language-a.md#aliz-d39-04), [ALIZ-D41-01](language-b.md#aliz-d41-01), [ALIZ-D42-10](language-b.md#aliz-d42-10), [ALIZ-D43-11](language-b.md#aliz-d43-11), [ALIZ-D46-01](language-b.md#aliz-d46-01), [ALIZ-D46-07](language-b.md#aliz-d46-07), [ALIZ-D47-01](language-b.md#aliz-d47-01), [ALIZ-D47-10](language-b.md#aliz-d47-10), [ALIZ-D48-01](language-b.md#aliz-d48-01), [ALIZ-D48-06](language-b.md#aliz-d48-06), [ALIZ-D48-09](language-b.md#aliz-d48-09), [ALIZ-D49-04](language-b.md#aliz-d49-04), [ALIZ-D51-01](language-b.md#aliz-d51-01), [ALIZ-D52-14](language-b.md#aliz-d52-14), [ALIZ-D54-05](language-b.md#aliz-d54-05), [ALIZ-D55-10](language-b.md#aliz-d55-10), [ALIZ-D56-02](language-b.md#aliz-d56-02), [ALIZ-D56-04](language-b.md#aliz-d56-04), [ALIZ-D57-07](language-b.md#aliz-d57-07), [ALIZ-D57-09](language-b.md#aliz-d57-09), [ALIZ-D58-04](language-b.md#aliz-d58-04) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 5, Passzív váz: 17 |
| `Language/Dialogue` | [ALIZ-D08-04](architecture.md#aliz-d08-04), [ALIZ-D11-05](architecture.md#aliz-d11-05), [ALIZ-D12-16](architecture.md#aliz-d12-16), [ALIZ-D14-02](foundation.md#aliz-d14-02), [ALIZ-D17-04](foundation.md#aliz-d17-04), [ALIZ-D17-08](foundation.md#aliz-d17-08), [ALIZ-D18-08](foundation.md#aliz-d18-08), [ALIZ-D24-09](language-a.md#aliz-d24-09), [ALIZ-D59-09](foundation.md#aliz-d59-09), [ALIZ-D63-11](foundation.md#aliz-d63-11) | Részleges alap: 8, Passzív váz: 2 |
| `Language/Dialogue/checkpoint.py` | [ALIZ-D23-05](language-a.md#aliz-d23-05), [ALIZ-D24-04](language-a.md#aliz-d24-04) | Részleges alap: 1, Passzív váz: 1 |
| `Language/Dialogue/contracts.py` | [ALIZ-D23-01](language-a.md#aliz-d23-01), [ALIZ-D23-09](language-a.md#aliz-d23-09), [ALIZ-D24-01](language-a.md#aliz-d24-01), [ALIZ-D24-05](language-a.md#aliz-d24-05) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 2, Passzív váz: 1 |
| `Language/Dialogue/events.py` | [ALIZ-D24-03](language-a.md#aliz-d24-03) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Dialogue/grounding.py` | [ALIZ-D23-03](language-a.md#aliz-d23-03), [ALIZ-D24-03](language-a.md#aliz-d24-03) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/Dialogue/participants.py` | [ALIZ-D23-05](language-a.md#aliz-d23-05), [ALIZ-D30-06](language-a.md#aliz-d30-06) | Részleges alap: 2 |
| `Language/Dialogue/pipeline.py` | [ALIZ-D23-09](language-a.md#aliz-d23-09) | Passzív váz: 1 |
| `Language/Dialogue/provenance.py` | [ALIZ-D24-07](language-a.md#aliz-d24-07) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Dialogue/question_stack.py` | [ALIZ-D23-02](language-a.md#aliz-d23-02), [ALIZ-D24-02](language-a.md#aliz-d24-02) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/Dialogue/repair.py` | [ALIZ-D23-03](language-a.md#aliz-d23-03) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Dialogue/resource_adapters` | [ALIZ-D23-08](language-a.md#aliz-d23-08) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Dialogue/response_delivery.py` | [ALIZ-D29-04](language-a.md#aliz-d29-04), [ALIZ-D30-07](language-a.md#aliz-d30-07) | Részleges alap: 2 |
| `Language/Dialogue/short_answer_resolver.py` | [ALIZ-D24-06](language-a.md#aliz-d24-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Dialogue/state.py` | [ALIZ-D23-01](language-a.md#aliz-d23-01), [ALIZ-D47-05](language-b.md#aliz-d47-05), [ALIZ-D48-05](language-b.md#aliz-d48-05), [ALIZ-D49-05](language-b.md#aliz-d49-05), [ALIZ-D51-06](language-b.md#aliz-d51-06), [ALIZ-D52-08](language-b.md#aliz-d52-08), [ALIZ-D52-15](language-b.md#aliz-d52-15) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 5, Passzív váz: 1 |
| `Language/Dialogue/task_tracker.py` | [ALIZ-D23-04](language-a.md#aliz-d23-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Dialogue/topic_stack.py` | [ALIZ-D23-02](language-a.md#aliz-d23-02), [ALIZ-D24-02](language-a.md#aliz-d24-02) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/Dialogue/turn_manager.py` | [ALIZ-D23-04](language-a.md#aliz-d23-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Dialogue/validator.py` | [ALIZ-D23-06](language-a.md#aliz-d23-06) | Passzív váz: 1 |
| `Language/Generation` | [ALIZ-D01-03](architecture.md#aliz-d01-03), [ALIZ-D14-07](foundation.md#aliz-d14-07), [ALIZ-D16-12](foundation.md#aliz-d16-12), [ALIZ-D18-05](foundation.md#aliz-d18-05), [ALIZ-D19-07](foundation.md#aliz-d19-07), [ALIZ-D61-01](foundation.md#aliz-d61-01), [ALIZ-D63-14](foundation.md#aliz-d63-14) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 4, Passzív váz: 2 |
| `Language/Generation/MeaningDiff` | [ALIZ-D14-08](foundation.md#aliz-d14-08), [ALIZ-D22-07](language-a.md#aliz-d22-07), [ALIZ-D31-05](language-a.md#aliz-d31-05), [ALIZ-D32-04](language-a.md#aliz-d32-04) | Részleges alap: 4 |
| `Language/Generation/MeaningDiff/verifier.py` | [ALIZ-D51-03](language-b.md#aliz-d51-03), [ALIZ-D53-03](language-b.md#aliz-d53-03), [ALIZ-D53-07](language-b.md#aliz-d53-07), [ALIZ-D53-09](language-b.md#aliz-d53-09), [ALIZ-D54-02](language-b.md#aliz-d54-02), [ALIZ-D54-04](language-b.md#aliz-d54-04), [ALIZ-D54-05](language-b.md#aliz-d54-05), [ALIZ-D54-06](language-b.md#aliz-d54-06), [ALIZ-D54-07](language-b.md#aliz-d54-07), [ALIZ-D54-08](language-b.md#aliz-d54-08), [ALIZ-D54-10](language-b.md#aliz-d54-10) | Hiányzik / nincs igazolt implementáció: 3, Részleges alap: 2, Passzív váz: 6 |
| `Language/Generation/Planning/response_planner.py` | [ALIZ-D53-09](language-b.md#aliz-d53-09), [ALIZ-D54-01](language-b.md#aliz-d54-01), [ALIZ-D54-02](language-b.md#aliz-d54-02), [ALIZ-D54-03](language-b.md#aliz-d54-03), [ALIZ-D54-07](language-b.md#aliz-d54-07), [ALIZ-D54-08](language-b.md#aliz-d54-08), [ALIZ-D54-09](language-b.md#aliz-d54-09), [ALIZ-D57-06](language-b.md#aliz-d57-06), [ALIZ-D57-09](language-b.md#aliz-d57-09) | Részleges alap: 5, Passzív váz: 4 |
| `Language/Generation/Realization` | [ALIZ-D32-06](language-a.md#aliz-d32-06) | Részleges alap: 1 |
| `Language/Generation/Speech` | [ALIZ-D30-20](language-a.md#aliz-d30-20) | Passzív váz: 1 |
| `Language/Generation/Speech/backend_contract.py` | [ALIZ-D29-08](language-a.md#aliz-d29-08), [ALIZ-D30-13](language-a.md#aliz-d30-13) | Részleges alap: 2 |
| `Language/Generation/Speech/contracts.py` | [ALIZ-D29-07](language-a.md#aliz-d29-07) | Részleges alap: 1 |
| `Language/Generation/Speech/delivery.py` | [ALIZ-D30-07](language-a.md#aliz-d30-07) | Részleges alap: 1 |
| `Language/Generation/Speech/planning.py` | [ALIZ-D30-09](language-a.md#aliz-d30-09) | Részleges alap: 1 |
| `Language/Generation/Speech/prosody.py` | [ALIZ-D30-10](language-a.md#aliz-d30-10) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Generation/Speech/tts.py` | [ALIZ-D29-07](language-a.md#aliz-d29-07) | Részleges alap: 1 |
| `Language/Generation/Speech/voice_profile.py` | [ALIZ-D30-09](language-a.md#aliz-d30-09) | Részleges alap: 1 |
| `Language/Input` | [ALIZ-D12-02](architecture.md#aliz-d12-02), [ALIZ-D61-03](foundation.md#aliz-d61-03) | Részleges alap: 1, Passzív váz: 1 |
| `Language/Input/Normalization` | [ALIZ-D22-03](language-a.md#aliz-d22-03) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Input/Normalization/backends` | [ALIZ-D27-04](language-a.md#aliz-d27-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Input/Normalization/candidates.py` | [ALIZ-D27-05](language-a.md#aliz-d27-05), [ALIZ-D28-03](language-a.md#aliz-d28-03) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/Input/Normalization/contracts.py` | [ALIZ-D27-01](language-a.md#aliz-d27-01), [ALIZ-D27-02](language-a.md#aliz-d27-02), [ALIZ-D28-01](language-a.md#aliz-d28-01), [ALIZ-D28-07](language-a.md#aliz-d28-07) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 3 |
| `Language/Input/Normalization/detector.py` | [ALIZ-D27-01](language-a.md#aliz-d27-01) | Részleges alap: 1 |
| `Language/Input/Normalization/normalizer.py` | [ALIZ-D52-09](language-b.md#aliz-d52-09), [ALIZ-D57-05](language-b.md#aliz-d57-05) | Részleges alap: 2 |
| `Language/Input/Normalization/pipeline.py` | [ALIZ-D27-10](language-a.md#aliz-d27-10) | Passzív váz: 1 |
| `Language/Input/Normalization/policy.py` | [ALIZ-D27-07](language-a.md#aliz-d27-07), [ALIZ-D28-06](language-a.md#aliz-d28-06) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 1 |
| `Language/Input/Normalization/protected_spans.py` | [ALIZ-D27-06](language-a.md#aliz-d27-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Input/Normalization/resource_adapters` | [ALIZ-D28-09](language-a.md#aliz-d28-09) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Input/Normalization/rules.py` | [ALIZ-D28-04](language-a.md#aliz-d28-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Input/Normalization/schemas` | [ALIZ-D27-10](language-a.md#aliz-d27-10), [ALIZ-D28-12](language-a.md#aliz-d28-12) | Hiányzik / nincs igazolt implementáció: 1, Passzív váz: 1 |
| `Language/Input/Normalization/span_map.py` | [ALIZ-D27-07](language-a.md#aliz-d27-07), [ALIZ-D28-07](language-a.md#aliz-d28-07) | Részleges alap: 2 |
| `Language/Input/Normalization/speech_bridge.py` | [ALIZ-D30-04](language-a.md#aliz-d30-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Input/Normalization/spelling.py` | [ALIZ-D27-03](language-a.md#aliz-d27-03) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Input/Normalization/token_boundaries.py` | [ALIZ-D28-02](language-a.md#aliz-d28-02) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Input/Normalization/unicode.py` | [ALIZ-D27-02](language-a.md#aliz-d27-02), [ALIZ-D28-01](language-a.md#aliz-d28-01) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 1 |
| `Language/Input/Normalization/validator.py` | [ALIZ-D27-08](language-a.md#aliz-d27-08) | Passzív váz: 1 |
| `Language/Input/Speech` | [ALIZ-D11-02](architecture.md#aliz-d11-02), [ALIZ-D22-07](language-a.md#aliz-d22-07), [ALIZ-D30-20](language-a.md#aliz-d30-20) | Részleges alap: 2, Passzív váz: 1 |
| `Language/Input/Speech/alignment.py` | [ALIZ-D30-04](language-a.md#aliz-d30-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Input/Speech/asr_adapter.py` | [ALIZ-D29-01](language-a.md#aliz-d29-01), [ALIZ-D30-03](language-a.md#aliz-d30-03) | Részleges alap: 2 |
| `Language/Input/Speech/audio.py` | [ALIZ-D29-02](language-a.md#aliz-d29-02), [ALIZ-D30-01](language-a.md#aliz-d30-01) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 1 |
| `Language/Input/Speech/audit.py` | [ALIZ-D29-09](language-a.md#aliz-d29-09) | Részleges alap: 1 |
| `Language/Input/Speech/backend_contract.py` | [ALIZ-D29-08](language-a.md#aliz-d29-08), [ALIZ-D30-13](language-a.md#aliz-d30-13) | Részleges alap: 2 |
| `Language/Input/Speech/backends` | [ALIZ-D29-05](language-a.md#aliz-d29-05) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Input/Speech/communication.py` | [ALIZ-D51-07](language-b.md#aliz-d51-07), [ALIZ-D52-10](language-b.md#aliz-d52-10), [ALIZ-D52-11](language-b.md#aliz-d52-11), [ALIZ-D54-02](language-b.md#aliz-d54-02) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 2, Passzív váz: 1 |
| `Language/Input/Speech/contracts.py` | [ALIZ-D29-01](language-a.md#aliz-d29-01), [ALIZ-D29-02](language-a.md#aliz-d29-02), [ALIZ-D30-01](language-a.md#aliz-d30-01), [ALIZ-D30-03](language-a.md#aliz-d30-03) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 3 |
| `Language/Input/Speech/critical_tokens.py` | [ALIZ-D30-12](language-a.md#aliz-d30-12) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Input/Speech/diarization.py` | [ALIZ-D29-04](language-a.md#aliz-d29-04), [ALIZ-D30-06](language-a.md#aliz-d30-06) | Részleges alap: 2 |
| `Language/Input/Speech/disfluency.py` | [ALIZ-D30-11](language-a.md#aliz-d30-11) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Input/Speech/endpoint.py` | [ALIZ-D29-03](language-a.md#aliz-d29-03), [ALIZ-D30-02](language-a.md#aliz-d30-02) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/Input/Speech/privacy.py` | [ALIZ-D29-09](language-a.md#aliz-d29-09), [ALIZ-D30-08](language-a.md#aliz-d30-08) | Részleges alap: 2 |
| `Language/Input/Speech/quality.py` | [ALIZ-D29-05](language-a.md#aliz-d29-05) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Input/Speech/schemas` | [ALIZ-D29-12](language-a.md#aliz-d29-12), [ALIZ-D30-19](language-a.md#aliz-d30-19) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/Input/Speech/session.py` | [ALIZ-D29-06](language-a.md#aliz-d29-06), [ALIZ-D29-08](language-a.md#aliz-d29-08), [ALIZ-D30-08](language-a.md#aliz-d30-08) | Részleges alap: 3 |
| `Language/Input/Speech/uncertainty.py` | [ALIZ-D30-05](language-a.md#aliz-d30-05) | Részleges alap: 1 |
| `Language/Input/Speech/vad.py` | [ALIZ-D29-03](language-a.md#aliz-d29-03), [ALIZ-D30-02](language-a.md#aliz-d30-02) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/Input/Speech/wake_word.py` | [ALIZ-D29-06](language-a.md#aliz-d29-06) | Részleges alap: 1 |
| `Language/Input/nlp_adapters.py` | [ALIZ-D52-04](language-b.md#aliz-d52-04), [ALIZ-D56-01](language-b.md#aliz-d56-01), [ALIZ-D56-02](language-b.md#aliz-d56-02), [ALIZ-D56-03](language-b.md#aliz-d56-03), [ALIZ-D56-09](language-b.md#aliz-d56-09), [ALIZ-D56-10](language-b.md#aliz-d56-10), [ALIZ-D57-04](language-b.md#aliz-d57-04), [ALIZ-D58-01](language-b.md#aliz-d58-01), [ALIZ-D58-02](language-b.md#aliz-d58-02), [ALIZ-D58-07](language-b.md#aliz-d58-07), [ALIZ-D58-09](language-b.md#aliz-d58-09), [ALIZ-D58-10](language-b.md#aliz-d58-10) | Hiányzik / nincs igazolt implementáció: 6, Részleges alap: 2, Passzív váz: 4 |
| `Language/Interpretation` | [ALIZ-D59-05](foundation.md#aliz-d59-05), [ALIZ-D61-02](foundation.md#aliz-d61-02) | Passzív váz: 2 |
| `Language/Learning` | [ALIZ-D22-09](language-a.md#aliz-d22-09), [ALIZ-D61-06](foundation.md#aliz-d61-06) | Részleges alap: 2 |
| `Language/Learning/dataset_split.py` | [ALIZ-D25-16](language-a.md#aliz-d25-16) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Learning/dialogue` | [ALIZ-D24-09](language-a.md#aliz-d24-09) | Passzív váz: 1 |
| `Language/Learning/lexical_ingestion.py` | [ALIZ-D40-09](language-a.md#aliz-d40-09) | Részleges alap: 1 |
| `Language/Learning/misunderstanding.py` | [ALIZ-D26-07](language-a.md#aliz-d26-07) | Részleges alap: 1 |
| `Language/Learning/morphology.py` | [ALIZ-D35-06](language-a.md#aliz-d35-06) | Részleges alap: 1 |
| `Language/Learning/multilingual.py` | [ALIZ-D32-12](language-a.md#aliz-d32-12) | Részleges alap: 1 |
| `Language/Learning/normalization.py` | [ALIZ-D28-08](language-a.md#aliz-d28-08) | Részleges alap: 1 |
| `Language/Learning/pos_ingestion.py` | [ALIZ-D37-07](language-a.md#aliz-d37-07), [ALIZ-D37-11](language-a.md#aliz-d37-11) | Részleges alap: 2 |
| `Language/Learning/resource_adapters/huwn_teacher.py` | [ALIZ-D40-03](language-a.md#aliz-d40-03) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Learning/revalidation.py` | [ALIZ-D37-11](language-a.md#aliz-d37-11) | Részleges alap: 1 |
| `Language/Learning/speech_adaptation.py` | [ALIZ-D30-16](language-a.md#aliz-d30-16) | Részleges alap: 1 |
| `Language/Learning/syntax_ingestion.py` | [ALIZ-D39-08](language-a.md#aliz-d39-08) | Részleges alap: 1 |
| `Language/Learning/training_examples` | [ALIZ-D22-10](language-a.md#aliz-d22-10) | Passzív váz: 1 |
| `Language/Learning/uncertainty_patterns` | [ALIZ-D25-06](language-a.md#aliz-d25-06) | Részleges alap: 1 |
| `Language/Learning/verified_intake.py` | [ALIZ-D41-09](language-b.md#aliz-d41-09), [ALIZ-D42-08](language-b.md#aliz-d42-08), [ALIZ-D43-05](language-b.md#aliz-d43-05), [ALIZ-D43-07](language-b.md#aliz-d43-07), [ALIZ-D44-10](language-b.md#aliz-d44-10), [ALIZ-D45-05](language-b.md#aliz-d45-05), [ALIZ-D47-06](language-b.md#aliz-d47-06), [ALIZ-D49-10](language-b.md#aliz-d49-10), [ALIZ-D50-05](language-b.md#aliz-d50-05), [ALIZ-D50-07](language-b.md#aliz-d50-07), [ALIZ-D51-12](language-b.md#aliz-d51-12), [ALIZ-D53-05](language-b.md#aliz-d53-05), [ALIZ-D53-06](language-b.md#aliz-d53-06), [ALIZ-D55-07](language-b.md#aliz-d55-07), [ALIZ-D56-06](language-b.md#aliz-d56-06), [ALIZ-D58-03](language-b.md#aliz-d58-03), [ALIZ-D58-10](language-b.md#aliz-d58-10) | Hiányzik / nincs igazolt implementáció: 2, Részleges alap: 14, Passzív váz: 1 |
| `Language/Morphology` | [ALIZ-D22-03](language-a.md#aliz-d22-03), [ALIZ-D37-10](language-a.md#aliz-d37-10), [ALIZ-D61-03](foundation.md#aliz-d61-03) | Hiányzik / nincs igazolt implementáció: 2, Passzív váz: 1 |
| `Language/Morphology/ambiguity.py` | [ALIZ-D37-04](language-a.md#aliz-d37-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Morphology/compounds.py` | [ALIZ-D34-03](language-a.md#aliz-d34-03), [ALIZ-D35-04](language-a.md#aliz-d35-04) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/Morphology/contracts.py` | [ALIZ-D34-04](language-a.md#aliz-d34-04), [ALIZ-D35-02](language-a.md#aliz-d35-02), [ALIZ-D36-04](language-a.md#aliz-d36-04), [ALIZ-D37-09](language-a.md#aliz-d37-09) | Hiányzik / nincs igazolt implementáció: 3, Passzív váz: 1 |
| `Language/Morphology/derivation.py` | [ALIZ-D35-03](language-a.md#aliz-d35-03) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Morphology/inflection.py` | [ALIZ-D35-03](language-a.md#aliz-d35-03) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Morphology/particles.py` | [ALIZ-D35-03](language-a.md#aliz-d35-03) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Morphology/pipeline.py` | [ALIZ-D34-06](language-a.md#aliz-d34-06), [ALIZ-D35-08](language-a.md#aliz-d35-08), [ALIZ-D36-04](language-a.md#aliz-d36-04) | Hiányzik / nincs igazolt implementáció: 1, Passzív váz: 2 |
| `Language/Morphology/pos.py` | [ALIZ-D36-02](language-a.md#aliz-d36-02) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Morphology/resource_adapters` | [ALIZ-D35-01](language-a.md#aliz-d35-01) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Morphology/resource_adapters/hunspell.py` | [ALIZ-D36-01](language-a.md#aliz-d36-01) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Morphology/resource_adapters/huspacy.py` | [ALIZ-D36-01](language-a.md#aliz-d36-01) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Morphology/ud_mapping.py` | [ALIZ-D35-02](language-a.md#aliz-d35-02) | Passzív váz: 1 |
| `Language/Morphology/unknown_words.py` | [ALIZ-D34-04](language-a.md#aliz-d34-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Morphology/validator.py` | [ALIZ-D35-06](language-a.md#aliz-d35-06) | Részleges alap: 1 |
| `Language/Morphology/word_family.py` | [ALIZ-D35-04](language-a.md#aliz-d35-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Multilingual` | [ALIZ-D21-09](foundation.md#aliz-d21-09), [ALIZ-D22-08](language-a.md#aliz-d22-08) | Részleges alap: 2 |
| `Language/Multilingual/backends` | [ALIZ-D31-04](language-a.md#aliz-d31-04) | Passzív váz: 1 |
| `Language/Multilingual/concept_alignment.py` | [ALIZ-D51-07](language-b.md#aliz-d51-07), [ALIZ-D52-12](language-b.md#aliz-d52-12), [ALIZ-D57-03](language-b.md#aliz-d57-03), [ALIZ-D57-06](language-b.md#aliz-d57-06), [ALIZ-D57-08](language-b.md#aliz-d57-08) | Részleges alap: 3, Passzív váz: 2 |
| `Language/Multilingual/contracts.py` | [ALIZ-D31-01](language-a.md#aliz-d31-01), [ALIZ-D31-04](language-a.md#aliz-d31-04), [ALIZ-D32-01](language-a.md#aliz-d32-01) | Hiányzik / nincs igazolt implementáció: 2, Passzív váz: 1 |
| `Language/Multilingual/detection.py` | [ALIZ-D31-01](language-a.md#aliz-d31-01), [ALIZ-D32-01](language-a.md#aliz-d32-01) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/Multilingual/entity_mapping.py` | [ALIZ-D31-06](language-a.md#aliz-d31-06), [ALIZ-D32-05](language-a.md#aliz-d32-05) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/Multilingual/expressions.py` | [ALIZ-D32-05](language-a.md#aliz-d32-05) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Multilingual/feature_mapping.py` | [ALIZ-D31-08](language-a.md#aliz-d31-08) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Multilingual/importer.py` | [ALIZ-D32-03](language-a.md#aliz-d32-03) | Passzív váz: 1 |
| `Language/Multilingual/mapping.py` | [ALIZ-D31-03](language-a.md#aliz-d31-03), [ALIZ-D32-02](language-a.md#aliz-d32-02) | Hiányzik / nincs igazolt implementáció: 1, Passzív váz: 1 |
| `Language/Multilingual/mapping_validator.py` | [ALIZ-D32-03](language-a.md#aliz-d32-03) | Passzív váz: 1 |
| `Language/Multilingual/package_loader.py` | [ALIZ-D32-07](language-a.md#aliz-d32-07) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Multilingual/pipeline.py` | [ALIZ-D31-11](language-a.md#aliz-d31-11) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Multilingual/resolver.py` | [ALIZ-D31-08](language-a.md#aliz-d31-08) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Multilingual/response_language.py` | [ALIZ-D31-07](language-a.md#aliz-d31-07), [ALIZ-D32-06](language-a.md#aliz-d32-06) | Részleges alap: 2 |
| `Language/Multilingual/schemas` | [ALIZ-D31-11](language-a.md#aliz-d31-11), [ALIZ-D32-11](language-a.md#aliz-d32-11) | Hiányzik / nincs igazolt implementáció: 1, Passzív váz: 1 |
| `Language/Multilingual/translation_validator.py` | [ALIZ-D31-05](language-a.md#aliz-d31-05), [ALIZ-D32-04](language-a.md#aliz-d32-04) | Részleges alap: 2 |
| `Language/Neural` | [ALIZ-D22-10](language-a.md#aliz-d22-10), [ALIZ-D65-09](architecture.md#aliz-d65-09) | Passzív váz: 2 |
| `Language/Neural/Memory/records.py` | [ALIZ-D50-06](language-b.md#aliz-d50-06), [ALIZ-D53-04](language-b.md#aliz-d53-04), [ALIZ-D53-05](language-b.md#aliz-d53-05), [ALIZ-D53-08](language-b.md#aliz-d53-08), [ALIZ-D53-10](language-b.md#aliz-d53-10) | Részleges alap: 1, Passzív váz: 4 |
| `Language/Neural/calibration.py` | [ALIZ-D25-03](language-a.md#aliz-d25-03), [ALIZ-D25-15](language-a.md#aliz-d25-15), [ALIZ-D26-08](language-a.md#aliz-d26-08) | Részleges alap: 1, Passzív váz: 2 |
| `Language/Neural/candidate_pipeline.py` | [ALIZ-D42-03](language-b.md#aliz-d42-03), [ALIZ-D43-03](language-b.md#aliz-d43-03), [ALIZ-D49-06](language-b.md#aliz-d49-06), [ALIZ-D50-03](language-b.md#aliz-d50-03), [ALIZ-D52-13](language-b.md#aliz-d52-13), [ALIZ-D53-01](language-b.md#aliz-d53-01), [ALIZ-D53-02](language-b.md#aliz-d53-02), [ALIZ-D53-03](language-b.md#aliz-d53-03), [ALIZ-D53-07](language-b.md#aliz-d53-07), [ALIZ-D53-08](language-b.md#aliz-d53-08), [ALIZ-D53-10](language-b.md#aliz-d53-10), [ALIZ-D55-01](language-b.md#aliz-d55-01), [ALIZ-D55-02](language-b.md#aliz-d55-02), [ALIZ-D55-03](language-b.md#aliz-d55-03), [ALIZ-D55-04](language-b.md#aliz-d55-04), [ALIZ-D55-05](language-b.md#aliz-d55-05), [ALIZ-D55-06](language-b.md#aliz-d55-06), [ALIZ-D55-07](language-b.md#aliz-d55-07), [ALIZ-D55-08](language-b.md#aliz-d55-08), [ALIZ-D55-09](language-b.md#aliz-d55-09), [ALIZ-D55-10](language-b.md#aliz-d55-10), [ALIZ-D58-05](language-b.md#aliz-d58-05), [ALIZ-D58-08](language-b.md#aliz-d58-08), [ALIZ-D58-10](language-b.md#aliz-d58-10) | Hiányzik / nincs igazolt implementáció: 7, Passzív váz: 17 |
| `Language/Neural/dialogue_candidates.py` | [ALIZ-D23-06](language-a.md#aliz-d23-06), [ALIZ-D24-04](language-a.md#aliz-d24-04) | Passzív váz: 2 |
| `Language/Neural/multilingual.py` | [ALIZ-D31-10](language-a.md#aliz-d31-10), [ALIZ-D32-12](language-a.md#aliz-d32-12) | Részleges alap: 1, Passzív váz: 1 |
| `Language/Neural/normalization.py` | [ALIZ-D27-08](language-a.md#aliz-d27-08), [ALIZ-D28-08](language-a.md#aliz-d28-08) | Részleges alap: 1, Passzív váz: 1 |
| `Language/Neural/uncertainty.py` | [ALIZ-D25-06](language-a.md#aliz-d25-06) | Részleges alap: 1 |
| `Language/Runtime` | [ALIZ-D13-04](foundation.md#aliz-d13-04), [ALIZ-D15-02](foundation.md#aliz-d15-02), [ALIZ-D15-07](foundation.md#aliz-d15-07), [ALIZ-D59-01](foundation.md#aliz-d59-01), [ALIZ-D61-01](foundation.md#aliz-d61-01), [ALIZ-D61-04](foundation.md#aliz-d61-04), [ALIZ-D61-11](foundation.md#aliz-d61-11) | Részleges alap: 4, Passzív váz: 3 |
| `Language/Runtime/pipeline.py` | [ALIZ-D22-01](language-a.md#aliz-d22-01), [ALIZ-D33-07](language-a.md#aliz-d33-07) | Passzív váz: 2 |
| `Language/Runtime/resource_adapters` | [ALIZ-D22-05](language-a.md#aliz-d22-05) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Semantics` | [ALIZ-D08-03](architecture.md#aliz-d08-03), [ALIZ-D20-01](foundation.md#aliz-d20-01), [ALIZ-D22-06](language-a.md#aliz-d22-06), [ALIZ-D61-03](foundation.md#aliz-d61-03) | Részleges alap: 1, Passzív váz: 3 |
| `Language/Semantics/Context` | [ALIZ-D33-05](language-a.md#aliz-d33-05), [ALIZ-D59-04](foundation.md#aliz-d59-04), [ALIZ-D61-08](foundation.md#aliz-d61-08) | Passzív váz: 3 |
| `Language/Semantics/Context/context_assembler.py` | [ALIZ-D42-02](language-b.md#aliz-d42-02), [ALIZ-D42-06](language-b.md#aliz-d42-06), [ALIZ-D43-02](language-b.md#aliz-d43-02), [ALIZ-D44-06](language-b.md#aliz-d44-06), [ALIZ-D44-07](language-b.md#aliz-d44-07), [ALIZ-D45-03](language-b.md#aliz-d45-03), [ALIZ-D45-04](language-b.md#aliz-d45-04) | Hiányzik / nincs igazolt implementáció: 4, Részleges alap: 3 |
| `Language/Semantics/Context/sense_resolver.py` | [ALIZ-D41-04](language-b.md#aliz-d41-04), [ALIZ-D42-01](language-b.md#aliz-d42-01), [ALIZ-D42-03](language-b.md#aliz-d42-03), [ALIZ-D42-04](language-b.md#aliz-d42-04), [ALIZ-D42-05](language-b.md#aliz-d42-05), [ALIZ-D42-06](language-b.md#aliz-d42-06), [ALIZ-D42-08](language-b.md#aliz-d42-08), [ALIZ-D42-10](language-b.md#aliz-d42-10), [ALIZ-D43-01](language-b.md#aliz-d43-01), [ALIZ-D43-03](language-b.md#aliz-d43-03), [ALIZ-D43-04](language-b.md#aliz-d43-04), [ALIZ-D43-05](language-b.md#aliz-d43-05), [ALIZ-D43-06](language-b.md#aliz-d43-06), [ALIZ-D43-07](language-b.md#aliz-d43-07), [ALIZ-D52-05](language-b.md#aliz-d52-05), [ALIZ-D55-02](language-b.md#aliz-d55-02), [ALIZ-D57-03](language-b.md#aliz-d57-03) | Hiányzik / nincs igazolt implementáció: 5, Részleges alap: 4, Passzív váz: 8 |
| `Language/Semantics/Inference` | [ALIZ-D33-05](language-a.md#aliz-d33-05) | Passzív váz: 1 |
| `Language/Semantics/Inference/inference_engine.py` | [ALIZ-D46-04](language-b.md#aliz-d46-04), [ALIZ-D47-02](language-b.md#aliz-d47-02), [ALIZ-D48-01](language-b.md#aliz-d48-01), [ALIZ-D48-02](language-b.md#aliz-d48-02), [ALIZ-D48-03](language-b.md#aliz-d48-03), [ALIZ-D48-04](language-b.md#aliz-d48-04), [ALIZ-D48-05](language-b.md#aliz-d48-05), [ALIZ-D48-06](language-b.md#aliz-d48-06), [ALIZ-D48-09](language-b.md#aliz-d48-09), [ALIZ-D49-01](language-b.md#aliz-d49-01), [ALIZ-D49-02](language-b.md#aliz-d49-02), [ALIZ-D49-03](language-b.md#aliz-d49-03), [ALIZ-D49-04](language-b.md#aliz-d49-04), [ALIZ-D49-05](language-b.md#aliz-d49-05), [ALIZ-D49-06](language-b.md#aliz-d49-06), [ALIZ-D49-08](language-b.md#aliz-d49-08), [ALIZ-D49-13](language-b.md#aliz-d49-13), [ALIZ-D52-07](language-b.md#aliz-d52-07) | Hiányzik / nincs igazolt implementáció: 11, Részleges alap: 2, Passzív váz: 5 |
| `Language/Semantics/Intent` | [ALIZ-D01-01](architecture.md#aliz-d01-01), [ALIZ-D17-04](foundation.md#aliz-d17-04), [ALIZ-D19-04](foundation.md#aliz-d19-04), [ALIZ-D21-08](foundation.md#aliz-d21-08), [ALIZ-D33-04](language-a.md#aliz-d33-04) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 3, Passzív váz: 1 |
| `Language/Semantics/Intent/intent_resolver.py` | [ALIZ-D46-01](language-b.md#aliz-d46-01), [ALIZ-D46-02](language-b.md#aliz-d46-02), [ALIZ-D46-03](language-b.md#aliz-d46-03), [ALIZ-D46-04](language-b.md#aliz-d46-04), [ALIZ-D46-05](language-b.md#aliz-d46-05), [ALIZ-D46-06](language-b.md#aliz-d46-06), [ALIZ-D46-07](language-b.md#aliz-d46-07), [ALIZ-D47-01](language-b.md#aliz-d47-01), [ALIZ-D47-02](language-b.md#aliz-d47-02), [ALIZ-D47-03](language-b.md#aliz-d47-03), [ALIZ-D47-04](language-b.md#aliz-d47-04), [ALIZ-D47-05](language-b.md#aliz-d47-05), [ALIZ-D47-06](language-b.md#aliz-d47-06), [ALIZ-D47-07](language-b.md#aliz-d47-07), [ALIZ-D47-10](language-b.md#aliz-d47-10), [ALIZ-D47-11](language-b.md#aliz-d47-11), [ALIZ-D52-07](language-b.md#aliz-d52-07) | Hiányzik / nincs igazolt implementáció: 7, Részleges alap: 9, Passzív váz: 1 |
| `Language/Semantics/Lexical/pipeline.py` | [ALIZ-D40-12](language-a.md#aliz-d40-12) | Passzív váz: 1 |
| `Language/Semantics/Lexical/resource_adapters/thesaurus.py` | [ALIZ-D40-05](language-a.md#aliz-d40-05) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Semantics/Lexical/resource_adapters/wikidata_lexeme.py` | [ALIZ-D40-04](language-a.md#aliz-d40-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Semantics/Lexical/resource_adapters/wordnet.py` | [ALIZ-D40-02](language-a.md#aliz-d40-02) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Semantics/Lexical/sense_lookup.py` | [ALIZ-D40-06](language-a.md#aliz-d40-06) | Passzív váz: 1 |
| `Language/Semantics/Lexical/validator.py` | [ALIZ-D40-06](language-a.md#aliz-d40-06) | Passzív váz: 1 |
| `Language/Semantics/Reference` | [ALIZ-D33-03](language-a.md#aliz-d33-03) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Semantics/Reference/reference_resolver.py` | [ALIZ-D42-05](language-b.md#aliz-d42-05), [ALIZ-D44-01](language-b.md#aliz-d44-01), [ALIZ-D44-02](language-b.md#aliz-d44-02), [ALIZ-D44-04](language-b.md#aliz-d44-04), [ALIZ-D44-05](language-b.md#aliz-d44-05), [ALIZ-D44-06](language-b.md#aliz-d44-06), [ALIZ-D44-07](language-b.md#aliz-d44-07), [ALIZ-D44-08](language-b.md#aliz-d44-08), [ALIZ-D44-09](language-b.md#aliz-d44-09), [ALIZ-D44-10](language-b.md#aliz-d44-10), [ALIZ-D44-12](language-b.md#aliz-d44-12), [ALIZ-D45-01](language-b.md#aliz-d45-01), [ALIZ-D45-02](language-b.md#aliz-d45-02), [ALIZ-D45-03](language-b.md#aliz-d45-03), [ALIZ-D45-04](language-b.md#aliz-d45-04), [ALIZ-D45-05](language-b.md#aliz-d45-05), [ALIZ-D45-06](language-b.md#aliz-d45-06), [ALIZ-D52-06](language-b.md#aliz-d52-06), [ALIZ-D53-06](language-b.md#aliz-d53-06), [ALIZ-D55-02](language-b.md#aliz-d55-02) | Hiányzik / nincs igazolt implementáció: 8, Részleges alap: 9, Passzív váz: 3 |
| `Language/Semantics/meaning_builder.py` | [ALIZ-D43-06](language-b.md#aliz-d43-06), [ALIZ-D44-12](language-b.md#aliz-d44-12), [ALIZ-D56-01](language-b.md#aliz-d56-01), [ALIZ-D56-03](language-b.md#aliz-d56-03), [ALIZ-D56-04](language-b.md#aliz-d56-04), [ALIZ-D56-07](language-b.md#aliz-d56-07), [ALIZ-D56-08](language-b.md#aliz-d56-08), [ALIZ-D56-10](language-b.md#aliz-d56-10), [ALIZ-D57-06](language-b.md#aliz-d57-06), [ALIZ-D57-07](language-b.md#aliz-d57-07), [ALIZ-D57-09](language-b.md#aliz-d57-09), [ALIZ-D58-02](language-b.md#aliz-d58-02), [ALIZ-D58-04](language-b.md#aliz-d58-04), [ALIZ-D58-07](language-b.md#aliz-d58-07) | Hiányzik / nincs igazolt implementáció: 3, Részleges alap: 3, Passzív váz: 8 |
| `Language/Syntax` | [ALIZ-D39-09](language-a.md#aliz-d39-09), [ALIZ-D61-03](foundation.md#aliz-d61-03) | Hiányzik / nincs igazolt implementáció: 1, Passzív váz: 1 |
| `Language/Syntax/clause.py` | [ALIZ-D38-02](language-a.md#aliz-d38-02), [ALIZ-D38-03](language-a.md#aliz-d38-03), [ALIZ-D39-02](language-a.md#aliz-d39-02) | Hiányzik / nincs igazolt implementáció: 3 |
| `Language/Syntax/constructions.py` | [ALIZ-D38-03](language-a.md#aliz-d38-03) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Syntax/contracts.py` | [ALIZ-D38-05](language-a.md#aliz-d38-05) | Passzív váz: 1 |
| `Language/Syntax/ellipsis.py` | [ALIZ-D38-04](language-a.md#aliz-d38-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Syntax/information_structure.py` | [ALIZ-D38-02](language-a.md#aliz-d38-02), [ALIZ-D39-03](language-a.md#aliz-d39-03) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/Syntax/meaning_bridge.py` | [ALIZ-D39-04](language-a.md#aliz-d39-04) | Passzív váz: 1 |
| `Language/Syntax/negation.py` | [ALIZ-D38-04](language-a.md#aliz-d38-04), [ALIZ-D39-03](language-a.md#aliz-d39-03) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/Syntax/pipeline.py` | [ALIZ-D38-05](language-a.md#aliz-d38-05) | Passzív váz: 1 |
| `Language/Syntax/resource_adapters` | [ALIZ-D38-01](language-a.md#aliz-d38-01) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Syntax/role_mapping.py` | [ALIZ-D39-01](language-a.md#aliz-d39-01) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Syntax/ud_mapping.py` | [ALIZ-D39-06](language-a.md#aliz-d39-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/Syntax/validator.py` | [ALIZ-D39-08](language-a.md#aliz-d39-08) | Részleges alap: 1 |
| `Language/UncertaintyRepair` | [ALIZ-D01-09](architecture.md#aliz-d01-09), [ALIZ-D11-02](architecture.md#aliz-d11-02), [ALIZ-D11-03](architecture.md#aliz-d11-03), [ALIZ-D17-07](foundation.md#aliz-d17-07), [ALIZ-D22-09](language-a.md#aliz-d22-09) | Részleges alap: 4, Passzív váz: 1 |
| `Language/UncertaintyRepair/calibration.py` | [ALIZ-D25-02](language-a.md#aliz-d25-02) | Passzív váz: 1 |
| `Language/UncertaintyRepair/clarification.py` | [ALIZ-D25-04](language-a.md#aliz-d25-04), [ALIZ-D25-13](language-a.md#aliz-d25-13), [ALIZ-D26-03](language-a.md#aliz-d26-03) | Részleges alap: 3 |
| `Language/UncertaintyRepair/clarification_need.py` | [ALIZ-D25-12](language-a.md#aliz-d25-12) | Részleges alap: 1 |
| `Language/UncertaintyRepair/contracts.py` | [ALIZ-D25-01](language-a.md#aliz-d25-01), [ALIZ-D26-01](language-a.md#aliz-d26-01), [ALIZ-D26-08](language-a.md#aliz-d26-08) | Részleges alap: 2, Passzív váz: 1 |
| `Language/UncertaintyRepair/correction.py` | [ALIZ-D25-05](language-a.md#aliz-d25-05), [ALIZ-D25-14](language-a.md#aliz-d25-14), [ALIZ-D26-05](language-a.md#aliz-d26-05) | Hiányzik / nincs igazolt implementáció: 3 |
| `Language/UncertaintyRepair/correction_classifier.py` | [ALIZ-D25-04](language-a.md#aliz-d25-04), [ALIZ-D26-04](language-a.md#aliz-d26-04) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 1 |
| `Language/UncertaintyRepair/dependencies.py` | [ALIZ-D25-05](language-a.md#aliz-d25-05), [ALIZ-D26-06](language-a.md#aliz-d26-06) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/UncertaintyRepair/detection.py` | [ALIZ-D25-02](language-a.md#aliz-d25-02) | Passzív váz: 1 |
| `Language/UncertaintyRepair/hu_markers.py` | [ALIZ-D26-09](language-a.md#aliz-d26-09) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/UncertaintyRepair/pipeline.py` | [ALIZ-D25-11](language-a.md#aliz-d25-11), [ALIZ-D25-17](language-a.md#aliz-d25-17), [ALIZ-D26-14](language-a.md#aliz-d26-14) | Részleges alap: 1, Passzív váz: 2 |
| `Language/UncertaintyRepair/repair.py` | [ALIZ-D26-03](language-a.md#aliz-d26-03), [ALIZ-D42-04](language-b.md#aliz-d42-04), [ALIZ-D43-04](language-b.md#aliz-d43-04), [ALIZ-D44-09](language-b.md#aliz-d44-09), [ALIZ-D47-05](language-b.md#aliz-d47-05), [ALIZ-D52-08](language-b.md#aliz-d52-08) | Hiányzik / nincs igazolt implementáció: 3, Részleges alap: 3 |
| `Language/UncertaintyRepair/resource_adapters` | [ALIZ-D25-07](language-a.md#aliz-d25-07), [ALIZ-D26-10](language-a.md#aliz-d26-10) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/UncertaintyRepair/schemas` | [ALIZ-D26-13](language-a.md#aliz-d26-13) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/UncertaintyRepair/speech_bridge.py` | [ALIZ-D30-05](language-a.md#aliz-d30-05) | Részleges alap: 1 |
| `Language/UncertaintyRepair/strategy.py` | [ALIZ-D25-03](language-a.md#aliz-d25-03), [ALIZ-D26-02](language-a.md#aliz-d26-02) | Részleges alap: 2 |
| `Language/UncertaintyRepair/strategy_registry.py` | [ALIZ-D25-09](language-a.md#aliz-d25-09) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/UncertaintyRepair/validator.py` | [ALIZ-D25-15](language-a.md#aliz-d25-15) | Passzív váz: 1 |
| `Language/contracts.py` | [ALIZ-D22-11](language-a.md#aliz-d22-11), [ALIZ-D22-12](language-a.md#aliz-d22-12) | Megvalósított, szűk hatókörben: 2 |
| `Language/domain.py` | [ALIZ-D22-12](language-a.md#aliz-d22-12) | Megvalósított, szűk hatókörben: 1 |
| `Language/tests/competency` | [ALIZ-D22-10](language-a.md#aliz-d22-10) | Passzív váz: 1 |
| `Language/tests/dialogue` | [ALIZ-D23-10](language-a.md#aliz-d23-10), [ALIZ-D24-10](language-a.md#aliz-d24-10) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/tests/dialogue/fixtures` | [ALIZ-D24-08](language-a.md#aliz-d24-08) | Részleges alap: 1 |
| `Language/tests/foundations` | [ALIZ-D33-06](language-a.md#aliz-d33-06) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/tests/foundations/acceptance` | [ALIZ-D33-08](language-a.md#aliz-d33-08) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/tests/integration` | [ALIZ-D22-08](language-a.md#aliz-d22-08) | Részleges alap: 1 |
| `Language/tests/integration/text_voice.py` | [ALIZ-D30-20](language-a.md#aliz-d30-20) | Passzív váz: 1 |
| `Language/tests/integration/uncertainty_core.py` | [ALIZ-D26-14](language-a.md#aliz-d26-14) | Részleges alap: 1 |
| `Language/tests/lexical/acceptance` | [ALIZ-D40-12](language-a.md#aliz-d40-12) | Passzív váz: 1 |
| `Language/tests/lexical/independence.py` | [ALIZ-D40-10](language-a.md#aliz-d40-10) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/tests/metrics/dialogue.py` | [ALIZ-D24-10](language-a.md#aliz-d24-10) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/tests/metrics/multilingual.py` | [ALIZ-D32-10](language-a.md#aliz-d32-10) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/tests/metrics/normalization.py` | [ALIZ-D28-11](language-a.md#aliz-d28-11) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/tests/metrics/speech.py` | [ALIZ-D29-10](language-a.md#aliz-d29-10), [ALIZ-D30-18](language-a.md#aliz-d30-18) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/tests/metrics/uncertainty.py` | [ALIZ-D25-16](language-a.md#aliz-d25-16), [ALIZ-D26-12](language-a.md#aliz-d26-12) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/tests/morphology` | [ALIZ-D34-05](language-a.md#aliz-d34-05), [ALIZ-D35-07](language-a.md#aliz-d35-07) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/tests/morphology/independence.py` | [ALIZ-D35-08](language-a.md#aliz-d35-08) | Passzív váz: 1 |
| `Language/tests/multilingual` | [ALIZ-D31-12](language-a.md#aliz-d31-12) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/tests/multilingual/acceptance` | [ALIZ-D32-13](language-a.md#aliz-d32-13) | Passzív váz: 1 |
| `Language/tests/multilingual/fixtures` | [ALIZ-D32-09](language-a.md#aliz-d32-09) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/tests/multilingual/independence.py` | [ALIZ-D31-10](language-a.md#aliz-d31-10) | Passzív váz: 1 |
| `Language/tests/normalization` | [ALIZ-D27-11](language-a.md#aliz-d27-11), [ALIZ-D28-11](language-a.md#aliz-d28-11) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/tests/normalization/fixtures` | [ALIZ-D28-10](language-a.md#aliz-d28-10) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/tests/pos_and_features` | [ALIZ-D36-05](language-a.md#aliz-d36-05), [ALIZ-D37-12](language-a.md#aliz-d37-12) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/tests/speech` | [ALIZ-D29-10](language-a.md#aliz-d29-10) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/tests/speech/acceptance` | [ALIZ-D29-13](language-a.md#aliz-d29-13), [ALIZ-D30-18](language-a.md#aliz-d30-18) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/tests/speech/fixtures` | [ALIZ-D30-17](language-a.md#aliz-d30-17) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/tests/syntax` | [ALIZ-D38-06](language-a.md#aliz-d38-06), [ALIZ-D39-07](language-a.md#aliz-d39-07) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/tests/syntax/acceptance` | [ALIZ-D39-09](language-a.md#aliz-d39-09) | Hiányzik / nincs igazolt implementáció: 1 |
| `Language/tests/uncertainty_repair` | [ALIZ-D25-10](language-a.md#aliz-d25-10), [ALIZ-D26-12](language-a.md#aliz-d26-12) | Hiányzik / nincs igazolt implementáció: 2 |
| `Language/tests/uncertainty_repair/acceptance` | [ALIZ-D25-17](language-a.md#aliz-d25-17) | Passzív váz: 1 |
| `Language/tests/uncertainty_repair/fixtures` | [ALIZ-D26-11](language-a.md#aliz-d26-11) | Hiányzik / nincs igazolt implementáció: 1 |
| `Learning` | [ALIZ-D02-08](architecture.md#aliz-d02-08), [ALIZ-D06-07](architecture.md#aliz-d06-07), [ALIZ-D13-05](foundation.md#aliz-d13-05), [ALIZ-D65-09](architecture.md#aliz-d65-09), [ALIZ-D65-10](architecture.md#aliz-d65-10), [ALIZ-D65-12](architecture.md#aliz-d65-12) | Részleges alap: 4, Passzív váz: 2 |
| `Learning/Audit` | [ALIZ-D02-04](architecture.md#aliz-d02-04) | Hiányzik / nincs igazolt implementáció: 1 |
| `Learning/Competency` | [ALIZ-D18-02](foundation.md#aliz-d18-02), [ALIZ-D18-11](foundation.md#aliz-d18-11), [ALIZ-D20-09](foundation.md#aliz-d20-09), [ALIZ-D21-06](foundation.md#aliz-d21-06), [ALIZ-D21-07](foundation.md#aliz-d21-07), [ALIZ-D21-09](foundation.md#aliz-d21-09) | Részleges alap: 6 |
| `Learning/Consolidation` | [ALIZ-D20-04](foundation.md#aliz-d20-04), [ALIZ-D63-12](foundation.md#aliz-d63-12) | Részleges alap: 2 |
| `Learning/Correction` | [ALIZ-D20-06](foundation.md#aliz-d20-06) | Részleges alap: 1 |
| `Learning/Curriculum` | [ALIZ-D01-02](architecture.md#aliz-d01-02), [ALIZ-D08-08](architecture.md#aliz-d08-08), [ALIZ-D21-04](foundation.md#aliz-d21-04), [ALIZ-D21-05](foundation.md#aliz-d21-05), [ALIZ-D59-03](foundation.md#aliz-d59-03), [ALIZ-D59-10](foundation.md#aliz-d59-10) | Részleges alap: 4, Passzív váz: 2 |
| `Learning/Curriculum/00` | [ALIZ-D21-02](foundation.md#aliz-d21-02) | Részleges alap: 1 |
| `Learning/Curriculum/02` | [ALIZ-D59-06](foundation.md#aliz-d59-06) | Részleges alap: 1 |
| `Learning/Curriculum/03` | [ALIZ-D59-07](foundation.md#aliz-d59-07) | Részleges alap: 1 |
| `Learning/Curriculum/04` | [ALIZ-D59-08](foundation.md#aliz-d59-08) | Részleges alap: 1 |
| `Learning/Curriculum/05` | [ALIZ-D59-09](foundation.md#aliz-d59-09) | Részleges alap: 1 |
| `Learning/Curriculum/06` | [ALIZ-D59-12](foundation.md#aliz-d59-12) | Hiányzik / nincs igazolt implementáció: 1 |
| `Learning/Curriculum/07` | [ALIZ-D59-13](foundation.md#aliz-d59-13) | Részleges alap: 1 |
| `Learning/Curriculum/08` | [ALIZ-D59-14](foundation.md#aliz-d59-14) | Hiányzik / nincs igazolt implementáció: 1 |
| `Learning/Curriculum/09` | [ALIZ-D59-15](foundation.md#aliz-d59-15) | Hiányzik / nincs igazolt implementáció: 1 |
| `Learning/Curriculum/10` | [ALIZ-D59-16](foundation.md#aliz-d59-16) | Hiányzik / nincs igazolt implementáció: 1 |
| `Learning/Curriculum/11` | [ALIZ-D59-17](foundation.md#aliz-d59-17) | Hiányzik / nincs igazolt implementáció: 1 |
| `Learning/Curriculum/12` | [ALIZ-D59-18](foundation.md#aliz-d59-18) | Részleges alap: 1 |
| `Learning/Curriculum/13` | [ALIZ-D59-19](foundation.md#aliz-d59-19) | Hiányzik / nincs igazolt implementáció: 1 |
| `Learning/Curriculum/14` | [ALIZ-D59-20](foundation.md#aliz-d59-20) | Hiányzik / nincs igazolt implementáció: 1 |
| `Learning/Curriculum/15` | [ALIZ-D59-21](foundation.md#aliz-d59-21) | Részleges alap: 1 |
| `Learning/Curriculum/16` | [ALIZ-D59-22](foundation.md#aliz-d59-22) | Részleges alap: 1 |
| `Learning/Curriculum/17` | [ALIZ-D59-23](foundation.md#aliz-d59-23) | Hiányzik / nincs igazolt implementáció: 1 |
| `Learning/Curriculum/18` | [ALIZ-D59-24](foundation.md#aliz-d59-24) | Részleges alap: 1 |
| `Learning/Evaluation` | [ALIZ-D63-01](foundation.md#aliz-d63-01), [ALIZ-D63-17](foundation.md#aliz-d63-17) | Részleges alap: 2 |
| `Learning/Exams` | [ALIZ-D02-07](architecture.md#aliz-d02-07), [ALIZ-D06-05](architecture.md#aliz-d06-05), [ALIZ-D07-12](architecture.md#aliz-d07-12), [ALIZ-D08-08](architecture.md#aliz-d08-08), [ALIZ-D65-27](architecture.md#aliz-d65-27) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 3, Passzív váz: 1 |
| `Learning/HumanTeaching` | [ALIZ-D17-03](foundation.md#aliz-d17-03), [ALIZ-D17-08](foundation.md#aliz-d17-08), [ALIZ-D61-06](foundation.md#aliz-d61-06), [ALIZ-D63-11](foundation.md#aliz-d63-11) | Részleges alap: 4 |
| `Learning/Ingestion` | [ALIZ-D14-05](foundation.md#aliz-d14-05), [ALIZ-D20-01](foundation.md#aliz-d20-01), [ALIZ-D21-04](foundation.md#aliz-d21-04), [ALIZ-D59-08](foundation.md#aliz-d59-08), [ALIZ-D63-06](foundation.md#aliz-d63-06) | Részleges alap: 5 |
| `Learning/IntakeVault` | [ALIZ-D63-09](foundation.md#aliz-d63-09) | Részleges alap: 1 |
| `Learning/KnowledgeGate` | [ALIZ-D63-14](foundation.md#aliz-d63-14) | Részleges alap: 1 |
| `Learning/Lifecycle` | [ALIZ-D07-09](architecture.md#aliz-d07-09), [ALIZ-D08-06](architecture.md#aliz-d08-06), [ALIZ-D12-20](architecture.md#aliz-d12-20), [ALIZ-D20-08](foundation.md#aliz-d20-08) | Részleges alap: 4 |
| `Learning/Lineage` | [ALIZ-D20-02](foundation.md#aliz-d20-02), [ALIZ-D63-10](foundation.md#aliz-d63-10) | Részleges alap: 2 |
| `Learning/Policy` | [ALIZ-D20-10](foundation.md#aliz-d20-10), [ALIZ-D20-12](foundation.md#aliz-d20-12) | Részleges alap: 2 |
| `Learning/Readiness` | [ALIZ-D63-19](foundation.md#aliz-d63-19) | Passzív váz: 1 |
| `Learning/Resources` | [ALIZ-D59-02](foundation.md#aliz-d59-02), [ALIZ-D59-11](foundation.md#aliz-d59-11), [ALIZ-D60-08](foundation.md#aliz-d60-08), [ALIZ-D62-14](foundation.md#aliz-d62-14), [ALIZ-D63-09](foundation.md#aliz-d63-09), [ALIZ-D63-20](foundation.md#aliz-d63-20) | Hiányzik / nincs igazolt implementáció: 2, Részleges alap: 3, Passzív váz: 1 |
| `Learning/Review` | [ALIZ-D02-03](architecture.md#aliz-d02-03), [ALIZ-D08-05](architecture.md#aliz-d08-05) | Részleges alap: 2 |
| `Learning/Teaching` | [ALIZ-D02-01](architecture.md#aliz-d02-01), [ALIZ-D02-02](architecture.md#aliz-d02-02), [ALIZ-D08-02](architecture.md#aliz-d08-02), [ALIZ-D08-04](architecture.md#aliz-d08-04) | Részleges alap: 4 |
| `Learning/TrainingExamples` | [ALIZ-D60-05](foundation.md#aliz-d60-05), [ALIZ-D60-10](foundation.md#aliz-d60-10) | Részleges alap: 1, Passzív váz: 1 |
| `Learning/Validation` | [ALIZ-D02-05](architecture.md#aliz-d02-05) | Részleges alap: 1 |
| `Learning/Verification` | [ALIZ-D20-07](foundation.md#aliz-d20-07), [ALIZ-D61-04](foundation.md#aliz-d61-04) | Részleges alap: 2 |
| `Memory` | [ALIZ-D06-07](architecture.md#aliz-d06-07), [ALIZ-D08-07](architecture.md#aliz-d08-07), [ALIZ-D09-12](architecture.md#aliz-d09-12), [ALIZ-D12-05](architecture.md#aliz-d12-05), [ALIZ-D12-19](architecture.md#aliz-d12-19), [ALIZ-D13-05](foundation.md#aliz-d13-05), [ALIZ-D65-02](architecture.md#aliz-d65-02), [ALIZ-D65-08](architecture.md#aliz-d65-08) | Részleges alap: 8 |
| `Memory/Autobiographical` | [ALIZ-D12-22](architecture.md#aliz-d12-22), [ALIZ-D16-04](foundation.md#aliz-d16-04), [ALIZ-D16-10](foundation.md#aliz-d16-10), [ALIZ-D16-11](foundation.md#aliz-d16-11) | Részleges alap: 4 |
| `Memory/Consolidation` | [ALIZ-D12-21](architecture.md#aliz-d12-21) | Részleges alap: 1 |
| `Memory/Continuity` | [ALIZ-D13-02](foundation.md#aliz-d13-02), [ALIZ-D15-08](foundation.md#aliz-d15-08) | Részleges alap: 2 |
| `Memory/Contracts` | [ALIZ-D20-03](foundation.md#aliz-d20-03) | Részleges alap: 1 |
| `Memory/Episodic` | [ALIZ-D12-04](architecture.md#aliz-d12-04) | Részleges alap: 1 |
| `Memory/Forgetting` | [ALIZ-D20-11](foundation.md#aliz-d20-11), [ALIZ-D63-10](foundation.md#aliz-d63-10) | Részleges alap: 2 |
| `Memory/Patterns` | [ALIZ-D20-04](foundation.md#aliz-d20-04) | Részleges alap: 1 |
| `Memory/Personal` | [ALIZ-D06-04](architecture.md#aliz-d06-04), [ALIZ-D14-04](foundation.md#aliz-d14-04), [ALIZ-D16-03](foundation.md#aliz-d16-03), [ALIZ-D17-03](foundation.md#aliz-d17-03), [ALIZ-D21-03](foundation.md#aliz-d21-03) | Részleges alap: 4, Passzív váz: 1 |
| `Memory/Privacy` | [ALIZ-D16-05](foundation.md#aliz-d16-05) | Részleges alap: 1 |
| `Memory/Project` | [ALIZ-D14-04](foundation.md#aliz-d14-04) | Passzív váz: 1 |
| `Memory/Relationships` | [ALIZ-D06-04](architecture.md#aliz-d06-04), [ALIZ-D12-23](architecture.md#aliz-d12-23) | Részleges alap: 2 |
| `Memory/Retrieval` | [ALIZ-D14-04](foundation.md#aliz-d14-04), [ALIZ-D63-03](foundation.md#aliz-d63-03) | Részleges alap: 1, Passzív váz: 1 |
| `Memory/Sharing` | [ALIZ-D13-07](foundation.md#aliz-d13-07), [ALIZ-D17-09](foundation.md#aliz-d17-09) | Részleges alap: 1, Passzív váz: 1 |
| `Neural` | [ALIZ-D01-02](architecture.md#aliz-d01-02) | Passzív váz: 1 |
| `Neural/Backends` | [ALIZ-D60-01](foundation.md#aliz-d60-01), [ALIZ-D60-03](foundation.md#aliz-d60-03) | Passzív váz: 2 |
| `Neural/Packaging` | [ALIZ-D60-03](foundation.md#aliz-d60-03), [ALIZ-D63-20](foundation.md#aliz-d63-20) | Hiányzik / nincs igazolt implementáció: 1, Passzív váz: 1 |
| `Neural/Packaging/Manifest` | [ALIZ-D60-08](foundation.md#aliz-d60-08) | Hiányzik / nincs igazolt implementáció: 1 |
| `Neural/Packaging/ModelPackage` | [ALIZ-D60-07](foundation.md#aliz-d60-07) | Hiányzik / nincs igazolt implementáció: 1 |
| `Neural/Runtime` | [ALIZ-D60-01](foundation.md#aliz-d60-01), [ALIZ-D60-04](foundation.md#aliz-d60-04), [ALIZ-D60-05](foundation.md#aliz-d60-05), [ALIZ-D65-09](architecture.md#aliz-d65-09) | Részleges alap: 1, Passzív váz: 3 |
| `Neural/Runtime/Contracts` | [ALIZ-D60-02](foundation.md#aliz-d60-02) | Passzív váz: 1 |
| `Neural/Runtime/Selector` | [ALIZ-D60-06](foundation.md#aliz-d60-06) | Passzív váz: 1 |
| `Neural/Training` | [ALIZ-D60-04](foundation.md#aliz-d60-04), [ALIZ-D60-10](foundation.md#aliz-d60-10) | Passzív váz: 2 |
| `Platform` | [ALIZ-D03-04](architecture.md#aliz-d03-04), [ALIZ-D09-04](architecture.md#aliz-d09-04), [ALIZ-D15-04](foundation.md#aliz-d15-04), [ALIZ-D60-06](foundation.md#aliz-d60-06), [ALIZ-D65-13](architecture.md#aliz-d65-13) | Részleges alap: 3, Passzív váz: 2 |
| `Presentation` | [ALIZ-D09-05](architecture.md#aliz-d09-05) | Passzív váz: 1 |
| `Presentation/LivingMind` | [ALIZ-D09-10](architecture.md#aliz-d09-10) | Részleges alap: 1 |
| `Presentation/PublicContent` | [ALIZ-D66-01](architecture.md#aliz-d66-01), [ALIZ-D66-02](architecture.md#aliz-d66-02), [ALIZ-D66-03](architecture.md#aliz-d66-03), [ALIZ-D66-04](architecture.md#aliz-d66-04), [ALIZ-D66-05](architecture.md#aliz-d66-05) | Hiányzik / nincs igazolt implementáció: 4, Részleges alap: 1 |
| `Recovery` | [ALIZ-D01-10](architecture.md#aliz-d01-10), [ALIZ-D09-12](architecture.md#aliz-d09-12) | Részleges alap: 2 |
| `Security` | [ALIZ-D65-22](architecture.md#aliz-d65-22) | Passzív váz: 1 |
| `Security/Audit` | [ALIZ-D01-10](architecture.md#aliz-d01-10), [ALIZ-D03-04](architecture.md#aliz-d03-04), [ALIZ-D04-03](architecture.md#aliz-d04-03) | Részleges alap: 3 |
| `Security/ConstitutionGuard` | [ALIZ-D17-01](foundation.md#aliz-d17-01), [ALIZ-D18-01](foundation.md#aliz-d18-01), [ALIZ-D18-09](foundation.md#aliz-d18-09), [ALIZ-D18-12](foundation.md#aliz-d18-12), [ALIZ-D63-05](foundation.md#aliz-d63-05), [ALIZ-D63-07](foundation.md#aliz-d63-07), [ALIZ-D65-04](architecture.md#aliz-d65-04) | Részleges alap: 7 |
| `Security/ConstitutionGuard/Update` | [ALIZ-D18-10](foundation.md#aliz-d18-10) | Részleges alap: 1 |
| `Security/GuardDog` | [ALIZ-D01-06](architecture.md#aliz-d01-06), [ALIZ-D01-08](architecture.md#aliz-d01-08), [ALIZ-D03-06](architecture.md#aliz-d03-06), [ALIZ-D65-05](architecture.md#aliz-d65-05) | Hiányzik / nincs igazolt implementáció: 2, Részleges alap: 2 |
| `Security/Isolation` | [ALIZ-D63-04](foundation.md#aliz-d63-04) | Részleges alap: 1 |
| `Security/PublisherTrust` | [ALIZ-D62-05](foundation.md#aliz-d62-05), [ALIZ-D62-09](foundation.md#aliz-d62-09), [ALIZ-D62-12](foundation.md#aliz-d62-12) | Hiányzik / nincs igazolt implementáció: 1, Részleges alap: 2 |
| `Security/Voice` | [ALIZ-D11-01](architecture.md#aliz-d11-01), [ALIZ-D11-05](architecture.md#aliz-d11-05) | Részleges alap: 2 |
| `Tasks/Automation` | [ALIZ-D65-12](architecture.md#aliz-d65-12) | Passzív váz: 1 |
| `Tasks/ExecutionJournal` | [ALIZ-D63-16](foundation.md#aliz-d63-16) | Részleges alap: 1 |
| `Tasks/ExecutionLifecycle` | [ALIZ-D63-15](foundation.md#aliz-d63-15) | Részleges alap: 1 |
| `Tasks/Recovery` | [ALIZ-D63-16](foundation.md#aliz-d63-16) | Részleges alap: 1 |
| `Tests/Calibration` | [ALIZ-D63-13](foundation.md#aliz-d63-13) | Részleges alap: 1 |
| `Tests/Curriculum/00` | [ALIZ-D20-09](foundation.md#aliz-d20-09), [ALIZ-D21-06](foundation.md#aliz-d21-06), [ALIZ-D21-07](foundation.md#aliz-d21-07), [ALIZ-D21-08](foundation.md#aliz-d21-08) | Részleges alap: 4 |
| `Tests/Curriculum/06` | [ALIZ-D59-12](foundation.md#aliz-d59-12) | Hiányzik / nincs igazolt implementáció: 1 |
| `Tests/Curriculum/07` | [ALIZ-D59-13](foundation.md#aliz-d59-13) | Részleges alap: 1 |
| `Tests/Curriculum/08` | [ALIZ-D59-14](foundation.md#aliz-d59-14) | Hiányzik / nincs igazolt implementáció: 1 |
| `Tests/Curriculum/09` | [ALIZ-D59-15](foundation.md#aliz-d59-15) | Hiányzik / nincs igazolt implementáció: 1 |
| `Tests/Curriculum/10` | [ALIZ-D59-16](foundation.md#aliz-d59-16) | Hiányzik / nincs igazolt implementáció: 1 |
| `Tests/Curriculum/11` | [ALIZ-D59-17](foundation.md#aliz-d59-17) | Hiányzik / nincs igazolt implementáció: 1 |
| `Tests/Curriculum/12` | [ALIZ-D59-18](foundation.md#aliz-d59-18) | Részleges alap: 1 |
| `Tests/Curriculum/13` | [ALIZ-D59-19](foundation.md#aliz-d59-19) | Hiányzik / nincs igazolt implementáció: 1 |
| `Tests/Curriculum/14` | [ALIZ-D59-20](foundation.md#aliz-d59-20) | Hiányzik / nincs igazolt implementáció: 1 |
| `Tests/Curriculum/15` | [ALIZ-D59-21](foundation.md#aliz-d59-21) | Részleges alap: 1 |
| `Tests/Curriculum/16` | [ALIZ-D59-22](foundation.md#aliz-d59-22) | Részleges alap: 1 |
| `Tests/Curriculum/17` | [ALIZ-D59-23](foundation.md#aliz-d59-23) | Hiányzik / nincs igazolt implementáció: 1 |
| `Tests/Curriculum/18` | [ALIZ-D59-24](foundation.md#aliz-d59-24) | Részleges alap: 1 |
| `Tests/Language/01_X` | [ALIZ-D59-05](foundation.md#aliz-d59-05) | Passzív váz: 1 |
| `Tests/Language/competency_package.py` | [ALIZ-D41-10](language-b.md#aliz-d41-10), [ALIZ-D41-11](language-b.md#aliz-d41-11), [ALIZ-D42-07](language-b.md#aliz-d42-07), [ALIZ-D42-09](language-b.md#aliz-d42-09), [ALIZ-D43-09](language-b.md#aliz-d43-09), [ALIZ-D43-10](language-b.md#aliz-d43-10), [ALIZ-D44-11](language-b.md#aliz-d44-11), [ALIZ-D45-07](language-b.md#aliz-d45-07), [ALIZ-D45-10](language-b.md#aliz-d45-10), [ALIZ-D46-09](language-b.md#aliz-d46-09), [ALIZ-D47-08](language-b.md#aliz-d47-08), [ALIZ-D47-12](language-b.md#aliz-d47-12), [ALIZ-D49-09](language-b.md#aliz-d49-09), [ALIZ-D49-12](language-b.md#aliz-d49-12), [ALIZ-D49-13](language-b.md#aliz-d49-13), [ALIZ-D50-08](language-b.md#aliz-d50-08), [ALIZ-D51-01](language-b.md#aliz-d51-01), [ALIZ-D51-02](language-b.md#aliz-d51-02), [ALIZ-D51-03](language-b.md#aliz-d51-03), [ALIZ-D51-04](language-b.md#aliz-d51-04), [ALIZ-D51-05](language-b.md#aliz-d51-05), [ALIZ-D51-06](language-b.md#aliz-d51-06), [ALIZ-D51-07](language-b.md#aliz-d51-07), [ALIZ-D51-08](language-b.md#aliz-d51-08), [ALIZ-D51-09](language-b.md#aliz-d51-09), [ALIZ-D51-10](language-b.md#aliz-d51-10), [ALIZ-D51-11](language-b.md#aliz-d51-11), [ALIZ-D51-12](language-b.md#aliz-d51-12), [ALIZ-D51-13](language-b.md#aliz-d51-13), [ALIZ-D51-14](language-b.md#aliz-d51-14), [ALIZ-D51-15](language-b.md#aliz-d51-15), [ALIZ-D51-16](language-b.md#aliz-d51-16), [ALIZ-D51-17](language-b.md#aliz-d51-17), [ALIZ-D51-18](language-b.md#aliz-d51-18), [ALIZ-D51-19](language-b.md#aliz-d51-19), [ALIZ-D52-01](language-b.md#aliz-d52-01), [ALIZ-D52-02](language-b.md#aliz-d52-02), [ALIZ-D52-03](language-b.md#aliz-d52-03), [ALIZ-D52-04](language-b.md#aliz-d52-04), [ALIZ-D52-05](language-b.md#aliz-d52-05), [ALIZ-D52-06](language-b.md#aliz-d52-06), [ALIZ-D52-07](language-b.md#aliz-d52-07), [ALIZ-D52-08](language-b.md#aliz-d52-08), [ALIZ-D52-09](language-b.md#aliz-d52-09), [ALIZ-D52-10](language-b.md#aliz-d52-10), [ALIZ-D52-11](language-b.md#aliz-d52-11), [ALIZ-D52-12](language-b.md#aliz-d52-12), [ALIZ-D52-13](language-b.md#aliz-d52-13), [ALIZ-D52-14](language-b.md#aliz-d52-14), [ALIZ-D52-15](language-b.md#aliz-d52-15), [ALIZ-D52-16](language-b.md#aliz-d52-16), [ALIZ-D52-17](language-b.md#aliz-d52-17), [ALIZ-D52-18](language-b.md#aliz-d52-18), [ALIZ-D52-19](language-b.md#aliz-d52-19), [ALIZ-D52-20](language-b.md#aliz-d52-20), [ALIZ-D52-21](language-b.md#aliz-d52-21), [ALIZ-D52-22](language-b.md#aliz-d52-22), [ALIZ-D52-23](language-b.md#aliz-d52-23), [ALIZ-D52-24](language-b.md#aliz-d52-24), [ALIZ-D52-25](language-b.md#aliz-d52-25), [ALIZ-D52-26](language-b.md#aliz-d52-26), [ALIZ-D52-27](language-b.md#aliz-d52-27), [ALIZ-D53-10](language-b.md#aliz-d53-10), [ALIZ-D54-10](language-b.md#aliz-d54-10), [ALIZ-D55-04](language-b.md#aliz-d55-04), [ALIZ-D55-05](language-b.md#aliz-d55-05), [ALIZ-D55-08](language-b.md#aliz-d55-08), [ALIZ-D55-09](language-b.md#aliz-d55-09), [ALIZ-D56-08](language-b.md#aliz-d56-08), [ALIZ-D57-10](language-b.md#aliz-d57-10), [ALIZ-D58-05](language-b.md#aliz-d58-05), [ALIZ-D58-06](language-b.md#aliz-d58-06), [ALIZ-D58-09](language-b.md#aliz-d58-09) | Hiányzik / nincs igazolt implementáció: 52, Részleges alap: 10, Passzív váz: 11 |
| `Tests/Neural/Conformance` | [ALIZ-D60-09](foundation.md#aliz-d60-09) | Passzív váz: 1 |
| `Tests/Reliability` | [ALIZ-D63-01](foundation.md#aliz-d63-01), [ALIZ-D63-17](foundation.md#aliz-d63-17) | Részleges alap: 2 |
| `Tests/Reliability/Faults` | [ALIZ-D63-02](foundation.md#aliz-d63-02) | Részleges alap: 1 |
| `Tests/Reliability/Pilot` | [ALIZ-D63-19](foundation.md#aliz-d63-19) | Passzív váz: 1 |
