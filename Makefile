# AI Agents Cookbook Makefile
# This Makefile provides commands to run all AI agents in the cookbook

.PHONY: help install test clean lint format run-math run-product-qa run-agentic-chatbot run-summarizer run-multi-agents run-all

# Default target
help:
	@echo "AI Agents Cookbook - Available Commands:"
	@echo ""
	@echo "Setup Commands:"
	@echo "  install          Install all dependencies using uv"
	@echo "  clean            Clean cache and temporary files"
	@echo ""
	@echo "Development Commands:"
	@echo "  lint             Run linting checks"
	@echo "  format           Format code using ruff"
	@echo "  test             Run all tests"
	@echo ""
	@echo "Agent Execution Commands:"
	@echo "  run-math         Run the Math Agent (arithmetic operations)"
	@echo "  run-product-qa   Run the Product Q&A Agent (laptop product queries)"
	@echo "  run-chatbot      Run the Agentic Chatbot (order management)"
	@echo "  run-summarizer   Run the Summarizer Chatbot (document summarization)"
	@echo "  run-multi        Run the Multi-Agent Router (comprehensive system)"
	@echo "  run-react        Run the ReAct Agent (reasoning + acting pattern)"
	@echo "  run-react-graph  Run the ReAct Agent with LangGraph (advanced implementation)"
	@echo ""
	@echo "Batch Commands:"
	@echo "  run-all          Run all agents in sequence"
	@echo "  demo             Run a demo of all agents with sample interactions"

# Setup Commands
install:
	@echo "Installing dependencies..."
	cd python/ai-agents-cookbook && uv sync

clean:
	@echo "Cleaning cache and temporary files..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true

# Development Commands
lint:
	@echo "Running linting checks..."
	cd python/ai-agents-cookbook && uv run ruff check src/

format:
	@echo "Formatting code..."
	cd python/ai-agents-cookbook && uv run ruff format src/

test:
	@echo "Running tests..."
	cd python/ai-agents-cookbook && uv run pytest

# Individual Agent Commands
run-math:
	@echo "Running Math Agent..."
	@echo "This agent performs arithmetic operations (sum, product, subtract)"
	@echo "=================================================="
	cd python/ai-agents-cookbook && uv run python -m agents.math_agent.main

run-product-qa:
	@echo "Running Product Q&A Agent..."
	@echo "This agent answers questions about laptop products and pricing"
	@echo "=================================================="
	cd python/ai-agents-cookbook && uv run python -m agents.product_qa_agentic.main

run-chatbot:
	@echo "Running Agentic Chatbot..."
	@echo "This agent manages laptop orders (view details, update quantities)"
	@echo "=================================================="
	cd python/ai-agents-cookbook && uv run python -m agents.agentic_chatbot.main

run-summarizer:
	@echo "Running Summarizer Chatbot..."
	@echo "This agent summarizes documents with reviewer feedback"
	@echo "=================================================="
	cd python/ai-agents-cookbook && uv run python -m agents.summarizer_chatbot.main

run-multi:
	@echo "Running Multi-Agent Router..."
	@echo "This agent routes queries to appropriate specialized agents"
	@echo "=================================================="
	cd python/ai-agents-cookbook && uv run python -m agents.multi_agents.main

run-react:
	@echo "Running ReAct Agent..."
	@echo "This agent demonstrates reasoning with actions and observations"
	@echo "=================================================="
	cd python/ai-agents-cookbook && uv run python -m agents.react_agent_scratch.main

run-react-graph:
	@echo "Running ReAct Agent with LangGraph..."
	@echo "This agent demonstrates advanced ReAct pattern using LangGraph"
	@echo "=================================================="
	cd python/ai-agents-cookbook && uv run python -m agents.react_agent_with_langgraph.main

# Batch Commands
run-all: run-math run-product-qa run-chatbot run-summarizer run-multi run-react run-react-graph
	@echo "All agents have been executed successfully!"

demo:
	@echo "Starting AI Agents Cookbook Demo..."
	@echo ""
	@echo "This demo will showcase all available agents:"
	@echo "1. Math Agent - Arithmetic operations"
	@echo "2. Product Q&A Agent - Laptop product information"  
	@echo "3. Agentic Chatbot - Order management"
	@echo "4. Summarizer Agent - Document summarization"
	@echo "5. Multi-Agent Router - Intelligent query routing"
	@echo "6. ReAct Agent - Reasoning with actions and observations"
	@echo "7. ReAct Agent with LangGraph - Advanced ReAct implementation"
	@echo ""
	@echo "Press Ctrl+C to stop any agent demo"
	@echo "=================================================="
	@$(MAKE) run-all

# Environment and requirements check
check-env:
	@echo "Checking environment..."
	@command -v uv >/dev/null 2>&1 || { echo >&2 "uv is required but not installed. Please install uv first."; exit 1; }
	@echo "Environment check passed"

# Setup for new users
setup: check-env install
	@echo "Setup complete! You can now run any agent using 'make run-<agent-name>'"
	@echo "Run 'make help' to see all available commands"

# Development setup
dev-setup: setup
	@echo "Setting up development environment..."
	cd python/ai-agents-cookbook && uv add --dev pytest pytest-cov ruff mypy
	@echo "Development environment ready"