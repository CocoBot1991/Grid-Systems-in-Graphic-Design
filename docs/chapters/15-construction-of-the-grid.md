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

步骤1：设置版心步骤2：将版心分为两栏这里有一个较为实用的方法来确定版面中的文本和图片的位置，具体步骤如下：

图1

设计师需要在1:1的草图上先绘制出版心的高度与宽度，井确信在功能和美观上都达到最佳效果。

图2

在版心位置确定以后，再将版心分为两栏、三栏或者更多栏。在这里我们就以两栏为例。它将版心垂直平

步骤3：将两栏分成单元网格步骤4：对比文本行的高度与单元网格的高度的字号、13点的行距就能保证达到文分为两个部分，井通过一个栏间距来区分这两部分。

本的易读性，然后再检查单元网格的图3

高度，井计算出在这个单元网格中可接着设计师再将分栏横向分为2

以排多少行字号为10点大小的文本个、3个或者更多个的单元区域。

行。在大多数情况下，设计师会通过

<div class="book-spread">

<div class="spread-text">

调整单元网格的高度来满足特定的文图4现在设计师必须决定版心中正文本行数量，具体来说就是让单元网格高一点还是低一点。字号和行距的大小。假设使用10点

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

步骤5：划分单元网格步骤6：将单元网格与文本行匹配Als de Abderten beschios

daB es ein Natonaltheater

muBte ihr Theater nottolg！

sich daB de Schauspele dl

Fall. sondern weil se von A

Tenuosamen Anzahi einne

tur Ehre der Stadt und Rer）

nihrem eicenentmann

Sckel vermooe oer An w

Hurcerschalt war vor cer「

in eseilschatten ocerwel

Nachsicht gegen die Natior

daB es ein Nationatheater

muBte ihr Theater notfolg！

Der Respekt den die Abad

ich. daf de Schauspieiecl

Fall sondern wei sie von A

gonugsamen Anzahl einhe

Tr Ehre der stadt und Res

ihrem eigenen Mitel anz

S auf nosten des ceme

Burgerschatt war, vor derH

ndenkenlisbie5250k

Zet in Rom sagt Scrbimu：

m Verdenst ancercchn

machte Tragoden. wer

strotzende Perioden aufzut

in Gesellschaften oder Woil

Nachsicht gegen die Nation

machte. So ein gedankenie

图5/6

右栏的区域是专为图片、图表或者照片等其他元素预留的。它们之间上下排列，为了避免它们互相交叠，可以用1个文本空行来间隔。

图片之间也可以用1行或者更多行来间隔。如果说在划分单元网格时，上下两格单元网格之间通过1个空行来区分的话。那么在设置网格时，就需要考虑到这个作为间隔的空行。

在3格单元网格中，中间就需要2个空行。同理，在4格单元网格中，中间就需要3个空行。

图7/8图7使用的是6格网格系统，并与26行的版心相匹配。在图8中，每

步骤7：最终形成6格网格步骤8：将文本行与单元网格对齐Als die Abderten beschios

daf es ein Natonaitheater

muBte ihr Theater notfolgl

Der Respekt den de Abde

sich, cabce ocnauspeie（

Fall, sondern wel sie von A

SehusSmenAnTN ArNa

zur Ehre der Stadt und Rer

P ihrem egenen Mitel an：

Sefuhie, abdertische Sitte

verarbeitet werden soliten.

Dies auf Kosten des gemei

Sackel vermoge der Art wi

weil es damals noch nichtr

muBte, und also ohnediest

Burgerschalt war vor der H

zu denkenl Es bleb also ke

aufzumunternc d. alle Wan

Sieh nicht ins Maut oder.w

Zet in Rom sagt Scribimur

zum Verdenst angerechnet

so machte Tragoden, wer A

strotzende Perioden autzut

in Gesellschaften oder Wei

<div class="book-spread">

<div class="spread-text">

Nachsicht gegen die Natio

machte. So ein gedankenie个单元网格的顶线与底线都分别与文本行对产。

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

8格网格系统，用每幅图片之间的1个空行来放图注Anteil der reinen Typogr zweiten zu derGruppe vC

Warsich darFillawosnae notwendig oine strenge Trennung versuchen und dais！

unterscheiden dabel nach Art und Aniage vor allem rmt

men dabel einmal Tu-dem Antei derrninenTyroorannie

Druckerzeugnissen, bel denen das rein Typographische

schlledt fur uns Arbeiten, die in Ihrer

sins.osizs or aass Goetonitss ihee Frtetahrn

rogen stin. Demgeginiber stent die zweite Gruppa

Gestaltung augonacheinlich die Hand dee Gebrauchegr

Dlete Arbeiten bezishen ihve Wirkungskraft aus dem

sCher Mittel untercenen dzrtvooomohiche Antaman

die Funktion der unbedicgt notwendigen Textwieders itellen,daf derAnteil der reinen Typographie Im Laufec

verleren hat ja daB der offenkundigeEnbruch der freie

ausschlieBlich dem Setrer vorbehalten war, eine nicht

sirmische Aufwirtsentwickiung von Industrie und Wir dieAuteinancersetrtno Um Aosatmalkee wanauer

die die Einberiehung Immer neuer und phantasievolle

nibige Werbung sind bekanetich so tange richtig ar

Wer sich derFuile von Druckerzeugnissen alierArt bo.

notwendig oine strenge Trennung versuchen und dast

Druckerzeugnitsen, bei denen das rein Typographische

Setzers verdanken, strena Gonommon also Arbeiten.d

Form-tnd Fiichnelementen.sowoit sie ais typogrp

baute werden kinnor Negatlvitzungon und mertarl

zouen sein Demgegenibor steht dile zweite Gruppe.

Sestaltung aueenscheinlich die Hand des Gebrauchsgr

Dlese Arbeiten bozieten thre Wirkungskraft aus dem

Bcher Mittel, uniter denon der typographische Antoll de

die Funktion der unbedingt notwendigen Textwtedors

Diese Arboiter bertehon ihre Wirkungskraft aus dor

图9/10

如果网格中的图片只是对应单行

图注，那么相对来说问题还是比较容

易解决的。这往往还取决于每个版面

中图片的数量，通常来说单元网格之

间的垂直间隔必须比水平间隔宽一些，

因为在图片下方的位置要放图注。

当然，图注也可以放在页面的底

8格网格系统，用每幅图片之间的3个空行来放图注Art und Anlage vor all der Gestaltung und kommen

Wird notwendic oine stronce renn teilen. Wir unterscheiden dabei nach）

Staltun' und kommen dabet einmal zu dem Ante zweiten zu der Gruppe von Drckere

erster Gruppe der reine

nisse ihre Entstehune。

Jenommen sio Aroelten, gre

tung augonscheinlich cre

Dhischer Wittel,unter denen der typecraphische A

oatz nur die Fufkbon Ger unbedir

der Drucktechniken soll im Rahmen dieser Zeilen ni

nichat festzustellen, daB der Anteil der reinen Typor

rhoblich an Boden verloren hat, j4, daf der offenku

SSich dem Setze

in eine Domine, die fruher aussche

TuleucnenceTatsacne iKt Die stur

schaft hat eo mit sich gebracht, dal die Auseins

en hat, die di

Kauleroewinnuno Formen ano phantasievollerer Mittel in der Werbung bedingen

ellen Mittel for eir

willeDie autoewencsten Finar

kanntiich so lange richtig anceiegt, wie sie cine en wer sich der Fulle von Drucker wird notwendig oine strenge Trennung versudhen ur

teilen. WYif unterscheiden dabci nach Art und Anianl

staltung und kommen dabei einmal zu dem Antei

weiten zu der Gruppe von Drucker

gening.ja seinem Umtang nach von auscesproch

rstere Gruppe der reinen Typc

Isso ihre Entstehung der Skirre eines Grapl

nenommen also Arbeiten. die anter era

eiementen, sowoit sie ais fypographisches Mate

kOnnen, Negativatzungen und mehrtartiger Druck+

Domgegeniber steht die rweite Gruppe. deren Hi

ung augenscheinlich die Hand des Gobraudhegrapl

Trennung versuchen und das Material in Gruppen u

部，或者其他方便的地方。

<div class="book-spread">

<div class="spread-text">

底边都需要与相邻的文本行精确地对如果必须将图片网格与不同字号齐。为了达到这个目的，文本行和图的版心进行匹配，任务就会变得更困片的高度都应该进行相应的调整。难和费时。如果图片网格与版心完全吻合的话，那么图片的顶边与底边就可以与文本行始终保持对齐。也就是说无论是何种尺寸的图片，它们的顶边与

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

53行的版心与18格网格系统进行匹配

Wer sich der Fulle von Druckerzeugnissen allerArt b

notwendig sine strenge Trennung versuchen und da

men dabei oinmal zu dem Anteil derreinenTypograp

Druckerzeugnissen bel denen das rein Typographisc

direr Bedeutung ist. Die orst

schliest fir uns Arbeiter

sind、gleichviel ob diese Erzeugnisse mhre Entsteh

Setzers verdanken, streng gonommen also Arbeiten.

Form-und Flache

soweit sie als typogr

baute worden konner

Negativatrungen und mehrti

steht de zweite Gruppr

rogen SHin Demgegr

Diese Arbeiten beziehen ihre Wirkungskratt aus de

scher Mittel, unter denen der typographische Anteil

die Furktion der unbedingt +

endigen Textwiede

techriken soll im Ran

men dieser Zeilon nicht beruh

stellen daB der Antell derr

anenTypogfacnie t Lau

erloren hat, jA.dad der offerkundige Einbruch der

usschiieBlich dem Setzer vorbehuaiten war,sine nid

trmische Aufw irtsentwicklung von Industrie und

die Auseinandersetrung um Absatzmirkte und Kaufe

die die Einbeziehung

wenn man sim Geschaft bleiben willw. Die aufgewen

matige Werbung sind bekanmelich so lange richtig

Resonanz beim Empfanger zur Folge haben.Eine wa

ROtwenoi eine Stence Trennung versuchen une

unterscheiden dabei nach Art und Anlage vor allom z

men dabei sirmai zu dem Anteil derreinen Typograp！

Druckerzeugnissen, bel denen das rein Typographis

ausgesprochen sokundirer Bedeutung ist. Die orster

schiiest fir uns Arbeiten, die in ihrer Gesamtkonzep

sind, gleichviel ob diete Erzevgnisso thre Entstehu

Setzers verdanken, streng genommen also Arteiten

Scher felSrter denen oef Wowrahecne nne

tollien,daB der Antei der reinen Typographie im Laut

offenkundigeEinbruch derfn

tsovon Indutrie und V

mef neuer und phantasievc

nwille.Die aufcewe

mibige Werbung sind bekarntlich so fange richtig

Resonanz beim Empfinger zur Foige haben,EmeWe

Sein, uam das Interessc就像图片的高度需要调整一样，图片的宽度也需要与分栏的宽度相匹配。但必须注意的是，文本行的长度是根据正文字体的字号来决定，并且还要保证这是一个可以正常阅读的长度。也就是说每行的长度至少需要7个英文单词组成。同时，文本行的长度还能满足插图的排版需要。

所以，在设置图片网格时，需要同时兼顾文本栏与图片的宽度。

根据图注字号的大小，图片之间的垂直间隔可以选择1行、2行、3行或者更多的空行来放置图注。不过，它们之间的间隔只能采用整行数（不能采用半行），图片的高度才能与文本栏相对应。

<div class="book-spread">

<div class="spread-text">

18格网格系统

图1/2图1中的文本栏与图218格网格系统进行匹配。文本采用了左端对齐的方式，右端形成自由的锯齿状轮廓。虽然整个文本行并没有撑满网格，但每个单词之间的间隔是相等的，只有很少的单词会因断行而被拆开。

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

图3/4

横向的网格线将文本栏分割为几个单元，并呈现了文本行是如何与网格对齐的。在网格系统中，图片的顶边应该与文本行中大马字母的顶端对齐，图片的底边应该与文本行中小写字母的降部线对产。

在这个两栏的版心里，正文字体

局部细节Umfang lieBt Fuille von Druckerze er Sichtung gegenuibersieht, wird Trennung versuchen und das Ma m zweiGruppen der Gestaltungi al zu dem Anteil der reinenTypog zu der Gruppe von Druckerzeug！nTypographische gering,ja sein sgesprochen sekundarer Bedeu pe der reinen Typographie umsc ie in ihrer Gesamtkonzeption aus nerstellt sind, gleichvielob diese Wer sich der Fulle von gesproche m zweiGruppen der Gestaltung！Trennung versuchen und dasnac nerstellt sind, gleichvielob diese ie in ihrerGesamtkonzeption aus pe der reinen Typographie umsc

宽窄的页边距也让设计充满了张力。采用了一款无衬线字体的中等体，字号为10点，行距为13点，文本采用图例中的红线把版心平分为18了左端对齐右端不对齐的排版方式。

<div class="book-spread">

<div class="spread-text">

个单元网格。每个单元网格之间总是在这样的版面中，分栏的长度与字号保留一个空行，这个空自的区域是用的大小相称。行距也有足够的距离来来放置图注的。保证阅读的愉悦感。除此之外，版心不仅在版面中保持了足够的空间，而且版心周围不同

</div>

<div class="spread-media">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p065-01.webp&quot;)" alt="图 13：53行的文本行与18格网格系统" loading="lazy" />
  <figcaption>图 13：53行的文本行与18格网格系统</figcaption>
</figure>

</div>

</div>

7点、10点和20点的字体在网格中

Wer sich der Fulle von Druckerzeugnissen aller Krt ber cil

OD fese Lrzeugnisse ihre Cnistehung Ger Ski2ze cies Gtar also Arbeiten. die unter V.

finanziellen Mittel unter den hier aufgezeigten

Jedineuhcen, Gie 2. B. typogl

chunsen in cen USA do w cer Feststetluno komen

Art bei ein

Gruppen der Gestaitung und kommen di und Zum Tweiten zu der Grpse voh Druckerzeupnissen, bei

etztere in brerAnlape weitochend den tiere chendermocerm

Mmtwrd von der Mehrzahi del tiert, Ex gibt dafur.ei

Peworten wird Zurker niche nur die Sehwan Wes-Artei in cor Granhik wnd Tyooc mehe noch.alx.dieat.int.ei.dir.mehrtarbige Geetaitung_von f

das Farbempfinden und der Falle achon bei Verwer ersuchuncen in den USA, de zu der Feststellung kamen, dal

oder die Einbeziehuno erer freien eichnuna ist in cen vore

nicht wegzulcugnende Tatsac

smcss zer terenen ed ssoen.sie B. tepoor

ertolgreichct Sind.alt.S（hhatLKt..t.Woch.btith_mi oeL.l

图5

在图例中，在前三栏中每栏字号都不同，第四栏标示了前三栏字体的水平分隔线。

第一栏字体的字号为7点、行距为8点，第二栏字体的字号为10点、行距为12点，第三栏字体字号为20点、行距为24点。红色的横线将文本行平分为若干组，在每组中，字号为7点的文本是3行，字号为10点的文本是2行，字号为20点的文本栏是1行。

每两根红色横线之间的距离是24点，这个距离相当于3行字号为7点、行距为8点的文本行（3×8=24点），相当于2行字号为10点、行距为12

Wer sich der Fulle vor n aller Art bei einer Sic ent, Wird notwendig ei g versuchen und dasl unterteilen.Wirunters Art und Anlage vor alle er Gestaltung und kor zu dem Anteil der reir d zum zweiten zu dert「zeugnissen, bei dene phische gering, Ja sein on ausgesprochen se g ist. Die erstere Grup ihrer Gesamtkonzeptic Chen Mitteln erstellit sil Wer sich der Fuille vor n aller Art bei einer Sic ent, wird notwendig ei g versuchen und das/unterteilen.Wirunters Art und Anlage vor alle er Gestaltung und kor zu dem Anteil der reir d zum zweiten zu derl rzeugnissen, bei dene phische gering. ja seir

点的文本行（2x12=24点），相当于1行字号为20点、行距为24点的文本行（1×24=24点）。

<div class="book-spread">

<div class="spread-text">

现在，假设一张与文本栏宽度一样的图片，其高度相当于从第一根红色横线到第7根红色横线。无论是这三栏里的任何一栏，这张图片的顶边与底边都能与文本行水平对来。

如果在这张图片下面还要放一张同样尺寸的图片，那么我们就会在两张图片之间留出一个相当于两根红色横线之间的距离，这样两张图片就不会直接碰触，而且这张图片的顶边与底边也将与文本行对齐，即在同一个水平线上。

</div>

<div class="spread-media multi-grid">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p066-01.webp&quot;)" alt="图 14：7点、10点和20点的字体在网格中" loading="lazy" />
  <figcaption>图 14：7点、10点和20点的字体在网格中</figcaption>
</figure>

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p066-02.webp&quot;)" alt="图 15：网格示意图（第 66 页）" loading="lazy" />
  <figcaption>图 15：网格示意图（第 66 页）</figcaption>
</figure>

</div>

</div>

将版心划分为大小相等的单元网格

Werwoh der Fole von Drikerevgniwen aiieri

notwendig eine srenge Trennung versuchen un

nterscheid en dabeir

uch Art und Anlape vor all

nmal ru dem Antei derreinen Typor

el dee des rein Typograi

tung ist Die

（he EEnts

ind, gfeich

en also Arbe

erter, soweit sie als type

ungen und m

zogen seir

rkungskraft a

Nr typegr sph sche Au

Sen Toxt

dingt notee

n dever Zoien nicht b

rreinen Typopraphie im

vekanetich so tange ric

ger rur Foige habenEin

Wer sich cer

m Antell der reinenTypo

spesprochen sekundarer Bedec thre

图6/7

53行的版心可以划分为9格网格系统，每格中有5行，每格之间空一行。或者划分为6格网格系统，每格有8行，每格之间空一行。

如上所述，单元网格之间的空行是为了间隔图片，并给图注或图标留有一定的空间。文本行的数量也决定将版心划分为9格网格系统和6格网格系统Wersich der Fulle von Dru

wAr belenerSchag9l

nt wirduferoewinnung Formenal

votwendig eine strenge Trennung versuchen und das Materil in Gruppen unterteilen. Winvollerer Mitel in der we

terscheiden dabel nach Art und Anlage vor allem zwei Gruppen der Gestaltung und kom-vendeten finanzielien Mit

en Gabel einmal Zu dem Anteil der reinenT ypocrapnieund Zum Zweiten zu der Gruppe vontd anpelerl, wie sie or.

Druckerzeugnissen,bei denen das rein Typographiache gering,ja seinem Umtang nach von Werbung unter den hiera

usgesprochon sekundaror Bedeutung iat Die srstere Gruppe der reinen Typographie umtung gegenubersieht,wirc

IChIoBE KirunsAretten die in irerCegmko

hischen Miftein ersten Gruncen unferteilen.w

ind, gleichviei ob diese Erzeugnisse ihre Entatehund der Skitre oines Graphikere oder der Gestattungund kon

setzers verdanken, streno cen

on also Arberien, die unter Yerwendung von Sehmuck,werien zu oer uruppe vo

ches Vaterial vorhanden sind，+ge seinem Umfang nach vor

Form-und Flachenel

rreinen Typographie um

Gestaitung augensch

mund freien Kinstiers verrattze eines Graphikers oc

wendund von Schr

gering ist. jA, wo der Satz nterial vorhanden sind，+o

Scher Mittel, unter denen cer tvol

die Funktion der unbedingt

farstellt Die Wah der Druckat

sche Aufwartse

stellen,da5 der Anteil derreinen Type

rerloren hat, jA, daf der offenei

ich der treimn Graphik in eine Domane,die truheruptakzent in der Torm

usschiiebiich dem Setzer vorter

M GeoBnen Siheets Wor ra

menNetrino it.a.wo dar Sat

JieAusinandersetzund uiAbsalzmarkie unoKavrero

erer Mittel in der Werbung bedinoen, telt Die Wahl der Dru

mabide werbuno sind bekanntiich so lance richtin anceiert wie sie eine antsprechenden Jahre erhebiich an Hoc

Kesonanz beim Empfanger zur Foige ha

terdenhiscaufgezeigten unck in eine Domans,fie fruh

on und das Materiaf in Gruppen urterteilen. Wr wenn man aim GeschiH

unterscneiden fabeinach Art vnd Aniare

mn Zu oer Grupce vo-ereuchen und das M.terl

men dabei einmal zu dem Anteil derrel

Druckerzeugnisten, bei deren dasreinTypograp

vonmatige Worbung sind b

RuigetproChen Sekunoarer Eledfutung it Die erstere Srupce derreinen Typooraphie um·Resonanz beim Emofind）

schliege fur uns Arbeiten, die in ihrer Gesamtkoni

eption aus typographischen Mitein erstellein Typographische gerine

sin, gleichviel ob diese Erzeugnisse Ihre Entstehung der Skirze eines Graphikers odeng int Die erstere Gruppr

Setzers verdanken,streng .genom

Wn aiso Arbeiten. de unter Verwendung von Schmuck,niege vor allem zwel Gru

Form-und Flkchenel

Jestaitung augenk

Fund freien Kunetiers verrat. se tfre Entstehuno de

Diese Arbeiten beziehen ihre W rkunoskraht auf der

ver Mittel, unter dene

tatge Werbung sind beki

了单元网格的数量。一个59行文本

d.5格网格系统，每格有11行，

每格之间空一行。行的版心可以有5种划分方式：a.12格网格系统，每格有4行，

<div class="book-spread">

<div class="spread-text">

e. 4格网格系统，每格有14行，每格之间空一行。

每格之间空一行。b.10格网格系统，每格有5行，每格之间空一行。C. 6格网格系统，每格有9行，每格之间空一行。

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

Hq IAO（PueseUbnez.D3n./ woA @Ind J0p 421S J9M

EP Pun UQuSnsJA Buruuod（oBuons QUlo B/puangct

L WOIE JOAO6EjUY pun LIg（pEU pOqvp UOproupsrosur

JeisJe 910 79 Bungnepp日 Jo/epunyes ueupoydse6sme

ydezuoweseD JoAd Ur @rp/ueeqrysun any xgor42s

FAeu pur UebunnpAtebeyr vouvor uepiok sined

OdnuS QlMz oID IUES pOhUbODUeOUIes Ue6oz

SUSnEAOD SOP PUTHOIP 42/M9UStUeBne Buniisog

PD InE EORDUnXAA PAI WUPIEEG WRiGN SOIC

PpOyWIreL vefypuengou iugpegun Jp wogxuny op

ANAT TGSIU UOFPZ JOENIP URAPH UT IPF UOUGS

SnETWT IUOEAOdKIURUTOI IOP FOWYJOP OPP VOIOIE

B4AP 4SnAU3OEIPUFYUOIO JOP OEP TFTEU UOJOYISA

YU SUO JEM UOLEUPGDA JOZIOS LOD LPIGONDEEnE

A OUn WAEnDUE UOA DUNIYOERIUOELPMINV OUSEUUIAIS

SOJFEXPun Fwzie/Yun bunzeepururesngop

FOAOFSPYUELS pUn JOnOU Ju LOF BUnJAIZOqUE OID OIp

JOROOINE WO#I LAEE O SFVOT9D WIP VE4I WUOM

Bquau OGUNl Ce V2gRLMEYO9 PUre BunqJeM 06rggu

MSU TeGFL OB/Oy nz JeBurjdwg wiea zUFuotOy

nWYreuettubnezirnGuOA ey Mep UOH JM

TP pUn UevSntJon BunuUerL ofuens ouyo Cypuewiou

ZWPIE PAOOWIUY DUTEAY VOEU TGEO UPDIOUOSAOEUn

NwitodfLuvjprep EhuYwop nz puure roavp uec

ptrde ifodfiurorsep Leuep req Tuestrufnezreyng

JOiEN 9/O 74 Bungnep日 A.fpunyes voypodteBene

ndervonwtp /one w op（wozoarysun iy icolM3e

NiRUEONT 95SNUOGPZEEI99ID GO P9IA4Y910 DUrE

fe:6odkFEO HO4Of（UB:USUO:OUOUS914003A45.

yNOL PUn UODUnZIPABeGON veUUOY Uepiek cIea

dsnp mrenz oIp Mois Jeapuedobued wjes uator

PP Ine HECYEDUnYAM OAE LONOIZ0G veireqry oserd

HPOIWIYoL WODipUonJOu 10u pequn Jp vofyund Opp

LnJeG HDNU UApOZ JOSMIP URUNPH LEE 1OS UOYUADe）

NET AH PVOFADOOALUTUII NP HRY AD OFD U9IG1S

NU OUN TPM UOIIFUOGIDA PNIEC（OD US40OTUSSSnE

KPAI ORERPUT DOK DUNNOPAUOrYAANY 04SE

DPEXPUn @YFwzeeYur tunnpepuRulOsnyop

pOAOreEweud pun Jonog Joulur BunyotZoQUr OIP Ofp

NomoSyne WO"•ISA UDGIONG HISV200D WI- URu wUom

Dauay oBerg or VnLLeyey pure BunqreM obrcre

PMSUE UAGPU Obyos nz we furiduz wteq zUruosed

SU SOTOTEA USIP99T PX JOTIPS WPOPY V3I09I36EE

∞國

脸实我！製多遥盈岳网斗。我快裴尔。母缘淡婆医←然烘。裴卧超尔片斗妆E册心同书。太然米妆脸我心后留。杰然米

<div class="book-spread">

<div class="spread-text">

36格网格系统

图9红线标示的区域是图10至图13所使用的网格系统。在以下图例中，红色线框上方的空白区域是预留给标题文字的，页码被设置在第二栏文本起始的下方，并空两行。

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

网格系统中两种字号的标题和正文

Research and De

ofa30.000-man co

in the fie iovcki

Don feouest ofa

effort by IBM and

Thie device reade maps of up to 16 square feet

图 10在这个版面的网格系统中有标题和两栏的正文。标题和正文之间的大量留自表示一种停顿，同时还强调标题的重要性。

带有图片网格的版心图11为了营造某种氛围而不刻意突出某张图片，设计师将图片进行上下左右紧密地排列，图片之间也不使用其他元素来间隔。

</div>

<div class="spread-media">

<figure class="book-figure">
  <img :src="withBase(&quot;/images/figures/shared/15-construction-of-the-grid/fig-p069-01.webp&quot;)" alt="图 20：网格系统中两种字号的标题和正文" loading="lazy" />
  <figcaption>图 20：网格系统中两种字号的标题和正文</figcaption>
</figure>

</div>

</div>

网格系統中的照片、正文与图注

A now method of onergizing gan lasers makes at

which give the minimum number of stops roquired

poasible fo achieve a much wider bore in the laser

fot additon, muftiplcation, and comparison of num.

bers. The formulas apply to ary computer fesgned，Huba This iimoortant for such anplieations akal

and when combined wth the spoed of operation of

Scanning laser in which the Iight beam is moved sn

different directions A way of inducing lasing in a

Be Gifcufs used in a gren computer. gme the marr

图12

香则版面会显得沉闷和乏味。图片、图注与网格系统相对应，

图13通过图片与文本之间大小的对比，营

图中呈现的排版方式也许是网格造出一种有趣的版面张力。

系统中使用的最简单的方式了。在这

个例子中，我们需要考虑的是用最简图中的图注文字垂直对齐，并与图片栏交错排列。如果想要让版面显单的方式去处理图片和文本在网格中得更加生动，用尺寸相同的图片来调的关系。节页面中的留白是一种不错的方式，页面中展示了一种简单的图片组网格系统中的标题、图片与图注Customer Support Effort

<div class="book-spread">

<div class="spread-text">

J CARPENTER

AULING合，有垂直的大图，也有宽幅的和长条的小图。这种组合足以为版面创造出一种充满活力的印象，并使文字和图片自身也显得非常生动。

</div>

<div class="spread-media">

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

