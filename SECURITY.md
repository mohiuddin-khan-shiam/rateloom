# Security Policy

## Supported Versions

| Version | Supported |
| --- | --- |
| `0.1.x` | Yes |

## Reporting a Vulnerability

Please do not open public issues for security vulnerabilities (such as HTML/script injection in dashboard generation, path traversal, or unsafe parsing).

Instead, use GitHub's private vulnerability reporting on `mohiuddin-khan-shiam/rateloom` or contact the maintainer privately with:

1. A concise description of the issue and affected component.
2. Minimal reproduction steps or payload.
3. Suggested remediation, if available.

## Security Design Notes

- `rateloom` has zero third-party runtime dependencies.
- `rateloom sync` reads only from the configured public HTTPS endpoint (`https://openrouter.ai/api/v1/models` by default) or an explicitly provided local file (`--from-file`).
- The static HTML dashboard embeds JSON safely with tag-breaking characters escaped (`<`, `>`, `&`, U+2028, U+2029) and escapes all rendered fields in client-side DOM generation.
