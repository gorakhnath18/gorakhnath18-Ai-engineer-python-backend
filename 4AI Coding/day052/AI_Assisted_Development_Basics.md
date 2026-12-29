# AI Coding Assistants

## 1. What Are AI Coding Assistants?

An **AI coding assistant** is a tool that uses artificial intelligence to help people write, understand, and improve computer code.

You can give it instructions in everyday language, such as:

> Write a Python function that greets someone by name.

It may respond with:

```python
def greet(name):
    return "Hello, " + name
```

AI coding assistants can help with:

- Generating code from a description
- Completing code while you type
- Explaining unfamiliar code
- Finding possible bugs
- Suggesting improvements
- Creating tests
- Converting code between programming languages

### How to think about an AI coding assistant

Think of it as a helpful coding partner that can produce drafts quickly. It can make mistakes, misunderstand instructions, or suggest code that does not fit your project. Always review and test its work.

> **Key idea:** An AI assistant can help write code, but the programmer is responsible for understanding and checking it.

---

## 2. Code Generation vs. Code Completion

### Code generation

**Code generation** means asking an AI assistant to create a piece of code from an instruction.

**Prompt:**

> In Python, write a function that returns the largest number in a list. Return `None` if the list is empty.

**Generated code:**

```python
def largest_number(numbers):
    if not numbers:
        return None
    return max(numbers)
```

Code generation can create a function, class, script, test, or larger feature.

### Code completion

**Code completion** means getting suggestions for what to write next in code you have already started. It often happens directly in a code editor.

You begin writing:

```python
def largest_number(numbers):
    if not numbers:
```

The assistant may suggest:

```python
        return None
    return max(numbers)
```

### Main difference

| Code generation | Code completion |
|---|---|
| Creates code from an instruction | Continues code you have already started |
| Often produces a complete function or feature | Often suggests the next line or section |
| Example: “Write a function to find the largest number” | Example: suggesting what comes after `if not numbers:` |

Both kinds of assistance can produce incorrect code. Read suggestions before accepting them.

---

## 3. Prompting for Code

A **prompt** is the instruction or question you give an AI assistant. Clear prompts help the assistant understand what you want.

A useful code prompt usually includes:

1. **Goal:** What should the code do?
2. **Language:** Which programming language should it use?
3. **Inputs:** What information will the code receive?
4. **Output:** What should it return or display?
5. **Special cases:** What should happen with empty or invalid input?
6. **Constraints:** Any rules about libraries, style, or compatibility?

### Vague prompt

> Make a number function.

This prompt does not explain what the function should do or which language to use.

### Clear prompt

> In Python, write a function called `largest_number` that accepts a list of numbers and returns the largest number. Return `None` for an empty list. Include three example calls.

### Example: improving a prompt

**Unclear:**

> Write a function that checks passwords.

**Clearer:**

> In Python, write a function called `is_valid_password` that returns `True` if a password has at least 8 characters and contains at least one digit. Otherwise, return `False`. Include one valid and one invalid example.

### Useful follow-up requests

After receiving code, ask:

- “Explain each line in beginner-friendly language.”
- “What assumptions did you make?”
- “Show test cases, including an unusual case.”
- “Check this code for bugs and explain your suggestions.”
- “What happens if the input is empty?”

> **Prompting tip:** Say what the code should do, what it should receive, and what result you expect.

---

## 4. Understanding AI-Generated Code

Getting code from an AI assistant is only the beginning. You should understand what the code expects, how it works, and what it returns.

Consider this example:

```python
def largest_number(numbers):
    if not numbers:
        return None
    return max(numbers)
```

### Explanation, line by line

```python
def largest_number(numbers):
```

Defines a function named `largest_number`. The function takes one input called `numbers`.

```python
    if not numbers:
```

Checks whether `numbers` is empty. In Python, an empty list counts as false in a condition.

```python
        return None
```

If the list is empty, the function stops and returns `None`.

```python
    return max(numbers)
```

If the list is not empty, `max(numbers)` finds the largest value. The function returns that value.

### Trace the code with an example

For this call:

```python
largest_number([4, 9, 2])
```

1. The input list is `[4, 9, 2]`.
2. The list is not empty.
3. The function skips `return None`.
4. `max(numbers)` finds `9`.
5. The function returns `9`.

For this call:

```python
largest_number([])
```

1. The input list is empty.
2. The `if not numbers` condition is true.
3. The function returns `None`.
4. The function does not call `max()`.

### Questions to ask when reading code

- What inputs does the code expect?
- What does it return?
- What happens with empty or unusual input?
- Which line makes the main decision?
- Are there unfamiliar functions or libraries?
- Does the code meet the original request?

---

## 5. Testing AI-Generated Code

**Testing** means running code with selected inputs and checking whether the results are correct.

```python
print(largest_number([4, 9, 2]))  # Expected: 9
print(largest_number([-3, -8]))   # Expected: -3
print(largest_number([]))         # Expected: None
```

These examples check:

- A normal list of positive numbers
- A list of negative numbers
- An empty list

Code that runs without an error is not necessarily correct. It may still return the wrong result for some inputs. Test both common cases and edge cases.

---

## 6. A Good Workflow for Using an AI Coding Assistant

1. **Describe the task clearly.**
2. **Ask for code** in the required language.
3. **Read the code** and identify its inputs and outputs.
4. **Ask questions** about anything you do not understand.
5. **Test the code** with normal and unusual inputs.
6. **Review the result** to make sure it fits your needs.

### Final reminder

AI coding assistants are useful tools for learning and building software. Their suggestions should be reviewed, understood, and tested before you rely on them