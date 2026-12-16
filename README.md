# Deepesh Singh

**Final-year Computer Science student at IIT Kharagpur · Software Engineering · AI/ML Research**

I build and evaluate systems across **LLM inference, agentic AI, large-scale data engineering, information retrieval, and performance-critical software**. My work combines hands-on systems implementation with empirical benchmarking: profiling latency and memory, testing correctness, and measuring trade-offs rather than relying on assumptions.

[LinkedIn](https://www.linkedin.com/in/deepesh-singh-05846b240/) · [Codeforces (Expert, 1674)](https://codeforces.com/profile/deepesh1singh) · [Email](mailto:deepesh002singh@gmail.com)

---

## What I work on

- **AI / ML Engineering:** PyTorch, TensorFlow, scikit-learn, model training and evaluation, feature engineering, NLP, speech ML, anomaly detection.
- **LLM Systems:** Transformer inference, KV caching, continuous batching, paged memory, serving, profiling, LLM evaluation, RAG and agentic workflows.
- **Data Engineering:** PySpark, Databricks, Delta Lake, medallion architecture, streaming, data quality, ML pipelines and analytics.
- **Backend & Distributed Systems:** Python, C++, FastAPI, Node.js, REST APIs, TCP/UDP, concurrency, multithreading, shared memory, persistence and replication.
- **Performance Engineering:** GPU benchmarking, latency/throughput analysis, memory profiling, cache optimization, RISC-V and gem5.
- **Algorithms & Problem Solving:** Data structures, algorithms, approximate nearest-neighbour search and competitive programming.

## Selected projects

### AI, LLMs & Machine Learning

| Project | What I built | Results / focus |
|---|---|---|
| [LLM Inference Engine](https://github.com/deepesh1singh/LLM-Inference-Engine) | From-scratch GPT-2 inference stack with KV cache, paged KV memory, continuous batching and asynchronous FastAPI serving. | **2.22×** decode speedup · **118×** batched throughput · **8.7×** lower KV memory · **11.1×** serving throughput; 122 tests. |
| [vLLM vs Transformers Performance Lab](https://github.com/deepesh1singh/vLLM-vs-Transformers-Benchmark-Framework) | Reproducible benchmarking of Transformers and vLLM under static/continuous batching, heterogeneous prompts, streaming and concurrent workloads. | Measures TTFT, inter-token latency, throughput, GPU memory, power, energy and stability; length bucketing reduced padding from **57.8% to 5.3%**. |
| [PromptGuard](https://github.com/deepesh1singh/PromptGuard-Hybrid-ML-Based-Prompt-Injection-Detection) | Explainable rule layer + word/character TF-IDF classifiers + stacked hybrid detector exposed through FastAPI for RAG and agent guardrails. | **0.929 F1**, **0.978 ROC-AUC**, zero false positives on the documented test split; privacy-preserving traces. |
| [Legal Document Verification](https://github.com/deepesh1singh/Legal-Document-Verification) | Three-stage neuro-symbolic pipeline converting US tax statutes into variables, predicates, rules and supporting spans; gold Prolog extraction and LLM-as-a-judge evaluation. | **29 statute units**, **193 variables**, **153 predicates**, **108 generated rules**, **190 gold rules**, **1,091 judged pairs**. |
| [Scalable Big Data Analytics & AI Platform](https://github.com/deepesh1singh/Scalable-Big-Data-Analytics-AI-Platform) | End-to-end Databricks project processing 700K Yelp reviews: Auto Loader, PySpark, Delta Lake medallion layers, MLflow, model serving and a tool-calling LLM agent. | Join/workload optimization, sentiment modelling (**0.935 ROC-AUC** in project experiments), Unity Catalog functions and agent tools. |
| [Agentic AI Financial Data Pipeline](https://github.com/deepesh1singh/Agentic-AI-Powered-Financial-Data-Pipeline) | LangChain/LangGraph agents for data-quality triage, schema evolution and pipeline orchestration over PySpark/Delta Lake workflows. | TDD-first transformations, pytest + Hypothesis, 40+ tests, audit trails and idempotent pipeline patterns. |
| [Cross-Encoder Early-Exit Re-ranking](https://github.com/deepesh1singh/cross-encoder-early-exit-reranking) | Research implementation evaluating similarity-based early-exit strategies for transformer cross-encoder ranking. | In-domain/out-of-domain IR evaluation, BM25 candidates, model comparisons and inference-cost analysis. |
| [Speech Emotion Recognition](https://github.com/deepesh1singh/Speech-Emotion-Recognition-using-CNN-on-Cross-Cultural-Audio-Data) | CNN speech-emotion classifier using European and Indian audio datasets, actor-aware splitting, mel-spectrogram features and test-time augmentation. | **86.52%** test accuracy across 9 emotion classes in the documented run. |

### Systems, Backend & Performance Engineering

| Project | What I built | Engineering focus |
|---|---|---|
| [Concurrent Key-Value Store](https://github.com/deepesh1singh/Concurrent-Key-Value-Store) | C++20 in-memory store with TCP protocol, thread pool, WAL, snapshots, TTL expiry, epoll I/O and leader–replica replication. | Concurrency, persistence, recovery, networking and memory management. |
| [Limit Order Book Matching Engine](https://github.com/deepesh1singh/Limit-Order-Book-Matching-Engine) | C++20 price-time-priority matching engine with advanced order types, concurrent ingestion, replay, statistics and benchmarking. | Correctness-first design, property-based fuzzing, sanitizers, latency percentiles and throughput testing. |
| [High-Performance Financial Data Processing](https://github.com/deepesh1singh/High-Performance-Financial-Data-Processing) | Compared Python, NumPy, Polars and C++ on trade/quote as-of joins and financial analytics with correctness validation. | At 2M trades, C++ was **15.5× faster** and used **3.7× less memory** than pure Python. |
| [KTP KSocket: Reliable UDP Transport](https://github.com/deepesh1singh/Custom-Network-Transport-Protocol-with-Sliding-Window-over-UDP) | Socket-like reliable transport over UDP using sliding windows, ACKs, retransmissions, sequence numbers and shared-memory coordination. | Systems programming, POSIX IPC, threads, protocol design and fault handling. |
| [Approximate Nearest-Neighbour Search](https://github.com/deepesh1singh/Approximate-Nearest-Neighbor-Search-Implementation-with-LSH-and-HNSW) | FAISS LSH and HNSW retrieval over ResNet-18 image embeddings, compared with exact L2 search. | Recall@k, query latency and index-build trade-offs. |
| [Cache-Aware Optimization with gem5/RISC-V](https://github.com/deepesh1singh/Cache-Aware-Performance-Optimization-using-gem5-and-RISC-V) | Cache configuration sweeps and workload analysis using gem5, RISC-V benchmarks and automated result analysis. | Cache size/associativity, hit rates, execution time and Pareto trade-offs. |

## More projects

- [Hybrid CNN–LSTM Differential Distinguishers](https://github.com/deepesh1singh/Hybrid-CNN-LSTM-differential-distinguisher-for-ASCON-ACE-SIMECK-LLBC-and-future-ciphers) — neural distinguishers for reduced-round lightweight cipher permutations.
- [Large-Scale Multi-Label Text Classification](https://github.com/deepesh1singh/Large-Scale-Multi-Label-Text-Classification-with-PyTorch) — sparse low-rank classification on Amazon-670K with optimizer comparisons.
- [Machine Learning Model Comparison with PyTorch and Spark](https://github.com/deepesh1singh/Machine-Learning-Model-Comparison-using-PyTorch-and-Spark) — comparative ML experiments across deep learning and distributed processing.
- [BankBrain Microservices Banking Backend](https://github.com/deepesh1singh/BankBrain-Cloud-Ready-Microservices-Banking-Backend) — FastAPI-based support agent, MCP server and agent-to-agent gateway integration tests.
- [TaskQueue Server–Worker](https://github.com/deepesh1singh/TaskQueue-Server-Worker) — TCP task distribution with multiple workers and task recovery on disconnect.
- [MiniSMTP](https://github.com/deepesh1singh/MiniSMTP) — concurrent SMTP-like client/server with mailbox persistence.
- [High-Performance Cache & Memory Analysis](https://github.com/deepesh1singh/High-Performance-Cache-Optimization-and-Memory-Analysis) — loop interchange, cache blocking and CACTI-based cache analysis.
- [Review AI: Resume & Interview Platform](https://github.com/deepesh1singh/AI-Powered-Resume-Analyzer-Interview-Prep-Platform) — React/Node.js/MongoDB application with Gemini-based resume analysis and interview preparation.
- [Room-Aware Few-Shot WiFi CSI Adaptation](https://github.com/deepesh1singh/Room-Aware-Few-Shot-Adaptation-for-WiFi-CSI-Activity-Recognition) — cross-room adaptation pipeline with self-supervised representations and K-shot evaluation.

## Technical skills

| Area | Technologies & concepts |
|---|---|
| Languages | Python, C++, C, JavaScript, SQL, Bash |
| ML / Deep Learning | PyTorch, TensorFlow, scikit-learn, Keras, NumPy, pandas, SciPy |
| AI / NLP / LLM | Hugging Face Transformers, LangChain, LangGraph, Ollama, RAG, LLM evaluation, prompt-injection detection, cross-encoders |
| Data Engineering | Apache Spark, PySpark, Databricks, Delta Lake, MLflow, Auto Loader, Unity Catalog, Kafka |
| Backend / APIs | FastAPI, Node.js, Express, REST APIs, Pydantic, MongoDB, PostgreSQL |
| Systems / Networking | Linux, POSIX, TCP/UDP sockets, pthreads, shared memory, epoll, concurrency, distributed systems |
| Performance / Hardware | CUDA, NVIDIA GPU profiling, gem5, RISC-V, cache optimization, benchmarking |
| Tools | Git, GitHub Actions, Docker, pytest, Hypothesis, Jupyter, WSL |

## Recent commits across my repositories

<!-- RECENT_ACTIVITY_START -->
| Date (UTC) | Repository | Commit | Message |
|---|---|---|---|
| 2026-12-07 | [Legal-Document-Verification](https://github.com/deepesh1singh/Legal-Document-Verification) | [b08dd77](https://github.com/deepesh1singh/Legal-Document-Verification/commit/b08dd77fa6479c7bc7788c8b2d50ed761670b799) | Update README.md |
| 2026-12-03 | [PromptGuard](https://github.com/deepesh1singh/PromptGuard-Hybrid-ML-Based-Prompt-Injection-Detection) | [5a32733](https://github.com/deepesh1singh/PromptGuard-Hybrid-ML-Based-Prompt-Injection-Detection/commit/5a32733068d6de6f6ccc6368c3a6a1a8cb6a51fd) | Update README.md |
| 2026-12-03 | [Cross-Encoder Early Exit](https://github.com/deepesh1singh/cross-encoder-early-exit-reranking) | [3d74201](https://github.com/deepesh1singh/cross-encoder-early-exit-reranking/commit/3d742012f67821e87f5165c6547ba9e052e982cf) | Update README.md |
| 2026-12-02 | [Legal-Document-Verification](https://github.com/deepesh1singh/Legal-Document-Verification) | [8a1c042](https://github.com/deepesh1singh/Legal-Document-Verification/commit/8a1c042ef4b4e903d1a5c2faccfa432d838d0866) | Update README.md |
| 2026-11-25 | [PromptGuard](https://github.com/deepesh1singh/PromptGuard-Hybrid-ML-Based-Prompt-Injection-Detection) | [39082a8](https://github.com/deepesh1singh/PromptGuard-Hybrid-ML-Based-Prompt-Injection-Detection/commit/39082a808c9c4509ff608f71c881574b2cc46a43) | Add files via upload |
| 2026-11-25 | [Scalable Big Data AI Platform](https://github.com/deepesh1singh/Scalable-Big-Data-Analytics-AI-Platform) | [e54987f](https://github.com/deepesh1singh/Scalable-Big-Data-Analytics-AI-Platform/commit/e54987fe5b1cd7515637fa0c02f13e34fdd3b53e) | Add files via upload |
| 2026-11-25 | [Scalable Big Data AI Platform](https://github.com/deepesh1singh/Scalable-Big-Data-Analytics-AI-Platform) | [5f186fb](https://github.com/deepesh1singh/Scalable-Big-Data-Analytics-AI-Platform/commit/5f186fbf1d36e9548a81ddf9105e029db3d4564d) | Update README.md |
| 2026-11-06 | [LLM Inference Engine](https://github.com/deepesh1singh/LLM-Inference-Engine) | [7af527a](https://github.com/deepesh1singh/LLM-Inference-Engine/commit/7af527a04a406f28fd13a1686034c397b14d3d0b) | Add files via upload |
| 2026-11-03 | [Concurrent Key-Value Store](https://github.com/deepesh1singh/Concurrent-Key-Value-Store) | [ec2b35a](https://github.com/deepesh1singh/Concurrent-Key-Value-Store/commit/ec2b35ac33dccf01c21ccbaa325adbeb4539dada) | Update README.md |
| 2026-09-05 | [Financial Data Processing](https://github.com/deepesh1singh/High-Performance-Financial-Data-Processing) | [3023f2f](https://github.com/deepesh1singh/High-Performance-Financial-Data-Processing/commit/3023f2f00706b496749dfa3e45d11ae2eff5f9dd) | Initial commit |
| 2026-09-05 | [Limit Order Book](https://github.com/deepesh1singh/Limit-Order-Book-Matching-Engine) | [b898cfc](https://github.com/deepesh1singh/Limit-Order-Book-Matching-Engine/commit/b898cfc387c7daa066409ac936c5e45dd9b6443b) | Initial project commit |_
<!-- RECENT_ACTIVITY_END -->

---

## Competitive programming

**Codeforces Expert · 1674**

I enjoy algorithmic problem solving and applying strong fundamentals in data structures, algorithms and complexity analysis.

---

_This profile's activity feed is generated from commit history across my public repositories. It refreshes daily and can also be updated manually from the Actions tab._
