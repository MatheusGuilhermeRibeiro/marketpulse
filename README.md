# MarketPulse 📊

### Marketplace Intelligence & Inventory Forecasting Platform

MarketPulse is a Python-based platform designed to help marketplace businesses analyze sales performance, forecast product demand, monitor inventory, and generate stock replenishment recommendations.

The project aims to transform marketplace data into actionable insights through data analysis, forecasting algorithms, and automated business rules.

---

## 🎯 Project Overview

Managing inventory across multiple marketplaces can be challenging.

MarketPulse addresses this problem by combining sales data, demand forecasting, and inventory information to support better replenishment decisions.

The platform is being developed with a focus on scalability, maintainability, clean architecture, and automated testing.

## ✨ Features

### Implemented

- Product, marketplace, and listing data models.
- Sales and sales item management.
- Inventory tracking.
- Product sales metrics.
- Demand forecasting using weighted moving averages.
- Forecast horizons of 30 and 60 days.
- Automated stock replenishment recommendations.
- PostgreSQL database integration.
- REST API built with FastAPI.
- Advanced replenishment filters.
- Enriched API response schemas.
- SQLAlchemy eager loading.
- Automated tests with Pytest.

### In Development

- API pagination and additional integration tests.
- Interactive dashboard with Streamlit.
- Advanced forecasting with Machine Learning.
- Marketplace integrations.

## 📈 Forecasting & Replenishment

MarketPulse uses historical sales data to estimate future demand.

The current forecasting service uses a weighted moving average based on recent sales performance.

The replenishment engine calculates the recommended quantity using the following business rule:

**Replenishment Formula**

Q = max(0, ceil(D + E - A))

Where:

- Q = Recommended replenishment quantity.
- D = Forecasted demand.
- E = Minimum stock requirement.
- A = Available inventory.

This calculation helps prevent stock shortages while considering the minimum required inventory.

## 🏗️ Architecture

The project follows a layered architecture inspired by Clean Architecture principles.

```text
MarketPulse
│
├── src/
│   ├── marketpulse/
│   │   ├── application/
│   │   │   ├── services/
│   │   │   └── use_cases/
│   │   │
│   │   ├── domain/
│   │   │   ├── entities/
│   │   │   └── interfaces/
│   │   │
│   │   ├── infrastructure/
│   │   │   ├── database/
│   │   │   ├── integrations/
│   │   │   └── repositories/
│   │   │
│   │   ├── presentation/
│   │   │   ├── api/
│   │   │   └── schemas/
│   │   │
│   │   ├── dashboard/
│   │   ├── config.py
│   │   └── main.py
│   │
│   └── tests/
│       ├── api/
│       └── unit/
│
└── README.md
```

## 🛠️ Technology Stack

| Technology     | Purpose                         |
| -------------- | ------------------------------- |
| Python 3.12    | Main programming language       |
| FastAPI        | REST API development            |
| PostgreSQL     | Relational database             |
| SQLAlchemy 2.0 | ORM and database operations     |
| Alembic        | Database migrations             |
| Pydantic       | Data validation and settings    |
| Pandas         | Data analysis                   |
| Scikit-learn   | Machine Learning roadmap        |
| Statsmodels    | Statistical forecasting roadmap |
| Pytest         | Automated testing               |
| Docker         | Database environment            |

## 🧪 Testing

The project uses Pytest for automated testing.

Test coverage includes:

- Forecasting service.
- Replenishment business rules.
- Application use cases.
- API endpoints.
- Database integration scenarios.

Run the test suite:

```bash
pytest src/tests -v
```

## 🚀 API

The REST API is built with FastAPI.

Current API capabilities include:

- Listing replenishment recommendations.
- Filtering by status.
- Filtering by SKU.
- Filtering by marketplace.
- Filtering by inventory location.
- Filtering by forecast horizon.
- Retrieving individual replenishment records.

Interactive API documentation is available through Swagger UI at:

```text
/docs
```

## 🗺️ Roadmap

- [ ] Database modeling and migrations.
- [ ] Sales and inventory management.
- [ ] Demand forecasting baseline.
- [ ] Stock replenishment engine.
- [ ] REST API foundation.
- [ ] Advanced replenishment filters.
- [ ] Complete API pagination and integration tests.
- [ ] Streamlit analytics dashboard.
- [ ] Advanced Machine Learning forecasting.
- [ ] External marketplace integrations.
- [ ] CI/CD pipeline.
- [ ] Production deployment.

## 👨‍💻 Author

**Matheus Guilherme Ribeiro**

Python Backend Developer | Data Analytics | Marketplace Intelligence

GitHub: [@MatheusGuilhermeRibeiro](https://github.com/MatheusGuilhermeRibeiro)

---

*Built as a portfolio project focused on backend development, data analytics, inventory optimization, and marketplace intelligence.*
