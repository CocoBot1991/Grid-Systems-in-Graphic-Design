---
title: "网格的结构"
bookPages: [57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71]
---

<script setup>
import { withBase } from 'vitepress'
</script>

# 网格的结构

在开始设计之前，我们需要对在设计中可能出现的问题进行研究。例如开本的大小、文本与插图的关系、字体的选择、印刷方式以及纸张的品质，这些问题都必须先搞清楚。然后设计师开始通过绘制一些小尺寸的草图来尝试着解决这些问题。草图中的比例关系也应该与最终的版面相对应，这样就可以在设计正式版面时避免一些不必要的麻烦。小尺寸的草图也可以让设计师更容易看到整体的版面布局。

在进行草图绘制时，版面的分栏数是需要考虑的要点之一。对于需要进行图文混排的版面来说，特别是需要使用到大、中、小不同尺寸的图片时，如果使用通栏就会显得版面的自由度太低了。

两栏的分栏方式赋予文本和插图更灵活的变化。第一栏可以用来排文本，第二栏可以排插图，文本和插图也可以排在同一栏中。此外，两栏还可以再细分成四栏。

三栏的分栏方式同样也可以制造出丰富的版面变化，它既能容纳各类文本，又可以编排各种大小不同的插图。三栏还可以进一步细分成六栏。但使用三栏或者六栏有一个短处，那就是栏宽相对狭窄，因此也就不得不选择更小的字体来进行编排。不过，具体的分栏方式还是要取决于版面的需求。通常来说，在版面中需要对大量的文本和图片进行混排时，或者还需要插入大量的数据图表和图形时，四栏则是一种比较优选的分栏方式。

四栏还可以进一步分成八栏、十六栏甚至更多栏，这样的分栏方式更便于统计图表在版面中的展示。

栏宽也影响着版面中的字号大小，也就是说栏越窄，字号就越小。如果栏很窄，字号又很大，那么一行中就只能放几个单词。这就会造成在阅读时快速地回行，并让读者的眼睛感到疲劳。

在阅读宣传册、书籍以及报纸时，眼睛的正常阅读距离大约在30到35cm之间。在这个距离之内的文本比较容易让读者接受。同时，设计师也要尝试使用两栏、三栏、四栏以及不同的字号来调节版面布局，直到得到一个较为可行的解决方案。

此时就可以将之前所绘制的草图进行比较，然后放弃一些明显不适合的方案，直至最后只剩下一到两个方案，并将它们进行等比例绘制，再进一步比较，直到最终只剩下一个方案。现在通过选择正文字体的大小就已经能够推算出文本行的高度，再将这个高度绘制在草图的分栏中，然后将网格与版面重叠，去检验需要多少文本行才能适应网格。

需要注意的是，文本行的首行与末行必须与单元网格的顶端和底部完全吻合。这样的尝试很难一次成功，在大多数案例中，单元网格不是太高了就是太低了。另一个需要检查的就是文字栏的高度是否与单元网格的高度一致。当然，它们之间允许存在一些误差。实际上，一开始我们就可以利用近似值的方式来解决这类问题。

设计工作处于这个阶段时，建议适当地做一些计算。这里我们举一个具体的例子就能让大家明白为什么。

首先我们假设文本在设定的分栏中有57行。然后再用4格网格来划分分栏，也就是说分栏被划分为4个等份的单元，4个单元之间都有一个文本行作为间隔。这个间隔就是我们通常所称的“空行”（empty line），即在这个文本行中保持空白。

构成一个57行的分栏高度就要先减去3个“空行”，再用剩下的54行来填充4格网格。我们将54除以4就得到了每个单元网格可以放置13.5行。但在版面编排中没有半行的概念，所以我们就需要寻找一个既接近于54又能符合4格网格倍率的数字。如果每个单元网格放置13行，再包括3个“空行”，通过计算就可以得到一个55行的行数（4x13+3=55）。

现在我们再对草图做一些调整，并进一步确定分栏的数量。如果我们选择两栏的分栏方式，每栏容纳55行，再分成4个单元网格。这些单元网格可以用来放置插图。

校正后的55行可以精确地嵌入4格网格系统，每13行组成一个单元网格，每个单元网格之间间隔一行。栏的高度是54西塞罗8点，也就是总共656点，相当于24.7cm。在两栏版面中，如果左栏可以容纳55行文本，那么右栏中的图片就必须按照4格网格的结构来进行排版，每张图片上下间隔一行的高度，图片的顶部和底部就能与文本行的顶线与底线对齐。

在一个成熟的网格系统中，不仅正文字体需要与图片对齐，同样版面中的图注、正文标题、标题与副标题都需要与图片对齐。为了显示图注与正文之间的层级关系，图注字体通常会用斜体或者小字号的字体来区分。如果需要图注字体与正文的文本行对齐，那么就必须同时考虑它们的行距，并确保它们的高度相同。换句话说，就是两行6点字号、6点行距的图注（=12点）相当于一行10点字号、12点行距的正文。只要按照这个倍率，图注的文本行就能与正文的文本行对齐。同时，6点字号的图注也应该绘制在草图中。如果图注在图片的下方，那么在图注与图片之间应保持间隔一行的距离。

在进行这类计算时，必须保证正文字体的字号和行距值与标题字体的字号和行距值之间具备一定的倍率关系。例如，我们选择一个20点的字号、24点的行距作为标题（=24点），就能与两行10点字号、12点行距的正文字体对齐（=24点）。

所以，如果标题行能与正文的文本行对齐，那么单元网格也能做到统一。标题的设计结束后，排版才算完成。

如果想采用另一款字体来解决版面问题，那么也需要遵循同样的步骤和遵守同样的原则。当版面中遇到插图、表格、统计图等元素时，也应按照网格系统来排版，即把它们的大小设计成与单元网格相同的尺寸。

有时几个单元网格也可以合并成一个更大的单元网格。无论在什么情况下，网格的顶部与底部都必须与文本行对齐。

当调整好文本行与单元网格之间的关系后，就必须确定版心（type area）与页面之间的关系是否符合设计的要求，并且还很美观。这样一来，就需要继续斟酌页边距的比例，即天头与地脚、订口与切口之间的关系是否合适，以及它们与版心的关系是否协调。

如果结果并不令人满意，那么我们就需要再次从头开始调整。这个工作也许会花很多时间，但却非常值得，因为这样的调整将会影响到出版物的最终呈现。

<div class="book-spread">

<div class="spread-text">

步骤1：设置版心步骤2：将版心分为两栏步骤3：将两栏分成单元网格步骤4：对比文本行的高度与单元网格的高度这里有一个较为实用的方法来确定版面中的文本和图片的位置，具体步骤如下：

图1

设计师需要在1:1的草图上先绘制出版心的高度与宽度，井确信在功能和美观上都达到最佳效果。

图2

在版心位置确定以后，再将版心分为两栏、三栏或者更多栏。在这里我们就以两栏为例。它将版心垂直平分为两个部分，并通过一个栏间距来区分这两部分。

图3

接着设计师再将分栏横向分为2个、3个或者更多个的单元区域。

图4现在设计师必须决定版心中正文字号和行距的大小。假设使用10点的字号、13点的行距就能保证达到文本的易读性，然后再检查单元网格的高度，并计算出在这个单元网格中可以排多少行字号为10点大小的文本行。在大多数情况下，设计师会通过调整单元网格的高度来满足特定的文本行数量，具体来说就是让单元网格高一点还是低一点。

</div>

<div class="spread-media multi-grid">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p061-01.webp&quot;)" alt="图 1：网格示意图（第 61 页）" loading="lazy" />
  <figcaption>图 1：网格示意图（第 61 页）</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p061-02.webp&quot;)" alt="图 2：网格示意图（第 61 页）" loading="lazy" />
  <figcaption>图 2：网格示意图（第 61 页）</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p061-03.webp&quot;)" alt="图 3：网格示意图（第 61 页）" loading="lazy" />
  <figcaption>图 3：网格示意图（第 61 页）</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p061-04.webp&quot;)" alt="图 4：网格示意图（第 61 页）" loading="lazy" />
  <figcaption>图 4：网格示意图（第 61 页）</figcaption>
</figure>

</div>

</div>

<div class="book-spread">

<div class="spread-text">

步骤5：划分单元网格步骤6：将单元网格与文本行匹配步骤7：最终形成6格网格步骤8：将文本行与单元网格对产圏5/6

右栏的区域是专为图片、图表或者照片等其他元素预留的。它们之间上下排列，为了避免它们互相交盤，可以用1个文本空行来间隔。

图片之间也可以用1行或者更多行来间隔。如果说在划分单元网格时，上下两格单元网格之间通过1个空行来区分的话。那么在设置网格时，就需要考虑到这个作为间隔的空行。

在3格单元网格中，中间就需要2个空行。同理，在4格单元网格中，中间就需要3个空行。

图7/8图7使用的是6格网格系统，并与26行的版心相匹配。在图8中，每个单元网格的顶线与底线都分别与文本行对齐。

</div>

<div class="spread-media multi-grid">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p062-01.webp&quot;)" alt="图 5：步骤5：划分单元网格" loading="lazy" />
  <figcaption>图 5：步骤5：划分单元网格</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p062-02.webp&quot;)" alt="图 6：步骤6：将单元网格与文本行匹配" loading="lazy" />
  <figcaption>图 6：步骤6：将单元网格与文本行匹配</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p062-03.webp&quot;)" alt="图 7：步骤7：最终形成6格网格" loading="lazy" />
  <figcaption>图 7：步骤7：最终形成6格网格</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p062-04.webp&quot;)" alt="图 8：步骤8：将文本行与单元网格对齐" loading="lazy" />
  <figcaption>图 8：步骤8：将文本行与单元网格对齐</figcaption>
</figure>

</div>

</div>

<div class="book-spread">

<div class="spread-text">

8格网格系统，用每幅图片之间的1个空行来放图注8格网格系统，用每幅图片之间的3个空行来放图注

图9/10

如果网格中的图片只是对应单行图注，那么相对来说问题还是比较容易解决的。这往往还取决于每个版面中图片的数量，通常来说单元网格之间的垂直间隔必须比水平间隔宽一些，因为在图片下方的位置要放图注。

当然，图注也可以放在页面的底

部，或者其他方便的地方。

如果必须将图片网格与不同字号的版心进行匹配，任务就会变得更困难和费时。

如果图片网格与版心完全吻合的话，那么图片的顶边与底边就可以与文本行始终保持对齐。也就是说无论是何种尺寸的图片，它们的顶边与底边都需要与相邻的文本行精确地对齐。为了达到这个目的，文本行和图片的高度都应该进行相应的调整。

</div>

<div class="spread-media multi-grid">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p063-01.webp&quot;)" alt="图 9：8格网格系统，用每幅图片之间的1个空行来放图注" loading="lazy" />
  <figcaption>图 9：8格网格系统，用每幅图片之间的1个空行来放图注</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p063-02.webp&quot;)" alt="图 10：8格网格系统，用每幅图片之间的3个空行来放图注" loading="lazy" />
  <figcaption>图 10：8格网格系统，用每幅图片之间的3个空行来放图注</figcaption>
</figure>

</div>

</div>

<div class="book-spread">

<div class="spread-text">

18格网格系统

就像图片的高度需要调整一样，图片的宽度也需要与分栏的宽度相匹配。但必须注意的是，文本行的长度是根据正文字体字号来决定的，并且还要保证这是一个可以正常阅读的长度。也就是说每行的长度至少需要7个英文单词组成。同时，文本行的长度还能满足插图的排版需要。

所以，在设置图片网格时，需要同时兼顾文本栏与图片的宽度。

根据图注字号的大小，图片之间的垂直间隔可以选择1行、2行、3行或者更多的空行来放置图注。不过，它们之间的间隔只能采用整行数（不能采用半行），图片的高度才能与文本栏相对应。

图1/2

图1中的文本栏与图218格网格系统进行匹配。文本采用了左端对齐的方式，右端形成自由的锯齿状轮廓。虽然整个文本行并没有撑满网格，但每个单词之间的间隔是相等的，只有很少的单词会因断行而被拆开。

</div>

<div class="spread-media multi-grid">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p064-01.webp&quot;)" alt="图 11：53行的版心与18格网格系统进行匹配" loading="lazy" />
  <figcaption>图 11：53行的版心与18格网格系统进行匹配</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p064-02.webp&quot;)" alt="图 12：18格网格系统" loading="lazy" />
  <figcaption>图 12：18格网格系统</figcaption>
</figure>

</div>

</div>

<div class="book-spread">

<div class="spread-text">

53行的文本行与18格网格系统局部细书

图3/4

横向的网格线将文本栏分割为几个单元，并呈现了文本行是如何与网格对齐的。在网格系统中，图片的顶边应该与文本行中大马字母的顶端对齐，图片的底边应该与文本行中小写字母的降部线对产。

在这个两栏的版心里，正文字体

采用了一款无衬线字体的中等体，字号为10点，行距为13点，文本采用了左端对产右端不对齐的排版方式。在这样的版面中，分栏的长度与字号的大小相称。行距也有足够的距离来保证阅读的愉悦感。

除此之外，版心不仅在版面中保持了足够的空间，而且版心周围不同宽窄的页边距也让设计充满了张力。

图例中的红线把版心平分为18个单元网格。每个单元网格之间总是保留一个空行，这个空白的区域是用来放置图注的。

</div>

<div class="spread-media">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p065-full.webp&quot;)" alt="图：网格系统划分与版面构图示例（第 65 页）" loading="lazy" />
  <figcaption>图：网格系统划分与版面构图示例（第 65 页）</figcaption>
</figure>

</div>

</div>

<div class="book-spread">

<div class="spread-text">

7点、10点和20点的字体在网格中

图5

在图例中，在前三栏中每栏的字号都不同，第四栏标示了前三栏字体的水平分隔线。

第一栏字体的字号为7点、行距为8点，第二栏字体的字号为10点、行距为12点，第三栏字体的字号为20点、行距为24点。红色的横线将文本行平分为若干组，在每组中，字号为7点的文本是3行，字号为10点的文本是2行，字号为20点的文本栏是1行。

每两根红色横线之间的距离是24点，这个距离相当于3行字号为7点、行距为8点的文本行（3×8=24点），相当于2行字号为10点、行距为12

点的文本行（2x12=24点），相当于1行字号为20点、行距为24点的文本行（1x24=24点）。

现在，假设一张与文本栏宽度一样的图片，其高度相当于从第一根红色横线到第7根红色横线。无论是这三栏里的任何一栏，这张图片的顶边与底边都能与文本行水平对齐。

如果在这张图片下面还要放一张同样尺寸的图片，那么我们就会在两张图片之间留出一个相当于两根红色横线之间的距离，这样两张图片就不会直接碰触，而且这张图片的顶边与底边也将与文本行对齐，即在同一个水平线上。

</div>

<div class="spread-media multi-grid">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p066-01.webp&quot;)" alt="图 14：7点、10点和20点的字体在网格中
  <figcaption>图 14：7点、10点和20点的字体在网格中
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p066-02.webp&quot;)" alt="图 15：网格示意图（第 66 页）" loading="lazy" />
  <figcaption>图 15：网格示意图（第 66 页）</figcaption>
</figure>

</div>

</div>

<div class="book-spread">

<div class="spread-text">

将版心划分为大小相等的单元网格练隆迎國迎9昆练版樂國樂の天尔司急坚实

图6/7

53行的版心可以划分为9格网格系统，每格中有5行，每格之间空一行。或者划分为6格网格系统，每格有8行，每格之间空一行。

如上所述，单元网格之间的空行是为了间隔图片，并给图注或图标留有一定的空间。文本行的数量也决定了单元网格的数量。一个59行文本行的版心可以有5种划分方式：

a.12格网格系统，每格有4行，每格之间空一行。

b.10格网格系统，每格有5行，每格之间空一行。

c.6格网格系统，每格有9行，每格之间空一行。

d. 5格网格系统，每格有11行，每格之间空一行。

e. 4格网格系统，每格有14行，每格之间空一行。

</div>

<div class="spread-media multi-grid">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p067-01.webp&quot;)" alt="图 16：将版心划分为大小相等的单元网格" loading="lazy" />
  <figcaption>图 16：将版心划分为大小相等的单元网格</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p067-02.webp&quot;)" alt="图 17：将版心划分为9格网格系统和6格网格系统" loading="lazy" />
  <figcaption>图 17：将版心划分为9格网格系统和6格网格系统</figcaption>
</figure>

</div>

</div>

<div class="book-spread">

<div class="spread-text">

36格网格系统

图8

在图1至3中，采用了两栏的分栏方式。上图中的版心进一步将两栏平分成四栏。在这个网格系统中，既可以用两栏来设计，也可以用四栏来设计。

图9

红线标示的区域是图10至图13所使用的网格系统。在以下图例中，红色线框上方的空白区域是预留给标题文字的，页码被设置在第二栏文本起始的下方，并空两行。

</div>

<div class="spread-media multi-grid">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p068-01.webp&quot;)" alt="图 18：36格网格系统的版心" loading="lazy" />
  <figcaption>图 18：36格网格系统的版心</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p068-02.webp&quot;)" alt="图 19：36格网格系统" loading="lazy" />
  <figcaption>图 19：36格网格系统</figcaption>
</figure>

</div>

</div>

<div class="book-spread">

<div class="spread-text">

以H家翻紧盆助外某超母场服迎图带有图片网格的版心

图10

在这个版面的网格系统中有标题和两栏的正文。标题和正文之间的大量留白表示一种停顿，同时还强调标题的重要性。

图11

为了营造某种氛围而不刻意突出某张图片，设计师将图片进行上下左右紧密地排列，图片之间也不使用其他元素来间隔。

</div>

<div class="spread-media">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p069-full.webp&quot;)" alt="图：网格系统中标题与正文匹配示例（第 69 页）" loading="lazy" />
  <figcaption>图：网格系统中标题与正文匹配示例（第 69 页）</figcaption>
</figure>

</div>

</div>

<div class="book-spread">

<div class="spread-text">

，北能品母缘版迎区我國北國，翻紧盈4紧谈迎区

图12

图片、图注与网格系统相对应，通过图片与文本之间大小的对比，营造出一种有趣的版面张力。

图中的图注文字垂直对齐，并与图片栏交错排列。如果想要让版面显得更加生动，用尺寸相同的图片来调节页面中的留白是一种不错的方式，否则版面会显得沉闷和乏味。

图13

图中呈现的排版方式也许是网格系统中使用的最简单的方式了。在这个例子中，我们需要考虑的是用最简单的方式去处理图片和文本在网格中的关系。

页面中展示了一种简单的图片组合，有垂直的大图，也有宽幅的和长条的小图。这种组合足以为版面创造出一种充满活力的印象，并使文字和图片自身也显得非常生动。

</div>

<div class="spread-media multi-grid">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p070-full.webp&quot;)" alt="图：网格系统中的照片、正文与图注示例（第 70 页）" loading="lazy" />
  <figcaption>图：网格系统中的照片、正文与图注示例（第 70 页）</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p071-01.webp&quot;)" alt="图 21：网格示意图（第 71 页）" loading="lazy" />
  <figcaption>图 21：网格示意图（第 71 页）</figcaption>
</figure>

</div>

</div>

<OriginalPagePreview
  lang="zh"
  :pages="[
    { bookPage: 57, src: '/images/original-pages/zh/p057.webp' },
    { bookPage: 58, src: '/images/original-pages/zh/p058.webp' },
    { bookPage: 59, src: '/images/original-pages/zh/p059.webp' },
    { bookPage: 60, src: '/images/original-pages/zh/p060.webp' },
    { bookPage: 61, src: '/images/original-pages/zh/p061.webp' },
    { bookPage: 62, src: '/images/original-pages/zh/p062.webp' },
    { bookPage: 63, src: '/images/original-pages/zh/p063.webp' },
    { bookPage: 64, src: '/images/original-pages/zh/p064.webp' },
    { bookPage: 65, src: '/images/original-pages/zh/p065.webp' },
    { bookPage: 66, src: '/images/original-pages/zh/p066.webp' },
    { bookPage: 67, src: '/images/original-pages/zh/p067.webp' },
    { bookPage: 68, src: '/images/original-pages/zh/p068.webp' },
    { bookPage: 69, src: '/images/original-pages/zh/p069.webp' },
    { bookPage: 70, src: '/images/original-pages/zh/p070.webp' },
    { bookPage: 71, src: '/images/original-pages/zh/p071.webp' }
  ]"
/>

