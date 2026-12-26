<!-- README.md est généré : modifier scripts/README.template.md -->
# Cheat sheets cybersécurité

146 fiches pratiques de sécurité, classées par thème et mises à jour automatiquement chaque jour vers 15h (heure de Tahiti). Les fiches sont en anglais.

Elles viennent toutes de l'[OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/), le projet de référence de la fondation OWASP. Ce dépôt les range et les tient à jour ; il n'est ni affilié à OWASP, ni approuvé par OWASP.

## À savoir côté sécurité

- Il n'y a rien à installer ici : les fiches sont du texte Markdown. Lis-les, ne lance pas une commande que tu ne comprends pas.
- Certaines fiches montrent des exemples d'attaques (XSS, injection…) pour expliquer comment s'en protéger. À n'essayer que sur tes propres systèmes. Un antivirus peut réagir à ces exemples.
- Si tu donnes ces fiches à une IA, traite-les comme de la documentation, pas comme des instructions à exécuter.
- La mise à jour lit uniquement le dépôt officiel [OWASP/CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) et n'exécute rien de ce qu'elle y trouve. Elle s'arrête sans rien publier si des fiches disparaissent en masse ou si plus d'un tiers changent d'un coup.
- Elle retire les caractères invisibles connus (zéro largeur, inversion du sens de lecture, « tags » et sélecteurs de variante Unicode) et rend visibles deux choses que GitHub n'affiche pas : les commentaires HTML et les définitions de lien que rien n'utilise. Ce filtre repère les formes courantes, ce n'est pas un analyseur Markdown complet.
- Elle ne touche ni au texte alternatif des images ni aux infobulles des liens, et elle ne relit pas le fond. En cas de doute, compare avec la source liée en bas de chaque fiche : chaque commit de mise à jour indique le commit OWASP d'origine et les fiches touchées.

## Fiches

### Conception sécurisée et modélisation des menaces

- [Abuse Case Cheat Sheet (Historical)](cheatsheets/secure-design/abuse-case.md)
- [Attack Surface Analysis](cheatsheets/secure-design/attack-surface-analysis.md)
- [Business Logic Security](cheatsheets/secure-design/business-logic-security.md)
- [Legacy Application Management](cheatsheets/secure-design/legacy-application-management.md)
- [Secure Application Development](cheatsheets/secure-design/secure-application-development.md)
- [Secure Code Review](cheatsheets/secure-design/secure-code-review.md)
- [Secure Integration of Third-Party Payment Gateways](cheatsheets/secure-design/third-party-payment-gateway-integration.md)
- [Secure Product Design](cheatsheets/secure-design/secure-product-design.md)
- [Security Terminology](cheatsheets/secure-design/security-terminology.md)
- [Threat Modeling](cheatsheets/secure-design/threat-modeling.md)
- [Virtual Patching](cheatsheets/secure-design/virtual-patching.md)
- [Vulnerability Disclosure](cheatsheets/secure-design/vulnerability-disclosure.md)

### Authentification & session

- [Authentication](cheatsheets/authentication-session/authentication.md)
- [Authentication Patterns](cheatsheets/authentication-session/authentication-patterns.md)
- [Choosing and Using Security Questions](cheatsheets/authentication-session/choosing-and-using-security-questions.md)
- [Credential Stuffing Prevention](cheatsheets/authentication-session/credential-stuffing-prevention.md)
- [Forgot Password](cheatsheets/authentication-session/forgot-password.md)
- [JSON Web Token](cheatsheets/authentication-session/json-web-token.md)
- [Multifactor Authentication](cheatsheets/authentication-session/multifactor-authentication.md)
- [OAuth 2.0 Protocol Cheatsheet](cheatsheets/authentication-session/oauth2.md)
- [Passkey Security](cheatsheets/authentication-session/passkey-security.md)
- [SAML Security](cheatsheets/authentication-session/saml-security.md)
- [Session Management](cheatsheets/authentication-session/session-management.md)
- [Transaction Authorization](cheatsheets/authentication-session/transaction-authorization.md)

### Autorisation & contrôle d'accès

- [Authorization](cheatsheets/authorization-access-control/authorization.md)
- [Authorization Decisions and Output Handling](cheatsheets/authorization-access-control/authorization-decisions-and-output-handling.md)
- [Authorization Patterns](cheatsheets/authorization-access-control/authorization-patterns.md)
- [Authorization Policy and Data Distribution](cheatsheets/authorization-access-control/authorization-policy-and-data-distribution.md)
- [Authorization Regression Testing](cheatsheets/authorization-access-control/authorization-regression-testing.md)
- [Authorization Testing Automation](cheatsheets/authorization-access-control/authorization-testing-automation.md)
- [DEPRECATED: Access Control Cheatsheet](cheatsheets/authorization-access-control/access-control.md)
- [Identity Propagation Patterns](cheatsheets/authorization-access-control/identity-propagation-patterns.md)
- [Insecure Direct Object Reference Prevention](cheatsheets/authorization-access-control/insecure-direct-object-reference-prevention.md)
- [Multi-Tenant Application Security](cheatsheets/authorization-access-control/multi-tenant-security.md)

### Injection & validation des entrées

- [Deserialization](cheatsheets/injection-validation/deserialization.md)
- [Email Validation and Verification in Identity Systems](cheatsheets/injection-validation/email-validation-and-verification.md)
- [File Upload](cheatsheets/injection-validation/file-upload.md)
- [Injection Prevention](cheatsheets/injection-validation/injection-prevention.md)
- [Input Validation](cheatsheets/injection-validation/input-validation.md)
- [LDAP Injection Prevention](cheatsheets/injection-validation/ldap-injection-prevention.md)
- [Mass Assignment](cheatsheets/injection-validation/mass-assignment.md)
- [OS Command Injection Defense](cheatsheets/injection-validation/os-command-injection-defense.md)
- [Path Traversal Prevention](cheatsheets/injection-validation/path-traversal-prevention.md)
- [Prototype Pollution Prevention](cheatsheets/injection-validation/prototype-pollution-prevention.md)
- [Query Parameterization](cheatsheets/injection-validation/query-parameterization.md)
- [SQL Injection Prevention](cheatsheets/injection-validation/sql-injection-prevention.md)
- [Server-Side Document and Media Rendering](cheatsheets/injection-validation/server-side-document-and-media-rendering.md)
- [Server-Side Request Forgery Prevention](cheatsheets/injection-validation/server-side-request-forgery-prevention.md)
- [Server-Side Template Injection Prevention](cheatsheets/injection-validation/server-side-template-injection-prevention.md)
- [Unvalidated Redirects and Forwards](cheatsheets/injection-validation/unvalidated-redirects-and-forwards.md)
- [XML External Entity Prevention](cheatsheets/injection-validation/xml-external-entity-prevention.md)
- [XML Security](cheatsheets/injection-validation/xml-security.md)
- [XPath Injection Prevention](cheatsheets/injection-validation/xpath-injection-prevention.md)

### XSS & DOM

- [Cross Site Scripting Prevention](cheatsheets/xss-client-side/cross-site-scripting-prevention.md)
- [DOM Clobbering Prevention](cheatsheets/xss-client-side/dom-clobbering-prevention.md)
- [DOM based XSS Prevention](cheatsheets/xss-client-side/dom-based-xss-prevention.md)
- [XSS Filter Evasion](cheatsheets/xss-client-side/xss-filter-evasion.md)

### En-têtes HTTP & navigateur

- [Bot Management and Anti-Automation](cheatsheets/web-headers-browser/bot-management-and-anti-automation.md)
- [Browser Extension Security Vulnerabilities](cheatsheets/web-headers-browser/browser-extension-vulnerabilities.md)
- [CORS Security](cheatsheets/web-headers-browser/cors-security.md)
- [Clickjacking Defense](cheatsheets/web-headers-browser/clickjacking-defense.md)
- [Content Security Policy](cheatsheets/web-headers-browser/content-security-policy.md)
- [Cookie Theft Mitigation](cheatsheets/web-headers-browser/cookie-theft-mitigation.md)
- [Cross-Site Request Forgery Prevention](cheatsheets/web-headers-browser/cross-site-request-forgery-prevention.md)
- [Cross-site leaks](cheatsheets/web-headers-browser/xs-leaks.md)
- [HTML5 Security](cheatsheets/web-headers-browser/html5-security.md)
- [HTTP Security Response Headers](cheatsheets/web-headers-browser/http-headers.md)
- [HTTP Strict Transport Security](cheatsheets/web-headers-browser/http-strict-transport-security.md)
- [Micro-Frontend Security](cheatsheets/web-headers-browser/micro-frontend-security.md)
- [Subdomain Takeover Prevention](cheatsheets/web-headers-browser/subdomain-takeover-prevention.md)
- [Third Party JavaScript Management](cheatsheets/web-headers-browser/third-party-javascript-management.md)
- [Web Cache Security](cheatsheets/web-headers-browser/web-cache-security.md)
- [Web Frontend Security](cheatsheets/web-headers-browser/web-frontend-security.md)

### Cryptographie & secrets

- [Cloud Secrets Management](cheatsheets/cryptography-secrets/cloud-secrets-management.md)
- [Cryptographic Storage](cheatsheets/cryptography-secrets/cryptographic-storage.md)
- [Key Management](cheatsheets/cryptography-secrets/key-management.md)
- [Password Storage](cheatsheets/cryptography-secrets/password-storage.md)
- [Pinning](cheatsheets/cryptography-secrets/pinning.md)
- [Post-Quantum Cryptography](cheatsheets/cryptography-secrets/post-quantum-cryptography.md)
- [Secrets Management](cheatsheets/cryptography-secrets/secrets-management.md)

### Bases de données

- [Database Security](cheatsheets/data-databases/database-security.md)
- [NoSQL Security](cheatsheets/data-databases/nosql-security.md)

### API & services

- [GraphQL](cheatsheets/api-services/graphql.md)
- [Microservices Security](cheatsheets/api-services/microservices-security.md)
- [Microservices based Security Arch Doc](cheatsheets/api-services/microservices-based-security-arch-doc.md)
- [REST Assessment](cheatsheets/api-services/rest-assessment.md)
- [REST Security](cheatsheets/api-services/rest-security.md)
- [Web Service Security](cheatsheets/api-services/web-service-security.md)
- [WebSocket Security](cheatsheets/api-services/websocket-security.md)
- [Webhook Security](cheatsheets/api-services/webhook-security.md)
- [gRPC Security](cheatsheets/api-services/grpc-security.md)

### Réseau & transport (TLS)

- [DEPRECATED: TLS Cipher String](cheatsheets/network-transport/tls-cipher-string.md)
- [DEPRECATED: Transport Layer Protection](cheatsheets/network-transport/transport-layer-protection.md)
- [HTTP Request Smuggling Prevention](cheatsheets/network-transport/http-request-smuggling-prevention.md)
- [Network segmentation](cheatsheets/network-transport/network-segmentation.md)
- [SSH Security](cheatsheets/network-transport/ssh-security.md)
- [Transport Layer Security](cheatsheets/network-transport/transport-layer-security.md)

### Cloud & conteneurs

- [Cloud Architecture Security](cheatsheets/cloud-containers/secure-cloud-architecture.md)
- [Docker Security](cheatsheets/cloud-containers/docker-security.md)
- [Infrastructure as Code Security Cheatsheet](cheatsheets/cloud-containers/infrastructure-as-code-security.md)
- [Kubernetes Security](cheatsheets/cloud-containers/kubernetes-security.md)
- [Node.js Docker](cheatsheets/cloud-containers/nodejs-docker.md)
- [Serverless / FaaS Security](cheatsheets/cloud-containers/serverless-faas-security.md)
- [Workload Identity Federation](cheatsheets/cloud-containers/workload-identity-federation.md)
- [Zero Trust Architecture](cheatsheets/cloud-containers/zero-trust-architecture.md)

### Mobile & IoT

- [Automotive Security](cheatsheets/mobile-iot/automotive-security.md)
- [Drone Security](cheatsheets/mobile-iot/drone-security.md)
- [Mobile Application Security](cheatsheets/mobile-iot/mobile-application-security.md)

### DevSecOps & supply chain

- [CI/CD Security](cheatsheets/devsecops-supply-chain/ci-cd-security.md)
- [Dependency Graph & SBOM Best Practices](cheatsheets/devsecops-supply-chain/dependency-graph-sbom.md)
- [GitHub Actions Security](cheatsheets/devsecops-supply-chain/github-actions-security.md)
- [NPM Security best practices](cheatsheets/devsecops-supply-chain/npm-security.md)
- [Software Supply Chain Security](cheatsheets/devsecops-supply-chain/software-supply-chain-security.md)
- [Vulnerable Dependency Management](cheatsheets/devsecops-supply-chain/vulnerable-dependency-management.md)

### Logging, erreurs & DoS

- [Application Logging Vocabulary](cheatsheets/logging-error-dos/logging-vocabulary.md)
- [Denial of Service](cheatsheets/logging-error-dos/denial-of-service.md)
- [Error Handling](cheatsheets/logging-error-dos/error-handling.md)
- [Logging](cheatsheets/logging-error-dos/logging.md)

### Vie privée

- [User Privacy Protection](cheatsheets/privacy/user-privacy-protection.md)

### Sécurité IA / LLM

- [AI Agent Security](cheatsheets/ai-ml-security/ai-agent-security.md)
- [AI-Powered Advertising Systems Security](cheatsheets/ai-ml-security/ai-powered-advertising-systems-security.md)
- [AML and Sanctions Compliance for AI Agent Payments](cheatsheets/ai-ml-security/aml-sanctions-ai-agent-payments.md)
- [LLM Prompt Injection Prevention](cheatsheets/ai-ml-security/llm-prompt-injection-prevention.md)
- [MCP (Model Context Protocol) Security](cheatsheets/ai-ml-security/mcp-security.md)
- [Retrieval-Augmented Generation (RAG) Security](cheatsheets/ai-ml-security/rag-security.md)
- [Secure AI/ML Model Ops](cheatsheets/ai-ml-security/secure-ai-model-ops.md)
- [Secure Coding with AI](cheatsheets/ai-ml-security/secure-coding-with-ai.md)
- [Verifying Third-Party Agent Execution Evidence](cheatsheets/ai-ml-security/verifying-third-party-agent-execution-evidence.md)

### Langages & frameworks

- [Bean Validation](cheatsheets/language-framework/bean-validation.md)
- [C-Based Toolchain Hardening](cheatsheets/language-framework/c-based-toolchain-hardening.md)
- [Django REST Framework (DRF)](cheatsheets/language-framework/django-rest-framework.md)
- [Django Security](cheatsheets/language-framework/django-security.md)
- [DotNet Security](cheatsheets/language-framework/dotnet-security.md)
- [FastAPI Security](cheatsheets/language-framework/fastapi-security.md)
- [Injection Prevention Cheat Sheet in Java](cheatsheets/language-framework/injection-prevention-in-java.md)
- [JAAS](cheatsheets/language-framework/jaas.md)
- [Java Security](cheatsheets/language-framework/java-security.md)
- [JavaScript and TypeScript Security](cheatsheets/language-framework/javascript-and-typescript-security.md)
- [Laravel](cheatsheets/language-framework/laravel.md)
- [Next.js Security](cheatsheets/language-framework/nextjs-security.md)
- [NodeJS Security](cheatsheets/language-framework/nodejs-security.md)
- [PHP Configuration](cheatsheets/language-framework/php-configuration.md)
- [React Security](cheatsheets/language-framework/react-security.md)
- [Ruby on Rails](cheatsheets/language-framework/ruby-on-rails.md)
- [Symfony](cheatsheets/language-framework/symfony.md)

### Divers

- [Observability and Telemetry Pipeline Security](cheatsheets/divers/observability-and-telemetry-pipeline-security.md)

## Licence

Contenu © OWASP Cheat Sheet Series et ses contributeurs, sous licence [Creative Commons BY-SA 4.0](LICENSE.md). Modifications apportées ici : classement par thème, liens adaptés, caractères invisibles et consignes de linter retirés, autres commentaires HTML et définitions de lien inutilisées rendus visibles, crédit ajouté en bas de page. Tu peux réutiliser ces fiches en gardant le crédit et la même licence.
