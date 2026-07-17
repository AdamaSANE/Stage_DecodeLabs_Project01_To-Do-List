# DecodeLabs Project 1: Advanced In-Memory To-Do Engine

An architectural, production-grade Python console application designed to demonstrate data management, decoupled software design, and memory efficiency. Built as part of the backend development engineering track at DecodeLabs.

## 🚀 Core Architectural Highlights

Unlike basic monolithic scripts, this engine is engineered around standard enterprise design patterns to prepare data pipelines for full-scale relational database systems.

* **Decoupled Architecture (Model-View Separation):** The data-layer logic (persistence, data schema manipulation) is strictly decoupled from the UI layer (terminal input/output), maximizing future scalability.
* **In-Memory Database Simulation:** Simulates SQL relational behavior by utilizing structured Python dictionaries (`{"id": int, "task": str}`) representing individual table rows, managed inside a central database table collection.
* **Auto-Incrementing Primary Keys:** Dynamically maps entries to sequential unique identifiers (`id`), mirroring real-world relational database record insertions.
* **Optimized Data Flow:** Leveraged the native iterator protocol using `enumerate()` for clean, Pythonic indexing without manual counter dependencies.

---

## 🛠️ System Framework (IPO Model)

The program conforms strictly to the Input-Process-Output (IPO) architecture:

1. **Input (Data Entry):** Sanitizes and validates user input string variables through the console UI layer.
2. **Process (Logic & Memory Management):** Instantiates structural records, computes incremental IDs, and commits items with an amortized O(1) runtime complexity inside the Heap memory space.
3. **Output (Display Operation):** Formats state queries dynamically using structured terminal rendering protocols.

---

## 📂 Project Structure

```text
├── the_To-Do-List.py            # Unified backend engine & terminal router
└── README.md          # System documentation
