---
name: format
description: Improve user prompts to be more suitable for LLM-orchestrated coding tasks
---

# Prompt Formatter

Take a user prompt and improve it to be more effective for LLM coding tasks.

## Key Improvements

### Clarity & Specificity
- Make vague requests concrete and actionable
- Break down complex tasks into clear steps
- Specify exact requirements and constraints
- Remove ambiguous language

### Context Addition
- Add relevant technical context when missing
- Specify file locations and code structure
- Include framework/library information if relevant
- Mention testing requirements

### Actionability
- Convert questions into concrete tasks
- Add specific deliverables and acceptance criteria
- Include error handling requirements
- Specify validation steps

## Process

1. **Analyze** the original prompt for:
   - Unclear requirements
   - Missing context
   - Vague objectives
   - Ambiguous scope

2. **Enhance** by adding:
   - Specific technical details
   - Clear success criteria
   - Relevant constraints
   - Expected outcomes

3. **Structure** the improved prompt with:
   - Clear objective statement
   - Step-by-step breakdown
   - Technical requirements
   - Acceptance criteria

## Example Transformation

**Before:** "Make the app better"

**After:** "Improve the application's performance by:
1. Analyzing current bottlenecks in the codebase
2. Implementing specific optimizations (caching, lazy loading, etc.)
3. Adding performance monitoring
4. Running before/after benchmarks
5. Ensuring all tests pass after changes"

## Guidelines

- Keep it simple but comprehensive
- Focus on actionable outcomes
- Add technical context without overengineering
- Maintain the original intent while improving clarity

## User Prompt To Format:

$ARGUMENTS