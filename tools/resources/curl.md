# curl

## Purpose
curl is a command-line tool for transferring data using URL-based protocols. It is useful for checking HTTP behaviour, response headers, TLS validation, and local service availability.

## Defensive uses
- Test an HTTP service running on loopback.
- Inspect response status and headers.
- Compare HTTP and HTTPS behaviour in a controlled environment.
- Reproduce a documented request for troubleshooting.

## Safe starting point
Query a local service:
```bash
curl --verbose --output /dev/null http://127.0.0.1:8000/
```
The verbose output shows connection and protocol details; the response body is discarded. Avoid placing credentials or tokens directly in shell history.

## Official resources
- Documentation: https://curl.se/docs/
- Manual: https://curl.se/docs/manpage.html

## Limitations
Verbose logs can contain URLs, headers, cookies, and other sensitive values. Redact before publishing. Do not disable TLS verification as a routine workaround.
