## Input: bug_report
From support (ticket batch, 9 Dec): Customers say "Download receipt" on the Orders page shows "We couldn't load your receipt" for some orders. 47 tickets since 4 Dec. All affected orders seem to have had a partial refund. Customers need receipts for expense claims, a few are angry because their finance team's deadline is Friday. Orders without refunds are fine.

## Input: stack_trace
2026-12-09T10:41:07.233Z ERROR receipts-api req=4be1d0 GET /orders/ord_7HQ2K/receipt 500
TypeError: Cannot read properties of null (reading 'toFixed')
    at formatMoney (/app/src/receipts/format.ts:8:23)
    at /app/src/receipts/buildReceipt.ts:21:31
    at Array.map (<anonymous>)
    at buildReceipt (/app/src/receipts/buildReceipt.ts:19:28)
    at getReceipt (/app/src/routes/receipts.ts:34:22)

## Input: relevant_code
// src/receipts/format.ts
export function formatMoney(amount: number, currency: string): string {
  const symbol = currency === 'GBP' ? '£' : currency === 'EUR' ? '€' : '$';
  return `${symbol}${amount.toFixed(2)}`;
}

// src/receipts/buildReceipt.ts
export function buildReceipt(order: Order): Receipt {
  return {
    orderId: order.id,
    lines: order.lines.map((line) => ({
      description: line.description,
      quantity: line.quantity,
      total: formatMoney(line.unitPrice * line.quantity, order.currency),
      refunded: formatMoney(line.refundedAmount, order.currency),
    })),
    total: formatMoney(order.total, order.currency),
  };
}

// Changelog: 4 Dec, refunds-worker v2.3 "set refunded_amount to NULL instead of 0 when no refund on line"

## Input: tech_stack
TypeScript, Node 20, Express, Postgres via Prisma, Jest. Web app in React.

## Output
*Earlier steps traced the error to refunds-worker v2.3 (deployed 4 Dec), which now stores `NULL` instead of 0 as the refund amount on the lines of a refunded order that were not themselves refunded. `buildReceipt` passes that `null` to `formatMoney`, which crashes. The PR makes receipts treat a missing refund amount as "no refund", adds regression tests, and is approved and scheduled for Thursday's release.*

### 1. Slack update
**Receipts bug: fix scheduled for Thursday**

Since 4 Dec, customers couldn't download receipts for orders with a partial refund (47 tickets so far). Orders without refunds, and fully refunded orders, were not affected. No order or refund amounts were wrong; only the receipt failed to load. The fix is ready and scheduled for release on Thursday 10 Dec, ahead of Friday's expense deadlines. Customers won't need to do anything.

### 2. Support macro
Hi [first name],

Thanks for letting us know, and I'm sorry for the trouble downloading your receipt.

A problem on our side stopped receipts from loading for orders that had a partial refund since 4 December. Your order and your refund are both correct; only the receipt download was affected.

We've prepared a fix, scheduled for release on Thursday 10 December. After that, "Download receipt" on your Orders page will work again for order [order number], and you won't need to do anything else.

If your expense deadline is before then, reply to this email and we'll look at other ways to get you what you need.

Best wishes,
[agent name]
