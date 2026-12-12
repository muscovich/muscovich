# HTTP Caching and Conditional Requests - Notes

**Entry type:** Protocol reading notes  
**Evidence status:** No HTTP cache behavior was tested.

## Core concepts
HTTP caching reduces repeated transfer by allowing clients and intermediaries to reuse responses when permitted by cache directives. Important response fields include Cache-Control, Expires, ETag, and Last-Modified. Conditional requests can use If-None-Match or If-Modified-Since to validate whether a stored representation remains current.

A 304 Not Modified response indicates that a conditional request's selected representation has not changed according to the validator used. It does not contain the full representation body.

## Defensive interpretation
Cache behavior can affect incident review because a client may display content obtained from a cache rather than from a fresh origin response. Cache directives also matter for sensitive content. Analysts should not assume a proxy and browser cache follow identical policy.

## Questions
1. How do ETag and Last-Modified differ?
2. What is the role of Cache-Control: no-store?
3. Why is no-cache not the same as no-store?
4. What does a 304 response establish and not establish?

## References
- RFC  9111: https://www.rfc-editor.org/rfc/rfc9111
- RFC 9110: https://www.rfc-editor.org/rfc/rfc9110
