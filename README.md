# telethon-template

A production-ready, async-first [Telethon](https://docs.telethon.dev/) Telegram bot template built with clean layered architecture, PostgreSQL/Alembic persistence, Redis-backed FSM & caching, ARQ background workers, Babel i18n, and Docker support.

![Python](https://img.shields.io/badge/Python-3.13%2B-blue?logo=python&logoColor=white)
![Telethon](https://img.shields.io/badge/Telethon-1.42%2B-26A5E4?logo=telegram&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0%20Async-red)
![Redis](https://img.shields.io/badge/Redis-FSM%20%26%20Cache-DC382D?logo=redis&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Features

- **Clean Layered Architecture**: Clear separation across bot handlers/keyboards, services, domain schemas (Pydantic v2), repositories, and infrastructure.
- **Async Database & Migrations**: Asynchronous SQLAlchemy 2.0 (`asyncpg`) with Alembic migrations, plus scaffolded MongoDB (`beanie`) models and repository base.
- **Redis FSM & Caching**: Redis-backed finite state machine (`app/repositories/fsm`), user caching, and forced-channel membership caching.
- **Background Worker & Cron Jobs**: [ARQ](https://arq-docs.helpmanual.io/) async worker (`worker`) handling queued message sending/forwarding and an hourly `membership_checker` cron task.
- **Built-in Admin Panel (`/admin`)**:
  - **Bot Statistics**: User and system metrics overview.
  - **Admin Management**: View, add, and remove bot admins.
  - **User Management**: Search users, ban/unban, and adjust individual or global user balances.
  - **Channel Management**: Add/remove required channels for forced-join verification.
  - **Broadcast Panel**: Send or forward messages to an individual user or all users.
  - **Bot Settings**: Configure start and referral bonuses dynamically.
- **User Middleware & Referral System**: Automatic user registration, forced channel membership verification on incoming messages/callbacks, and referral bonus rewards on `/start <referral_code>`.
- **Internationalization (i18n)**: Context-aware `gettext` translations managed via `Babel` (`pybabel`) with helper CLI scripts (`locales/en`, `locales/fa`).
- **Structured Logging**: Colored console logs in `development` mode and `orjson`-serialized JSON logs in other environments.
- **Containerized Deployment**: Multi-stage `Dockerfile` powered by `uv` and a `docker-compose.yml` stack (`postgres`, `redis`, `migrate`, `bot`, `worker`).

---

## Tech Stack

- **Bot Framework**: Telethon (`>=1.42.0`)
- **Language & Packaging**: Python (`>=3.10`, `.python-version` `3.13`), `uv`
- **Database & Migrations**: PostgreSQL (`asyncpg`), SQLAlchemy (`>=2.0.46`), Alembic (`>=1.18.3`), Beanie (`>=2.0.1`, scaffolded)
- **Cache & Task Queue**: Redis (`redis>=7.1.0`), ARQ (`>=0.25.0`)
- **Validation & Serialization**: Pydantic v2, `pydantic-settings`, `orjson`
- **Localization**: Babel (`>=2.18.0`)
- **Linting**: Ruff (`>=0.14.14`)

---

## Project Structure

```text
telethon-template/
├── alembic/                      # Alembic migration environment and versions
├── app/
│   ├── bot/
│   │   ├── entrypoint.py         # Bot CLI entrypoint (`bot`)
│   │   ├── handlers/             # Admin, client, channel, middleware, and back handlers
│   │   ├── keyboards/            # Reply and inline keyboard builders + commands
│   │   └── utils/                # Custom Telethon event filters
│   ├── constants/                # Shared UI text and message constants
│   ├── core/                     # Pydantic Settings, i18n context manager, FSM States
│   ├── infrastructure/
│   │   ├── cache/                # Async Redis client initialization
│   │   ├── db/                   # SQLAlchemy async engine/session & Mongo models
│   │   ├── logging/              # Colored dev & JSON prod logging setup
│   │   └── telegram/             # Telethon client factory (`get_client`, `bot`)
│   ├── repositories/
│   │   ├── db/                   # SQL (and base Mongo) repositories
│   │   └── fsm/                  # Redis FSM, user cache, and membership cache repos
│   ├── schemas/                  # Pydantic domain schemas
│   ├── services/                 # Business logic layer (user, channel, membership, settings)
│   └── workers/
│       ├── entrypoint.py         # ARQ worker CLI entrypoint (`worker`)
│       ├── queue.py              # ARQ Redis pool factory
│       └── tasks/                # Background tasks (broadcasting, membership check)
├── locales/                      # Gettext translation catalogs (`en`, `fa`)
├── scripts/
│   ├── alembic/                  # `alembic_revision` and `alembic_upgrade` wrappers
│   └── i18n/                     # `i18n_extract`, `i18n_new_locale`, `i18n_update`, `i18n_compile`
├── tests/                        # Test package
├── alembic.ini
├── babel.cfg
├── docker-compose.yml
├── Dockerfile
└── pyproject.toml
```

---

## Getting Started

### Prerequisites

- Python `3.13` (or `>=3.10` compatible with `pyproject.toml`; `.python-version` targets `3.13`)
- [uv](https://docs.astral.sh/uv/) (recommended)
- PostgreSQL and Redis instances (or Docker & Docker Compose)
- Telegram `API_ID`, `API_HASH` (from [my.telegram.org](https://my.telegram.org)), and `BOT_TOKEN` (from [@BotFather](https://t.me/BotFather))

### Local Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Arbabpouri/telethon-template.git
   cd telethon-template
   ```

2. **Install dependencies with `uv`**
   ```bash
   uv sync --locked
   ```

3. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` with your Telegram credentials, database DSNs, and `BOT_SESSION_NAME` (see [Configuration](#configuration)).

4. **Run database migrations**
   ```bash
   uv run alembic_upgrade
   ```

5. **Compile translation catalogs**
   ```bash
   uv run i18n_compile
   ```

### Docker Compose

Make sure `.env` includes the variables required by `docker-compose.yml` (`POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`, `REDIS_PASSWORD`, plus the application variables):

```bash
docker compose up -d --build
```

This starts `postgres`, `redis`, runs `alembic_upgrade` via the `migrate` service, and launches both the `bot` and `worker` containers.

---

## Configuration

Settings are loaded from `.env` via `app/core/settings.py` (`pydantic-settings`). At least one of `POSTGRES_DSN` or `MONGO_DSN` must be set.

| Variable | Required | Default | Description |
| --- | --- | --- | --- |
| `SESSION_PATH` | Yes | — | Directory path where Telethon session files are stored |
| `BOT_SESSION_NAME` | Yes | — | Session filename used by the main Telethon bot client |
| `WORKER_SESSION_NAME` | No | `worker` | Session filename used by the ARQ worker's Telethon client |
| `API_ID` | Yes | — | Telegram application API ID |
| `API_HASH` | Yes | — | Telegram application API hash |
| `BOT_TOKEN` | Yes | — | Telegram Bot API token from `@BotFather` |
| `POSTGRES_DSN` | Conditional | `None` | Async PostgreSQL DSN (e.g. `postgresql+asyncpg://user:pass@localhost:5432/db`) |
| `MONGO_DSN` | Conditional | `None` | MongoDB connection DSN |
| `REDIS_DSN` | Yes | — | Redis DSN for FSM state and caching (e.g. `redis://localhost:6379/0`) |
| `REDIS_WORKER_DSN` | No | `None` | Redis DSN for the ARQ worker queue (e.g. `redis://localhost:6379/1`) |
| `ENVIRONMENT` | No | `development` | `development` enables colored console logs; other values output JSON logs |
| `LOG_LEVEL` | No | `DEBUG` | Python logging level (`DEBUG`, `INFO`, `WARNING`, `ERROR`) |
| `OWNER_USER_ID` | Yes | — | Telegram user ID of the bot owner |
| `ADMINS` | No | `[]` | Comma-separated list of admin Telegram user IDs initialized on startup |
| `SUPPORT_CHAT` | No | `None` | Optional Telegram chat ID for support/logging |
| `I18N_PATH` | No | `locales` | Path to the gettext `locales` directory |
| `DEFAULT_LANG` | No | `fa` | Default fallback language code |
| `LANGUAGES` | No | `["fa"]` | Comma-separated list of enabled locale codes (e.g. `fa,en`) |
| `DEFAULT_REFERRAL_BONUS` | No | `5` | Default bonus awarded for referring a new user |
| `DEFAULT_START_BONUS` | No | `10` | Default starting bonus for new users |

> **Note:** `docker-compose.yml` also reads `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`, and `REDIS_PASSWORD` from `.env` for the database and cache containers.

---

## Usage

### Running the Bot & Worker

Start the Telegram bot (initializes configured admins and default settings in the database on startup):

```bash
uv run bot
```

Start the ARQ background worker (required for queued broadcasts and the hourly channel membership checker):

```bash
uv run worker
```

### Bot Commands

| Command | Access | Description |
| --- | --- | --- |
| `/start` | All users | Registers the user, processes optional referral codes (`/start <code>`), checks required channel memberships, and opens the user dashboard |
| `/admin` | Admins only | Opens the admin management panel (stats, admins, users, channels, broadcast, settings) |

### Database Migration Scripts

```bash
# Generate a new Alembic revision from model changes
uv run alembic_revision -m "describe changes"

# Apply migrations (defaults to head)
uv run alembic_upgrade
```

### Internationalization (i18n) Scripts

```bash
# Extract translatable strings into locales/messages.pot
uv run i18n_extract

# Initialize missing locales configured in LANGUAGES (or pass a specific locale code)
uv run i18n_new_locale
uv run i18n_new_locale en

# Update existing .po files from locales/messages.pot
uv run i18n_update

# Compile .po files to .mo binaries
uv run i18n_compile
```

---

## License

This project is licensed under the [MIT License](LICENSE).
