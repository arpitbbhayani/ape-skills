# Ledger: Joel Spolsky, "Things You Should Never Do, Part I"

Source: https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/ (fetched with curl, text in source.txt)

## Claims

| claim | value | where it comes from | status |
|---|---|---|---|
| Publication date | April 6, 2000 | byline line "April 6, 2000 December 5, 2016 by Joel Spolsky" and the URL | verified |
| Second date on the byline | December 5, 2016 | same byline; meaning not stated (assumed a later edit date) | stated, unverified |
| Netscape version entering first public beta | 6.0 | para 1 | stated, unverified |
| Version that never existed | 5.0 | para 1 | stated, unverified |
| Last major release | 4.0, "almost three years ago" | para 1 | stated, unverified |
| Head start given to competitors | "two or three years" | "You are giving a gift of two or three years" | stated, unverified |
| Time to find each bug | "weeks of real-world usage"; "a couple of days" to fix | two-page function passage | stated, unverified |
| Optimisation rule of thumb | 1% of the work gets 99% of the bang | "second reason" paragraph | stated, unverified |
| Juno rearchitecting | "several months" | "first" paragraph | stated, unverified |
| Old Windows versions the LoadLibrary call supports | Windows 95 | two-page function passage (a product name, not a quantity) | verified |
| Naming cleanup | "five minutes with a macro in Emacs" | "third" paragraph | stated, unverified |
| Netscape market share | none given ("plummeted") | para 1 | dropped: no figure exists to show |

## Terms
Netscape 4.0/6.0, Borland, Arago, dBase for Windows, Quattro Pro, Microsoft Access, Pyramid (Word rewrite), Juno, refactoring, "build one to throw away" (not attributed in the essay).

## Sequence
Programmers find old code hard to read -> call it a mess -> want to start over -> company stops shipping new versions for years -> competitors gain two or three years. Netscape: 4.0, then no 5.0, then 6.0 beta almost three years later, share falls meanwhile.

## Decisions and reasons
- Do not rewrite from scratch: loses bug-fix knowledge, market lead, ability to respond, money.
- Fix architecture by refactoring, speed by optimising or rewriting the small slow part, ugliness by mechanical cleanup.

## Assumptions (mine)
- December 5, 2016 is a later edit date.
- The two-page function is an illustration, not a cited codebase (no codebase is named).
- The closing checklist is my restatement of the argument for the stated reader.

## Unknowns
- What happened to Netscape 6.0 after the beta. Market share numbers. Dates and costs of the Borland and Microsoft projects.
- How to tell a codebase that is "probably" fine from one that is not.
- What the incremental path costs beyond "several months" on Juno.
- Cases where the platform or language itself is the problem.
