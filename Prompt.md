# Prompts

## Role Prompts

**Definition:** Role prompting is a technique where you instruct an AI to assume a specific persona, profession, or character before responding. By framing the AI as an expert, specialist, or particular role, you influence the style, depth, and perspective of its responses.

**Example:**
```
You are a senior software architect with 20 years of experience in distributed systems.
Review this code and provide feedback focusing on scalability and maintainability.
```

### Advantages

- **Domain-specific responses:** The AI tailors its language, terminology, and focus to match the assigned expertise
- **Consistent perspective:** Maintains a coherent viewpoint throughout the conversation
- **Improved depth:** Encourages more detailed, expert-level explanations
- **Better context framing:** Helps the AI understand what type of response is expected
- **Creativity enhancement:** Useful for creative writing, brainstorming from different viewpoints

### Disadvantages

- **False confidence:** The AI may present information with unwarranted authority, even when uncertain
- **Potential for hallucination:** Adopting expert roles can lead to fabricated technical details that sound plausible
- **Limited by training data:** The AI cannot truly possess specialized knowledge beyond its training
- **Over-reliance risk:** Users may trust role-based responses without verification
- **Inconsistent expertise:** The depth of "expertise" varies depending on the domain and training data coverage


## Zero-shot

**Definition:** Zero-shot prompting is when you ask an AI to perform a task without providing any examples. The model relies entirely on its pre-trained knowledge and the instructions given in the prompt to generate a response.

**Example:**
```
Classify the sentiment of this review as positive, negative, or neutral:
"The battery life is decent but the screen quality disappointed me."
```

### Advantages

- **Simplicity:** No need to craft examples; just describe the task directly
- **Faster iteration:** Quick to test and modify prompts without restructuring examples
- **Flexibility:** Works well for straightforward tasks the model understands inherently
- **Token efficiency:** Uses fewer tokens since no examples are included
- **Generalization:** Tests the model's true understanding without biasing with examples

### Disadvantages

- **Lower accuracy:** May produce inconsistent or incorrect results for complex tasks
- **Ambiguity issues:** Without examples, the model may misinterpret the expected format or approach
- **Limited control:** Harder to guide the model toward specific output styles
- **Task dependency:** Performance varies significantly based on how well the task aligns with training data


## One-shot

**Definition:** One-shot prompting provides exactly one example of the desired input-output pair before asking the model to perform the task. This single example helps clarify the expected format, style, and type of response.

**Example:**
```
Translate English to French.

English: The weather is beautiful today.
French: Le temps est magnifique aujourd'hui.

English: I would like to order a coffee.
French:
```

### Advantages

- **Clarifies expectations:** A single example demonstrates the desired output format
- **Balanced approach:** More guidance than zero-shot without the token cost of few-shot
- **Quick setup:** Easier to construct than multiple examples
- **Format consistency:** Helps establish output structure (JSON, lists, specific phrasing)
- **Disambiguation:** Reduces ambiguity about what the task requires

### Disadvantages

- **Limited pattern recognition:** One example may not capture the full range of expected behaviors
- **Example bias:** The model might over-fit to characteristics of the single example
- **Edge cases:** Cannot demonstrate how to handle variations or exceptions
- **Selection pressure:** The chosen example significantly impacts results; a poor choice can mislead


## Few-shot

**Definition:** Few-shot prompting involves providing multiple examples (typically 2-6) of input-output pairs before presenting the actual task. This technique leverages in-context learning, allowing the model to recognize patterns and apply them to new inputs.

**Example:**
```
Classify the programming language:

Code: print("Hello, World!")
Language: Python

Code: System.out.println("Hello, World!");
Language: Java

Code: fmt.Println("Hello, World!")
Language: Go

Code: console.log("Hello, World!");
Language:
```

### Advantages

- **Higher accuracy:** Multiple examples help the model understand patterns and edge cases
- **Consistent formatting:** Strong guidance on expected output structure
- **Complex task handling:** Better suited for nuanced tasks requiring specific reasoning
- **Reduced ambiguity:** Multiple examples clarify intent more effectively than instructions alone
- **Style transfer:** Excellent for maintaining consistent tone, format, or approach

### Disadvantages

- **Token consumption:** Uses significantly more tokens, increasing cost and reducing space for actual content
- **Example quality dependency:** Poor or inconsistent examples can degrade performance
- **Diminishing returns:** Adding more examples beyond a certain point provides minimal improvement
- **Order sensitivity:** The sequence of examples can affect results
- **Maintenance overhead:** Updating prompts requires revising multiple examples

## Chain of Thought (CoT)

**Definition:** Chain of Thought prompting encourages the model to break down complex problems into intermediate reasoning steps before arriving at a final answer. Instead of jumping directly to a conclusion, the model explicitly shows its thinking process, improving accuracy on tasks requiring logic, math, or multi-step reasoning.

**Example:**
```
Solve this step by step:

A store sells apples for $2 each. If someone buys 5 apples and pays with a $20 bill, how much change do they receive?

Let's think through this:
1. Cost per apple: $2
2. Number of apples: 5
3. Total cost: $2 × 5 = $10
4. Amount paid: $20
5. Change: $20 - $10 = $10

Answer: $10
```

**Zero-shot CoT Example:**
```
Q: If a train travels 120 miles in 2 hours, then stops for 30 minutes,
then travels another 90 miles in 1.5 hours, what is the average speed
for the entire journey (excluding the stop)?

Let's think step by step.
```

### Advantages

- **Improved accuracy:** Breaking down problems reduces errors, especially in math and logic tasks
- **Transparency:** The reasoning process is visible, making it easier to identify where errors occur
- **Complex problem solving:** Enables the model to tackle multi-step problems it would otherwise fail
- **Self-correction:** The model can catch mistakes during intermediate steps
- **Verifiability:** Users can validate each step of the reasoning independently

### Disadvantages

- **Increased token usage:** Explicit reasoning steps consume more tokens than direct answers
- **Slower responses:** More computation and output generation required
- **Verbose output:** May be unnecessarily detailed for simple tasks
- **Not universally helpful:** Minimal benefit for tasks that don't require reasoning (e.g., translation, summarization)
- **Chain errors:** A mistake in an early step can propagate through the entire reasoning chain


## Tree of Thought (ToT)

**Definition:** Tree of Thought prompting extends Chain of Thought by exploring multiple reasoning paths simultaneously, like branches of a tree. Instead of following a single linear chain, the model generates several possible approaches, evaluates each one, and can backtrack from dead ends to pursue more promising paths. This mimics how humans solve complex problems through deliberate exploration and self-evaluation.

**Example:**
```
Problem: I need to plan a 3-day trip to Tokyo with a $2000 budget.

Let's explore different approaches:

Branch A: Focus on cultural experiences
- Day 1: Temples and shrines (Senso-ji, Meiji Shrine) - ~$30
- Day 2: Museums (National Museum, teamLab) - ~$80
- Day 3: Traditional areas (Asakusa, Yanaka) - ~$20
Evaluation: Rich cultural immersion, budget-friendly. Score: 8/10

Branch B: Focus on modern Tokyo
- Day 1: Shibuya, Harajuku shopping - ~$200
- Day 2: Akihabara, gaming centers - ~$150
- Day 3: Odaiba, teamLab - ~$100
Evaluation: Fun but expensive, less unique. Score: 6/10

Branch C: Balanced mix
- Day 1: Senso-ji + Akihabara - ~$50
- Day 2: Shibuya + Meiji Shrine - ~$80
- Day 3: Day trip to Nikko - ~$100
Evaluation: Best variety, moderate cost, includes nature. Score: 9/10

Best path: Branch C - provides the most balanced experience within budget.
```

**Structured ToT Prompt:**
```
For the following problem, generate 3 different solution approaches.
For each approach:
1. Describe the strategy
2. List the steps
3. Identify potential issues
4. Rate viability (1-10)

Then select the best approach and explain why.

Problem: [Your problem here]
```

### Advantages

- **Better problem solving:** Explores multiple solutions before committing to one
- **Error recovery:** Can backtrack from poor reasoning paths instead of being stuck
- **Comprehensive analysis:** Evaluates trade-offs between different approaches
- **Handles ambiguity:** Useful when problems have multiple valid solutions
- **Strategic thinking:** Mimics expert-level deliberation and planning

### Disadvantages

- **High token consumption:** Exploring multiple branches requires significantly more tokens
- **Complexity:** Harder to implement and structure prompts effectively
- **Overkill for simple tasks:** Unnecessary overhead for straightforward problems
- **Evaluation challenges:** The model's self-evaluation of branches may be inconsistent
- **Latency:** Much slower due to generating and evaluating multiple paths


## Skeleton of Thought (SoT)

**Definition:** Skeleton of Thought is a prompting technique designed to reduce latency by first generating a concise outline (skeleton) of the answer, then expanding each point in parallel. Instead of generating a response sequentially from start to finish, the model creates the structure first and fills in details afterward. This approach can significantly speed up response generation for longer outputs.

**Example:**
```
Question: What are the key principles of clean code?

Step 1 - Generate skeleton:
1. Meaningful naming
2. Single responsibility
3. DRY principle
4. Code readability
5. Error handling

Step 2 - Expand each point:

1. Meaningful naming:
   Use descriptive variable and function names that reveal intent.
   Avoid abbreviations and single letters except for loop counters.

2. Single responsibility:
   Each function or class should do one thing well.
   If a function needs "and" in its description, it's doing too much.

3. DRY principle:
   Don't Repeat Yourself - extract common logic into reusable functions.
   Duplication leads to inconsistencies and maintenance burden.

4. Code readability:
   Write code for humans first, computers second.
   Use consistent formatting, proper indentation, and logical organization.

5. Error handling:
   Handle errors explicitly and gracefully.
   Provide meaningful error messages and fail fast when appropriate.
```

**SoT Prompt Template:**
```
Answer the following question using this two-step process:

Step 1: First, provide a skeleton outline with 4-6 key points (one line each).
Step 2: Then expand each point with 2-3 sentences of detail.

Question: [Your question here]
```

### Advantages

- **Reduced latency:** Parallel expansion of points can be faster than sequential generation
- **Structured output:** Guarantees well-organized responses with clear sections
- **Predictable format:** The skeleton provides a preview of what the full answer will cover
- **Easier editing:** Users can modify the skeleton before expansion to guide the response
- **Scalability:** Works well for long-form content like articles, documentation, or reports

### Disadvantages

- **Two-pass overhead:** Requires generating content twice (skeleton + expansion)
- **Rigid structure:** May not suit free-flowing or narrative responses
- **Loss of coherence:** Expanding points independently can reduce natural flow between sections
- **Not always faster:** For short responses, the overhead may negate latency benefits
- **Implementation complexity:** Requires orchestration to parallelize the expansion step effectively


## ReAct (Reasoning + Acting)

**Definition:** ReAct is a prompting paradigm that interleaves reasoning (thinking through the problem) with acting (taking actions like searching, looking up information, or using tools). The model alternates between generating thoughts about what to do next and executing actions to gather information, creating a dynamic loop until the task is complete. This approach grounds the model's reasoning in real-world observations.

**Example:**
```
Question: What is the population of the capital city of the country that won the 2022 FIFA World Cup?

Thought 1: I need to find which country won the 2022 FIFA World Cup.
Action 1: Search["2022 FIFA World Cup winner"]
Observation 1: Argentina won the 2022 FIFA World Cup, defeating France in the final.

Thought 2: Now I need to find the capital city of Argentina.
Action 2: Search["capital of Argentina"]
Observation 2: Buenos Aires is the capital and largest city of Argentina.

Thought 3: Now I need to find the population of Buenos Aires.
Action 3: Search["Buenos Aires population"]
Observation 3: Buenos Aires has a population of approximately 3 million in the city proper, or 15 million in the metropolitan area.

Thought 4: I have all the information needed to answer the question.
Action 4: Finish["The capital of Argentina (2022 World Cup winner) is Buenos Aires, with a population of approximately 3 million (city proper) or 15 million (metropolitan area)."]
```

**ReAct Prompt Template:**
```
Answer the following question by alternating between Thought, Action, and Observation steps.

Available actions:
- Search[query]: Search for information about the query
- Lookup[term]: Look up a specific term or definition
- Calculate[expression]: Perform a calculation
- Finish[answer]: Provide the final answer

Question: [Your question here]

Thought 1:
```

**ReAct Loop Structure:**
```
Thought → Action → Observation → Thought → Action → Observation → ... → Finish
```

### Advantages

- **Grounded reasoning:** Actions provide real information, reducing hallucination
- **Dynamic problem solving:** Can adapt strategy based on what it discovers
- **Transparent process:** Each step shows why an action was taken
- **Tool integration:** Natural framework for connecting LLMs to external tools (APIs, databases, search)
- **Complex task handling:** Excels at multi-step tasks requiring information gathering

### Disadvantages

- **Requires tool infrastructure:** Needs external systems to execute actions and return observations
- **Latency:** Multiple round trips between reasoning and acting slow down responses
- **Error propagation:** Bad observations or failed actions can derail the entire chain
- **Token intensive:** The full trace of thoughts, actions, and observations consumes many tokens
- **Action design:** Effectiveness depends heavily on well-designed, reliable action primitives
