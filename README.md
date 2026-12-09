# Email Intelligence

**An AI-powered email analysis and intelligent routing system built with LangChain, LangGraph, and Groq.**

Email Intelligence transforms unstructured emails into structured, actionable information. It uses multiple LLM-powered components to understand an email's category, priority, intent, and important details, then routes it through a conditional workflow.

## Features

- **Email Classification:** Categorizes emails into Work, Personal, Finance, Marketing, Notifications, and Opportunities.
- **Priority Detection:** Assigns Low, Medium, High, or Urgent priority.
- **Intent Detection:** Identifies the sender's intent, such as requests, inquiries, invitations, complaints, confirmations, and follow-ups.
- **Action Detection:** Determines whether an email requires action and identifies the requested action.
- **Information Extraction:** Extracts dates, times, organizations, people, deadlines, amounts, and other important details.
- **Parallel Processing:** Runs classification, intent detection, and information extraction concurrently using LangChain's `RunnableParallel`.
- **Intelligent Routing:** Uses LangGraph to direct emails to appropriate workflow handlers.
- **Error Handling:** Includes fallback and manual-review paths for processing errors and uncertain classifications.
- **Evaluation:** Includes a manually labelled dataset to measure system performance.

## Architecture

The system consists of three independent analysis components followed by a stateful routing workflow.

### 1. Parallel Email Analysis

Each email is processed by three independent components:

| Component | Responsibility |
|---|---|
| Classification | Category and priority detection |
| Intent Detection | Sender intent and action requirements |
| Information Extraction | Extraction of relevant entities and details |

These components are executed concurrently using `RunnableParallel`. Their outputs are combined into a unified Pydantic model.

### 2. Workflow Orchestration

LangGraph manages the workflow using shared state, nodes, and conditional edges.

The analysis results are passed to the routing logic, which determines the appropriate destination.

**Possible routes:**
- Urgent
- Opportunities
- Action Required
- General
- Manual Review
- Fallback

### Architecture Overview

```text
                 Input Email
                      |
                      v
             Parallel Processing
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
     Classification  Intent   Information
                     Detection  Extraction
          |           |           |
          +-----------+-----------+
                      |
                      v
             Unified Analysis
                      |
                      v
              LangGraph Workflow
                      |
                Routing Logic
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
        Urgent   Opportunities  Action
                                Required
          |           |           |
          +-----------+-----------+
                      |
                Other Routes
                      |
                      v
                  Output
```

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| LangChain | LLM integration and parallel execution |
| LangGraph | Workflow orchestration and routing |
| Groq | LLM inference |
| GPT-OSS-120B | Language model |
| Pydantic | Structured output validation |
| Streamlit | User interface |
| Pandas | Evaluation and result analysis |


## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd email_classifier_genai
```

### 2. Set up the environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Ensure Streamlit is installed:

```bash
pip install streamlit
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Obtain an API key from [Groq Console](https://console.groq.com/).

### 5. Run the application

Launch the Streamlit interface from the project root:

```bash
streamlit run frontend/ui.py
```

Paste an email into the input area and run the analysis to view its classification, intent, extracted information, and routing result.

## Evaluation

The system was evaluated using a manually labelled dataset of **40 emails**.

The evaluation compares the system's predictions against expected labels across five dimensions.

| Metric | Accuracy |
|---|---:|
| Category Classification | 97.5% |
| Priority Detection | 77.5% |
| Intent Detection | 70.0% |
| Action Detection | 77.5% |
| Routing Accuracy | 82.5% |

**Processing Reliability**

- Total emails: 40
- Successfully processed: 40
- Failed executions: 0
- Processing failure rate: 0%

### Observations

- Category classification achieved the highest accuracy at 97.5%.
- Intent detection was the weakest component at 70%.
- Priority and action detection have room for improvement.
- Routing performance depends on both upstream predictions and the workflow's routing rules.

These results represent an initial benchmark on a relatively small dataset and should not be interpreted as production-level performance guarantees.

## Key Engineering Concepts

This project explores several important concepts in modern GenAI application development:

- Structured generation using Pydantic and JSON mode.
- Parallel LLM execution using `RunnableParallel`.
- Prompt engineering and few-shot prompting.
- Multi-component LLM orchestration.
- Stateful workflow design using LangGraph.
- Conditional routing and error handling.
- Evaluation of LLM outputs against labelled datasets.
- Error analysis and iterative prompt improvement.

## Limitations

- Evaluation is based on a relatively small dataset of 40 emails.
- Ground-truth labels are manually assigned.
- Model-reported confidence scores are not calibrated probabilities.
- Classification and intent predictions may vary depending on email context.
- The current system processes supplied email text; it does not directly integrate with Gmail or other email providers.

## Future Improvements

- Expand the evaluation dataset with more diverse and ambiguous emails.
- Improve priority and intent detection.
- Introduce confidence calibration and more robust uncertainty handling.
- Add support for email-provider integrations.
- Explore human feedback for continuous evaluation and improvement.
