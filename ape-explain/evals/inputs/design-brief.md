rough notes - webhook delivery retries

problem: we deliver webhooks to customer endpoints with a single attempt + 3 immediate retries. if their endpoint is down for a few min they lose events. support tickets about "missing webhooks" keep coming. no way for customer to replay.

idea: move to a durable retry queue w/ exponential backoff. retry for up to 24h. after that mark as failed and let customer replay from dashboard / api.

things i'm fairly sure about
- at-least-once, customers must dedupe on event id (already documented but nobody does it)
- backoff with jitter, cap the interval
- per-endpoint ordering NOT guaranteed (today it mostly is by accident, some customers probably depend on it)
- disable an endpoint automatically if it fails for too long, email the owner
- sign payloads same as today

not sure
- queue: reuse the existing kafka cluster w/ delay topics, or a table in postgres polled by workers, or SQS w/ delay. leaning postgres because we need to query "all failed events for endpoint X" for the replay UI anyway
- how long to keep payloads for replay. 30 days? storage cost unknown
- whether one slow customer endpoint can starve others. need per-endpoint concurrency limit?
- timeouts. today 30s which is way too long

rollout: shadow mode first? then % of endpoints. must be able to go back to old path.

no numbers yet on volume, need to pull from metrics. owner: me for now, reviewers tbd
