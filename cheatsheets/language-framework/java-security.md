# Java Security Cheat Sheet

This cheat sheet highlights some specific topics for Java applications and references specific Cheat Sheets for more details.

See as well:

- [JAAS Cheat Sheet](../language-framework/jaas.md)
- [Bean Validation Cheat Sheet](../language-framework/bean-validation.md)

## Serialization

Java Serialization can potentially be used to trigger arbitrary code execution ([Oracle Secure Coding Guidelines for Java SE, section 8](https://www.oracle.com/java/technologies/javase/seccodeguide.html#8)):

- Do not deserialize untrusted data.
- Even deserializing trusted data coming from a database could be a security risk. A compromised database could be exploited to execute arbitrary code in your application.

See the [Deserialization Cheat Sheet](../injection-validation/deserialization.md) for more information on this topic.

## SQL and JPA injections

See the following Cheat Sheets for protection against SQL injection protection:

- [SQL Injection Prevention Cheat Sheet](../injection-validation/sql-injection-prevention.md);
- [Query Parameterization Cheat Sheet](../injection-validation/query-parameterization.md).

Using an ORM such as JPA/Hibernate does not constitute a blanket protection against injection attacks. JPA/Hibernate applications may be vulnerable to [JPQL/HQL injection attacks](https://wstg.owasp.org/latest/11-Injection/01.6-ORM_Injection/). Query parameterization is still necessary. See the [Query Parameterization Cheat Sheet](../injection-validation/query-parameterization.md) for example of JPA/Hibernate usage.

## References

- [Oracle: Secure Coding Guidelines for Java SE](https://www.oracle.com/java/technologies/javase/seccodeguide.html#8)
- [OWASP WSTG: ORM Injection](https://wstg.owasp.org/latest/11-Injection/01.6-ORM_Injection/)

---

*Source : [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/Java_Security_Cheat_Sheet.html), [CC BY-SA 4.0](../../LICENSE.md). Liens adaptés pour ce dépôt.*
