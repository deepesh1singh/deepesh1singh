# Deepesh Singh

**Final-year Computer Science student at IIT Kharagpur · Software Engineering · AI/ML Research**

I build and evaluate systems across **LLM inference, agentic AI, large-scale data engineering, information retrieval, and performance-critical software**. My work combines hands-on systems implementation with empirical benchmarking: profiling latency and memory, testing correctness, and measuring trade-offs rather than relying on assumptions.

[LinkedIn](https://www.linkedin.com/in/deepesh-singh-05846b240/) · [Codeforces (Expert, 1674)](https://codeforces.com/profile/deepesh1singh) · [Email](mailto:deepesh002singh@gmail.com)

---

## What I work on

<div align="left">

**01 · AI & Machine Learning**  
Model development, deep learning, NLP, speech intelligence, anomaly detection and rigorous model evaluation.

**02 · LLM & Agentic Systems**  
Transformer inference, KV caching, continuous batching, RAG, tool-using agents, LLM-as-a-judge and AI safety.

**03 · Data & ML Platforms**  
Distributed processing, streaming ingestion, lakehouse architecture, feature pipelines and production-oriented analytics.

**04 · Backend & Distributed Systems**  
API design, asynchronous services, concurrency, networking, persistence, replication and fault handling.

**05 · Performance & Computer Systems**  
GPU profiling, latency/throughput analysis, memory efficiency, cache optimization, RISC-V and gem5.

**06 · Algorithms & Problem Solving**  
Data structures, algorithm design, complexity analysis and competitive programming.

</div>

## Selected projects

### AI, LLMs & Machine Learning

<details open>
<summary><strong>LLM Inference Engine</strong> · Transformer serving & GPU performance</summary>

[Repository ↗](https://github.com/deepesh1singh/LLM-Inference-Engine)

Built a from-scratch GPT-2 inference stack with KV caching, paged KV memory, continuous batching and asynchronous FastAPI serving.

**Measured results:** `2.22×` decode speedup · `118×` batched throughput · `8.7×` lower KV memory · `11.1×` serving throughput · 122 tests.
</details>

<details>
<summary><strong>vLLM vs Transformers Performance Lab</strong> · Reproducible inference benchmarking</summary>

[Repository ↗](https://github.com/deepesh1singh/vLLM-vs-Transformers-Benchmark-Framework)

Benchmarked Transformers and vLLM across static and continuous batching, heterogeneous prompts, streaming and concurrent workloads. Evaluated TTFT, inter-token latency, throughput, GPU memory, power, energy and stability.

**Optimization highlight:** length bucketing reduced padding from `57.8%` to `5.3%`.
</details>

<details>
<summary><strong>PromptGuard</strong> · Hybrid prompt-injection detection</summary>

[Repository ↗](https://github.com/deepesh1singh/PromptGuard-Hybrid-ML-Based-Prompt-Injection-Detection)

Combined explainable rules, word/character TF-IDF classifiers and a stacked hybrid detector, exposed through FastAPI for RAG and agent guardrails.

**Evaluation:** `0.929 F1` · `0.978 ROC-AUC` · zero false positives on the documented test split.
</details>

<details>
<summary><strong>Legal Document Verification</strong> · Neuro-symbolic AI & LLM evaluation</summary>

[Repository ↗](https://github.com/deepesh1singh/Legal-Document-Verification)

Developed a three-stage pipeline that converts US tax statutes into variables, predicates, rules and supporting spans; also built gold Prolog extraction and LLM-as-a-judge evaluation.

**Scale:** 29 statute units · 193 variables · 153 predicates · 108 generated rules · 190 gold rules · 1,091 judged pairs.
</details>

<details>
<summary><strong>Scalable Big Data Analytics & AI Platform</strong> · 700K-review lakehouse</summary>

[Repository ↗](https://github.com/deepesh1singh/Scalable-Big-Data-Analytics-AI-Platform)

Built an end-to-end Databricks workflow using Auto Loader, PySpark, Delta Lake medallion layers, MLflow, model serving and a tool-calling LLM agent.

**Scale & evaluation:** 700,000 Yelp reviews · sentiment ROC-AUC `0.935` · optimized distributed joins and workload execution.
</details>

<details>
<summary><strong>Agentic AI Financial Data Pipeline</strong> · Data-quality agents & orchestration</summary>

[Repository ↗](https://github.com/deepesh1singh/Agentic-AI-Powered-Financial-Data-Pipeline)

Implemented LangChain/LangGraph agents for data-quality triage, schema evolution and PySpark/Delta Lake pipeline orchestration.

**Engineering:** TDD-first transformations · pytest + Hypothesis · 40+ tests · audit trails · idempotent patterns.
</details>

<details>
<summary><strong>Cross-Encoder Early-Exit Re-ranking</strong> · Efficient information retrieval</summary>

[Repository ↗](https://github.com/deepesh1singh/cross-encoder-early-exit-reranking)

Explored similarity-based early-exit strategies for transformer cross-encoder ranking, including BM25 candidate generation, in-domain/out-of-domain evaluation and inference-cost analysis.
</details>

<details>
<summary><strong>Speech Emotion Recognition</strong> · Cross-cultural speech ML</summary>

[Repository ↗](https://github.com/deepesh1singh/Speech-Emotion-Recognition-using-CNN-on-Cross-Cultural-Audio-Data)

Built a CNN classifier using European and Indian audio datasets, actor-aware splits, mel-spectrogram features and test-time augmentation.

**Documented result:** `86.52%` test accuracy across 9 emotion classes.
</details>

### Systems, Backend & Performance Engineering

<details>
<summary><strong>Concurrent Key-Value Store</strong> · C++20, networking & persistence</summary>

[Repository ↗](https://github.com/deepesh1singh/Concurrent-Key-Value-Store)

Engineered an in-memory store with a TCP protocol, thread pool, write-ahead log, snapshots, TTL expiry, epoll I/O and leader–replica replication.

**Focus:** concurrency · durability · recovery · networking · memory management.
</details>

<details>
<summary><strong>Limit Order Book Matching Engine</strong> · Low-latency financial systems</summary>

[Repository ↗](https://github.com/deepesh1singh/Limit-Order-Book-Matching-Engine)

Implemented a C++20 price-time-priority matching engine with advanced order types, concurrent ingestion, replay, statistics and benchmarking.

**Focus:** correctness-first design · property-based fuzzing · sanitizers · latency percentiles · throughput.
</details>

<details>
<summary><strong>High-Performance Financial Data Processing</strong> · Python, Polars & C++</summary>

[Repository ↗](https://github.com/deepesh1singh/High-Performance-Financial-Data-Processing)

Compared Python, NumPy, Polars and C++ on trade/quote as-of joins and financial analytics, with correctness validation.

**At 2M trades:** C++ was `15.5×` faster and used `3.7×` less memory than pure Python.
</details>

<details>
<summary><strong>KTP KSocket</strong> · Reliable transport over UDP</summary>

[Repository ↗](https://github.com/deepesh1singh/Custom-Network-Transport-Protocol-with-Sliding-Window-over-UDP)

Built a socket-like reliable transport protocol using sliding windows, ACKs, retransmissions, sequence numbers and shared-memory coordination.

**Focus:** POSIX IPC · multithreading · protocol design · fault handling.
</details>

<details>
<summary><strong>Approximate Nearest-Neighbour Search</strong> · FAISS, LSH & HNSW</summary>

[Repository ↗](https://github.com/deepesh1singh/Approximate-Nearest-Neighbor-Search-Implementation-with-LSH-and-HNSW)

Implemented LSH and HNSW retrieval over ResNet-18 image embeddings and compared them with exact L2 search.

**Focus:** Recall@k · query latency · index-build trade-offs.
</details>

<details>
<summary><strong>Cache-Aware Optimization with gem5/RISC-V</strong> · Architecture & profiling</summary>

[Repository ↗](https://github.com/deepesh1singh/Cache-Aware-Performance-Optimization-using-gem5-and-RISC-V)

Automated cache-configuration sweeps and workload analysis using gem5 and RISC-V benchmarks.

**Focus:** cache size · associativity · hit rates · execution time · Pareto trade-offs.
</details>

## More projects

A few more experiments and builds across research, systems and full-stack engineering:

- **Cryptanalysis & ML:** [Hybrid CNN–LSTM Differential Distinguishers](https://github.com/deepesh1singh/Hybrid-CNN-LSTM-differential-distinguisher-for-ASCON-ACE-SIMECK-LLBC-and-future-ciphers) — neural distinguishers for reduced-round lightweight ciphers.
- **Large-scale NLP:** [Multi-Label Text Classification](https://github.com/deepesh1singh/Large-Scale-Multi-Label-Text-Classification-with-PyTorch) — sparse low-rank learning on Amazon-670K.
- **Distributed ML:** [PyTorch & Spark Model Comparison](https://github.com/deepesh1singh/Machine-Learning-Model-Comparison-using-PyTorch-and-Spark) — model experiments across deep learning and distributed processing.
- **Microservices:** [BankBrain](https://github.com/deepesh1singh/BankBrain-Cloud-Ready-Microservices-Banking-Backend) — FastAPI support agent, MCP server and agent-to-agent gateway tests.
- **Task scheduling:** [TaskQueue](https://github.com/deepesh1singh/TaskQueue-Server-Worker) — TCP task distribution, worker coordination and disconnect recovery.
- **Networking:** [MiniSMTP](https://github.com/deepesh1singh/MiniSMTP) — concurrent SMTP-like client/server with mailbox persistence.
- **Computer architecture:** [Cache & Memory Analysis](https://github.com/deepesh1singh/High-Performance-Cache-Optimization-and-Memory-Analysis) — loop interchange, cache blocking and CACTI analysis.
- **Full-stack AI:** [Review AI](https://github.com/deepesh1singh/AI-Powered-Resume-Analyzer-Interview-Prep-Platform) — React, Node.js and MongoDB application for resume analysis and interview preparation.
- **Applied ML:** [Room-Aware WiFi CSI Adaptation](https://github.com/deepesh1singh/Room-Aware-Few-Shot-Adaptation-for-WiFi-CSI-Activity-Recognition) — few-shot cross-room adaptation with self-supervised representations.

## 🧰 Technical Skills

I work across the stack — from model training and LLM applications to data platforms, backend services, and low-level systems. The logos below represent tools I've used in projects and experiments; they are grouped by engineering domain.

### Programming Languages

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white" alt="C++" />
  <img src="https://img.shields.io/badge/C-A8B9CC?style=for-the-badge&logo=c&logoColor=black" alt="C" />
  <img src="https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white" alt="Java" />
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript" />
  <img src="https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=postgresql&logoColor=white" alt="SQL" />
  <img src="https://img.shields.io/badge/Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white" alt="Bash" />
</p>

### AI, Machine Learning & LLM Engineering

<p>
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" />
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" alt="TensorFlow" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas" />
  <img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white" alt="LangChain" />
  <img src="https://img.shields.io/badge/ONNX-005CED?style=for-the-badge&logo=onnx&logoColor=white" alt="ONNX" />
</p>

**Core areas:** deep learning, NLP, speech ML, information retrieval, cross-encoders, RAG, agentic workflows, LLM evaluation, prompt-injection detection, anomaly detection, model benchmarking.

### Data Engineering & MLOps

<p>
  <img src="https://img.shields.io/badge/Apache_Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white" alt="Apache Spark" />
  <img src="https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white" alt="Databricks" />
  <img src="https://img.shields.io/badge/Delta_Lake-00ADD8?style=for-the-badge&logo=delta&logoColor=white" alt="Delta Lake" />
  <img src="https://img.shields.io/badge/MLflow-0194E2?style=for-the-badge&logo=mlflow&logoColor=white" alt="MLflow" />
  <img src="https://img.shields.io/badge/Apache_Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white" alt="Apache Kafka" />
</p>

**Core areas:** PySpark, streaming ingestion, medallion architecture, distributed transformations, data quality, feature pipelines, model tracking and evaluation.

### Backend, Databases & APIs

<p>
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white" alt="Node.js" />
  <img src="https://img.shields.io/badge/Express-000000?style=for-the-badge&logo=express&logoColor=white" alt="Express" />
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white" alt="MongoDB" />
  <img src="https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white" alt="Redis" />
</p>

**Core areas:** REST APIs, asynchronous services, microservices, schema design, persistence, caching, authentication, service integration and testing.

### Systems, Networking & Performance

<p>
  <img src="https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black" alt="Linux" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/CUDA-76B900?style=for-the-badge&logo=nvidia&logoColor=white" alt="CUDA" />
  <img src="https://img.shields.io/badge/gem5-333333?style=for-the-badge&logo=cpu&logoColor=white" alt="gem5" />
  <img src="https://img.shields.io/badge/RISC--V-283272?style=for-the-badge&logo=riscv&logoColor=white" alt="RISC-V" />
</p>

**Core areas:** multithreading, concurrency, TCP/UDP, socket programming, shared memory, epoll, synchronization, replication, WAL, snapshots, GPU profiling, cache optimization, latency/throughput analysis.

### Developer Tools & Testing

<p>
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git" />
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions" />
  <img src="https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest" />
  <img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter" />
  <img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonaws&logoColor=white" alt="AWS" />
</p>

**Practices:** unit and integration testing, property-based testing, reproducible experiments, profiling, benchmarking, CI workflows and test-driven development.

## Recent commits across my repositories

A live-updating snapshot of recent public-repository work. Each short hash opens the corresponding commit.

<!-- RECENT_ACTIVITY_START -->
- **Dec 07, 2026** · [Legal Document Verification](https://github.com/deepesh1singh/Legal-Document-Verification) · [`b08dd77`](https://github.com/deepesh1singh/Legal-Document-Verification/commit/b08dd77fa6479c7bc7788c8b2d50ed761670b799) — Update README.md
- **Dec 03, 2026** · [PromptGuard](https://github.com/deepesh1singh/PromptGuard-Hybrid-ML-Based-Prompt-Injection-Detection) · [`5a32733`](https://github.com/deepesh1singh/PromptGuard-Hybrid-ML-Based-Prompt-Injection-Detection/commit/5a32733068d6de6f6ccc6368c3a6a1a8cb6a51fd) — Update README.md
- **Dec 03, 2026** · [Cross-Encoder Early Exit](https://github.com/deepesh1singh/cross-encoder-early-exit-reranking) · [`3d74201`](https://github.com/deepesh1singh/cross-encoder-early-exit-reranking/commit/3d742012f67821e87f5165c6547ba9e052e982cf) — Update README.md
- **Dec 02, 2026** · [Legal Document Verification](https://github.com/deepesh1singh/Legal-Document-Verification) · [`8a1c042`](https://github.com/deepesh1singh/Legal-Document-Verification/commit/8a1c042ef4b4e903d1a5c2faccfa432d838d0866) — Update README.md
- **Nov 25, 2026** · [PromptGuard](https://github.com/deepesh1singh/PromptGuard-Hybrid-ML-Based-Prompt-Injection-Detection) · [`39082a8`](https://github.com/deepesh1singh/PromptGuard-Hybrid-ML-Based-Prompt-Injection-Detection/commit/39082a808c9c4509ff608f71c881574b2cc46a43) — Add files via upload
- **Nov 25, 2026** · [Scalable Big Data AI Platform](https://github.com/deepesh1singh/Scalable-Big-Data-Analytics-AI-Platform) · [`e54987f`](https://github.com/deepesh1singh/Scalable-Big-Data-Analytics-AI-Platform/commit/e54987fe5b1cd7515637fa0c02f13e34fdd3b53e) — Add files via upload
- **Nov 25, 2026** · [Scalable Big Data AI Platform](https://github.com/deepesh1singh/Scalable-Big-Data-Analytics-AI-Platform) · [`5f186fb`](https://github.com/deepesh1singh/Scalable-Big-Data-Analytics-AI-Platform/commit/5f186fbf1d36e9548a81ddf9105e029db3d4564d) — Update README.md
- **Nov 06, 2026** · [LLM Inference Engine](https://github.com/deepesh1singh/LLM-Inference-Engine) · [`7af527a`](https://github.com/deepesh1singh/LLM-Inference-Engine/commit/7af527a04a406f28fd13a1686034c397b14d3d0b) — Add files via upload
- **Nov 03, 2026** · [Concurrent Key-Value Store](https://github.com/deepesh1singh/Concurrent-Key-Value-Store) · [`ec2b35a`](https://github.com/deepesh1singh/Concurrent-Key-Value-Store/commit/ec2b35ac33dccf01c21ccbaa325adbeb4539dada) — Update README.md
- **Sep 05, 2026** · [Financial Data Processing](https://github.com/deepesh1singh/High-Performance-Financial-Data-Processing) · [`3023f2f`](https://github.com/deepesh1singh/High-Performance-Financial-Data-Processing/commit/3023f2f00706b496749dfa3e45d11ae2eff5f9dd) — Initial commit
- **Sep 05, 2026** · [Limit Order Book](https://github.com/deepesh1singh/Limit-Order-Book-Matching-Engine) · [`b898cfc`](https://github.com/deepesh1singh/Limit-Order-Book-Matching-Engine/commit/b898cfc387c7daa066409ac936c5e45dd9b6443b) — Initial project commit
<!-- RECENT_ACTIVITY_END -->

---

## Competitive programming

**Codeforces Expert · 1674**

I enjoy algorithmic problem solving and applying strong fundamentals in data structures, algorithms and complexity analysis.

---

_This profile's activity feed is generated from commit history across my public repositories. It refreshes daily and can also be updated manually from the Actions tab._
