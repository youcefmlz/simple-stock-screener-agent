# 🚀 AI Stock Screener Agent

An intelligent stock screening agent powered by LangGraph and Ollama, featuring both CLI and web interfaces.

## ✨ Features

- **AI-Powered Stock Screening**: Natural language queries for stock analysis
- **Multiple Interfaces**: Both CLI and modern web interface
- **Predefined Screeners**: 15+ built-in Yahoo Finance screeners
- **Interactive Chat**: Conversational interface for complex queries
- **Real-time Results**: Live stock data and analysis

## 🛠️ Installation

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   # or if using uv:
   uv sync
   ```

2. **Make sure Ollama is running** with the qwen2.5:14b model:
   ```bash
   ollama pull qwen2.5:14b
   ollama serve
   ```

## 🚀 Usage

### Quick Start
```bash
python run.py
```
This will give you options to choose between:
- 🌐 Web Interface (Streamlit)
- 💻 CLI Interface

### Web Interface
```bash
streamlit run app.py
```

### CLI Interface
```bash
python main.py
```

## 📊 Available Screeners

- Aggressive Small Caps
- Day Gainers/Losers
- Growth Technology Stocks
- Most Active Stocks
- Most Shorted Stocks
- Small Cap Gainers
- Undervalued Growth/Large Cap Stocks
- Conservative Foreign Funds
- High Yield Bonds
- Portfolio Anchors
- Solid Growth Funds
- Top Mutual Funds

## 💬 Example Queries

- "Show me the most active stocks today"
- "Find me undervalued growth stocks"
- "Bring me aggressive small cap stocks"
- "What are the best dividend stocks?"
- "Show me technology stocks with high growth potential"

## 🏗️ Architecture

- **LangGraph**: Orchestrates the AI workflow
- **Ollama**: Local LLM inference with qwen2.5:14b
- **Streamlit**: Modern web interface
- **yfinance**: Stock data source
- **Custom Tool Parser**: Handles LLM tool call formatting

## 📁 Project Structure

```
stock-screener-agent/
├── app.py              # Streamlit web interface
├── main.py             # CLI interface
├── graph_utils.py      # LangGraph logic
├── tool.py             # Stock screening tool
├── run.py              # Launch script
├── pyproject.toml      # Dependencies
└── README.md           # This file
```

## 🔧 Development

The system uses a modular approach:
- `graph_utils.py`: Contains the core LangGraph logic
- `tool.py`: Defines the stock screening functionality
- `app.py`: Streamlit web interface
- `main.py`: Simple CLI wrapper

## 🤝 Contributing

Feel free to add new screeners, enhance the UI, or add new features!

## 📝 License

MIT License
