# Library Service

A collaborative educational backend for library lending. Django REST Framework
exposes a book catalogue, user accounts and borrowing records; the repository
also includes optional Telegram, Celery and payment integrations.

This is a **team portfolio project**, not a production service or a commercial
template. Alexey Pastukhov contributed to team coordination and the Telegram
bot; other components are collaborative work. Consult Git history for individual
contributions.

Original team attribution: Oleksii Pastukhov (Team Lead), Ruslan Yemets,
Arsenii Aristov, Mykyta Balabanov, Taras Khomenko and Oleksandr Tsyhanok.

## Architecture

| Component | Purpose |
| --- | --- |
| Django + DRF | REST API, JWT authentication, admin and API schema |
| PostgreSQL | Original application database |
| Celery and Redis | Background processing and scheduling |
| aiogram | Telegram interaction |
| Stripe / PayPal | Historical experimental payment integrations |

## Reproduce the offline test suite

Python 3.11 is the CI target. From the repository root:

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell instead: .venv/Scripts/Activate.ps1
python -m pip install -r requirements.txt
python src/manage.py test borrowings tests --settings=library.test_settings --noinput
```

The offline settings use ephemeral secrets, SQLite in memory, in-memory email
and Celery transports and a test runner that refuses zero-test discovery and
blocks outbound network connections. Actual payment, Telegram, Redis and
PostgreSQL integrations are not tested by this command. No provider account
or database credentials are required for the offline test suite.

## Routes in the original application

| Path | Purpose |
| --- | --- |
| `/api/health/` | HTTP liveness (not database readiness) |
| `/swagger/` | Interactive API documentation |
| `/redoc/` | API reference |
| `/api/users/register/` | Registration |
| `/api/users/token/` | JWT issuance |
| `/api/users/me/` | Profile |
| `/api/books/` | Catalogue |
| `/api/borrowings/` | Lending records |
| `/api/payments/` | Experimental payment API |

Authentication and permissions are enforced where explicitly implemented;
this list is not a security certification.

## Repository map

- `src/library/`: application configuration, routing and offline test runner.
- `src/books/`, `src/borrowings/`, `src/users/`: catalogue, lending and users.
- `src/payments/`: experimental payment integration.
- `src/telegram_bot/`: Telegram handlers and services.
- `src/logging_app/`, `src/tests/`: audit logging and test coverage.
- `docker/`, `docker-compose.yaml`, `scripts/`: historical container setup.

## Sample data and visual assets

The clean source review excludes the historical database fixture and
unverified image assets. Tests generate isolated synthetic records; no shared
demo user or administrator account is supplied. To explore a locally configured
instance, create your own user and catalogue via the API or admin interface.
The optional bot has text fallbacks for omitted decorative media.

## Deployment boundaries

The original development settings require PostgreSQL configuration and a
new unique `DJANGO_SECRET_KEY`; see `.env.sample`. Debugging is off by default.
The existing Compose stack is not a turnkey demo: PostgreSQL is not included,
and optional integrations require separate configuration. The health endpoint
only checks liveness. Docker and real providers are outside the offline test
verification scope.

Do **not** enter live Stripe, PayPal, Telegram or SMTP credentials or deploy
this code publicly before an independent security review. Historical shared
test credentials and the old signing secret are present in earlier public revisions:
rotate or revoke them if they were ever used. Removing them in a later revision
does not erase earlier commits. Payment success verification, authorization,
concurrent borrowing and dependency maintenance require review.

No explicit repository licence is present at the audited baseline; public
visibility does not grant permission to redistribute or sell the team code.
