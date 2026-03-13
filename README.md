# Pumpline Rural Septic Network

A hyper-local marketplace and trust network connecting rural homeowners with verified septic service providers. It replaces word-of-mouth with transparent pricing, community-verified reviews, and photo proof of work. The platform builds a proprietary data moat by generating transferable, property-level maintenance ledgers useful for homeowners, real estate agents, and insurers.

## Tech Stack

- Next.js
- Node.js
- PostgreSQL
- Stripe (Subscriptions)
- Google Maps API
- AWS S3 (Media)
- Twilio (Emergency Routing)

## Features

- Verified Provider Directory
- Community Review & Photo System
- Property-Level Maintenance Ledger
- Emergency Service Prioritization
- Freemium Homeowner Portal
- Tiered Provider Lead Dashboard

## Quick Start

```bash
# Clone and setup
git clone <repo-url>
cd pumpline-rural-septic-network
make install

# Run the application
make run
```

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
make install && make run
```

## Development

```bash
make install  # Create venv and install dependencies
make run      # Run the application
make test     # Run tests
make clean    # Remove cache files
```

## Testing

```bash
pytest tests/ -v
```
