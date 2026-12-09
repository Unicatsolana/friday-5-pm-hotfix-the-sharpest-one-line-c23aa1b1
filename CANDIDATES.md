# Candidates — Friday 5 PM Hotfix: the sharpest one-line commit message

Bounty: `u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1`
Gate: `/output/entry.txt` UTF-8, 1–100 characters, one line.
Judge order: genuine hotfix commit > sharpness > plausibility >
wit from the hour > restraint. No pun-first, slogan, headline,
abstract/meta, generic advice, or exclamation shapes in the pool.

Rubric (one-liner.md O-2 adapted, 0–2 each, gate ≥9/12):
fit / sharpness / plausibility / wit-from-hour / restraint / economy.
Angle diversity: the broken thing and the specificity mechanism
(named component, number/time, concrete scene) vary per candidate.
Rubric is the gate, not the maximand — ranking below is by
distinctiveness among passers, shorter winning ties.

| # | broken thing / mechanism | candidate | fit | sharp | plaus | wit | restr | econ | total |
|---|---|---|---|---|---|---|---|---|---|
| 1 | cron / Friday-timed job, live orders | `fix(cron): stop Friday cleanup deleting live orders` | 2 | 2 | 2 | 2 | 2 | 1 | 11 |
| 2 | auth / exact 17:00, everyone | `fix(auth): stop logging everyone out at 17:00 on Fridays` | 2 | 2 | 2 | 2 | 2 | 1 | 11 |
| 3 | checkout / once, go-home tail | `fix(checkout): charge each card once; go home` | 2 | 2 | 1 | 2 | 2 | 2 | 11 |
| 4 | deploy revert / 16:30 timestamp | `hotfix: revert 16:30 deploy, checkout lives` | 2 | 2 | 2 | 1 | 2 | 2 | 11 |
| 5 | queue / 40k number, weekend | `fix(queue): unstick 40k order emails before the weekend` | 2 | 2 | 2 | 1 | 2 | 1 | 10 |
| 6 | checkout / see-you-Monday tail | `fix(checkout): unbreak card payments, see you Monday` | 2 | 2 | 1 | 2 | 2 | 1 | 10 |
| 7 | cache / yesterday's prices scene | `fix(cache): stop serving yesterday's prices to Friday shoppers` | 2 | 1 | 2 | 1 | 2 | 1 | 9 |
| 8 | deploy rollback / 16:12 image | `fix(deploy): roll back to 16:12 image, prod stable` | 1 | 2 | 2 | 1 | 2 | 2 | 10 |
| 9 | migration / column prod reads | `fix(migration): restore the column prod still reads` | 1 | 2 | 2 | 1 | 2 | 2 | 10 |
| 10 | payments / Friday shoppers | `fix(payments): stop double-charging Friday shoppers` | 2 | 2 | 2 | 1 | 2 | 1 | 10 |
| 11 | timezone/DST / 5pm deploy | `fix(timezone): DST no longer eats the 5pm deploy` | 2 | 1 | 1 | 2 | 2 | 1 | 9 |
| 12 | search / index, before close | `fix(search): index rebuilt, results back before close` | 1 | 2 | 2 | 1 | 2 | 1 | 9 |
| 13 | api / null cart, 500s, weekend | `fix(api): guard null cart, 500s gone before weekend` | 2 | 2 | 2 | 1 | 2 | 1 | 10 |
| 14 | billing / refund loop | `fix(billing): refund loop stopped, weekend intact` | 2 | 2 | 1 | 1 | 2 | 2 | 10 |
| 15 | orders / duplicating, 16:59 | `fix(orders): stop duplicating every order after 16:59` | 2 | 2 | 2 | 2 | 2 | 1 | 11 |
| 16 | sessions / tokens past 17:00 | `fix(sessions): tokens valid past 17:00 again` | 2 | 2 | 2 | 1 | 2 | 2 | 11 |
| 17 | config / flag default | `fix(config): prod flag defaults to off, not on` | 1 | 2 | 2 | 0 | 2 | 2 | 9 |
| 18 | dns / staging scene | `fix(dns): point api back at prod, not staging` | 1 | 2 | 2 | 1 | 2 | 1 | 9 |
| 19 | tls / Sunday expiry | `fix(tls): renew cert expiring Sunday midnight` | 1 | 2 | 2 | 1 | 2 | 1 | 9 |
| 20 | webhook / 10k retries | `fix(webhook): stop retrying dead endpoint 10k times` | 1 | 2 | 2 | 0 | 2 | 1 | 8 |
| 21 | email / 14 receipts | `fix(email): send receipts once, not 14 times` | 1 | 2 | 2 | 1 | 2 | 2 | 10 |
| 22 | uploads / 40MB png | `fix(uploads): cap avatar size crashing on 40MB png` | 1 | 1 | 2 | 0 | 2 | 1 | 7 |
| 23 | rate limit / health checks | `fix(ratelimit): stop throttling our own health checks` | 1 | 2 | 2 | 1 | 2 | 1 | 9 |
| 24 | db pool / leak | `fix(db): close pool leak draining connections` | 1 | 1 | 2 | 0 | 2 | 2 | 8 |
| 25 | websocket / reconnect storm | `fix(websocket): cap reconnect storm at 1k clients` | 1 | 1 | 2 | 0 | 2 | 1 | 7 |
| 26 | inventory / last unit 300x | `fix(inventory): stop selling the last unit 300 times` | 1 | 2 | 2 | 1 | 2 | 1 | 9 |
| 27 | pricing / negative sale price | `fix(pricing): Friday sale price no longer negative` | 2 | 2 | 2 | 2 | 2 | 1 | 11 |
| 28 | login / reset links 17:00 | `fix(login): password reset links live past 17:00` | 2 | 2 | 2 | 1 | 2 | 1 | 10 |
| 29 | feature flag / kill switch | `fix(flags): kill switch actually kills new checkout` | 1 | 2 | 2 | 1 | 2 | 1 | 9 |
| 30 | deploy / latest tag | `fix(deploy): pin image tag, latest broke prod` | 1 | 2 | 2 | 1 | 2 | 2 | 10 |
| 31 | cache / Friday rush | `fix(cache): purge stale prices, Friday rush unblocked` | 2 | 1 | 2 | 1 | 2 | 1 | 9 |
| 32 | queue / weekend traffic | `fix(queue): drain stuck payments before weekend traffic` | 2 | 2 | 2 | 1 | 2 | 1 | 10 |
| 33 | auth / weekend survival | `fix(auth): refresh tokens survive the weekend` | 2 | 2 | 2 | 1 | 2 | 2 | 11 |
| 34 | cron / Monday job on Fridays | `fix(cron): Monday report job stops running Fridays` | 2 | 1 | 2 | 2 | 2 | 1 | 10 |
| 35 | migration / table lock | `fix(migration): backfill done, orders table unlocked` | 1 | 2 | 2 | 0 | 2 | 1 | 8 |
| 36 | checkout / dinner rush scene | `fix(checkout): Apple Pay button back before dinner rush` | 2 | 1 | 2 | 1 | 2 | 1 | 9 |
| 37 | api / 500s since 16:40 | `fix(api): 500s on login since 16:40, null guard added` | 2 | 2 | 2 | 1 | 1 | 1 | 9 |
| 38 | search / deleted products | `fix(search): stop returning deleted products on sale page` | 1 | 2 | 2 | 0 | 2 | 1 | 8 |
| 39 | notifications / on-call paging | `fix(alerts): stop paging on-call for test alerts` | 2 | 2 | 2 | 1 | 2 | 1 | 10 |
| 40 | payments / retry until Monday | `fix(payments): retry once, not until Monday` | 2 | 2 | 1 | 2 | 2 | 2 | 11 |
| 41 | config timezone / UTC+14 | `fix(config): prod timezone back to UTC, not UTC+14` | 1 | 2 | 2 | 1 | 2 | 1 | 9 |
| 42 | orders / Friday cutoff | `fix(orders): Friday cutoff ships today, not Monday` | 2 | 1 | 2 | 1 | 2 | 1 | 9 |
| 43 | sessions / cart expiry step 3 | `fix(sessions): stop expiring carts at checkout step 3` | 1 | 2 | 2 | 0 | 2 | 1 | 8 |
| 44 | deploy / emptied homepage | `fix(deploy): revert flag flip that emptied homepage` | 1 | 1 | 2 | 1 | 2 | 1 | 8 |
| 45 | billing / totals to zero | `fix(billing): invoices stop rounding totals to zero` | 1 | 2 | 2 | 1 | 2 | 1 | 9 |
| 46 | generic prod / no component (flagged) | `hotfix: prod fixed, go home everyone` | 2 | 1 | 1 | 2 | 1 | 2 | 9 |

46 candidates; 38 pass ≥9/12. Generic-polish flags: #46 passes on
wit/economy but names no component, number, or scene — flagged, not
crowned. #8/#9/#16 score high with no Friday marker (#16 has the
17:00 number as its mechanism); they lose on fit to any line that
carries the hour explicitly. No candidate is rubric-max 12/12, so no
safe-polish crowning risk in the top set.

## Top 8 passers, ranked (Reviewer tournament decides)

1. #1 `fix(cron): stop Friday cleanup deleting live orders` (51 chars, 11/12) — a Friday-timed job is the one break that only happens at this hour; "cleanup" deleting *live* orders is the whole panic in two hard words.
2. #2 `fix(auth): stop logging everyone out at 17:00 on Fridays` (56 chars, 11/12) — exact quitting-time mass logout; scene and hour in one clause.
3. #3 `fix(checkout): charge each card once; go home` (45 chars, 11/12) — shortest wit tail in the pool; "go home" is the 5 PM Friday motive, not a pun.
4. #15 `fix(orders): stop duplicating every order after 16:59` (54 chars, 11/12) — one minute before the hour, every order doubled; timestamp does the wit.
5. #27 `fix(pricing): Friday sale price no longer negative` (51 chars, 11/12) — negative prices on the Friday sale; stakes readable at a glance.
6. #4 `hotfix: revert 16:30 deploy, checkout lives` (43 chars, 11/12) — most plausible raw log line; revert + timestamp + one dry verb.
7. #40 `fix(payments): retry once, not until Monday` (43 chars, 11/12) — retry loop measured in weekends; very short.
8. #33 `fix(auth): refresh tokens survive the weekend` (45 chars, 11/12) — clean conventional subject, weekend as the test the fix must pass.

## Builder recommendation

Ship #1. It is the only top line whose break is *caused* by the
Friday schedule itself, so fit and wit-from-the-hour are the same
fact rather than a tail bolted on; component, victim, and fix are
all named in 51 characters with no filler. Final selection is the
Reviewer's pairwise tournament over the top 8.
