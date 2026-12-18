## Input: stakeholder_question
Did the free-shipping threshold change in September actually increase average order value, or are people just ordering less often? I need to know before the pricing review on the 14th.

## Input: business_context
Fernhollow Goods, an online home and kitchen retailer (UK only). On 2 September we raised the free-shipping threshold from £35 to £50. Marketing ran no big promotions in August–October. The head of e-commerce (Priya Raman) owns the shipping policy and wants to decide whether to keep £50, go back to £35 or test £45.

## Input: table_schemas
orders(order_id, customer_id, order_created_at TIMESTAMP UTC, status ['completed','cancelled','refunded'], subtotal_gbp, shipping_fee_gbp, discount_gbp)
order_items(order_id, sku, quantity, unit_price_gbp)
customers(customer_id, first_order_at, acquisition_channel)
sessions(session_id, customer_id NULLABLE, started_at TIMESTAMP UTC, device)

## Input: sql_dialect
BigQuery

## Output
*Earlier steps compared 5 Aug–1 Sep (before) with 2–29 Sep (after), completed orders only, and found AOV up 12.4% but orders per active customer down 9.1%, leaving revenue per active customer roughly flat (+2.2%).*

### 1. Email or Slack message

**Subject: £50 free-shipping threshold: bigger baskets, fewer orders, revenue about flat**

Hi Priya, the £50 threshold raised average order value but customers ordered less often, so revenue per customer barely moved.

- Average order value rose from £41.20 to £46.30 (+12.4%) in the four weeks after the change.
- Orders per active customer fell from 1.32 to 1.20 (-9.1%), mostly among customers whose baskets used to sit between £35 and £50.
- Net effect: revenue per active customer went from £54.38 to £55.56 (+2.2%), while shipping fees collected rose 31%.

Caveat: this is four weeks of data in a single season, so some of the drop in frequency may be timing (people saving up for one bigger order) rather than lost orders.

Recommended next step: run a four-week £45 vs £50 split test from 1 November so the pricing review can compare the two directly instead of before and after.

### 2. One-slide version

**Headline:** Raising free shipping to £50 made baskets bigger but orders less frequent, so revenue per customer rose only 2%.

- AOV up 12.4% (£41.20 to £46.30).
- Orders per active customer down 9.1% (1.32 to 1.20), concentrated in the £35–£50 basket band.
- Revenue per active customer up 2.2% (£54.38 to £55.56); shipping fee income up 31%.

**Suggested chart:** clustered bar chart; x = metric (AOV, orders per customer, revenue per customer), y = % change after vs before; highlight the small revenue-per-customer bar in the accent colour, with the other two in grey.

### 3. Methods note

Source: `orders`, completed orders only. Before: 5 Aug–1 Sep 2026; after: 2–29 Sep 2026 (UK time). AOV = subtotal minus discount, per order, excluding shipping fees. Active customer = at least one completed order in the period. Revenue per active customer = AOV × orders per active customer. Cancelled and refunded orders excluded.
