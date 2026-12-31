/* 首页论文目录的基础条目（同步脚本 tools/sync_homepage.py 会在此基础上追加 ICLR 2027 已译论文） */
window.GOOD_PAPERS = {
  papers: [
    {
      id: "1706.03762",
      title: "注意力就是你所需的一切",
      originalTitle: "Attention Is All You Need",
      authors: "Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin",
      year: 2017,
      date: "2026-12-30",
      venue: "NIPS 2017",
      tags: ["Transformer", "注意力机制", "机器翻译", "基础架构"],
      type: "translation",
      summary: "提出完全基于注意力的 Transformer 架构，摒弃循环与卷积，以更高的并行性与更低的训练成本刷新机器翻译与成分句法分析结果。",
      link: "papers/attention-is-all-you-need.html",
      source: "https://www.alphaxiv.org/abs/1706.03762",
      pdf: "https://arxiv.org/pdf/1706.03762",
      featured: true,
      cover: "assets/figures/figure1-transformer.png"
    },

      {
            "id": "5083",
            "title": "EvoSteer：通过激活引导恢复经验驱动智能体演化中的安全性",
            "originalTitle": "EvoSteer: Restoring Safety in Experience-Driven Agentic Evolution via Activation Steering",
            "authors": "Anonymous authors (ICLR 2027 双盲评审)",
            "year": 2027,
            "date": "2026-12-30",
            "venue": "ICLR 2027 满分论文 · #5083 (4,4,4)",
            "tags": [
                  "ICLR 2027 满分",
                  "agent",
                  "evolution",
                  "safety",
                  "activation steering"
            ],
            "type": "translation",
            "summary": "经验驱动的演化使智能体能够在保持骨干模型固定的前提下，通过积累和复用经验来改进自身，但近期研究表明，由此产生的记忆也可能损害智能体的安全性。现有缓解措施主要修改演化机制、调整提示词或引入额外的智能体组件。我们则提出一个不同的问题：能否在不改变演化记忆与演化过程的情况下，直接在模型内部修正这种安全退化？我们发现，检索到的经验会沿一个与安全相关的方向，将有害请求…",
            "link": "iclr2027/evosteer-restoring-safety-in-experience-driven-agentic-evolution-via-activation-steering.html",
            "source": "https://openreview.net/forum?id=20aqR8E6En",
            "pdf": "https://openreview.net/pdf/1a67cfe921d8f5b29fef8cfdb73b8a4ef06ccaf1.pdf",
            "featured": false
      },
      {
            "id": "11995",
            "title": "Integral DeltaNet：基于自适应记忆整合的改进线性注意力",
            "originalTitle": "Integral DeltaNet: Improved Linear Attention with Adaptive Memory Integration",
            "authors": "Anonymous authors (ICLR 2027 双盲评审)",
            "year": 2027,
            "date": "2026-12-30",
            "venue": "ICLR 2027 满分论文 · #11995 (4,4,4)",
            "tags": [
                  "ICLR 2027 满分",
                  "subquadratic model",
                  "linear attention",
                  "delta rule",
                  "gating"
            ],
            "type": "translation",
            "summary": "线性注意力以线性形式替代 softmax 注意力，借助固定大小的循环状态（而非不断增长的键值缓存）实现线性时间计算。这类计算与内存优势使线性注意力在长上下文语言建模中日益受到关注。然而，将过去信息压缩进固定大小状态会引发记忆冲突，阻碍长上下文理解。尽管 DeltaNet 通过 delta 规则更新缓解了记忆冲突，Gated DeltaNet 又在此基础上引入…",
            "link": "iclr2027/integral-deltanet-improved-linear-attention-with-adaptive-memory-integration.html",
            "source": "https://openreview.net/forum?id=2RuXSrvuem",
            "pdf": "https://openreview.net/pdf/889186fef5bff97361b469fb4d9da7975a6048a3.pdf",
            "featured": false
      },
      {
            "id": "12797",
            "title": "TaxoMFM：面向人类肠道微生物组的分类感知基础模型",
            "originalTitle": "TaxoMFM: A Taxonomy-Aware Foundation Model for the Human Gut Microbiome",
            "authors": "Anonymous authors (ICLR 2027 双盲评审)",
            "year": 2027,
            "date": "2026-12-30",
            "venue": "ICLR 2027 满分论文 · #12797 (4,4,4)",
            "tags": [
                  "ICLR 2027 满分",
                  "microbiome foundation models",
                  "representation learning",
                  "computational biology"
            ],
            "type": "translation",
            "summary": "现有人类肠道微生物组基础模型通常采用扁平的分类单元（taxon）表示，限制了其利用已知分类层级的能力。我们提出 TaxoMFM——一个把分类结构融入自监督学习的微生物组基础模型。TaxoMFM 通过分类感知编码与层级组成重构，联合学习跨分类阶元的丰度模式与类群内的相对比例。我们进一步构建了 TaxoGut-HPP，包含来自 231 个来源队列的 100,80…",
            "link": "iclr2027/taxomfm-a-taxonomy-aware-foundation-model-for-the-human-gut-microbiome.html",
            "source": "https://openreview.net/forum?id=Azyz6klPCa",
            "pdf": "https://openreview.net/pdf/fe6acf84bcf13cc861592ca9a8d96933596c8240.pdf",
            "featured": false
      },
      {
            "id": "15829",
            "title": "DynamicKV：面向智能体 LLM 推理的预测式与可逆 KV 缓存精度分配",
            "originalTitle": "DynamicKV: Predictive and Reversible KV-Cache Precision Allocation for Agentic LLM Inference",
            "authors": "Anonymous authors (ICLR 2027 双盲评审)",
            "year": 2027,
            "date": "2026-12-30",
            "venue": "ICLR 2027 满分论文 · #15829 (4,4,4)",
            "tags": [
                  "ICLR 2027 满分",
                  "KV cache quantization; mixed precision; long-chain reasoning; LLM agents; predictive control"
            ],
            "type": "translation",
            "summary": "智能体工作流与长链推理不断保留并访问持续增长的历史，使 KV 缓存成为推理时 GPU 显存的主要开销。现有 KV 量化方法通常在历史 KV 状态进入缓存时确定精度，或在生成过程中单向降低位宽。对真实生成轨迹的分析表明，较早的 KV 状态在经历一段低关注期后仍可能被再次使用；而且，将同一 KV 区域降级对后续推理的影响会随生成阶段增大或减小。为预测未来需求变化…",
            "link": "iclr2027/dynamickv-predictive-and-reversible-kv-cache-precision-allocation-for-agentic-llm-inference.html",
            "source": "https://openreview.net/forum?id=ReOTai8HD3",
            "pdf": "https://openreview.net/pdf/2eac300027846a5740c3b23bc5f97db59914f4e4.pdf",
            "featured": false
      },
      {
            "id": "33909",
            "title": "地形软匹配距离（TSMD）：比较神经调谐空间组织的框架",
            "originalTitle": "Topographic Soft Matching Distance (TSMD): A Framework for Comparing the Spatial Organization of Neural Tuning",
            "authors": "Anonymous authors (ICLR 2027 双盲评审)",
            "year": 2027,
            "date": "2026-12-30",
            "venue": "ICLR 2027 满分论文 · #33909 (4,4,4)",
            "tags": [
                  "ICLR 2027 满分",
                  "Optimal Transport",
                  "Neural Tuning",
                  "Representational Similarity",
                  "Deep Neural Networks"
            ],
            "type": "translation",
            "summary": "神经群体依据其功能调谐有序地分布在皮层组织上，但这种组织方式在个体之间的一致程度仍不清楚。已有工作通常把预定义的调谐变量（如朝向偏好或类别选择性）映射到皮层组织上，并往往通过目视检查来判断不同个体的映射是否相似。这对于复杂自然刺激下的响应尤为受限：此时调谐是高维的，相关轴可能未知或难以解释。本文提出地形软匹配距离（Topographic Soft-Match…",
            "link": "iclr2027/topographic-soft-matching-distance-tsmd-a-framework-for-comparing-the-spatial-organization-of-neural-tuning.html",
            "source": "https://openreview.net/forum?id=CqEHkct4Dm",
            "pdf": "https://openreview.net/pdf/98e78382a643254a3cca0073d530a0ac4372fc6c.pdf",
            "featured": false
      },
      {
            "id": "50478",
            "title": "可变宽度 Transformer",
            "originalTitle": "Variable-Width Transformers",
            "authors": "Anonymous authors (ICLR 2027 双盲评审)",
            "year": 2027,
            "date": "2026-12-30",
            "venue": "ICLR 2027 满分论文 · #50478 (4,4,4)",
            "tags": [
                  "ICLR 2027 满分",
                  "transformer architectures",
                  "large language models",
                  "efficient pretraining"
            ],
            "type": "translation",
            "summary": "扩大模型规模（尤其是深度与宽度）推动了基于 Transformer 的语言模型取得显著进展。然而，大多数架构在各层保持恒定宽度，尽管不同层可能承担不同的计算角色，却分配了固定的参数与计算预算。我们通过提出 × 形 &gt;&lt;former 架构，实证研究了非均匀容量分配。该架构通过一种无参数残差缩放机制，保持较早层与较晚层较宽、中间层较窄。在从 200M…",
            "link": "iclr2027/variable-width-transformers.html",
            "source": "https://openreview.net/forum?id=6pbC57phxh",
            "pdf": "https://openreview.net/pdf/38e3005a3749c371cae5110262bb08a7595b2615.pdf",
            "featured": false
      }

  ]
};
