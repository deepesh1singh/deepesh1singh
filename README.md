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

## Project portfolio

I've grouped my work by the engineering roles and problem areas it demonstrates. Every project is presented as an individual bordered card with its purpose, implementation highlights, technical stack and repository link. Coursework and research experiments are included separately from larger end-to-end builds.

### 01 · LLM ENGINEERING & AI SYSTEMS

<table border="0" cellpadding="8" cellspacing="12" width="100%">
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>LLM Inference Engine</h3><p><strong>MODEL SERVING · GPU OPTIMIZATION</strong></p><p>Built a GPT-2 inference stack from scratch with KV caching, paged memory, continuous batching and asynchronous serving.</p><p><strong>KEY OUTCOME</strong><br><code>2.22×</code> decode speedup · <code>118×</code> batched throughput · <code>8.7×</code> lower KV memory · <code>11.1×</code> system throughput</p><p><sub><strong>STACK</strong> · PyTorch · CUDA · FastAPI · asyncio</sub></p><p><a href="https://github.com/deepesh1singh/LLM-Inference-Engine"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>vLLM vs Transformers Benchmark</h3><p><strong>LLM PERFORMANCE RESEARCH</strong></p><p>Reproducible evaluation of Transformers and vLLM across static/continuous batching, streaming, concurrency, latency, memory, power and energy.</p><p><strong>KEY OUTCOME</strong><br>Length bucketing cut padding <code>57.8% → 5.3%</code> · vLLM achieved <code>2.73×</code> output throughput on heterogeneous workloads</p><p><sub><strong>STACK</strong> · PyTorch · Transformers · vLLM · NVIDIA GPU</sub></p><p><a href="https://github.com/deepesh1singh/vLLM-vs-Transformers-Benchmark-Framework"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>PromptGuard</h3><p><strong>LLM SECURITY · PROMPT INJECTION</strong></p><p>Hybrid prompt-injection detection using explainable rules, word/character TF-IDF models and a stacked classifier exposed through an API.</p><p><strong>KEY OUTCOME</strong><br><code>0.929 F1</code> · <code>0.978 ROC-AUC</code> on documented evaluation</p><p><sub><strong>STACK</strong> · Python · scikit-learn · FastAPI · NLP</sub></p><p><a href="https://github.com/deepesh1singh/PromptGuard-Hybrid-ML-Based-Prompt-Injection-Detection"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Review AI</h3><p><strong>FULL-STACK GENERATIVE AI</strong></p><p>Resume and job-description analysis with match scoring, skill-gap insights, interview preparation, report history and PDF generation.</p><p><strong>KEY OUTCOME</strong><br>End-to-end product: authentication → resume analysis → preparation plan → PDF report</p><p><sub><strong>STACK</strong> · React · Node.js · Express · MongoDB · Gemini · JWT</sub></p><p><a href="https://github.com/deepesh1singh/AI-Powered-Resume-Analyzer-Interview-Prep-Platform"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
</table>

### 02 · MACHINE LEARNING & RESEARCH

<table border="0" cellpadding="8" cellspacing="12" width="100%">
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Legal Document Verification</h3><p><strong>NEURO-SYMBOLIC AI · LEGAL NLP</strong></p><p>Three-stage pipeline converting US tax statutes into structured variables, predicates and rules, with Prolog gold data and LLM-as-a-judge evaluation.</p><p><strong>KEY OUTCOME</strong><br><code>29</code> statute units · <code>193</code> variables · <code>153</code> predicates · <code>108</code> rules · <code>1,091</code> judged pairs</p><p><sub><strong>STACK</strong> · Python · Prolog · LLM evaluation</sub></p><p><a href="https://github.com/deepesh1singh/Legal-Document-Verification"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Hybrid CNN–LSTM Differential Distinguisher</h3><p><strong>APPLIED CRYPTOGRAPHY · DEEP LEARNING</strong></p><p>Research on distinguishing reduced-round lightweight cipher outputs from random pairs using hybrid CNN–LSTM and alternative neural architectures.</p><p><strong>KEY OUTCOME</strong><br>Evaluates ASCON, ACE, FUTURE, Simeck and LLBC across reduced-round settings</p><p><sub><strong>STACK</strong> · Python · PyTorch · CNN · LSTM</sub></p><p><a href="https://github.com/deepesh1singh/Hybrid-CNN-LSTM-differential-distinguisher-for-ASCON-ACE-SIMECK-LLBC-and-future-ciphers"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>ASCON Differential Distinguishers</h3><p><strong>CRYPTOANALYSIS · ML EXPERIMENTS</strong></p><p>Compares CNN, LSTM and LightGBM models on differential versus random ciphertext pairs for reduced-round ASCON permutation.</p><p><strong>KEY OUTCOME</strong><br>Round-wise experiments across 1–5 rounds</p><p><sub><strong>STACK</strong> · Python · CNN · LSTM · LightGBM</sub></p><p><a href="https://github.com/deepesh1singh/Differential-distinguishers-for-ASCON-permutation"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Speech Emotion Recognition</h3><p><strong>SPEECH AI · CROSS-DOMAIN CLASSIFICATION</strong></p><p>CNN pipeline combining European and Indian speech datasets, actor-aware splitting, mel-spectrogram features and test-time augmentation.</p><p><strong>KEY OUTCOME</strong><br><code>86.52%</code> test accuracy · <code>9</code> emotion classes</p><p><sub><strong>STACK</strong> · TensorFlow · CNN · audio · mel spectrograms</sub></p><p><a href="https://github.com/deepesh1singh/Speech-Emotion-Recognition-using-CNN-on-Cross-Cultural-Audio-Data"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Physics-Informed Vibration Fault Diagnosis</h3><p><strong>INDUSTRIAL AI · SIGNAL PROCESSING</strong></p><p>Leakage-aware fault-classification pipeline using vibration, tachometer and microphone signals, physics-informed features and grouped cross-validation.</p><p><strong>KEY OUTCOME</strong><br>LightGBM macro F1 <code>0.9955 ± 0.0030</code> across grouped 5-fold CV</p><p><sub><strong>STACK</strong> · Python · LightGBM · signal processing · MAFAULDA</sub></p><p><a href="https://github.com/deepesh1singh/Physics-Informed-Vibration-Fault-Diagnosis"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Room-Aware WiFi CSI Adaptation</h3><p><strong>WIRELESS SENSING · FEW-SHOT LEARNING</strong></p><p>End-to-end CSI pipeline for packet parsing, quality control, windowing, self-supervised representation learning and cross-room few-shot adaptation.</p><p><strong>KEY OUTCOME</strong><br>A→B and B→A adaptation with <code>1/5/10/20</code>-shot settings</p><p><sub><strong>STACK</strong> · Python · PyTorch · CSI · self-supervised learning</sub></p><p><a href="https://github.com/deepesh1singh/Room-Aware-Few-Shot-Adaptation-for-WiFi-CSI-Activity-Recognition"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Ask the Sensors</h3><p><strong>WEARABLE AI · EXPLAINABLE ACTIVITY QA</strong></p><p>Transforms wearable accelerometer/gyroscope signals into activity timelines, then answers natural-language questions grounded in structured evidence.</p><p><strong>KEY OUTCOME</strong><br>7-class activity recognition + auditable event/evidence timeline</p><p><sub><strong>STACK</strong> · Python · ML · feature engineering · Ollama</sub></p><p><a href="https://github.com/deepesh1singh/Ask-the-Sensors"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Cross-Encoder Early-Exit Re-ranking</h3><p><strong>INFORMATION RETRIEVAL · MODEL EFFICIENCY</strong></p><p>Research implementation and evaluation of early-exit strategies for transformer cross-encoders, including similarity-based exit decisions and retrieval benchmarks.</p><p><strong>KEY OUTCOME</strong><br>SEE/eeMB-style evaluation on MS MARCO, ASNQ, TREC DL and BEIR workloads</p><p><sub><strong>STACK</strong> · PyTorch · Transformers · IR · Docker</sub></p><p><a href="https://github.com/deepesh1singh/cross-encoder-early-exit-reranking"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Statistical vs Neural Sequence Labeling</h3><p><strong>NLP · SEQUENCE MODELLING</strong></p><p>Compares first-order HMM, BiLSTM-CRF and neural-emission HMM for POS tagging on UD English EWT.</p><p><strong>KEY OUTCOME</strong><br>BiLSTM-CRF test accuracy <code>96.21%</code>; hybrid neural-emission HMM <code>95.11%</code></p><p><sub><strong>STACK</strong> · Python · PyTorch · BiLSTM-CRF · HMM</sub></p><p><a href="https://github.com/deepesh1singh/Statistical-vs.-Neural-Sequence-Labeling"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Sequence Labeling on UD English GUM</h3><p><strong>NLP · POS TAGGING</strong></p><p>Notebook-based comparison of HMM, BiLSTM-CRF and neural-emission HMM on the UD English GUM dataset.</p><p><strong>KEY OUTCOME</strong><br>Reported test accuracy: HMM <code>92.436%</code> · BiLSTM-CRF <code>96.806%</code> · hybrid <code>95.852%</code></p><p><sub><strong>STACK</strong> · Python · NLP · PyTorch</sub></p><p><a href="https://github.com/deepesh1singh/Statistical-vs.-Neural-Sequence-Labeling-on-UD-English-GUM"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
</table>

### 03 · DATA ENGINEERING, SEARCH & ANALYTICS

<table border="0" cellpadding="8" cellspacing="12" width="100%">
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Scalable Big Data Analytics & AI Platform</h3><p><strong>DISTRIBUTED DATA · LAKEHOUSE</strong></p><p>End-to-end Databricks platform ingesting, transforming and analysing Yelp reviews with a medallion architecture, ML models and an LLM agent.</p><p><strong>KEY OUTCOME</strong><br><code>700K</code> reviews · sentiment ROC-AUC <code>0.935</code> · workload speedup <code>4.2×</code></p><p><sub><strong>STACK</strong> · PySpark · Spark · Delta Lake · Databricks</sub></p><p><a href="https://github.com/deepesh1singh/Scalable-Big-Data-Analytics-AI-Platform"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Agentic Financial Data Pipeline</h3><p><strong>AGENTIC DATA ENGINEERING</strong></p><p>LangChain/LangGraph agents for data-quality triage, schema evolution and PySpark/Delta Lake pipeline orchestration.</p><p><strong>KEY OUTCOME</strong><br><code>40+</code> tests · audit trails · idempotent transformations</p><p><sub><strong>STACK</strong> · LangGraph · PySpark · Delta Lake · pytest</sub></p><p><a href="https://github.com/deepesh1singh/Agentic-AI-Powered-Financial-Data-Pipeline"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Approximate Nearest-Neighbour Search</h3><p><strong>VECTOR SEARCH · RETRIEVAL SYSTEMS</strong></p><p>Implements LSH and HNSW over ResNet-18 image embeddings and compares approximate retrieval with exact L2 search.</p><p><strong>KEY OUTCOME</strong><br>Recall@k, query latency and index-build trade-offs</p><p><sub><strong>STACK</strong> · Python · FAISS · LSH · HNSW · ResNet-18</sub></p><p><a href="https://github.com/deepesh1singh/Approximate-Nearest-Neighbor-Search-Implementation-with-LSH-and-HNSW"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Large-Scale Multi-Label Text Classification</h3><p><strong>LARGE-SCALE NLP · SPARSE LEARNING</strong></p><p>PyTorch sparse low-rank classifier for Amazon-670K with TF-IDF inputs and optimizer comparisons.</p><p><strong>KEY OUTCOME</strong><br><code>670,091</code> possible labels · <code>135,909</code> input features</p><p><sub><strong>STACK</strong> · PyTorch · sparse models · TF-IDF</sub></p><p><a href="https://github.com/deepesh1singh/Large-Scale-Multi-Label-Text-Classification-with-PyTorch"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>High-Performance Financial Data Processing</h3><p><strong>DATA SYSTEMS · PERFORMANCE BENCHMARKING</strong></p><p>Benchmarks Python, NumPy, Polars and C++ on trade/quote as-of joins and financial analytics with output-equivalence checks.</p><p><strong>KEY OUTCOME</strong><br>At 2M trades: C++ <code>15.5×</code> faster and <code>3.7×</code> lower memory than Python</p><p><sub><strong>STACK</strong> · Python · NumPy · Polars · C++ · pybind11</sub></p><p><a href="https://github.com/deepesh1singh/High-Performance-Financial-Data-Processing"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>YMS Financials — Nifty-50 Move Prediction</h3><p><strong>FINANCIAL ML · TIME-SERIES CLASSIFICATION</strong></p><p>Predicts whether each Nifty-50 stock moves beyond a 2% band during the trading day using only pre-market information.</p><p><strong>KEY OUTCOME</strong><br><code>6,900</code> stock-day rows · 50 stocks · 138 trading days</p><p><sub><strong>STACK</strong> · Python · financial data · ML</sub></p><p><a href="https://github.com/deepesh1singh/yms-assignment-Deepesh-singh"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
</table>

### 04 · BACKEND, FULL-STACK & PRODUCT ENGINEERING

<table border="0" cellpadding="8" cellspacing="12" width="100%">
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>JobConnect Platform</h3><p><strong>FULL-STACK · RECRUITMENT PRODUCT</strong></p><p>Role-based recruitment platform for candidates, recruiters and administrators, covering job discovery, applications, hiring workflows and interview scheduling.</p><p><strong>KEY OUTCOME</strong><br>Candidate, employer and admin workflows in one product</p><p><sub><strong>STACK</strong> · React · TypeScript · Tailwind · Node.js</sub></p><p><a href="https://github.com/deepesh1singh/Job-Plateform"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Multimedia Database System</h3><p><strong>BACKEND · MEDIA MANAGEMENT</strong></p><p>Media content management system with JWT security, rate limiting, analytics dashboard, playlists, Socket.IO notifications and search.</p><p><strong>KEY OUTCOME</strong><br>Authentication · content analytics · real-time notifications</p><p><sub><strong>STACK</strong> · Node.js · Express · MongoDB · Socket.IO</sub></p><p><a href="https://github.com/deepesh1singh/multimedia-database-system"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Event Management System</h3><p><strong>FULL-STACK · ROLE-BASED WORKFLOWS</strong></p><p>Event creation, ticket booking, role-based access, payment processing, PDF ticket generation, email notifications and reporting.</p><p><strong>KEY OUTCOME</strong><br>Manager, vendor, accountant and customer roles</p><p><sub><strong>STACK</strong> · JavaScript · web backend · database</sub></p><p><a href="https://github.com/deepesh1singh/Event-Management-System"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>BankBrain Microservices</h3><p><strong>BACKEND · AGENT INTEGRATION TESTING</strong></p><p>Banking support-agent integration across a mock bank API, MCP server and agent-to-agent gateway, with offline end-to-end smoke tests.</p><p><strong>KEY OUTCOME</strong><br>Mocked integration tests validate the support-agent → MCP → bank API flow</p><p><sub><strong>STACK</strong> · FastAPI · Python · MCP · A2A</sub></p><p><a href="https://github.com/deepesh1singh/BankBrain-Cloud-Ready-Microservices-Banking-Backend"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Gram Panchayat Management System</h3><p><strong>CIVIC TECH · MANAGEMENT APPLICATION</strong></p><p>Management-system project for organising Gram Panchayat information and administrative workflows.</p><p><strong>KEY OUTCOME</strong><br>Application-level project; see repository for implementation details</p><p><sub><strong>STACK</strong> · See repository</sub></p><p><a href="https://github.com/deepesh1singh/GRAM-PANCHAYAT-MANAGEMNT-SYSTEM"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td><td width="50%" valign="top"></td>
</tr>
</table>

### 05 · SYSTEMS PROGRAMMING, OS & CONCURRENCY

<table border="0" cellpadding="8" cellspacing="12" width="100%">
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Concurrent Key-Value Store</h3><p><strong>C++ SYSTEMS · STORAGE ENGINE</strong></p><p>In-memory key-value server with TCP protocol, worker pool, WAL, snapshots, TTL expiry, epoll I/O and leader–replica replication.</p><p><strong>KEY OUTCOME</strong><br>Concurrency · durability · recovery · networking</p><p><sub><strong>STACK</strong> · C++20 · TCP · epoll · threads</sub></p><p><a href="https://github.com/deepesh1singh/Concurrent-Key-Value-Store"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>TaskQueue Server–Worker</h3><p><strong>DISTRIBUTED COMPUTING · TCP</strong></p><p>TCP task-dispatch system where workers request jobs, compute results and return them; disconnected workers release unfinished tasks.</p><p><strong>KEY OUTCOME</strong><br>Multi-worker coordination · task reassignment on disconnect</p><p><sub><strong>STACK</strong> · C · TCP · Make</sub></p><p><a href="https://github.com/deepesh1singh/TaskQueue-Server-Worker"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Limit Order Book Matching Engine</h3><p><strong>LOW-LATENCY SYSTEMS · QUANT ENGINEERING</strong></p><p>C++20 matching engine with price-time priority, advanced order types, cancellation/modification, replay, statistics and property-based fuzzing.</p><p><strong>KEY OUTCOME</strong><br>Correctness-first matching · sanitizers · fuzz-discovered bug fixes</p><p><sub><strong>STACK</strong> · C++20 · concurrency · testing</sub></p><p><a href="https://github.com/deepesh1singh/Limit-Order-Book-Matching-Engine"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Dependency-Based Rebuild Simulator</h3><p><strong>OS · PROCESS MANAGEMENT</strong></p><p>Simulates dependency-graph rebuilds using fork/exec, recursive dependency traversal and parent-child synchronization.</p><p><strong>KEY OUTCOME</strong><br>DAG dependencies · process creation · waitpid coordination</p><p><sub><strong>STACK</strong> · C · POSIX processes</sub></p><p><a href="https://github.com/deepesh1singh/Dependency-Based-Rebuild-Simulator"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>CPU Scheduling Simulator</h3><p><strong>OS · SCHEDULING ALGORITHMS</strong></p><p>Event-driven simulator for FCFS and Round Robin scheduling with CPU/I/O bursts and per-process performance metrics.</p><p><strong>KEY OUTCOME</strong><br>FCFS · Round Robin with configurable quantum</p><p><sub><strong>STACK</strong> · C · operating systems</sub></p><p><a href="https://github.com/deepesh1singh/CPU-Scheduling-Simulation-FCFS-and-Round-Robin-"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Virtual Memory & Demand Paging Simulators</h3><p><strong>OS · MEMORY MANAGEMENT</strong></p><p>Collection of demand-paging and page-replacement simulations using binary-search workloads, page faults, swapping and approximate LRU policies.</p><p><strong>KEY OUTCOME</strong><br>Page/frame allocation · replacement policies · process swapping</p><p><sub><strong>STACK</strong> · C · virtual memory · paging</sub></p><p><a href="https://github.com/deepesh1singh/Demand-Paging-Page-Replacement-Simulator"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Resource Allocation & Deadlock Avoidance</h3><p><strong>OS · CONCURRENCY CONTROL</strong></p><p>Multithreaded resource-allocation simulator comparing normal allocation with Banker's safety algorithm.</p><p><strong>KEY OUTCOME</strong><br>Banker's algorithm · mutexes · condition variables · barriers</p><p><sub><strong>STACK</strong> · C · pthreads · synchronization</sub></p><p><a href="https://github.com/deepesh1singh/Resource-Allocation-and-Deadlock-Avoidance"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Restaurant Process Simulation</h3><p><strong>OS · IPC & SYNCHRONIZATION</strong></p><p>Models customers, waiters and cooks as separate processes coordinating through shared memory and semaphores.</p><p><strong>KEY OUTCOME</strong><br>Process coordination · bounded tables · shared simulation state</p><p><sub><strong>STACK</strong> · C · System V IPC · semaphores</sub></p><p><a href="https://github.com/deepesh1singh/Restaurant-Simulation-Processes-Shared-Memory-Semaphores-"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Boating Thread Simulation</h3><p><strong>CONCURRENCY · THREAD SYNCHRONIZATION</strong></p><p>Boat and visitor threads coordinate ride assignment and timing under resource constraints.</p><p><strong>KEY OUTCOME</strong><br>Thread coordination · synchronized resource assignment</p><p><sub><strong>STACK</strong> · C · POSIX threads</sub></p><p><a href="https://github.com/deepesh1singh/Boating-Simulation-with-Threads-and-Synchronization"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Distributed Sudoku</h3><p><strong>OS · MULTIPROCESSING & PIPES</strong></p><p>Splits Sudoku board work across child processes and routes updates through a coordinator using pipes.</p><p><strong>KEY OUTCOME</strong><br>Coordinator + 9 block processes</p><p><sub><strong>STACK</strong> · C · fork · pipes · xterm</sub></p><p><a href="https://github.com/deepesh1singh/Distributed-Sudoku-with-Processes-and-Pipes"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Leader & Followers Shared Memory</h3><p><strong>OS · SHARED-MEMORY IPC</strong></p><p>Leader process creates shared state and follower processes coordinate through System V shared memory.</p><p><strong>KEY OUTCOME</strong><br>Multi-process coordination · shared-memory state</p><p><sub><strong>STACK</strong> · C++ · System V shared memory</sub></p><p><a href="https://github.com/deepesh1singh/Leader-and-Followers-Using-Shared-Memory"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Signal-Based Child Process Game</h3><p><strong>OS · SIGNAL-BASED IPC</strong></p><p>Parent and child processes run an elimination game using Unix signals for event notification and coordination.</p><p><strong>KEY OUTCOME</strong><br>SIGUSR1 · SIGUSR2 · process lifecycle</p><p><sub><strong>STACK</strong> · C · fork/exec · POSIX signals</sub></p><p><a href="https://github.com/deepesh1singh/Signal-Based-Child-Process-Game"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Recursive File Finder</h3><p><strong>LINUX SYSTEMS · FILESYSTEM UTILITY</strong></p><p>POSIX directory-tree utility that finds regular files by extension and reports owner, file size and full path.</p><p><strong>KEY OUTCOME</strong><br>Recursive traversal · metadata lookup · case-insensitive matching</p><p><sub><strong>STACK</strong> · C · POSIX filesystem APIs</sub></p><p><a href="https://github.com/deepesh1singh/Recursive-file-finder-by-extension-findall-"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td><td width="50%" valign="top"></td>
</tr>
</table>

### 06 · NETWORKING & DISTRIBUTED COMMUNICATION

<table border="0" cellpadding="8" cellspacing="12" width="100%">
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>KTP KSocket</h3><p><strong>RELIABLE TRANSPORT · UDP</strong></p><p>Socket-like reliable messaging layer over UDP with sliding windows, ACKs, retransmissions, duplicate detection and shared-memory coordination.</p><p><strong>KEY OUTCOME</strong><br>Reliable delivery · out-of-order buffering · drain-before-close</p><p><sub><strong>STACK</strong> · C · UDP · System V shared memory · pthreads</sub></p><p><a href="https://github.com/deepesh1singh/Custom-Network-Transport-Protocol-with-Sliding-Window-over-UDP"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>MiniSMTP</h3><p><strong>NETWORK APPLICATIONS · CLIENT/SERVER</strong></p><p>SMTP-like TCP client/server with mail commands, concurrent clients and per-user mailbox storage/retrieval.</p><p><strong>KEY OUTCOME</strong><br>HELO · MAIL FROM · RCPT TO · DATA · LIST · GET_MAIL</p><p><sub><strong>STACK</strong> · C · TCP sockets · pthreads</sub></p><p><a href="https://github.com/deepesh1singh/MiniSMTP"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>UDP Word-by-Word File Transfer</h3><p><strong>NETWORKING · UDP PROTOCOL</strong></p><p>UDP client/server protocol that transfers a text file incrementally through filename, word/line requests and completion messages.</p><p><strong>KEY OUTCOME</strong><br>Application-layer request/response protocol</p><p><sub><strong>STACK</strong> · C · UDP · POSIX sockets</sub></p><p><a href="https://github.com/deepesh1singh/UDP-Word-by-Word-File-Transfer-Client-Server-"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>TCP File Encryption</h3><p><strong>NETWORKING · CLIENT/SERVER SECURITY</strong></p><p>TCP client/server transfers a file and applies a validated monoalphabetic substitution key before returning encrypted content.</p><p><strong>KEY OUTCOME</strong><br>Key validation · chunked file transfer · TCP protocol</p><p><sub><strong>STACK</strong> · C · TCP sockets · substitution cipher</sub></p><p><a href="https://github.com/deepesh1singh/TCP-File-Encryption-Client-Server"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
</table>

### 07 · COMPUTER ARCHITECTURE & PERFORMANCE

<table border="0" cellpadding="8" cellspacing="12" width="100%">
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Cache-Aware gem5 / RISC-V</h3><p><strong>COMPUTER ARCHITECTURE · SIMULATION</strong></p><p>Automates cache-configuration sweeps and analyses benchmark performance under different L1/L2 sizes and associativities.</p><p><strong>KEY OUTCOME</strong><br>Cache parameter sweeps · performance trade-offs</p><p><sub><strong>STACK</strong> · gem5 · RISC-V · Python · C</sub></p><p><a href="https://github.com/deepesh1singh/Cache-Aware-Performance-Optimization-using-gem5-and-RISC-V"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>Cache & Memory Optimization</h3><p><strong>HARDWARE PERFORMANCE · PROFILING</strong></p><p>Studies loop interchange, cache blocking, cache size/associativity and memory access energy using perf and CACTI.</p><p><strong>KEY OUTCOME</strong><br>Cache locality · access time · read-energy analysis</p><p><sub><strong>STACK</strong> · C · Linux perf · CACTI · Python</sub></p><p><a href="https://github.com/deepesh1singh/High-Performance-Cache-Optimization-and-Memory-Analysis"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td>
</tr>
<tr>
<td width="50%" valign="top"><table border="3" cellpadding="12" cellspacing="0" width="100%"><tr><td valign="top">
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
<h3>PyTorch & Spark Model Comparison</h3><p><strong>ML ENGINEERING · DISTRIBUTED COMPUTE</strong></p><p>Coursework comparing model implementations in PyTorch and Apache Spark with activation and MSE visualisations.</p><p><strong>KEY OUTCOME</strong><br>Single-node deep learning vs distributed ML workflow</p><p><sub><strong>STACK</strong> · PyTorch · Apache Spark · Python</sub></p><p><a href="https://github.com/deepesh1singh/Machine-Learning-Model-Comparison-using-PyTorch-and-Spark"><strong>VIEW PROJECT ↗</strong></a></p>
<p><strong>━━━━━━━━━━━━━━━━━━━━━━━━━━━━</strong></p>
</td></tr></table></td><td width="50%" valign="top"></td>
</tr>
</table>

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
