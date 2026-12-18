## Input: alert_or_scenario
Alert: `OrderEventsConsumerLagHigh`. Consumer group `fulfilment-workers` lag on topic `order-events` > 50,000 messages for 10 min. Pages the platform on-call.

## Input: raw_knowledge
From #platform Slack, pasted by Dana (the only person who has fixed this):

"ok so 9/10 times it's one partition stuck because a poison message, the worker crashloops on it. check `kubectl -n fulfilment get pods` and look for restarts. logs will say `DeserializationException` with an offset"
"if all partitions are lagging evenly it's not poison, it's just volume (sale days) — scale the deployment, max is 24 because there are 24 partitions, more pods does nothing"
"to skip a poison msg I use the reset script: `./bin/kafka-reset-offset.sh fulfilment-workers order-events <partition> <offset+1>` — you have to scale workers to 0 first or it errors. DON'T use --to-latest, Marco did that once and we lost a whole day of orders lol"
"also the lag dashboard sometimes shows huge lag after a broker restart but it's fake, check the consumer offsets with kafka-consumer-groups before panicking"
"skipped msgs need to go to the #fulfilment-ops channel so someone reprocesses them by hand"
shell history: `kafka-consumer-groups --bootstrap-server $KAFKA --describe --group fulfilment-workers`

## Input: environment_details
GKE cluster `prod-eu-1`, namespace `fulfilment`, deployment `fulfilment-worker`. Kafka is managed (3 brokers). Grafana dashboard "Fulfilment / Consumer lag". On-call needs kubectl access via `gcloud container clusters get-credentials prod-eu-1` and the Kafka CLI in the ops toolbox pod.

## Output
### 1. Overview
`fulfilment-workers` is falling behind on `order-events`, so paid orders are not reaching the warehouse. If ignored, orders miss same-day dispatch within about an hour. Expected severity: **SEV2** (SEV1 if lag keeps growing for more than 30 min on a sale day).

### 2. Before you start
- [ ] Run `gcloud container clusters get-credentials prod-eu-1` and confirm that `kubectl -n fulfilment get pods` works
- [ ] Open a shell in the ops toolbox pod (it has the Kafka CLI and `$KAFKA` set)
- [ ] Grafana: "Fulfilment / Consumer lag"
- [ ] Open #fulfilment-ops in Slack, for reporting any skipped messages

### 3. Triage (first 5 minutes)
1. Open "Fulfilment / Consumer lag". Note the total lag, and whether it is growing, flat or falling.
2. Confirm the lag is real (the dashboard can show false lag after a broker restart):
   `kafka-consumer-groups --bootstrap-server $KAFKA --describe --group fulfilment-workers`
3. If the LAG column is near zero on every partition, the dashboard is wrong. Go to step 8 in Diagnose.
4. Record which partitions are lagging and by how much. Post them in the incident channel.

### 4. Diagnose
5. Look at the step 2 output. If one or a few partitions hold most of the lag, go to step 6. If all partitions lag about evenly, go to step 7.
6. Run `kubectl -n fulfilment get pods`. If a pod shows rising RESTARTS or `CrashLoopBackOff`, run `kubectl -n fulfilment logs <pod-name> --previous | grep DeserializationException`. If it shows an offset, note the partition and offset and go to Mitigate A. If there's no exception, go to Escalate.
7. Even lag means volume, not a poison message. Check `kubectl -n fulfilment get deploy fulfilment-worker`. If replicas are under 24, go to Mitigate B. If replicas are already 24, go to Escalate.
8. False lag: check whether a broker restarted in the last hour. If one did, watch lag for 10 min; it should clear without action. If it doesn't, return to step 5.

### 5. Mitigate
**A. Skip a poison message (Risk: Dangerous)**
Get approval from: the incident commander, plus a fulfilment team engineer.
```bash
kubectl -n fulfilment scale deploy fulfilment-worker --replicas=0
./bin/kafka-reset-offset.sh fulfilment-workers order-events <partition> <offset+1>
kubectl -n fulfilment scale deploy fulfilment-worker --replicas=<previous-replica-count>
```
- **Expected effect:** pods stop crash-looping, and lag on that partition falls within 5–10 min.
- **Warning:** never use `--to-latest`. It skips every unprocessed order. The script errors if workers are still running; scale to 0 first.
- **Then:** post the partition, offset and error in #fulfilment-ops so the message is reprocessed by hand.

**B. Scale for volume (Risk: Caution)**
```bash
kubectl -n fulfilment scale deploy fulfilment-worker --replicas=24
```
- **Expected effect:** lag stops growing within 5 min and falls within 15 min.
- **Limit:** 24 is the maximum, because the topic has 24 partitions. Extra pods sit idle.

### 6. Verify recovery
- Rerun `kafka-consumer-groups ... --describe`. Lag should be falling on every partition and under 5,000 in total.
- `kubectl -n fulfilment get pods` shows no new restarts for 10 min.
- The alert resolves, and the dashboard trend is flat or falling for 15 min.

### 7. Escalate
- **Escalate to the fulfilment team's on-call if:**
  - lag is still growing 20 min after you mitigate, or
  - pods crash without a `DeserializationException`, or
  - replicas are already at 24 and lag is still rising.
- **Escalate to the incident commander (SEV1)** if lag passes 200,000 or orders are 60 min behind on a sale day.

### 8. Known gotchas
- 9 in 10 cases are one stuck partition caused by a poison message.
- The dashboard shows false lag after broker restarts. Trust `kafka-consumer-groups`.
- `--to-latest` once lost a full day of orders.
- More than 24 pods does nothing.

### 9. Gaps to fill
- Where does `./bin/kafka-reset-offset.sh` live: the toolbox pod or a repo? Who has permission to run it?
- What replica count is normal, to restore after Mitigate A?
- The process for reprocessing skipped messages is undocumented. Who in #fulfilment-ops owns it?
- How do you open a shell in the toolbox pod? The pod name and command are missing.
- The SEV thresholds and the 200,000 escalation point are suggestions. Confirm them with the fulfilment team.
