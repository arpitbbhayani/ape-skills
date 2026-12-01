# Claim ledger: GitLab.com database outage of January 31, 2017

Source: https://about.gitlab.com/blog/2017/02/10/postmortem-of-database-outage-of-january-31/ (fetched with curl, tags stripped; text in fetch/source.clean.txt)

| claim | value | where it comes from | status |
|---|---|---|---|
| date of the incident | January 31, 2017 (Jan 31) | intro: "On January 31st 2017" | verified |
| date the postmortem was published | February 10, 2017 | byline: "Published on: February 10, 2017" | verified |
| manual LVM snapshot of production taken | ± 17:20 UTC | Timeline | verified |
| automatic staging snapshot schedule | every 24 hours, at 01:00 UTC | Timeline | verified |
| database load starts rising | ± 19:00 UTC | Timeline | verified |
| replication lags, then fails | ± 23:00 UTC | Timeline | verified |
| wipe run on the primary | ± 23:30 UTC | Timeline | verified |
| data removed before the command was stopped | around 300 GB | Timeline: "around 300 GB of data had already been removed" | verified |
| max_wal_senders raised | from 3 to 32 | Timeline | verified |
| max_connections before and after | 8000 reduced to 2000 | Timeline | verified |
| pg_dump and server versions | pg_dump 9.2 against PostgreSQL 9.6 | "Database backups using pg_dump" | verified |
| backup frequency (pg_dump, LVM, Azure) | every 24 hours | "Broken recovery procedures" | verified |
| Azure storage account limit | roughly 30 TB | "Azure disk snapshots" | dropped |
| age of the two LVM snapshots | almost 24 hours; roughly 6 hours | "LVM snapshots" | verified |
| data loss window, body | 17:20 UTC to 23:30 UTC | "Data loss impact" | verified |
| data loss window, intro (conflicts with body) | 17:20 to 00:00 UTC | intro paragraph | stated, unverified |
| length of the data loss window | 6 h 10 min (both endpoints ± in the source; source says "roughly 6 hours") | derived: 23:30 minus 17:20 | derived |
| estimated loss | 5,000 projects, 5,000 comments, 700 new user accounts ("roughly" in the intro, "at least" for projects and comments in the body) | intro and "Data loss impact" | stated, unverified |
| copy from staging to production | around 18 hours | "Recovering GitLab.com" | verified |
| staging disk throughput | around 60 Mbps | "Recovering GitLab.com" | verified |
| sequences incremented | by 100,000 | "Recovering GitLab.com" step 6 | verified |
| database restored without webhooks | February 1, 17:00 UTC (Feb 1) | "Recovering GitLab.com" | verified |
| final restoration finished | around 18:00 UTC | "Recovering GitLab.com" | verified |
| outage length as the source states it | about 18 hours; restore "over 18 hours" | "Root cause analysis" Problem 1 and 2 | verified |
| delete to database restored | 17 h 30 min | derived: 23:30 Jan 31 to 17:00 Feb 1 | derived |
| delete to final restoration | 18 h 30 min | derived: 23:30 Jan 31 to 18:00 Feb 1 | derived |
| recovery procedures in place | 4 (pg_dump, LVM snapshots, Azure disk snapshots, replication) | "Broken recovery procedures" list, counted | derived |
| action item issues listed | 14 work items plus 1 overview issue | "Improving recovery procedures" list, counted | derived |
| pg_dump backups at time of writing | 3 days old | "Improving recovery procedures" | verified |
| livestream peak viewers | around 5000 | "Publication of the outage" | dropped |
| earlier outage date | November 28th, 2016 | "Database setup" | dropped |
| pgpool-II version | 3.6.1 | action item list | dropped |
| timeline axis ticks | 06:00, 12:00 | scale marks only, carried in data-nocheck | assumption |
