# Contributing to the Recommendation Engine

We are building a high-standard, sovereign recommendation system. To maintain code quality and architectural integrity, all contributors must adhere to these guidelines.

## 🏛️ Architectural Standards

We follow the **Service-Repository Pattern** to keep the business logic (the ranking engine) decoupled from the data access layer.

-   **`models/`**: Pure SQLAlchemy definitions.
-   **`repositories/`**: All SQL/Search queries. Logic here should be restricted to data retrieval and persistence.
-   **`services/`**: The "Brain". Contains the scoring, discovery, and mixing logic.
-   **`api/`**: FastAPI routes, request validation, and response formatting.

## 🌿 Branching Strategy

Maintain a pristine `master` branch. All development must happen on feature branches:

-   `feat/feature-name`
-   `fix/bug-name`
-   `refactor/cleanup-task`

## 💬 Commit Conventions

Commits should be **atomic** and frequent. Use the following format:

**Format**: `[type]: <layman summary>`
**Body**: Detailed technical explanation of the *what* and *why*.

### Types:
-   `feat`: A new feature.
-   `fix`: A bug fix.
-   `docs`: Documentation changes.
-   `refactor`: Code change that neither fixes a bug nor adds a feature.

## 📝 Documentation Requirements

Every significant change requires:
1.  An update to the **Pillar definitions** if logic weights are changed.
2.  A new entry in `docs/developments/` explaining the technical implementation.
3.  Updated unit tests or simulation scenarios in `simulate_interactions.py`.

## 🛡️ Sovereignty & Security

-   Never hardcode credentials. Use `.env`.
-   Avoid third-party proprietary APIs where an open-source alternative (self-hosted) is available.
-   Ensure all "Skill" files and internal development logs are kept in `.agents/` or `docs/` and are correctly gitignored.
