
# Email Intelligence — Evaluation Report

## 1. Objective
Evaluate the system's ability to classify, understand, extract information from, and route emails.

## 2. Evaluation Setup
- Model: openai/gpt-oss-120b
- Framework: LangChain and LangGraph
- Dataset: 40 manually labelled emails
- Evaluation approach: Compare predictions against expected labels.

## 3. Performance Metrics

| Metric | Accuracy |
|---|---|
| Category classification | XX% |
| Priority classification | XX% |
| Intent detection | XX% |
| Action detection | XX% |
| Routing | XX% |

## 4. Reliability

- Total emails: 40
- Successfully processed: 40
- Failed: 0
- Failure rate: 0%

The system successfully processed the entire evaluation dataset without runtime or structured-output failures.

## 5. Error Analysis
Describe the most frequent errors and their likely causes.

## 6. Improvements
Document prompt changes and their impact on evaluation results.

## 7. Limitations
- Small evaluation dataset.
- Manually assigned ground-truth labels.
- Model-generated confidence is not calibrated probability.
- Performance may vary on real-world emails.

## 8. Conclusion
Summarize the system's current capabilities and remaining weaknesses.
