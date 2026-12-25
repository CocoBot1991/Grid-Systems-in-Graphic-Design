---
title: "网格系统中的色块"
bookPages: [101, 102, 103]
---

<script setup>
import { withBase } from 'vitepress'
</script>

# 网格系统中的色块

<div class="book-spread">
<div class="spread-text">

在印刷中会遇到一个棘手的问题，那就是在一个带有文本的网格中加上一个与网格大小一致的专色色块。这样的话，文本的开始和结束都与色块的边缘重叠到了一起，显然这不是一个令人满意的视觉效果。解决这个问题的方法有两种：

1，专色色块与网格保持一致。不要简单地将文字叠在色

块上，而是根据文本的字号缩进排版——与色块的四边

保持一定的距离，好似文字被“固定“在色块中间。

2. 专色色块的宽度向文本两侧延伸，溢出文本的网格区

域，就好像版心被“固定”在色块中间一样。

当然，这两种方法不一定能达到十全十美。至于专色色块中的文本是否要与其他的文本行对齐，这就取决于设计师的个人偏好了。

有时应内容的需求，某一部分文框一致。文本行的第一个和最后一个本需要比其他部分更突出。解决这类字母，以及文本框的边缘与背景色块完全重合。文字被色块的左、上、右问题的方法有很多种。比如说，可以用黑色或彩色的下划线强调文本，或三面包围，只有一面与白色页面保持者在文本下面增加一个灰色或彩色的一点距离。这样做的结果不但会导致色块。使用这些方法时，设计师也需文本和色块的轮廓都不清晰，还大大地削弱了文本的易读性。要注意一些问题：

如图1所示，色块的大小与文本图2同样也是利用色块作为衬底

</div>
<div class="spread-media">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/21-solid-tint-in-the-grid/fig-p102-spec.webp&quot;)" alt="图：网格系统中的色块应用样张（一）（p.102）" loading="lazy" />
  <figcaption>图：网格系统中的色块应用样张（一）（p.102）</figcaption>
</figure>

</div>
</div>

<div class="book-spread">
<div class="spread-text">

图3色块中文本行上下空一在图4中，为了避免色块色调不行，两边缩进排版。每行文本的首尾可控制等问题，去掉色块，直接把需字母都不会与色块的边缘重合。

要突出显示的文本设置为彩色也是一个不错的解决办法。

红色色块的色调越淡，文本的易读性就越高。如果因为技术因素不能控制色块的色调，致使红色很深，可以在排版时叠加点状网点以降低色调深度。

</div>
<div class="spread-media">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/21-solid-tint-in-the-grid/fig-p103-spec.webp&quot;)" alt="图：网格系统中的色块应用样张（二）（p.103）" loading="lazy" />
  <figcaption>图：网格系统中的色块应用样张（二）（p.103）</figcaption>
</figure>

</div>
</div>
<OriginalPagePreview
  lang="zh"
  :pages="[
    { bookPage: 101, src: '/images/original-pages/zh/p101.webp' },
    { bookPage: 102, src: '/images/original-pages/zh/p102.webp' },
    { bookPage: 103, src: '/images/original-pages/zh/p103.webp' }
  ]"
/>
