---
title: "页边距"
bookPages: [39, 40, 41]
---

<script setup>
import { withBase } from 'vitepress'
</script>

# 页边距

版心的周围始终会留有空自的区域，这就是我们所说的页边距。页边距的设置一方面受制于技术，因为书籍在装订时会有1到3mm左右的外边被误裁掉。通常，我们都会为页面留有5mm的出血位置来平衡这种误差。所以，如果页边距设置不当，就会因裁切误差导致文本残缺不全。另一方面，页边距的设置也有审美的因素，因为比例协调的页边距可以提高读者阅读时的愉悦感。几个世纪以来，所有经典的排版作品都有着一个完美的页边距，它们都是通过黄金分割或者一些数学公式精确计算出来的。

页边距不能设置得过窄，这是为了防止在装订裁切过程中破坏文本内容。页边距太窄加上裁切误差，会让页面看上去是斜的。页边距越富余就越能减少裁切上的不确定性，并且还能降低对于设计品质感的破坏。

一个具有敏锐洞察力的设计师总会尽他所能地去创造一个拥有最大张力的版面比例。仔细研究一下古登堡、卡斯隆、加拉蒙、博多尼的书籍设计作品，还有20世纪的现代设计先锋们，如扬、奇肖尔德、卡雷尔·泰格（Karel Teige）、莫霍利·纳吉、马克斯·比尔（Max Bill）等，他们设计为我们提供了宝贵的经验。

对于画册来说，如果版面中的图片需要整版呈现的话，建议可以不设置页边距，也可以在对页中采用撑满整个版面的形式。通常来说，这类出血的图片版面会与有页边距的版面混合使用。如果这些版面配合得当，那么设计会显得十分大气。

呆板的页边距页边距和它在版面中的比例关系，即页边距与版面中其他元素之间的关系，它们会对版面的整体效果产生很大影响。如果页边距在版面中所占的比例太小，那么读者不但会觉得页面过于饱满，而且在他们拿起印刷品时，手指会不经意地遮挡住一些文字或图片，影响正常阅读。如果页边距在版面中所占的比例过大，不但会造成一种奢侈感，还会导致文本稀疏，总有一种读不完的感觉。

相反地，稳定、平衡和比例协调的页边距会让人产生舒服和轻松的感受。这也是为什么所有优秀的字体排印师在进行编排设计时都十分关注这个问题。一个拥有恰当距离的页边缺乏功能性的页边距距同时也是印刷技术上的需要，因为书籍或者册页在进行装订裁切的过程中，出血位置可能会有多达5mm的误差。

<div class="book-spread">

<div class="spread-text">

在图1中，版心位置在视觉上过于偏高，所以整体看上去版心似乎要聚出版面了。

在图2中，版心位置又过于低，它看上去好像要掉出页面。在这两个例子中，页面中有两边的页边距都是相同的，这种缺少对比的设置看起来显得呆板无力。

</div>

<div class="spread-media multi-grid">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/11-margin-proportions/fig-p040-01.webp&quot;)" alt="图 1：呆板的页边距" loading="lazy" />
  <figcaption>图 1：呆板的页边距</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/11-margin-proportions/fig-p040-02.webp&quot;)" alt="图 2：缺乏功能性的页边距" loading="lazy" />
  <figcaption>图 2：缺乏功能性的页边距</figcaption>
</figure>

</div>

</div>

<div class="book-spread">

<div class="spread-text">

过于匀称的页边距

比例协调的页边距

在图3中，尽管版心的高度设置得很合适，但是页边距在上、左、右3个方向上的尺寸都是相同的，这个效果也不太理想。过于平均的页边距永远不会产生一个生动的版面，那是因为它们总是给人一种乏味和欠考虑的感觉。

图4有着一个比例合适的页边距，它看起来很舒服。而且很明显这是一本书对页中的左半部分，因为页面中的右边边距预留出的宽度足以应付装订时需要耗损的宽度。像这样的版心设置比较适用于文学类的书籍，但是并不适用于广告宣传册。因为页边距预留的距离相对于成本来说有些过于奢侈了。

</div>

<div class="spread-media multi-grid">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/11-margin-proportions/fig-p041-01.webp&quot;)" alt="图 3：过于匀称的页边距" loading="lazy" />
  <figcaption>图 3：过于匀称的页边距</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/11-margin-proportions/fig-p041-02.webp&quot;)" alt="图 4：比例协调的页边距" loading="lazy" />
  <figcaption>图 4：比例协调的页边距</figcaption>
</figure>

</div>

</div>

<OriginalPagePreview
  lang="zh"
  :pages="[
    { bookPage: 39, src: '/images/original-pages/zh/p039.webp' },
    { bookPage: 40, src: '/images/original-pages/zh/p040.webp' },
    { bookPage: 41, src: '/images/original-pages/zh/p041.webp' }
  ]"
/>

