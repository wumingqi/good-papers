/* ============================================================
 * 论文目录（本站点唯一的数据文件）
 * 新增论文时，只需在 GOOD_PAPERS.papers 数组中追加一个对象，
 * 并把对应的中文译文 / 原版 PDF 放到本站目录即可，首页会自动更新。
 *
 * 字段说明：
 *   id        建议用 arXiv 编号，仅作标识
 *   title     展示标题（中文译文填中文标题，原版可填英文标题）
 *   originalTitle  英文原题（可选）
 *   authors   作者列表（可选）
 *   year      发表年份
 *   date      收录日期 YYYY-MM-DD（用于排序）
 *   venue     会议 / 期刊（可选）
 *   tags      主题标签数组
 *   type      "translation" 中文译文 | "original" 原版 | "note" 笔记
 *   summary   一句话简介
 *   link      站内相对链接（如 "papers/xxxx-zh.html" 或 "files/xxxx.pdf"），为空则只展示外链
 *   linkLabel 站内链接按钮文案（可选，默认「阅读译文」/「阅读原版」）
 *   source    原文页面链接（如 alphaXiv / arXiv）
 *   pdf       原文 PDF 链接（可选）
 *   featured  设为 true 则在首页顶部重点展示
 *   cover     重点展示配图路径（可选，默认使用第一张图）
 * ============================================================ */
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
