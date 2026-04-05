"""
Question Bank Seeder
====================
Seeds 120 hardcoded interview questions (8 categories x 15 questions)
into the interview platform SQLite database.

Usage:
  cd backend
  python seed_questions.py

Or from project root:
  python -m backend.seed_questions
"""

from __future__ import annotations

import os
import sys
from typing import Dict, List

# Allow execution as `python backend/seed_questions.py` from repo root
# and as `python seed_questions.py` from backend directory.
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from backend.database import Base, SessionLocal, engine
from backend.models.category import Category
from backend.models.question import Question

# Ensure tables exist.
Base.metadata.create_all(bind=engine)


QUESTION_BANK: Dict[str, List[dict]] = {
    "JavaScript": [
        {
            "question_text": "What will `typeof null` return in JavaScript?",
            "option_a": "null",
            "option_b": "undefined",
            "option_c": "object",
            "option_d": "boolean",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "Which method is used to convert a JSON string into a JavaScript object?",
            "option_a": "JSON.stringify()",
            "option_b": "JSON.parse()",
            "option_c": "JSON.convert()",
            "option_d": "JSON.toObject()",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "What is the output of `console.log(0.1 + 0.2 === 0.3)`?",
            "option_a": "true",
            "option_b": "false",
            "option_c": "undefined",
            "option_d": "NaN",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "Which keyword declares a block-scoped variable that cannot be reassigned?",
            "option_a": "var",
            "option_b": "let",
            "option_c": "const",
            "option_d": "static",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "What does `Array.isArray([1, 2, 3])` return?",
            "option_a": "false",
            "option_b": "undefined",
            "option_c": "[1, 2, 3]",
            "option_d": "true",
            "correct_answer": "D",
            "difficulty": "easy",
        },
        {
            "question_text": "What is a closure in JavaScript?",
            "option_a": "A function that has no return value",
            "option_b": "A function bundled with its lexical environment",
            "option_c": "A method to close browser windows",
            "option_d": "A way to terminate loops",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is the output of `console.log([] == false)`?",
            "option_a": "true",
            "option_b": "false",
            "option_c": "TypeError",
            "option_d": "undefined",
            "correct_answer": "A",
            "difficulty": "medium",
        },
        {
            "question_text": "Which of the following is NOT a valid way to create a Promise?",
            "option_a": "new Promise((resolve, reject) => {})",
            "option_b": "Promise.resolve(42)",
            "option_c": "Promise.reject('error')",
            "option_d": "Promise.create((resolve) => {})",
            "correct_answer": "D",
            "difficulty": "medium",
        },
        {
            "question_text": "What does the `event.preventDefault()` method do?",
            "option_a": "Stops event propagation to parent elements",
            "option_b": "Cancels the default action associated with the event",
            "option_c": "Removes the event listener",
            "option_d": "Prevents the event from being created",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "In the event loop, which queue has higher priority - microtask or macrotask?",
            "option_a": "Macrotask queue",
            "option_b": "They have equal priority",
            "option_c": "Microtask queue",
            "option_d": "It depends on the browser",
            "correct_answer": "C",
            "difficulty": "medium",
        },
        {
            "question_text": "What is the output?\nvar a = 1;\nfunction foo() { console.log(a); var a = 2; }\nfoo();",
            "option_a": "1",
            "option_b": "2",
            "option_c": "undefined",
            "option_d": "ReferenceError",
            "correct_answer": "C",
            "difficulty": "hard",
        },
        {
            "question_text": "What does `Object.freeze()` do compared to `Object.seal()`?",
            "option_a": "freeze prevents adding properties; seal prevents all modifications",
            "option_b": "freeze prevents all modifications; seal allows editing existing properties",
            "option_c": "They are identical in behavior",
            "option_d": "freeze works on arrays only; seal works on objects only",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the output?\nconsole.log(1); setTimeout(() => console.log(2), 0); Promise.resolve().then(() => console.log(3)); console.log(4);",
            "option_a": "1 2 3 4",
            "option_b": "1 4 2 3",
            "option_c": "1 4 3 2",
            "option_d": "1 3 4 2",
            "correct_answer": "C",
            "difficulty": "hard",
        },
        {
            "question_text": "Which statement about `WeakMap` is true?",
            "option_a": "Keys can be any data type",
            "option_b": "It is iterable with for...of",
            "option_c": "Keys must be objects and are held weakly (garbage-collectable)",
            "option_d": "It has a .size property",
            "correct_answer": "C",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the Temporal Dead Zone (TDZ) in JavaScript?",
            "option_a": "The time between page load and DOMContentLoaded",
            "option_b": "The period between entering scope and the let/const declaration being processed",
            "option_c": "The time when setTimeout callbacks are queued",
            "option_d": "A zone where garbage collection is paused",
            "correct_answer": "B",
            "difficulty": "hard",
        },
    ],
    "Python": [
        {
            "question_text": "What is the output of `type([])` in Python?",
            "option_a": "<class 'array'>",
            "option_b": "<class 'list'>",
            "option_c": "<class 'tuple'>",
            "option_d": "<class 'set'>",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "Which keyword is used to define a function in Python?",
            "option_a": "function",
            "option_b": "func",
            "option_c": "def",
            "option_d": "lambda",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "What does `len('Hello')` return?",
            "option_a": "4",
            "option_b": "5",
            "option_c": "6",
            "option_d": "Error",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "Which of these is an immutable data type in Python?",
            "option_a": "list",
            "option_b": "dict",
            "option_c": "set",
            "option_d": "tuple",
            "correct_answer": "D",
            "difficulty": "easy",
        },
        {
            "question_text": "What is the output of `bool('')` in Python?",
            "option_a": "True",
            "option_b": "False",
            "option_c": "None",
            "option_d": "Error",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "What is a list comprehension equivalent of: list(filter(lambda x: x > 5, [2, 4, 6, 8]))?",
            "option_a": "[x for x in [2,4,6,8] if x > 5]",
            "option_b": "[x > 5 for x in [2,4,6,8]]",
            "option_c": "[x if x > 5 for x in [2,4,6,8]]",
            "option_d": "[filter(x > 5) for x in [2,4,6,8]]",
            "correct_answer": "A",
            "difficulty": "medium",
        },
        {
            "question_text": "What does the `*args` parameter do in a function definition?",
            "option_a": "Accepts keyword arguments as a dictionary",
            "option_b": "Accepts a fixed number of arguments",
            "option_c": "Accepts a variable number of positional arguments as a tuple",
            "option_d": "Unpacks a list into separate arguments",
            "correct_answer": "C",
            "difficulty": "medium",
        },
        {
            "question_text": "What is the output of `[1, 2, 3] + [4, 5]`?",
            "option_a": "[5, 7, 3]",
            "option_b": "[1, 2, 3, 4, 5]",
            "option_c": "Error",
            "option_d": "[[1,2,3], [4,5]]",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is a decorator in Python?",
            "option_a": "A class that decorates UI elements",
            "option_b": "A function that takes another function and extends its behavior without modifying it",
            "option_c": "A module for adding CSS to web apps",
            "option_d": "A type of comment for documentation",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "Which methods make a class iterable in Python?",
            "option_a": "__next__() only",
            "option_b": "__iter__() and __next__()",
            "option_c": "__loop__()",
            "option_d": "__each__()",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is the GIL (Global Interpreter Lock) in CPython?",
            "option_a": "A lock that prevents multiple files from being opened simultaneously",
            "option_b": "A mutex that allows only one thread to execute Python bytecode at a time",
            "option_c": "A security feature that prevents global variable access",
            "option_d": "A garbage collection mechanism",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the output?\na = [1, 2, 3]\nb = a\nb.append(4)\nprint(a)",
            "option_a": "[1, 2, 3]",
            "option_b": "[1, 2, 3, 4]",
            "option_c": "Error",
            "option_d": "[4]",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "How does a generator differ from a regular function in Python?",
            "option_a": "It uses return and stores all values in memory",
            "option_b": "It uses yield and produces values lazily one at a time",
            "option_c": "It can only generate numbers",
            "option_d": "It runs in a separate thread",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the output?\ndef foo(a=[]):\n    a.append(1)\n    return a\nprint(foo())\nprint(foo())",
            "option_a": "[1] and [1]",
            "option_b": "[1] and [1, 1]",
            "option_c": "Error",
            "option_d": "[] and [1]",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the difference between `deepcopy` and `copy` (shallow copy)?",
            "option_a": "There is no difference",
            "option_b": "deepcopy copies the object and all nested objects recursively; shallow copy only copies the top-level",
            "option_c": "copy is faster because it copies everything; deepcopy copies selectively",
            "option_d": "deepcopy works only on strings",
            "correct_answer": "B",
            "difficulty": "hard",
        },
    ],
    "OOP": [
        {
            "question_text": "Which OOP principle refers to hiding internal implementation details?",
            "option_a": "Inheritance",
            "option_b": "Polymorphism",
            "option_c": "Encapsulation",
            "option_d": "Abstraction",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "What is inheritance in OOP?",
            "option_a": "Creating multiple objects from a class",
            "option_b": "A mechanism where a new class derives properties from an existing class",
            "option_c": "Hiding data from other classes",
            "option_d": "Having multiple methods with the same name",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "Which concept allows a method to behave differently based on the object calling it?",
            "option_a": "Encapsulation",
            "option_b": "Inheritance",
            "option_c": "Polymorphism",
            "option_d": "Composition",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "What is a constructor in OOP?",
            "option_a": "A method that destroys an object",
            "option_b": "A special method automatically called when an object is created",
            "option_c": "A static method that cannot access instance variables",
            "option_d": "A method that returns the class name",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "Which access modifier makes a member accessible only within the same class?",
            "option_a": "public",
            "option_b": "protected",
            "option_c": "private",
            "option_d": "default",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "What is the difference between an abstract class and an interface?",
            "option_a": "Abstract classes can have implemented methods; interfaces traditionally cannot",
            "option_b": "Interfaces can have constructors; abstract classes cannot",
            "option_c": "There is no difference",
            "option_d": "Abstract classes support multiple inheritance; interfaces do not",
            "correct_answer": "A",
            "difficulty": "medium",
        },
        {
            "question_text": "What is method overloading?",
            "option_a": "Redefining a parent class method in a child class",
            "option_b": "Multiple methods with the same name but different parameters in the same class",
            "option_c": "Calling a method inside itself",
            "option_d": "Making a method private",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is the 'S' in SOLID principles?",
            "option_a": "Substitution Principle",
            "option_b": "Single Responsibility Principle",
            "option_c": "Segregation Principle",
            "option_d": "Static Principle",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is composition in OOP?",
            "option_a": "A class inheriting from multiple parents",
            "option_b": "Building complex objects by combining simpler objects (has-a relationship)",
            "option_c": "Writing multiple constructors in one class",
            "option_d": "A design pattern for composing UI",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is the Liskov Substitution Principle?",
            "option_a": "Objects should depend on abstractions",
            "option_b": "A class should have only one reason to change",
            "option_c": "Subclass objects should be replaceable for superclass objects without breaking the program",
            "option_d": "Interfaces should be client-specific",
            "correct_answer": "C",
            "difficulty": "medium",
        },
        {
            "question_text": "What is the diamond problem in OOP?",
            "option_a": "A memory leak from circular references",
            "option_b": "Ambiguity when a class inherits from two classes sharing a common ancestor",
            "option_c": "A problem with diamond-shaped data structures",
            "option_d": "A performance issue with nested loops",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "Which design pattern ensures a class has only one instance?",
            "option_a": "Factory Pattern",
            "option_b": "Observer Pattern",
            "option_c": "Singleton Pattern",
            "option_d": "Strategy Pattern",
            "correct_answer": "C",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the Dependency Inversion Principle?",
            "option_a": "High-level modules should depend on low-level modules directly",
            "option_b": "Both high-level and low-level modules should depend on abstractions",
            "option_c": "Dependencies should be inverted in memory",
            "option_d": "All dependencies should be removed",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the Observer design pattern?",
            "option_a": "A pattern where one object creates others",
            "option_b": "A pattern where an object notifies dependents of state changes",
            "option_c": "A pattern that restricts instantiation",
            "option_d": "A pattern providing a simplified interface to a complex system",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "Why is 'composition over inheritance' often recommended?",
            "option_a": "Composition is always faster",
            "option_b": "Inheritance doesn't work in modern languages",
            "option_c": "Composition gives greater flexibility, avoids tight coupling and fragile base class problems",
            "option_d": "Composition uses less memory",
            "correct_answer": "C",
            "difficulty": "hard",
        },
    ],
    "Data Structures": [
        {
            "question_text": "What is the time complexity of accessing an array element by index?",
            "option_a": "O(n)",
            "option_b": "O(log n)",
            "option_c": "O(1)",
            "option_d": "O(n^2)",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "Which data structure follows LIFO (Last In, First Out)?",
            "option_a": "Queue",
            "option_b": "Stack",
            "option_c": "Linked List",
            "option_d": "Array",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "Which data structure follows FIFO (First In, First Out)?",
            "option_a": "Stack",
            "option_b": "Tree",
            "option_c": "Queue",
            "option_d": "Graph",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "In a singly linked list, each node contains what?",
            "option_a": "Data and a pointer to the previous node",
            "option_b": "Data and a pointer to the next node",
            "option_c": "Only data",
            "option_d": "Data and pointers to both next and previous",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "What is the maximum number of children a binary tree node can have?",
            "option_a": "1",
            "option_b": "2",
            "option_c": "3",
            "option_d": "Unlimited",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "What is the average time complexity of hash table operations (search, insert, delete)?",
            "option_a": "O(n)",
            "option_b": "O(log n)",
            "option_c": "O(1)",
            "option_d": "O(n log n)",
            "correct_answer": "C",
            "difficulty": "medium",
        },
        {
            "question_text": "Which BST traversal gives nodes in sorted ascending order?",
            "option_a": "Pre-order",
            "option_b": "Post-order",
            "option_c": "In-order",
            "option_d": "Level-order",
            "correct_answer": "C",
            "difficulty": "medium",
        },
        {
            "question_text": "What is the worst-case time complexity of inserting into an unbalanced BST?",
            "option_a": "O(1)",
            "option_b": "O(log n)",
            "option_c": "O(n)",
            "option_d": "O(n log n)",
            "correct_answer": "C",
            "difficulty": "medium",
        },
        {
            "question_text": "Which data structure is best for implementing a priority queue?",
            "option_a": "Array",
            "option_b": "Linked List",
            "option_c": "Heap",
            "option_d": "Stack",
            "correct_answer": "C",
            "difficulty": "medium",
        },
        {
            "question_text": "How is a graph typically represented in memory?",
            "option_a": "Only as an adjacency matrix",
            "option_b": "Only as an adjacency list",
            "option_c": "As either an adjacency matrix or an adjacency list",
            "option_d": "As a binary tree",
            "correct_answer": "C",
            "difficulty": "medium",
        },
        {
            "question_text": "What is the time complexity of building a heap from an unsorted array?",
            "option_a": "O(n log n)",
            "option_b": "O(n^2)",
            "option_c": "O(n)",
            "option_d": "O(log n)",
            "correct_answer": "C",
            "difficulty": "hard",
        },
        {
            "question_text": "What is a Trie data structure primarily used for?",
            "option_a": "Sorting integers efficiently",
            "option_b": "Efficient string retrieval and prefix-based searching",
            "option_c": "Implementing stack operations",
            "option_d": "Balancing binary trees",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "In a Red-Black tree, what ensures approximate balance?",
            "option_a": "All leaves must be red",
            "option_b": "Every root-to-null path has the same number of black nodes",
            "option_c": "The root must be red",
            "option_d": "Red nodes must have red children",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the amortized time complexity of appending to a dynamic array?",
            "option_a": "O(n)",
            "option_b": "O(log n)",
            "option_c": "O(1)",
            "option_d": "O(n^2)",
            "correct_answer": "C",
            "difficulty": "hard",
        },
        {
            "question_text": "What is a hash collision and how is it resolved?",
            "option_a": "Two keys produce the same hash; resolved by chaining or open addressing",
            "option_b": "Two identical values; resolved by deleting duplicates",
            "option_c": "Hash table running out of memory; resolved by compression",
            "option_d": "Two threads accessing simultaneously; resolved by locking",
            "correct_answer": "A",
            "difficulty": "hard",
        },
    ],
    "Algorithms": [
        {
            "question_text": "What is the time complexity of binary search?",
            "option_a": "O(n)",
            "option_b": "O(n^2)",
            "option_c": "O(log n)",
            "option_d": "O(1)",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "Which sorting algorithm has O(n log n) average-case time complexity?",
            "option_a": "Bubble Sort",
            "option_b": "Selection Sort",
            "option_c": "Merge Sort",
            "option_d": "Insertion Sort",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "What does Big O notation describe?",
            "option_a": "The exact runtime in seconds",
            "option_b": "The upper bound of an algorithm's growth rate",
            "option_c": "The minimum memory needed",
            "option_d": "The number of lines of code",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "What is the worst-case time complexity of linear search?",
            "option_a": "O(1)",
            "option_b": "O(log n)",
            "option_c": "O(n)",
            "option_d": "O(n^2)",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "Which technique solves problems by breaking them into smaller sub-problems of the same type?",
            "option_a": "Greedy",
            "option_b": "Dynamic Programming",
            "option_c": "Divide and Conquer / Recursion",
            "option_d": "Brute Force",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "What is the worst-case time complexity of QuickSort?",
            "option_a": "O(n log n)",
            "option_b": "O(n)",
            "option_c": "O(n^2)",
            "option_d": "O(log n)",
            "correct_answer": "C",
            "difficulty": "medium",
        },
        {
            "question_text": "Which graph traversal algorithm uses a queue?",
            "option_a": "DFS",
            "option_b": "BFS",
            "option_c": "Dijkstra's",
            "option_d": "Bellman-Ford",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is the key idea behind Dynamic Programming?",
            "option_a": "Always pick the locally optimal choice",
            "option_b": "Store results of overlapping sub-problems to avoid redundant computation",
            "option_c": "Divide the problem and merge results",
            "option_d": "Try every possible solution",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "Which algorithm finds shortest path in a weighted graph with non-negative edges?",
            "option_a": "DFS",
            "option_b": "BFS",
            "option_c": "Dijkstra's Algorithm",
            "option_d": "Kruskal's Algorithm",
            "correct_answer": "C",
            "difficulty": "medium",
        },
        {
            "question_text": "What is the space complexity of Merge Sort?",
            "option_a": "O(1)",
            "option_b": "O(log n)",
            "option_c": "O(n)",
            "option_d": "O(n^2)",
            "correct_answer": "C",
            "difficulty": "medium",
        },
        {
            "question_text": "What is the time complexity of naive recursive Fibonacci (without memoization)?",
            "option_a": "O(n)",
            "option_b": "O(n^2)",
            "option_c": "O(2^n)",
            "option_d": "O(n log n)",
            "correct_answer": "C",
            "difficulty": "hard",
        },
        {
            "question_text": "Which problem is a classic Greedy algorithm example?",
            "option_a": "0/1 Knapsack",
            "option_b": "Longest Common Subsequence",
            "option_c": "Activity Selection / Interval Scheduling",
            "option_d": "Matrix Chain Multiplication",
            "correct_answer": "C",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the lower bound for comparison-based sorting?",
            "option_a": "O(n)",
            "option_b": "O(n log n)",
            "option_c": "O(n^2)",
            "option_d": "O(log n)",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is memoization?",
            "option_a": "A technique to optimize space by compressing data",
            "option_b": "Caching results of expensive function calls to reuse for same inputs",
            "option_c": "A memory allocation technique for dynamic arrays",
            "option_d": "A method for sorting data in memory",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "Which of these problems is NP-Complete?",
            "option_a": "Binary Search",
            "option_b": "Merge Sort",
            "option_c": "Travelling Salesman Problem",
            "option_d": "Dijkstra's Shortest Path",
            "correct_answer": "C",
            "difficulty": "hard",
        },
    ],
    "Database & SQL": [
        {
            "question_text": "Which SQL command retrieves data from a database?",
            "option_a": "GET",
            "option_b": "FETCH",
            "option_c": "SELECT",
            "option_d": "RETRIEVE",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "What does the PRIMARY KEY constraint ensure?",
            "option_a": "Column can have duplicates",
            "option_b": "Each value is unique and not null",
            "option_c": "Column is indexed for faster search",
            "option_d": "Column references another table",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "Which SQL clause filters rows?",
            "option_a": "HAVING",
            "option_b": "WHERE",
            "option_c": "GROUP BY",
            "option_d": "ORDER BY",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "Which JOIN returns only matching rows from both tables?",
            "option_a": "LEFT JOIN",
            "option_b": "RIGHT JOIN",
            "option_c": "INNER JOIN",
            "option_d": "FULL OUTER JOIN",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "What does SQL stand for?",
            "option_a": "Strong Query Language",
            "option_b": "Structured Query Language",
            "option_c": "Simple Query Logic",
            "option_d": "Standard Question Language",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "What is the difference between WHERE and HAVING?",
            "option_a": "No difference",
            "option_b": "WHERE filters before grouping; HAVING filters after grouping",
            "option_c": "HAVING filters before grouping; WHERE after",
            "option_d": "WHERE is for SELECT; HAVING is for INSERT",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What does ACID 'Atomicity' guarantee?",
            "option_a": "Data is always consistent",
            "option_b": "A transaction is fully completed or fully rolled back",
            "option_c": "Transactions don't interfere with each other",
            "option_d": "Data survives crashes",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is database normalization?",
            "option_a": "Making all data uppercase",
            "option_b": "Organizing data to reduce redundancy through table decomposition",
            "option_c": "Encrypting all columns",
            "option_d": "Compressing storage",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is a foreign key?",
            "option_a": "A key used to encrypt data",
            "option_b": "A field referencing the primary key in another table",
            "option_c": "A key from a different database",
            "option_d": "A column storing only unique values",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "Which SQL function returns the number of rows?",
            "option_a": "SUM()",
            "option_b": "TOTAL()",
            "option_c": "COUNT()",
            "option_d": "NUM()",
            "correct_answer": "C",
            "difficulty": "medium",
        },
        {
            "question_text": "What is a database index and its trade-off?",
            "option_a": "Speeds up INSERT; slows SELECT",
            "option_b": "Speeds up SELECT; increases storage and slows INSERT/UPDATE",
            "option_c": "Reduces storage; slows all operations",
            "option_d": "Encrypts columns with minimal overhead",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the difference between clustered and non-clustered index?",
            "option_a": "Clustered sorts actual data rows; non-clustered creates a separate pointer structure",
            "option_b": "Non-clustered sorts data; clustered creates pointers",
            "option_c": "No difference in modern databases",
            "option_d": "Clustered works only on primary keys",
            "correct_answer": "A",
            "difficulty": "hard",
        },
        {
            "question_text": "What is a deadlock in database systems?",
            "option_a": "Query taking too long",
            "option_b": "Two+ transactions waiting for each other's locks, creating a cycle",
            "option_c": "Database running out of storage",
            "option_d": "Table having too many indexes",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the key difference between SQL and NoSQL databases?",
            "option_a": "SQL is faster; NoSQL is slower",
            "option_b": "SQL uses structured tables with fixed schemas; NoSQL uses flexible schemas",
            "option_c": "NoSQL doesn't support queries",
            "option_d": "SQL is only for small datasets",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What does 'Isolation' in ACID mean?",
            "option_a": "Each transaction runs on a separate server",
            "option_b": "Concurrent transactions execute as if run sequentially, without interference",
            "option_c": "Data is isolated in separate tables",
            "option_d": "Each user has their own database copy",
            "correct_answer": "B",
            "difficulty": "hard",
        },
    ],
    "Networking": [
        {
            "question_text": "What does HTTP stand for?",
            "option_a": "HyperText Transfer Protocol",
            "option_b": "High Transfer Text Protocol",
            "option_c": "HyperText Transmission Protocol",
            "option_d": "Hyper Transfer Text Process",
            "correct_answer": "A",
            "difficulty": "easy",
        },
        {
            "question_text": "Which HTTP method retrieves data from a server?",
            "option_a": "POST",
            "option_b": "PUT",
            "option_c": "GET",
            "option_d": "DELETE",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "What does DNS do?",
            "option_a": "Manages database connections",
            "option_b": "Translates domain names to IP addresses",
            "option_c": "Hosts websites",
            "option_d": "Manages network nodes",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "What HTTP status code means 'Not Found'?",
            "option_a": "200",
            "option_b": "301",
            "option_c": "404",
            "option_d": "500",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "What is the default port for HTTPS?",
            "option_a": "80",
            "option_b": "443",
            "option_c": "8080",
            "option_d": "3000",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "What is the key difference between TCP and UDP?",
            "option_a": "TCP is faster; UDP is reliable",
            "option_b": "TCP is connection-oriented and reliable; UDP is connectionless and faster",
            "option_c": "UDP supports encryption; TCP does not",
            "option_d": "No functional difference",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is a REST API?",
            "option_a": "A database management system",
            "option_b": "An architectural style using HTTP methods and stateless communication",
            "option_c": "A programming language for servers",
            "option_d": "An encryption protocol",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "Where are cookies vs sessions stored?",
            "option_a": "Cookies on server; sessions on client",
            "option_b": "Cookies on client; sessions on server",
            "option_c": "They are the same",
            "option_d": "Both on server",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "Which HTTP status code range indicates client errors?",
            "option_a": "1xx",
            "option_b": "2xx",
            "option_c": "3xx",
            "option_d": "4xx",
            "correct_answer": "D",
            "difficulty": "medium",
        },
        {
            "question_text": "What does CORS stand for and what does it solve?",
            "option_a": "Cross-Origin Resource Sharing - allows controlled access from different domains",
            "option_b": "Common Object Request Service - manages API calls",
            "option_c": "Cross-Origin Request Security - encrypts requests",
            "option_d": "Central Origin Resource Server - caches responses",
            "correct_answer": "A",
            "difficulty": "medium",
        },
        {
            "question_text": "How many layers does the OSI model have?",
            "option_a": "4",
            "option_b": "5",
            "option_c": "7",
            "option_d": "8",
            "correct_answer": "C",
            "difficulty": "hard",
        },
        {
            "question_text": "What happens during a TCP three-way handshake?",
            "option_a": "Client sends data, server ACKs, client confirms",
            "option_b": "Client sends SYN, server sends SYN-ACK, client sends ACK",
            "option_c": "Server sends SYN, client sends ACK, server sends FIN",
            "option_d": "Client sends GET, server sends 200, client sends CLOSE",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is a key improvement of HTTP/2 over HTTP/1.1?",
            "option_a": "HTTP/2 uses UDP",
            "option_b": "HTTP/2 supports multiplexing, header compression, and server push",
            "option_c": "HTTP/1.1 is more secure",
            "option_d": "No practical difference",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "How does WebSocket differ from HTTP?",
            "option_a": "WebSocket is a newer version of HTTP",
            "option_b": "WebSocket provides full-duplex persistent communication; HTTP is request-response",
            "option_c": "HTTP supports real-time; WebSocket does not",
            "option_d": "WebSocket only works over UDP",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is a CDN (Content Delivery Network)?",
            "option_a": "A central server storing all data",
            "option_b": "A distributed server network that caches content close to users geographically",
            "option_c": "A database for content management",
            "option_d": "A DNS replacement",
            "correct_answer": "B",
            "difficulty": "hard",
        },
    ],
    "Operating Systems": [
        {
            "question_text": "What is the primary function of an operating system?",
            "option_a": "To compile code",
            "option_b": "To manage hardware resources and provide services to applications",
            "option_c": "To connect to the internet",
            "option_d": "To create user interfaces only",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "What is the difference between a process and a thread?",
            "option_a": "A process is lighter than a thread",
            "option_b": "A thread is an independent program",
            "option_c": "A process is independent; a thread shares its process's memory",
            "option_d": "No difference",
            "correct_answer": "C",
            "difficulty": "easy",
        },
        {
            "question_text": "What is RAM?",
            "option_a": "Permanent file storage",
            "option_b": "Volatile fast memory for data currently in use",
            "option_c": "A type of CPU cache",
            "option_d": "Read-only BIOS memory",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "Which of these is a CPU scheduling algorithm?",
            "option_a": "Quick Sort",
            "option_b": "Round Robin",
            "option_c": "Binary Search",
            "option_d": "Dijkstra's Algorithm",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "What is a system call?",
            "option_a": "A phone call by the sysadmin",
            "option_b": "An interface for processes to request OS kernel services",
            "option_c": "A function call between programs",
            "option_d": "A network request",
            "correct_answer": "B",
            "difficulty": "easy",
        },
        {
            "question_text": "What is a deadlock?",
            "option_a": "A process finishing execution",
            "option_b": "Two+ processes blocked forever, each waiting for the other's resource",
            "option_c": "CPU at 100% utilization",
            "option_d": "A process crash",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What are the four Coffman conditions for deadlock?",
            "option_a": "Speed, Memory, CPU, I/O",
            "option_b": "Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait",
            "option_c": "Starvation, Priority, Aging, Scheduling",
            "option_d": "Read, Write, Execute, Delete",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is virtual memory?",
            "option_a": "Extra physical RAM",
            "option_b": "A technique using disk space to extend available memory beyond physical RAM",
            "option_c": "Memory for virtual machines only",
            "option_d": "CPU cache memory",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is the difference between a mutex and a semaphore?",
            "option_a": "They are identical",
            "option_b": "Mutex is binary for single access; semaphore is a counter allowing multiple accesses",
            "option_c": "Semaphore is binary; mutex allows multiple",
            "option_d": "Mutex for threads only; semaphore for processes only",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is context switching?",
            "option_a": "Switching between OSes",
            "option_b": "Saving one process's state and loading another's for CPU execution",
            "option_c": "Switching between user and kernel mode",
            "option_d": "Changing process priority",
            "correct_answer": "B",
            "difficulty": "medium",
        },
        {
            "question_text": "What is thrashing?",
            "option_a": "CPU overheating",
            "option_b": "System spending more time page-swapping than executing processes",
            "option_c": "Too many threads created",
            "option_d": "Disk space running out",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the difference between preemptive and non-preemptive scheduling?",
            "option_a": "Preemptive lets OS interrupt running processes; non-preemptive lets them run to completion",
            "option_b": "Non-preemptive is always faster",
            "option_c": "Preemptive doesn't use time slicing",
            "option_d": "No practical difference",
            "correct_answer": "A",
            "difficulty": "hard",
        },
        {
            "question_text": "What is a page fault?",
            "option_a": "A web page error",
            "option_b": "Accessing a memory page not in physical RAM, triggering a disk load",
            "option_c": "A missing page in a book",
            "option_d": "A hardware memory failure",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the Banker's Algorithm used for?",
            "option_a": "Encrypting financial transactions",
            "option_b": "Deadlock avoidance - checks if granting a request keeps the system in a safe state",
            "option_c": "Priority-based scheduling",
            "option_d": "File system allocation",
            "correct_answer": "B",
            "difficulty": "hard",
        },
        {
            "question_text": "What is the difference between user mode and kernel mode?",
            "option_a": "User mode runs faster",
            "option_b": "User mode has restricted hardware access; kernel mode has unrestricted access",
            "option_c": "Kernel mode is for networking only",
            "option_d": "No difference in modern OSes",
            "correct_answer": "B",
            "difficulty": "hard",
        },
    ],
}


def _resolve_correct_answer(question: dict) -> str:
    """Convert A/B/C/D answers to the actual option text."""
    answer = str(question.get("correct_answer", "")).strip()
    option_by_letter = {
        "A": question.get("option_a"),
        "B": question.get("option_b"),
        "C": question.get("option_c"),
        "D": question.get("option_d"),
    }
    return option_by_letter.get(answer.upper()) or answer


def _validate_question_bank() -> None:
    expected_categories = 8
    expected_questions_per_category = 15
    if len(QUESTION_BANK) != expected_categories:
        raise ValueError(
            f"Expected {expected_categories} categories, got {len(QUESTION_BANK)}."
        )
    for category_name, questions in QUESTION_BANK.items():
        if len(questions) != expected_questions_per_category:
            raise ValueError(
                f"Category '{category_name}' has {len(questions)} questions; "
                f"expected {expected_questions_per_category}."
            )


def seed() -> None:
    _validate_question_bank()

    db = SessionLocal()
    try:
        categories_created = 0
        questions_created = 0
        skipped = 0

        for category_name, questions in QUESTION_BANK.items():
            category = db.query(Category).filter(Category.name == category_name).first()
            if not category:
                category = Category(
                    name=category_name,
                    description=f"Auto-seeded category: {category_name}",
                )
                db.add(category)
                db.flush()
                categories_created += 1
                print(f"[created] category: {category_name}")
            else:
                print(f"[exists]   category: {category_name}")

            for q in questions:
                existing = (
                    db.query(Question)
                    .filter(
                        Question.question_text == q["question_text"],
                        Question.topic == category_name,
                    )
                    .first()
                )
                if existing:
                    skipped += 1
                    continue

                db.add(
                    Question(
                        category=category_name,
                        topic=category_name,
                        question_type="mcq",
                        question_text=q["question_text"],
                        option_a=q["option_a"],
                        option_b=q["option_b"],
                        option_c=q["option_c"],
                        option_d=q["option_d"],
                        correct_answer=_resolve_correct_answer(q),
                    )
                )
                questions_created += 1

        db.commit()

        print("\n" + "=" * 58)
        print("Question seeding complete")
        print(f"Categories created : {categories_created}")
        print(f"Questions created  : {questions_created}")
        print(f"Duplicates skipped : {skipped}")
        print(f"Total processed    : {questions_created + skipped}")
        print("=" * 58 + "\n")
    except Exception as exc:
        db.rollback()
        print("\nError while seeding questions.")
        print(f"Details: {exc}\n")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    print("\n" + "=" * 58)
    print("Interview Platform - Question Bank Seeder")
    print("8 categories x 15 questions = 120 total")
    print("=" * 58 + "\n")
    seed()
