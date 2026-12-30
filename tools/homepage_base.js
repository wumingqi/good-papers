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
    }
  ]
};
