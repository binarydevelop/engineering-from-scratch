# Learning Checklist

Legend: `[ ]` not started · `[~]` in progress · `[x]` covered (understood + homework done) · `[>]` deliberately skipped for now (see Deferred)

Paths are relative to `phases/`. Updated at the end of every session.

## Step 1 — Python & tooling (phase 00)
- [ ] 00/13 python-for-ai-engineering
- [ ] 00/01 dev-environment
- [ ] 00/06 python-environments
- [ ] 00/05 jupyter-notebooks
- [ ] 00/04 apis-and-keys
- [ ] 00/02 git-and-collaboration
- [ ] 00/10 terminal-and-shell

## Step 2 — Math for ML (phase 01, core)
- [ ] 01/01 linear-algebra-intuition
- [ ] 01/02 vectors-matrices-operations
- [ ] 01/03 matrix-transformations
- [ ] 01/04 calculus-for-ml
- [ ] 01/05 chain-rule-and-autodiff
- [ ] 01/06 probability-and-distributions
- [ ] 01/07 bayes-theorem
- [ ] 01/08 optimization

## Step 3 — Classical ML (phase 02, core)
- [ ] 02/01 what-is-machine-learning
- [ ] 02/02 linear-regression
- [ ] 02/03 logistic-regression
- [ ] 02/04 decision-trees
- [ ] 02/06 knn-and-distances
- [ ] 02/07 unsupervised-learning
- [ ] 02/08 feature-engineering
- [ ] 02/09 model-evaluation
- [ ] 02/10 bias-variance
- [ ] 02/12 hyperparameter-tuning

## Step 4 — Deep learning core (phase 03)
- [ ] 03/01–13, all lessons (expand into per-lesson rows when we reach it)

## Step 5 — NLP → Transformers → LLMs (phases 05, 07, 10)
- [ ] Expand into per-lesson rows when we reach it

## Step 6 — AI engineering (phases 11, 13, 14, 17)
- [ ] Expand into per-lesson rows when we reach it

## Step 7 — System design practice (after step 6; warm-up: 02/19 ml-system-design)
Answer each one out loud from a blank page, then compare with the matching lesson.
- [ ] Numbers every AI engineer should know (latency, memory, token and cost estimates)
- [ ] Design a RAG system (chat with your documents) — 19/08
- [ ] Design memory for a personal AI assistant — 14/07–09
- [ ] Design a deep research agent — 19/05
- [ ] Design a real-time voice agent — 19/03
- [ ] Design an LLM inference platform — 17/04, 17/08, 17/17
- [ ] Design ChatGPT, training to serving — phases 10 + 17

## Build projects (one per milestone; don't attempt all of phase 19)
- [ ] After step 4: small neural network from scratch — 03/10
- [ ] During step 5: mini GPT — 10/04, 19/30–36
- [ ] During step 6: RAG app with evals — 19/64–69
- [ ] End of step 6: coding agent — 19/20–29

---

## Deferred (skipped on purpose — re-check at every session start)

Format: lesson — **introduce when** (trigger). At the start of each session, scan this table against the lesson we're about to teach; if a trigger matches, teach the deferred lesson (or its key idea) first.

| Lesson | Introduce when | Status |
|---|---|---|
| 00/03 gpu-setup-and-cloud | first model that is too slow on CPU (phase 03 end / phase 07) | open |
| 00/07 docker-for-ai | first time we deploy or package an app (phase 17) | open |
| 00/08 editor-setup | whenever the editor becomes friction | open |
| 00/09 data-management | first real dataset (phase 02) | open |
| 00/11 linux-for-ai | first remote/cloud box | open |
| 00/12 debugging-and-profiling | first confusing bug or slow training loop | open |
| 01/09 information-theory | loss functions: cross-entropy (03/05, 02/03) | open |
| 01/10 dimensionality-reduction | 02/07 unsupervised-learning, embeddings viz | open |
| 01/11 singular-value-decomposition | PCA / embeddings / LoRA | open |
| 01/12 tensor-operations | 03/11 intro-to-pytorch | open |
| 01/13 numerical-stability | softmax / cross-entropy / training NaNs | open |
| 01/14 norms-and-distances | 02/06 knn, regularization (03/07) | open |
| 01/15 statistics-for-ml | 02/09 model-evaluation | open |
| 01/16 sampling-methods | LLM decoding (temperature, top-p) in phase 10/11 | open |
| 01/17 linear-systems | 02/02 linear-regression (normal equation) if asked "why" | open |
| 01/18 convex-optimization | when asking "why does gradient descent converge" | open |
| 01/19–22 complex-numbers, fourier, graph-theory, stochastic-processes | speech (06), RAG/graph, RL (09) — optional | open |
| 02/05 support-vector-machines | optional; before kernels come up | open |
| 02/11 ensemble-methods | before gradient boosting is mentioned | open |
| 02/13–21 pipelines, naive-bayes, time-series, anomaly, imbalance, feature-selection, system-design, monitoring, feature-stores | phase 17 (production) or on demand | open |
| phases 08, 09, 12 generative AI, RL, multimodal | optional; after step 6, or RL basics (09/01, 09/08) before RLHF (10/07) | open |

## Extra topics (thin or missing in the course)

Same rule as Deferred: when the trigger matches, teach the topic from outside sources and write a note.

| Topic | Introduce when | Status |
|---|---|---|
| Pandas basics (load, filter, group, join, missing values) | before 02/08 feature-engineering | open |
| Paper: Attention Is All You Need | after 07/05 full-transformer | open |
| Knowledge distillation, small language models + paper: Distilling the Knowledge in a Neural Network | after 10/11 quantization (needs 03/05 loss-functions) | open |
| Roofline model, arithmetic intensity, compute-bound vs memory-bound | with 10/12 inference-optimization | open |
| GPU hardware: CPU vs GPU, tensor cores, SRAM vs DRAM vs HBM | before 17/04 vllm-serving-internals | open |
| CUDA kernels, CUDA graphs, kernel fusion (concepts only) | with 17/07 tensorrt-llm-blackwell | open |
| NVLink vs InfiniBand; Groq LPU (concepts only) | with 17/17 disaggregated-prefill-decode | open |

Skipped on purpose: TensorFlow, Keras (PyTorch is enough), Seaborn (Matplotlib is enough).
