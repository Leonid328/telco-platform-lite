# Тема 14 + AI Platform Engineering — здача

Автор репозиторію: **Leonid328**.

## 1. Архітектурна діаграма (20)

Файл: `diagram.png` (також `docs/diagram_control_data_plane.png` для CLV).

Чотири рівні: ML, LLM, агент, платформа (шлюз). Шлях: клієнт → шлюз → RBAC → сервіс → аудит.
Витрати рахуються на шлюзі після відповіді. Межі довіри: інтернет→шлюз; control plane→data plane; агент→MCP.

## 2. Роль auditor (45)

Diff: `policies/rbac.yaml` — роль `auditor` лише `audit:read`.

Токен: `security.issue_token("ivan@telco.com", "telco-crm", "auditor")`.

Очікувані коди (див. `proof/task2_auditor.txt`):

- `GET /v1/audit/customers/{id}` → **200**
- `POST /v1/models/churn-predictor/predict` → **403**
- `GET /v1/billing/usage` → **403**

## 3. Guardrail (25)

`MAX_AUTO_DISCOUNT` у `platform_lite/config.py`: 15 → **10**.

Сценарій 4 демо: знижка 12% > 10% → `needs_approval: true`, статус `pending_approval` (`proof/task3_demo.txt`).

Це зміна **політики в коді**, не в промпті: поріг — константа, яку виконує вузол `guardrail_check` після LLM. Модель не може «вмовити» більшу знижку. Зміна йде PR-ом, з рев’ю і версією в Git; аудитор бачить sha політики. Промпт не дає гарантії виконання й не проходить той самий CI/RBAC.

## 4. Рефлексія (10)

У власний проєкт я б переніс JWT+RBAC з YAML у Git, append-only аудит із `request_id` і guardrail у коді перед будь-яким зовнішнім викликом. Облік токенів→USD і бюджет орендаря теж корисні одразу. Для продакшну SQLite замінити на ClickHouse/WORM, ліміти в пам’яті — на Redis, заглушку LLM — на vLLM за HPA, `ToolRegistry` — на MCP з окремими правами, ключі в `.keys/` — на Keycloak/Entra + JWKS. Оцінку вірності треба підняти з лексичного проксі до RAGAS у CI.

## Бонус IDP

`tools/idp_validate.py`: для `environment: production` `replicas.min` ≥ 2.

- `idp_requests/prod-ok.yaml` — pass
- `idp_requests/prod-single-replica.yaml` — violation

## English LMS extras

- Model card: `docs/model_card_clv.yaml`
- Control/data plane: `docs/diagram_control_data_plane.png`
- Prompts: `docs/prompts_explanation_service.md`
- Agent node: `docs/high_value_check.md`
