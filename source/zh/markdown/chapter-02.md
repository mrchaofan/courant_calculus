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

[![原书图文，第 120 页](../../scans/p0145/b001.png)](../../scans/p0145/b001.png)

莱布尼茨及其直接后继者利用这一强有力的工具做出了各种各样的应用，但无人能完全阐明其工作中所涉及的基本概念。他们的论证以“无穷小量”的方式进行了运用，这些方式在逻辑上是不可辩护且缺乏说服力的。直到十九世纪，通过对极限概念的精心表述以及对数连续体的分析，才最终实现了澄清，后者将在第 <img class="inline-scan" src="../../scans/p0145/i002.png" alt="原书行内记号" width="81" height="62" style="width:0.944em;height:auto;vertical-align:-0.035em"> 章中阐述。我们首先讨论基本概念。这些概念只有通过具体的实例和例子才能被充分领会；因此，正如本书中的许多地方一样，建议读者在吸收后续章节中更多具体和具体的材料后，仔细重新研读理论性和概括性的部分。

[![原书图文，第 120 页](../../scans/p0145/b002.png)](../../scans/p0145/b002.png)

### 2.1 积分 {#chapter-02-s1}

[![原书图文，第 120 页](../../scans/p0145/b003.png)](../../scans/p0145/b003.png)

只有经过长期的发展，积分与微分的系统方法才满足了精确描述几何和自然科学中产生的直观概念的需要。微分是描述曲线切线 <img class="inline-scan" src="../../scans/p0145/i003.png" alt="原书行内记号" width="137" height="63" style="width:1.596em;height:auto;vertical-align:-0.012em"> 运动粒子的速度，或更一般地，变化率概念的必要工具。区域面积（其边界为曲线）的直观概念，在积分过程中找到了其精确的数学表述。几何学和物理学中的许多其他相关概念也需要积分，正如我们将要看到的。<img class="inline-scan" src="../../scans/p0145/i004.png" alt="原书行内记号" width="77" height="60" style="width:0.897em;height:auto;vertical-align:-0.012em"> 在本节中，我们将引入积分的概念，并将其与测量由曲线围成的平面区域面积的问题联系起来。

[![原书图文，第 120 页](../../scans/p0145/b004.png)](../../scans/p0145/b004.png)

面积。我们有一种直观的感觉：包含在封闭曲线内的区域具有一个“面积”，该面积度量了曲线内部的方单位数量。然而，如何以精确的术语描述这一面积度量，需要一系列数学步骤。面积的基本性质（由直觉暗示）如下：面积是一个（正）数（依赖于长度单位的选取）；该数对于全等图形是相同的；对于所有

[![原书图文，第 120 页](../../scans/p0145/b005.png)](../../scans/p0145/b005.png)

<img class="inline-scan" src="../../scans/p0145/i006.png" alt="原书行内记号" width="22" height="31" style="width:0.300em;height:auto;vertical-align:0.286em">微积分的诞生，其延续超过 <img class="inline-scan" src="../../scans/p0145/i007.png" alt="原书行内记号" width="141" height="52" style="width:1.923em;height:auto;vertical-align:-0.014em"> 年，是科学发现历史中最引人入胜的篇章之一。感兴趣的读者可参考卡尔·<img class="inline-scan" src="../../scans/p0145/i008.png" alt="原书行内记号" width="63" height="50" style="width:0.859em;height:auto;vertical-align:-0.014em"> 博耶的《微积分概念》，哈夫纳出版公司，<img class="inline-scan" src="../notation/p0145/m001.png" alt="原书行内记号" width="151" height="54" style="width:2.071em;height:auto;vertical-align:-0.019em"> 另见 <img class="inline-scan" src="../notation/p0145/m002.png" alt="原书行内记号" width="71" height="54" style="width:0.974em;height:auto;vertical-align:-0.019em"> 托埃普利茨的《微积分》，<img class="inline-scan" src="../notation/p0145/m003.png" alt="原书行内记号" width="47" height="53" style="width:0.645em;height:auto;vertical-align:-0.019em"> 遗传方法，大学

[![原书图文，第 120 页](../../scans/p0145/b006.png)](../../scans/p0145/b006.png)

<a id="page-146"></a>

## 第 121 页

[原始扫描页](../../scans/p0146.png)

[![原书图文，第 121 页](../../scans/p0146/b001.png)](../../scans/p0146/b001.png)

矩形面积等于相邻两边长度之积；最后，对于由若干部分组成的区域，整体的面积等于各部分面积之和。

一个直接推论的事实是：对于一个区域 <img class="inline-scan" src="../../scans/p0146/i001.png" alt="原书行内记号" width="55" height="60" style="width:0.641em;height:auto;vertical-align:0.000em">，若它是区域 <img class="inline-scan" src="../../scans/p0146/i002.png" alt="原书行内记号" width="73" height="71" style="width:0.850em;height:auto;vertical-align:-0.163em"> 的一部分，则区域 <img class="inline-scan" src="../../scans/p0146/i003.png" alt="原书行内记号" width="54" height="60" style="width:0.629em;height:auto;vertical-align:-0.012em"> 的面积不可能超过区域 <img class="inline-scan" src="../../scans/p0146/i004.png" alt="原书行内记号" width="72" height="60" style="width:0.839em;height:auto;vertical-align:-0.012em"> 的面积。这些性质使得能够直接计算任何可分解为有限个矩形的图形的面积。更一般地，为了赋予区域 <img class="inline-scan" src="../../scans/p0146/i006.png" alt="原书行内记号" width="58" height="60" style="width:0.676em;height:auto;vertical-align:-0.012em"> 的面积一个值 <img class="inline-scan" src="../../scans/p0146/i005.png" alt="原书行内记号" width="138" height="60" style="width:1.608em;height:auto;vertical-align:-0.012em">，我们考虑

[![原书图文，第 121 页](../../scans/p0146/b002.png)](../../scans/p0146/b002.png)

另外两个区域 <img class="inline-scan" src="../notation/p0146/m001.png" alt="原书行内记号" width="80" height="68" style="width:0.932em;height:auto;vertical-align:-0.063em">（内接）和 <img class="inline-scan" src="../notation/p0146/m002.png" alt="原书行内记号" width="89" height="68" style="width:1.037em;height:auto;vertical-align:-0.040em">（外切）可分解为图 2.1 所示。面积的近似。

分割为矩形，其中 <img class="inline-scan" src="../../scans/p0146/i007.png" alt="原书行内记号" width="86" height="65" style="width:1.002em;height:auto;vertical-align:-0.035em"> 包含 R 且 <img class="inline-scan" src="../../scans/p0146/i008.png" alt="原书行内记号" width="78" height="65" style="width:0.909em;height:auto;vertical-align:-0.035em"> 包含于 <img class="inline-scan" src="../../scans/p0146/i009.png" alt="原书行内记号" width="207" height="78" style="width:2.412em;height:auto;vertical-align:-0.210em">。

[![原书图文，第 121 页](../../scans/p0146/b003.png)](../../scans/p0146/b003.png)

图 <img class="inline-scan" src="../notation/p0146/m003.png" alt="原书行内记号" width="152" height="79" style="width:1.771em;height:auto;vertical-align:-0.202em">因此，我们至少知道 <img class="inline-scan" src="../notation/p0146/m004.png" alt="原书行内记号" width="63" height="61" style="width:0.734em;height:auto;vertical-align:-0.027em"> 必须介于 <img class="inline-scan" src="../notation/p0146/m005.png" alt="原书行内记号" width="81" height="66" style="width:0.944em;height:auto;vertical-align:-0.004em"> 与 <img class="inline-scan" src="../notation/p0146/m006.png" alt="原书行内记号" width="109" height="67" style="width:1.270em;height:auto;vertical-align:-0.015em"> 的面积之间。若找到由矩形分割而成的外切区域序列 <img class="inline-scan" src="../../scans/p0146/i012.png" alt="原书行内记号" width="122" height="82" style="width:1.421em;height:auto;vertical-align:-0.221em"> 和内切区域序列 <img class="inline-scan" src="../../scans/p0146/i013.png" alt="原书行内记号" width="113" height="82" style="width:1.317em;height:auto;vertical-align:-0.221em">，使得当 <img class="inline-scan" src="../../scans/p0146/i016.png" alt="原书行内记号" width="38" height="42" style="width:0.443em;height:auto;vertical-align:-0.035em"> 趋于无穷大时，<img class="inline-scan" src="../notation/p0146/m007.png" alt="原书行内记号" width="125" height="83" style="width:1.456em;height:auto;vertical-align:-0.238em"> 与 <img class="inline-scan" src="../../scans/p0146/i015.png" alt="原书行内记号" width="113" height="83" style="width:1.317em;height:auto;vertical-align:-0.210em"> 的面积具有相同的极限，则 <img class="inline-scan" src="../../scans/p0146/i011.png" alt="原书行内记号" width="57" height="59" style="width:0.664em;height:auto;vertical-align:-0.012em"> 的值便完全确定。这就是“穷竭法”，一种可追溯至古代的方法，用于在初等几何中描述圆的面积。¹这一直观想法的精确表述现在导出了积分的概念。

<img class="inline-scan" src="../../scans/p0146/i018.png" alt="原书行内记号" width="62" height="60" style="width:0.737em;height:auto;vertical-align:0.000em"> 积分作为面积 曲线 <img class="inline-scan" src="../notation/p0146/m008.png" alt="原书行内记号" width="43" height="44" style="width:0.511em;height:auto;vertical-align:-0.029em"> 下方的面积 积分的解析概念产生于我们将面积与函数相联系：我们考虑一个区域，该区域在左侧和

[![原书图文，第 121 页](../../scans/p0146/b004.png)](../../scans/p0146/b004.png)

<img class="inline-scan" src="../../scans/p0146/i020.png" alt="原书行内记号" width="20" height="31" style="width:0.273em;height:auto;vertical-align:0.314em">当然，我们可以使用任何类型的内接和外切多边形，因为多边形可以分解为直角三角形，而直角三角形的面积显然等于以其为边的矩形面积的一半。

<a id="page-147"></a>

## 第 122 页

[原始扫描页](../../scans/p0147.png)

由垂直线 <img class="inline-scan" src="../notation/p0147/m001.png" alt="原书行内记号" width="209" height="45" style="width:2.435em;height:auto;vertical-align:-0.040em"> 和 <img class="inline-scan" src="../notation/p0147/m002.png" alt="原书行内记号" width="229" height="77" style="width:2.668em;height:auto;vertical-align:-0.179em"> 限定的区域，下方由 <i>x</i> 轴界定，上方由正连续 <img class="inline-scan" src="../notation/p0147/m004.png" alt="原书行内记号" width="457" height="82" style="width:5.324em;height:auto;vertical-align:-0.214em"> 的图像界定（图 <img class="inline-scan" src="../notation/p0147/m005.png" alt="原书行内记号" width="153" height="80" style="width:1.783em;height:auto;vertical-align:-0.214em">）。这通常简称为“曲线下方的面积”。就现在而言，我们接受这样一个直观想法：此类区域的面积是一个确定的

[![原书图文，第 122 页](../../scans/p0147/b001.png)](../../scans/p0147/b001.png)

数。我们称这个区域 <img class="inline-scan" src="../notation/p0147/m006.png" alt="原书行内记号" width="106" height="85" style="width:1.235em;height:auto;vertical-align:-0.203em"> 为函数 <img class="inline-scan" src="../notation/p0147/m008.png" alt="原书行内记号" width="351" height="80" style="width:4.089em;height:auto;vertical-align:-0.203em"> 的积分。图 2.2。

极限 <img class="inline-scan" src="../notation/p0147/m009.png" alt="原书行内记号" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.050em"> 和 <img class="inline-scan" src="../notation/p0147/m010.png" alt="原书行内记号" width="61" height="65" style="width:0.711em;height:auto;vertical-align:-0.050em">。在寻求 <img class="inline-scan" src="../../scans/p0147/i006.png" alt="原书行内记号" width="103" height="84" style="width:1.200em;height:auto;vertical-align:-0.221em"> 的数值时，我们采用矩形面积之和的近似值。为此，我们将区间<img class="inline-scan" src="../../scans/p0147/i007.png" alt="原书行内记号" width="179" height="79" style="width:2.085em;height:auto;vertical-align:-0.198em">的<i>x</i>轴到<img class="inline-scan" src="../notation/p0147/m012.png" alt="原书行内记号" width="67" height="53" style="width:0.781em;height:auto;vertical-align:-0.015em">（小的）部分，不必大小相同，我们将它们称为胞。在每一个分划点处，我们作一条垂直于 <i>x</i> 轴的直线，直至曲线。该区域

[![原书图文，第 122 页](../../scans/p0147/b002.png)](../../scans/p0147/b002.png)

其面积为 <img class="inline-scan" src="../notation/p0147/m013.png" alt="原书行内记号" width="104" height="86" style="width:1.212em;height:auto;vertical-align:-0.249em">，因此被划分为 <img class="inline-scan" src="../notation/p0147/m014.png" alt="原书行内记号" width="457" height="87" style="width:5.324em;height:auto;vertical-align:-0.273em"> 条，每条由图 2.3 的一部分所界定。

函数 <img class="inline-scan" src="../../scans/p0147/i010.png" alt="原书行内记号" width="152" height="86" style="width:1.771em;height:auto;vertical-align:-0.280em"> 的图像，并由三段直线段

[![原书图文，第 122 页](../../scans/p0147/b003.png)](../../scans/p0147/b003.png)

面积或积分作为 <img class="inline-scan" src="../notation/p0147/m015.png" alt="原书行内记号" width="41" height="44" style="width:0.487em;height:auto;vertical-align:-0.017em"> 和的极限。精确计算此类条带的面积并不比计算原区域的面积更容易。然而，通过外接和的内接条带的面积从上方和下方分别近似每个条带的面积，则是一个进步。

[![原书图文，第 122 页](../../scans/p0147/b004.png)](../../scans/p0147/b004.png)

<img class="inline-scan" src="../../scans/p0147/i016.png" alt="原书行内记号" width="21" height="30" style="width:0.296em;height:auto;vertical-align:0.311em"> 使用“极限”一词来指代积分区间的端点时，不应产生歧义。

<a id="page-148"></a>

## 第 123 页

[原始扫描页](../../scans/p0148.png)

内接矩形，其底边相同，其中条带的弯曲边界被替换为一条水平线，该线距离 <i>x</i> 轴的距离为 <img class="inline-scan" src="../../scans/p0148/i002.png" alt="原书行内记号" width="151" height="85" style="width:1.759em;height:auto;vertical-align:-0.245em"> 在该格点内（图 <img class="inline-scan" src="../notation/p0148/m001.png" alt="原书行内记号" width="152" height="80" style="width:1.771em;height:auto;vertical-align:-0.238em">）的最大值或最小值。更一般地，我们得到一个中间近似值。

[![原书图文，第 123 页](../../scans/p0148/b001.png)](../../scans/p0148/b001.png)

如果我们用同底且如图 2.4 所示的矩形来代替该条带，

由任意一条与条带弯曲边界相交的水平线（见图 <img class="inline-scan" src="../../scans/p0148/i004.png" alt="原书行内记号" width="151" height="79" style="width:1.759em;height:auto;vertical-align:-0.210em">）。分析上，这相当于在每个单元格中将函数 <img class="inline-scan" src="../../scans/p0148/i005.png" alt="原书行内记号" width="153" height="85" style="width:1.783em;height:auto;vertical-align:-0.280em"> 替换为某个中间常数。我们用 <img class="inline-scan" src="../../scans/p0148/i006.png" alt="原书行内记号" width="85" height="76" style="width:0.990em;height:auto;vertical-align:-0.198em"> 表示由 <img class="inline-scan" src="../../scans/p0148/i007.png" alt="原书行内记号" width="39" height="41" style="width:0.454em;height:auto;vertical-align:0.000em"> 个矩形面积之和。直觉告诉我们，当我们使分割越来越细时，值 <img class="inline-scan" src="../../scans/p0148/i008.png" alt="原书行内记号" width="85" height="76" style="width:0.990em;height:auto;vertical-align:-0.221em"> 趋于 <img class="inline-scan" src="../../scans/p0148/i009.png" alt="原书行内记号" width="102" height="83" style="width:1.188em;height:auto;vertical-align:-0.221em">，即

[![原书图文，第 123 页](../../scans/p0148/b002.png)](../../scans/p0148/b002.png)

是，如果我们让 <img class="inline-scan" src="../notation/p0148/m002.png" alt="原书行内记号" width="41" height="44" style="width:0.478em;height:auto;vertical-align:-0.040em"> 无限增大，而图 2.5 中最大的长度……

单个小格趋于零。在此方式下，<img class="inline-scan" src="../../scans/p0148/i010.png" alt="原书行内记号" width="103" height="84" style="width:1.200em;height:auto;vertical-align:-0.221em"> 被表示为矩形面积之和的极限。

<img class="inline-scan" src="../../scans/p0148/i011.png" alt="原书行内记号" width="58" height="42" style="width:0.682em;height:auto;vertical-align:-0.012em"> 积分的解析定义。符号、定义与积分的存在性。在前一段中，我们将曲线下的面积接受为一个直观给定的量，随后将其表示为一个极限值。现在我们要反转这一过程。我们不再诉诸于

<a id="page-149"></a>

## 第 124 页

[原始扫描页](../../scans/p0149.png)

直觉在于为连续曲线下的区域赋予面积；相反，我们将纯粹地从分析的角度开始，从和入手。

[![原书图文，第 124 页](../../scans/p0149/b001.png)](../../scans/p0149/b001.png)

<img class="inline-scan" src="../notation/p0149/m001.png" alt="原书行内记号" width="87" height="78" style="width:1.014em;height:auto;vertical-align:-0.225em"> 如前定义，我们将证明这些和趋于一个确定的极限。该极限即为积分与面积的精确定义。

[![原书图文，第 124 页](../../scans/p0149/b002.png)](../../scans/p0149/b002.png)

设函数 f(x) 在闭区间 a ≤ x ≤ b 上连续，其值未必为正。我们用 n − 1 个分点分割这个区间。

图 2.6　积分的解析定义。

点 <img class="inline-scan" src="../notation/p0149/m006.png" alt="原书行内记号" width="337" height="60" style="width:3.926em;height:auto;vertical-align:-0.203em">、<img class="inline-scan" src="../notation/p0149/m007.png" alt="原书行内记号" width="146" height="60" style="width:1.701em;height:auto;vertical-align:-0.203em"> 落入 <img class="inline-scan" src="../notation/p0149/m008.png" alt="原书行内记号" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.028em"> 个等长或不等长的区间中，其中还包含 <img class="inline-scan" src="../notation/p0149/m009.png" alt="原书行内记号" width="655" height="81" style="width:7.631em;height:auto;vertical-align:-0.203em">。图 <img class="inline-scan" src="../notation/p0149/m010.png" alt="原书行内记号" width="151" height="79" style="width:1.759em;height:auto;vertical-align:-0.203em">。在每个闭子区间 <img class="inline-scan" src="../notation/p0149/m011.png" alt="原书行内记号" width="287" height="83" style="width:3.344em;height:auto;vertical-align:-0.191em"> 或小区中，任意选取一点 <img class="inline-scan" src="../notation/p0149/m012.png" alt="原书行内记号" width="62" height="84" style="width:0.722em;height:auto;vertical-align:-0.238em">。我们构成和

[![原书图文，第 124 页](../../scans/p0149/b003.png)](../../scans/p0149/b003.png)

符号 11 不应被解释为因子，而应仅理解为指示其后变量的取值之差。因此，<img class="inline-scan" src="../notation/p0149/m013.png" alt="原书行内记号" width="345" height="75" style="width:4.759em;height:auto;vertical-align:-0.294em"> 表示 <img class="inline-scan" src="../notation/p0149/expr-fd24bbfbb8080c.png" alt="原书行内公式" width="277" height="48" style="width:4.749em;height:auto;vertical-align:-0.074em">，即 <a class="formula-context" data-focus="0.41854,0.88438,0.43865,1.00000" href="../../scans/p0149/b003.png" aria-label="在原书图中定位此式">见原式</a> 的连续取值之差。

<a id="page-150"></a>

## 第 125 页

[原始扫描页](../../scans/p0150.png)

利用求和符号，我们可更简洁地写出

[![原书图文，第 125 页](../../scans/p0150/b001.png)](../../scans/p0150/b001.png)

或者，如果 <img class="inline-scan" src="../notation/p0150/m001.png" alt="原书行内记号" width="152" height="81" style="width:1.771em;height:auto;vertical-align:-0.226em"> 为正，则 <img class="inline-scan" src="../notation/p0150/m002.png" alt="原书行内记号" width="87" height="78" style="width:1.014em;height:auto;vertical-align:-0.226em"> 表示将每个子区间中的 <img class="inline-scan" src="../../scans/p0150/i001.png" alt="原书行内记号" width="57" height="77" style="width:0.664em;height:auto;vertical-align:-0.186em"> 替换为常数 <img class="inline-scan" src="../notation/p0150/m003.png" alt="原书行内记号" width="194" height="88" style="width:2.260em;height:auto;vertical-align:-0.273em"> 所得曲线下的面积。当然，求和 <img class="inline-scan" src="../notation/p0150/m004.png" alt="原书行内记号" width="88" height="79" style="width:1.025em;height:auto;vertical-align:-0.214em"> 可以在不假设 <img class="inline-scan" src="../notation/p0150/m005.png" alt="原书行内记号" width="58" height="79" style="width:0.676em;height:auto;vertical-align:-0.203em"> 为正的情况下形成。直觉上似乎可以认为，当区间数 <img class="inline-scan" src="../../scans/p0150/i008.png" alt="原书行内记号" width="39" height="41" style="width:0.454em;height:auto;vertical-align:-0.012em"> 无限增加时，和 <img class="inline-scan" src="../../scans/p0150/i006.png" alt="原书行内记号" width="84" height="76" style="width:0.979em;height:auto;vertical-align:-0.198em"> 必须趋于一个极限 <img class="inline-scan" src="../../scans/p0150/i007.png" alt="原书行内记号" width="102" height="84" style="width:1.188em;height:auto;vertical-align:-0.221em">，同时最大子区间的长度趋于零。这将意味着极限 <img class="inline-scan" src="../../scans/p0150/i009.png" alt="原书行内记号" width="103" height="84" style="width:1.200em;height:auto;vertical-align:-0.198em"> 的值独立于

[![原书图文，第 125 页](../../scans/p0150/b002.png)](../../scans/p0150/b002.png)

划分点 <img class="inline-scan" src="../notation/p0150/m006.png" alt="原书行内记号" width="342" height="59" style="width:3.984em;height:auto;vertical-align:-0.214em">、<img class="inline-scan" src="../notation/p0150/m007.png" alt="原书行内记号" width="145" height="61" style="width:1.689em;height:auto;vertical-align:-0.249em"> 以及中间点 <img class="inline-scan" src="../../scans/p0150/i010.png" alt="原书行内记号" width="485" height="78" style="width:5.650em;height:auto;vertical-align:-0.151em"> 的特定选取方式。我们称 <img class="inline-scan" src="../notation/p0150/m008.png" alt="原书行内记号" width="105" height="85" style="width:1.223em;height:auto;vertical-align:-0.190em"> 为介于 <img class="inline-scan" src="../notation/p0150/m010.png" alt="原书行内记号" width="43" height="43" style="width:0.501em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0150/m011.png" alt="原书行内记号" width="59" height="64" style="width:0.687em;height:auto;vertical-align:-0.028em"> 之间的 <img class="inline-scan" src="../notation/p0150/m009.png" alt="原书行内记号" width="236" height="86" style="width:2.750em;height:auto;vertical-align:-0.273em">。几何直观，无论多么令人信服，仅能作为我们分析极限过程的指南；因此，需要一种分析上的论证，我们必须为上述极限所描述的积分的存在性提供证明。此外，正如前文所述，我们完全不必坚持函数 <img class="inline-scan" src="../notation/p0150/m012.png" alt="原书行内记号" width="61" height="86" style="width:0.711em;height:auto;vertical-align:-0.284em"> 在该区间内为正这一假设。

因此，我们断言存在定理。对于任何连续函数 <img class="inline-scan" src="../notation/p0150/m014.png" alt="原书行内记号" width="308" height="83" style="width:3.696em;height:auto;vertical-align:-0.221em"> 在闭区间 <img class="inline-scan" src="../notation/p0150/m015.png" alt="原书行内记号" width="171" height="80" style="width:2.052em;height:auto;vertical-align:-0.232em"> 上，其积分作为极限 <img class="inline-scan" src="../notation/p0150/m016.png" alt="原书行内记号" width="83" height="80" style="width:0.996em;height:auto;vertical-align:-0.232em"> 存在，该极限为上述的求和 <img class="inline-scan" src="../notation/p0150/m017.png" alt="原书行内记号" width="86" height="78" style="width:1.032em;height:auto;vertical-align:-0.232em">（独立于 <img class="inline-scan" src="../../scans/p0150/i024.png" alt="原书行内记号" width="83" height="78" style="width:0.996em;height:auto;vertical-align:-0.204em"> 点的选取 <img class="inline-scan" src="../../scans/p0150/i025.png" alt="原书行内记号" width="83" height="78" style="width:0.996em;height:auto;vertical-align:-0.192em">）。

[![原书图文，第 125 页](../../scans/p0150/b003.png)](../../scans/p0150/b003.png)

细分 <img class="inline-scan" src="../notation/p0150/m018.png" alt="原书行内记号" width="441" height="61" style="width:5.292em;height:auto;vertical-align:-0.221em"> 和 <img class="inline-scan" src="../notation/p0150/m019.png" alt="原书行内记号" width="85" height="79" style="width:1.020em;height:auto;vertical-align:-0.197em"> 的中间点 <img class="inline-scan" src="../notation/p0150/m020.png" alt="原书行内记号" width="217" height="80" style="width:2.604em;height:auto;vertical-align:-0.185em">、<img class="inline-scan" src="../notation/p0150/m021.png" alt="原书行内记号" width="184" height="81" style="width:2.208em;height:auto;vertical-align:-0.197em">，只要最大的长度 <img class="inline-scan" src="../../scans/p0150/i026.png" alt="原书行内记号" width="119" height="87" style="width:1.428em;height:auto;vertical-align:-0.276em"> 趋于零。

在考虑补充材料 <img class="inline-scan" src="../../scans/p0150/i027.png" alt="原书行内记号" width="288" height="85" style="width:3.355em;height:auto;vertical-align:-0.256em"> 中积分的存在性证明之前，我们将首先获得一些经验和直观。莱布尼茨记号 <img class="inline-scan" src="../../scans/p0150/i028.png" alt="原书行内记号" width="118" height="84" style="width:1.416em;height:auto;vertical-align:-0.276em"> 积分。将积分定义为和的极限，促使莱布尼茨用以下符号来表示积分：

[![原书图文，第 125 页](../../scans/p0150/b004.png)](../../scans/p0150/b004.png)

积分号是莱布尼茨时代使用的长形符号 <img class="inline-scan" src="../../scans/p0150/i029.png" alt="原书行内记号" width="51" height="60" style="width:0.594em;height:auto;vertical-align:-0.012em"> 对求和符号的修改。从有限分割为部分 <img class="inline-scan" src="../../scans/p0150/i030.png" alt="原书行内记号" width="121" height="84" style="width:1.410em;height:auto;vertical-align:-0.233em"> 过渡到极限，通过用字母 <img class="inline-scan" src="../../scans/p0150/i031.png" alt="原书行内记号" width="48" height="63" style="width:0.559em;height:auto;vertical-align:-0.012em"> 代替 <img class="inline-scan" src="../../scans/p0150/i032.png" alt="原书行内记号" width="178" height="65" style="width:2.074em;height:auto;vertical-align:-0.023em"> 来表示。然而，在使用这种记号时，我们不得容忍

<a id="page-151"></a>

## 第 126 页

[原始扫描页](../../scans/p0151.png)

十八世纪将 <img class="inline-scan" src="../../scans/p0151/i001.png" alt="原书行内记号" width="82" height="63" style="width:0.955em;height:auto;vertical-align:-0.023em"> 视为“无限小”或“无穷小量”，或将积分视为“无穷多个无穷小量之和”的玄想，这种观念缺乏清晰的含义，并掩盖了我们此前以精确方式所建立的结论。从我们当前的观点来看，各个符号

[![原书图文，第 126 页](../../scans/p0151/b001.png)](../../scans/p0151/b001.png)

<img class="inline-scan" src="../notation/p0151/m001.png" alt="原书行内记号" width="86" height="64" style="width:1.002em;height:auto;vertical-align:-0.016em"> 尚未定义。符号组合 <a class="formula-context" data-focus="0.01155,0.48871,0.13872,0.83434" href="../../scans/p0151/b001.png" aria-label="在原书图中定位此式">见原式</a> 的启发式定义如下：对于定义在区间 <img class="inline-scan" src="../notation/p0151/expr-1c39e00d0122c6.png" alt="原书行内公式" width="174" height="80" style="width:2.027em;height:auto;vertical-align:-0.191em"> 上的函数 <img class="inline-scan" src="../notation/p0151/expr-70429916c69feb.png" alt="原书行内公式" width="455" height="84" style="width:5.301em;height:auto;vertical-align:-0.203em">，通过构造普通和 <img class="inline-scan" src="../../scans/p0151/i002.png" alt="原书行内记号" width="85" height="77" style="width:0.990em;height:auto;vertical-align:-0.198em">，并取 <img class="inline-scan" src="../../scans/p0151/i003.png" alt="原书行内记号" width="267" height="45" style="width:3.111em;height:auto;vertical-align:-0.023em"> 的极限来定义。我们用于积分变量的那个特定符号是 a

[![原书图文，第 126 页](../../scans/p0151/b002.png)](../../scans/p0151/b002.png)

完全无关之事（正如在求和符号的记法中一样，见图 2.7）。

不管我们将求和的指标称为什么；而是

[![原书图文，第 126 页](../../scans/p0151/b003.png)](../../scans/p0151/b003.png)

<a class="formula-context" data-focus="0.00914,0.18360,0.13716,0.52354" href="../../scans/p0151/b003.png" aria-label="在原书图中定位此式">见原式</a> 我们同样可以写成 <a class="formula-context" data-focus="0.58485,0.18360,0.70110,0.52354" href="../../scans/p0151/b003.png" aria-label="在原书图中定位此式">见原式</a> 或 <a class="formula-context" data-focus="0.76553,0.18360,0.89986,0.52354" href="../../scans/p0151/b003.png" aria-label="在原书图中定位此式">见原式</a>。被记为 <img class="inline-scan" src="../notation/p0151/m002.png" alt="原书行内记号" width="58" height="80" style="width:0.676em;height:auto;vertical-align:-0.214em"> 的被积函数是定义在区间 <img class="inline-scan" src="../notation/p0151/m004.png" alt="原书行内记号" width="173" height="80" style="width:2.016em;height:auto;vertical-align:-0.191em"> 上的关于独立变量 <img class="inline-scan" src="../notation/p0151/m003.png" alt="原书行内记号" width="44" height="51" style="width:0.513em;height:auto;vertical-align:-0.098em"> 的函数，而变量的名称无关紧要。仅结尾

[![原书图文，第 126 页](../../scans/p0151/b004.png)](../../scans/p0151/b004.png)

积分区间 <img class="inline-scan" src="../notation/p0151/m005.png" alt="原书行内记号" width="42" height="47" style="width:0.489em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0151/m006.png" alt="原书行内记号" width="41" height="64" style="width:0.478em;height:auto;vertical-align:-0.040em"> 的点对给定值影响积分的值！在我们所定义的框架下，诸如 <a class="formula-context" data-focus="0.52456,0.49205,0.66121,0.83769" href="../../scans/p0151/b004.png" aria-label="在原书图中定位此式">见原式</a> 或 <a class="formula-context" data-focus="0.71022,0.49205,0.84811,0.83769" href="../../scans/p0151/b004.png" aria-label="在原书图中定位此式">见原式</a> 这类表达式，其中积分变量与区间的 <img class="inline-scan" src="../../scans/p0151/i005.png" alt="原书行内记号" width="341" height="84" style="width:3.973em;height:auto;vertical-align:-0.280em"> 使用了相同的字母，是令人误解的，因此最初应避免使用。

[![原书图文，第 126 页](../../scans/p0151/b005.png)](../../scans/p0151/b005.png)

如果被积函数 <img class="inline-scan" src="../notation/p0151/m007.png" alt="原书行内记号" width="151" height="83" style="width:1.732em;height:auto;vertical-align:-0.210em"> 在区间 <img class="inline-scan" src="../notation/p0151/m008.png" alt="原书行内记号" width="196" height="80" style="width:2.249em;height:auto;vertical-align:-0.222em"> 上为正，那么我们可以立即将 <a class="formula-context" data-focus="0.29691,0.38410,0.42656,0.63655" href="../../scans/p0151/b005.png" aria-label="在原书图中定位此式">见原式</a> 识别为由曲线 f 的图像与直线 <img class="inline-scan" src="../notation/p0151/m009.png" alt="原书行内记号" width="487" height="77" style="width:5.674em;height:auto;vertical-align:-0.155em"> 及 <img class="inline-scan" src="../notation/p0151/m010.png" alt="原书行内记号" width="228" height="78" style="width:2.656em;height:auto;vertical-align:-0.179em"> 所围成的面积。<img class="inline-scan" src="../notation/p0151/m011.png" alt="原书行内记号" width="496" height="81" style="width:5.779em;height:auto;vertical-align:-0.202em"> 的积分，其分析定义为和的极限 <img class="inline-scan" src="../../scans/p0151/i006.png" alt="原书行内记号" width="85" height="77" style="width:0.990em;height:auto;vertical-align:-0.210em">，且该定义不依赖于对 <img class="inline-scan" src="../notation/p0151/m012.png" alt="原书行内记号" width="215" height="83" style="width:2.505em;height:auto;vertical-align:-0.214em"> 符号的任何假设，在区间的全部或部分中为负，其唯一作用便是使我们在和中的相应因子 <img class="inline-scan" src="../../scans/p0151/i008.png" alt="原书行内记号" width="172" height="86" style="width:2.004em;height:auto;vertical-align:-0.256em"> 变为负。

<a id="page-152"></a>

## 第 127 页

[原始扫描页](../../scans/p0152.png)

[![原书图文，第 127 页](../../scans/p0152/b001.png)](../../scans/p0152/b001.png)

图 2.8

用负号代替正号。那么，对于曲线位于 <i>x</i> 轴下方的部分所围成的区域，我们自然赋予其负面积。于是，积分将是正项与负项之和，分别对应于曲线位于轴上方和下方的部分。

[![原书图文，第 127 页](../../scans/p0152/b002.png)](../../scans/p0152/b002.png)

<img class="inline-scan" src="../notation/p0152/m001.png" alt="原书行内记号" width="232" height="65" style="width:2.677em;height:auto;vertical-align:-0.051em">（见图 <img class="inline-scan" src="../notation/p0152/m002.png" alt="原书行内记号" width="152" height="80" style="width:1.754em;height:auto;vertical-align:-0.224em">）直观上令人信服的是，即使……

[![原书图文，第 127 页](../../scans/p0152/b003.png)](../../scans/p0152/b003.png)

的<img class="inline-scan" src="../notation/p0152/m003.png" alt="原书行内记号" width="463" height="84" style="width:5.342em;height:auto;vertical-align:-0.235em">它并非处处连续，但在一个或几个点处具有跳跃间断点，类似于图  中曲线所示的函数。<img class="inline-scan" src="../notation/p0152/m004.png" alt="原书行内记号" width="126" height="75" style="width:1.454em;height:auto;vertical-align:-0.166em">其中，曲线下的面积显然<img class="inline-scan" src="../notation/p0152/m005.png" alt="原书行内记号" width="243" height="68" style="width:2.804em;height:auto;vertical-align:-0.016em">图<a class="formula-context" data-focus="0.41300,0.86573,0.66372,0.90970" href="../../scans/p0152/b003.png" aria-label="在原书图中定位此式">见原式</a><img class="inline-scan" src="../../scans/p0152/i003.png" alt="原书行内记号" width="21" height="31" style="width:0.307em;height:auto;vertical-align:0.307em">将考虑由任意闭合曲线所围区域的面积，在<img class="inline-scan" src="../../scans/p0152/i004.png" alt="原书行内记号" width="301" height="72" style="width:4.403em;height:auto;vertical-align:-0.278em">2 作为另一个例子，考虑<img class="inline-scan" src="../notation/p0152/expr-4806d9ccb7c243.png" alt="原书行内公式" width="388" height="75" style="width:5.657em;height:auto;vertical-align:-0.326em">在<a class="formula-context" data-focus="0.58439,0.00000,0.67538,0.28164" href="../../scans/p0152/b004.png" aria-label="在原书图中定位此式">见原式</a>我们有 <img class="inline-scan" src="../notation/p0152/expr-8cb824a456c367.png" alt="原书行内公式" width="336" height="77" style="width:4.899em;height:auto;vertical-align:-0.326em"> 对于

[![原书图文，第 127 页](../../scans/p0152/b004.png)](../../scans/p0152/b004.png)

<img class="inline-scan" src="../notation/p0152/expr-7117e8d41c4a3b.png" alt="原书行内公式" width="181" height="58" style="width:2.626em;height:auto;vertical-align:-0.005em"> 与 <img class="inline-scan" src="../notation/p0152/expr-f5414980a11b25.png" alt="原书行内公式" width="333" height="75" style="width:4.832em;height:auto;vertical-align:-0.222em"> 对于 <img class="inline-scan" src="../notation/p0152/expr-bb751075e42025.png" alt="原书行内公式" width="181" height="61" style="width:2.626em;height:auto;vertical-align:-0.005em">（见图 <img class="inline-scan" src="../notation/p0152/expr-dbe96276d46280.png" alt="原书行内公式" width="129" height="66" style="width:1.872em;height:auto;vertical-align:-0.121em">）。因此 <a class="formula-context" data-focus="0.63579,0.50032,0.83188,0.78549" href="../../scans/p0152/b004.png" aria-label="在原书图中定位此式">见原式</a>

<a id="page-153"></a>

## 第 128 页

[原始扫描页](../../scans/p0153.png)

[![原书图文，第 128 页](../../scans/p0153/b001.png)](../../scans/p0153/b001.png)

因此，前述极限过程对于具有某些间断点的函数，可能确实导致和 <img class="inline-scan" src="../notation/p0153/m001.png" alt="原书行内记号" width="86" height="78" style="width:1.002em;height:auto;vertical-align:-0.214em"> 的确定极限；我们用“可积”这一术语来标示这种可能性。十九世纪中叶，伟大的伯纳德·黎曼首先分析了积分过程对一般函数的适用性。最近，人们引入了积分概念本身的若干推广。然而，这些细化对于旨在直观地把握现象的微积分而言，其直接重要性较小，因此我们不必总是强调函数的可积性，以提醒人们不可积的函数是

[![原书图文，第 128 页](../../scans/p0153/b002.png)](../../scans/p0153/b002.png)

在高级课程中，此处定义的积分被称为黎曼积分，以区别于各种广义积分概念；逼近和 <img class="inline-scan" src="../../scans/p0153/i005.png" alt="原书行内记号" width="85" height="78" style="width:0.990em;height:auto;vertical-align:-0.233em"> 被称为黎曼和。

[![原书图文，第 128 页](../../scans/p0153/b003.png)](../../scans/p0153/b003.png)

### 2.2 积分的初等例子 {#chapter-02-s2}

在若干重要情形中，我们现在能够通过执行规定的极限过程来计算函数的积分。我们将通过选取合适的中间点 <img class="inline-scan" src="../../scans/p0153/i006.png" alt="原书行内记号" width="86" height="77" style="width:1.002em;height:auto;vertical-align:-0.198em"> 并显式计算这些和来实现这一目标 <img class="inline-scan" src="../../scans/p0153/i007.png" alt="原书行内记号" width="59" height="79" style="width:0.687em;height:auto;vertical-align:-0.210em">（通常为单元格的左端点或右端点）。关于积分 <img class="inline-scan" src="../notation/p0153/m002.png" alt="原书行内记号" width="134" height="65" style="width:1.561em;height:auto;vertical-align:-0.028em"> 连续函数的存在定理保证，对于任何其他中间点 <img class="inline-scan" src="../../scans/p0153/i010.png" alt="原书行内记号" width="58" height="80" style="width:0.676em;height:auto;vertical-align:-0.210em"> 的选择以及任何分割方法，<img class="inline-scan" src="../../scans/p0153/i009.png" alt="原书行内记号" width="86" height="76" style="width:1.002em;height:auto;vertical-align:-0.210em"> 的极限均相同。

[![原书图文，第 128 页](../../scans/p0153/b004.png)](../../scans/p0153/b004.png)

<img class="inline-scan" src="../notation/p0153/m003.png" alt="原书行内记号" width="64" height="44" style="width:0.792em;height:auto;vertical-align:-0.042em"> 积分 <img class="inline-scan" src="../notation/p0153/m004.png" alt="原书行内记号" width="139" height="79" style="width:1.720em;height:auto;vertical-align:-0.252em"> 线性函数 首先，我们验证积分确实给出了某些简单几何图形的正确面积值。

<img class="inline-scan" src="../notation/p0153/m005.png" alt="原书行内记号" width="377" height="81" style="width:4.392em;height:auto;vertical-align:-0.226em"> 常数 <img class="inline-scan" src="../notation/p0153/m006.png" alt="原书行内记号" width="158" height="61" style="width:1.841em;height:auto;vertical-align:-0.249em"> 为了计算 <img class="inline-scan" src="../notation/p0153/m007.png" alt="原书行内记号" width="150" height="82" style="width:1.748em;height:auto;vertical-align:-0.214em"> 在 <img class="inline-scan" src="../notation/p0153/m008.png" alt="原书行内记号" width="44" height="44" style="width:0.513em;height:auto;vertical-align:-0.051em"> 与 <img class="inline-scan" src="../notation/p0153/m009.png" alt="原书行内记号" width="43" height="65" style="width:0.501em;height:auto;vertical-align:-0.051em"> 之间的定积分，我们构造和 <img class="inline-scan" src="../../scans/p0153/i015.png" alt="原书行内记号" width="83" height="76" style="width:0.967em;height:auto;vertical-align:-0.221em">（见图 <img class="inline-scan" src="../../scans/p0153/i016.png" alt="原书行内记号" width="188" height="77" style="width:2.190em;height:auto;vertical-align:-0.198em">。由于此处 <img class="inline-scan" src="../notation/p0153/expr-13e58de47e9cd9.png" alt="原书行内公式" width="370" height="86" style="width:4.362em;height:auto;vertical-align:-0.229em"> 我们求得

[![原书图文，第 128 页](../../scans/p0153/b005.png)](../../scans/p0153/b005.png)

因此，同样地

[![原书图文，第 128 页](../../scans/p0153/b006.png)](../../scans/p0153/b006.png)

这仅是高为 <img class="inline-scan" src="../../scans/p0153/i017.png" alt="原书行内记号" width="42" height="59" style="width:0.489em;height:auto;vertical-align:-0.221em">、底为的矩形面积公式。

[![原书图文，第 128 页](../../scans/p0153/b007.png)](../../scans/p0153/b007.png)

<a id="page-154"></a>

## 第 129 页

[原始扫描页](../../scans/p0154.png)

[![原书图文，第 129 页](../../scans/p0154/b001.png)](../../scans/p0154/b001.png)

图 2.10。常数的积分。

被积函数为<a class="formula-context" data-focus="0.36882,0.81080,0.70456,0.86612" href="../../scans/p0154/b001.png" aria-label="在原书图中定位此式">见原式</a>（图。<img class="inline-scan" src="../notation/p0154/m001.png" alt="原书行内记号" width="192" height="81" style="width:2.237em;height:auto;vertical-align:-0.225em">正如我们熟知的初等几何，其值为

[![原书图文，第 129 页](../../scans/p0154/b002.png)](../../scans/p0154/b002.png)

为证实我们的极限过程在分析上导致相同的

[![原书图文，第 129 页](../../scans/p0154/b003.png)](../../scans/p0154/b003.png)

结果，我们将区间从 <img class="inline-scan" src="../notation/p0154/m002.png" alt="原书行内记号" width="44" height="44" style="width:0.513em;height:auto;vertical-align:-0.050em"> 到 <img class="inline-scan" src="../notation/p0154/m003.png" alt="原书行内记号" width="41" height="65" style="width:0.478em;height:auto;vertical-align:-0.050em"> 通过分点划分为 <img class="inline-scan" src="../notation/p0154/m004.png" alt="原书行内记号" width="41" height="43" style="width:0.478em;height:auto;vertical-align:-0.039em"> 等份，如图 2.11 所示。

<a id="page-155"></a>

## 第 130 页

[原始扫描页](../../scans/p0155.png)

[![原书图文，第 130 页](../../scans/p0155/b001.png)](../../scans/p0155/b001.png)

其中 <img class="inline-scan" src="../notation/p0155/m001.png" alt="原书行内记号" width="517" height="86" style="width:6.267em;height:auto;vertical-align:-0.247em"> 取 <img class="inline-scan" src="../notation/p0155/m002.png" alt="原书行内记号" width="61" height="86" style="width:0.739em;height:auto;vertical-align:-0.284em"> 为每个区间的右端点，则积分等于 <img class="inline-scan" src="../../scans/p0155/i001.png" alt="原书行内记号" width="243" height="53" style="width:2.945em;height:auto;vertical-align:-0.024em"> 趋于无穷时的和的极限。

[![原书图文，第 130 页](../../scans/p0155/b002.png)](../../scans/p0155/b002.png)

其中我们使用了等差数列求和的著名公式（参见 <img class="inline-scan" src="../notation/p0155/m003.png" alt="原书行内记号" width="66" height="68" style="width:0.800em;height:auto;vertical-align:-0.296em"> 第 III 章，习题 <img class="inline-scan" src="../notation/p0155/m004.png" alt="原书行内记号" width="85" height="81" style="width:1.030em;height:auto;vertical-align:-0.223em">）。将 <img class="inline-scan" src="../notation/p0155/m005.png" alt="原书行内记号" width="519" height="89" style="width:6.291em;height:auto;vertical-align:-0.284em"> 代入后，我们看到

[![原书图文，第 130 页](../../scans/p0155/b003.png)](../../scans/p0155/b003.png)

由此立即得出

[![原书图文，第 130 页](../../scans/p0155/b004.png)](../../scans/p0155/b004.png)

初等几何并不那么容易导出函数 <img class="inline-scan" src="../notation/p0155/m006.png" alt="原书行内记号" width="367" height="82" style="width:4.448em;height:auto;vertical-align:-0.235em"> 的积分，即确定由抛物线的一段、<i>x</i> 轴的一段以及两条坐标线所围成的区域面积。需要一个真正的极限过程 <img class="inline-scan" src="../../scans/p0155/i007.png" alt="原书行内记号" width="71" height="73" style="width:0.861em;height:auto;vertical-align:-0.109em">。假设

[![原书图文，第 130 页](../../scans/p0155/b005.png)](../../scans/p0155/b005.png)

<img class="inline-scan" src="../notation/p0155/expr-395adfe867613f.png" alt="原书行内公式" width="210" height="73" style="width:2.545em;height:auto;vertical-align:-0.138em"> 我们选取与前一例相同的分点及相同的中间点（见图 <img class="inline-scan" src="../../scans/p0155/i008.png" alt="原书行内记号" width="191" height="78" style="width:2.315em;height:auto;vertical-align:-0.194em">）。因此，函数 <img class="inline-scan" src="../../scans/p0155/i009.png" alt="原书行内记号" width="68" height="60" style="width:0.824em;height:auto;vertical-align:0.012em"> 在区间 <img class="inline-scan" src="../notation/p0155/m007.png" alt="原书行内记号" width="43" height="45" style="width:0.521em;height:auto;vertical-align:-0.029em"> 到 <img class="inline-scan" src="../notation/p0155/m008.png" alt="原书行内记号" width="41" height="65" style="width:0.497em;height:auto;vertical-align:-0.017em"> 上的积分是部分和的极限。

[![原书图文，第 130 页](../../scans/p0155/b006.png)](../../scans/p0155/b006.png)

利用括号内已知和的值，我们求得（参见 [第 58 页](chapter-01.md#page-83)）

[![原书图文，第 130 页](../../scans/p0155/b007.png)](../../scans/p0155/b007.png)

由于 <a class="formula-context" data-focus="0.09378,0.55843,0.24770,0.65253" href="../../scans/p0155/b007.png" aria-label="在原书图中定位此式">见原式</a>，我们有 <img class="inline-scan" src="../../scans/p0155/i011.png" alt="原书行内记号" width="22" height="32" style="width:0.300em;height:auto;vertical-align:0.300em">。有时这被称为“平方”该区域。

<a id="page-156"></a>

## 第 131 页

[原始扫描页](../../scans/p0156.png)

[![原书图文，第 131 页](../../scans/p0156/b001.png)](../../scans/p0156/b001.png)

图 2.12　用等差分点求抛物线弧下的面积。

因此，对于<img class="inline-scan" src="../notation/p0156/expr-a4911af96f3cb1.png" alt="原书行内公式" width="231" height="78" style="width:2.665em;height:auto;vertical-align:-0.178em"><img class="inline-scan" src="../../scans/p0156/i001.png" alt="原书行内记号" width="94" height="61" style="width:1.106em;height:auto;vertical-align:-0.012em">积分的<img class="inline-scan" src="../../scans/p0156/i002.png" alt="原书行内记号" width="73" height="58" style="width:0.859em;height:auto;vertical-align:0.000em">对于整数<img class="inline-scan" src="../../scans/p0156/i003.png" alt="原书行内记号" width="279" height="69" style="width:3.282em;height:auto;vertical-align:-0.118em">本节接下来的例子是富有启发性的说明，表明在某些情况下，积分可以通过特殊的初等方法完成。在后面的第 <img class="inline-scan" src="../notation/p0156/m001.png" alt="原书行内记号" width="485" height="87" style="width:5.596em;height:auto;vertical-align:-0.292em"> 节中，我们将通过采用一般方法更简单地获得同样的结果。

与用于 <img class="inline-scan" src="../notation/p0156/m002.png" alt="原书行内记号" width="44" height="42" style="width:0.508em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0156/m003.png" alt="原书行内记号" width="90" height="79" style="width:1.038em;height:auto;vertical-align:-0.201em"> 的相同类型的论证应用于函数 <img class="inline-scan" src="../notation/p0156/m004.png" alt="原书行内记号" width="338" height="78" style="width:3.900em;height:auto;vertical-align:-0.201em">，所得结果为关系式

[![原书图文，第 131 页](../../scans/p0156/b002.png)](../../scans/p0156/b002.png)

其中 <img class="inline-scan" src="../notation/p0156/m005.png" alt="原书行内记号" width="44" height="41" style="width:0.508em;height:auto;vertical-align:0.018em"> 为任意正整数；这可以通过寻找求和 <a class="formula-context" data-focus="0.41978,0.48124,0.56392,0.61509" href="../../scans/p0156/b002.png" aria-label="在原书图中定位此式">见原式</a> ... <a class="formula-context" data-focus="0.62904,0.48124,0.65700,0.61509" href="../../scans/p0156/b002.png" aria-label="在原书图中定位此式">见原式</a> 的适当公式来证明，例如，可以通过对 <img class="inline-scan" src="../../scans/p0156/i010.png" alt="原书行内记号" width="41" height="39" style="width:0.473em;height:auto;vertical-align:-0.012em"> 进行归纳来证明的关系（参见问题 <img class="inline-scan" src="../../scans/p0156/i011.png" alt="原书行内记号" width="409" height="86" style="width:4.719em;height:auto;vertical-align:-0.277em">）。在下一节中，将以另一种方式证明公式 <img class="inline-scan" src="../../scans/p0156/i012.png" alt="原书行内记号" width="93" height="84" style="width:1.073em;height:auto;vertical-align:-0.242em">。

<a id="page-157"></a>

## 第 132 页

[原始扫描页](../../scans/p0157.png)

以更广泛的概括和更简洁的形式，表明我们将发展的方法的威力。其有效性将扩展到所有实数 a 的值，除了 <img class="inline-scan" src="../notation/p0157/m001.png" alt="原书行内记号" width="236" height="63" style="width:2.832em;height:auto;vertical-align:-0.017em">。幸运的是，积分的定义为我们留下了很大的余地来选择分割，并提供了一种更简单的方法。

[![原书图文，第 132 页](../../scans/p0157/b001.png)](../../scans/p0157/b001.png)

为了计算该积分。我们不必使用基于等分点的求和。相反，利用“商”<img class="inline-scan" src="../notation/p0157/expr-eb8a2a8cce98d8.png" alt="原书行内公式" width="345" height="108" style="width:4.140em;height:auto;vertical-align:-0.292em">，如图 2.13 所示，通过几何分割计算抛物线弧下的面积。

将区间 <img class="inline-scan" src="../../scans/p0157/i003.png" alt="原书行内记号" width="168" height="79" style="width:2.016em;height:auto;vertical-align:-0.192em"> 通过几何级数的点进行细分

[![原书图文，第 132 页](../../scans/p0157/b002.png)](../../scans/p0157/b002.png)

此时，我们只需计算一个几何级数的和。已知分点 <img class="inline-scan" src="../../scans/p0157/i004.png" alt="原书行内记号" width="293" height="89" style="width:3.516em;height:auto;vertical-align:-0.276em">，第 <img class="inline-scan" src="../../scans/p0157/i005.png" alt="原书行内记号" width="93" height="62" style="width:1.116em;height:auto;vertical-align:-0.012em"> 个小区间的长度由下式给出：

[![原书图文，第 132 页](../../scans/p0157/b003.png)](../../scans/p0157/b003.png)

最大的 <img class="inline-scan" src="../../scans/p0157/i006.png" alt="原书行内记号" width="120" height="85" style="width:1.440em;height:auto;vertical-align:-0.216em"> 是最后一个：

[![原书图文，第 132 页](../../scans/p0157/b004.png)](../../scans/p0157/b004.png)

对于 <img class="inline-scan" src="../notation/p0157/m002.png" alt="原书行内记号" width="259" height="46" style="width:3.041em;height:auto;vertical-align:-0.016em">，数 <img class="inline-scan" src="../notation/p0157/m003.png" alt="原书行内记号" width="43" height="65" style="width:0.505em;height:auto;vertical-align:-0.286em"> 趋于值一（参见例 <img class="inline-scan" src="../notation/p0157/m004.png" alt="原书行内记号" width="62" height="78" style="width:0.728em;height:auto;vertical-align:-0.168em"> [第 64 页](chapter-01.md#page-89)），因此最大单元的长度 <img class="inline-scan" src="../notation/p0157/m006.png" alt="原书行内记号" width="135" height="85" style="width:1.620em;height:auto;vertical-align:-0.220em">，随后也……

<a id="page-158"></a>

## 第 133 页

[原始扫描页](../../scans/p0158.png)

所有格子的长度趋于零。对于中间点 <img class="inline-scan" src="../../scans/p0158/i001.png" alt="原书行内记号" width="60" height="82" style="width:0.727em;height:auto;vertical-align:-0.279em">，我们再次选取每个格子的右端点 <img class="inline-scan" src="../../scans/p0158/i002.png" alt="原书行内记号" width="64" height="62" style="width:0.776em;height:auto;vertical-align:-0.242em">。总和

[![原书图文，第 133 页](../../scans/p0158/b001.png)](../../scans/p0158/b001.png)

已知该和为公比为 <img class="inline-scan" src="../notation/p0158/m001.png" alt="原书行内记号" width="159" height="86" style="width:1.927em;height:auto;vertical-align:-0.258em"> 的等比数列之和。应用熟知的公式 <img class="inline-scan" src="../../scans/p0158/i004.png" alt="原书行内记号" width="249" height="85" style="width:3.018em;height:auto;vertical-align:-0.279em">，我们求得

[![原书图文，第 133 页](../../scans/p0158/b002.png)](../../scans/p0158/b002.png)

由于 <img class="inline-scan" src="../notation/p0158/m002.png" alt="原书行内记号" width="231" height="83" style="width:2.800em;height:auto;vertical-align:-0.246em">，我们可以再次使用等比数列的和的公式，并写出

[![原书图文，第 133 页](../../scans/p0158/b003.png)](../../scans/p0158/b003.png)

对于 <img class="inline-scan" src="../notation/p0158/m003.png" alt="原书行内记号" width="260" height="46" style="width:3.152em;height:auto;vertical-align:0.007em">，<img class="inline-scan" src="../notation/p0158/m004.png" alt="原书行内记号" width="42" height="66" style="width:0.509em;height:auto;vertical-align:-0.284em"> 的所有幂都趋于 1，由此可知，通过这种方式，我们验证了公式 <img class="inline-scan" src="../../scans/p0158/i006.png" alt="原书行内记号" width="92" height="83" style="width:1.115em;height:auto;vertical-align:-0.218em"> 对于 <img class="inline-scan" src="../notation/p0158/m005.png" alt="原书行内记号" width="76" height="59" style="width:0.921em;height:auto;vertical-align:-0.005em"> 的积分的

[![原书图文，第 133 页](../../scans/p0158/b004.png)](../../scans/p0158/b004.png)

<img class="inline-scan" src="../notation/p0158/expr-988eb3acb1e51e.png" alt="原书行内公式" width="377" height="72" style="width:4.570em;height:auto;vertical-align:-0.077em"> 且任意正整数 <img class="inline-scan" src="../notation/p0158/expr-f6c9840cc84ca4.png" alt="原书行内公式" width="62" height="42" style="width:0.752em;height:auto;vertical-align:0.008em">同样的方法同样适用于负整数 <img class="inline-scan" src="../../scans/p0158/i008.png" alt="原书行内记号" width="61" height="52" style="width:0.739em;height:auto;vertical-align:-0.170em">，前提是 <img class="inline-scan" src="../../scans/p0158/i009.png" alt="原书行内记号" width="311" height="69" style="width:3.770em;height:auto;vertical-align:-0.097em"> 对于和 <img class="inline-scan" src="../../scans/p0158/i010.png" alt="原书行内记号" width="85" height="77" style="width:1.030em;height:auto;vertical-align:-0.218em">，我们如前所得

[![原书图文，第 133 页](../../scans/p0158/b005.png)](../../scans/p0158/b005.png)

在此，我们回顾 <img class="inline-scan" src="../../scans/p0158/i011.png" alt="原书行内记号" width="117" height="39" style="width:1.418em;height:auto;vertical-align:0.012em"> 为正且大于一。应用等比数列的公式，我们得到

[![原书图文，第 133 页](../../scans/p0158/b006.png)](../../scans/p0158/b006.png)

它趋于 <img class="inline-scan" src="../notation/p0158/m006.png" alt="原书行内记号" width="406" height="85" style="width:4.921em;height:auto;vertical-align:-0.211em">，当 <img class="inline-scan" src="../notation/p0158/m007.png" alt="原书行内记号" width="283" height="47" style="width:3.430em;height:auto;vertical-align:0.007em"> 时。因此，如前所述，

<a id="page-159"></a>

## 第 134 页

[原始扫描页](../../scans/p0159.png)

对于 <img class="inline-scan" src="../notation/p0159/m001.png" alt="原书行内记号" width="311" height="75" style="width:3.808em;height:auto;vertical-align:-0.189em">，该积分公式无意义，因为此时右端式的分子与分母均为零。我们转而利用原表达式 <img class="inline-scan" src="../notation/p0159/m002.png" alt="原书行内记号" width="95" height="80" style="width:1.163em;height:auto;vertical-align:-0.225em"> 对 <img class="inline-scan" src="../notation/p0159/m003.png" alt="原书行内记号" width="86" height="78" style="width:1.053em;height:auto;vertical-align:-0.238em"> 在 <a class="formula-context" data-focus="0.03984,0.02098,0.12102,0.19538" href="../../scans/p0159/b001.png" aria-label="在原书图中定位此式">见原式</a> 情形下的结果，即 <img class="inline-scan" src="../notation/p0159/expr-2a2a268c5dd6c9.png" alt="原书行内公式" width="599" height="88" style="width:8.310em;height:auto;vertical-align:-0.310em">。因此，注意到 <a class="formula-context" data-focus="0.93050,0.02098,0.98773,0.19538" href="../../scans/p0159/b001.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0159/m004.png" alt="原书行内记号" width="188" height="105" style="width:1.569em;height:auto;vertical-align:-0.220em"> 当 <img class="inline-scan" src="../notation/p0159/m005.png" alt="原书行内记号" width="280" height="58" style="width:2.337em;height:auto;vertical-align:-0.162em"> 时趋于 1，我们得出

[![原书图文，第 134 页](../../scans/p0159/b001.png)](../../scans/p0159/b001.png)

此处右端的极限无法用 <img class="inline-scan" src="../notation/p0159/m006.png" alt="原书行内记号" width="42" height="44" style="width:0.514em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0159/m007.png" alt="原书行内记号" width="42" height="64" style="width:0.514em;height:auto;vertical-align:-0.028em"> 的幂来表示，但如后文所示，可用这些量的对数来表示 <img class="inline-scan" src="../../scans/p0159/i007.png" alt="原书行内记号" width="290" height="84" style="width:3.551em;height:auto;vertical-align:-0.294em"> <img class="inline-scan" src="../../scans/p0159/i008.png" alt="原书行内记号" width="100" height="61" style="width:1.212em;height:auto;vertical-align:-0.036em"> 对 <img class="inline-scan" src="../../scans/p0159/i009.png" alt="原书行内记号" width="74" height="52" style="width:0.897em;height:auto;vertical-align:0.000em"> 的积分，其中 <img class="inline-scan" src="../../scans/p0159/i010.png" alt="原书行内记号" width="41" height="40" style="width:0.497em;height:auto;vertical-align:-0.024em"> 为 <img class="inline-scan" src="../../scans/p0159/i011.png" alt="原书行内记号" width="106" height="62" style="width:1.285em;height:auto;vertical-align:-0.036em"> 以外的有理函数。先前所得结果可作相当大的推广

[![原书图文，第 134 页](../../scans/p0159/b002.png)](../../scans/p0159/b002.png)

不会使证明本质上变得复杂。设 <img class="inline-scan" src="../notation/p0159/expr-3cddaf4ea160dd.png" alt="原书行内公式" width="260" height="85" style="width:3.184em;height:auto;vertical-align:-0.249em"> 为一个正有理数，r 和 <img class="inline-scan" src="../../scans/p0159/i012.png" alt="原书行内记号" width="33" height="43" style="width:0.404em;height:auto;vertical-align:-0.037em"> 为正整数：那么在计算上述积分时，除了计算

[![原书图文，第 134 页](../../scans/p0159/b003.png)](../../scans/p0159/b003.png)

<img class="inline-scan" src="../notation/p0159/m008.png" alt="原书行内记号" width="649" height="89" style="width:7.947em;height:auto;vertical-align:-0.299em"> 的极限，当 <img class="inline-scan" src="../notation/p0159/m009.png" alt="原书行内记号" width="42" height="66" style="width:0.514em;height:auto;vertical-align:-0.287em"> 趋近于 1 时。该表达式现在即为 <a class="formula-context" data-focus="0.18324,0.18997,0.48157,0.38835" href="../../scans/p0159/b003.png" aria-label="在原书图中定位此式">见原式</a>。让我们设定 <img class="inline-scan" src="../notation/p0159/expr-a360dc820b82b8.png" alt="原书行内公式" width="598" height="90" style="width:7.308em;height:auto;vertical-align:-0.347em">。因此，当 <img class="inline-scan" src="../notation/p0159/m010.png" alt="原书行内记号" width="43" height="65" style="width:0.527em;height:auto;vertical-align:-0.299em"> 趋于 1 时，<img class="inline-scan" src="../notation/p0159/m011.png" alt="原书行内记号" width="43" height="39" style="width:0.527em;height:auto;vertical-align:-0.029em"> 也趋于 1。因此，我们需要求 <img class="inline-scan" src="../notation/p0159/m012.png" alt="原书行内记号" width="666" height="85" style="width:8.155em;height:auto;vertical-align:-0.261em"> 在 <img class="inline-scan" src="../notation/p0159/m013.png" alt="原书行内记号" width="42" height="38" style="width:0.514em;height:auto;vertical-align:-0.028em"> 趋近于 1 时的极限值。如果我们把分子和分母都除以 <img class="inline-scan" src="../notation/p0159/m014.png" alt="原书行内记号" width="198" height="63" style="width:2.420em;height:auto;vertical-align:-0.028em">，并像以前那样利用等比数列的公式进行变换，那么极限就简单地变为

[![原书图文，第 134 页](../../scans/p0159/b004.png)](../../scans/p0159/b004.png)

由于分子和分母在 <img class="inline-scan" src="../../scans/p0159/i013.png" alt="原书行内记号" width="59" height="49" style="width:0.722em;height:auto;vertical-align:-0.147em"> 处均连续，该极限可直接通过代入 <img class="inline-scan" src="../notation/p0159/m015.png" alt="原书行内记号" width="226" height="76" style="width:2.767em;height:auto;vertical-align:-0.164em"> 获得，从而等于 <img class="inline-scan" src="../notation/p0159/m016.png" alt="原书行内记号" width="401" height="85" style="width:4.910em;height:auto;vertical-align:-0.225em"> <img class="inline-scan" src="../notation/p0159/expr-0ca4e3da161ec1.png" alt="原书行内公式" width="356" height="85" style="width:4.359em;height:auto;vertical-align:-0.274em">；因此，对于 <img class="inline-scan" src="../notation/p0159/expr-2864bf816bf7e5.png" alt="原书行内公式" width="44" height="41" style="width:0.539em;height:auto;vertical-align:-0.017em"> 的每一个正有理数值，我们得到积分公式 <a class="formula-context" data-focus="0.27749,0.23738,0.34534,0.46960" href="../../scans/p0159/b005.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书图文，第 134 页](../../scans/p0159/b005.png)](../../scans/p0159/b005.png)

正如正整数那样。

该公式对 <img class="inline-scan" src="../notation/p0159/m017.png" alt="原书行内记号" width="138" height="42" style="width:1.690em;height:auto;vertical-align:0.019em"> <img class="inline-scan" src="../notation/p0159/m018.png" alt="原书行内记号" width="168" height="85" style="width:2.057em;height:auto;vertical-align:-0.274em"> 的负有理数值同样有效，前提是排除 <img class="inline-scan" src="../notation/p0159/m019.png" alt="原书行内记号" width="310" height="64" style="width:3.796em;height:auto;vertical-align:-0.017em">（此时上述用于等比级数求和的公式将失去其有效性）。

[![原书图文，第 134 页](../../scans/p0159/b006.png)](../../scans/p0159/b006.png)

对于负数 <img class="inline-scan" src="../notation/p0159/m020.png" alt="原书行内记号" width="44" height="40" style="width:0.539em;height:auto;vertical-align:-0.041em">，我们再次通过将 <img class="inline-scan" src="../notation/p0159/m022.png" alt="原书行内记号" width="320" height="94" style="width:3.918em;height:auto;vertical-align:-0.347em"> 代入 <img class="inline-scan" src="../notation/p0159/m023.png" alt="原书行内记号" width="370" height="84" style="width:4.531em;height:auto;vertical-align:-0.261em"> 来评估 <img class="inline-scan" src="../notation/p0159/m021.png" alt="原书行内记号" width="644" height="89" style="width:7.886em;height:auto;vertical-align:-0.286em"> 的极限，这留给读者作为练习。

<a id="page-160"></a>

## 第 135 页

[原始扫描页](../../scans/p0160.png)

自然可以猜想，我们最后一个公式的适用范围也延伸至 <img class="inline-scan" src="../../scans/p0160/i001.png" alt="原书行内记号" width="54" height="38" style="width:0.675em;height:auto;vertical-align:-0.025em"> 的无理值。实际上，我们将为 <img class="inline-scan" src="../notation/p0160/m001.png" alt="原书行内记号" width="39" height="36" style="width:0.488em;height:auto;vertical-align:0.007em"> 的所有实值（除 <img class="inline-scan" src="../notation/p0160/m002.png" alt="原书行内记号" width="286" height="72" style="width:3.575em;height:auto;vertical-align:-0.193em"> 外）建立积分公式，这在 <img class="inline-scan" src="../../scans/p0160/i003.png" alt="原书行内记号" width="379" height="82" style="width:4.738em;height:auto;vertical-align:-0.288em"> 节中将以一种相当简单的方式，作为一般理论的推论来完成。

[![原书图文，第 135 页](../../scans/p0160/b001.png)](../../scans/p0160/b001.png)

<img class="inline-scan" src="../notation/p0160/m003.png" alt="原书行内记号" width="96" height="65" style="width:1.129em;height:auto;vertical-align:-0.052em"> 积分 <img class="inline-scan" src="../notation/p0160/m004.png" alt="原书行内记号" width="259" height="78" style="width:3.047em;height:auto;vertical-align:-0.217em"> 与 <img class="inline-scan" src="../notation/p0160/m005.png" alt="原书行内记号" width="177" height="46" style="width:2.082em;height:auto;vertical-align:-0.040em"> 此处最后将要用一种特殊方法处理的初等例子是 <img class="inline-scan" src="../../scans/p0160/i004.png" alt="原书行内记号" width="425" height="79" style="width:5.313em;height:auto;vertical-align:-0.288em"> 的积分。积分

[![原书图文，第 135 页](../../scans/p0160/b002.png)](../../scans/p0160/b002.png)

显然，和的极限

[![原书图文，第 135 页](../../scans/p0160/b003.png)](../../scans/p0160/b003.png)

由将积分区间划分为大小为 <img class="inline-scan" src="../../scans/p0160/i005.png" alt="原书行内记号" width="126" height="57" style="width:1.575em;height:auto;vertical-align:-0.038em"> <img class="inline-scan" src="../../scans/p0160/i006.png" alt="原书行内记号" width="322" height="73" style="width:4.025em;height:auto;vertical-align:-0.213em"> 的子区间而产生。我们将右侧表达式乘以 <img class="inline-scan" src="../../scans/p0160/i007.png" alt="原书行内记号" width="269" height="74" style="width:3.363em;height:auto;vertical-align:-0.213em">，并回顾一个众所周知的三角恒等式。

[![原书图文，第 135 页](../../scans/p0160/b004.png)](../../scans/p0160/b004.png)

若 <img class="inline-scan" src="../notation/p0160/m006.png" alt="原书行内记号" width="38" height="60" style="width:0.475em;height:auto;vertical-align:-0.054em"> 不是 <img class="inline-scan" src="../notation/p0160/m007.png" alt="原书行内记号" width="96" height="69" style="width:1.200em;height:auto;vertical-align:-0.179em"> 的倍数，则我们得到公式：由于 <img class="inline-scan" src="../notation/p0160/m008.png" alt="原书行内记号" width="403" height="71" style="width:5.038em;height:auto;vertical-align:-0.180em">，该积分变为下列极限：现在，根据第 <img class="inline-scan" src="../../scans/p0160/i008.png" alt="原书行内记号" width="298" height="80" style="width:3.725em;height:auto;vertical-align:-0.263em"> 章，当 <img class="inline-scan" src="../../scans/p0160/i009.png" alt="原书行内记号" width="214" height="68" style="width:2.675em;height:auto;vertical-align:-0.125em"> 时，表达式 <img class="inline-scan" src="../../scans/p0160/i010.png" alt="原书行内记号" width="441" height="74" style="width:5.513em;height:auto;vertical-align:-0.200em"> 趋于极限 1。于是，所求的极限就是 <img class="inline-scan" src="../notation/p0160/m009.png" alt="原书行内记号" width="465" height="70" style="width:5.813em;height:auto;vertical-align:-0.143em">，由此得到积分

[![原书图文，第 135 页](../../scans/p0160/b005.png)](../../scans/p0160/b005.png)

（参见问题 <img class="inline-scan" src="../notation/p0160/m010.png" alt="原书行内记号" width="341" height="83" style="width:4.240em;height:auto;vertical-align:-0.217em">）

<a id="page-161"></a>

## 第 136 页

[原始扫描页](../../scans/p0161.png)

前述各例均采用了特殊方法。然而，系统积分学与微分学的核心要点恰恰在于：不采用此类特殊方法，而是运用一般性论证，直接导出结果。我们将首先讨论关于积分的一些一般法则，随后引入导数的概念，最后建立积分与导数之间的联系。

### 2.3 积分的基本法则 {#chapter-02-s3}

积分的基本性质直接源于其作为和的极限的定义：

[![原书图文，第 136 页](../../scans/p0161/b001.png)](../../scans/p0161/b001.png)

其中，区间 <img class="inline-scan" src="../../scans/p0161/i001.png" alt="原书行内记号" width="187" height="78" style="width:2.200em;height:auto;vertical-align:-0.200em"> 被分割成长度为 <img class="inline-scan" src="../notation/p0161/m001.png" alt="原书行内记号" width="146" height="85" style="width:1.718em;height:auto;vertical-align:-0.240em"> 的子区间或小区，符号 !; 代表该 <img class="inline-scan" src="../notation/p0161/m002.png" alt="原书行内记号" width="96" height="64" style="width:1.129em;height:auto;vertical-align:-0.005em"> 子区间内的任意值，而最大的 <img class="inline-scan" src="../../scans/p0161/i006.png" alt="原书行内记号" width="126" height="84" style="width:1.482em;height:auto;vertical-align:-0.247em"> 需趋于零，当 <img class="inline-scan" src="../../scans/p0161/i007.png" alt="原书行内记号" width="279" height="45" style="width:3.282em;height:auto;vertical-align:-0.012em"> 时。

[![原书图文，第 136 页](../../scans/p0161/b002.png)](../../scans/p0161/b002.png)

设 <img class="inline-scan" src="../notation/p0161/m003.png" alt="原书行内记号" width="38" height="44" style="width:0.447em;height:auto;vertical-align:-0.028em"> 为介于 <img class="inline-scan" src="../notation/p0161/m004.png" alt="原书行内记号" width="44" height="45" style="width:0.518em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0161/m005.png" alt="原书行内记号" width="63" height="65" style="width:0.741em;height:auto;vertical-align:-0.028em"> 之间的任意值。若将积分理解为面积，并记住由若干部分组成的区域的面积等于各部分面积之和（见图 2.14），则我们得到如下规则：

[![原书图文，第 136 页](../../scans/p0161/b003.png)](../../scans/p0161/b003.png)

对于分析性证明，我们选取子区间，使得点 <img class="inline-scan" src="../notation/p0161/m006.png" alt="原书行内记号" width="37" height="44" style="width:0.435em;height:auto;vertical-align:-0.040em"> 成为分点，记为 <img class="inline-scan" src="../notation/p0161/m007.png" alt="原书行内记号" width="254" height="91" style="width:2.988em;height:auto;vertical-align:-0.228em">（其中 <img class="inline-scan" src="../notation/p0161/m008.png" alt="原书行内记号" width="65" height="44" style="width:0.765em;height:auto;vertical-align:-0.005em"> 随 <img class="inline-scan" src="../notation/p0161/m009.png" alt="原书行内记号" width="90" height="81" style="width:1.059em;height:auto;vertical-align:-0.217em"> 变化），则

[![原书图文，第 136 页](../../scans/p0161/b004.png)](../../scans/p0161/b004.png)

其中，右端的第一项和对应于将区间 <img class="inline-scan" src="../notation/p0161/m010.png" alt="原书行内记号" width="171" height="83" style="width:2.012em;height:auto;vertical-align:-0.252em"> 划分为 <img class="inline-scan" src="../notation/p0161/m011.png" alt="原书行内记号" width="65" height="43" style="width:0.765em;height:auto;vertical-align:-0.017em"> 个小区间的细分，而第二项和对应于将区间 <img class="inline-scan" src="../notation/p0161/m012.png" alt="原书行内记号" width="190" height="79" style="width:2.235em;height:auto;vertical-align:-0.217em"> 的细分。现在对于 <img class="inline-scan" src="../notation/p0161/m013.png" alt="原书行内记号" width="257" height="46" style="width:3.024em;height:auto;vertical-align:-0.040em">，我们得到积分的法则。

迄今为止，我们仅在 <img class="inline-scan" src="../notation/p0161/expr-ddccedbdb591c5.png" alt="原书行内公式" width="228" height="73" style="width:2.682em;height:auto;vertical-align:-0.087em"> 的情况下定义了 <a class="formula-context" data-focus="0.44484,0.20045,0.57751,0.33737" href="../../scans/p0161/b005.png" aria-label="在原书图中定位此式">见原式</a>。对于 <a class="formula-context" data-focus="0.85880,0.20045,0.93979,0.33737" href="../../scans/p0161/b005.png" aria-label="在原书图中定位此式">见原式</a> 或 <img class="inline-scan" src="../notation/p0161/expr-40d2942a663f1f.png" alt="原书行内公式" width="209" height="74" style="width:2.459em;height:auto;vertical-align:-0.145em">，我们以一种方式定义积分，使得加法法则得以保持。因此，对于 <img class="inline-scan" src="../notation/p0161/m014.png" alt="原书行内记号" width="204" height="45" style="width:2.400em;height:auto;vertical-align:-0.027em">，我们必须定义

[![原书图文，第 136 页](../../scans/p0161/b005.png)](../../scans/p0161/b005.png)

<a id="page-162"></a>

## 第 137 页

[原始扫描页](../../scans/p0162.png)

[![原书图文，第 137 页](../../scans/p0162/b001.png)](../../scans/p0162/b001.png)

然后，对于 <img class="inline-scan" src="../notation/p0162/m001.png" alt="原书行内记号" width="211" height="65" style="width:2.507em;height:auto;vertical-align:-0.039em"> 可知，由此我们定义 <a class="formula-context" data-focus="0.33139,0.15460,0.46723,0.19335" href="../../scans/p0162/b001.png" aria-label="在原书图中定位此式">见原式</a> 在 <img class="inline-scan" src="../notation/p0162/expr-33af4e738b5a18.png" alt="原书行内公式" width="204" height="64" style="width:2.424em;height:auto;vertical-align:-0.124em"> 上的公式如下：其中右侧具有原本确立的意义。其几何意义是：曲线 <img class="inline-scan" src="../notation/p0162/m003.png" alt="原书行内记号" width="302" height="88" style="width:3.588em;height:auto;vertical-align:-0.290em"> 下方的面积应予以计算。图 2.14。

若从积分下限到上限的移动方向为 <img class="inline-scan" src="../../scans/p0162/i002.png" alt="原书行内记号" width="60" height="43" style="width:0.713em;height:auto;vertical-align:-0.024em"> 的减小方向，则积分为负。观察前几个积分实例可知，确实交换积分上限与下限 <img class="inline-scan" src="../notation/p0162/m004.png" alt="原书行内记号" width="43" height="45" style="width:0.511em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0162/m005.png" alt="原书行内记号" width="42" height="65" style="width:0.499em;height:auto;vertical-align:-0.016em"> 会使积分值的符号改变。

<img class="inline-scan" src="../../scans/p0162/i004.png" alt="原书行内记号" width="61" height="62" style="width:0.761em;height:auto;vertical-align:-0.012em"> 函数 <img class="inline-scan" src="../notation/p0162/m006.png" alt="原书行内记号" width="43" height="44" style="width:0.537em;height:auto;vertical-align:-0.030em"> 的 <img class="inline-scan" src="../notation/p0162/m007.png" alt="原书行内记号" width="138" height="80" style="width:1.723em;height:auto;vertical-align:-0.230em"> 与 <img class="inline-scan" src="../notation/p0162/m008.png" alt="原书行内记号" width="42" height="44" style="width:0.524em;height:auto;vertical-align:-0.043em"> 的 <img class="inline-scan" src="../notation/p0162/m009.png" alt="原书行内记号" width="222" height="82" style="width:2.638em;height:auto;vertical-align:-0.207em"> 的 <img class="inline-scan" src="../notation/p0162/m010.png" alt="原书行内记号" width="145" height="87" style="width:1.723em;height:auto;vertical-align:-0.278em"> 是任意两个（可积）函数，极限运算的基本法则蕴含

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

[![原书图文，第 138 页](../../scans/p0163/b005.png)](../../scans/p0163/b005.png)

任何二次函数 <img class="inline-scan" src="../notation/p0163/expr-253b4b11d16dd1.png" alt="原书行内公式" width="702" height="87" style="width:8.509em;height:auto;vertical-align:-0.308em">，对于任意常数 <img class="inline-scan" src="../notation/p0163/expr-bb783324bd7e36.png" alt="原书行内公式" width="282" height="75" style="width:3.418em;height:auto;vertical-align:-0.187em">，我们有

[![原书图文，第 138 页](../../scans/p0163/b006.png)](../../scans/p0163/b006.png)

同样地，我们对一般多项式进行积分。

[![原书图文，第 138 页](../../scans/p0163/b007.png)](../../scans/p0163/b007.png)

<img class="inline-scan" src="../notation/p0163/m001.png" alt="原书行内记号" width="60" height="44" style="width:0.758em;height:auto;vertical-align:-0.030em"> 积分的估值另一个关于积分的显然观察是基本的。考虑在 <img class="inline-scan" src="../notation/p0163/expr-4fa6a5e63ba874.png" alt="原书行内公式" width="208" height="73" style="width:2.521em;height:auto;vertical-align:-0.113em"> 上 <img class="inline-scan" src="../notation/p0163/expr-5cc3d1df1e824f.png" alt="原书行内公式" width="455" height="88" style="width:5.515em;height:auto;vertical-align:-0.283em">，该函数在区间 <img class="inline-scan" src="../notation/p0163/m002.png" alt="原书行内记号" width="193" height="79" style="width:2.339em;height:auto;vertical-align:-0.210em"> 的每一点上为正或零，则

[![原书图文，第 138 页](../../scans/p0163/b008.png)](../../scans/p0163/b008.png)

<a id="page-164"></a>

## 第 139 页

[原始扫描页](../../scans/p0164.png)

若将积分写为和的极限，并注意到这些和仅包含非负项，则结论立即成立。

更一般地，若两个函数 <img class="inline-scan" src="../notation/p0164/m001.png" alt="原书行内记号" width="60" height="80" style="width:0.713em;height:auto;vertical-align:-0.219em"> 和 <img class="inline-scan" src="../notation/p0164/m002.png" alt="原书行内记号" width="50" height="65" style="width:0.594em;height:auto;vertical-align:-0.278em"> 满足如下性质：对于区间 <img class="inline-scan" src="../notation/p0164/m005.png" alt="原书行内记号" width="198" height="80" style="width:2.352em;height:auto;vertical-align:-0.207em"> 内的每一个 <img class="inline-scan" src="../notation/p0164/m004.png" alt="原书行内记号" width="44" height="41" style="width:0.523em;height:auto;vertical-align:-0.005em">，都有 <img class="inline-scan" src="../notation/p0164/m003.png" alt="原书行内记号" width="568" height="87" style="width:6.749em;height:auto;vertical-align:-0.290em">，则

[![原书图文，第 139 页](../../scans/p0164/b001.png)](../../scans/p0164/b001.png)

因为我们有

[![原书图文，第 139 页](../../scans/p0164/b002.png)](../../scans/p0164/b002.png)

由于 <img class="inline-scan" src="../notation/p0164/m006.png" alt="原书行内记号" width="416" height="87" style="width:4.943em;height:auto;vertical-align:-0.290em"> 恒非负。

我们将此结果应用于在区间 <img class="inline-scan" src="../notation/p0164/m007.png" alt="原书行内记号" width="196" height="81" style="width:2.329em;height:auto;vertical-align:-0.207em"> 上连续的函数 <img class="inline-scan" src="../../scans/p0164/i005.png" alt="原书行内记号" width="152" height="81" style="width:1.806em;height:auto;vertical-align:-0.214em">。设 <img class="inline-scan" src="../notation/p0164/m008.png" alt="原书行内记号" width="86" height="61" style="width:1.022em;height:auto;vertical-align:-0.005em"> 为该函数在此区间上的最大值，<img class="inline-scan" src="../notation/p0164/m009.png" alt="原书行内记号" width="65" height="44" style="width:0.772em;height:auto;vertical-align:-0.017em"> 为其最小值。由于

[![原书图文，第 139 页](../../scans/p0164/b003.png)](../../scans/p0164/b003.png)

对于所有 <img class="inline-scan" src="../notation/p0164/m010.png" alt="原书行内记号" width="44" height="41" style="width:0.523em;height:auto;vertical-align:-0.004em"> ∈ <img class="inline-scan" src="../notation/p0164/m011.png" alt="原书行内记号" width="196" height="80" style="width:2.329em;height:auto;vertical-align:-0.230em">，我们回顾：对于任意常数 <img class="inline-scan" src="../notation/p0164/m012.png" alt="原书行内记号" width="59" height="63" style="width:0.701em;height:auto;vertical-align:-0.029em">，我们得到不等式

[![原书图文，第 139 页](../../scans/p0164/b004.png)](../../scans/p0164/b004.png)

这给出了任何连续函数定积分的简单上界和下界。

再次，这个估计在直观上是显然的。如果我们把积分

[![原书图文，第 139 页](../../scans/p0164/b005.png)](../../scans/p0164/b005.png)

把积分看作面积时，M(b − a) 和 m(b − a) 分别表示外接矩形和内接矩形的面积，两者的底长都是 b − a（见图 2.15）。

**d. 积分中值定理**

**用积分表示平均值**

从函数在区间上的平均值出发，还能对上面的不等式作另一种解释。考虑在区间 [a, b] 上函数 f 的平均值。对于有限个数 f₁，f₂，…，fₙ，其平均值（或称算术平均值）为

[![原书图文，第 139 页](../../scans/p0164/b006.png)](../../scans/p0164/b006.png)

<a id="page-165"></a>

## 第 140 页

[原始扫描页](../../scans/p0165.png)

[![原书图文，第 140 页](../../scans/p0165/b001.png)](../../scans/p0165/b001.png)

图 2.15。

图 2.16　函数的平均值 μ。

<a id="page-166"></a>

## 第 141 页

[原始扫描页](../../scans/p0166.png)

如果我们希望赋予区间 <img class="inline-scan" src="../../scans/p0166/i003.png" alt="原书行内记号" width="195" height="79" style="width:2.250em;height:auto;vertical-align:-0.208em"> 内任意 <img class="inline-scan" src="../../scans/p0166/i002.png" alt="原书行内记号" width="43" height="40" style="width:0.496em;height:auto;vertical-align:0.012em"> 对应的无穷多个 <img class="inline-scan" src="../../scans/p0166/i001.png" alt="原书行内记号" width="151" height="81" style="width:1.742em;height:auto;vertical-align:-0.219em"> 的平均值以意义，那么自然地，首先选取 <img class="inline-scan" src="../../scans/p0166/i005.png" alt="原书行内记号" width="65" height="79" style="width:0.750em;height:auto;vertical-align:-0.208em"> 的有限个值 <img class="inline-scan" src="../../scans/p0166/i004.png" alt="原书行内记号" width="41" height="42" style="width:0.473em;height:auto;vertical-align:-0.012em">，例如 <img class="inline-scan" src="../notation/p0166/m001.png" alt="原书行内记号" width="410" height="83" style="width:4.731em;height:auto;vertical-align:-0.224em">、<img class="inline-scan" src="../notation/p0166/m002.png" alt="原书行内记号" width="237" height="82" style="width:2.735em;height:auto;vertical-align:-0.212em">，以构成它们的平均值。

[![原书图文，第 141 页](../../scans/p0166/b001.png)](../../scans/p0166/b001.png)

然后取当 <img class="inline-scan" src="../../scans/p0166/i006.png" alt="原书行内记号" width="40" height="42" style="width:0.462em;height:auto;vertical-align:0.000em"> 趋于无穷大时的极限。此极限的值，若存在，将很大程度上取决于点 <img class="inline-scan" src="../../scans/p0166/i007.png" alt="原书行内记号" width="67" height="60" style="width:0.773em;height:auto;vertical-align:-0.231em"> 在区间 <img class="inline-scan" src="../../scans/p0166/i008.png" alt="原书行内记号" width="191" height="78" style="width:2.204em;height:auto;vertical-align:-0.185em"> 中的分布情况。若取 <img class="inline-scan" src="../../scans/p0166/i010.png" alt="原书行内记号" width="65" height="60" style="width:0.750em;height:auto;vertical-align:-0.208em"> 为将区间 <img class="inline-scan" src="../notation/p0166/m003.png" alt="原书行内记号" width="172" height="80" style="width:1.985em;height:auto;vertical-align:-0.188em"> 分成 <img class="inline-scan" src="../notation/p0166/m004.png" alt="原书行内记号" width="42" height="44" style="width:0.485em;height:auto;vertical-align:-0.015em"> 个长度为 <img class="inline-scan" src="../notation/p0166/m005.png" alt="原书行内记号" width="598" height="87" style="width:6.900em;height:auto;vertical-align:-0.235em"> 的等分点所得到的点，则平均 <img class="inline-scan" src="../../scans/p0166/i009.png" alt="原书行内记号" width="136" height="77" style="width:1.569em;height:auto;vertical-align:-0.196em"> 的值便确定下来。于是我们有

[![原书图文，第 141 页](../../scans/p0166/b002.png)](../../scans/p0166/b002.png)

并且显然，当 <img class="inline-scan" src="../notation/p0166/m006.png" alt="原书行内记号" width="247" height="46" style="width:2.850em;height:auto;vertical-align:-0.016em"> 趋于无穷时，<img class="inline-scan" src="../notation/p0166/m007.png" alt="原书行内记号" width="115" height="64" style="width:1.327em;height:auto;vertical-align:-0.016em"> 平均值收敛于该值。

[![原书图文，第 141 页](../../scans/p0166/b003.png)](../../scans/p0166/b003.png)

我们称 μ 为 f 在区间 [a, b] 上的“算术平均值”，简称平均值。上面的不等式表明，连续函数的平均值不会大于函数的最大值，也不会小于最小值（图 2.16）。由于函数 f(x) 在区间 [a, b] 上连续，区间内必有一些点使 f 取到最大值 M 或最小值 m。由连续函数的介值定理，区间内也必有一点 ξ，使 f 取到介于二者之间的值 μ。这样便证明了下面的定理。

**积分中值定理**　设 函数 f(x) 在区间 [a, b] 上连续，则该区间内存在一点 ξ，使得

[![原书图文，第 141 页](../../scans/p0166/b004.png)](../../scans/p0166/b004.png)

这就是积分学的中值定理，它既简单又重要。用文字来说，连续函数在一个区间上的平均值属于该函数的值域。

[![原书图文，第 141 页](../../scans/p0166/b005.png)](../../scans/p0166/b005.png)

该定理断言在区间内至少存在一个 <img class="inline-scan" src="../notation/p0166/expr-f2723205b07df0.png" alt="原书行内公式" width="40" height="74" style="width:0.462em;height:auto;vertical-align:-0.131em">，使得 <img class="inline-scan" src="../../scans/p0166/i026.png" alt="原书行内记号" width="149" height="79" style="width:1.719em;height:auto;vertical-align:-0.162em"> 等于 <img class="inline-scan" src="../../scans/p0166/i027.png" alt="原书行内记号" width="57" height="78" style="width:0.658em;height:auto;vertical-align:-0.173em"> 的平均值，但未给出关于 <img class="inline-scan" src="../../scans/p0166/i028.png" alt="原书行内记号" width="57" height="72" style="width:0.658em;height:auto;vertical-align:-0.115em"> 位置的任何进一步信息。

<a id="page-167"></a>

## 第 142 页

[原始扫描页](../../scans/p0167.png)

注意，表达中值定理的公式在极限 <img class="inline-scan" src="../notation/p0167/m001.png" alt="原书行内记号" width="42" height="44" style="width:0.525em;height:auto;vertical-align:-0.030em"> 与 <img class="inline-scan" src="../notation/p0167/m002.png" alt="原书行内记号" width="41" height="65" style="width:0.513em;height:auto;vertical-align:-0.030em"> 互换后依然成立；因此，中值定理

[![原书图文，第 142 页](../../scans/p0167/b001.png)](../../scans/p0167/b001.png)

定理在 <a class="formula-context" data-focus="0.41984,0.00632,0.50891,1.00000" href="../../scans/p0167/b001.png" aria-label="在原书图中定位此式">见原式</a> 时亦成立。广义中值定理。代替简单的算术平均，我们往往要考虑 <img class="inline-scan" src="../notation/p0167/m003.png" alt="原书行内记号" width="40" height="41" style="width:0.500em;height:auto;vertical-align:-0.043em"> 个数量 <img class="inline-scan" src="../notation/p0167/m004.png" alt="原书行内记号" width="91" height="82" style="width:1.138em;height:auto;vertical-align:-0.280em"> ... <img class="inline-scan" src="../notation/p0167/m005.png" alt="原书行内记号" width="99" height="81" style="width:1.238em;height:auto;vertical-align:-0.280em"> 的“加权平均”，由

[![原书图文，第 142 页](../../scans/p0167/b002.png)](../../scans/p0167/b002.png)

其中“权重因子”<img class="inline-scan" src="../../scans/p0167/i003.png" alt="原书行内记号" width="70" height="61" style="width:0.875em;height:auto;vertical-align:-0.275em">为任意正数。例如，如果<img class="inline-scan" src="../notation/p0167/m006.png" alt="原书行内记号" width="203" height="62" style="width:2.538em;height:auto;vertical-align:-0.292em">...<img class="inline-scan" src="../notation/p0167/m007.png" alt="原书行内记号" width="111" height="62" style="width:1.388em;height:auto;vertical-align:-0.267em">实际上就是位于各点处的粒子质量<img class="inline-scan" src="../notation/p0167/m008.png" alt="原书行内记号" width="192" height="81" style="width:2.400em;height:auto;vertical-align:-0.293em">...<img class="inline-scan" src="../notation/p0167/m009.png" alt="原书行内记号" width="109" height="80" style="width:1.363em;height:auto;vertical-align:-0.280em">的<i>x</i>若轴，则<img class="inline-scan" src="../notation/p0167/m011.png" alt="原书行内记号" width="44" height="50" style="width:0.550em;height:auto;vertical-align:-0.143em">将表示重心的位置。如果所有权重 <img class="inline-scan" src="../../scans/p0167/i007.png" alt="原书行内记号" width="71" height="59" style="width:0.888em;height:auto;vertical-align:-0.263em"> 相等，则数量 <img class="inline-scan" src="../../scans/p0167/i008.png" alt="原书行内记号" width="42" height="49" style="width:0.525em;height:auto;vertical-align:-0.163em"> 即为上述定义的算术平均数。

对于 <img class="inline-scan" src="../../scans/p0167/i009.png" alt="原书行内记号" width="423" height="80" style="width:5.288em;height:auto;vertical-align:-0.313em">，我们可以类似地构造加权平均值。

[![原书图文，第 142 页](../../scans/p0167/b003.png)](../../scans/p0167/b003.png)

在区间上<img class="inline-scan" src="../notation/p0167/m012.png" alt="原书行内记号" width="159" height="71" style="width:1.988em;height:auto;vertical-align:-0.168em">其中<img class="inline-scan" src="../notation/p0167/m013.png" alt="原书行内记号" width="158" height="84" style="width:1.975em;height:auto;vertical-align:-0.293em">权函数是区间上的任意正函数。假设<img class="inline-scan" src="../../scans/p0167/i011.png" alt="原书行内记号" width="48" height="60" style="width:0.600em;height:auto;vertical-align:-0.288em">为正保证了分母不消失。

加权平均 <img class="inline-scan" src="../notation/p0167/m014.png" alt="原书行内记号" width="44" height="51" style="width:0.562em;height:auto;vertical-align:-0.158em"> 也介于最大值 <img class="inline-scan" src="../notation/p0167/m015.png" alt="原书行内记号" width="84" height="56" style="width:1.072em;height:auto;vertical-align:-0.018em"> 与最小值 <img class="inline-scan" src="../notation/p0167/m016.png" alt="原书行内记号" width="172" height="81" style="width:2.196em;height:auto;vertical-align:-0.324em"> 之间，该函数 <img class="inline-scan" src="../notation/p0167/m017.png" alt="原书行内记号" width="134" height="81" style="width:1.711em;height:auto;vertical-align:-0.312em"> 定义于区间上。

在将不等式相乘时

[![原书图文，第 142 页](../../scans/p0167/b004.png)](../../scans/p0167/b004.png)

由正数 <img class="inline-scan" src="../notation/p0167/m018.png" alt="原书行内记号" width="156" height="81" style="width:1.950em;height:auto;vertical-align:-0.292em"> 可知，积分则给出

[![原书图文，第 142 页](../../scans/p0167/b005.png)](../../scans/p0167/b005.png)

除以正数 <a class="formula-context" data-focus="0.44402,0.52400,0.57442,0.68754" href="../../scans/p0167/b005.png" aria-label="在原书图中定位此式">见原式</a>，我们确实得到结果：如果此处 <img class="inline-scan" src="../../scans/p0167/i020.png" alt="原书行内记号" width="141" height="79" style="width:1.763em;height:auto;vertical-align:-0.288em"> 连续，则由介值定理可推得

[![原书图文，第 142 页](../../scans/p0167/b006.png)](../../scans/p0167/b006.png)

定理 <img class="inline-scan" src="../notation/p0167/m019.png" alt="原书行内记号" width="224" height="82" style="width:2.800em;height:auto;vertical-align:-0.279em">：若 <img class="inline-scan" src="../notation/p0167/m020.png" alt="原书行内记号" width="298" height="81" style="width:3.725em;height:auto;vertical-align:-0.292em">，且 <img class="inline-scan" src="../notation/p0167/m021.png" alt="原书行内记号" width="35" height="63" style="width:0.438em;height:auto;vertical-align:-0.079em"> 为区间 <img class="inline-scan" src="../../scans/p0167/i021.png" alt="原书行内记号" width="359" height="65" style="width:4.488em;height:auto;vertical-align:-0.100em"> 中的适当值，则由此得到积分学中的如下推广中值定理：

<a id="page-168"></a>

## 第 143 页

[原始扫描页](../../scans/p0168.png)

若 f(x) 与 p(x) 在区间 [a, b] 上连续，并且 p(x) 在该区间内为正，则存在该区间内的一个值 ξ，使得

[![原书图文，第 143 页](../../scans/p0168/b001.png)](../../scans/p0168/b001.png)

特殊情形 <img class="inline-scan" src="../notation/p0168/m006.png" alt="原书行内记号" width="285" height="84" style="width:3.455em;height:auto;vertical-align:-0.308em"> 导出了我们之前提到的中值定理。

### 2.4 作为上限函数的积分（不定积分） {#chapter-02-s4}

[![原书图文，第 143 页](../../scans/p0168/b002.png)](../../scans/p0168/b002.png)

定义与基本公式：被积函数为 a 的积分的值为<img class="inline-scan" src="../../scans/p0168/i004.png" alt="原书行内记号" width="454" height="80" style="width:5.503em;height:auto;vertical-align:-0.206em">依赖于积分的上下限<img class="inline-scan" src="../notation/p0168/m007.png" alt="原书行内记号" width="43" height="43" style="width:0.521em;height:auto;vertical-align:-0.016em">且<img class="inline-scan" src="../notation/p0168/m008.png" alt="原书行内记号" width="70" height="63" style="width:0.848em;height:auto;vertical-align:-0.016em">积分是上、下限 <img class="inline-scan" src="../notation/p0168/m009.png" alt="原书行内记号" width="44" height="44" style="width:0.533em;height:auto;vertical-align:-0.040em"> 和 <img class="inline-scan" src="../notation/p0168/m010.png" alt="原书行内记号" width="62" height="66" style="width:0.752em;height:auto;vertical-align:-0.052em"> 的函数。为了更仔细地研究这种对下限的依赖关系，我们设想下限为一个固定的数，例如 <img class="inline-scan" src="../notation/p0168/m011.png" alt="原书行内记号" width="64" height="53" style="width:0.776em;height:auto;vertical-align:-0.175em">；不再用 <img class="inline-scan" src="../../scans/p0168/i011.png" alt="原书行内记号" width="41" height="39" style="width:0.497em;height:auto;vertical-align:0.036em"> 表示积分变量，而改用 <img class="inline-scan" src="../notation/p0168/m012.png" alt="原书行内记号" width="42" height="42" style="width:0.509em;height:auto;vertical-align:-0.017em">（参见 [第 126 页](chapter-02.md#page-151)）；也不再用 <img class="inline-scan" src="../../scans/p0168/i014.png" alt="原书行内记号" width="39" height="62" style="width:0.473em;height:auto;vertical-align:-0.012em"> 表示上限，而改用 <img class="inline-scan" src="../../scans/p0168/i013.png" alt="原书行内记号" width="41" height="39" style="width:0.497em;height:auto;vertical-align:0.012em">，以表明我们将上限视为变量。我们要研究该积分值作为此上限的函数。因此，我们写下

[![原书图文，第 143 页](../../scans/p0168/b003.png)](../../scans/p0168/b003.png)

我们称函数 <img class="inline-scan" src="../../scans/p0168/i015.png" alt="原书行内记号" width="140" height="83" style="width:1.697em;height:auto;vertical-align:-0.242em"> 为函数 <img class="inline-scan" src="../../scans/p0168/i016.png" alt="原书行内记号" width="170" height="81" style="width:2.061em;height:auto;vertical-align:-0.242em"> 的不定积分。当我们提及 <img class="inline-scan" src="../../scans/p0168/i017.png" alt="原书行内记号" width="80" height="41" style="width:0.970em;height:auto;vertical-align:-0.012em"> 而非不定积分时，意味着除了下限 <img class="inline-scan" src="../../scans/p0168/i019.png" alt="原书行内记号" width="42" height="38" style="width:0.509em;height:auto;vertical-align:0.000em"> 外，也可以选择其他值，此时通常会得到一个不同的积分值。几何上，不定积分 <img class="inline-scan" src="../../scans/p0168/i020.png" alt="原书行内记号" width="140" height="84" style="width:1.697em;height:auto;vertical-align:-0.242em"> 由图 <img class="inline-scan" src="../../scans/p0168/i021.png" alt="原书行内记号" width="169" height="77" style="width:2.048em;height:auto;vertical-align:-0.194em"> 中曲线 <img class="inline-scan" src="../../scans/p0168/i022.png" alt="原书行内记号" width="304" height="82" style="width:3.685em;height:auto;vertical-align:-0.218em"> 下方、由 <img class="inline-scan" src="../../scans/p0168/i023.png" alt="原书行内记号" width="223" height="75" style="width:2.703em;height:auto;vertical-align:-0.182em">、纵坐标 <img class="inline-scan" src="../../scans/p0168/i024.png" alt="原书行内记号" width="214" height="73" style="width:2.594em;height:auto;vertical-align:-0.012em"> 及变纵坐标 <img class="inline-scan" src="../../scans/p0168/i025.png" alt="原书行内记号" width="225" height="55" style="width:2.727em;height:auto;vertical-align:-0.182em"> 所围成的面积（图中以阴影表示）给出，符号为

[![原书图文，第 143 页](../../scans/p0168/b004.png)](../../scans/p0168/b004.png)

由前述规则所确定 <a class="formula-context" data-focus="0.70901,0.00000,0.84841,0.97303" href="../../scans/p0168/b004.png" aria-label="在原书图中定位此式">见原式</a> 任何特定的定积分均可从不定积分求得 <img class="inline-scan" src="../../scans/p0168/i026.png" alt="原书行内记号" width="160" height="85" style="width:1.939em;height:auto;vertical-align:-0.242em"> 事实上，根据我们关于积分的基本规则，

[![原书图文，第 143 页](../../scans/p0168/b005.png)](../../scans/p0168/b005.png)

特别是，我们可以用 <img class="inline-scan" src="../notation/p0168/m015.png" alt="原书行内记号" width="171" height="86" style="width:2.073em;height:auto;vertical-align:-0.272em"> 来表示任何具有下界 <img class="inline-scan" src="../notation/p0168/m014.png" alt="原书行内记号" width="160" height="68" style="width:1.939em;height:auto;vertical-align:-0.041em"> 的其他不定积分。

[![原书图文，第 143 页](../../scans/p0168/b006.png)](../../scans/p0168/b006.png)

<a id="page-169"></a>

## 第 144 页

[原始扫描页](../../scans/p0169.png)

[![原书图文，第 144 页](../../scans/p0169/b001.png)](../../scans/p0169/b001.png)

图 2.17　用面积表示不定积分。

由此可见，任何不定积分与特殊不定积分 <img class="inline-scan" src="../notation/p0169/m001.png" alt="原书行内记号" width="143" height="87" style="width:1.716em;height:auto;vertical-align:-0.293em"> 之间仅相差 <img class="inline-scan" src="../notation/p0169/m002.png" alt="原书行内记号" width="151" height="86" style="width:1.812em;height:auto;vertical-align:-0.317em"> 一个常数。

[![原书图文，第 144 页](../../scans/p0169/b002.png)](../../scans/p0169/b002.png)

不定积分的连续性

[![原书图文，第 144 页](../../scans/p0169/b003.png)](../../scans/p0169/b003.png)

如果函数 <img class="inline-scan" src="../notation/p0169/m003.png" alt="原书行内记号" width="151" height="83" style="width:1.742em;height:auto;vertical-align:-0.212em"> 在区间 <img class="inline-scan" src="../notation/p0169/m004.png" alt="原书行内记号" width="173" height="79" style="width:1.996em;height:auto;vertical-align:-0.201em"> 上连续，且 <img class="inline-scan" src="../notation/p0169/m005.png" alt="原书行内记号" width="44" height="41" style="width:0.508em;height:auto;vertical-align:-0.039em"> 为该区间内的一点，则不定积分

[![原书图文，第 144 页](../../scans/p0169/b004.png)](../../scans/p0169/b004.png)

这个积分是 x 的函数，定义在同一个区间上。容易看出，连续函数 f(x) 的不定积分 ϕ(x) 也连续。事实上，若 x 和 y 是区间内的任意两点，则由积分中值定理可得

[![原书图文，第 144 页](../../scans/p0169/b005.png)](../../scans/p0169/b005.png)

其中 <img class="inline-scan" src="../notation/p0169/m006.png" alt="原书行内记号" width="39" height="73" style="width:0.450em;height:auto;vertical-align:-0.119em"> 是区间端点为 <img class="inline-scan" src="../notation/p0169/m007.png" alt="原书行内记号" width="44" height="42" style="width:0.508em;height:auto;vertical-align:0.008em"> 和 <img class="inline-scan" src="../notation/p0169/m008.png" alt="原书行内记号" width="62" height="68" style="width:0.715em;height:auto;vertical-align:-0.292em"> 的区间内的某个值。由连续性可知，则

[![原书图文，第 144 页](../../scans/p0169/b006.png)](../../scans/p0169/b006.png)

这表明 <img class="inline-scan" src="../../scans/p0169/i009.png" alt="原书行内记号" width="48" height="84" style="width:0.554em;height:auto;vertical-align:-0.208em"> 是连续的。更具体地说，在任意闭集

[![原书图文，第 144 页](../../scans/p0169/b007.png)](../../scans/p0169/b007.png)

在区间内我们有 <img class="inline-scan" src="../notation/p0169/m009.png" alt="原书行内记号" width="958" height="87" style="width:11.054em;height:auto;vertical-align:-0.211em">，其中 <img class="inline-scan" src="../notation/p0169/m010.png" alt="原书行内记号" width="85" height="61" style="width:0.981em;height:auto;vertical-align:0.019em"> 是区间内 <img class="inline-scan" src="../notation/p0169/m011.png" alt="原书行内记号" width="87" height="91" style="width:1.004em;height:auto;vertical-align:-0.304em"> 的最大值，因此 <img class="inline-scan" src="../notation/p0169/m012.png" alt="原书行内记号" width="50" height="88" style="width:0.577em;height:auto;vertical-align:-0.235em"> 甚至满足 Lipschitz 连续。

<a id="page-170"></a>

## 第 145 页

[原始扫描页](../../scans/p0170.png)

公式 <img class="inline-scan" src="../notation/p0170/m001.png" alt="原书行内记号" width="135" height="83" style="width:1.573em;height:auto;vertical-align:-0.203em"> 关于 <img class="inline-scan" src="../notation/p0170/m002.png" alt="原书行内记号" width="414" height="88" style="width:4.823em;height:auto;vertical-align:-0.238em"> 表明：若 <a class="formula-context" data-focus="0.23036,0.34582,0.24161,0.60461" href="../../scans/p0170/b001.png" aria-label="在原书图中定位此式">见原式</a> 在整个区间上为正，则 <img class="inline-scan" src="../notation/p0170/m003.png" alt="原书行内记号" width="143" height="86" style="width:1.666em;height:auto;vertical-align:-0.249em"> 是 <img class="inline-scan" src="../notation/p0170/expr-ddf956e48c2686.png" alt="原书行内公式" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.030em"> 的增函数，即当 <img class="inline-scan" src="../notation/p0170/expr-46e5c4e17b3e79.png" alt="原书行内公式" width="210" height="72" style="width:2.447em;height:auto;vertical-align:-0.226em"> 成立时。

[![原书图文，第 145 页](../../scans/p0170/b001.png)](../../scans/p0170/b001.png)

构造函数的不定积分是生成新类型函数的重要方法。在第 <img class="inline-scan" src="../../scans/p0170/i001.png" alt="原书行内记号" width="102" height="62" style="width:1.188em;height:auto;vertical-align:-0.023em"> 节中，我们将应用这一方法来引入对数函数。这也将使我们初步看到这样一个事实：数学分析的一般定理会导出最引人注目的具体公式。

正如我们将在第 <img class="inline-scan" src="../../scans/p0170/i002.png" alt="原书行内记号" width="535" height="84" style="width:6.233em;height:auto;vertical-align:-0.268em"> 节中所见，若我们希望对定义（例如，对三角函数的定义）建立在纯分析的基础上，而不是依赖直观的几何解释，那么通过已定义函数的积分来定义新函数就是一种令人满意的方法。

### 2.5 用积分定义对数 {#chapter-02-s5}

[![原书图文，第 145 页](../../scans/p0170/b002.png)](../../scans/p0170/b002.png)

<img class="inline-scan" src="../../scans/p0170/i003.png" alt="原书行内记号" width="62" height="42" style="width:0.752em;height:auto;vertical-align:-0.024em"> 对数函数的定义

[![原书图文，第 145 页](../../scans/p0170/b003.png)](../../scans/p0170/b003.png)

在第 2.2 节中，我们已能够将任意有理 <img class="inline-scan" src="../notation/p0170/m004.png" alt="原书行内记号" width="287" height="71" style="width:3.344em;height:auto;vertical-align:-0.121em"> 的 <a class="formula-context" data-focus="0.66176,0.19140,0.76836,0.52153" href="../../scans/p0170/b003.png" aria-label="在原书图中定位此式">见原式</a> 表示为 <img class="inline-scan" src="../notation/p0170/m005.png" alt="原书行内记号" width="44" height="44" style="width:0.513em;height:auto;vertical-align:-0.028em"> 的幂与 <img class="inline-scan" src="../notation/p0170/m006.png" alt="原书行内记号" width="61" height="65" style="width:0.711em;height:auto;vertical-align:-0.028em"> 的线性组合。对于 <img class="inline-scan" src="../notation/p0170/m007.png" alt="原书行内记号" width="283" height="73" style="width:3.297em;height:auto;vertical-align:-0.028em">，我们仅能将积分表示为数列的极限。

[![原书图文，第 145 页](../../scans/p0170/b004.png)](../../scans/p0170/b004.png)

独立于第 <img class="inline-scan" src="../../scans/p0170/i004.png" alt="原书行内记号" width="105" height="62" style="width:1.223em;height:auto;vertical-align:-0.023em"> 节的讨论，我们现在引入由不定积分表示的函数

[![原书图文，第 145 页](../../scans/p0170/b005.png)](../../scans/p0170/b005.png)

或者，从几何上看，如图 <img class="inline-scan" src="../../scans/p0170/i005.png" alt="原书行内记号" width="165" height="62" style="width:1.922em;height:auto;vertical-align:-0.023em"> 所示，为双曲线下的面积。我们称其为 <img class="inline-scan" src="../../scans/p0170/i006.png" alt="原书行内记号" width="61" height="54" style="width:0.711em;height:auto;vertical-align:-0.151em"> 的对数，或更准确地说是 <img class="inline-scan" src="../../scans/p0170/i007.png" alt="原书行内记号" width="63" height="52" style="width:0.734em;height:auto;vertical-align:-0.151em"> 的自然对数，并记作

[![原书图文，第 145 页](../../scans/p0170/b006.png)](../../scans/p0170/b006.png)

由于 <img class="inline-scan" src="../notation/p0170/m008.png" alt="原书行内记号" width="278" height="84" style="width:3.239em;height:auto;vertical-align:-0.226em"> 在全部 <img class="inline-scan" src="../../scans/p0170/i009.png" alt="原书行内记号" width="227" height="75" style="width:2.645em;height:auto;vertical-align:-0.128em"> 范围内是连续且正的函数，因此函数 <img class="inline-scan" src="../../scans/p0170/i010.png" alt="原书行内记号" width="171" height="83" style="width:1.992em;height:auto;vertical-align:-0.280em"> 在全部 <img class="inline-scan" src="../../scans/p0170/i011.png" alt="原书行内记号" width="227" height="73" style="width:2.645em;height:auto;vertical-align:-0.140em"> 范围内有定义，并且它是连续的，同时也是单调递增的。选择 <img class="inline-scan" src="../../scans/p0170/i012.png" alt="原书行内记号" width="25" height="60" style="width:0.291em;height:auto;vertical-align:0.012em"> 作为下限在

[![原书图文，第 145 页](../../scans/p0170/b007.png)](../../scans/p0170/b007.png)

<img class="inline-scan" src="../../scans/p0170/i013.png" alt="原书行内记号" width="20" height="30" style="width:0.276em;height:auto;vertical-align:0.262em"> 在本节中，我们再次自由地使用这样一个事实：连续函数的积分（此处函数 <img class="inline-scan" src="../../scans/p0170/i014.png" alt="原书行内记号" width="110" height="66" style="width:1.517em;height:auto;vertical-align:-0.179em"> 存在；一般证明见附录）。

<a id="page-171"></a>

## 第 146 页

[原始扫描页](../../scans/p0171.png)

[![原书图文，第 146 页](../../scans/p0171/b001.png)](../../scans/p0171/b001.png)

图 2.18　用面积表示 log x。

<img class="inline-scan" src="../../scans/p0171/i001.png" alt="原书行内记号" width="167" height="83" style="width:2.004em;height:auto;vertical-align:-0.264em"> 的不定积分只是出于方便。它意味着

[![原书图文，第 146 页](../../scans/p0171/b002.png)](../../scans/p0171/b002.png)

并且 <img class="inline-scan" src="../notation/p0171/m001.png" alt="原书行内记号" width="174" height="86" style="width:2.088em;height:auto;vertical-align:-0.305em"> 在 <img class="inline-scan" src="../notation/p0171/m002.png" alt="原书行内记号" width="199" height="71" style="width:2.388em;height:auto;vertical-align:-0.125em"> 时为正，在零与 <img class="inline-scan" src="../notation/p0171/m004.png" alt="原书行内记号" width="25" height="62" style="width:0.300em;height:auto;vertical-align:-0.029em"> 之间的 <img class="inline-scan" src="../notation/p0171/m003.png" alt="原书行内记号" width="44" height="41" style="width:0.528em;height:auto;vertical-align:0.007em"> 时为负（图 <img class="inline-scan" src="../notation/p0171/m005.png" alt="原书行内记号" width="192" height="79" style="width:2.304em;height:auto;vertical-align:-0.221em">）。任何 <img class="inline-scan" src="../../scans/p0171/i003.png" alt="原书行内记号" width="100" height="81" style="width:1.200em;height:auto;vertical-align:-0.204em"> 在正限 <img class="inline-scan" src="../../scans/p0171/i004.png" alt="原书行内记号" width="42" height="41" style="width:0.504em;height:auto;vertical-align:0.000em"> 之间的定积分

[![原书图文，第 146 页](../../scans/p0171/b003.png)](../../scans/p0171/b003.png)

并且 <img class="inline-scan" src="../notation/p0171/m006.png" alt="原书行内记号" width="41" height="64" style="width:0.492em;height:auto;vertical-align:-0.040em"> 可用对数表示，公式如下（参见 [第 143 页](chapter-02.md#page-168)） 图 2.19：自然对数）。

<a id="page-172"></a>

## 第 147 页

[原始扫描页](../../scans/p0172.png)

几何上，该积分表示双曲线 <img class="inline-scan" src="../../scans/p0172/i001.png" alt="原书行内记号" width="277" height="83" style="width:3.291em;height:auto;vertical-align:-0.202em"> 之下、纵坐标 <img class="inline-scan" src="../notation/p0172/m001.png" alt="原书行内记号" width="210" height="44" style="width:2.495em;height:auto;vertical-align:-0.029em"> 与 <img class="inline-scan" src="../notation/p0172/m002.png" alt="原书行内记号" width="227" height="65" style="width:2.697em;height:auto;vertical-align:-0.052em"> <img class="inline-scan" src="../../scans/p0172/i003.png" alt="原书行内记号" width="62" height="61" style="width:0.752em;height:auto;vertical-align:0.000em"> 之间的面积。对数加法公式

[![原书图文，第 147 页](../../scans/p0172/b001.png)](../../scans/p0172/b001.png)

证明上述基本性质、从而为 <img class="inline-scan" src="../../scans/p0172/i004.png" alt="原书行内记号" width="182" height="85" style="width:2.162em;height:auto;vertical-align:-0.261em"> 的传统名称提供依据的定理，即加法公式。对任意正数 <img class="inline-scan" src="../notation/p0172/m003.png" alt="原书行内记号" width="44" height="42" style="width:0.561em;height:auto;vertical-align:-0.004em"> 和 <img class="inline-scan" src="../notation/p0172/m004.png" alt="原书行内记号" width="44" height="60" style="width:0.561em;height:auto;vertical-align:-0.233em">

[![原书图文，第 147 页](../../scans/p0172/b002.png)](../../scans/p0172/b002.png)

证明。我们将加法公式写成如下形式：或，此处我们特意选择了两个积分中不同的积分变量符号。两个积分相等将源于这样一个事实：对于适当的细分和中间点的选择，逼近和具有相同的值。首先假设 <img class="inline-scan" src="../notation/p0172/expr-02f75ea7671a24.png" alt="原书行内公式" width="226" height="71" style="width:2.685em;height:auto;vertical-align:-0.124em"> 则

[![原书图文，第 147 页](../../scans/p0172/b003.png)](../../scans/p0172/b003.png)

其中 <img class="inline-scan" src="../notation/p0172/m005.png" alt="原书行内记号" width="612" height="80" style="width:7.271em;height:auto;vertical-align:-0.230em">、<img class="inline-scan" src="../notation/p0172/m006.png" alt="原书行内记号" width="244" height="61" style="width:2.899em;height:auto;vertical-align:-0.242em"> 表示区间 <img class="inline-scan" src="../notation/p0172/m007.png" alt="原书行内记号" width="172" height="78" style="width:2.044em;height:auto;vertical-align:-0.207em"> 分割中产生的点，<img class="inline-scan" src="../notation/p0172/m008.png" alt="原书行内记号" width="61" height="83" style="width:0.725em;height:auto;vertical-align:-0.266em"> 位于 <img class="inline-scan" src="../notation/p0172/m009.png" alt="原书行内记号" width="95" height="63" style="width:1.129em;height:auto;vertical-align:-0.029em"> 格中。代入 <img class="inline-scan" src="../notation/p0172/m010.png" alt="原书行内记号" width="288" height="65" style="width:3.422em;height:auto;vertical-align:-0.266em"> 和 <img class="inline-scan" src="../notation/p0172/m011.png" alt="原书行内记号" width="296" height="84" style="width:3.517em;height:auto;vertical-align:-0.231em">，可知点 <img class="inline-scan" src="../notation/p0172/m012.png" alt="原书行内记号" width="333" height="60" style="width:3.956em;height:auto;vertical-align:-0.195em">、<img class="inline-scan" src="../notation/p0172/m013.png" alt="原书行内记号" width="73" height="62" style="width:0.867em;height:auto;vertical-align:-0.207em"> 对应于区间 <img class="inline-scan" src="../notation/p0172/m014.png" alt="原书行内记号" width="213" height="79" style="width:2.531em;height:auto;vertical-align:-0.195em"> 的一个划分，其中间点为 <img class="inline-scan" src="../notation/p0172/m015.png" alt="原书行内记号" width="318" height="84" style="width:3.778em;height:auto;vertical-align:-0.254em">，使得

[![原书图文，第 147 页](../../scans/p0172/b004.png)](../../scans/p0172/b004.png)

当 <img class="inline-scan" src="../notation/p0172/m016.png" alt="原书行内记号" width="42" height="42" style="width:0.499em;height:auto;vertical-align:-0.017em"> 趋于无穷时，我们得到积分之间的恒等式

[![原书图文，第 147 页](../../scans/p0172/b005.png)](../../scans/p0172/b005.png)

对于情形 <img class="inline-scan" src="../notation/p0172/expr-b8a2b3123022a3.png" alt="原书行内公式" width="227" height="72" style="width:2.697em;height:auto;vertical-align:-0.099em">，当 <img class="inline-scan" src="../notation/p0172/m017.png" alt="原书行内记号" width="199" height="62" style="width:2.364em;height:auto;vertical-align:-0.004em"> 时，加法公式平凡地成立，因为 <img class="inline-scan" src="../notation/p0172/m018.png" alt="原书行内记号" width="361" height="86" style="width:4.289em;height:auto;vertical-align:-0.265em">。

[![原书图文，第 147 页](../../scans/p0172/b006.png)](../../scans/p0172/b006.png)

为证明该定理对情形 <img class="inline-scan" src="../notation/p0172/expr-47727544b296dc.png" alt="原书行内公式" width="395" height="76" style="width:4.693em;height:auto;vertical-align:-0.146em"> 也成立，我们观察到此时

<a id="page-173"></a>

## 第 148 页

[原始扫描页](../../scans/p0173.png)

<img class="inline-scan" src="../notation/p0173/m001.png" alt="原书行内记号" width="293" height="85" style="width:3.610em;height:auto;vertical-align:-0.263em"> 因此

[![原书图文，第 148 页](../../scans/p0173/b001.png)](../../scans/p0173/b001.png)

这完成了加法公式的证明。

加法公式的证明也可以基于公式 <img class="inline-scan" src="../../scans/p0173/i001.png" alt="原书行内记号" width="90" height="71" style="width:1.113em;height:auto;vertical-align:-0.173em"> <img class="inline-scan" src="../../scans/p0173/i002.png" alt="原书行内记号" width="267" height="81" style="width:3.303em;height:auto;vertical-align:-0.334em">，该公式表明

[![原书图文，第 148 页](../../scans/p0173/b002.png)](../../scans/p0173/b002.png)

因此，由于 <a class="formula-context" data-focus="0.07931,0.85755,0.23574,0.94494" href="../../scans/p0173/b002.png" aria-label="在原书图中定位此式">见原式</a>（参见 [第 64 页](chapter-01.md#page-89)），将加法公式应用于特殊情况 <img class="inline-scan" src="../../scans/p0173/i003.png" alt="原书行内记号" width="277" height="83" style="width:3.427em;height:auto;vertical-align:-0.223em"> 可得

[![原书图文，第 148 页](../../scans/p0173/b003.png)](../../scans/p0173/b003.png)

或者更一般地，则

[![原书图文，第 148 页](../../scans/p0173/b004.png)](../../scans/p0173/b004.png)

对 <img class="inline-scan" src="../../scans/p0173/i004.png" alt="原书行内记号" width="40" height="42" style="width:0.495em;height:auto;vertical-align:0.049em"> 个因子的乘积反复应用加法公式，可得

[![原书图文，第 148 页](../../scans/p0173/b005.png)](../../scans/p0173/b005.png)

<a id="page-174"></a>

## 第 149 页

[原始扫描页](../../scans/p0174.png)

特别是，我们发现对于任意正整数 <img class="inline-scan" src="../../scans/p0174/i001.png" alt="原书行内记号" width="40" height="42" style="width:0.480em;height:auto;vertical-align:-0.012em">

[![原书图文，第 149 页](../../scans/p0174/b001.png)](../../scans/p0174/b001.png)

此恒等式对 <img class="inline-scan" src="../notation/p0174/m001.png" alt="原书行内记号" width="231" height="75" style="width:2.772em;height:auto;vertical-align:-0.184em"> 同样成立，因为 <img class="inline-scan" src="../notation/p0174/m002.png" alt="原书行内记号" width="255" height="77" style="width:3.060em;height:auto;vertical-align:-0.196em">，并可通过对 <img class="inline-scan" src="../../scans/p0174/i002.png" alt="原书行内记号" width="40" height="42" style="width:0.480em;height:auto;vertical-align:0.000em"> 的考察将其推广到负整数。

[![原书图文，第 149 页](../../scans/p0174/b002.png)](../../scans/p0174/b002.png)

对于任意有理数 <img class="inline-scan" src="../notation/p0174/m003.png" alt="原书行内记号" width="298" height="85" style="width:3.576em;height:auto;vertical-align:-0.244em"> 和任意正数 <img class="inline-scan" src="../notation/p0174/m004.png" alt="原书行内记号" width="43" height="45" style="width:0.516em;height:auto;vertical-align:-0.028em">，我们可以构造 <img class="inline-scan" src="../notation/p0174/m005.png" alt="原书行内记号" width="166" height="57" style="width:1.992em;height:auto;vertical-align:-0.028em"> <img class="inline-scan" src="../notation/p0174/m006.png" alt="原书行内记号" width="340" height="69" style="width:4.080em;height:auto;vertical-align:-0.053em">。于是我们有

[![原书图文，第 149 页](../../scans/p0174/b003.png)](../../scans/p0174/b003.png)

因此，恒等式

[![原书图文，第 149 页](../../scans/p0174/b004.png)](../../scans/p0174/b004.png)

对任意正实数 <img class="inline-scan" src="../../scans/p0174/i008.png" alt="原书行内记号" width="41" height="43" style="width:0.492em;height:auto;vertical-align:0.000em"> 和任意有理数 <img class="inline-scan" src="../../scans/p0174/i009.png" alt="原书行内记号" width="60" height="40" style="width:0.720em;height:auto;vertical-align:0.000em"> 均成立。

[![原书图文，第 149 页](../../scans/p0174/b005.png)](../../scans/p0174/b005.png)

### 2.6 指数函数与幂 {#chapter-02-s6}

<img class="inline-scan" src="../../scans/p0174/i010.png" alt="原书行内记号" width="62" height="41" style="width:0.783em;height:auto;vertical-align:-0.038em"><img class="inline-scan" src="../../scans/p0174/i011.png" alt="原书行内记号" width="37" height="42" style="width:0.467em;height:auto;vertical-align:-0.038em"> 的数对数在 [第 79 页](chapter-01.md#page-104) 页上获得的常数 <img class="inline-scan" src="../../scans/p0174/i012.png" alt="原书行内记号" width="36" height="42" style="width:0.432em;height:auto;vertical-align:-0.012em">，作为 <img class="inline-scan" src="../../scans/p0174/i014.png" alt="原书行内记号" width="366" height="82" style="width:4.392em;height:auto;vertical-align:-0.204em"> 的极限，对函数 <img class="inline-scan" src="../../scans/p0174/i015.png" alt="原书行内记号" width="190" height="84" style="width:2.280em;height:auto;vertical-align:-0.264em"> 起着特殊的作用。事实上，数 <img class="inline-scan" src="../notation/p0174/m007.png" alt="原书行内记号" width="38" height="44" style="width:0.456em;height:auto;vertical-align:-0.004em"> 由 <img class="inline-scan" src="../notation/p0174/m008.png" alt="原书行内记号" width="335" height="89" style="width:4.020em;height:auto;vertical-align:-0.280em"> 所刻画。

[![原书图文，第 149 页](../../scans/p0174/b006.png)](../../scans/p0174/b006.png)

对于证明，我们观察到函数 <img class="inline-scan" src="../../scans/p0174/i019.png" alt="原书行内记号" width="181" height="85" style="width:2.172em;height:auto;vertical-align:-0.276em"> 的连续性意味着

[![原书图文，第 149 页](../../scans/p0174/b007.png)](../../scans/p0174/b007.png)

现在，由积分学的中值定理

[![原书图文，第 149 页](../../scans/p0174/b008.png)](../../scans/p0174/b008.png)

这意味着，从几何上看，由双曲线 <img class="inline-scan" src="../notation/p0174/expr-a1091943fe33a6.png" alt="原书行内公式" width="236" height="67" style="width:3.218em;height:auto;vertical-align:-0.169em"> 以及直线 <img class="inline-scan" src="../notation/p0174/m009.png" alt="原书行内记号" width="416" height="65" style="width:5.673em;height:auto;vertical-align:-0.168em"> 和 <img class="inline-scan" src="../notation/p0174/m010.png" alt="原书行内记号" width="177" height="39" style="width:2.414em;height:auto;vertical-align:-0.032em"> 所围成的区域面积为 1（见图 <img class="inline-scan" src="../../scans/p0174/i021.png" alt="原书行内记号" width="162" height="63" style="width:2.209em;height:auto;vertical-align:-0.150em">）。

<a id="page-175"></a>

## 第 150 页

[原始扫描页](../../scans/p0175.png)

其中 <img class="inline-scan" src="../notation/p0175/expr-85d4c506eefd5b.png" alt="原书行内公式" width="41" height="74" style="width:0.478em;height:auto;vertical-align:-0.098em"> 是介于 <img class="inline-scan" src="../notation/p0175/expr-0a99d3c9cbab4d.png" alt="原书行内公式" width="27" height="62" style="width:0.315em;height:auto;vertical-align:0.007em"> 与 <img class="inline-scan" src="../notation/p0175/expr-aa60769ab02eb8.png" alt="原书行内公式" width="267" height="84" style="width:3.111em;height:auto;vertical-align:-0.226em"> 之间的某个数，它依赖于 <img class="inline-scan" src="../notation/p0175/m001.png" alt="原书行内记号" width="62" height="44" style="width:0.722em;height:auto;vertical-align:-0.016em"> 的选择。显然，<img class="inline-scan" src="../notation/p0175/m002.png" alt="原书行内记号" width="337" height="74" style="width:3.926em;height:auto;vertical-align:-0.133em">，因此

[![原书图文，第 150 页](../../scans/p0175/b001.png)](../../scans/p0175/b001.png)

<img class="inline-scan" src="../../scans/p0175/i001.png" alt="原书行内记号" width="60" height="62" style="width:0.750em;height:auto;vertical-align:0.000em"> 对数函数的反函数。指数函数。由关系式 <img class="inline-scan" src="../notation/p0175/m003.png" alt="原书行内记号" width="330" height="86" style="width:3.845em;height:auto;vertical-align:-0.272em"> 可知，对于任意有理数 <img class="inline-scan" src="../notation/p0175/m004.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.027em">

[![原书图文，第 150 页](../../scans/p0175/b002.png)](../../scans/p0175/b002.png)

这表明，每一个有理数 <img class="inline-scan" src="../../scans/p0175/i005.png" alt="原书行内记号" width="43" height="39" style="width:0.501em;height:auto;vertical-align:-0.012em"> 都是某个正数 <img class="inline-scan" src="../notation/p0175/m005.png" alt="原书行内记号" width="62" height="44" style="width:0.722em;height:auto;vertical-align:-0.027em"> 的 <img class="inline-scan" src="../../scans/p0175/i006.png" alt="原书行内记号" width="175" height="83" style="width:2.039em;height:auto;vertical-align:-0.280em"> 的值。由于 <img class="inline-scan" src="../notation/p0175/m006.png" alt="原书行内记号" width="175" height="86" style="width:2.039em;height:auto;vertical-align:-0.283em"> 是连续的，因此它在两个有理数值之间取任何中间值；这意味着它取所有实数值。由此可知，当 <img class="inline-scan" src="../../scans/p0175/i008.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em"> 取遍所有正数时，<img class="inline-scan" src="../../scans/p0175/i009.png" alt="原书行内记号" width="340" height="82" style="width:3.961em;height:auto;vertical-align:-0.256em"> 的值取遍所有实数 <img class="inline-scan" src="../notation/p0175/m007.png" alt="原书行内记号" width="61" height="58" style="width:0.711em;height:auto;vertical-align:-0.202em">。由于 <img class="inline-scan" src="../notation/p0175/m008.png" alt="原书行内记号" width="174" height="86" style="width:2.027em;height:auto;vertical-align:-0.295em"> 是单调递增的，因此对于任意实数 <img class="inline-scan" src="../../scans/p0175/i011.png" alt="原书行内记号" width="42" height="57" style="width:0.489em;height:auto;vertical-align:-0.186em">，存在且仅存在一个正数 <img class="inline-scan" src="../../scans/p0175/i012.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em">，使得 <img class="inline-scan" src="../notation/p0175/m009.png" alt="原书行内记号" width="359" height="86" style="width:4.183em;height:auto;vertical-align:-0.272em"> 成立。方程 <img class="inline-scan" src="../notation/p0175/m011.png" alt="原书行内记号" width="341" height="86" style="width:3.973em;height:auto;vertical-align:-0.283em"> 的解 <img class="inline-scan" src="../notation/p0175/m010.png" alt="原书行内记号" width="42" height="42" style="width:0.489em;height:auto;vertical-align:0.008em"> 由对数的逆函数给出，我们将该逆函数记为 <img class="inline-scan" src="../../scans/p0175/i017.png" alt="原书行内记号" width="337" height="79" style="width:3.926em;height:auto;vertical-align:-0.186em">。

[![原书图文，第 150 页](../../scans/p0175/b003.png)](../../scans/p0175/b003.png)

因此，我们知道 <img class="inline-scan" src="../notation/p0175/m012.png" alt="原书行内记号" width="151" height="81" style="width:1.759em;height:auto;vertical-align:-0.214em">（图 <img class="inline-scan" src="../notation/p0175/m013.png" alt="原书行内记号" width="174" height="79" style="width:2.027em;height:auto;vertical-align:-0.214em">）对所有 <img class="inline-scan" src="../notation/p0175/m014.png" alt="原书行内记号" width="65" height="58" style="width:0.757em;height:auto;vertical-align:-0.203em"> 均有定义且为正，并且再次连续且单调递增（参见 [第 45 页](chapter-01.md#page-70)） 图 2.20。指数函数。

<a id="page-176"></a>

## 第 151 页

[原始扫描页](../../scans/p0176.png)

[![原书图文，第 151 页](../../scans/p0176/b001.png)](../../scans/p0176/b001.png)

由于方程 <img class="inline-scan" src="../notation/p0176/expr-688b73dbfdc326.png" alt="原书行内公式" width="322" height="88" style="width:3.751em;height:auto;vertical-align:-0.307em"> 和 <img class="inline-scan" src="../notation/p0176/expr-9d6ced68ccfbc2.png" alt="原书行内公式" width="304" height="80" style="width:3.542em;height:auto;vertical-align:-0.202em"> 表示 <img class="inline-scan" src="../notation/p0176/m001.png" alt="原书行内记号" width="44" height="42" style="width:0.513em;height:auto;vertical-align:-0.015em"> 与 <img class="inline-scan" src="../notation/p0176/m002.png" alt="原书行内记号" width="63" height="59" style="width:0.734em;height:auto;vertical-align:-0.213em"> 之间的同一关系，我们可以写出方程 <img class="inline-scan" src="../notation/p0176/m003.png" alt="原书行内记号" width="438" height="96" style="width:5.103em;height:auto;vertical-align:-0.295em">，该方程对有理数 <img class="inline-scan" src="../../scans/p0176/i005.png" alt="原书行内记号" width="61" height="52" style="width:0.711em;height:auto;vertical-align:-0.140em"> 也成立，形式为

[![原书图文，第 151 页](../../scans/p0176/b002.png)](../../scans/p0176/b002.png)

我们看到：对任意有理数<img class="inline-scan" src="../../scans/p0176/i006.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:-0.012em">该值的<img class="inline-scan" src="../../scans/p0176/i007.png" alt="原书行内记号" width="155" height="79" style="width:1.806em;height:auto;vertical-align:-0.198em">是数的九次幂<img class="inline-scan" src="../notation/p0176/m004.png" alt="原书行内记号" width="58" height="44" style="width:0.676em;height:auto;vertical-align:-0.028em">对于有理数<img class="inline-scan" src="../../scans/p0176/i010.png" alt="原书行内记号" width="298" height="83" style="width:3.472em;height:auto;vertical-align:-0.221em">幂<img class="inline-scan" src="../../scans/p0176/i011.png" alt="原书行内记号" width="63" height="54" style="width:0.734em;height:auto;vertical-align:0.000em">直接定义为<img class="inline-scan" src="../../scans/p0176/i012.png" alt="原书行内记号" width="181" height="84" style="width:2.109em;height:auto;vertical-align:-0.035em">对于无理数<img class="inline-scan" src="../../scans/p0176/i013.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:-0.023em">表达式<img class="inline-scan" src="../../scans/p0176/i014.png" alt="原书行内记号" width="62" height="55" style="width:0.722em;height:auto;vertical-align:-0.023em">最自然地由表示来定义<img class="inline-scan" src="../notation/p0176/m005.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.016em">作为有理数序列的极限<img class="inline-scan" src="../notation/p0176/m006.png" alt="原书行内记号" width="79" height="59" style="width:0.920em;height:auto;vertical-align:-0.226em">并将<img class="inline-scan" src="../notation/p0176/m007.png" alt="原书行内记号" width="497" height="82" style="width:5.790em;height:auto;vertical-align:-0.225em">因为<img class="inline-scan" src="../notation/p0176/m008.png" alt="原书行内记号" width="414" height="82" style="width:4.823em;height:auto;vertical-align:-0.237em">并且由于该函数<img class="inline-scan" src="../notation/p0176/m009.png" alt="原书行内记号" width="153" height="80" style="width:1.783em;height:auto;vertical-align:-0.213em">

[![原书图文，第 151 页](../../scans/p0176/b003.png)](../../scans/p0176/b003.png)

若连续依赖于 <img class="inline-scan" src="../../scans/p0176/i017.png" alt="原书行内记号" width="60" height="57" style="width:0.699em;height:auto;vertical-align:-0.175em">，则可断定 <img class="inline-scan" src="../../scans/p0176/i018.png" alt="原书行内记号" width="96" height="55" style="width:1.118em;height:auto;vertical-align:-0.012em"> 的极限存在，且其值为 <img class="inline-scan" src="../../scans/p0176/i019.png" alt="原书行内记号" width="156" height="79" style="width:1.817em;height:auto;vertical-align:-0.198em">，这一结论不依赖于用于逼近 <img class="inline-scan" src="../../scans/p0176/i020.png" alt="原书行内记号" width="59" height="40" style="width:0.687em;height:auto;vertical-align:-0.012em"> 的特定序列。这证明了方程 <img class="inline-scan" src="../../scans/p0176/i021.png" alt="原书行内记号" width="347" height="78" style="width:4.043em;height:auto;vertical-align:-0.210em"> 对无理数 <img class="inline-scan" src="../../scans/p0176/i022.png" alt="原书行内记号" width="41" height="38" style="width:0.478em;height:auto;vertical-align:-0.012em"> 也成立。对于所有实数 <img class="inline-scan" src="../../scans/p0176/i023.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:-0.012em">，我们现在可以

[![原书图文，第 151 页](../../scans/p0176/b004.png)](../../scans/p0176/b004.png)

用 <img class="inline-scan" src="../notation/p0176/m010.png" alt="原书行内记号" width="63" height="56" style="width:0.734em;height:auto;vertical-align:-0.051em"> 代替 <img class="inline-scan" src="../notation/p0176/m011.png" alt="原书行内记号" width="176" height="81" style="width:2.050em;height:auto;vertical-align:-0.238em">。我们称 <img class="inline-scan" src="../notation/p0176/m012.png" alt="原书行内记号" width="67" height="59" style="width:0.781em;height:auto;vertical-align:-0.051em"> 为指数函数。该函数对所有 <img class="inline-scan" src="../../scans/p0176/i024.png" alt="原书行内记号" width="61" height="54" style="width:0.711em;height:auto;vertical-align:-0.151em"> 均有定义且连续，并且是增函数，同时为正。

[![原书图文，第 151 页](../../scans/p0176/b005.png)](../../scans/p0176/b005.png)

由于方程<img class="inline-scan" src="../notation/p0176/m013.png" alt="原书行内记号" width="340" height="85" style="width:3.961em;height:auto;vertical-align:-0.284em">且<img class="inline-scan" src="../notation/p0176/m014.png" alt="原书行内记号" width="235" height="56" style="width:2.738em;height:auto;vertical-align:-0.028em">二者是表达数字间同一关系的两种方法。<img class="inline-scan" src="../notation/p0176/m015.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:0.007em">且<img class="inline-scan" src="../notation/p0176/m016.png" alt="原书行内记号" width="63" height="60" style="width:0.734em;height:auto;vertical-align:-0.203em">我们看到，<img class="inline-scan" src="../notation/p0176/m017.png" alt="原书行内记号" width="194" height="87" style="width:2.260em;height:auto;vertical-align:-0.284em">“自然对数”的<img class="inline-scan" src="../../scans/p0176/i027.png" alt="原书行内记号" width="42" height="38" style="width:0.489em;height:auto;vertical-align:0.012em">（此处由积分定义）代表以底数为<img class="inline-scan" src="../../scans/p0176/i028.png" alt="原书行内记号" width="56" height="53" style="width:0.652em;height:auto;vertical-align:-0.163em">正如该术语在初等数学中所用那样；也就是说，<img class="inline-scan" src="../../scans/p0176/i029.png" alt="原书行内记号" width="171" height="84" style="width:1.992em;height:auto;vertical-align:-0.280em">是那个幂的指数<img class="inline-scan" src="../../scans/p0176/i030.png" alt="原书行内记号" width="35" height="42" style="width:0.408em;height:auto;vertical-align:-0.012em">等于<img class="inline-scan" src="../notation/p0176/m018.png" alt="原书行内记号" width="45" height="41" style="width:0.524em;height:auto;vertical-align:0.007em">或

[![原书图文，第 151 页](../../scans/p0176/b006.png)](../../scans/p0176/b006.png)

我们可以 <img class="inline-scan" src="../notation/p0176/m019.png" alt="原书行内记号" width="747" height="86" style="width:8.703em;height:auto;vertical-align:-0.284em"> 同样地，<img class="inline-scan" src="../notation/p0176/m020.png" alt="原书行内记号" width="236" height="57" style="width:2.750em;height:auto;vertical-align:-0.050em"> 是那个对数为 <img class="inline-scan" src="../notation/p0176/m021.png" alt="原书行内记号" width="62" height="60" style="width:0.722em;height:auto;vertical-align:-0.202em"> 的数，或者

[![原书图文，第 151 页](../../scans/p0176/b007.png)](../../scans/p0176/b007.png)

从微积分的观点来看，首先将自然对数作为简单函数 <img class="inline-scan" src="../notation/p0176/m022.png" alt="原书行内记号" width="297" height="84" style="width:3.460em;height:auto;vertical-align:-0.214em"> 的积分来引入（正如此处所做），然后通过取对数函数的逆来定义 <img class="inline-scan" src="../notation/p0176/m023.png" alt="原书行内记号" width="38" height="44" style="width:0.443em;height:auto;vertical-align:-0.027em"> 的幂，这确实更为简便。如此，函数 <img class="inline-scan" src="../notation/p0176/m024.png" alt="原书行内记号" width="175" height="85" style="width:2.039em;height:auto;vertical-align:-0.296em"> 和 <img class="inline-scan" src="../notation/p0176/m025.png" alt="原书行内记号" width="69" height="59" style="width:0.804em;height:auto;vertical-align:-0.040em"> 的连续性与单调性便成为一般定理的直接推论，无需进行特殊的论证。

[![原书图文，第 151 页](../../scans/p0176/b008.png)](../../scans/p0176/b008.png)

<img class="inline-scan" src="../../scans/p0176/i047.png" alt="原书行内记号" width="20" height="30" style="width:0.273em;height:auto;vertical-align:0.259em">读者或许会觉得，“自然对数”这一名称本应专指底数为 e 的对数。然而，从历史上看<img class="inline-scan" src="../../scans/p0176/i048.png" alt="原书行内记号" width="235" height="52" style="width:3.205em;height:auto;vertical-align:0.014em">由内皮尔发表的常用对数表<img class="inline-scan" src="../../scans/p0176/i049.png" alt="原书行内记号" width="134" height="55" style="width:1.827em;height:auto;vertical-align:-0.014em">实质上为底数给出了对数<img class="inline-scan" src="../../scans/p0176/i050.png" alt="原书行内记号" width="53" height="36" style="width:0.723em;height:auto;vertical-align:0.027em">以底为底的对数随后由布里格斯引入，因为它们在计算方面具有明显的优势。

<a id="page-177"></a>

## 第 152 页

[原始扫描页](../../scans/p0177.png)

<img class="inline-scan" src="../../scans/p0177/i001.png" alt="原书行内记号" width="58" height="43" style="width:0.718em;height:auto;vertical-align:-0.037em"> 指数函数作为幂的极限

[![原书图文，第 152 页](../../scans/p0177/b001.png)](../../scans/p0177/b001.png)

最初，我们将数 <img class="inline-scan" src="../../scans/p0177/i002.png" alt="原书行内记号" width="36" height="42" style="width:0.432em;height:auto;vertical-align:-0.012em"> 作为极限获得

[![原书图文，第 152 页](../../scans/p0177/b002.png)](../../scans/p0177/b002.png)

一个更一般的公式表示 <img class="inline-scan" src="../notation/p0177/m001.png" alt="原书行内记号" width="68" height="61" style="width:0.816em;height:auto;vertical-align:-0.029em"> 为任意 <img class="inline-scan" src="../notation/p0177/m002.png" alt="原书行内记号" width="44" height="43" style="width:0.528em;height:auto;vertical-align:-0.005em"> 的极限。对于证明来说，只需证明该序列

[![原书图文，第 152 页](../../scans/p0177/b003.png)](../../scans/p0177/b003.png)

具有极限 <img class="inline-scan" src="../../scans/p0177/i003.png" alt="原书行内记号" width="60" height="44" style="width:0.720em;height:auto;vertical-align:-0.024em">；此时，该值序列

[![原书图文，第 152 页](../../scans/p0177/b004.png)](../../scans/p0177/b004.png)

必须趋于 <img class="inline-scan" src="../notation/p0177/m003.png" alt="原书行内记号" width="69" height="61" style="width:0.828em;height:auto;vertical-align:-0.040em">，因为指数函数是连续的。现在，由积分学的中值定理，我们有

[![原书图文，第 152 页](../../scans/p0177/b005.png)](../../scans/p0177/b005.png)

其中 ξₙ 是介于 1 与 1 + x/n 之间的某个数。显然，当 n 趋于 ∞ 时，ξₙ 趋于 1，因此确有 lim<sub>n→∞</sub> sₙ = x。

d. 正数任意次幂的定义

现在可以用指数函数和对数函数来表示任意正数的任意次幂。<sup>1</sup>我们已经知道，对于有理数 α 和任意正数 <img class="inline-scan" src="../notation/p0177/m008.png" alt="原书行内记号" width="44" height="42" style="width:0.528em;height:auto;vertical-align:-0.005em">，有关系式

[![原书图文，第 152 页](../../scans/p0177/b006.png)](../../scans/p0177/b006.png)

成立。我们将此方程写成如下形式

[![原书图文，第 152 页](../../scans/p0177/b007.png)](../../scans/p0177/b007.png)

<img class="inline-scan" src="../../scans/p0177/i006.png" alt="原书行内记号" width="24" height="31" style="width:0.327em;height:auto;vertical-align:0.300em"> 这避免了通过从有理指数取极限来给出这些过程的更笨拙的“初等”定义和论证，正如 [第 86 页](chapter-01.md#page-111)。 页所述。

<a id="page-178"></a>

## 第 153 页

[原始扫描页](../../scans/p0178.png)

对于无理数 a，我们再次将 a 表示为有理数序列的极限 <img class="inline-scan" src="../notation/p0178/m001.png" alt="原书行内记号" width="78" height="60" style="width:0.900em;height:auto;vertical-align:-0.234em">，并定义

[![原书图文，第 153 页](../../scans/p0178/b001.png)](../../scans/p0178/b001.png)

指数函数的连续性再次表明该极限存在，且其值为 <img class="inline-scan" src="../notation/p0178/m002.png" alt="原书行内记号" width="226" height="86" style="width:2.608em;height:auto;vertical-align:-0.224em">，因为

[![原书图文，第 153 页](../../scans/p0178/b002.png)](../../scans/p0178/b002.png)

因此，方程

[![原书图文，第 153 页](../../scans/p0178/b003.png)](../../scans/p0178/b003.png)

对任意 a 及任意正数 <img class="inline-scan" src="../notation/p0178/expr-01cf5cc2edfd3e.png" alt="原书行内公式" width="61" height="46" style="width:0.704em;height:auto;vertical-align:-0.039em">，该式普遍成立。若将 <img class="inline-scan" src="../notation/p0178/expr-dd8653a9eea968.png" alt="原书行内公式" width="349" height="88" style="width:4.027em;height:auto;vertical-align:-0.293em"> 代入，或等价地，将 <img class="inline-scan" src="../../scans/p0178/i004.png" alt="原书行内记号" width="234" height="65" style="width:2.700em;height:auto;vertical-align:-0.012em"> 代入，则可推得。

[![原书图文，第 153 页](../../scans/p0178/b004.png)](../../scans/p0178/b004.png)

并且更一般地，对于任意正 <img class="inline-scan" src="../../scans/p0178/i005.png" alt="原书行内记号" width="42" height="39" style="width:0.485em;height:auto;vertical-align:0.035em">

[![原书图文，第 153 页](../../scans/p0178/b005.png)](../../scans/p0178/b005.png)

另一个在处理幂运算时易于在完全一般意义上建立的规则是乘法法则。

[![原书图文，第 153 页](../../scans/p0178/b006.png)](../../scans/p0178/b006.png)

其中 <img class="inline-scan" src="../notation/p0178/expr-2faeb90b7dc647.png" alt="原书行内公式" width="45" height="42" style="width:0.519em;height:auto;vertical-align:0.008em"> 为正数，<img class="inline-scan" src="../notation/p0178/expr-575cc7a1d1a0a1.png" alt="原书行内公式" width="47" height="84" style="width:0.542em;height:auto;vertical-align:-0.246em"> 为任意数。只需证明两边取对数后所得的相应公式：

现在，根据已建立的规则 (19)、(26) 和 (28)，可以得出

[![原书图文，第 153 页](../../scans/p0178/b007.png)](../../scans/p0178/b007.png)

<a class="formula-context" data-focus="0.24874,0.70820,0.26784,0.80848" href="../../scans/p0178/b007.png" aria-label="在原书图中定位此式">见原式</a> 在 <a class="formula-context" data-focus="0.31037,0.70820,0.55568,0.80848" href="../../scans/p0178/b007.png" aria-label="在原书图中定位此式">见原式</a>（在 <a class="formula-context" data-focus="0.61235,0.70820,0.75412,0.80848" href="../../scans/p0178/b007.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../../scans/p0178/i006.png" alt="原书行内记号" width="58" height="43" style="width:0.676em;height:auto;vertical-align:-0.035em"> 任意底数的对数，很容易用自然对数表示底为 <img class="inline-scan" src="../../scans/p0178/i007.png" alt="原书行内记号" width="37" height="42" style="width:0.427em;height:auto;vertical-align:0.012em"> 的对数。）如果对于正数 <img class="inline-scan" src="../notation/p0178/m003.png" alt="原书行内记号" width="44" height="44" style="width:0.508em;height:auto;vertical-align:-0.028em">，方程 <img class="inline-scan" src="../notation/p0178/m004.png" alt="原书行内记号" width="240" height="61" style="width:2.769em;height:auto;vertical-align:-0.028em"> 成立，则我们记

[![原书图文，第 153 页](../../scans/p0178/b008.png)](../../scans/p0178/b008.png)

<img class="inline-scan" src="../notation/p0178/m005.png" alt="原书行内记号" width="615" height="86" style="width:7.096em;height:auto;vertical-align:-0.188em"> 因此 <img class="inline-scan" src="../notation/p0178/m006.png" alt="原书行内记号" width="374" height="74" style="width:4.315em;height:auto;vertical-align:-0.050em"> 或 <img class="inline-scan" src="../notation/p0178/m007.png" alt="原书行内记号" width="550" height="88" style="width:6.346em;height:auto;vertical-align:-0.304em">。由此可得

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

[![原书图文，第 154 页](../../scans/p0179/b005.png)](../../scans/p0179/b005.png)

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

[![原书图文，第 159 页](../../scans/p0184/b001.png)](../../scans/p0184/b001.png)

其中在第二个表达式中 <img class="inline-scan" src="../notation/p0184/expr-2993c7359ab313.png" alt="原书行内公式" width="70" height="63" style="width:0.816em;height:auto;vertical-align:-0.238em"> 被替换为 <img class="inline-scan" src="../notation/p0184/expr-86d12c4684c115.png" alt="原书行内公式" width="229" height="77" style="width:2.668em;height:auto;vertical-align:-0.179em">，或者在莱布尼茨记号中，

[![原书图文，第 159 页](../../scans/p0184/b002.png)](../../scans/p0184/b002.png)

如果 <img class="inline-scan" src="../notation/p0184/m001.png" alt="原书行内记号" width="59" height="80" style="width:0.687em;height:auto;vertical-align:-0.191em"> 在点 <img class="inline-scan" src="../notation/p0184/m002.png" alt="原书行内记号" width="62" height="57" style="width:0.722em;height:auto;vertical-align:-0.168em"> 的邻域内有定义，那么商

[![原书图文，第 159 页](../../scans/p0184/b003.png)](../../scans/p0184/b003.png)

<img class="inline-scan" src="../notation/p0184/expr-cc1350211babf5.png" alt="原书行内公式" width="695" height="89" style="width:8.097em;height:auto;vertical-align:-0.272em"> 被定义为 <img class="inline-scan" src="../notation/p0184/expr-7712602e4c4921.png" alt="原书行内公式" width="42" height="64" style="width:0.489em;height:auto;vertical-align:-0.027em"> 的函数，对于所有满足 <img class="inline-scan" src="../notation/p0184/expr-8347088700cebf.png" alt="原书行内公式" width="76" height="79" style="width:0.885em;height:auto;vertical-align:-0.190em"> 足够小以保证 <img class="inline-scan" src="../notation/p0184/expr-044d63274ba907.png" alt="原书行内公式" width="211" height="72" style="width:2.458em;height:auto;vertical-align:-0.120em"> 落在所考虑区间内的 <img class="inline-scan" src="../notation/p0184/expr-8e0305b7c06e60.png" alt="原书行内公式" width="210" height="73" style="width:2.447em;height:auto;vertical-align:-0.155em"> 值。<img class="inline-scan" src="../../scans/p0184/i005.png" alt="原书行内记号" width="179" height="89" style="width:2.085em;height:auto;vertical-align:-0.303em"> 作为极限的定义要求

[![原书图文，第 159 页](../../scans/p0184/b004.png)](../../scans/p0184/b004.png)

<a class="formula-context" data-focus="0.00914,0.13139,0.38784,0.39823" href="../../scans/p0184/b004.png" aria-label="在原书图中定位此式">见原式</a>任意小，对所有<img class="inline-scan" src="../notation/p0184/expr-811b1b79baab50.png" alt="原书行内公式" width="211" height="73" style="width:2.458em;height:auto;vertical-align:-0.202em">（正或负）的<img class="inline-scan" src="../notation/p0184/m004.png" alt="原书行内记号" width="77" height="80" style="width:0.897em;height:auto;vertical-align:-0.203em">足够小。

导数的解析计算。导数的直观概念与一般解析概念简单明了。而实际执行此类极限运算的过程则不那么显而易见。

[![原书图文，第 159 页](../../scans/p0184/b005.png)](../../scans/p0184/b005.png)

仅凭将 <img class="inline-scan" src="../notation/p0184/m005.png" alt="原书行内记号" width="237" height="59" style="width:2.761em;height:auto;vertical-align:-0.202em"> 代入差商表达式中，就无法求出导数，因为此时分子与分母都将等于零，从而导致无意义的表达式 <img class="inline-scan" src="../../scans/p0184/i006.png" alt="原书行内记号" width="126" height="83" style="width:1.468em;height:auto;vertical-align:-0.221em">。因此，每种情况下的极限过渡都依赖于某些预备步骤（差商的变换）。

[![原书图文，第 159 页](../../scans/p0184/b006.png)](../../scans/p0184/b006.png)

例如，对于 <img class="inline-scan" src="../notation/p0184/m006.png" alt="原书行内记号" width="649" height="81" style="width:7.561em;height:auto;vertical-align:-0.214em">，我们有这个函数 <img class="inline-scan" src="../../scans/p0184/i007.png" alt="原书行内记号" width="235" height="73" style="width:2.738em;height:auto;vertical-align:-0.233em"> 的域并不完全与……相同。

[![原书图文，第 159 页](../../scans/p0184/b007.png)](../../scans/p0184/b007.png)

<img class="inline-scan" src="../notation/p0184/expr-f1edc6a906db52.png" alt="原书行内公式" width="688" height="84" style="width:11.794em;height:auto;vertical-align:-0.333em">函数 <a class="formula-context" data-focus="0.49995,0.10556,0.59580,0.45732" href="../../scans/p0184/b007.png" aria-label="在原书图中定位此式">见原式</a> 在点 <img class="inline-scan" src="../notation/p0184/m007.png" alt="原书行内记号" width="257" height="62" style="width:2.994em;height:auto;vertical-align:-0.238em"> 处有定义，该点使得商 <img class="inline-scan" src="../notation/p0184/m008.png" alt="原书行内记号" width="658" height="86" style="width:7.666em;height:auto;vertical-align:-0.226em"> 无定义。对于 <img class="inline-scan" src="../../scans/p0184/i008.png" alt="原书行内记号" width="68" height="57" style="width:0.792em;height:auto;vertical-align:-0.198em"> 的所有其他值，这两个 <img class="inline-scan" src="../../scans/p0184/i009.png" alt="原书行内记号" width="324" height="62" style="width:3.775em;height:auto;vertical-align:-0.023em"> 彼此相等；因此，在我们特别要求 <img class="inline-scan" src="../../scans/p0184/i010.png" alt="原书行内记号" width="256" height="70" style="width:2.983em;height:auto;vertical-align:-0.163em"> 的极限过渡中，对于 <a class="formula-context" data-focus="0.40974,0.00000,0.71866,0.40665" href="../../scans/p0184/b008.png" aria-label="在原书图中定位此式">见原式</a> 所得到的值与对于 <a class="formula-context" data-focus="0.81177,0.00000,0.98463,0.40665" href="../../scans/p0184/b008.png" aria-label="在原书图中定位此式">见原式</a> 所得到的值相同。

[![原书图文，第 159 页](../../scans/p0184/b008.png)](../../scans/p0184/b008.png)

然而，由于函数 <img class="inline-scan" src="../notation/p0184/expr-9cf7efa415ff0b.png" alt="原书行内公式" width="250" height="124" style="width:2.913em;height:auto;vertical-align:-0.203em"> 在点 <img class="inline-scan" src="../notation/p0184/m009.png" alt="原书行内记号" width="258" height="62" style="width:3.006em;height:auto;vertical-align:-0.249em"> 处有定义且连续，我们可以对它做那些对商无法做的事，即直接代入 <img class="inline-scan" src="../../scans/p0184/i015.png" alt="原书行内记号" width="251" height="60" style="width:2.924em;height:auto;vertical-align:-0.210em"> 求极限。于是，对于导数我们得到

[![原书图文，第 159 页](../../scans/p0184/b009.png)](../../scans/p0184/b009.png)

<a id="page-185"></a>

## 第 160 页

[原始扫描页](../../scans/p0185.png)

[![原书图文，第 160 页](../../scans/p0185/b001.png)](../../scans/p0185/b001.png)

作为另一个例子，我们对函数 <img class="inline-scan" src="../notation/p0185/m001.png" alt="原书行内记号" width="282" height="107" style="width:3.285em;height:auto;vertical-align:-0.213em"> 求导，即在 <img class="inline-scan" src="../notation/p0185/m002.png" alt="原书行内记号" width="227" height="71" style="width:2.645em;height:auto;vertical-align:-0.144em"> 范围内计算该函数的导数。对于 <img class="inline-scan" src="../../scans/p0185/i002.png" alt="原书行内记号" width="237" height="69" style="width:2.761em;height:auto;vertical-align:-0.210em">，我们有

[![原书图文，第 160 页](../../scans/p0185/b002.png)](../../scans/p0185/b002.png)

因此（当 <a class="formula-context" data-focus="0.16802,0.43163,0.25865,0.52569" href="../../scans/p0185/b002.png" aria-label="在原书图中定位此式">见原式</a> 时），对于 <img class="inline-scan" src="../notation/p0185/m003.png" alt="原书行内记号" width="208" height="63" style="width:2.423em;height:auto;vertical-align:-0.004em">，我们得到一个奇点：导数为无穷大，因为分析定义，微分函数的过程具有 <img class="inline-scan" src="../../scans/p0185/i003.png" alt="原书行内记号" width="261" height="91" style="width:3.041em;height:auto;vertical-align:-0.326em"> 分析意义，这完全独立于 <img class="inline-scan" src="../notation/p0185/m005.png" alt="原书行内记号" width="346" height="92" style="width:4.031em;height:auto;vertical-align:-0.342em"> 切线的直观概念。积分的解析定义，摆脱了面积几何直观，使我们能够以积分的概念为基础来建立面积的概念。以同样的精神，<img class="inline-scan" src="../../scans/p0185/i009.png" alt="原书行内记号" width="493" height="87" style="width:5.744em;height:auto;vertical-align:-0.291em"> 地通过曲线来几何表示函数 <img class="inline-scan" src="../notation/p0185/m006.png" alt="原书行内记号" width="304" height="87" style="width:3.542em;height:auto;vertical-align:-0.296em">，

[![原书图文，第 160 页](../../scans/p0185/b004.png)](../../scans/p0185/b004.png)

我们定义函数 <img class="inline-scan" src="../notation/p0185/expr-f9091576822e3a.png" alt="原书行内公式" width="304" height="87" style="width:3.542em;height:auto;vertical-align:-0.284em"> 的导数为新函数 <img class="inline-scan" src="../../scans/p0185/i013.png" alt="原书行内记号" width="335" height="93" style="width:3.903em;height:auto;vertical-align:-0.326em">，该函数由差商 <img class="inline-scan" src="../notation/p0185/m007.png" alt="原书行内记号" width="231" height="86" style="width:2.691em;height:auto;vertical-align:-0.248em"> 的极限给出，前提是该极限存在。

[![原书图文，第 160 页](../../scans/p0185/b005.png)](../../scans/p0185/b005.png)

此处，<a class="formula-context" data-focus="0.33589,0.07852,0.61010,1.00000" href="../../scans/p0185/b005.png" aria-label="在原书图中定位此式">见原式</a>、<img class="inline-scan" src="../notation/p0185/expr-2d6216619c053e.png" alt="原书行内公式" width="230" height="88" style="width:2.680em;height:auto;vertical-align:-0.283em"> 和 <img class="inline-scan" src="../notation/p0185/expr-7acd9f4c9209a1.png" alt="原书行内公式" width="461" height="83" style="width:5.371em;height:auto;vertical-align:-0.190em"> 是变量 <img class="inline-scan" src="../notation/p0185/m008.png" alt="原书行内记号" width="45" height="59" style="width:0.524em;height:auto;vertical-align:-0.203em"> 与 <img class="inline-scan" src="../notation/p0185/m009.png" alt="原书行内记号" width="62" height="45" style="width:0.722em;height:auto;vertical-align:-0.040em"> 的“对应增量”。比值 <img class="inline-scan" src="../../scans/p0185/i016.png" alt="原书行内记号" width="228" height="84" style="width:2.656em;height:auto;vertical-align:-0.233em"> 可以称为 <img class="inline-scan" src="../../scans/p0185/i017.png" alt="原书行内记号" width="41" height="57" style="width:0.478em;height:auto;vertical-align:-0.198em"> 关于 <img class="inline-scan" src="../../scans/p0185/i018.png" alt="原书行内记号" width="43" height="39" style="width:0.501em;height:auto;vertical-align:0.023em"> 的“平均变化率”。

[![原书图文，第 160 页](../../scans/p0185/b006.png)](../../scans/p0185/b006.png)

在区间 <img class="inline-scan" src="../notation/p0185/expr-b698175d2ce27c.png" alt="原书行内公式" width="430" height="84" style="width:5.010em;height:auto;vertical-align:-0.226em"> 内，<img class="inline-scan" src="../notation/p0185/expr-21466fba0d8714.png" alt="原书行内公式" width="652" height="89" style="width:7.596em;height:auto;vertical-align:-0.284em"> 随后表示 <img class="inline-scan" src="../../scans/p0185/i019.png" alt="原书行内记号" width="42" height="57" style="width:0.489em;height:auto;vertical-align:-0.163em"> 的“瞬时变化率”，或简称为“变化率”。

[![原书图文，第 160 页](../../scans/p0185/b007.png)](../../scans/p0185/b007.png)

关于 <img class="inline-scan" src="../notation/p0185/m010.png" alt="原书行内记号" width="62" height="45" style="width:0.722em;height:auto;vertical-align:-0.040em">如果该极限存在，我们就说函数 <img class="inline-scan" src="../../scans/p0185/i020.png" alt="原书行内记号" width="149" height="80" style="width:1.736em;height:auto;vertical-align:-0.210em"> 是可微的。我们将始终假设所处理的每一个函数都是可微的，除非另有特别说明。<img class="inline-scan" src="../../scans/p0185/i021.png" alt="原书行内记号" width="23" height="37" style="width:0.268em;height:auto;vertical-align:0.280em">我们强调，如果函数<img class="inline-scan" src="../../scans/p0185/i022.png" alt="原书行内记号" width="150" height="81" style="width:1.748em;height:auto;vertical-align:-0.198em">是可微的于该点<img class="inline-scan" src="../../scans/p0185/i023.png" alt="原书行内记号" width="42" height="40" style="width:0.489em;height:auto;vertical-align:0.035em">极限为

[![原书图文，第 160 页](../../scans/p0185/b008.png)](../../scans/p0185/b008.png)

当 h → 0 时，差商 [f(x + h) − f(x)]/h 的极限必须存在。在这里，h 可以取使 x + h 属于 f 的定义域的任意非零的值。特别地，若 f 在某个以 x 为内点的整个区间内有定义，那么极限必须存在，且不依赖于

[![原书图文，第 160 页](../../scans/p0185/b009.png)](../../scans/p0185/b009.png)

<img class="inline-scan" src="../../scans/p0185/i028.png" alt="原书行内记号" width="22" height="31" style="width:0.303em;height:auto;vertical-align:0.276em"> 满足该假设的反例将稍后给出（参见 [第 167 页](chapter-02.md#page-192)）。这些反例表明，在语境允许的情况下，将可微性作为一个假设加以提及是恰当的。

<a id="page-186"></a>

## 第 161 页

[原始扫描页](../../scans/p0186.png)

无论其取正值还是负值，<img class="inline-scan" src="../notation/p0186/m001.png" alt="原书行内记号" width="44" height="65" style="width:0.513em;height:auto;vertical-align:-0.015em"> 趋于零，且对符号不作限制。

既然现在有了导数 <img class="inline-scan" src="../../scans/p0186/i002.png" alt="原书行内记号" width="193" height="82" style="width:2.249em;height:auto;vertical-align:-0.210em"> 的分析定义，我们就取由方程 <img class="inline-scan" src="../notation/p0186/m002.png" alt="原书行内记号" width="115" height="55" style="width:1.340em;height:auto;vertical-align:-0.039em"> 在 <img class="inline-scan" src="../notation/p0186/m003.png" alt="原书行内记号" width="252" height="83" style="width:2.936em;height:auto;vertical-align:-0.213em"> 处给出的正 <i>x</i> 轴方向角 <img class="inline-scan" src="../../scans/p0186/i003.png" alt="原书行内记号" width="42" height="38" style="width:0.489em;height:auto;vertical-align:0.000em">，作为曲线在点 <img class="inline-scan" src="../../scans/p0186/i010.png" alt="原书行内记号" width="229" height="78" style="width:2.668em;height:auto;vertical-align:-0.186em"> 处切线的方向。通过以此将几何定义建立在分析定义之上，我们就避免了可能因几何直观模糊而产生的困难。事实上，我们现在已经精确地定义了曲线 <img class="inline-scan" src="../../scans/p0186/i015.png" alt="原书行内记号" width="301" height="85" style="width:3.507em;height:auto;vertical-align:-0.256em"> 的图在点 <img class="inline-scan" src="../notation/p0186/m004.png" alt="原书行内记号" width="198" height="80" style="width:2.307em;height:auto;vertical-align:-0.203em"> 处的切线含义，并且我们拥有一个分析判据，用以决定一条曲线在给定点 <img class="inline-scan" src="../../scans/p0186/i017.png" alt="原书行内记号" width="196" height="78" style="width:2.284em;height:auto;vertical-align:-0.186em"> 处是否存在切线。单调函数尽管如此，将导数解释为曲线切线的斜率，对于 <img class="inline-scan" src="../notation/p0186/m005.png" alt="原书行内记号" width="522" height="86" style="width:6.082em;height:auto;vertical-align:-0.283em"> 而言，即使在纯粹的分析讨论中，也是一个极其有用的辅助工具。一个值得讨论的例子是以下基于几何直观得出的陈述：

[![原书图文，第 161 页](../../scans/p0186/b001.png)](../../scans/p0186/b001.png)

<img class="inline-scan" src="../notation/p0186/m006.png" alt="原书行内记号" width="647" height="82" style="width:8.173em;height:auto;vertical-align:-0.258em"> 单调地 <img class="inline-scan" src="../notation/p0186/m007.png" alt="原书行内记号" width="872" height="89" style="width:11.015em;height:auto;vertical-align:-0.321em"> 且 <img class="inline-scan" src="../notation/p0186/expr-72bafee648348a.png" alt="原书行内公式" width="360" height="86" style="width:4.547em;height:auto;vertical-align:-0.296em"> 单调地 <img class="inline-scan" src="../notation/p0186/expr-a65c0e65672cb3.png" alt="原书行内公式" width="360" height="83" style="width:4.547em;height:auto;vertical-align:-0.220em"> 时图 2.23。递增和递减函数的切线。

确实，若 <img class="inline-scan" src="../../scans/p0186/i019.png" alt="原书行内记号" width="173" height="82" style="width:2.016em;height:auto;vertical-align:-0.221em"> 为正且曲线沿 <img class="inline-scan" src="../notation/p0186/m008.png" alt="原书行内记号" width="62" height="56" style="width:0.722em;height:auto;vertical-align:-0.180em"> 增大的方向遍历，则切线斜向上，即指向 <img class="inline-scan" src="../../scans/p0186/i021.png" alt="原书行内记号" width="41" height="58" style="width:0.478em;height:auto;vertical-align:-0.186em"> 增大（此时为“锐角”）；因此，在所述点处，曲线

[![原书图文，第 161 页](../../scans/p0186/b002.png)](../../scans/p0186/b002.png)

<img class="inline-scan" src="../../scans/p0186/i022.png" alt="原书行内记号" width="23" height="31" style="width:0.321em;height:auto;vertical-align:0.293em">角 <img class="inline-scan" src="../../scans/p0186/i023.png" alt="原书行内记号" width="36" height="33" style="width:0.502em;height:auto;vertical-align:0.014em"> 并非完全唯一确定，但可替换为 <img class="inline-scan" src="../../scans/p0186/i024.png" alt="原书行内记号" width="198" height="58" style="width:2.763em;height:auto;vertical-align:-0.126em"> <img class="inline-scan" src="../../scans/p0186/i025.png" alt="原书行内记号" width="232" height="62" style="width:3.237em;height:auto;vertical-align:-0.140em"> 等，除非如上所述指定 <img class="inline-scan" src="../../scans/p0186/i026.png" alt="原书行内记号" width="342" height="62" style="width:4.772em;height:auto;vertical-align:-0.112em">。

<a id="page-187"></a>

## 第 162 页

[原始扫描页](../../scans/p0187.png)

[![原书图文，第 162 页](../../scans/p0187/b001.png)](../../scans/p0187/b001.png)

随 <img class="inline-scan" src="../../scans/p0187/i001.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.035em"> 增大而上升；若另一 <img class="inline-scan" src="../../scans/p0187/i002.png" alt="原书行内记号" width="378" height="81" style="width:4.404em;height:auto;vertical-align:-0.221em"> 为负，则切线向下倾斜 <img class="inline-scan" src="../../scans/p0187/i003.png" alt="原书行内记号" width="72" height="79" style="width:0.839em;height:auto;vertical-align:-0.186em"> 为一个“钝角”，且曲线随 <img class="inline-scan" src="../../scans/p0187/i004.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:-0.012em"> 增大而下降（见图 <img class="inline-scan" src="../../scans/p0187/i005.png" alt="原书行内记号" width="189" height="79" style="width:2.202em;height:auto;vertical-align:-0.198em">）。分析上将在 [第 177 页](chapter-02.md#page-202)。 <img class="inline-scan" src="../../scans/p0187/i007.png" alt="原书行内记号" width="72" height="61" style="width:0.900em;height:auto;vertical-align:0.000em"> 予以证明。导数作为 <img class="inline-scan" src="../notation/p0187/m001.png" alt="原书行内记号" width="43" height="44" style="width:0.538em;height:auto;vertical-align:-0.042em"> 速度 将直觉的速度或速率概念替换为精确定义的需求，再次使我们回到了之前称为微分的同一个极限过程。

考虑一个点在直线上运动的例子，该直线为有向的 <i>y</i> 轴，点的位置由单一坐标 <img class="inline-scan" src="../notation/p0187/m003.png" alt="原书行内记号" width="63" height="59" style="width:0.734em;height:auto;vertical-align:-0.202em"> 确定。该坐标 <img class="inline-scan" src="../../scans/p0187/i011.png" alt="原书行内记号" width="42" height="56" style="width:0.489em;height:auto;vertical-align:-0.198em"> 是我们动点沿直线相对于某一固定初始点的有向距离。若已知 <img class="inline-scan" src="../../scans/p0187/i012.png" alt="原书行内记号" width="42" height="57" style="width:0.489em;height:auto;vertical-align:-0.186em"> 作为时间 <img class="inline-scan" src="../../scans/p0187/i013.png" alt="原书行内记号" width="384" height="81" style="width:4.474em;height:auto;vertical-align:-0.210em"> 的函数，则运动即被确定。如果这个函数

[![原书图文，第 162 页](../../scans/p0187/b002.png)](../../scans/p0187/b002.png)

是线性函数 <img class="inline-scan" src="../notation/p0187/expr-57c91809f1293b.png" alt="原书行内公式" width="514" height="81" style="width:5.988em;height:auto;vertical-align:-0.202em">，我们谈论匀速运动 <img class="inline-scan" src="../notation/p0187/expr-f23bc4d14934e9.png" alt="原书行内公式" width="143" height="67" style="width:1.666em;height:auto;vertical-align:-0.050em">，速度 <img class="inline-scan" src="../../scans/p0187/i014.png" alt="原书行内记号" width="53" height="53" style="width:0.617em;height:auto;vertical-align:-0.128em">，对于每一对不同的值 <img class="inline-scan" src="../notation/p0187/m004.png" alt="原书行内记号" width="26" height="52" style="width:0.303em;height:auto;vertical-align:-0.027em"> 和 <img class="inline-scan" src="../notation/p0187/m005.png" alt="原书行内记号" width="53" height="70" style="width:0.617em;height:auto;vertical-align:-0.213em">，我们可以通过将某段时间内所经过的距离除以该段时间的长度来获得速度：

[![原书图文，第 162 页](../../scans/p0187/b003.png)](../../scans/p0187/b003.png)

因此，速度是函数 <img class="inline-scan" src="../notation/p0187/expr-d1234f3662dec6.png" alt="原书行内公式" width="250" height="73" style="width:2.913em;height:auto;vertical-align:-0.121em"> 的差商，而这个差商与我们所选取的特定两时刻无关。但是，如果运动不再均匀，我们该如何理解在时刻 <img class="inline-scan" src="../../scans/p0187/i016.png" alt="原书行内记号" width="23" height="50" style="width:0.268em;height:auto;vertical-align:0.000em"> 的运动速度呢？

为回答这个问题，我们考虑差商

[![原书图文，第 162 页](../../scans/p0187/b004.png)](../../scans/p0187/b004.png)

我们将称其为在时间区间 <img class="inline-scan" src="../notation/p0187/m006.png" alt="原书行内记号" width="53" height="70" style="width:0.617em;height:auto;vertical-align:-0.238em"> 至 <img class="inline-scan" src="../notation/p0187/m007.png" alt="原书行内记号" width="46" height="53" style="width:0.536em;height:auto;vertical-align:-0.040em"> 之间的平均速度。现在，如果当 <img class="inline-scan" src="../notation/p0187/m008.png" alt="原书行内记号" width="54" height="68" style="width:0.629em;height:auto;vertical-align:-0.203em"> 趋于 <img class="inline-scan" src="../../scans/p0187/i019.png" alt="原书行内记号" width="43" height="63" style="width:0.501em;height:auto;vertical-align:-0.163em"> 时，该平均速度趋于一个确定的极限，我们就把这个极限定义为时间 <img class="inline-scan" src="../../scans/p0187/i020.png" alt="原书行内记号" width="43" height="52" style="width:0.501em;height:auto;vertical-align:-0.012em"> 时的速度。换句话说：速度，即距离对时间的瞬时变化率，在时间 <img class="inline-scan" src="../../scans/p0187/i022.png" alt="原书行内记号" width="129" height="69" style="width:1.582em;height:auto;vertical-align:-0.172em"> 时，就是导数。

[![原书图文，第 162 页](../../scans/p0187/b005.png)](../../scans/p0187/b005.png)

牛顿强调将 <img class="inline-scan" src="../notation/p0187/m009.png" alt="原书行内记号" width="398" height="85" style="width:4.637em;height:auto;vertical-align:-0.261em"> 解释为速度，并写下 <img class="inline-scan" src="../notation/p0187/expr-fc69a411e54911.png" alt="原书行内公式" width="315" height="97" style="width:3.670em;height:auto;vertical-align:-0.284em"> 而非 <img class="inline-scan" src="../notation/p0187/expr-874c0b45c1319f.png" alt="原书行内公式" width="261" height="84" style="width:3.041em;height:auto;vertical-align:-0.215em">，这是一种我们将偶尔使用的记号。同样，函数的可微性是速度概念具有意义的必要假设。

[![原书图文，第 162 页](../../scans/p0187/b006.png)](../../scans/p0187/b006.png)

<img class="inline-scan" src="../../scans/p0187/i023.png" alt="原书行内记号" width="22" height="30" style="width:0.300em;height:auto;vertical-align:0.286em"> 他称之为“流数”。

[![原书图文，第 162 页](../../scans/p0187/b007.png)](../../scans/p0187/b007.png)

<a id="page-188"></a>

## 第 163 页

[原始扫描页](../../scans/p0188.png)

一个简单的例子是自由落体运动。我们从实验确立的定律出发，即物体在时间<img class="inline-scan" src="../notation/p0188/m001.png" alt="原书行内记号" width="25" height="52" style="width:0.291em;height:auto;vertical-align:-0.039em">由一个从静止开始自由下落的物体<img class="inline-scan" src="../notation/p0188/m002.png" alt="原书行内记号" width="191" height="62" style="width:2.225em;height:auto;vertical-align:-0.027em">与……成正比<img class="inline-scan" src="../notation/p0188/m003.png" alt="原书行内记号" width="53" height="63" style="width:0.617em;height:auto;vertical-align:-0.027em">因此，它由如下形式的函数表示：

[![原书图文，第 163 页](../../scans/p0188/b001.png)](../../scans/p0188/b001.png)

带常数 <img class="inline-scan" src="../notation/p0188/expr-52acdedd443c13.png" alt="原书行内公式" width="60" height="44" style="width:0.699em;height:auto;vertical-align:-0.051em">，如同 [第 159 页](chapter-02.md#page-184)， 所述，此时速度由表达式 <img class="inline-scan" src="../../scans/p0188/i005.png" alt="原书行内记号" width="423" height="81" style="width:5.233em;height:auto;vertical-align:-0.223em"> 给出，即：下落物体 <img class="inline-scan" src="../../scans/p0188/i006.png" alt="原书行内记号" width="41" height="41" style="width:0.507em;height:auto;vertical-align:-0.012em"> 的速度随时间成比例增加。

<img class="inline-scan" src="../notation/p0188/m004.png" alt="原书行内记号" width="59" height="43" style="width:0.694em;height:auto;vertical-align:-0.064em"> 导数的实例 我们现在通过若干典型例子来说明求导的技术。

线性函数 对于常数 <img class="inline-scan" src="../notation/p0188/m007.png" alt="原书行内记号" width="43" height="48" style="width:0.501em;height:auto;vertical-align:-0.016em"> 的函数 <img class="inline-scan" src="../notation/p0188/m006.png" alt="原书行内记号" width="466" height="83" style="width:5.429em;height:auto;vertical-align:-0.226em">，我们看到对于所有的 <img class="inline-scan" src="../notation/p0188/m008.png" alt="原书行内记号" width="63" height="57" style="width:0.734em;height:auto;vertical-align:-0.168em"> <img class="inline-scan" src="../notation/p0188/expr-17091ebe929bf7.png" alt="原书行内公式" width="1091" height="83" style="width:12.711em;height:auto;vertical-align:-0.238em">，使得 <a class="formula-context" data-focus="0.58573,0.40785,0.98766,0.80553" href="../../scans/p0188/b002.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书图文，第 163 页](../../scans/p0188/b002.png)](../../scans/p0188/b002.png)

也就是说，<img class="inline-scan" src="../../scans/p0188/i009.png" alt="原书行内记号" width="40" height="42" style="width:0.495em;height:auto;vertical-align:-0.025em"> 常函数的导数为零。

对于线性函数 <a class="formula-context" data-focus="0.40615,0.00000,0.75927,0.30455" href="../../scans/p0188/b003.png" aria-label="在原书图中定位此式">见原式</a>，我们求得

[![原书图文，第 163 页](../../scans/p0188/b003.png)](../../scans/p0188/b003.png)

<img class="inline-scan" src="../../scans/p0188/i010.png" alt="原书行内记号" width="48" height="42" style="width:0.594em;height:auto;vertical-align:-0.025em"> 线性函数的导数是常数。

[![原书图文，第 163 页](../../scans/p0188/b004.png)](../../scans/p0188/b004.png)

接下来，我们对幂函数求导。

[![原书图文，第 163 页](../../scans/p0188/b005.png)](../../scans/p0188/b005.png)

首先假设 <img class="inline-scan" src="../../scans/p0188/i011.png" alt="原书行内记号" width="40" height="38" style="width:0.466em;height:auto;vertical-align:0.000em"> 为正整数。在 <img class="inline-scan" src="../../scans/p0188/i012.png" alt="原书行内记号" width="255" height="73" style="width:2.971em;height:auto;vertical-align:-0.210em"> 的条件下，我们有

[![原书图文，第 163 页](../../scans/p0188/b006.png)](../../scans/p0188/b006.png)

在此，我们直接进行除法或使用等比数列求和公式。这一简单的代数变换是过渡到极限的关键；因为方程右端的最后一项是 <img class="inline-scan" src="../notation/p0188/m009.png" alt="原书行内记号" width="89" height="59" style="width:1.037em;height:auto;vertical-align:-0.179em"> 的连续函数，特别是对于 <img class="inline-scan" src="../notation/p0188/m010.png" alt="原书行内记号" width="256" height="61" style="width:2.983em;height:auto;vertical-align:-0.167em">。

[![原书图文，第 163 页](../../scans/p0188/b007.png)](../../scans/p0188/b007.png)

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

[![原书图文，第 164 页](../../scans/p0189/b004.png)](../../scans/p0189/b004.png)

任何有理数。我们假设 <img class="inline-scan" src="../notation/p0189/expr-39d383714d4560.png" alt="原书行内公式" width="295" height="89" style="width:3.437em;height:auto;vertical-align:-0.295em">，其中 <img class="inline-scan" src="../notation/p0189/expr-ab40bafc13bdd4.png" alt="原书行内公式" width="54" height="66" style="width:0.629em;height:auto;vertical-align:-0.272em"> 和 <img class="inline-scan" src="../notation/p0189/expr-34df73333779a6.png" alt="原书行内公式" width="42" height="66" style="width:0.489em;height:auto;vertical-align:-0.272em"> 均为整数，且均为正数。（如果其中有一个是负数，则证明中无需做本质性的修改；因为 <img class="inline-scan" src="../notation/p0189/m004.png" alt="原书行内记号" width="213" height="63" style="width:2.482em;height:auto;vertical-align:-0.028em">，结果已知，由于 <img class="inline-scan" src="../../scans/p0189/i013.png" alt="原书行内记号" width="69" height="52" style="width:0.804em;height:auto;vertical-align:0.023em"> 此时为常数。）我们现在有

[![原书图文，第 164 页](../../scans/p0189/b005.png)](../../scans/p0189/b005.png)

如果我们现在代入 <a class="formula-context" data-focus="0.21452,0.42079,0.32712,0.57248" href="../../scans/p0189/b005.png" aria-label="在原书图中定位此式">见原式</a> 和 <a class="formula-context" data-focus="0.39990,0.42079,0.53205,0.57248" href="../../scans/p0189/b005.png" aria-label="在原书图中定位此式">见原式</a>，则得到：在此最后变换之后，我们可以立即进行极限过渡 <img class="inline-scan" src="../../scans/p0189/i014.png" alt="原书行内记号" width="234" height="57" style="width:2.726em;height:auto;vertical-align:-0.198em">（或者说，<img class="inline-scan" src="../notation/p0189/m005.png" alt="原书行内记号" width="280" height="82" style="width:3.262em;height:auto;vertical-align:-0.203em">），从而得到极限值的表达式

[![原书图文，第 164 页](../../scans/p0189/b006.png)](../../scans/p0189/b006.png)

或者最后，这在形式上与前述结果相同。我们留给读者自行证明：同样的微分公式对负有理指数也成立。

<a id="page-190"></a>

## 第 165 页

[原始扫描页](../../scans/p0190.png)

我们将回到 <img class="inline-scan" src="../../scans/p0190/i001.png" alt="原书行内记号" width="280" height="86" style="width:3.360em;height:auto;vertical-align:-0.264em"> 幂的求导，并证明前述公式对任意

[![原书图文，第 165 页](../../scans/p0190/b001.png)](../../scans/p0190/b001.png)

三角函数作为最后一个例子，我们考虑对三角函数 <img class="inline-scan" src="../notation/p0190/m001.png" alt="原书行内记号" width="162" height="64" style="width:1.944em;height:auto;vertical-align:0.020em"> 和 <img class="inline-scan" src="../notation/p0190/m002.png" alt="原书行内记号" width="195" height="45" style="width:2.340em;height:auto;vertical-align:0.008em"> 求导。我们利用基本的三角加法公式来变换差商。

[![原书图文，第 165 页](../../scans/p0190/b002.png)](../../scans/p0190/b002.png)

回顾第 <img class="inline-scan" src="../../scans/p0190/i003.png" alt="原书行内记号" width="516" height="84" style="width:6.192em;height:auto;vertical-align:-0.276em"> 节中的关系

[![原书图文，第 165 页](../../scans/p0190/b003.png)](../../scans/p0190/b003.png)

我们立即得到

[![原书图文，第 165 页](../../scans/p0190/b004.png)](../../scans/p0190/b004.png)

函数<img class="inline-scan" src="../notation/p0190/m003.png" alt="原书行内记号" width="345" height="60" style="width:4.140em;height:auto;vertical-align:-0.209em">可以完全相同地进行求导。从……开始，取极限为<img class="inline-scan" src="../../scans/p0190/i004.png" alt="原书行内记号" width="226" height="75" style="width:2.712em;height:auto;vertical-align:-0.168em">我们得到导数！

[![原书图文，第 165 页](../../scans/p0190/b005.png)](../../scans/p0190/b005.png)

<img class="inline-scan" src="../../scans/p0190/i005.png" alt="原书行内记号" width="62" height="61" style="width:0.807em;height:auto;vertical-align:-0.026em"> 微分的一些基本法则

[![原书图文，第 165 页](../../scans/p0190/b006.png)](../../scans/p0190/b006.png)

正如积分的情形一样，存在一些基本的求导法则，它们直接源于定义，足以对许多函数求导。

[![原书图文，第 165 页](../../scans/p0190/b007.png)](../../scans/p0190/b007.png)

1.如果 <img class="inline-scan" src="../notation/p0190/expr-6c5a3a8dafdb55.png" alt="原书行内公式" width="689" height="88" style="width:8.019em;height:auto;vertical-align:-0.249em"> 成立，则 <img class="inline-scan" src="../notation/p0190/expr-afcdd025457632.png" alt="原书行内公式" width="755" height="90" style="width:8.788em;height:auto;vertical-align:-0.238em"> <img class="inline-scan" src="../notation/p0190/m004.png" alt="原书行内记号" width="61" height="64" style="width:0.732em;height:auto;vertical-align:-0.065em"> 成立。如果 <img class="inline-scan" src="../notation/p0190/m005.png" alt="原书行内记号" width="443" height="85" style="width:5.316em;height:auto;vertical-align:-0.269em">（其中 <img class="inline-scan" src="../notation/p0190/m006.png" alt="原书行内记号" width="37" height="43" style="width:0.444em;height:auto;vertical-align:-0.029em"> 为常数），则 <img class="inline-scan" src="../notation/p0190/m007.png" alt="原书行内记号" width="507" height="87" style="width:6.084em;height:auto;vertical-align:-0.221em"> <img class="inline-scan" src="../notation/p0190/m008.png" alt="原书行内记号" width="22" height="32" style="width:0.307em;height:auto;vertical-align:0.247em">。如果将 <img class="inline-scan" src="../notation/p0190/m009.png" alt="原书行内记号" width="38" height="34" style="width:0.530em;height:auto;vertical-align:-0.019em"> 解释为角度，那么这些关于 <img class="inline-scan" src="../notation/p0190/m010.png" alt="原书行内记号" width="146" height="56" style="width:2.037em;height:auto;vertical-align:-0.074em"> 和 <img class="inline-scan" src="../notation/p0190/m011.png" alt="原书行内记号" width="156" height="40" style="width:2.177em;height:auto;vertical-align:-0.060em"> 导数的简单公式当然预设了角度 <img class="inline-scan" src="../../scans/p0190/i008.png" alt="原书行内记号" width="37" height="34" style="width:0.516em;height:auto;vertical-align:0.056em"> 是以弧度计量的。

<a id="page-191"></a>

## 第 166 页

[原始扫描页](../../scans/p0191.png)

有

[![原书图文，第 166 页](../../scans/p0191/b001.png)](../../scans/p0191/b001.png)

并且，我们的陈述直接由取极限得到。

因此，例如，函数 <img class="inline-scan" src="../../scans/p0191/i001.png" alt="原书行内记号" width="500" height="83" style="width:5.825em;height:auto;vertical-align:-0.233em"> <img class="inline-scan" src="../notation/p0191/expr-768abeb8a9865c.png" alt="原书行内公式" width="250" height="72" style="width:2.913em;height:auto;vertical-align:-0.120em">（其中 <img class="inline-scan" src="../notation/p0191/expr-415390ee271136.png" alt="原书行内公式" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.027em"> 和 <img class="inline-scan" src="../notation/p0191/expr-e39fda97d5d1a0.png" alt="原书行内公式" width="41" height="64" style="width:0.478em;height:auto;vertical-align:-0.027em"> 为常数）的导数由方程给出

[![原书图文，第 166 页](../../scans/p0191/b002.png)](../../scans/p0191/b002.png)

借助这些规则以及幂函数的导数公式，我们可以立即对任意多项式 <a class="formula-context" data-focus="0.82506,0.00000,0.98506,0.21820" href="../../scans/p0191/b003.png" aria-label="在原书图中定位此式">见原式</a> <a class="formula-context" data-focus="0.01048,0.20708,0.13337,0.43246" href="../../scans/p0191/b003.png" aria-label="在原书图中定位此式">见原式</a> ... <img class="inline-scan" src="../notation/p0191/expr-b05dd6fd3dbee2.png" alt="原书行内公式" width="172" height="73" style="width:2.004em;height:auto;vertical-align:-0.238em"> 求导，并找出

[![原书图文，第 166 页](../../scans/p0191/b003.png)](../../scans/p0191/b003.png)

<img class="inline-scan" src="../../scans/p0191/i002.png" alt="原书行内记号" width="55" height="41" style="width:0.688em;height:auto;vertical-align:-0.038em"> 可微性与连续性 <img class="inline-scan" src="../notation/p0191/m001.png" alt="原书行内记号" width="86" height="79" style="width:1.075em;height:auto;vertical-align:-0.230em"> 函数 了解可微性比连续性更强的条件是有用的

[![原书图文，第 166 页](../../scans/p0191/b004.png)](../../scans/p0191/b004.png)

<img class="inline-scan" src="../../scans/p0191/i004.png" alt="原书行内记号" width="428" height="78" style="width:5.350em;height:auto;vertical-align:-0.225em"> 是可微的，那么它自动是连续的。

[![原书图文，第 166 页](../../scans/p0191/b005.png)](../../scans/p0191/b005.png)

如果差商 <img class="inline-scan" src="../notation/p0191/expr-5fee78c3059f68.png" alt="原书行内公式" width="696" height="89" style="width:8.109em;height:auto;vertical-align:-0.273em"> 当 <img class="inline-scan" src="../../scans/p0191/i005.png" alt="原书行内记号" width="40" height="63" style="width:0.466em;height:auto;vertical-align:-0.023em"> 趋于零时趋于确定的极限，则分数的分子，即 <img class="inline-scan" src="../notation/p0191/m002.png" alt="原书行内记号" width="823" height="83" style="width:9.588em;height:auto;vertical-align:-0.237em"> 随 <img class="inline-scan" src="../notation/p0191/m003.png" alt="原书行内记号" width="72" height="77" style="width:0.839em;height:auto;vertical-align:-0.167em"> 趋于零而趋于零；这仅表达了函数 <img class="inline-scan" src="../../scans/p0191/i009.png" alt="原书行内记号" width="450" height="80" style="width:5.243em;height:auto;vertical-align:-0.210em"> 在点 <img class="inline-scan" src="../../scans/p0191/i010.png" alt="原书行内记号" width="59" height="42" style="width:0.687em;height:auto;vertical-align:-0.023em"> 处的连续性。因此，对于那些可证明可导的函数（即我们将遇到的大多数函数），无需再分别进行繁琐的连续性证明。

<img class="inline-scan" src="../notation/p0191/m005.png" alt="原书行内记号" width="658" height="62" style="width:8.225em;height:auto;vertical-align:-0.043em"> 的间断点然而，其逆命题为假；并非每一个连续函数在每一点都可导。最简单的反例是函数 <img class="inline-scan" src="../notation/p0191/m006.png" alt="原书行内记号" width="388" height="88" style="width:4.520em;height:auto;vertical-align:-0.296em">，即当 <img class="inline-scan" src="../notation/p0191/m008.png" alt="原书行内记号" width="209" height="78" style="width:2.435em;height:auto;vertical-align:-0.180em"> 时为 <img class="inline-scan" src="../notation/p0191/m007.png" alt="原书行内记号" width="406" height="87" style="width:4.730em;height:auto;vertical-align:-0.284em">，当 <img class="inline-scan" src="../notation/p0191/m010.png" alt="原书行内记号" width="237" height="77" style="width:2.761em;height:auto;vertical-align:-0.180em"> 时为 <img class="inline-scan" src="../notation/p0191/m009.png" alt="原书行内记号" width="314" height="88" style="width:3.658em;height:auto;vertical-align:-0.261em">；其图形如图 <img class="inline-scan" src="../notation/p0191/m011.png" alt="原书行内记号" width="164" height="64" style="width:1.911em;height:auto;vertical-align:-0.016em"> 所示。在点 <img class="inline-scan" src="../notation/p0191/m012.png" alt="原书行内记号" width="211" height="94" style="width:2.458em;height:auto;vertical-align:-0.343em"> 处，该函数连续，但不可导。<img class="inline-scan" src="../notation/p0191/m013.png" alt="原书行内记号" width="703" height="88" style="width:8.190em;height:auto;vertical-align:-0.296em"> 的极限等于 <img class="inline-scan" src="../notation/p0191/m014.png" alt="原书行内记号" width="25" height="61" style="width:0.291em;height:auto;vertical-align:-0.016em">，当 <img class="inline-scan" src="../notation/p0191/m015.png" alt="原书行内记号" width="41" height="63" style="width:0.478em;height:auto;vertical-align:-0.005em"> 从正方向趋于零时。因此，

[![原书图文，第 166 页](../../scans/p0191/b006.png)](../../scans/p0191/b006.png)

<a id="page-192"></a>

## 第 167 页

[原始扫描页](../../scans/p0192.png)

值，且当 <img class="inline-scan" src="../notation/p0192/m002.png" alt="原书行内记号" width="43" height="63" style="width:0.516em;height:auto;vertical-align:-0.004em"> 从负值趋于零时等于 <img class="inline-scan" src="../notation/p0192/m001.png" alt="原书行内记号" width="104" height="62" style="width:1.248em;height:auto;vertical-align:-0.004em">；若不对 <img class="inline-scan" src="../../scans/p0192/i002.png" alt="原书行内记号" width="60" height="75" style="width:0.720em;height:auto;vertical-align:-0.144em"> 的符号加以限制，则极限不存在。我们说，该函数在该点具有不同的前向导数与后向导数。

[![原书图文，第 167 页](../../scans/p0192/b001.png)](../../scans/p0192/b001.png)

<img class="inline-scan" src="../notation/p0192/expr-2e38e186b4e883.png" alt="原书行内公式" width="230" height="76" style="width:2.760em;height:auto;vertical-align:-0.148em"> 所谓前向导数与后向导数，分别指 <img class="inline-scan" src="../notation/p0192/expr-9a42d471f4c680.png" alt="原书行内公式" width="692" height="88" style="width:8.304em;height:auto;vertical-align:-0.292em"> 在 <img class="inline-scan" src="../notation/p0192/expr-43d3590a409390.png" alt="原书行内公式" width="43" height="67" style="width:0.516em;height:auto;vertical-align:-0.064em"> 仅取正值趋于零时与仅取负值趋于零时的极限值。

[![原书图文，第 167 页](../../scans/p0192/b002.png)](../../scans/p0192/b002.png)

定义在区间内关于某一点的函数的可微性，如图 <a class="formula-context" data-focus="0.44269,0.92963,0.63774,0.99126" href="../../scans/p0192/b002.png" aria-label="在原书图中定位此式">见原式</a> 所示，不仅要求前向导数和后向导数存在，而且要求它们相等。几何上，这两个导数不相等意味着曲线有一个角。可微性以精确的方式表达了人们直觉上所称的函数图像的光滑性。

无穷间断点

[![原书图文，第 167 页](../../scans/p0192/b003.png)](../../scans/p0192/b003.png)

作为连续函数不可微的进一步例子，我们考虑导数变为无穷的点，即那些既不存在前向导数也不存在后向导数的点。

[![原书图文，第 167 页](../../scans/p0192/b004.png)](../../scans/p0192/b004.png)

后向导数，差商 <img class="inline-scan" src="../notation/p0192/expr-3ea986ee047024.png" alt="原书行内公式" width="691" height="90" style="width:8.292em;height:auto;vertical-align:-0.292em"> 随着 <img class="inline-scan" src="../../scans/p0192/i003.png" alt="原书行内记号" width="227" height="63" style="width:2.724em;height:auto;vertical-align:0.000em"> 趋于无穷大。例如，函数 <img class="inline-scan" src="../../scans/p0192/i004.png" alt="原书行内记号" width="772" height="99" style="width:9.264em;height:auto;vertical-align:-0.192em"> 对所有 <img class="inline-scan" src="../../scans/p0192/i005.png" alt="原书行内记号" width="60" height="44" style="width:0.720em;height:auto;vertical-align:-0.024em"> 的值均有定义且连续。对于 <img class="inline-scan" src="../../scans/p0192/i006.png" alt="原书行内记号" width="41" height="50" style="width:0.492em;height:auto;vertical-align:-0.108em"> 的所有非零值，其导数由公式 <img class="inline-scan" src="../../scans/p0192/i007.png" alt="原书行内记号" width="261" height="85" style="width:3.132em;height:auto;vertical-align:-0.276em"> 给出。

[![原书图文，第 167 页](../../scans/p0192/b005.png)](../../scans/p0192/b005.png)

<img class="inline-scan" src="../notation/p0192/expr-6daceca553fb2e.png" alt="原书行内公式" width="390" height="89" style="width:4.680em;height:auto;vertical-align:-0.197em">在点<img class="inline-scan" src="../notation/p0192/expr-5d065c454bf387.png" alt="原书行内公式" width="209" height="63" style="width:2.508em;height:auto;vertical-align:-0.017em">有<a class="formula-context" data-focus="0.67512,0.03755,0.97508,1.00000" href="../../scans/p0192/b005.png" aria-label="在原书图中定位此式">见原式</a><img class="inline-scan" src="../../scans/p0192/i008.png" alt="原书行内记号" width="448" height="90" style="width:5.376em;height:auto;vertical-align:-0.216em">我们看到，当即有<img class="inline-scan" src="../../scans/p0192/i009.png" alt="原书行内记号" width="207" height="63" style="width:2.484em;height:auto;vertical-align:0.012em">该表达式没有极限值，相反，趋于无穷大。这种状态

[![原书图文，第 167 页](../../scans/p0192/b006.png)](../../scans/p0192/b006.png)

事情通常简要地描述为：该函数在问题所指的那一点具有无穷导数，或导数为无穷；然而，正如我们应当记住的，这仅仅意味着当 <img class="inline-scan" src="../../scans/p0192/i010.png" alt="原书行内记号" width="40" height="63" style="width:0.480em;height:auto;vertical-align:0.012em"> 趋于零时，差商趋于无穷大，且

<a id="page-193"></a>

## 第 168 页

[原始扫描页](../../scans/p0193.png)

[![原书图文，第 168 页](../../scans/p0193/b001.png)](../../scans/p0193/b001.png)

图 2.25。

在我们所定义的意义下，导数确实不存在。无穷大导数的几何意义是：曲线的切线是垂直的 <img class="inline-scan" src="../notation/p0193/m001.png" alt="原书行内记号" width="111" height="82" style="width:1.293em;height:auto;vertical-align:-0.214em"> 图 <img class="inline-scan" src="../notation/p0193/m002.png" alt="原书行内记号" width="191" height="80" style="width:2.225em;height:auto;vertical-align:-0.214em">。定义于 <img class="inline-scan" src="../notation/p0193/m003.png" alt="原书行内记号" width="232" height="76" style="width:2.703em;height:auto;vertical-align:-0.190em"> 且连续的函数 <img class="inline-scan" src="../../scans/p0193/i002.png" alt="原书行内记号" width="557" height="105" style="width:6.489em;height:auto;vertical-align:-0.198em"> 在点 <img class="inline-scan" src="../notation/p0193/m004.png" alt="原书行内记号" width="228" height="63" style="width:2.656em;height:auto;vertical-align:-0.050em"> 处也不可微。由于 <img class="inline-scan" src="../notation/p0193/m005.png" alt="原书行内记号" width="44" height="59" style="width:0.513em;height:auto;vertical-align:-0.213em"> 对 <img class="inline-scan" src="../../scans/p0193/i007.png" alt="原书行内记号" width="61" height="54" style="width:0.711em;height:auto;vertical-align:-0.163em"> 的负值无定义，我们在此考虑右导数。

[![原书图文，第 168 页](../../scans/p0193/b002.png)](../../scans/p0193/b002.png)

仅。方程 <img class="inline-scan" src="../notation/p0193/expr-cc80550212c207.png" alt="原书行内公式" width="835" height="113" style="width:9.728em;height:auto;vertical-align:-0.261em"> 表明该导数为无穷大；曲线在原点与 <i>y</i> 轴相切（图 <img class="inline-scan" src="../../scans/p0193/i009.png" alt="原书行内记号" width="190" height="79" style="width:2.214em;height:auto;vertical-align:-0.198em">）。最后，在函数 <img class="inline-scan" src="../notation/p0193/m006.png" alt="原书行内记号" width="543" height="103" style="width:6.326em;height:auto;vertical-align:-0.226em"> 中，点 <img class="inline-scan" src="../notation/p0193/m007.png" alt="原书行内记号" width="209" height="63" style="width:2.435em;height:auto;vertical-align:-0.040em"> 处的右导数为正无穷，而左导数为负无穷，这由下式可知：

[![原书图文，第 168 页](../../scans/p0193/b003.png)](../../scans/p0193/b003.png)

事实上，连续曲线 <img class="inline-scan" src="../notation/p0193/m008.png" alt="原书行内记号" width="286" height="88" style="width:3.332em;height:auto;vertical-align:-0.214em">，即所谓的半立方抛物线或尼尔抛物线，在原点有一个尖点，尖点处的切线垂直于 x 轴（见图 2.27）。

图 2.26

<a id="page-194"></a>

## 第 169 页

[原始扫描页](../../scans/p0194.png)

[![原书图文，第 169 页](../../scans/p0194/b001.png)](../../scans/p0194/b001.png)

图 2.27。

<img class="inline-scan" src="../../scans/p0194/i001.png" alt="原书行内记号" width="63" height="78" style="width:0.771em;height:auto;vertical-align:-0.208em"> 高阶导数及其意义 函数 <img class="inline-scan" src="../../scans/p0194/i002.png" alt="原书行内记号" width="172" height="82" style="width:2.004em;height:auto;vertical-align:-0.221em"> 的导数的图像称为函数 <img class="inline-scan" src="../../scans/p0194/i003.png" alt="原书行内记号" width="168" height="80" style="width:1.957em;height:auto;vertical-align:-0.198em"> 图像的导曲线。例如，抛物线 <img class="inline-scan" src="../notation/p0194/m001.png" alt="原书行内记号" width="237" height="78" style="width:2.761em;height:auto;vertical-align:-0.191em"> 的导曲线是一条直线，由函数 <img class="inline-scan" src="../../scans/p0194/i005.png" alt="原书行内记号" width="268" height="76" style="width:3.122em;height:auto;vertical-align:-0.186em"> 表示。正弦曲线 <img class="inline-scan" src="../notation/p0194/m002.png" alt="原书行内记号" width="332" height="80" style="width:3.868em;height:auto;vertical-align:-0.214em"> 的导曲线是余弦曲线 <img class="inline-scan" src="../notation/p0194/m003.png" alt="原书行内记号" width="136" height="60" style="width:1.584em;height:auto;vertical-align:-0.226em"> <img class="inline-scan" src="../../scans/p0194/i009.png" alt="原书行内记号" width="206" height="55" style="width:2.400em;height:auto;vertical-align:-0.151em">；类似地，曲线 <img class="inline-scan" src="../../scans/p0194/i010.png" alt="原书行内记号" width="344" height="58" style="width:4.008em;height:auto;vertical-align:-0.186em"> 的导曲线是曲线 <img class="inline-scan" src="../../scans/p0194/i011.png" alt="原书行内记号" width="444" height="76" style="width:5.173em;height:auto;vertical-align:-0.175em">。后两者曲线可通过沿 <i>x</i> 轴平移而相互获得，如图 <img class="inline-scan" src="../../scans/p0194/i013.png" alt="原书行内记号" width="193" height="77" style="width:2.249em;height:auto;vertical-align:-0.210em"> 所示。形成导函数的导函数曲线是非常自然的，即形成函数 <img class="inline-scan" src="../notation/p0194/m004.png" alt="原书行内记号" width="464" height="86" style="width:5.406em;height:auto;vertical-align:-0.248em"> 的导数。该导数

[![原书图文，第 169 页](../../scans/p0194/b002.png)](../../scans/p0194/b002.png)

只要它存在，就称为函数 <img class="inline-scan" src="../../scans/p0194/i015.png" alt="原书行内记号" width="180" height="80" style="width:2.097em;height:auto;vertical-align:-0.198em"> 的二阶导数，我们将用 <img class="inline-scan" src="../../scans/p0194/i016.png" alt="原书行内记号" width="201" height="83" style="width:2.342em;height:auto;vertical-align:-0.210em"> 来表示它。同样地，我们可以尝试对 <img class="inline-scan" src="../notation/p0194/m005.png" alt="原书行内记号" width="182" height="84" style="width:2.120em;height:auto;vertical-align:-0.202em"> 求导，即所谓的三阶导数 <img class="inline-scan" src="../../scans/p0194/i018.png" alt="原书行内记号" width="250" height="81" style="width:2.913em;height:auto;vertical-align:-0.221em">，然后我们用 <img class="inline-scan" src="../../scans/p0194/i019.png" alt="原书行内记号" width="210" height="81" style="width:2.447em;height:auto;vertical-align:-0.233em"> 来表示它。对于我们所关心的大多数函数，没有什么阻碍我们重复求导过程任意多次，从而定义了一个 <img class="inline-scan" src="../notation/p0194/m006.png" alt="原书行内记号" width="116" height="64" style="width:1.351em;height:auto;vertical-align:-0.040em"> 阶导数 <img class="inline-scan" src="../notation/p0194/m007.png" alt="原书行内记号" width="293" height="81" style="width:3.414em;height:auto;vertical-align:-0.214em">。偶尔，为了方便，人们会称函数 <img class="inline-scan" src="../notation/p0194/m008.png" alt="原书行内记号" width="462" height="83" style="width:5.383em;height:auto;vertical-align:-0.238em"> 为其自身的 <img class="inline-scan" src="../notation/p0194/m009.png" alt="原书行内记号" width="115" height="64" style="width:1.340em;height:auto;vertical-align:-0.051em"> 导数。

如果自变量被解释为时间 <img class="inline-scan" src="../../scans/p0194/i023.png" alt="原书行内记号" width="24" height="50" style="width:0.280em;height:auto;vertical-align:-0.012em">，而点的运动如前所述由 <img class="inline-scan" src="../../scans/p0194/i024.png" alt="原书行内记号" width="459" height="80" style="width:5.348em;height:auto;vertical-align:-0.186em"> 表示，那么二阶导数的物理意义是速度 <img class="inline-scan" src="../../scans/p0194/i025.png" alt="原书行内记号" width="162" height="81" style="width:1.887em;height:auto;vertical-align:-0.198em"> 随时间的变化率，或者说，通常称为加速度。在自由落体运动的例子中，所经过的距离为

[![原书图文，第 169 页](../../scans/p0194/b003.png)](../../scans/p0194/b003.png)

时间 <img class="inline-scan" src="../notation/p0194/expr-61d09c234835a7.png" alt="原书行内公式" width="26" height="51" style="width:0.303em;height:auto;vertical-align:-0.005em"> 由函数 <img class="inline-scan" src="../notation/p0194/expr-8d8a2c4b95443b.png" alt="原书行内公式" width="531" height="82" style="width:6.186em;height:auto;vertical-align:-0.191em"> 给出。我们 <img class="inline-scan" src="../notation/p0194/expr-116466afc94777.png" alt="原书行内公式" width="615" height="83" style="width:7.165em;height:auto;vertical-align:-0.191em"> 以求得时间 <img class="inline-scan" src="../../scans/p0194/i026.png" alt="原书行内记号" width="41" height="52" style="width:0.478em;height:auto;vertical-align:-0.023em"> 处的速度。加速度因此为常数。

[![原书图文，第 169 页](../../scans/p0194/b004.png)](../../scans/p0194/b004.png)

<img class="inline-scan" src="../../scans/p0194/i027.png" alt="原书行内记号" width="21" height="31" style="width:0.295em;height:auto;vertical-align:0.309em"> 第二、第三、<img class="inline-scan" src="../notation/p0194/m010.png" alt="原书行内记号" width="90" height="16" style="width:1.266em;height:auto;vertical-align:-0.033em">、<img class="inline-scan" src="../notation/p0194/m011.png" alt="原书行内记号" width="100" height="54" style="width:1.407em;height:auto;vertical-align:-0.033em"> 阶微分系数也常用作，或 <img class="inline-scan" src="../notation/p0194/m012.png" alt="原书行内记号" width="234" height="75" style="width:3.292em;height:auto;vertical-align:-0.286em">、

[![原书图文，第 169 页](../../scans/p0194/b005.png)](../../scans/p0194/b005.png)

<a id="page-195"></a>

## 第 170 页

[原始扫描页](../../scans/p0195.png)

值 <img class="inline-scan" src="../notation/p0195/m001.png" alt="原书行内记号" width="378" height="83" style="width:4.404em;height:auto;vertical-align:-0.237em">（通常与重力常数 <img class="inline-scan" src="../notation/p0195/m002.png" alt="原书行内记号" width="96" height="86" style="width:1.118em;height:auto;vertical-align:-0.295em"> 等同），稍后 <img class="inline-scan" src="../notation/p0195/m003.png" alt="原书行内记号" width="296" height="87" style="width:3.449em;height:auto;vertical-align:-0.295em"> 我们将详细讨论二阶导数的几何解释。然而，此处我们仅注意到

[![原书图文，第 170 页](../../scans/p0195/b001.png)](../../scans/p0195/b001.png)

以下事实：在<img class="inline-scan" src="../notation/p0195/m004.png" alt="原书行内记号" width="185" height="88" style="width:2.155em;height:auto;vertical-align:-0.283em">为正的点处，<img class="inline-scan" src="../notation/p0195/m005.png" alt="原书行内记号" width="176" height="89" style="width:2.050em;height:auto;vertical-align:-0.295em">增加。图 2.28。正弦和余弦的导曲线。

当 <img class="inline-scan" src="../notation/p0195/m006.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.005em"> 增加时；如果此处 <img class="inline-scan" src="../../scans/p0195/i008.png" alt="原书行内记号" width="174" height="87" style="width:2.027em;height:auto;vertical-align:-0.280em"> 为正，则曲线随 <img class="inline-scan" src="../notation/p0195/m007.png" alt="原书行内记号" width="61" height="44" style="width:0.711em;height:auto;vertical-align:-0.051em"> 的增加而变得更陡。另一方面，若 <img class="inline-scan" src="../../scans/p0195/i010.png" alt="原书行内记号" width="186" height="87" style="width:2.167em;height:auto;vertical-align:-0.291em"> 为负，则 <img class="inline-scan" src="../../scans/p0195/i011.png" alt="原书行内记号" width="179" height="88" style="width:2.085em;height:auto;vertical-align:-0.291em"> 随 <img class="inline-scan" src="../notation/p0195/m008.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:-0.016em"> 的增加而减小；若 <img class="inline-scan" src="../notation/p0195/m009.png" alt="原书行内记号" width="176" height="88" style="width:2.050em;height:auto;vertical-align:-0.296em"> 为正，则曲线随 <img class="inline-scan" src="../notation/p0195/m010.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:0.019em"> 的增加而变得不那么陡峭。

[![原书图文，第 170 页](../../scans/p0195/b002.png)](../../scans/p0195/b002.png)

最后，我们观察到高阶导数可用于定义一个函数。因此，人们可以通过一个所谓微分方程来刻画三角函数，该方程涉及该函数本身。

[![原书图文，第 170 页](../../scans/p0195/b003.png)](../../scans/p0195/b003.png)

其二阶导数。由公式 <img class="inline-scan" src="../notation/p0195/m011.png" alt="原书行内记号" width="812" height="85" style="width:9.460em;height:auto;vertical-align:-0.215em"> <img class="inline-scan" src="../../scans/p0195/i012.png" alt="原书行内记号" width="690" height="85" style="width:8.039em;height:auto;vertical-align:-0.210em"> 再次求导，我们立即得到：

[![原书图文，第 170 页](../../scans/p0195/b004.png)](../../scans/p0195/b004.png)

<a id="page-196"></a>

## 第 171 页

[原始扫描页](../../scans/p0196.png)

因此，如果符号 <img class="inline-scan" src="../../scans/p0196/i001.png" alt="原书行内记号" width="40" height="42" style="width:0.466em;height:auto;vertical-align:-0.012em"> 代表函数 <img class="inline-scan" src="../notation/p0196/m001.png" alt="原书行内记号" width="163" height="65" style="width:1.899em;height:auto;vertical-align:-0.039em"> 或 <img class="inline-scan" src="../notation/p0196/m002.png" alt="原书行内记号" width="200" height="58" style="width:2.330em;height:auto;vertical-align:-0.179em"> 中的任何一个，我们就得到关系式（微分方程）

[![原书图文，第 171 页](../../scans/p0196/b001.png)](../../scans/p0196/b001.png)

该微分方程同样满足由常数系数 <img class="inline-scan" src="../notation/p0196/expr-259a587bc4a306.png" alt="原书行内公式" width="146" height="77" style="width:1.701em;height:auto;vertical-align:-0.179em"> 构成的任意线性组合 <img class="inline-scan" src="../notation/p0196/expr-85bab388ef7038.png" alt="原书行内公式" width="756" height="72" style="width:8.808em;height:auto;vertical-align:-0.109em">。我们将在 [第 312 页](chapter-03.md#page-337) 中看到，具有任意常数 <img class="inline-scan" src="../notation/p0196/m003.png" alt="原书行内记号" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.040em"> 和 <img class="inline-scan" src="../notation/p0196/m004.png" alt="原书行内记号" width="63" height="78" style="width:0.734em;height:auto;vertical-align:-0.191em"> 的这样的线性组合是满足 <img class="inline-scan" src="../notation/p0196/m006.png" alt="原书行内记号" width="342" height="68" style="width:3.984em;height:auto;vertical-align:-0.040em"> 的唯一函数 <img class="inline-scan" src="../notation/p0196/m005.png" alt="原书行内记号" width="43" height="43" style="width:0.501em;height:auto;vertical-align:-0.028em">。在所有涉及振荡或波动现象的应用中，例如弹簧的运动或水面的波浪，我们直接从物理考虑出发，得到关于物理上重要的变量 <img class="inline-scan" src="../notation/p0196/m007.png" alt="原书行内记号" width="324" height="67" style="width:3.775em;height:auto;vertical-align:-0.028em"> 的一个微分方程 <img class="inline-scan" src="../../scans/p0196/i008.png" alt="原书行内记号" width="40" height="42" style="width:0.466em;height:auto;vertical-align:-0.012em">（通常独立变量是时间）。因此，重要的是认识到 <img class="inline-scan" src="../notation/p0196/m008.png" alt="原书行内记号" width="43" height="43" style="width:0.501em;height:auto;vertical-align:-0.016em"> 可以简单地用三角函数表示（参见第九章）。

<img class="inline-scan" src="../../scans/p0196/i010.png" alt="原书行内记号" width="67" height="58" style="width:0.812em;height:auto;vertical-align:-0.206em"> 导数与差商。<img class="inline-scan" src="../notation/p0196/m009.png" alt="原书行内记号" width="341" height="69" style="width:4.133em;height:auto;vertical-align:-0.102em"> 记号：在 Leibnitz 的记号中，微分过程中的极限过渡通过用符号 <img class="inline-scan" src="../../scans/p0196/i013.png" alt="原书行内记号" width="60" height="75" style="width:0.699em;height:auto;vertical-align:-0.163em"> 替换符号 <img class="inline-scan" src="../../scans/p0196/i012.png" alt="原书行内记号" width="57" height="63" style="width:0.664em;height:auto;vertical-align:-0.012em"> 来符号化表达，这构成了 Leibnitz 对由方程定义的导数的记号。

[![原书图文，第 171 页](../../scans/p0196/b003.png)](../../scans/p0196/b003.png)

若欲透彻理解微分学的意义，则须警惕一种古老的谬误，即把导数想象为两个“量”<img class="inline-scan" src="../notation/p0196/m010.png" alt="原书行内记号" width="84" height="80" style="width:0.979em;height:auto;vertical-align:-0.214em"> 与 <img class="inline-scan" src="../notation/p0196/m011.png" alt="原书行内记号" width="85" height="66" style="width:0.990em;height:auto;vertical-align:-0.039em"> 的商，而这两个“量”实际上是“无限小”的。差商 <img class="inline-scan" src="../../scans/p0196/i015.png" alt="原书行内记号" width="226" height="83" style="width:2.633em;height:auto;vertical-align:-0.210em"> 仅对非零的差 <img class="inline-scan" src="../../scans/p0196/i016.png" alt="原书行内记号" width="98" height="64" style="width:1.142em;height:auto;vertical-align:0.000em"> 才有意义。在形成这个真正的差商之后，我们必须通过某种变换或其他手段取极限，该手段在极限处也避免除以零。不能设想首先 <img class="inline-scan" src="../notation/p0196/m012.png" alt="原书行内记号" width="102" height="66" style="width:1.188em;height:auto;vertical-align:0.007em"> 和 <img class="inline-scan" src="../notation/p0196/m013.png" alt="原书行内记号" width="101" height="81" style="width:1.177em;height:auto;vertical-align:-0.168em"> 经历类似极限的过程，达到某种值，这些值虽无限小但仍不为零，从而使得 <img class="inline-scan" src="../notation/p0196/m014.png" alt="原书行内记号" width="101" height="67" style="width:1.177em;height:auto;vertical-align:-0.005em"> 和 <img class="inline-scan" src="../../scans/p0196/i019.png" alt="原书行内记号" width="99" height="80" style="width:1.153em;height:auto;vertical-align:-0.163em"> 被“无限小量”或“无穷小”<img class="inline-scan" src="../notation/p0196/m015.png" alt="原书行内记号" width="85" height="66" style="width:0.990em;height:auto;vertical-align:-0.005em"> 和 <img class="inline-scan" src="../notation/p0196/m016.png" alt="原书行内记号" width="101" height="79" style="width:1.177em;height:auto;vertical-align:-0.180em"> 所替代，并由此构成这些量的商。这种导数概念与数学的明晰性不相容；事实上，它是完全无意义的。对许多人来说，这毫无疑问具有某种神秘的魅力，总是与“无限”这个词联系在一起；在微分演算的早期，莱布尼茨本人也能够将这些模糊的神秘思想

<a id="page-197"></a>

## 第 172 页

[原始扫描页](../../scans/p0197.png)

以彻底清晰的方式处理极限过程。但如今，无穷小量的神秘主义在微积分中已无立足之地。

然而，莱布尼茨的记号本身不仅具有启发性，而且实际上极为灵活且有用。原因是，在许多计算和形式变换中，我们可以像 <img class="inline-scan" src="../notation/p0197/m003.png" alt="原书行内记号" width="184" height="82" style="width:2.144em;height:auto;vertical-align:-0.225em"> 它们是普通数那样对待符号 <img class="inline-scan" src="../notation/p0197/m001.png" alt="原书行内记号" width="82" height="80" style="width:0.955em;height:auto;vertical-align:-0.190em"> 和 <img class="inline-scan" src="../notation/p0197/m002.png" alt="原书行内记号" width="84" height="65" style="width:0.979em;height:auto;vertical-align:-0.027em">。通过将 <img class="inline-scan" src="../notation/p0197/m004.png" alt="原书行内记号" width="84" height="64" style="width:0.979em;height:auto;vertical-align:-0.015em"> 和 <img class="inline-scan" src="../notation/p0197/m005.png" alt="原书行内记号" width="83" height="78" style="width:0.967em;height:auto;vertical-align:-0.179em"> 视为数，我们可以为许多计算给出更简洁的表达形式，而这些计算本可以无需使用它们而进行。在以下各章中，我们将反复看到这一事实得到验证，并将发现我们有理由自由且反复地使用它，只要我们不忽视符号的

[![原书图文，第 172 页](../../scans/p0197/b001.png)](../../scans/p0197/b001.png)

符号 <img class="inline-scan" src="../notation/p0197/m006.png" alt="原书行内记号" width="84" height="80" style="width:0.979em;height:auto;vertical-align:-0.214em"> 和 <img class="inline-scan" src="../notation/p0197/m007.png" alt="原书行内记号" width="102" height="65" style="width:1.188em;height:auto;vertical-align:-0.040em"> <img class="inline-scan" src="../../scans/p0197/i005.png" alt="原书行内记号" width="170" height="67" style="width:1.981em;height:auto;vertical-align:-0.023em"> 不仅用于一阶导数，莱布尼茨还为此设计了具有启发性的记法。他将二阶导数视为“二阶差商”的极限，方式如下：此外

[![原书图文，第 172 页](../../scans/p0197/b002.png)](../../scans/p0197/b002.png)

对于变量 <img class="inline-scan" src="../notation/p0197/expr-25f4968005bcd5.png" alt="原书行内公式" width="45" height="41" style="width:0.524em;height:auto;vertical-align:0.030em">，我们考虑 <a class="formula-context" data-focus="0.43268,0.00000,0.56392,1.00000" href="../../scans/p0197/b002.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0197/expr-478ac73000eaef.png" alt="原书行内公式" width="461" height="82" style="width:5.371em;height:auto;vertical-align:-0.180em">。随后，我们取二阶差商，即一阶差商的一阶差商，也就是表达式

[![原书图文，第 172 页](../../scans/p0197/b003.png)](../../scans/p0197/b003.png)

其中 <a class="formula-context" data-focus="0.09955,0.72931,0.35805,1.00000" href="../../scans/p0197/b003.png" aria-label="在原书图中定位此式">见原式</a>，且 <a class="formula-context" data-focus="0.44771,0.72931,0.59446,1.00000" href="../../scans/p0197/b003.png" aria-label="在原书图中定位此式">见原式</a>。记 <a class="formula-context" data-focus="0.72583,0.72931,0.97743,1.00000" href="../../scans/p0197/b003.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0197/m008.png" alt="原书行内记号" width="148" height="83" style="width:1.724em;height:auto;vertical-align:-0.202em"> 和 <img class="inline-scan" src="../notation/p0197/m009.png" alt="原书行内记号" width="488" height="83" style="width:5.685em;height:auto;vertical-align:-0.190em">，我们可以恰当地称最后括号中的表达式为 <img class="inline-scan" src="../../scans/p0197/i010.png" alt="原书行内记号" width="42" height="57" style="width:0.489em;height:auto;vertical-align:-0.175em"> 的差差的差，或称 <img class="inline-scan" src="../notation/p0197/m010.png" alt="原书行内记号" width="44" height="59" style="width:0.513em;height:auto;vertical-align:-0.203em"> 的二阶差，并写成符号形式：

[![原书图文，第 172 页](../../scans/p0197/b004.png)](../../scans/p0197/b004.png)

在这种符号记法中，二阶差商随后写作 <img class="inline-scan" src="../../scans/p0197/i011.png" alt="原书行内记号" width="354" height="84" style="width:4.124em;height:auto;vertical-align:-0.256em">，其中分母实际上是 <img class="inline-scan" src="../notation/p0197/m011.png" alt="原书行内记号" width="119" height="79" style="width:1.386em;height:auto;vertical-align:-0.168em"> 的平方，而在分子中，上标 <img class="inline-scan" src="../../scans/p0197/i013.png" alt="原书行内记号" width="41" height="60" style="width:0.478em;height:auto;vertical-align:-0.012em"> 符号性地表示差分的重复过程。二阶导数随后表示为

[![原书图文，第 172 页](../../scans/p0197/b005.png)](../../scans/p0197/b005.png)

这种表示差 <img class="inline-scan" src="../notation/p0197/m012.png" alt="原书行内记号" width="320" height="86" style="width:3.728em;height:auto;vertical-align:-0.273em"> 的记号促使莱布尼茨引入 <img class="inline-scan" src="../notation/p0197/m013.png" alt="原书行内记号" width="24" height="33" style="width:0.327em;height:auto;vertical-align:0.240em">。这里 <img class="inline-scan" src="../notation/p0197/m014.png" alt="原书行内记号" width="279" height="56" style="width:3.805em;height:auto;vertical-align:-0.006em"> 仅仅是“差之差的”或“二阶 <img class="inline-scan" src="../notation/p0197/m015.png" alt="原书行内记号" width="25" height="32" style="width:0.341em;height:auto;vertical-align:0.255em">"的符号。我们必须强调，二阶导数可表示为二阶差商的极限这一命题需要证明。我们先前定义二阶导数，并非如此，而是作为一阶导数的一阶差商的极限。这两个定义是等价的，前提是二阶导数连续；不过，证明将稍后给出（参见第 <img class="inline-scan" src="../notation/p0197/m016.png" alt="原书行内记号" width="51" height="63" style="width:0.695em;height:auto;vertical-align:-0.183em"> 章附录 <img class="inline-scan" src="../notation/p0197/m017.png" alt="原书行内记号" width="56" height="52" style="width:0.764em;height:auto;vertical-align:-0.019em">），因为我们目前并不需要这个结果。

<a id="page-198"></a>

## 第 173 页

[原始扫描页](../../scans/p0198.png)

符号

[![原书图文，第 173 页](../../scans/p0198/b001.png)](../../scans/p0198/b001.png)

对于二阶及更高阶导数，我们将发现这种记号同样经受住实用性的检验。<img class="inline-scan" src="../notation/p0198/m001.png" alt="原书行内记号" width="26" height="38" style="width:0.303em;height:auto;vertical-align:0.252em"> <img class="inline-scan" src="../../scans/p0198/i004.png" alt="原书行内记号" width="61" height="61" style="width:0.747em;height:auto;vertical-align:-0.024em"> 微分学的中值定理

[![原书图文，第 173 页](../../scans/p0198/b002.png)](../../scans/p0198/b002.png)

差商涉及函数在自变量 <img class="inline-scan" src="../../scans/p0198/i005.png" alt="原书行内记号" width="60" height="54" style="width:0.699em;height:auto;vertical-align:-0.163em"> 的不同取值处的函数值，而某点的导数则告诉我们关于函数在其他任何点的信息；差商反映函数“整体”的性质，而导数反映局部性质或“局部”性质。我们往往需要从导数给出的局部性质推导出函数的整体或“全局”性质。为此，我们利用差商与导数之间的一个基本关系，即微分学的“中值定理”。

中值定理在直观上易于理解。我们考虑差商

[![原书图文，第 173 页](../../scans/p0198/b003.png)](../../scans/p0198/b003.png)

一个 <img class="inline-scan" src="../notation/p0198/m002.png" alt="原书行内记号" width="480" height="83" style="width:5.592em;height:auto;vertical-align:-0.226em"> 的，并假设该导数在闭区间 <img class="inline-scan" src="../../scans/p0198/i007.png" alt="原书行内记号" width="448" height="74" style="width:5.219em;height:auto;vertical-align:-0.198em"> 内处处存在，使得该曲线的图形处处具有切线。差商是割线倾角正切，如图 <img class="inline-scan" src="../../scans/p0198/i009.png" alt="原书行内记号" width="162" height="61" style="width:1.887em;height:auto;vertical-align:-0.023em"> 所示。想象这条割线沿自身方向平移。至少有一次，它将到达这样一个位置：在该位置，它是曲线在 <img class="inline-scan" src="../notation/p0198/m003.png" alt="原书行内记号" width="70" height="60" style="width:0.816em;height:auto;vertical-align:-0.203em"> 和 <img class="inline-scan" src="../notation/p0198/m004.png" alt="原书行内记号" width="90" height="59" style="width:1.049em;height:auto;vertical-align:-0.191em">] 之间某点 <img class="inline-scan" src="../../scans/p0198/i011.png" alt="原书行内记号" width="205" height="70" style="width:2.388em;height:auto;vertical-align:-0.105em"> 处的切线；而该点 <img class="inline-scan" src="../../scans/p0198/i012.png" alt="原书行内记号" width="227" height="71" style="width:2.645em;height:auto;vertical-align:-0.128em"> 是曲线上距离割线最远的点。因此，在该区间中存在一个中间值 <img class="inline-scan" src="../notation/p0198/m005.png" alt="原书行内记号" width="39" height="73" style="width:0.454em;height:auto;vertical-align:-0.121em">，使得

[![原书图文，第 173 页](../../scans/p0198/b004.png)](../../scans/p0198/b004.png)

这个陈述被称为微分学的中值定理。² 我们还可以注意到，通过以下方式将其表述为略有不同的形式：

[![原书图文，第 173 页](../../scans/p0198/b005.png)](../../scans/p0198/b005.png)

这是通常的记法。若将 <img class="inline-scan" src="../notation/p0198/expr-ce942ccc22328f.png" alt="原书行内公式" width="897" height="70" style="width:12.516em;height:auto;vertical-align:-0.215em"> 写成带括号的形式，会稍显清晰，但通常不这样做。

2 一个更恰当的名称应是微分中值定理

[![原书图文，第 173 页](../../scans/p0198/b006.png)](../../scans/p0198/b006.png)

<a id="page-199"></a>

## 第 174 页

[原始扫描页](../../scans/p0199.png)

数 <img class="inline-scan" src="../../scans/p0199/i001.png" alt="原书行内记号" width="37" height="71" style="width:0.440em;height:auto;vertical-align:-0.119em"> 可写成如下形式：

[![原书图文，第 174 页](../../scans/p0199/b001.png)](../../scans/p0199/b001.png)

关于 0，我们仅知道它介于 0 与 1 之间。尽管 0（或 <img class="inline-scan" src="../notation/p0199/m001.png" alt="原书行内记号" width="64" height="80" style="width:0.760em;height:auto;vertical-align:-0.194em">）一般不能更精确地指定，但该定理在应用中极其强大。

例如，考虑如下情形：<img class="inline-scan" src="../../scans/p0199/i003.png" alt="原书行内记号" width="41" height="39" style="width:0.487em;height:auto;vertical-align:0.024em"> 表示时间，<img class="inline-scan" src="../notation/p0199/m002.png" alt="原书行内记号" width="302" height="83" style="width:3.588em;height:auto;vertical-align:-0.230em"> 表示 y = f(x)

[![原书图文，第 174 页](../../scans/p0199/b002.png)](../../scans/p0199/b002.png)

汽车沿某条道路相对于其起点的距离。然后图 2.29。

<img class="inline-scan" src="../../scans/p0199/i005.png" alt="原书行内记号" width="178" height="82" style="width:2.115em;height:auto;vertical-align:-0.214em"> 是汽车在时刻 <img class="inline-scan" src="../../scans/p0199/i006.png" alt="原书行内记号" width="60" height="43" style="width:0.713em;height:auto;vertical-align:-0.024em"> 的瞬时速度。例如，若在最初的两小时内 <img class="inline-scan" src="../notation/p0199/m003.png" alt="原书行内记号" width="322" height="84" style="width:3.826em;height:auto;vertical-align:-0.219em"> 驾驶员行驶了 <img class="inline-scan" src="../../scans/p0199/i008.png" alt="原书行内记号" width="335" height="83" style="width:3.980em;height:auto;vertical-align:-0.214em"> 英里，我们可以从平均值定理得出结论：在这两小时中的至少一个时刻 <img class="inline-scan" src="../../scans/p0199/i009.png" alt="原书行内记号" width="37" height="72" style="width:0.440em;height:auto;vertical-align:-0.143em">，驾驶员的速度恰好为 <img class="inline-scan" src="../notation/p0199/m004.png" alt="原书行内记号" width="82" height="65" style="width:0.974em;height:auto;vertical-align:-0.004em"> 英里每小时（前提是速度在每一时刻都存在）。例如，驾驶员不能声称自己始终以低于 <img class="inline-scan" src="../../scans/p0199/i011.png" alt="原书行内记号" width="78" height="61" style="width:0.927em;height:auto;vertical-align:0.024em"> 英里每小时的速度行驶。另一方面，没有任何迹象表明，在达到精确的 <img class="inline-scan" src="../../scans/p0199/i013.png" alt="原书行内记号" width="80" height="62" style="width:0.950em;height:auto;vertical-align:-0.024em"> 英里每小时的速度时，时间 <img class="inline-scan" src="../../scans/p0199/i012.png" alt="原书行内记号" width="38" height="72" style="width:0.451em;height:auto;vertical-align:-0.143em"> 是什么时候；它可能是在第一小时中的某个时刻，或者在第二小时中的某个时刻，或者在多次机会中。

中值定理的精确表述如下：

[![原书图文，第 174 页](../../scans/p0199/b003.png)](../../scans/p0199/b003.png)

若 f(x) 在闭区间 x₁ ≤ x ≤ x₂ 上连续，而且在开区间 x₁ < x < x₂ 的每一点都可导，那么至少存在一个 θ，满足 0 < θ < 1，使得

<a id="page-200"></a>

## 第 175 页

[原始扫描页](../../scans/p0200.png)

如果用 x 代替 x₁，用 x + h 代替 x₂，就可以把微分中值定理写成下列公式。

[![原书图文，第 175 页](../../scans/p0200/b001.png)](../../scans/p0200/b001.png)

虽然它是必不可少的<img class="inline-scan" src="../../scans/p0200/i002.png" alt="原书行内记号" width="299" height="81" style="width:3.484em;height:auto;vertical-align:-0.210em">应对于区间内所有点（包括端点）都是连续的，我们不必假设导数在端点处存在。

如果区间内部有一点不存在导数，微分中值定理就未必成立。函数 f(x) = |x| 就给出了一个容易看出的例子。

**i. 定理的证明**

通常的证法是把中值定理归结为一个特殊情形。我们先证明这个特殊情形。

[![原书图文，第 175 页](../../scans/p0200/b002.png)](../../scans/p0200/b002.png)

罗尔定理。若函数 φ(x) 在闭区间 x₁ ≤ x ≤ x₂ 上连续，在开区间 x₁ &lt; x &lt; x₂ 内可微，又有 φ(x₁) = 0 且 φ(x₂) = 0，那么在区间内部的至少一个点 ξ 处有 φ′(ξ) = 0。从几何上说，这意味着，如果一条曲线到达

[![原书图文，第 175 页](../../scans/p0200/b003.png)](../../scans/p0200/b003.png)

若 <i>x</i> 轴在两点处相交，则它必须在某中间点处具有水平切线（图 2.30）。

图 2.30

<a id="page-201"></a>

## 第 176 页

[原始扫描页](../../scans/p0201.png)

确实，由于 <img class="inline-scan" src="../../scans/p0201/i001.png" alt="原书行内记号" width="141" height="84" style="width:1.659em;height:auto;vertical-align:-0.235em"> 在闭区间 <img class="inline-scan" src="../notation/p0201/m001.png" alt="原书行内记号" width="227" height="79" style="width:2.671em;height:auto;vertical-align:-0.204em"> 上连续，故存在 <img class="inline-scan" src="../notation/p0201/m003.png" alt="原书行内记号" width="143" height="85" style="width:1.682em;height:auto;vertical-align:-0.263em"> 的最大值 <img class="inline-scan" src="../notation/p0201/m002.png" alt="原书行内记号" width="85" height="61" style="width:1.000em;height:auto;vertical-align:-0.039em"> 和最小值 <img class="inline-scan" src="../notation/p0201/m004.png" alt="原书行内记号" width="64" height="43" style="width:0.753em;height:auto;vertical-align:-0.039em">（参见 <img class="inline-scan" src="../notation/p0201/m005.png" alt="原书行内记号" width="565" height="89" style="width:6.647em;height:auto;vertical-align:-0.286em"> 在端点处为零，因此必有 <img class="inline-scan" src="../../scans/p0201/i007.png" alt="原书行内记号" width="324" height="74" style="width:3.812em;height:auto;vertical-align:-0.165em"> <img class="inline-scan" src="../../scans/p0201/i008.png" alt="原书行内记号" width="98" height="59" style="width:1.153em;height:auto;vertical-align:-0.012em">）如果这些最大值与最小值相等，那么在区间的每一点上必然有 <img class="inline-scan" src="../notation/p0201/m006.png" alt="原书行内记号" width="438" height="63" style="width:5.153em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0201/m007.png" alt="原书行内记号" width="309" height="86" style="width:3.635em;height:auto;vertical-align:-0.239em">；进而，在区间内也有 <img class="inline-scan" src="../notation/p0201/m008.png" alt="原书行内记号" width="333" height="86" style="width:3.918em;height:auto;vertical-align:-0.263em">，因此对于区间内的每一个 <img class="inline-scan" src="../notation/p0201/m010.png" alt="原书行内记号" width="39" height="71" style="width:0.459em;height:auto;vertical-align:-0.121em">，都有 <img class="inline-scan" src="../notation/p0201/m009.png" alt="原书行内记号" width="332" height="85" style="width:3.906em;height:auto;vertical-align:-0.251em">。因此，我们只需考虑 <img class="inline-scan" src="../notation/p0201/m011.png" alt="原书行内记号" width="65" height="43" style="width:0.765em;height:auto;vertical-align:-0.039em"> 和 <img class="inline-scan" src="../notation/p0201/m012.png" alt="原书行内记号" width="85" height="60" style="width:1.000em;height:auto;vertical-align:-0.027em"> 不同时为零的情形。如果，特别是，<img class="inline-scan" src="../notation/p0201/m013.png" alt="原书行内记号" width="84" height="61" style="width:0.988em;height:auto;vertical-align:-0.028em"> 不为零，那么 <img class="inline-scan" src="../notation/p0201/m014.png" alt="原书行内记号" width="85" height="60" style="width:1.000em;height:auto;vertical-align:-0.017em"> 必须是正数。有

[![原书图文，第 176 页](../../scans/p0201/b001.png)](../../scans/p0201/b001.png)

存在区间 <img class="inline-scan" src="../notation/p0201/expr-8323e8b86a1215.png" alt="原书行内公式" width="227" height="80" style="width:2.671em;height:auto;vertical-align:-0.205em"> 的一个点 <img class="inline-scan" src="../notation/p0201/expr-8c4472464b3c6d.png" alt="原书行内公式" width="38" height="73" style="width:0.447em;height:auto;vertical-align:-0.134em">，使得 <img class="inline-scan" src="../notation/p0201/expr-0084be4c4f84a6.png" alt="原书行内公式" width="659" height="85" style="width:7.753em;height:auto;vertical-align:-0.228em"> 在区间端点处趋于零，此时点 <img class="inline-scan" src="../../scans/p0201/i024.png" alt="原书行内记号" width="37" height="69" style="width:0.435em;height:auto;vertical-align:-0.106em"> 必为内点。

[![原书图文，第 176 页](../../scans/p0201/b002.png)](../../scans/p0201/b002.png)

此外，对于所有 <img class="inline-scan" src="../notation/p0201/expr-e062eef441c65a.png" alt="原书行内公式" width="43" height="40" style="width:0.506em;height:auto;vertical-align:0.020em"> 中的 <img class="inline-scan" src="../notation/p0201/expr-a1f92a25efcfea.png" alt="原书行内公式" width="248" height="80" style="width:2.918em;height:auto;vertical-align:-0.204em">，<img class="inline-scan" src="../notation/p0201/expr-4da567fc5fd958.png" alt="原书行内公式" width="623" height="87" style="width:7.329em;height:auto;vertical-align:-0.251em"> 成立。因此，对于每一个绝对值 <img class="inline-scan" src="../../scans/p0201/i026.png" alt="原书行内记号" width="72" height="77" style="width:0.847em;height:auto;vertical-align:-0.176em"> 足够小的数 <img class="inline-scan" src="../../scans/p0201/i025.png" alt="原书行内记号" width="38" height="62" style="width:0.447em;height:auto;vertical-align:0.000em">，不等式 <a class="formula-context" data-focus="0.00821,0.00630,0.35968,0.26658" href="../../scans/p0201/b003.png" aria-label="在原书图中定位此式">见原式</a> 成立。这意味着商

[![原书图文，第 176 页](../../scans/p0201/b003.png)](../../scans/p0201/b003.png)

在 <img class="inline-scan" src="../../scans/p0201/i027.png" alt="原书行内记号" width="205" height="71" style="width:2.412em;height:auto;vertical-align:-0.106em"> 时为负或零，在 <img class="inline-scan" src="../notation/p0201/m015.png" alt="原书行内记号" width="227" height="72" style="width:2.671em;height:auto;vertical-align:-0.111em"> 时为正或零。如果我们让 <img class="inline-scan" src="../notation/p0201/m016.png" alt="原书行内记号" width="42" height="65" style="width:0.494em;height:auto;vertical-align:-0.052em"> 通过正值趋于零，则发现 <img class="inline-scan" src="../../scans/p0201/i030.png" alt="原书行内记号" width="351" height="83" style="width:4.129em;height:auto;vertical-align:-0.224em">；而当 <img class="inline-scan" src="../../scans/p0201/i031.png" alt="原书行内记号" width="39" height="64" style="width:0.459em;height:auto;vertical-align:-0.035em"> 通过负值趋于零时，则有 <img class="inline-scan" src="../notation/p0201/m017.png" alt="原书行内记号" width="354" height="86" style="width:4.165em;height:auto;vertical-align:-0.264em">。因此 <img class="inline-scan" src="../notation/p0201/m018.png" alt="原书行内记号" width="333" height="85" style="width:3.918em;height:auto;vertical-align:-0.240em">，并且我们在 <img class="inline-scan" src="../notation/p0201/m019.png" alt="原书行内记号" width="266" height="71" style="width:3.129em;height:auto;vertical-align:-0.111em"> 的情形下证明了罗尔定理。同样的论证适用于 <img class="inline-scan" src="../notation/p0201/m020.png" alt="原书行内记号" width="252" height="70" style="width:2.965em;height:auto;vertical-align:-0.111em">。为了证明中值定理，我们将罗尔定理应用于一个函数，该函数表示点 <img class="inline-scan" src="../../scans/p0201/i039.png" alt="原书行内记号" width="279" height="79" style="width:3.282em;height:auto;vertical-align:-0.224em"> 与它的割线之间的垂直距离：

[![原书图文，第 176 页](../../scans/p0201/b004.png)](../../scans/p0201/b004.png)

这个 <img class="inline-scan" src="../notation/p0201/expr-dc2f2bca839d42.png" alt="原书行内公式" width="320" height="67" style="width:3.765em;height:auto;vertical-align:-0.052em"> 显然满足条件 <a class="formula-context" data-focus="0.67173,0.37158,0.72323,0.50923" href="../../scans/p0201/b004.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0201/expr-e5b8da20e9a3ee.png" alt="原书行内公式" width="452" height="85" style="width:5.318em;height:auto;vertical-align:-0.240em">，且其形式为 <img class="inline-scan" src="../notation/p0201/expr-28d42775ad38c1.png" alt="原书行内公式" width="776" height="86" style="width:9.129em;height:auto;vertical-align:-0.264em">，其中 <a class="formula-context" data-focus="0.93073,0.50653,0.97974,0.64418" href="../../scans/p0201/b004.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0201/m021.png" alt="原书行内记号" width="935" height="89" style="width:11.449em;height:auto;vertical-align:-0.323em"> 和 <img class="inline-scan" src="../notation/p0201/m022.png" alt="原书行内记号" width="60" height="64" style="width:0.735em;height:auto;vertical-align:-0.030em"> 为常数。由 [第 166 页](chapter-02.md#page-191) 可知，因此根据罗尔定理

[![原书图文，第 176 页](../../scans/p0201/b005.png)](../../scans/p0201/b005.png)

<img class="inline-scan" src="../notation/p0201/m024.png" alt="原书行内记号" width="22" height="32" style="width:0.307em;height:auto;vertical-align:0.245em"> 该函数也与曲线点 <img class="inline-scan" src="../notation/p0201/m025.png" alt="原书行内记号" width="234" height="76" style="width:3.265em;height:auto;vertical-align:-0.285em"> 到割线的距离成正比；读者可自行验证，例如，通过

[![原书图文，第 176 页](../../scans/p0201/b006.png)](../../scans/p0201/b006.png)

从初等解析几何可知，表达式 <img class="inline-scan" src="../notation/p0201/m026.png" alt="原书行内记号" width="440" height="66" style="width:6.140em;height:auto;vertical-align:-0.131em"> <img class="inline-scan" src="../notation/p0201/m027.png" alt="原书行内记号" width="287" height="80" style="width:4.005em;height:auto;vertical-align:-0.130em"> 表示点 <img class="inline-scan" src="../notation/p0201/m028.png" alt="原书行内记号" width="153" height="64" style="width:2.135em;height:auto;vertical-align:-0.158em"> 到方程为 <img class="inline-scan" src="../notation/p0201/m029.png" alt="原书行内记号" width="531" height="64" style="width:7.409em;height:auto;vertical-align:-0.186em"> 的直线的（有向）距离。由此我们发现，在曲线上距离割线最远的点处，切线确实平行于该割线。

<a id="page-202"></a>

## 第 177 页

[原始扫描页](../../scans/p0202.png)

对于某个适当选取的中间值 <img class="inline-scan" src="../notation/p0202/m001.png" alt="原书行内记号" width="69" height="76" style="width:0.804em;height:auto;vertical-align:-0.167em">，因此

[![原书图文，第 177 页](../../scans/p0202/b001.png)](../../scans/p0202/b001.png)

因此，均值定理得证。

意义 <img class="inline-scan" src="../notation/p0202/m002.png" alt="原书行内记号" width="83" height="86" style="width:0.996em;height:auto;vertical-align:-0.292em"> 定理：函数的导数已被定义为当区间端点相互趋近时，差商的极限。中值定理建立了差商与可微函数导数之间的联系，该联系不涉及区间的缩小。每个差商都等于在某个合适的中间点处的导数 <img class="inline-scan" src="../../scans/p0202/i003.png" alt="原书行内记号" width="55" height="71" style="width:0.641em;height:auto;vertical-align:-0.117em"> 例如。正如积分学中的中值定理一样，介值定理关于 <img class="inline-scan" src="../../scans/p0202/i004.png" alt="原书行内记号" width="37" height="71" style="width:0.431em;height:auto;vertical-align:-0.117em"> 的位置并未断言任何特定内容，除了 <img class="inline-scan" src="../../scans/p0202/i005.png" alt="原书行内记号" width="38" height="71" style="width:0.443em;height:auto;vertical-align:-0.117em"> 位于区间内部这一事实之外。对于二次函数 <img class="inline-scan" src="../notation/p0202/m003.png" alt="原书行内记号" width="497" height="81" style="width:5.790em;height:auto;vertical-align:-0.226em"> 及其导数 <img class="inline-scan" src="../notation/p0202/m004.png" alt="原书行内记号" width="384" height="83" style="width:4.474em;height:auto;vertical-align:-0.214em">，我们求得

[![原书图文，第 177 页](../../scans/p0202/b002.png)](../../scans/p0202/b002.png)

其中 <img class="inline-scan" src="../notation/p0202/m005.png" alt="原书行内记号" width="546" height="85" style="width:6.361em;height:auto;vertical-align:-0.203em"> 是区间 <img class="inline-scan" src="../notation/p0202/m006.png" alt="原书行内记号" width="247" height="80" style="width:2.878em;height:auto;vertical-align:-0.168em"> 的中点。一般而言，<img class="inline-scan" src="../../scans/p0202/i011.png" alt="原书行内记号" width="37" height="71" style="width:0.431em;height:auto;vertical-align:-0.128em"> 可能位于 <img class="inline-scan" src="../notation/p0202/m007.png" alt="原书行内记号" width="71" height="61" style="width:0.827em;height:auto;vertical-align:-0.226em"> 与 <img class="inline-scan" src="../notation/p0202/m008.png" alt="原书行内记号" width="89" height="60" style="width:1.037em;height:auto;vertical-align:-0.214em"> 之间的任何位置。例如，若 <a class="formula-context" data-focus="0.18289,0.00000,0.32311,0.45535" href="../../scans/p0202/b003.png" aria-label="在原书图中定位此式">见原式</a> 成立，则 <a class="formula-context" data-focus="0.47649,0.00000,0.98387,0.45535" href="../../scans/p0202/b003.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书图文，第 177 页](../../scans/p0202/b003.png)](../../scans/p0202/b003.png)

单调函数。作为微分 <img class="inline-scan" src="../../scans/p0202/i013.png" alt="原书行内记号" width="278" height="85" style="width:3.239em;height:auto;vertical-align:-0.280em"> 均值定理的众多应用之一，我们证明：若 <img class="inline-scan" src="../../scans/p0202/i014.png" alt="原书行内记号" width="151" height="79" style="width:1.759em;height:auto;vertical-align:-0.163em"> 的导数具有恒定的符号，则 f 是单调的。具体而言，我们假设 <img class="inline-scan" src="../../scans/p0202/i016.png" alt="原书行内记号" width="151" height="82" style="width:1.759em;height:auto;vertical-align:-0.186em"> 在闭区间 <img class="inline-scan" src="../../scans/p0202/i017.png" alt="原书行内记号" width="170" height="77" style="width:1.981em;height:auto;vertical-align:-0.186em"> 上连续，在开区间 <img class="inline-scan" src="../notation/p0202/m009.png" alt="原书行内记号" width="344" height="80" style="width:4.008em;height:auto;vertical-align:-0.214em"> 的每一点处可导，且对于 <img class="inline-scan" src="../notation/p0202/m011.png" alt="原书行内记号" width="144" height="60" style="width:1.678em;height:auto;vertical-align:-0.016em"> <img class="inline-scan" src="../../scans/p0202/i022.png" alt="原书行内记号" width="201" height="79" style="width:2.412em;height:auto;vertical-align:-0.192em"> 有 <img class="inline-scan" src="../notation/p0202/m010.png" alt="原书行内记号" width="341" height="83" style="width:3.973em;height:auto;vertical-align:-0.203em">，则函数 <img class="inline-scan" src="../../scans/p0202/i023.png" alt="原书行内记号" width="257" height="83" style="width:3.084em;height:auto;vertical-align:-0.240em"> 单调递增；类似地，如果

[![原书图文，第 177 页](../../scans/p0202/b004.png)](../../scans/p0202/b004.png)

<img class="inline-scan" src="../notation/p0202/expr-06c5866cc2b324.png" alt="原书行内公式" width="364" height="83" style="width:4.368em;height:auto;vertical-align:-0.196em"> 函数是单调递减的。证明是显然的：

设 <img class="inline-scan" src="../notation/p0202/m012.png" alt="原书行内记号" width="70" height="63" style="width:0.816em;height:auto;vertical-align:-0.225em"> 与 <img class="inline-scan" src="../notation/p0202/m013.png" alt="原书行内记号" width="70" height="59" style="width:0.816em;height:auto;vertical-align:-0.190em"> 为闭区间 <img class="inline-scan" src="../../scans/p0202/i026.png" alt="原书行内记号" width="191" height="78" style="width:2.225em;height:auto;vertical-align:-0.175em"> 中的任意两个数。因此，在 <img class="inline-scan" src="../notation/p0202/m015.png" alt="原书行内记号" width="69" height="60" style="width:0.804em;height:auto;vertical-align:-0.202em"> 与 <img class="inline-scan" src="../notation/p0202/m016.png" alt="原书行内记号" width="89" height="59" style="width:1.037em;height:auto;vertical-align:-0.202em"> 之间（因而也在 <img class="inline-scan" src="../notation/p0202/m017.png" alt="原书行内记号" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.015em"> 与 <img class="inline-scan" src="../notation/p0202/m018.png" alt="原书行内记号" width="61" height="76" style="width:0.711em;height:auto;vertical-align:-0.144em"> 之间）存在一个 <img class="inline-scan" src="../notation/p0202/m014.png" alt="原书行内记号" width="39" height="73" style="width:0.454em;height:auto;vertical-align:-0.109em">，使得

[![原书图文，第 177 页](../../scans/p0202/b005.png)](../../scans/p0202/b005.png)

如果 <img class="inline-scan" src="../notation/p0202/m019.png" alt="原书行内记号" width="342" height="82" style="width:3.984em;height:auto;vertical-align:-0.191em"> 在 <img class="inline-scan" src="../../scans/p0202/i028.png" alt="原书行内记号" width="178" height="79" style="width:2.074em;height:auto;vertical-align:-0.198em"> 处处成立，那么特别地有 <img class="inline-scan" src="../../scans/p0202/i029.png" alt="原书行内记号" width="360" height="81" style="width:4.194em;height:auto;vertical-align:-0.186em">。

[![原书图文，第 177 页](../../scans/p0202/b006.png)](../../scans/p0202/b006.png)

因此，当 <img class="inline-scan" src="../notation/p0202/expr-ff7dc6eb2df82f.png" alt="原书行内公式" width="291" height="76" style="width:3.390em;height:auto;vertical-align:-0.249em"> 成立时，<img class="inline-scan" src="../notation/p0202/expr-dec279fbef4682.png" alt="原书行内公式" width="440" height="83" style="width:5.126em;height:auto;vertical-align:-0.203em"> 为正，且 <img class="inline-scan" src="../notation/p0202/expr-69469b648c2777.png" alt="原书行内公式" width="242" height="82" style="width:2.819em;height:auto;vertical-align:-0.203em"> 为增函数。

同样地，若  递减，则<img class="inline-scan" src="../notation/p0202/m020.png" alt="原书行内记号" width="341" height="83" style="width:3.973em;height:auto;vertical-align:-0.203em">在<img class="inline-scan" src="../notation/p0202/m021.png" alt="原书行内记号" width="200" height="81" style="width:2.330em;height:auto;vertical-align:-0.191em">同样地，我们证明<img class="inline-scan" src="../notation/p0202/m022.png" alt="原书行内记号" width="43" height="43" style="width:0.501em;height:auto;vertical-align:-0.027em">函数<img class="inline-scan" src="../notation/p0202/m023.png" alt="原书行内记号" width="151" height="81" style="width:1.759em;height:auto;vertical-align:-0.214em">在……处连续<img class="inline-scan" src="../../scans/p0202/i032.png" alt="原书行内记号" width="172" height="79" style="width:2.004em;height:auto;vertical-align:-0.163em">

<a id="page-203"></a>

## 第 178 页

[原始扫描页](../../scans/p0203.png)

且在开区间 <img class="inline-scan" src="../../scans/p0203/i001.png" alt="原书行内记号" width="178" height="79" style="width:2.202em;height:auto;vertical-align:-0.210em"> 上可微的函数，若处处 <img class="inline-scan" src="../notation/p0203/m002.png" alt="原书行内记号" width="392" height="85" style="width:4.849em;height:auto;vertical-align:-0.240em">，则 <img class="inline-scan" src="../notation/p0203/m003.png" alt="原书行内记号" width="289" height="81" style="width:3.468em;height:auto;vertical-align:-0.209em"> 必为 <img class="inline-scan" src="../notation/p0203/m001.png" alt="原书行内记号" width="43" height="45" style="width:0.532em;height:auto;vertical-align:-0.042em"> 常数。

[![原书图文，第 178 页](../../scans/p0203/b001.png)](../../scans/p0203/b001.png)

这条重要结论对应着直观上显然的事实：一条曲线如果在每一点的切线都平行于 x 轴，那么这条曲线本身就是一条平行于 x 轴 的直线。

**可导函数的 利普希茨连续性**　前面已经提到，可导函数 f(x) 必连续。微分中值定理还给出了更精确的定量信息，即连续性模量。考虑定义在闭区间 [a, b] 上的函数 f(x)，它在区间内各点都有导数 f′(x)。设 f′(x) 在区间上有界（如果 f′(x) 在闭区间 [a, b] 上有定义且连续，这个条件当然成立）。于是存在数 M，使得 |f′(x)| ≤ M。对于 (a, b) 中任意两个值 x₁、x₂，由中值定理可得

[![原书图文，第 178 页](../../scans/p0203/b002.png)](../../scans/p0203/b002.png)

给定 ε > 0，由此便得到一个简单的连续性模量 δ = ε/M；只要 |x₂ − x₁| ≤ δ，就有 |f(x₂) − f(x₁)| ≤ ε。例如，考察区间 −a ≤ x ≤ +a 上的函数 f(x) = x²。由于

[![原书图文，第 178 页](../../scans/p0203/b003.png)](../../scans/p0203/b003.png)

我们看到，此处

[![原书图文，第 178 页](../../scans/p0203/b004.png)](../../scans/p0203/b004.png)

我们说过，一个函数 <img class="inline-scan" src="../notation/p0203/m014.png" alt="原书行内记号" width="150" height="83" style="width:1.748em;height:auto;vertical-align:-0.237em"> 满足“利普希茨条件”或是“利普希茨连续”，如果存在一个常数 <img class="inline-scan" src="../notation/p0203/m015.png" alt="原书行内记号" width="86" height="61" style="width:1.002em;height:auto;vertical-align:-0.015em">，使得

[![原书图文，第 178 页](../../scans/p0203/b005.png)](../../scans/p0203/b005.png)

对于所有<img class="inline-scan" src="../../scans/p0203/i022.png" alt="原书行内记号" width="185" height="57" style="width:2.155em;height:auto;vertical-align:-0.175em">中的问题。这意味着所有的差商

[![原书图文，第 178 页](../../scans/p0203/b006.png)](../../scans/p0203/b006.png)

它们的绝对值具有相同的上界 <img class="inline-scan" src="../notation/p0203/m016.png" alt="原书行内记号" width="87" height="61" style="width:1.014em;height:auto;vertical-align:-0.028em">。我们看到，每一个在闭区间上导数连续 <img class="inline-scan" src="../notation/p0203/m017.png" alt="原书行内记号" width="59" height="79" style="width:0.687em;height:auto;vertical-align:-0.215em"> 的函数 <img class="inline-scan" src="../notation/p0203/m018.png" alt="原书行内记号" width="79" height="83" style="width:0.920em;height:auto;vertical-align:-0.203em"> 都是利普希茨连续的。然而，即使某些函数并非每点都可导，也可以是利普希茨连续的，例如

<a id="page-204"></a>

## 第 179 页

[原始扫描页](../../scans/p0204.png)

<img class="inline-scan" src="../notation/p0204/m001.png" alt="原书行内记号" width="361" height="82" style="width:4.165em;height:auto;vertical-align:-0.234em"> 表明。读者可自行验证，对于此

[![原书图文，第 179 页](../../scans/p0204/b001.png)](../../scans/p0204/b001.png)

函数总是 <img class="inline-scan" src="../notation/p0204/m002.png" alt="原书行内记号" width="455" height="88" style="width:5.250em;height:auto;vertical-align:-0.247em"> 时 <img class="inline-scan" src="../notation/p0204/m003.png" alt="原书行内记号" width="468" height="80" style="width:5.400em;height:auto;vertical-align:-0.166em">。另一方面，并非每一个连续函数都是利普希茨连续函数。这一点由此处 <img class="inline-scan" src="../notation/p0204/m004.png" alt="原书行内记号" width="406" height="90" style="width:4.685em;height:auto;vertical-align:-0.223em"> 的例子所示。

[![原书图文，第 179 页](../../scans/p0204/b002.png)](../../scans/p0204/b002.png)

对于小的 <img class="inline-scan" src="../notation/p0204/m005.png" alt="原书行内记号" width="72" height="58" style="width:0.831em;height:auto;vertical-align:-0.166em"> 无界，因此 <img class="inline-scan" src="../notation/p0204/m006.png" alt="原书行内记号" width="153" height="87" style="width:1.765em;height:auto;vertical-align:-0.282em"> 在 <img class="inline-scan" src="../../scans/p0204/i009.png" alt="原书行内记号" width="229" height="63" style="width:2.642em;height:auto;vertical-align:-0.023em"> 处不是 Lipschitz 连续的。这与这样一个事实一致：导数 <img class="inline-scan" src="../../scans/p0204/i010.png" alt="原书行内记号" width="491" height="95" style="width:5.665em;height:auto;vertical-align:-0.254em"> 在 <img class="inline-scan" src="../../scans/p0204/i011.png" alt="原书行内记号" width="42" height="40" style="width:0.485em;height:auto;vertical-align:0.012em"> 趋于零时并不保持有界。满足利普希茨连续条件的函数构成一类重要的函数类，介于仅连续函数与具有连续导数（或连续微分）的函数之间。

[![原书图文，第 179 页](../../scans/p0204/b003.png)](../../scans/p0204/b003.png)

<img class="inline-scan" src="../notation/p0204/m007.png" alt="原书行内记号" width="58" height="80" style="width:0.740em;height:auto;vertical-align:-0.248em">是<img class="inline-scan" src="../notation/p0204/m008.png" alt="原书行内记号" width="520" height="79" style="width:6.638em;height:auto;vertical-align:-0.235em">由线性函数表示的函数。

微分定义。函数 <img class="inline-scan" src="../../scans/p0204/i013.png" alt="原书行内记号" width="302" height="86" style="width:3.485em;height:auto;vertical-align:-0.254em"> 的导数由下定义给出：

[![原书图文，第 179 页](../../scans/p0204/b004.png)](../../scans/p0204/b004.png)

其中 <img class="inline-scan" src="../notation/p0204/m009.png" alt="原书行内记号" width="285" height="68" style="width:3.288em;height:auto;vertical-align:-0.039em"> 表示 !!.x = h。若对固定的 <img class="inline-scan" src="../notation/p0204/m010.png" alt="原书行内记号" width="45" height="42" style="width:0.519em;height:auto;vertical-align:-0.005em"> 和变量 <img class="inline-scan" src="../notation/p0204/m011.png" alt="原书行内记号" width="63" height="78" style="width:0.727em;height:auto;vertical-align:-0.166em"> 定义一个量，则事实 <img class="inline-scan" src="../../scans/p0204/i014.png" alt="原书行内记号" width="324" height="81" style="width:3.738em;height:auto;vertical-align:-0.208em"> 是函数 f 在点 <img class="inline-scan" src="../../scans/p0204/i016.png" alt="原书行内记号" width="43" height="40" style="width:0.496em;height:auto;vertical-align:0.012em"> 处的导数，等价于方程

[![原书图文，第 179 页](../../scans/p0204/b005.png)](../../scans/p0204/b005.png)

数量 <img class="inline-scan" src="../notation/p0204/m012.png" alt="原书行内记号" width="785" height="82" style="width:9.058em;height:auto;vertical-align:-0.212em"> 表示因变量 <img class="inline-scan" src="../../scans/p0204/i017.png" alt="原书行内记号" width="43" height="57" style="width:0.496em;height:auto;vertical-align:-0.208em"> 的值在自变量 <img class="inline-scan" src="../../scans/p0204/i018.png" alt="原书行内记号" width="42" height="39" style="width:0.485em;height:auto;vertical-align:0.023em"> 的值改变 <img class="inline-scan" src="../notation/p0204/m013.png" alt="原书行内记号" width="284" height="67" style="width:3.277em;height:auto;vertical-align:-0.016em"> 时所产生的增量或变化量。由于

[![原书图文，第 179 页](../../scans/p0204/b006.png)](../../scans/p0204/b006.png)

数量 <img class="inline-scan" src="../../scans/p0204/i020.png" alt="原书行内记号" width="98" height="79" style="width:1.131em;height:auto;vertical-align:-0.162em"> 由两部分组成：一部分是 <img class="inline-scan" src="../../scans/p0204/i021.png" alt="原书行内记号" width="299" height="83" style="width:3.450em;height:auto;vertical-align:-0.208em">，它与 <img class="inline-scan" src="../../scans/p0204/i022.png" alt="原书行内记号" width="99" height="64" style="width:1.142em;height:auto;vertical-align:0.000em"> 成正比；另一部分是 <img class="inline-scan" src="../../scans/p0204/i023.png" alt="原书行内记号" width="153" height="62" style="width:1.765em;height:auto;vertical-align:0.012em">，当 <img class="inline-scan" src="../../scans/p0204/i025.png" alt="原书行内记号" width="98" height="64" style="width:1.131em;height:auto;vertical-align:0.012em"> 足够小时，它可以比 <img class="inline-scan" src="../../scans/p0204/i024.png" alt="原书行内记号" width="97" height="64" style="width:1.119em;height:auto;vertical-align:0.012em"> 小任意小。在 <img class="inline-scan" src="../../scans/p0204/i026.png" alt="原书行内记号" width="99" height="80" style="width:1.142em;height:auto;vertical-align:-0.173em"> 的表达式中，起主导作用的线性部分，我们将称之为 <img class="inline-scan" src="../notation/p0204/m015.png" alt="原书行内记号" width="44" height="60" style="width:0.508em;height:auto;vertical-align:-0.200em"> 的 <img class="inline-scan" src="../notation/p0204/m014.png" alt="原书行内记号" width="84" height="81" style="width:0.969em;height:auto;vertical-align:-0.211em">，并记为

[![原书图文，第 179 页](../../scans/p0204/b007.png)](../../scans/p0204/b007.png)

<a id="page-205"></a>

## 第 180 页

[原始扫描页](../../scans/p0205.png)

对于任意可微的 <img class="inline-scan" src="../../scans/p0205/i001.png" alt="原书行内记号" width="362" height="78" style="width:4.217em;height:auto;vertical-align:-0.198em"> 以及固定的 <img class="inline-scan" src="../../scans/p0205/i002.png" alt="原书行内记号" width="40" height="38" style="width:0.466em;height:auto;vertical-align:0.012em">，该微分是 <img class="inline-scan" src="../../scans/p0205/i003.png" alt="原书行内记号" width="284" height="66" style="width:3.309em;height:auto;vertical-align:-0.023em"> 的一个良定义的线性函数。例如，对于函数

[![原书图文，第 180 页](../../scans/p0205/b001.png)](../../scans/p0205/b001.png)

<img class="inline-scan" src="../notation/p0205/expr-cce8f5147a3507.png" alt="原书行内公式" width="237" height="79" style="width:2.761em;height:auto;vertical-align:-0.190em"> 我们有 <img class="inline-scan" src="../notation/p0205/expr-c4d66c8c63db4d.png" alt="原书行内公式" width="976" height="83" style="width:11.371em;height:auto;vertical-align:-0.202em"> 对于特定的函数 <img class="inline-scan" src="../../scans/p0205/i004.png" alt="原书行内记号" width="209" height="57" style="width:2.435em;height:auto;vertical-align:-0.186em">，其导数具有常数值一，我们仅仅有 <img class="inline-scan" src="../../scans/p0205/i005.png" alt="原书行内记号" width="327" height="65" style="width:3.810em;height:auto;vertical-align:-0.012em">因此，当 <img class="inline-scan" src="../notation/p0205/m003.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.004em"> 为自变量时，将 <img class="inline-scan" src="../notation/p0205/m001.png" alt="原书行内记号" width="84" height="64" style="width:0.979em;height:auto;vertical-align:-0.027em"> 记作 <img class="inline-scan" src="../notation/p0205/m002.png" alt="原书行内记号" width="101" height="65" style="width:1.177em;height:auto;vertical-align:-0.004em"> 符合我们的定义；故函数 <img class="inline-scan" src="../notation/p0205/m004.png" alt="原书行内记号" width="303" height="82" style="width:3.530em;height:auto;vertical-align:-0.213em"> 的微分亦可写为

[![原书图文，第 180 页](../../scans/p0205/b002.png)](../../scans/p0205/b002.png)

因变量的增量

[![原书图文，第 180 页](../../scans/p0205/b003.png)](../../scans/p0205/b003.png)

与微分 <img class="inline-scan" src="../../scans/p0205/i014.png" alt="原书行内记号" width="80" height="77" style="width:0.932em;height:auto;vertical-align:-0.198em"> 相差 <img class="inline-scan" src="../../scans/p0205/i015.png" alt="原书行内记号" width="152" height="74" style="width:1.771em;height:auto;vertical-align:-0.163em">，后者一般不为零。例如，对于函数 <img class="inline-scan" src="../../scans/p0205/i016.png" alt="原书行内记号" width="235" height="75" style="width:2.738em;height:auto;vertical-align:-0.186em">，我们有 <img class="inline-scan" src="../../scans/p0205/i017.png" alt="原书行内记号" width="417" height="77" style="width:4.858em;height:auto;vertical-align:-0.175em">，而

[![原书图文，第 180 页](../../scans/p0205/b004.png)](../../scans/p0205/b004.png)

其中 <img class="inline-scan" src="../notation/p0205/m005.png" alt="原书行内记号" width="259" height="65" style="width:3.017em;height:auto;vertical-align:-0.027em"> 我们先前仅以符号形式使用 <img class="inline-scan" src="../notation/p0205/m006.png" alt="原书行内记号" width="193" height="85" style="width:2.249em;height:auto;vertical-align:-0.249em"> 来表示当 <img class="inline-scan" src="../notation/p0205/m008.png" alt="原书行内记号" width="101" height="64" style="width:1.177em;height:auto;vertical-align:-0.028em"> 趋于零时商 <img class="inline-scan" src="../notation/p0205/m007.png" alt="原书行内记号" width="227" height="84" style="width:2.645em;height:auto;vertical-align:-0.249em"> 的极限。根据微分 <img class="inline-scan" src="../notation/p0205/m009.png" alt="原书行内记号" width="84" height="78" style="width:0.979em;height:auto;vertical-align:-0.203em"> 和 <img class="inline-scan" src="../notation/p0205/m010.png" alt="原书行内记号" width="83" height="65" style="width:0.967em;height:auto;vertical-align:-0.040em"> 的当前定义，导数 <img class="inline-scan" src="../../scans/p0205/i020.png" alt="原书行内记号" width="190" height="83" style="width:2.214em;height:auto;vertical-align:-0.221em"> 实际上可以视为 <img class="inline-scan" src="../notation/p0205/m011.png" alt="原书行内记号" width="84" height="78" style="width:0.979em;height:auto;vertical-align:-0.191em"> 与 <img class="inline-scan" src="../notation/p0205/m012.png" alt="原书行内记号" width="102" height="64" style="width:1.188em;height:auto;vertical-align:-0.016em"> 的普通商。然而，此处 <img class="inline-scan" src="../notation/p0205/m013.png" alt="原书行内记号" width="83" height="79" style="width:0.967em;height:auto;vertical-align:-0.214em"> 与 <img class="inline-scan" src="../notation/p0205/m014.png" alt="原书行内记号" width="83" height="64" style="width:0.967em;height:auto;vertical-align:-0.039em"> 已不再以任何意义上是“无限小”的量或“无穷小”；对此类解释将毫无意义。相反，<img class="inline-scan" src="../notation/p0205/m015.png" alt="原书行内记号" width="84" height="80" style="width:0.979em;height:auto;vertical-align:-0.214em"> 和 <img class="inline-scan" src="../notation/p0205/m016.png" alt="原书行内记号" width="85" height="65" style="width:0.990em;height:auto;vertical-align:-0.051em"> 是 <img class="inline-scan" src="../../scans/p0205/i024.png" alt="原书行内记号" width="265" height="64" style="width:3.087em;height:auto;vertical-align:-0.012em"> 的良定义的线性函数，当 <img class="inline-scan" src="../notation/p0205/m017.png" alt="原书行内记号" width="100" height="65" style="width:1.165em;height:auto;vertical-align:-0.016em"> 很大时，它们可能具有较大的数值。那些量的商 <img class="inline-scan" src="../../scans/p0205/i026.png" alt="原书行内记号" width="190" height="83" style="width:2.214em;height:auto;vertical-align:-0.221em"> 与 <img class="inline-scan" src="../../scans/p0205/i027.png" alt="原书行内记号" width="529" height="88" style="width:6.163em;height:auto;vertical-align:-0.291em"> 相等这一事实并无什么值得注意之处。这仅仅是重述定义的同义反复。

[![原书图文，第 180 页](../../scans/p0205/b005.png)](../../scans/p0205/b005.png)

将 <img class="inline-scan" src="../notation/p0205/m018.png" alt="原书行内记号" width="59" height="79" style="width:0.687em;height:auto;vertical-align:-0.203em"> 的增量与微分之间的关系改写为如下形式：

[![原书图文，第 180 页](../../scans/p0205/b006.png)](../../scans/p0205/b006.png)

我们看到，表达式 <img class="inline-scan" src="../notation/p0205/expr-cd844748227c53.png" alt="原书行内公式" width="316" height="81" style="width:3.682em;height:auto;vertical-align:-0.214em"> 作为 <img class="inline-scan" src="../notation/p0205/expr-6a8659528af1d7.png" alt="原书行内公式" width="42" height="65" style="width:0.489em;height:auto;vertical-align:0.019em"> 的函数时，由线性 <img class="inline-scan" src="../notation/p0205/expr-3bf77c0d5c1e23.png" alt="原书行内公式" width="937" height="84" style="width:10.917em;height:auto;vertical-align:-0.238em"> 表示，其误差 <img class="inline-scan" src="../notation/p0205/expr-0c524a3b20394e.png" alt="原书行内公式" width="72" height="65" style="width:0.839em;height:auto;vertical-align:-0.005em"> 与 <img class="inline-scan" src="../notation/p0205/m019.png" alt="原书行内记号" width="41" height="67" style="width:0.478em;height:auto;vertical-align:-0.051em"> 相比任意小，只要 <img class="inline-scan" src="../notation/p0205/m020.png" alt="原书行内记号" width="40" height="64" style="width:0.466em;height:auto;vertical-align:-0.040em"> 充分小。用线性函数 <img class="inline-scan" src="../notation/p0205/expr-a5818e69f2e8f3.png" alt="原书行内公式" width="474" height="85" style="width:5.522em;height:auto;vertical-align:-0.191em"> 近似表示 <img class="inline-scan" src="../notation/p0205/expr-a1830b51e85430.png" alt="原书行内公式" width="316" height="81" style="width:3.682em;height:auto;vertical-align:-0.215em">，在几何上意味着用曲线在点的切线来代替曲线。

[![原书图文，第 180 页](../../scans/p0205/b007.png)](../../scans/p0205/b007.png)

点 <img class="inline-scan" src="../notation/p0205/m021.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:0.007em">（见图 <img class="inline-scan" src="../notation/p0205/m022.png" alt="原书行内记号" width="190" height="79" style="width:2.214em;height:auto;vertical-align:-0.203em"> <img class="inline-scan" src="../../scans/p0205/i029.png" alt="原书行内记号" width="19" height="31" style="width:0.268em;height:auto;vertical-align:0.240em">）。同样地，高阶微分也可按 <img class="inline-scan" src="../../scans/p0205/i030.png" alt="原书行内记号" width="798" height="77" style="width:11.266em;height:auto;vertical-align:-0.268em"> <img class="inline-scan" src="../notation/p0205/m023.png" alt="原书行内记号" width="502" height="75" style="width:7.087em;height:auto;vertical-align:-0.329em"> 等定义，这与莱布尼茨关于高阶导数的记号一致。

<a id="page-206"></a>

## 第 181 页

[原始扫描页](../../scans/p0206.png)

[![原书图文，第 181 页](../../scans/p0206/b001.png)](../../scans/p0206/b001.png)

图 2.31　增量 Δy 与微分 dy。

线性近似：微分学中值定理给出了对“误差”大小更精确的估计，即线性函数（代表切线）与 <img class="inline-scan" src="../../scans/p0206/i002.png" alt="原书行内记号" width="443" height="81" style="width:5.263em;height:auto;vertical-align:-0.202em"> 之间的偏差。

对于介于 <img class="inline-scan" src="../notation/p0206/expr-0cb47161f391d5.png" alt="原书行内公式" width="44" height="40" style="width:0.523em;height:auto;vertical-align:0.008em"> 与 <img class="inline-scan" src="../notation/p0206/expr-644aa4ba2cc8f2.png" alt="原书行内公式" width="207" height="74" style="width:2.459em;height:auto;vertical-align:-0.135em"> 之间的某个 <img class="inline-scan" src="../notation/p0206/expr-bed3745b5c1208.png" alt="原书行内公式" width="39" height="74" style="width:0.463em;height:auto;vertical-align:-0.146em">，我们有

[![原书图文，第 181 页](../../scans/p0206/b002.png)](../../scans/p0206/b002.png)

从而

[![原书图文，第 181 页](../../scans/p0206/b003.png)](../../scans/p0206/b003.png)

如果，如在应用中通常那样，函数 <img class="inline-scan" src="../../scans/p0206/i003.png" alt="原书行内记号" width="171" height="80" style="width:2.032em;height:auto;vertical-align:-0.202em"> 本身具有导数 <img class="inline-scan" src="../../scans/p0206/i004.png" alt="原书行内记号" width="204" height="81" style="width:2.424em;height:auto;vertical-align:-0.190em">，那么通过再次应用中值定理，我们可以发现

[![原书图文，第 181 页](../../scans/p0206/b004.png)](../../scans/p0206/b004.png)

其中 <img class="inline-scan" src="../notation/p0206/m001.png" alt="原书行内记号" width="43" height="61" style="width:0.511em;height:auto;vertical-align:-0.243em"> 介于 <img class="inline-scan" src="../notation/p0206/m002.png" alt="原书行内记号" width="44" height="40" style="width:0.523em;height:auto;vertical-align:0.019em"> 与 <img class="inline-scan" src="../notation/p0206/m003.png" alt="原书行内记号" width="39" height="72" style="width:0.463em;height:auto;vertical-align:-0.124em"> 之间，因此也介于

[![原书图文，第 181 页](../../scans/p0206/b005.png)](../../scans/p0206/b005.png)

<img class="inline-scan" src="../notation/p0206/expr-3355c59557728e.png" alt="原书行内公式" width="44" height="42" style="width:0.523em;height:auto;vertical-align:0.007em"> 与 <img class="inline-scan" src="../notation/p0206/expr-fce0c1162bddbf.png" alt="原书行内公式" width="227" height="74" style="width:2.697em;height:auto;vertical-align:-0.112em">由此得到下式，其中 M 是 f 的二阶导数的绝对值在区间 [x, x + h] 上的任一上界。于是，|εh| 衡量 f(x + h) 与线性函数 f(x) + hf′(x) 的偏差，它不超过 Mh²。当然，除非 f′(x) 恰好为零，只要 h 充分小，Mh² 的量级就远小于 f′(x)h。这样在一个小区间内用一个线性函数逼近一个函数

<a id="page-207"></a>

## 第 182 页

[原始扫描页](../../scans/p0207.png)

这一点对于实际应用和深入研究数学分析都十分重要。以后的章节还将讨论这个问题，并顺便导出更好的估计 |Eₕ| ≤ ½Mh²。

**插值**

[![原书图文，第 182 页](../../scans/p0207/b001.png)](../../scans/p0207/b001.png)

<img class="inline-scan" src="../notation/p0207/m002.png" alt="原书行内记号" width="253" height="78" style="width:2.919em;height:auto;vertical-align:-0.050em"> 一个函数 <img class="inline-scan" src="../notation/p0207/m003.png" alt="原书行内记号" width="152" height="81" style="width:1.754em;height:auto;vertical-align:-0.223em"> 可由数值表来描述，<img class="inline-scan" src="../notation/p0207/m004.png" alt="原书行内记号" width="60" height="84" style="width:0.692em;height:auto;vertical-align:-0.246em"> 通常通过线性插值来确定，其自变量 <img class="inline-scan" src="../notation/p0207/m005.png" alt="原书行内记号" width="46" height="42" style="width:0.531em;height:auto;vertical-align:0.019em"> 介于那些 <img class="inline-scan" src="../notation/p0207/m006.png" alt="原书行内记号" width="59" height="81" style="width:0.681em;height:auto;vertical-align:-0.224em"> 已列出值的自变量之间。这一过程也对应于用线性函数替换函数 <img class="inline-scan" src="../notation/p0207/m007.png" alt="原书行内记号" width="59" height="80" style="width:0.681em;height:auto;vertical-align:-0.212em"> 在……

[![原书图文，第 182 页](../../scans/p0207/b002.png)](../../scans/p0207/b002.png)

区间。在此情况下，线性函数的图形由图 2.32 给出。线性插值。

用割线而非曲线上的切线。例如，若在两点已知 f 的值<img class="inline-scan" src="../notation/p0207/m008.png" alt="原书行内记号" width="43" height="44" style="width:0.496em;height:auto;vertical-align:-0.039em">且<img class="inline-scan" src="../notation/p0207/m009.png" alt="原书行内记号" width="62" height="77" style="width:0.715em;height:auto;vertical-align:-0.178em">我们替换<img class="inline-scan" src="../notation/p0207/m010.png" alt="原书行内记号" width="151" height="83" style="width:1.742em;height:auto;vertical-align:-0.212em">对于中间值<img class="inline-scan" src="../notation/p0207/m011.png" alt="原书行内记号" width="44" height="42" style="width:0.508em;height:auto;vertical-align:-0.004em">通过表达式

[![原书图文，第 182 页](../../scans/p0207/b003.png)](../../scans/p0207/b003.png)

这个表达式是 x 的线性函数，在区间的端点 x = a 和 x = b 处都给出 f 的正确值（见图 2.32）。这里同样可以用微分中值定理估计近似的误差。

有

[![原书图文，第 182 页](../../scans/p0207/b004.png)](../../scans/p0207/b004.png)

由于 ξ₁ 在 a 与 x 之间，它也在 a 与 b 之间；ξ₂ 同样在这一范围内。再次应用微分中值定理，便得到下页的等式。

<a id="page-208"></a>

## 第 183 页

[原始扫描页](../../scans/p0208.png)

微积分则给出

[![原书图文，第 183 页](../../scans/p0208/b001.png)](../../scans/p0208/b001.png)

其中 <img class="inline-scan" src="../notation/p0208/m001.png" alt="原书行内记号" width="43" height="61" style="width:0.501em;height:auto;vertical-align:-0.238em"> 介于 <img class="inline-scan" src="../notation/p0208/m002.png" alt="原书行内记号" width="65" height="81" style="width:0.757em;height:auto;vertical-align:-0.214em"> 与 <img class="inline-scan" src="../notation/p0208/m003.png" alt="原书行内记号" width="66" height="80" style="width:0.769em;height:auto;vertical-align:-0.203em"> 之间，因而也介于 <img class="inline-scan" src="../notation/p0208/m004.png" alt="原书行内记号" width="44" height="44" style="width:0.513em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0208/m005.png" alt="原书行内记号" width="61" height="65" style="width:0.711em;height:auto;vertical-align:-0.028em"> 之间。因此，设 <img class="inline-scan" src="../notation/p0208/m006.png" alt="原书行内记号" width="86" height="61" style="width:1.002em;height:auto;vertical-align:-0.005em"> 为 <img class="inline-scan" src="../notation/p0208/m007.png" alt="原书行内记号" width="122" height="90" style="width:1.421em;height:auto;vertical-align:-0.273em"> 在区间 <img class="inline-scan" src="../notation/p0208/m008.png" alt="原书行内记号" width="196" height="80" style="width:2.284em;height:auto;vertical-align:-0.214em"> 上的一个上界，则可得：再次，<img class="inline-scan" src="../notation/p0208/m009.png" alt="原书行内记号" width="59" height="79" style="width:0.687em;height:auto;vertical-align:-0.190em"> 与其线性逼近的偏差可由区间的长度的平方来估计。

作为数值例子，我们从弧度制的三角函数表中取下列数值

[![原书图文，第 183 页](../../scans/p0208/b002.png)](../../scans/p0208/b002.png)

其中误差不超过 <img class="inline-scan" src="../../scans/p0208/i005.png" alt="原书行内记号" width="284" height="62" style="width:3.309em;height:auto;vertical-align:-0.023em">。若欲推导中间自变量 <img class="inline-scan" src="../../scans/p0208/i006.png" alt="原书行内记号" width="206" height="75" style="width:2.400em;height:auto;vertical-align:-0.163em"> 处的正弦函数值，通过线性插值得到

[![原书图文，第 183 页](../../scans/p0208/b003.png)](../../scans/p0208/b003.png)

对于函数 <a class="formula-context" data-focus="0.25301,0.31273,0.42297,0.48910" href="../../scans/p0208/b003.png" aria-label="在原书图中定位此式">见原式</a>，其一阶导数为 <a class="formula-context" data-focus="0.73445,0.31273,0.92642,0.48910" href="../../scans/p0208/b003.png" aria-label="在原书图中定位此式">见原式</a>，二阶导数为 <img class="inline-scan" src="../notation/p0208/m010.png" alt="原书行内记号" width="945" height="83" style="width:11.010em;height:auto;vertical-align:-0.203em">。显然，<img class="inline-scan" src="../notation/p0208/m011.png" alt="原书行内记号" width="408" height="89" style="width:4.753em;height:auto;vertical-align:-0.284em">，因此由线性插值法求得的 <img class="inline-scan" src="../notation/p0208/m012.png" alt="原书行内记号" width="306" height="64" style="width:3.565em;height:auto;vertical-align:-0.040em"> 的误差不会超过 <img class="inline-scan" src="../notation/p0208/m013.png" alt="原书行内记号" width="754" height="94" style="width:8.784em;height:auto;vertical-align:-0.214em">。在此误差估计中，还必须加上因查表值舍入及插值过程引起的可能误差。

我们可以将线性插值所得的值与用其在……处的切线代替正弦曲线所得的值进行比较。

[![原书图文，第 183 页](../../scans/p0208/b005.png)](../../scans/p0208/b005.png)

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

是以下问题的解：<img class="inline-scan" src="../../scans/p0212/i001.png" alt="原书行内记号" width="369" height="87" style="width:4.258em;height:auto;vertical-align:-0.265em"> 确定一个函数 <img class="inline-scan" src="../notation/p0212/m001.png" alt="原书行内记号" width="149" height="81" style="width:1.824em;height:auto;vertical-align:-0.237em">，使得

[![原书图文，第 187 页](../../scans/p0212/b001.png)](../../scans/p0212/b001.png)

这个问题要求我们逆转求导的过程。在数学的许多部分中都会出现这类逆问题，而我们此前已发现，逆问题是生成新概念的一种富有成效的数学方法。（例如，自然数概念的初次扩展源于对某些算术基本运算求逆的愿望。同样，通过对已知函数求逆，也获得了新的函数类。）

任何满足 <img class="inline-scan" src="../../scans/p0212/i003.png" alt="原书行内记号" width="433" height="81" style="width:4.996em;height:auto;vertical-align:-0.208em"> 的函数 <img class="inline-scan" src="../../scans/p0212/i002.png" alt="原书行内记号" width="147" height="79" style="width:1.696em;height:auto;vertical-align:-0.208em"> 称为原函数。

[![原书图文，第 187 页](../../scans/p0212/b002.png)](../../scans/p0212/b002.png)

<img class="inline-scan" src="../notation/p0212/m002.png" alt="原书行内记号" width="232" height="82" style="width:2.677em;height:auto;vertical-align:-0.224em"> 或简称为原函数 <img class="inline-scan" src="../notation/p0212/m003.png" alt="原书行内记号" width="258" height="82" style="width:2.977em;height:auto;vertical-align:-0.224em">；这种术语暗示 <img class="inline-scan" src="../notation/p0212/m004.png" alt="原书行内记号" width="458" height="83" style="width:5.285em;height:auto;vertical-align:-0.224em"> 是由 <img class="inline-scan" src="../notation/p0212/m005.png" alt="原书行内记号" width="169" height="82" style="width:1.950em;height:auto;vertical-align:-0.224em"> 导出的。然而，求导的逆运算或寻找原函数的问题，乍看之下与积分问题有着截然不同的性质。不过，微积分基本定理的第一部分断言如下：

[![原书图文，第 187 页](../../scans/p0212/b003.png)](../../scans/p0212/b003.png)

每一个不定积分 <img class="inline-scan" src="../notation/p0212/m006.png" alt="原书行内记号" width="971" height="88" style="width:11.890em;height:auto;vertical-align:-0.287em"> 原函数 <img class="inline-scan" src="../notation/p0212/m007.png" alt="原书行内记号" width="248" height="85" style="width:3.037em;height:auto;vertical-align:-0.250em"> 然而，这一结果并未完全解决寻找原函数的问题。因为我们尚未知道是否已找到该问题的全部解。关于原函数全体集合的问题，由下述定理给出答案，该定理有时被称为微积分基本定理的第二部分。两个原函数之差 <img class="inline-scan" src="../notation/p0212/m008.png" alt="原书行内记号" width="175" height="82" style="width:2.143em;height:auto;vertical-align:-0.237em"> 与 <img class="inline-scan" src="../notation/p0212/m009.png" alt="原书行内记号" width="287" height="81" style="width:3.514em;height:auto;vertical-align:-0.224em"> 是同一个函数 <img class="inline-scan" src="../notation/p0212/m010.png" alt="原书行内记号" width="235" height="82" style="width:2.878em;height:auto;vertical-align:-0.237em">，则它总是 <img class="inline-scan" src="../notation/p0212/m011.png" alt="原书行内记号" width="44" height="44" style="width:0.539em;height:auto;vertical-align:-0.028em"> 常数。

[![原书图文，第 187 页](../../scans/p0212/b004.png)](../../scans/p0212/b004.png)

因此，从任何一个原函数 <img class="inline-scan" src="../../scans/p0212/i010.png" alt="原书行内记号" width="270" height="80" style="width:3.306em;height:auto;vertical-align:-0.233em"> 可以得到所有的其他函数。

[![原书图文，第 187 页](../../scans/p0212/b005.png)](../../scans/p0212/b005.png)

通过适当选取常数 <img class="inline-scan" src="../../scans/p0212/i011.png" alt="原书行内记号" width="53" height="43" style="width:0.649em;height:auto;vertical-align:-0.012em">，反之，对于常数 <a class="formula-context" data-focus="0.13911,0.00086,0.15329,0.49086" href="../../scans/p0212/b006.png" aria-label="在原书图中定位此式">见原式</a> 的每一个值，表达式 <img class="inline-scan" src="../notation/p0212/expr-a95426a44a0e6a.png" alt="原书行内公式" width="613" height="82" style="width:7.506em;height:auto;vertical-align:-0.213em"> 表示 <img class="inline-scan" src="../notation/p0212/expr-dc45440f3df975.png" alt="原书行内公式" width="44" height="45" style="width:0.539em;height:auto;vertical-align:-0.030em"> 原函数。

[![原书图文，第 187 页](../../scans/p0212/b006.png)](../../scans/p0212/b006.png)

显然，对于常数 <img class="inline-scan" src="../../scans/p0212/i013.png" alt="原书行内记号" width="36" height="42" style="width:0.415em;height:auto;vertical-align:-0.012em"> 的任意值，只要 <img class="inline-scan" src="../../scans/p0212/i015.png" alt="原书行内记号" width="147" height="79" style="width:1.696em;height:auto;vertical-align:-0.185em"> 本身是原函数，那么 <img class="inline-scan" src="../../scans/p0212/i014.png" alt="原书行内记号" width="311" height="79" style="width:3.588em;height:auto;vertical-align:-0.208em"> 也就是原函数。因为我们有

[![原书图文，第 187 页](../../scans/p0212/b007.png)](../../scans/p0212/b007.png)

<a id="page-213"></a>

## 第 188 页

[原始扫描页](../../scans/p0213.png)

[![原书图文，第 188 页](../../scans/p0213/b001.png)](../../scans/p0213/b001.png)

因此，要完成我们定理的证明，只需证明两个原函数 <img class="inline-scan" src="../notation/p0213/m001.png" alt="原书行内记号" width="175" height="83" style="width:2.039em;height:auto;vertical-align:-0.249em"> 和 <img class="inline-scan" src="../notation/p0213/m002.png" alt="原书行内记号" width="172" height="82" style="width:2.004em;height:auto;vertical-align:-0.226em"> 之差恒为常数。为此，我们考虑它们的差

[![原书图文，第 188 页](../../scans/p0213/b002.png)](../../scans/p0213/b002.png)

然而，我们在 [第 178 页](chapter-02.md#page-203) 页通过微分学的中值定理证明了：若一函数在某一区间内处处导数为零，则该函数为常数。因此，<img class="inline-scan" src="../../scans/p0213/i002.png" alt="原书行内记号" width="150" height="80" style="width:1.748em;height:auto;vertical-align:-0.210em"> 为常数 <img class="inline-scan" src="../../scans/p0213/i003.png" alt="原书行内记号" width="54" height="54" style="width:0.629em;height:auto;vertical-align:-0.163em">，定理得证。

结合上述两部分，我们现在可以表述如下：

[![原书图文，第 188 页](../../scans/p0213/b003.png)](../../scans/p0213/b003.png)

微积分基本定理。每一个由连续函数 <img class="inline-scan" src="../../scans/p0213/i005.png" alt="原书行内记号" width="151" height="80" style="width:1.849em;height:auto;vertical-align:-0.220em"> 给出的原函数 <img class="inline-scan" src="../../scans/p0213/i004.png" alt="原书行内记号" width="337" height="80" style="width:4.127em;height:auto;vertical-align:-0.233em"> 都可以表示为

[![原书图文，第 188 页](../../scans/p0213/b004.png)](../../scans/p0213/b004.png)

其中 <img class="inline-scan" src="../notation/p0213/m004.png" alt="原书行内记号" width="38" height="44" style="width:0.465em;height:auto;vertical-align:-0.054em"> 与 <img class="inline-scan" src="../notation/p0213/m005.png" alt="原书行内记号" width="42" height="44" style="width:0.514em;height:auto;vertical-align:-0.042em"> 为常数，反之，对任意选取的 <img class="inline-scan" src="../notation/p0213/m006.png" alt="原书行内记号" width="43" height="45" style="width:0.527em;height:auto;vertical-align:-0.077em"> 与 <img class="inline-scan" src="../notation/p0213/m007.png" alt="原书行内记号" width="37" height="44" style="width:0.453em;height:auto;vertical-align:-0.065em"> 的常数值，<img class="inline-scan" src="../notation/p0213/m008.png" alt="原书行内记号" width="380" height="87" style="width:4.653em;height:auto;vertical-align:-0.310em"> 该表达式始终表示 <img class="inline-scan" src="../notation/p0213/m009.png" alt="原书行内记号" width="43" height="44" style="width:0.527em;height:auto;vertical-align:-0.041em"> 原函数。

[![原书图文，第 188 页](../../scans/p0213/b005.png)](../../scans/p0213/b005.png)

**记号**　人们也许会猜想，通常可以略去常数 c，因为改变下限 a 只会使原函数增加一个常数。依这种想法，所有原函数都可由不定积分得到。但若略去 c，常常就无法得到所有原函数。以 f(x) = 0 为例，不论下限如何选取，不定积分总是零，而任何常数却都是 f(x) = 0 的原函数。再看函数 f(x) = √x，它只对非负的 x 有定义。其不定积分为

[![原书图文，第 188 页](../../scans/p0213/b006.png)](../../scans/p0213/b006.png)

可见，无论怎样选取下限 a，不定积分 ϕ(x) 都只能由 (2/3)x<sup>3/2</sup> 加上一个非正的常数 −(2/3)a<sup>3/2</sup> 得到。然而，像 (2/3)x<sup>3/2</sup> + 1 这样的函数也是 √x 的原函数。因此，原函数的一般表达式中不能略去任意的加法常数。

[![原书图文，第 188 页](../../scans/p0213/b007.png)](../../scans/p0213/b007.png)

只要 <img class="inline-scan" src="../../scans/p0213/i023.png" alt="原书行内记号" width="34" height="35" style="width:0.464em;height:auto;vertical-align:-0.027em"> 位于定义域外，<img class="inline-scan" src="../../scans/p0213/i022.png" alt="原书行内记号" width="22" height="31" style="width:0.300em;height:auto;vertical-align:0.259em"> 就……

<a id="page-214"></a>

## 第 189 页

[原始扫描页](../../scans/p0214.png)

我们所得出的关系表明，应当扩展不定积分的概念，使其包含所有的原函数。

[![原书图文，第 189 页](../../scans/p0214/b001.png)](../../scans/p0214/b001.png)

此后，我们将把形如<a class="formula-context" data-focus="0.81663,0.00000,0.97478,0.33490" href="../../scans/p0214/b001.png" aria-label="在原书图中定位此式">见原式</a><a class="formula-context" data-focus="0.01185,0.50115,0.19507,0.83560" href="../../scans/p0214/b001.png" aria-label="在原书图中定位此式">见原式</a>不定积分的<img class="inline-scan" src="../notation/p0214/expr-40629cb0063130.png" alt="原书行内公式" width="480" height="81" style="width:5.760em;height:auto;vertical-align:-0.196em">将<img class="inline-scan" src="../notation/p0214/expr-b8e28345f3a295.png" alt="原书行内公式" width="83" height="44" style="width:0.996em;height:auto;vertical-align:-0.016em">不能将原函数与不定积分加以区分。尽管如此，若读者要正确理解这些概念之间的相互关系，就必须牢记：最初，积分与微分求逆是两回事，而正是了解它们之间的关系，才赋予我们将“不定积分”这一术语用于原函数的权利。

通常使用一种若不加以说明便不够清晰的记号：我们写下

[![原书图文，第 189 页](../../scans/p0214/b002.png)](../../scans/p0214/b002.png)

当我们意指函数 <img class="inline-scan" src="../notation/p0214/m001.png" alt="原书行内记号" width="148" height="81" style="width:1.758em;height:auto;vertical-align:-0.241em"> 具有如下形式时，即对于适定的常数 <img class="inline-scan" src="../notation/p0214/m002.png" alt="原书行内记号" width="37" height="44" style="width:0.440em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0214/m003.png" alt="原书行内记号" width="61" height="55" style="width:0.725em;height:auto;vertical-align:-0.158em">，省略上限 <img class="inline-scan" src="../notation/p0214/m004.png" alt="原书行内记号" width="63" height="57" style="width:0.749em;height:auto;vertical-align:-0.182em">、下限 <img class="inline-scan" src="../../scans/p0214/i003.png" alt="原书行内记号" width="42" height="42" style="width:0.499em;height:auto;vertical-align:-0.012em"> 以及加法常数 <img class="inline-scan" src="../../scans/p0214/i004.png" alt="原书行内记号" width="34" height="41" style="width:0.404em;height:auto;vertical-align:-0.012em">，并用字母 <img class="inline-scan" src="../../scans/p0214/i005.png" alt="原书行内记号" width="43" height="39" style="width:0.511em;height:auto;vertical-align:0.024em"> 表示积分变量。严格来说，当然，在积分变量与上限 <img class="inline-scan" src="../../scans/p0214/i006.png" alt="原书行内记号" width="42" height="38" style="width:0.499em;height:auto;vertical-align:0.012em">（它是 <img class="inline-scan" src="../../scans/p0214/i007.png" alt="原书行内记号" width="164" height="77" style="width:1.949em;height:auto;vertical-align:-0.214em"> 中的自变量）使用同一个字母表示时，存在轻微的不一致性。在使用时

[![原书图文，第 189 页](../../scans/p0214/b003.png)](../../scans/p0214/b003.png)

符号 <img class="inline-scan" src="../notation/p0214/expr-ba77bc714deb6c.png" alt="原书行内公式" width="307" height="91" style="width:3.648em;height:auto;vertical-align:-0.289em"> 我们绝不能忽视与之相关的歧义性，即该符号始终表示一个

[![原书图文，第 189 页](../../scans/p0214/b004.png)](../../scans/p0214/b004.png)

仅关于原函数的。公式 <img class="inline-scan" src="../notation/p0214/expr-ee2160b9ecdc84.png" alt="原书行内公式" width="574" height="93" style="width:6.820em;height:auto;vertical-align:-0.314em"> 仅仅是书写关系的一种符号方式。

[![原书图文，第 189 页](../../scans/p0214/b005.png)](../../scans/p0214/b005.png)

<img class="inline-scan" src="../notation/p0214/m005.png" alt="原书行内记号" width="58" height="44" style="width:0.703em;height:auto;vertical-align:-0.017em"> 原函数在计算定积分中的应用 假设已知函数 <img class="inline-scan" src="../notation/p0214/expr-d1303bc86bd587.png" alt="原书行内公式" width="297" height="81" style="width:3.529em;height:auto;vertical-align:-0.171em"> 的一个原函数 <img class="inline-scan" src="../../scans/p0214/i010.png" alt="原书行内记号" width="145" height="79" style="width:1.723em;height:auto;vertical-align:-0.214em">，并且我们想要计算定积分 <a class="formula-context" data-focus="0.82052,0.10546,0.96757,0.30626" href="../../scans/p0214/b006.png" aria-label="在原书图中定位此式">见原式</a>。我们知道不定积分

[![原书图文，第 189 页](../../scans/p0214/b006.png)](../../scans/p0214/b006.png)

<a id="page-215"></a>

## 第 190 页

[原始扫描页](../../scans/p0215.png)

它也是 <img class="inline-scan" src="../../scans/p0215/i001.png" alt="原书行内记号" width="173" height="79" style="width:2.118em;height:auto;vertical-align:-0.220em"> 的原函数，因此只能与 <img class="inline-scan" src="../../scans/p0215/i002.png" alt="原书行内记号" width="149" height="81" style="width:1.824em;height:auto;vertical-align:-0.208em"> 相差一个加法常数。因此

[![原书图文，第 190 页](../../scans/p0215/b001.png)](../../scans/p0215/b001.png)

并且加法常数 <img class="inline-scan" src="../../scans/p0215/i003.png" alt="原书行内记号" width="36" height="42" style="width:0.441em;height:auto;vertical-align:-0.024em"> 可以立即确定，因为不定

[![原书图文，第 190 页](../../scans/p0215/b002.png)](../../scans/p0215/b002.png)

积分 <a class="formula-context" data-focus="0.13096,0.15185,0.35499,0.39088" href="../../scans/p0215/b002.png" aria-label="在原书图中定位此式">见原式</a> 在 <img class="inline-scan" src="../notation/p0215/expr-f596499858973f.png" alt="原书行内公式" width="229" height="50" style="width:2.804em;height:auto;vertical-align:-0.028em"> 处必须取值为零。因此，我们得到 <a class="formula-context" data-focus="0.18164,0.51263,0.48040,0.75165" href="../../scans/p0215/b002.png" aria-label="在原书图中定位此式">见原式</a>，由此推出 <img class="inline-scan" src="../notation/p0215/expr-dfc69a10a0417e.png" alt="原书行内公式" width="390" height="81" style="width:4.776em;height:auto;vertical-align:-0.189em"> 和 <a class="formula-context" data-focus="0.89201,0.51263,0.98890,0.75165" href="../../scans/p0215/b002.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0215/m001.png" alt="原书行内记号" width="452" height="83" style="width:5.650em;height:auto;vertical-align:-0.267em">。特别地，对于数值 <img class="inline-scan" src="../notation/p0215/m002.png" alt="原书行内记号" width="212" height="66" style="width:2.650em;height:auto;vertical-align:-0.029em">，我们有基本公式

[![原书图文，第 190 页](../../scans/p0215/b003.png)](../../scans/p0215/b003.png)

因此，若 F(x) 是连续函数 f(x) 的任意原函数，则 f(x) 自 a 到 b 的定积分等于差值 F(b) − F(a)。如果我们采用关系式 <a class="formula-context" data-focus="0.36216,0.66268,0.53756,0.73490" href="../../scans/p0215/b003.png" aria-label="在原书图中定位此式">见原式</a>，那么基本定理的这一推论可以写成如下形式：此时 <img class="inline-scan" src="../../scans/p0215/i004.png" alt="原书行内记号" width="147" height="79" style="width:1.800em;height:auto;vertical-align:-0.233em"> 可以是任何具有连续导数 <img class="inline-scan" src="../../scans/p0215/i005.png" alt="原书行内记号" width="190" height="82" style="width:2.327em;height:auto;vertical-align:-0.233em"> 的函数，并且我们采用具有启发性的符号记号 <img class="inline-scan" src="../../scans/p0215/i006.png" alt="原书行内记号" width="279" height="80" style="width:3.416em;height:auto;vertical-align:-0.196em">。

[![原书图文，第 190 页](../../scans/p0215/b004.png)](../../scans/p0215/b004.png)

莱布尼茨的 <img class="inline-scan" src="../notation/p0215/m008.png" alt="原书行内记号" width="277" height="84" style="width:3.327em;height:auto;vertical-align:-0.257em">。

在应用我们的规则时，我们常用竖线来表示端点处值的差，写作

[![原书图文，第 190 页](../../scans/p0215/b005.png)](../../scans/p0215/b005.png)

我们可以将 <img class="inline-scan" src="../../scans/p0215/i007.png" alt="原书行内记号" width="134" height="79" style="width:1.641em;height:auto;vertical-align:-0.245em"> 写成如下形式：

[![原书图文，第 190 页](../../scans/p0215/b006.png)](../../scans/p0215/b006.png)

回顾函数在区间 [第 141 页](chapter-02.md#page-166)， 上平均值的定义，此时规则指出：由点 <img class="inline-scan" src="../notation/p0215/m011.png" alt="原书行内记号" width="44" height="44" style="width:0.550em;height:auto;vertical-align:-0.030em"> 和 <img class="inline-scan" src="../notation/p0215/m012.png" alt="原书行内记号" width="42" height="64" style="width:0.525em;height:auto;vertical-align:-0.030em"> 构造的函数 <img class="inline-scan" src="../notation/p0215/m010.png" alt="原书行内记号" width="148" height="81" style="width:1.850em;height:auto;vertical-align:-0.243em"> 的差商，等于函数 <img class="inline-scan" src="../../scans/p0215/i012.png" alt="原书行内记号" width="238" height="79" style="width:2.975em;height:auto;vertical-align:-0.213em"> 在端点为 <img class="inline-scan" src="../notation/p0215/m013.png" alt="原书行内记号" width="43" height="45" style="width:0.527em;height:auto;vertical-align:-0.042em"> 和 <img class="inline-scan" src="../notation/p0215/m014.png" alt="原书行内记号" width="63" height="66" style="width:0.771em;height:auto;vertical-align:-0.042em"> 的区间上的导数的算术平均值。当我们考虑直线上质点的运动时，我们称距离的变化 <img class="inline-scan" src="../../scans/p0215/i014.png" alt="原书行内记号" width="34" height="43" style="width:0.416em;height:auto;vertical-align:-0.024em"> 除以时间的变化 <img class="inline-scan" src="../../scans/p0215/i015.png" alt="原书行内记号" width="25" height="51" style="width:0.306em;height:auto;vertical-align:0.024em">。

<a id="page-216"></a>

## 第 191 页

[原始扫描页](../../scans/p0216.png)

[![原书图文，第 191 页](../../scans/p0216/b001.png)](../../scans/p0216/b001.png)

“平均速度”。我们现在看到，确实 <img class="inline-scan" src="../notation/p0216/m001.png" alt="原书行内记号" width="204" height="87" style="width:2.448em;height:auto;vertical-align:-0.257em"> 正是给定时间区间内速度 <img class="inline-scan" src="../../scans/p0216/i001.png" alt="原书行内记号" width="169" height="84" style="width:2.028em;height:auto;vertical-align:-0.216em"> 的平均值，前提是 <img class="inline-scan" src="../../scans/p0216/i002.png" alt="原书行内记号" width="24" height="51" style="width:0.288em;height:auto;vertical-align:-0.024em"> 为形成该平均值时所采用的自变量。

[![原书图文，第 191 页](../../scans/p0216/b002.png)](../../scans/p0216/b002.png)

**两个中值定理之间的关系**

公式

[![原书图文，第 191 页](../../scans/p0216/b003.png)](../../scans/p0216/b003.png)

这一公式适用于任意连续函数 f 及其任一原函数 F，也清楚地表明了积分中值定理（第 141 页）与微分中值定理（第 173 页）之间的关系。对式 (33) 应用积分中值定理，得到

[![原书图文，第 191 页](../../scans/p0216/b004.png)](../../scans/p0216/b004.png)

因为 F 是 f 的原函数，所以可以用 F′(ξ) 代替 f(ξ)，从而得到函数 F 的微分中值定理。当然，这里要求 F 的导数连续，比微分中值定理的要求要强。后者只要求导数存在。

[![原书图文，第 191 页](../../scans/p0216/b005.png)](../../scans/p0216/b005.png)

在第三章中，我们将广泛利用基本定理来计算积分。就现在而言，我们举例说明一种基于公式  的方法。

[![原书图文，第 191 页](../../scans/p0216/b006.png)](../../scans/p0216/b006.png)

通过一些例子。

在 [第 163 页](chapter-02.md#page-188) 中我们导出了公式

[![原书图文，第 191 页](../../scans/p0216/b007.png)](../../scans/p0216/b007.png)

对于正整数 <img class="inline-scan" src="../notation/p0216/m010.png" alt="原书行内记号" width="62" height="44" style="width:0.744em;height:auto;vertical-align:-0.029em">，该公式实际上是二项式定理的一个平凡推论，因为

[![原书图文，第 191 页](../../scans/p0216/b008.png)](../../scans/p0216/b008.png)

<a id="page-217"></a>

## 第 192 页

[原始扫描页](../../scans/p0217.png)

在 <img class="inline-scan" src="../notation/p0217/m001.png" alt="原书行内记号" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.040em"> 与 <img class="inline-scan" src="../notation/p0217/m002.png" alt="原书行内记号" width="42" height="65" style="width:0.489em;height:auto;vertical-align:-0.040em"> 之间积分，我们得到

[![原书图文，第 192 页](../../scans/p0217/b001.png)](../../scans/p0217/b001.png)

将 <img class="inline-scan" src="../notation/p0217/m003.png" alt="原书行内记号" width="63" height="43" style="width:0.734em;height:auto;vertical-align:-0.016em"> 记为 <img class="inline-scan" src="../notation/p0217/m004.png" alt="原书行内记号" width="200" height="62" style="width:2.330em;height:auto;vertical-align:-0.028em">，我们便得到关于整数 <img class="inline-scan" src="../../scans/p0217/i002.png" alt="原书行内记号" width="248" height="74" style="width:2.889em;height:auto;vertical-align:-0.163em"> 的公式。该积分 <img class="inline-scan" src="../notation/p0217/m005.png" alt="原书行内记号" width="92" height="56" style="width:1.072em;height:auto;vertical-align:0.008em"> 表达式的推导比 [第 131 页](chapter-02.md#page-156) 中给出的更为简单，后者基于对区间 <img class="inline-scan" src="../../scans/p0217/i005.png" alt="原书行内记号" width="203" height="77" style="width:2.365em;height:auto;vertical-align:-0.198em"> 的几何分割；此外，结果现在实际上更为一般，因为我们不再需要假设

[![原书图文，第 192 页](../../scans/p0217/b002.png)](../../scans/p0217/b002.png)

<img class="inline-scan" src="../notation/p0217/m006.png" alt="原书行内记号" width="42" height="43" style="width:0.489em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0217/m007.png" alt="原书行内记号" width="42" height="63" style="width:0.489em;height:auto;vertical-align:-0.028em"> 为正。

公式

[![原书图文，第 192 页](../../scans/p0217/b003.png)](../../scans/p0217/b003.png)

在 [第 165 页](chapter-02.md#page-190) 页通过应用三角函数的加法公式并利用 <a class="formula-context" data-focus="0.39481,0.43142,0.62822,0.53706" href="../../scans/p0217/b003.png" aria-label="在原书图中定位此式">见原式</a> 得到。积分后我们立即得到。再次，从基本定理推导积分公式比从定积分作为和的极限的定义出发更为简单。

### 补充 连续函数定积分的存在性 {#chapter-02-s10}

[![补充 连续函数定积分的存在性](../../scans/p0217/b004.png)](../../scans/p0217/b004.png)

[![原书图文，第 192 页](../../scans/p0217/b005.png)](../../scans/p0217/b005.png)

我们尚未证明这样一个事实：函数 <img class="inline-scan" src="../../scans/p0217/i006.png" alt="原书行内记号" width="150" height="79" style="width:1.748em;height:auto;vertical-align:-0.186em"> 的积分。

[![原书图文，第 192 页](../../scans/p0217/b006.png)](../../scans/p0217/b006.png)

在界限之间<img class="inline-scan" src="../notation/p0217/expr-e7c0b4e1a71150.png" alt="原书行内公式" width="44" height="44" style="width:0.513em;height:auto;vertical-align:-0.028em">且<img class="inline-scan" src="../notation/p0217/expr-6cfe4f267bb34e.png" alt="原书行内公式" width="323" height="80" style="width:3.763em;height:auto;vertical-align:-0.203em">存在，只要<img class="inline-scan" src="../notation/p0217/expr-e8cfa9b204b595.png" alt="原书行内公式" width="151" height="81" style="width:1.759em;height:auto;vertical-align:-0.214em">在闭区间上是连续的<img class="inline-scan" src="../../scans/p0217/i007.png" alt="原书行内记号" width="192" height="77" style="width:2.237em;height:auto;vertical-align:-0.175em">证明将主要基于一致

[![原书图文，第 192 页](../../scans/p0217/b007.png)](../../scans/p0217/b007.png)

<img class="inline-scan" src="../notation/p0217/expr-9185814c08ac59.png" alt="原书行内公式" width="152" height="79" style="width:1.771em;height:auto;vertical-align:-0.191em"> 的连续性（参见 [第 41 页](chapter-01.md#page-66)）：对任意给定的正数 <img class="inline-scan" src="../notation/p0217/expr-ca52c7c46b9fee.png" alt="原书行内公式" width="31" height="36" style="width:0.361em;height:auto;vertical-align:0.019em">，<a class="formula-context" data-focus="0.96488,0.00000,0.97554,1.00000" href="../../scans/p0217/b007.png" aria-label="在原书图中定位此式">见原式</a> 在区间内任意两点 <img class="inline-scan" src="../notation/p0217/m012.png" alt="原书行内记号" width="39" height="73" style="width:0.454em;height:auto;vertical-align:-0.121em"> 和 <img class="inline-scan" src="../notation/p0217/m013.png" alt="原书行内记号" width="42" height="61" style="width:0.489em;height:auto;vertical-align:-0.226em"> 处的值之差的绝对值小于 <img class="inline-scan" src="../notation/p0217/m014.png" alt="原书行内记号" width="30" height="35" style="width:0.350em;height:auto;vertical-align:0.007em">，当且仅当 <img class="inline-scan" src="../notation/p0217/m015.png" alt="原书行内记号" width="39" height="73" style="width:0.454em;height:auto;vertical-align:-0.121em"> 和 <img class="inline-scan" src="../notation/p0217/m016.png" alt="原书行内记号" width="43" height="61" style="width:0.501em;height:auto;vertical-align:-0.226em"> 彼此足够接近时成立，其接近程度仅依赖于 <img class="inline-scan" src="../../scans/p0217/i010.png" alt="原书行内记号" width="32" height="36" style="width:0.373em;height:auto;vertical-align:0.035em">，而与 <img class="inline-scan" src="../../scans/p0217/i011.png" alt="原书行内记号" width="166" height="81" style="width:1.934em;height:auto;vertical-align:-0.221em"> 无关；换言之，存在一个

[![原书图文，第 192 页](../../scans/p0217/b008.png)](../../scans/p0217/b008.png)

一致模 <img class="inline-scan" src="../notation/p0217/expr-2e724dfefcd10b.png" alt="原书行内公式" width="128" height="81" style="width:1.491em;height:auto;vertical-align:-0.191em">，使得 <img class="inline-scan" src="../notation/p0217/expr-93aa3851852788.png" alt="原书行内公式" width="615" height="89" style="width:7.165em;height:auto;vertical-align:-0.296em">，对于任何 <img class="inline-scan" src="../notation/p0217/expr-fa250315e64937.png" alt="原书行内公式" width="132" height="82" style="width:1.538em;height:auto;vertical-align:-0.203em"> 值，只要 <img class="inline-scan" src="../notation/p0217/expr-fc737e87e5b4fe.png" alt="原书行内公式" width="168" height="79" style="width:1.957em;height:auto;vertical-align:-0.168em"> 满足 <img class="inline-scan" src="../notation/p0217/expr-dd1d4a080047fe.png" alt="原书行内公式" width="437" height="83" style="width:5.091em;height:auto;vertical-align:-0.215em">。

<a id="page-218"></a>

## 第 193 页

[原始扫描页](../../scans/p0218.png)

作为积分的极限和定义，要求我们将区间 <img class="inline-scan" src="../notation/p0218/m001.png" alt="原书行内记号" width="168" height="79" style="width:1.957em;height:auto;vertical-align:-0.179em"> 通过逐点 <img class="inline-scan" src="../notation/p0218/m003.png" alt="原书行内记号" width="502" height="66" style="width:5.849em;height:auto;vertical-align:-0.238em"> 分割为 <img class="inline-scan" src="../notation/p0218/m002.png" alt="原书行内记号" width="42" height="43" style="width:0.489em;height:auto;vertical-align:-0.005em"> 部分，其中

[![原书图文，第 193 页](../../scans/p0218/b001.png)](../../scans/p0218/b001.png)

<a class="formula-context" data-focus="0.01084,0.00000,0.19569,1.00000" href="../../scans/p0218/b001.png" aria-label="在原书图中定位此式">见原式</a> 与 <a class="formula-context" data-focus="0.31119,0.00000,0.45269,1.00000" href="../../scans/p0218/b001.png" aria-label="在原书图中定位此式">见原式</a> …… <img class="inline-scan" src="../notation/p0218/expr-e6604dbe3d9a90.png" alt="原书行内公式" width="191" height="74" style="width:2.225em;height:auto;vertical-align:-0.203em"> 设 <img class="inline-scan" src="../notation/p0218/expr-ba7418f3ccf75c.png" alt="原书行内公式" width="85" height="80" style="width:0.990em;height:auto;vertical-align:-0.203em"> 为 <img class="inline-scan" src="../../scans/p0218/i003.png" alt="原书行内记号" width="167" height="78" style="width:1.946em;height:auto;vertical-align:-0.186em"> 的一种特定划分，该划分由 <img class="inline-scan" src="../../scans/p0218/i004.png" alt="原书行内记号" width="39" height="41" style="width:0.454em;height:auto;vertical-align:0.000em"> 个小区间组成。细分的粗糙程度将由最大子区间的长度来衡量。

[![原书图文，第 193 页](../../scans/p0218/b002.png)](../../scans/p0218/b002.png)

所得的细胞，即上述数量中的最大值。<a class="formula-context" data-focus="0.75604,0.00000,0.98427,1.00000" href="../../scans/p0218/b002.png" aria-label="在原书图中定位此式">见原式</a>我们将称之为“张”的<img class="inline-scan" src="../../scans/p0218/i005.png" alt="原书行内记号" width="101" height="76" style="width:1.177em;height:auto;vertical-align:-0.210em">由于一致连续性，同一格中任意两点的函数值之差小于<img class="inline-scan" src="../../scans/p0218/i008.png" alt="原书行内记号" width="32" height="36" style="width:0.373em;height:auto;vertical-align:0.012em">一旦跨度为<img class="inline-scan" src="../../scans/p0218/i009.png" alt="原书行内记号" width="83" height="76" style="width:0.967em;height:auto;vertical-align:-0.198em">小于<img class="inline-scan" src="../../scans/p0218/i010.png" alt="原书行内记号" width="311" height="79" style="width:3.623em;height:auto;vertical-align:-0.186em">基于细分的逼近和<img class="inline-scan" src="../../scans/p0218/i011.png" alt="原书行内记号" width="83" height="75" style="width:0.967em;height:auto;vertical-align:-0.198em">是通过选取一个值而获得的<img class="inline-scan" src="../notation/p0218/m004.png" alt="原书行内记号" width="60" height="81" style="width:0.699em;height:auto;vertical-align:-0.225em">在每个单元格中<img class="inline-scan" src="../../scans/p0218/i013.png" alt="原书行内记号" width="283" height="81" style="width:3.297em;height:auto;vertical-align:-0.221em">并且构成

[![原书图文，第 193 页](../../scans/p0218/b003.png)](../../scans/p0218/b003.png)

我们必须证明，对于一系列划分 <img class="inline-scan" src="../../scans/p0218/i014.png" alt="原书行内记号" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.221em">，当其跨度趋于零时，和 <img class="inline-scan" src="../../scans/p0218/i015.png" alt="原书行内记号" width="84" height="76" style="width:0.979em;height:auto;vertical-align:-0.210em"> 收敛于某个极限，我们将称该极限为……

[![原书图文，第 193 页](../../scans/p0218/b004.png)](../../scans/p0218/b004.png)

记作 <a class="formula-context" data-focus="0.15299,0.23201,0.29124,0.74444" href="../../scans/p0218/b004.png" aria-label="在原书图中定位此式">见原式</a>，且该极限的值不依赖于子划分的特定选择及中间点的特定选择 <img class="inline-scan" src="../../scans/p0218/i016.png" alt="原书行内记号" width="79" height="79" style="width:0.920em;height:auto;vertical-align:-0.186em">。为了完成证明，我们首先比较属于两个子划分 <img class="inline-scan" src="../notation/p0218/m007.png" alt="原书行内记号" width="84" height="79" style="width:0.979em;height:auto;vertical-align:-0.225em"> 和 <img class="inline-scan" src="../notation/p0218/m008.png" alt="原书行内记号" width="96" height="83" style="width:1.118em;height:auto;vertical-align:-0.260em"> 的值 <img class="inline-scan" src="../notation/p0218/m005.png" alt="原书行内记号" width="85" height="78" style="width:0.990em;height:auto;vertical-align:-0.203em"> 与 <img class="inline-scan" src="../notation/p0218/m006.png" alt="原书行内记号" width="100" height="82" style="width:1.165em;height:auto;vertical-align:-0.249em">，其中 <img class="inline-scan" src="../../scans/p0218/i019.png" alt="原书行内记号" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.198em"> 的跨度小于 <img class="inline-scan" src="../notation/p0218/m009.png" alt="原书行内记号" width="39" height="66" style="width:0.454em;height:auto;vertical-align:-0.015em">。并且其中细分 <img class="inline-scan" src="../../scans/p0218/i021.png" alt="原书行内记号" width="96" height="81" style="width:1.118em;height:auto;vertical-align:-0.245em"> 是 <img class="inline-scan" src="../notation/p0218/m010.png" alt="原书行内记号" width="115" height="78" style="width:1.340em;height:auto;vertical-align:-0.202em"> 的“细化”，且 <img class="inline-scan" src="../notation/p0218/m011.png" alt="原书行内记号" width="75" height="78" style="width:0.874em;height:auto;vertical-align:-0.167em"> 中细分 <img class="inline-scan" src="../../scans/p0218/i023.png" alt="原书行内记号" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.221em"> 的所有点均包含于 <img class="inline-scan" src="../../scans/p0218/i024.png" alt="原书行内记号" width="117" height="81" style="width:1.363em;height:auto;vertical-align:-0.256em"> 的点之中。我们采用适当修改的记号

[![原书图文，第 193 页](../../scans/p0218/b005.png)](../../scans/p0218/b005.png)

其中取值<img class="inline-scan" src="../notation/p0218/m012.png" alt="原书行内记号" width="65" height="65" style="width:0.757em;height:auto;vertical-align:-0.261em">是细分点<img class="inline-scan" src="../notation/p0218/m013.png" alt="原书行内记号" width="118" height="84" style="width:1.375em;height:auto;vertical-align:-0.261em">其中<img class="inline-scan" src="../notation/p0218/m014.png" alt="原书行内记号" width="215" height="86" style="width:2.505em;height:auto;vertical-align:-0.249em"><img class="inline-scan" src="../notation/p0218/m015.png" alt="原书行内记号" width="345" height="66" style="width:4.251em;height:auto;vertical-align:-0.251em">且<img class="inline-scan" src="../notation/p0218/m016.png" alt="原书行内记号" width="67" height="62" style="width:0.825em;height:auto;vertical-align:-0.227em">位于区间内<img class="inline-scan" src="../notation/p0218/m017.png" alt="原书行内记号" width="307" height="86" style="width:3.782em;height:auto;vertical-align:-0.251em">两个连续的细分点<img class="inline-scan" src="../notation/p0218/m018.png" alt="原书行内记号" width="133" height="62" style="width:1.550em;height:auto;vertical-align:-0.225em">且<img class="inline-scan" src="../notation/p0218/m019.png" alt="原书行内记号" width="68" height="62" style="width:0.792em;height:auto;vertical-align:-0.225em">为<img class="inline-scan" src="../notation/p0218/m020.png" alt="原书行内记号" width="84" height="78" style="width:0.979em;height:auto;vertical-align:-0.214em">也出现在值之中<img class="inline-scan" src="../notation/p0218/m021.png" alt="原书行内记号" width="86" height="65" style="width:1.002em;height:auto;vertical-align:-0.248em">说<img class="inline-scan" src="../notation/p0218/m022.png" alt="原书行内记号" width="711" height="63" style="width:8.284em;height:auto;vertical-align:-0.203em">在<img class="inline-scan" src="../notation/p0218/m023.png" alt="原书行内记号" width="97" height="83" style="width:1.130em;height:auto;vertical-align:-0.238em">该单元<img class="inline-scan" src="../notation/p0218/m024.png" alt="原书行内记号" width="285" height="81" style="width:3.320em;height:auto;vertical-align:-0.191em">被分割成若干区间，例如<img class="inline-scan" src="../notation/p0218/m025.png" alt="原书行内记号" width="686" height="85" style="width:7.992em;height:auto;vertical-align:-0.226em">... ,<img class="inline-scan" src="../notation/p0218/m026.png" alt="原书行内记号" width="316" height="82" style="width:3.682em;height:auto;vertical-align:-0.191em">使总贡献为

[![原书图文，第 193 页](../../scans/p0218/b006.png)](../../scans/p0218/b006.png)

对 <img class="inline-scan" src="../notation/p0218/m027.png" alt="原书行内记号" width="120" height="81" style="width:1.398em;height:auto;vertical-align:-0.226em">，我们将此与由 <img class="inline-scan" src="../notation/p0218/m030.png" alt="原书行内记号" width="567" height="87" style="width:6.606em;height:auto;vertical-align:-0.238em"> 给出的细胞 <img class="inline-scan" src="../notation/p0218/m028.png" alt="原书行内记号" width="286" height="81" style="width:3.332em;height:auto;vertical-align:-0.180em"> 对 <img class="inline-scan" src="../notation/p0218/m029.png" alt="原书行内记号" width="85" height="79" style="width:0.990em;height:auto;vertical-align:-0.168em"> 的贡献进行比较，该贡献可写为

[![原书图文，第 193 页](../../scans/p0218/b007.png)](../../scans/p0218/b007.png)

（见图 2.33）并求出贡献差的绝对值

[![原书图文，第 193 页](../../scans/p0218/b008.png)](../../scans/p0218/b008.png)

<a id="page-219"></a>

## 第 194 页

[原始扫描页](../../scans/p0219.png)

因此，对 <img class="inline-scan" src="../notation/p0219/m004.png" alt="原书行内记号" width="104" height="80" style="width:1.200em;height:auto;vertical-align:-0.212em"> 中所有单元格 <img class="inline-scan" src="../notation/p0219/m003.png" alt="原书行内记号" width="287" height="84" style="width:3.312em;height:auto;vertical-align:-0.235em">，将贡献至 <img class="inline-scan" src="../notation/p0219/m001.png" alt="原书行内记号" width="86" height="78" style="width:0.992em;height:auto;vertical-align:-0.259em"> 和 <img class="inline-scan" src="../notation/p0219/m002.png" alt="原书行内记号" width="100" height="80" style="width:1.154em;height:auto;vertical-align:-0.293em"> 的差值求和，我们得到估计值

[![原书图文，第 194 页](../../scans/p0219/b001.png)](../../scans/p0219/b001.png)

只要分割 Sₙ 的最大子区间长度小于 δ(ε)，而 S<sub>N</sub> 是 Sₙ 的一个加细分割，上式就成立。如果现在 <img class="inline-scan" src="../notation/p0219/m008.png" alt="原书行内记号" width="85" height="80" style="width:0.981em;height:auto;vertical-align:-0.189em"> 和 <img class="inline-scan" src="../notation/p0219/m009.png" alt="原书行内记号" width="98" height="80" style="width:1.131em;height:auto;vertical-align:-0.201em"> 是任意两个分割，我们可以考虑

[![原书图文，第 194 页](../../scans/p0219/b002.png)](../../scans/p0219/b002.png)

由所有细分点 <img class="inline-scan" src="../notation/p0219/m011.png" alt="原书行内记号" width="85" height="80" style="width:0.981em;height:auto;vertical-align:-0.259em"> 构成的细分 <img class="inline-scan" src="../notation/p0219/m010.png" alt="原书行内记号" width="98" height="82" style="width:1.131em;height:auto;vertical-align:-0.235em"> 连同图 2.33。

所有属于 <img class="inline-scan" src="../notation/p0219/m012.png" alt="原书行内记号" width="503" height="83" style="width:5.804em;height:auto;vertical-align:-0.224em"> 的元素都是 <img class="inline-scan" src="../notation/p0219/m013.png" alt="原书行内记号" width="85" height="80" style="width:0.981em;height:auto;vertical-align:-0.224em"> 和 <img class="inline-scan" src="../notation/p0219/m014.png" alt="原书行内记号" width="118" height="79" style="width:1.362em;height:auto;vertical-align:-0.224em"> 的细化。假设 <img class="inline-scan" src="../notation/p0219/m015.png" alt="原书行内记号" width="83" height="79" style="width:0.958em;height:auto;vertical-align:-0.212em"> 和 <img class="inline-scan" src="../notation/p0219/m016.png" alt="原书行内记号" width="100" height="79" style="width:1.154em;height:auto;vertical-align:-0.201em"> 的跨度均小于 <img class="inline-scan" src="../../scans/p0219/i007.png" alt="原书行内记号" width="147" height="80" style="width:1.696em;height:auto;vertical-align:-0.196em">。选取 <img class="inline-scan" src="../../scans/p0219/i009.png" alt="原书行内记号" width="96" height="80" style="width:1.108em;height:auto;vertical-align:-0.219em"> 的任意子区间 <img class="inline-scan" src="../../scans/p0219/i008.png" alt="原书行内记号" width="65" height="60" style="width:0.750em;height:auto;vertical-align:-0.219em"> 来定义 <img class="inline-scan" src="../notation/p0219/m017.png" alt="原书行内记号" width="100" height="81" style="width:1.154em;height:auto;vertical-align:-0.247em">，我们便得到

[![原书图文，第 194 页](../../scans/p0219/b003.png)](../../scans/p0219/b003.png)

由此可见，若相应细分的跨度充分小，则任意两个逼近和彼此相差任意小。现考虑任意一个细分序列 <img class="inline-scan" src="../../scans/p0219/i011.png" alt="原书行内记号" width="82" height="77" style="width:0.946em;height:auto;vertical-align:-0.196em">，其跨度趋于零（<img class="inline-scan" src="../notation/p0219/m018.png" alt="原书行内记号" width="269" height="47" style="width:3.104em;height:auto;vertical-align:-0.016em">）。设 <img class="inline-scan" src="../notation/p0219/m019.png" alt="原书行内记号" width="87" height="80" style="width:1.004em;height:auto;vertical-align:-0.224em"> 为相应的

[![原书图文，第 194 页](../../scans/p0219/b004.png)](../../scans/p0219/b004.png)

逼近和。对于任意 <img class="inline-scan" src="../notation/p0219/expr-f752713e5b67e6.png" alt="原书行内公式" width="198" height="72" style="width:2.285em;height:auto;vertical-align:-0.131em">，序列 <img class="inline-scan" src="../notation/p0219/expr-d322830b94300e.png" alt="原书行内公式" width="83" height="80" style="width:0.958em;height:auto;vertical-align:-0.235em"> 的跨度小于 <img class="inline-scan" src="../notation/p0219/expr-e3c5caa4c63081.png" alt="原书行内公式" width="129" height="90" style="width:1.488em;height:auto;vertical-align:-0.315em">，对所有充分大的 <img class="inline-scan" src="../notation/p0219/m020.png" alt="原书行内记号" width="62" height="44" style="width:0.715em;height:auto;vertical-align:-0.027em"> 均成立。因此

[![原书图文，第 194 页](../../scans/p0219/b005.png)](../../scans/p0219/b005.png)

对于足够大的 n 和 <img class="inline-scan" src="../notation/p0219/m021.png" alt="原书行内记号" width="64" height="45" style="width:0.738em;height:auto;vertical-align:-0.039em">，由此可知序列 <img class="inline-scan" src="../../scans/p0219/i015.png" alt="原书行内记号" width="85" height="77" style="width:0.981em;height:auto;vertical-align:-0.185em"> 满足柯西收敛准则（参见 [第 97 页](chapter-01.md#page-122)），因此，

[![原书图文，第 194 页](../../scans/p0219/b006.png)](../../scans/p0219/b006.png)

仍需证明 <img class="inline-scan" src="../notation/p0219/m023.png" alt="原书行内记号" width="222" height="82" style="width:2.562em;height:auto;vertical-align:-0.212em"> 的值不依赖于特定的分割与中间点。若此时 <img class="inline-scan" src="../notation/p0219/m024.png" alt="原书行内记号" width="105" height="85" style="width:1.212em;height:auto;vertical-align:-0.201em"> 表示另一组分割序列，其跨度趋于零，则相应的和 <img class="inline-scan" src="../../scans/p0219/i018.png" alt="原书行内记号" width="105" height="84" style="width:1.212em;height:auto;vertical-align:-0.196em"> 的极限为 <img class="inline-scan" src="../notation/p0219/m025.png" alt="原书行内记号" width="101" height="68" style="width:1.165em;height:auto;vertical-align:-0.016em">。由于

[![原书图文，第 194 页](../../scans/p0219/b007.png)](../../scans/p0219/b007.png)

一旦 <img class="inline-scan" src="../notation/p0219/m026.png" alt="原书行内记号" width="85" height="80" style="width:0.981em;height:auto;vertical-align:-0.247em"> 与 <img class="inline-scan" src="../notation/p0219/m027.png" alt="原书行内记号" width="104" height="87" style="width:1.200em;height:auto;vertical-align:-0.259em"> 的跨度小于 <img class="inline-scan" src="../notation/p0219/m028.png" alt="原书行内记号" width="148" height="82" style="width:1.708em;height:auto;vertical-align:-0.224em">，对于 <img class="inline-scan" src="../notation/p0219/m029.png" alt="原书行内记号" width="241" height="48" style="width:2.781em;height:auto;vertical-align:-0.028em"> 我们便有 <img class="inline-scan" src="../notation/p0219/m030.png" alt="原书行内记号" width="771" height="84" style="width:8.896em;height:auto;vertical-align:-0.188em">。此处 <img class="inline-scan" src="../notation/p0219/m031.png" alt="原书行内记号" width="33" height="40" style="width:0.381em;height:auto;vertical-align:0.019em"> 为任意正数。

<a id="page-220"></a>

## 第 195 页

[原始扫描页](../../scans/p0220.png)

因此，<img class="inline-scan" src="../../scans/p0220/i001.png" alt="原书行内记号" width="269" height="65" style="width:3.196em;height:auto;vertical-align:-0.024em"> 成立。故极限 <img class="inline-scan" src="../../scans/p0220/i002.png" alt="原书行内记号" width="67" height="71" style="width:0.796em;height:auto;vertical-align:-0.166em">，我们将其记为

[![原书图文，第 195 页](../../scans/p0220/b001.png)](../../scans/p0220/b001.png)

由 <a class="formula-context" data-focus="0.05180,0.26724,0.18663,0.75753" href="../../scans/p0220/b001.png" aria-label="在原书图中定位此式">见原式</a> 被唯一确定。

因此，连续函数定积分的存在性证明已告完成。

更一般的逼近求和。我们的证明更清晰地表明了用求和逼近积分时哪些要素是本质性的。它表明可以建立一种更为一般的极限过程，该过程同样导向积分，且下述定理的更一般形式成立：<img class="inline-scan" src="../../scans/p0220/i003.png" alt="原书行内记号" width="66" height="84" style="width:0.784em;height:auto;vertical-align:-0.273em"> 不必是函数值，求和 <img class="inline-scan" src="../../scans/p0220/i004.png" alt="原书行内记号" width="487" height="87" style="width:5.786em;height:auto;vertical-align:-0.261em"> 才能收敛于积分；它

[![原书图文，第 195 页](../../scans/p0220/b003.png)](../../scans/p0220/b003.png)

只需满足：若 <img class="inline-scan" src="../notation/p0220/expr-0b8e3ffb25c96d.png" alt="原书行内公式" width="532" height="88" style="width:6.321em;height:auto;vertical-align:-0.278em"> 对区间 <img class="inline-scan" src="../notation/p0220/m001.png" alt="原书行内记号" width="308" height="82" style="width:3.659em;height:auto;vertical-align:-0.136em"> 中某点 <img class="inline-scan" src="../notation/p0220/expr-7e6f3464efd80c.png" alt="原书行内公式" width="60" height="83" style="width:0.713em;height:auto;vertical-align:-0.219em"> 成立，且 <img class="inline-scan" src="../notation/p0220/m002.png" alt="原书行内记号" width="297" height="82" style="width:3.529em;height:auto;vertical-align:-0.124em"> 对 <img class="inline-scan" src="../notation/p0220/m003.png" alt="原书行内记号" width="216" height="62" style="width:2.566em;height:auto;vertical-align:0.078em"> 成立。这一一般性陈述通常很有用。例如，若 <img class="inline-scan" src="../../scans/p0220/i005.png" alt="原书行内记号" width="244" height="77" style="width:2.899em;height:auto;vertical-align:-0.190em">

[![原书图文，第 195 页](../../scans/p0220/b004.png)](../../scans/p0220/b004.png)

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

[![原书图文，第 196 页](../../scans/p0221/b002.png)](../../scans/p0221/b002.png)

由此立即得出 <img class="inline-scan" src="../../scans/p0221/i002.png" alt="原书行内记号" width="58" height="54" style="width:0.748em;height:auto;vertical-align:-0.013em"> 趋于零。

### 习题 {#chapter-02-s11}

[![习题](../../scans/p0221/b003.png)](../../scans/p0221/b003.png)

[![原书图文，第 196 页](../../scans/p0221/b004.png)](../../scans/p0221/b004.png)

第 2.1 节，第 120 页 1.设 <a class="formula-context" data-focus="0.11946,0.41121,0.16962,0.72540" href="../../scans/p0221/b004.png" aria-label="在原书图中定位此式">见原式</a> 为定义在 <img class="inline-scan" src="../notation/p0221/expr-1f2f158acf6e43.png" alt="原书行内公式" width="179" height="71" style="width:2.310em;height:auto;vertical-align:-0.186em"> 上的单调增函数，且 <img class="inline-scan" src="../notation/p0221/expr-7a61937d37e70a.png" alt="原书行内公式" width="364" height="62" style="width:4.697em;height:auto;vertical-align:-0.070em"> 成立。令 <a class="formula-context" data-focus="0.06034,0.68823,0.07543,1.00000" href="../../scans/p0221/b004.png" aria-label="在原书图中定位此式">见原式</a> 为 f 的反函数，并设 <img class="inline-scan" src="../notation/p0221/expr-1de366b8d59d2c.png" alt="原书行内公式" width="616" height="83" style="width:7.948em;height:auto;vertical-align:-0.341em">。利用积分作为面积的诠释，证明

[![原书图文，第 196 页](../../scans/p0221/b005.png)](../../scans/p0221/b005.png)

2.2 节，第 128 页 <img class="inline-scan" src="../notation/p0221/m003.png" alt="原书行内记号" width="56" height="57" style="width:0.723em;height:auto;vertical-align:-0.070em"> 证明：对任意自然数 <img class="inline-scan" src="../notation/p0221/m004.png" alt="原书行内记号" width="47" height="62" style="width:0.606em;height:auto;vertical-align:-0.302em">，通过将 <a class="formula-context" data-focus="0.29346,0.63526,0.35479,0.71448" href="../../scans/p0221/b005.png" aria-label="在原书图中定位此式">见原式</a> 分割为等长的小区间。利用第一章中杂题 5 至 12 中的技巧，来求近似值 2。推导当 <img class="inline-scan" src="../notation/p0221/expr-0eb1fd5ad22a51.png" alt="原书行内公式" width="38" height="36" style="width:0.490em;height:auto;vertical-align:0.008em"> 为负有理数，设为 <img class="inline-scan" src="../../scans/p0221/i003.png" alt="原书行内记号" width="330" height="71" style="width:4.258em;height:auto;vertical-align:-0.194em">，其中 <img class="inline-scan" src="../../scans/p0221/i004.png" alt="原书行内记号" width="31" height="38" style="width:0.400em;height:auto;vertical-align:-0.039em"> 和  为自然数时，<a class="formula-context" data-focus="0.41355,0.87369,0.63953,0.95291" href="../../scans/p0221/b005.png" aria-label="在原书图中定位此式">见原式</a> 的公式。（提示：设

[![原书图文，第 196 页](../../scans/p0221/b006.png)](../../scans/p0221/b006.png)

<img class="inline-scan" src="../../scans/p0221/i005.png" alt="原书行内记号" width="56" height="56" style="width:0.723em;height:auto;vertical-align:0.000em"> 利用求 <img class="inline-scan" src="../../scans/p0221/i006.png" alt="原书行内记号" width="168" height="67" style="width:2.168em;height:auto;vertical-align:-0.181em"> 积分的方法，推导公式

[![原书图文，第 196 页](../../scans/p0221/b007.png)](../../scans/p0221/b007.png)

4. 当 <img class="inline-scan" src="../notation/p0221/expr-dffd0c90f4becd.png" alt="原书行内公式" width="141" height="83" style="width:1.819em;height:auto;vertical-align:-0.341em"> 为 <img class="inline-scan" src="../notation/p0221/expr-55c4775d97148c.png" alt="原书行内公式" width="92" height="72" style="width:1.187em;height:auto;vertical-align:-0.199em"> 上的奇函数且 <img class="inline-scan" src="../notation/p0221/m005.png" alt="原书行内记号" width="90" height="72" style="width:1.161em;height:auto;vertical-align:-0.212em"> 为偶函数时，对 <a class="formula-context" data-focus="0.52485,0.39530,0.65814,0.53686" href="../../scans/p0221/b007.png" aria-label="在原书图中定位此式">见原式</a> 作一般性陈述。

5. 计算 <a class="formula-context" data-focus="0.20201,0.76681,0.34837,0.90837" href="../../scans/p0221/b007.png" aria-label="在原书图中定位此式">见原式</a> 和 <a class="formula-context" data-focus="0.41085,0.76681,0.57057,0.90837" href="../../scans/p0221/b007.png" aria-label="在原书图中定位此式">见原式</a>。从几何角度解释为何它们应当相等。此外，解释为何

[![原书图文，第 196 页](../../scans/p0221/b008.png)](../../scans/p0221/b008.png)

对于 <img class="inline-scan" src="../notation/p0221/m006.png" alt="原书行内记号" width="40" height="40" style="width:0.516em;height:auto;vertical-align:-0.017em"> 和 <img class="inline-scan" src="../notation/p0221/m007.png" alt="原书行内记号" width="56" height="61" style="width:0.723em;height:auto;vertical-align:-0.056em"> 的所有值

<a id="page-222"></a>

## 第 197 页

[原始扫描页](../../scans/p0222.png)

<img class="inline-scan" src="../notation/p0222/expr-03aef687cdd2f9.png" alt="原书行内公式" width="187" height="72" style="width:2.466em;height:auto;vertical-align:-0.190em"> 计算 <a class="formula-context" data-focus="0.24373,0.04380,0.43598,0.11008" href="../../scans/p0222/b001.png" aria-label="在原书图中定位此式">见原式</a> <a class="formula-context" data-focus="0.56774,0.04380,0.65655,0.11008" href="../../scans/p0222/b001.png" aria-label="在原书图中定位此式">见原式</a> 是什么？几何上如何解释。

[![原书图文，第 197 页](../../scans/p0222/b001.png)](../../scans/p0222/b001.png)

<img class="inline-scan" src="../notation/p0222/expr-ef9929793f072e.png" alt="原书行内公式" width="90" height="71" style="width:1.187em;height:auto;vertical-align:-0.190em"> 对 <a class="formula-context" data-focus="0.31334,0.22588,0.48525,0.29216" href="../../scans/p0222/b001.png" aria-label="在原书图中定位此式">见原式</a> 同样处理。第 2.3 节，第 136 页 <img class="inline-scan" src="../notation/p0222/m001.png" alt="原书行内记号" width="92" height="58" style="width:1.211em;height:auto;vertical-align:0.009em"> 积分的柯西不等式。证明对于所有连续函数 <img class="inline-scan" src="../../scans/p0222/i001.png" alt="原书行内记号" width="90" height="57" style="width:1.182em;height:auto;vertical-align:-0.026em"> 证明如果 <img class="inline-scan" src="../../scans/p0222/i002.png" alt="原书行内记号" width="140" height="84" style="width:1.839em;height:auto;vertical-align:-0.342em"> 连续且

[![原书图文，第 197 页](../../scans/p0222/b002.png)](../../scans/p0222/b002.png)

那么 <img class="inline-scan" src="../notation/p0222/m002.png" alt="原书行内记号" width="142" height="83" style="width:1.873em;height:auto;vertical-align:-0.335em"> 恒等于零。

<img class="inline-scan" src="../notation/p0222/m003.png" alt="原书行内记号" width="91" height="60" style="width:1.199em;height:auto;vertical-align:-0.032em"> 设 <img class="inline-scan" src="../notation/p0222/m004.png" alt="原书行内记号" width="141" height="84" style="width:1.857em;height:auto;vertical-align:-0.322em"> 在 <img class="inline-scan" src="../../scans/p0222/i005.png" alt="原书行内记号" width="183" height="70" style="width:2.410em;height:auto;vertical-align:-0.211em"> 上是利普希茨连续的，即

[![原书图文，第 197 页](../../scans/p0222/b003.png)](../../scans/p0222/b003.png)

对所有 <img class="inline-scan" src="../../scans/p0222/i006.png" alt="原书行内记号" width="122" height="53" style="width:1.609em;height:auto;vertical-align:-0.185em"> 在区间内。证明

[![原书图文，第 197 页](../../scans/p0222/b004.png)](../../scans/p0222/b004.png)

2.5 节，第 145 页（提示：应用柯西不等式，问题 <img class="inline-scan" src="../../scans/p0222/i007.png" alt="原书行内记号" width="76" height="68" style="width:1.002em;height:auto;vertical-align:-0.158em">）

[![原书图文，第 197 页](../../scans/p0222/b005.png)](../../scans/p0222/b005.png)

<img class="inline-scan" src="../notation/p0222/expr-7afd52bf9bf5ea.png" alt="原书行内公式" width="187" height="72" style="width:2.450em;height:auto;vertical-align:-0.175em"> 验证 <a class="formula-context" data-focus="0.29932,0.13231,0.72970,0.32846" href="../../scans/p0222/b005.png" aria-label="在原书图中定位此式">见原式</a>，其中 <img class="inline-scan" src="../notation/p0222/expr-f692ae15ba5511.png" alt="原书行内公式" width="295" height="62" style="width:3.865em;height:auto;vertical-align:-0.057em"> <img class="inline-scan" src="../notation/p0222/expr-1c8664a1a6cc33.png" alt="原书行内公式" width="91" height="73" style="width:1.200em;height:auto;vertical-align:-0.216em"> 证明对于 <img class="inline-scan" src="../notation/p0222/expr-e3ba71ab52a9f4.png" alt="原书行内公式" width="195" height="59" style="width:2.571em;height:auto;vertical-align:-0.098em">，<img class="inline-scan" src="../../scans/p0222/i008.png" alt="原书行内记号" width="118" height="72" style="width:1.556em;height:auto;vertical-align:-0.158em"> 更一般地，证明对于 <img class="inline-scan" src="../notation/p0222/m005.png" alt="原书行内记号" width="338" height="61" style="width:4.457em;height:auto;vertical-align:-0.058em">，

[![原书图文，第 197 页](../../scans/p0222/b006.png)](../../scans/p0222/b006.png)

（提示：将 <img class="inline-scan" src="../notation/p0222/expr-742bd518d8dca3.png" alt="原书行内公式" width="299" height="74" style="width:3.943em;height:auto;vertical-align:-0.202em"> 与等比数列进行比较。）

<a id="page-223"></a>

## 第 198 页

[原始扫描页](../../scans/p0223.png)

第 2.6 节，第 149 页

[![原书图文，第 198 页](../../scans/p0223/b001.png)](../../scans/p0223/b001.png)

利用将 <img class="inline-scan" src="../notation/p0223/m001.png" alt="原书行内记号" width="161" height="71" style="width:2.013em;height:auto;vertical-align:-0.179em"> 分割为相等小区间的划分。<img class="inline-scan" src="../notation/p0223/m002.png" alt="原书行内记号" width="194" height="71" style="width:2.425em;height:auto;vertical-align:-0.167em"> 应用 <img class="inline-scan" src="../notation/p0223/m003.png" alt="原书行内记号" width="244" height="80" style="width:3.050em;height:auto;vertical-align:-0.292em"> <img class="inline-scan" src="../notation/p0223/expr-96748fb104a166.png" alt="原书行内公式" width="90" height="73" style="width:1.125em;height:auto;vertical-align:-0.193em"> 计算积分 <img class="inline-scan" src="../notation/p0223/expr-39d25276d78ff9.png" alt="原书行内公式" width="155" height="60" style="width:1.938em;height:auto;vertical-align:-0.030em">（参见第 2.1 节，问题 <img class="inline-scan" src="../notation/p0223/expr-5872722209e65d.png" alt="原书行内公式" width="92" height="71" style="width:1.150em;height:auto;vertical-align:-0.193em"> <img class="inline-scan" src="../notation/p0223/m004.png" alt="原书行内记号" width="86" height="72" style="width:1.075em;height:auto;vertical-align:-0.205em"> 证明对于 <img class="inline-scan" src="../notation/p0223/m005.png" alt="原书行内记号" width="191" height="68" style="width:2.388em;height:auto;vertical-align:-0.168em">，提示：获得 <a class="formula-context" data-focus="0.68359,0.73888,0.77516,0.79850" href="../../scans/p0223/b001.png" aria-label="在原书图中定位此式">见原式</a> 的上界和下界）。并积分。对 <img class="inline-scan" src="../notation/p0223/expr-e398a617ae4a7e.png" alt="原书行内公式" width="63" height="52" style="width:0.788em;height:auto;vertical-align:-0.017em"> 求同类型的估计，当 <a class="formula-context" data-focus="0.64785,0.84203,0.72916,0.90166" href="../../scans/p0223/b001.png" aria-label="在原书图中定位此式">见原式</a> 成立时。<img class="inline-scan" src="../notation/p0223/m006.png" alt="原书行内记号" width="149" height="71" style="width:1.863em;height:auto;vertical-align:-0.179em"> 节 <img class="inline-scan" src="../notation/p0223/m007.png" alt="原书行内记号" width="104" height="58" style="width:1.300em;height:auto;vertical-align:-0.029em"> 页。计算下列函数在其有定义处的导数，直接通过其差商的极限来求。

[![原书图文，第 198 页](../../scans/p0223/b002.png)](../../scans/p0223/b002.png)

<img class="inline-scan" src="../notation/p0223/m008.png" alt="原书行内记号" width="183" height="71" style="width:2.288em;height:auto;vertical-align:-0.205em"> 其中 <img class="inline-scan" src="../notation/p0223/m009.png" alt="原书行内记号" width="40" height="35" style="width:0.500em;height:auto;vertical-align:0.020em"> 为有理数且为负。

第 <img class="inline-scan" src="../notation/p0223/m010.png" alt="原书行内记号" width="138" height="71" style="width:1.725em;height:auto;vertical-align:-0.192em"> 节 第 <img class="inline-scan" src="../notation/p0223/m011.png" alt="原书行内记号" width="105" height="58" style="width:1.313em;height:auto;vertical-align:-0.042em"> 页 1.证明：对于正数 <img class="inline-scan" src="../notation/p0223/expr-10a4dc0ce5fcb9.png" alt="原书行内公式" width="42" height="37" style="width:0.525em;height:auto;vertical-align:0.057em">，<a class="formula-context" data-focus="0.16235,0.51684,0.27875,0.56225" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> 成立；对于 <img class="inline-scan" src="../notation/p0223/expr-d322b643ec8958.png" alt="原书行内公式" width="43" height="36" style="width:0.538em;height:auto;vertical-align:0.070em">，<img class="inline-scan" src="../notation/p0223/expr-156e3b88a1145a.png" alt="原书行内公式" width="320" height="55" style="width:4.000em;height:auto;vertical-align:-0.043em"> 在 <a class="formula-context" data-focus="0.76878,0.51684,0.85478,0.56225" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> 2 中成立。若 <a class="formula-context" data-focus="0.11453,0.58968,0.16639,0.63509" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> 在区间 <a class="formula-context" data-focus="0.67079,0.58968,0.81361,0.63509" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> 上连续且可导，试证：若 <a class="formula-context" data-focus="0.00969,0.62942,0.13042,0.67483" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> 在 <img class="inline-scan" src="../notation/p0223/expr-b135aac9039ac8.png" alt="原书行内公式" width="815" height="83" style="width:10.188em;height:auto;vertical-align:-0.318em"> 上成立，且在 <img class="inline-scan" src="../notation/p0223/expr-caf5e3110de508.png" alt="原书行内公式" width="361" height="72" style="width:4.513em;height:auto;vertical-align:-0.180em"> 上成立，则函数值恒不小于 <a class="formula-context" data-focus="0.13173,0.67010,0.19007,0.71551" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0223/expr-66dc4538561323.png" alt="原书行内公式" width="92" height="60" style="width:1.150em;height:auto;vertical-align:-0.029em">。如果连续函数 <img class="inline-scan" src="../notation/p0223/expr-80b8a93a98321a.png" alt="原书行内公式" width="142" height="83" style="width:1.775em;height:auto;vertical-align:-0.317em"> 在 <img class="inline-scan" src="../notation/p0223/expr-12c06168f5f65a.png" alt="原书行内公式" width="210" height="70" style="width:2.625em;height:auto;vertical-align:-0.168em"> 的邻域内每一点 <img class="inline-scan" src="../notation/p0223/expr-d2786721de4ccf.png" alt="原书行内公式" width="42" height="38" style="width:0.525em;height:auto;vertical-align:0.058em"> 都有导数 <img class="inline-scan" src="../notation/p0223/expr-8927141761b43d.png" alt="原书行内公式" width="161" height="84" style="width:2.013em;height:auto;vertical-align:-0.317em">，且当 <img class="inline-scan" src="../notation/p0223/expr-5cec5b885c8965.png" alt="原书行内公式" width="42" height="38" style="width:0.525em;height:auto;vertical-align:0.057em"> 趋于 <img class="inline-scan" src="../notation/p0223/expr-bc6e59098790e3.png" alt="原书行内公式" width="52" height="70" style="width:0.650em;height:auto;vertical-align:-0.143em"> 时，<img class="inline-scan" src="../notation/p0223/expr-7136b6911cca50.png" alt="原书行内公式" width="160" height="83" style="width:2.000em;height:auto;vertical-align:-0.305em"> 趋于极限 <img class="inline-scan" src="../notation/p0223/expr-838d091b39418e.png" alt="原书行内公式" width="61" height="57" style="width:0.763em;height:auto;vertical-align:-0.005em">，那么 <img class="inline-scan" src="../notation/p0223/expr-7f14dd5ae76f54.png" alt="原书行内公式" width="157" height="83" style="width:1.963em;height:auto;vertical-align:-0.280em"> 存在且等于 <a class="formula-context" data-focus="0.35397,0.79498,0.38208,0.84039" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0223/expr-98f3266d17676b.png" alt="原书行内公式" width="92" height="60" style="width:1.150em;height:auto;vertical-align:-0.029em">。设 <img class="inline-scan" src="../notation/p0223/expr-814cb4e30257b6.png" alt="原书行内公式" width="143" height="85" style="width:1.788em;height:auto;vertical-align:-0.304em"> 在整个 <i>x</i> 轴上有定义且可微。证明 <a class="formula-context" data-focus="0.01556,0.88111,0.15232,0.92652" href="../../scans/p0223/b002.png" aria-label="在原书图中定位此式">见原式</a> 与处处 <img class="inline-scan" src="../notation/p0223/expr-18933bc9b65401.png" alt="原书行内公式" width="484" height="87" style="width:6.050em;height:auto;vertical-align:-0.317em">、<img class="inline-scan" src="../notation/p0223/expr-96d02e51eee785.png" alt="原书行内公式" width="449" height="83" style="width:5.613em;height:auto;vertical-align:-0.292em"> 恒等。第 2.9 节，第 184 页 <img class="inline-scan" src="../../scans/p0223/i001.png" alt="原书行内记号" width="91" height="58" style="width:1.138em;height:auto;vertical-align:0.000em">如果一粒子在开始和结束均静止的情况下，于时间 <img class="inline-scan" src="../../scans/p0223/i003.png" alt="原书行内记号" width="51" height="67" style="width:0.638em;height:auto;vertical-align:-0.138em"> 内通过了距离 <img class="inline-scan" src="../../scans/p0223/i002.png" alt="原书行内记号" width="25" height="55" style="width:0.313em;height:auto;vertical-align:0.013em">，那么在某个时刻，它必须受到一个大小等于 <img class="inline-scan" src="../../scans/p0223/i004.png" alt="原书行内记号" width="40" height="57" style="width:0.500em;height:auto;vertical-align:0.000em"> 或更大的加速度。

<a id="page-224"></a>

## 第 199 页

[原始扫描页](../../scans/p0224.png)

补充，第 <img class="inline-scan" src="../notation/p0224/m001.png" alt="原书行内记号" width="124" height="58" style="width:1.617em;height:auto;vertical-align:-0.031em"> 页，定积分的存在性 <img class="inline-scan" src="../notation/p0224/expr-4597b0c3f0b335.png" alt="原书行内公式" width="353" height="83" style="width:4.604em;height:auto;vertical-align:-0.317em"> 在 <img class="inline-scan" src="../notation/p0224/expr-8d3e82305440d0.png" alt="原书行内公式" width="179" height="71" style="width:2.335em;height:auto;vertical-align:-0.200em"> 上定义且有界我们定义上求和 <img class="inline-scan" src="../notation/p0224/expr-ffe14f112b25b0.png" alt="原书行内公式" width="50" height="56" style="width:0.652em;height:auto;vertical-align:-0.004em"> 和下求和 <img class="inline-scan" src="../notation/p0224/m002.png" alt="原书行内记号" width="40" height="38" style="width:0.522em;height:auto;vertical-align:-0.005em"> 用于分割

[![原书图文，第 199 页](../../scans/p0224/b001.png)](../../scans/p0224/b001.png)

处于……的位置<img class="inline-scan" src="../notation/p0224/expr-e0c1aa119e413d.png" alt="原书行内公式" width="101" height="72" style="width:1.317em;height:auto;vertical-align:-0.201em">是上确界，<img class="inline-scan" src="../notation/p0224/expr-10a2b7c94e570d.png" alt="原书行内公式" width="83" height="55" style="width:1.083em;height:auto;vertical-align:-0.214em">最大下界 of<img class="inline-scan" src="../notation/p0224/expr-9e68d6c031838a.png" alt="原书行内公式" width="142" height="83" style="width:1.852em;height:auto;vertical-align:-0.344em">在单元格中<img class="inline-scan" src="../notation/p0224/m003.png" alt="原书行内记号" width="293" height="75" style="width:3.822em;height:auto;vertical-align:-0.200em"><img class="inline-scan" src="../../scans/p0224/i002.png" alt="原书行内记号" width="89" height="70" style="width:1.161em;height:auto;vertical-align:-0.157em">证明：在任何细分的细分中，上和不减（即减少或保持不变），同样地，下和不增（即增加或保持不变）。

[![原书图文，第 199 页](../../scans/p0224/b002.png)](../../scans/p0224/b002.png)

<img class="inline-scan" src="../notation/p0224/expr-6ac7d0092d2b34.png" alt="原书行内公式" width="90" height="72" style="width:1.174em;height:auto;vertical-align:-0.162em"> 证明每一个上和不小于每一个下和。<img class="inline-scan" src="../notation/p0224/expr-116c4646badd32.png" alt="原书行内公式" width="86" height="72" style="width:1.122em;height:auto;vertical-align:-0.187em">上达布积分 F<sup>+</sup> 定义为所有分割的上和的下确界，而下达布积分 F<sup>−</sup> 定义为所有分割的下和的上确界。由 (b) 可知 F<sup>+</sup> ≥ F<sup>−</sup>。如果 F<sup>+</sup> = F<sup>−</sup>，便把这一共同的值称为 f 的达布积分。证明 f 的达布积分就是通常的黎曼积分。再证明，黎曼积分存在的充要条件是达布上、下积分均存在且相等。

<a class="formula-context" data-focus="0.03987,0.00458,0.17884,0.09798" href="../../scans/p0224/b003.png" aria-label="在原书图中定位此式">见原式</a>是定义在上的单调函数<img class="inline-scan" src="../notation/p0224/expr-8709916ed575d2.png" alt="原书行内公式" width="178" height="72" style="width:2.322em;height:auto;vertical-align:-0.213em"><img class="inline-scan" src="../notation/p0224/expr-a897ca5ca557ab.png" alt="原书行内公式" width="92" height="73" style="width:1.200em;height:auto;vertical-align:-0.162em">证明对于将一个区间分割为……，上求和与下求和之差为……<img class="inline-scan" src="../notation/p0224/m004.png" alt="原书行内记号" width="39" height="40" style="width:0.509em;height:auto;vertical-align:-0.031em">相等的单元格由下式精确给出：

[![原书图文，第 199 页](../../scans/p0224/b003.png)](../../scans/p0224/b003.png)

并几何地解释这一结果。

<a class="formula-context" data-focus="0.03932,0.47564,0.07302,0.56904" href="../../scans/p0224/b003.png" aria-label="在原书图中定位此式">见原式</a> 利用 <img class="inline-scan" src="../notation/p0224/expr-db150b3ddc5374.png" alt="原书行内公式" width="90" height="71" style="width:1.174em;height:auto;vertical-align:-0.187em"> 的结果证明达布积分存在。<img class="inline-scan" src="../notation/p0224/expr-1ee71716c6bec6.png" alt="原书行内公式" width="86" height="72" style="width:1.122em;height:auto;vertical-align:-0.188em"> 估计 <img class="inline-scan" src="../notation/p0224/expr-9fdb548d7e660a.png" alt="原书行内公式" width="205" height="56" style="width:2.674em;height:auto;vertical-align:0.008em"> 关于 <img class="inline-scan" src="../notation/p0224/expr-64cd657b5edadb.png" alt="原书行内公式" width="390" height="84" style="width:5.087em;height:auto;vertical-align:-0.358em"> 及分割的跨度，前提是分割的区间可以不相等。

<img class="inline-scan" src="../notation/p0224/expr-0bf38c2c050db0.png" alt="原书行内公式" width="98" height="73" style="width:1.278em;height:auto;vertical-align:-0.188em"> 大多 <a class="formula-context" data-focus="0.18161,0.72733,0.24353,0.82073" href="../../scans/p0224/b003.png" aria-label="在原书图中定位此式">见原式</a> 若非单调，则可写成单调 <a class="formula-context" data-focus="0.00846,0.81261,0.37686,0.90601" href="../../scans/p0224/b003.png" aria-label="在原书图中定位此式">见原式</a> 之和，其中 <a class="formula-context" data-focus="0.46394,0.81261,0.47890,0.90601" href="../../scans/p0224/b003.png" aria-label="在原书图中定位此式">见原式</a> 为非增且 <img class="inline-scan" src="../notation/p0224/expr-bb8f3ee58a165d.png" alt="原书行内公式" width="44" height="51" style="width:0.574em;height:auto;vertical-align:-0.214em"> 为非减。在这种情况下，估计上和下和之间的差。

<img class="inline-scan" src="../../scans/p0224/i003.png" alt="原书行内记号" width="58" height="56" style="width:0.757em;height:auto;vertical-align:0.000em">证明若<img class="inline-scan" src="../../scans/p0224/i004.png" alt="原书行内记号" width="140" height="81" style="width:1.826em;height:auto;vertical-align:-0.300em">在闭区间上具有连续导数<a class="formula-context" data-focus="0.00875,0.00000,0.19031,0.06376" href="../../scans/p0224/b004.png" aria-label="在原书图中定位此式">见原式</a>可以写成如习题中所述的单调函数之和。

[![原书图文，第 199 页](../../scans/p0224/b004.png)](../../scans/p0224/b004.png)

杂题 1.证明 2。证明二项式系数 <a class="formula-context" data-focus="0.51563,0.52298,0.56024,0.59246" href="../../scans/p0224/b004.png" aria-label="在原书图中定位此式">见原式</a> 满足 <img class="inline-scan" src="../notation/p0224/expr-969b96609eb7ff.png" alt="原书行内公式" width="93" height="61" style="width:1.213em;height:auto;vertical-align:-0.004em">。如果 <img class="inline-scan" src="../notation/p0224/expr-453f3ceb172abb.png" alt="原书行内公式" width="141" height="83" style="width:1.839em;height:auto;vertical-align:-0.291em"> 在 <img class="inline-scan" src="../notation/p0224/expr-36fd3844ae7094.png" alt="原书行内公式" width="365" height="73" style="width:4.761em;height:auto;vertical-align:-0.187em"> 的每一点 <img class="inline-scan" src="../notation/p0224/expr-fff5489411c412.png" alt="原书行内公式" width="42" height="40" style="width:0.548em;height:auto;vertical-align:0.035em"> 处具有导数 <a class="formula-context" data-focus="0.45947,0.79645,0.51739,0.86594" href="../../scans/p0224/b004.png" aria-label="在原书图中定位此式">见原式</a>（不必连续），且 <a class="formula-context" data-focus="0.36307,0.85839,0.42577,0.92787" href="../../scans/p0224/b004.png" aria-label="在原书图中定位此式">见原式</a> 取到值 <img class="inline-scan" src="../notation/p0224/expr-c5de09ad3827ac.png" alt="原书行内公式" width="58" height="42" style="width:0.757em;height:auto;vertical-align:-0.030em"> 和 <img class="inline-scan" src="../notation/p0224/expr-afbe615d9684f1.png" alt="原书行内公式" width="81" height="58" style="width:1.057em;height:auto;vertical-align:-0.030em">，那么它也取到 <img class="inline-scan" src="../notation/p0224/expr-80a2cdc92884ee.png" alt="原书行内公式" width="59" height="42" style="width:0.770em;height:auto;vertical-align:-0.017em"> 与 <img class="inline-scan" src="../notation/p0224/expr-2bf59e9ceb8cac.png" alt="原书行内公式" width="96" height="60" style="width:1.252em;height:auto;vertical-align:-0.043em"> 之间的每一个值 <img class="inline-scan" src="../notation/p0224/expr-74cc2139ce1465.png" alt="原书行内公式" width="45" height="53" style="width:0.587em;height:auto;vertical-align:-0.161em">。

<a id="page-225"></a>

## 第 200 页

[原始扫描页](../../scans/p0225.png)

4. 如果对区间 a ≤ x ≤ b 中的每一个 x 都有 f″(x) ≥ 0，则曲线 y = f(x) 位于它在任一点 x = ξ、y = f(ξ) 处的切线上或切线上方。

5.若<img class="inline-scan" src="../notation/p0225/expr-84d7946a22e507.png" alt="原书行内公式" width="315" height="84" style="width:3.938em;height:auto;vertical-align:-0.304em">对所有取值<img class="inline-scan" src="../notation/p0225/expr-0107e12107ab58.png" alt="原书行内公式" width="42" height="38" style="width:0.525em;height:auto;vertical-align:0.021em">在<img class="inline-scan" src="../notation/p0225/expr-d5c34b43875349.png" alt="原书行内公式" width="364" height="73" style="width:4.550em;height:auto;vertical-align:-0.192em">该函数的图像为<img class="inline-scan" src="../notation/p0225/expr-5ea505ebb88e21.png" alt="原书行内公式" width="283" height="85" style="width:3.538em;height:auto;vertical-align:-0.329em">在区间<img class="inline-scan" src="../notation/p0225/expr-caff6ccc4a8616.png" alt="原书行内公式" width="399" height="72" style="width:4.988em;height:auto;vertical-align:-0.230em">位于连接该曲线图上两点的线段之下，对于<img class="inline-scan" src="../notation/p0225/m006.png" alt="原书行内记号" width="498" height="59" style="width:6.225em;height:auto;vertical-align:-0.255em">

[![原书图文，第 200 页](../../scans/p0225/b001.png)](../../scans/p0225/b001.png)

<img class="inline-scan" src="../notation/p0225/m007.png" alt="原书行内记号" width="91" height="62" style="width:1.138em;height:auto;vertical-align:-0.042em"> 设 <img class="inline-scan" src="../notation/p0225/m008.png" alt="原书行内记号" width="142" height="83" style="width:1.775em;height:auto;vertical-align:-0.317em"> 为函数，使得 <img class="inline-scan" src="../../scans/p0225/i005.png" alt="原书行内记号" width="313" height="81" style="width:3.913em;height:auto;vertical-align:-0.313em"> 对所有 <img class="inline-scan" src="../../scans/p0225/i006.png" alt="原书行内记号" width="39" height="35" style="width:0.488em;height:auto;vertical-align:0.038em"> 的值成立，并设 <img class="inline-scan" src="../../scans/p0225/i007.png" alt="原书行内记号" width="267" height="71" style="width:3.338em;height:auto;vertical-align:-0.175em"> 为任意连续函数。则

[![原书图文，第 200 页](../../scans/p0225/b002.png)](../../scans/p0225/b002.png)

<img class="inline-scan" src="../notation/p0225/expr-0c8fd43cfd729b.png" alt="原书行内公式" width="185" height="73" style="width:2.313em;height:auto;vertical-align:-0.193em"> 直接求导并写出相应的积分 <img class="inline-scan" src="../notation/p0225/m009.png" alt="原书行内记号" width="59" height="58" style="width:0.738em;height:auto;vertical-align:-0.068em"> 设 <img class="inline-scan" src="../notation/p0225/m010.png" alt="原书行内记号" width="140" height="84" style="width:1.750em;height:auto;vertical-align:-0.343em"> 对所有实数 <img class="inline-scan" src="../notation/p0225/m011.png" alt="原书行内记号" width="58" height="43" style="width:0.725em;height:auto;vertical-align:-0.055em"> 值均具有一阶和二阶导数，证明

[![原书图文，第 200 页](../../scans/p0225/b003.png)](../../scans/p0225/b003.png)

该 <img class="inline-scan" src="../notation/p0225/expr-98958f09ab08ab.png" alt="原书行内公式" width="197" height="84" style="width:2.463em;height:auto;vertical-align:-0.342em"> 处处为正且为凹函数，<a class="formula-context" data-focus="0.61877,0.00000,0.73313,0.73630" href="../../scans/p0225/b003.png" aria-label="在原书图中定位此式">见原式</a> 为常数。
