# Third-party notices and provenance

This document records the known provenance of material in this repository. It
is an attribution inventory, not a replacement for the terms attached to any
upstream work or legal advice.

## Repository-wide licensing status

This repository does **not** currently declare a single open-source license.
The solution collection has mixed provenance, and one major upstream source
does not publish a standard software license. Do not assume that the absence of
a root license grants permission to copy, modify, or redistribute the entire
repository.

Individual source headers and upstream terms remain controlling for adapted
material. Anyone reusing files should review the linked source and its current
terms.

## Provenance inventory

The following counts were audited on 2026-07-28. Run
`python scripts/validate_provenance.py` to produce a current report.

| Source family | Python | C++ | Java | Attribution mechanism |
|:--|--:|--:|--:|:--|
| EulerSolve | 0 | 772 | 954 | Per-file `Algorithm adapted from` header and source URL |
| Stephan Brumme | 0 | 178 | 0 | Per-file `Algorithm adapted from` header and source URL |
| No external adaptation marker | 997 | 47 | 43 | Standard Project Euler metadata only |
| **Total solution files** | **997** | **997** | **997** | |

“No external adaptation marker” means only that the file does not contain the
repository's standard `Algorithm adapted from ...` notice. It is not an
independent legal conclusion about authorship or originality.

### EulerSolve

- Source: <https://eulersolve.org/>
- Affected files: 772 C++ solutions and 954 Java solutions.
- The site asks users of its solutions to cite EulerSolve as the source.
- Each affected file retains a direct link to its corresponding EulerSolve
  problem page.
- No standard open-source license was identified on the site during this
  audit. Accordingly, this repository does not apply a blanket software
  license to those adaptations.

### Stephan Brumme

- Source: <https://euler.stephan-brumme.com/>
- Affected files: 178 C++ solutions.
- Stephan Brumme's solution pages state that his solutions may be used for any
  purpose.
- Each affected file retains his name and a direct link to the corresponding
  source page.

### Project Euler

- Source: <https://projecteuler.net/>
- Copyright information: <https://projecteuler.net/copyright>
- Project titles, problem summaries, canonical links, and the supplied files in
  `data/` originate from Project Euler.
- Project Euler states that its main archive and recent-problem content is
  available under the Creative Commons
  Attribution-NonCommercial-ShareAlike 4.0 International license
  (CC BY-NC-SA 4.0). That license applies to Project Euler content, not
  automatically to independently written solution code.

## Preservation requirements

When modifying or redistributing an adapted solution:

1. Keep its problem title and Project Euler URL.
2. Keep the complete `Algorithm adapted from ...` notice and direct source URL.
3. Review the current upstream terms before redistributing the file.
4. Document any additional third-party algorithms or code introduced by the
   modification.

If an attribution is inaccurate or incomplete, open an issue or submit a
focused correction with supporting source links.
