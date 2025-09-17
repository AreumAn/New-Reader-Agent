# News Reader Agent

An intelligent AI-powered news aggregation and analysis system built with CrewAI. This project automatically collects, summarizes, and curates news articles on any given topic, providing comprehensive multi-level summaries and professional news briefings.

## 🚀 Features

### Multi-Agent Architecture
- **News Hunter Agent**: Discovers and collects relevant news articles from diverse sources
- **Summarizer Agent**: Creates multi-tier summaries (headline, executive, comprehensive)
- **Curator Agent**: Assembles professional news briefings with editorial analysis

### Intelligent Content Processing
- **Smart Filtering**: Removes low-quality content, duplicates, and non-article pages
- **Credibility Scoring**: Rates sources and content quality (1-10 scale)
- **Relevance Assessment**: Evaluates how well articles match the requested topic
- **Content Extraction**: Uses Playwright for robust web scraping

### Multi-Level Summaries
- **📱 Headline Summary**: Tweet-length summaries (≤280 characters)
- **📋 Executive Summary**: Professional briefings (150-200 words)
- **📖 Comprehensive Summary**: Detailed analysis (500-700 words)

## 🏗️ Project Structure

```
news-reader-agent/
├── main.py                 # Main application entry point
├── tools.py               # Web scraping and search tools
├── config/
│   ├── agents.yaml        # Agent configurations and personalities
│   └── tasks.yaml         # Task definitions and workflows
├── output/                # Generated reports
│   ├── content_harvest.md # Raw article collection
│   ├── summary.md         # Multi-level summaries
│   └── final_report.md    # Professional news briefing
└── pyproject.toml         # Project dependencies
```

## 🛠️ Installation

### Prerequisites
- Python 3.13+
- UV package manager

### Setup
1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd news-reader-agent
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```

3. **Install Playwright browsers**
   ```bash
   uv run playwright install
   ```

4. **Set up environment variables**
   Create a `.env` file with your API keys:
   ```env
   SERPER_API_KEY=your_serper_api_key_here
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## 🚀 Usage

### Basic Usage
```bash
uv run main.py
```

### Custom Topics
Edit `main.py` to change the topic:
```python
NewsReaderAgent().crew().kickoff(inputs={"topic": "your topic here"})
```

### Example Topics
- "artificial intelligence developments"
- "climate change policy"
- "cryptocurrency market trends"
- "space exploration news"

## 📊 Output Files

### 1. Content Harvest (`output/content_harvest.md`)
- Raw collection of news articles
- Source metadata and credibility scores
- Filtering statistics and search queries

### 2. Summary Report (`output/summary.md`)
- Multi-tier summaries for each article
- Quality metrics and audience recommendations
- Key statistics and notable quotes

### 3. Final Report (`output/final_report.md`)
- Professional news briefing format
- Editorial analysis and theme identification
- Structured sections with lead stories and developments

## 🔧 Tools & Technologies

### Core Technologies
- **CrewAI**: Multi-agent orchestration framework
- **Playwright**: Web scraping and browser automation
- **BeautifulSoup**: HTML parsing and content extraction
- **SerperDev**: Google Search API integration

### Dependencies
- `crewai[tools]>=0.152.0`: AI agent framework
- `playwright>=1.55.0`: Web automation
- `python-dotenv>=1.1.1`: Environment variable management

## 🎯 Agent Capabilities

### News Hunter Agent
- **Role**: Senior News Intelligence Specialist
- **Expertise**: 15+ years in digital journalism and fact-checking
- **Tools**: Search API, Web scraping
- **Focus**: Source credibility, content quality, bias detection

### Summarizer Agent
- **Role**: Expert News Analyst and Content Synthesizer
- **Expertise**: Journalism and information science background
- **Tools**: Web scraping for content extraction
- **Focus**: Multi-level summarization, context preservation

### Curator Agent
- **Role**: Senior News Editor and Editorial Curator
- **Expertise**: 20+ years at top-tier publications
- **Focus**: Editorial judgment, narrative coherence, reader experience

## 📈 Performance Features

- **Intelligent Filtering**: Removes articles <200 words and >48 hours old
- **Duplicate Detection**: Eliminates redundant content
- **Source Diversity**: Ensures balanced coverage from multiple outlets
- **Quality Assurance**: Credibility and relevance scoring
- **Error Handling**: Robust scraping with fallback mechanisms

## 🔍 Configuration

### Agent Customization
Edit `config/agents.yaml` to modify agent personalities, goals, and backstories.

### Task Workflows
Modify `config/tasks.yaml` to adjust task descriptions, expected outputs, and workflows.

### Tool Configuration
Update `tools.py` to customize web scraping behavior and search parameters.

## 🚨 Troubleshooting

### Common Issues

1. **Playwright Installation**
   ```bash
   uv run playwright install
   ```

2. **API Key Errors**
   - Ensure `.env` file contains valid API keys
   - Check SerperDev and OpenAI API key validity

3. **Scraping Failures**
   - Some websites may block automated access
   - Check network connectivity and firewall settings

## 📝 Example Output

The system generates professional news briefings like this:

```markdown
# Daily News Briefing: Interest Rates in the US

## Executive Summary
Today's news centers around a significant decrease in mortgage rates, 
reaching their lowest level in almost a year...

## 🚨 Today's Lead Story
### Mortgage Rates Drop to Their Lowest in Nearly a Year
[Comprehensive analysis with full context and implications]

## 📈 Breaking News & Developments
[Additional stories with executive summaries]

## 🎯 Editor's Analysis
**Key Themes Today:**
- Monetary Policy Adjustments
- Housing Market Rebound
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- [CrewAI](https://github.com/joaomdmoura/crewAI) for the multi-agent framework
- [SerperDev](https://serper.dev/) for search API services
- [Playwright](https://playwright.dev/) for web automation capabilities




