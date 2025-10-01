# The Thing Telegram Bot



## Getting started

This project is a Telegram bot designed to allow users to create wallets, link accounts, and perform various cryptocurrency-related actions like Buy, Sell, Limit Order, and more. The bot is implemented in Python and adheres to best practices for structure and deployment.

## Features

- Create Wallet: Users can create a cryptocurrency wallet directly through the bot.

- Link Account: Users can link their existing TheThing account.

- Dashboard: Access a dashboard with buttons for:

    - Buy

    - Sell

    - Limit Order

    - Assets

    - Wallet

    - Convert

- Dynamic Panels: Each option navigates to specific panels with tailored actions and settings.

- Navigation: Back and Refresh buttons for easy navigation (except on the dashboard).


## Prerequisites
- Python 3.11 or later

- Telegram Bot API Token

- Docker (optional for containerized deployment)


## Setup and Installation
### Clone the Repository

```
git clone <repository-url>
cd telegram_bot
```

### Install Dependencies
1. Using pip:
```
pip install -r requirements.txt
```
2. Using Docker: Build the Docker image:
```
docker build -t telegram-bot .
```

### Environment Variables
Create a `.env` file in the project root:
```
API_TOKEN=your_telegram_bot_api_token
```
## Running the Bot
### Locally
```
python main.py
```
### Using Docker
```
docker run --env-file .env telegram-bot
```
### Using Docker Compose
```
docker-compose up --build
```
