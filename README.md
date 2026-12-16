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

A curated portfolio of systems and research projects. Each project has its own card with its engineering focus, measurable outcomes and direct repository link.

<table>
<tr>
<td width="50%" valign="top">
<h3>01 · LLM Inference Engine</h3>
<p><strong>LLM SYSTEMS · GPU OPTIMIZATION</strong></p>
<p>Built a GPT-2 inference stack with KV caching, paged KV memory, continuous batching and asynchronous FastAPI serving.</p>
<p><strong>Highlights</strong><br><code>2.22×</code> decode speedup<br><code>118×</code> batched throughput<br><code>8.7×</code> lower KV memory</p>
<p><sub>PyTorch · CUDA · FastAPI · asyncio</sub></p>
<p><a href="https://github.com/deepesh1singh/LLM-Inference-Engine"><strong>Explore repository →</strong></a></p>
</td>
<td width="50%" valign="top">
<h3>02 · vLLM vs Transformers</h3>
<p><strong>INFERENCE BENCHMARKING</strong></p>
<p>A reproducible benchmark suite comparing serving strategies, throughput, latency, GPU memory and workload stability.</p>
<p><strong>Highlights</strong><br>Padding reduced from <code>57.8%</code> to <code>5.3%</code><br>Batching and serving analysis</p>
<p><sub>Python · Transformers · vLLM · A100</sub></p>
<p><a href="https://github.com/deepesh1singh/vLLM-vs-Transformers-Benchmark-Framework"><strong>Explore repository →</strong></a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3>03 · PromptGuard</h3>
<p><strong>AI SECURITY · PROMPT INJECTION</strong></p>
<p>Hybrid prompt-injection detector combining explainable rules, TF-IDF classifiers and a stacked model, served through FastAPI.</p>
<p><strong>Highlights</strong><br><code>0.929 F1</code><br><code>0.978 ROC-AUC</code><br>Zero false positives on documented test split</p>
<p><sub>Python · scikit-learn · FastAPI · NLP</sub></p>
<p><a href="https://github.com/deepesh1singh/PromptGuard-Hybrid-ML-Based-Prompt-Injection-Detection"><strong>Explore repository →</strong></a></p>
</td>
<td width="50%" valign="top">
<h3>04 · Legal Document Verification</h3>
<p><strong>NEURO-SYMBOLIC AI · LLM EVALUATION</strong></p>
<p>Converts US tax statutes into structured variables, predicates and rules, with gold Prolog extraction and LLM-as-a-judge evaluation.</p>
<p><strong>Highlights</strong><br><code>193</code> variables · <code>153</code> predicates<br><code>108</code> rules · <code>1,091</code> judged pairs</p>
<p><sub>Python · Prolog · LLM evaluation</sub></p>
<p><a href="https://github.com/deepesh1singh/Legal-Document-Verification"><strong>Explore repository →</strong></a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3>05 · Scalable Big Data AI Platform</h3>
<p><strong>DATA ENGINEERING · LAKEHOUSE</strong></p>
<p>End-to-end Databricks platform processing Yelp reviews with Auto Loader, PySpark, Delta Lake, MLflow and an LLM agent.</p>
<p><strong>Highlights</strong><br><code>700K</code> reviews<br><code>0.935</code> sentiment ROC-AUC<br><code>4.2×</code> join/workload speedup</p>
<p><sub>PySpark · Spark · Delta Lake · Databricks</sub></p>
<p><a href="https://github.com/deepesh1singh/Scalable-Big-Data-Analytics-AI-Platform"><strong>Explore repository →</strong></a></p>
</td>
<td width="50%" valign="top">
<h3>06 · Agentic Financial Data Pipeline</h3>
<p><strong>AGENTIC AI · DATA QUALITY</strong></p>
<p>LangChain/LangGraph agents for data-quality triage, schema evolution and pipeline orchestration.</p>
<p><strong>Highlights</strong><br><code>40+</code> tests<br>Audit trails · idempotent transformations</p>
<p><sub>LangGraph · PySpark · Delta Lake · pytest</sub></p>
<p><a href="https://github.com/deepesh1singh/Agentic-AI-Powered-Financial-Data-Pipeline"><strong>Explore repository →</strong></a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3>07 · Cross-Encoder Early-Exit Re-ranking</h3>
<p><strong>INFORMATION RETRIEVAL · EFFICIENCY</strong></p>
<p>Investigates similarity-based early-exit strategies for transformer cross-encoder ranking and inference-cost reduction.</p>
<p><strong>Highlights</strong><br>BM25 candidate generation<br>In-domain and out-of-domain evaluation</p>
<p><sub>Python · Transformers · PyTorch · IR</sub></p>
<p><a href="https://github.com/deepesh1singh/cross-encoder-early-exit-reranking"><strong>Explore repository →</strong></a></p>
</td>
<td width="50%" valign="top">
<h3>08 · Speech Emotion Recognition</h3>
<p><strong>SPEECH AI · DEEP LEARNING</strong></p>
<p>CNN-based emotion recognition using cross-cultural audio, mel-spectrogram features, actor-aware splits and test-time augmentation.</p>
<p><strong>Highlights</strong><br><code>86.52%</code> test accuracy<br>9 emotion classes</p>
<p><sub>Python · PyTorch · CNN · Audio ML</sub></p>
<p><a href="https://github.com/deepesh1singh/Speech-Emotion-Recognition-using-CNN-on-Cross-Cultural-Audio-Data"><strong>Explore repository →</strong></a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3>09 · Concurrent Key-Value Store</h3>
<p><strong>SYSTEMS ENGINEERING · C++20</strong></p>
<p>In-memory store with TCP protocol, thread pool, write-ahead log, snapshots, TTL expiry, epoll and leader–replica replication.</p>
<p><strong>Highlights</strong><br>Concurrency · durability · recovery<br>Networked storage design</p>
<p><sub>C++20 · TCP · epoll · multithreading</sub></p>
<p><a href="https://github.com/deepesh1singh/Concurrent-Key-Value-Store"><strong>Explore repository →</strong></a></p>
</td>
<td width="50%" valign="top">
<h3>10 · Limit Order Book Matching Engine</h3>
<p><strong>QUANT SYSTEMS · LOW LATENCY</strong></p>
<p>Price-time-priority matching engine with advanced order types, concurrent ingestion, replay, statistics and benchmarks.</p>
<p><strong>Highlights</strong><br>Correctness-first design<br>Property-based fuzzing · sanitizers</p>
<p><sub>C++20 · concurrency · benchmarking</sub></p>
<p><a href="https://github.com/deepesh1singh/Limit-Order-Book-Matching-Engine"><strong>Explore repository →</strong></a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3>11 · High-Performance Financial Data</h3>
<p><strong>PERFORMANCE ENGINEERING</strong></p>
<p>Compares Python, NumPy, Polars and C++ on trade/quote joins and financial analytics with correctness validation.</p>
<p><strong>Highlights</strong><br>At 2M trades: C++ <code>15.5×</code> faster<br><code>3.7×</code> less memory vs pure Python</p>
<p><sub>Python · Polars · NumPy · C++</sub></p>
<p><a href="https://github.com/deepesh1singh/High-Performance-Financial-Data-Processing"><strong>Explore repository →</strong></a></p>
</td>
<td width="50%" valign="top">
<h3>12 · KTP KSocket</h3>
<p><strong>NETWORKING · RELIABLE TRANSPORT</strong></p>
<p>Reliable socket-like transport over UDP using sliding windows, ACKs, retransmissions and shared-memory coordination.</p>
<p><strong>Highlights</strong><br>Protocol design · fault handling<br>POSIX IPC · multithreading</p>
<p><sub>C · UDP · sockets · shared memory</sub></p>
<p><a href="https://github.com/deepesh1singh/Custom-Network-Transport-Protocol-with-Sliding-Window-over-UDP"><strong>Explore repository →</strong></a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3>13 · Approximate Nearest-Neighbour Search</h3>
<p><strong>VECTOR SEARCH · RETRIEVAL</strong></p>
<p>Implemented LSH and HNSW over ResNet-18 embeddings and compared retrieval against exact L2 search.</p>
<p><strong>Highlights</strong><br>Recall@k · query latency<br>Index build/query trade-offs</p>
<p><sub>Python · FAISS · LSH · HNSW</sub></p>
<p><a href="https://github.com/deepesh1singh/Approximate-Nearest-Neighbor-Search-Implementation-with-LSH-and-HNSW"><strong>Explore repository →</strong></a></p>
</td>
<td width="50%" valign="top">
<h3>14 · Cache-Aware gem5 / RISC-V</h3>
<p><strong>COMPUTER ARCHITECTURE</strong></p>
<p>Automated cache-configuration sweeps and workload analysis using gem5 and RISC-V benchmarks.</p>
<p><strong>Highlights</strong><br>Cache size · associativity<br>Hit rates · execution-time trade-offs</p>
<p><sub>gem5 · RISC-V · C/C++</sub></p>
<p><a href="https://github.com/deepesh1singh/Cache-Aware-Performance-Optimization-using-gem5-and-RISC-V"><strong>Explore repository →</strong></a></p>
</td>
</tr>
</table>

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
