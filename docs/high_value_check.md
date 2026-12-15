# Retention Agent: вузол `high_value_check`

Після `draft_offer`, до `guardrail_check` / `human_approval`.

```
if offer.discount_pct > 20 or customer.segment == "VIP":
    route → human_approval
else:
    route → send_offer  (або існуючий guardrail_check на MAX_AUTO_DISCOUNT)
```

Audit log (ClickHouse) після вузла:

| field | навіщо |
|---|---|
| request_id | зв’язати ML → LLM → агент |
| tenant_id, user_id, role | хто ініціював |
| customer_ref | псевдонім, не raw id |
| discount_value | запропонований % |
| vip | true/false |
| reason | `discount_gt_20` / `vip_segment` / `auto_ok` |
| route | `human_approval` / `send_offer` |
| policy_version | git sha rbac/config |
