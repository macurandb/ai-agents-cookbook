# AI Agents Cookbook

A comprehensive collection of AI agents built with LangChain, LangGraph, and OpenAI, showcasing various agent architectures and use cases.

## Quick Start

### Prerequisites

- Python 3.13+
- uv package manager
- OpenAI API key

### Installation

1. Clone the repository
2. Install dependencies: `make install`
3. Create `.env` file: `cp python/ai-agents-cookbook/.env.example python/ai-agents-cookbook/.env`
4. Set up your OpenAI API key in the `.env` file: `OPENAI_API_KEY="your-api-key-here"`

### Running Agents

Use the Makefile to easily run any agent:

```bash
make run-math          # Math operations agent
make run-product-qa    # Product Q&A agent  
make run-chatbot       # Order management chatbot
make run-summarizer    # Document summarizer
make run-multi         # Multi-agent router system
make run-react         # ReAct agent (reasoning + acting)
make run-react-graph   # ReAct agent with LangGraph
make run-all           # Run all agents in sequence
make help              # View all available commands
```

## Available Agents

### 1. Math Agent (`math_agent`)
Performs basic arithmetic operations using custom tools.
- Addition, multiplication, and subtraction operations
- Tool-based architecture with LangChain
- Step-by-step execution logging

### 2. Product Q&A Agent (`product_qa_agentic`)
Answers questions about laptop products using RAG (Retrieval-Augmented Generation).
- Vector database with Chroma for product descriptions
- PDF document processing for product specifications
- Pricing information retrieval from CSV data
- Memory support for conversational context

### 3. Agentic Chatbot (`agentic_chatbot`)
Manages laptop orders with custom LangGraph workflow.
- Order details retrieval
- Quantity updates for existing orders
- Custom agent architecture with LangGraph
- Conversation memory and context management

### 4. Summarizer Chatbot (`summarizer_chatbot`)
Summarizes documents with iterative feedback using multi-agent workflow.
- Document summarization with PDF support
- Reviewer feedback mechanism
- Iterative improvement process
- Multi-agent collaboration (Generator + Reviewer)

### 5. Multi-Agent Router (`multi_agents`)
Intelligent query router that directs user requests to appropriate specialized agents.
- Smart query classification (PRODUCT, ORDER, SMALLTALK, END)
- Integration with Product Q&A and Order Management agents
- Professional small talk handling
- Conversation memory across agent switches

### 6. ReAct Agent (`react_agent_scratch`)
Implementation of the ReAct (Reasoning + Acting) pattern.
- Thought, Action, Observation loop
- Custom action implementations (calculate, average_dog_weight)
- Pattern matching for action extraction
- Multi-step reasoning capabilities

### 7. ReAct Agent with LangGraph (`react_agent_with_langgraph`)
Advanced implementation of the ReAct pattern using LangGraph.
- Graph-based ReAct implementation
- Enhanced state management with LangGraph
- More structured approach to reasoning and acting
- Improved error handling and flow control

## Project Structure

```
ai-agents-cookbook/
├── Makefile                 # Build and execution commands
├── README.md               # This file
├── .gitignore              # Git ignore rules
└── python/ai-agents-cookbook/
    ├── pyproject.toml      # Python project configuration
    ├── uv.lock            # Dependency lock file
    └── src/agents/
        ├── base.py        # Shared model and embedding configurations
        ├── data/          # Sample data files
        ├── math_agent/    # Arithmetic operations agent
        ├── product_qa_agentic/      # Product Q&A with RAG
        ├── agentic_chatbot/         # Order management agent
        ├── summarizer_chatbot/      # Document summarization agent
        ├── multi_agents/            # Multi-agent router system
        ├── react_agent_scratch/     # ReAct agent implementation
        └── react_agent_with_langgraph/ # Advanced ReAct with LangGraph
```

## Technology Stack

- **LangChain**: Core agent framework and tools
- **LangGraph**: Graph-based agent workflows  
- **OpenAI**: Language model (GPT-3.5-turbo/GPT-4)
- **Chroma**: Vector database for RAG
- **Pandas**: Data manipulation and analysis
- **PyPDF**: PDF document processing
- **UV**: Fast Python package manager

## Development

```bash
make test      # Run tests
make format    # Format code
make lint      # Run linting
make clean     # Clean cache
```

## Configuration

- `OPENAI_API_KEY`: Required for OpenAI model access
- Default model: gpt-3.5-turbo
- Temperature: 0.1

## Learn More

Each agent demonstrates different patterns:
- **Tool Usage**: Math Agent shows basic tool integration
- **RAG Implementation**: Product Q&A demonstrates retrieval-augmented generation
- **Custom Workflows**: Agentic Chatbot uses LangGraph for complex flows
- **Multi-Agent Systems**: Multi-Agent Router shows agent orchestration
- **Iterative Processing**: Summarizer shows feedback loops
- **ReAct Pattern**: React Agent demonstrates reasoning with actions