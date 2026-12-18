## Input: service_inventory
Checkout platform for Larkspur Market (online grocery), AWS eu-west-1, Q1 2027 planning.
- EKS node pool `api`: 24 × m6i.2xlarge (8 vCPU, 32 GiB), cluster autoscaler min 20 / max 28. ~$280/month per node on-demand.
- Other node pools (batch, monitoring): 12 × m6i.2xlarge = 96 vCPU.
- Account on-demand standard vCPU quota: 384.
- RDS PostgreSQL `orders-db`: db.r6g.2xlarge Multi-AZ (8 vCPU, 64 GiB), max_connections 1,000, 2,000 GB gp3 allocated, storage autoscaling OFF. ~$1,560/month.
- ElastiCache Redis `session-cache`: 3 shards × cache.r6g.large (13.07 GiB), 1 replica per shard. ~$150/month per node.

## Input: usage_metrics
Last 8 weeks (Oct–Nov):
- api pool: p95 CPU 58%, p95 memory 49%. Average CPU 31%.
- orders-db: p95 CPU 52%, peak connections 640, storage used 1,380 GB, growing ~60 GB/month.
- session-cache: peak memory 71% of cluster, evictions near zero.
- Peak checkout QPS 1,850 (Saturday mornings).

## Input: growth_assumptions
- Baseline traffic growth +20% by end of Q1 (new delivery region opens in January).
- "Spring Fresh" sale in week 9: marketing expects 1.5× normal peak for 3 days.
- New order-history reporting feature in week 4 adds an estimated 10% to database CPU.
- Redis memory tracks active users, not short spikes.

## Output
### 1. Executive summary
- **The week 9 sale is the main risk.** API nodes would run at 104% CPU and the database at 89% CPU without action.
- **The vCPU quota blocks the sale.** Scaling the `api` pool to the 36 nodes it needs uses all 384 vCPUs in the account, leaving nothing for rolling deploys. Request an increase this week.
- **Database connections will exceed the limit** (projected 1,152 vs 1,000) during the sale. Add a connection pooler.
- **Cost delta:** about +$2,150/month ongoing plus about $560 one-off for sale scaling.
- **Decisions needed:** approve the `orders-db` upsize (+$1,560/month) and a Multi-AZ failover in a maintenance window.

### 2. Capacity table

| Resource | Current peak | Capacity / limit | Current utilization % | Projected peak (end of quarter) | Projected utilization % | Headroom target | Action needed? | Deadline |
|---|---|---|---|---|---|---|---|---|
| api CPU | 58% of 192 vCPU | 192 vCPU (max 224) | 58% | 1.80× today during sale | 104% | 70% | Yes | Week 8 |
| api memory | 49% of 768 GiB | 768 GiB | 49% | 1.80× today during sale | 88% | 70% | Yes (same fix) | Week 8 |
| orders-db CPU | 52% | 8 vCPU | 52% | 1.72× today during sale | 89% | 70% | Yes | Week 7 |
| orders-db connections | 640 | 1,000 | 64% | 1,152 | 115% | 70% | Yes | Week 7 |
| orders-db storage | 1,380 GB | 2,000 GB | 69% | 1,560 GB | 78% | 70% | Yes | Week 2 |
| session-cache memory | 71% | 39.2 GiB | 71% | 85% of today's capacity | 85% | 70% | Yes | Week 6 |

### 3. Calculations
- **api CPU:** 58% × 1.20 growth × 1.5 sale = 104.4%. Target 70% → 104.4 / 70 = 1.49× → 24 × 1.49 = 35.8 → **36 nodes** during the sale. Without the sale: 58% × 1.20 = 69.6%, just inside target, so no permanent nodes.
- **api memory:** 49% × 1.20 × 1.5 = 88.2%; at 36 nodes, 88.2 × 24 / 36 = 58.8%. Covered by the CPU fix.
- **orders-db CPU:** 52% × 1.20 × 1.10 reporting × 1.30 sale = 89.2%. I used 1.30, not 1.5, for the sale because the cache absorbs part of read traffic (assumption). Upsize to db.r6g.4xlarge (16 vCPU): 89.2 / 2 = 44.6%.
- **Connections:** 640 × 1.20 × 1.5 = 1,152 > 1,000. Connections grow with pod count, so pooling is the fix, not instance size alone.
- **Storage:** 1,380 + 3 × 60 = 1,560 GB; 1,560 / 2,000 = 78%. It crosses 70% (1,400 GB) in about 10 days. Grow to 2,500 GB: 1,560 / 2,500 = 62.4%.
- **Cache:** 71% × 1.20 = 85.2%. Add a fourth shard: 85.2 × 3 / 4 = 63.9%.

### 4. Action plan

| Action | Resource | Est. monthly cost change | Lead time | Owner role | Start by |
|---|---|---|---|---|---|
| Request vCPU quota increase 384 → 512 | AWS account | $0 | 1–3 business days (verify) | Cloud platform lead | Week 1 |
| Raise autoscaler max 28 → 36; pre-scale to 36 the evening before the sale | api pool | ~$560 one-off (12 nodes × 5 days) | 1 day | SRE on-call lead | Week 8 |
| Increase allocated storage to 2,500 GB and enable storage autoscaling | orders-db | +$115 (estimate, verify with pricing) | Same day, no downtime | DBA | Week 1 |
| Upsize to db.r6g.4xlarge via Multi-AZ failover | orders-db | +$1,560 | 1 week incl. load test | DBA | Week 5 |
| Deploy RDS Proxy; cap pool at 20 connections per pod | orders-db | +$175 (estimate, verify with pricing) | 2 weeks | Backend tech lead | Week 4 |
| Add a fourth shard (plus replica) | session-cache | +$300 | 2 days, online resharding | SRE | Week 5 |

### 5. Quotas and hard limits
- **On-demand vCPU quota (384):** 36 api nodes × 8 + 96 other = 384, exactly 100%. Rolling deploys and surge pods would fail. Raise it to 512 now.
- **RDS max_connections (1,000):** a hard cap. When it is hit, new checkouts fail rather than slow down.
- **Autoscaler max (28):** a self-imposed limit that would cap the pool at 224 vCPU during the sale.

### 6. Scaling triggers
Review mid-quarter if any of these hold for 3 consecutive days:
- api p95 CPU above 62%
- orders-db p95 CPU above 60% after the reporting launch
- connections above 750
- cache memory above 78%
- weekly peak QPS above 2,100 (+14% over today, ahead of the growth curve)

### 7. Assumptions and data gaps
- **+20% growth.** If the new region doubles that to +40%, api needs 42 nodes during the sale (58% × 1.4 × 1.5 / 70% × 24 = 41.8), using 432 of the 512 vCPUs requested.
- **Sale factor of 1.3 on the database (assumption).** If the full 1.5 applies, CPU on the upsized instance reaches 51%, still within target.
- **Reporting adds 10% to database CPU.** Not load-tested yet. Measure it in staging before week 4.
- **Prices are list on-demand figures.** Savings Plans would lower them.
