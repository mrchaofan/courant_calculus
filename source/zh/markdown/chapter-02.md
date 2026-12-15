# 第 2 章　积分学与微分学的基本思想

<a id="page-144"></a>

## 第 119 页

[原始扫描页](../../scans/p0144.png)

微积分学的两个基本极限过程是积分和微分。早在古代，人们就已研究过这类过程的个别例子，阿基米德的工作代表了当时的最高成就。到了十六、十七世纪，这样的例子日益增多。不过，微积分学直到十七世纪才得到系统发展，这项成就通常归功于两位伟大的科学先驱——牛顿和莱布尼茨。这一系统发展的关键在于，人们认识到，以往分别处理的微分和积分有着极为密切的联系，两者互为逆运算。¹

公正地评价这段历史，便不能把微积分的发明归因于一两位天才突如其来、无从解释的灵感。在科学新思想的激励下，费马、伽利略、开普勒等许多人都为微积分奠定了基础。实际上，牛顿的老师巴罗对于微分与积分互为逆运算这一基本思想，已经有了相当完整的认识，而这正是牛顿和莱布尼茨的微积分体系的基石。牛顿对有关概念的陈述更为清晰一些；莱布尼茨创造的巧妙符号和计算方法则极富启发性，至今仍不可或缺。这两位学者的工作很快就推动了变分法和微分方程理论等高等分析分支的发展，并在科学中产生了无数应用。颇耐人寻味的是，尽管牛顿

¹ 这一事实就是“微积分基本定理”的内容。

<a id="page-145"></a>

## 第 120 页

[原始扫描页](../../scans/p0145.png)

和莱布尼茨以及紧随其后的学者把这一有力工具用于许多问题，他们却始终未能完全澄清自己工作中涉及的基本概念。他们在论证中使用“无穷小量”的方式，在逻辑上难以成立，也难以令人信服。直到十九世纪，随着极限概念得到严密表述，实数连续统得到深入分析，这些问题才终于澄清。第一章已介绍了这两件事。¹

我们先来讨论基本概念。只有通过具体的图示和例子，才能充分理解它们。因此，这里也和本书的许多地方一样，建议读者先掌握随后各节中较为具体的材料，再回过头来细读一般性的理论讨论。

### 2.1 积分 {#chapter-02-s1}

#### a. 引言

几何和自然科学提出了许多直观概念，需要精确的数学描述。经过漫长的发展，积分和微分的系统方法才满足了这一需要。要描述曲线的切线、运动质点的速度，或更一般地描述**变化率**，就要用到微分。要给曲边区域的**面积**下一个精确的数学定义，则要用到积分。后面还会看到，几何和物理中的许多其他概念也需要积分。本节从求曲线所围平面区域的面积入手，引出积分。

**面积。** 直观上，一条闭曲线围成的区域有一个面积，表示曲线内部含有多少个单位正方形。然而，要精确说明怎样度量这个面积，需要经过一系列数学步骤。凭直观可以提出面积的几条基本性质：面积是一个正数，其数值取决于长度单位的选择；全等图形的面积相等。

¹ 微积分的形成历时两千多年，是科学发现史上最引人入胜的篇章之一。有兴趣的读者可参考卡尔·B. 博耶《微积分概念》（哈夫纳出版社，1949 年），以及奥托·托普利茨《微积分：发生学方法》（芝加哥大学出版社，1963 年）。

<a id="page-146"></a>

## 第 121 页

[原始扫描页](../../scans/p0146.png)

矩形的面积等于相邻两边的长度之积。如果一个区域分成若干部分，整个区域的面积就等于各部分面积之和。

由此立刻可知，如果区域 A 是区域 B 的一部分，则 A 的面积不可能超过 B 的面积。

利用这些性质，可以直接求出任何能分解成有限个矩形的图形的面积。更一般地，为了确定区域 R 的面积 F，取一个内接区域 R′ 和一个外接区域 R″，两者都能分解成矩形，并且 R′ 包含在 R 中，R 又包含在 R″ 中（图 2.1）。这样，F 一定介于 R′ 和 R″ 的面积之间。

[![图 2.1，用内接、外接的矩形区域逼近 R](../scans/zh-reviewed/figures/0146-002-1.png)](../scans/zh-reviewed/figures/0146-002-1.png)

**图 2.1**　面积的逼近。

如果能找到一列外接区域 R″ₙ 和一列内接区域 R′ₙ，每个区域都能分解成矩形，并且当 n 趋于无穷时，两列区域的面积趋于同一个极限，那么 F 就完全确定了。这就是源自古代的**穷竭法**，初等几何用它来说明圆的面积。¹ 把这个直观想法精确地表述出来，就会得到积分的概念。

#### b. 把积分看作面积

**曲线下的面积。** 把面积与函数联系起来，就会自然地引出积分的解析概念。

¹ 内接与外接的图形也可以是任意多边形。因为多边形能分解成直角三角形，而直角三角形的面积显然是以它的两条直角边为邻边的矩形面积的一半。

<a id="page-147"></a>

## 第 122 页

[原始扫描页](../../scans/p0147.png)

考虑这样一个区域：左右两侧是竖直线 x = a 和 x = b，下方是 x 轴，上方是正的连续函数 f(x) 的图像（图 2.2）。这个区域的面积简称为**曲线下的面积**。暂且凭直观承认它是一个确定的数。我们把这个面积记作 <math><msubsup><mi>F</mi><mi>a</mi><mi>b</mi></msubsup></math>，称为函数 f 以 a 为下限、b 为上限的**积分**。¹

[![图 2.2，曲线与 x 轴之间的阴影区域](../scans/zh-reviewed/figures/0147-001-1.png)](../scans/zh-reviewed/figures/0147-001-1.png)

**图 2.2**

为了求出 <math><msubsup><mi>F</mi><mi>a</mi><mi>b</mi></msubsup></math> 的数值，用若干矩形的面积之和作近似。先把 x 轴上的区间 (a, b) 分成 n 个小区间，它们的长度不必相等。在每个分点处作 x 轴的垂线，直到与曲线相交。这样，原来的区域就分成了 n 个窄条，每个窄条都由三条线段和函数 f(x) 的一段图像围成（图 2.3）。

[![图 2.3，在各分点作垂线，将曲线下的区域分成窄条](../scans/zh-reviewed/figures/0147-002-1.png)](../scans/zh-reviewed/figures/0147-002-1.png)

**图 2.3**

**把面积或积分看作和的极限。** 精确计算窄条的面积，并不比计算整个区域的面积容易。不过，可以用同底的外接矩形和内接矩形，分别从上方和下方逼近每个窄条的面积。

¹ 这里的“上限”和“下限”指积分区间的端点，与求极限中的“极限”含义不同。

<a id="page-148"></a>

## 第 123 页

[原始扫描页](../../scans/p0148.png)

用水平线段代替窄条上方的曲边。若线段到 x 轴的距离取为 f(x) 在相应小区间上的最大值或最小值，就分别得到外接矩形或内接矩形（图 2.4）。

[![图 2.4，用外接矩形和内接矩形分别逼近曲边窄条](../scans/zh-reviewed/figures/0148-001-1.png)](../scans/zh-reviewed/figures/0148-001-1.png)

**图 2.4**

更一般地，可以取一条与窄条上方的曲边相交的水平线作为同底矩形的上边，从而得到介于两者之间的近似值（图 2.5）。从解析的观点看，这相当于在每个小区间上用一个介于最大值和最小值之间的常数代替函数 f(x)。把这 n 个矩形的面积之和记为 Fₙ。

[![图 2.5，按每个小区间中选定的函数值作矩形](../scans/zh-reviewed/figures/0148-002-1.png)](../scans/zh-reviewed/figures/0148-002-1.png)

**图 2.5**

直观告诉我们：如果分割越来越细，即 n 无限增大，同时各小区间长度的最大值趋于零，那么 Fₙ 就趋于 <math><msubsup><mi>F</mi><mi>a</mi><mi>b</mi></msubsup></math>。这样，曲线下的面积就表示为一列矩形面积和的极限。

#### c. 积分的解析定义与记号

**积分的定义和存在性。** 上面先把曲线下的面积视为直观上给定的量，然后把它表示为一个极限。现在我们把这一步骤倒过来。

<a id="page-149"></a>

## 第 124 页

[原始扫描页](../../scans/p0149.png)

现在从前面定义的和 Fₙ 出发，用纯粹的解析方法证明这些和趋于一个确定的极限。我们以这个极限给积分和面积下精确定义，就无需凭直观给连续曲线下的区域指定面积。

设 f(x) 在闭区间 a ≤ x ≤ b 上连续，它的值可以是正数、零或负数。取 n − 1 个分点 x₁、x₂、…、xₙ₋₁，把这个区间分成 n 个可以等长也可以不等长的小区间（图 2.6）。

[![图 2.6，积分的解析定义，图中标出分点、取样点和矩形高度](../scans/zh-reviewed/figures/0149-002-1.png)](../scans/zh-reviewed/figures/0149-002-1.png)

**图 2.6**　积分的解析定义。

各小区间的长度为

[![小区间的长度 Δxᵢ 等于相邻两个分点之差](../scans/zh-reviewed/figures/0149-002-2.png)](../scans/zh-reviewed/figures/0149-002-2.png)

这里还规定 x₀ = a、xₙ = b。在每个闭的小区间 [xᵢ₋₁, xᵢ] 内任取一点 ξᵢ，作和

[![函数值乘以各小区间长度所得的和 Fₙ，两行等式](../scans/zh-reviewed/reflow-149-sum.png)](../scans/zh-reviewed/reflow-149-sum.png)

¹ 符号 Δ 表示紧随其后的变量的两个值之差。例如，Δxᵢ 表示相邻两个 x 值之差 xᵢ − xᵢ₋₁。

<a id="page-150"></a>

## 第 125 页

[原始扫描页](../../scans/p0150.png)

利用求和符号，我们可更简洁地写出

[![原书公式，第 125 页](../scans/zh-display/p0150-b001-1.png)](../scans/zh-display/p0150-b001-1.png)

或者写成

[![原书公式，第 125 页](../scans/zh-display/p0150-b001-3.png)](../scans/zh-display/p0150-b001-3.png)

或者，如果 <img class="inline-scan" src="../notation/p0150/m001.png" alt="原书行内记号" width="152" height="81" style="width:1.771em;height:auto;vertical-align:-0.226em"> 为正，则 <img class="inline-scan" src="../notation/p0150/m002.png" alt="原书行内记号" width="87" height="78" style="width:1.014em;height:auto;vertical-align:-0.226em"> 表示将每个子区间中的 <img class="inline-scan" src="../../scans/p0150/i001.png" alt="原书行内记号" width="57" height="77" style="width:0.664em;height:auto;vertical-align:-0.186em"> 替换为常数 <img class="inline-scan" src="../notation/p0150/m003.png" alt="原书行内记号" width="194" height="88" style="width:2.260em;height:auto;vertical-align:-0.273em"> 所得曲线下的面积。当然，求和 <img class="inline-scan" src="../notation/p0150/m004.png" alt="原书行内记号" width="88" height="79" style="width:1.025em;height:auto;vertical-align:-0.214em"> 可以在不假设 <img class="inline-scan" src="../notation/p0150/m005.png" alt="原书行内记号" width="58" height="79" style="width:0.676em;height:auto;vertical-align:-0.203em"> 为正的情况下形成。直觉上似乎可以认为，当区间数 <img class="inline-scan" src="../../scans/p0150/i008.png" alt="原书行内记号" width="39" height="41" style="width:0.454em;height:auto;vertical-align:-0.012em"> 无限增加时，和 <img class="inline-scan" src="../../scans/p0150/i006.png" alt="原书行内记号" width="84" height="76" style="width:0.979em;height:auto;vertical-align:-0.198em"> 必须趋于一个极限 <img class="inline-scan" src="../../scans/p0150/i007.png" alt="原书行内记号" width="102" height="84" style="width:1.188em;height:auto;vertical-align:-0.221em">，同时最大子区间的长度趋于零。这将意味着极限 <img class="inline-scan" src="../../scans/p0150/i009.png" alt="原书行内记号" width="103" height="84" style="width:1.200em;height:auto;vertical-align:-0.198em"> 的值独立于

划分点 <img class="inline-scan" src="../notation/p0150/m006.png" alt="原书行内记号" width="342" height="59" style="width:3.984em;height:auto;vertical-align:-0.214em">、<img class="inline-scan" src="../notation/p0150/m007.png" alt="原书行内记号" width="145" height="61" style="width:1.689em;height:auto;vertical-align:-0.249em"> 以及中间点 <img class="inline-scan" src="../../scans/p0150/i010.png" alt="原书行内记号" width="485" height="78" style="width:5.650em;height:auto;vertical-align:-0.151em"> 的特定选取方式。我们称 <img class="inline-scan" src="../notation/p0150/m008.png" alt="原书行内记号" width="105" height="85" style="width:1.223em;height:auto;vertical-align:-0.190em"> 为介于 <img class="inline-scan" src="../notation/p0150/m010.png" alt="原书行内记号" width="43" height="43" style="width:0.501em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0150/m011.png" alt="原书行内记号" width="59" height="64" style="width:0.687em;height:auto;vertical-align:-0.028em"> 之间的 f(x)。几何直观，无论多么令人信服，仅能作为我们分析极限过程的指南；因此，需要一种分析上的论证，我们必须为上述极限所描述的积分的存在性提供证明。此外，正如前文所述，我们完全不必坚持函数 <img class="inline-scan" src="../notation/p0150/m012.png" alt="原书行内记号" width="61" height="86" style="width:0.711em;height:auto;vertical-align:-0.284em"> 在该区间内为正这一假设。

定积分存在定理。连续函数 f(x) 在闭区间 <img class="inline-scan" src="../notation/p0150/m015.png" alt="原书行内记号" width="171" height="80" style="width:2.052em;height:auto;vertical-align:-0.232em"> 上的积分存在，等于上述和 <img class="inline-scan" src="../notation/p0150/m017.png" alt="原书行内记号" width="86" height="78" style="width:1.032em;height:auto;vertical-align:-0.232em"> 的极限。这个极限与各个小区间中取点的方式无关。

细分 <img class="inline-scan" src="../notation/p0150/m018.png" alt="原书行内记号" width="441" height="61" style="width:5.292em;height:auto;vertical-align:-0.221em"> 和 <img class="inline-scan" src="../notation/p0150/m019.png" alt="原书行内记号" width="85" height="79" style="width:1.020em;height:auto;vertical-align:-0.197em"> 的中间点 <img class="inline-scan" src="../notation/p0150/m020.png" alt="原书行内记号" width="217" height="80" style="width:2.604em;height:auto;vertical-align:-0.185em">、ξₙ，只要最大的长度 <img class="inline-scan" src="../../scans/p0150/i026.png" alt="原书行内记号" width="119" height="87" style="width:1.428em;height:auto;vertical-align:-0.276em"> 趋于零。

在考虑补充材料 <img class="inline-scan" src="../../scans/p0150/i027.png" alt="原书行内记号" width="288" height="85" style="width:3.355em;height:auto;vertical-align:-0.256em"> 中积分的存在性证明之前，我们将首先获得一些经验和直观。莱布尼茨记号 <img class="inline-scan" src="../../scans/p0150/i028.png" alt="原书行内记号" width="118" height="84" style="width:1.416em;height:auto;vertical-align:-0.276em"> 积分。将积分定义为和的极限，促使莱布尼茨用以下符号来表示积分：

[![原书图文，第 125 页](../../scans/p0150/b004.png)](../../scans/p0150/b004.png)

积分号是莱布尼茨时代使用的长形符号 <img class="inline-scan" src="../../scans/p0150/i029.png" alt="原书行内记号" width="51" height="60" style="width:0.594em;height:auto;vertical-align:-0.012em"> 对求和符号的修改。从有限分割为部分 <img class="inline-scan" src="../../scans/p0150/i030.png" alt="原书行内记号" width="121" height="84" style="width:1.410em;height:auto;vertical-align:-0.233em"> 过渡到极限，通过用字母 <img class="inline-scan" src="../../scans/p0150/i031.png" alt="原书行内记号" width="48" height="63" style="width:0.559em;height:auto;vertical-align:-0.012em"> 代替 Δ 来表示。然而，在使用这种记号时，我们不得容忍

<a id="page-151"></a>

## 第 126 页

[原始扫描页](../../scans/p0151.png)

十八世纪将 <img class="inline-scan" src="../../scans/p0151/i001.png" alt="原书行内记号" width="82" height="63" style="width:0.955em;height:auto;vertical-align:-0.023em"> 视为“无限小”或“无穷小量”，或将积分视为“无穷多个无穷小量之和”的玄想，这种观念缺乏清晰的含义，并掩盖了我们此前以精确方式所建立的结论。从我们当前的观点来看，各个符号

<img class="inline-scan" src="../notation/p0151/m001.png" alt="原书行内记号" width="86" height="64" style="width:1.002em;height:auto;vertical-align:-0.016em"> 尚未定义。符号组合 <a class="formula-context" data-focus="0.01155,0.48871,0.13872,0.83434" href="../../scans/p0151/b001.png" aria-label="在原书图中定位此式">见原式</a> 的启发式定义如下：对于定义在区间 <img class="inline-scan" src="../notation/p0151/expr-1c39e00d0122c6.png" alt="原书行内公式" width="174" height="80" style="width:2.027em;height:auto;vertical-align:-0.191em"> 上的函数 f(x)，通过构造普通和 <img class="inline-scan" src="../../scans/p0151/i002.png" alt="原书行内记号" width="85" height="77" style="width:0.990em;height:auto;vertical-align:-0.198em">，并取 <img class="inline-scan" src="../../scans/p0151/i003.png" alt="原书行内记号" width="267" height="45" style="width:3.111em;height:auto;vertical-align:-0.023em"> 的极限来定义。我们用于积分变量的那个特定符号是 a

[![图 2.7](../scans/zh-reviewed/figures/0151-002-1.png)](../scans/zh-reviewed/figures/0151-002-1.png)

完全无关之事（正如在求和符号的记法中一样，见图 2.7）。

不管我们将求和的指标称为什么；而是

<a class="formula-context" data-focus="0.00914,0.18360,0.13716,0.52354" href="../../scans/p0151/b003.png" aria-label="在原书图中定位此式">见原式</a> 我们同样可以写成 <a class="formula-context" data-focus="0.58485,0.18360,0.70110,0.52354" href="../../scans/p0151/b003.png" aria-label="在原书图中定位此式">见原式</a> 或 <a class="formula-context" data-focus="0.76553,0.18360,0.89986,0.52354" href="../../scans/p0151/b003.png" aria-label="在原书图中定位此式">见原式</a>。被记为 <img class="inline-scan" src="../notation/p0151/m002.png" alt="原书行内记号" width="58" height="80" style="width:0.676em;height:auto;vertical-align:-0.214em"> 的被积函数是定义在区间 <img class="inline-scan" src="../notation/p0151/m004.png" alt="原书行内记号" width="173" height="80" style="width:2.016em;height:auto;vertical-align:-0.191em"> 上的关于独立变量 <img class="inline-scan" src="../notation/p0151/m003.png" alt="原书行内记号" width="44" height="51" style="width:0.513em;height:auto;vertical-align:-0.098em"> 的函数，而变量的名称无关紧要。仅结尾

积分区间 <img class="inline-scan" src="../notation/p0151/m005.png" alt="原书行内记号" width="42" height="47" style="width:0.489em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0151/m006.png" alt="原书行内记号" width="41" height="64" style="width:0.478em;height:auto;vertical-align:-0.040em"> 的点对给定值影响积分的值！在我们所定义的框架下，诸如 <a class="formula-context" data-focus="0.52456,0.49205,0.66121,0.83769" href="../../scans/p0151/b004.png" aria-label="在原书图中定位此式">见原式</a> 或 <a class="formula-context" data-focus="0.71022,0.49205,0.84811,0.83769" href="../../scans/p0151/b004.png" aria-label="在原书图中定位此式">见原式</a> 这类表达式，其中积分变量与区间的 端点 使用了相同的字母，是令人误解的，因此最初应避免使用。

如果被积函数 <img class="inline-scan" src="../notation/p0151/m007.png" alt="原书行内记号" width="151" height="83" style="width:1.732em;height:auto;vertical-align:-0.210em"> 在区间 <img class="inline-scan" src="../notation/p0151/m008.png" alt="原书行内记号" width="196" height="80" style="width:2.249em;height:auto;vertical-align:-0.222em"> 上为正，那么我们可以立即将 <a class="formula-context" data-focus="0.29691,0.38410,0.42656,0.63655" href="../../scans/p0151/b005.png" aria-label="在原书图中定位此式">见原式</a> 识别为由曲线 f 的图像与直线 <img class="inline-scan" src="../notation/p0151/m009.png" alt="原书行内记号" width="487" height="77" style="width:5.674em;height:auto;vertical-align:-0.155em"> 及 <img class="inline-scan" src="../notation/p0151/m010.png" alt="原书行内记号" width="228" height="78" style="width:2.656em;height:auto;vertical-align:-0.179em"> 所围成的面积。不过，f 的积分，其分析定义为和的极限 <img class="inline-scan" src="../../scans/p0151/i006.png" alt="原书行内记号" width="85" height="77" style="width:0.990em;height:auto;vertical-align:-0.210em">，且该定义不依赖于对 若 f(x) 符号的任何假设，在区间的全部或部分中为负，其唯一作用便是使我们在和中的相应因子 <img class="inline-scan" src="../../scans/p0151/i008.png" alt="原书行内记号" width="172" height="86" style="width:2.004em;height:auto;vertical-align:-0.256em"> 变为负。

<a id="page-152"></a>

## 第 127 页

[原始扫描页](../../scans/p0152.png)

[![图 1.8](../scans/zh-reviewed/figures/0152-001-1.png)](../scans/zh-reviewed/figures/0152-001-1.png)

图 2.8

用负号代替正号。那么，对于曲线位于 <i>x</i> 轴下方的部分所围成的区域，我们自然赋予其负面积。于是，积分将是正项与负项之和，分别对应于曲线位于轴上方和下方的部分。

x 轴¹（见图 <img class="inline-scan" src="../notation/p0152/m002.png" alt="原书行内记号" width="152" height="80" style="width:1.754em;height:auto;vertical-align:-0.224em">）直观上令人信服的是，即使……

[![图 2.9](../scans/zh-reviewed/figures/0152-003-1.png)](../scans/zh-reviewed/figures/0152-003-1.png)

的函数 f(x)它并非处处连续，但在一个或几个点处具有跳跃间断点，类似于图  中曲线所示的函数。<img class="inline-scan" src="../notation/p0152/m004.png" alt="原书行内记号" width="126" height="75" style="width:1.454em;height:auto;vertical-align:-0.166em">其中，曲线下的面积显然存在²图<a class="formula-context" data-focus="0.41300,0.86573,0.66372,0.90970" href="../../scans/p0152/b003.png" aria-label="在原书图中定位此式">见原式</a><img class="inline-scan" src="../../scans/p0152/i003.png" alt="原书行内记号" width="21" height="31" style="width:0.307em;height:auto;vertical-align:0.307em">将考虑由任意闭合曲线所围区域的面积，在第 4 章2 作为另一个例子，考虑<img class="inline-scan" src="../notation/p0152/expr-4806d9ccb7c243.png" alt="原书行内公式" width="388" height="75" style="width:5.657em;height:auto;vertical-align:-0.326em">在<a class="formula-context" data-focus="0.58439,0.00000,0.67538,0.28164" href="../../scans/p0152/b004.png" aria-label="在原书图中定位此式">见原式</a>我们有 <img class="inline-scan" src="../notation/p0152/expr-8cb824a456c367.png" alt="原书行内公式" width="336" height="77" style="width:4.899em;height:auto;vertical-align:-0.326em"> 对于

<img class="inline-scan" src="../notation/p0152/expr-7117e8d41c4a3b.png" alt="原书行内公式" width="181" height="58" style="width:2.626em;height:auto;vertical-align:-0.005em"> 与 <img class="inline-scan" src="../notation/p0152/expr-f5414980a11b25.png" alt="原书行内公式" width="333" height="75" style="width:4.832em;height:auto;vertical-align:-0.222em"> 对于 <img class="inline-scan" src="../notation/p0152/expr-bb751075e42025.png" alt="原书行内公式" width="181" height="61" style="width:2.626em;height:auto;vertical-align:-0.005em">（见图 <img class="inline-scan" src="../notation/p0152/expr-dbe96276d46280.png" alt="原书行内公式" width="129" height="66" style="width:1.872em;height:auto;vertical-align:-0.121em">）。因此 <a class="formula-context" data-focus="0.63579,0.50032,0.83188,0.78549" href="../../scans/p0152/b004.png" aria-label="在原书图中定位此式">见原式</a>

<a id="page-153"></a>

## 第 128 页

[原始扫描页](../../scans/p0153.png)

因此，前述极限过程对于具有某些间断点的函数，可能确实导致和 <img class="inline-scan" src="../notation/p0153/m001.png" alt="原书行内记号" width="86" height="78" style="width:1.002em;height:auto;vertical-align:-0.214em"> 的确定极限；我们用“可积”这一术语来标示这种可能性。十九世纪中叶，伟大的伯纳德·黎曼首先分析了积分过程对一般函数的适用性。最近，人们引入了积分概念本身的若干推广。然而，这些细化对于旨在直观地把握现象的微积分而言，其直接重要性较小，因此我们不必总是强调函数的可积性，以提醒人们不可积的函数是

在高级课程中，此处定义的积分被称为黎曼积分，以区别于各种广义积分概念；逼近和 <img class="inline-scan" src="../../scans/p0153/i005.png" alt="原书行内记号" width="85" height="78" style="width:0.990em;height:auto;vertical-align:-0.233em"> 被称为黎曼和。

### 2.2 积分的初等例子 {#chapter-02-s2}

在若干重要情形中，我们现在能够通过执行规定的极限过程来计算函数的积分。我们将通过选取合适的中间点 <img class="inline-scan" src="../../scans/p0153/i006.png" alt="原书行内记号" width="86" height="77" style="width:1.002em;height:auto;vertical-align:-0.198em"> 并显式计算这些和来实现这一目标 <img class="inline-scan" src="../../scans/p0153/i007.png" alt="原书行内记号" width="59" height="79" style="width:0.687em;height:auto;vertical-align:-0.210em">（通常为单元格的左端点或右端点）。关于积分 的 连续函数的存在定理保证，对于任何其他中间点 <img class="inline-scan" src="../../scans/p0153/i010.png" alt="原书行内记号" width="58" height="80" style="width:0.676em;height:auto;vertical-align:-0.210em"> 的选择以及任何分割方法，<img class="inline-scan" src="../../scans/p0153/i009.png" alt="原书行内记号" width="86" height="76" style="width:1.002em;height:auto;vertical-align:-0.210em"> 的极限均相同。

<img class="inline-scan" src="../notation/p0153/m003.png" alt="原书行内记号" width="64" height="44" style="width:0.792em;height:auto;vertical-align:-0.042em"> 积分 的 线性函数 首先，我们验证积分确实给出了某些简单几何图形的正确面积值。

设 f(x) = 常数 <img class="inline-scan" src="../notation/p0153/m006.png" alt="原书行内记号" width="158" height="61" style="width:1.841em;height:auto;vertical-align:-0.249em"> 为了计算 <img class="inline-scan" src="../notation/p0153/m007.png" alt="原书行内记号" width="150" height="82" style="width:1.748em;height:auto;vertical-align:-0.214em"> 在 <img class="inline-scan" src="../notation/p0153/m008.png" alt="原书行内记号" width="44" height="44" style="width:0.513em;height:auto;vertical-align:-0.051em"> 与 <img class="inline-scan" src="../notation/p0153/m009.png" alt="原书行内记号" width="43" height="65" style="width:0.501em;height:auto;vertical-align:-0.051em"> 之间的定积分，我们构造和 <img class="inline-scan" src="../../scans/p0153/i015.png" alt="原书行内记号" width="83" height="76" style="width:0.967em;height:auto;vertical-align:-0.221em">（见图 <img class="inline-scan" src="../../scans/p0153/i016.png" alt="原书行内记号" width="188" height="77" style="width:2.190em;height:auto;vertical-align:-0.198em">。由于此处 <img class="inline-scan" src="../notation/p0153/expr-13e58de47e9cd9.png" alt="原书行内公式" width="370" height="86" style="width:4.362em;height:auto;vertical-align:-0.229em"> 我们求得

[![原书公式，第 128 页](../scans/zh-display/p0153-b005-1.png)](../scans/zh-display/p0153-b005-1.png)

因此，同样地

[![原书图文，第 128 页](../../scans/p0153/b006.png)](../../scans/p0153/b006.png)

这仅是高为 <img class="inline-scan" src="../../scans/p0153/i017.png" alt="原书行内记号" width="42" height="59" style="width:0.489em;height:auto;vertical-align:-0.221em">、底为的矩形面积公式。

[![原书图文，第 128 页](../../scans/p0153/b007.png)](../../scans/p0153/b007.png)

<a id="page-154"></a>

## 第 129 页

[原始扫描页](../../scans/p0154.png)

[![图 2.10](../scans/zh-reviewed/figures/0154-001-1.png)](../scans/zh-reviewed/figures/0154-001-1.png)

图 2.10　常数的积分。

下面考察函数 *f*(*x*) = *x* 的积分

[![原书公式](../scans/zh-reviewed/figures/0154-001-2.png)](../scans/zh-reviewed/figures/0154-001-2.png)

由初等几何（见图 2.11）可知，它的值为

[![原书图文，第 129 页](../../scans/p0154/b002.png)](../../scans/p0154/b002.png)

为证实我们的极限过程在分析上导致相同的

为了验证极限方法也给出同一结果，我们用下列分点把从 *a* 到 *b* 的区间等分成 *n* 份。

[![原书公式](../scans/zh-reviewed/figures/0154-003-1.png)](../scans/zh-reviewed/figures/0154-003-1.png)

[![图 2.11](../scans/zh-reviewed/figures/0154-003-2.png)](../scans/zh-reviewed/figures/0154-003-2.png)

图 2.11　函数 *y* = *x* 的积分。

<a id="page-155"></a>

## 第 130 页

[原始扫描页](../../scans/p0155.png)

其中 <img class="inline-scan" src="../notation/p0155/m001.png" alt="原书行内记号" width="517" height="86" style="width:6.267em;height:auto;vertical-align:-0.247em"> 取 <img class="inline-scan" src="../notation/p0155/m002.png" alt="原书行内记号" width="61" height="86" style="width:0.739em;height:auto;vertical-align:-0.284em"> 为每个区间的右端点，则积分等于 <img class="inline-scan" src="../../scans/p0155/i001.png" alt="原书行内记号" width="243" height="53" style="width:2.945em;height:auto;vertical-align:-0.024em"> 趋于无穷时的和的极限。

[![原书公式，第 130 页](../scans/zh-display/p0155-b002-1.png)](../scans/zh-display/p0155-b002-1.png)

其中我们使用了等差数列求和的著名公式（参见 <img class="inline-scan" src="../notation/p0155/m003.png" alt="原书行内记号" width="66" height="68" style="width:0.800em;height:auto;vertical-align:-0.296em"> 第 III 章，习题 <img class="inline-scan" src="../notation/p0155/m004.png" alt="原书行内记号" width="85" height="81" style="width:1.030em;height:auto;vertical-align:-0.223em">）。将 <img class="inline-scan" src="../notation/p0155/m005.png" alt="原书行内记号" width="519" height="89" style="width:6.291em;height:auto;vertical-align:-0.284em"> 代入后，我们看到

[![原书图文，第 130 页](../../scans/p0155/b003.png)](../../scans/p0155/b003.png)

由此立即得出

[![原书公式，第 130 页](../scans/zh-display/p0155-b004-1.png)](../scans/zh-display/p0155-b004-1.png)

b. x² 的积分

初等几何并不那么容易导出函数 <img class="inline-scan" src="../notation/p0155/m006.png" alt="原书行内记号" width="367" height="82" style="width:4.448em;height:auto;vertical-align:-0.235em"> 的积分，即确定由抛物线的一段、<i>x</i> 轴的一段以及两条坐标线所围成的区域面积。需要一个真正的极限过程 是。假设

<img class="inline-scan" src="../notation/p0155/expr-395adfe867613f.png" alt="原书行内公式" width="210" height="73" style="width:2.545em;height:auto;vertical-align:-0.138em"> 我们选取与前一例相同的分点及相同的中间点（见图 <img class="inline-scan" src="../../scans/p0155/i008.png" alt="原书行内记号" width="191" height="78" style="width:2.315em;height:auto;vertical-align:-0.194em">）。因此，函数 <img class="inline-scan" src="../../scans/p0155/i009.png" alt="原书行内记号" width="68" height="60" style="width:0.824em;height:auto;vertical-align:0.012em"> 在区间 <img class="inline-scan" src="../notation/p0155/m007.png" alt="原书行内记号" width="43" height="45" style="width:0.521em;height:auto;vertical-align:-0.029em"> 到 <img class="inline-scan" src="../notation/p0155/m008.png" alt="原书行内记号" width="41" height="65" style="width:0.497em;height:auto;vertical-align:-0.017em"> 上的积分是部分和的极限。

[![原书图文，第 130 页](../../scans/p0155/b006.png)](../../scans/p0155/b006.png)

利用括号内已知和的值，我们求得（参见 [第 58 页](chapter-01.md#page-83)）

[![原书公式，第 130 页](../scans/zh-display/p0155-b007-1.png)](../scans/zh-display/p0155-b007-1.png)

由于 n → ∞ 时 1/n → 0，得到

[![原书公式，第 130 页](../scans/zh-display/p0155-b007-3.png)](../scans/zh-display/p0155-b007-3.png)

由于 <a class="formula-context" data-focus="0.09378,0.55843,0.24770,0.65253" href="../../scans/p0155/b007.png" aria-label="在原书图中定位此式">见原式</a>，我们有 <img class="inline-scan" src="../../scans/p0155/i011.png" alt="原书行内记号" width="22" height="32" style="width:0.300em;height:auto;vertical-align:0.300em">。有时这被称为“平方”该区域。

<a id="page-156"></a>

## 第 131 页

[原始扫描页](../../scans/p0156.png)

[![图 2.12](../scans/zh-reviewed/figures/0156-001-1.png)](../scans/zh-reviewed/figures/0156-001-1.png)

图 2.12　用等差分点求抛物线弧下的面积。

当 *a* < *b* 时，就有

[![原书公式](../scans/zh-reviewed/figures/0156-001-2.png)](../scans/zh-reviewed/figures/0156-001-2.png)

**＊c. 整数 α ≠ −1 时 *x*<sup>α</sup> 的积分**

下面几个例子说明，有些积分可以用特殊的初等方法求出。到[第 2.9 节 d（第 191 页）](chapter-02.md#page-216)，我们将用一般方法更简便地得到相同的结果。

与用于 <img class="inline-scan" src="../notation/p0156/m002.png" alt="原书行内记号" width="44" height="42" style="width:0.508em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0156/m003.png" alt="原书行内记号" width="90" height="79" style="width:1.038em;height:auto;vertical-align:-0.201em"> 的相同类型的论证应用于函数 <img class="inline-scan" src="../notation/p0156/m004.png" alt="原书行内记号" width="338" height="78" style="width:3.900em;height:auto;vertical-align:-0.201em">，所得结果为关系式

[![原书公式，第 131 页](../scans/zh-display/p0156-b002-1.png)](../scans/zh-display/p0156-b002-1.png)

[![原书公式，第 131 页](../scans/zh-display/p0156-b002-2.png)](../scans/zh-display/p0156-b002-2.png)

其中 <img class="inline-scan" src="../notation/p0156/m005.png" alt="原书行内记号" width="44" height="41" style="width:0.508em;height:auto;vertical-align:0.018em"> 为任意正整数；这可以通过寻找求和 <a class="formula-context" data-focus="0.41978,0.48124,0.56392,0.61509" href="../../scans/p0156/b002.png" aria-label="在原书图中定位此式">见原式</a> ... <a class="formula-context" data-focus="0.62904,0.48124,0.65700,0.61509" href="../../scans/p0156/b002.png" aria-label="在原书图中定位此式">见原式</a> 的适当公式来证明，例如，可以通过对 <img class="inline-scan" src="../../scans/p0156/i010.png" alt="原书行内记号" width="41" height="39" style="width:0.473em;height:auto;vertical-align:-0.012em"> 进行归纳来证明的关系（参见问题 <img class="inline-scan" src="../../scans/p0156/i011.png" alt="原书行内记号" width="409" height="86" style="width:4.719em;height:auto;vertical-align:-0.277em">）。在下一节中，将以另一种方式证明公式 <img class="inline-scan" src="../../scans/p0156/i012.png" alt="原书行内记号" width="93" height="84" style="width:1.073em;height:auto;vertical-align:-0.242em">。

<a id="page-157"></a>

## 第 132 页

[原始扫描页](../../scans/p0157.png)

以更广泛的概括和更简洁的形式，表明我们将发展的方法的威力。其有效性将扩展到所有实数 a 的值，除了 <img class="inline-scan" src="../notation/p0157/m001.png" alt="原书行内记号" width="236" height="63" style="width:2.832em;height:auto;vertical-align:-0.017em">。幸运的是，积分的定义为我们留下了很大的余地来选择分割，并提供了一种更简单的方法。

[![图 2.13](../scans/zh-reviewed/figures/0157-001-1.png)](../scans/zh-reviewed/figures/0157-001-1.png)

为了计算该积分。我们不必使用基于等分点的求和。相反，利用“商”<img class="inline-scan" src="../notation/p0157/expr-eb8a2a8cce98d8.png" alt="原书行内公式" width="345" height="108" style="width:4.140em;height:auto;vertical-align:-0.292em">，如图 2.13 所示，通过几何分割计算抛物线弧下的面积。

将区间 <img class="inline-scan" src="../../scans/p0157/i003.png" alt="原书行内记号" width="168" height="79" style="width:2.016em;height:auto;vertical-align:-0.192em"> 通过几何级数的点进行细分

（图 2.13），

[![原书公式，第 132 页](../scans/zh-display/p0157-b002-2.png)](../scans/zh-display/p0157-b002-2.png)

此时，我们只需计算一个几何级数的和。已知分点 <img class="inline-scan" src="../../scans/p0157/i004.png" alt="原书行内记号" width="293" height="89" style="width:3.516em;height:auto;vertical-align:-0.276em">，第 i 个小区间的长度由下式给出：

[![原书图文，第 132 页](../../scans/p0157/b003.png)](../../scans/p0157/b003.png)

最大的 <img class="inline-scan" src="../../scans/p0157/i006.png" alt="原书行内记号" width="120" height="85" style="width:1.440em;height:auto;vertical-align:-0.216em"> 是最后一个：

[![原书公式，第 132 页](../scans/zh-display/p0157-b004-1.png)](../scans/zh-display/p0157-b004-1.png)

对于 <img class="inline-scan" src="../notation/p0157/m002.png" alt="原书行内记号" width="259" height="46" style="width:3.041em;height:auto;vertical-align:-0.016em">，数 <img class="inline-scan" src="../notation/p0157/m003.png" alt="原书行内记号" width="43" height="65" style="width:0.505em;height:auto;vertical-align:-0.286em"> 趋于值一（参见例 <img class="inline-scan" src="../notation/p0157/m004.png" alt="原书行内记号" width="62" height="78" style="width:0.728em;height:auto;vertical-align:-0.168em"> [第 64 页](chapter-01.md#page-89)），因此最大单元的长度 <img class="inline-scan" src="../notation/p0157/m006.png" alt="原书行内记号" width="135" height="85" style="width:1.620em;height:auto;vertical-align:-0.220em">，随后也……

<a id="page-158"></a>

## 第 133 页

[原始扫描页](../../scans/p0158.png)

所有格子的长度趋于零。对于中间点 <img class="inline-scan" src="../../scans/p0158/i001.png" alt="原书行内记号" width="60" height="82" style="width:0.727em;height:auto;vertical-align:-0.279em">，我们再次选取每个格子的右端点 <img class="inline-scan" src="../../scans/p0158/i002.png" alt="原书行内记号" width="64" height="62" style="width:0.776em;height:auto;vertical-align:-0.242em">。总和

[![原书图文，第 133 页](../../scans/p0158/b001.png)](../../scans/p0158/b001.png)

已知该和为公比为 <img class="inline-scan" src="../notation/p0158/m001.png" alt="原书行内记号" width="159" height="86" style="width:1.927em;height:auto;vertical-align:-0.258em"> 的等比数列之和。应用熟知的公式 <img class="inline-scan" src="../../scans/p0158/i004.png" alt="原书行内记号" width="249" height="85" style="width:3.018em;height:auto;vertical-align:-0.279em">，我们求得

[![原书图文，第 133 页](../../scans/p0158/b002.png)](../../scans/p0158/b002.png)

由于 <img class="inline-scan" src="../notation/p0158/m002.png" alt="原书行内记号" width="231" height="83" style="width:2.800em;height:auto;vertical-align:-0.246em">，我们可以再次使用等比数列的和的公式，并写出

[![原书公式，第 133 页](../scans/zh-display/p0158-b003-1.png)](../scans/zh-display/p0158-b003-1.png)

[![原书公式，第 133 页](../scans/zh-display/p0158-b003-2.png)](../scans/zh-display/p0158-b003-2.png)

对于 <img class="inline-scan" src="../notation/p0158/m003.png" alt="原书行内记号" width="260" height="46" style="width:3.152em;height:auto;vertical-align:0.007em">，<img class="inline-scan" src="../notation/p0158/m004.png" alt="原书行内记号" width="42" height="66" style="width:0.509em;height:auto;vertical-align:-0.284em"> 的所有幂都趋于 1，由此可知，通过这种方式，我们验证了公式 <img class="inline-scan" src="../../scans/p0158/i006.png" alt="原书行内记号" width="92" height="83" style="width:1.115em;height:auto;vertical-align:-0.218em"> 对于 <img class="inline-scan" src="../notation/p0158/m005.png" alt="原书行内记号" width="76" height="59" style="width:0.921em;height:auto;vertical-align:-0.005em"> 的积分的

<img class="inline-scan" src="../notation/p0158/expr-988eb3acb1e51e.png" alt="原书行内公式" width="377" height="72" style="width:4.570em;height:auto;vertical-align:-0.077em"> 且任意正整数 <img class="inline-scan" src="../notation/p0158/expr-f6c9840cc84ca4.png" alt="原书行内公式" width="62" height="42" style="width:0.752em;height:auto;vertical-align:0.008em">同样的方法同样适用于负整数 <img class="inline-scan" src="../../scans/p0158/i008.png" alt="原书行内记号" width="61" height="52" style="width:0.739em;height:auto;vertical-align:-0.170em">，前提是 <img class="inline-scan" src="../../scans/p0158/i009.png" alt="原书行内记号" width="311" height="69" style="width:3.770em;height:auto;vertical-align:-0.097em"> 对于和 <img class="inline-scan" src="../../scans/p0158/i010.png" alt="原书行内记号" width="85" height="77" style="width:1.030em;height:auto;vertical-align:-0.218em">，我们如前所得

[![原书图文，第 133 页](../../scans/p0158/b005.png)](../../scans/p0158/b005.png)

在此，我们回顾 <img class="inline-scan" src="../../scans/p0158/i011.png" alt="原书行内记号" width="117" height="39" style="width:1.418em;height:auto;vertical-align:0.012em"> 为正且大于一。应用等比数列的公式，我们得到

[![原书公式，第 133 页](../scans/zh-display/p0158-b006-1.png)](../scans/zh-display/p0158-b006-1.png)

[![原书公式，第 133 页](../scans/zh-display/p0158-b006-2.png)](../scans/zh-display/p0158-b006-2.png)

它趋于 <img class="inline-scan" src="../notation/p0158/m006.png" alt="原书行内记号" width="406" height="85" style="width:4.921em;height:auto;vertical-align:-0.211em">，当 <img class="inline-scan" src="../notation/p0158/m007.png" alt="原书行内记号" width="283" height="47" style="width:3.430em;height:auto;vertical-align:0.007em"> 时。因此，如前所述，

<a id="page-159"></a>

## 第 134 页

[原始扫描页](../../scans/p0159.png)

对于 <img class="inline-scan" src="../notation/p0159/m001.png" alt="原书行内记号" width="311" height="75" style="width:3.808em;height:auto;vertical-align:-0.189em">，该积分公式无意义，因为此时右端式的分子与分母均为零。我们转而利用原表达式 <img class="inline-scan" src="../notation/p0159/m002.png" alt="原书行内记号" width="95" height="80" style="width:1.163em;height:auto;vertical-align:-0.225em"> 对 <img class="inline-scan" src="../notation/p0159/m003.png" alt="原书行内记号" width="86" height="78" style="width:1.053em;height:auto;vertical-align:-0.238em"> 在 <a class="formula-context" data-focus="0.03984,0.02098,0.12102,0.19538" href="../../scans/p0159/b001.png" aria-label="在原书图中定位此式">见原式</a> 情形下的结果，即 <img class="inline-scan" src="../notation/p0159/expr-2a2a268c5dd6c9.png" alt="原书行内公式" width="599" height="88" style="width:8.310em;height:auto;vertical-align:-0.310em">。因此，注意到 <a class="formula-context" data-focus="0.93050,0.02098,0.98773,0.19538" href="../../scans/p0159/b001.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0159/m004.png" alt="原书行内记号" width="188" height="105" style="width:1.569em;height:auto;vertical-align:-0.220em"> 当 <img class="inline-scan" src="../notation/p0159/m005.png" alt="原书行内记号" width="280" height="58" style="width:2.337em;height:auto;vertical-align:-0.162em"> 时趋于 1，我们得出

[![原书公式，第 134 页](../scans/zh-display/p0159-b001-1.png)](../scans/zh-display/p0159-b001-1.png)

此处右端的极限无法用 <img class="inline-scan" src="../notation/p0159/m006.png" alt="原书行内记号" width="42" height="44" style="width:0.514em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0159/m007.png" alt="原书行内记号" width="42" height="64" style="width:0.514em;height:auto;vertical-align:-0.028em"> 的幂来表示，但如后文所示，可用这些量的对数来表示 <img class="inline-scan" src="../../scans/p0159/i007.png" alt="原书行内记号" width="290" height="84" style="width:3.551em;height:auto;vertical-align:-0.294em"> <img class="inline-scan" src="../../scans/p0159/i008.png" alt="原书行内记号" width="100" height="61" style="width:1.212em;height:auto;vertical-align:-0.036em"> 对 <img class="inline-scan" src="../../scans/p0159/i009.png" alt="原书行内记号" width="74" height="52" style="width:0.897em;height:auto;vertical-align:0.000em"> 的积分，其中 <img class="inline-scan" src="../../scans/p0159/i010.png" alt="原书行内记号" width="41" height="40" style="width:0.497em;height:auto;vertical-align:-0.024em"> 为 <img class="inline-scan" src="../../scans/p0159/i011.png" alt="原书行内记号" width="106" height="62" style="width:1.285em;height:auto;vertical-align:-0.036em"> 以外的有理函数。先前所得结果可作相当大的推广

不会使证明本质上变得复杂。设 <img class="inline-scan" src="../notation/p0159/expr-3cddaf4ea160dd.png" alt="原书行内公式" width="260" height="85" style="width:3.184em;height:auto;vertical-align:-0.249em"> 为一个正有理数，r 和 <img class="inline-scan" src="../../scans/p0159/i012.png" alt="原书行内记号" width="33" height="43" style="width:0.404em;height:auto;vertical-align:-0.037em"> 为正整数：那么在计算上述积分时，除了计算

<img class="inline-scan" src="../notation/p0159/m008.png" alt="原书行内记号" width="649" height="89" style="width:7.947em;height:auto;vertical-align:-0.299em"> 的极限，当 <img class="inline-scan" src="../notation/p0159/m009.png" alt="原书行内记号" width="42" height="66" style="width:0.514em;height:auto;vertical-align:-0.287em"> 趋近于 1 时。该表达式现在即为 <a class="formula-context" data-focus="0.18324,0.18997,0.48157,0.38835" href="../../scans/p0159/b003.png" aria-label="在原书图中定位此式">见原式</a>。让我们设定 <img class="inline-scan" src="../notation/p0159/expr-a360dc820b82b8.png" alt="原书行内公式" width="598" height="90" style="width:7.308em;height:auto;vertical-align:-0.347em">。因此，当 <img class="inline-scan" src="../notation/p0159/m010.png" alt="原书行内记号" width="43" height="65" style="width:0.527em;height:auto;vertical-align:-0.299em"> 趋于 1 时，<img class="inline-scan" src="../notation/p0159/m011.png" alt="原书行内记号" width="43" height="39" style="width:0.527em;height:auto;vertical-align:-0.029em"> 也趋于 1。因此，我们需要求 <img class="inline-scan" src="../notation/p0159/m012.png" alt="原书行内记号" width="666" height="85" style="width:8.155em;height:auto;vertical-align:-0.261em"> 在 <img class="inline-scan" src="../notation/p0159/m013.png" alt="原书行内记号" width="42" height="38" style="width:0.514em;height:auto;vertical-align:-0.028em"> 趋近于 1 时的极限值。如果我们把分子和分母都除以 <img class="inline-scan" src="../notation/p0159/m014.png" alt="原书行内记号" width="198" height="63" style="width:2.420em;height:auto;vertical-align:-0.028em">，并像以前那样利用等比数列的公式进行变换，那么极限就简单地变为

[![原书图文，第 134 页](../../scans/p0159/b004.png)](../../scans/p0159/b004.png)

由于分子和分母在 <img class="inline-scan" src="../../scans/p0159/i013.png" alt="原书行内记号" width="59" height="49" style="width:0.722em;height:auto;vertical-align:-0.147em"> 处均连续，该极限可直接通过代入 <img class="inline-scan" src="../notation/p0159/m015.png" alt="原书行内记号" width="226" height="76" style="width:2.767em;height:auto;vertical-align:-0.164em"> 获得，从而等于 <img class="inline-scan" src="../notation/p0159/m016.png" alt="原书行内记号" width="401" height="85" style="width:4.910em;height:auto;vertical-align:-0.225em"> <img class="inline-scan" src="../notation/p0159/expr-0ca4e3da161ec1.png" alt="原书行内公式" width="356" height="85" style="width:4.359em;height:auto;vertical-align:-0.274em">；因此，对于 <img class="inline-scan" src="../notation/p0159/expr-2864bf816bf7e5.png" alt="原书行内公式" width="44" height="41" style="width:0.539em;height:auto;vertical-align:-0.017em"> 的每一个正有理数值，我们得到积分公式 <a class="formula-context" data-focus="0.27749,0.23738,0.34534,0.46960" href="../../scans/p0159/b005.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书公式，第 134 页](../scans/zh-display/p0159-b005-1.png)](../scans/zh-display/p0159-b005-1.png)

正如正整数那样。

该公式对 <img class="inline-scan" src="../notation/p0159/m017.png" alt="原书行内记号" width="138" height="42" style="width:1.690em;height:auto;vertical-align:0.019em"> <img class="inline-scan" src="../notation/p0159/m018.png" alt="原书行内记号" width="168" height="85" style="width:2.057em;height:auto;vertical-align:-0.274em"> 的负有理数值同样有效，前提是排除 <img class="inline-scan" src="../notation/p0159/m019.png" alt="原书行内记号" width="310" height="64" style="width:3.796em;height:auto;vertical-align:-0.017em">（此时上述用于等比级数求和的公式将失去其有效性）。

对于负数 <img class="inline-scan" src="../notation/p0159/m020.png" alt="原书行内记号" width="44" height="40" style="width:0.539em;height:auto;vertical-align:-0.041em">，我们再次通过将 <img class="inline-scan" src="../notation/p0159/m022.png" alt="原书行内记号" width="320" height="94" style="width:3.918em;height:auto;vertical-align:-0.347em"> 代入 <img class="inline-scan" src="../notation/p0159/m023.png" alt="原书行内记号" width="370" height="84" style="width:4.531em;height:auto;vertical-align:-0.261em"> 来评估 <img class="inline-scan" src="../notation/p0159/m021.png" alt="原书行内记号" width="644" height="89" style="width:7.886em;height:auto;vertical-align:-0.286em"> 的极限，这留给读者作为练习。

<a id="page-160"></a>

## 第 135 页

[原始扫描页](../../scans/p0160.png)

自然可以猜想，我们最后一个公式的适用范围也延伸至 <img class="inline-scan" src="../../scans/p0160/i001.png" alt="原书行内记号" width="54" height="38" style="width:0.675em;height:auto;vertical-align:-0.025em"> 的无理值。实际上，我们将为 <img class="inline-scan" src="../notation/p0160/m001.png" alt="原书行内记号" width="39" height="36" style="width:0.488em;height:auto;vertical-align:0.007em"> 的所有实值（除 <img class="inline-scan" src="../notation/p0160/m002.png" alt="原书行内记号" width="286" height="72" style="width:3.575em;height:auto;vertical-align:-0.193em"> 外）建立积分公式，这在 <img class="inline-scan" src="../../scans/p0160/i003.png" alt="原书行内记号" width="379" height="82" style="width:4.738em;height:auto;vertical-align:-0.288em"> 节中将以一种相当简单的方式，作为一般理论的推论来完成。

<img class="inline-scan" src="../notation/p0160/m003.png" alt="原书行内记号" width="96" height="65" style="width:1.129em;height:auto;vertical-align:-0.052em"> 积分 sin x 与 <img class="inline-scan" src="../notation/p0160/m005.png" alt="原书行内记号" width="177" height="46" style="width:2.082em;height:auto;vertical-align:-0.040em"> 此处最后将要用一种特殊方法处理的初等例子是 <img class="inline-scan" src="../../scans/p0160/i004.png" alt="原书行内记号" width="425" height="79" style="width:5.313em;height:auto;vertical-align:-0.288em"> 的积分。积分

[![原书图文，第 135 页](../../scans/p0160/b002.png)](../../scans/p0160/b002.png)

显然，和的极限

[![原书图文，第 135 页](../../scans/p0160/b003.png)](../../scans/p0160/b003.png)

由将积分区间划分为大小为 <img class="inline-scan" src="../../scans/p0160/i005.png" alt="原书行内记号" width="126" height="57" style="width:1.575em;height:auto;vertical-align:-0.038em"> <img class="inline-scan" src="../../scans/p0160/i006.png" alt="原书行内记号" width="322" height="73" style="width:4.025em;height:auto;vertical-align:-0.213em"> 的子区间而产生。我们将右侧表达式乘以 <img class="inline-scan" src="../../scans/p0160/i007.png" alt="原书行内记号" width="269" height="74" style="width:3.363em;height:auto;vertical-align:-0.213em">，并回顾一个众所周知的三角恒等式。

[![原书公式，第 135 页](../scans/zh-display/p0160-b004-1.png)](../scans/zh-display/p0160-b004-1.png)

[![原书公式，第 135 页](../scans/zh-display/p0160-b004-2.png)](../scans/zh-display/p0160-b004-2.png)

[![原书公式，第 135 页](../scans/zh-display/p0160-b004-3.png)](../scans/zh-display/p0160-b004-3.png)

若 <img class="inline-scan" src="../notation/p0160/m006.png" alt="原书行内记号" width="38" height="60" style="width:0.475em;height:auto;vertical-align:-0.054em"> 不是 <img class="inline-scan" src="../notation/p0160/m007.png" alt="原书行内记号" width="96" height="69" style="width:1.200em;height:auto;vertical-align:-0.179em"> 的倍数，则我们得到公式：由于 <img class="inline-scan" src="../notation/p0160/m008.png" alt="原书行内记号" width="403" height="71" style="width:5.038em;height:auto;vertical-align:-0.180em">，该积分变为下列极限：现在，根据第 <img class="inline-scan" src="../../scans/p0160/i008.png" alt="原书行内记号" width="298" height="80" style="width:3.725em;height:auto;vertical-align:-0.263em"> 章，当 <img class="inline-scan" src="../../scans/p0160/i009.png" alt="原书行内记号" width="214" height="68" style="width:2.675em;height:auto;vertical-align:-0.125em"> 时，表达式 <img class="inline-scan" src="../../scans/p0160/i010.png" alt="原书行内记号" width="441" height="74" style="width:5.513em;height:auto;vertical-align:-0.200em"> 趋于极限 1。于是，所求的极限就是 <img class="inline-scan" src="../notation/p0160/m009.png" alt="原书行内记号" width="465" height="70" style="width:5.813em;height:auto;vertical-align:-0.143em">，由此得到积分

[![原书公式，第 135 页](../scans/zh-display/p0160-b005-1.png)](../scans/zh-display/p0160-b005-1.png)

[![原书公式，第 135 页](../scans/zh-display/p0160-b005-2.png)](../scans/zh-display/p0160-b005-2.png)

（参见问题 <img class="inline-scan" src="../notation/p0160/m010.png" alt="原书行内记号" width="341" height="83" style="width:4.240em;height:auto;vertical-align:-0.217em">）

<a id="page-161"></a>

## 第 136 页

[原始扫描页](../../scans/p0161.png)

前述各例均采用了特殊方法。然而，系统积分学与微分学的核心要点恰恰在于：不采用此类特殊方法，而是运用一般性论证，直接导出结果。我们将首先讨论关于积分的一些一般法则，随后引入导数的概念，最后建立积分与导数之间的联系。

### 2.3 积分的基本法则 {#chapter-02-s3}

积分的基本性质直接源于其作为和的极限的定义：

[![原书图文，第 136 页](../../scans/p0161/b001.png)](../../scans/p0161/b001.png)

其中，区间 <img class="inline-scan" src="../../scans/p0161/i001.png" alt="原书行内记号" width="187" height="78" style="width:2.200em;height:auto;vertical-align:-0.200em"> 被分割成长度为 <img class="inline-scan" src="../notation/p0161/m001.png" alt="原书行内记号" width="146" height="85" style="width:1.718em;height:auto;vertical-align:-0.240em"> 的子区间或小区，符号 !; 代表该 第 i 子区间内的任意值，而最大的 <img class="inline-scan" src="../../scans/p0161/i006.png" alt="原书行内记号" width="126" height="84" style="width:1.482em;height:auto;vertical-align:-0.247em"> 需趋于零，当 <img class="inline-scan" src="../../scans/p0161/i007.png" alt="原书行内记号" width="279" height="45" style="width:3.282em;height:auto;vertical-align:-0.012em"> 时。

a. 可加性

设 <img class="inline-scan" src="../notation/p0161/m003.png" alt="原书行内记号" width="38" height="44" style="width:0.447em;height:auto;vertical-align:-0.028em"> 为介于 <img class="inline-scan" src="../notation/p0161/m004.png" alt="原书行内记号" width="44" height="45" style="width:0.518em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0161/m005.png" alt="原书行内记号" width="63" height="65" style="width:0.741em;height:auto;vertical-align:-0.028em"> 之间的任意值。若将积分理解为面积，并记住由若干部分组成的区域的面积等于各部分面积之和（见图 2.14），则我们得到如下规则：

[![原书公式，第 136 页](../scans/zh-display/p0161-b003-1.png)](../scans/zh-display/p0161-b003-1.png)

对于分析性证明，我们选取子区间，使得点 <img class="inline-scan" src="../notation/p0161/m006.png" alt="原书行内记号" width="37" height="44" style="width:0.435em;height:auto;vertical-align:-0.040em"> 成为分点，记为 <img class="inline-scan" src="../notation/p0161/m007.png" alt="原书行内记号" width="254" height="91" style="width:2.988em;height:auto;vertical-align:-0.228em">（其中 <img class="inline-scan" src="../notation/p0161/m008.png" alt="原书行内记号" width="65" height="44" style="width:0.765em;height:auto;vertical-align:-0.005em"> 随 <img class="inline-scan" src="../notation/p0161/m009.png" alt="原书行内记号" width="90" height="81" style="width:1.059em;height:auto;vertical-align:-0.217em"> 变化），则

[![原书公式，第 136 页](../scans/zh-display/p0161-b004-1.png)](../scans/zh-display/p0161-b004-1.png)

其中，右端的第一项和对应于将区间 <img class="inline-scan" src="../notation/p0161/m010.png" alt="原书行内记号" width="171" height="83" style="width:2.012em;height:auto;vertical-align:-0.252em"> 划分为 <img class="inline-scan" src="../notation/p0161/m011.png" alt="原书行内记号" width="65" height="43" style="width:0.765em;height:auto;vertical-align:-0.017em"> 个小区间的细分，而第二项和对应于将区间 <img class="inline-scan" src="../notation/p0161/m012.png" alt="原书行内记号" width="190" height="79" style="width:2.235em;height:auto;vertical-align:-0.217em"> 的细分。现在对于 <img class="inline-scan" src="../notation/p0161/m013.png" alt="原书行内记号" width="257" height="46" style="width:3.024em;height:auto;vertical-align:-0.040em">，我们得到积分的法则。

迄今为止，我们仅在 <img class="inline-scan" src="../notation/p0161/expr-ddccedbdb591c5.png" alt="原书行内公式" width="228" height="73" style="width:2.682em;height:auto;vertical-align:-0.087em"> 的情况下定义了 <a class="formula-context" data-focus="0.44484,0.20045,0.57751,0.33737" href="../../scans/p0161/b005.png" aria-label="在原书图中定位此式">见原式</a>。对于 <a class="formula-context" data-focus="0.85880,0.20045,0.93979,0.33737" href="../../scans/p0161/b005.png" aria-label="在原书图中定位此式">见原式</a> 或 <img class="inline-scan" src="../notation/p0161/expr-40d2942a663f1f.png" alt="原书行内公式" width="209" height="74" style="width:2.459em;height:auto;vertical-align:-0.145em">，我们以一种方式定义积分，使得加法法则得以保持。因此，对于 <img class="inline-scan" src="../notation/p0161/m014.png" alt="原书行内记号" width="204" height="45" style="width:2.400em;height:auto;vertical-align:-0.027em">，我们必须定义

[![原书公式，第 136 页](../scans/zh-display/p0161-b005-1.png)](../scans/zh-display/p0161-b005-1.png)

<a id="page-162"></a>

## 第 137 页

[原始扫描页](../../scans/p0162.png)

取 *b* = *a*，便得到

[![原书公式](../scans/zh-reviewed/figures/0162-001-1.png)](../scans/zh-reviewed/figures/0162-001-1.png)

因此，当 *c* < *a* 时，以式 (6) 定义从 *a* 到 *c* 的积分，右端沿用原先的定义。

[![原书公式](../scans/zh-reviewed/figures/0162-001-2.png)](../scans/zh-reviewed/figures/0162-001-2.png)

[![图 2.14](../scans/zh-reviewed/figures/0162-001-3.png)](../scans/zh-reviewed/figures/0162-001-3.png)

图 2.14　积分限的次序。

从几何上看，如果积分方向是 *x* 减小的方向，曲线 *y* = *f*(*x*) 下的面积就应按负号计算。前面几个例子也表明，对换积分上下限 *a*、*b*，积分就变号。

<img class="inline-scan" src="../../scans/p0162/i004.png" alt="原书行内记号" width="61" height="62" style="width:0.761em;height:auto;vertical-align:-0.012em"> 函数 <img class="inline-scan" src="../notation/p0162/m006.png" alt="原书行内记号" width="43" height="44" style="width:0.537em;height:auto;vertical-align:-0.030em"> 的 与 <img class="inline-scan" src="../notation/p0162/m008.png" alt="原书行内记号" width="42" height="44" style="width:0.524em;height:auto;vertical-align:-0.043em"> 的 若 f(x) 的 <img class="inline-scan" src="../notation/p0162/m010.png" alt="原书行内记号" width="145" height="87" style="width:1.723em;height:auto;vertical-align:-0.278em"> 是任意两个（可积）函数，极限运算的基本法则蕴含

[![原书图文，第 137 页](../../scans/p0162/b002.png)](../../scans/p0162/b002.png)

<a id="page-163"></a>

## 第 138 页

[原始扫描页](../../scans/p0163.png)

因此，关于两个函数之和的重要法则

[![原书图文，第 138 页](../../scans/p0163/b001.png)](../../scans/p0163/b001.png)

同样适用于差

[![原书图文，第 138 页](../../scans/p0163/b002.png)](../../scans/p0163/b002.png)

此外，对任意常数 <img class="inline-scan" src="../../scans/p0163/i001.png" alt="原书行内记号" width="41" height="38" style="width:0.497em;height:auto;vertical-align:0.000em">

[![原书图文，第 138 页](../../scans/p0163/b003.png)](../../scans/p0163/b003.png)

于是

[![原书图文，第 138 页](../../scans/p0163/b004.png)](../../scans/p0163/b004.png)

最后两条规则使我们能够积分两个或更多函数的“线性组合”，这些函数可以单独进行积分。因此，对于

任何二次函数 <img class="inline-scan" src="../notation/p0163/expr-253b4b11d16dd1.png" alt="原书行内公式" width="702" height="87" style="width:8.509em;height:auto;vertical-align:-0.308em">，对于任意常数 <img class="inline-scan" src="../notation/p0163/expr-bb783324bd7e36.png" alt="原书行内公式" width="282" height="75" style="width:3.418em;height:auto;vertical-align:-0.187em">，我们有

[![原书图文，第 138 页](../../scans/p0163/b006.png)](../../scans/p0163/b006.png)

同样地，我们对一般多项式进行积分。

[![原书公式，第 138 页](../scans/zh-display/p0163-b007-1.png)](../scans/zh-display/p0163-b007-1.png)

<img class="inline-scan" src="../notation/p0163/m001.png" alt="原书行内记号" width="60" height="44" style="width:0.758em;height:auto;vertical-align:-0.030em"> 积分的估值另一个关于积分的显然观察是基本的。考虑在 <img class="inline-scan" src="../notation/p0163/expr-4fa6a5e63ba874.png" alt="原书行内公式" width="208" height="73" style="width:2.521em;height:auto;vertical-align:-0.113em"> 上 函数 f(x)，该函数在区间 <img class="inline-scan" src="../notation/p0163/m002.png" alt="原书行内记号" width="193" height="79" style="width:2.339em;height:auto;vertical-align:-0.210em"> 的每一点上为正或零，则

[![原书公式，第 138 页](../scans/zh-display/p0163-b008-1.png)](../scans/zh-display/p0163-b008-1.png)

<a id="page-164"></a>

## 第 139 页

[原始扫描页](../../scans/p0164.png)

若将积分写为和的极限，并注意到这些和仅包含非负项，则结论立即成立。

更一般地，若两个函数 <img class="inline-scan" src="../notation/p0164/m001.png" alt="原书行内记号" width="60" height="80" style="width:0.713em;height:auto;vertical-align:-0.219em"> 和 <img class="inline-scan" src="../notation/p0164/m002.png" alt="原书行内记号" width="50" height="65" style="width:0.594em;height:auto;vertical-align:-0.278em"> 满足如下性质：对于区间 <img class="inline-scan" src="../notation/p0164/m005.png" alt="原书行内记号" width="198" height="80" style="width:2.352em;height:auto;vertical-align:-0.207em"> 内的每一个 <img class="inline-scan" src="../notation/p0164/m004.png" alt="原书行内记号" width="44" height="41" style="width:0.523em;height:auto;vertical-align:-0.005em">，都有 f(x) ≥ g(x)，则

[![原书公式，第 139 页](../scans/zh-display/p0164-b001-1.png)](../scans/zh-display/p0164-b001-1.png)

因为我们有

[![原书公式，第 139 页](../scans/zh-display/p0164-b002-1.png)](../scans/zh-display/p0164-b002-1.png)

由于 <img class="inline-scan" src="../notation/p0164/m006.png" alt="原书行内记号" width="416" height="87" style="width:4.943em;height:auto;vertical-align:-0.290em"> 恒非负。

我们将此结果应用于在区间 <img class="inline-scan" src="../notation/p0164/m007.png" alt="原书行内记号" width="196" height="81" style="width:2.329em;height:auto;vertical-align:-0.207em"> 上连续的函数 <img class="inline-scan" src="../../scans/p0164/i005.png" alt="原书行内记号" width="152" height="81" style="width:1.806em;height:auto;vertical-align:-0.214em">。设 <img class="inline-scan" src="../notation/p0164/m008.png" alt="原书行内记号" width="86" height="61" style="width:1.022em;height:auto;vertical-align:-0.005em"> 为该函数在此区间上的最大值，<img class="inline-scan" src="../notation/p0164/m009.png" alt="原书行内记号" width="65" height="44" style="width:0.772em;height:auto;vertical-align:-0.017em"> 为其最小值。由于

[![原书公式，第 139 页](../scans/zh-display/p0164-b003-1.png)](../scans/zh-display/p0164-b003-1.png)

[![原书公式，第 139 页](../scans/zh-display/p0164-b003-2.png)](../scans/zh-display/p0164-b003-2.png)

[![原书公式，第 139 页](../scans/zh-display/p0164-b003-3.png)](../scans/zh-display/p0164-b003-3.png)

对于所有 <img class="inline-scan" src="../notation/p0164/m010.png" alt="原书行内记号" width="44" height="41" style="width:0.523em;height:auto;vertical-align:-0.004em"> ∈ <img class="inline-scan" src="../notation/p0164/m011.png" alt="原书行内记号" width="196" height="80" style="width:2.329em;height:auto;vertical-align:-0.230em">，我们回顾：对于任意常数 <img class="inline-scan" src="../notation/p0164/m012.png" alt="原书行内记号" width="59" height="63" style="width:0.701em;height:auto;vertical-align:-0.029em">，我们得到不等式

[![原书图文，第 139 页](../../scans/p0164/b004.png)](../../scans/p0164/b004.png)

这给出了任何连续函数定积分的简单上界和下界。

再次，这个估计在直观上是显然的。如果我们把积分

把积分看作面积时，M(b − a) 和 m(b − a) 分别表示外接矩形和内接矩形的面积，两者的底长都是 b − a（见图 2.15）。

**d. 积分中值定理**

**用积分表示平均值**

从函数在区间上的平均值出发，还能对上面的不等式作另一种解释。考虑在区间 [a, b] 上函数 f 的平均值。对于有限个数 f₁，f₂，…，fₙ，其平均值（或称算术平均值）为

[![原书图文，第 139 页](../../scans/p0164/b006.png)](../../scans/p0164/b006.png)

<a id="page-165"></a>

## 第 140 页

[原始扫描页](../../scans/p0165.png)

[![图 2.15](../scans/zh-reviewed/figures/0165-001-1.png)](../scans/zh-reviewed/figures/0165-001-1.png)

图 2.15。

[![图 2.16](../scans/zh-reviewed/figures/0165-001-2.png)](../scans/zh-reviewed/figures/0165-001-2.png)

图 2.16　函数的平均值 μ。

<a id="page-166"></a>

## 第 141 页

[原始扫描页](../../scans/p0166.png)

如果我们希望赋予区间 <img class="inline-scan" src="../../scans/p0166/i003.png" alt="原书行内记号" width="195" height="79" style="width:2.250em;height:auto;vertical-align:-0.208em"> 内任意 <img class="inline-scan" src="../../scans/p0166/i002.png" alt="原书行内记号" width="43" height="40" style="width:0.496em;height:auto;vertical-align:0.012em"> 对应的无穷多个 <img class="inline-scan" src="../../scans/p0166/i001.png" alt="原书行内记号" width="151" height="81" style="width:1.742em;height:auto;vertical-align:-0.219em"> 的平均值以意义，那么自然地，首先选取 <img class="inline-scan" src="../../scans/p0166/i005.png" alt="原书行内记号" width="65" height="79" style="width:0.750em;height:auto;vertical-align:-0.208em"> 的有限个值 <img class="inline-scan" src="../../scans/p0166/i004.png" alt="原书行内记号" width="41" height="42" style="width:0.473em;height:auto;vertical-align:-0.012em">，例如 <img class="inline-scan" src="../notation/p0166/m001.png" alt="原书行内记号" width="410" height="83" style="width:4.731em;height:auto;vertical-align:-0.224em">、<img class="inline-scan" src="../notation/p0166/m002.png" alt="原书行内记号" width="237" height="82" style="width:2.735em;height:auto;vertical-align:-0.212em">，以构成它们的平均值。

[![原书公式，第 141 页](../scans/zh-display/p0166-b001-1.png)](../scans/zh-display/p0166-b001-1.png)

然后取当 <img class="inline-scan" src="../../scans/p0166/i006.png" alt="原书行内记号" width="40" height="42" style="width:0.462em;height:auto;vertical-align:0.000em"> 趋于无穷大时的极限。此极限的值，若存在，将很大程度上取决于点 <img class="inline-scan" src="../../scans/p0166/i007.png" alt="原书行内记号" width="67" height="60" style="width:0.773em;height:auto;vertical-align:-0.231em"> 在区间 <img class="inline-scan" src="../../scans/p0166/i008.png" alt="原书行内记号" width="191" height="78" style="width:2.204em;height:auto;vertical-align:-0.185em"> 中的分布情况。若取 <img class="inline-scan" src="../../scans/p0166/i010.png" alt="原书行内记号" width="65" height="60" style="width:0.750em;height:auto;vertical-align:-0.208em"> 为将区间 <img class="inline-scan" src="../notation/p0166/m003.png" alt="原书行内记号" width="172" height="80" style="width:1.985em;height:auto;vertical-align:-0.188em"> 分成 <img class="inline-scan" src="../notation/p0166/m004.png" alt="原书行内记号" width="42" height="44" style="width:0.485em;height:auto;vertical-align:-0.015em"> 个长度为 <img class="inline-scan" src="../notation/p0166/m005.png" alt="原书行内记号" width="598" height="87" style="width:6.900em;height:auto;vertical-align:-0.235em"> 的等分点所得到的点，则平均 f 的值便确定下来。于是我们有

[![原书公式，第 141 页](../scans/zh-display/p0166-b002-1.png)](../scans/zh-display/p0166-b002-1.png)

并且显然，当 <img class="inline-scan" src="../notation/p0166/m006.png" alt="原书行内记号" width="247" height="46" style="width:2.850em;height:auto;vertical-align:-0.016em"> 趋于无穷时，第 n 平均值收敛于该值。

[![原书图文，第 141 页](../../scans/p0166/b003.png)](../../scans/p0166/b003.png)

我们称 μ 为 f 在区间 [a, b] 上的“算术平均值”，简称平均值。上面的不等式表明，连续函数的平均值不会大于函数的最大值，也不会小于最小值（图 2.16）。由于函数 f(x) 在区间 [a, b] 上连续，区间内必有一些点使 f 取到最大值 M 或最小值 m。由连续函数的介值定理，区间内也必有一点 ξ，使 f 取到介于二者之间的值 μ。这样便证明了下面的定理。

**积分中值定理**　设 函数 f(x) 在区间 [a, b] 上连续，则该区间内存在一点 ξ，使得

[![原书公式，第 141 页](../scans/zh-display/p0166-b004-1.png)](../scans/zh-display/p0166-b004-1.png)

这就是积分学的中值定理，它既简单又重要。用文字来说，连续函数在一个区间上的平均值属于该函数的值域。

该定理断言在区间内至少存在一个 <img class="inline-scan" src="../notation/p0166/expr-f2723205b07df0.png" alt="原书行内公式" width="40" height="74" style="width:0.462em;height:auto;vertical-align:-0.131em">，使得 <img class="inline-scan" src="../../scans/p0166/i026.png" alt="原书行内记号" width="149" height="79" style="width:1.719em;height:auto;vertical-align:-0.162em"> 等于 <img class="inline-scan" src="../../scans/p0166/i027.png" alt="原书行内记号" width="57" height="78" style="width:0.658em;height:auto;vertical-align:-0.173em"> 的平均值，但未给出关于 <img class="inline-scan" src="../../scans/p0166/i028.png" alt="原书行内记号" width="57" height="72" style="width:0.658em;height:auto;vertical-align:-0.115em"> 位置的任何进一步信息。

<a id="page-167"></a>

## 第 142 页

[原始扫描页](../../scans/p0167.png)

注意，表达中值定理的公式在极限 <img class="inline-scan" src="../notation/p0167/m001.png" alt="原书行内记号" width="42" height="44" style="width:0.525em;height:auto;vertical-align:-0.030em"> 与 <img class="inline-scan" src="../notation/p0167/m002.png" alt="原书行内记号" width="41" height="65" style="width:0.513em;height:auto;vertical-align:-0.030em"> 互换后依然成立；因此，中值定理

定理在 <a class="formula-context" data-focus="0.41984,0.00632,0.50891,1.00000" href="../../scans/p0167/b001.png" aria-label="在原书图中定位此式">见原式</a> 时亦成立。广义中值定理。代替简单的算术平均，我们往往要考虑 <img class="inline-scan" src="../notation/p0167/m003.png" alt="原书行内记号" width="40" height="41" style="width:0.500em;height:auto;vertical-align:-0.043em"> 个数量 <img class="inline-scan" src="../notation/p0167/m004.png" alt="原书行内记号" width="91" height="82" style="width:1.138em;height:auto;vertical-align:-0.280em"> ... <img class="inline-scan" src="../notation/p0167/m005.png" alt="原书行内记号" width="99" height="81" style="width:1.238em;height:auto;vertical-align:-0.280em"> 的“加权平均”，由

[![原书公式，第 142 页](../scans/zh-display/p0167-b002-1.png)](../scans/zh-display/p0167-b002-1.png)

其中“权重因子”<img class="inline-scan" src="../../scans/p0167/i003.png" alt="原书行内记号" width="70" height="61" style="width:0.875em;height:auto;vertical-align:-0.275em">为任意正数。例如，如果<img class="inline-scan" src="../notation/p0167/m006.png" alt="原书行内记号" width="203" height="62" style="width:2.538em;height:auto;vertical-align:-0.292em">...<img class="inline-scan" src="../notation/p0167/m007.png" alt="原书行内记号" width="111" height="62" style="width:1.388em;height:auto;vertical-align:-0.267em">实际上就是位于各点处的粒子质量<img class="inline-scan" src="../notation/p0167/m008.png" alt="原书行内记号" width="192" height="81" style="width:2.400em;height:auto;vertical-align:-0.293em">...<img class="inline-scan" src="../notation/p0167/m009.png" alt="原书行内记号" width="109" height="80" style="width:1.363em;height:auto;vertical-align:-0.280em">的<i>x</i>若轴，则<img class="inline-scan" src="../notation/p0167/m011.png" alt="原书行内记号" width="44" height="50" style="width:0.550em;height:auto;vertical-align:-0.143em">将表示重心的位置。如果所有权重 <img class="inline-scan" src="../../scans/p0167/i007.png" alt="原书行内记号" width="71" height="59" style="width:0.888em;height:auto;vertical-align:-0.263em"> 相等，则数量 <img class="inline-scan" src="../../scans/p0167/i008.png" alt="原书行内记号" width="42" height="49" style="width:0.525em;height:auto;vertical-align:-0.163em"> 即为上述定义的算术平均数。

对于 函数 f(x)，我们可以类似地构造加权平均值。

[![原书图文，第 142 页](../../scans/p0167/b003.png)](../../scans/p0167/b003.png)

在区间上<img class="inline-scan" src="../notation/p0167/m012.png" alt="原书行内记号" width="159" height="71" style="width:1.988em;height:auto;vertical-align:-0.168em">其中<img class="inline-scan" src="../notation/p0167/m013.png" alt="原书行内记号" width="158" height="84" style="width:1.975em;height:auto;vertical-align:-0.293em">权函数是区间上的任意正函数。假设<img class="inline-scan" src="../../scans/p0167/i011.png" alt="原书行内记号" width="48" height="60" style="width:0.600em;height:auto;vertical-align:-0.288em">为正保证了分母不消失。

加权平均 <img class="inline-scan" src="../notation/p0167/m014.png" alt="原书行内记号" width="44" height="51" style="width:0.562em;height:auto;vertical-align:-0.158em"> 也介于最大值 <img class="inline-scan" src="../notation/p0167/m015.png" alt="原书行内记号" width="84" height="56" style="width:1.072em;height:auto;vertical-align:-0.018em"> 与最小值 m 之间，该函数 f 在 定义于区间上。

在将不等式相乘时

[![原书公式，第 142 页](../scans/zh-display/p0167-b004-1.png)](../scans/zh-display/p0167-b004-1.png)

[![原书公式，第 142 页](../scans/zh-display/p0167-b004-2.png)](../scans/zh-display/p0167-b004-2.png)

由正数 <img class="inline-scan" src="../notation/p0167/m018.png" alt="原书行内记号" width="156" height="81" style="width:1.950em;height:auto;vertical-align:-0.292em"> 可知，积分则给出

[![原书公式，第 142 页](../scans/zh-display/p0167-b005-1.png)](../scans/zh-display/p0167-b005-1.png)

[![原书公式，第 142 页](../scans/zh-display/p0167-b005-2.png)](../scans/zh-display/p0167-b005-2.png)

除以正数 <a class="formula-context" data-focus="0.44402,0.52400,0.57442,0.68754" href="../../scans/p0167/b005.png" aria-label="在原书图中定位此式">见原式</a>，我们确实得到结果：如果此处 <img class="inline-scan" src="../../scans/p0167/i020.png" alt="原书行内记号" width="141" height="79" style="width:1.763em;height:auto;vertical-align:-0.288em"> 连续，则由介值定理可推得

定理 <img class="inline-scan" src="../notation/p0167/m019.png" alt="原书行内记号" width="224" height="82" style="width:2.800em;height:auto;vertical-align:-0.279em">：若 <img class="inline-scan" src="../notation/p0167/m020.png" alt="原书行内记号" width="298" height="81" style="width:3.725em;height:auto;vertical-align:-0.292em">，且 <img class="inline-scan" src="../notation/p0167/m021.png" alt="原书行内记号" width="35" height="63" style="width:0.438em;height:auto;vertical-align:-0.079em"> 为区间 <img class="inline-scan" src="../../scans/p0167/i021.png" alt="原书行内记号" width="359" height="65" style="width:4.488em;height:auto;vertical-align:-0.100em"> 中的适当值，则由此得到积分学中的如下推广中值定理：

<a id="page-168"></a>

## 第 143 页

[原始扫描页](../../scans/p0168.png)

若 f(x) 与 p(x) 在区间 [a, b] 上连续，并且 p(x) 在该区间内为正，则存在该区间内的一个值 ξ，使得

[![原书公式，第 143 页](../scans/zh-display/p0168-b001-1.png)](../scans/zh-display/p0168-b001-1.png)

特殊情形 <img class="inline-scan" src="../notation/p0168/m006.png" alt="原书行内记号" width="285" height="84" style="width:3.455em;height:auto;vertical-align:-0.308em"> 导出了我们之前提到的中值定理。

### 2.4 作为上限函数的积分（不定积分） {#chapter-02-s4}

定义与基本公式：被积函数为 a 的积分的值为函数 f(x)依赖于积分的上下限<img class="inline-scan" src="../notation/p0168/m007.png" alt="原书行内记号" width="43" height="43" style="width:0.521em;height:auto;vertical-align:-0.016em">且<img class="inline-scan" src="../notation/p0168/m008.png" alt="原书行内记号" width="70" height="63" style="width:0.848em;height:auto;vertical-align:-0.016em">积分是上、下限 <img class="inline-scan" src="../notation/p0168/m009.png" alt="原书行内记号" width="44" height="44" style="width:0.533em;height:auto;vertical-align:-0.040em"> 和 <img class="inline-scan" src="../notation/p0168/m010.png" alt="原书行内记号" width="62" height="66" style="width:0.752em;height:auto;vertical-align:-0.052em"> 的函数。为了更仔细地研究这种对下限的依赖关系，我们设想下限为一个固定的数，例如 <img class="inline-scan" src="../notation/p0168/m011.png" alt="原书行内记号" width="64" height="53" style="width:0.776em;height:auto;vertical-align:-0.175em">；不再用 <img class="inline-scan" src="../../scans/p0168/i011.png" alt="原书行内记号" width="41" height="39" style="width:0.497em;height:auto;vertical-align:0.036em"> 表示积分变量，而改用 <img class="inline-scan" src="../notation/p0168/m012.png" alt="原书行内记号" width="42" height="42" style="width:0.509em;height:auto;vertical-align:-0.017em">（参见 [第 126 页](chapter-02.md#page-151)）；也不再用 <img class="inline-scan" src="../../scans/p0168/i014.png" alt="原书行内记号" width="39" height="62" style="width:0.473em;height:auto;vertical-align:-0.012em"> 表示上限，而改用 <img class="inline-scan" src="../../scans/p0168/i013.png" alt="原书行内记号" width="41" height="39" style="width:0.497em;height:auto;vertical-align:0.012em">，以表明我们将上限视为变量。我们要研究该积分值作为此上限的函数。因此，我们写下

[![原书图文，第 143 页](../../scans/p0168/b003.png)](../../scans/p0168/b003.png)

我们称函数 <img class="inline-scan" src="../../scans/p0168/i015.png" alt="原书行内记号" width="140" height="83" style="width:1.697em;height:auto;vertical-align:-0.242em"> 为函数 <img class="inline-scan" src="../../scans/p0168/i016.png" alt="原书行内记号" width="170" height="81" style="width:2.061em;height:auto;vertical-align:-0.242em"> 的不定积分。当我们提及 一个 而非不定积分时，意味着除了下限 <img class="inline-scan" src="../../scans/p0168/i019.png" alt="原书行内记号" width="42" height="38" style="width:0.509em;height:auto;vertical-align:0.000em"> 外，也可以选择其他值，此时通常会得到一个不同的积分值。几何上，不定积分 <img class="inline-scan" src="../../scans/p0168/i020.png" alt="原书行内记号" width="140" height="84" style="width:1.697em;height:auto;vertical-align:-0.242em"> 由图 <img class="inline-scan" src="../../scans/p0168/i021.png" alt="原书行内记号" width="169" height="77" style="width:2.048em;height:auto;vertical-align:-0.194em"> 中曲线 <img class="inline-scan" src="../../scans/p0168/i022.png" alt="原书行内记号" width="304" height="82" style="width:3.685em;height:auto;vertical-align:-0.218em"> 下方、由 u 轴、纵坐标 <img class="inline-scan" src="../../scans/p0168/i024.png" alt="原书行内记号" width="214" height="73" style="width:2.594em;height:auto;vertical-align:-0.012em"> 及变纵坐标 <img class="inline-scan" src="../../scans/p0168/i025.png" alt="原书行内记号" width="225" height="55" style="width:2.727em;height:auto;vertical-align:-0.182em"> 所围成的面积（图中以阴影表示）给出，符号为

由前述规则所确定 <a class="formula-context" data-focus="0.70901,0.00000,0.84841,0.97303" href="../../scans/p0168/b004.png" aria-label="在原书图中定位此式">见原式</a> 任何特定的定积分均可从不定积分求得 <img class="inline-scan" src="../../scans/p0168/i026.png" alt="原书行内记号" width="160" height="85" style="width:1.939em;height:auto;vertical-align:-0.242em"> 事实上，根据我们关于积分的基本规则，

[![原书图文，第 143 页](../../scans/p0168/b005.png)](../../scans/p0168/b005.png)

特别是，我们可以用 <img class="inline-scan" src="../notation/p0168/m015.png" alt="原书行内记号" width="171" height="86" style="width:2.073em;height:auto;vertical-align:-0.272em"> 来表示任何具有下界 <img class="inline-scan" src="../notation/p0168/m014.png" alt="原书行内记号" width="160" height="68" style="width:1.939em;height:auto;vertical-align:-0.041em"> 的其他不定积分。

[![原书公式，第 143 页](../scans/zh-display/p0168-b006-1.png)](../scans/zh-display/p0168-b006-1.png)

<a id="page-169"></a>

## 第 144 页

[原始扫描页](../../scans/p0169.png)

[![图 2.17](../scans/zh-reviewed/figures/0169-001-1.png)](../scans/zh-reviewed/figures/0169-001-1.png)

图 2.17　用面积表示不定积分。

由此可见，任何不定积分与特殊不定积分 <img class="inline-scan" src="../notation/p0169/m001.png" alt="原书行内记号" width="143" height="87" style="width:1.716em;height:auto;vertical-align:-0.293em"> 之间仅相差 用一个 一个常数。

<a class="formula-context" data-focus="0.00313,0.00000,0.45327,1.00000" href="../../scans/p0169/b002.png" aria-label="查看完整原式">查看完整原式</a>

不定积分的连续性

如果函数 <img class="inline-scan" src="../notation/p0169/m003.png" alt="原书行内记号" width="151" height="83" style="width:1.742em;height:auto;vertical-align:-0.212em"> 在区间 <img class="inline-scan" src="../notation/p0169/m004.png" alt="原书行内记号" width="173" height="79" style="width:1.996em;height:auto;vertical-align:-0.201em"> 上连续，且 <img class="inline-scan" src="../notation/p0169/m005.png" alt="原书行内记号" width="44" height="41" style="width:0.508em;height:auto;vertical-align:-0.039em"> 为该区间内的一点，则不定积分

[![原书图文，第 144 页](../../scans/p0169/b004.png)](../../scans/p0169/b004.png)

这个积分是 x 的函数，定义在同一个区间上。容易看出，连续函数 f(x) 的不定积分 ϕ(x) 也连续。事实上，若 x 和 y 是区间内的任意两点，则由积分中值定理可得

[![原书图文，第 144 页](../../scans/p0169/b005.png)](../../scans/p0169/b005.png)

其中 <img class="inline-scan" src="../notation/p0169/m006.png" alt="原书行内记号" width="39" height="73" style="width:0.450em;height:auto;vertical-align:-0.119em"> 是区间端点为 <img class="inline-scan" src="../notation/p0169/m007.png" alt="原书行内记号" width="44" height="42" style="width:0.508em;height:auto;vertical-align:0.008em"> 和 <img class="inline-scan" src="../notation/p0169/m008.png" alt="原书行内记号" width="62" height="68" style="width:0.715em;height:auto;vertical-align:-0.292em"> 的区间内的某个值。由连续性可知，则

[![原书图文，第 144 页](../../scans/p0169/b006.png)](../../scans/p0169/b006.png)

这表明 <img class="inline-scan" src="../../scans/p0169/i009.png" alt="原书行内记号" width="48" height="84" style="width:0.554em;height:auto;vertical-align:-0.208em"> 是连续的。更具体地说，在任意闭集

在区间内我们有 <img class="inline-scan" src="../notation/p0169/m009.png" alt="原书行内记号" width="958" height="87" style="width:11.054em;height:auto;vertical-align:-0.211em">，其中 <img class="inline-scan" src="../notation/p0169/m010.png" alt="原书行内记号" width="85" height="61" style="width:0.981em;height:auto;vertical-align:0.019em"> 是区间内 <img class="inline-scan" src="../notation/p0169/m011.png" alt="原书行内记号" width="87" height="91" style="width:1.004em;height:auto;vertical-align:-0.304em"> 的最大值，因此 <img class="inline-scan" src="../notation/p0169/m012.png" alt="原书行内记号" width="50" height="88" style="width:0.577em;height:auto;vertical-align:-0.235em"> 甚至满足 Lipschitz 连续。

<a id="page-170"></a>

## 第 145 页

[原始扫描页](../../scans/p0170.png)

公式 <img class="inline-scan" src="../notation/p0170/m001.png" alt="原书行内记号" width="135" height="83" style="width:1.573em;height:auto;vertical-align:-0.203em"> 关于 <img class="inline-scan" src="../notation/p0170/m002.png" alt="原书行内记号" width="414" height="88" style="width:4.823em;height:auto;vertical-align:-0.238em"> 表明：若 <a class="formula-context" data-focus="0.23036,0.34582,0.24161,0.60461" href="../../scans/p0170/b001.png" aria-label="在原书图中定位此式">见原式</a> 在整个区间上为正，则 <img class="inline-scan" src="../notation/p0170/m003.png" alt="原书行内记号" width="143" height="86" style="width:1.666em;height:auto;vertical-align:-0.249em"> 是 <img class="inline-scan" src="../notation/p0170/expr-ddf956e48c2686.png" alt="原书行内公式" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.030em"> 的增函数，即当 <img class="inline-scan" src="../notation/p0170/expr-46e5c4e17b3e79.png" alt="原书行内公式" width="210" height="72" style="width:2.447em;height:auto;vertical-align:-0.226em"> 成立时。

[![原书公式，第 145 页](../scans/zh-display/p0170-b001-1.png)](../scans/zh-display/p0170-b001-1.png)

构造函数的不定积分是生成新类型函数的重要方法。在第 <img class="inline-scan" src="../../scans/p0170/i001.png" alt="原书行内记号" width="102" height="62" style="width:1.188em;height:auto;vertical-align:-0.023em"> 节中，我们将应用这一方法来引入对数函数。这也将使我们初步看到这样一个事实：数学分析的一般定理会导出最引人注目的具体公式。

正如我们将在第 3.14a 节（第 298 页）中所见，若我们希望对定义（例如，对三角函数的定义）建立在纯分析的基础上，而不是依赖直观的几何解释，那么通过已定义函数的积分来定义新函数就是一种令人满意的方法。

### 2.5 用积分定义对数 {#chapter-02-s5}

<img class="inline-scan" src="../../scans/p0170/i003.png" alt="原书行内记号" width="62" height="42" style="width:0.752em;height:auto;vertical-align:-0.024em"> 对数函数的定义

在第 2.2 节中，我们已能够将任意有理 <img class="inline-scan" src="../notation/p0170/m004.png" alt="原书行内记号" width="287" height="71" style="width:3.344em;height:auto;vertical-align:-0.121em"> 的 <a class="formula-context" data-focus="0.66176,0.19140,0.76836,0.52153" href="../../scans/p0170/b003.png" aria-label="在原书图中定位此式">见原式</a> 表示为 <img class="inline-scan" src="../notation/p0170/m005.png" alt="原书行内记号" width="44" height="44" style="width:0.513em;height:auto;vertical-align:-0.028em"> 的幂与 <img class="inline-scan" src="../notation/p0170/m006.png" alt="原书行内记号" width="61" height="65" style="width:0.711em;height:auto;vertical-align:-0.028em"> 的线性组合。对于 <img class="inline-scan" src="../notation/p0170/m007.png" alt="原书行内记号" width="283" height="73" style="width:3.297em;height:auto;vertical-align:-0.028em">，我们仅能将积分表示为数列的极限。

[![原书图文，第 145 页](../../scans/p0170/b004.png)](../../scans/p0170/b004.png)

独立于第 <img class="inline-scan" src="../../scans/p0170/i004.png" alt="原书行内记号" width="105" height="62" style="width:1.223em;height:auto;vertical-align:-0.023em"> 节的讨论，我们现在引入由不定积分表示的函数

[![原书图文，第 145 页](../../scans/p0170/b005.png)](../../scans/p0170/b005.png)

或者，从几何上看，如图 <img class="inline-scan" src="../../scans/p0170/i005.png" alt="原书行内记号" width="165" height="62" style="width:1.922em;height:auto;vertical-align:-0.023em"> 所示，为双曲线下的面积。我们称其为 <img class="inline-scan" src="../../scans/p0170/i006.png" alt="原书行内记号" width="61" height="54" style="width:0.711em;height:auto;vertical-align:-0.151em"> 的对数，或更准确地说是 <img class="inline-scan" src="../../scans/p0170/i007.png" alt="原书行内记号" width="63" height="52" style="width:0.734em;height:auto;vertical-align:-0.151em"> 的自然对数，并记作

[![原书图文，第 145 页](../../scans/p0170/b006.png)](../../scans/p0170/b006.png)

由于 <img class="inline-scan" src="../notation/p0170/m008.png" alt="原书行内记号" width="278" height="84" style="width:3.239em;height:auto;vertical-align:-0.226em"> 在全部 <img class="inline-scan" src="../../scans/p0170/i009.png" alt="原书行内记号" width="227" height="75" style="width:2.645em;height:auto;vertical-align:-0.128em"> 范围内是连续且正的函数，因此函数 <img class="inline-scan" src="../../scans/p0170/i010.png" alt="原书行内记号" width="171" height="83" style="width:1.992em;height:auto;vertical-align:-0.280em"> 在全部 <img class="inline-scan" src="../../scans/p0170/i011.png" alt="原书行内记号" width="227" height="73" style="width:2.645em;height:auto;vertical-align:-0.140em"> 范围内有定义，并且它是连续的，同时也是单调递增的。选择 <img class="inline-scan" src="../../scans/p0170/i012.png" alt="原书行内记号" width="25" height="60" style="width:0.291em;height:auto;vertical-align:0.012em"> 作为下限在

<img class="inline-scan" src="../../scans/p0170/i013.png" alt="原书行内记号" width="20" height="30" style="width:0.276em;height:auto;vertical-align:0.262em"> 在本节中，我们再次自由地使用这样一个事实：连续函数的积分（此处函数 <img class="inline-scan" src="../../scans/p0170/i014.png" alt="原书行内记号" width="110" height="66" style="width:1.517em;height:auto;vertical-align:-0.179em"> 存在；一般证明见附录）。

<a id="page-171"></a>

## 第 146 页

[原始扫描页](../../scans/p0171.png)

[![图 2.18](../scans/zh-reviewed/figures/0171-001-1.png)](../scans/zh-reviewed/figures/0171-001-1.png)

图 2.18　用面积表示 log x。

<img class="inline-scan" src="../../scans/p0171/i001.png" alt="原书行内记号" width="167" height="83" style="width:2.004em;height:auto;vertical-align:-0.264em"> 的不定积分只是出于方便。它意味着

[![原书公式，第 146 页](../scans/zh-display/p0171-b002-1.png)](../scans/zh-display/p0171-b002-1.png)

并且 <img class="inline-scan" src="../notation/p0171/m001.png" alt="原书行内记号" width="174" height="86" style="width:2.088em;height:auto;vertical-align:-0.305em"> 在 <img class="inline-scan" src="../notation/p0171/m002.png" alt="原书行内记号" width="199" height="71" style="width:2.388em;height:auto;vertical-align:-0.125em"> 时为正，在零与 <img class="inline-scan" src="../notation/p0171/m004.png" alt="原书行内记号" width="25" height="62" style="width:0.300em;height:auto;vertical-align:-0.029em"> 之间的 <img class="inline-scan" src="../notation/p0171/m003.png" alt="原书行内记号" width="44" height="41" style="width:0.528em;height:auto;vertical-align:0.007em"> 时为负（图 <img class="inline-scan" src="../notation/p0171/m005.png" alt="原书行内记号" width="192" height="79" style="width:2.304em;height:auto;vertical-align:-0.221em">）。任何 <img class="inline-scan" src="../../scans/p0171/i003.png" alt="原书行内记号" width="100" height="81" style="width:1.200em;height:auto;vertical-align:-0.204em"> 在正限 <img class="inline-scan" src="../../scans/p0171/i004.png" alt="原书行内记号" width="42" height="41" style="width:0.504em;height:auto;vertical-align:0.000em"> 之间的定积分

和 *b* 的积分，都可以用对数表示（参见[第 143 页](chapter-02.md#page-168)）。

[![原书公式](../scans/zh-reviewed/figures/0171-003-1.png)](../scans/zh-reviewed/figures/0171-003-1.png)

[![图 2.19](../scans/zh-reviewed/figures/0171-003-2.png)](../scans/zh-reviewed/figures/0171-003-2.png)

图 2.19　自然对数。

<a id="page-172"></a>

## 第 147 页

[原始扫描页](../../scans/p0172.png)

几何上，该积分表示双曲线 <img class="inline-scan" src="../../scans/p0172/i001.png" alt="原书行内记号" width="277" height="83" style="width:3.291em;height:auto;vertical-align:-0.202em"> 之下、纵坐标 <img class="inline-scan" src="../notation/p0172/m001.png" alt="原书行内记号" width="210" height="44" style="width:2.495em;height:auto;vertical-align:-0.029em"> 与 <img class="inline-scan" src="../notation/p0172/m002.png" alt="原书行内记号" width="227" height="65" style="width:2.697em;height:auto;vertical-align:-0.052em"> <img class="inline-scan" src="../../scans/p0172/i003.png" alt="原书行内记号" width="62" height="61" style="width:0.752em;height:auto;vertical-align:0.000em"> 之间的面积。对数加法公式

证明上述基本性质、从而为 <img class="inline-scan" src="../../scans/p0172/i004.png" alt="原书行内记号" width="182" height="85" style="width:2.162em;height:auto;vertical-align:-0.261em"> 的传统名称提供依据的定理，即加法公式。对任意正数 <img class="inline-scan" src="../notation/p0172/m003.png" alt="原书行内记号" width="44" height="42" style="width:0.561em;height:auto;vertical-align:-0.004em"> 和 <img class="inline-scan" src="../notation/p0172/m004.png" alt="原书行内记号" width="44" height="60" style="width:0.561em;height:auto;vertical-align:-0.233em">

[![原书公式，第 147 页](../scans/zh-display/p0172-b002-1.png)](../scans/zh-display/p0172-b002-1.png)

[![原书公式，第 147 页](../scans/zh-display/p0172-b002-2.png)](../scans/zh-display/p0172-b002-2.png)

[![原书公式，第 147 页](../scans/zh-display/p0172-b002-3.png)](../scans/zh-display/p0172-b002-3.png)

证明。我们将加法公式写成如下形式：或，此处我们特意选择了两个积分中不同的积分变量符号。两个积分相等将源于这样一个事实：对于适当的细分和中间点的选择，逼近和具有相同的值。首先假设 <img class="inline-scan" src="../notation/p0172/expr-02f75ea7671a24.png" alt="原书行内公式" width="226" height="71" style="width:2.685em;height:auto;vertical-align:-0.124em"> 则

[![原书公式，第 147 页](../scans/zh-display/p0172-b003-1.png)](../scans/zh-display/p0172-b003-1.png)

显然，

[![原书公式，第 147 页](../scans/zh-display/p0172-b003-3.png)](../scans/zh-display/p0172-b003-3.png)

其中 <img class="inline-scan" src="../notation/p0172/m005.png" alt="原书行内记号" width="612" height="80" style="width:7.271em;height:auto;vertical-align:-0.230em">、<img class="inline-scan" src="../notation/p0172/m006.png" alt="原书行内记号" width="244" height="61" style="width:2.899em;height:auto;vertical-align:-0.242em"> 表示区间 <img class="inline-scan" src="../notation/p0172/m007.png" alt="原书行内记号" width="172" height="78" style="width:2.044em;height:auto;vertical-align:-0.207em"> 分割中产生的点，<img class="inline-scan" src="../notation/p0172/m008.png" alt="原书行内记号" width="61" height="83" style="width:0.725em;height:auto;vertical-align:-0.266em"> 位于 第 i 格中。代入 <img class="inline-scan" src="../notation/p0172/m010.png" alt="原书行内记号" width="288" height="65" style="width:3.422em;height:auto;vertical-align:-0.266em"> 和 <img class="inline-scan" src="../notation/p0172/m011.png" alt="原书行内记号" width="296" height="84" style="width:3.517em;height:auto;vertical-align:-0.231em">，可知点 <img class="inline-scan" src="../notation/p0172/m012.png" alt="原书行内记号" width="333" height="60" style="width:3.956em;height:auto;vertical-align:-0.195em">、<img class="inline-scan" src="../notation/p0172/m013.png" alt="原书行内记号" width="73" height="62" style="width:0.867em;height:auto;vertical-align:-0.207em"> 对应于区间 <img class="inline-scan" src="../notation/p0172/m014.png" alt="原书行内记号" width="213" height="79" style="width:2.531em;height:auto;vertical-align:-0.195em"> 的一个划分，其中间点为 <img class="inline-scan" src="../notation/p0172/m015.png" alt="原书行内记号" width="318" height="84" style="width:3.778em;height:auto;vertical-align:-0.254em">，使得

[![原书图文，第 147 页](../../scans/p0172/b004.png)](../../scans/p0172/b004.png)

当 <img class="inline-scan" src="../notation/p0172/m016.png" alt="原书行内记号" width="42" height="42" style="width:0.499em;height:auto;vertical-align:-0.017em"> 趋于无穷时，我们得到积分之间的恒等式

对于情形 <img class="inline-scan" src="../notation/p0172/expr-b8a2b3123022a3.png" alt="原书行内公式" width="227" height="72" style="width:2.697em;height:auto;vertical-align:-0.099em">，当 <img class="inline-scan" src="../notation/p0172/m017.png" alt="原书行内记号" width="199" height="62" style="width:2.364em;height:auto;vertical-align:-0.004em"> 时，加法公式平凡地成立，因为 <img class="inline-scan" src="../notation/p0172/m018.png" alt="原书行内记号" width="361" height="86" style="width:4.289em;height:auto;vertical-align:-0.265em">。

为证明该定理对情形 <img class="inline-scan" src="../notation/p0172/expr-47727544b296dc.png" alt="原书行内公式" width="395" height="76" style="width:4.693em;height:auto;vertical-align:-0.146em"> 也成立，我们观察到此时

<a id="page-173"></a>

## 第 148 页

[原始扫描页](../../scans/p0173.png)

<img class="inline-scan" src="../notation/p0173/m001.png" alt="原书行内记号" width="293" height="85" style="width:3.610em;height:auto;vertical-align:-0.263em"> 因此

[![原书公式，第 148 页](../scans/zh-display/p0173-b001-1.png)](../scans/zh-display/p0173-b001-1.png)

这完成了加法公式的证明。

加法公式的证明也可以基于公式 <img class="inline-scan" src="../../scans/p0173/i001.png" alt="原书行内记号" width="90" height="71" style="width:1.113em;height:auto;vertical-align:-0.173em"> <img class="inline-scan" src="../../scans/p0173/i002.png" alt="原书行内记号" width="267" height="81" style="width:3.303em;height:auto;vertical-align:-0.334em">，该公式表明

[![原书公式，第 148 页](../scans/zh-display/p0173-b002-1.png)](../scans/zh-display/p0173-b002-1.png)

[![原书公式，第 148 页](../scans/zh-display/p0173-b002-2.png)](../scans/zh-display/p0173-b002-2.png)

因此，由于 <a class="formula-context" data-focus="0.07931,0.85755,0.23574,0.94494" href="../../scans/p0173/b002.png" aria-label="在原书图中定位此式">见原式</a>（参见 [第 64 页](chapter-01.md#page-89)），将加法公式应用于特殊情况 <img class="inline-scan" src="../../scans/p0173/i003.png" alt="原书行内记号" width="277" height="83" style="width:3.427em;height:auto;vertical-align:-0.223em"> 可得

[![原书公式，第 148 页](../scans/zh-display/p0173-b003-1.png)](../scans/zh-display/p0173-b003-1.png)

[![原书公式，第 148 页](../scans/zh-display/p0173-b003-2.png)](../scans/zh-display/p0173-b003-2.png)

或者更一般地，则

[![原书图文，第 148 页](../../scans/p0173/b004.png)](../../scans/p0173/b004.png)

对 <img class="inline-scan" src="../../scans/p0173/i004.png" alt="原书行内记号" width="40" height="42" style="width:0.495em;height:auto;vertical-align:0.049em"> 个因子的乘积反复应用加法公式，可得

[![原书图文，第 148 页](../../scans/p0173/b005.png)](../../scans/p0173/b005.png)

<a id="page-174"></a>

## 第 149 页

[原始扫描页](../../scans/p0174.png)

特别是，我们发现对于任意正整数 <img class="inline-scan" src="../../scans/p0174/i001.png" alt="原书行内记号" width="40" height="42" style="width:0.480em;height:auto;vertical-align:-0.012em">

[![原书公式，第 149 页](../scans/zh-display/p0174-b001-1.png)](../scans/zh-display/p0174-b001-1.png)

此恒等式对 <img class="inline-scan" src="../notation/p0174/m001.png" alt="原书行内记号" width="231" height="75" style="width:2.772em;height:auto;vertical-align:-0.184em"> 同样成立，因为 <img class="inline-scan" src="../notation/p0174/m002.png" alt="原书行内记号" width="255" height="77" style="width:3.060em;height:auto;vertical-align:-0.196em">，并可通过对 <img class="inline-scan" src="../../scans/p0174/i002.png" alt="原书行内记号" width="40" height="42" style="width:0.480em;height:auto;vertical-align:0.000em"> 的考察将其推广到负整数。

[![原书图文，第 149 页](../../scans/p0174/b002.png)](../../scans/p0174/b002.png)

对于任意有理数 <img class="inline-scan" src="../notation/p0174/m003.png" alt="原书行内记号" width="298" height="85" style="width:3.576em;height:auto;vertical-align:-0.244em"> 和任意正数 <img class="inline-scan" src="../notation/p0174/m004.png" alt="原书行内记号" width="43" height="45" style="width:0.516em;height:auto;vertical-align:-0.028em">，我们可以构造 <img class="inline-scan" src="../notation/p0174/m005.png" alt="原书行内记号" width="166" height="57" style="width:1.992em;height:auto;vertical-align:-0.028em"> <img class="inline-scan" src="../notation/p0174/m006.png" alt="原书行内记号" width="340" height="69" style="width:4.080em;height:auto;vertical-align:-0.053em">。于是我们有

[![原书图文，第 149 页](../../scans/p0174/b003.png)](../../scans/p0174/b003.png)

因此，恒等式

[![原书图文，第 149 页](../../scans/p0174/b004.png)](../../scans/p0174/b004.png)

对任意正实数 <img class="inline-scan" src="../../scans/p0174/i008.png" alt="原书行内记号" width="41" height="43" style="width:0.492em;height:auto;vertical-align:0.000em"> 和任意有理数 <img class="inline-scan" src="../../scans/p0174/i009.png" alt="原书行内记号" width="60" height="40" style="width:0.720em;height:auto;vertical-align:0.000em"> 均成立。

### 2.6 指数函数与幂 {#chapter-02-s6}

<img class="inline-scan" src="../../scans/p0174/i010.png" alt="原书行内记号" width="62" height="41" style="width:0.783em;height:auto;vertical-align:-0.038em"><img class="inline-scan" src="../../scans/p0174/i011.png" alt="原书行内记号" width="37" height="42" style="width:0.467em;height:auto;vertical-align:-0.038em"> 的数对数在 [第 79 页](chapter-01.md#page-104) 页上获得的常数 <img class="inline-scan" src="../../scans/p0174/i012.png" alt="原书行内记号" width="36" height="42" style="width:0.432em;height:auto;vertical-align:-0.012em">，作为 <img class="inline-scan" src="../../scans/p0174/i014.png" alt="原书行内记号" width="366" height="82" style="width:4.392em;height:auto;vertical-align:-0.204em"> 的极限，对函数 <img class="inline-scan" src="../../scans/p0174/i015.png" alt="原书行内记号" width="190" height="84" style="width:2.280em;height:auto;vertical-align:-0.264em"> 起着特殊的作用。事实上，数 <img class="inline-scan" src="../notation/p0174/m007.png" alt="原书行内记号" width="38" height="44" style="width:0.456em;height:auto;vertical-align:-0.004em"> 由 方程¹ 所刻画。

[![原书图文，第 149 页](../../scans/p0174/b006.png)](../../scans/p0174/b006.png)

对于证明，我们观察到函数 <img class="inline-scan" src="../../scans/p0174/i019.png" alt="原书行内记号" width="181" height="85" style="width:2.172em;height:auto;vertical-align:-0.276em"> 的连续性意味着

[![原书图文，第 149 页](../../scans/p0174/b007.png)](../../scans/p0174/b007.png)

现在，由积分学的中值定理

[![原书公式，第 149 页](../scans/zh-display/p0174-b008-1.png)](../scans/zh-display/p0174-b008-1.png)

这意味着，从几何上看，由双曲线 <img class="inline-scan" src="../notation/p0174/expr-a1091943fe33a6.png" alt="原书行内公式" width="236" height="67" style="width:3.218em;height:auto;vertical-align:-0.169em"> 以及直线 <img class="inline-scan" src="../notation/p0174/m009.png" alt="原书行内记号" width="416" height="65" style="width:5.673em;height:auto;vertical-align:-0.168em"> 和 <img class="inline-scan" src="../notation/p0174/m010.png" alt="原书行内记号" width="177" height="39" style="width:2.414em;height:auto;vertical-align:-0.032em"> 所围成的区域面积为 1（见图 <img class="inline-scan" src="../../scans/p0174/i021.png" alt="原书行内记号" width="162" height="63" style="width:2.209em;height:auto;vertical-align:-0.150em">）。

<a id="page-175"></a>

## 第 150 页

[原始扫描页](../../scans/p0175.png)

其中 <img class="inline-scan" src="../notation/p0175/expr-85d4c506eefd5b.png" alt="原书行内公式" width="41" height="74" style="width:0.478em;height:auto;vertical-align:-0.098em"> 是介于 <img class="inline-scan" src="../notation/p0175/expr-0a99d3c9cbab4d.png" alt="原书行内公式" width="27" height="62" style="width:0.315em;height:auto;vertical-align:0.007em"> 与 <img class="inline-scan" src="../notation/p0175/expr-aa60769ab02eb8.png" alt="原书行内公式" width="267" height="84" style="width:3.111em;height:auto;vertical-align:-0.226em"> 之间的某个数，它依赖于 <img class="inline-scan" src="../notation/p0175/m001.png" alt="原书行内记号" width="62" height="44" style="width:0.722em;height:auto;vertical-align:-0.016em"> 的选择。显然，<img class="inline-scan" src="../notation/p0175/m002.png" alt="原书行内记号" width="337" height="74" style="width:3.926em;height:auto;vertical-align:-0.133em">，因此

<a class="formula-context" data-focus="0.33844,0.25317,0.41048,0.69083" href="../../scans/p0175/b001.png" aria-label="查看完整原式">查看完整原式</a>

[![原书公式，第 150 页](../scans/zh-display/p0175-b001-2.png)](../scans/zh-display/p0175-b001-2.png)

<img class="inline-scan" src="../../scans/p0175/i001.png" alt="原书行内记号" width="60" height="62" style="width:0.750em;height:auto;vertical-align:0.000em"> 对数函数的反函数。指数函数。由关系式 <img class="inline-scan" src="../notation/p0175/m003.png" alt="原书行内记号" width="330" height="86" style="width:3.845em;height:auto;vertical-align:-0.272em"> 可知，对于任意有理数 <img class="inline-scan" src="../notation/p0175/m004.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.027em">

[![原书图文，第 150 页](../../scans/p0175/b002.png)](../../scans/p0175/b002.png)

这表明，每一个有理数 <img class="inline-scan" src="../../scans/p0175/i005.png" alt="原书行内记号" width="43" height="39" style="width:0.501em;height:auto;vertical-align:-0.012em"> 都是某个正数 <img class="inline-scan" src="../notation/p0175/m005.png" alt="原书行内记号" width="62" height="44" style="width:0.722em;height:auto;vertical-align:-0.027em"> 的 <img class="inline-scan" src="../../scans/p0175/i006.png" alt="原书行内记号" width="175" height="83" style="width:2.039em;height:auto;vertical-align:-0.280em"> 的值。由于 <img class="inline-scan" src="../notation/p0175/m006.png" alt="原书行内记号" width="175" height="86" style="width:2.039em;height:auto;vertical-align:-0.283em"> 是连续的，因此它在两个有理数值之间取任何中间值；这意味着它取所有实数值。由此可知，当 <img class="inline-scan" src="../../scans/p0175/i008.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em"> 取遍所有正数时，<img class="inline-scan" src="../../scans/p0175/i009.png" alt="原书行内记号" width="340" height="82" style="width:3.961em;height:auto;vertical-align:-0.256em"> 的值取遍所有实数 <img class="inline-scan" src="../notation/p0175/m007.png" alt="原书行内记号" width="61" height="58" style="width:0.711em;height:auto;vertical-align:-0.202em">。由于 <img class="inline-scan" src="../notation/p0175/m008.png" alt="原书行内记号" width="174" height="86" style="width:2.027em;height:auto;vertical-align:-0.295em"> 是单调递增的，因此对于任意实数 <img class="inline-scan" src="../../scans/p0175/i011.png" alt="原书行内记号" width="42" height="57" style="width:0.489em;height:auto;vertical-align:-0.186em">，存在且仅存在一个正数 <img class="inline-scan" src="../../scans/p0175/i012.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em">，使得 <img class="inline-scan" src="../notation/p0175/m009.png" alt="原书行内记号" width="359" height="86" style="width:4.183em;height:auto;vertical-align:-0.272em"> 成立。方程 <img class="inline-scan" src="../notation/p0175/m011.png" alt="原书行内记号" width="341" height="86" style="width:3.973em;height:auto;vertical-align:-0.283em"> 的解 <img class="inline-scan" src="../notation/p0175/m010.png" alt="原书行内记号" width="42" height="42" style="width:0.489em;height:auto;vertical-align:0.008em"> 由对数的逆函数给出，我们将该逆函数记为 <img class="inline-scan" src="../../scans/p0175/i017.png" alt="原书行内记号" width="337" height="79" style="width:3.926em;height:auto;vertical-align:-0.186em">。

[![图 2.20](../scans/zh-reviewed/figures/0175-003-1.png)](../scans/zh-reviewed/figures/0175-003-1.png)

因此，我们知道 <img class="inline-scan" src="../notation/p0175/m012.png" alt="原书行内记号" width="151" height="81" style="width:1.759em;height:auto;vertical-align:-0.214em">（图 <img class="inline-scan" src="../notation/p0175/m013.png" alt="原书行内记号" width="174" height="79" style="width:2.027em;height:auto;vertical-align:-0.214em">）对所有 <img class="inline-scan" src="../notation/p0175/m014.png" alt="原书行内记号" width="65" height="58" style="width:0.757em;height:auto;vertical-align:-0.203em"> 均有定义且为正，并且再次连续且单调递增（参见 [第 45 页](chapter-01.md#page-70)） 图 2.20。指数函数。

<a id="page-176"></a>

## 第 151 页

[原始扫描页](../../scans/p0176.png)

由于方程 <img class="inline-scan" src="../notation/p0176/expr-688b73dbfdc326.png" alt="原书行内公式" width="322" height="88" style="width:3.751em;height:auto;vertical-align:-0.307em"> 和 <img class="inline-scan" src="../notation/p0176/expr-9d6ced68ccfbc2.png" alt="原书行内公式" width="304" height="80" style="width:3.542em;height:auto;vertical-align:-0.202em"> 表示 <img class="inline-scan" src="../notation/p0176/m001.png" alt="原书行内记号" width="44" height="42" style="width:0.513em;height:auto;vertical-align:-0.015em"> 与 <img class="inline-scan" src="../notation/p0176/m002.png" alt="原书行内记号" width="63" height="59" style="width:0.734em;height:auto;vertical-align:-0.213em"> 之间的同一关系，我们可以写出方程 <img class="inline-scan" src="../notation/p0176/m003.png" alt="原书行内记号" width="438" height="96" style="width:5.103em;height:auto;vertical-align:-0.295em">，该方程对有理数 <img class="inline-scan" src="../../scans/p0176/i005.png" alt="原书行内记号" width="61" height="52" style="width:0.711em;height:auto;vertical-align:-0.140em"> 也成立，形式为

[![原书图文，第 151 页](../../scans/p0176/b002.png)](../../scans/p0176/b002.png)

我们看到：对任意有理数<img class="inline-scan" src="../../scans/p0176/i006.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:-0.012em">该值的<img class="inline-scan" src="../../scans/p0176/i007.png" alt="原书行内记号" width="155" height="79" style="width:1.806em;height:auto;vertical-align:-0.198em">是数的九次幂<img class="inline-scan" src="../notation/p0176/m004.png" alt="原书行内记号" width="58" height="44" style="width:0.676em;height:auto;vertical-align:-0.028em">对于有理数<img class="inline-scan" src="../../scans/p0176/i010.png" alt="原书行内记号" width="298" height="83" style="width:3.472em;height:auto;vertical-align:-0.221em">幂<img class="inline-scan" src="../../scans/p0176/i011.png" alt="原书行内记号" width="63" height="54" style="width:0.734em;height:auto;vertical-align:0.000em">直接定义为<img class="inline-scan" src="../../scans/p0176/i012.png" alt="原书行内记号" width="181" height="84" style="width:2.109em;height:auto;vertical-align:-0.035em">对于无理数<img class="inline-scan" src="../../scans/p0176/i013.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:-0.023em">表达式<img class="inline-scan" src="../../scans/p0176/i014.png" alt="原书行内记号" width="62" height="55" style="width:0.722em;height:auto;vertical-align:-0.023em">最自然地由表示来定义<img class="inline-scan" src="../notation/p0176/m005.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.016em">作为有理数序列的极限<img class="inline-scan" src="../notation/p0176/m006.png" alt="原书行内记号" width="79" height="59" style="width:0.920em;height:auto;vertical-align:-0.226em">并将<img class="inline-scan" src="../notation/p0176/m007.png" alt="原书行内记号" width="497" height="82" style="width:5.790em;height:auto;vertical-align:-0.225em">因为<img class="inline-scan" src="../notation/p0176/m008.png" alt="原书行内记号" width="414" height="82" style="width:4.823em;height:auto;vertical-align:-0.237em">并且由于该函数<img class="inline-scan" src="../notation/p0176/m009.png" alt="原书行内记号" width="153" height="80" style="width:1.783em;height:auto;vertical-align:-0.213em">

<a class="formula-context" data-focus="0.18344,0.31586,0.24988,1.00000" href="../../scans/p0176/b003.png" aria-label="查看完整原式">查看完整原式</a>

若连续依赖于 <img class="inline-scan" src="../../scans/p0176/i017.png" alt="原书行内记号" width="60" height="57" style="width:0.699em;height:auto;vertical-align:-0.175em">，则可断定 <img class="inline-scan" src="../../scans/p0176/i018.png" alt="原书行内记号" width="96" height="55" style="width:1.118em;height:auto;vertical-align:-0.012em"> 的极限存在，且其值为 <img class="inline-scan" src="../../scans/p0176/i019.png" alt="原书行内记号" width="156" height="79" style="width:1.817em;height:auto;vertical-align:-0.198em">，这一结论不依赖于用于逼近 <img class="inline-scan" src="../../scans/p0176/i020.png" alt="原书行内记号" width="59" height="40" style="width:0.687em;height:auto;vertical-align:-0.012em"> 的特定序列。这证明了方程 <img class="inline-scan" src="../../scans/p0176/i021.png" alt="原书行内记号" width="347" height="78" style="width:4.043em;height:auto;vertical-align:-0.210em"> 对无理数 <img class="inline-scan" src="../../scans/p0176/i022.png" alt="原书行内记号" width="41" height="38" style="width:0.478em;height:auto;vertical-align:-0.012em"> 也成立。对于所有实数 <img class="inline-scan" src="../../scans/p0176/i023.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:-0.012em">，我们现在可以

用 <img class="inline-scan" src="../notation/p0176/m010.png" alt="原书行内记号" width="63" height="56" style="width:0.734em;height:auto;vertical-align:-0.051em"> 代替 <img class="inline-scan" src="../notation/p0176/m011.png" alt="原书行内记号" width="176" height="81" style="width:2.050em;height:auto;vertical-align:-0.238em">。我们称 <img class="inline-scan" src="../notation/p0176/m012.png" alt="原书行内记号" width="67" height="59" style="width:0.781em;height:auto;vertical-align:-0.051em"> 为指数函数。该函数对所有 <img class="inline-scan" src="../../scans/p0176/i024.png" alt="原书行内记号" width="61" height="54" style="width:0.711em;height:auto;vertical-align:-0.151em"> 均有定义且连续，并且是增函数，同时为正。

处处成立。

由于方程<img class="inline-scan" src="../notation/p0176/m013.png" alt="原书行内记号" width="340" height="85" style="width:3.961em;height:auto;vertical-align:-0.284em">且<img class="inline-scan" src="../notation/p0176/m014.png" alt="原书行内记号" width="235" height="56" style="width:2.738em;height:auto;vertical-align:-0.028em">二者是表达数字间同一关系的两种方法。<img class="inline-scan" src="../notation/p0176/m015.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:0.007em">且<img class="inline-scan" src="../notation/p0176/m016.png" alt="原书行内记号" width="63" height="60" style="width:0.734em;height:auto;vertical-align:-0.203em">我们看到，<img class="inline-scan" src="../notation/p0176/m017.png" alt="原书行内记号" width="194" height="87" style="width:2.260em;height:auto;vertical-align:-0.284em">“自然对数”的<img class="inline-scan" src="../../scans/p0176/i027.png" alt="原书行内记号" width="42" height="38" style="width:0.489em;height:auto;vertical-align:0.012em">（此处由积分定义）代表以底数为<img class="inline-scan" src="../../scans/p0176/i028.png" alt="原书行内记号" width="56" height="53" style="width:0.652em;height:auto;vertical-align:-0.163em">正如该术语在初等数学中所用那样；也就是说，<img class="inline-scan" src="../../scans/p0176/i029.png" alt="原书行内记号" width="171" height="84" style="width:1.992em;height:auto;vertical-align:-0.280em">是那个幂的指数<img class="inline-scan" src="../../scans/p0176/i030.png" alt="原书行内记号" width="35" height="42" style="width:0.408em;height:auto;vertical-align:-0.012em">等于<img class="inline-scan" src="../notation/p0176/m018.png" alt="原书行内记号" width="45" height="41" style="width:0.524em;height:auto;vertical-align:0.007em">或

[![原书公式，第 151 页](../scans/zh-display/p0176-b006-1.png)](../scans/zh-display/p0176-b006-1.png)

我们可以 写作¹ log x = log<sub>e</sub> x 同样地，<img class="inline-scan" src="../notation/p0176/m020.png" alt="原书行内记号" width="236" height="57" style="width:2.750em;height:auto;vertical-align:-0.050em"> 是那个对数为 <img class="inline-scan" src="../notation/p0176/m021.png" alt="原书行内记号" width="62" height="60" style="width:0.722em;height:auto;vertical-align:-0.202em"> 的数，或者

[![原书图文，第 151 页](../../scans/p0176/b007.png)](../../scans/p0176/b007.png)

从微积分的观点来看，首先将自然对数作为简单函数 <img class="inline-scan" src="../notation/p0176/m022.png" alt="原书行内记号" width="297" height="84" style="width:3.460em;height:auto;vertical-align:-0.214em"> 的积分来引入（正如此处所做），然后通过取对数函数的逆来定义 <img class="inline-scan" src="../notation/p0176/m023.png" alt="原书行内记号" width="38" height="44" style="width:0.443em;height:auto;vertical-align:-0.027em"> 的幂，这确实更为简便。如此，函数 <img class="inline-scan" src="../notation/p0176/m024.png" alt="原书行内记号" width="175" height="85" style="width:2.039em;height:auto;vertical-align:-0.296em"> 和 <img class="inline-scan" src="../notation/p0176/m025.png" alt="原书行内记号" width="69" height="59" style="width:0.804em;height:auto;vertical-align:-0.040em"> 的连续性与单调性便成为一般定理的直接推论，无需进行特殊的论证。

<img class="inline-scan" src="../../scans/p0176/i047.png" alt="原书行内记号" width="20" height="30" style="width:0.273em;height:auto;vertical-align:0.259em">读者或许会觉得，“自然对数”这一名称本应专指底数为 e 的对数。然而，从历史上看第一由内皮尔发表的常用对数表<img class="inline-scan" src="../../scans/p0176/i049.png" alt="原书行内记号" width="134" height="55" style="width:1.827em;height:auto;vertical-align:-0.014em">实质上为底数给出了对数<img class="inline-scan" src="../../scans/p0176/i050.png" alt="原书行内记号" width="53" height="36" style="width:0.723em;height:auto;vertical-align:0.027em">以底为底的对数随后由布里格斯引入，因为它们在计算方面具有明显的优势。

<a id="page-177"></a>

## 第 152 页

[原始扫描页](../../scans/p0177.png)

<img class="inline-scan" src="../../scans/p0177/i001.png" alt="原书行内记号" width="58" height="43" style="width:0.718em;height:auto;vertical-align:-0.037em"> 指数函数作为幂的极限

最初，我们将数 <img class="inline-scan" src="../../scans/p0177/i002.png" alt="原书行内记号" width="36" height="42" style="width:0.432em;height:auto;vertical-align:-0.012em"> 作为极限获得

[![原书公式，第 152 页](../scans/zh-display/p0177-b002-1.png)](../scans/zh-display/p0177-b002-1.png)

[![原书公式，第 152 页](../scans/zh-display/p0177-b002-2.png)](../scans/zh-display/p0177-b002-2.png)

一个更一般的公式表示 <img class="inline-scan" src="../notation/p0177/m001.png" alt="原书行内记号" width="68" height="61" style="width:0.816em;height:auto;vertical-align:-0.029em"> 为任意 <img class="inline-scan" src="../notation/p0177/m002.png" alt="原书行内记号" width="44" height="43" style="width:0.528em;height:auto;vertical-align:-0.005em"> 的极限。对于证明来说，只需证明该序列

[![原书图文，第 152 页](../../scans/p0177/b003.png)](../../scans/p0177/b003.png)

具有极限 <img class="inline-scan" src="../../scans/p0177/i003.png" alt="原书行内记号" width="60" height="44" style="width:0.720em;height:auto;vertical-align:-0.024em">；此时，该值序列

[![原书公式，第 152 页](../scans/zh-display/p0177-b004-1.png)](../scans/zh-display/p0177-b004-1.png)

[![原书公式，第 152 页](../scans/zh-display/p0177-b004-2.png)](../scans/zh-display/p0177-b004-2.png)

必须趋于 <img class="inline-scan" src="../notation/p0177/m003.png" alt="原书行内记号" width="69" height="61" style="width:0.828em;height:auto;vertical-align:-0.040em">，因为指数函数是连续的。现在，由积分学的中值定理，我们有

[![原书公式，第 152 页](../scans/zh-display/p0177-b005-1.png)](../scans/zh-display/p0177-b005-1.png)

<a class="formula-context" data-focus="0.71764,0.59557,0.78960,0.92684" href="../../scans/p0177/b005.png" aria-label="查看完整原式">查看完整原式</a>

其中 ξₙ 是介于 1 与 1 + x/n 之间的某个数。显然，当 n 趋于 ∞ 时，ξₙ 趋于 1，因此确有 lim<sub>n→∞</sub> sₙ = x。

d. 正数任意次幂的定义

现在可以用指数函数和对数函数来表示任意正数的任意次幂。<sup>1</sup>我们已经知道，对于有理数 α 和任意正数 <img class="inline-scan" src="../notation/p0177/m008.png" alt="原书行内记号" width="44" height="42" style="width:0.528em;height:auto;vertical-align:-0.005em">，有关系式

[![原书公式，第 152 页](../scans/zh-display/p0177-b006-1.png)](../scans/zh-display/p0177-b006-1.png)

成立。我们将此方程写成如下形式

[![原书图文，第 152 页](../../scans/p0177/b007.png)](../../scans/p0177/b007.png)

<img class="inline-scan" src="../../scans/p0177/i006.png" alt="原书行内记号" width="24" height="31" style="width:0.327em;height:auto;vertical-align:0.300em"> 这避免了通过从有理指数取极限来给出这些过程的更笨拙的“初等”定义和论证，正如 [第 86 页](chapter-01.md#page-111)。 页所述。

<a id="page-178"></a>

## 第 153 页

[原始扫描页](../../scans/p0178.png)

对于无理数 a，我们再次将 a 表示为有理数序列的极限 <img class="inline-scan" src="../notation/p0178/m001.png" alt="原书行内记号" width="78" height="60" style="width:0.900em;height:auto;vertical-align:-0.234em">，并定义

[![原书公式，第 153 页](../scans/zh-display/p0178-b001-1.png)](../scans/zh-display/p0178-b001-1.png)

指数函数的连续性再次表明该极限存在，且其值为 <img class="inline-scan" src="../notation/p0178/m002.png" alt="原书行内记号" width="226" height="86" style="width:2.608em;height:auto;vertical-align:-0.224em">，因为

[![原书图文，第 153 页](../../scans/p0178/b002.png)](../../scans/p0178/b002.png)

因此，方程

[![原书公式，第 153 页](../scans/zh-display/p0178-b003-1.png)](../scans/zh-display/p0178-b003-1.png)

对任意 a 及任意正数 <img class="inline-scan" src="../notation/p0178/expr-01cf5cc2edfd3e.png" alt="原书行内公式" width="61" height="46" style="width:0.704em;height:auto;vertical-align:-0.039em">，该式普遍成立。若将 <img class="inline-scan" src="../notation/p0178/expr-dd8653a9eea968.png" alt="原书行内公式" width="349" height="88" style="width:4.027em;height:auto;vertical-align:-0.293em"> 代入，或等价地，将 <img class="inline-scan" src="../../scans/p0178/i004.png" alt="原书行内记号" width="234" height="65" style="width:2.700em;height:auto;vertical-align:-0.012em"> 代入，则可推得。

[![原书图文，第 153 页](../../scans/p0178/b004.png)](../../scans/p0178/b004.png)

并且更一般地，对于任意正 <img class="inline-scan" src="../../scans/p0178/i005.png" alt="原书行内记号" width="42" height="39" style="width:0.485em;height:auto;vertical-align:0.035em">

[![原书图文，第 153 页](../../scans/p0178/b005.png)](../../scans/p0178/b005.png)

另一个在处理幂运算时易于在完全一般意义上建立的规则是乘法法则。

[![原书公式，第 153 页](../scans/zh-display/p0178-b006-1.png)](../scans/zh-display/p0178-b006-1.png)

其中 <img class="inline-scan" src="../notation/p0178/expr-2faeb90b7dc647.png" alt="原书行内公式" width="45" height="42" style="width:0.519em;height:auto;vertical-align:0.008em"> 为正数，<img class="inline-scan" src="../notation/p0178/expr-575cc7a1d1a0a1.png" alt="原书行内公式" width="47" height="84" style="width:0.542em;height:auto;vertical-align:-0.246em"> 为任意数。只需证明两边取对数后所得的相应公式：

现在，根据已建立的规则 (19)、(26) 和 (28)，可以得出

[![原书公式，第 153 页](../scans/zh-display/p0178-b007-1.png)](../scans/zh-display/p0178-b007-1.png)

[![原书公式，第 153 页](../scans/zh-display/p0178-b007-2.png)](../scans/zh-display/p0178-b007-2.png)

<a class="formula-context" data-focus="0.24874,0.70820,0.26784,0.80848" href="../../scans/p0178/b007.png" aria-label="在原书图中定位此式">见原式</a> 在 <a class="formula-context" data-focus="0.31037,0.70820,0.55568,0.80848" href="../../scans/p0178/b007.png" aria-label="在原书图中定位此式">见原式</a>（在 <a class="formula-context" data-focus="0.61235,0.70820,0.75412,0.80848" href="../../scans/p0178/b007.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../../scans/p0178/i006.png" alt="原书行内记号" width="58" height="43" style="width:0.676em;height:auto;vertical-align:-0.035em"> 任意底数的对数，很容易用自然对数表示底为 <img class="inline-scan" src="../../scans/p0178/i007.png" alt="原书行内记号" width="37" height="42" style="width:0.427em;height:auto;vertical-align:0.012em"> 的对数。）如果对于正数 <img class="inline-scan" src="../notation/p0178/m003.png" alt="原书行内记号" width="44" height="44" style="width:0.508em;height:auto;vertical-align:-0.028em">，方程 <img class="inline-scan" src="../notation/p0178/m004.png" alt="原书行内记号" width="240" height="61" style="width:2.769em;height:auto;vertical-align:-0.028em"> 成立，则我们记

[![原书公式，第 153 页](../scans/zh-display/p0178-b008-1.png)](../scans/zh-display/p0178-b008-1.png)

[![原书公式，第 153 页](../scans/zh-display/p0178-b008-2.png)](../scans/zh-display/p0178-b008-2.png)

现在 aʸ = e<sup>y log a</sup> 因此 <img class="inline-scan" src="../notation/p0178/m006.png" alt="原书行内记号" width="374" height="74" style="width:4.315em;height:auto;vertical-align:-0.050em"> 或 <img class="inline-scan" src="../notation/p0178/m007.png" alt="原书行内记号" width="550" height="88" style="width:6.346em;height:auto;vertical-align:-0.304em">。由此可得

<a id="page-179"></a>

## 第 154 页

[原始扫描页](../../scans/p0179.png)

其中 <img class="inline-scan" src="../notation/p0179/m001.png" alt="原书行内记号" width="176" height="86" style="width:2.071em;height:auto;vertical-align:-0.287em"> 是以 <img class="inline-scan" src="../../scans/p0179/i002.png" alt="原书行内记号" width="56" height="42" style="width:0.659em;height:auto;vertical-align:-0.012em"> 为底的自然对数。特别地，以 <img class="inline-scan" src="../../scans/p0179/i003.png" alt="原书行内记号" width="73" height="61" style="width:0.859em;height:auto;vertical-align:0.000em"> 为底的常用对数由下式给出：

[![原书图文，第 154 页](../../scans/p0179/b001.png)](../../scans/p0179/b001.png)

由于以任意底数 <img class="inline-scan" src="../../scans/p0179/i004.png" alt="原书行内记号" width="41" height="41" style="width:0.482em;height:auto;vertical-align:-0.012em"> 的对数与自然对数成比例，因此它们满足相同的加法定理：

[![原书图文，第 154 页](../../scans/p0179/b002.png)](../../scans/p0179/b002.png)

### 2.7 x 的任意次幂的积分 {#chapter-02-s7}

在第 <img class="inline-scan" src="../../scans/p0179/i005.png" alt="原书行内记号" width="103" height="62" style="width:1.212em;height:auto;vertical-align:-0.035em"> 节中，我们得到了公式

[![原书图文，第 154 页](../../scans/p0179/b003.png)](../../scans/p0179/b003.png)

对于任意有理数 <img class="inline-scan" src="../../scans/p0179/i006.png" alt="原书行内记号" width="308" height="69" style="width:3.624em;height:auto;vertical-align:-0.106em">（情形 <img class="inline-scan" src="../../scans/p0179/i007.png" alt="原书行内记号" width="281" height="59" style="width:3.306em;height:auto;vertical-align:0.012em"> 已表明会导出对数）。当 <img class="inline-scan" src="../../scans/p0179/i008.png" alt="原书行内记号" width="40" height="38" style="width:0.471em;height:auto;vertical-align:-0.012em"> 为无理数时，要计算该积分，只需讨论不定积分。

[![原书图文，第 154 页](../../scans/p0179/b004.png)](../../scans/p0179/b004.png)

由此，所有上限为 <img class="inline-scan" src="../notation/p0179/m002.png" alt="原书行内记号" width="42" height="43" style="width:0.494em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0179/m003.png" alt="原书行内记号" width="41" height="65" style="width:0.482em;height:auto;vertical-align:-0.016em"> 的正定积分均可……

已获。假设 <img class="inline-scan" src="../notation/p0179/expr-d8e9488444cec2.png" alt="原书行内公式" width="199" height="71" style="width:2.341em;height:auto;vertical-align:-0.121em">（情形 <img class="inline-scan" src="../notation/p0179/expr-afee75e18d5fa7.png" alt="原书行内公式" width="200" height="71" style="width:2.353em;height:auto;vertical-align:-0.121em"> 可在交换极限后以同样方式处理）。此时由 <img class="inline-scan" src="../../scans/p0179/i010.png" alt="原书行内记号" width="134" height="80" style="width:1.576em;height:auto;vertical-align:-0.224em"> 得

[![原书图文，第 154 页](../../scans/p0179/b006.png)](../../scans/p0179/b006.png)

在积分区间内，<img class="inline-scan" src="../notation/p0179/m004.png" alt="原书行内记号" width="341" height="86" style="width:4.012em;height:auto;vertical-align:-0.310em"> 对应于 <img class="inline-scan" src="../notation/p0179/m005.png" alt="原书行内记号" width="41" height="44" style="width:0.482em;height:auto;vertical-align:-0.039em">。设 <img class="inline-scan" src="../notation/p0179/m006.png" alt="原书行内记号" width="47" height="83" style="width:0.553em;height:auto;vertical-align:-0.227em"> 与 <img class="inline-scan" src="../notation/p0179/m007.png" alt="原书行内记号" width="44" height="61" style="width:0.518em;height:auto;vertical-align:-0.239em"> 为任意两个不等于 <img class="inline-scan" src="../../scans/p0179/i013.png" alt="原书行内记号" width="104" height="60" style="width:1.224em;height:auto;vertical-align:0.000em"> 的有理数，使得

[![原书图文，第 154 页](../../scans/p0179/b007.png)](../../scans/p0179/b007.png)

因此，也有

[![原书图文，第 154 页](../../scans/p0179/b008.png)](../../scans/p0179/b008.png)

由于指数函数是增函数，由此可推得

[![原书图文，第 154 页](../../scans/p0179/b009.png)](../../scans/p0179/b009.png)

即，

[![原书图文，第 154 页](../../scans/p0179/b010.png)](../../scans/p0179/b010.png)

于是我们有

[![原书图文，第 154 页](../../scans/p0179/b011.png)](../../scans/p0179/b011.png)

<a id="page-180"></a>

## 第 155 页

[原始扫描页](../../scans/p0180.png)

前面已经求过 <i>u</i><sup>β</sup> 和 <i>u</i><sup>γ</sup> 的积分，因而有

[![φ(x) 的下界和上界分别由指数 β 和 γ 给出。](../scans/zh-reviewed/d180-1.png)](../scans/zh-reviewed/d180-1.png)

现在让有理数 β 和 γ 都趋于 α，取极限便得到

[![φ(x) 等于 (x 的 α+1 次幂减 1) 除以 α+1。](../scans/zh-reviewed/d180-2.png)](../scans/zh-reviewed/d180-2.png)

这是因为指数函数连续，<i>x</i><sup>β+1</sup> = <i>e</i><sup>(β+1) log <i>x</i></sup> 和 <i>x</i><sup>γ+1</sup> = <i>e</i><sup>(γ+1) log <i>x</i></sup> 都趋于 <i>e</i><sup>(α+1) log <i>x</i></sup> = <i>x</i><sup>α+1</sup>。当 <i>x</i> 在 0 与 1 之间时，也有同一结果。因此，一般地，对正数 <i>a</i>、<i>b</i> 有

[![从 a 到 b 对 u 的 α 次幂积分，结果是 φ(b) − φ(a)。](../scans/zh-reviewed/d180-3.png)](../scans/zh-reviewed/d180-3.png)

正如 α 是有理数时那样。

当 α 是正整数时，即使积分限 <i>a</i> 或 <i>b</i> 为零或为负数，公式仍然成立。这个公式很容易直接推广到这些情形。

### 2.8 导数 {#chapter-02-s8}

导数的概念和积分的概念一样，有直接的直观来源，并不难理解。然而，它向我们展示了极其丰富的数学事实和思想。读者在学习中会逐渐体会到，本书将要介绍的方法有着怎样广泛而重要的应用，又有着怎样的力量。

导数概念的第一个启示来自这样一个直观图景：光滑曲线 <i>y</i> = <i>f</i>(<i>x</i>) 在坐标为 <i>x</i>、<i>y</i> 的点 <i>P</i> 处有一条切线。切线的方向可以用它与 <i>x</i> 轴正向所成的角 α 来刻画。可是，如何从函数 <i>f</i>(<i>x</i>) 的解析表达式求出这个角呢？仅知道 <i>P</i> 点的 <i>x</i>、<i>y</i> 值，还不足以确定 α，因为除了切线以外，还有无穷多条不同的直线也通过 <i>P</i>。另一方面，为了确定 α，也无须知道函数 <i>f</i>(<i>x</i>) 的整体性态。只要知道它在 <i>P</i> 点任意一个邻域内的性态，就应当足以确定方向角 α，无论这个邻域取得多么小。这提示我们用极限过程来定义曲线 <i>y</i> = <i>f</i>(<i>x</i>) 的切线方向。下面就来给出这个定义。

<a id="page-181"></a>

## 第 156 页

[原始扫描页](../../scans/p0181.png)

早在十六世纪，几何、力学和光学中的最优化问题，也就是求极大值和极小值的问题，就已促使数学家研究如何计算切线的方向，即如何“求导”。（见[第 3.6 节](chapter-03.md#chapter-03-s7)。）

另一个引出求导的极重要的问题，是如何赋予任意非匀速运动中的直观速度概念以精确的数学意义（见[第 162 页](chapter-02.md#page-187)）。

我们先从曲线的切线谈起，用极限过程给出它的解析描述。

#### a. 导数与切线

**几何定义。** 根据直观，可以用下面的几何极限过程来定义曲线 <i>y</i> = <i>f</i>(<i>x</i>) 在其上一点 <i>P</i> 处的切线（图 2.21）。

[![图 2.21　割线和切线](../scans/zh-edited/181-secant-tangent.png)](../scans/zh-edited/181-secant-tangent.png)

图 2.21　割线和切线。

在曲线上 <i>P</i> 的附近再取一点 <i>P</i>₁。过 <i>P</i> 和 <i>P</i>₁ 作直线，得到曲线的一条割线。现在让 <i>P</i>₁ 沿曲线趋向 <i>P</i>，我们预期割线将趋于某一极限位置，并且无论 <i>P</i>₁ 从哪一侧趋近 <i>P</i>，这个位置都相同。**割线的这个极限位置就是切线。** 断言割线有这样一个极限位置，等价于假定曲线在该点有一条确定的切线，或者说曲线

<a id="page-182"></a>

## 第 157 页

[原始扫描页](../../scans/p0182.png)

在点 <i>P</i> 处具有确定的方向。这里用了“假设”一词，因为我们的确作了一个假设。即使是表示简单函数的曲线，也并非在每一点都有切线。例如，若曲线在点 <i>P</i> 处有棱角或尖角，该处就没有唯一确定的方向。曲线 <i>y</i> = |<i>x</i>| 在 (0, 0) 处就是如此（见[第 166 页](chapter-02.md#page-191)的讨论）。

[![图 2.22　割线 PP₁ 的倾角与横、纵坐标的增量](../scans/zh-reviewed/d182-1.png)](../scans/zh-reviewed/d182-1.png)

*图 2.22*

既然曲线是用函数 <i>y</i> = <i>f</i>(<i>x</i>) 来表示的，就必须用 <i>f</i>(<i>x</i>) 把这个几何极限过程表述为解析形式。这个解析的极限过程称为对 <i>f</i>(<i>x</i>) **求导**。

我们约定，一条直线与 <i>x</i> 轴的夹角，等于把 <i>x</i> 轴的正半轴沿正向（即逆时针方向¹）旋转到第一次与这条直线平行时所转过的角。因此，它是区间 0 ≤ α < π 中的一个角。设 α₁ 是割线 <i>PP</i>₁ 与 <i>x</i> 轴正向的夹角（见图 2.22），α 是切线与 <i>x</i> 轴正向的夹角。于是

[![当 P₁ 趋于 P 时，α₁ 的极限等于 α。](../scans/zh-reviewed/d182-2.png)](../scans/zh-reviewed/d182-2.png)

¹ 按这个方向旋转 π/2，<i>x</i> 轴的正半轴便和 <i>y</i> 轴的正半轴重合。

<a id="page-183"></a>

## 第 158 页

[原始扫描页](../../scans/p0183.png)

其中各符号的意义是清楚的。设点 <i>P</i>、<i>P</i>₁ 的坐标分别为 (<i>x</i>, <i>y</i>) 和 (<i>x</i>₁, <i>y</i>₁)，马上就有¹

[![割线倾角的正切与差商](../scans/zh-edited/183-secant-slope.png)](../scans/zh-edited/183-secant-slope.png)

因此，如果先不考虑切线竖直、即 α = π/2 的情形，上述极限过程就由下式表示。

[![割线斜率的极限](../scans/zh-edited/183-slope-limit.png)](../scans/zh-edited/183-slope-limit.png)

**记号。** 我们把表达式

[![差商的三种写法](../scans/zh-edited/183-difference-quotient.png)](../scans/zh-edited/183-difference-quotient.png)

称为函数 <i>y</i> = <i>f</i>(<i>x</i>) 的**差商**。符号 Δ<i>y</i> 和 Δ<i>x</i> 分别表示函数 <i>y</i> = <i>f</i>(<i>x</i>) 和自变量 <i>x</i> 的增量。这里的 Δ 和[第 124 页](chapter-02.md#page-149)一样，是“差”的简写，并非一个因子。于是，α 的正切，也就是曲线的“斜率”²，等于 <i>x</i>₁ 趋于 <i>x</i> 时函数差商所趋向的极限。

我们把差商的这个极限称为函数 <i>y</i> = <i>f</i>(<i>x</i>) 在点 <i>x</i> 处的**导数**³。一般用拉格朗日记号 <i>y</i>′ = <i>f</i>′(<i>x</i>) 表示导数，也可以像莱布尼茨那样，写作⁴ <i>dy</i>/<i>dx</i>、<i>df</i>(<i>x</i>)/<i>dx</i> 或 (<i>d</i>/<i>dx</i>)<i>f</i>(<i>x</i>)。[第 171 页](chapter-02.md#page-196)将较详细地讨论莱布尼茨记号的意义。这里先指出，<i>f</i>′(<i>x</i>) 这个记号表明**导数本身也是 <i>x</i> 的函数**：在所考虑的区间上，每一个 <i>x</i> 都对应于 <i>f</i>′(<i>x</i>) 的一个值。“导函数”和“导曲线”这些说法有时也用来强调这一点。导数的定义可以写成几种不同的形式：

[![以自变量趋近或增量趋零表示导数的定义](../scans/zh-edited/183-derivative.png)](../scans/zh-edited/183-derivative.png)

¹ 为使这个等式有意义，必须假定 <i>x</i> 和 <i>x</i>₁ 都属于 <i>f</i> 的定义域。在以后导出极限过程的各个步骤中，我们也常默认相应的假定成立。

² 有时也使用“梯度”或“方向系数”这样的名称。

³ 较早的教科书也称它为“微分系数”。

⁴ 还有柯西的记号 <i>Df</i>(<i>x</i>) 和牛顿的记号 ẏ。

<a id="page-184"></a>

## 第 159 页

[原始扫描页](../../scans/p0184.png)

其中在第二个表达式中 <img class="inline-scan" src="../notation/p0184/expr-2993c7359ab313.png" alt="原书行内公式" width="70" height="63" style="width:0.816em;height:auto;vertical-align:-0.238em"> 被替换为 <img class="inline-scan" src="../notation/p0184/expr-86d12c4684c115.png" alt="原书行内公式" width="229" height="77" style="width:2.668em;height:auto;vertical-align:-0.179em">，或者在莱布尼茨记号中，

[![原书图文，第 159 页](../../scans/p0184/b002.png)](../../scans/p0184/b002.png)

如果 <img class="inline-scan" src="../notation/p0184/m001.png" alt="原书行内记号" width="59" height="80" style="width:0.687em;height:auto;vertical-align:-0.191em"> 在点 <img class="inline-scan" src="../notation/p0184/m002.png" alt="原书行内记号" width="62" height="57" style="width:0.722em;height:auto;vertical-align:-0.168em"> 的邻域内有定义，那么商

<img class="inline-scan" src="../notation/p0184/expr-cc1350211babf5.png" alt="原书行内公式" width="695" height="89" style="width:8.097em;height:auto;vertical-align:-0.272em"> 被定义为 <img class="inline-scan" src="../notation/p0184/expr-7712602e4c4921.png" alt="原书行内公式" width="42" height="64" style="width:0.489em;height:auto;vertical-align:-0.027em"> 的函数，对于所有满足 <img class="inline-scan" src="../notation/p0184/expr-8347088700cebf.png" alt="原书行内公式" width="76" height="79" style="width:0.885em;height:auto;vertical-align:-0.190em"> 足够小以保证 <img class="inline-scan" src="../notation/p0184/expr-044d63274ba907.png" alt="原书行内公式" width="211" height="72" style="width:2.458em;height:auto;vertical-align:-0.120em"> 落在所考虑区间内的 <img class="inline-scan" src="../notation/p0184/expr-8e0305b7c06e60.png" alt="原书行内公式" width="210" height="73" style="width:2.447em;height:auto;vertical-align:-0.155em"> 值。<img class="inline-scan" src="../../scans/p0184/i005.png" alt="原书行内记号" width="179" height="89" style="width:2.085em;height:auto;vertical-align:-0.303em"> 作为极限的定义要求

<a class="formula-context" data-focus="0.00914,0.13139,0.38784,0.39823" href="../../scans/p0184/b004.png" aria-label="在原书图中定位此式">见原式</a>任意小，对所有<img class="inline-scan" src="../notation/p0184/expr-811b1b79baab50.png" alt="原书行内公式" width="211" height="73" style="width:2.458em;height:auto;vertical-align:-0.202em">（正或负）的<img class="inline-scan" src="../notation/p0184/m004.png" alt="原书行内记号" width="77" height="80" style="width:0.897em;height:auto;vertical-align:-0.203em">足够小。

导数的解析计算。导数的直观概念与一般解析概念简单明了。而实际执行此类极限运算的过程则不那么显而易见。

仅凭将 <img class="inline-scan" src="../notation/p0184/m005.png" alt="原书行内记号" width="237" height="59" style="width:2.761em;height:auto;vertical-align:-0.202em"> 代入差商表达式中，就无法求出导数，因为此时分子与分母都将等于零，从而导致无意义的表达式 <img class="inline-scan" src="../../scans/p0184/i006.png" alt="原书行内记号" width="126" height="83" style="width:1.468em;height:auto;vertical-align:-0.221em">。因此，每种情况下的极限过渡都依赖于某些预备步骤（差商的变换）。

[![原书公式，第 159 页](../scans/zh-display/p0184-b006-1.png)](../scans/zh-display/p0184-b006-1.png)

例如，取函数 f(x) = x²，就得到上式。函数 <img class="inline-scan" src="../../scans/p0184/i007.png" alt="原书行内记号" width="235" height="73" style="width:2.738em;height:auto;vertical-align:-0.233em"> 的定义域与下述函数的定义域并不完全相同。

<img class="inline-scan" src="../notation/p0184/expr-f1edc6a906db52.png" alt="原书行内公式" width="688" height="84" style="width:11.794em;height:auto;vertical-align:-0.333em">函数 <a class="formula-context" data-focus="0.49995,0.10556,0.59580,0.45732" href="../../scans/p0184/b007.png" aria-label="在原书图中定位此式">见原式</a> 在点 <img class="inline-scan" src="../notation/p0184/m007.png" alt="原书行内记号" width="257" height="62" style="width:2.994em;height:auto;vertical-align:-0.238em"> 处有定义，该点使得商 <img class="inline-scan" src="../notation/p0184/m008.png" alt="原书行内记号" width="658" height="86" style="width:7.666em;height:auto;vertical-align:-0.226em"> 无定义。对于 <img class="inline-scan" src="../../scans/p0184/i008.png" alt="原书行内记号" width="68" height="57" style="width:0.792em;height:auto;vertical-align:-0.198em"> 的所有其他值，这两个 函数 彼此相等；因此，在我们特别要求 <img class="inline-scan" src="../../scans/p0184/i010.png" alt="原书行内记号" width="256" height="70" style="width:2.983em;height:auto;vertical-align:-0.163em"> 的极限过渡中，对于 <a class="formula-context" data-focus="0.40974,0.00000,0.71866,0.40665" href="../../scans/p0184/b008.png" aria-label="在原书图中定位此式">见原式</a> 所得到的值与对于 <a class="formula-context" data-focus="0.81177,0.00000,0.98463,0.40665" href="../../scans/p0184/b008.png" aria-label="在原书图中定位此式">见原式</a> 所得到的值相同。

然而，由于函数 <img class="inline-scan" src="../notation/p0184/expr-9cf7efa415ff0b.png" alt="原书行内公式" width="250" height="124" style="width:2.913em;height:auto;vertical-align:-0.203em"> 在点 <img class="inline-scan" src="../notation/p0184/m009.png" alt="原书行内记号" width="258" height="62" style="width:3.006em;height:auto;vertical-align:-0.249em"> 处有定义且连续，我们可以对它做那些对商无法做的事，即直接代入 <img class="inline-scan" src="../../scans/p0184/i015.png" alt="原书行内记号" width="251" height="60" style="width:2.924em;height:auto;vertical-align:-0.210em"> 求极限。于是，对于导数我们得到

[![原书图文，第 159 页](../../scans/p0184/b009.png)](../../scans/p0184/b009.png)

<a id="page-185"></a>

## 第 160 页

[原始扫描页](../../scans/p0185.png)

作为另一个例子，我们对函数 <img class="inline-scan" src="../notation/p0185/m001.png" alt="原书行内记号" width="282" height="107" style="width:3.285em;height:auto;vertical-align:-0.213em"> 求导，即在 <img class="inline-scan" src="../notation/p0185/m002.png" alt="原书行内记号" width="227" height="71" style="width:2.645em;height:auto;vertical-align:-0.144em"> 范围内计算该函数的导数。对于 <img class="inline-scan" src="../../scans/p0185/i002.png" alt="原书行内记号" width="237" height="69" style="width:2.761em;height:auto;vertical-align:-0.210em">，我们有

[![原书公式，第 160 页](../scans/zh-display/p0185-b002-1.png)](../scans/zh-display/p0185-b002-1.png)

[![原书公式，第 160 页](../scans/zh-display/p0185-b002-2.png)](../scans/zh-display/p0185-b002-2.png)

因此，当 x > 0 时，

[![原书公式，第 160 页](../scans/zh-display/p0185-b002-4.png)](../scans/zh-display/p0185-b002-4.png)

当 x₁ → 0⁺ 时，(√x₁ − 0)/(x₁ − 0) = 1/√x₁ → ∞。

因此（当 <a class="formula-context" data-focus="0.16802,0.43163,0.25865,0.52569" href="../../scans/p0185/b002.png" aria-label="在原书图中定位此式">见原式</a> 时），对于 <img class="inline-scan" src="../notation/p0185/m003.png" alt="原书行内记号" width="208" height="63" style="width:2.423em;height:auto;vertical-align:-0.004em">，我们得到一个奇点：导数为无穷大，因为分析定义，微分函数的过程具有 确定的 分析意义，这完全独立于 几何 切线的直观概念。积分的解析定义，摆脱了面积几何直观，使我们能够以积分的概念为基础来建立面积的概念。以同样的精神，独立地 地通过曲线来几何表示函数 <img class="inline-scan" src="../notation/p0185/m006.png" alt="原书行内记号" width="304" height="87" style="width:3.542em;height:auto;vertical-align:-0.296em">，

我们定义函数 <img class="inline-scan" src="../notation/p0185/expr-f9091576822e3a.png" alt="原书行内公式" width="304" height="87" style="width:3.542em;height:auto;vertical-align:-0.284em"> 的导数为新函数 <img class="inline-scan" src="../../scans/p0185/i013.png" alt="原书行内记号" width="335" height="93" style="width:3.903em;height:auto;vertical-align:-0.326em">，该函数由差商 <img class="inline-scan" src="../notation/p0185/m007.png" alt="原书行内记号" width="231" height="86" style="width:2.691em;height:auto;vertical-align:-0.248em"> 的极限给出，前提是该极限存在。

此处，<a class="formula-context" data-focus="0.33589,0.07852,0.61010,1.00000" href="../../scans/p0185/b005.png" aria-label="在原书图中定位此式">见原式</a>、<img class="inline-scan" src="../notation/p0185/expr-2d6216619c053e.png" alt="原书行内公式" width="230" height="88" style="width:2.680em;height:auto;vertical-align:-0.283em"> 和 <img class="inline-scan" src="../notation/p0185/expr-7acd9f4c9209a1.png" alt="原书行内公式" width="461" height="83" style="width:5.371em;height:auto;vertical-align:-0.190em"> 是变量 <img class="inline-scan" src="../notation/p0185/m008.png" alt="原书行内记号" width="45" height="59" style="width:0.524em;height:auto;vertical-align:-0.203em"> 与 <img class="inline-scan" src="../notation/p0185/m009.png" alt="原书行内记号" width="62" height="45" style="width:0.722em;height:auto;vertical-align:-0.040em"> 的“对应增量”。比值 <img class="inline-scan" src="../../scans/p0185/i016.png" alt="原书行内记号" width="228" height="84" style="width:2.656em;height:auto;vertical-align:-0.233em"> 可以称为 <img class="inline-scan" src="../../scans/p0185/i017.png" alt="原书行内记号" width="41" height="57" style="width:0.478em;height:auto;vertical-align:-0.198em"> 关于 <img class="inline-scan" src="../../scans/p0185/i018.png" alt="原书行内记号" width="43" height="39" style="width:0.501em;height:auto;vertical-align:0.023em"> 的“平均变化率”。

在区间 <img class="inline-scan" src="../notation/p0185/expr-b698175d2ce27c.png" alt="原书行内公式" width="430" height="84" style="width:5.010em;height:auto;vertical-align:-0.226em"> 内，极限 f′(x) = dy/dx 随后表示 <img class="inline-scan" src="../../scans/p0185/i019.png" alt="原书行内记号" width="42" height="57" style="width:0.489em;height:auto;vertical-align:-0.163em"> 的“瞬时变化率”，或简称为“变化率”。

关于 <img class="inline-scan" src="../notation/p0185/m010.png" alt="原书行内记号" width="62" height="45" style="width:0.722em;height:auto;vertical-align:-0.040em">如果该极限存在，我们就说函数 <img class="inline-scan" src="../../scans/p0185/i020.png" alt="原书行内记号" width="149" height="80" style="width:1.736em;height:auto;vertical-align:-0.210em"> 是可微的。我们将始终假设所处理的每一个函数都是可微的，除非另有特别说明。<img class="inline-scan" src="../../scans/p0185/i021.png" alt="原书行内记号" width="23" height="37" style="width:0.268em;height:auto;vertical-align:0.280em">我们强调，如果函数<img class="inline-scan" src="../../scans/p0185/i022.png" alt="原书行内记号" width="150" height="81" style="width:1.748em;height:auto;vertical-align:-0.198em">是可微的于该点<img class="inline-scan" src="../../scans/p0185/i023.png" alt="原书行内记号" width="42" height="40" style="width:0.489em;height:auto;vertical-align:0.035em">极限为

当 h → 0 时，差商 [f(x + h) − f(x)]/h 的极限必须存在。在这里，h 可以取使 x + h 属于 f 的定义域的任意非零的值。特别地，若 f 在某个以 x 为内点的整个区间内有定义，那么极限必须存在，且不依赖于

<img class="inline-scan" src="../../scans/p0185/i028.png" alt="原书行内记号" width="22" height="31" style="width:0.303em;height:auto;vertical-align:0.276em"> 满足该假设的反例将稍后给出（参见 [第 167 页](chapter-02.md#page-192)）。这些反例表明，在语境允许的情况下，将可微性作为一个假设加以提及是恰当的。

<a id="page-186"></a>

## 第 161 页

[原始扫描页](../../scans/p0186.png)

无论其取正值还是负值，<img class="inline-scan" src="../notation/p0186/m001.png" alt="原书行内记号" width="44" height="65" style="width:0.513em;height:auto;vertical-align:-0.015em"> 趋于零，且对符号不作限制。

既然现在有了导数 <img class="inline-scan" src="../../scans/p0186/i002.png" alt="原书行内记号" width="193" height="82" style="width:2.249em;height:auto;vertical-align:-0.210em"> 的分析定义，我们就取由方程 <img class="inline-scan" src="../notation/p0186/m002.png" alt="原书行内记号" width="115" height="55" style="width:1.340em;height:auto;vertical-align:-0.039em"> 在 <img class="inline-scan" src="../notation/p0186/m003.png" alt="原书行内记号" width="252" height="83" style="width:2.936em;height:auto;vertical-align:-0.213em"> 处给出的正 <i>x</i> 轴方向角 <img class="inline-scan" src="../../scans/p0186/i003.png" alt="原书行内记号" width="42" height="38" style="width:0.489em;height:auto;vertical-align:0.000em">，作为曲线在点 <img class="inline-scan" src="../../scans/p0186/i010.png" alt="原书行内记号" width="229" height="78" style="width:2.668em;height:auto;vertical-align:-0.186em"> 处切线的方向。通过以此将几何定义建立在分析定义之上，我们就避免了可能因几何直观模糊而产生的困难。事实上，我们现在已经精确地定义了曲线 <img class="inline-scan" src="../../scans/p0186/i015.png" alt="原书行内记号" width="301" height="85" style="width:3.507em;height:auto;vertical-align:-0.256em"> 的图在点 <img class="inline-scan" src="../notation/p0186/m004.png" alt="原书行内记号" width="198" height="80" style="width:2.307em;height:auto;vertical-align:-0.203em"> 处的切线含义，并且我们拥有一个分析判据，用以决定一条曲线在给定点 <img class="inline-scan" src="../../scans/p0186/i017.png" alt="原书行内记号" width="196" height="78" style="width:2.284em;height:auto;vertical-align:-0.186em"> 处是否存在切线。单调函数尽管如此，将导数解释为曲线切线的斜率，对于 理解 而言，即使在纯粹的分析讨论中，也是一个极其有用的辅助工具。一个值得讨论的例子是以下基于几何直观得出的陈述：

[![图 2.23](../scans/zh-reviewed/figures/0186-001-1.png)](../scans/zh-reviewed/figures/0186-001-1.png)

函数 f(x) 单调地 当 f′(x) > 0 时递增 且 递减 单调地 <img class="inline-scan" src="../notation/p0186/expr-a65c0e65672cb3.png" alt="原书行内公式" width="360" height="83" style="width:4.547em;height:auto;vertical-align:-0.220em"> 时图 2.23。递增和递减函数的切线。

确实，若 <img class="inline-scan" src="../../scans/p0186/i019.png" alt="原书行内记号" width="173" height="82" style="width:2.016em;height:auto;vertical-align:-0.221em"> 为正且曲线沿 <img class="inline-scan" src="../notation/p0186/m008.png" alt="原书行内记号" width="62" height="56" style="width:0.722em;height:auto;vertical-align:-0.180em"> 增大的方向遍历，则切线斜向上，即指向 <img class="inline-scan" src="../../scans/p0186/i021.png" alt="原书行内记号" width="41" height="58" style="width:0.478em;height:auto;vertical-align:-0.186em"> 增大（此时为“锐角”）；因此，在所述点处，曲线

<img class="inline-scan" src="../../scans/p0186/i022.png" alt="原书行内记号" width="23" height="31" style="width:0.321em;height:auto;vertical-align:0.293em">角 <img class="inline-scan" src="../../scans/p0186/i023.png" alt="原书行内记号" width="36" height="33" style="width:0.502em;height:auto;vertical-align:0.014em"> 并非完全唯一确定，但可替换为 <img class="inline-scan" src="../../scans/p0186/i024.png" alt="原书行内记号" width="198" height="58" style="width:2.763em;height:auto;vertical-align:-0.126em"> <img class="inline-scan" src="../../scans/p0186/i025.png" alt="原书行内记号" width="232" height="62" style="width:3.237em;height:auto;vertical-align:-0.140em"> 等，除非如上所述指定 <img class="inline-scan" src="../../scans/p0186/i026.png" alt="原书行内记号" width="342" height="62" style="width:4.772em;height:auto;vertical-align:-0.112em">。

<a id="page-187"></a>

## 第 162 页

[原始扫描页](../../scans/p0187.png)

随 <img class="inline-scan" src="../../scans/p0187/i001.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.035em"> 增大而上升；若另一 另一方面，f′(x) 为负，则切线向下倾斜 <img class="inline-scan" src="../../scans/p0187/i003.png" alt="原书行内记号" width="72" height="79" style="width:0.839em;height:auto;vertical-align:-0.186em"> 为一个“钝角”，且曲线随 <img class="inline-scan" src="../../scans/p0187/i004.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:-0.012em"> 增大而下降（见图 <img class="inline-scan" src="../../scans/p0187/i005.png" alt="原书行内记号" width="189" height="79" style="width:2.202em;height:auto;vertical-align:-0.198em">）。分析上将在 [第 177 页](chapter-02.md#page-202)。 <img class="inline-scan" src="../../scans/p0187/i007.png" alt="原书行内记号" width="72" height="61" style="width:0.900em;height:auto;vertical-align:0.000em"> 予以证明。导数作为 <img class="inline-scan" src="../notation/p0187/m001.png" alt="原书行内记号" width="43" height="44" style="width:0.538em;height:auto;vertical-align:-0.042em"> 速度 将直觉的速度或速率概念替换为精确定义的需求，再次使我们回到了之前称为微分的同一个极限过程。

考虑一个点在直线上运动的例子，该直线为有向的 <i>y</i> 轴，点的位置由单一坐标 <img class="inline-scan" src="../notation/p0187/m003.png" alt="原书行内记号" width="63" height="59" style="width:0.734em;height:auto;vertical-align:-0.202em"> 确定。该坐标 <img class="inline-scan" src="../../scans/p0187/i011.png" alt="原书行内记号" width="42" height="56" style="width:0.489em;height:auto;vertical-align:-0.198em"> 是我们动点沿直线相对于某一固定初始点的有向距离。若已知 <img class="inline-scan" src="../../scans/p0187/i012.png" alt="原书行内记号" width="42" height="57" style="width:0.489em;height:auto;vertical-align:-0.186em"> 作为时间 <img class="inline-scan" src="../../scans/p0187/i013.png" alt="原书行内记号" width="384" height="81" style="width:4.474em;height:auto;vertical-align:-0.210em"> 的函数，则运动即被确定。如果这个函数

是线性函数 <img class="inline-scan" src="../notation/p0187/expr-57c91809f1293b.png" alt="原书行内公式" width="514" height="81" style="width:5.988em;height:auto;vertical-align:-0.202em">，我们谈论匀速运动 其中，速度 <img class="inline-scan" src="../../scans/p0187/i014.png" alt="原书行内记号" width="53" height="53" style="width:0.617em;height:auto;vertical-align:-0.128em">，对于每一对不同的值 <img class="inline-scan" src="../notation/p0187/m004.png" alt="原书行内记号" width="26" height="52" style="width:0.303em;height:auto;vertical-align:-0.027em"> 和 <img class="inline-scan" src="../notation/p0187/m005.png" alt="原书行内记号" width="53" height="70" style="width:0.617em;height:auto;vertical-align:-0.213em">，我们可以通过将某段时间内所经过的距离除以该段时间的长度来获得速度：

[![原书公式，第 162 页](../scans/zh-display/p0187-b003-1.png)](../scans/zh-display/p0187-b003-1.png)

因此，速度是函数 <img class="inline-scan" src="../notation/p0187/expr-d1234f3662dec6.png" alt="原书行内公式" width="250" height="73" style="width:2.913em;height:auto;vertical-align:-0.121em"> 的差商，而这个差商与我们所选取的特定两时刻无关。但是，如果运动不再均匀，我们该如何理解在时刻 <img class="inline-scan" src="../../scans/p0187/i016.png" alt="原书行内记号" width="23" height="50" style="width:0.268em;height:auto;vertical-align:0.000em"> 的运动速度呢？

为回答这个问题，我们考虑差商

[![原书图文，第 162 页](../../scans/p0187/b004.png)](../../scans/p0187/b004.png)

我们将称其为在时间区间 <img class="inline-scan" src="../notation/p0187/m006.png" alt="原书行内记号" width="53" height="70" style="width:0.617em;height:auto;vertical-align:-0.238em"> 至 <img class="inline-scan" src="../notation/p0187/m007.png" alt="原书行内记号" width="46" height="53" style="width:0.536em;height:auto;vertical-align:-0.040em"> 之间的平均速度。现在，如果当 <img class="inline-scan" src="../notation/p0187/m008.png" alt="原书行内记号" width="54" height="68" style="width:0.629em;height:auto;vertical-align:-0.203em"> 趋于 <img class="inline-scan" src="../../scans/p0187/i019.png" alt="原书行内记号" width="43" height="63" style="width:0.501em;height:auto;vertical-align:-0.163em"> 时，该平均速度趋于一个确定的极限，我们就把这个极限定义为时间 <img class="inline-scan" src="../../scans/p0187/i020.png" alt="原书行内记号" width="43" height="52" style="width:0.501em;height:auto;vertical-align:-0.012em"> 时的速度。换句话说：速度，即距离对时间的瞬时变化率，在时间 t 时，就是导数。

[![原书公式，第 162 页](../scans/zh-display/p0187-b005-1.png)](../scans/zh-display/p0187-b005-1.png)

牛顿强调将 导数¹ 解释为速度，并写下 ẏ 或 ḟ(x) 而非 f′(t)，这是一种我们将偶尔使用的记号。同样，函数的可微性是速度概念具有意义的必要假设。

<img class="inline-scan" src="../../scans/p0187/i023.png" alt="原书行内记号" width="22" height="30" style="width:0.300em;height:auto;vertical-align:0.286em"> 他称之为“流数”。

<a id="page-188"></a>

## 第 163 页

[原始扫描页](../../scans/p0188.png)

一个简单的例子是自由落体运动。我们从实验确立的定律出发，即物体在时间<img class="inline-scan" src="../notation/p0188/m001.png" alt="原书行内记号" width="25" height="52" style="width:0.291em;height:auto;vertical-align:-0.039em">由一个从静止开始自由下落的物体<img class="inline-scan" src="../notation/p0188/m002.png" alt="原书行内记号" width="191" height="62" style="width:2.225em;height:auto;vertical-align:-0.027em">与……成正比<img class="inline-scan" src="../notation/p0188/m003.png" alt="原书行内记号" width="53" height="63" style="width:0.617em;height:auto;vertical-align:-0.027em">因此，它由如下形式的函数表示：

[![原书公式，第 163 页](../scans/zh-display/p0188-b001-1.png)](../scans/zh-display/p0188-b001-1.png)

带常数 <img class="inline-scan" src="../notation/p0188/expr-52acdedd443c13.png" alt="原书行内公式" width="60" height="44" style="width:0.699em;height:auto;vertical-align:-0.051em">，如同 [第 159 页](chapter-02.md#page-184)， 所述，此时速度由表达式 <img class="inline-scan" src="../../scans/p0188/i005.png" alt="原书行内记号" width="423" height="81" style="width:5.233em;height:auto;vertical-align:-0.223em"> 给出，即：下落物体 <img class="inline-scan" src="../../scans/p0188/i006.png" alt="原书行内记号" width="41" height="41" style="width:0.507em;height:auto;vertical-align:-0.012em"> 的速度随时间成比例增加。

<img class="inline-scan" src="../notation/p0188/m004.png" alt="原书行内记号" width="59" height="43" style="width:0.694em;height:auto;vertical-align:-0.064em"> 导数的实例 我们现在通过若干典型例子来说明求导的技术。

线性函数 对于常数 <img class="inline-scan" src="../notation/p0188/m007.png" alt="原书行内记号" width="43" height="48" style="width:0.501em;height:auto;vertical-align:-0.016em"> 的函数 <img class="inline-scan" src="../notation/p0188/m006.png" alt="原书行内记号" width="466" height="83" style="width:5.429em;height:auto;vertical-align:-0.226em">，我们看到对于所有的 <img class="inline-scan" src="../notation/p0188/m008.png" alt="原书行内记号" width="63" height="57" style="width:0.734em;height:auto;vertical-align:-0.168em"> <img class="inline-scan" src="../notation/p0188/expr-17091ebe929bf7.png" alt="原书行内公式" width="1091" height="83" style="width:12.711em;height:auto;vertical-align:-0.238em">，使得 <a class="formula-context" data-focus="0.58573,0.40785,0.98766,0.80553" href="../../scans/p0188/b002.png" aria-label="在原书图中定位此式">见原式</a>。

也就是说，<img class="inline-scan" src="../../scans/p0188/i009.png" alt="原书行内记号" width="40" height="42" style="width:0.495em;height:auto;vertical-align:-0.025em"> 常函数的导数为零。

对于线性函数 <a class="formula-context" data-focus="0.40615,0.00000,0.75927,0.30455" href="../../scans/p0188/b003.png" aria-label="在原书图中定位此式">见原式</a>，我们求得

[![原书公式，第 163 页](../scans/zh-display/p0188-b003-1.png)](../scans/zh-display/p0188-b003-1.png)

<img class="inline-scan" src="../../scans/p0188/i010.png" alt="原书行内记号" width="48" height="42" style="width:0.594em;height:auto;vertical-align:-0.025em"> 线性函数的导数是常数。

x 的幂

接下来，我们对幂函数求导。

[![原书图文，第 163 页](../../scans/p0188/b005.png)](../../scans/p0188/b005.png)

首先假设 <img class="inline-scan" src="../../scans/p0188/i011.png" alt="原书行内记号" width="40" height="38" style="width:0.466em;height:auto;vertical-align:0.000em"> 为正整数。在 <img class="inline-scan" src="../../scans/p0188/i012.png" alt="原书行内记号" width="255" height="73" style="width:2.971em;height:auto;vertical-align:-0.210em"> 的条件下，我们有

[![原书图文，第 163 页](../../scans/p0188/b006.png)](../../scans/p0188/b006.png)

在此，我们直接进行除法或使用等比数列求和公式。这一简单的代数变换是过渡到极限的关键；因为方程右端的最后一项是 <img class="inline-scan" src="../notation/p0188/m009.png" alt="原书行内记号" width="89" height="59" style="width:1.037em;height:auto;vertical-align:-0.179em"> 的连续函数，特别是对于 <img class="inline-scan" src="../notation/p0188/m010.png" alt="原书行内记号" width="256" height="61" style="width:2.983em;height:auto;vertical-align:-0.167em">。

因此，我们只需将 <img class="inline-scan" src="../notation/p0188/m012.png" alt="原书行内记号" width="71" height="59" style="width:0.827em;height:auto;vertical-align:-0.190em"> 处处替换为 <img class="inline-scan" src="../notation/p0188/m013.png" alt="原书行内记号" width="62" height="44" style="width:0.722em;height:auto;vertical-align:-0.015em">，即可对该表达式完成极限过渡 <img class="inline-scan" src="../notation/p0188/m011.png" alt="原书行内记号" width="235" height="60" style="width:2.738em;height:auto;vertical-align:-0.190em">。此时每一项的值为 <img class="inline-scan" src="../notation/p0188/m014.png" alt="原书行内记号" width="159" height="76" style="width:1.852em;height:auto;vertical-align:-0.180em">，又因项数恰好为 <img class="inline-scan" src="../../scans/p0188/i025.png" alt="原书行内记号" width="60" height="53" style="width:0.699em;height:auto;vertical-align:-0.151em">，故得

[![原书图文，第 163 页](../../scans/p0188/b008.png)](../../scans/p0188/b008.png)

<a id="page-189"></a>

## 第 164 页

[原始扫描页](../../scans/p0189.png)

若 <img class="inline-scan" src="../../scans/p0189/i001.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:-0.012em"> 为负整数，则 <img class="inline-scan" src="../../scans/p0189/i002.png" alt="原书行内记号" width="145" height="82" style="width:1.689em;height:auto;vertical-align:-0.256em"> 我们必须假设 <img class="inline-scan" src="../../scans/p0189/i003.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:0.012em"> 不为零。此时我们求得

[![原书图文，第 164 页](../../scans/p0189/b001.png)](../../scans/p0189/b001.png)

再次，我们只需将 <img class="inline-scan" src="../notation/p0189/m001.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.020em"> 代入 <img class="inline-scan" src="../notation/p0189/m002.png" alt="原书行内记号" width="90" height="60" style="width:1.049em;height:auto;vertical-align:-0.202em"> 即可求出极限。正如之前那样，我们得到极限为

[![原书图文，第 164 页](../../scans/p0189/b002.png)](../../scans/p0189/b002.png)

因此，对于负整数值 <img class="inline-scan" src="../notation/p0189/m003.png" alt="原书行内记号" width="295" height="83" style="width:3.437em;height:auto;vertical-align:-0.248em">，导数仍由公式给出

[![原书图文，第 164 页](../../scans/p0189/b003.png)](../../scans/p0189/b003.png)

最后，我们将证明同样的公式，其中 <img class="inline-scan" src="../../scans/p0189/i008.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.023em"> 为正且 <img class="inline-scan" src="../../scans/p0189/i009.png" alt="原书行内记号" width="43" height="62" style="width:0.501em;height:auto;vertical-align:0.000em">

任何有理数。我们假设 <img class="inline-scan" src="../notation/p0189/expr-39d383714d4560.png" alt="原书行内公式" width="295" height="89" style="width:3.437em;height:auto;vertical-align:-0.295em">，其中 <img class="inline-scan" src="../notation/p0189/expr-ab40bafc13bdd4.png" alt="原书行内公式" width="54" height="66" style="width:0.629em;height:auto;vertical-align:-0.272em"> 和 <img class="inline-scan" src="../notation/p0189/expr-34df73333779a6.png" alt="原书行内公式" width="42" height="66" style="width:0.489em;height:auto;vertical-align:-0.272em"> 均为整数，且均为正数。（如果其中有一个是负数，则证明中无需做本质性的修改；因为 <img class="inline-scan" src="../notation/p0189/m004.png" alt="原书行内记号" width="213" height="63" style="width:2.482em;height:auto;vertical-align:-0.028em">，结果已知，由于 <img class="inline-scan" src="../../scans/p0189/i013.png" alt="原书行内记号" width="69" height="52" style="width:0.804em;height:auto;vertical-align:0.023em"> 此时为常数。）我们现在有

[![原书公式，第 164 页](../scans/zh-display/p0189-b005-1.png)](../scans/zh-display/p0189-b005-1.png)

[![原书公式，第 164 页](../scans/zh-display/p0189-b005-2.png)](../scans/zh-display/p0189-b005-2.png)

如果我们现在代入 <a class="formula-context" data-focus="0.21452,0.42079,0.32712,0.57248" href="../../scans/p0189/b005.png" aria-label="在原书图中定位此式">见原式</a> 和 <a class="formula-context" data-focus="0.39990,0.42079,0.53205,0.57248" href="../../scans/p0189/b005.png" aria-label="在原书图中定位此式">见原式</a>，则得到：在此最后变换之后，我们可以立即进行极限过渡 <img class="inline-scan" src="../../scans/p0189/i014.png" alt="原书行内记号" width="234" height="57" style="width:2.726em;height:auto;vertical-align:-0.198em">（或者说，<img class="inline-scan" src="../notation/p0189/m005.png" alt="原书行内记号" width="280" height="82" style="width:3.262em;height:auto;vertical-align:-0.203em">），从而得到极限值的表达式

[![原书公式，第 164 页](../scans/zh-display/p0189-b006-1.png)](../scans/zh-display/p0189-b006-1.png)

[![原书公式，第 164 页](../scans/zh-display/p0189-b006-2.png)](../scans/zh-display/p0189-b006-2.png)

或者最后，这在形式上与前述结果相同。我们留给读者自行证明：同样的微分公式对负有理指数也成立。

<a id="page-190"></a>

## 第 165 页

[原始扫描页](../../scans/p0190.png)

我们将回到 <img class="inline-scan" src="../../scans/p0190/i001.png" alt="原书行内记号" width="280" height="86" style="width:3.360em;height:auto;vertical-align:-0.264em"> 幂的求导，并证明前述公式对任意

指数 α。

三角函数作为最后一个例子，我们考虑对三角函数 <img class="inline-scan" src="../notation/p0190/m001.png" alt="原书行内记号" width="162" height="64" style="width:1.944em;height:auto;vertical-align:0.020em"> 和 <img class="inline-scan" src="../notation/p0190/m002.png" alt="原书行内记号" width="195" height="45" style="width:2.340em;height:auto;vertical-align:0.008em"> 求导。我们利用基本的三角加法公式来变换差商。

[![原书图文，第 165 页](../../scans/p0190/b002.png)](../../scans/p0190/b002.png)

回顾第 1.8 节，第 84–85 页中的关系

[![原书图文，第 165 页](../../scans/p0190/b003.png)](../../scans/p0190/b003.png)

我们立即得到

[![原书公式，第 165 页](../scans/zh-display/p0190-b004-1.png)](../scans/zh-display/p0190-b004-1.png)

[![原书公式，第 165 页](../scans/zh-display/p0190-b004-2.png)](../scans/zh-display/p0190-b004-2.png)

函数<img class="inline-scan" src="../notation/p0190/m003.png" alt="原书行内记号" width="345" height="60" style="width:4.140em;height:auto;vertical-align:-0.209em">可以完全相同地进行求导。从……开始，取极限为<img class="inline-scan" src="../../scans/p0190/i004.png" alt="原书行内记号" width="226" height="75" style="width:2.712em;height:auto;vertical-align:-0.168em">我们得到导数！

[![原书图文，第 165 页](../../scans/p0190/b005.png)](../../scans/p0190/b005.png)

<img class="inline-scan" src="../../scans/p0190/i005.png" alt="原书行内记号" width="62" height="61" style="width:0.807em;height:auto;vertical-align:-0.026em"> 微分的一些基本法则

正如积分的情形一样，存在一些基本的求导法则，它们直接源于定义，足以对许多函数求导。

若 ϕ(x) = f(x) + g(x)，则 ϕ′(x) = f′(x) + g′(x)。若 ψ(x) = cf(x)，其中 c 为常数，则 ψ′(x) = cf′(x)。

1.如果 <img class="inline-scan" src="../notation/p0190/expr-6c5a3a8dafdb55.png" alt="原书行内公式" width="689" height="88" style="width:8.019em;height:auto;vertical-align:-0.249em"> 成立，则 <img class="inline-scan" src="../notation/p0190/expr-afcdd025457632.png" alt="原书行内公式" width="755" height="90" style="width:8.788em;height:auto;vertical-align:-0.238em"> <img class="inline-scan" src="../notation/p0190/m004.png" alt="原书行内记号" width="61" height="64" style="width:0.732em;height:auto;vertical-align:-0.065em"> 成立。如果 <img class="inline-scan" src="../notation/p0190/m005.png" alt="原书行内记号" width="443" height="85" style="width:5.316em;height:auto;vertical-align:-0.269em">（其中 <img class="inline-scan" src="../notation/p0190/m006.png" alt="原书行内记号" width="37" height="43" style="width:0.444em;height:auto;vertical-align:-0.029em"> 为常数），则 <img class="inline-scan" src="../notation/p0190/m007.png" alt="原书行内记号" width="507" height="87" style="width:6.084em;height:auto;vertical-align:-0.221em"> <img class="inline-scan" src="../notation/p0190/m008.png" alt="原书行内记号" width="22" height="32" style="width:0.307em;height:auto;vertical-align:0.247em">。如果将 <img class="inline-scan" src="../notation/p0190/m009.png" alt="原书行内记号" width="38" height="34" style="width:0.530em;height:auto;vertical-align:-0.019em"> 解释为角度，那么这些关于 <img class="inline-scan" src="../notation/p0190/m010.png" alt="原书行内记号" width="146" height="56" style="width:2.037em;height:auto;vertical-align:-0.074em"> 和 <img class="inline-scan" src="../notation/p0190/m011.png" alt="原书行内记号" width="156" height="40" style="width:2.177em;height:auto;vertical-align:-0.060em"> 导数的简单公式当然预设了角度 <img class="inline-scan" src="../../scans/p0190/i008.png" alt="原书行内记号" width="37" height="34" style="width:0.516em;height:auto;vertical-align:0.056em"> 是以弧度计量的。

<a id="page-191"></a>

## 第 166 页

[原始扫描页](../../scans/p0191.png)

有

[![原书公式，第 166 页](../scans/zh-display/p0191-b001-1.png)](../scans/zh-display/p0191-b001-1.png)

[![原书公式，第 166 页](../scans/zh-display/p0191-b001-2.png)](../scans/zh-display/p0191-b001-2.png)

并且，我们的陈述直接由取极限得到。

因此，例如，函数 <img class="inline-scan" src="../../scans/p0191/i001.png" alt="原书行内记号" width="500" height="83" style="width:5.825em;height:auto;vertical-align:-0.233em"> <img class="inline-scan" src="../notation/p0191/expr-768abeb8a9865c.png" alt="原书行内公式" width="250" height="72" style="width:2.913em;height:auto;vertical-align:-0.120em">（其中 <img class="inline-scan" src="../notation/p0191/expr-415390ee271136.png" alt="原书行内公式" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.027em"> 和 <img class="inline-scan" src="../notation/p0191/expr-e39fda97d5d1a0.png" alt="原书行内公式" width="41" height="64" style="width:0.478em;height:auto;vertical-align:-0.027em"> 为常数）的导数由方程给出

[![原书公式，第 166 页](../scans/zh-display/p0191-b002-1.png)](../scans/zh-display/p0191-b002-1.png)

借助这些规则以及幂函数的导数公式，我们可以立即对任意多项式 <a class="formula-context" data-focus="0.82506,0.00000,0.98506,0.21820" href="../../scans/p0191/b003.png" aria-label="在原书图中定位此式">见原式</a> <a class="formula-context" data-focus="0.01048,0.20708,0.13337,0.43246" href="../../scans/p0191/b003.png" aria-label="在原书图中定位此式">见原式</a> ... <img class="inline-scan" src="../notation/p0191/expr-b05dd6fd3dbee2.png" alt="原书行内公式" width="172" height="73" style="width:2.004em;height:auto;vertical-align:-0.238em"> 求导，并找出

[![原书公式，第 166 页](../scans/zh-display/p0191-b003-1.png)](../scans/zh-display/p0191-b003-1.png)

<img class="inline-scan" src="../../scans/p0191/i002.png" alt="原书行内记号" width="55" height="41" style="width:0.688em;height:auto;vertical-align:-0.038em"> 可微性与连续性 <img class="inline-scan" src="../notation/p0191/m001.png" alt="原书行内记号" width="86" height="79" style="width:1.075em;height:auto;vertical-align:-0.230em"> 函数 了解可微性比连续性更强的条件是有用的

若函数 是可微的，那么它自动是连续的。

如果差商 <img class="inline-scan" src="../notation/p0191/expr-5fee78c3059f68.png" alt="原书行内公式" width="696" height="89" style="width:8.109em;height:auto;vertical-align:-0.273em"> 当 <img class="inline-scan" src="../../scans/p0191/i005.png" alt="原书行内记号" width="40" height="63" style="width:0.466em;height:auto;vertical-align:-0.023em"> 趋于零时趋于确定的极限，则分数的分子，即 f(x + h) − f(x) 必须¹ 随 <img class="inline-scan" src="../notation/p0191/m003.png" alt="原书行内记号" width="72" height="77" style="width:0.839em;height:auto;vertical-align:-0.167em"> 趋于零而趋于零；这仅表达了函数 f(x) 在点 <img class="inline-scan" src="../../scans/p0191/i010.png" alt="原书行内记号" width="59" height="42" style="width:0.687em;height:auto;vertical-align:-0.023em"> 处的连续性。因此，对于那些可证明可导的函数（即我们将遇到的大多数函数），无需再分别进行繁琐的连续性证明。

导数与角点 的间断点然而，其逆命题为假；并非每一个连续函数在每一点都可导。最简单的反例是函数 <img class="inline-scan" src="../notation/p0191/m006.png" alt="原书行内记号" width="388" height="88" style="width:4.520em;height:auto;vertical-align:-0.296em">，即当 <img class="inline-scan" src="../notation/p0191/m008.png" alt="原书行内记号" width="209" height="78" style="width:2.435em;height:auto;vertical-align:-0.180em"> 时为 <img class="inline-scan" src="../notation/p0191/m007.png" alt="原书行内记号" width="406" height="87" style="width:4.730em;height:auto;vertical-align:-0.284em">，当 <img class="inline-scan" src="../notation/p0191/m010.png" alt="原书行内记号" width="237" height="77" style="width:2.761em;height:auto;vertical-align:-0.180em"> 时为 <img class="inline-scan" src="../notation/p0191/m009.png" alt="原书行内记号" width="314" height="88" style="width:3.658em;height:auto;vertical-align:-0.261em">；其图形如图 <img class="inline-scan" src="../notation/p0191/m011.png" alt="原书行内记号" width="164" height="64" style="width:1.911em;height:auto;vertical-align:-0.016em"> 所示。在点 <img class="inline-scan" src="../notation/p0191/m012.png" alt="原书行内记号" width="211" height="94" style="width:2.458em;height:auto;vertical-align:-0.343em"> 处，该函数连续，但不可导。<img class="inline-scan" src="../notation/p0191/m013.png" alt="原书行内记号" width="703" height="88" style="width:8.190em;height:auto;vertical-align:-0.296em"> 的极限等于 <img class="inline-scan" src="../notation/p0191/m014.png" alt="原书行内记号" width="25" height="61" style="width:0.291em;height:auto;vertical-align:-0.016em">，当 <img class="inline-scan" src="../notation/p0191/m015.png" alt="原书行内记号" width="41" height="63" style="width:0.478em;height:auto;vertical-align:-0.005em"> 从正方向趋于零时。因此，

[![原书公式，第 166 页](../scans/zh-display/p0191-b006-1.png)](../scans/zh-display/p0191-b006-1.png)

<a id="page-192"></a>

## 第 167 页

[原始扫描页](../../scans/p0192.png)

值，且当 <img class="inline-scan" src="../notation/p0192/m002.png" alt="原书行内记号" width="43" height="63" style="width:0.516em;height:auto;vertical-align:-0.004em"> 从负值趋于零时等于 <img class="inline-scan" src="../notation/p0192/m001.png" alt="原书行内记号" width="104" height="62" style="width:1.248em;height:auto;vertical-align:-0.004em">；若不对 <img class="inline-scan" src="../../scans/p0192/i002.png" alt="原书行内记号" width="60" height="75" style="width:0.720em;height:auto;vertical-align:-0.144em"> 的符号加以限制，则极限不存在。我们说，该函数在该点具有不同的前向导数与后向导数。

<img class="inline-scan" src="../notation/p0192/expr-2e38e186b4e883.png" alt="原书行内公式" width="230" height="76" style="width:2.760em;height:auto;vertical-align:-0.148em"> 所谓前向导数与后向导数，分别指 <img class="inline-scan" src="../notation/p0192/expr-9a42d471f4c680.png" alt="原书行内公式" width="692" height="88" style="width:8.304em;height:auto;vertical-align:-0.292em"> 在 <img class="inline-scan" src="../notation/p0192/expr-43d3590a409390.png" alt="原书行内公式" width="43" height="67" style="width:0.516em;height:auto;vertical-align:-0.064em"> 仅取正值趋于零时与仅取负值趋于零时的极限值。

[![图 2.24](../scans/zh-reviewed/figures/0192-002-1.png)](../scans/zh-reviewed/figures/0192-002-1.png)

定义在区间内关于某一点的函数的可微性，如图 <a class="formula-context" data-focus="0.44269,0.92963,0.63774,0.99126" href="../../scans/p0192/b002.png" aria-label="在原书图中定位此式">见原式</a> 所示，不仅要求前向导数和后向导数存在，而且要求它们相等。几何上，这两个导数不相等意味着曲线有一个角。可微性以精确的方式表达了人们直觉上所称的函数图像的光滑性。

无穷间断点

作为连续函数不可微的进一步例子，我们考虑导数变为无穷的点，即那些既不存在前向导数也不存在后向导数的点。

后向导数，差商 <img class="inline-scan" src="../notation/p0192/expr-3ea986ee047024.png" alt="原书行内公式" width="691" height="90" style="width:8.292em;height:auto;vertical-align:-0.292em"> 随着 <img class="inline-scan" src="../../scans/p0192/i003.png" alt="原书行内记号" width="227" height="63" style="width:2.724em;height:auto;vertical-align:0.000em"> 趋于无穷大。例如，函数 <img class="inline-scan" src="../../scans/p0192/i004.png" alt="原书行内记号" width="772" height="99" style="width:9.264em;height:auto;vertical-align:-0.192em"> 对所有 <img class="inline-scan" src="../../scans/p0192/i005.png" alt="原书行内记号" width="60" height="44" style="width:0.720em;height:auto;vertical-align:-0.024em"> 的值均有定义且连续。对于 <img class="inline-scan" src="../../scans/p0192/i006.png" alt="原书行内记号" width="41" height="50" style="width:0.492em;height:auto;vertical-align:-0.108em"> 的所有非零值，其导数由公式 <img class="inline-scan" src="../../scans/p0192/i007.png" alt="原书行内记号" width="261" height="85" style="width:3.132em;height:auto;vertical-align:-0.276em"> 给出。

<img class="inline-scan" src="../notation/p0192/expr-6daceca553fb2e.png" alt="原书行内公式" width="390" height="89" style="width:4.680em;height:auto;vertical-align:-0.197em">在点<img class="inline-scan" src="../notation/p0192/expr-5d065c454bf387.png" alt="原书行内公式" width="209" height="63" style="width:2.508em;height:auto;vertical-align:-0.017em">有<a class="formula-context" data-focus="0.67512,0.03755,0.97508,1.00000" href="../../scans/p0192/b005.png" aria-label="在原书图中定位此式">见原式</a><img class="inline-scan" src="../../scans/p0192/i008.png" alt="原书行内记号" width="448" height="90" style="width:5.376em;height:auto;vertical-align:-0.216em">我们看到，当即有<img class="inline-scan" src="../../scans/p0192/i009.png" alt="原书行内记号" width="207" height="63" style="width:2.484em;height:auto;vertical-align:0.012em">该表达式没有极限值，相反，趋于无穷大。这种状态

事情通常简要地描述为：该函数在问题所指的那一点具有无穷导数，或导数为无穷；然而，正如我们应当记住的，这仅仅意味着当 <img class="inline-scan" src="../../scans/p0192/i010.png" alt="原书行内记号" width="40" height="63" style="width:0.480em;height:auto;vertical-align:0.012em"> 趋于零时，差商趋于无穷大，且

<a id="page-193"></a>

## 第 168 页

[原始扫描页](../../scans/p0193.png)

[![图 2.25](../scans/zh-reviewed/figures/0193-001-1.png)](../scans/zh-reviewed/figures/0193-001-1.png)

图 2.25。

在我们所定义的意义下，导数确实不存在。无穷大导数的几何意义是：曲线的切线是垂直的 （参见 图 <img class="inline-scan" src="../notation/p0193/m002.png" alt="原书行内记号" width="191" height="80" style="width:2.225em;height:auto;vertical-align:-0.214em">。定义于 <img class="inline-scan" src="../notation/p0193/m003.png" alt="原书行内记号" width="232" height="76" style="width:2.703em;height:auto;vertical-align:-0.190em"> 且连续的函数 <img class="inline-scan" src="../../scans/p0193/i002.png" alt="原书行内记号" width="557" height="105" style="width:6.489em;height:auto;vertical-align:-0.198em"> 在点 <img class="inline-scan" src="../notation/p0193/m004.png" alt="原书行内记号" width="228" height="63" style="width:2.656em;height:auto;vertical-align:-0.050em"> 处也不可微。由于 <img class="inline-scan" src="../notation/p0193/m005.png" alt="原书行内记号" width="44" height="59" style="width:0.513em;height:auto;vertical-align:-0.213em"> 对 <img class="inline-scan" src="../../scans/p0193/i007.png" alt="原书行内记号" width="61" height="54" style="width:0.711em;height:auto;vertical-align:-0.163em"> 的负值无定义，我们在此考虑右导数。

仅。方程 <img class="inline-scan" src="../notation/p0193/expr-cc80550212c207.png" alt="原书行内公式" width="835" height="113" style="width:9.728em;height:auto;vertical-align:-0.261em"> 表明该导数为无穷大；曲线在原点与 <i>y</i> 轴相切（图 <img class="inline-scan" src="../../scans/p0193/i009.png" alt="原书行内记号" width="190" height="79" style="width:2.214em;height:auto;vertical-align:-0.198em">）。最后，在函数 <img class="inline-scan" src="../notation/p0193/m006.png" alt="原书行内记号" width="543" height="103" style="width:6.326em;height:auto;vertical-align:-0.226em"> 中，点 <img class="inline-scan" src="../notation/p0193/m007.png" alt="原书行内记号" width="209" height="63" style="width:2.435em;height:auto;vertical-align:-0.040em"> 处的右导数为正无穷，而左导数为负无穷，这由下式可知：

[![原书公式](../scans/zh-reviewed/figures/0193-003-1.png)](../scans/zh-reviewed/figures/0193-003-1.png)

连续曲线 *y* = *x*<sup>2/3</sup> 称为半立方抛物线或尼尔抛物线。它在原点有一个尖点，这里的切线垂直于 *x* 轴（见图 2.27）。

[![图 2.26](../scans/zh-reviewed/figures/0193-003-2.png)](../scans/zh-reviewed/figures/0193-003-2.png)

图 2.26

<a id="page-194"></a>

## 第 169 页

[原始扫描页](../../scans/p0194.png)

[![图 2.27](../scans/zh-reviewed/figures/0194-001-1.png)](../scans/zh-reviewed/figures/0194-001-1.png)

图 2.27。

<img class="inline-scan" src="../../scans/p0194/i001.png" alt="原书行内记号" width="63" height="78" style="width:0.771em;height:auto;vertical-align:-0.208em"> 高阶导数及其意义 函数 <img class="inline-scan" src="../../scans/p0194/i002.png" alt="原书行内记号" width="172" height="82" style="width:2.004em;height:auto;vertical-align:-0.221em"> 的导数的图像称为函数 <img class="inline-scan" src="../../scans/p0194/i003.png" alt="原书行内记号" width="168" height="80" style="width:1.957em;height:auto;vertical-align:-0.198em"> 图像的导曲线。例如，抛物线 <img class="inline-scan" src="../notation/p0194/m001.png" alt="原书行内记号" width="237" height="78" style="width:2.761em;height:auto;vertical-align:-0.191em"> 的导曲线是一条直线，由函数 <img class="inline-scan" src="../../scans/p0194/i005.png" alt="原书行内记号" width="268" height="76" style="width:3.122em;height:auto;vertical-align:-0.186em"> 表示。正弦曲线 <img class="inline-scan" src="../notation/p0194/m002.png" alt="原书行内记号" width="332" height="80" style="width:3.868em;height:auto;vertical-align:-0.214em"> 的导曲线是余弦曲线 <img class="inline-scan" src="../notation/p0194/m003.png" alt="原书行内记号" width="136" height="60" style="width:1.584em;height:auto;vertical-align:-0.226em"> <img class="inline-scan" src="../../scans/p0194/i009.png" alt="原书行内记号" width="206" height="55" style="width:2.400em;height:auto;vertical-align:-0.151em">；类似地，曲线 <img class="inline-scan" src="../../scans/p0194/i010.png" alt="原书行内记号" width="344" height="58" style="width:4.008em;height:auto;vertical-align:-0.186em"> 的导曲线是曲线 <img class="inline-scan" src="../../scans/p0194/i011.png" alt="原书行内记号" width="444" height="76" style="width:5.173em;height:auto;vertical-align:-0.175em">。后两者曲线可通过沿 <i>x</i> 轴平移而相互获得，如图 <img class="inline-scan" src="../../scans/p0194/i013.png" alt="原书行内记号" width="193" height="77" style="width:2.249em;height:auto;vertical-align:-0.210em"> 所示。形成导函数的导函数曲线是非常自然的，即形成函数 <img class="inline-scan" src="../notation/p0194/m004.png" alt="原书行内记号" width="464" height="86" style="width:5.406em;height:auto;vertical-align:-0.248em"> 的导数。该导数

[![原书图文，第 169 页](../../scans/p0194/b002.png)](../../scans/p0194/b002.png)

只要它存在，就称为函数 <img class="inline-scan" src="../../scans/p0194/i015.png" alt="原书行内记号" width="180" height="80" style="width:2.097em;height:auto;vertical-align:-0.198em"> 的二阶导数，我们将用 <img class="inline-scan" src="../../scans/p0194/i016.png" alt="原书行内记号" width="201" height="83" style="width:2.342em;height:auto;vertical-align:-0.210em"> 来表示它。同样地，我们可以尝试对 <img class="inline-scan" src="../notation/p0194/m005.png" alt="原书行内记号" width="182" height="84" style="width:2.120em;height:auto;vertical-align:-0.202em"> 求导，即所谓的三阶导数 f(x)，然后我们用 <img class="inline-scan" src="../../scans/p0194/i019.png" alt="原书行内记号" width="210" height="81" style="width:2.447em;height:auto;vertical-align:-0.233em"> 来表示它。对于我们所关心的大多数函数，没有什么阻碍我们重复求导过程任意多次，从而定义了一个 第 n 阶导数 <img class="inline-scan" src="../notation/p0194/m007.png" alt="原书行内记号" width="293" height="81" style="width:3.414em;height:auto;vertical-align:-0.214em">。偶尔，为了方便，人们会称函数 f(x) 为其自身的 零阶 导数。

如果自变量被解释为时间 <img class="inline-scan" src="../../scans/p0194/i023.png" alt="原书行内记号" width="24" height="50" style="width:0.280em;height:auto;vertical-align:-0.012em">，而点的运动如前所述由 函数 f(t) 表示，那么二阶导数的物理意义是速度 <img class="inline-scan" src="../../scans/p0194/i025.png" alt="原书行内记号" width="162" height="81" style="width:1.887em;height:auto;vertical-align:-0.198em"> 随时间的变化率，或者说，通常称为加速度。在自由落体运动的例子中，所经过的距离为

时间 <img class="inline-scan" src="../notation/p0194/expr-61d09c234835a7.png" alt="原书行内公式" width="26" height="51" style="width:0.303em;height:auto;vertical-align:-0.005em"> 由函数 <img class="inline-scan" src="../notation/p0194/expr-8d8a2c4b95443b.png" alt="原书行内公式" width="531" height="82" style="width:6.186em;height:auto;vertical-align:-0.191em"> 给出。我们 得到 f′(t) = 2at 以求得时间 <img class="inline-scan" src="../../scans/p0194/i026.png" alt="原书行内记号" width="41" height="52" style="width:0.478em;height:auto;vertical-align:-0.023em"> 处的速度。加速度因此为常数。

<img class="inline-scan" src="../../scans/p0194/i027.png" alt="原书行内记号" width="21" height="31" style="width:0.295em;height:auto;vertical-align:0.309em"> 第二、第三、<img class="inline-scan" src="../notation/p0194/m010.png" alt="原书行内记号" width="90" height="16" style="width:1.266em;height:auto;vertical-align:-0.033em">、第 n 阶微分系数也常用作，或 <img class="inline-scan" src="../notation/p0194/m012.png" alt="原书行内记号" width="234" height="75" style="width:3.292em;height:auto;vertical-align:-0.286em">、

[![原书图文，第 169 页](../../scans/p0194/b005.png)](../../scans/p0194/b005.png)

<a id="page-195"></a>

## 第 170 页

[原始扫描页](../../scans/p0195.png)

值 <img class="inline-scan" src="../notation/p0195/m001.png" alt="原书行内记号" width="378" height="83" style="width:4.404em;height:auto;vertical-align:-0.237em">（通常与重力常数 <img class="inline-scan" src="../notation/p0195/m002.png" alt="原书行内记号" width="96" height="86" style="width:1.118em;height:auto;vertical-align:-0.295em"> 等同），稍后 <img class="inline-scan" src="../notation/p0195/m003.png" alt="原书行内记号" width="296" height="87" style="width:3.449em;height:auto;vertical-align:-0.295em"> 我们将详细讨论二阶导数的几何解释。然而，此处我们仅注意到

[![图 2.28](../scans/zh-reviewed/figures/0195-001-1.png)](../scans/zh-reviewed/figures/0195-001-1.png)

以下事实：在<img class="inline-scan" src="../notation/p0195/m004.png" alt="原书行内记号" width="185" height="88" style="width:2.155em;height:auto;vertical-align:-0.283em">为正的点处，<img class="inline-scan" src="../notation/p0195/m005.png" alt="原书行内记号" width="176" height="89" style="width:2.050em;height:auto;vertical-align:-0.295em">增加。图 2.28。正弦和余弦的导曲线。

当 <img class="inline-scan" src="../notation/p0195/m006.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.005em"> 增加时；如果此处 <img class="inline-scan" src="../../scans/p0195/i008.png" alt="原书行内记号" width="174" height="87" style="width:2.027em;height:auto;vertical-align:-0.280em"> 为正，则曲线随 <img class="inline-scan" src="../notation/p0195/m007.png" alt="原书行内记号" width="61" height="44" style="width:0.711em;height:auto;vertical-align:-0.051em"> 的增加而变得更陡。另一方面，若 <img class="inline-scan" src="../../scans/p0195/i010.png" alt="原书行内记号" width="186" height="87" style="width:2.167em;height:auto;vertical-align:-0.291em"> 为负，则 <img class="inline-scan" src="../../scans/p0195/i011.png" alt="原书行内记号" width="179" height="88" style="width:2.085em;height:auto;vertical-align:-0.291em"> 随 <img class="inline-scan" src="../notation/p0195/m008.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:-0.016em"> 的增加而减小；若 <img class="inline-scan" src="../notation/p0195/m009.png" alt="原书行内记号" width="176" height="88" style="width:2.050em;height:auto;vertical-align:-0.296em"> 为正，则曲线随 <img class="inline-scan" src="../notation/p0195/m010.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:0.019em"> 的增加而变得不那么陡峭。

最后，我们观察到高阶导数可用于定义一个函数。因此，人们可以通过一个所谓微分方程来刻画三角函数，该方程涉及该函数本身。

其二阶导数。由公式 <img class="inline-scan" src="../notation/p0195/m011.png" alt="原书行内记号" width="812" height="85" style="width:9.460em;height:auto;vertical-align:-0.215em"> <img class="inline-scan" src="../../scans/p0195/i012.png" alt="原书行内记号" width="690" height="85" style="width:8.039em;height:auto;vertical-align:-0.210em"> 再次求导，我们立即得到：

[![原书图文，第 170 页](../../scans/p0195/b004.png)](../../scans/p0195/b004.png)

<a id="page-196"></a>

## 第 171 页

[原始扫描页](../../scans/p0196.png)

因此，如果符号 <img class="inline-scan" src="../../scans/p0196/i001.png" alt="原书行内记号" width="40" height="42" style="width:0.466em;height:auto;vertical-align:-0.012em"> 代表函数 <img class="inline-scan" src="../notation/p0196/m001.png" alt="原书行内记号" width="163" height="65" style="width:1.899em;height:auto;vertical-align:-0.039em"> 或 <img class="inline-scan" src="../notation/p0196/m002.png" alt="原书行内记号" width="200" height="58" style="width:2.330em;height:auto;vertical-align:-0.179em"> 中的任何一个，我们就得到关系式（微分方程）

[![原书公式，第 171 页](../scans/zh-display/p0196-b001-1.png)](../scans/zh-display/p0196-b001-1.png)

该微分方程同样满足由常数系数 <img class="inline-scan" src="../notation/p0196/expr-259a587bc4a306.png" alt="原书行内公式" width="146" height="77" style="width:1.701em;height:auto;vertical-align:-0.179em"> 构成的任意线性组合 <img class="inline-scan" src="../notation/p0196/expr-85bab388ef7038.png" alt="原书行内公式" width="756" height="72" style="width:8.808em;height:auto;vertical-align:-0.109em">。我们将在 [第 312 页](chapter-03.md#page-337) 中看到，具有任意常数 <img class="inline-scan" src="../notation/p0196/m003.png" alt="原书行内记号" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.040em"> 和 <img class="inline-scan" src="../notation/p0196/m004.png" alt="原书行内记号" width="63" height="78" style="width:0.734em;height:auto;vertical-align:-0.191em"> 的这样的线性组合是满足 <img class="inline-scan" src="../notation/p0196/m006.png" alt="原书行内记号" width="342" height="68" style="width:3.984em;height:auto;vertical-align:-0.040em"> 的唯一函数 <img class="inline-scan" src="../notation/p0196/m005.png" alt="原书行内记号" width="43" height="43" style="width:0.501em;height:auto;vertical-align:-0.028em">。在所有涉及振荡或波动现象的应用中，例如弹簧的运动或水面的波浪，我们直接从物理考虑出发，得到关于物理上重要的变量 <img class="inline-scan" src="../notation/p0196/m007.png" alt="原书行内记号" width="324" height="67" style="width:3.775em;height:auto;vertical-align:-0.028em"> 的一个微分方程 <img class="inline-scan" src="../../scans/p0196/i008.png" alt="原书行内记号" width="40" height="42" style="width:0.466em;height:auto;vertical-align:-0.012em">（通常独立变量是时间）。因此，重要的是认识到 <img class="inline-scan" src="../notation/p0196/m008.png" alt="原书行内记号" width="43" height="43" style="width:0.501em;height:auto;vertical-align:-0.016em"> 可以简单地用三角函数表示（参见第九章）。

<img class="inline-scan" src="../../scans/p0196/i010.png" alt="原书行内记号" width="67" height="58" style="width:0.812em;height:auto;vertical-align:-0.206em"> 导数与差商。莱布尼茨的 记号：在 Leibnitz 的记号中，微分过程中的极限过渡通过用符号 <img class="inline-scan" src="../../scans/p0196/i013.png" alt="原书行内记号" width="60" height="75" style="width:0.699em;height:auto;vertical-align:-0.163em"> 替换符号 <img class="inline-scan" src="../../scans/p0196/i012.png" alt="原书行内记号" width="57" height="63" style="width:0.664em;height:auto;vertical-align:-0.012em"> 来符号化表达，这构成了 Leibnitz 对由方程定义的导数的记号。

[![原书图文，第 171 页](../../scans/p0196/b003.png)](../../scans/p0196/b003.png)

若欲透彻理解微分学的意义，则须警惕一种古老的谬误，即把导数想象为两个“量”<img class="inline-scan" src="../notation/p0196/m010.png" alt="原书行内记号" width="84" height="80" style="width:0.979em;height:auto;vertical-align:-0.214em"> 与 <img class="inline-scan" src="../notation/p0196/m011.png" alt="原书行内记号" width="85" height="66" style="width:0.990em;height:auto;vertical-align:-0.039em"> 的商，而这两个“量”实际上是“无限小”的。差商 <img class="inline-scan" src="../../scans/p0196/i015.png" alt="原书行内记号" width="226" height="83" style="width:2.633em;height:auto;vertical-align:-0.210em"> 仅对非零的差 <img class="inline-scan" src="../../scans/p0196/i016.png" alt="原书行内记号" width="98" height="64" style="width:1.142em;height:auto;vertical-align:0.000em"> 才有意义。在形成这个真正的差商之后，我们必须通过某种变换或其他手段取极限，该手段在极限处也避免除以零。不能设想首先 <img class="inline-scan" src="../notation/p0196/m012.png" alt="原书行内记号" width="102" height="66" style="width:1.188em;height:auto;vertical-align:0.007em"> 和 <img class="inline-scan" src="../notation/p0196/m013.png" alt="原书行内记号" width="101" height="81" style="width:1.177em;height:auto;vertical-align:-0.168em"> 经历类似极限的过程，达到某种值，这些值虽无限小但仍不为零，从而使得 <img class="inline-scan" src="../notation/p0196/m014.png" alt="原书行内记号" width="101" height="67" style="width:1.177em;height:auto;vertical-align:-0.005em"> 和 <img class="inline-scan" src="../../scans/p0196/i019.png" alt="原书行内记号" width="99" height="80" style="width:1.153em;height:auto;vertical-align:-0.163em"> 被“无限小量”或“无穷小”<img class="inline-scan" src="../notation/p0196/m015.png" alt="原书行内记号" width="85" height="66" style="width:0.990em;height:auto;vertical-align:-0.005em"> 和 <img class="inline-scan" src="../notation/p0196/m016.png" alt="原书行内记号" width="101" height="79" style="width:1.177em;height:auto;vertical-align:-0.180em"> 所替代，并由此构成这些量的商。这种导数概念与数学的明晰性不相容；事实上，它是完全无意义的。对许多人来说，这毫无疑问具有某种神秘的魅力，总是与“无限”这个词联系在一起；在微分演算的早期，莱布尼茨本人也能够将这些模糊的神秘思想

<a id="page-197"></a>

## 第 172 页

[原始扫描页](../../scans/p0197.png)

以彻底清晰的方式处理极限过程。但如今，无穷小量的神秘主义在微积分中已无立足之地。

然而，莱布尼茨的记号本身不仅具有启发性，而且实际上极为灵活且有用。原因是，在许多计算和形式变换中，我们可以像 仿佛 它们是普通数那样对待符号 <img class="inline-scan" src="../notation/p0197/m001.png" alt="原书行内记号" width="82" height="80" style="width:0.955em;height:auto;vertical-align:-0.190em"> 和 <img class="inline-scan" src="../notation/p0197/m002.png" alt="原书行内记号" width="84" height="65" style="width:0.979em;height:auto;vertical-align:-0.027em">。通过将 <img class="inline-scan" src="../notation/p0197/m004.png" alt="原书行内记号" width="84" height="64" style="width:0.979em;height:auto;vertical-align:-0.015em"> 和 <img class="inline-scan" src="../notation/p0197/m005.png" alt="原书行内记号" width="83" height="78" style="width:0.967em;height:auto;vertical-align:-0.179em"> 视为数，我们可以为许多计算给出更简洁的表达形式，而这些计算本可以无需使用它们而进行。在以下各章中，我们将反复看到这一事实得到验证，并将发现我们有理由自由且反复地使用它，只要我们不忽视符号的

符号 <img class="inline-scan" src="../notation/p0197/m006.png" alt="原书行内记号" width="84" height="80" style="width:0.979em;height:auto;vertical-align:-0.214em"> 和 <img class="inline-scan" src="../notation/p0197/m007.png" alt="原书行内记号" width="102" height="65" style="width:1.188em;height:auto;vertical-align:-0.040em">。\*对于二阶及更高阶的导数，莱布尼茨也设计了很有启发性的记号。他用下面的方法，把二阶导数看作二阶差商的极限。

对于变量 <img class="inline-scan" src="../notation/p0197/expr-25f4968005bcd5.png" alt="原书行内公式" width="45" height="41" style="width:0.524em;height:auto;vertical-align:0.030em">，我们考虑 <a class="formula-context" data-focus="0.43268,0.00000,0.56392,1.00000" href="../../scans/p0197/b002.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0197/expr-478ac73000eaef.png" alt="原书行内公式" width="461" height="82" style="width:5.371em;height:auto;vertical-align:-0.180em">。随后，我们取二阶差商，即一阶差商的一阶差商，也就是表达式

[![原书公式，第 172 页](../scans/zh-display/p0197-b003-1.png)](../scans/zh-display/p0197-b003-1.png)

其中 <a class="formula-context" data-focus="0.09955,0.72931,0.35805,1.00000" href="../../scans/p0197/b003.png" aria-label="在原书图中定位此式">见原式</a>，且 <a class="formula-context" data-focus="0.44771,0.72931,0.59446,1.00000" href="../../scans/p0197/b003.png" aria-label="在原书图中定位此式">见原式</a>。记 <a class="formula-context" data-focus="0.72583,0.72931,0.97743,1.00000" href="../../scans/p0197/b003.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0197/m008.png" alt="原书行内记号" width="148" height="83" style="width:1.724em;height:auto;vertical-align:-0.202em"> 和 <img class="inline-scan" src="../notation/p0197/m009.png" alt="原书行内记号" width="488" height="83" style="width:5.685em;height:auto;vertical-align:-0.190em">，我们可以恰当地称最后括号中的表达式为 <img class="inline-scan" src="../../scans/p0197/i010.png" alt="原书行内记号" width="42" height="57" style="width:0.489em;height:auto;vertical-align:-0.175em"> 的差差的差，或称 <img class="inline-scan" src="../notation/p0197/m010.png" alt="原书行内记号" width="44" height="59" style="width:0.513em;height:auto;vertical-align:-0.203em"> 的二阶差，并写成符号形式：

[![原书公式，第 172 页](../scans/zh-display/p0197-b004-1.png)](../scans/zh-display/p0197-b004-1.png)

在这种符号记法中，二阶差商随后写作 <img class="inline-scan" src="../../scans/p0197/i011.png" alt="原书行内记号" width="354" height="84" style="width:4.124em;height:auto;vertical-align:-0.256em">，其中分母实际上是 <img class="inline-scan" src="../notation/p0197/m011.png" alt="原书行内记号" width="119" height="79" style="width:1.386em;height:auto;vertical-align:-0.168em"> 的平方，而在分子中，上标 <img class="inline-scan" src="../../scans/p0197/i013.png" alt="原书行内记号" width="41" height="60" style="width:0.478em;height:auto;vertical-align:-0.012em"> 符号性地表示差分的重复过程。二阶导数随后表示为

[![原书公式，第 172 页](../scans/zh-display/p0197-b005-1.png)](../scans/zh-display/p0197-b005-1.png)

<a class="formula-context" data-focus="0.00329,0.66385,0.15119,0.96432" href="../../scans/p0197/b005.png" aria-label="查看完整原式">查看完整原式</a>

这种表示差 商² 的记号促使莱布尼茨引入 <img class="inline-scan" src="../notation/p0197/m013.png" alt="原书行内记号" width="24" height="33" style="width:0.327em;height:auto;vertical-align:0.240em">。这里 <img class="inline-scan" src="../notation/p0197/m014.png" alt="原书行内记号" width="279" height="56" style="width:3.805em;height:auto;vertical-align:-0.006em"> 仅仅是“差之差的”或“二阶 <img class="inline-scan" src="../notation/p0197/m015.png" alt="原书行内记号" width="25" height="32" style="width:0.341em;height:auto;vertical-align:0.255em">"的符号。我们必须强调，二阶导数可表示为二阶差商的极限这一命题需要证明。我们先前定义二阶导数，并非如此，而是作为一阶导数的一阶差商的极限。这两个定义是等价的，前提是二阶导数连续；不过，证明将稍后给出（参见第 <img class="inline-scan" src="../notation/p0197/m016.png" alt="原书行内记号" width="51" height="63" style="width:0.695em;height:auto;vertical-align:-0.183em"> 章附录 <img class="inline-scan" src="../notation/p0197/m017.png" alt="原书行内记号" width="56" height="52" style="width:0.764em;height:auto;vertical-align:-0.019em">），因为我们目前并不需要这个结果。

<a id="page-198"></a>

## 第 173 页

[原始扫描页](../../scans/p0198.png)

符号

[![原书图文，第 173 页](../../scans/p0198/b001.png)](../../scans/p0198/b001.png)

对于二阶及更高阶导数，我们将发现这种记号同样经受住实用性的检验。<img class="inline-scan" src="../notation/p0198/m001.png" alt="原书行内记号" width="26" height="38" style="width:0.303em;height:auto;vertical-align:0.252em"> <img class="inline-scan" src="../../scans/p0198/i004.png" alt="原书行内记号" width="61" height="61" style="width:0.747em;height:auto;vertical-align:-0.024em"> 微分学的中值定理

差商涉及函数在自变量 <img class="inline-scan" src="../../scans/p0198/i005.png" alt="原书行内记号" width="60" height="54" style="width:0.699em;height:auto;vertical-align:-0.163em"> 的不同取值处的函数值，而某点的导数则告诉我们关于函数在其他任何点的信息；差商反映函数“整体”的性质，而导数反映局部性质或“局部”性质。我们往往需要从导数给出的局部性质推导出函数的整体或“全局”性质。为此，我们利用差商与导数之间的一个基本关系，即微分学的“中值定理”。

中值定理在直观上易于理解。我们考虑差商

[![原书图文，第 173 页](../../scans/p0198/b003.png)](../../scans/p0198/b003.png)

一个 函数 f(x) 的，并假设该导数在闭区间 <img class="inline-scan" src="../../scans/p0198/i007.png" alt="原书行内记号" width="448" height="74" style="width:5.219em;height:auto;vertical-align:-0.198em"> 内处处存在，使得该曲线的图形处处具有切线。差商是割线倾角正切，如图 <img class="inline-scan" src="../../scans/p0198/i009.png" alt="原书行内记号" width="162" height="61" style="width:1.887em;height:auto;vertical-align:-0.023em"> 所示。想象这条割线沿自身方向平移。至少有一次，它将到达这样一个位置：在该位置，它是曲线在 <img class="inline-scan" src="../notation/p0198/m003.png" alt="原书行内记号" width="70" height="60" style="width:0.816em;height:auto;vertical-align:-0.203em"> 和 <img class="inline-scan" src="../notation/p0198/m004.png" alt="原书行内记号" width="90" height="59" style="width:1.049em;height:auto;vertical-align:-0.191em">] 之间某点 <img class="inline-scan" src="../../scans/p0198/i011.png" alt="原书行内记号" width="205" height="70" style="width:2.388em;height:auto;vertical-align:-0.105em"> 处的切线；而该点 <img class="inline-scan" src="../../scans/p0198/i012.png" alt="原书行内记号" width="227" height="71" style="width:2.645em;height:auto;vertical-align:-0.128em"> 是曲线上距离割线最远的点。因此，在该区间中存在一个中间值 <img class="inline-scan" src="../notation/p0198/m005.png" alt="原书行内记号" width="39" height="73" style="width:0.454em;height:auto;vertical-align:-0.121em">，使得

[![原书图文，第 173 页](../../scans/p0198/b004.png)](../../scans/p0198/b004.png)

这个陈述被称为微分学的中值定理。² 我们还可以注意到，通过以下方式将其表述为略有不同的形式：

<a class="formula-context" data-focus="0.00227,0.00000,0.17137,0.82277" href="../../scans/p0198/b005.png" aria-label="查看完整原式">查看完整原式</a>

这是通常的记法。若将 <img class="inline-scan" src="../notation/p0198/expr-ce942ccc22328f.png" alt="原书行内公式" width="897" height="70" style="width:12.516em;height:auto;vertical-align:-0.215em"> 写成带括号的形式，会稍显清晰，但通常不这样做。

2 一个更恰当的名称应是微分中值定理

<a id="page-199"></a>

## 第 174 页

[原始扫描页](../../scans/p0199.png)

数 <img class="inline-scan" src="../../scans/p0199/i001.png" alt="原书行内记号" width="37" height="71" style="width:0.440em;height:auto;vertical-align:-0.119em"> 可写成如下形式：

[![原书公式，第 174 页](../scans/zh-display/p0199-b001-1.png)](../scans/zh-display/p0199-b001-1.png)

关于 0，我们仅知道它介于 0 与 1 之间。尽管 0（或 <img class="inline-scan" src="../notation/p0199/m001.png" alt="原书行内记号" width="64" height="80" style="width:0.760em;height:auto;vertical-align:-0.194em">）一般不能更精确地指定，但该定理在应用中极其强大。

例如，考虑如下情形：<img class="inline-scan" src="../../scans/p0199/i003.png" alt="原书行内记号" width="41" height="39" style="width:0.487em;height:auto;vertical-align:0.024em"> 表示时间，<img class="inline-scan" src="../notation/p0199/m002.png" alt="原书行内记号" width="302" height="83" style="width:3.588em;height:auto;vertical-align:-0.230em"> 表示 y = f(x)

[![图 2.29](../scans/zh-reviewed/figures/0199-002-1.png)](../scans/zh-reviewed/figures/0199-002-1.png)

汽车沿某条道路相对于其起点的距离。然后图 2.29。

<img class="inline-scan" src="../../scans/p0199/i005.png" alt="原书行内记号" width="178" height="82" style="width:2.115em;height:auto;vertical-align:-0.214em"> 是汽车在时刻 <img class="inline-scan" src="../../scans/p0199/i006.png" alt="原书行内记号" width="60" height="43" style="width:0.713em;height:auto;vertical-align:-0.024em"> 的瞬时速度。例如，若在最初的两小时内 <img class="inline-scan" src="../notation/p0199/m003.png" alt="原书行内记号" width="322" height="84" style="width:3.826em;height:auto;vertical-align:-0.219em"> 驾驶员行驶了 <img class="inline-scan" src="../../scans/p0199/i008.png" alt="原书行内记号" width="335" height="83" style="width:3.980em;height:auto;vertical-align:-0.214em"> 英里，我们可以从平均值定理得出结论：在这两小时中的至少一个时刻 <img class="inline-scan" src="../../scans/p0199/i009.png" alt="原书行内记号" width="37" height="72" style="width:0.440em;height:auto;vertical-align:-0.143em">，驾驶员的速度恰好为 <img class="inline-scan" src="../notation/p0199/m004.png" alt="原书行内记号" width="82" height="65" style="width:0.974em;height:auto;vertical-align:-0.004em"> 英里每小时（前提是速度在每一时刻都存在）。例如，驾驶员不能声称自己始终以低于 <img class="inline-scan" src="../../scans/p0199/i011.png" alt="原书行内记号" width="78" height="61" style="width:0.927em;height:auto;vertical-align:0.024em"> 英里每小时的速度行驶。另一方面，没有任何迹象表明，在达到精确的 <img class="inline-scan" src="../../scans/p0199/i013.png" alt="原书行内记号" width="80" height="62" style="width:0.950em;height:auto;vertical-align:-0.024em"> 英里每小时的速度时，时间 <img class="inline-scan" src="../../scans/p0199/i012.png" alt="原书行内记号" width="38" height="72" style="width:0.451em;height:auto;vertical-align:-0.143em"> 是什么时候；它可能是在第一小时中的某个时刻，或者在第二小时中的某个时刻，或者在多次机会中。

中值定理的精确表述如下：

[![原书公式，第 174 页](../scans/zh-display/p0199-b003-1.png)](../scans/zh-display/p0199-b003-1.png)

若 f(x) 在闭区间 x₁ ≤ x ≤ x₂ 上连续，而且在开区间 x₁ < x < x₂ 的每一点都可导，那么至少存在一个 θ，满足 0 < θ < 1，使得

<a id="page-200"></a>

## 第 175 页

[原始扫描页](../../scans/p0200.png)

如果用 x 代替 x₁，用 x + h 代替 x₂，就可以把微分中值定理写成下列公式。

[![原书图文，第 175 页](../../scans/p0200/b001.png)](../../scans/p0200/b001.png)

虽然它是必不可少的f(x)应对于区间内所有点（包括端点）都是连续的，我们不必假设导数在端点处存在。

如果区间内部有一点不存在导数，微分中值定理就未必成立。函数 f(x) = |x| 就给出了一个容易看出的例子。

**i. 定理的证明**

通常的证法是把中值定理归结为一个特殊情形。我们先证明这个特殊情形。

罗尔定理。若函数 φ(x) 在闭区间 x₁ ≤ x ≤ x₂ 上连续，在开区间 x₁ &lt; x &lt; x₂ 内可微，又有 φ(x₁) = 0 且 φ(x₂) = 0，那么在区间内部的至少一个点 ξ 处有 φ′(ξ) = 0。从几何上说，这意味着，如果一条曲线到达

[![图 1.30](../scans/zh-reviewed/figures/0200-003-1.png)](../scans/zh-reviewed/figures/0200-003-1.png)

若 <i>x</i> 轴在两点处相交，则它必须在某中间点处具有水平切线（图 2.30）。

图 2.30

<a id="page-201"></a>

## 第 176 页

[原始扫描页](../../scans/p0201.png)

确实，由于 <img class="inline-scan" src="../../scans/p0201/i001.png" alt="原书行内记号" width="141" height="84" style="width:1.659em;height:auto;vertical-align:-0.235em"> 在闭区间 <img class="inline-scan" src="../notation/p0201/m001.png" alt="原书行内记号" width="227" height="79" style="width:2.671em;height:auto;vertical-align:-0.204em"> 上连续，故存在 <img class="inline-scan" src="../notation/p0201/m003.png" alt="原书行内记号" width="143" height="85" style="width:1.682em;height:auto;vertical-align:-0.263em"> 的最大值 <img class="inline-scan" src="../notation/p0201/m002.png" alt="原书行内记号" width="85" height="61" style="width:1.000em;height:auto;vertical-align:-0.039em"> 和最小值 <img class="inline-scan" src="../notation/p0201/m004.png" alt="原书行内记号" width="64" height="43" style="width:0.753em;height:auto;vertical-align:-0.039em">（参见 第 101 页）。由于 ϕ 在端点处为零，因此必有 <img class="inline-scan" src="../../scans/p0201/i007.png" alt="原书行内记号" width="324" height="74" style="width:3.812em;height:auto;vertical-align:-0.165em"> <img class="inline-scan" src="../../scans/p0201/i008.png" alt="原书行内记号" width="98" height="59" style="width:1.153em;height:auto;vertical-align:-0.012em">）如果这些最大值与最小值相等，那么在区间的每一点上必然有 <img class="inline-scan" src="../notation/p0201/m006.png" alt="原书行内记号" width="438" height="63" style="width:5.153em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0201/m007.png" alt="原书行内记号" width="309" height="86" style="width:3.635em;height:auto;vertical-align:-0.239em">；进而，在区间内也有 <img class="inline-scan" src="../notation/p0201/m008.png" alt="原书行内记号" width="333" height="86" style="width:3.918em;height:auto;vertical-align:-0.263em">，因此对于区间内的每一个 <img class="inline-scan" src="../notation/p0201/m010.png" alt="原书行内记号" width="39" height="71" style="width:0.459em;height:auto;vertical-align:-0.121em">，都有 <img class="inline-scan" src="../notation/p0201/m009.png" alt="原书行内记号" width="332" height="85" style="width:3.906em;height:auto;vertical-align:-0.251em">。因此，我们只需考虑 <img class="inline-scan" src="../notation/p0201/m011.png" alt="原书行内记号" width="65" height="43" style="width:0.765em;height:auto;vertical-align:-0.039em"> 和 <img class="inline-scan" src="../notation/p0201/m012.png" alt="原书行内记号" width="85" height="60" style="width:1.000em;height:auto;vertical-align:-0.027em"> 不同时为零的情形。如果，特别是，<img class="inline-scan" src="../notation/p0201/m013.png" alt="原书行内记号" width="84" height="61" style="width:0.988em;height:auto;vertical-align:-0.028em"> 不为零，那么 <img class="inline-scan" src="../notation/p0201/m014.png" alt="原书行内记号" width="85" height="60" style="width:1.000em;height:auto;vertical-align:-0.017em"> 必须是正数。有

存在区间 <img class="inline-scan" src="../notation/p0201/expr-8323e8b86a1215.png" alt="原书行内公式" width="227" height="80" style="width:2.671em;height:auto;vertical-align:-0.205em"> 的一个点 <img class="inline-scan" src="../notation/p0201/expr-8c4472464b3c6d.png" alt="原书行内公式" width="38" height="73" style="width:0.447em;height:auto;vertical-align:-0.134em">，使得 ϕ(ξ) = M。由于 ϕ 在区间端点处趋于零，此时点 <img class="inline-scan" src="../../scans/p0201/i024.png" alt="原书行内记号" width="37" height="69" style="width:0.435em;height:auto;vertical-align:-0.106em"> 必为内点。

此外，对于所有 <img class="inline-scan" src="../notation/p0201/expr-e062eef441c65a.png" alt="原书行内公式" width="43" height="40" style="width:0.506em;height:auto;vertical-align:0.020em"> 中的 <img class="inline-scan" src="../notation/p0201/expr-a1f92a25efcfea.png" alt="原书行内公式" width="248" height="80" style="width:2.918em;height:auto;vertical-align:-0.204em">，<img class="inline-scan" src="../notation/p0201/expr-4da567fc5fd958.png" alt="原书行内公式" width="623" height="87" style="width:7.329em;height:auto;vertical-align:-0.251em"> 成立。因此，对于每一个绝对值 <img class="inline-scan" src="../../scans/p0201/i026.png" alt="原书行内记号" width="72" height="77" style="width:0.847em;height:auto;vertical-align:-0.176em"> 足够小的数 <img class="inline-scan" src="../../scans/p0201/i025.png" alt="原书行内记号" width="38" height="62" style="width:0.447em;height:auto;vertical-align:0.000em">，不等式 <a class="formula-context" data-focus="0.00821,0.00630,0.35968,0.26658" href="../../scans/p0201/b003.png" aria-label="在原书图中定位此式">见原式</a> 成立。这意味着商

[![原书公式，第 176 页](../scans/zh-display/p0201-b003-1.png)](../scans/zh-display/p0201-b003-1.png)

在 <img class="inline-scan" src="../../scans/p0201/i027.png" alt="原书行内记号" width="205" height="71" style="width:2.412em;height:auto;vertical-align:-0.106em"> 时为负或零，在 <img class="inline-scan" src="../notation/p0201/m015.png" alt="原书行内记号" width="227" height="72" style="width:2.671em;height:auto;vertical-align:-0.111em"> 时为正或零。如果我们让 <img class="inline-scan" src="../notation/p0201/m016.png" alt="原书行内记号" width="42" height="65" style="width:0.494em;height:auto;vertical-align:-0.052em"> 通过正值趋于零，则发现 <img class="inline-scan" src="../../scans/p0201/i030.png" alt="原书行内记号" width="351" height="83" style="width:4.129em;height:auto;vertical-align:-0.224em">；而当 <img class="inline-scan" src="../../scans/p0201/i031.png" alt="原书行内记号" width="39" height="64" style="width:0.459em;height:auto;vertical-align:-0.035em"> 通过负值趋于零时，则有 <img class="inline-scan" src="../notation/p0201/m017.png" alt="原书行内记号" width="354" height="86" style="width:4.165em;height:auto;vertical-align:-0.264em">。因此 <img class="inline-scan" src="../notation/p0201/m018.png" alt="原书行内记号" width="333" height="85" style="width:3.918em;height:auto;vertical-align:-0.240em">，并且我们在 <img class="inline-scan" src="../notation/p0201/m019.png" alt="原书行内记号" width="266" height="71" style="width:3.129em;height:auto;vertical-align:-0.111em"> 的情形下证明了罗尔定理。同样的论证适用于 <img class="inline-scan" src="../notation/p0201/m020.png" alt="原书行内记号" width="252" height="70" style="width:2.965em;height:auto;vertical-align:-0.111em">。为了证明中值定理，我们将罗尔定理应用于一个函数，该函数表示点 <img class="inline-scan" src="../../scans/p0201/i039.png" alt="原书行内记号" width="279" height="79" style="width:3.282em;height:auto;vertical-align:-0.224em"> 与它的割线之间的垂直距离：

[![原书公式，第 176 页](../scans/zh-display/p0201-b004-1.png)](../scans/zh-display/p0201-b004-1.png)

[![原书公式，第 176 页](../scans/zh-display/p0201-b004-2.png)](../scans/zh-display/p0201-b004-2.png)

这个 函数¹ 显然满足条件 <a class="formula-context" data-focus="0.67173,0.37158,0.72323,0.50923" href="../../scans/p0201/b004.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0201/expr-e5b8da20e9a3ee.png" alt="原书行内公式" width="452" height="85" style="width:5.318em;height:auto;vertical-align:-0.240em">，且其形式为 <img class="inline-scan" src="../notation/p0201/expr-28d42775ad38c1.png" alt="原书行内公式" width="776" height="86" style="width:9.129em;height:auto;vertical-align:-0.264em">，其中 <a class="formula-context" data-focus="0.93073,0.50653,0.97974,0.64418" href="../../scans/p0201/b004.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0201/m021.png" alt="原书行内记号" width="935" height="89" style="width:11.449em;height:auto;vertical-align:-0.323em"> 和 <img class="inline-scan" src="../notation/p0201/m022.png" alt="原书行内记号" width="60" height="64" style="width:0.735em;height:auto;vertical-align:-0.030em"> 为常数。由 [第 166 页](chapter-02.md#page-191) 可知，因此根据罗尔定理

[![原书图文，第 176 页](../../scans/p0201/b005.png)](../../scans/p0201/b005.png)

<img class="inline-scan" src="../notation/p0201/m024.png" alt="原书行内记号" width="22" height="32" style="width:0.307em;height:auto;vertical-align:0.245em"> 该函数也与曲线点 <img class="inline-scan" src="../notation/p0201/m025.png" alt="原书行内记号" width="234" height="76" style="width:3.265em;height:auto;vertical-align:-0.285em"> 到割线的距离成正比；读者可自行验证，例如，通过

从初等解析几何可知，表达式 <img class="inline-scan" src="../notation/p0201/m026.png" alt="原书行内记号" width="440" height="66" style="width:6.140em;height:auto;vertical-align:-0.131em"> <img class="inline-scan" src="../notation/p0201/m027.png" alt="原书行内记号" width="287" height="80" style="width:4.005em;height:auto;vertical-align:-0.130em"> 表示点 <img class="inline-scan" src="../notation/p0201/m028.png" alt="原书行内记号" width="153" height="64" style="width:2.135em;height:auto;vertical-align:-0.158em"> 到方程为 <img class="inline-scan" src="../notation/p0201/m029.png" alt="原书行内记号" width="531" height="64" style="width:7.409em;height:auto;vertical-align:-0.186em"> 的直线的（有向）距离。由此我们发现，在曲线上距离割线最远的点处，切线确实平行于该割线。

<a id="page-202"></a>

## 第 177 页

[原始扫描页](../../scans/p0202.png)

对于某个适当选取的中间值 <img class="inline-scan" src="../notation/p0202/m001.png" alt="原书行内记号" width="69" height="76" style="width:0.804em;height:auto;vertical-align:-0.167em">，因此

[![原书图文，第 177 页](../../scans/p0202/b001.png)](../../scans/p0202/b001.png)

因此，均值定理得证。

意义 <img class="inline-scan" src="../notation/p0202/m002.png" alt="原书行内记号" width="83" height="86" style="width:0.996em;height:auto;vertical-align:-0.292em"> 定理：函数的导数已被定义为当区间端点相互趋近时，差商的极限。中值定理建立了差商与可微函数导数之间的联系，该联系不涉及区间的缩小。每个差商都等于在某个合适的中间点处的导数 <img class="inline-scan" src="../../scans/p0202/i003.png" alt="原书行内记号" width="55" height="71" style="width:0.641em;height:auto;vertical-align:-0.117em"> 例如。正如积分学中的中值定理一样，介值定理关于 <img class="inline-scan" src="../../scans/p0202/i004.png" alt="原书行内记号" width="37" height="71" style="width:0.431em;height:auto;vertical-align:-0.117em"> 的位置并未断言任何特定内容，除了 <img class="inline-scan" src="../../scans/p0202/i005.png" alt="原书行内记号" width="38" height="71" style="width:0.443em;height:auto;vertical-align:-0.117em"> 位于区间内部这一事实之外。对于二次函数 <img class="inline-scan" src="../notation/p0202/m003.png" alt="原书行内记号" width="497" height="81" style="width:5.790em;height:auto;vertical-align:-0.226em"> 及其导数 <img class="inline-scan" src="../notation/p0202/m004.png" alt="原书行内记号" width="384" height="83" style="width:4.474em;height:auto;vertical-align:-0.214em">，我们求得

[![原书公式，第 177 页](../scans/zh-display/p0202-b002-1.png)](../scans/zh-display/p0202-b002-1.png)

其中 <img class="inline-scan" src="../notation/p0202/m005.png" alt="原书行内记号" width="546" height="85" style="width:6.361em;height:auto;vertical-align:-0.203em"> 是区间 <img class="inline-scan" src="../notation/p0202/m006.png" alt="原书行内记号" width="247" height="80" style="width:2.878em;height:auto;vertical-align:-0.168em"> 的中点。一般而言，<img class="inline-scan" src="../../scans/p0202/i011.png" alt="原书行内记号" width="37" height="71" style="width:0.431em;height:auto;vertical-align:-0.128em"> 可能位于 <img class="inline-scan" src="../notation/p0202/m007.png" alt="原书行内记号" width="71" height="61" style="width:0.827em;height:auto;vertical-align:-0.226em"> 与 <img class="inline-scan" src="../notation/p0202/m008.png" alt="原书行内记号" width="89" height="60" style="width:1.037em;height:auto;vertical-align:-0.214em"> 之间的任何位置。例如，若 <a class="formula-context" data-focus="0.18289,0.00000,0.32311,0.45535" href="../../scans/p0202/b003.png" aria-label="在原书图中定位此式">见原式</a> 成立，则 <a class="formula-context" data-focus="0.47649,0.00000,0.98387,0.45535" href="../../scans/p0202/b003.png" aria-label="在原书图中定位此式">见原式</a>。

[f(1) − f(0)]/(1 − 0) = 1 = f′(ξ) = 3ξ²，其中 ξ = 1/√3。

单调函数。作为微分 微积分 均值定理的众多应用之一，我们证明：若 <img class="inline-scan" src="../../scans/p0202/i014.png" alt="原书行内记号" width="151" height="79" style="width:1.759em;height:auto;vertical-align:-0.163em"> 的导数具有恒定的符号，则 f 是单调的。具体而言，我们假设 <img class="inline-scan" src="../../scans/p0202/i016.png" alt="原书行内记号" width="151" height="82" style="width:1.759em;height:auto;vertical-align:-0.186em"> 在闭区间 <img class="inline-scan" src="../../scans/p0202/i017.png" alt="原书行内记号" width="170" height="77" style="width:1.981em;height:auto;vertical-align:-0.186em"> 上连续，在开区间 (a, b)。若 的每一点处可导，且对于 x 在 <img class="inline-scan" src="../../scans/p0202/i022.png" alt="原书行内记号" width="201" height="79" style="width:2.412em;height:auto;vertical-align:-0.192em"> 有 <img class="inline-scan" src="../notation/p0202/m010.png" alt="原书行内记号" width="341" height="83" style="width:3.973em;height:auto;vertical-align:-0.203em">，则函数 <img class="inline-scan" src="../../scans/p0202/i023.png" alt="原书行内记号" width="257" height="83" style="width:3.084em;height:auto;vertical-align:-0.240em"> 单调递增；类似地，如果

<img class="inline-scan" src="../notation/p0202/expr-06c5866cc2b324.png" alt="原书行内公式" width="364" height="83" style="width:4.368em;height:auto;vertical-align:-0.196em"> 函数是单调递减的。证明是显然的：

设 <img class="inline-scan" src="../notation/p0202/m012.png" alt="原书行内记号" width="70" height="63" style="width:0.816em;height:auto;vertical-align:-0.225em"> 与 <img class="inline-scan" src="../notation/p0202/m013.png" alt="原书行内记号" width="70" height="59" style="width:0.816em;height:auto;vertical-align:-0.190em"> 为闭区间 <img class="inline-scan" src="../../scans/p0202/i026.png" alt="原书行内记号" width="191" height="78" style="width:2.225em;height:auto;vertical-align:-0.175em"> 中的任意两个数。因此，在 <img class="inline-scan" src="../notation/p0202/m015.png" alt="原书行内记号" width="69" height="60" style="width:0.804em;height:auto;vertical-align:-0.202em"> 与 <img class="inline-scan" src="../notation/p0202/m016.png" alt="原书行内记号" width="89" height="59" style="width:1.037em;height:auto;vertical-align:-0.202em"> 之间（因而也在 <img class="inline-scan" src="../notation/p0202/m017.png" alt="原书行内记号" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.015em"> 与 <img class="inline-scan" src="../notation/p0202/m018.png" alt="原书行内记号" width="61" height="76" style="width:0.711em;height:auto;vertical-align:-0.144em"> 之间）存在一个 <img class="inline-scan" src="../notation/p0202/m014.png" alt="原书行内记号" width="39" height="73" style="width:0.454em;height:auto;vertical-align:-0.109em">，使得

[![原书公式，第 177 页](../scans/zh-display/p0202-b005-1.png)](../scans/zh-display/p0202-b005-1.png)

如果 <img class="inline-scan" src="../notation/p0202/m019.png" alt="原书行内记号" width="342" height="82" style="width:3.984em;height:auto;vertical-align:-0.191em"> 在 <img class="inline-scan" src="../../scans/p0202/i028.png" alt="原书行内记号" width="178" height="79" style="width:2.074em;height:auto;vertical-align:-0.198em"> 处处成立，那么特别地有 <img class="inline-scan" src="../../scans/p0202/i029.png" alt="原书行内记号" width="360" height="81" style="width:4.194em;height:auto;vertical-align:-0.186em">。

因此，当 <img class="inline-scan" src="../notation/p0202/expr-ff7dc6eb2df82f.png" alt="原书行内公式" width="291" height="76" style="width:3.390em;height:auto;vertical-align:-0.249em"> 成立时，<img class="inline-scan" src="../notation/p0202/expr-dec279fbef4682.png" alt="原书行内公式" width="440" height="83" style="width:5.126em;height:auto;vertical-align:-0.203em"> 为正，且 即 f(x) 为增函数。

同样地，若  递减，则<img class="inline-scan" src="../notation/p0202/m020.png" alt="原书行内记号" width="341" height="83" style="width:3.973em;height:auto;vertical-align:-0.203em">在<img class="inline-scan" src="../notation/p0202/m021.png" alt="原书行内记号" width="200" height="81" style="width:2.330em;height:auto;vertical-align:-0.191em">同样地，我们证明<img class="inline-scan" src="../notation/p0202/m022.png" alt="原书行内记号" width="43" height="43" style="width:0.501em;height:auto;vertical-align:-0.027em">函数<img class="inline-scan" src="../notation/p0202/m023.png" alt="原书行内记号" width="151" height="81" style="width:1.759em;height:auto;vertical-align:-0.214em">在……处连续<img class="inline-scan" src="../../scans/p0202/i032.png" alt="原书行内记号" width="172" height="79" style="width:2.004em;height:auto;vertical-align:-0.163em">

<a id="page-203"></a>

## 第 178 页

[原始扫描页](../../scans/p0203.png)

且在开区间 <img class="inline-scan" src="../../scans/p0203/i001.png" alt="原书行内记号" width="178" height="79" style="width:2.202em;height:auto;vertical-align:-0.210em"> 上可微的函数，若处处 f′(x) = 0，则 在 (a, b) 内 必为 <img class="inline-scan" src="../notation/p0203/m001.png" alt="原书行内记号" width="43" height="45" style="width:0.532em;height:auto;vertical-align:-0.042em"> 常数。

[![原书公式，第 178 页](../scans/zh-display/p0203-b001-1.png)](../scans/zh-display/p0203-b001-1.png)

这条重要结论对应着直观上显然的事实：一条曲线如果在每一点的切线都平行于 x 轴，那么这条曲线本身就是一条平行于 x 轴 的直线。

**可导函数的 利普希茨连续性**　前面已经提到，可导函数 f(x) 必连续。微分中值定理还给出了更精确的定量信息，即连续性模量。考虑定义在闭区间 [a, b] 上的函数 f(x)，它在区间内各点都有导数 f′(x)。设 f′(x) 在区间上有界（如果 f′(x) 在闭区间 [a, b] 上有定义且连续，这个条件当然成立）。于是存在数 M，使得 |f′(x)| ≤ M。对于 (a, b) 中任意两个值 x₁、x₂，由中值定理可得

[![原书公式，第 178 页](../scans/zh-display/p0203-b002-1.png)](../scans/zh-display/p0203-b002-1.png)

[![原书公式，第 178 页](../scans/zh-display/p0203-b002-2.png)](../scans/zh-display/p0203-b002-2.png)

给定 ε > 0，由此便得到一个简单的连续性模量 δ = ε/M；只要 |x₂ − x₁| ≤ δ，就有 |f(x₂) − f(x₁)| ≤ ε。例如，考察区间 −a ≤ x ≤ +a 上的函数 f(x) = x²。由于

[![原书公式，第 178 页](../scans/zh-display/p0203-b003-1.png)](../scans/zh-display/p0203-b003-1.png)

我们看到，此处

[![原书公式，第 178 页](../scans/zh-display/p0203-b004-1.png)](../scans/zh-display/p0203-b004-1.png)

我们说过，一个函数 <img class="inline-scan" src="../notation/p0203/m014.png" alt="原书行内记号" width="150" height="83" style="width:1.748em;height:auto;vertical-align:-0.237em"> 满足“利普希茨条件”或是“利普希茨连续”，如果存在一个常数 <img class="inline-scan" src="../notation/p0203/m015.png" alt="原书行内记号" width="86" height="61" style="width:1.002em;height:auto;vertical-align:-0.015em">，使得

[![原书图文，第 178 页](../../scans/p0203/b005.png)](../../scans/p0203/b005.png)

对于所有<img class="inline-scan" src="../../scans/p0203/i022.png" alt="原书行内记号" width="185" height="57" style="width:2.155em;height:auto;vertical-align:-0.175em">中的问题。这意味着所有的差商

[![原书公式，第 178 页](../scans/zh-display/p0203-b006-1.png)](../scans/zh-display/p0203-b006-1.png)

它们的绝对值具有相同的上界 <img class="inline-scan" src="../notation/p0203/m016.png" alt="原书行内记号" width="87" height="61" style="width:1.014em;height:auto;vertical-align:-0.028em">。我们看到，每一个在闭区间上导数连续 <img class="inline-scan" src="../notation/p0203/m017.png" alt="原书行内记号" width="59" height="79" style="width:0.687em;height:auto;vertical-align:-0.215em"> 的函数 <img class="inline-scan" src="../notation/p0203/m018.png" alt="原书行内记号" width="79" height="83" style="width:0.920em;height:auto;vertical-align:-0.203em"> 都是利普希茨连续的。然而，即使某些函数并非每点都可导，也可以是利普希茨连续的，例如

<a id="page-204"></a>

## 第 179 页

[原始扫描页](../../scans/p0204.png)

<img class="inline-scan" src="../notation/p0204/m001.png" alt="原书行内记号" width="361" height="82" style="width:4.165em;height:auto;vertical-align:-0.234em"> 表明。读者可自行验证，对于此

函数总是 <img class="inline-scan" src="../notation/p0204/m002.png" alt="原书行内记号" width="455" height="88" style="width:5.250em;height:auto;vertical-align:-0.247em"> 时 <img class="inline-scan" src="../notation/p0204/m003.png" alt="原书行内记号" width="468" height="80" style="width:5.400em;height:auto;vertical-align:-0.166em">。另一方面，并非每一个连续函数都是利普希茨连续函数。这一点由此处 <img class="inline-scan" src="../notation/p0204/m004.png" alt="原书行内记号" width="406" height="90" style="width:4.685em;height:auto;vertical-align:-0.223em"> 的例子所示。

[![原书图文，第 179 页](../../scans/p0204/b002.png)](../../scans/p0204/b002.png)

对于小的 <img class="inline-scan" src="../notation/p0204/m005.png" alt="原书行内记号" width="72" height="58" style="width:0.831em;height:auto;vertical-align:-0.166em"> 无界，因此 <img class="inline-scan" src="../notation/p0204/m006.png" alt="原书行内记号" width="153" height="87" style="width:1.765em;height:auto;vertical-align:-0.282em"> 在 <img class="inline-scan" src="../../scans/p0204/i009.png" alt="原书行内记号" width="229" height="63" style="width:2.642em;height:auto;vertical-align:-0.023em"> 处不是 Lipschitz 连续的。这与这样一个事实一致：导数 <img class="inline-scan" src="../../scans/p0204/i010.png" alt="原书行内记号" width="491" height="95" style="width:5.665em;height:auto;vertical-align:-0.254em"> 在 <img class="inline-scan" src="../../scans/p0204/i011.png" alt="原书行内记号" width="42" height="40" style="width:0.485em;height:auto;vertical-align:0.012em"> 趋于零时并不保持有界。满足利普希茨连续条件的函数构成一类重要的函数类，介于仅连续函数与具有连续导数（或连续微分）的函数之间。

<img class="inline-scan" src="../notation/p0204/m007.png" alt="原书行内记号" width="58" height="80" style="width:0.740em;height:auto;vertical-align:-0.248em">是近似由线性函数表示的函数。

微分定义。函数 <img class="inline-scan" src="../../scans/p0204/i013.png" alt="原书行内记号" width="302" height="86" style="width:3.485em;height:auto;vertical-align:-0.254em"> 的导数由下定义给出：

[![原书公式，第 179 页](../scans/zh-display/p0204-b004-1.png)](../scans/zh-display/p0204-b004-1.png)

[![原书公式，第 179 页](../scans/zh-display/p0204-b004-2.png)](../scans/zh-display/p0204-b004-2.png)

其中 <img class="inline-scan" src="../notation/p0204/m009.png" alt="原书行内记号" width="285" height="68" style="width:3.288em;height:auto;vertical-align:-0.039em"> 表示 !!.x = h。若对固定的 <img class="inline-scan" src="../notation/p0204/m010.png" alt="原书行内记号" width="45" height="42" style="width:0.519em;height:auto;vertical-align:-0.005em"> 和变量 <img class="inline-scan" src="../notation/p0204/m011.png" alt="原书行内记号" width="63" height="78" style="width:0.727em;height:auto;vertical-align:-0.166em"> 定义一个量，则事实 f′(x) 是函数 f 在点 <img class="inline-scan" src="../../scans/p0204/i016.png" alt="原书行内记号" width="43" height="40" style="width:0.496em;height:auto;vertical-align:0.012em"> 处的导数，等价于方程

[![原书公式，第 179 页](../scans/zh-display/p0204-b005-1.png)](../scans/zh-display/p0204-b005-1.png)

数量 <img class="inline-scan" src="../notation/p0204/m012.png" alt="原书行内记号" width="785" height="82" style="width:9.058em;height:auto;vertical-align:-0.212em"> 表示因变量 <img class="inline-scan" src="../../scans/p0204/i017.png" alt="原书行内记号" width="43" height="57" style="width:0.496em;height:auto;vertical-align:-0.208em"> 的值在自变量 <img class="inline-scan" src="../../scans/p0204/i018.png" alt="原书行内记号" width="42" height="39" style="width:0.485em;height:auto;vertical-align:0.023em"> 的值改变 <img class="inline-scan" src="../notation/p0204/m013.png" alt="原书行内记号" width="284" height="67" style="width:3.277em;height:auto;vertical-align:-0.016em"> 时所产生的增量或变化量。由于

[![原书图文，第 179 页](../../scans/p0204/b006.png)](../../scans/p0204/b006.png)

数量 <img class="inline-scan" src="../../scans/p0204/i020.png" alt="原书行内记号" width="98" height="79" style="width:1.131em;height:auto;vertical-align:-0.162em"> 由两部分组成：一部分是 <img class="inline-scan" src="../../scans/p0204/i021.png" alt="原书行内记号" width="299" height="83" style="width:3.450em;height:auto;vertical-align:-0.208em">，它与 <img class="inline-scan" src="../../scans/p0204/i022.png" alt="原书行内记号" width="99" height="64" style="width:1.142em;height:auto;vertical-align:0.000em"> 成正比；另一部分是 <img class="inline-scan" src="../../scans/p0204/i023.png" alt="原书行内记号" width="153" height="62" style="width:1.765em;height:auto;vertical-align:0.012em">，当 <img class="inline-scan" src="../../scans/p0204/i025.png" alt="原书行内记号" width="98" height="64" style="width:1.131em;height:auto;vertical-align:0.012em"> 足够小时，它可以比 <img class="inline-scan" src="../../scans/p0204/i024.png" alt="原书行内记号" width="97" height="64" style="width:1.119em;height:auto;vertical-align:0.012em"> 小任意小。在 <img class="inline-scan" src="../../scans/p0204/i026.png" alt="原书行内记号" width="99" height="80" style="width:1.142em;height:auto;vertical-align:-0.173em"> 的表达式中，起主导作用的线性部分，我们将称之为 <img class="inline-scan" src="../notation/p0204/m015.png" alt="原书行内记号" width="44" height="60" style="width:0.508em;height:auto;vertical-align:-0.200em"> 的 <img class="inline-scan" src="../notation/p0204/m014.png" alt="原书行内记号" width="84" height="81" style="width:0.969em;height:auto;vertical-align:-0.211em">，并记为

[![原书图文，第 179 页](../../scans/p0204/b007.png)](../../scans/p0204/b007.png)

<a id="page-205"></a>

## 第 180 页

[原始扫描页](../../scans/p0205.png)

对于任意可微的 函数 f 以及固定的 <img class="inline-scan" src="../../scans/p0205/i002.png" alt="原书行内记号" width="40" height="38" style="width:0.466em;height:auto;vertical-align:0.012em">，该微分是 <img class="inline-scan" src="../../scans/p0205/i003.png" alt="原书行内记号" width="284" height="66" style="width:3.309em;height:auto;vertical-align:-0.023em"> 的一个良定义的线性函数。例如，对于函数

<img class="inline-scan" src="../notation/p0205/expr-cce8f5147a3507.png" alt="原书行内公式" width="237" height="79" style="width:2.761em;height:auto;vertical-align:-0.190em"> 我们有 <img class="inline-scan" src="../notation/p0205/expr-c4d66c8c63db4d.png" alt="原书行内公式" width="976" height="83" style="width:11.371em;height:auto;vertical-align:-0.202em"> 对于特定的函数 <img class="inline-scan" src="../../scans/p0205/i004.png" alt="原书行内记号" width="209" height="57" style="width:2.435em;height:auto;vertical-align:-0.186em">，其导数具有常数值一，我们仅仅有 <img class="inline-scan" src="../../scans/p0205/i005.png" alt="原书行内记号" width="327" height="65" style="width:3.810em;height:auto;vertical-align:-0.012em">因此，当 <img class="inline-scan" src="../notation/p0205/m003.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.004em"> 为自变量时，将 <img class="inline-scan" src="../notation/p0205/m001.png" alt="原书行内记号" width="84" height="64" style="width:0.979em;height:auto;vertical-align:-0.027em"> 记作 <img class="inline-scan" src="../notation/p0205/m002.png" alt="原书行内记号" width="101" height="65" style="width:1.177em;height:auto;vertical-align:-0.004em"> 符合我们的定义；故函数 <img class="inline-scan" src="../notation/p0205/m004.png" alt="原书行内记号" width="303" height="82" style="width:3.530em;height:auto;vertical-align:-0.213em"> 的微分亦可写为

[![原书图文，第 180 页](../../scans/p0205/b002.png)](../../scans/p0205/b002.png)

因变量的增量

[![原书图文，第 180 页](../../scans/p0205/b003.png)](../../scans/p0205/b003.png)

与微分 <img class="inline-scan" src="../../scans/p0205/i014.png" alt="原书行内记号" width="80" height="77" style="width:0.932em;height:auto;vertical-align:-0.198em"> 相差 <img class="inline-scan" src="../../scans/p0205/i015.png" alt="原书行内记号" width="152" height="74" style="width:1.771em;height:auto;vertical-align:-0.163em">，后者一般不为零。例如，对于函数 <img class="inline-scan" src="../../scans/p0205/i016.png" alt="原书行内记号" width="235" height="75" style="width:2.738em;height:auto;vertical-align:-0.186em">，我们有 <img class="inline-scan" src="../../scans/p0205/i017.png" alt="原书行内记号" width="417" height="77" style="width:4.858em;height:auto;vertical-align:-0.175em">，而

[![原书公式，第 180 页](../scans/zh-display/p0205-b004-1.png)](../scans/zh-display/p0205-b004-1.png)

其中 <img class="inline-scan" src="../notation/p0205/m005.png" alt="原书行内记号" width="259" height="65" style="width:3.017em;height:auto;vertical-align:-0.027em"> 我们先前仅以符号形式使用 <img class="inline-scan" src="../notation/p0205/m006.png" alt="原书行内记号" width="193" height="85" style="width:2.249em;height:auto;vertical-align:-0.249em"> 来表示当 <img class="inline-scan" src="../notation/p0205/m008.png" alt="原书行内记号" width="101" height="64" style="width:1.177em;height:auto;vertical-align:-0.028em"> 趋于零时商 <img class="inline-scan" src="../notation/p0205/m007.png" alt="原书行内记号" width="227" height="84" style="width:2.645em;height:auto;vertical-align:-0.249em"> 的极限。根据微分 <img class="inline-scan" src="../notation/p0205/m009.png" alt="原书行内记号" width="84" height="78" style="width:0.979em;height:auto;vertical-align:-0.203em"> 和 <img class="inline-scan" src="../notation/p0205/m010.png" alt="原书行内记号" width="83" height="65" style="width:0.967em;height:auto;vertical-align:-0.040em"> 的当前定义，导数 <img class="inline-scan" src="../../scans/p0205/i020.png" alt="原书行内记号" width="190" height="83" style="width:2.214em;height:auto;vertical-align:-0.221em"> 实际上可以视为 <img class="inline-scan" src="../notation/p0205/m011.png" alt="原书行内记号" width="84" height="78" style="width:0.979em;height:auto;vertical-align:-0.191em"> 与 <img class="inline-scan" src="../notation/p0205/m012.png" alt="原书行内记号" width="102" height="64" style="width:1.188em;height:auto;vertical-align:-0.016em"> 的普通商。然而，此处 <img class="inline-scan" src="../notation/p0205/m013.png" alt="原书行内记号" width="83" height="79" style="width:0.967em;height:auto;vertical-align:-0.214em"> 与 <img class="inline-scan" src="../notation/p0205/m014.png" alt="原书行内记号" width="83" height="64" style="width:0.967em;height:auto;vertical-align:-0.039em"> 已不再以任何意义上是“无限小”的量或“无穷小”；对此类解释将毫无意义。相反，<img class="inline-scan" src="../notation/p0205/m015.png" alt="原书行内记号" width="84" height="80" style="width:0.979em;height:auto;vertical-align:-0.214em"> 和 <img class="inline-scan" src="../notation/p0205/m016.png" alt="原书行内记号" width="85" height="65" style="width:0.990em;height:auto;vertical-align:-0.051em"> 是 <img class="inline-scan" src="../../scans/p0205/i024.png" alt="原书行内记号" width="265" height="64" style="width:3.087em;height:auto;vertical-align:-0.012em"> 的良定义的线性函数，当 <img class="inline-scan" src="../notation/p0205/m017.png" alt="原书行内记号" width="100" height="65" style="width:1.165em;height:auto;vertical-align:-0.016em"> 很大时，它们可能具有较大的数值。那些量的商 <img class="inline-scan" src="../../scans/p0205/i026.png" alt="原书行内记号" width="190" height="83" style="width:2.214em;height:auto;vertical-align:-0.221em"> 与 导数 f′(x) 相等这一事实并无什么值得注意之处。这仅仅是重述定义的同义反复。

dy = f′(x) dx。¹

将 <img class="inline-scan" src="../notation/p0205/m018.png" alt="原书行内记号" width="59" height="79" style="width:0.687em;height:auto;vertical-align:-0.203em"> 的增量与微分之间的关系改写为如下形式：

[![原书公式，第 180 页](../scans/zh-display/p0205-b006-1.png)](../scans/zh-display/p0205-b006-1.png)

我们看到，表达式 <img class="inline-scan" src="../notation/p0205/expr-cd844748227c53.png" alt="原书行内公式" width="316" height="81" style="width:3.682em;height:auto;vertical-align:-0.214em"> 作为 <img class="inline-scan" src="../notation/p0205/expr-6a8659528af1d7.png" alt="原书行内公式" width="42" height="65" style="width:0.489em;height:auto;vertical-align:0.019em"> 的函数时，由线性 函数 f(x) + hf′(x)，其中 表示，其误差 <img class="inline-scan" src="../notation/p0205/expr-0c524a3b20394e.png" alt="原书行内公式" width="72" height="65" style="width:0.839em;height:auto;vertical-align:-0.005em"> 与 <img class="inline-scan" src="../notation/p0205/m019.png" alt="原书行内记号" width="41" height="67" style="width:0.478em;height:auto;vertical-align:-0.051em"> 相比任意小，只要 <img class="inline-scan" src="../notation/p0205/m020.png" alt="原书行内记号" width="40" height="64" style="width:0.466em;height:auto;vertical-align:-0.040em"> 充分小。用线性函数 <img class="inline-scan" src="../notation/p0205/expr-a5818e69f2e8f3.png" alt="原书行内公式" width="474" height="85" style="width:5.522em;height:auto;vertical-align:-0.191em"> 近似表示 <img class="inline-scan" src="../notation/p0205/expr-a1830b51e85430.png" alt="原书行内公式" width="316" height="81" style="width:3.682em;height:auto;vertical-align:-0.215em">，在几何上意味着用曲线在点的切线来代替曲线。

点 <img class="inline-scan" src="../notation/p0205/m021.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:0.007em">（见图 <img class="inline-scan" src="../notation/p0205/m022.png" alt="原书行内记号" width="190" height="79" style="width:2.214em;height:auto;vertical-align:-0.203em"> <img class="inline-scan" src="../../scans/p0205/i029.png" alt="原书行内记号" width="19" height="31" style="width:0.268em;height:auto;vertical-align:0.240em">）。同样地，高阶微分也可按 <img class="inline-scan" src="../../scans/p0205/i030.png" alt="原书行内记号" width="798" height="77" style="width:11.266em;height:auto;vertical-align:-0.268em"> <img class="inline-scan" src="../notation/p0205/m023.png" alt="原书行内记号" width="502" height="75" style="width:7.087em;height:auto;vertical-align:-0.329em"> 等定义，这与莱布尼茨关于高阶导数的记号一致。

<a id="page-206"></a>

## 第 181 页

[原始扫描页](../../scans/p0206.png)

[![图 2.31](../scans/zh-reviewed/figures/0206-001-1.png)](../scans/zh-reviewed/figures/0206-001-1.png)

图 2.31　增量 Δy 与微分 dy。

线性近似：微分学中值定理给出了对“误差”大小更精确的估计，即线性函数（代表切线）与 函数 f(x) 之间的偏差。

对于介于 <img class="inline-scan" src="../notation/p0206/expr-0cb47161f391d5.png" alt="原书行内公式" width="44" height="40" style="width:0.523em;height:auto;vertical-align:0.008em"> 与 <img class="inline-scan" src="../notation/p0206/expr-644aa4ba2cc8f2.png" alt="原书行内公式" width="207" height="74" style="width:2.459em;height:auto;vertical-align:-0.135em"> 之间的某个 <img class="inline-scan" src="../notation/p0206/expr-bed3745b5c1208.png" alt="原书行内公式" width="39" height="74" style="width:0.463em;height:auto;vertical-align:-0.146em">，我们有

[![原书公式，第 181 页](../scans/zh-display/p0206-b002-1.png)](../scans/zh-display/p0206-b002-1.png)

从而

[![原书图文，第 181 页](../../scans/p0206/b003.png)](../../scans/p0206/b003.png)

如果，如在应用中通常那样，函数 <img class="inline-scan" src="../../scans/p0206/i003.png" alt="原书行内记号" width="171" height="80" style="width:2.032em;height:auto;vertical-align:-0.202em"> 本身具有导数 <img class="inline-scan" src="../../scans/p0206/i004.png" alt="原书行内记号" width="204" height="81" style="width:2.424em;height:auto;vertical-align:-0.190em">，那么通过再次应用中值定理，我们可以发现

[![原书图文，第 181 页](../../scans/p0206/b004.png)](../../scans/p0206/b004.png)

其中 <img class="inline-scan" src="../notation/p0206/m001.png" alt="原书行内记号" width="43" height="61" style="width:0.511em;height:auto;vertical-align:-0.243em"> 介于 <img class="inline-scan" src="../notation/p0206/m002.png" alt="原书行内记号" width="44" height="40" style="width:0.523em;height:auto;vertical-align:0.019em"> 与 <img class="inline-scan" src="../notation/p0206/m003.png" alt="原书行内记号" width="39" height="72" style="width:0.463em;height:auto;vertical-align:-0.124em"> 之间，因此也介于

[![原书公式，第 181 页](../scans/zh-display/p0206-b005-1.png)](../scans/zh-display/p0206-b005-1.png)

<img class="inline-scan" src="../notation/p0206/expr-3355c59557728e.png" alt="原书行内公式" width="44" height="42" style="width:0.523em;height:auto;vertical-align:0.007em"> 与 <img class="inline-scan" src="../notation/p0206/expr-fce0c1162bddbf.png" alt="原书行内公式" width="227" height="74" style="width:2.697em;height:auto;vertical-align:-0.112em">由此得到下式，其中 M 是 f 的二阶导数的绝对值在区间 [x, x + h] 上的任一上界。于是，|εh| 衡量 f(x + h) 与线性函数 f(x) + hf′(x) 的偏差，它不超过 Mh²。当然，除非 f′(x) 恰好为零，只要 h 充分小，Mh² 的量级就远小于 f′(x)h。这样在一个小区间内用一个线性函数逼近一个函数

<a id="page-207"></a>

## 第 182 页

[原始扫描页](../../scans/p0207.png)

这一点对于实际应用和深入研究数学分析都十分重要。以后的章节还将讨论这个问题，并顺便导出更好的估计 |Eₕ| ≤ ½Mh²。

**插值**

＊当 一个函数 <img class="inline-scan" src="../notation/p0207/m003.png" alt="原书行内记号" width="152" height="81" style="width:1.754em;height:auto;vertical-align:-0.223em"> 可由数值表来描述，<img class="inline-scan" src="../notation/p0207/m004.png" alt="原书行内记号" width="60" height="84" style="width:0.692em;height:auto;vertical-align:-0.246em"> 通常通过线性插值来确定，其自变量 <img class="inline-scan" src="../notation/p0207/m005.png" alt="原书行内记号" width="46" height="42" style="width:0.531em;height:auto;vertical-align:0.019em"> 介于那些 <img class="inline-scan" src="../notation/p0207/m006.png" alt="原书行内记号" width="59" height="81" style="width:0.681em;height:auto;vertical-align:-0.224em"> 已列出值的自变量之间。这一过程也对应于用线性函数替换函数 <img class="inline-scan" src="../notation/p0207/m007.png" alt="原书行内记号" width="59" height="80" style="width:0.681em;height:auto;vertical-align:-0.212em"> 在……

[![图 2.32](../scans/zh-reviewed/figures/0207-002-1.png)](../scans/zh-reviewed/figures/0207-002-1.png)

区间。在此情况下，线性函数的图形由图 2.32 给出。线性插值。

用割线而非曲线上的切线。例如，若在两点已知 f 的值<img class="inline-scan" src="../notation/p0207/m008.png" alt="原书行内记号" width="43" height="44" style="width:0.496em;height:auto;vertical-align:-0.039em">且<img class="inline-scan" src="../notation/p0207/m009.png" alt="原书行内记号" width="62" height="77" style="width:0.715em;height:auto;vertical-align:-0.178em">我们替换<img class="inline-scan" src="../notation/p0207/m010.png" alt="原书行内记号" width="151" height="83" style="width:1.742em;height:auto;vertical-align:-0.212em">对于中间值<img class="inline-scan" src="../notation/p0207/m011.png" alt="原书行内记号" width="44" height="42" style="width:0.508em;height:auto;vertical-align:-0.004em">通过表达式

[![原书公式，第 182 页](../scans/zh-display/p0207-b003-1.png)](../scans/zh-display/p0207-b003-1.png)

这个表达式是 x 的线性函数，在区间的端点 x = a 和 x = b 处都给出 f 的正确值（见图 2.32）。这里同样可以用微分中值定理估计近似的误差。

有

[![原书公式，第 182 页](../scans/zh-display/p0207-b004-1.png)](../scans/zh-display/p0207-b004-1.png)

由于 ξ₁ 在 a 与 x 之间，它也在 a 与 b 之间；ξ₂ 同样在这一范围内。再次应用微分中值定理，便得到下页的等式。

<a id="page-208"></a>

## 第 183 页

[原始扫描页](../../scans/p0208.png)

微积分则给出

[![原书公式，第 183 页](../scans/zh-display/p0208-b001-1.png)](../scans/zh-display/p0208-b001-1.png)

[![原书公式，第 183 页](../scans/zh-display/p0208-b001-2.png)](../scans/zh-display/p0208-b001-2.png)

其中 <img class="inline-scan" src="../notation/p0208/m001.png" alt="原书行内记号" width="43" height="61" style="width:0.501em;height:auto;vertical-align:-0.238em"> 介于 <img class="inline-scan" src="../notation/p0208/m002.png" alt="原书行内记号" width="65" height="81" style="width:0.757em;height:auto;vertical-align:-0.214em"> 与 <img class="inline-scan" src="../notation/p0208/m003.png" alt="原书行内记号" width="66" height="80" style="width:0.769em;height:auto;vertical-align:-0.203em"> 之间，因而也介于 <img class="inline-scan" src="../notation/p0208/m004.png" alt="原书行内记号" width="44" height="44" style="width:0.513em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0208/m005.png" alt="原书行内记号" width="61" height="65" style="width:0.711em;height:auto;vertical-align:-0.028em"> 之间。因此，设 <img class="inline-scan" src="../notation/p0208/m006.png" alt="原书行内记号" width="86" height="61" style="width:1.002em;height:auto;vertical-align:-0.005em"> 为 <img class="inline-scan" src="../notation/p0208/m007.png" alt="原书行内记号" width="122" height="90" style="width:1.421em;height:auto;vertical-align:-0.273em"> 在区间 <img class="inline-scan" src="../notation/p0208/m008.png" alt="原书行内记号" width="196" height="80" style="width:2.284em;height:auto;vertical-align:-0.214em"> 上的一个上界，则可得：再次，<img class="inline-scan" src="../notation/p0208/m009.png" alt="原书行内记号" width="59" height="79" style="width:0.687em;height:auto;vertical-align:-0.190em"> 与其线性逼近的偏差可由区间的长度的平方来估计。

作为数值例子，我们从弧度制的三角函数表中取下列数值

[![原书图文，第 183 页](../../scans/p0208/b002.png)](../../scans/p0208/b002.png)

其中误差不超过 <img class="inline-scan" src="../../scans/p0208/i005.png" alt="原书行内记号" width="284" height="62" style="width:3.309em;height:auto;vertical-align:-0.023em">。若欲推导中间自变量 <img class="inline-scan" src="../../scans/p0208/i006.png" alt="原书行内记号" width="206" height="75" style="width:2.400em;height:auto;vertical-align:-0.163em"> 处的正弦函数值，通过线性插值得到

[![原书公式，第 183 页](../scans/zh-display/p0208-b003-1.png)](../scans/zh-display/p0208-b003-1.png)

对于函数 <a class="formula-context" data-focus="0.25301,0.31273,0.42297,0.48910" href="../../scans/p0208/b003.png" aria-label="在原书图中定位此式">见原式</a>，其一阶导数为 <a class="formula-context" data-focus="0.73445,0.31273,0.92642,0.48910" href="../../scans/p0208/b003.png" aria-label="在原书图中定位此式">见原式</a>，二阶导数为 导数 f‴(x) = −sin x。显然，<img class="inline-scan" src="../notation/p0208/m011.png" alt="原书行内记号" width="408" height="89" style="width:4.753em;height:auto;vertical-align:-0.284em">，因此由线性插值法求得的 <img class="inline-scan" src="../notation/p0208/m012.png" alt="原书行内记号" width="306" height="64" style="width:3.565em;height:auto;vertical-align:-0.040em"> 的误差不会超过 <img class="inline-scan" src="../notation/p0208/m013.png" alt="原书行内记号" width="754" height="94" style="width:8.784em;height:auto;vertical-align:-0.214em">。在此误差估计中，还必须加上因查表值舍入及插值过程引起的可能误差。

我们可以将线性插值所得的值与用其在……处的切线代替正弦曲线所得的值进行比较。

点 <img class="inline-scan" src="../notation/p0208/expr-e59e4bb64ebe1d.png" alt="原书行内公式" width="331" height="64" style="width:3.856em;height:auto;vertical-align:-0.015em">，查表得 <img class="inline-scan" src="../notation/p0208/expr-a2353c88f4e6d5.png" alt="原书行内公式" width="1033" height="84" style="width:12.035em;height:auto;vertical-align:-0.214em">，我们发现

[![原书图文，第 183 页](../../scans/p0208/b006.png)](../../scans/p0208/b006.png)

顺便一提，<img class="inline-scan" src="../../scans/p0208/i010.png" alt="原书行内记号" width="310" height="63" style="width:3.612em;height:auto;vertical-align:-0.035em"> 的精确值，保留六位有效数字为

[![原书图文，第 183 页](../../scans/p0208/b007.png)](../../scans/p0208/b007.png)

是 <img class="inline-scan" src="../notation/p0208/m014.png" alt="原书行内记号" width="330" height="64" style="width:3.875em;height:auto;vertical-align:-0.052em"> <img class="inline-scan" src="../../scans/p0208/i011.png" alt="原书行内记号" width="65" height="60" style="width:0.765em;height:auto;vertical-align:0.012em"> 关于应用于自然科学的评论 在将数学应用于自然现象时，我们从未处理精确已知的量。一个长度是否恰好为一米，这是一个无法通过任何实验决定的问题，因此也就没有物理意义。此外，断言一个物质杆的长度是有理数或无理数，也没有直接的物理意义；我们总是可以用任何想要的精度来测量它。

<a id="page-209"></a>

## 第 184 页

[原始扫描页](../../scans/p0209.png)

都可以用有理数以任意精度来近似表示。唯一有实际意义的问题是，能否用分母比较小的有理数来作这样的测量。正如在“精确数学”的严格意义下追问一个数究竟是有理数还是无理数并没有物理意义，在应用中实施极限过程通常也只是一种数学理想化。

这种理想化具有极大的实际意义，因为它使解析表达式从根本上变得更简单，也更易于处理。例如，瞬时速度只是某一确定时刻的函数。和使用两个不同时刻之间的平均速度相比，使用瞬时速度的概念要简单方便得多。如果没有这种理想化，任何关于自然的科学研究都会陷入难以克服的繁复之中，从一开始就寸步难行。

这里无意从哲学上讨论数学与实在的关系。不过，为了更好地理解理论，需要强调的是：在应用中，只要各个差量小到足以保证所需的近似精度，我们就可以用差商代替导数，也可以反过来用导数代替差商。因此，物理学家、生物学家、工程师以及其他在实践中使用这些概念的人，都可以在各自的精度范围内把差商和导数视为相等。自变量的增量 <i>h</i> = <i>dx</i> 越小，就越能用微分 <i>dy</i> = <i>hf</i>′(<i>x</i>) 精确地表示增量 Δ<i>y</i> = <i>f</i>(<i>x</i> + <i>h</i>) − <i>f</i>(<i>x</i>)。只要明确自己始终处在问题所要求的精度范围之内，甚至可以把 <i>dx</i> = <i>h</i> 和 <i>dy</i> = <i>hf</i>′(<i>x</i>) 称作“无穷小”。这些“物理上的无穷小”有精确的含义。它们是变量，取有限而非零的值，并且取得对于当前研究来说足够小，例如小于某个波长的一小部分，或小于原子中两个电子之间的距离。一般来说，就是小于所要求的精度。

### 2.9 积分、原函数与微积分基本定理 {#chapter-02-s9}

#### a. 积分的导数

如前所述，积分和微分之间的联系是微积分学的基石。

<a id="page-210"></a>

## 第 185 页

[原始扫描页](../../scans/p0210.png)

回顾[第 2.4 节](chapter-02.md#chapter-02-s4)，连续函数 <i>f</i>(<i>x</i>) 的不定积分是积分上限的函数 φ(<i>x</i>)，由下式定义：

[![φ(x) 是从 α 到 x 对 f(u) 所作的积分。](../scans/zh-reviewed/d210-1.png)](../scans/zh-reviewed/d210-1.png)

其中 α 是 <i>f</i> 定义域中的任意一点。现在来证明下述定理。

**微积分基本定理（第一部分）**　连续函数 <i>f</i>(<i>x</i>) 的不定积分 φ(<i>x</i>) 总有导数 φ′(<i>x</i>)，并且

[![φ′(x) = f(x)。](../scans/zh-reviewed/d210-2.png)](../scans/zh-reviewed/d210-2.png)

也就是说，对连续函数的不定积分求导，总会得到原来的被积函数：

[![以 x 为上限对 f(u) 积分，再对 x 求导，得到 f(x)。](../scans/zh-reviewed/d210-3.png)](../scans/zh-reviewed/d210-3.png)

**求导与积分互为逆运算**，这是微积分学的基本事实。其证明可直接由积分中值定理得到。根据中值定理，对 <i>f</i> 的定义域中任意的 <i>x</i> 和 <i>x</i> + <i>h</i>，有

[![φ(x + h) − φ(x) 等于从 x 到 x + h 的积分，亦等于 h f(ξ)。](../scans/zh-reviewed/d210-4.png)](../scans/zh-reviewed/d210-4.png)

其中 ξ 位于以 <i>x</i> 和 <i>x</i> + <i>h</i> 为端点的区间内。当 <i>h</i> 趋于零时，ξ 必定趋于 <i>x</i>。由于 <i>f</i> 连续，于是

[![当 h 趋于零时，φ 的差商的极限等于 f(ξ) 的极限，即 f(x)。](../scans/zh-reviewed/d210-5.png)](../scans/zh-reviewed/d210-5.png)

所以 φ′(<i>x</i>) = <i>f</i>(<i>x</i>)，定理得证。

**应用。** （a）我们可以用这个定理求出先前介绍的若干函数的导数。对 <i>x</i> > 0，自然对数是用不定积分定义的：

[![log x 等于从 1 到 x 对 1/u 所作的积分。](../scans/zh-reviewed/d210-6.png)](../scans/zh-reviewed/d210-6.png)

立即得到

[![log x 的导数等于 1/x。](../scans/zh-reviewed/d210-7.png)](../scans/zh-reviewed/d210-7.png)

<a id="page-211"></a>

## 第 186 页

[原始扫描页](../../scans/p0211.png)

（b）更一般地，以任意 <i>a</i> 为底的对数可以写成

[![以 a 为底的 x 的对数等于 log x 除以 log a。](../scans/zh-reviewed/d211-1.png)](../scans/zh-reviewed/d211-1.png)

应用常数与函数相乘的求导法则，得到

[![以 a 为底的 x 的对数对 x 的导数等于 1/(x log a)。](../scans/zh-reviewed/d211-2.png)](../scans/zh-reviewed/d211-2.png)

（c）当指数 α 是整数，或者更一般地，是有理数时，我们已经得到

[![x 的 α 次幂对 x 的导数等于 α 乘以 x 的 α−1 次幂。](../scans/zh-reviewed/d211-3.png)](../scans/zh-reviewed/d211-3.png)

现在可以把这个公式推广到任意的 α。为此，回顾积分公式

[![从 a 到 b 对 u 的 β 次幂积分的公式。](../scans/zh-reviewed/d211-4.png)](../scans/zh-reviewed/d211-4.png)

我们已经对任意正数 <i>a</i>、<i>b</i> 以及任意 β ≠ −1 证明了这个公式。把其中的上限 <i>b</i> 换成变量 <i>x</i>，两边对 <i>x</i> 求导，就得到，对 <i>x</i> > 0，

[![x 的 β 次幂等于对积分公式右端求导的结果。](../scans/zh-reviewed/d211-5.png)](../scans/zh-reviewed/d211-5.png)

运用和的求导法则以及常数乘函数的求导法则，可把这个结果写为

[![x 的 β 次幂等于 x 的 β+1 次幂的导数除以 β+1。](../scans/zh-reviewed/d211-6.png)](../scans/zh-reviewed/d211-6.png)

用 α 代替 β + 1，就得到公式

[![x 的 α 次幂的求导公式。](../scans/zh-reviewed/d211-7.png)](../scans/zh-reviewed/d211-7.png)

对所有 β ≠ −1，也就是对所有 α ≠ 0，这个公式都成立。对 α = 0 它显然也成立，因为此时 <i>x</i><sup>α</sup> = 1，而常数的导数等于零。

#### b. 原函数及其与积分的关系

*求导的逆运算*

基本定理表明，函数 <i>f</i>(<i>x</i>) 的不定积分 φ(<i>x</i>)，也就是以变量 <i>x</i> 为上限的积分，

<a id="page-212"></a>

## 第 187 页

[原始扫描页](../../scans/p0212.png)

是以下问题的解：给定 f(x) 确定一个函数 <img class="inline-scan" src="../notation/p0212/m001.png" alt="原书行内记号" width="149" height="81" style="width:1.824em;height:auto;vertical-align:-0.237em">，使得

[![原书公式，第 187 页](../scans/zh-display/p0212-b001-1.png)](../scans/zh-display/p0212-b001-1.png)

这个问题要求我们逆转求导的过程。在数学的许多部分中都会出现这类逆问题，而我们此前已发现，逆问题是生成新概念的一种富有成效的数学方法。（例如，自然数概念的初次扩展源于对某些算术基本运算求逆的愿望。同样，通过对已知函数求逆，也获得了新的函数类。）

任何满足 <img class="inline-scan" src="../../scans/p0212/i003.png" alt="原书行内记号" width="433" height="81" style="width:4.996em;height:auto;vertical-align:-0.208em"> 的函数 <img class="inline-scan" src="../../scans/p0212/i002.png" alt="原书行内记号" width="147" height="79" style="width:1.696em;height:auto;vertical-align:-0.208em"> 称为原函数。

f(x) 或简称为原函数 f(x)；这种术语暗示 函数 f(x) 是由 <img class="inline-scan" src="../notation/p0212/m005.png" alt="原书行内记号" width="169" height="82" style="width:1.950em;height:auto;vertical-align:-0.224em"> 导出的。然而，求导的逆运算或寻找原函数的问题，乍看之下与积分问题有着截然不同的性质。不过，微积分基本定理的第一部分断言如下：

每一个不定积分 函数 f(x) 的原函数 ϕ(x) 是 原函数 f(x) 然而，这一结果并未完全解决寻找原函数的问题。因为我们尚未知道是否已找到该问题的全部解。关于原函数全体集合的问题，由下述定理给出答案，该定理有时被称为微积分基本定理的第二部分。两个原函数之差 <img class="inline-scan" src="../notation/p0212/m008.png" alt="原书行内记号" width="175" height="82" style="width:2.143em;height:auto;vertical-align:-0.237em"> 与 F₂(x) 是同一个函数 f(x)，则它总是 <img class="inline-scan" src="../notation/p0212/m011.png" alt="原书行内记号" width="44" height="44" style="width:0.539em;height:auto;vertical-align:-0.028em"> 常数。

[![原书图文，第 187 页](../../scans/p0212/b004.png)](../../scans/p0212/b004.png)

因此，从任何一个原函数 F(x)，我们 可以得到所有的其他函数。

[![原书图文，第 187 页](../../scans/p0212/b005.png)](../../scans/p0212/b005.png)

通过适当选取常数 <img class="inline-scan" src="../../scans/p0212/i011.png" alt="原书行内记号" width="53" height="43" style="width:0.649em;height:auto;vertical-align:-0.012em">，反之，对于常数 <a class="formula-context" data-focus="0.13911,0.00086,0.15329,0.49086" href="../../scans/p0212/b006.png" aria-label="在原书图中定位此式">见原式</a> 的每一个值，表达式 <img class="inline-scan" src="../notation/p0212/expr-a95426a44a0e6a.png" alt="原书行内公式" width="613" height="82" style="width:7.506em;height:auto;vertical-align:-0.213em"> 表示 <img class="inline-scan" src="../notation/p0212/expr-dc45440f3df975.png" alt="原书行内公式" width="44" height="45" style="width:0.539em;height:auto;vertical-align:-0.030em"> 原函数。

显然，对于常数 <img class="inline-scan" src="../../scans/p0212/i013.png" alt="原书行内记号" width="36" height="42" style="width:0.415em;height:auto;vertical-align:-0.012em"> 的任意值，只要 <img class="inline-scan" src="../../scans/p0212/i015.png" alt="原书行内记号" width="147" height="79" style="width:1.696em;height:auto;vertical-align:-0.185em"> 本身是原函数，那么 <img class="inline-scan" src="../../scans/p0212/i014.png" alt="原书行内记号" width="311" height="79" style="width:3.588em;height:auto;vertical-align:-0.208em"> 也就是原函数。因为我们有

[![原书图文，第 187 页](../../scans/p0212/b007.png)](../../scans/p0212/b007.png)

<a id="page-213"></a>

## 第 188 页

[原始扫描页](../../scans/p0213.png)

因此，要完成我们定理的证明，只需证明两个原函数 <img class="inline-scan" src="../notation/p0213/m001.png" alt="原书行内记号" width="175" height="83" style="width:2.039em;height:auto;vertical-align:-0.249em"> 和 <img class="inline-scan" src="../notation/p0213/m002.png" alt="原书行内记号" width="172" height="82" style="width:2.004em;height:auto;vertical-align:-0.226em"> 之差恒为常数。为此，我们考虑它们的差

[![原书公式，第 188 页](../scans/zh-display/p0213-b002-1.png)](../scans/zh-display/p0213-b002-1.png)

显然，

[![原书公式，第 188 页](../scans/zh-display/p0213-b002-3.png)](../scans/zh-display/p0213-b002-3.png)

然而，我们在 [第 178 页](chapter-02.md#page-203) 页通过微分学的中值定理证明了：若一函数在某一区间内处处导数为零，则该函数为常数。因此，<img class="inline-scan" src="../../scans/p0213/i002.png" alt="原书行内记号" width="150" height="80" style="width:1.748em;height:auto;vertical-align:-0.210em"> 为常数 <img class="inline-scan" src="../../scans/p0213/i003.png" alt="原书行内记号" width="54" height="54" style="width:0.629em;height:auto;vertical-align:-0.163em">，定理得证。

结合上述两部分，我们现在可以表述如下：

微积分基本定理。每一个由连续函数 <img class="inline-scan" src="../../scans/p0213/i005.png" alt="原书行内记号" width="151" height="80" style="width:1.849em;height:auto;vertical-align:-0.220em"> 给出的原函数 F(x) 都可以表示为

[![原书图文，第 188 页](../../scans/p0213/b004.png)](../../scans/p0213/b004.png)

其中 <img class="inline-scan" src="../notation/p0213/m004.png" alt="原书行内记号" width="38" height="44" style="width:0.465em;height:auto;vertical-align:-0.054em"> 与 <img class="inline-scan" src="../notation/p0213/m005.png" alt="原书行内记号" width="42" height="44" style="width:0.514em;height:auto;vertical-align:-0.042em"> 为常数，反之，对任意选取的 <img class="inline-scan" src="../notation/p0213/m006.png" alt="原书行内记号" width="43" height="45" style="width:0.527em;height:auto;vertical-align:-0.077em"> 与 <img class="inline-scan" src="../notation/p0213/m007.png" alt="原书行内记号" width="37" height="44" style="width:0.453em;height:auto;vertical-align:-0.065em"> 的常数值，任意地¹ 该表达式始终表示 <img class="inline-scan" src="../notation/p0213/m009.png" alt="原书行内记号" width="43" height="44" style="width:0.527em;height:auto;vertical-align:-0.041em"> 原函数。

**记号**　人们也许会猜想，通常可以略去常数 c，因为改变下限 a 只会使原函数增加一个常数。依这种想法，所有原函数都可由不定积分得到。但若略去 c，常常就无法得到所有原函数。以 f(x) = 0 为例，不论下限如何选取，不定积分总是零，而任何常数却都是 f(x) = 0 的原函数。再看函数 f(x) = √x，它只对非负的 x 有定义。其不定积分为

[![原书图文，第 188 页](../../scans/p0213/b006.png)](../../scans/p0213/b006.png)

可见，无论怎样选取下限 a，不定积分 ϕ(x) 都只能由 (2/3)x<sup>3/2</sup> 加上一个非正的常数 −(2/3)a<sup>3/2</sup> 得到。然而，像 (2/3)x<sup>3/2</sup> + 1 这样的函数也是 √x 的原函数。因此，原函数的一般表达式中不能略去任意的加法常数。

只要 <img class="inline-scan" src="../../scans/p0213/i023.png" alt="原书行内记号" width="34" height="35" style="width:0.464em;height:auto;vertical-align:-0.027em"> 位于定义域外，<img class="inline-scan" src="../../scans/p0213/i022.png" alt="原书行内记号" width="22" height="31" style="width:0.300em;height:auto;vertical-align:0.259em"> 就……

<a id="page-214"></a>

## 第 189 页

[原始扫描页](../../scans/p0214.png)

我们所得出的关系表明，应当扩展不定积分的概念，使其包含所有的原函数。

此后，我们将把形如<a class="formula-context" data-focus="0.81663,0.00000,0.97478,0.33490" href="../../scans/p0214/b001.png" aria-label="在原书图中定位此式">见原式</a><a class="formula-context" data-focus="0.01185,0.50115,0.19507,0.83560" href="../../scans/p0214/b001.png" aria-label="在原书图中定位此式">见原式</a>不定积分的f(x)，于是将<img class="inline-scan" src="../notation/p0214/expr-b8e28345f3a295.png" alt="原书行内公式" width="83" height="44" style="width:0.996em;height:auto;vertical-align:-0.016em">不能将原函数与不定积分加以区分。尽管如此，若读者要正确理解这些概念之间的相互关系，就必须牢记：最初，积分与微分求逆是两回事，而正是了解它们之间的关系，才赋予我们将“不定积分”这一术语用于原函数的权利。

通常使用一种若不加以说明便不够清晰的记号：我们写下

[![原书公式，第 189 页](../scans/zh-display/p0214-b002-1.png)](../scans/zh-display/p0214-b002-1.png)

[![原书公式，第 189 页](../scans/zh-display/p0214-b002-2.png)](../scans/zh-display/p0214-b002-2.png)

当我们意指函数 <img class="inline-scan" src="../notation/p0214/m001.png" alt="原书行内记号" width="148" height="81" style="width:1.758em;height:auto;vertical-align:-0.241em"> 具有如下形式时，即对于适定的常数 <img class="inline-scan" src="../notation/p0214/m002.png" alt="原书行内记号" width="37" height="44" style="width:0.440em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0214/m003.png" alt="原书行内记号" width="61" height="55" style="width:0.725em;height:auto;vertical-align:-0.158em">，省略上限 <img class="inline-scan" src="../notation/p0214/m004.png" alt="原书行内记号" width="63" height="57" style="width:0.749em;height:auto;vertical-align:-0.182em">、下限 <img class="inline-scan" src="../../scans/p0214/i003.png" alt="原书行内记号" width="42" height="42" style="width:0.499em;height:auto;vertical-align:-0.012em"> 以及加法常数 <img class="inline-scan" src="../../scans/p0214/i004.png" alt="原书行内记号" width="34" height="41" style="width:0.404em;height:auto;vertical-align:-0.012em">，并用字母 <img class="inline-scan" src="../../scans/p0214/i005.png" alt="原书行内记号" width="43" height="39" style="width:0.511em;height:auto;vertical-align:0.024em"> 表示积分变量。严格来说，当然，在积分变量与上限 <img class="inline-scan" src="../../scans/p0214/i006.png" alt="原书行内记号" width="42" height="38" style="width:0.499em;height:auto;vertical-align:0.012em">（它是 <img class="inline-scan" src="../../scans/p0214/i007.png" alt="原书行内记号" width="164" height="77" style="width:1.949em;height:auto;vertical-align:-0.214em"> 中的自变量）使用同一个字母表示时，存在轻微的不一致性。在使用时

符号 <img class="inline-scan" src="../notation/p0214/expr-ba77bc714deb6c.png" alt="原书行内公式" width="307" height="91" style="width:3.648em;height:auto;vertical-align:-0.289em"> 我们绝不能忽视与之相关的歧义性，即该符号始终表示一个

仅关于原函数的。公式 <img class="inline-scan" src="../notation/p0214/expr-ee2160b9ecdc84.png" alt="原书行内公式" width="574" height="93" style="width:6.820em;height:auto;vertical-align:-0.314em"> 仅仅是书写关系的一种符号方式。

[![原书图文，第 189 页](../../scans/p0214/b005.png)](../../scans/p0214/b005.png)

<img class="inline-scan" src="../notation/p0214/m005.png" alt="原书行内记号" width="58" height="44" style="width:0.703em;height:auto;vertical-align:-0.017em"> 原函数在计算定积分中的应用 假设已知函数 f(x) 的一个原函数 <img class="inline-scan" src="../../scans/p0214/i010.png" alt="原书行内记号" width="145" height="79" style="width:1.723em;height:auto;vertical-align:-0.214em">，并且我们想要计算定积分 <a class="formula-context" data-focus="0.82052,0.10546,0.96757,0.30626" href="../../scans/p0214/b006.png" aria-label="在原书图中定位此式">见原式</a>。我们知道不定积分

[![原书公式，第 189 页](../scans/zh-display/p0214-b006-1.png)](../scans/zh-display/p0214-b006-1.png)

<a id="page-215"></a>

## 第 190 页

[原始扫描页](../../scans/p0215.png)

它也是 <img class="inline-scan" src="../../scans/p0215/i001.png" alt="原书行内记号" width="173" height="79" style="width:2.118em;height:auto;vertical-align:-0.220em"> 的原函数，因此只能与 <img class="inline-scan" src="../../scans/p0215/i002.png" alt="原书行内记号" width="149" height="81" style="width:1.824em;height:auto;vertical-align:-0.208em"> 相差一个加法常数。因此

[![原书图文，第 190 页](../../scans/p0215/b001.png)](../../scans/p0215/b001.png)

并且加法常数 <img class="inline-scan" src="../../scans/p0215/i003.png" alt="原书行内记号" width="36" height="42" style="width:0.441em;height:auto;vertical-align:-0.024em"> 可以立即确定，因为不定

积分 <a class="formula-context" data-focus="0.13096,0.15185,0.35499,0.39088" href="../../scans/p0215/b002.png" aria-label="在原书图中定位此式">见原式</a> 在 <img class="inline-scan" src="../notation/p0215/expr-f596499858973f.png" alt="原书行内公式" width="229" height="50" style="width:2.804em;height:auto;vertical-align:-0.028em"> 处必须取值为零。因此，我们得到 <a class="formula-context" data-focus="0.18164,0.51263,0.48040,0.75165" href="../../scans/p0215/b002.png" aria-label="在原书图中定位此式">见原式</a>，由此推出 <img class="inline-scan" src="../notation/p0215/expr-dfc69a10a0417e.png" alt="原书行内公式" width="390" height="81" style="width:4.776em;height:auto;vertical-align:-0.189em"> 和 <a class="formula-context" data-focus="0.89201,0.51263,0.98890,0.75165" href="../../scans/p0215/b002.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0215/m001.png" alt="原书行内记号" width="452" height="83" style="width:5.650em;height:auto;vertical-align:-0.267em">。特别地，对于数值 <img class="inline-scan" src="../notation/p0215/m002.png" alt="原书行内记号" width="212" height="66" style="width:2.650em;height:auto;vertical-align:-0.029em">，我们有基本公式

[![原书公式，第 190 页](../scans/zh-display/p0215-b003-1.png)](../scans/zh-display/p0215-b003-1.png)

[![原书公式，第 190 页](../scans/zh-display/p0215-b003-2.png)](../scans/zh-display/p0215-b003-2.png)

[![原书公式，第 190 页](../scans/zh-display/p0215-b003-3.png)](../scans/zh-display/p0215-b003-3.png)

因此，若 F(x) 是连续函数 f(x) 的任意原函数，则 f(x) 自 a 到 b 的定积分等于差值 F(b) − F(a)。如果我们采用关系式 <a class="formula-context" data-focus="0.36216,0.66268,0.53756,0.73490" href="../../scans/p0215/b003.png" aria-label="在原书图中定位此式">见原式</a>，那么基本定理的这一推论可以写成如下形式：此时 <img class="inline-scan" src="../../scans/p0215/i004.png" alt="原书行内记号" width="147" height="79" style="width:1.800em;height:auto;vertical-align:-0.233em"> 可以是任何具有连续导数 <img class="inline-scan" src="../../scans/p0215/i005.png" alt="原书行内记号" width="190" height="82" style="width:2.327em;height:auto;vertical-align:-0.233em"> 的函数，并且我们采用具有启发性的符号记号 <img class="inline-scan" src="../../scans/p0215/i006.png" alt="原书行内记号" width="279" height="80" style="width:3.416em;height:auto;vertical-align:-0.196em">。

莱布尼茨的 <img class="inline-scan" src="../notation/p0215/m008.png" alt="原书行内记号" width="277" height="84" style="width:3.327em;height:auto;vertical-align:-0.257em">。

在应用我们的规则时，我们常用竖线来表示端点处值的差，写作

[![原书图文，第 190 页](../../scans/p0215/b005.png)](../../scans/p0215/b005.png)

我们可以将 <img class="inline-scan" src="../../scans/p0215/i007.png" alt="原书行内记号" width="134" height="79" style="width:1.641em;height:auto;vertical-align:-0.245em"> 写成如下形式：

[![原书图文，第 190 页](../../scans/p0215/b006.png)](../../scans/p0215/b006.png)

回顾函数在区间 [第 141 页](chapter-02.md#page-166)， 上平均值的定义，此时规则指出：由点 <img class="inline-scan" src="../notation/p0215/m011.png" alt="原书行内记号" width="44" height="44" style="width:0.550em;height:auto;vertical-align:-0.030em"> 和 <img class="inline-scan" src="../notation/p0215/m012.png" alt="原书行内记号" width="42" height="64" style="width:0.525em;height:auto;vertical-align:-0.030em"> 构造的函数 <img class="inline-scan" src="../notation/p0215/m010.png" alt="原书行内记号" width="148" height="81" style="width:1.850em;height:auto;vertical-align:-0.243em"> 的差商，等于函数 F(x) 在 在端点为 <img class="inline-scan" src="../notation/p0215/m013.png" alt="原书行内记号" width="43" height="45" style="width:0.527em;height:auto;vertical-align:-0.042em"> 和 <img class="inline-scan" src="../notation/p0215/m014.png" alt="原书行内记号" width="63" height="66" style="width:0.771em;height:auto;vertical-align:-0.042em"> 的区间上的导数的算术平均值。当我们考虑直线上质点的运动时，我们称距离的变化 <img class="inline-scan" src="../../scans/p0215/i014.png" alt="原书行内记号" width="34" height="43" style="width:0.416em;height:auto;vertical-align:-0.024em"> 除以时间的变化 <img class="inline-scan" src="../../scans/p0215/i015.png" alt="原书行内记号" width="25" height="51" style="width:0.306em;height:auto;vertical-align:0.024em">。

<a id="page-216"></a>

## 第 191 页

[原始扫描页](../../scans/p0216.png)

“平均速度”。我们现在看到，确实 <img class="inline-scan" src="../notation/p0216/m001.png" alt="原书行内记号" width="204" height="87" style="width:2.448em;height:auto;vertical-align:-0.257em"> 正是给定时间区间内速度 <img class="inline-scan" src="../../scans/p0216/i001.png" alt="原书行内记号" width="169" height="84" style="width:2.028em;height:auto;vertical-align:-0.216em"> 的平均值，前提是 <img class="inline-scan" src="../../scans/p0216/i002.png" alt="原书行内记号" width="24" height="51" style="width:0.288em;height:auto;vertical-align:-0.024em"> 为形成该平均值时所采用的自变量。

**两个中值定理之间的关系**

公式

[![原书公式，第 191 页](../scans/zh-display/p0216-b003-1.png)](../scans/zh-display/p0216-b003-1.png)

这一公式适用于任意连续函数 f 及其任一原函数 F，也清楚地表明了积分中值定理（第 141 页）与微分中值定理（第 173 页）之间的关系。对式 (33) 应用积分中值定理，得到

[![原书公式，第 191 页](../scans/zh-display/p0216-b004-1.png)](../scans/zh-display/p0216-b004-1.png)

因为 F 是 f 的原函数，所以可以用 F′(ξ) 代替 f(ξ)，从而得到函数 F 的微分中值定理。当然，这里要求 F 的导数连续，比微分中值定理的要求要强。后者只要求导数存在。

d. 例子

在第三章中，我们将广泛利用基本定理来计算积分。就现在而言，我们举例说明一种基于公式  的方法。

[![原书图文，第 191 页](../../scans/p0216/b006.png)](../../scans/p0216/b006.png)

通过一些例子。

在 [第 163 页](chapter-02.md#page-188) 中我们导出了公式

[![原书公式，第 191 页](../scans/zh-display/p0216-b007-1.png)](../scans/zh-display/p0216-b007-1.png)

对于正整数 <img class="inline-scan" src="../notation/p0216/m010.png" alt="原书行内记号" width="62" height="44" style="width:0.744em;height:auto;vertical-align:-0.029em">，该公式实际上是二项式定理的一个平凡推论，因为

[![原书图文，第 191 页](../../scans/p0216/b008.png)](../../scans/p0216/b008.png)

<a id="page-217"></a>

## 第 192 页

[原始扫描页](../../scans/p0217.png)

在 <img class="inline-scan" src="../notation/p0217/m001.png" alt="原书行内记号" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.040em"> 与 <img class="inline-scan" src="../notation/p0217/m002.png" alt="原书行内记号" width="42" height="65" style="width:0.489em;height:auto;vertical-align:-0.040em"> 之间积分，我们得到

[![原书公式，第 192 页](../scans/zh-display/p0217-b001-1.png)](../scans/zh-display/p0217-b001-1.png)

[![原书公式，第 192 页](../scans/zh-display/p0217-b001-2.png)](../scans/zh-display/p0217-b001-2.png)

将 <img class="inline-scan" src="../notation/p0217/m003.png" alt="原书行内记号" width="63" height="43" style="width:0.734em;height:auto;vertical-align:-0.016em"> 记为 <img class="inline-scan" src="../notation/p0217/m004.png" alt="原书行内记号" width="200" height="62" style="width:2.330em;height:auto;vertical-align:-0.028em">，我们便得到关于整数 <img class="inline-scan" src="../../scans/p0217/i002.png" alt="原书行内记号" width="248" height="74" style="width:2.889em;height:auto;vertical-align:-0.163em"> 的公式。该积分 <img class="inline-scan" src="../notation/p0217/m005.png" alt="原书行内记号" width="92" height="56" style="width:1.072em;height:auto;vertical-align:0.008em"> 表达式的推导比 [第 131 页](chapter-02.md#page-156) 中给出的更为简单，后者基于对区间 <img class="inline-scan" src="../../scans/p0217/i005.png" alt="原书行内记号" width="203" height="77" style="width:2.365em;height:auto;vertical-align:-0.198em"> 的几何分割；此外，结果现在实际上更为一般，因为我们不再需要假设

<img class="inline-scan" src="../notation/p0217/m006.png" alt="原书行内记号" width="42" height="43" style="width:0.489em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0217/m007.png" alt="原书行内记号" width="42" height="63" style="width:0.489em;height:auto;vertical-align:-0.028em"> 为正。

公式

[![原书公式，第 192 页](../scans/zh-display/p0217-b003-1.png)](../scans/zh-display/p0217-b003-1.png)

[![原书公式，第 192 页](../scans/zh-display/p0217-b003-2.png)](../scans/zh-display/p0217-b003-2.png)

在 [第 165 页](chapter-02.md#page-190) 页通过应用三角函数的加法公式并利用 <a class="formula-context" data-focus="0.39481,0.43142,0.62822,0.53706" href="../../scans/p0217/b003.png" aria-label="在原书图中定位此式">见原式</a> 得到。积分后我们立即得到。再次，从基本定理推导积分公式比从定积分作为和的极限的定义出发更为简单。

### 补充 连续函数定积分的存在性 {#chapter-02-s10}

我们尚未证明这样一个事实：函数 <img class="inline-scan" src="../../scans/p0217/i006.png" alt="原书行内记号" width="150" height="79" style="width:1.748em;height:auto;vertical-align:-0.186em"> 的积分。

在界限之间<img class="inline-scan" src="../notation/p0217/expr-e7c0b4e1a71150.png" alt="原书行内公式" width="44" height="44" style="width:0.513em;height:auto;vertical-align:-0.028em">且<img class="inline-scan" src="../notation/p0217/expr-6cfe4f267bb34e.png" alt="原书行内公式" width="323" height="80" style="width:3.763em;height:auto;vertical-align:-0.203em">存在，只要<img class="inline-scan" src="../notation/p0217/expr-e8cfa9b204b595.png" alt="原书行内公式" width="151" height="81" style="width:1.759em;height:auto;vertical-align:-0.214em">在闭区间上是连续的<img class="inline-scan" src="../../scans/p0217/i007.png" alt="原书行内记号" width="192" height="77" style="width:2.237em;height:auto;vertical-align:-0.175em">证明将主要基于一致

<img class="inline-scan" src="../notation/p0217/expr-9185814c08ac59.png" alt="原书行内公式" width="152" height="79" style="width:1.771em;height:auto;vertical-align:-0.191em"> 的连续性（参见 [第 41 页](chapter-01.md#page-66)）：对任意给定的正数 <img class="inline-scan" src="../notation/p0217/expr-ca52c7c46b9fee.png" alt="原书行内公式" width="31" height="36" style="width:0.361em;height:auto;vertical-align:0.019em">，<a class="formula-context" data-focus="0.96488,0.00000,0.97554,1.00000" href="../../scans/p0217/b007.png" aria-label="在原书图中定位此式">见原式</a> 在区间内任意两点 <img class="inline-scan" src="../notation/p0217/m012.png" alt="原书行内记号" width="39" height="73" style="width:0.454em;height:auto;vertical-align:-0.121em"> 和 <img class="inline-scan" src="../notation/p0217/m013.png" alt="原书行内记号" width="42" height="61" style="width:0.489em;height:auto;vertical-align:-0.226em"> 处的值之差的绝对值小于 <img class="inline-scan" src="../notation/p0217/m014.png" alt="原书行内记号" width="30" height="35" style="width:0.350em;height:auto;vertical-align:0.007em">，当且仅当 <img class="inline-scan" src="../notation/p0217/m015.png" alt="原书行内记号" width="39" height="73" style="width:0.454em;height:auto;vertical-align:-0.121em"> 和 <img class="inline-scan" src="../notation/p0217/m016.png" alt="原书行内记号" width="43" height="61" style="width:0.501em;height:auto;vertical-align:-0.226em"> 彼此足够接近时成立，其接近程度仅依赖于 <img class="inline-scan" src="../../scans/p0217/i010.png" alt="原书行内记号" width="32" height="36" style="width:0.373em;height:auto;vertical-align:0.035em">，而与 <img class="inline-scan" src="../../scans/p0217/i011.png" alt="原书行内记号" width="166" height="81" style="width:1.934em;height:auto;vertical-align:-0.221em"> 无关；换言之，存在一个

一致模 <img class="inline-scan" src="../notation/p0217/expr-2e724dfefcd10b.png" alt="原书行内公式" width="128" height="81" style="width:1.491em;height:auto;vertical-align:-0.191em">，使得 <img class="inline-scan" src="../notation/p0217/expr-93aa3851852788.png" alt="原书行内公式" width="615" height="89" style="width:7.165em;height:auto;vertical-align:-0.296em">，对于任何 <img class="inline-scan" src="../notation/p0217/expr-fa250315e64937.png" alt="原书行内公式" width="132" height="82" style="width:1.538em;height:auto;vertical-align:-0.203em"> 值，只要 <img class="inline-scan" src="../notation/p0217/expr-fc737e87e5b4fe.png" alt="原书行内公式" width="168" height="79" style="width:1.957em;height:auto;vertical-align:-0.168em"> 满足 <img class="inline-scan" src="../notation/p0217/expr-dd1d4a080047fe.png" alt="原书行内公式" width="437" height="83" style="width:5.091em;height:auto;vertical-align:-0.215em">。

<a id="page-218"></a>

## 第 193 页

[原始扫描页](../../scans/p0218.png)

作为积分的极限和定义，要求我们将区间 <img class="inline-scan" src="../notation/p0218/m001.png" alt="原书行内记号" width="168" height="79" style="width:1.957em;height:auto;vertical-align:-0.179em"> 通过逐点 <img class="inline-scan" src="../notation/p0218/m003.png" alt="原书行内记号" width="502" height="66" style="width:5.849em;height:auto;vertical-align:-0.238em"> 分割为 <img class="inline-scan" src="../notation/p0218/m002.png" alt="原书行内记号" width="42" height="43" style="width:0.489em;height:auto;vertical-align:-0.005em"> 部分，其中

<a class="formula-context" data-focus="0.01084,0.00000,0.19569,1.00000" href="../../scans/p0218/b001.png" aria-label="在原书图中定位此式">见原式</a> 与 <a class="formula-context" data-focus="0.31119,0.00000,0.45269,1.00000" href="../../scans/p0218/b001.png" aria-label="在原书图中定位此式">见原式</a> …… <img class="inline-scan" src="../notation/p0218/expr-e6604dbe3d9a90.png" alt="原书行内公式" width="191" height="74" style="width:2.225em;height:auto;vertical-align:-0.203em"> 设 <img class="inline-scan" src="../notation/p0218/expr-ba7418f3ccf75c.png" alt="原书行内公式" width="85" height="80" style="width:0.990em;height:auto;vertical-align:-0.203em"> 为 <img class="inline-scan" src="../../scans/p0218/i003.png" alt="原书行内记号" width="167" height="78" style="width:1.946em;height:auto;vertical-align:-0.186em"> 的一种特定划分，该划分由 <img class="inline-scan" src="../../scans/p0218/i004.png" alt="原书行内记号" width="39" height="41" style="width:0.454em;height:auto;vertical-align:0.000em"> 个小区间组成。细分的粗糙程度将由最大子区间的长度来衡量。

所得的细胞，即上述数量中的最大值。<a class="formula-context" data-focus="0.75604,0.00000,0.98427,1.00000" href="../../scans/p0218/b002.png" aria-label="在原书图中定位此式">见原式</a>我们将称之为“张”的<img class="inline-scan" src="../../scans/p0218/i005.png" alt="原书行内记号" width="101" height="76" style="width:1.177em;height:auto;vertical-align:-0.210em">由于一致连续性，同一格中任意两点的函数值之差小于<img class="inline-scan" src="../../scans/p0218/i008.png" alt="原书行内记号" width="32" height="36" style="width:0.373em;height:auto;vertical-align:0.012em">一旦跨度为<img class="inline-scan" src="../../scans/p0218/i009.png" alt="原书行内记号" width="83" height="76" style="width:0.967em;height:auto;vertical-align:-0.198em">小于<img class="inline-scan" src="../../scans/p0218/i010.png" alt="原书行内记号" width="311" height="79" style="width:3.623em;height:auto;vertical-align:-0.186em">基于细分的逼近和<img class="inline-scan" src="../../scans/p0218/i011.png" alt="原书行内记号" width="83" height="75" style="width:0.967em;height:auto;vertical-align:-0.198em">是通过选取一个值而获得的<img class="inline-scan" src="../notation/p0218/m004.png" alt="原书行内记号" width="60" height="81" style="width:0.699em;height:auto;vertical-align:-0.225em">在每个单元格中<img class="inline-scan" src="../../scans/p0218/i013.png" alt="原书行内记号" width="283" height="81" style="width:3.297em;height:auto;vertical-align:-0.221em">并且构成

[![原书图文，第 193 页](../../scans/p0218/b003.png)](../../scans/p0218/b003.png)

我们必须证明，对于一系列划分 <img class="inline-scan" src="../../scans/p0218/i014.png" alt="原书行内记号" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.221em">，当其跨度趋于零时，和 <img class="inline-scan" src="../../scans/p0218/i015.png" alt="原书行内记号" width="84" height="76" style="width:0.979em;height:auto;vertical-align:-0.210em"> 收敛于某个极限，我们将称该极限为……

记作 <a class="formula-context" data-focus="0.15299,0.23201,0.29124,0.74444" href="../../scans/p0218/b004.png" aria-label="在原书图中定位此式">见原式</a>，且该极限的值不依赖于子划分的特定选择及中间点的特定选择 <img class="inline-scan" src="../../scans/p0218/i016.png" alt="原书行内记号" width="79" height="79" style="width:0.920em;height:auto;vertical-align:-0.186em">。为了完成证明，我们首先比较属于两个子划分 <img class="inline-scan" src="../notation/p0218/m007.png" alt="原书行内记号" width="84" height="79" style="width:0.979em;height:auto;vertical-align:-0.225em"> 和 <img class="inline-scan" src="../notation/p0218/m008.png" alt="原书行内记号" width="96" height="83" style="width:1.118em;height:auto;vertical-align:-0.260em"> 的值 <img class="inline-scan" src="../notation/p0218/m005.png" alt="原书行内记号" width="85" height="78" style="width:0.990em;height:auto;vertical-align:-0.203em"> 与 <img class="inline-scan" src="../notation/p0218/m006.png" alt="原书行内记号" width="100" height="82" style="width:1.165em;height:auto;vertical-align:-0.249em">，其中 <img class="inline-scan" src="../../scans/p0218/i019.png" alt="原书行内记号" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.198em"> 的跨度小于 <img class="inline-scan" src="../notation/p0218/m009.png" alt="原书行内记号" width="39" height="66" style="width:0.454em;height:auto;vertical-align:-0.015em">。并且其中细分 <img class="inline-scan" src="../../scans/p0218/i021.png" alt="原书行内记号" width="96" height="81" style="width:1.118em;height:auto;vertical-align:-0.245em"> 是 <img class="inline-scan" src="../notation/p0218/m010.png" alt="原书行内记号" width="115" height="78" style="width:1.340em;height:auto;vertical-align:-0.202em"> 的“细化”，且 <img class="inline-scan" src="../notation/p0218/m011.png" alt="原书行内记号" width="75" height="78" style="width:0.874em;height:auto;vertical-align:-0.167em"> 中细分 <img class="inline-scan" src="../../scans/p0218/i023.png" alt="原书行内记号" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.221em"> 的所有点均包含于 <img class="inline-scan" src="../../scans/p0218/i024.png" alt="原书行内记号" width="117" height="81" style="width:1.363em;height:auto;vertical-align:-0.256em"> 的点之中。我们采用适当修改的记号

采用新的记号，

[![原书公式，第 193 页](../scans/zh-display/p0218-b005-2.png)](../scans/zh-display/p0218-b005-2.png)

其中取值<img class="inline-scan" src="../notation/p0218/m012.png" alt="原书行内记号" width="65" height="65" style="width:0.757em;height:auto;vertical-align:-0.261em">是细分点<img class="inline-scan" src="../notation/p0218/m013.png" alt="原书行内记号" width="118" height="84" style="width:1.375em;height:auto;vertical-align:-0.261em">其中<img class="inline-scan" src="../notation/p0218/m014.png" alt="原书行内记号" width="215" height="86" style="width:2.505em;height:auto;vertical-align:-0.249em"><img class="inline-scan" src="../notation/p0218/m015.png" alt="原书行内记号" width="345" height="66" style="width:4.251em;height:auto;vertical-align:-0.251em">且<img class="inline-scan" src="../notation/p0218/m016.png" alt="原书行内记号" width="67" height="62" style="width:0.825em;height:auto;vertical-align:-0.227em">位于区间内<img class="inline-scan" src="../notation/p0218/m017.png" alt="原书行内记号" width="307" height="86" style="width:3.782em;height:auto;vertical-align:-0.251em">两个连续的细分点<img class="inline-scan" src="../notation/p0218/m018.png" alt="原书行内记号" width="133" height="62" style="width:1.550em;height:auto;vertical-align:-0.225em">且<img class="inline-scan" src="../notation/p0218/m019.png" alt="原书行内记号" width="68" height="62" style="width:0.792em;height:auto;vertical-align:-0.225em">为<img class="inline-scan" src="../notation/p0218/m020.png" alt="原书行内记号" width="84" height="78" style="width:0.979em;height:auto;vertical-align:-0.214em">也出现在值之中<img class="inline-scan" src="../notation/p0218/m021.png" alt="原书行内记号" width="86" height="65" style="width:1.002em;height:auto;vertical-align:-0.248em">说<img class="inline-scan" src="../notation/p0218/m022.png" alt="原书行内记号" width="711" height="63" style="width:8.284em;height:auto;vertical-align:-0.203em">在<img class="inline-scan" src="../notation/p0218/m023.png" alt="原书行内记号" width="97" height="83" style="width:1.130em;height:auto;vertical-align:-0.238em">该单元<img class="inline-scan" src="../notation/p0218/m024.png" alt="原书行内记号" width="285" height="81" style="width:3.320em;height:auto;vertical-align:-0.191em">被分割成若干区间，例如<img class="inline-scan" src="../notation/p0218/m025.png" alt="原书行内记号" width="686" height="85" style="width:7.992em;height:auto;vertical-align:-0.226em">... ,<img class="inline-scan" src="../notation/p0218/m026.png" alt="原书行内记号" width="316" height="82" style="width:3.682em;height:auto;vertical-align:-0.191em">使总贡献为

[![原书公式，第 193 页](../scans/zh-display/p0218-b006-1.png)](../scans/zh-display/p0218-b006-1.png)

对 <img class="inline-scan" src="../notation/p0218/m027.png" alt="原书行内记号" width="120" height="81" style="width:1.398em;height:auto;vertical-align:-0.226em">，我们将此与由 <img class="inline-scan" src="../notation/p0218/m030.png" alt="原书行内记号" width="567" height="87" style="width:6.606em;height:auto;vertical-align:-0.238em"> 给出的细胞 <img class="inline-scan" src="../notation/p0218/m028.png" alt="原书行内记号" width="286" height="81" style="width:3.332em;height:auto;vertical-align:-0.180em"> 对 <img class="inline-scan" src="../notation/p0218/m029.png" alt="原书行内记号" width="85" height="79" style="width:0.990em;height:auto;vertical-align:-0.168em"> 的贡献进行比较，该贡献可写为

[![原书公式，第 193 页](../scans/zh-display/p0218-b007-1.png)](../scans/zh-display/p0218-b007-1.png)

（见图 2.33）并求出贡献差的绝对值

[![原书图文，第 193 页](../../scans/p0218/b008.png)](../../scans/p0218/b008.png)

<a id="page-219"></a>

## 第 194 页

[原始扫描页](../../scans/p0219.png)

因此，对 <img class="inline-scan" src="../notation/p0219/m004.png" alt="原书行内记号" width="104" height="80" style="width:1.200em;height:auto;vertical-align:-0.212em"> 中所有单元格 <img class="inline-scan" src="../notation/p0219/m003.png" alt="原书行内记号" width="287" height="84" style="width:3.312em;height:auto;vertical-align:-0.235em">，将贡献至 <img class="inline-scan" src="../notation/p0219/m001.png" alt="原书行内记号" width="86" height="78" style="width:0.992em;height:auto;vertical-align:-0.259em"> 和 <img class="inline-scan" src="../notation/p0219/m002.png" alt="原书行内记号" width="100" height="80" style="width:1.154em;height:auto;vertical-align:-0.293em"> 的差值求和，我们得到估计值

[![原书公式，第 194 页](../scans/zh-display/p0219-b001-1.png)](../scans/zh-display/p0219-b001-1.png)

只要分割 Sₙ 的最大子区间长度小于 δ(ε)，而 S<sub>N</sub> 是 Sₙ 的一个加细分割，上式就成立。如果现在 <img class="inline-scan" src="../notation/p0219/m008.png" alt="原书行内记号" width="85" height="80" style="width:0.981em;height:auto;vertical-align:-0.189em"> 和 <img class="inline-scan" src="../notation/p0219/m009.png" alt="原书行内记号" width="98" height="80" style="width:1.131em;height:auto;vertical-align:-0.201em"> 是任意两个分割，我们可以考虑

[![图 2.33](../scans/zh-reviewed/figures/0219-002-1.png)](../scans/zh-reviewed/figures/0219-002-1.png)

由所有细分点 <img class="inline-scan" src="../notation/p0219/m011.png" alt="原书行内记号" width="85" height="80" style="width:0.981em;height:auto;vertical-align:-0.259em"> 构成的细分 <img class="inline-scan" src="../notation/p0219/m010.png" alt="原书行内记号" width="98" height="82" style="width:1.131em;height:auto;vertical-align:-0.235em"> 连同图 2.33。

所有属于 Sₘ。于是 S<sub>N</sub> 的元素都是 <img class="inline-scan" src="../notation/p0219/m013.png" alt="原书行内记号" width="85" height="80" style="width:0.981em;height:auto;vertical-align:-0.224em"> 和 <img class="inline-scan" src="../notation/p0219/m014.png" alt="原书行内记号" width="118" height="79" style="width:1.362em;height:auto;vertical-align:-0.224em"> 的细化。假设 <img class="inline-scan" src="../notation/p0219/m015.png" alt="原书行内记号" width="83" height="79" style="width:0.958em;height:auto;vertical-align:-0.212em"> 和 <img class="inline-scan" src="../notation/p0219/m016.png" alt="原书行内记号" width="100" height="79" style="width:1.154em;height:auto;vertical-align:-0.201em"> 的跨度均小于 <img class="inline-scan" src="../../scans/p0219/i007.png" alt="原书行内记号" width="147" height="80" style="width:1.696em;height:auto;vertical-align:-0.196em">。选取 <img class="inline-scan" src="../../scans/p0219/i009.png" alt="原书行内记号" width="96" height="80" style="width:1.108em;height:auto;vertical-align:-0.219em"> 的任意子区间 <img class="inline-scan" src="../../scans/p0219/i008.png" alt="原书行内记号" width="65" height="60" style="width:0.750em;height:auto;vertical-align:-0.219em"> 来定义 <img class="inline-scan" src="../notation/p0219/m017.png" alt="原书行内记号" width="100" height="81" style="width:1.154em;height:auto;vertical-align:-0.247em">，我们便得到

[![原书图文，第 194 页](../../scans/p0219/b003.png)](../../scans/p0219/b003.png)

由此可见，若相应细分的跨度充分小，则任意两个逼近和彼此相差任意小。现考虑任意一个细分序列 <img class="inline-scan" src="../../scans/p0219/i011.png" alt="原书行内记号" width="82" height="77" style="width:0.946em;height:auto;vertical-align:-0.196em">，其跨度趋于零（<img class="inline-scan" src="../notation/p0219/m018.png" alt="原书行内记号" width="269" height="47" style="width:3.104em;height:auto;vertical-align:-0.016em">）。设 <img class="inline-scan" src="../notation/p0219/m019.png" alt="原书行内记号" width="87" height="80" style="width:1.004em;height:auto;vertical-align:-0.224em"> 为相应的

逼近和。对于任意 <img class="inline-scan" src="../notation/p0219/expr-f752713e5b67e6.png" alt="原书行内公式" width="198" height="72" style="width:2.285em;height:auto;vertical-align:-0.131em">，序列 <img class="inline-scan" src="../notation/p0219/expr-d322830b94300e.png" alt="原书行内公式" width="83" height="80" style="width:0.958em;height:auto;vertical-align:-0.235em"> 的跨度小于 <img class="inline-scan" src="../notation/p0219/expr-e3c5caa4c63081.png" alt="原书行内公式" width="129" height="90" style="width:1.488em;height:auto;vertical-align:-0.315em">，对所有充分大的 <img class="inline-scan" src="../notation/p0219/m020.png" alt="原书行内记号" width="62" height="44" style="width:0.715em;height:auto;vertical-align:-0.027em"> 均成立。因此

[![原书图文，第 194 页](../../scans/p0219/b005.png)](../../scans/p0219/b005.png)

对于足够大的 n 和 <img class="inline-scan" src="../notation/p0219/m021.png" alt="原书行内记号" width="64" height="45" style="width:0.738em;height:auto;vertical-align:-0.039em">，由此可知序列 <img class="inline-scan" src="../../scans/p0219/i015.png" alt="原书行内记号" width="85" height="77" style="width:0.981em;height:auto;vertical-align:-0.185em"> 满足柯西收敛准则（参见 [第 97 页](chapter-01.md#page-122)），因此，

[![原书公式，第 194 页](../scans/zh-display/p0219-b006-1.png)](../scans/zh-display/p0219-b006-1.png)

存在。

<a class="formula-context" data-focus="0.53899,0.67500,0.61001,1.00000" href="../../scans/p0219/b006.png" aria-label="查看完整原式">查看完整原式</a>

仍需证明 <img class="inline-scan" src="../notation/p0219/m023.png" alt="原书行内记号" width="222" height="82" style="width:2.562em;height:auto;vertical-align:-0.212em"> 的值不依赖于特定的分割与中间点。若此时 <img class="inline-scan" src="../notation/p0219/m024.png" alt="原书行内记号" width="105" height="85" style="width:1.212em;height:auto;vertical-align:-0.201em"> 表示另一组分割序列，其跨度趋于零，则相应的和 <img class="inline-scan" src="../../scans/p0219/i018.png" alt="原书行内记号" width="105" height="84" style="width:1.212em;height:auto;vertical-align:-0.196em"> 的极限为 <img class="inline-scan" src="../notation/p0219/m025.png" alt="原书行内记号" width="101" height="68" style="width:1.165em;height:auto;vertical-align:-0.016em">。由于

[![原书公式，第 194 页](../scans/zh-display/p0219-b007-1.png)](../scans/zh-display/p0219-b007-1.png)

一旦 <img class="inline-scan" src="../notation/p0219/m026.png" alt="原书行内记号" width="85" height="80" style="width:0.981em;height:auto;vertical-align:-0.247em"> 与 <img class="inline-scan" src="../notation/p0219/m027.png" alt="原书行内记号" width="104" height="87" style="width:1.200em;height:auto;vertical-align:-0.259em"> 的跨度小于 <img class="inline-scan" src="../notation/p0219/m028.png" alt="原书行内记号" width="148" height="82" style="width:1.708em;height:auto;vertical-align:-0.224em">，对于 <img class="inline-scan" src="../notation/p0219/m029.png" alt="原书行内记号" width="241" height="48" style="width:2.781em;height:auto;vertical-align:-0.028em"> 我们便有 <img class="inline-scan" src="../notation/p0219/m030.png" alt="原书行内记号" width="771" height="84" style="width:8.896em;height:auto;vertical-align:-0.188em">。此处 <img class="inline-scan" src="../notation/p0219/m031.png" alt="原书行内记号" width="33" height="40" style="width:0.381em;height:auto;vertical-align:0.019em"> 为任意正数。

<a id="page-220"></a>

## 第 195 页

[原始扫描页](../../scans/p0220.png)

因此，<img class="inline-scan" src="../../scans/p0220/i001.png" alt="原书行内记号" width="269" height="65" style="width:3.196em;height:auto;vertical-align:-0.024em"> 成立。故极限 <img class="inline-scan" src="../../scans/p0220/i002.png" alt="原书行内记号" width="67" height="71" style="width:0.796em;height:auto;vertical-align:-0.166em">，我们将其记为

由 <a class="formula-context" data-focus="0.05180,0.26724,0.18663,0.75753" href="../../scans/p0220/b001.png" aria-label="在原书图中定位此式">见原式</a> 被唯一确定。

因此，连续函数定积分的存在性证明已告完成。

更一般的逼近求和。我们的证明更清晰地表明了用求和逼近积分时哪些要素是本质性的。它表明可以建立一种更为一般的极限过程，该过程同样导向积分，且下述定理的更一般形式成立：<img class="inline-scan" src="../../scans/p0220/i003.png" alt="原书行内记号" width="66" height="84" style="width:0.784em;height:auto;vertical-align:-0.273em"> 不必是函数值，求和 <img class="inline-scan" src="../../scans/p0220/i004.png" alt="原书行内记号" width="487" height="87" style="width:5.786em;height:auto;vertical-align:-0.261em"> 才能收敛于积分；它

只需满足：若 <img class="inline-scan" src="../notation/p0220/expr-0b8e3ffb25c96d.png" alt="原书行内公式" width="532" height="88" style="width:6.321em;height:auto;vertical-align:-0.278em"> 对区间 <img class="inline-scan" src="../notation/p0220/m001.png" alt="原书行内记号" width="308" height="82" style="width:3.659em;height:auto;vertical-align:-0.136em"> 中某点 <img class="inline-scan" src="../notation/p0220/expr-7e6f3464efd80c.png" alt="原书行内公式" width="60" height="83" style="width:0.713em;height:auto;vertical-align:-0.219em"> 成立，且 <img class="inline-scan" src="../notation/p0220/m002.png" alt="原书行内记号" width="297" height="82" style="width:3.529em;height:auto;vertical-align:-0.124em"> 对 <img class="inline-scan" src="../notation/p0220/m003.png" alt="原书行内记号" width="216" height="62" style="width:2.566em;height:auto;vertical-align:0.078em"> 成立。这一一般性陈述通常很有用。例如，若 <img class="inline-scan" src="../../scans/p0220/i005.png" alt="原书行内记号" width="244" height="77" style="width:2.899em;height:auto;vertical-align:-0.190em">

<img class="inline-scan" src="../notation/p0220/m004.png" alt="原书行内记号" width="309" height="86" style="width:3.671em;height:auto;vertical-align:-0.253em"> 此时，与其考虑和 <img class="inline-scan" src="../notation/p0220/m005.png" alt="原书行内记号" width="395" height="91" style="width:4.693em;height:auto;vertical-align:-0.301em">，不如考虑更一般的和

[![原书图文，第 195 页](../../scans/p0220/b005.png)](../../scans/p0220/b005.png)

其中 <img class="inline-scan" src="../notation/p0220/m006.png" alt="原书行内记号" width="86" height="89" style="width:1.022em;height:auto;vertical-align:-0.266em"> 与 <img class="inline-scan" src="../notation/p0220/m007.png" alt="原书行内记号" width="95" height="90" style="width:1.129em;height:auto;vertical-align:-0.278em"> 为该格中的两个未必重合的点。此和亦趋于积分。

[![原书图文，第 195 页](../../scans/p0220/b006.png)](../../scans/p0220/b006.png)

当 <img class="inline-scan" src="../notation/p0220/m008.png" alt="原书行内记号" width="41" height="43" style="width:0.487em;height:auto;vertical-align:-0.040em"> 增加时，前提是最大单元的长度趋于零。

相应的结论对其他以类似方式构成的和也成立；例如，和

[![原书图文，第 195 页](../../scans/p0220/b007.png)](../../scans/p0220/b007.png)

趋于积分

[![原书图文，第 195 页](../../scans/p0220/b008.png)](../../scans/p0220/b008.png)

为证明这些结论，只须说明，由于 ξ<sub>ν</sub>″ 偏离 ξ<sub>ν</sub>′ 而给近似和带来的改变量 D，在取极限时趋于零。在第一个例子中，这一点很明显，因为近似和的改变量为

[![原书图文，第 195 页](../../scans/p0220/b009.png)](../../scans/p0220/b009.png)

由于 <img class="inline-scan" src="../notation/p0220/m010.png" alt="原书行内记号" width="41" height="69" style="width:0.523em;height:auto;vertical-align:-0.196em"> 有界且 <img class="inline-scan" src="../../scans/p0220/i011.png" alt="原书行内记号" width="41" height="48" style="width:0.523em;height:auto;vertical-align:-0.153em"> 一致连续，通过选取足够小的单元格，可使 <img class="inline-scan" src="../../scans/p0220/i012.png" alt="原书行内记号" width="56" height="53" style="width:0.715em;height:auto;vertical-align:0.013em"> 任意小。

<a id="page-221"></a>

## 第 196 页

[原始扫描页](../../scans/p0221.png)

第二项的变化由

[![原书图文，第 196 页](../../scans/p0221/b001.png)](../../scans/p0221/b001.png)

利用应用于顶点为 <img class="inline-scan" src="../../scans/p0221/i001.png" alt="原书行内记号" width="349" height="72" style="width:4.503em;height:auto;vertical-align:-0.194em"> <img class="inline-scan" src="../notation/p0221/m001.png" alt="原书行内记号" width="143" height="72" style="width:1.845em;height:auto;vertical-align:-0.225em"> 的三角形 <img class="inline-scan" src="../notation/p0221/m002.png" alt="原书行内记号" width="1124" height="87" style="width:14.503em;height:auto;vertical-align:-0.186em"> 形式的三角形不等式，我们得出

[![原书公式，第 196 页](../scans/zh-display/p0221-b002-1.png)](../scans/zh-display/p0221-b002-1.png)

由此立即得出 <img class="inline-scan" src="../../scans/p0221/i002.png" alt="原书行内记号" width="58" height="54" style="width:0.748em;height:auto;vertical-align:-0.013em"> 趋于零。

### 习题 {#chapter-02-s11}

第 2.1 节，第 120 页 1.设 <a class="formula-context" data-focus="0.11946,0.41121,0.16962,0.72540" href="../../scans/p0221/b004.png" aria-label="在原书图中定位此式">见原式</a> 为定义在 <img class="inline-scan" src="../notation/p0221/expr-1f2f158acf6e43.png" alt="原书行内公式" width="179" height="71" style="width:2.310em;height:auto;vertical-align:-0.186em"> 上的单调增函数，且 <img class="inline-scan" src="../notation/p0221/expr-7a61937d37e70a.png" alt="原书行内公式" width="364" height="62" style="width:4.697em;height:auto;vertical-align:-0.070em"> 成立。令 <a class="formula-context" data-focus="0.06034,0.68823,0.07543,1.00000" href="../../scans/p0221/b004.png" aria-label="在原书图中定位此式">见原式</a> 为 f 的反函数，并设 <img class="inline-scan" src="../notation/p0221/expr-1de366b8d59d2c.png" alt="原书行内公式" width="616" height="83" style="width:7.948em;height:auto;vertical-align:-0.341em">。利用积分作为面积的诠释，证明

[![原书公式，第 196 页](../scans/zh-display/p0221-b005-1.png)](../scans/zh-display/p0221-b005-1.png)

[![原书公式，第 196 页](../scans/zh-display/p0221-b005-2.png)](../scans/zh-display/p0221-b005-2.png)

[![原书公式，第 196 页](../scans/zh-display/p0221-b005-3.png)](../scans/zh-display/p0221-b005-3.png)

2.2 节，第 128 页 <img class="inline-scan" src="../notation/p0221/m003.png" alt="原书行内记号" width="56" height="57" style="width:0.723em;height:auto;vertical-align:-0.070em"> 证明：对任意自然数 <img class="inline-scan" src="../notation/p0221/m004.png" alt="原书行内记号" width="47" height="62" style="width:0.606em;height:auto;vertical-align:-0.302em">，通过将 <a class="formula-context" data-focus="0.29346,0.63526,0.35479,0.71448" href="../../scans/p0221/b005.png" aria-label="在原书图中定位此式">见原式</a> 分割为等长的小区间。利用第一章中杂题 5 至 12 中的技巧，来求近似值 2。推导当 <img class="inline-scan" src="../notation/p0221/expr-0eb1fd5ad22a51.png" alt="原书行内公式" width="38" height="36" style="width:0.490em;height:auto;vertical-align:0.008em"> 为负有理数，设为 <img class="inline-scan" src="../../scans/p0221/i003.png" alt="原书行内记号" width="330" height="71" style="width:4.258em;height:auto;vertical-align:-0.194em">，其中 <img class="inline-scan" src="../../scans/p0221/i004.png" alt="原书行内记号" width="31" height="38" style="width:0.400em;height:auto;vertical-align:-0.039em"> 和  为自然数时，<a class="formula-context" data-focus="0.41355,0.87369,0.63953,0.95291" href="../../scans/p0221/b005.png" aria-label="在原书图中定位此式">见原式</a> 的公式。（提示：设

[![原书图文，第 196 页](../../scans/p0221/b006.png)](../../scans/p0221/b006.png)

<img class="inline-scan" src="../../scans/p0221/i005.png" alt="原书行内记号" width="56" height="56" style="width:0.723em;height:auto;vertical-align:0.000em"> 利用求 <img class="inline-scan" src="../../scans/p0221/i006.png" alt="原书行内记号" width="168" height="67" style="width:2.168em;height:auto;vertical-align:-0.181em"> 积分的方法，推导公式

[![原书公式，第 196 页](../scans/zh-display/p0221-b007-1.png)](../scans/zh-display/p0221-b007-1.png)

4. 当 <img class="inline-scan" src="../notation/p0221/expr-dffd0c90f4becd.png" alt="原书行内公式" width="141" height="83" style="width:1.819em;height:auto;vertical-align:-0.341em"> 为 <img class="inline-scan" src="../notation/p0221/expr-55c4775d97148c.png" alt="原书行内公式" width="92" height="72" style="width:1.187em;height:auto;vertical-align:-0.199em"> 上的奇函数且 <img class="inline-scan" src="../notation/p0221/m005.png" alt="原书行内记号" width="90" height="72" style="width:1.161em;height:auto;vertical-align:-0.212em"> 为偶函数时，对 <a class="formula-context" data-focus="0.52485,0.39530,0.65814,0.53686" href="../../scans/p0221/b007.png" aria-label="在原书图中定位此式">见原式</a> 作一般性陈述。

5. 计算 <a class="formula-context" data-focus="0.20201,0.76681,0.34837,0.90837" href="../../scans/p0221/b007.png" aria-label="在原书图中定位此式">见原式</a> 和 <a class="formula-context" data-focus="0.41085,0.76681,0.57057,0.90837" href="../../scans/p0221/b007.png" aria-label="在原书图中定位此式">见原式</a>。从几何角度解释为何它们应当相等。此外，解释为何

[![原书公式，第 196 页](../scans/zh-display/p0221-b008-1.png)](../scans/zh-display/p0221-b008-1.png)

对于 <img class="inline-scan" src="../notation/p0221/m006.png" alt="原书行内记号" width="40" height="40" style="width:0.516em;height:auto;vertical-align:-0.017em"> 和 <img class="inline-scan" src="../notation/p0221/m007.png" alt="原书行内记号" width="56" height="61" style="width:0.723em;height:auto;vertical-align:-0.056em"> 的所有值

<a id="page-222"></a>

## 第 197 页

[原始扫描页](../../scans/p0222.png)

<img class="inline-scan" src="../notation/p0222/expr-03aef687cdd2f9.png" alt="原书行内公式" width="187" height="72" style="width:2.466em;height:auto;vertical-align:-0.190em"> 计算 <a class="formula-context" data-focus="0.24373,0.04380,0.43598,0.11008" href="../../scans/p0222/b001.png" aria-label="在原书图中定位此式">见原式</a> <a class="formula-context" data-focus="0.56774,0.04380,0.65655,0.11008" href="../../scans/p0222/b001.png" aria-label="在原书图中定位此式">见原式</a> 是什么？几何上如何解释。

[![原书公式，第 197 页](../scans/zh-display/p0222-b001-1.png)](../scans/zh-display/p0222-b001-1.png)

[![原书公式，第 197 页](../scans/zh-display/p0222-b001-2.png)](../scans/zh-display/p0222-b001-2.png)

[![原书公式，第 197 页](../scans/zh-display/p0222-b001-3.png)](../scans/zh-display/p0222-b001-3.png)

7. 计算

[![原书公式，第 197 页](../scans/zh-display/p0222-b001-5.png)](../scans/zh-display/p0222-b001-5.png)

积分的柯西不等式：对任意连续函数 *f*、*g*，有

[![原书公式，第 197 页](../scans/zh-display/p0222-b001-7.png)](../scans/zh-display/p0222-b001-7.png)

<img class="inline-scan" src="../notation/p0222/expr-ef9929793f072e.png" alt="原书行内公式" width="90" height="71" style="width:1.187em;height:auto;vertical-align:-0.190em"> 对 <a class="formula-context" data-focus="0.31334,0.22588,0.48525,0.29216" href="../../scans/p0222/b001.png" aria-label="在原书图中定位此式">见原式</a> 同样处理。第 2.3 节，第 136 页 <img class="inline-scan" src="../notation/p0222/m001.png" alt="原书行内记号" width="92" height="58" style="width:1.211em;height:auto;vertical-align:0.009em"> 积分的柯西不等式。证明对于所有连续函数 <img class="inline-scan" src="../../scans/p0222/i001.png" alt="原书行内记号" width="90" height="57" style="width:1.182em;height:auto;vertical-align:-0.026em"> 证明如果 <img class="inline-scan" src="../../scans/p0222/i002.png" alt="原书行内记号" width="140" height="84" style="width:1.839em;height:auto;vertical-align:-0.342em"> 连续且

[![原书图文，第 197 页](../../scans/p0222/b002.png)](../../scans/p0222/b002.png)

那么 <img class="inline-scan" src="../notation/p0222/m002.png" alt="原书行内记号" width="142" height="83" style="width:1.873em;height:auto;vertical-align:-0.335em"> 恒等于零。

<img class="inline-scan" src="../notation/p0222/m003.png" alt="原书行内记号" width="91" height="60" style="width:1.199em;height:auto;vertical-align:-0.032em"> 设 <img class="inline-scan" src="../notation/p0222/m004.png" alt="原书行内记号" width="141" height="84" style="width:1.857em;height:auto;vertical-align:-0.322em"> 在 <img class="inline-scan" src="../../scans/p0222/i005.png" alt="原书行内记号" width="183" height="70" style="width:2.410em;height:auto;vertical-align:-0.211em"> 上是利普希茨连续的，即

[![原书图文，第 197 页](../../scans/p0222/b003.png)](../../scans/p0222/b003.png)

对所有 <img class="inline-scan" src="../../scans/p0222/i006.png" alt="原书行内记号" width="122" height="53" style="width:1.609em;height:auto;vertical-align:-0.185em"> 在区间内。证明

[![原书公式，第 197 页](../scans/zh-display/p0222-b004-1.png)](../scans/zh-display/p0222-b004-1.png)

1. 证明

[![原书公式，第 197 页](../scans/zh-display/p0222-b004-3.png)](../scans/zh-display/p0222-b004-3.png)

2.5 节，第 145 页（提示：应用柯西不等式，问题 <img class="inline-scan" src="../../scans/p0222/i007.png" alt="原书行内记号" width="76" height="68" style="width:1.002em;height:auto;vertical-align:-0.158em">）

[![原书公式，第 197 页](../scans/zh-display/p0222-b005-1.png)](../scans/zh-display/p0222-b005-1.png)

<img class="inline-scan" src="../notation/p0222/expr-7afd52bf9bf5ea.png" alt="原书行内公式" width="187" height="72" style="width:2.450em;height:auto;vertical-align:-0.175em"> 验证 <a class="formula-context" data-focus="0.29932,0.13231,0.72970,0.32846" href="../../scans/p0222/b005.png" aria-label="在原书图中定位此式">见原式</a>，其中 <img class="inline-scan" src="../notation/p0222/expr-f692ae15ba5511.png" alt="原书行内公式" width="295" height="62" style="width:3.865em;height:auto;vertical-align:-0.057em"> <img class="inline-scan" src="../notation/p0222/expr-1c8664a1a6cc33.png" alt="原书行内公式" width="91" height="73" style="width:1.200em;height:auto;vertical-align:-0.216em"> 证明对于 <img class="inline-scan" src="../notation/p0222/expr-e3ba71ab52a9f4.png" alt="原书行内公式" width="195" height="59" style="width:2.571em;height:auto;vertical-align:-0.098em">，<img class="inline-scan" src="../../scans/p0222/i008.png" alt="原书行内记号" width="118" height="72" style="width:1.556em;height:auto;vertical-align:-0.158em"> 更一般地，证明对于 <img class="inline-scan" src="../notation/p0222/m005.png" alt="原书行内记号" width="338" height="61" style="width:4.457em;height:auto;vertical-align:-0.058em">，

[![原书公式，第 197 页](../scans/zh-display/p0222-b006-1.png)](../scans/zh-display/p0222-b006-1.png)

（提示：将 <img class="inline-scan" src="../notation/p0222/expr-742bd518d8dca3.png" alt="原书行内公式" width="299" height="74" style="width:3.943em;height:auto;vertical-align:-0.202em"> 与等比数列进行比较。）

<a id="page-223"></a>

## 第 198 页

[原始扫描页](../../scans/p0223.png)

第 2.6 节，第 149 页

1.（a）证明

[![原书公式，第 198 页](../scans/zh-display/p0223-b001-2.png)](../scans/zh-display/p0223-b001-2.png)

提示：log α = lim<sub><i>n</i>→∞</sub> <i>n</i>(α<sup>1/<i>n</i></sup> − 1)。

<a class="formula-context" data-focus="0.03917,0.35642,0.68757,0.57961" href="../../scans/p0223/b001.png" aria-label="查看完整原式">查看完整原式</a>

[![原书公式，第 198 页](../scans/zh-display/p0223-b001-5.png)](../scans/zh-display/p0223-b001-5.png)

利用将 <img class="inline-scan" src="../notation/p0223/m001.png" alt="原书行内记号" width="161" height="71" style="width:2.013em;height:auto;vertical-align:-0.179em"> 分割为相等小区间的划分。［提示： 应用 <img class="inline-scan" src="../notation/p0223/m003.png" alt="原书行内记号" width="244" height="80" style="width:3.050em;height:auto;vertical-align:-0.292em"> <img class="inline-scan" src="../notation/p0223/expr-96748fb104a166.png" alt="原书行内公式" width="90" height="73" style="width:1.125em;height:auto;vertical-align:-0.193em"> 计算积分 <img class="inline-scan" src="../notation/p0223/expr-39d25276d78ff9.png" alt="原书行内公式" width="155" height="60" style="width:1.938em;height:auto;vertical-align:-0.030em">（参见第 2.1 节，问题 <img class="inline-scan" src="../notation/p0223/expr-5872722209e65d.png" alt="原书行内公式" width="92" height="71" style="width:1.150em;height:auto;vertical-align:-0.193em"> <img class="inline-scan" src="../notation/p0223/m004.png" alt="原书行内记号" width="86" height="72" style="width:1.075em;height:auto;vertical-align:-0.205em"> 证明对于 <img class="inline-scan" src="../notation/p0223/m005.png" alt="原书行内记号" width="191" height="68" style="width:2.388em;height:auto;vertical-align:-0.168em">，提示：获得 <a class="formula-context" data-focus="0.68359,0.73888,0.77516,0.79850" href="../../scans/p0223/b001.png" aria-label="在原书图中定位此式">见原式</a> 的上界和下界）。并积分。对 <img class="inline-scan" src="../notation/p0223/expr-e398a617ae4a7e.png" alt="原书行内公式" width="63" height="52" style="width:0.788em;height:auto;vertical-align:-0.017em"> 求同类型的估计，当 <a class="formula-context" data-focus="0.64785,0.84203,0.72916,0.90166" href="../../scans/p0223/b001.png" aria-label="在原书图中定位此式">见原式</a> 成立时。<img class="inline-scan" src="../notation/p0223/m006.png" alt="原书行内记号" width="149" height="71" style="width:1.863em;height:auto;vertical-align:-0.179em"> 节 <img class="inline-scan" src="../notation/p0223/m007.png" alt="原书行内记号" width="104" height="58" style="width:1.300em;height:auto;vertical-align:-0.029em"> 页。计算下列函数在其有定义处的导数，直接通过其差商的极限来求。

[![原书公式，第 198 页](../scans/zh-display/p0223-b002-1.png)](../scans/zh-display/p0223-b002-1.png)

<img class="inline-scan" src="../notation/p0223/m008.png" alt="原书行内记号" width="183" height="71" style="width:2.288em;height:auto;vertical-align:-0.205em"> 其中 <img class="inline-scan" src="../notation/p0223/m009.png" alt="原书行内记号" width="40" height="35" style="width:0.500em;height:auto;vertical-align:0.020em"> 为有理数且为负。

第 <img class="inline-scan" src="../notation/p0223/m010.png" alt="原书行内记号" width="138" height="71" style="width:1.725em;height:auto;vertical-align:-0.192em"> 节 第 <img class="inline-scan" src="../notation/p0223/m011.png" alt="原书行内记号" width="105" height="58" style="width:1.313em;height:auto;vertical-align:-0.042em"> 页 1.证明：对于正数 <img class="inline-scan" src="../notation/p0223/expr-10a4dc0ce5fcb9.png" alt="原书行内公式" width="42" height="37" style="width:0.525em;height:auto;vertical-align:0.057em">，<a class="formula-context" data-focus="0.16235,0.51684,0.27875,0.56225" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> 成立；对于 <img class="inline-scan" src="../notation/p0223/expr-d322b643ec8958.png" alt="原书行内公式" width="43" height="36" style="width:0.538em;height:auto;vertical-align:0.070em">，<img class="inline-scan" src="../notation/p0223/expr-156e3b88a1145a.png" alt="原书行内公式" width="320" height="55" style="width:4.000em;height:auto;vertical-align:-0.043em"> 在 <a class="formula-context" data-focus="0.76878,0.51684,0.85478,0.56225" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> 2 中成立。若 <a class="formula-context" data-focus="0.11453,0.58968,0.16639,0.63509" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> 在区间 <a class="formula-context" data-focus="0.67079,0.58968,0.81361,0.63509" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> 上连续且可导，试证：若 <a class="formula-context" data-focus="0.00969,0.62942,0.13042,0.67483" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> 在 a ≤ x &lt; ξ，且 f′(x) ≥ 0 上成立，且在 <img class="inline-scan" src="../notation/p0223/expr-caf5e3110de508.png" alt="原书行内公式" width="361" height="72" style="width:4.513em;height:auto;vertical-align:-0.180em"> 上成立，则函数值恒不小于 <a class="formula-context" data-focus="0.13173,0.67010,0.19007,0.71551" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0223/expr-66dc4538561323.png" alt="原书行内公式" width="92" height="60" style="width:1.150em;height:auto;vertical-align:-0.029em">。如果连续函数 <img class="inline-scan" src="../notation/p0223/expr-80b8a93a98321a.png" alt="原书行内公式" width="142" height="83" style="width:1.775em;height:auto;vertical-align:-0.317em"> 在 <img class="inline-scan" src="../notation/p0223/expr-12c06168f5f65a.png" alt="原书行内公式" width="210" height="70" style="width:2.625em;height:auto;vertical-align:-0.168em"> 的邻域内每一点 <img class="inline-scan" src="../notation/p0223/expr-d2786721de4ccf.png" alt="原书行内公式" width="42" height="38" style="width:0.525em;height:auto;vertical-align:0.058em"> 都有导数 <img class="inline-scan" src="../notation/p0223/expr-8927141761b43d.png" alt="原书行内公式" width="161" height="84" style="width:2.013em;height:auto;vertical-align:-0.317em">，且当 <img class="inline-scan" src="../notation/p0223/expr-5cec5b885c8965.png" alt="原书行内公式" width="42" height="38" style="width:0.525em;height:auto;vertical-align:0.057em"> 趋于 <img class="inline-scan" src="../notation/p0223/expr-bc6e59098790e3.png" alt="原书行内公式" width="52" height="70" style="width:0.650em;height:auto;vertical-align:-0.143em"> 时，<img class="inline-scan" src="../notation/p0223/expr-7136b6911cca50.png" alt="原书行内公式" width="160" height="83" style="width:2.000em;height:auto;vertical-align:-0.305em"> 趋于极限 <img class="inline-scan" src="../notation/p0223/expr-838d091b39418e.png" alt="原书行内公式" width="61" height="57" style="width:0.763em;height:auto;vertical-align:-0.005em">，那么 <img class="inline-scan" src="../notation/p0223/expr-7f14dd5ae76f54.png" alt="原书行内公式" width="157" height="83" style="width:1.963em;height:auto;vertical-align:-0.280em"> 存在且等于 <a class="formula-context" data-focus="0.35397,0.79498,0.38208,0.84039" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0223/expr-98f3266d17676b.png" alt="原书行内公式" width="92" height="60" style="width:1.150em;height:auto;vertical-align:-0.029em">。设 <img class="inline-scan" src="../notation/p0223/expr-814cb4e30257b6.png" alt="原书行内公式" width="143" height="85" style="width:1.788em;height:auto;vertical-align:-0.304em"> 在整个 <i>x</i> 轴上有定义且可微。证明 <a class="formula-context" data-focus="0.01556,0.88111,0.15232,0.92652" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> 与处处 <img class="inline-scan" src="../notation/p0223/expr-18933bc9b65401.png" alt="原书行内公式" width="484" height="87" style="width:6.050em;height:auto;vertical-align:-0.317em">、则 f(x) = 0 恒等。第 2.9 节，第 184 页 <img class="inline-scan" src="../../scans/p0223/i001.png" alt="原书行内记号" width="91" height="58" style="width:1.138em;height:auto;vertical-align:0.000em">如果一粒子在开始和结束均静止的情况下，于时间 <img class="inline-scan" src="../../scans/p0223/i003.png" alt="原书行内记号" width="51" height="67" style="width:0.638em;height:auto;vertical-align:-0.138em"> 内通过了距离 <img class="inline-scan" src="../../scans/p0223/i002.png" alt="原书行内记号" width="25" height="55" style="width:0.313em;height:auto;vertical-align:0.013em">，那么在某个时刻，它必须受到一个大小等于 <img class="inline-scan" src="../../scans/p0223/i004.png" alt="原书行内记号" width="40" height="57" style="width:0.500em;height:auto;vertical-align:0.000em"> 或更大的加速度。

<a id="page-224"></a>

## 第 199 页

[原始扫描页](../../scans/p0224.png)

补充（第 <img class="inline-scan" src="../notation/p0224/m001.png" alt="原书行内记号" width="124" height="58" style="width:1.617em;height:auto;vertical-align:-0.031em"> 页）。定积分的存在性。1. 设 f(x) 在 <img class="inline-scan" src="../notation/p0224/expr-8d3e82305440d0.png" alt="原书行内公式" width="179" height="71" style="width:2.335em;height:auto;vertical-align:-0.200em"> 上有定义且有界。对于下列分割，定义上和 <img class="inline-scan" src="../notation/p0224/expr-ffe14f112b25b0.png" alt="原书行内公式" width="50" height="56" style="width:0.652em;height:auto;vertical-align:-0.004em"> 与下和 <img class="inline-scan" src="../notation/p0224/m002.png" alt="原书行内记号" width="40" height="38" style="width:0.522em;height:auto;vertical-align:-0.005em">。

[![原书公式，第 199 页](../scans/zh-display/p0224-b001-1.png)](../scans/zh-display/p0224-b001-1.png)

[![原书公式，第 199 页](../scans/zh-display/p0224-b001-2.png)](../scans/zh-display/p0224-b001-2.png)

处于……的位置<img class="inline-scan" src="../notation/p0224/expr-e0c1aa119e413d.png" alt="原书行内公式" width="101" height="72" style="width:1.317em;height:auto;vertical-align:-0.201em">是上确界，<img class="inline-scan" src="../notation/p0224/expr-10a2b7c94e570d.png" alt="原书行内公式" width="83" height="55" style="width:1.083em;height:auto;vertical-align:-0.214em">最大下界 of<img class="inline-scan" src="../notation/p0224/expr-9e68d6c031838a.png" alt="原书行内公式" width="142" height="83" style="width:1.852em;height:auto;vertical-align:-0.344em">在单元格中<img class="inline-scan" src="../notation/p0224/m003.png" alt="原书行内记号" width="293" height="75" style="width:3.822em;height:auto;vertical-align:-0.200em"><img class="inline-scan" src="../../scans/p0224/i002.png" alt="原书行内记号" width="89" height="70" style="width:1.161em;height:auto;vertical-align:-0.157em">证明：在任何细分的细分中，上和不减（即减少或保持不变），同样地，下和不增（即增加或保持不变）。

<a class="formula-context" data-focus="0.00454,0.00000,0.99781,0.56954" href="../../scans/p0224/b002.png" aria-label="查看完整原式">查看完整原式</a>

<img class="inline-scan" src="../notation/p0224/expr-6ac7d0092d2b34.png" alt="原书行内公式" width="90" height="72" style="width:1.174em;height:auto;vertical-align:-0.162em"> 证明每一个上和不小于每一个下和。<img class="inline-scan" src="../notation/p0224/expr-116c4646badd32.png" alt="原书行内公式" width="86" height="72" style="width:1.122em;height:auto;vertical-align:-0.187em">上达布积分 F<sup>+</sup> 定义为所有分割的上和的下确界，而下达布积分 F<sup>−</sup> 定义为所有分割的下和的上确界。由 (b) 可知 F<sup>+</sup> ≥ F<sup>−</sup>。如果 F<sup>+</sup> = F<sup>−</sup>，便把这一共同的值称为 f 的达布积分。证明 f 的达布积分就是通常的黎曼积分。再证明，黎曼积分存在的充要条件是达布上、下积分均存在且相等。

<a class="formula-context" data-focus="0.03987,0.00458,0.17884,0.09798" href="../../scans/p0224/b003.png" aria-label="在原书图中定位此式">见原式</a>是定义在上的单调函数<img class="inline-scan" src="../notation/p0224/expr-8709916ed575d2.png" alt="原书行内公式" width="178" height="72" style="width:2.322em;height:auto;vertical-align:-0.213em"><img class="inline-scan" src="../notation/p0224/expr-a897ca5ca557ab.png" alt="原书行内公式" width="92" height="73" style="width:1.200em;height:auto;vertical-align:-0.162em">证明对于将一个区间分割为……，上求和与下求和之差为……<img class="inline-scan" src="../notation/p0224/m004.png" alt="原书行内记号" width="39" height="40" style="width:0.509em;height:auto;vertical-align:-0.031em">相等的单元格由下式精确给出：

[![原书公式，第 199 页](../scans/zh-display/p0224-b003-1.png)](../scans/zh-display/p0224-b003-1.png)

并几何地解释这一结果。

<a class="formula-context" data-focus="0.03932,0.47564,0.07302,0.56904" href="../../scans/p0224/b003.png" aria-label="在原书图中定位此式">见原式</a> 利用 <img class="inline-scan" src="../notation/p0224/expr-db150b3ddc5374.png" alt="原书行内公式" width="90" height="71" style="width:1.174em;height:auto;vertical-align:-0.187em"> 的结果证明达布积分存在。<img class="inline-scan" src="../notation/p0224/expr-1ee71716c6bec6.png" alt="原书行内公式" width="86" height="72" style="width:1.122em;height:auto;vertical-align:-0.188em"> 估计 <img class="inline-scan" src="../notation/p0224/expr-9fdb548d7e660a.png" alt="原书行内公式" width="205" height="56" style="width:2.674em;height:auto;vertical-align:0.008em"> 关于 f(a)、f(b) 及分割的跨度，前提是分割的区间可以不相等。

<img class="inline-scan" src="../notation/p0224/expr-0bf38c2c050db0.png" alt="原书行内公式" width="98" height="73" style="width:1.278em;height:auto;vertical-align:-0.188em"> 大多 <a class="formula-context" data-focus="0.18161,0.72733,0.24353,0.82073" href="../../scans/p0224/b003.png" aria-label="在原书图中定位此式">见原式</a> 若非单调，则可写成单调 <a class="formula-context" data-focus="0.00846,0.81261,0.37686,0.90601" href="../../scans/p0224/b003.png" aria-label="在原书图中定位此式">见原式</a> 之和，其中 <a class="formula-context" data-focus="0.46394,0.81261,0.47890,0.90601" href="../../scans/p0224/b003.png" aria-label="在原书图中定位此式">见原式</a> 为非增且 <img class="inline-scan" src="../notation/p0224/expr-bb8f3ee58a165d.png" alt="原书行内公式" width="44" height="51" style="width:0.574em;height:auto;vertical-align:-0.214em"> 为非减。在这种情况下，估计上和下和之间的差。

<img class="inline-scan" src="../../scans/p0224/i003.png" alt="原书行内记号" width="58" height="56" style="width:0.757em;height:auto;vertical-align:0.000em">证明若<img class="inline-scan" src="../../scans/p0224/i004.png" alt="原书行内记号" width="140" height="81" style="width:1.826em;height:auto;vertical-align:-0.300em">在闭区间上具有连续导数<a class="formula-context" data-focus="0.00875,0.00000,0.19031,0.06376" href="../../scans/p0224/b004.png" aria-label="在原书图中定位此式">见原式</a>可以写成如习题中所述的单调函数之和。

[![原书公式，第 199 页](../scans/zh-display/p0224-b004-1.png)](../scans/zh-display/p0224-b004-1.png)

[![原书公式，第 199 页](../scans/zh-display/p0224-b004-2.png)](../scans/zh-display/p0224-b004-2.png)

杂题 1.证明 2。证明二项式系数 <a class="formula-context" data-focus="0.51563,0.52298,0.56024,0.59246" href="../../scans/p0224/b004.png" aria-label="在原书图中定位此式">见原式</a> 满足 <img class="inline-scan" src="../notation/p0224/expr-969b96609eb7ff.png" alt="原书行内公式" width="93" height="61" style="width:1.213em;height:auto;vertical-align:-0.004em">。如果 <img class="inline-scan" src="../notation/p0224/expr-453f3ceb172abb.png" alt="原书行内公式" width="141" height="83" style="width:1.839em;height:auto;vertical-align:-0.291em"> 在 <img class="inline-scan" src="../notation/p0224/expr-36fd3844ae7094.png" alt="原书行内公式" width="365" height="73" style="width:4.761em;height:auto;vertical-align:-0.187em"> 的每一点 <img class="inline-scan" src="../notation/p0224/expr-fff5489411c412.png" alt="原书行内公式" width="42" height="40" style="width:0.548em;height:auto;vertical-align:0.035em"> 处具有导数 <a class="formula-context" data-focus="0.45947,0.79645,0.51739,0.86594" href="../../scans/p0224/b004.png" aria-label="在原书图中定位此式">见原式</a>（不必连续），且 <a class="formula-context" data-focus="0.36307,0.85839,0.42577,0.92787" href="../../scans/p0224/b004.png" aria-label="在原书图中定位此式">见原式</a> 取到值 <img class="inline-scan" src="../notation/p0224/expr-c5de09ad3827ac.png" alt="原书行内公式" width="58" height="42" style="width:0.757em;height:auto;vertical-align:-0.030em"> 和 <img class="inline-scan" src="../notation/p0224/expr-afbe615d9684f1.png" alt="原书行内公式" width="81" height="58" style="width:1.057em;height:auto;vertical-align:-0.030em">，那么它也取到 <img class="inline-scan" src="../notation/p0224/expr-80a2cdc92884ee.png" alt="原书行内公式" width="59" height="42" style="width:0.770em;height:auto;vertical-align:-0.017em"> 与 <img class="inline-scan" src="../notation/p0224/expr-2bf59e9ceb8cac.png" alt="原书行内公式" width="96" height="60" style="width:1.252em;height:auto;vertical-align:-0.043em"> 之间的每一个值 <img class="inline-scan" src="../notation/p0224/expr-74cc2139ce1465.png" alt="原书行内公式" width="45" height="53" style="width:0.587em;height:auto;vertical-align:-0.161em">。

<a id="page-225"></a>

## 第 200 页

[原始扫描页](../../scans/p0225.png)

4. 如果对区间 a ≤ x ≤ b 中的每一个 x 都有 f″(x) ≥ 0，则曲线 y = f(x) 位于它在任一点 x = ξ、y = f(ξ) 处的切线上或切线上方。

5.若<img class="inline-scan" src="../notation/p0225/expr-84d7946a22e507.png" alt="原书行内公式" width="315" height="84" style="width:3.938em;height:auto;vertical-align:-0.304em">对所有取值<img class="inline-scan" src="../notation/p0225/expr-0107e12107ab58.png" alt="原书行内公式" width="42" height="38" style="width:0.525em;height:auto;vertical-align:0.021em">在<img class="inline-scan" src="../notation/p0225/expr-d5c34b43875349.png" alt="原书行内公式" width="364" height="73" style="width:4.550em;height:auto;vertical-align:-0.192em">该函数的图像为<img class="inline-scan" src="../notation/p0225/expr-5ea505ebb88e21.png" alt="原书行内公式" width="283" height="85" style="width:3.538em;height:auto;vertical-align:-0.329em">在区间<img class="inline-scan" src="../notation/p0225/expr-caff6ccc4a8616.png" alt="原书行内公式" width="399" height="72" style="width:4.988em;height:auto;vertical-align:-0.230em">位于连接该曲线图上两点的线段之下，对于<img class="inline-scan" src="../notation/p0225/m006.png" alt="原书行内记号" width="498" height="59" style="width:6.225em;height:auto;vertical-align:-0.255em">

若 f″(x) ≥ 0，则

[![原书公式，第 200 页](../scans/zh-display/p0225-b001-2.png)](../scans/zh-display/p0225-b001-2.png)

<img class="inline-scan" src="../notation/p0225/m007.png" alt="原书行内记号" width="91" height="62" style="width:1.138em;height:auto;vertical-align:-0.042em"> 设 <img class="inline-scan" src="../notation/p0225/m008.png" alt="原书行内记号" width="142" height="83" style="width:1.775em;height:auto;vertical-align:-0.317em"> 为函数，使得 <img class="inline-scan" src="../../scans/p0225/i005.png" alt="原书行内记号" width="313" height="81" style="width:3.913em;height:auto;vertical-align:-0.313em"> 对所有 <img class="inline-scan" src="../../scans/p0225/i006.png" alt="原书行内记号" width="39" height="35" style="width:0.488em;height:auto;vertical-align:0.038em"> 的值成立，并设 <img class="inline-scan" src="../../scans/p0225/i007.png" alt="原书行内记号" width="267" height="71" style="width:3.338em;height:auto;vertical-align:-0.175em"> 为任意连续函数。则

[![原书公式，第 200 页](../scans/zh-display/p0225-b002-1.png)](../scans/zh-display/p0225-b002-1.png)

对应的两个函数为 (i) x¹ᐟ² 和 (ii) tan x。

(b) 计算

[![原书公式，第 200 页](../scans/zh-display/p0225-b002-4.png)](../scans/zh-display/p0225-b002-4.png)

<img class="inline-scan" src="../notation/p0225/expr-0c8fd43cfd729b.png" alt="原书行内公式" width="185" height="73" style="width:2.313em;height:auto;vertical-align:-0.193em"> 直接求导并写出相应的积分 <img class="inline-scan" src="../notation/p0225/m009.png" alt="原书行内记号" width="59" height="58" style="width:0.738em;height:auto;vertical-align:-0.068em"> 设 <img class="inline-scan" src="../notation/p0225/m010.png" alt="原书行内记号" width="140" height="84" style="width:1.750em;height:auto;vertical-align:-0.343em"> 对所有实数 <img class="inline-scan" src="../notation/p0225/m011.png" alt="原书行内记号" width="58" height="43" style="width:0.725em;height:auto;vertical-align:-0.055em"> 值均具有一阶和二阶导数，证明

该 若 f(x) 处处为正且为凹函数，<a class="formula-context" data-focus="0.61877,0.00000,0.73313,0.73630" href="../../scans/p0225/b003.png" aria-label="在原书图中定位此式">见原式</a> 为常数。
