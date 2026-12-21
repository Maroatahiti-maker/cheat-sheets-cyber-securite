# Secure Application Development Cheat Sheet

## Introduction

This cheat sheet helps developers identify security concerns that apply to their application architecture and find actionable guidance in OWASP Cheat Sheets.

Modern application development requires embedding security across the entire software development lifecycle. The [OWASP Top 10:2025](https://owasp.org/Top10/2025/) provides an essential awareness document highlighting the most critical application security risks, while frameworks such as the [NIST Secure Software Development Framework (SSDF)](https://csrc.nist.gov/pubs/sp/800/218/final) outline secure development practices. Each of the following sections addresses a core architectural domain, outlines when and why that domain matters, provides a light mapping to relevant [OWASP Top 10:2025](https://owasp.org/Top10/2025/) categories, and points to the relevant specialized cheat sheets.

## 1. Identity, Authentication, and Access Control

Identity, authentication, and access control establish who is interacting with an application—whether a human user or an automated service—and enforce what actions that subject is permitted to perform. **Authentication** verifies who an entity is by validating credentials, authenticators, or cryptographic assertions. **Authorization** determines what that authenticated identity is permitted to access or execute. Both controls are necessary because verifying an identity alone does not establish permission to perform any given operation. Inadequate controls allow attackers to impersonate legitimate entities, hijack active sessions, bypass tenant boundaries, or execute unauthorized actions.

**OWASP Top 10 Mapping:**

- [A01:2025 – Broken Access Control](https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/)
- [A07:2025 – Authentication Failures](https://owasp.org/Top10/2025/A07_2025-Authentication_Failures/)

**Relevant OWASP Cheat Sheets:**

- **User Authentication and Credentials:**
    - [Authentication Cheat Sheet](../authentication-session/authentication.md): General authentication controls, password policies, and credential verification.
    - [Password Storage Cheat Sheet](../cryptography-secrets/password-storage.md): Work-factor password hashing algorithms (Argon2id, bcrypt, scrypt) and storage hygiene.
    - [Multifactor Authentication Cheat Sheet](../authentication-session/multifactor-authentication.md): Multi-factor authentication (MFA) design and factor verification.
    - [Passkey Security Cheat Sheet](../authentication-session/passkey-security.md): Phishing-resistant passwordless authentication with WebAuthn and FIDO2.
    - [Forgot Password Cheat Sheet](../authentication-session/forgot-password.md): Secure account recovery and credential reset flows.
- **Session Management:**
    - [Session Management Cheat Sheet](../authentication-session/session-management.md): Session lifecycle, cookie security attributes, timeouts, and termination.
    - [JSON Web Token Cheat Sheet](../authentication-session/json-web-token.md): Cryptographic verification and claims handling for token-based sessions.
- **Authorization and Access Control:**
    - [Authorization Cheat Sheet](../authorization-access-control/authorization.md): Principles of least privilege, default-deny authorization, and access enforcement.
    - [Transaction Authorization Cheat Sheet](../authentication-session/transaction-authorization.md): Contextual step-up authorization and re-authentication for high-impact operations.
- **Service Identities and Trust Boundaries:**
    - [Workload Identity Federation Cheat Sheet](../cloud-containers/workload-identity-federation.md): Machine identity federation without long-lived static credentials.
    - [Identity Propagation Patterns Cheat Sheet](../authorization-access-control/identity-propagation-patterns.md): Propagating verified user context and calling service identity across microservices.

## 2. Input Handling and Injection Prevention

Input handling and injection defense govern how an application receives, inspects, processes, and displays data from untrusted sources. Untrusted input is not limited to direct user submissions; it encompasses data arriving from external services, incoming emails, third-party APIs, webhooks, uploaded files, database feeds, and message queues. When applications process untrusted data without validation, parameterization, or context-aware encoding, attackers can manipulate query interpreters, execute unauthorized commands, or run malicious scripts in client contexts.

**OWASP Top 10 Mapping:**

- [A05:2025 – Injection](https://owasp.org/Top10/2025/A05_2025-Injection/)

**Relevant OWASP Cheat Sheets:**

- **Input Validation:**
    - [Input Validation Cheat Sheet](../injection-validation/input-validation.md): Allow-list validation strategies, syntactic checks, and semantic verification.
- **Query Parameterization and Database Injections:**
    - [Query Parameterization Cheat Sheet](../injection-validation/query-parameterization.md): Prepared statements and parameterization to separate SQL code from untrusted data.
    - [SQL Injection Prevention Cheat Sheet](../injection-validation/sql-injection-prevention.md): Defense-in-depth against SQL injection across relational database interfaces.
- **Output Encoding and Cross-Site Scripting (XSS):**
    - [Cross Site Scripting Prevention Cheat Sheet](../xss-client-side/cross-site-scripting-prevention.md): Context-aware output encoding to prevent reflected and stored XSS.
    - [DOM based XSS Prevention Cheat Sheet](../xss-client-side/dom-based-xss-prevention.md): Safe client-side JavaScript execution, sink defense, and DOM manipulation.
- **Files, Payloads, and System Commands:**
    - [File Upload Cheat Sheet](../injection-validation/file-upload.md): File type validation, storage isolation, and safe handling of uploaded files.
    - [XML External Entity Prevention Cheat Sheet](../injection-validation/xml-external-entity-prevention.md): Disabling external entity resolution and DTD processing in XML parsers.
    - [OS Command Injection Defense Cheat Sheet](../injection-validation/os-command-injection-defense.md): Safe argument handling and avoiding direct shell execution.
    - [Deserialization Cheat Sheet](../injection-validation/deserialization.md): Safe object serialization and preventing arbitrary code execution during deserialization.
    - [Webhook Security Cheat Sheet](../api-services/webhook-security.md): Verifying authenticity and payload integrity for incoming webhooks.

## 3. Cryptography and Sensitive Data Protection

Cryptography and sensitive data protection preserve the confidentiality and integrity of information across different operational states:

- **Protection in Transit**: Safeguards data flowing across networks against eavesdropping and tampering. Modern [Transport Layer Security (TLS)](../network-transport/transport-layer-security.md) is the baseline expectation for all network communications—including standard application traffic and internal service calls—regardless of whether traditionally sensitive data is present.
- **Protection at Rest**: Safeguards information stored persistently in databases, object stores, files, and backups using robust encryption algorithms and secure key handling, as detailed in the [Cryptographic Storage Cheat Sheet](../cryptography-secrets/cryptographic-storage.md).
- **End-to-End Protection**: Secures data from the originating endpoint to the ultimate destination so that intermediate systems, service providers, or infrastructure operators cannot access the plaintext. This control is necessary when intermediate transport hops cannot be fully trusted.

These controls serve distinct purposes and are not interchangeable; TLS protects data while moving across the wire, but does not protect stored records or untrusted intermediaries. Prioritize establishing TLS across all communication boundaries first, apply at-rest encryption to sensitive assets and backups, and implement end-to-end encryption with sound [Key Management](../cryptography-secrets/key-management.md) when the architecture requires that intermediaries cannot read the plaintext.

**OWASP Top 10 Mapping:**

- [A04:2025 – Cryptographic Failures](https://owasp.org/Top10/2025/A04_2025-Cryptographic_Failures/)

**Relevant OWASP Cheat Sheets:**

- **Transport Layer Security:**
    - [Transport Layer Security Cheat Sheet](../network-transport/transport-layer-security.md): Modern TLS protocol configuration, certificate validation, and secure channel setup.
    - [HTTP Strict Transport Security Cheat Sheet](../web-headers-browser/http-strict-transport-security.md): Enforcing encrypted HTTPS connections and preventing downgrade attacks.
    - [Pinning Cheat Sheet](../cryptography-secrets/pinning.md): Certificate and public key pinning for native applications and controlled endpoints.
- **Data at Rest and Privacy:**
    - [Cryptographic Storage Cheat Sheet](../cryptography-secrets/cryptographic-storage.md): Selecting vetted algorithms, encryption modes, and initialization vectors for data at rest.
    - [User Privacy Protection Cheat Sheet](../privacy/user-privacy-protection.md): Data minimization and privacy controls for personal data throughout its lifecycle.
- **Secrets and Key Management:**
    - [Secrets Management Cheat Sheet](../cryptography-secrets/secrets-management.md): Safeguarding application credentials, API keys, vault integration, and rotation practices.
    - [Key Management Cheat Sheet](../cryptography-secrets/key-management.md): Cryptographic key lifecycle management, including generation, storage, rotation, and destruction.

## 4. Application Architecture and Communication Boundaries

Application architecture and communication boundaries define how services interact with one another, how trust is partitioned, and how unexpected conditions are handled. These controls matter whenever applications expose APIs, communicate across network boundaries, integrate with third-party systems, or run behind reverse proxies. Without secure architecture defaults and explicit boundary defenses, applications are susceptible to request forgery, unintended exposure of internal topologies, and information disclosure through diagnostic messages.

**OWASP Top 10 Mapping:**

- [A01:2025 – Broken Access Control](https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/)
- [A02:2025 – Security Misconfiguration](https://owasp.org/Top10/2025/A02_2025-Security_Misconfiguration/)
- [A06:2025 – Insecure Design](https://owasp.org/Top10/2025/A06_2025-Insecure_Design/)
- [A10:2025 – Mishandling of Exceptional Conditions](https://owasp.org/Top10/2025/A10_2025-Mishandling_of_Exceptional_Conditions/)

**Relevant OWASP Cheat Sheets:**

- **Outbound Request Protection:**
    - [Server Side Request Forgery Prevention Cheat Sheet](../injection-validation/server-side-request-forgery-prevention.md): Destination host validation and network egress controls to prevent SSRF.
- **API and Service Architecture:**
    - [REST Security Cheat Sheet](../api-services/rest-security.md): Endpoint authorization, HTTP method restrictions, and input constraints for REST APIs.
    - [GraphQL Cheat Sheet](../api-services/graphql.md): Defending GraphQL APIs against query depth attacks, introspection exposure, and batch abuse.
    - [Microservices Security Cheat Sheet](../api-services/microservices-security.md): Security perimeter enforcement and service-to-service trust models.
    - [Zero Trust Architecture Cheat Sheet](../cloud-containers/zero-trust-architecture.md): Microsegmentation, least privilege, and continuous explicit verification.
- **Secure Defaults, Browser Defense, and Error Handling:**
    - [HTTP Headers Cheat Sheet](../web-headers-browser/http-headers.md): Hardening browser clients through defensive HTTP response headers.
    - [Content Security Policy Cheat Sheet](../web-headers-browser/content-security-policy.md): Restricting script sources, resource loading, and frame ancestry.
    - [Cross-Site Request Forgery Prevention Cheat Sheet](../web-headers-browser/cross-site-request-forgery-prevention.md): Mitigating cross-site request forgery with anti-CSRF tokens and SameSite cookies as defense in depth.
    - [Error Handling Cheat Sheet](../logging-error-dos/error-handling.md): Fail-safe error processing and preventing sensitive information disclosure in stack traces.

## 5. Dependencies, Deployment, and Security Operations

Dependencies, deployment, and security operations protect software throughout its build pipeline, execution environment, and production lifecycle. Organizations must maintain and promptly update third-party dependencies, operating systems, middleware, and runtime environments to prevent the accumulation of known vulnerabilities. Security operations require actively tracking vulnerability advisories and remediating affected components in a timely manner, as covered in the [Vulnerable Dependency Management Cheat Sheet](../devsecops-supply-chain/vulnerable-dependency-management.md) and [Software Supply Chain Security Cheat Sheet](../devsecops-supply-chain/software-supply-chain-security.md). Inadequate patch management, insecure pipeline triggers, misconfigured container hosts, or unmonitored logs leave applications vulnerable to supply chain compromise and undetected intrusion.

**OWASP Top 10 Mapping:**

- [A03:2025 – Software Supply Chain Failures](https://owasp.org/Top10/2025/A03_2025-Software_Supply_Chain_Failures/)
- [A08:2025 – Software or Data Integrity Failures](https://owasp.org/Top10/2025/A08_2025-Software_or_Data_Integrity_Failures/)
- [A09:2025 – Security Logging and Alerting Failures](https://owasp.org/Top10/2025/A09_2025-Security_Logging_and_Alerting_Failures/)

**Relevant OWASP Cheat Sheets:**

- **Dependency and Supply Chain Security:**
    - [Software Supply Chain Security Cheat Sheet](../devsecops-supply-chain/software-supply-chain-security.md): Verifying artifact provenance, dependency integrity, and build environment security.
    - [Vulnerable Dependency Management Cheat Sheet](../devsecops-supply-chain/vulnerable-dependency-management.md): Identifying, tracking, and patching known vulnerabilities in third-party libraries.
    - [CI CD Security Cheat Sheet](../devsecops-supply-chain/ci-cd-security.md): Hardening continuous integration and continuous deployment pipelines against tampering.
- **Infrastructure and Deployment Hardening:**
    - [Docker Security Cheat Sheet](../cloud-containers/docker-security.md): Container image hardening, rootless execution, and container isolation.
    - [Kubernetes Security Cheat Sheet](../cloud-containers/kubernetes-security.md): Cluster hardening, pod security standards, and network policies.
    - [Infrastructure as Code Security Cheat Sheet](../cloud-containers/infrastructure-as-code-security.md): Static analysis and security scanning of infrastructure-as-code definitions.
- **Logging, Monitoring, and Response:**
    - [Logging Cheat Sheet](../logging-error-dos/logging.md): Recording security events, sanitizing log data, and protecting log file integrity.
    - [Vulnerability Disclosure Cheat Sheet](../secure-design/vulnerability-disclosure.md): Establishing coordinated vulnerability disclosure programs and security.txt contacts.

## References

- [OWASP Top 10:2025](https://owasp.org/Top10/2025/)
- [OWASP Application Security Verification Standard (ASVS)](https://owasp.org/www-project-application-security-verification-standard/)
- [NIST SP 800-218: Secure Software Development Framework (SSDF) Version 1.1](https://csrc.nist.gov/pubs/sp/800/218/final)

---

*Source : [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Application_Development_Cheat_Sheet.html), [CC BY-SA 4.0](../../LICENSE.md). Liens adaptés pour ce dépôt.*
