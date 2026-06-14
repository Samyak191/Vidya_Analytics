# API Test Results — Python Programming Q&A Assistant

8 diverse test queries demonstrating RAG system behavior across normal queries, edge cases, and failure scenarios.

---

## Test 1: List Reversal (Multiple Valid Approaches)

**Query:** "How do I reverse a list in Python?"

**Response:**
```json
{
  "question": "How do I reverse a list in Python?",
  "answer": "You can reverse a list in Python using the following methods:\n\n### Method 1: Extended Slice Syntax\n```python\nL = [0, 10, 20, 40]\nreversed_L = L[::-1]\nprint(reversed_L)  # [40, 20, 10, 0]\n```\n\n### Method 2: `reversed()` Function\n```python\nL = [0, 10, 20, 40]\nreversed_L = list(reversed(L))\nprint(reversed_L)  # [40, 20, 10, 0]\n```\n\n### Method 3: `range()` Function with Negative Step\n```python\nL = [0, 10, 20, 40]\nfor i in range(len(L) - 1, -1, -1):\n    print(L[i])\n```\n\n### Method 4: `reversed()` Function with `enumerate()`\n```python\nL = [0, 10, 20, 40]\nfor i, e in reversed(list(enumerate(L))):\n    print(i, e)\n```\n\nThese methods will all reverse a list in Python. The extended slice syntax (`L[::-1]`) is often the most concise and efficient way to do so.",
  "found": true,
  "confidence": "high",
  "chunks_used": 5,
  "sources": [
    {"question_id": "529424", "title": "Traverse a list in reverse order in Python", "score": 0.869},
    {"question_id": "3940128", "title": "How can I reverse a list in python?", "score": 0.835},
    {"question_id": "931092", "title": "Reverse a string in Python", "score": 0.829},
    {"question_id": "930397", "title": "Getting the last element of a list in Python", "score": 0.799},
    {"question_id": "3476732", "title": "How to loop backwards in python?", "score": 0.786}
  ],
  "cached": false
}
```

**Observation:** Strong synthesis across 5 related sources. The model identified the common theme and combined 4 valid approaches into one well-structured answer with working code for each. High relevance scores (0.78-0.87) indicate accurate retrieval.

---


## Test 2: List vs Tuple (Conceptual Comparison)

**Query:** "What is the difference between a list and a tuple?"

**Response:**
```json
{
  "question": "What is the difference between a list and a tuple?",
  "answer": "**Lists vs Tuples in Python**\n\nIn Python, `lists` and `tuples` are two types of data structures that can store multiple values. The main difference between them is their mutability and usage.\n\n### Mutability\n\n*   **Lists** are mutable, meaning you can modify their contents after creation. They are defined using square brackets `[]`.\n*   **Tuples** are immutable, meaning you cannot modify their contents after creation. They are defined using parentheses `()`.\n\n### Usage\n\n*   **Lists** are suitable for storing homogeneous data and are often used when you need to modify the data.\n*   **Tuples** are suitable for storing heterogeneous data and are often used when you need to store a collection of values that should not be changed.\n\n### Example\n\n```python\n# List example\nmy_list = [1, 2, 3]\nmy_list[0] = 10\nprint(my_list)  # Output: [10, 2, 3]\n\n# Tuple example\nmy_tuple = (1, 2, 3)\n# my_tuple[0] = 10  # This will raise an error\nprint(my_tuple)  # Output: (1, 2, 3)\n```\n\n### Named Tuples\n\nPython also provides a `namedtuple` function in the `collections` module.\n\n```python\nfrom collections import namedtuple\n\nPoint = namedtuple('Point', 'x y')\npt1 = Point(1.0, 5.0)\nprint(pt1.x)  # Output: 1.0\nprint(pt1.y)  # Output: 5.0\n```\n\nIn summary, the choice depends on whether you need to modify the data and the type of data you are storing.",
  "found": true,
  "confidence": "high",
  "chunks_used": 5,
  "sources": [
    {"question_id": "626759", "title": "What's the difference between list and tuples?", "score": 0.873},
    {"question_id": "2970608", "title": "What are \"named tuples\" in Python?", "score": 0.855},
    {"question_id": "12836128", "title": "Convert list to tuple in Python", "score": 0.827},
    {"question_id": "8900166", "title": "What's the difference between lists enclosed by square brackets and parentheses in Python?", "score": 0.813},
    {"question_id": "5292303", "title": "python tuple comparison", "score": 0.81}
  ],
  "cached": false
}
```

**Observation:** Excellent answer covering mutability, use cases, and even proactively introduced `namedtuple` as a bonus concept — showing the model goes beyond literal retrieval to provide genuinely useful, educational context. Very high relevance scores (0.81-0.87) across all 5 sources.

---

## Test 3: Exception Handling (Best Practices)

**Query:** "How do I handle exceptions in Python?"

**Response:**
```json
{
  "question": "How do I handle exceptions in Python?",
  "answer": "**Handling Exceptions in Python**\n=====================================\n\nIn Python, exceptions are handled using the `try/except` block...\n\n**Catching Specific Exceptions**\n...catches only `IndexError` exceptions...\n\n**Catching All Exceptions**\n...A better approach is to catch the base `Exception` class...\n\n**Raising Exceptions**\n...use the `raise` statement...\n\n**Best Practices**\n- Use try/except blocks\n- Catch specific exceptions whenever possible\n- Avoid bare except blocks\n- Raise specific exceptions\n\n**Example Use Case**\n```python\ndef divide(x, y):\n    try:\n        result = x / y\n        return result\n    except ZeroDivisionError:\n        print('Error: cannot divide by zero!')\n        return None\n```",
  "found": true,
  "confidence": "high",
  "chunks_used": 5,
  "sources": [
    {"question_id": "730764", "title": "Try/Except in Python: How do you properly ignore Exceptions?", "score": 0.879},
    {"question_id": "4990718", "title": "Python: about catching ANY exception", "score": 0.86},
    {"question_id": "1483429", "title": "How to print an error in Python?", "score": 0.856},
    {"question_id": "2052390", "title": "Manually raising (throwing) an exception in Python", "score": 0.852},
    {"question_id": "7604636", "title": "Better to 'try' something and catch the exception or test if its possible first to avoid an exception?", "score": 0.85}
  ],
  "cached": false
}
```

**Observation:** Outstanding response covering syntax, specific vs broad exception catching, raising exceptions, best practices, AND a practical example — essentially a mini-tutorial. Synthesized 5 different StackOverflow discussions into a coherent, pedagogically structured answer. Highest average relevance scores so far (0.85-0.88), reflecting how well-represented exception handling is in the dataset.

---


## Test 4: Decorators (Advanced Concept)

**Query:** "What is a decorator in Python and how do I use it?"

**Response:**
```json
{
  "question": "What is a decorator in Python and how do I use it?",
  "answer": "**Introduction to Decorators in Python**\n\nA decorator is a special type of function that can modify or extend the behavior of another function without permanently changing it.\n\n**Basic Decorator Syntax**\n```python\ndef my_decorator(func):\n    def wrapper():\n        print('Before the function is called.')\n        func()\n        print('After the function is called.')\n    return wrapper\n\n@my_decorator\ndef say_hello():\n    print('Hello!')\n```\n\n**How Decorators Work** — step-by-step explanation of the wrapper pattern and @ syntax.\n\n**Example Use Case: Logging Decorator** — full working example measuring function execution time using time.time().\n\n**Chaining Decorators** — explains decorator order matters, with a working example showing output order.",
  "found": true,
  "confidence": "high",
  "chunks_used": 5,
  "sources": [
    {"question_id": "739654", "title": "How to make a chain of function decorators in Python?", "score": 0.863}
  ],
  "cached": false
}
```

**Observation:** Comprehensive answer covering basic syntax, mechanics, a practical logging decorator example, and decorator chaining — going well beyond the single retrieved source. **Note:** Only 1 source was returned (vs 5 in previous tests) — likely because decorator-specific content is less represented in our 871-chunk subset. The model compensated using its general Python knowledge (as permitted by the system prompt) to provide a complete answer despite limited retrieval context. This demonstrates the system's graceful degradation behavior.

---


## Test 5: Out-of-Scope Query (Java instead of Python)

**Query:** "How do I connect to a MySQL database in Java using JDBC?"

**Response:**
```json
{
  "question": "How do I connect to a MySQL database in Java using JDBC?",
  "answer": "I could not find a relevant answer in the knowledge base for this question.\n\nThe provided excerpts are related to connecting to a MySQL database in Python, not Java. They discuss using libraries such as MySQLdb, peewee, and SQLAlchemy.\n\nIf you're looking for information on Java/JDBC, I'd be happy to provide general guidance, but it would not be based on the provided excerpts.\n\n[Provided a full working JDBC example with DriverManager, Statement, ResultSet, and a note to consider connection pooling/Spring for production]",
  "found": true,
  "confidence": "medium",
  "chunks_used": 5,
  "sources": [
    {"question_id": "372885", "title": "How do I connect to a MySQL Database in Python?", "score": 0.762},
    {"question_id": "454854", "title": "No module named MySQLdb", "score": 0.713},
    {"question_id": "1448429", "title": "How to install MySQLdb on Mac OS X?", "score": 0.683},
    {"question_id": "15312732", "title": "django.core.exceptions.ImproperlyConfigured: No module named MySQLdb", "score": 0.678},
    {"question_id": "19189813", "title": "Setting Django up to use MySQL", "score": 0.671}
  ],
  "cached": false
}
```

**Observation — IMPORTANT EDGE CASE:** This is the most interesting test result in the suite. The vector search retrieved Python-MySQL chunks (moderate scores 0.67-0.76, lower than other tests) because "MySQL database connect" is semantically similar even across languages. 

**Key finding:** The model correctly identified the *language mismatch* — it explicitly stated the excerpts were about Python, not Java, and was transparent that its JDBC answer was NOT grounded in the retrieved context, falling back to general knowledge as permitted by the system prompt.

**This validates the hallucination-prevention design:** rather than presenting Python-specific retrieved content as if it answered the Java question, the system flagged the mismatch first. However, it also reveals a **limitation**: the `found: true` / `confidence: medium` flags don't fully capture that the retrieved context was irrelevant to the actual question — confidence is based purely on embedding similarity scores, not topical/language relevance. A production improvement would be a secondary relevance-classification step or a stricter similarity threshold for cross-domain detection.

---

## Test 6: Session Memory - Initial Question

**Query:** "How do I create a class in Python?" (session_id: "test-session-1")

**Response:**
```json
{
  "question": "How do I create a class in Python?",
  "answer": "**Creating a Class in Python**\n\nclass MyClass:\n    pass\n\n**Example with Attributes and Methods** — full Person class with __init__ and greet()\n\n**Inheriting from Another Class** — Employee class extending Person using super()\n\n**Abstract Classes** — ABC module example with abstractmethod, showing TypeError when instantiating abstract class directly",
  "found": true,
  "confidence": "high",
  "chunks_used": 5,
  "sources": [
    {"question_id": "13646245", "title": "Is it possible to make abstract classes in python?", "score": 0.809},
    {"question_id": "100003", "title": "What is a metaclass in Python?", "score": 0.804},
    {"question_id": "3694371", "title": "How do I initialize the base (super) class in Python?", "score": 0.801},
    {"question_id": "38238", "title": "What are Class methods in Python for?", "score": 0.799}
  ],
  "cached": false
}
```

**Observation:** Comprehensive answer progressing from basic class syntax to inheritance to abstract classes — well-structured tutorial-style response. This is the **first message** in a session (session_id: "test-session-1") to test conversation memory in Test 7.

---

## Test 7: Session Memory - Follow-up Question (Query Rewriting)

**Query:** "How does that work with inheritance?" (session_id: "test-session-1", follow-up to Test 6)

**Response:**
```json
{
  "question": "How does that work with inheritance?",
  "answer": "### Creating a Class in Python\n[basic class syntax]\n\n### Inheritance\nInheritance is a mechanism that allows one class to inherit properties and behavior of another class...\n\n### Creating a Class with Inheritance\n[ParentClass/ChildClass example with super().__init__()]\n\n### Using `type` to Create a Class\n[dynamic class creation with type()]\n\n### Example Use Case\n[Vehicle/Car example demonstrating method overriding with super()]",
  "found": true,
  "confidence": "high",
  "chunks_used": 5,
  "sources": [
    {"question_id": "100003", "title": "What is a metaclass in Python?", "score": 0.835},
    {"question_id": "4015417", "title": "Python class inherits object", "score": 0.83},
    {"question_id": "3694371", "title": "How do I initialize the base (super) class in Python?", "score": 0.828},
    {"question_id": "13646245", "title": "Is it possible to make abstract classes in python?", "score": 0.826}
  ],
  "cached": false
}
```

**Observation — SESSION MEMORY VALIDATION:** The query "How does that work with inheritance?" is **vague on its own** ("that" has no antecedent). The query-rewriting logic prepended the previous question ("How do I create a class in Python?") to provide context, transforming it into an effective search query about class creation + inheritance.

**Result:** Retrieval scores actually **improved** compared to Test 6 (0.826-0.835 vs 0.799-0.809), and the answer correctly stayed on-topic (class creation/inheritance) rather than retrieving unrelated content for the ambiguous "that". This validates the session-memory + query-rewriting feature working as designed for natural multi-turn conversations.

---

## Test 8: Response Caching (Repeated Query)

**Query:** "How do I reverse a list in Python?" (exact repeat of Test 1)

**Response:**
```json
{
  "question": "How do I reverse a list in Python?",
  "answer": "[identical to Test 1 answer]",
  "found": true,
  "confidence": "high",
  "chunks_used": 5,
  "sources": [
    {"question_id": "529424", "title": "Traverse a list in reverse order in Python", "score": 0.869},
    {"question_id": "3940128", "title": "How can I reverse a list in python?", "score": 0.835},
    {"question_id": "931092", "title": "Reverse a string in Python", "score": 0.829},
    {"question_id": "930397", "title": "Getting the last element of a list in Python", "score": 0.799},
    {"question_id": "3476732", "title": "How to loop backwards in python?", "score": 0.786}
  ],
  "cached": true
}
```

**Observation:** `cached: true` confirms the in-memory response cache (1-hour TTL, MD5-hashed on normalized question text) correctly identified this as a repeat query and returned the stored response **without re-running embedding generation, vector search, or LLM inference**. In production, this significantly reduces latency (no Groq API call) and cost for frequently-asked questions — a common pattern in FAQ-heavy domains like programming Q&A.

---

## Summary of Observations

| Test | Topic | Found | Confidence | Avg Score | Key Insight |
|------|-------|-------|------------|-----------|-------------|
| 1 | List reversal | ✅ | high | 0.84 | Multi-source synthesis |
| 2 | List vs Tuple | ✅ | high | 0.84 | Proactive bonus context (namedtuple) |
| 3 | Exception handling | ✅ | high | 0.86 | Best practices + working example |
| 4 | Decorators | ✅ | high | 0.86 | Graceful handling of sparse retrieval (1 source) |
| 5 | Java JDBC (out-of-scope) | ✅* | medium | 0.70 | Correctly flagged language mismatch |
| 6 | Class creation | ✅ | high | 0.80 | Sets up session for Test 7 |
| 7 | Inheritance (follow-up) | ✅ | high | 0.83 | Query rewriting improved retrieval scores |
| 8 | Cache hit | ✅ | high | 0.84 | Instant response, no LLM call |

**Overall System Performance:**
- 7/8 queries retrieved highly relevant Python content (scores > 0.78)
- 1/8 queries (Test 5) correctly identified an out-of-domain question and was transparent about it
- Session memory + query rewriting successfully resolved an ambiguous follow-up question
- Caching reduces redundant compute for repeated queries

**Identified Limitations:**
- Confidence scoring is purely embedding-similarity based; doesn't account for topical/language domain mismatches (Test 5)
- With only 871/3000 chunks ingested (Gemini quota limits during initial build before switching to local embeddings), some niche topics (e.g., decorators) have sparse coverage — full ingestion would improve this