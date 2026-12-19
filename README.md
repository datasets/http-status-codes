Nearly half of the HTTP status codes in use are client errors. Of the 62 codes in use in the registry kept by IANA, the internet's numbers authority, 28 are in the 4xx class, from 400 Bad Request and 404 Not Found to 451 Unavailable For Legal Reasons; 11 are server errors (5xx), 10 success codes (2xx), 8 redirects (3xx) and 5 informational (1xx). This dataset lists every registered HTTP status code and request method, with the specification that defines it.

## What stands out

- **One document defines most of them**: 44 of the status codes come from RFC 9110, the 2022 core HTTP specification.
- **418 I'm a teapot is officially unused.** It began as an April Fools' joke in 1998; the registry reserves 418 (and 306) without assigning them.
- **Of 41 method registry entries (one is the reserved "*"), 9 are safe** (read-only, such as GET, HEAD and the new QUERY) and 36 idempotent.

## Data

- `data/status-codes.csv`: one row per registered status code: the code, its reason phrase, class, whether it is assigned, temporary or unused, and the defining specification. Unassigned codes are left out.
- `data/methods.csv`: one row per entry in the method registry (including the reserved "*"): name, whether it is safe and idempotent, and the defining specification.

"Safe" methods are read-only by definition; "idempotent" ones can be repeated with the same effect as one request. A temporary registration (such as 104 Upload Resumption Supported) has an expiry date in the registry and may be withdrawn. Codes that servers use but are not registered (such as 499 or 520) are not included.

## Source and licence

IANA, [HTTP Status Code Registry](https://www.iana.org/assignments/http-status-codes/http-status-codes.xhtml) and [HTTP Method Registry](https://www.iana.org/assignments/http-methods/http-methods.xhtml), from their CSV exports. IANA and the IETF dedicate the protocol registries to the public domain under [CC0 1.0](https://www.iana.org/help/licensing-terms), and so is this package.

## Upkeep

Updated weekly. A GitHub Actions job fetches both registries every Tuesday, rebuilds the files with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes.
