# Trading Bot

## Overview

A Python CLI-based trading bot that supports MARKET and LIMIT orders with validation, logging, and error handling.

## Setup

```bash
pip install -r requirements.txt
```

## Run MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.001
```

## Run LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.001 --price 100000
```

## Assumptions

Binance API testing was not completed because API key generation required identity verification. A mock execution mode was implemented to demonstrate the complete order workflow, validation, logging, and CLI behavior.
