# Предложение по оптимизации проекта

## 1) Вынести интеграции в адаптеры
- Разделить `services/payment_service.py` на отдельные модули `providers/severpay.py`, `providers/cryptobot.py`, `providers/freekassa.py`.
- Ввести единый интерфейс `create_payment(tariff, user)` и `verify_callback(payload)`.

## 2) Асинхронные внешние вызовы и retry
- Для всех HTTP-вызовов использовать единый `httpx.AsyncClient` (dependency injection).
- Добавить retry с экспоненциальной задержкой на сетевые ошибки.

## 3) Наблюдаемость
- Добавить structured logging (JSON): `request_id`, `telegram_id`, `provider`, `tariff`, `status`.
- Добавить healthcheck `/health` и `/ready`.

## 4) Повысить безопасность webhook
- Хранить `idempotency_key` по каждому платежу в БД, чтобы не применять оплату повторно.
- Логировать и отклонять callbacks без валидной подписи.

## 5) Тесты
- Добавить unit-тесты на:
  - генерацию подписей,
  - парсинг payload,
  - обработку webhook для каждого провайдера.

## 6) DevEx
- Добавить `README.md` c командами запуска `bot` и `webhook`.
- Добавить `Makefile` (`make run-bot`, `make run-webhook`, `make test`, `make lint`).
