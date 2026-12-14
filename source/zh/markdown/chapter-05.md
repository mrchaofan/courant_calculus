# 第 5 章　泰勒展开

<a id="page-465"></a>

## 第 440 页

[原始扫描页](../../scans/p0465.png)

### 5.1 引言：幂级数 {#chapter-05-s1}

在微积分学创立之初，牛顿等人发现，许多已知函数都能表示成“无穷次多项式”，即“幂级数”，其系数遵循简洁而清晰的规律。这是当时的一项重大成就。<img class="inline-scan" src="../../scans/openings/465-series1.png" alt="1/(1 − x)" width="324" height="85" style="width:3.840em;height:auto;vertical-align:-0.252em"> 和 <img class="inline-scan" src="../../scans/openings/465-series2.png" alt="1/(1 + x²)" width="350" height="84" style="width:4.148em;height:auto;vertical-align:-0.214em"> 的几何级数就是典型的例子（见第一章第 67 页）：

[![公式（1）和（1a）：两个几何级数。](../../scans/openings/465-geometric.png)](../../scans/openings/465-geometric.png)

这些展开式在开区间 <img class="inline-scan" src="../../scans/openings/465-interval.png" alt="|x| &lt; 1," width="270" height="80" style="width:3.200em;height:auto;vertical-align:-0.228em"> 上成立。

本章还将为许多其他函数导出类似的展开式，其形式如下：

[![幂级数的展开式及其求和记号。](../../scans/openings/465-power.png)](../../scans/openings/465-power.png)

其中的系数 <img class="inline-scan" src="../../scans/openings/465-coeff.png" alt="aν," width="89" height="61" style="width:1.055em;height:auto;vertical-align:-0.232em"> 都是常数。

以下是几个引人注目的例子：

[![指数、正弦与余弦函数的级数展开。](../../scans/openings/465-exp.png)](../../scans/openings/465-exp.png)

这些级数展开式对一切 *x* 都成立。

<a id="page-466"></a>

## 第 441 页

[原始扫描页](../../scans/p0466.png)

牛顿广义二项式定理。展开式

[![原书图文，第 441 页](../../scans/p0466/b001.png)](../../scans/p0466/b001.png)

对 <img class="inline-scan" src="../notation/p0466/expr-d7e35aebddb427.png" alt="原书行内公式" width="242" height="78" style="width:2.875em;height:auto;vertical-align:-0.195em"> 及任意指数 <img class="inline-scan" src="../notation/p0466/expr-ae7fad84e470aa.png" alt="原书行内公式" width="64" height="43" style="width:0.760em;height:auto;vertical-align:-0.029em"> 均成立。为阐明此类展开的确切含义，我们考虑

[![原书图文，第 441 页](../../scans/p0466/b002.png)](../../scans/p0466/b002.png)

阶为 <img class="inline-scan" src="../notation/p0466/expr-5c832b09600efa.png" alt="原书行内公式" width="39" height="42" style="width:0.463em;height:auto;vertical-align:-0.017em"> 的多项式，由级数的前 <img class="inline-scan" src="../notation/p0466/expr-70c1bc538cb2c4.png" alt="原书行内公式" width="202" height="70" style="width:2.400em;height:auto;vertical-align:-0.112em"> 项之和构成，称为第 <img class="inline-scan" src="../notation/p0466/m001.png" alt="原书行内记号" width="111" height="65" style="width:1.332em;height:auto;vertical-align:-0.052em"> 个“部分和”。

[![原书图文，第 441 页](../../scans/p0466/b003.png)](../../scans/p0466/b003.png)

公式

[![原书图文，第 441 页](../../scans/p0466/b004.png)](../../scans/p0466/b004.png)

若 <img class="inline-scan" src="../notation/p0466/expr-1d81643554c8f3.png" alt="原书行内公式" width="254" height="80" style="width:3.018em;height:auto;vertical-align:-0.159em"> 成立，则意味着：对于 <img class="inline-scan" src="../notation/p0466/m002.png" alt="原书行内记号" width="247" height="46" style="width:2.935em;height:auto;vertical-align:0.007em">，序列 <img class="inline-scan" src="../notation/p0466/m003.png" alt="原书行内记号" width="84" height="79" style="width:0.998em;height:auto;vertical-align:-0.219em"> 趋于函数 <img class="inline-scan" src="../notation/p0466/expr-c68212304f6d99.png" alt="原书行内公式" width="464" height="79" style="width:5.513em;height:auto;vertical-align:-0.219em"> 在区间 <img class="inline-scan" src="../notation/p0466/expr-26c31f98dcf1cc.png" alt="原书行内公式" width="269" height="78" style="width:3.196em;height:auto;vertical-align:-0.207em"> 内每一点 <img class="inline-scan" src="../notation/p0466/expr-55605d195221f5.png" alt="原书行内公式" width="41" height="40" style="width:0.487em;height:auto;vertical-align:0.007em"> 处的值。此时称无穷级数在区间 <img class="inline-scan" src="../notation/p0466/expr-633bbf25a13ec5.png" alt="原书行内公式" width="151" height="81" style="width:1.794em;height:auto;vertical-align:-0.231em"> 内收敛于 <img class="inline-scan" src="../notation/p0466/expr-a3163fa10e9249.png" alt="原书行内公式" width="155" height="64" style="width:1.842em;height:auto;vertical-align:-0.124em">。级数的“余项”之差，衡量了 <img class="inline-scan" src="../../scans/p0466/i002.png" alt="原书行内记号" width="149" height="78" style="width:1.770em;height:auto;vertical-align:-0.214em"> 被多项式 <img class="inline-scan" src="../notation/p0466/m004.png" alt="原书行内记号" width="179" height="81" style="width:2.127em;height:auto;vertical-align:-0.219em"> 在 <img class="inline-scan" src="../notation/p0466/m005.png" alt="原书行内记号" width="61" height="43" style="width:0.725em;height:auto;vertical-align:-0.029em"> 处逼近的精度。例如，

[![原书图文，第 441 页](../../scans/p0466/b005.png)](../../scans/p0466/b005.png)

其中余项 <img class="inline-scan" src="../notation/p0466/expr-116f678ab634ec.png" alt="原书行内公式" width="750" height="84" style="width:8.911em;height:auto;vertical-align:-0.218em"> 在 <a class="formula-context" data-focus="0.89172,0.40645,0.99161,0.55674" href="../../scans/p0466/b005.png" aria-label="在原书图中定位此式">见原式</a> 条件下，随 <img class="inline-scan" src="../notation/p0466/expr-372b1592a80bcc.png" alt="原书行内公式" width="40" height="42" style="width:0.475em;height:auto;vertical-align:-0.029em"> 增大而趋于零；因此得到无穷几何级数 <a class="formula-context" data-focus="0.74913,0.62656,0.98694,0.77686" href="../../scans/p0466/b005.png" aria-label="在原书图中定位此式">见原式</a>。为在特定情形下求得简单且易于处理的 <img class="inline-scan" src="../notation/p0466/m006.png" alt="原书行内记号" width="95" height="77" style="width:1.129em;height:auto;vertical-align:-0.243em"> 的估计值，是一项兼具理论意义与实际意义的工作。

在本章中，我们关注一类函数的展开，其中包括所有的“初等”超越函数。一个显著的事实是，在这些超越函数的展开式中，系数是以整数为变量的优美表达式。我们将通过泰勒定理来研究这些展开式；稍后在第 7 章中，我们将讨论另一种方法，即直接研究幂级数。

应强调，正如对于 <img class="inline-scan" src="../notation/p0466/m007.png" alt="原书行内记号" width="313" height="86" style="width:3.719em;height:auto;vertical-align:-0.278em"> 的几何级数那样，其无穷展开式通常仅在某个区间内有效。

<a id="page-467"></a>

## 第 442 页

[原始扫描页](../../scans/p0467.png)

[![原书图文，第 442 页](../../scans/p0467/b001.png)](../../scans/p0467/b001.png)

对于 <img class="inline-scan" src="../notation/p0467/expr-b37208c47faf71.png" alt="原书行内公式" width="219" height="79" style="width:2.551em;height:auto;vertical-align:-0.203em">，几何级数的情况，区间 <img class="inline-scan" src="../notation/p0467/expr-8c39b4ffb3cd0f.png" alt="原书行内公式" width="263" height="82" style="width:3.064em;height:auto;vertical-align:-0.226em"> 尽管该级数所表示的函数在此区间外也是良好定义的。

### 5.2 对数与反正切函数的展开 {#chapter-05-s2}

[![原书图文，第 442 页](../../scans/p0467/b002.png)](../../scans/p0467/b002.png)

<img class="inline-scan" src="../notation/p0467/m001.png" alt="原书行内记号" width="61" height="43" style="width:0.718em;height:auto;vertical-align:-0.027em"> 对数。作为简单的例子，我们首先通过积分导出对数函数和反正切函数的展开式，从几何……

[![原书图文，第 442 页](../../scans/p0467/b003.png)](../../scans/p0467/b003.png)

在 <img class="inline-scan" src="../notation/p0467/m002.png" alt="原书行内记号" width="636" height="84" style="width:7.410em;height:auto;vertical-align:-0.214em"> 中，我们将此和代入公式中的被积函数

[![原书图文，第 442 页](../../scans/p0467/b004.png)](../../scans/p0467/b004.png)

逐项积分，从而得到 <img class="inline-scan" src="../../scans/p0467/i001.png" alt="原书行内记号" width="200" height="69" style="width:2.330em;height:auto;vertical-align:-0.105em">；因此，对于任意正整数 <img class="inline-scan" src="../notation/p0467/m003.png" alt="原书行内记号" width="40" height="43" style="width:0.466em;height:auto;vertical-align:-0.028em">，函数 <img class="inline-scan" src="../notation/p0467/m004.png" alt="原书行内记号" width="467" height="86" style="width:5.441em;height:auto;vertical-align:-0.296em"> 可由 <img class="inline-scan" src="../notation/p0467/m005.png" alt="原书行内记号" width="114" height="65" style="width:1.328em;height:auto;vertical-align:-0.040em"> 次多项式来近似，

[![原书图文，第 442 页](../../scans/p0467/b005.png)](../../scans/p0467/b005.png)

并且余项 <img class="inline-scan" src="../../scans/p0467/i002.png" alt="原书行内记号" width="94" height="75" style="width:1.095em;height:auto;vertical-align:-0.198em"> 表示此近似的“误差”。

为了评估此近似的精度，我们估计余项 <img class="inline-scan" src="../notation/p0467/m006.png" alt="原书行内记号" width="114" height="91" style="width:1.328em;height:auto;vertical-align:-0.191em">。如果我们首先假设 <img class="inline-scan" src="../../scans/p0467/i004.png" alt="原书行内记号" width="465" height="75" style="width:5.417em;height:auto;vertical-align:-0.163em">，那么在 <img class="inline-scan" src="../notation/p0467/m007.png" alt="原书行内记号" width="53" height="80" style="width:0.617em;height:auto;vertical-align:-0.214em"> 的绝对值上，在整个积分区间内，被积函数 <a class="formula-context" data-focus="0.60440,0.00000,0.68770,0.16320" href="../../scans/p0467/b006.png" aria-label="在原书图中定位此式">见原式</a> 处处不超过 <img class="inline-scan" src="../notation/p0467/m008.png" alt="原书行内记号" width="527" height="80" style="width:6.140em;height:auto;vertical-align:-0.215em">。因此

[![原书图文，第 442 页](../../scans/p0467/b006.png)](../../scans/p0467/b006.png)

因此，对于闭区间 <img class="inline-scan" src="../notation/p0467/m010.png" alt="原书行内记号" width="449" height="77" style="width:5.231em;height:auto;vertical-align:-0.180em"> 内（包含 <img class="inline-scan" src="../../scans/p0467/i005.png" alt="原书行内记号" width="280" height="59" style="width:3.262em;height:auto;vertical-align:0.035em">）的每一个 <img class="inline-scan" src="../notation/p0467/m009.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:0.042em"> 值，只要选取 <img class="inline-scan" src="../../scans/p0467/i006.png" alt="原书行内记号" width="39" height="40" style="width:0.454em;height:auto;vertical-align:0.012em">，该余项便可任意小。

<a id="page-468"></a>

## 第 443 页

[原始扫描页](../../scans/p0468.png)

[![原书图文，第 443 页](../../scans/p0468/b001.png)](../../scans/p0468/b001.png)

足够大 <img class="inline-scan" src="../notation/p0468/expr-ca2f9fbdab7ade.png" alt="原书行内公式" width="389" height="87" style="width:4.715em;height:auto;vertical-align:-0.284em"> 对于 <img class="inline-scan" src="../notation/p0468/expr-4f553d6da84c2a.png" alt="原书行内公式" width="215" height="70" style="width:2.606em;height:auto;vertical-align:-0.114em">，端点 <img class="inline-scan" src="../notation/p0468/expr-975613062c941c.png" alt="原书行内公式" width="203" height="62" style="width:2.461em;height:auto;vertical-align:-0.017em"> 必须被省略；我们必须将 <img class="inline-scan" src="../notation/p0468/expr-0eaa3ce25e2c38.png" alt="原书行内公式" width="45" height="40" style="width:0.545em;height:auto;vertical-align:0.019em"> 限制在半开区间 <img class="inline-scan" src="../notation/p0468/expr-f5aabeac183a28.png" alt="原书行内公式" width="405" height="77" style="width:4.909em;height:auto;vertical-align:-0.199em"> 上，此时被积函数不改变符号，且其绝对值不超过 <img class="inline-scan" src="../notation/p0468/expr-5d3f646f26888d.png" alt="原书行内公式" width="382" height="85" style="width:4.630em;height:auto;vertical-align:-0.235em">；因此，对于 <a class="formula-context" data-focus="0.54818,0.00410,0.69803,0.28064" href="../../scans/p0468/b002.png" aria-label="在原书图中定位此式">见原式</a>，我们得到如下估计

[![原书图文，第 443 页](../../scans/p0468/b002.png)](../../scans/p0468/b002.png)

因此，若 <img class="inline-scan" src="../../scans/p0468/i001.png" alt="原书行内记号" width="41" height="38" style="width:0.497em;height:auto;vertical-align:0.024em"> 固定，则当 <img class="inline-scan" src="../notation/p0468/m001.png" alt="原书行内记号" width="40" height="43" style="width:0.485em;height:auto;vertical-align:-0.041em"> 时，余项任意小。

[![原书图文，第 443 页](../../scans/p0468/b003.png)](../../scans/p0468/b003.png)

充分大。当然，该估计对 <img class="inline-scan" src="../notation/p0468/m002.png" alt="原书行内记号" width="233" height="66" style="width:2.824em;height:auto;vertical-align:-0.078em"> 无意义。总之，

[![原书图文，第 443 页](../../scans/p0468/b004.png)](../../scans/p0468/b004.png)

其中余项 <img class="inline-scan" src="../../scans/p0468/i003.png" alt="原书行内记号" width="94" height="75" style="width:1.139em;height:auto;vertical-align:-0.218em"> 在 <img class="inline-scan" src="../../scans/p0468/i004.png" alt="原书行内记号" width="39" height="42" style="width:0.473em;height:auto;vertical-align:-0.012em"> 增大时趋于零，前提是 <img class="inline-scan" src="../../scans/p0468/i005.png" alt="原书行内记号" width="42" height="39" style="width:0.509em;height:auto;vertical-align:0.012em">

[![原书图文，第 443 页](../../scans/p0468/b005.png)](../../scans/p0468/b005.png)

位于半开区间 <img class="inline-scan" src="../notation/p0468/expr-baefd2551fc192.png" alt="原书行内公式" width="470" height="78" style="width:5.697em;height:auto;vertical-align:-0.211em">。事实上，这一推理为余项建立了一个“一致”估计，该估计独立于 <img class="inline-scan" src="../../scans/p0468/i006.png" alt="原书行内记号" width="42" height="38" style="width:0.509em;height:auto;vertical-align:0.024em">，且对区间内 <img class="inline-scan" src="../../scans/p0468/i007.png" alt="原书行内记号" width="43" height="39" style="width:0.521em;height:auto;vertical-align:0.024em"> 的所有值均有效。

[![原书图文，第 443 页](../../scans/p0468/b006.png)](../../scans/p0468/b006.png)

<img class="inline-scan" src="../notation/p0468/expr-2732e0ba03a403.png" alt="原书行内公式" width="638" height="78" style="width:7.733em;height:auto;vertical-align:-0.175em"> 其中 <img class="inline-scan" src="../notation/p0468/expr-49a86f39808803.png" alt="原书行内公式" width="43" height="66" style="width:0.521em;height:auto;vertical-align:-0.041em"> 为任意满足 <img class="inline-scan" src="../notation/p0468/expr-10675676c4c250.png" alt="原书行内公式" width="407" height="80" style="width:4.933em;height:auto;vertical-align:-0.199em"> 的数，即 <img class="inline-scan" src="../notation/p0468/m003.png" alt="原书行内记号" width="541" height="85" style="width:6.558em;height:auto;vertical-align:-0.211em">。余项 <img class="inline-scan" src="../../scans/p0468/i008.png" alt="原书行内记号" width="96" height="75" style="width:1.164em;height:auto;vertical-align:-0.218em"> 在半开区间 <img class="inline-scan" src="../notation/p0468/expr-6e5aea60cddc66.png" alt="原书行内公式" width="441" height="76" style="width:5.345em;height:auto;vertical-align:-0.175em"> 内趋于零这一事实，表述为：在此区间内，对数函数由无穷级数 <img class="inline-scan" src="../notation/p0468/m004.png" alt="原书行内记号" width="220" height="65" style="width:2.667em;height:auto;vertical-align:-0.040em"> 给出。

[![原书图文，第 443 页](../../scans/p0468/b007.png)](../../scans/p0468/b007.png)

若将此特定值 <a class="formula-context" data-focus="0.47296,0.82295,0.58328,0.99572" href="../../scans/p0468/b007.png" aria-label="在原书图中定位此式">见原式</a> 代入该级数，我们便得到如下著名的公式：

[![原书图文，第 443 页](../../scans/p0468/b008.png)](../../scans/p0468/b008.png)

这是那些关系之一，其发现给早期微积分的先驱们留下了深刻印象。

[![原书图文，第 443 页](../../scans/p0468/b009.png)](../../scans/p0468/b009.png)

对于开区间 <img class="inline-scan" src="../notation/p0468/expr-c774e51b6e7fb0.png" alt="原书行内公式" width="467" height="76" style="width:5.661em;height:auto;vertical-align:-0.187em">，我们只需在 <img class="inline-scan" src="../notation/p0468/m006.png" alt="原书行内记号" width="95" height="81" style="width:1.152em;height:auto;vertical-align:-0.234em"> 中将 <img class="inline-scan" src="../notation/p0468/m005.png" alt="原书行内记号" width="44" height="41" style="width:0.533em;height:auto;vertical-align:0.008em"> 替换为 <img class="inline-scan" src="../notation/p0468/expr-ccf5d7dcfb3d77.png" alt="原书行内公式" width="114" height="41" style="width:1.382em;height:auto;vertical-align:0.031em"> 即可得到

[![原书图文，第 443 页](../../scans/p0468/b010.png)](../../scans/p0468/b010.png)

其中 <img class="inline-scan" src="../../scans/p0468/i010.png" alt="原书行内记号" width="20" height="30" style="width:0.279em;height:auto;vertical-align:0.349em">我们留给读者作为习题去验证：对于所有的值，<img class="inline-scan" src="../../scans/p0468/i011.png" alt="原书行内记号" width="37" height="32" style="width:0.516em;height:auto;vertical-align:0.028em">对于其中<img class="inline-scan" src="../../scans/p0468/i012.png" alt="原书行内记号" width="206" height="69" style="width:2.874em;height:auto;vertical-align:-0.153em">余项不仅不趋于零，而且事实上，当 n 趋于无穷时，IRn 增长至无穷大，<img class="inline-scan" src="../../scans/p0468/i014.png" alt="原书行内记号" width="34" height="34" style="width:0.474em;height:auto;vertical-align:0.000em">增加，因此对于这样的值<img class="inline-scan" src="../../scans/p0468/i015.png" alt="原书行内记号" width="37" height="32" style="width:0.516em;height:auto;vertical-align:0.028em">该多项式不是对数函数良好的近似，且随着（项数）的增加，近似效果变得更差。<img class="inline-scan" src="../../scans/p0468/i016.png" alt="原书行内记号" width="51" height="35" style="width:0.712em;height:auto;vertical-align:0.000em">

<a id="page-469"></a>

## 第 444 页

[原始扫描页](../../scans/p0469.png)

取 <img class="inline-scan" src="../notation/p0469/m001.png" alt="原书行内记号" width="41" height="43" style="width:0.482em;height:auto;vertical-align:-0.027em"> 为偶数，并从 <img class="inline-scan" src="../notation/p0469/m003.png" alt="原书行内记号" width="157" height="81" style="width:1.847em;height:auto;vertical-align:-0.227em"> 中减去 <img class="inline-scan" src="../notation/p0469/m002.png" alt="原书行内记号" width="95" height="81" style="width:1.118em;height:auto;vertical-align:-0.227em">，则得

[![原书图文，第 444 页](../../scans/p0469/b001.png)](../../scans/p0469/b001.png)

其中余项 <img class="inline-scan" src="../../scans/p0469/i001.png" alt="原书行内记号" width="93" height="88" style="width:1.094em;height:auto;vertical-align:-0.188em"> 由下式给出：

[![原书图文，第 444 页](../../scans/p0469/b002.png)](../../scans/p0469/b002.png)

并且，当 <img class="inline-scan" src="../../scans/p0469/i002.png" alt="原书行内记号" width="321" height="63" style="width:3.776em;height:auto;vertical-align:-0.024em"> 按照 [第 233 页](chapter-03.md#page-258)。 定义时，

[![原书图文，第 444 页](../../scans/p0469/b003.png)](../../scans/p0469/b003.png)

注意到 <img class="inline-scan" src="../notation/p0469/m004.png" alt="原书行内记号" width="842" height="84" style="width:9.906em;height:auto;vertical-align:-0.227em">，我们通过积分的简单估计得出

[![原书图文，第 444 页](../../scans/p0469/b004.png)](../../scans/p0469/b004.png)

因此，余项 <img class="inline-scan" src="../../scans/p0469/i004.png" alt="原书行内记号" width="91" height="87" style="width:1.071em;height:auto;vertical-align:-0.188em"> 随 <img class="inline-scan" src="../../scans/p0469/i005.png" alt="原书行内记号" width="38" height="41" style="width:0.447em;height:auto;vertical-align:0.000em"> 增大而趋于零，这一事实同样通过将展开式写为无穷级数来表达：

[![原书图文，第 444 页](../../scans/p0469/b005.png)](../../scans/p0469/b005.png)

对于所有满足 <img class="inline-scan" src="../notation/p0469/expr-fbe8dc42c896e4.png" alt="原书行内公式" width="268" height="79" style="width:3.153em;height:auto;vertical-align:-0.193em"> 的 <a class="formula-context" data-focus="0.24141,0.56973,0.25516,0.78629" href="../../scans/p0469/b005.png" aria-label="在原书图中定位此式">见原式</a> 值，顺便提及，该结果也可以通过直接对 <img class="inline-scan" src="../notation/p0469/m005.png" alt="原书行内记号" width="369" height="85" style="width:4.341em;height:auto;vertical-align:-0.240em"> 的几何级数进行积分而得到。该公式的一个优点是，当 <img class="inline-scan" src="../../scans/p0469/i006.png" alt="原书行内记号" width="42" height="38" style="width:0.494em;height:auto;vertical-align:0.035em"> 遍历区间从

[![原书图文，第 444 页](../../scans/p0469/b006.png)](../../scans/p0469/b006.png)

<img class="inline-scan" src="../notation/p0469/expr-68d18c7f5f14f1.png" alt="原书行内公式" width="105" height="61" style="width:1.235em;height:auto;vertical-align:-0.040em"> 至 <img class="inline-scan" src="../notation/p0469/expr-d25fa045154a05.png" alt="原书行内公式" width="179" height="76" style="width:2.106em;height:auto;vertical-align:-0.193em"> 表达式 <img class="inline-scan" src="../notation/p0469/expr-66e4ba4ef96246.png" alt="原书行内公式" width="550" height="84" style="width:6.471em;height:auto;vertical-align:-0.217em"> 遍历所有正数。

因此，如果 <img class="inline-scan" src="../../scans/p0469/i007.png" alt="原书行内记号" width="41" height="39" style="width:0.482em;height:auto;vertical-align:0.035em"> 的值选取适当，该级数使我们能够计算任意正数的对数值，其误差不超过对 <img class="inline-scan" src="../../scans/p0469/i008.png" alt="原书行内记号" width="111" height="88" style="width:1.306em;height:auto;vertical-align:-0.200em"> <img class="inline-scan" src="../notation/p0469/m006.png" alt="原书行内记号" width="61" height="62" style="width:0.718em;height:auto;vertical-align:-0.064em"> 的上述估计。反正切函数我们可以以与对数类似的方式处理反正切函数，从公式开始

[![原书图文，第 444 页](../../scans/p0469/b007.png)](../../scans/p0469/b007.png)

其中现在 <a class="formula-context" data-focus="0.19233,0.26279,0.44976,0.35706" href="../../scans/p0469/b007.png" aria-label="在原书图中定位此式">见原式</a>。

通过积分 <img class="inline-scan" src="../notation/p0469/m007.png" alt="原书行内记号" width="770" height="87" style="width:9.112em;height:auto;vertical-align:-0.265em">，我们得到

<a id="page-470"></a>

## 第 445 页

[原始扫描页](../../scans/p0470.png)

我们立刻看到，在闭区间 <img class="inline-scan" src="../../scans/p0470/i001.png" alt="原书行内记号" width="440" height="75" style="width:5.280em;height:auto;vertical-align:-0.168em"> 中，余项 <img class="inline-scan" src="../../scans/p0470/i002.png" alt="原书行内记号" width="95" height="75" style="width:1.140em;height:auto;vertical-align:-0.228em"> 随着 <img class="inline-scan" src="../../scans/p0470/i003.png" alt="原书行内记号" width="39" height="40" style="width:0.468em;height:auto;vertical-align:-0.012em"> 的增加而趋于零，因为

[![原书图文，第 445 页](../../scans/p0470/b001.png)](../../scans/p0470/b001.png)

从余项的公式，我们也可以很容易地证明：对于

[![原书图文，第 445 页](../../scans/p0470/b002.png)](../../scans/p0470/b002.png)

<a class="formula-context" data-focus="0.01022,0.00000,0.10623,0.52323" href="../../scans/p0470/b002.png" aria-label="在原书图中定位此式">见原式</a> 当 <img class="inline-scan" src="../notation/p0470/m001.png" alt="原书行内记号" width="40" height="43" style="width:0.480em;height:auto;vertical-align:-0.029em"> 增大时，余项的绝对值趋于无穷大。

因此，我们推导出无穷级数

[![原书图文，第 445 页](../../scans/p0470/b003.png)](../../scans/p0470/b003.png)

该式对闭区间 <img class="inline-scan" src="../notation/p0470/m002.png" alt="原书行内记号" width="267" height="79" style="width:3.204em;height:auto;vertical-align:-0.197em"> 有效。由于 <img class="inline-scan" src="../notation/p0470/m003.png" alt="原书行内记号" width="584" height="85" style="width:7.008em;height:auto;vertical-align:-0.221em">，对于 <img class="inline-scan" src="../notation/p0470/m004.png" alt="原书行内记号" width="232" height="75" style="width:2.784em;height:auto;vertical-align:-0.185em"> 我们得到 <img class="inline-scan" src="../notation/p0470/m005.png" alt="原书行内记号" width="592" height="86" style="width:7.104em;height:auto;vertical-align:-0.305em"> 级数，其表达式与之前为 <img class="inline-scan" src="../../scans/p0470/i004.png" alt="原书行内记号" width="194" height="84" style="width:2.328em;height:auto;vertical-align:-0.276em"> 所得到的表达式一样显著。

### 5.3 泰勒定理 {#chapter-05-s3}

[![原书图文，第 445 页](../../scans/p0470/b004.png)](../../scans/p0470/b004.png)

牛顿的弟子泰勒观察到，多项式的初等展开式可以推广到非多项式函数，前提是这些函数具有足够的可微性，且其定义域得到适当的限制。

<img class="inline-scan" src="../../scans/p0470/i005.png" alt="原书行内记号" width="60" height="41" style="width:0.758em;height:auto;vertical-align:-0.038em"> 多项式的泰勒表示

[![原书图文，第 445 页](../../scans/p0470/b005.png)](../../scans/p0470/b005.png)

这是一个关于变量 <img class="inline-scan" src="../../scans/p0470/i006.png" alt="原书行内记号" width="41" height="38" style="width:0.492em;height:auto;vertical-align:0.036em"> 的 <img class="inline-scan" src="../notation/p0470/m006.png" alt="原书行内记号" width="63" height="56" style="width:0.756em;height:auto;vertical-align:-0.185em"> 次多项式的完全初等代数公式，设其为

[![原书图文，第 445 页](../../scans/p0470/b006.png)](../../scans/p0470/b006.png)

如果我们把 <img class="inline-scan" src="../notation/p0470/m007.png" alt="原书行内记号" width="44" height="40" style="width:0.528em;height:auto;vertical-align:0.031em"> 替换为 <img class="inline-scan" src="../notation/p0470/m008.png" alt="原书行内记号" width="376" height="73" style="width:4.512em;height:auto;vertical-align:-0.113em">，并将每一项按 <img class="inline-scan" src="../../scans/p0470/i009.png" alt="原书行内记号" width="60" height="75" style="width:0.720em;height:auto;vertical-align:-0.144em"> 的幂展开，那么立刻就能得到一个如下形式的表达式

[![原书图文，第 445 页](../../scans/p0470/b007.png)](../../scans/p0470/b007.png)

泰勒公式是如下关系：

[![原书图文，第 445 页](../../scans/p0470/b008.png)](../../scans/p0470/b008.png)

对于系数 <img class="inline-scan" src="../notation/p0470/expr-6257a552b4f38b.png" alt="原书行内公式" width="62" height="64" style="width:0.744em;height:auto;vertical-align:-0.269em">，将其表示为 <img class="inline-scan" src="../notation/p0470/expr-9ab26d17be6e68.png" alt="原书行内公式" width="60" height="87" style="width:0.720em;height:auto;vertical-align:-0.281em"> 及其在 <img class="inline-scan" src="../notation/p0470/expr-7287fb53cce9c6.png" alt="原书行内公式" width="229" height="44" style="width:2.748em;height:auto;vertical-align:-0.029em"> 处的导数；为了证明这一事实，我们将量 <img class="inline-scan" src="../notation/p0470/m009.png" alt="原书行内记号" width="375" height="64" style="width:4.500em;height:auto;vertical-align:-0.029em"> 视为自变量。

<a id="page-471"></a>

## 第 446 页

[原始扫描页](../../scans/p0471.png)

变量。应用链式法则可知，对 <i>h</i> 求导等同于对 <i>b</i> = <i>a</i> + <i>h</i> 求导。对式（8）逐次关于 <i>h</i> 求导，并在每次求导后代入 <i>h</i> = 0，便依次得到

[![多项式各项系数与各阶导数的关系](../scans/zh-edited/471-coefficients.png)](../scans/zh-edited/471-coefficients.png)

从而确实得到多项式的泰勒公式：

[![式（9）　多项式的泰勒公式](../scans/zh-edited/471-polynomial.png)](../scans/zh-edited/471-polynomial.png)

<i>n</i> 次多项式的 <i>n</i> + 1 阶导数为零，所以式（9）自然到此为止。这里所说的公式（9），从初等代数的角度看，只不过是把按 <i>a</i> + <i>h</i> 的幂排列的多项式重新整理为按 <i>h</i> 的幂排列的多项式。

#### b. 非多项式函数的泰勒公式

牛顿和他的第一代学生大胆地把式（9）用于非多项式函数。这时展开式并不自动在第 <i>n</i> 项终止；他们索性让 <i>n</i> 无限增大。对于许多重要的特殊函数，我们以后会证明这种做法是合理的。

设函数 <i>f</i> 在包含 <i>a</i> 与 <i>a</i> + <i>h</i> 的区间内至少可微 <i>n</i> 次。此时当然不能再像式（9）那样，把 <i>f</i>(<i>a</i> + <i>h</i>) 直接写成 <i>h</i> 的有限个幂的和。为了计入两者的差异，我们试着加入一个“余项” <i>R</i>ₙ，写成

[![式（10）　带余项的泰勒公式](../scans/zh-edited/471-remainder.png)](../scans/zh-edited/471-remainder.png)

实际上，式（10）只是给出了校正项 <i>R</i>ₙ 的定义，并且表达了这样一种期望：当 <i>n</i> → ∞ 时，<i>R</i>ₙ 会变小并趋于零。若余项确实趋于零，对式（10）取 <i>n</i> → ∞ 的极限就得到展开式

[![式（11）　泰勒级数](../scans/zh-edited/471-infinite-series.png)](../scans/zh-edited/471-infinite-series.png)

它把 <i>f</i>(<i>x</i>) 表示为 <i>h</i> 的无穷幂级数。接下来的关键问题，远比第 5.3a 节的代数运算困难，就是要设法估计

<a id="page-472"></a>

## 第 447 页

[原始扫描页](../../scans/p0472.png)

余项 <img class="inline-scan" src="../notation/p0472/m001.png" alt="原书行内记号" width="95" height="77" style="width:1.107em;height:auto;vertical-align:-0.214em">，使得由 <img class="inline-scan" src="../notation/p0472/m002.png" alt="原书行内记号" width="41" height="44" style="width:0.478em;height:auto;vertical-align:-0.027em"> 次有限泰勒多项式在 <img class="inline-scan" src="../notation/p0472/m003.png" alt="原书行内记号" width="42" height="66" style="width:0.489em;height:auto;vertical-align:-0.039em"> 处对泰勒表示的精度为

[![原书图文，第 447 页](../../scans/p0472/b001.png)](../../scans/p0472/b001.png)

并且对 <img class="inline-scan" src="../notation/p0472/m004.png" alt="原书行内记号" width="272" height="58" style="width:3.169em;height:auto;vertical-align:-0.145em"> 取极限的过程可以严格探讨。泰勒多项式 <img class="inline-scan" src="../notation/p0472/expr-f6fa7beeb0acd6.png" alt="原书行内公式" width="179" height="82" style="width:2.085em;height:auto;vertical-align:-0.214em"> 是 <img class="inline-scan" src="../notation/p0472/expr-013f1da87d113c.png" alt="原书行内公式" width="318" height="87" style="width:3.705em;height:auto;vertical-align:-0.273em"> 的近似，其含义在于：当 <img class="inline-scan" src="../../scans/p0472/i002.png" alt="原书行内记号" width="209" height="62" style="width:2.435em;height:auto;vertical-align:-0.012em"> 时，函数 <img class="inline-scan" src="../notation/p0472/m005.png" alt="原书行内记号" width="85" height="79" style="width:0.990em;height:auto;vertical-align:-0.225em"> 与 <img class="inline-scan" src="../notation/p0472/m006.png" alt="原书行内记号" width="64" height="87" style="width:0.746em;height:auto;vertical-align:-0.283em"> 以及它们的导数

[![原书图文，第 447 页](../../scans/p0472/b002.png)](../../scans/p0472/b002.png)

至 <img class="inline-scan" src="../notation/p0472/expr-682e653fbe099f.png" alt="原书行内公式" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.027em"> 阶吻合，因此差 <img class="inline-scan" src="../notation/p0472/expr-2aa011c61cc68b.png" alt="原书行内公式" width="460" height="87" style="width:5.359em;height:auto;vertical-align:-0.272em"> 在 <img class="inline-scan" src="../../scans/p0472/i004.png" alt="原书行内记号" width="208" height="42" style="width:2.423em;height:auto;vertical-align:-0.023em"> 处连同其前 <img class="inline-scan" src="../notation/p0472/m007.png" alt="原书行内记号" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.039em"> 阶导数一同为零。

### 5.4 余项的表达式与估计 {#chapter-05-s4}

[![5.4 余项的表达式与估计](../../scans/p0472/b003.png)](../../scans/p0472/b003.png)

<img class="inline-scan" src="../../scans/p0472/i006.png" alt="原书行内记号" width="60" height="41" style="width:0.720em;height:auto;vertical-align:-0.036em"> 柯西与拉格朗日的表达式

[![原书图文，第 447 页](../../scans/p0472/b004.png)](../../scans/p0472/b004.png)

余项 <img class="inline-scan" src="../../scans/p0472/i007.png" alt="原书行内记号" width="115" height="75" style="width:1.340em;height:auto;vertical-align:-0.186em"> 的直接表示及其绝对值估计是泰勒定理的核心。这些结果可以基于微积分的拉格朗日中值定理轻易获得。此外，它们还与函数 <img class="inline-scan" src="../../scans/p0472/i008.png" alt="原书行内记号" width="153" height="79" style="width:1.783em;height:auto;vertical-align:-0.210em"> 的线性逼近密切相关。

[![原书图文，第 447 页](../../scans/p0472/b005.png)](../../scans/p0472/b005.png)

微分（参见 [第 179 页](chapter-02.md#page-204)）。让我们首先重新审视这一近似。

[![原书图文，第 447 页](../../scans/p0472/b006.png)](../../scans/p0472/b006.png)

在点 <img class="inline-scan" src="../notation/p0472/m009.png" alt="原书行内记号" width="44" height="45" style="width:0.513em;height:auto;vertical-align:-0.051em"> 处的导数定义仅表明：当 <img class="inline-scan" src="../notation/p0472/expr-cbe4a9d8c283ff.png" alt="原书行内公式" width="229" height="65" style="width:2.668em;height:auto;vertical-align:0.008em"> 时，<img class="inline-scan" src="../notation/p0472/expr-ea2bf01f828c71.png" alt="原书行内公式" width="1129" height="88" style="width:13.153em;height:auto;vertical-align:-0.190em"> 成立，其中 <img class="inline-scan" src="../notation/p0472/expr-8751901fb02564.png" alt="原书行内公式" width="200" height="62" style="width:2.330em;height:auto;vertical-align:0.020em">。我们可以通过确定 <a class="formula-context" data-focus="0.90109,0.66542,0.91301,1.00000" href="../../scans/p0472/b006.png" aria-label="在原书图中定位此式">见原式</a> 实际上阶数至少不大于 <img class="inline-scan" src="../../scans/p0472/i009.png" alt="原书行内记号" width="62" height="76" style="width:0.722em;height:auto;vertical-align:-0.151em">，从而获得较为精确的近似，前提是不仅 <img class="inline-scan" src="../../scans/p0472/i010.png" alt="原书行内记号" width="79" height="80" style="width:0.920em;height:auto;vertical-align:-0.198em"> 而且 <img class="inline-scan" src="../../scans/p0472/i011.png" alt="原书行内记号" width="86" height="81" style="width:1.002em;height:auto;vertical-align:-0.221em"> 存在，并且在区间 <img class="inline-scan" src="../../scans/p0472/i012.png" alt="原书行内记号" width="60" height="61" style="width:0.699em;height:auto;vertical-align:-0.035em"> 上连续。该估计是在我们再次写出 <img class="inline-scan" src="../notation/p0472/expr-deedaf3163794b.png" alt="原书行内公式" width="396" height="77" style="width:4.614em;height:auto;vertical-align:-0.145em">、引入余项 <img class="inline-scan" src="../notation/p0472/expr-a2d2b116c3c4a8.png" alt="原书行内公式" width="60" height="63" style="width:0.699em;height:auto;vertical-align:-0.051em"> 之后得到的，通过

[![原书图文，第 447 页](../../scans/p0472/b007.png)](../../scans/p0472/b007.png)

现在考虑 <img class="inline-scan" src="../../scans/p0472/i013.png" alt="原书行内记号" width="39" height="62" style="width:0.454em;height:auto;vertical-align:-0.023em"> 为定值，而初始点 <img class="inline-scan" src="../../scans/p0472/i014.png" alt="原书行内记号" width="42" height="42" style="width:0.489em;height:auto;vertical-align:-0.023em"> 为变量；该方程在区间 <img class="inline-scan" src="../../scans/p0472/i017.png" alt="原书行内记号" width="69" height="70" style="width:0.804em;height:auto;vertical-align:-0.151em"> 内将 <img class="inline-scan" src="../../scans/p0472/i015.png" alt="原书行内记号" width="58" height="59" style="width:0.676em;height:auto;vertical-align:-0.023em"> 定义为 <img class="inline-scan" src="../../scans/p0472/i016.png" alt="原书行内记号" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.023em"> 的函数，则对变量 <img class="inline-scan" src="../../scans/p0472/i018.png" alt="原书行内记号" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.012em"> 求导，由于 <img class="inline-scan" src="../notation/p0472/m010.png" alt="原书行内记号" width="151" height="80" style="width:1.759em;height:auto;vertical-align:-0.214em"> 为常数，左端为零，而乘积求导法则表明

[![原书图文，第 447 页](../../scans/p0472/b008.png)](../../scans/p0472/b008.png)

因此

[![原书图文，第 447 页](../../scans/p0472/b009.png)](../../scans/p0472/b009.png)

当 a = b 时，显然 R(b) = 0。由微分中值定理，有 [R(a) − R(b)]/(b − a) = −R′(ξ)，其中 ξ 是 a 与 b 之间的某个值。由于 R(b) = 0，可得 R(a) = −(b − a)R′(ξ) = −hR′(ξ)。再由式 (14) 得 R′(ξ) = −(b − ξ)f″(ξ)，进而有 |R′(ξ)| < h|f″(ξ)|，因为 |b − ξ| ≤ h。

<a id="page-473"></a>

## 第 448 页

[原始扫描页](../../scans/p0473.png)

由于 <img class="inline-scan" src="../notation/p0473/m001.png" alt="原书行内记号" width="222" height="90" style="width:2.586em;height:auto;vertical-align:-0.261em"> 在 <img class="inline-scan" src="../../scans/p0473/i002.png" alt="原书行内记号" width="61" height="54" style="width:0.711em;height:auto;vertical-align:-0.163em"> 附近的某个区间内有界，我们最终得到一个估计式，表明余项或“误差” <img class="inline-scan" src="../../scans/p0473/i003.png" alt="原书行内记号" width="95" height="76" style="width:1.107em;height:auto;vertical-align:-0.245em"> 在 <img class="inline-scan" src="../../scans/p0473/i004.png" alt="原书行内记号" width="69" height="61" style="width:0.804em;height:auto;vertical-align:-0.012em"> 中至少是二阶小量。

[![原书图文，第 448 页](../../scans/p0473/b001.png)](../../scans/p0473/b001.png)

我们<img class="inline-scan" src="../notation/p0473/m002.png" alt="原书行内记号" width="149" height="55" style="width:1.736em;height:auto;vertical-align:0.007em">从特例<img class="inline-scan" src="../../scans/p0473/i006.png" alt="原书行内记号" width="199" height="60" style="width:2.318em;height:auto;vertical-align:0.000em">至任何阶的<img class="inline-scan" src="../notation/p0473/m003.png" alt="原书行内记号" width="61" height="44" style="width:0.711em;height:auto;vertical-align:-0.040em">余项的直接刻画<img class="inline-scan" src="../../scans/p0473/i008.png" alt="原书行内记号" width="94" height="76" style="width:1.095em;height:auto;vertical-align:-0.221em">是通过同样的方式达到的

[![原书图文，第 448 页](../../scans/p0473/b002.png)](../../scans/p0473/b002.png)

如同 <img class="inline-scan" src="../notation/p0473/expr-f278c2dfb6bf09.png" alt="原书行内公式" width="229" height="64" style="width:2.668em;height:auto;vertical-align:-0.028em"> 所述，装置我们假设 <img class="inline-scan" src="../notation/p0473/expr-beaf9ccbf96344.png" alt="原书行内公式" width="44" height="44" style="width:0.513em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0473/expr-54714790f1cd89.png" alt="原书行内公式" width="376" height="73" style="width:4.381em;height:auto;vertical-align:-0.121em"> 是区间 <img class="inline-scan" src="../notation/p0473/m004.png" alt="原书行内记号" width="51" height="62" style="width:0.594em;height:auto;vertical-align:-0.005em"> 中的点，在该区间内 <img class="inline-scan" src="../../scans/p0473/i010.png" alt="原书行内记号" width="149" height="77" style="width:1.736em;height:auto;vertical-align:-0.186em"> 有定义且具有连续导数，直到

[![原书图文，第 448 页](../../scans/p0473/b003.png)](../../scans/p0473/b003.png)

至 <img class="inline-scan" src="../notation/p0473/expr-1490e646176292.png" alt="原书行内公式" width="228" height="71" style="width:2.656em;height:auto;vertical-align:-0.110em"> 阶我们将 <img class="inline-scan" src="../notation/p0473/expr-bddf8956082d8e.png" alt="原书行内公式" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.028em"> 视为自变量，并保持终点 <img class="inline-scan" src="../../scans/p0473/i011.png" alt="原书行内记号" width="40" height="62" style="width:0.466em;height:auto;vertical-align:0.000em"> 固定。在公式 <img class="inline-scan" src="../../scans/p0473/i012.png" alt="原书行内记号" width="416" height="86" style="width:4.847em;height:auto;vertical-align:-0.268em"> 中，该公式定义了 <img class="inline-scan" src="../notation/p0473/m005.png" alt="原书行内记号" width="213" height="82" style="width:2.482em;height:auto;vertical-align:-0.226em">，我们将 <img class="inline-scan" src="../notation/p0473/m006.png" alt="原书行内记号" width="212" height="64" style="width:2.470em;height:auto;vertical-align:-0.016em"> 写为 <img class="inline-scan" src="../notation/p0473/m007.png" alt="原书行内记号" width="60" height="64" style="width:0.699em;height:auto;vertical-align:-0.028em"> 的替代。对公式进行微分，并考虑到 <img class="inline-scan" src="../../scans/p0473/i018.png" alt="原书行内记号" width="152" height="78" style="width:1.771em;height:auto;vertical-align:-0.186em"> 为常数，根据乘积法则，几乎每一项都相互抵消，我们只剩下公式。

[![原书图文，第 448 页](../../scans/p0473/b004.png)](../../scans/p0473/b004.png)

对于区间内每一个值 <img class="inline-scan" src="../../scans/p0473/i019.png" alt="原书行内记号" width="39" height="42" style="width:0.454em;height:auto;vertical-align:-0.012em">。由于当 <img class="inline-scan" src="../../scans/p0473/i020.png" alt="原书行内记号" width="209" height="63" style="width:2.435em;height:auto;vertical-align:-0.023em"> 成立时，余项 <img class="inline-scan" src="../notation/p0473/m008.png" alt="原书行内记号" width="96" height="77" style="width:1.118em;height:auto;vertical-align:-0.226em"> 为零，因此关于其导数作为 <img class="inline-scan" src="../notation/p0473/m009.png" alt="原书行内记号" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.040em"> 的函数的直接表达式完全刻画了 <img class="inline-scan" src="../notation/p0473/expr-655fc66d9b691f.png" alt="原书行内公式" width="96" height="77" style="width:1.118em;height:auto;vertical-align:-0.179em"> 为积分 <a class="formula-context" data-focus="0.45368,0.11313,0.83289,0.33415" href="../../scans/p0473/b005.png" aria-label="在原书图中定位此式">见原式</a> 或

[![原书图文，第 448 页](../../scans/p0473/b005.png)](../../scans/p0473/b005.png)

这是余项的精确积分表示。

对式 (16) 直接应用微分中值定理，就得到 Rₙ 的一个估计，同前面 n = 1 时得到的估计相似。

[![原书图文，第 448 页](../../scans/p0473/b006.png)](../../scans/p0473/b006.png)

也可以写成式 (18)。其中 ξ 是 a 与 b 之间的某个值。对式 (17) 应用积分中值定理（第 2 章第 141 页），也可得到同一估计。

**柯西型余项**　令 ξ = a + θh = a + θ(b − a)，就得到泰勒公式 (10) 的柯西型余项。

[![原书图文，第 448 页](../../scans/p0473/b007.png)](../../scans/p0473/b007.png)

其中 θ 是 0 与 1 之间的某个未具体指定的数。

<a id="page-474"></a>

## 第 449 页

[原始扫描页](../../scans/p0474.png)

我们也可以将积分 <img class="inline-scan" src="../notation/p0474/m001.png" alt="原书行内记号" width="136" height="81" style="width:1.616em;height:auto;vertical-align:-0.230em"> 应用于 <img class="inline-scan" src="../notation/p0474/m002.png" alt="原书行内记号" width="97" height="77" style="width:1.152em;height:auto;vertical-align:-0.230em"> 的积分微分学广义中值定理（参见 [第 142 页](chapter-02.md#page-167)，取“权重”

[![原书图文，第 449 页](../../scans/p0474/b001.png)](../../scans/p0474/b001.png)

函数 <img class="inline-scan" src="../notation/p0474/expr-bedd763bd55f01.png" alt="原书行内公式" width="136" height="87" style="width:1.616em;height:auto;vertical-align:-0.290em"> 表达式 <img class="inline-scan" src="../notation/p0474/expr-877ecef0f04ad0.png" alt="原书行内公式" width="550" height="86" style="width:6.535em;height:auto;vertical-align:-0.290em"> 在区间 <img class="inline-scan" src="../notation/p0474/m003.png" alt="原书行内记号" width="435" height="87" style="width:5.168em;height:auto;vertical-align:-0.290em"> 上不变号，则

[![原书图文，第 449 页](../../scans/p0474/b002.png)](../../scans/p0474/b002.png)

拉格朗日余项形式。再次设定 <img class="inline-scan" src="../notation/p0474/expr-ddbbe99883ef09.png" alt="原书行内公式" width="412" height="75" style="width:5.150em;height:auto;vertical-align:-0.130em"> 可得余项的拉格朗日形式。

[![原书图文，第 449 页](../../scans/p0474/b003.png)](../../scans/p0474/b003.png)

其中 θ 是一个适当的数，满足 0 ≤ θ ≤ 1。拉格朗日型余项尤其富有启发性，因而应用更为普遍，因为它使下式中的余项 Rₙ

[![原书图文，第 449 页](../../scans/p0474/b004.png)](../../scans/p0474/b004.png)

看起来像是展开 <img class="inline-scan" src="../notation/p0474/m006.png" alt="原书行内记号" width="133" height="81" style="width:1.580em;height:auto;vertical-align:-0.230em"> 中高一阶出现的项 <img class="inline-scan" src="../../scans/p0474/i006.png" alt="原书行内记号" width="765" height="90" style="width:9.089em;height:auto;vertical-align:-0.297em">，只是将参数 <img class="inline-scan" src="../notation/p0474/m007.png" alt="原书行内记号" width="42" height="45" style="width:0.499em;height:auto;vertical-align:-0.028em"> 替换了。

[![原书图文，第 449 页](../../scans/p0474/b005.png)](../../scans/p0474/b005.png)

由介值定理 <img class="inline-scan" src="../notation/p0474/expr-4001b65d6e6bd8.png" alt="原书行内公式" width="269" height="75" style="width:3.196em;height:auto;vertical-align:-0.135em">，对于在包含点 <img class="inline-scan" src="../../scans/p0474/i012.png" alt="原书行内记号" width="60" height="54" style="width:0.713em;height:auto;vertical-align:-0.178em"> 的闭区间上连续且满足 <img class="inline-scan" src="../notation/p0474/m009.png" alt="原书行内记号" width="203" height="84" style="width:2.412em;height:auto;vertical-align:-0.242em"> 的函数 <img class="inline-scan" src="../notation/p0474/m008.png" alt="原书行内记号" width="58" height="78" style="width:0.689em;height:auto;vertical-align:-0.230em">，量 <img class="inline-scan" src="../../scans/p0474/i013.png" alt="原书行内记号" width="335" height="86" style="width:3.980em;height:auto;vertical-align:-0.273em"> 有固定界 <img class="inline-scan" src="../../scans/p0474/i014.png" alt="原书行内记号" width="97" height="60" style="width:1.152em;height:auto;vertical-align:-0.012em">。因此，

[![原书图文，第 449 页](../../scans/p0474/b006.png)](../../scans/p0474/b006.png)

对于固定的 <img class="inline-scan" src="../../scans/p0474/i016.png" alt="原书行内记号" width="38" height="41" style="width:0.451em;height:auto;vertical-align:-0.024em">，泰勒多项式 <img class="inline-scan" src="../../scans/p0474/i015.png" alt="原书行内记号" width="181" height="80" style="width:2.150em;height:auto;vertical-align:-0.226em"> 给出了对 [的] 的近似。

[![原书图文，第 449 页](../../scans/p0474/b007.png)](../../scans/p0474/b007.png)

<img class="inline-scan" src="../notation/p0474/expr-5f657a4e4f990e.png" alt="原书行内公式" width="627" height="80" style="width:7.450em;height:auto;vertical-align:-0.218em"> 的误差至少为 <img class="inline-scan" src="../notation/p0474/expr-43d537e17df7ac.png" alt="原书行内公式" width="200" height="72" style="width:2.376em;height:auto;vertical-align:-0.146em"> 阶的 <img class="inline-scan" src="../notation/p0474/expr-74f4057cf1d13e.png" alt="原书行内公式" width="61" height="66" style="width:0.725em;height:auto;vertical-align:-0.040em">。我们的兴趣主要在于：余项 <img class="inline-scan" src="../notation/p0474/m010.png" alt="原书行内记号" width="95" height="77" style="width:1.129em;height:auto;vertical-align:-0.230em"> 是否随着 <img class="inline-scan" src="../../scans/p0474/i018.png" alt="原书行内记号" width="39" height="41" style="width:0.463em;height:auto;vertical-align:-0.012em"> 的增加而趋于零；如果是这样，我们就称该函数被展开为无穷级数泰勒级数。

[![原书图文，第 449 页](../../scans/p0474/b008.png)](../../scans/p0474/b008.png)

<img class="inline-scan" src="../../scans/p0474/i019.png" alt="原书行内记号" width="20" height="29" style="width:0.279em;height:auto;vertical-align:0.279em"> 广义中值定理已对正 <img class="inline-scan" src="../../scans/p0474/i020.png" alt="原书行内记号" width="136" height="72" style="width:1.898em;height:auto;vertical-align:-0.279em"> 的情形加以证明，但它同样适用于 <img class="inline-scan" src="../../scans/p0474/i021.png" alt="原书行内记号" width="116" height="71" style="width:1.619em;height:auto;vertical-align:-0.279em"> 在整个积分区间上为负的情况。

<a id="page-475"></a>

## 第 450 页

[原始扫描页](../../scans/p0475.png)

[![原书图文，第 450 页](../../scans/p0475/b001.png)](../../scans/p0475/b001.png)

特别是，如果我们首先令 <img class="inline-scan" src="../../scans/p0475/i001.png" alt="原书行内记号" width="208" height="61" style="width:2.496em;height:auto;vertical-align:-0.024em">，然后将 <img class="inline-scan" src="../../scans/p0475/i002.png" alt="原书行内记号" width="42" height="39" style="width:0.504em;height:auto;vertical-align:0.012em"> 代入 <img class="inline-scan" src="../notation/p0475/m001.png" alt="原书行内记号" width="63" height="77" style="width:0.756em;height:auto;vertical-align:-0.196em"> 的位置，我们就得到“幂级数”。

[![原书图文，第 450 页](../../scans/p0475/b002.png)](../../scans/p0475/b002.png)

我们将在第 <img class="inline-scan" src="../../scans/p0475/i004.png" alt="原书行内记号" width="119" height="62" style="width:1.428em;height:auto;vertical-align:-0.036em"> 节讨论例子。对于应用而言，固定 <img class="inline-scan" src="../../scans/p0475/i006.png" alt="原书行内记号" width="39" height="41" style="width:0.468em;height:auto;vertical-align:-0.012em"> 的有限泰勒展开 <img class="inline-scan" src="../../scans/p0475/i005.png" alt="原书行内记号" width="133" height="79" style="width:1.596em;height:auto;vertical-align:-0.216em"> 连同余项同样重要。如果我们在第 <img class="inline-scan" src="../../scans/p0475/i008.png" alt="原书行内记号" width="329" height="83" style="width:3.948em;height:auto;vertical-align:-0.288em"> 章的术语下令 <img class="inline-scan" src="../../scans/p0475/i007.png" alt="原书行内记号" width="39" height="62" style="width:0.468em;height:auto;vertical-align:-0.012em"> 趋于零，则级数的各项在 <img class="inline-scan" src="../notation/p0475/m002.png" alt="原书行内记号" width="64" height="65" style="width:0.768em;height:auto;vertical-align:-0.016em"> 中以不同的数量级趋于零。<img class="inline-scan" src="../../scans/p0475/i010.png" alt="原书行内记号" width="526" height="84" style="width:6.312em;height:auto;vertical-align:-0.264em"> 代表泰勒级数中的零阶项，<img class="inline-scan" src="../notation/p0475/m003.png" alt="原书行内记号" width="201" height="85" style="width:2.412em;height:auto;vertical-align:-0.256em"> 代表一阶项，<img class="inline-scan" src="../notation/p0475/m004.png" alt="原书行内记号" width="333" height="86" style="width:3.996em;height:auto;vertical-align:-0.244em"> 代表二阶项，等等。从余项的形式可以看出，在将函数展开至 <img class="inline-scan" src="../../scans/p0475/i014.png" alt="原书行内记号" width="113" height="62" style="width:1.356em;height:auto;vertical-align:-0.024em"> 阶的项时，我们做出了一个

[![原书图文，第 450 页](../../scans/p0475/b003.png)](../../scans/p0475/b003.png)

趋于零且为 <img class="inline-scan" src="../notation/p0475/expr-8679e4e5c7c298.png" alt="原书行内公式" width="265" height="80" style="width:3.180em;height:auto;vertical-align:-0.220em"> 阶的误差，当 <img class="inline-scan" src="../notation/p0475/expr-eb7aa97d37dd00.png" alt="原书行内公式" width="41" height="64" style="width:0.492em;height:auto;vertical-align:-0.028em"> 趋于零时。点 <img class="inline-scan" src="../notation/p0475/expr-e3ae2d1ac47040.png" alt="原书行内公式" width="208" height="72" style="width:2.496em;height:auto;vertical-align:-0.124em"> 越接近点 <img class="inline-scan" src="../notation/p0475/expr-31d38f20017dda.png" alt="原书行内公式" width="63" height="56" style="width:0.756em;height:auto;vertical-align:-0.172em">，函数 <img class="inline-scan" src="../notation/p0475/expr-2e82858a21b7dc.png" alt="原书行内公式" width="318" height="81" style="width:3.816em;height:auto;vertical-align:-0.220em"> 由逼近多项式 <img class="inline-scan" src="../notation/p0475/expr-0420e2c69152f7.png" alt="原书行内公式" width="215" height="85" style="width:2.580em;height:auto;vertical-align:-0.208em"> 表示的精度就越高；在最为重要的情形中，在点 <img class="inline-scan" src="../../scans/p0475/i015.png" alt="原书行内记号" width="41" height="39" style="width:0.492em;height:auto;vertical-align:0.000em"> 的紧邻邻域内的逼近可以通过增加数值来改善。

[![原书图文，第 450 页](../../scans/p0475/b004.png)](../../scans/p0475/b004.png)

<img class="inline-scan" src="../../scans/p0475/i016.png" alt="原书行内记号" width="60" height="61" style="width:0.766em;height:auto;vertical-align:0.000em"> 泰勒公式的另一种推导 泰勒定理中余项 <img class="inline-scan" src="../../scans/p0475/i018.png" alt="原书行内记号" width="94" height="75" style="width:1.128em;height:auto;vertical-align:-0.204em"> 的积分表示 <img class="inline-scan" src="../../scans/p0475/i017.png" alt="原书行内记号" width="133" height="80" style="width:1.596em;height:auto;vertical-align:-0.228em"> 是基于 <img class="inline-scan" src="../notation/p0475/m006.png" alt="原书行内记号" width="232" height="84" style="width:2.784em;height:auto;vertical-align:-0.232em"> 的公式 <img class="inline-scan" src="../notation/p0475/m005.png" alt="原书行内记号" width="136" height="81" style="width:1.632em;height:auto;vertical-align:-0.232em"> 得出的。由于该定理的重要性，我们在此给出另一种推导版本，该版本通过反复分部积分，直接从公式出发，直接导出 <img class="inline-scan" src="../../scans/p0475/i020.png" alt="原书行内记号" width="92" height="77" style="width:1.104em;height:auto;vertical-align:-0.228em"> 的表达式：

[![原书图文，第 450 页](../../scans/p0475/b005.png)](../../scans/p0475/b005.png)

通过逐次分部积分来变换 <img class="inline-scan" src="../../scans/p0475/i021.png" alt="原书行内记号" width="135" height="81" style="width:1.620em;height:auto;vertical-align:-0.228em">，我们引入

[![原书图文，第 450 页](../../scans/p0475/b006.png)](../../scans/p0475/b006.png)

函数

[![原书图文，第 450 页](../../scans/p0475/b007.png)](../../scans/p0475/b007.png)

由关系：

[![原书图文，第 450 页](../../scans/p0475/b008.png)](../../scans/p0475/b008.png)

并且条件

[![原书图文，第 450 页](../../scans/p0475/b009.png)](../../scans/p0475/b009.png)

对于 <img class="inline-scan" src="../notation/p0475/m007.png" alt="原书行内记号" width="198" height="77" style="width:2.376em;height:auto;vertical-align:-0.172em">，我们将 <img class="inline-scan" src="../../scans/p0475/i022.png" alt="原书行内记号" width="39" height="62" style="width:0.468em;height:auto;vertical-align:-0.012em"> 视为固定参数。显然，条件 <img class="inline-scan" src="../../scans/p0475/i023.png" alt="原书行内记号" width="136" height="78" style="width:1.632em;height:auto;vertical-align:-0.156em"> 和 <img class="inline-scan" src="../notation/p0475/m008.png" alt="原书行内记号" width="136" height="81" style="width:1.632em;height:auto;vertical-align:-0.221em"> 依次确定了所有的 <img class="inline-scan" src="../../scans/p0475/i025.png" alt="原书行内记号" width="176" height="85" style="width:2.112em;height:auto;vertical-align:-0.240em">。这一点可以立即验证。

<a id="page-476"></a>

## 第 451 页

[原始扫描页](../../scans/p0476.png)

<img class="inline-scan" src="../notation/p0476/m001.png" alt="原书行内记号" width="161" height="88" style="width:1.876em;height:auto;vertical-align:-0.248em"> 仅是多项式

[![原书图文，第 451 页](../../scans/p0476/b001.png)](../../scans/p0476/b001.png)

顺便指出，函数 <img class="inline-scan" src="../../scans/p0476/i002.png" alt="原书行内记号" width="66" height="73" style="width:0.843em;height:auto;vertical-align:-0.255em"> 彼此间通过逐次积分相互生成，积分常数暂留未定；因此，定义条件 <img class="inline-scan" src="../../scans/p0476/i003.png" alt="原书行内记号" width="124" height="70" style="width:1.583em;height:auto;vertical-align:-0.191em"> 亦可由满足其他侧边条件（而非 <img class="inline-scan" src="../notation/p0476/m002.png" alt="原书行内记号" width="126" height="75" style="width:1.609em;height:auto;vertical-align:-0.209em">）的函数来满足（参见 [第 189 页](chapter-02.md#page-214)）。 由于 <a class="formula-context" data-focus="0.12690,0.25434,0.46795,0.44196" href="../../scans/p0476/b002.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0476/expr-67c97eb82fef5a.png" alt="原书行内公式" width="359" height="86" style="width:4.183em;height:auto;vertical-align:-0.214em">，我们得到

[![原书图文，第 451 页](../../scans/p0476/b002.png)](../../scans/p0476/b002.png)

再次对最后一项进行分部积分，我们得到

[![原书图文，第 451 页](../../scans/p0476/b003.png)](../../scans/p0476/b003.png)

并重复该过程 <img class="inline-scan" src="../notation/p0476/m004.png" alt="原书行内记号" width="42" height="43" style="width:0.489em;height:auto;vertical-align:-0.028em"> 次，

[![原书图文，第 451 页](../../scans/p0476/b004.png)](../../scans/p0476/b004.png)

其中，根据 <img class="inline-scan" src="../../scans/p0476/i005.png" alt="原书行内记号" width="103" height="84" style="width:1.200em;height:auto;vertical-align:-0.210em"> 的定义

[![原书图文，第 451 页](../../scans/p0476/b005.png)](../../scans/p0476/b005.png)

因此，我们再次证明了 <img class="inline-scan" src="../notation/p0476/m005.png" alt="原书行内记号" width="337" height="63" style="width:3.965em;height:auto;vertical-align:-0.004em"> 泰勒定理。<img class="inline-scan" src="../notation/p0476/m006.png" alt="原书行内记号" width="150" height="79" style="width:1.765em;height:auto;vertical-align:-0.204em"> 若函数 <img class="inline-scan" src="../notation/p0476/m007.png" alt="原书行内记号" width="138" height="80" style="width:1.624em;height:auto;vertical-align:-0.216em"> 在包含这两点 <img class="inline-scan" src="../notation/p0476/expr-a19b298528bb75.png" alt="原书行内公式" width="182" height="45" style="width:2.141em;height:auto;vertical-align:-0.039em"> 的闭区间上具有 <img class="inline-scan" src="../notation/p0476/expr-05388ce59d8932.png" alt="原书行内公式" width="199" height="74" style="width:2.341em;height:auto;vertical-align:-0.263em"> <img class="inline-scan" src="../notation/p0476/expr-f9148304f329ad.png" alt="原书行内公式" width="330" height="83" style="width:3.882em;height:auto;vertical-align:-0.192em"> 阶连续导数，且 <img class="inline-scan" src="../notation/p0476/m008.png" alt="原书行内记号" width="42" height="44" style="width:0.494em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0476/m009.png" alt="原书行内记号" width="62" height="76" style="width:0.729em;height:auto;vertical-align:-0.181em">，则：

[![原书图文，第 451 页](../../scans/p0476/b006.png)](../../scans/p0476/b006.png)

<a id="page-477"></a>

## 第 452 页

[原始扫描页](../../scans/p0477.png)

余项为 <img class="inline-scan" src="../notation/p0477/m001.png" alt="原书行内记号" width="94" height="76" style="width:1.151em;height:auto;vertical-align:-0.237em">，该余项依赖于由表达式给出的 <img class="inline-scan" src="../notation/p0477/m002.png" alt="原书行内记号" width="152" height="57" style="width:1.861em;height:auto;vertical-align:-0.188em"> 和 <img class="inline-scan" src="../notation/p0477/m003.png" alt="原书行内记号" width="61" height="76" style="width:0.747em;height:auto;vertical-align:-0.175em">。

[![原书图文，第 452 页](../../scans/p0477/b001.png)](../../scans/p0477/b001.png)

通过符号的变换，我们得到泰勒公式的略有不同的表达式。因此，将 <img class="inline-scan" src="../notation/p0477/expr-a00982c32be997.png" alt="原书行内公式" width="42" height="44" style="width:0.504em;height:auto;vertical-align:-0.028em"> 替换为 <img class="inline-scan" src="../notation/p0477/expr-5d0ca90e050bc7.png" alt="原书行内公式" width="44" height="40" style="width:0.528em;height:auto;vertical-align:0.020em">，将 <img class="inline-scan" src="../notation/p0477/expr-a17849ee81b5e2.png" alt="原书行内公式" width="41" height="64" style="width:0.492em;height:auto;vertical-align:-0.028em"> 替换为 <img class="inline-scan" src="../notation/p0477/expr-5b0bdc8c316240.png" alt="原书行内公式" width="229" height="78" style="width:2.748em;height:auto;vertical-align:-0.172em">，我们得到

[![原书图文，第 452 页](../../scans/p0477/b002.png)](../../scans/p0477/b002.png)

带或带 <a class="formula-context" data-focus="0.12181,0.68685,0.27104,0.78675" href="../../scans/p0477/b002.png" aria-label="在原书图中定位此式">见原式</a>如果我们设定 <img class="inline-scan" src="../notation/p0477/m004.png" alt="原书行内记号" width="210" height="62" style="width:2.520em;height:auto;vertical-align:-0.029em">，并将 <img class="inline-scan" src="../notation/p0477/m005.png" alt="原书行内记号" width="43" height="39" style="width:0.516em;height:auto;vertical-align:0.019em"> 代入 <img class="inline-scan" src="../notation/p0477/m006.png" alt="原书行内记号" width="63" height="78" style="width:0.756em;height:auto;vertical-align:-0.173em"> 的位置，那么我们可以 <img class="inline-scan" src="../notation/p0477/m007.png" alt="原书行内记号" width="251" height="66" style="width:3.012em;height:auto;vertical-align:-0.029em">。

[![原书图文，第 452 页](../../scans/p0477/b003.png)](../../scans/p0477/b003.png)

带余项

[![原书图文，第 452 页](../../scans/p0477/b004.png)](../../scans/p0477/b004.png)

对这个积分应用积分中值定理或其推广形式，就得到柯西公式。

[![原书图文，第 452 页](../../scans/p0477/b005.png)](../../scans/p0477/b005.png)

并且相应地，拉格朗日公式

[![原书图文，第 452 页](../../scans/p0477/b006.png)](../../scans/p0477/b006.png)

这就是前面给出的余项公式（第 448 页）。其中 θ 是适当选取而未具体指定的数，满足 0 ≤ θ ≤ 1。两个公式中 θ 的值未必相同。

[![原书图文，第 452 页](../../scans/p0477/b007.png)](../../scans/p0477/b007.png)

<img class="inline-scan" src="../../scans/p0477/i008.png" alt="原书行内记号" width="18" height="30" style="width:0.257em;height:auto;vertical-align:0.271em"> 该定理的一个特殊情况，有时缺乏历史依据，被称为麦克劳林定理。泰勒的一般定理发表于 <img class="inline-scan" src="../../scans/p0477/i009.png" alt="原书行内记号" width="157" height="61" style="width:2.243em;height:auto;vertical-align:-0.171em">；麦克劳林的特殊结果发表于 <img class="inline-scan" src="../../scans/p0477/i010.png" alt="原书行内记号" width="148" height="50" style="width:2.114em;height:auto;vertical-align:0.000em">。

<a id="page-478"></a>

## 第 453 页

[原始扫描页](../../scans/p0478.png)

[![原书图文，第 453 页](../../scans/p0478/b001.png)](../../scans/p0478/b001.png)

作为练习，读者应构造函数<img class="inline-scan" src="../notation/p0478/m001.png" alt="原书行内记号" width="73" height="86" style="width:0.850em;height:auto;vertical-align:-0.237em">满足的<img class="inline-scan" src="../../scans/p0478/i002.png" alt="原书行内记号" width="133" height="77" style="width:1.550em;height:auto;vertical-align:-0.210em">对于满足侧条件的<img class="inline-scan" src="../../scans/p0478/i003.png" alt="原书行内记号" width="134" height="78" style="width:1.561em;height:auto;vertical-align:-0.198em">被关系所代替

[![原书图文，第 453 页](../../scans/p0478/b002.png)](../../scans/p0478/b002.png)

对于 <img class="inline-scan" src="../notation/p0478/m002.png" alt="原书行内记号" width="194" height="77" style="width:2.260em;height:auto;vertical-align:-0.191em">（参见第 <img class="inline-scan" src="../../scans/p0478/i005.png" alt="原书行内记号" width="56" height="73" style="width:0.652em;height:auto;vertical-align:-0.140em"> 章附录 A）。

### 5.5 初等函数的展开 {#chapter-05-s5}

前述一般结果使我们能够将简单的初等函数展开为泰勒级数。其他函数的展开将在第 <img class="inline-scan" src="../notation/p0478/m003.png" alt="原书行内记号" width="59" height="62" style="width:0.687em;height:auto;vertical-align:-0.028em"> <img class="inline-scan" src="../notation/p0478/m004.png" alt="原书行内记号" width="63" height="44" style="width:0.779em;height:auto;vertical-align:-0.030em"> 章讨论。指数函数 首先，我们展开指数函数 <img class="inline-scan" src="../../scans/p0478/i008.png" alt="原书行内记号" width="361" height="77" style="width:4.206em;height:auto;vertical-align:-0.210em">。在此情形下，所有的导数都与 <img class="inline-scan" src="../../scans/p0478/i009.png" alt="原书行内记号" width="151" height="84" style="width:1.759em;height:auto;vertical-align:-0.256em"> 相同，且其值为 <img class="inline-scan" src="../notation/p0478/m005.png" alt="原书行内记号" width="24" height="62" style="width:0.280em;height:auto;vertical-align:-0.028em">。

[![原书图文，第 453 页](../../scans/p0478/b003.png)](../../scans/p0478/b003.png)

<img class="inline-scan" src="../notation/p0478/m006.png" alt="原书行内记号" width="230" height="63" style="width:2.680em;height:auto;vertical-align:-0.028em"> 拉格朗日余项形式 <img class="inline-scan" src="../notation/p0478/m007.png" alt="原书行内记号" width="281" height="85" style="width:3.274em;height:auto;vertical-align:-0.273em"> 方程 <img class="inline-scan" src="../notation/p0478/m008.png" alt="原书行内记号" width="183" height="80" style="width:2.132em;height:auto;vertical-align:-0.203em"> 直接给出公式：

[![原书图文，第 453 页](../../scans/p0478/b004.png)](../../scans/p0478/b004.png)

如果现在令 <img class="inline-scan" src="../../scans/p0478/i011.png" alt="原书行内记号" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.012em"> 增加到无界，则余项 <img class="inline-scan" src="../notation/p0478/m009.png" alt="原书行内记号" width="94" height="79" style="width:1.095em;height:auto;vertical-align:-0.237em"> 趋于

[![原书图文，第 453 页](../../scans/p0478/b005.png)](../../scans/p0478/b005.png)

对任意固定的 <img class="inline-scan" src="../notation/p0478/expr-272052400c4832.png" alt="原书行内公式" width="62" height="44" style="width:0.722em;height:auto;vertical-align:-0.051em"> 值趋于零。为了证明这一点，我们首先注意到 <img class="inline-scan" src="../notation/p0478/expr-c8ccfd040270f0.png" alt="原书行内公式" width="325" height="91" style="width:3.786em;height:auto;vertical-align:-0.203em">，因为 <img class="inline-scan" src="../notation/p0478/expr-08ee9152f97965.png" alt="原书行内公式" width="68" height="60" style="width:0.792em;height:auto;vertical-align:-0.063em"> 是一个单调递增函数。设 <img class="inline-scan" src="../notation/p0478/expr-87ad7c9a24e733.png" alt="原书行内公式" width="65" height="43" style="width:0.757em;height:auto;vertical-align:-0.051em"> 为任意大于 <img class="inline-scan" src="../notation/p0478/m010.png" alt="原书行内记号" width="169" height="79" style="width:1.969em;height:auto;vertical-align:-0.191em"> 的整数。因此，对于所有的 <img class="inline-scan" src="../notation/p0478/m011.png" alt="原书行内记号" width="630" height="84" style="width:7.340em;height:auto;vertical-align:-0.214em"> 和

[![原书图文，第 453 页](../../scans/p0478/b006.png)](../../scans/p0478/b006.png)

从而

[![原书图文，第 453 页](../../scans/p0478/b007.png)](../../scans/p0478/b007.png)

由于右侧前两个因子与 <img class="inline-scan" src="../notation/p0478/m012.png" alt="原书行内记号" width="62" height="55" style="width:0.722em;height:auto;vertical-align:-0.167em"> 无关，而 <img class="inline-scan" src="../../scans/p0478/i017.png" alt="原书行内记号" width="708" height="83" style="width:8.249em;height:auto;vertical-align:-0.151em"> 已证，故本命题得证。

<a id="page-479"></a>

## 第 454 页

[原始扫描页](../../scans/p0479.png)

因此，函数 <img class="inline-scan" src="../../scans/p0479/i001.png" alt="原书行内记号" width="65" height="56" style="width:0.757em;height:auto;vertical-align:0.023em"> 由无穷级数表示

[![原书图文，第 454 页](../../scans/p0479/b001.png)](../../scans/p0479/b001.png)

该展开式对所有 <img class="inline-scan" src="../../scans/p0479/i002.png" alt="原书行内记号" width="58" height="43" style="width:0.680em;height:auto;vertical-align:-0.047em"> 的取值均成立。特别地，对于 <img class="inline-scan" src="../notation/p0479/m001.png" alt="原书行内记号" width="201" height="62" style="width:2.358em;height:auto;vertical-align:-0.040em">，我们再次得到那个曾用于定义数 <img class="inline-scan" src="../notation/p0479/m002.png" alt="原书行内记号" width="37" height="44" style="width:0.431em;height:auto;vertical-align:-0.028em"> 的无穷级数。

[![原书图文，第 454 页](../../scans/p0479/b002.png)](../../scans/p0479/b002.png)

当然，在进行数值计算时，我们必须使用带余项的泰勒定理形式；例如，对于 <img class="inline-scan" src="../notation/p0479/m003.png" alt="原书行内记号" width="230" height="75" style="width:2.680em;height:auto;vertical-align:-0.168em">（与 [第 78 页](chapter-01.md#page-103)） 中的类似计算相比），我们有

[![原书图文，第 454 页](../../scans/p0479/b003.png)](../../scans/p0479/b003.png)

如果我们要计算 <img class="inline-scan" src="../../scans/p0479/i007.png" alt="原书行内记号" width="35" height="41" style="width:0.408em;height:auto;vertical-align:-0.023em"> 使其误差不超过 <img class="inline-scan" src="../../scans/p0479/i008.png" alt="原书行内记号" width="307" height="82" style="width:3.577em;height:auto;vertical-align:-0.221em">，我们只需选取足够大的 <img class="inline-scan" src="../notation/p0479/m004.png" alt="原书行内记号" width="40" height="42" style="width:0.466em;height:auto;vertical-align:-0.016em">，使得余项小于 <img class="inline-scan" src="../../scans/p0479/i010.png" alt="原书行内记号" width="307" height="82" style="width:3.577em;height:auto;vertical-align:-0.221em">，并且由于

[![原书图文，第 454 页](../../scans/p0479/b004.png)](../../scans/p0479/b004.png)

这个余项确实小于 <img class="inline-scan" src="../notation/p0479/expr-63437ce28a3aa0.png" alt="原书行内公式" width="383" height="85" style="width:4.462em;height:auto;vertical-align:-0.249em">；只要选取 <img class="inline-scan" src="../notation/p0479/expr-46702e6a07cfd7.png" alt="原书行内公式" width="228" height="73" style="width:2.656em;height:auto;vertical-align:-0.156em"> 即可，因为 <img class="inline-scan" src="../notation/p0479/expr-76210032b5d596.png" alt="原书行内公式" width="444" height="78" style="width:5.173em;height:auto;vertical-align:-0.191em">。因此，我们得到近似值 <img class="inline-scan" src="../../scans/p0479/i011.png" alt="原书行内记号" width="451" height="73" style="width:5.254em;height:auto;vertical-align:-0.151em">，其误差小于 <img class="inline-scan" src="../../scans/p0479/i012.png" alt="原书行内记号" width="244" height="61" style="width:2.843em;height:auto;vertical-align:-0.023em">。

[![原书图文，第 454 页](../../scans/p0479/b005.png)](../../scans/p0479/b005.png)

对于函数 <img class="inline-scan" src="../../scans/p0479/i013.png" alt="原书行内记号" width="941" height="75" style="width:10.963em;height:auto;vertical-align:-0.175em">，我们得到如下结果

[![原书图文，第 454 页](../../scans/p0479/b006.png)](../../scans/p0479/b006.png)

因此，在逼近多项式中，<img class="inline-scan" src="../notation/p0479/m005.png" alt="原书行内记号" width="43" height="42" style="width:0.501em;height:auto;vertical-align:-0.005em">对于<img class="inline-scan" src="../notation/p0479/m006.png" alt="原书行内记号" width="163" height="65" style="width:1.899em;height:auto;vertical-align:-0.028em">且<img class="inline-scan" src="../notation/p0479/m007.png" alt="原书行内记号" width="229" height="77" style="width:2.668em;height:auto;vertical-align:-0.156em">偶次幂的系数为<img class="inline-scan" src="../../scans/p0479/i015.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.023em">将趋于零，而后者则<img class="inline-scan" src="../notation/p0479/m008.png" alt="原书行内记号" width="180" height="47" style="width:2.097em;height:auto;vertical-align:-0.040em">且<img class="inline-scan" src="../notation/p0479/m009.png" alt="原书行内记号" width="224" height="63" style="width:2.610em;height:auto;vertical-align:-0.040em">奇次幂的系数为零。

[![原书图文，第 454 页](../../scans/p0479/b007.png)](../../scans/p0479/b007.png)

¹ 这里用到了 e < 3。这可以从 e 的级数推出（见第 78 页），因为总有 1/n! ≤ 1/2<sup>n−1</sup>，故有下式。

[![原书图文，第 454 页](../../scans/p0479/b008.png)](../../scans/p0479/b008.png)

<a id="page-480"></a>

## 第 455 页

[原始扫描页](../../scans/p0480.png)

[![原书图文，第 455 页](../../scans/p0480/b001.png)](../../scans/p0480/b001.png)

当我们使用拉格朗日余项形式 <img class="inline-scan" src="../../scans/p0480/i001.png" alt="原书行内记号" width="395" height="87" style="width:4.740em;height:auto;vertical-align:-0.300em"> 时，我们函数的泰勒级数取如下形式：

[![原书图文，第 455 页](../../scans/p0480/b002.png)](../../scans/p0480/b002.png)

其中，当然，在四个公式中，<img class="inline-scan" src="../../scans/p0480/i002.png" alt="原书行内记号" width="35" height="64" style="width:0.420em;height:auto;vertical-align:-0.024em"> 表示区间 <img class="inline-scan" src="../../scans/p0480/i003.png" alt="原书行内记号" width="394" height="78" style="width:4.728em;height:auto;vertical-align:-0.180em"> 内不同的数，该数还依赖于 <img class="inline-scan" src="../notation/p0480/m001.png" alt="原书行内记号" width="39" height="44" style="width:0.468em;height:auto;vertical-align:-0.029em"> 和 <img class="inline-scan" src="../../scans/p0480/i005.png" alt="原书行内记号" width="60" height="42" style="width:0.720em;height:auto;vertical-align:-0.012em">；由于在这四个公式中，余项随着 <img class="inline-scan" src="../../scans/p0480/i006.png" alt="原书行内记号" width="40" height="41" style="width:0.480em;height:auto;vertical-align:0.000em"> 的增加而趋于零，这一点正如在 <img class="inline-scan" src="../../scans/p0480/i007.png" alt="原书行内记号" width="83" height="71" style="width:0.996em;height:auto;vertical-align:-0.156em"> 的情形下，可以通过完全相同的论证看出，因此我们可以使近似任意精确。因此我们得到四个无穷级数，对所有 <img class="inline-scan" src="../../scans/p0480/i008.png" alt="原书行内记号" width="69" height="42" style="width:0.828em;height:auto;vertical-align:-0.012em"> 值均有效。

[![原书图文，第 455 页](../../scans/p0480/b003.png)](../../scans/p0480/b003.png)

最后两项也可根据双曲函数的定义，从 <img class="inline-scan" src="../notation/p0480/m002.png" alt="原书行内记号" width="67" height="60" style="width:0.804em;height:auto;vertical-align:-0.005em"> 的级数形式中形式地导出（参见 [第 228 页](chapter-03.md#page-253)）。

<a id="page-481"></a>

## 第 456 页

[原始扫描页](../../scans/p0481.png)

<img class="inline-scan" src="../notation/p0481/m001.png" alt="原书行内记号" width="58" height="44" style="width:0.703em;height:auto;vertical-align:-0.065em"> 二项式级数 我们略过函数 <img class="inline-scan" src="../../scans/p0481/i002.png" alt="原书行内记号" width="389" height="86" style="width:4.668em;height:auto;vertical-align:-0.276em"> 的泰勒级数，因为 <img class="inline-scan" src="../../scans/p0481/i003.png" alt="原书行内记号" width="173" height="53" style="width:2.076em;height:auto;vertical-align:-0.036em"> 已在第 <img class="inline-scan" src="../../scans/p0481/i004.png" alt="原书行内记号" width="118" height="61" style="width:1.416em;height:auto;vertical-align:-0.012em"> 节直接处理过。然而，我们将讨论二项式定理对任意指数的推广，

[![原书图文，第 456 页](../../scans/p0481/b001.png)](../../scans/p0481/b001.png)

这是牛顿数学发现中最壮观的之一。我们希望在 <img class="inline-scan" src="../notation/p0481/expr-b6c9e906537649.png" alt="原书行内公式" width="282" height="71" style="width:3.384em;height:auto;vertical-align:-0.149em"> 和 <img class="inline-scan" src="../notation/p0481/expr-b8ab5ba99c89fe.png" alt="原书行内公式" width="43" height="40" style="width:0.516em;height:auto;vertical-align:-0.041em"> 为任意数（正数、负数、有理数或无理数）的情况下，将 <img class="inline-scan" src="../notation/p0481/expr-f363aa7a225e36.png" alt="原书行内公式" width="881" height="82" style="width:10.572em;height:auto;vertical-align:-0.208em"> 展开为泰勒级数。函数 <img class="inline-scan" src="../notation/p0481/expr-b508b7c08993d1.png" alt="原书行内公式" width="294" height="81" style="width:3.528em;height:auto;vertical-align:-0.221em"> 被选用而非 <img class="inline-scan" src="../notation/p0481/expr-1d6a0ba5db772e.png" alt="原书行内公式" width="75" height="57" style="width:0.900em;height:auto;vertical-align:-0.017em">，因为对于后者，在点 <img class="inline-scan" src="../notation/p0481/m002.png" alt="原书行内记号" width="210" height="62" style="width:2.520em;height:auto;vertical-align:-0.017em"> 处，并非所有导数都是连续的，除非 <img class="inline-scan" src="../../scans/p0481/i010.png" alt="原书行内记号" width="60" height="40" style="width:0.720em;height:auto;vertical-align:-0.048em"> 为非负整数的平凡情形。我们首先计算 <img class="inline-scan" src="../notation/p0481/m003.png" alt="原书行内记号" width="173" height="86" style="width:2.076em;height:auto;vertical-align:-0.293em"> 的导数，得到

[![原书图文，第 456 页](../../scans/p0481/b002.png)](../../scans/p0481/b002.png)

特别是，对于 <img class="inline-scan" src="../../scans/p0481/i012.png" alt="原书行内记号" width="209" height="60" style="width:2.508em;height:auto;vertical-align:0.000em">，我们有

[![原书图文，第 456 页](../../scans/p0481/b003.png)](../../scans/p0481/b003.png)

因此，泰勒定理断言

[![原书图文，第 456 页](../../scans/p0481/b004.png)](../../scans/p0481/b004.png)

收敛性 我们尚需讨论余项。这个问题并不困难，但毕竟不像前面处理过的情况那样简单。我们将直接地，并且作为第 <img class="inline-scan" src="../../scans/p0481/i013.png" alt="原书行内记号" width="146" height="63" style="width:1.752em;height:auto;vertical-align:-0.024em"> 节一般结果的一个特例，来求出余项的估计。这将使我们能够得出结论：只要 <img class="inline-scan" src="../notation/p0481/m004.png" alt="原书行内记号" width="267" height="78" style="width:3.204em;height:auto;vertical-align:-0.173em"> 成立，余项 <img class="inline-scan" src="../notation/p0481/m005.png" alt="原书行内记号" width="92" height="78" style="width:1.104em;height:auto;vertical-align:-0.221em"> 对于

[![原书图文，第 456 页](../../scans/p0481/b005.png)](../../scans/p0481/b005.png)

二项式展开趋于零。因此，表达式 <img class="inline-scan" src="../notation/p0481/expr-e1092cdd729c53.png" alt="原书行内公式" width="294" height="80" style="width:3.528em;height:auto;vertical-align:-0.221em"> 可按无穷二项式级数展开。

[![原书图文，第 456 页](../../scans/p0481/b006.png)](../../scans/p0481/b006.png)

<a id="page-482"></a>

## 第 457 页

[原始扫描页](../../scans/p0482.png)

为简洁起见，我们引入了广义二项式系数。

[![原书图文，第 457 页](../../scans/p0482/b001.png)](../../scans/p0482/b001.png)

*为直接证明当 −1 < x < 1、n → ∞ 时余项满足 Rₙ → 0，我们使用柯西型余项（第 448 页式 (19)），其中 0 ≤ θ ≤ 1。因为 |x| < 1，所以 0 ≤ (1 − θ)/(1 + θx) ≤ 1，从而得到图中对 |Rₙ| 的估计。存在一个数 q 使 |x| < q < 1。当 m 充分大时，例如当 m > N 时，显然也有 |(1 − α/m)x| < q。于是当 n > N 时，可得上式。因子 (1 + xθ)<sup>α−1</sup> 有界：若 α ≥ 1，其上界为 2<sup>α−1</sup>；若 α < 1，其上界为 (1 − q)<sup>α−1</sup>。因此 Rₙ → 0。

(a + b)<sup>α</sup> 还有一个稍为一般的展开式。提出公因子 a<sup>α</sup>，再把 x = b/a 代入二项式展开式，就得到 a > 0 且 |b| < a 时的结果。

[![原书图文，第 457 页](../../scans/p0482/b002.png)](../../scans/p0482/b002.png)

### 5.6 几何应用 {#chapter-05-s6}

函数 <img class="inline-scan" src="../../scans/p0482/i002.png" alt="原书行内记号" width="149" height="78" style="width:1.788em;height:auto;vertical-align:-0.216em"> 在点 <img class="inline-scan" src="../notation/p0482/m004.png" alt="原书行内记号" width="231" height="58" style="width:2.772em;height:auto;vertical-align:-0.160em"> 的邻域内的行为，或给定曲线在其中一个

<a id="page-483"></a>

## 第 458 页

[原始扫描页](../../scans/p0483.png)

其点，可由泰勒定理详细描述，因为该定理使我们能够分解函数的增量。

[![原书图文，第 458 页](../../scans/p0483/b001.png)](../../scans/p0483/b001.png)

在过渡到邻近点 <img class="inline-scan" src="../notation/p0483/expr-3ba4b09d3ae685.png" alt="原书行内公式" width="378" height="75" style="width:4.491em;height:auto;vertical-align:-0.124em"> 时，将其分解为一次量、二次量等的和，在 <img class="inline-scan" src="../../scans/p0483/i001.png" alt="原书行内记号" width="60" height="65" style="width:0.713em;height:auto;vertical-align:-0.024em"> <img class="inline-scan" src="../notation/p0483/m001.png" alt="原书行内记号" width="64" height="44" style="width:0.768em;height:auto;vertical-align:-0.052em"> 中，曲线的接触

[![原书图文，第 458 页](../../scans/p0483/b002.png)](../../scans/p0483/b002.png)

高阶接触

[![原书图文，第 458 页](../../scans/p0483/b003.png)](../../scans/p0483/b003.png)

若在某点<img class="inline-scan" src="../../scans/p0483/i003.png" alt="原书行内记号" width="229" height="56" style="width:2.721em;height:auto;vertical-align:-0.166em">两条曲线<img class="inline-scan" src="../notation/p0483/m003.png" alt="原书行内记号" width="303" height="80" style="width:3.600em;height:auto;vertical-align:-0.218em">且<img class="inline-scan" src="../notation/p0483/m004.png" alt="原书行内记号" width="305" height="88" style="width:3.624em;height:auto;vertical-align:-0.277em">若曲线相交且具有公切线，则称这两条曲线相切或具有第一级接触。在此情形下，泰勒展开式中的

[![原书图文，第 458 页](../../scans/p0483/b004.png)](../../scans/p0483/b004.png)

<img class="inline-scan" src="../notation/p0483/expr-0f27a397e95680.png" alt="原书行内公式" width="653" height="83" style="width:7.758em;height:auto;vertical-align:-0.207em"> 与 <img class="inline-scan" src="../notation/p0483/expr-95b7b6d3dd50d7.png" alt="原书行内公式" width="309" height="87" style="width:3.671em;height:auto;vertical-align:-0.266em"> 在 <img class="inline-scan" src="../../scans/p0483/i005.png" alt="原书行内记号" width="59" height="65" style="width:0.701em;height:auto;vertical-align:-0.036em"> 中具有相同的零阶项和一阶项。此外，若在点 <img class="inline-scan" src="../../scans/p0483/i006.png" alt="原书行内记号" width="208" height="42" style="width:2.471em;height:auto;vertical-align:-0.012em"> 处 <img class="inline-scan" src="../notation/p0483/m005.png" alt="原书行内记号" width="152" height="81" style="width:1.806em;height:auto;vertical-align:-0.253em"> 与 <img class="inline-scan" src="../notation/p0483/m006.png" alt="原书行内记号" width="143" height="87" style="width:1.699em;height:auto;vertical-align:-0.313em"> 的二阶导数也相等，则称这两条曲线具有二阶接触。因此，f 和 <img class="inline-scan" src="../notation/p0483/m007.png" alt="原书行内记号" width="48" height="65" style="width:0.570em;height:auto;vertical-align:-0.289em"> 的泰勒展开中的二阶项也将一致。如果假设两个函数都具有至少三阶的连续导数，那么它们的差

[![原书图文，第 458 页](../../scans/p0483/b005.png)](../../scans/p0483/b005.png)

可以表示为

[![原书图文，第 458 页](../../scans/p0483/b006.png)](../../scans/p0483/b006.png)

其中，表达式 <img class="inline-scan" src="../notation/p0483/m008.png" alt="原书行内记号" width="149" height="82" style="width:1.770em;height:auto;vertical-align:-0.219em"> 当 <img class="inline-scan" src="../notation/p0483/m010.png" alt="原书行内记号" width="42" height="66" style="width:0.499em;height:auto;vertical-align:-0.017em"> 趋于零时趋于 <img class="inline-scan" src="../notation/p0483/m009.png" alt="原书行内记号" width="504" height="90" style="width:5.988em;height:auto;vertical-align:-0.290em">。因此，差 <img class="inline-scan" src="../notation/p0483/expr-c29a2efc3adef7.png" alt="原书行内公式" width="324" height="83" style="width:3.850em;height:auto;vertical-align:-0.231em"> 随 <img class="inline-scan" src="../notation/p0483/m011.png" alt="原书行内记号" width="60" height="67" style="width:0.713em;height:auto;vertical-align:-0.064em"> 至少以三阶趋于零。我们可以照此进行，并考虑一般情形，即 <img class="inline-scan" src="../notation/p0483/m012.png" alt="原书行内记号" width="153" height="80" style="width:1.818em;height:auto;vertical-align:-0.207em"> 的泰勒级数与 <img class="inline-scan" src="../notation/p0483/m013.png" alt="原书行内记号" width="146" height="87" style="width:1.735em;height:auto;vertical-align:-0.278em"> 的泰勒级数在 <img class="inline-scan" src="../notation/p0483/m014.png" alt="原书行内记号" width="116" height="65" style="width:1.378em;height:auto;vertical-align:-0.017em"> 阶的项处一致；也就是说，

[![原书图文，第 458 页](../../scans/p0483/b007.png)](../../scans/p0483/b007.png)

我们假设第 <a class="formula-context" data-focus="0.28938,0.63586,0.42085,1.00000" href="../../scans/p0483/b007.png" aria-label="在原书图中定位此式">见原式</a> 阶导数是连续的。在这些条件下，由我们的两个函数定义的曲线在点 <img class="inline-scan" src="../../scans/p0483/i012.png" alt="原书行内记号" width="227" height="46" style="width:2.697em;height:auto;vertical-align:0.000em"> 处称为具有 <img class="inline-scan" src="../../scans/p0483/i011.png" alt="原书行内记号" width="114" height="62" style="width:1.354em;height:auto;vertical-align:0.000em"> 阶接触。此时，这两个函数的差具有如下形式：

[![原书图文，第 458 页](../../scans/p0483/b008.png)](../../scans/p0483/b008.png)

<a id="page-484"></a>

## 第 459 页

[原始扫描页](../../scans/p0484.png)

由于 <img class="inline-scan" src="../../scans/p0484/i001.png" alt="原书行内记号" width="367" height="76" style="width:4.276em;height:auto;vertical-align:-0.198em">，量 <img class="inline-scan" src="../../scans/p0484/i002.png" alt="原书行内记号" width="793" height="82" style="width:9.239em;height:auto;vertical-align:-0.233em"> 趋于

[![原书图文，第 459 页](../../scans/p0484/b001.png)](../../scans/p0484/b001.png)

<img class="inline-scan" src="../notation/p0484/m001.png" alt="原书行内记号" width="715" height="89" style="width:9.326em;height:auto;vertical-align:-0.357em"> 趋于零时，<img class="inline-scan" src="../notation/p0484/m002.png" alt="原书行内记号" width="42" height="64" style="width:0.548em;height:auto;vertical-align:-0.071em"> 趋于零。由此公式可见，在接触点处，差 <img class="inline-scan" src="../notation/p0484/m003.png" alt="原书行内记号" width="414" height="87" style="width:4.823em;height:auto;vertical-align:-0.284em"> 至少以 <img class="inline-scan" src="../notation/p0484/expr-1b517a2b2ddec8.png" alt="原书行内公式" width="336" height="81" style="width:3.915em;height:auto;vertical-align:-0.214em"> 阶趋于零。

图 5.1　eˣ 的密切抛物线。

由定义的泰勒多项式

[![原书图文，第 459 页](../../scans/p0484/b002.png)](../../scans/p0484/b002.png)

它们在几何上被描述为具有给定函数在给定点的最大可能阶接触的 <img class="inline-scan" src="../notation/p0484/m004.png" alt="原书行内记号" width="117" height="64" style="width:1.363em;height:auto;vertical-align:-0.016em"> 阶“抛物线”。因此，这些抛物线有时被称为密切抛物线。（仅当 <img class="inline-scan" src="../../scans/p0484/i004.png" alt="原书行内记号" width="207" height="60" style="width:2.412em;height:auto;vertical-align:0.012em"> 时，这些曲线才在通常意义上被称为“抛物线”。）

[![原书图文，第 459 页](../../scans/p0484/b003.png)](../../scans/p0484/b003.png)

对于函数 <img class="inline-scan" src="../notation/p0484/m005.png" alt="原书行内记号" width="255" height="75" style="width:2.971em;height:auto;vertical-align:-0.190em">，图 <img class="inline-scan" src="../notation/p0484/m006.png" alt="原书行内记号" width="94" height="64" style="width:1.095em;height:auto;vertical-align:-0.027em"> 显示了在点 <img class="inline-scan" src="../notation/p0484/m007.png" alt="原书行内记号" width="229" height="64" style="width:2.668em;height:auto;vertical-align:-0.027em"> 处的前三条密切抛物线。

<a id="page-485"></a>

## 第 460 页

[原始扫描页](../../scans/p0485.png)

[![原书图文，第 460 页](../../scans/p0485/b001.png)](../../scans/p0485/b001.png)

两条曲线 <img class="inline-scan" src="../notation/p0485/m001.png" alt="原书行内记号" width="302" height="81" style="width:3.588em;height:auto;vertical-align:-0.231em"> 和 <img class="inline-scan" src="../notation/p0485/m002.png" alt="原书行内记号" width="304" height="87" style="width:3.612em;height:auto;vertical-align:-0.302em"> 若在点 <img class="inline-scan" src="../../scans/p0485/i001.png" alt="原书行内记号" width="229" height="55" style="width:2.721em;height:auto;vertical-align:-0.154em"> 处具有 <img class="inline-scan" src="../notation/p0485/m003.png" alt="原书行内记号" width="116" height="64" style="width:1.378em;height:auto;vertical-align:-0.064em"> 阶接触，则可能在某点具有更高阶的接触

[![原书图文，第 460 页](../../scans/p0485/b002.png)](../../scans/p0485/b002.png)

阶，即 <img class="inline-scan" src="../notation/p0485/expr-6bd2e2b14a1e7e.png" alt="原书行内公式" width="1009" height="89" style="width:11.988em;height:auto;vertical-align:-0.338em"> 也可能成立。

如果情况并非如此，即如果 <img class="inline-scan" src="../../scans/p0485/i002.png" alt="原书行内记号" width="736" height="87" style="width:8.745em;height:auto;vertical-align:-0.321em">，我们就说接触阶数恰好为 <img class="inline-scan" src="../../scans/p0485/i003.png" alt="原书行内记号" width="88" height="63" style="width:1.046em;height:auto;vertical-align:-0.012em">。从偶数阶或奇数阶接触。从我们的公式以及直觉，我们可以陈述一个常被初学者忽视的显著事实。设两条曲线的接触阶数恰好为偶数；也就是说，在问题所指的那个点，两个函数的 <img class="inline-scan" src="../../scans/p0485/i004.png" alt="原书行内记号" width="39" height="41" style="width:0.463em;height:auto;vertical-align:-0.024em"> 阶导数具有相同的值，而

[![原书图文，第 460 页](../../scans/p0485/b003.png)](../../scans/p0485/b003.png)

<img class="inline-scan" src="../notation/p0485/expr-f34d002ab0451a.png" alt="原书行内公式" width="335" height="80" style="width:3.980em;height:auto;vertical-align:-0.206em"> 导数不同。则前述公式表明，<img class="inline-scan" src="../notation/p0485/expr-23a6499204d5df.png" alt="原书行内公式" width="1090" height="87" style="width:12.951em;height:auto;vertical-align:-0.277em"> 对于 <img class="inline-scan" src="../../scans/p0485/i005.png" alt="原书行内记号" width="38" height="62" style="width:0.451em;height:auto;vertical-align:0.000em"> 的小正数值和 <img class="inline-scan" src="../../scans/p0485/i006.png" alt="原书行内记号" width="58" height="63" style="width:0.689em;height:auto;vertical-align:-0.012em"> 的数值小负值具有不同的符号。此时两条曲线在接触点相交。例如，若三阶导数值不同，则二阶接触即发生此情况。相反，奇数阶接触（例如）则……

[![原书图文，第 460 页](../../scans/p0485/b004.png)](../../scans/p0485/b004.png)

一阶普通接触意味着差值 <a class="formula-context" data-focus="0.82412,0.00000,0.96912,0.48525" href="../../scans/p0485/b004.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0485/expr-6d92b593def672.png" alt="原书行内公式" width="309" height="89" style="width:3.671em;height:auto;vertical-align:-0.314em"> 对于所有数值上很小的 <img class="inline-scan" src="../notation/p0485/expr-44f5bb23b5d198.png" alt="原书行内公式" width="63" height="78" style="width:0.749em;height:auto;vertical-align:-0.195em">（无论正或负）具有相同的符号；因此，这两条曲线在接触点的邻域内不会相交。最简单的例子是曲线与其切线的接触。切线只能在接触阶数至少为二阶的点处与曲线相交；实际上，当接触阶数为偶数时，切线确实会与曲线相交，例如，

[![原书图文，第 460 页](../../scans/p0485/b005.png)](../../scans/p0485/b005.png)

一个普通的拐点，其中 <img class="inline-scan" src="../notation/p0485/expr-a7be160c018b0d.png" alt="原书行内公式" width="349" height="83" style="width:4.147em;height:auto;vertical-align:-0.219em"> 但 <img class="inline-scan" src="../notation/p0485/expr-c556be911a1e09.png" alt="原书行内公式" width="380" height="83" style="width:4.515em;height:auto;vertical-align:-0.231em">。在接触阶数为奇数的点处，切线不穿过曲线，例如，在曲线上一个二阶导数不为零的普通点处，如曲线 <img class="inline-scan" src="../../scans/p0485/i007.png" alt="原书行内记号" width="234" height="77" style="width:2.780em;height:auto;vertical-align:-0.178em"> 在点处。

[![原书图文，第 460 页](../../scans/p0485/b006.png)](../../scans/p0485/b006.png)

我们知道，从第 <img class="inline-scan" src="../../scans/p0485/i008.png" alt="原书行内记号" width="331" height="82" style="width:3.933em;height:auto;vertical-align:-0.273em"> 章可知，对于曲率圆在

[![原书图文，第 460 页](../../scans/p0485/b007.png)](../../scans/p0485/b007.png)

对于点 <img class="inline-scan" src="../notation/p0485/m004.png" alt="原书行内记号" width="209" height="44" style="width:2.483em;height:auto;vertical-align:-0.029em">，由函数 <img class="inline-scan" src="../notation/p0485/m005.png" alt="原书行内记号" width="304" height="87" style="width:3.612em;height:auto;vertical-align:-0.290em"> 在点 <img class="inline-scan" src="../notation/p0485/m006.png" alt="原书行内记号" width="228" height="57" style="width:2.709em;height:auto;vertical-align:-0.183em"> 的邻域内，我们不仅有 <img class="inline-scan" src="../notation/p0485/m007.png" alt="原书行内记号" width="405" height="87" style="width:4.812em;height:auto;vertical-align:-0.290em"> 和 <img class="inline-scan" src="../notation/p0485/m008.png" alt="原书行内记号" width="477" height="90" style="width:5.667em;height:auto;vertical-align:-0.290em">，而且还有 <img class="inline-scan" src="../notation/p0485/m009.png" alt="原书行内记号" width="489" height="91" style="width:5.810em;height:auto;vertical-align:-0.338em">。因此，曲率圆同时也是所讨论曲线在该点的密切圆；也就是说，它是与该曲线在该点具有二阶接触的圆。在拐点的情形下，或者更一般地，在曲率为零、曲率半径为无穷的点处，曲率圆退化为切线。在通常

[![原书图文，第 460 页](../../scans/p0485/b008.png)](../../scans/p0485/b008.png)

<img class="inline-scan" src="../../scans/p0485/i013.png" alt="原书行内记号" width="21" height="31" style="width:0.286em;height:auto;vertical-align:0.245em"> 两条曲线的接触阶数是一个真正的几何关系，该关系不受坐标轴改变的影响，这是一个 <img class="inline-scan" src="../../scans/p0485/i014.png" alt="原书行内记号" width="109" height="53" style="width:1.486em;height:auto;vertical-align:0.000em">，可以通过坐标轴变换的公式轻易证实（参见第 <img class="inline-scan" src="../../scans/p0485/i015.png" alt="原书行内记号" width="298" height="72" style="width:4.064em;height:auto;vertical-align:-0.286em"> 章）。

<a id="page-486"></a>

## 第 461 页

[原始扫描页](../../scans/p0486.png)

在接触阶不超过二阶的情况下，曲率圆不仅与曲线相切，而且穿过它。<img class="inline-scan" src="../notation/p0486/m001.png" alt="原书行内记号" width="109" height="80" style="width:1.348em;height:auto;vertical-align:-0.227em">图。<img class="inline-scan" src="../notation/p0486/m002.png" alt="原书行内记号" width="463" height="86" style="width:5.728em;height:auto;vertical-align:-0.313em">总之，应指出，有时接触阶恰好为<img class="inline-scan" src="../../scans/p0486/i006.png" alt="原书行内记号" width="61" height="41" style="width:0.755em;height:auto;vertical-align:-0.025em">由如下方式描述：曲线有<img class="inline-scan" src="../notation/p0486/m003.png" alt="原书行内记号" width="224" height="71" style="width:2.771em;height:auto;vertical-align:-0.128em">无穷近点；当然，这种表述的确切含义显然指的是一个极限过程。如果曲线在……

[![原书图文，第 461 页](../../scans/p0486/b001.png)](../../scans/p0486/b001.png)

事实上，<img class="inline-scan" src="../notation/p0486/expr-2e1ce00cf012c1.png" alt="原书行内公式" width="222" height="70" style="width:2.746em;height:auto;vertical-align:-0.116em"> 个互异点 <img class="inline-scan" src="../notation/p0486/expr-30839dd247868a.png" alt="原书行内公式" width="210" height="77" style="width:2.598em;height:auto;vertical-align:-0.203em"> ... <img class="inline-scan" src="../notation/p0486/expr-cfbcfa91990940.png" alt="原书行内公式" width="104" height="79" style="width:1.287em;height:auto;vertical-align:-0.215em"> 共有的，如果我们让所有点 <img class="inline-scan" src="../../scans/p0486/i008.png" alt="原书行内记号" width="78" height="77" style="width:0.965em;height:auto;vertical-align:-0.235em"> 趋于 <img class="inline-scan" src="../../scans/p0486/i009.png" alt="原书行内记号" width="73" height="71" style="width:0.903em;height:auto;vertical-align:-0.173em">，必要时修改其中一条曲线，那么预期的极限位置应是两条具有 <img class="inline-scan" src="../../scans/p0486/i010.png" alt="原书行内记号" width="80" height="41" style="width:0.989em;height:auto;vertical-align:-0.025em"> 阶接触曲线的接触位置。例如，若我们在曲线 <img class="inline-scan" src="../notation/p0486/m005.png" alt="原书行内记号" width="59" height="62" style="width:0.730em;height:auto;vertical-align:-0.029em"> 上取三点 <img class="inline-scan" src="../notation/p0486/m004.png" alt="原书行内记号" width="301" height="78" style="width:3.724em;height:auto;vertical-align:-0.239em"> 作一圆，然后让 <img class="inline-scan" src="../notation/p0486/m006.png" alt="原书行内记号" width="82" height="77" style="width:1.014em;height:auto;vertical-align:-0.214em">并且 <img class="inline-scan" src="../notation/p0486/m007.png" alt="原书行内记号" width="82" height="76" style="width:1.014em;height:auto;vertical-align:-0.202em"> 趋于 <img class="inline-scan" src="../notation/p0486/m008.png" alt="原书行内记号" width="76" height="73" style="width:0.940em;height:auto;vertical-align:-0.165em">，可以看出圆趋于曲率圆于 <img class="inline-scan" src="../notation/p0486/m009.png" alt="原书行内记号" width="60" height="63" style="width:0.742em;height:auto;vertical-align:-0.016em"> 的 <img class="inline-scan" src="../notation/p0486/m010.png" alt="原书行内记号" width="72" height="63" style="width:0.891em;height:auto;vertical-align:-0.029em">（参见

[![原书图文，第 461 页](../../scans/p0486/b002.png)](../../scans/p0486/b002.png)

<img class="inline-scan" src="../../scans/p0486/i011.png" alt="原书行内记号" width="212" height="62" style="width:2.570em;height:auto;vertical-align:-0.036em"> 相对极大值与极小值理论

[![原书图文，第 461 页](../../scans/p0486/b003.png)](../../scans/p0486/b003.png)

正如我们在第 <img class="inline-scan" src="../notation/p0486/m011.png" alt="原书行内记号" width="321" height="86" style="width:3.971em;height:auto;vertical-align:-0.313em"> 章中所见，若函数 <img class="inline-scan" src="../notation/p0486/m012.png" alt="原书行内记号" width="476" height="81" style="width:5.889em;height:auto;vertical-align:-0.227em"> 在点 <img class="inline-scan" src="../notation/p0486/m013.png" alt="原书行内记号" width="227" height="56" style="width:2.808em;height:auto;vertical-align:-0.190em"> 处的导数为零，则该函数在这一点具有相对极大值，当

[![原书图文，第 461 页](../../scans/p0486/b004.png)](../../scans/p0486/b004.png)

<img class="inline-scan" src="../notation/p0486/expr-92e77654c49c31.png" alt="原书行内公式" width="187" height="89" style="width:2.313em;height:auto;vertical-align:-0.313em"> 为负，<img class="inline-scan" src="../notation/p0486/expr-2dba771e6c626e.png" alt="原书行内公式" width="185" height="89" style="width:2.289em;height:auto;vertical-align:-0.301em"> 为正时，为极小值。因此，这些条件是函数取得极大值或极小值的充分条件。它们并非必要条件；因为在 <img class="inline-scan" src="../../scans/p0486/i016.png" alt="原书行内记号" width="352" height="81" style="width:4.355em;height:auto;vertical-align:-0.223em"> 的情况下，有三种可能性：在该点，函数可能具有极大值、极小值或两者皆无。三个可能情形的例子由函数 <img class="inline-scan" src="../../scans/p0486/i017.png" alt="原书行内记号" width="626" height="78" style="width:7.744em;height:auto;vertical-align:-0.173em"> 和 <img class="inline-scan" src="../notation/p0486/m014.png" alt="原书行内记号" width="238" height="80" style="width:2.944em;height:auto;vertical-align:-0.214em"> 在点 <img class="inline-scan" src="../../scans/p0486/i019.png" alt="原书行内记号" width="226" height="61" style="width:2.796em;height:auto;vertical-align:-0.012em"> 给出。泰勒定理使我们能够立即对达到极大值或极小值的充分条件作出一般性陈述。

[![原书图文，第 461 页](../../scans/p0486/b005.png)](../../scans/p0486/b005.png)

极小值。我们只需将 <img class="inline-scan" src="../notation/p0486/expr-3e182787d81849.png" alt="原书行内公式" width="624" height="82" style="width:7.720em;height:auto;vertical-align:-0.214em"> 按 <img class="inline-scan" src="../../scans/p0486/i020.png" alt="原书行内记号" width="69" height="74" style="width:0.854em;height:auto;vertical-align:-0.173em"> 的幂次展开，此时关键在于判断第一个非零项是否包含 <img class="inline-scan" src="../../scans/p0486/i021.png" alt="原书行内记号" width="58" height="63" style="width:0.718em;height:auto;vertical-align:-0.025em"> 的偶次幂或奇次幂。在前一种情况下，若 <img class="inline-scan" src="../../scans/p0486/i022.png" alt="原书行内记号" width="40" height="62" style="width:0.495em;height:auto;vertical-align:-0.037em"> 的系数为负，则存在极大值；若为正，则存在极小值；在后一种情况下，则存在水平拐点切线，既无极大值也无极小值。读者可自行利用公式完成该论证。

[![原书图文，第 461 页](../../scans/p0486/b006.png)](../../scans/p0486/b006.png)

<img class="inline-scan" src="../../scans/p0486/i023.png" alt="原书行内记号" width="19" height="30" style="width:0.278em;height:auto;vertical-align:0.249em"> 前述的充分必要条件 <img class="inline-scan" src="../../scans/p0486/i024.png" alt="原书行内记号" width="256" height="73" style="width:3.746em;height:auto;vertical-align:-0.278em"> 然而，更为普遍且在实际应用中更为便利：只要一阶导数 <img class="inline-scan" src="../notation/p0486/expr-a3309b371ebb45.png" alt="原书行内公式" width="149" height="76" style="width:2.180em;height:auto;vertical-align:-0.356em"> 仅在有限个点上为零，那么该点出现极大值或极小值的充分必要条件是一阶导数 <img class="inline-scan" src="../notation/p0486/expr-c94a982c1f7991.png" alt="原书行内公式" width="147" height="75" style="width:2.151em;height:auto;vertical-align:-0.313em"> 在曲线经过该点时改变符号。

[![原书图文，第 461 页](../../scans/p0486/b007.png)](../../scans/p0486/b007.png)

<a id="page-487"></a>

## 第 462 页

[原始扫描页](../../scans/p0487.png)

### 附录一 {#chapter-05-s7}

[![附录一](../../scans/p0487/b001.png)](../../scans/p0487/b001.png)

### A.I.1 不能展开为泰勒级数的函数实例 {#chapter-05-s8}

[![A.I.1 不能展开为泰勒级数的函数实例](../../scans/p0487/b002.png)](../../scans/p0487/b002.png)

用泰勒级数表示函数的可能性

[![原书图文，第 462 页](../../scans/p0487/b003.png)](../../scans/p0487/b003.png)

余项为 <img class="inline-scan" src="../notation/p0487/expr-54a68b37e42836.png" alt="原书行内公式" width="335" height="82" style="width:3.903em;height:auto;vertical-align:-0.214em"> 阶时，其性质主要取决于该函数在相应点的连续性与可微性。

因此，<img class="inline-scan" src="../../scans/p0487/i001.png" alt="原书行内记号" width="172" height="84" style="width:2.004em;height:auto;vertical-align:-0.256em"> 不能表示为以 <img class="inline-scan" src="../notation/p0487/m001.png" alt="原书行内记号" width="62" height="57" style="width:0.722em;height:auto;vertical-align:-0.168em"> 为变量的泰勒级数，同样的结论也适用于其导数为无穷大的函数 <img class="inline-scan" src="../notation/p0487/m002.png" alt="原书行内记号" width="101" height="71" style="width:1.177em;height:auto;vertical-align:0.007em">。

[![原书图文，第 462 页](../../scans/p0487/b004.png)](../../scans/p0487/b004.png)

为了使一个函数能够展开为无穷级数的泰勒级数，该函数在相应点处的所有导数必须必然存在；然而，这一条件绝非充分条件。即使一个函数在某一区间内所有导数均存在且连续，它仍未必能够展开为泰勒级数；也就是说，泰勒定理中的余项 <img class="inline-scan" src="../../scans/p0487/i002.png" alt="原书行内记号" width="95" height="76" style="width:1.107em;height:auto;vertical-align:-0.221em"> 可能随着 <img class="inline-scan" src="../../scans/p0487/i003.png" alt="原书行内记号" width="42" height="41" style="width:0.489em;height:auto;vertical-align:-0.012em"> 的增加而不趋于零，无论我们选取的区间多么小，以便在该区间内展开该函数。

这一现象的一个重要简单例子是函数

[![原书图文，第 462 页](../../scans/p0487/b005.png)](../../scans/p0487/b005.png)

对于 <img class="inline-scan" src="../notation/p0487/m003.png" alt="原书行内记号" width="634" height="81" style="width:7.386em;height:auto;vertical-align:-0.226em">，我们已在第 <img class="inline-scan" src="../../scans/p0487/i004.png" alt="原书行内记号" width="60" height="74" style="width:0.699em;height:auto;vertical-align:-0.175em"> [第 255 页](chapter-03.md#page-280)。 章附录中讨论过。该函数及其所有导数在每一区间内均连续，甚至在 <img class="inline-scan" src="../../scans/p0487/i006.png" alt="原书行内记号" width="228" height="78" style="width:2.656em;height:auto;vertical-align:-0.210em"> 处亦连续；正如我们所见，在此点处所有导数均为零，即 <img class="inline-scan" src="../notation/p0487/m004.png" alt="原书行内记号" width="490" height="83" style="width:5.709em;height:auto;vertical-align:-0.238em"> 对每一个值 <img class="inline-scan" src="../notation/p0487/m005.png" alt="原书行内记号" width="157" height="64" style="width:1.829em;height:auto;vertical-align:-0.051em"> 成立（几何上，这意味着直线 <img class="inline-scan" src="../notation/p0487/m006.png" alt="原书行内记号" width="209" height="77" style="width:2.435em;height:auto;vertical-align:-0.190em"> 与函数曲线在点 <img class="inline-scan" src="../notation/p0487/m008.png" alt="原书行内记号" width="257" height="80" style="width:2.994em;height:auto;vertical-align:-0.214em"> 处具有无限阶接触）。因此，在泰勒展开式中

[![原书图文，第 462 页](../../scans/p0487/b006.png)](../../scans/p0487/b006.png)

所有逼近多项式 <img class="inline-scan" src="../notation/p0487/m009.png" alt="原书行内记号" width="184" height="82" style="width:2.144em;height:auto;vertical-align:-0.214em"> 的系数均为零，无论 <img class="inline-scan" src="../../scans/p0487/i018.png" alt="原书行内记号" width="59" height="41" style="width:0.687em;height:auto;vertical-align:-0.012em"> 取何值。因此余项仍等于函数本身，因此，除了 <img class="inline-scan" src="../notation/p0487/m010.png" alt="原书行内记号" width="228" height="76" style="width:2.656em;height:auto;vertical-align:-0.180em"> 外，无法趋近。

[![原书图文，第 462 页](../../scans/p0487/b007.png)](../../scans/p0487/b007.png)

当 <img class="inline-scan" src="../notation/p0487/m011.png" alt="原书行内记号" width="42" height="43" style="width:0.489em;height:auto;vertical-align:-0.016em"> 增加时为零，因为对于 <img class="inline-scan" src="../notation/p0487/m012.png" alt="原书行内记号" width="62" height="44" style="width:0.709em;height:auto;vertical-align:-0.016em"> 的每一个其他值，该函数均为正值。顺便一提，该函数在构造表现出直观上令人惊讶的现象的函数时非常有用。例如，

[![原书图文，第 462 页](../../scans/p0487/b008.png)](../../scans/p0487/b008.png)

<a id="page-488"></a>

## 第 463 页

[原始扫描页](../../scans/p0488.png)

经 <img class="inline-scan" src="../notation/p0488/m001.png" alt="原书行内记号" width="294" height="84" style="width:3.528em;height:auto;vertical-align:-0.316em"> 补充后，它再次是一个具有所有阶导数的函数，

[![原书图文，第 463 页](../../scans/p0488/b001.png)](../../scans/p0488/b001.png)

所有这些函数在 <img class="inline-scan" src="../notation/p0488/m002.png" alt="原书行内记号" width="222" height="68" style="width:2.664em;height:auto;vertical-align:-0.149em"> 处均趋于零；<img class="inline-scan" src="../notation/p0488/m003.png" alt="原书行内记号" width="284" height="82" style="width:3.408em;height:auto;vertical-align:-0.269em"> 的图像在 <img class="inline-scan" src="../notation/p0488/m004.png" alt="原书行内记号" width="212" height="70" style="width:2.544em;height:auto;vertical-align:-0.149em"> 附近与 <i>x</i> 轴相交无限多次，并无限次振荡。

### A.I.2 函数的零点与无穷大 {#chapter-05-s9}

<img class="inline-scan" src="../notation/p0488/m006.png" alt="原书行内记号" width="62" height="43" style="width:0.752em;height:auto;vertical-align:-0.040em">零点的阶<img class="inline-scan" src="../notation/p0488/m008.png" alt="原书行内记号" width="42" height="44" style="width:0.509em;height:auto;vertical-align:-0.028em">一个函数 <img class="inline-scan" src="../../scans/p0488/i009.png" alt="原书行内记号" width="450" height="85" style="width:5.400em;height:auto;vertical-align:-0.264em"> 的泰勒展开使我们能够刻画该函数在一点 <img class="inline-scan" src="../notation/p0488/m009.png" alt="原书行内记号" width="230" height="46" style="width:2.760em;height:auto;vertical-align:-0.029em"> 处趋于零的阶。我们说一个 <img class="inline-scan" src="../../scans/p0488/i013.png" alt="原书行内记号" width="453" height="85" style="width:5.436em;height:auto;vertical-align:-0.300em"> 在 <img class="inline-scan" src="../../scans/p0488/i015.png" alt="原书行内记号" width="207" height="42" style="width:2.484em;height:auto;vertical-align:0.000em"> 处有一个精确的 <img class="inline-scan" src="../../scans/p0488/i014.png" alt="原书行内记号" width="208" height="61" style="width:2.496em;height:auto;vertical-align:-0.012em"> 零点，或者说它在该点为零。

[![原书图文，第 463 页](../../scans/p0488/b002.png)](../../scans/p0488/b002.png)

恰为 <img class="inline-scan" src="../notation/p0488/expr-c53c37aefde4f2.png" alt="原书行内公式" width="62" height="53" style="width:0.736em;height:auto;vertical-align:-0.171em"> 阶，若 <img class="inline-scan" src="../notation/p0488/expr-b24799098b100b.png" alt="原书行内公式" width="1094" height="90" style="width:12.985em;height:auto;vertical-align:-0.290em">、<img class="inline-scan" src="../notation/p0488/expr-bd8a256b5025b4.png" alt="原书行内公式" width="512" height="87" style="width:6.077em;height:auto;vertical-align:-0.278em"> 且 <img class="inline-scan" src="../notation/p0488/m010.png" alt="原书行内记号" width="429" height="88" style="width:5.148em;height:auto;vertical-align:-0.340em">。我们明确假设在邻域内，该函数至少具有至 <img class="inline-scan" src="../../scans/p0488/i017.png" alt="原书行内记号" width="113" height="62" style="width:1.356em;height:auto;vertical-align:-0.012em"> 阶的连续导数。根据我们的定义，我们隐含地认为，函数在点附近的泰勒级数可以写成如下形式：

[![原书图文，第 463 页](../../scans/p0488/b003.png)](../../scans/p0488/b003.png)

其中，当 <img class="inline-scan" src="../notation/p0488/expr-067d0ad326d6df.png" alt="原书行内公式" width="43" height="65" style="width:0.516em;height:auto;vertical-align:-0.029em"> 趋于零时，因子 <a class="formula-context" data-focus="0.54178,0.48203,0.84298,0.65747" href="../../scans/p0488/b003.png" aria-label="在原书图中定位此式">见原式</a> 趋于一个非零的极限，即数值 <img class="inline-scan" src="../notation/p0488/expr-e502d843573c9a.png" alt="原书行内公式" width="255" height="83" style="width:3.060em;height:auto;vertical-align:-0.233em">。故<img class="inline-scan" src="../notation/p0488/expr-43cc96fc3a1b44.png" alt="原书行内公式" width="320" height="81" style="width:3.840em;height:auto;vertical-align:-0.245em">具有相同的阶<img class="inline-scan" src="../notation/p0488/expr-cb76310ed766e0.png" alt="原书行内公式" width="78" height="64" style="width:0.936em;height:auto;vertical-align:-0.005em">对于<img class="inline-scan" src="../notation/p0488/expr-9d6f688e2da144.png" alt="原书行内公式" width="42" height="63" style="width:0.504em;height:auto;vertical-align:0.007em">........<a class="formula-context" data-focus="0.48455,0.83642,0.51789,1.00000" href="../../scans/p0488/b003.png" aria-label="在原书图中定位此式">见原式</a>或消失至阶数<img class="inline-scan" src="../notation/p0488/m011.png" alt="原书行内记号" width="41" height="44" style="width:0.492em;height:auto;vertical-align:-0.017em">按第 [M] 章所定义的意义<img class="inline-scan" src="../../scans/p0488/i018.png" alt="原书行内记号" width="323" height="83" style="width:3.876em;height:auto;vertical-align:-0.276em">

[![原书图文，第 463 页](../../scans/p0488/b004.png)](../../scans/p0488/b004.png)

同样地，利用泰勒公式将导数 <img class="inline-scan" src="../notation/p0488/m012.png" alt="原书行内记号" width="444" height="89" style="width:5.328em;height:auto;vertical-align:-0.304em"> … <img class="inline-scan" src="../notation/p0488/m013.png" alt="原书行内记号" width="251" height="93" style="width:3.012em;height:auto;vertical-align:-0.328em"> 展开，其中余项取拉格朗日型，我们得到一个表达式序列。

[![原书图文，第 463 页](../../scans/p0488/b005.png)](../../scans/p0488/b005.png)

其中因子 <img class="inline-scan" src="../notation/p0488/m014.png" alt="原书行内记号" width="38" height="65" style="width:0.456em;height:auto;vertical-align:-0.029em"> 可能各不相同，而因子

[![原书图文，第 463 页](../../scans/p0488/b006.png)](../../scans/p0488/b006.png)

<img class="inline-scan" src="../notation/p0488/m015.png" alt="原书行内记号" width="510" height="78" style="width:6.120em;height:auto;vertical-align:-0.233em"> 随 <img class="inline-scan" src="../notation/p0488/m017.png" alt="原书行内记号" width="42" height="64" style="width:0.504em;height:auto;vertical-align:-0.041em"> 连续趋于 <img class="inline-scan" src="../notation/p0488/m016.png" alt="原书行内记号" width="235" height="86" style="width:2.820em;height:auto;vertical-align:-0.293em">，当 <img class="inline-scan" src="../notation/p0488/m018.png" alt="原书行内记号" width="59" height="63" style="width:0.708em;height:auto;vertical-align:-0.053em"> 时。因此，<img class="inline-scan" src="../notation/p0488/m019.png" alt="原书行内记号" width="382" height="89" style="width:4.584em;height:auto;vertical-align:-0.317em"> 的 <img class="inline-scan" src="../notation/p0488/m020.png" alt="原书行内记号" width="332" height="88" style="width:3.929em;height:auto;vertical-align:-0.277em"> 阶为 <img class="inline-scan" src="../notation/p0488/m021.png" alt="原书行内记号" width="227" height="75" style="width:2.686em;height:auto;vertical-align:-0.171em">，等等。

在这些公式中，当然假设 <img class="inline-scan" src="../../scans/p0488/i020.png" alt="原书行内记号" width="151" height="86" style="width:1.812em;height:auto;vertical-align:-0.300em"> 以 <img class="inline-scan" src="../../scans/p0488/i021.png" alt="原书行内记号" width="220" height="69" style="width:2.640em;height:auto;vertical-align:-0.180em"> <img class="inline-scan" src="../../scans/p0488/i022.png" alt="原书行内记号" width="60" height="61" style="width:0.727em;height:auto;vertical-align:0.012em"> 阶趋于零，且为 <img class="inline-scan" src="../../scans/p0488/i023.png" alt="原书行内记号" width="33" height="39" style="width:0.400em;height:auto;vertical-align:-0.012em"> 阶无穷。如果函数 <img class="inline-scan" src="../../scans/p0488/i024.png" alt="原书行内记号" width="142" height="83" style="width:1.704em;height:auto;vertical-align:-0.216em"> 在某个点的邻域内所有点都有定义，

[![原书图文，第 463 页](../../scans/p0488/b007.png)](../../scans/p0488/b007.png)

点 <img class="inline-scan" src="../notation/p0488/expr-c3b7db4505842e.png" alt="原书行内公式" width="230" height="58" style="width:2.760em;height:auto;vertical-align:-0.136em">，除可能在 <img class="inline-scan" src="../notation/p0488/expr-0e14c2ebbc7d22.png" alt="原书行内公式" width="209" height="44" style="width:2.508em;height:auto;vertical-align:-0.004em"> 自身外，且若 <img class="inline-scan" src="../notation/p0488/expr-d9b0b019c3ebad.png" alt="原书行内公式" width="596" height="90" style="width:7.152em;height:auto;vertical-align:-0.280em">，则在 <img class="inline-scan" src="../notation/p0488/m022.png" alt="原书行内记号" width="211" height="45" style="width:2.532em;height:auto;vertical-align:-0.016em"> 处分子不趋于零，但分母

<a id="page-489"></a>

## 第 464 页

[原始扫描页](../../scans/p0489.png)

具有一个 <img class="inline-scan" src="../../scans/p0489/i001.png" alt="原书行内记号" width="199" height="73" style="width:2.412em;height:auto;vertical-align:-0.182em"> 零点，我们说函数 <img class="inline-scan" src="../../scans/p0489/i002.png" alt="原书行内记号" width="140" height="84" style="width:1.697em;height:auto;vertical-align:-0.255em"> 变为无穷大。

[![原书图文，第 464 页](../../scans/p0489/b001.png)](../../scans/p0489/b001.png)

<img class="inline-scan" src="../notation/p0489/m001.png" alt="原书行内记号" width="108" height="63" style="width:1.309em;height:auto;vertical-align:-0.016em"> 阶在点 <img class="inline-scan" src="../notation/p0489/m002.png" alt="原书行内记号" width="227" height="56" style="width:2.752em;height:auto;vertical-align:-0.174em">如果在点<img class="inline-scan" src="../notation/p0489/m003.png" alt="原书行内记号" width="210" height="44" style="width:2.545em;height:auto;vertical-align:-0.016em">分子有<img class="inline-scan" src="../notation/p0489/expr-1cc80e551d9e33.png" alt="原书行内公式" width="217" height="82" style="width:2.630em;height:auto;vertical-align:-0.258em">零，并且如果<img class="inline-scan" src="../notation/p0489/expr-b573224d0379cb.png" alt="原书行内公式" width="234" height="116" style="width:2.836em;height:auto;vertical-align:-0.258em">该函数有<img class="inline-scan" src="../notation/p0489/expr-1082af6afefcc6.png" alt="原书行内公式" width="412" height="84" style="width:4.994em;height:auto;vertical-align:-0.246em">零处；<img class="inline-scan" src="../notation/p0489/expr-b5c3483f603a88.png" alt="原书行内公式" width="321" height="81" style="width:3.891em;height:auto;vertical-align:-0.246em">该函数有<img class="inline-scan" src="../notation/p0489/expr-4669c76637083b.png" alt="原书行内公式" width="410" height="84" style="width:4.970em;height:auto;vertical-align:-0.246em">在这一点处的无穷大。

这些定义与 <img class="inline-scan" src="../notation/p0489/m004.png" alt="原书行内记号" width="109" height="79" style="width:1.321em;height:auto;vertical-align:-0.222em"> 中 <img class="inline-scan" src="../notation/p0489/m005.png" alt="原书行内记号" width="128" height="79" style="width:1.552em;height:auto;vertical-align:-0.234em"> 节关于函数行为的约定一致。

### A.I.3 未定式 {#chapter-05-s10}

我们现在以更精确的方式讨论“不定式”

[![原书图文，第 464 页](../../scans/p0489/b002.png)](../../scans/p0489/b002.png)

形如 <img class="inline-scan" src="../notation/p0489/m006.png" alt="原书行内记号" width="587" height="89" style="width:7.072em;height:auto;vertical-align:-0.305em"> 的表达式在 <img class="inline-scan" src="../notation/p0489/m007.png" alt="原书行内记号" width="371" height="87" style="width:4.470em;height:auto;vertical-align:-0.305em"> 和 <img class="inline-scan" src="../notation/p0489/m008.png" alt="原书行内记号" width="141" height="86" style="width:1.699em;height:auto;vertical-align:-0.293em"> 中均在同一点 <img class="inline-scan" src="../notation/p0489/m009.png" alt="原书行内记号" width="229" height="56" style="width:2.776em;height:auto;vertical-align:-0.186em"> 处同时为零，例如函数 <img class="inline-scan" src="../notation/p0489/m010.png" alt="原书行内记号" width="287" height="91" style="width:3.479em;height:auto;vertical-align:-0.319em"> 在 <img class="inline-scan" src="../notation/p0489/m011.png" alt="原书行内记号" width="229" height="63" style="width:2.776em;height:auto;vertical-align:-0.028em"> 处。我们将总是为这类函数赋予值

[![原书图文，第 464 页](../../scans/p0489/b003.png)](../../scans/p0489/b003.png)

若该极限存在。

这些极限值可以用一个简单的法则来刻画，即所谓的 <img class="inline-scan" src="../notation/p0489/m012.png" alt="原书行内记号" width="438" height="86" style="width:5.309em;height:auto;vertical-align:-0.272em"> 法则，在此我们假设所有出现的 j 和 <img class="inline-scan" src="../notation/p0489/m013.png" alt="原书行内记号" width="50" height="65" style="width:0.606em;height:auto;vertical-align:-0.272em"> 的导数都在包含 <img class="inline-scan" src="../../scans/p0489/i009.png" alt="原书行内记号" width="59" height="42" style="width:0.715em;height:auto;vertical-align:-0.036em"> 的区间内连续。此外，我们假设分母 <img class="inline-scan" src="../../scans/p0489/i010.png" alt="原书行内记号" width="139" height="83" style="width:1.685em;height:auto;vertical-align:-0.279em"> 在 <img class="inline-scan" src="../../scans/p0489/i011.png" alt="原书行内记号" width="207" height="42" style="width:2.509em;height:auto;vertical-align:-0.024em"> 处的阶数不超过分子 <img class="inline-scan" src="../notation/p0489/m015.png" alt="原书行内记号" width="151" height="85" style="width:1.830em;height:auto;vertical-align:-0.296em"> 的阶数，其中 <img class="inline-scan" src="../notation/p0489/m014.png" alt="原书行内记号" width="35" height="41" style="width:0.424em;height:auto;vertical-align:-0.016em"> 表示该阶数，从而函数 <img class="inline-scan" src="../notation/p0489/m016.png" alt="原书行内记号" width="156" height="87" style="width:1.891em;height:auto;vertical-align:-0.272em"> 在 <img class="inline-scan" src="../../scans/p0489/i016.png" alt="原书行内记号" width="225" height="43" style="width:2.727em;height:auto;vertical-align:-0.036em"> 处不发散。那么，该规则规定

[![原书图文，第 464 页](../../scans/p0489/b004.png)](../../scans/p0489/b004.png)

由连续的定义可知，函数 <img class="inline-scan" src="../../scans/p0489/i017.png" alt="原书行内记号" width="141" height="84" style="width:1.709em;height:auto;vertical-align:-0.255em"> 在 <img class="inline-scan" src="../notation/p0489/m017.png" alt="原书行内记号" width="227" height="55" style="width:2.752em;height:auto;vertical-align:-0.175em"> 处连续，且在其余部分连续，只要 <img class="inline-scan" src="../notation/p0489/m018.png" alt="原书行内记号" width="418" height="89" style="width:5.067em;height:auto;vertical-align:-0.308em"> 在 <img class="inline-scan" src="../../scans/p0489/i022.png" alt="原书行内记号" width="60" height="43" style="width:0.727em;height:auto;vertical-align:-0.036em"> 的某个邻域内连续。证明可直接由 <img class="inline-scan" src="../notation/p0489/m019.png" alt="原书行内记号" width="157" height="75" style="width:1.903em;height:auto;vertical-align:-0.175em"> 的结果得出；将 <img class="inline-scan" src="../notation/p0489/m020.png" alt="原书行内记号" width="309" height="87" style="width:3.745em;height:auto;vertical-align:-0.284em"> 应用于 <img class="inline-scan" src="../notation/p0489/m021.png" alt="原书行内记号" width="60" height="86" style="width:0.727em;height:auto;vertical-align:-0.296em"> 和 <img class="inline-scan" src="../notation/p0489/m022.png" alt="原书行内记号" width="66" height="64" style="width:0.800em;height:auto;vertical-align:-0.296em">，我们发现函数 <img class="inline-scan" src="../notation/p0489/m023.png" alt="原书行内记号" width="48" height="86" style="width:0.582em;height:auto;vertical-align:-0.284em"> 在 <img class="inline-scan" src="../notation/p0489/m024.png" alt="原书行内记号" width="62" height="57" style="width:0.752em;height:auto;vertical-align:-0.175em"> 的邻域内由关系式

[![原书图文，第 464 页](../../scans/p0489/b005.png)](../../scans/p0489/b005.png)

由此，分子与分母的连续性以及 <img class="inline-scan" src="../notation/p0489/m025.png" alt="原书行内记号" width="209" height="93" style="width:2.533em;height:auto;vertical-align:-0.296em"> 的非零性可推出 <img class="inline-scan" src="../notation/p0489/m026.png" alt="原书行内记号" width="155" height="78" style="width:1.879em;height:auto;vertical-align:-0.223em">。我们可以将上述最后方程的含义表述如下：若分子与分母

[![原书图文，第 464 页](../../scans/p0489/b006.png)](../../scans/p0489/b006.png)

一个函数的<img class="inline-scan" src="../notation/p0489/m027.png" alt="原书行内记号" width="566" height="89" style="width:6.861em;height:auto;vertical-align:-0.284em">两者均在……处同时为零。<img class="inline-scan" src="../notation/p0489/m028.png" alt="原书行内记号" width="228" height="55" style="width:2.764em;height:auto;vertical-align:-0.175em">我们可以确定极限值为<img class="inline-scan" src="../../scans/p0489/i028.png" alt="原书行内记号" width="41" height="38" style="width:0.497em;height:auto;vertical-align:0.061em">趋于<img class="inline-scan" src="../../scans/p0489/i029.png" alt="原书行内记号" width="41" height="41" style="width:0.497em;height:auto;vertical-align:-0.012em">对分子和分母求导相同次数，直到至少有一个导数在该点不为零。如果在分母中遇到非零导数，而分子尚未出现非零导数，则该分式

<a id="page-490"></a>

## 第 465 页

[原始扫描页](../../scans/p0490.png)

[![原书图文，第 465 页](../../scans/p0490/b001.png)](../../scans/p0490/b001.png)

趋于零。若在分子中遇到一个非零导数，而分母中遇到一个导数，则分数的绝对值将趋于无穷大。

因此，我们有一种求所谓“不定式”<img class="inline-scan" src="../notation/p0490/m001.png" alt="原书行内记号" width="131" height="85" style="width:1.588em;height:auto;vertical-align:-0.234em">——即求分子与分母均趋于零的商的极限值——的方法。

我们可以通过另一种方式得出我们的结果，即基于

[![原书图文，第 465 页](../../scans/p0490/b003.png)](../../scans/p0490/b003.png)

关于广义中值定理的证明，而非泰勒定理 <img class="inline-scan" src="../notation/p0490/m002.png" alt="原书行内记号" width="401" height="86" style="width:4.861em;height:auto;vertical-align:-0.308em">。因此，若在点 <img class="inline-scan" src="../../scans/p0490/i004.png" alt="原书行内记号" width="61" height="55" style="width:0.739em;height:auto;vertical-align:-0.182em"> 的邻域内满足 <img class="inline-scan" src="../../scans/p0490/i003.png" alt="原书行内记号" width="333" height="87" style="width:4.036em;height:auto;vertical-align:-0.279em">，则

[![原书图文，第 465 页](../../scans/p0490/b004.png)](../../scans/p0490/b004.png)

其中 <img class="inline-scan" src="../notation/p0490/m003.png" alt="原书行内记号" width="37" height="65" style="width:0.448em;height:auto;vertical-align:-0.041em"> 在分子和分母中相同。因此，在

[![原书图文，第 465 页](../../scans/p0490/b005.png)](../../scans/p0490/b005.png)

这里 <img class="inline-scan" src="../notation/p0490/m004.png" alt="原书行内记号" width="37" height="65" style="width:0.448em;height:auto;vertical-align:-0.016em"> 是区间 <img class="inline-scan" src="../notation/p0490/m005.png" alt="原书行内记号" width="396" height="78" style="width:4.800em;height:auto;vertical-align:-0.174em"> 中的一个值，而设定 <img class="inline-scan" src="../notation/p0490/m006.png" alt="原书行内记号" width="274" height="79" style="width:3.321em;height:auto;vertical-align:-0.186em"> 时，假定右极限存在。

[![原书图文，第 465 页](../../scans/p0490/b006.png)](../../scans/p0490/b006.png)

<img class="inline-scan" src="../notation/p0490/expr-7640b95def1e05.png" alt="原书行内公式" width="715" height="89" style="width:8.667em;height:auto;vertical-align:-0.296em"> 我们继续按同样方式进行，直到遇到第一个下标 <img class="inline-scan" src="../../scans/p0490/i006.png" alt="原书行内记号" width="48" height="57" style="width:0.582em;height:auto;vertical-align:-0.242em">，使得同时满足 <img class="inline-scan" src="../../scans/p0490/i007.png" alt="原书行内记号" width="323" height="80" style="width:3.915em;height:auto;vertical-align:-0.206em"> 不再成立。

[![原书图文，第 465 页](../../scans/p0490/b007.png)](../../scans/p0490/b007.png)

一个表达式，其中包含两边均为……的情况。

[![原书图文，第 465 页](../../scans/p0490/b008.png)](../../scans/p0490/b008.png)

举例。以下例子本身即具重要意义，用以说明 <img class="inline-scan" src="../notation/p0490/m007.png" alt="原书行内记号" width="433" height="87" style="width:5.248em;height:auto;vertical-align:-0.308em"> 规则的应用。

<a id="page-491"></a>

## 第 466 页

[原始扫描页](../../scans/p0491.png)

其他不定式。我们进一步指出，其他所谓的不定式也可归结为我们所讨论的情形；例如，某极限的

[![原书图文，第 466 页](../../scans/p0491/b002.png)](../../scans/p0491/b002.png)

当 <img class="inline-scan" src="../notation/p0491/m001.png" alt="原书行内记号" width="43" height="42" style="width:0.501em;height:auto;vertical-align:0.007em"> 趋于零时，是两个表达式之差的极限

[![原书图文，第 466 页](../../scans/p0491/b003.png)](../../scans/p0491/b003.png)

其中变为无穷大，或是“不定式”<img class="inline-scan" src="../notation/p0491/m002.png" alt="原书行内记号" width="299" height="48" style="width:3.484em;height:auto;vertical-align:-0.051em">；通过变换

[![原书图文，第 466 页](../../scans/p0491/b004.png)](../../scans/p0491/b004.png)

我们立即得到一个表达式，当 <img class="inline-scan" src="../../scans/p0491/i002.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em"> 趋于零时，其极限由我们的规则确定为

[![原书图文，第 466 页](../../scans/p0491/b005.png)](../../scans/p0491/b005.png)

不定式的导数 由我们的规则在 <img class="inline-scan" src="../../scans/p0491/i004.png" alt="原书行内记号" width="207" height="44" style="width:2.412em;height:auto;vertical-align:-0.012em"> 处定义的表达式 <img class="inline-scan" src="../../scans/p0491/i003.png" alt="原书行内记号" width="567" height="87" style="width:6.606em;height:auto;vertical-align:-0.256em"> 并非

[![原书图文，第 466 页](../../scans/p0491/b006.png)](../../scans/p0491/b006.png)

不仅连续，而且只要 <a class="formula-context" data-focus="0.97107,0.00000,0.98294,0.99633" href="../../scans/p0491/b006.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0491/m003.png" alt="原书行内记号" width="47" height="65" style="width:0.548em;height:auto;vertical-align:-0.272em"> 具有足够高阶的连续导数，它们也具有连续导数。

我们只需在 <img class="inline-scan" src="../../scans/p0491/i006.png" alt="原书行内记号" width="47" height="63" style="width:0.548em;height:auto;vertical-align:-0.268em"> 在 <img class="inline-scan" src="../notation/p0491/expr-052bcb706ffcfa.png" alt="原书行内公式" width="62" height="56" style="width:0.722em;height:auto;vertical-align:-0.167em"> 处一阶为零，或 <img class="inline-scan" src="../notation/p0491/expr-c7615b3fc62ae9.png" alt="原书行内公式" width="706" height="90" style="width:8.225em;height:auto;vertical-align:-0.272em"> 成立，且 <img class="inline-scan" src="../notation/p0491/expr-a3f4fc0d381b4e.png" alt="原书行内公式" width="227" height="69" style="width:2.645em;height:auto;vertical-align:-0.167em"> 成立的情况下建立这一事实即可。

[![原书图文，第 466 页](../../scans/p0491/b007.png)](../../scans/p0491/b007.png)

其中，分子和分母在 <img class="inline-scan" src="../notation/p0491/m004.png" alt="原书行内记号" width="229" height="57" style="width:2.668em;height:auto;vertical-align:-0.167em"> 处再次同时为零，因为

[![原书图文，第 466 页](../../scans/p0491/b008.png)](../../scans/p0491/b008.png)

<img class="inline-scan" src="../notation/p0491/m005.png" alt="原书行内记号" width="603" height="87" style="width:7.781em;height:auto;vertical-align:-0.301em"> 因此，我们可以通过应用我们的规则来确定极限值。

[![原书图文，第 466 页](../../scans/p0491/b009.png)](../../scans/p0491/b009.png)

两者在 <img class="inline-scan" src="../notation/p0491/m006.png" alt="原书行内记号" width="228" height="45" style="width:2.656em;height:auto;vertical-align:-0.039em"> 处再次趋于零。再次应用 <img class="inline-scan" src="../notation/p0491/m007.png" alt="原书行内记号" width="431" height="87" style="width:5.021em;height:auto;vertical-align:-0.283em"> 法则，当

[![原书图文，第 466 页](../../scans/p0491/b010.png)](../../scans/p0491/b010.png)

注意到 <a class="formula-context" data-focus="0.23903,0.37097,0.66381,0.51982" href="../../scans/p0491/b010.png" aria-label="在原书图中定位此式">见原式</a> 在 <img class="inline-scan" src="../notation/p0491/m008.png" alt="原书行内记号" width="227" height="55" style="width:2.645em;height:auto;vertical-align:-0.155em"> 处不为零，我们得出

<a id="page-492"></a>

## 第 467 页

[原始扫描页](../../scans/p0492.png)

并且该极限确实是 <img class="inline-scan" src="../notation/p0492/m001.png" alt="原书行内记号" width="167" height="88" style="width:1.965em;height:auto;vertical-align:-0.251em"> 在 <img class="inline-scan" src="../notation/p0492/m002.png" alt="原书行内记号" width="209" height="44" style="width:2.459em;height:auto;vertical-align:-0.027em"> 处的导数（参见第

[![原书图文，第 467 页](../../scans/p0492/b001.png)](../../scans/p0492/b001.png)

不定式情形下，类似的规则对 <img class="inline-scan" src="../notation/p0492/m003.png" alt="原书行内记号" width="268" height="46" style="width:3.153em;height:auto;vertical-align:-0.027em"> 也成立。因此，<img class="inline-scan" src="../notation/p0492/m004.png" alt="原书行内记号" width="251" height="80" style="width:2.953em;height:auto;vertical-align:-0.204em"> 和 <img class="inline-scan" src="../notation/p0492/m005.png" alt="原书行内记号" width="143" height="88" style="width:1.682em;height:auto;vertical-align:-0.274em"> 为函数，且满足 <img class="inline-scan" src="../notation/p0492/m006.png" alt="原书行内记号" width="836" height="88" style="width:9.835em;height:auto;vertical-align:-0.286em">，而 <img class="inline-scan" src="../notation/p0492/m007.png" alt="原书行内记号" width="293" height="84" style="width:3.447em;height:auto;vertical-align:-0.227em"> 和

[![原书图文，第 467 页](../../scans/p0492/b002.png)](../../scans/p0492/b002.png)

<img class="inline-scan" src="../notation/p0492/m008.png" alt="原书行内记号" width="296" height="89" style="width:3.482em;height:auto;vertical-align:-0.298em"> 存在且为 <img class="inline-scan" src="../notation/p0492/m009.png" alt="原书行内记号" width="134" height="71" style="width:1.576em;height:auto;vertical-align:-0.145em">。此时，证明可再次由微分中值定理得出。

[![原书图文，第 467 页](../../scans/p0492/b003.png)](../../scans/p0492/b003.png)

### A.I.4 各阶导数非负的函数的泰勒级数收敛性 {#chapter-05-s11}

[![A.I.4 各阶导数非负的函数的泰勒级数收敛性](../../scans/p0492/b004.png)](../../scans/p0492/b004.png)

我们插入一个关于泰勒展开收敛性的一般定理，该定理适用于所有导数均非负的函数。

考虑这样一类函数 f(x)：它们在闭区间 a ≤ x ≤ b 上任意阶可导，且各阶导数在该区间上都非负。

[![原书图文，第 467 页](../../scans/p0492/b005.png)](../../scans/p0492/b005.png)

我们将证明：对于每一类这样的函数，其对应的泰勒展开 <img class="inline-scan" src="../notation/p0492/expr-ad94a8263ed30e.png" alt="原书行内公式" width="392" height="88" style="width:4.612em;height:auto;vertical-align:-0.287em"> 按 <img class="inline-scan" src="../notation/p0492/expr-d0964ab6f871cd.png" alt="原书行内公式" width="43" height="64" style="width:0.506em;height:auto;vertical-align:-0.017em"> 的幂次收敛，且该级数在 <img class="inline-scan" src="../notation/p0492/expr-6523927134f35f.png" alt="原书行内公式" width="44" height="41" style="width:0.518em;height:auto;vertical-align:0.019em"> 与 <img class="inline-scan" src="../notation/p0492/expr-e77f571ff4990a.png" alt="原书行内公式" width="371" height="74" style="width:4.365em;height:auto;vertical-align:-0.134em"> 位于开区间时代表 <a class="formula-context" data-focus="0.18876,0.33109,0.31373,0.67803" href="../../scans/p0492/b006.png" aria-label="在原书图中定位此式">见原式</a> 的值。

[![原书图文，第 467 页](../../scans/p0492/b006.png)](../../scans/p0492/b006.png)

证明从以下观察出发。根据假设 f′(x) ≥ 0，因而

[![原书图文，第 467 页](../../scans/p0492/b007.png)](../../scans/p0492/b007.png)

此外，对于介于 <img class="inline-scan" src="../notation/p0492/expr-7fe3433bd70e64.png" alt="原书行内公式" width="42" height="46" style="width:0.494em;height:auto;vertical-align:-0.005em"> 与 <img class="inline-scan" src="../notation/p0492/expr-d3c0215473396d.png" alt="原书行内公式" width="61" height="77" style="width:0.718em;height:auto;vertical-align:-0.146em"> 之间的 <img class="inline-scan" src="../notation/p0492/expr-005f7db88be38c.png" alt="原书行内公式" width="45" height="41" style="width:0.529em;height:auto;vertical-align:0.007em"> 和 <a class="formula-context" data-focus="0.29784,0.57758,0.44321,0.69509" href="../../scans/p0492/b007.png" aria-label="在原书图中定位此式">见原式</a>，我们可以首先假设 <img class="inline-scan" src="../notation/p0492/m015.png" alt="原书行内记号" width="231" height="77" style="width:2.718em;height:auto;vertical-align:-0.170em"> 或 <img class="inline-scan" src="../notation/p0492/m016.png" alt="原书行内记号" width="394" height="73" style="width:4.635em;height:auto;vertical-align:-0.122em">。因此，右端的所有项均非负 <img class="inline-scan" src="../../scans/p0492/i006.png" alt="原书行内记号" width="22" height="37" style="width:0.259em;height:auto;vertical-align:0.306em">，且每一项均不大于 <img class="inline-scan" src="../notation/p0492/m017.png" alt="原书行内记号" width="26" height="34" style="width:0.355em;height:auto;vertical-align:0.241em">。这由 <img class="inline-scan" src="../notation/p0492/m018.png" alt="原书行内记号" width="77" height="61" style="width:1.050em;height:auto;vertical-align:-0.154em"> 的柯西或拉格朗日公式以及假设得出

[![原书图文，第 467 页](../../scans/p0492/b008.png)](../../scans/p0492/b008.png)

<a id="page-493"></a>

## 第 468 页

[原始扫描页](../../scans/p0493.png)

左边的值或大于 <img class="inline-scan" src="../notation/p0493/m001.png" alt="原书行内记号" width="110" height="73" style="width:1.333em;height:auto;vertical-align:-0.174em"> 因此

[![原书图文，第 468 页](../../scans/p0493/b001.png)](../../scans/p0493/b001.png)

令 ξ → b，得到上面的式 (32)。再用柯西型余项 （第 448 页式 (19)），可知在区间 0 ≤ θ ≤ 1 内存在一个 θ，使得

[![原书图文，第 468 页](../../scans/p0493/b002.png)](../../scans/p0493/b002.png)

由于 <a class="formula-context" data-focus="0.09795,0.59994,0.31490,0.71232" href="../../scans/p0493/b002.png" aria-label="在原书图中定位此式">见原式</a>，我们可以选取一个正数 <img class="inline-scan" src="../notation/p0493/expr-521cc58edfe31b.png" alt="原书行内公式" width="54" height="66" style="width:0.655em;height:auto;vertical-align:-0.295em">，使得或。然后我们有或。

[![原书图文，第 468 页](../../scans/p0493/b003.png)](../../scans/p0493/b003.png)

由上式以及第 1 章第 70 页的结论可知，随 n 增大，(n + 1)/(1 + p)<sup>n</sup> 趋于零。由此当 0 ≤ h < b − x 时，随 n 增大，Rₙ 也趋于零。所以对于 h ≥ 0，泰勒级数收敛到函数 f。对于负的 h，要说明随 n 增大 Rₙ 趋于零，可使用 Rₙ 的拉格朗日型余项 （第 449 页式 (21)）。

[![原书图文，第 468 页](../../scans/p0493/b004.png)](../../scans/p0493/b004.png)

由于 f<sup>(n+2)</sup> 非负，f<sup>(n+1)</sup> 单调不减。

因此，由上述估计 (32) 可得

[![原书图文，第 468 页](../../scans/p0493/b005.png)](../../scans/p0493/b005.png)

<a id="page-494"></a>

## 第 469 页

[原始扫描页](../../scans/p0494.png)

因此

[![原书图文，第 469 页](../../scans/p0494/b001.png)](../../scans/p0494/b001.png)

因此，当 <img class="inline-scan" src="../notation/p0494/m002.png" alt="原书行内记号" width="40" height="43" style="width:0.480em;height:auto;vertical-align:-0.029em"> 增大时，<img class="inline-scan" src="../notation/p0494/m001.png" alt="原书行内记号" width="94" height="76" style="width:1.128em;height:auto;vertical-align:-0.245em"> 趋于零；于是，对于任何满足 <a class="formula-context" data-focus="0.45586,0.64102,0.60953,0.76223" href="../../scans/p0494/b001.png" aria-label="在原书图中定位此式">见原式</a> 的点 <img class="inline-scan" src="../notation/p0494/expr-a80d6fb97e83ae.png" alt="原书行内公式" width="43" height="41" style="width:0.516em;height:auto;vertical-align:0.020em">，<img class="inline-scan" src="../notation/p0494/expr-03e4ed04843ffb.png" alt="原书行内公式" width="95" height="77" style="width:1.140em;height:auto;vertical-align:-0.220em"> 中泰勒级数在 <img class="inline-scan" src="../notation/p0494/expr-e2b42f0275debc.png" alt="原书行内公式" width="318" height="80" style="width:3.816em;height:auto;vertical-align:-0.208em"> 关于 <img class="inline-scan" src="../notation/p0494/expr-00c840961b146b.png" alt="原书行内公式" width="41" height="65" style="width:0.492em;height:auto;vertical-align:-0.004em"> 的幂展开的余项将趋于零，只要 <img class="inline-scan" src="../notation/p0494/expr-873490aaf1b98e.png" alt="原书行内公式" width="395" height="83" style="width:4.740em;height:auto;vertical-align:-0.245em"> 对所有足够大的 <img class="inline-scan" src="../notation/p0494/expr-4735c66b17e1d2.png" alt="原书行内公式" width="55" height="54" style="width:0.660em;height:auto;vertical-align:-0.197em">，例如 <img class="inline-scan" src="../notation/p0494/expr-e7c314cccad994.png" alt="原书行内公式" width="232" height="69" style="width:2.784em;height:auto;vertical-align:-0.137em"> 成立，其中 <img class="inline-scan" src="../notation/p0494/expr-30c6f79c2c4b7f.png" alt="原书行内公式" width="83" height="73" style="width:0.996em;height:auto;vertical-align:-0.197em"> 为某个整数；而当 <img class="inline-scan" src="../notation/p0494/expr-1073913c5bb4c0.png" alt="原书行内公式" width="130" height="73" style="width:1.560em;height:auto;vertical-align:-0.197em"> N 时，符号 <img class="inline-scan" src="../notation/p0494/expr-0711cdc6c7f388.png" alt="原书行内公式" width="300" height="82" style="width:3.600em;height:auto;vertical-align:-0.233em"> 可以是任意的。要证明这一点，我们只需将我们证明中的函数 <img class="inline-scan" src="../notation/p0494/m003.png" alt="原书行内记号" width="58" height="80" style="width:0.696em;height:auto;vertical-align:-0.209em"> 替换为

[![原书图文，第 469 页](../../scans/p0494/b002.png)](../../scans/p0494/b002.png)

其中 M 是一个正常数。于是，当 ν > N 时，有 g<sup>(ν)</sup>(x) = f<sup>(ν)</sup>(x) ≥ 0；当 ν ≤ N 时，有 g<sup>(ν)</sup>(x) ≥ f<sup>(ν)</sup>(x) + M。因此只要把 M 选得足够大，对于一切 ν 都有 g<sup>(ν)</sup>(x) ≥ 0。这证明 g(x) 可以展开为 x 的幂级数。函数 f 与 g 只相差一个多项式，所以同一结论也适用于它。

二项式级数的定理 <img class="inline-scan" src="../../scans/p0494/i005.png" alt="原书行内记号" width="278" height="83" style="width:3.336em;height:auto;vertical-align:-0.276em"> 是这一结果的直接推论：我们稍作符号改动，考虑

[![原书图文，第 469 页](../../scans/p0494/b003.png)](../../scans/p0494/b003.png)

首先，用 <img class="inline-scan" src="../notation/p0494/expr-b95158cfbc1901.png" alt="原书行内公式" width="561" height="85" style="width:6.732em;height:auto;vertical-align:-0.244em"> 替换 <img class="inline-scan" src="../notation/p0494/expr-13f4bd301e1fd8.png" alt="原书行内公式" width="308" height="79" style="width:3.696em;height:auto;vertical-align:-0.208em">，此时 <img class="inline-scan" src="../notation/p0494/m007.png" alt="原书行内记号" width="49" height="87" style="width:0.588em;height:auto;vertical-align:-0.244em"> 的导数由下式给出：

[![原书图文，第 469 页](../../scans/p0494/b004.png)](../../scans/p0494/b004.png)

由于二项式系数

[![原书图文，第 469 页](../../scans/p0494/b005.png)](../../scans/p0494/b005.png)

只要 <img class="inline-scan" src="../notation/p0494/m008.png" alt="原书行内记号" width="204" height="40" style="width:2.448em;height:auto;vertical-align:-0.029em"> 为负，符号便交替出现；此时我们看到，函数 <img class="inline-scan" src="../notation/p0494/m009.png" alt="原书行内记号" width="142" height="85" style="width:1.704em;height:auto;vertical-align:-0.257em"> 或 <img class="inline-scan" src="../notation/p0494/m010.png" alt="原书行内记号" width="215" height="85" style="width:2.580em;height:auto;vertical-align:-0.257em"> 属于从某个阶起导数非负的函数类，当我们限制 <img class="inline-scan" src="../../scans/p0494/i008.png" alt="原书行内记号" width="41" height="38" style="width:0.492em;height:auto;vertical-align:0.024em"> 取值时。

[![原书图文，第 469 页](../../scans/p0494/b006.png)](../../scans/p0494/b006.png)

<img class="inline-scan" src="../notation/p0494/m011.png" alt="原书行内记号" width="229" height="70" style="width:2.748em;height:auto;vertical-align:-0.088em"> 因此，对于 <img class="inline-scan" src="../notation/p0494/m012.png" alt="原书行内记号" width="854" height="76" style="width:10.248em;height:auto;vertical-align:-0.160em"> 和 <img class="inline-scan" src="../notation/p0494/m013.png" alt="原书行内记号" width="509" height="80" style="width:6.108em;height:auto;vertical-align:-0.196em">，一般定理证明了如下：

[![原书图文，第 469 页](../../scans/p0494/b007.png)](../../scans/p0494/b007.png)

如果此处我们将 <img class="inline-scan" src="../notation/p0494/m014.png" alt="原书行内记号" width="41" height="40" style="width:0.492em;height:auto;vertical-align:0.007em"> 记作 <img class="inline-scan" src="../notation/p0494/m015.png" alt="原书行内记号" width="133" height="76" style="width:1.596em;height:auto;vertical-align:-0.173em">，我们就得到任意指数 <img class="inline-scan" src="../notation/p0494/expr-6857826c3b4e3a.png" alt="原书行内公式" width="43" height="40" style="width:0.516em;height:auto;vertical-align:0.020em"> 和满足 <a class="formula-context" data-focus="0.50973,0.84851,0.69170,0.98857" href="../../scans/p0494/b007.png" aria-label="在原书图中定位此式">见原式</a> 的任意 <img class="inline-scan" src="../notation/p0494/expr-4bb5b3997814ba.png" alt="原书行内公式" width="43" height="40" style="width:0.516em;height:auto;vertical-align:0.032em"> 的二项式展开式。

<a id="page-495"></a>

## 第 470 页

[原始扫描页](../../scans/p0495.png)

### 附录二 插值法 {#chapter-05-s12}

[![附录二 插值法](../../scans/p0495/b001.png)](../../scans/p0495/b001.png)

### A.II.1 插值问题与唯一性 {#chapter-05-s13}

[![A.II.1 插值问题与唯一性](../../scans/p0495/b002.png)](../../scans/p0495/b002.png)

泰勒多项式 <img class="inline-scan" src="../../scans/p0495/i001.png" alt="原书行内记号" width="182" height="80" style="width:2.162em;height:auto;vertical-align:-0.190em"> 以如下方式逼近函数 <img class="inline-scan" src="../notation/p0495/m001.png" alt="原书行内记号" width="153" height="81" style="width:1.818em;height:auto;vertical-align:-0.231em">：函数 <img class="inline-scan" src="../notation/p0495/m002.png" alt="原书行内记号" width="152" height="81" style="width:1.806em;height:auto;vertical-align:-0.207em"> 与 <img class="inline-scan" src="../notation/p0495/m003.png" alt="原书行内记号" width="186" height="82" style="width:2.210em;height:auto;vertical-align:-0.219em"> 的图像具有 <img class="inline-scan" src="../../scans/p0495/i004.png" alt="原书行内记号" width="41" height="42" style="width:0.487em;height:auto;vertical-align:-0.036em"> 阶接触。

[![原书图文，第 470 页](../../scans/p0495/b003.png)](../../scans/p0495/b003.png)

在点 <img class="inline-scan" src="../notation/p0495/expr-81076e6763202f.png" alt="原书行内公式" width="63" height="56" style="width:0.749em;height:auto;vertical-align:-0.136em"> 处，或者使得 <img class="inline-scan" src="../notation/p0495/expr-04a65f35a62747.png" alt="原书行内公式" width="152" height="81" style="width:1.806em;height:auto;vertical-align:-0.219em"> 与 <img class="inline-scan" src="../notation/p0495/expr-f32b3b444155ac.png" alt="原书行内公式" width="185" height="82" style="width:2.198em;height:auto;vertical-align:-0.231em"> 在 <img class="inline-scan" src="../notation/p0495/expr-8cf537c30213c1.png" alt="原书行内公式" width="202" height="72" style="width:2.400em;height:auto;vertical-align:-0.147em"> 个“无限接近”<img class="inline-scan" src="../../scans/p0495/i005.png" alt="原书行内记号" width="59" height="41" style="width:0.701em;height:auto;vertical-align:0.000em"> 的点处重合。我们或许可以“解决”该点，其

[![原书图文，第 470 页](../../scans/p0495/b004.png)](../../scans/p0495/b004.png)

将横坐标 <img class="inline-scan" src="../notation/p0495/expr-a6ebd5ab1f44ef.png" alt="原书行内公式" width="44" height="44" style="width:0.523em;height:auto;vertical-align:0.019em"> 映射到横坐标为 <img class="inline-scan" src="../notation/p0495/expr-bd28246b1e5f04.png" alt="原书行内公式" width="337" height="92" style="width:4.004em;height:auto;vertical-align:-0.207em">、<img class="inline-scan" src="../notation/p0495/expr-1d1adfe592dc11.png" alt="原书行内公式" width="79" height="61" style="width:0.939em;height:auto;vertical-align:-0.219em"> 的 <img class="inline-scan" src="../notation/p0495/expr-4850bf91867700.png" alt="原书行内公式" width="203" height="70" style="width:2.412em;height:auto;vertical-align:-0.076em"> 个互异点，并寻求一个次数为 <img class="inline-scan" src="../notation/p0495/m004.png" alt="原书行内记号" width="42" height="44" style="width:0.499em;height:auto;vertical-align:-0.040em"> 的多项式 <img class="inline-scan" src="../../scans/p0495/i007.png" alt="原书行内记号" width="142" height="84" style="width:1.687em;height:auto;vertical-align:-0.238em"> 来逼近 <img class="inline-scan" src="../../scans/p0495/i006.png" alt="原书行内记号" width="151" height="79" style="width:1.794em;height:auto;vertical-align:-0.190em">，使其在这些点处与 <img class="inline-scan" src="../../scans/p0495/i009.png" alt="原书行内记号" width="150" height="79" style="width:1.782em;height:auto;vertical-align:-0.178em"> 重合。事实上，该多项式由一个线性方程组唯一确定。通过一个过渡到

[![原书图文，第 470 页](../../scans/p0495/b005.png)](../../scans/p0495/b005.png)

对于所有的 <img class="inline-scan" src="../notation/p0495/m006.png" alt="原书行内记号" width="27" height="60" style="width:0.321em;height:auto;vertical-align:0.019em">，极限 <img class="inline-scan" src="../notation/p0495/m005.png" alt="原书行内记号" width="234" height="72" style="width:2.780em;height:auto;vertical-align:-0.314em"> 使我们重新得到泰勒多项式。然而，“插值”，即通过在与 <img class="inline-scan" src="../../scans/p0495/i010.png" alt="原书行内记号" width="151" height="79" style="width:1.794em;height:auto;vertical-align:-0.178em"> 不同的点处重合的多项式进行逼近，在许多应用中具有重要意义。以下讨论将简要阐述插值理论。

我们考虑如下问题：确定一个多项式

[![原书图文，第 470 页](../../scans/p0495/b006.png)](../../scans/p0495/b006.png)

<img class="inline-scan" src="../notation/p0495/expr-e0dea4538fc6d4.png" alt="原书行内公式" width="144" height="87" style="width:1.711em;height:auto;vertical-align:-0.231em"> 次 <img class="inline-scan" src="../notation/p0495/expr-77675b6209eab8.png" alt="原书行内公式" width="115" height="65" style="width:1.366em;height:auto;vertical-align:-0.005em"> 的，使得它在 <img class="inline-scan" src="../notation/p0495/expr-51cd41414f6db2.png" alt="原书行内公式" width="202" height="71" style="width:2.400em;height:auto;vertical-align:-0.124em"> 给定的互异点 <a class="formula-context" data-focus="0.00868,0.30627,0.20654,0.60333" href="../../scans/p0495/b006.png" aria-label="在原书图中定位此式">见原式</a> 上取 <a class="formula-context" data-focus="0.27025,0.30627,0.35075,0.60333" href="../../scans/p0495/b006.png" aria-label="在原书图中定位此式">见原式</a> 给定的 <a class="formula-context" data-focus="0.44556,0.30627,0.60935,0.60333" href="../../scans/p0495/b006.png" aria-label="在原书图中定位此式">见原式</a> ... <a class="formula-context" data-focus="0.67408,0.30627,0.72283,0.60333" href="../../scans/p0495/b006.png" aria-label="在原书图中定位此式">见原式</a> 值，即，如果 <img class="inline-scan" src="../../scans/p0495/i011.png" alt="原书行内记号" width="380" height="79" style="width:4.515em;height:auto;vertical-align:-0.166em"> 是 <img class="inline-scan" src="../notation/p0495/m007.png" alt="原书行内记号" width="258" height="81" style="width:3.065em;height:auto;vertical-align:-0.207em"> 由一个给定的（可能较不初等的）函数 <img class="inline-scan" src="../../scans/p0495/i013.png" alt="原书行内记号" width="150" height="79" style="width:1.782em;height:auto;vertical-align:-0.178em"> 在点 <img class="inline-scan" src="../../scans/p0495/i014.png" alt="原书行内记号" width="88" height="59" style="width:1.046em;height:auto;vertical-align:-0.202em"> 处取的值，那么多项式 <img class="inline-scan" src="../../scans/p0495/i015.png" alt="原书行内记号" width="140" height="84" style="width:1.663em;height:auto;vertical-align:-0.226em"> 将被称为 <img class="inline-scan" src="../../scans/p0495/i016.png" alt="原书行内记号" width="114" height="62" style="width:1.354em;height:auto;vertical-align:-0.024em"> 次的 <img class="inline-scan" src="../notation/p0495/m008.png" alt="原书行内记号" width="458" height="80" style="width:5.442em;height:auto;vertical-align:-0.183em"> 对于点 <img class="inline-scan" src="../notation/p0495/m009.png" alt="原书行内记号" width="206" height="60" style="width:2.448em;height:auto;vertical-align:-0.195em"> ... 的插值多项式。,<img class="inline-scan" src="../notation/p0495/m010.png" alt="原书行内记号" width="98" height="60" style="width:1.164em;height:auto;vertical-align:-0.207em">至多存在这样一个多项式，<img class="inline-scan" src="../../scans/p0495/i019.png" alt="原书行内记号" width="114" height="63" style="width:1.354em;height:auto;vertical-align:-0.036em">次数，因为若有两个不同的这样的多项式<img class="inline-scan" src="../notation/p0495/m011.png" alt="原书行内记号" width="143" height="87" style="width:1.699em;height:auto;vertical-align:-0.265em">且<img class="inline-scan" src="../notation/p0495/m012.png" alt="原书行内记号" width="165" height="83" style="width:1.960em;height:auto;vertical-align:-0.253em">那么它们的差

[![原书图文，第 470 页](../../scans/p0495/b007.png)](../../scans/p0495/b007.png)

D(x) = ϕ(x) − ψ(x) 将是一个 m 次多项式，其中 0 ≤ m ≤ n，却有 n + 1 个不同的根，这与初等代数¹相矛盾。插值多项式的唯一性还可以用另一种方法证明，这种方法基于

[![原书图文，第 470 页](../../scans/p0495/b008.png)](../../scans/p0495/b008.png)

罗尔定理的推广。如果函数 F(x) 在某个区间内有直到 n 阶的连续导数，且它至少在 n + 1

[![原书图文，第 470 页](../../scans/p0495/b009.png)](../../scans/p0495/b009.png)

<img class="inline-scan" src="../../scans/p0495/i023.png" alt="原书行内记号" width="21" height="30" style="width:0.300em;height:auto;vertical-align:0.300em"> 因为我们将有

[![原书图文，第 470 页](../../scans/p0495/b010.png)](../../scans/p0495/b010.png)

既然 <img class="inline-scan" src="../notation/p0495/m016.png" alt="原书行内记号" width="80" height="48" style="width:1.143em;height:auto;vertical-align:-0.133em">……、<img class="inline-scan" src="../notation/p0495/m017.png" alt="原书行内记号" width="77" height="50" style="width:1.100em;height:auto;vertical-align:-0.162em"> 是 <img class="inline-scan" src="../notation/p0495/m018.png" alt="原书行内记号" width="158" height="65" style="width:2.257em;height:auto;vertical-align:-0.148em"> 的零点，然而由于 <img class="inline-scan" src="../notation/p0495/m019.png" alt="原书行内记号" width="322" height="67" style="width:4.600em;height:auto;vertical-align:-0.162em">，与 <img class="inline-scan" src="../notation/p0495/m020.png" alt="原书行内记号" width="185" height="48" style="width:2.643em;height:auto;vertical-align:-0.148em"> 的互异性相矛盾……，<img class="inline-scan" src="../notation/p0495/m021.png" alt="原书行内记号" width="94" height="51" style="width:1.343em;height:auto;vertical-align:-0.190em">。

<a id="page-496"></a>

## 第 471 页

[原始扫描页](../../scans/p0496.png)

互异点 <img class="inline-scan" src="../notation/p0496/m001.png" alt="原书行内记号" width="338" height="61" style="width:4.139em;height:auto;vertical-align:-0.200em">、<img class="inline-scan" src="../notation/p0496/m002.png" alt="原书行内记号" width="185" height="81" style="width:2.265em;height:auto;vertical-align:-0.212em"> 的区间，则存在 <img class="inline-scan" src="../notation/p0496/m003.png" alt="原书行内记号" width="45" height="45" style="width:0.551em;height:auto;vertical-align:-0.028em"> 点 <img class="inline-scan" src="../notation/p0496/m004.png" alt="原书行内记号" width="126" height="74" style="width:1.543em;height:auto;vertical-align:-0.139em"> 区间的内部，使得 <img class="inline-scan" src="../notation/p0496/m006.png" alt="原书行内记号" width="420" height="84" style="width:5.143em;height:auto;vertical-align:-0.250em">。证明。一般定理可从特殊情形 <img class="inline-scan" src="../../scans/p0496/i006.png" alt="原书行内记号" width="202" height="60" style="width:2.424em;height:auto;vertical-align:0.012em"> 容易得出，该情形即于 [第 175 页](chapter-02.md#page-200)。 中证明的罗尔定理。设数 <img class="inline-scan" src="../notation/p0496/m007.png" alt="原书行内记号" width="341" height="61" style="width:4.092em;height:auto;vertical-align:-0.184em">、<img class="inline-scan" src="../notation/p0496/m008.png" alt="原书行内记号" width="79" height="60" style="width:0.948em;height:auto;vertical-align:-0.184em"> 按递增顺序排列。因此，由中值定理（或罗尔定理）可知，一阶导数 <img class="inline-scan" src="../../scans/p0496/i009.png" alt="原书行内记号" width="173" height="84" style="width:2.076em;height:auto;vertical-align:-0.228em"> 必为零。

[![原书图文，第 471 页](../../scans/p0496/b001.png)](../../scans/p0496/b001.png)

在每个 <img class="inline-scan" src="../notation/p0496/m009.png" alt="原书行内记号" width="62" height="55" style="width:0.744em;height:auto;vertical-align:-0.160em"> 个子区间中至少一次 <img class="inline-scan" src="../notation/p0496/m010.png" alt="原书行内记号" width="326" height="85" style="width:3.912em;height:auto;vertical-align:-0.244em">。同样的考虑适用于 <img class="inline-scan" src="../../scans/p0496/i010.png" alt="原书行内记号" width="193" height="81" style="width:2.316em;height:auto;vertical-align:-0.192em"> 及其零点之间的区间，从而……

[![原书图文，第 471 页](../../scans/p0496/b002.png)](../../scans/p0496/b002.png)

可知 <img class="inline-scan" src="../notation/p0496/m011.png" alt="原书行内记号" width="183" height="83" style="width:2.192em;height:auto;vertical-align:-0.184em"> 在 <img class="inline-scan" src="../notation/p0496/m012.png" alt="原书行内记号" width="201" height="63" style="width:2.407em;height:auto;vertical-align:-0.004em"> 个点上为零；通过反复应用这一论证，命题得证。

我们现在将此定理应用于差

[![原书图文，第 471 页](../../scans/p0496/b003.png)](../../scans/p0496/b003.png)

由假设，该式在 <img class="inline-scan" src="../notation/p0496/expr-815fe77cc87c53.png" alt="原书行内公式" width="201" height="71" style="width:2.412em;height:auto;vertical-align:-0.113em"> 个点处为零。我们得到一个点<img class="inline-scan" src="../notation/p0496/expr-359321b691b604.png" alt="原书行内公式" width="38" height="73" style="width:0.456em;height:auto;vertical-align:-0.125em">在该处，<img class="inline-scan" src="../notation/p0496/m013.png" alt="原书行内记号" width="116" height="63" style="width:1.392em;height:auto;vertical-align:-0.017em">导数为零；<img class="inline-scan" src="../notation/p0496/m014.png" alt="原书行内记号" width="429" height="83" style="width:5.148em;height:auto;vertical-align:-0.233em">然而，这是 <img class="inline-scan" src="../notation/p0496/m015.png" alt="原书行内记号" width="190" height="81" style="width:2.280em;height:auto;vertical-align:-0.185em">，因此 <img class="inline-scan" src="../notation/p0496/m016.png" alt="原书行内记号" width="237" height="82" style="width:2.844em;height:auto;vertical-align:-0.197em">，且差是一个次数不超过 <img class="inline-scan" src="../notation/p0496/expr-db2be210770419.png" alt="原书行内公式" width="232" height="75" style="width:2.962em;height:auto;vertical-align:-0.146em"> 的多项式，它在 <img class="inline-scan" src="../notation/p0496/expr-607a330d4b1a15.png" alt="原书行内公式" width="200" height="70" style="width:2.553em;height:auto;vertical-align:-0.107em"> 个点处为零。再次应用罗尔定理，我们得到 <img class="inline-scan" src="../notation/p0496/m017.png" alt="原书行内记号" width="257" height="80" style="width:3.084em;height:auto;vertical-align:-0.209em"> 等等，或者 <img class="inline-scan" src="../notation/p0496/m018.png" alt="原书行内记号" width="160" height="83" style="width:1.920em;height:auto;vertical-align:-0.245em"> 恒等于 <img class="inline-scan" src="../notation/p0496/m019.png" alt="原书行内记号" width="44" height="64" style="width:0.528em;height:auto;vertical-align:-0.053em">，正如我们所断言。

这些考虑可以推广到以下情形：<img class="inline-scan" src="../notation/p0496/m020.png" alt="原书行内记号" width="69" height="62" style="width:0.828em;height:auto;vertical-align:-0.221em"> 不全互异，且或许 <img class="inline-scan" src="../../scans/p0496/i012.png" alt="原书行内记号" width="33" height="42" style="width:0.396em;height:auto;vertical-align:-0.012em"> 属于值 <img class="inline-scan" src="../../scans/p0496/i013.png" alt="原书行内记号" width="69" height="60" style="width:0.828em;height:auto;vertical-align:-0.228em">。

[![原书图文，第 471 页](../../scans/p0496/b004.png)](../../scans/p0496/b004.png)

一致；即，<a class="formula-context" data-focus="0.21928,0.00000,0.35166,1.00000" href="../../scans/p0496/b004.png" aria-label="在原书图中定位此式">见原式</a>……<img class="inline-scan" src="../notation/p0496/expr-34b064875d1670.png" alt="原书行内公式" width="254" height="60" style="width:3.048em;height:auto;vertical-align:-0.209em">。在插值问题中，我们将要求 <img class="inline-scan" src="../../scans/p0496/i014.png" alt="原书行内记号" width="141" height="84" style="width:1.692em;height:auto;vertical-align:-0.264em"> 及其导数 <img class="inline-scan" src="../notation/p0496/m021.png" alt="原书行内记号" width="189" height="86" style="width:2.268em;height:auto;vertical-align:-0.280em">……、<img class="inline-scan" src="../notation/p0496/m022.png" alt="原书行内记号" width="283" height="86" style="width:3.396em;height:auto;vertical-align:-0.280em"> 对于 <img class="inline-scan" src="../notation/p0496/m023.png" alt="原书行内记号" width="258" height="61" style="width:3.096em;height:auto;vertical-align:-0.209em"> 取预定的值，并且相应地对于

[![原书图文，第 471 页](../../scans/p0496/b005.png)](../../scans/p0496/b005.png)

其余点 <img class="inline-scan" src="../notation/p0496/m024.png" alt="原书行内记号" width="89" height="60" style="width:1.068em;height:auto;vertical-align:-0.197em"> 多项式 <img class="inline-scan" src="../notation/p0496/m025.png" alt="原书行内记号" width="158" height="80" style="width:1.896em;height:auto;vertical-align:-0.209em"> 此时具有形式 <a class="formula-context" data-focus="0.00810,0.31991,0.24826,0.63604" href="../../scans/p0496/b005.png" aria-label="在原书图中定位此式">见原式</a> ) <img class="inline-scan" src="../notation/p0496/expr-d2cb863a540806.png" alt="原书行内公式" width="60" height="16" style="width:0.735em;height:auto;vertical-align:0.240em">'。罗尔的一般定理与唯一性定理，以及它们的证明，在此情形下依然成立。

### A.II.2 解的构造与牛顿插值公式 {#chapter-05-s14}

我们现在来构造一个 <img class="inline-scan" src="../notation/p0496/m026.png" alt="原书行内记号" width="144" height="85" style="width:1.728em;height:auto;vertical-align:-0.257em"> 次 <img class="inline-scan" src="../notation/p0496/m027.png" alt="原书行内记号" width="116" height="65" style="width:1.392em;height:auto;vertical-align:-0.041em"> 次插值多项式，使得 <img class="inline-scan" src="../notation/p0496/m028.png" alt="原书行内记号" width="373" height="90" style="width:4.476em;height:auto;vertical-align:-0.221em">……，<img class="inline-scan" src="../notation/p0496/m029.png" alt="原书行内记号" width="390" height="90" style="width:4.680em;height:auto;vertical-align:-0.245em">。为了逐步构造它，我们首先从常数 <img class="inline-scan" src="../../scans/p0496/i025.png" alt="原书行内记号" width="70" height="78" style="width:0.840em;height:auto;vertical-align:-0.204em"> 开始，它是一个 <img class="inline-scan" src="../notation/p0496/m030.png" alt="原书行内记号" width="171" height="86" style="width:2.052em;height:auto;vertical-align:-0.209em"> 次 <img class="inline-scan" src="../notation/p0496/m031.png" alt="原书行内记号" width="114" height="63" style="width:1.368em;height:auto;vertical-align:-0.017em"> 阶多项式，对于所有的 <img class="inline-scan" src="../../scans/p0496/i027.png" alt="原书行内记号" width="43" height="38" style="width:0.516em;height:auto;vertical-align:0.036em">，并且特别地对于 <img class="inline-scan" src="../../scans/p0496/i028.png" alt="原书行内记号" width="242" height="58" style="width:2.904em;height:auto;vertical-align:-0.144em">，取其值为 <img class="inline-scan" src="../../scans/p0496/i029.png" alt="原书行内记号" width="286" height="78" style="width:3.432em;height:auto;vertical-align:-0.168em">。在此基础上，我们增加一个一次多项式。

[![原书图文，第 471 页](../../scans/p0496/b006.png)](../../scans/p0496/b006.png)

阶，在 <img class="inline-scan" src="../notation/p0496/expr-81173b05748994.png" alt="原书行内公式" width="236" height="60" style="width:2.832em;height:auto;vertical-align:-0.184em"> 处为零，因此具有 <img class="inline-scan" src="../notation/p0496/expr-3a2ff248b8de61.png" alt="原书行内公式" width="406" height="82" style="width:4.872em;height:auto;vertical-align:-0.196em"> 的形式，然后我们确定 <img class="inline-scan" src="../../scans/p0496/i030.png" alt="原书行内记号" width="83" height="77" style="width:0.996em;height:auto;vertical-align:-0.168em">，使得该和在 <img class="inline-scan" src="../../scans/p0496/i031.png" alt="原书行内记号" width="257" height="58" style="width:3.084em;height:auto;vertical-align:-0.180em"> 处具有正确的值 <img class="inline-scan" src="../notation/p0496/m032.png" alt="原书行内记号" width="92" height="80" style="width:1.104em;height:auto;vertical-align:-0.172em">。所得的一阶多项式，我们将其命名为 <img class="inline-scan" src="../../scans/p0496/i033.png" alt="原书行内记号" width="190" height="85" style="width:2.280em;height:auto;vertical-align:-0.216em">。现在我们在 <img class="inline-scan" src="../../scans/p0496/i034.png" alt="原书行内记号" width="170" height="83" style="width:2.040em;height:auto;vertical-align:-0.192em"> 上增加一个二次多项式，该多项式在

[![原书图文，第 471 页](../../scans/p0496/b007.png)](../../scans/p0496/b007.png)

<img class="inline-scan" src="../notation/p0496/m033.png" alt="原书行内记号" width="238" height="61" style="width:2.856em;height:auto;vertical-align:-0.161em"> 与 <img class="inline-scan" src="../notation/p0496/m034.png" alt="原书行内记号" width="258" height="61" style="width:3.096em;height:auto;vertical-align:-0.161em">，因此其形式为 <img class="inline-scan" src="../notation/p0496/m035.png" alt="原书行内记号" width="693" height="82" style="width:8.316em;height:auto;vertical-align:-0.197em">，其

<a id="page-497"></a>

## 第 472 页

[原始扫描页](../../scans/p0497.png)

因此，加法不会改变在这两点处的行为；此时因子 <img class="inline-scan" src="../notation/p0497/m001.png" alt="原书行内记号" width="87" height="77" style="width:1.065em;height:auto;vertical-align:-0.201em"> 被确定，使得所得的二次多项式 <img class="inline-scan" src="../notation/p0497/m002.png" alt="原书行内记号" width="192" height="86" style="width:2.351em;height:auto;vertical-align:-0.225em"> 也取到指定的值，在此 <img class="inline-scan" src="../notation/p0497/m003.png" alt="原书行内记号" width="247" height="81" style="width:3.024em;height:auto;vertical-align:-0.225em"> 中于 <img class="inline-scan" src="../notation/p0497/m004.png" alt="原书行内记号" width="255" height="60" style="width:3.122em;height:auto;vertical-align:-0.213em">。

[![原书图文，第 472 页](../../scans/p0497/b001.png)](../../scans/p0497/b001.png)

这一过程一直持续到达到 <img class="inline-scan" src="../../scans/p0497/i011.png" alt="原书行内记号" width="84" height="63" style="width:1.029em;height:auto;vertical-align:-0.037em"> 个点，从而得到多项式

[![原书图文，第 472 页](../../scans/p0497/b002.png)](../../scans/p0497/b002.png)

我们求得 <img class="inline-scan" src="../../scans/p0497/i012.png" alt="原书行内记号" width="84" height="77" style="width:1.029em;height:auto;vertical-align:-0.220em"> 系数、用于 <img class="inline-scan" src="../notation/p0497/m005.png" alt="原书行内记号" width="48" height="86" style="width:0.588em;height:auto;vertical-align:-0.262em"> 表达式的方法，通过将 <img class="inline-scan" src="../notation/p0497/expr-6d250d6ea17bc3.png" alt="原书行内公式" width="545" height="60" style="width:6.673em;height:auto;vertical-align:-0.200em">、<img class="inline-scan" src="../notation/p0497/expr-4d182bc9e138f1.png" alt="原书行内公式" width="245" height="61" style="width:3.000em;height:auto;vertical-align:-0.224em"> 依次代入而得以阐明，从而得到由 <img class="inline-scan" src="../notation/p0497/expr-caa1df6be5fdce.png" alt="原书行内公式" width="200" height="71" style="width:2.449em;height:auto;vertical-align:-0.114em"> 个方程组成的方程组。

[![原书图文，第 472 页](../../scans/p0497/b003.png)](../../scans/p0497/b003.png)

显然，我们可以依次确定系数 <img class="inline-scan" src="../notation/p0497/m006.png" alt="原书行内记号" width="247" height="80" style="width:3.024em;height:auto;vertical-align:-0.213em"> ... , <img class="inline-scan" src="../notation/p0497/m007.png" alt="原书行内记号" width="96" height="79" style="width:1.176em;height:auto;vertical-align:-0.213em">，以满足这些方程，从而得到插值

[![原书图文，第 472 页](../../scans/p0497/b004.png)](../../scans/p0497/b004.png)

可以构造多项式。

当数值 <img class="inline-scan" src="../notation/p0497/m008.png" alt="原书行内记号" width="67" height="61" style="width:0.820em;height:auto;vertical-align:-0.262em"> 等距时，<img class="inline-scan" src="../notation/p0497/m009.png" alt="原书行内记号" width="493" height="94" style="width:6.037em;height:auto;vertical-align:-0.250em"> 结果可写成更简洁的形式。此时，关于 <img class="inline-scan" src="../../scans/p0497/i014.png" alt="原书行内记号" width="77" height="70" style="width:0.943em;height:auto;vertical-align:-0.184em"> 的方程变为

[![原书图文，第 472 页](../../scans/p0497/b005.png)](../../scans/p0497/b005.png)

解可轻易表示为 <img class="inline-scan" src="../../scans/p0497/i015.png" alt="原书行内记号" width="65" height="80" style="width:0.796em;height:auto;vertical-align:-0.220em"> 的逐次差。给定任意项序列（有限或无限）<img class="inline-scan" src="../notation/p0497/m010.png" alt="原书行内记号" width="274" height="84" style="width:3.355em;height:auto;vertical-align:-0.287em"> ...，我们称这些表达式为

[![原书图文，第 472 页](../../scans/p0497/b006.png)](../../scans/p0497/b006.png)

序列 <img class="inline-scan" src="../../scans/p0497/i017.png" alt="原书行内记号" width="89" height="80" style="width:1.090em;height:auto;vertical-align:-0.269em"> 的一阶差分。对序列 <img class="inline-scan" src="../notation/p0497/m011.png" alt="原书行内记号" width="107" height="83" style="width:1.310em;height:auto;vertical-align:-0.298em"> 再次应用差分运算，我们得到表达式

[![原书图文，第 472 页](../../scans/p0497/b007.png)](../../scans/p0497/b007.png)

<a id="page-498"></a>

## 第 473 页

[原始扫描页](../../scans/p0498.png)

[![原书图文，第 473 页](../../scans/p0498/b001.png)](../../scans/p0498/b001.png)

即，什么是 <img class="inline-scan" src="../notation/p0498/m001.png" alt="原书行内记号" width="91" height="82" style="width:1.162em;height:auto;vertical-align:-0.312em"> 的 <img class="inline-scan" src="../notation/p0498/m002.png" alt="原书行内记号" width="107" height="59" style="width:1.366em;height:auto;vertical-align:-0.031em"> 阶差。<img class="inline-scan" src="../notation/p0498/m003.png" alt="原书行内记号" width="139" height="82" style="width:1.774em;height:auto;vertical-align:-0.324em"> 阶差定义为

[![原书图文，第 473 页](../../scans/p0498/b002.png)](../../scans/p0498/b002.png)

递归地，<img class="inline-scan" src="../notation/p0498/m004.png" alt="原书行内记号" width="608" height="85" style="width:7.762em;height:auto;vertical-align:-0.323em">；当直接以 <img class="inline-scan" src="../notation/p0498/m005.png" alt="原书行内记号" width="72" height="83" style="width:0.919em;height:auto;vertical-align:-0.349em"> 表示时，由公式给出。

[![原书图文，第 473 页](../../scans/p0498/b003.png)](../../scans/p0498/b003.png)

这可由读者自行完成的简单归纳论证得出。采用这一术语，系数 <img class="inline-scan" src="../../scans/p0498/i002.png" alt="原书行内记号" width="79" height="73" style="width:1.009em;height:auto;vertical-align:-0.243em"> 可写成如下形式：

[![原书图文，第 473 页](../../scans/p0498/b004.png)](../../scans/p0498/b004.png)

正如可以通过归纳法验证的那样。<img class="inline-scan" src="../../scans/p0498/i003.png" alt="原书行内记号" width="22" height="37" style="width:0.281em;height:auto;vertical-align:0.294em">

[![原书图文，第 473 页](../../scans/p0498/b005.png)](../../scans/p0498/b005.png)

牛顿插值公式。代入 <img class="inline-scan" src="../notation/p0498/m006.png" alt="原书行内记号" width="471" height="78" style="width:6.211em;height:auto;vertical-align:-0.256em">，可得 <img class="inline-scan" src="../notation/p0498/m007.png" alt="原书行内记号" width="294" height="59" style="width:3.877em;height:auto;vertical-align:-0.243em"> <img class="inline-scan" src="../notation/p0498/expr-ba15404a4b66e2.png" alt="原书行内公式" width="289" height="72" style="width:4.954em;height:auto;vertical-align:-0.331em">。此时，表达式 <img class="inline-scan" src="../notation/p0498/expr-657e34f50cd2ff.png" alt="原书行内公式" width="537" height="78" style="width:9.206em;height:auto;vertical-align:-0.366em"> ... <img class="inline-scan" src="../notation/p0498/expr-cd8f275f8cf088.png" alt="原书行内公式" width="269" height="78" style="width:4.611em;height:auto;vertical-align:-0.383em"> 取形式 <img class="inline-scan" src="../notation/p0498/m008.png" alt="原书行内记号" width="271" height="72" style="width:3.460em;height:auto;vertical-align:-0.261em"> ... <img class="inline-scan" src="../notation/p0498/m009.png" alt="原书行内记号" width="378" height="77" style="width:4.826em;height:auto;vertical-align:-0.235em">。因此，对于多项式 <img class="inline-scan" src="../notation/p0498/m010.png" alt="原书行内记号" width="129" height="73" style="width:1.647em;height:auto;vertical-align:-0.222em">，我们得到由 <img class="inline-scan" src="../notation/p0498/m011.png" alt="原书行内记号" width="316" height="73" style="width:4.309em;height:auto;vertical-align:-0.251em"> 给出的牛顿插值公式 <img class="inline-scan" src="../notation/p0498/m012.png" alt="原书行内记号" width="317" height="87" style="width:4.323em;height:auto;vertical-align:-0.360em">。

[![原书图文，第 473 页](../../scans/p0498/b006.png)](../../scans/p0498/b006.png)

若 <img class="inline-scan" src="../notation/p0498/m013.png" alt="原书行内记号" width="273" height="83" style="width:3.485em;height:auto;vertical-align:-0.324em">……是函数 <img class="inline-scan" src="../../scans/p0498/i007.png" alt="原书行内记号" width="139" height="80" style="width:1.774em;height:auto;vertical-align:-0.268em"> 在点 <img class="inline-scan" src="../notation/p0498/m014.png" alt="原书行内记号" width="416" height="70" style="width:5.311em;height:auto;vertical-align:-0.350em"> 处的值，且该函数具有 <img class="inline-scan" src="../../scans/p0498/i009.png" alt="原书行内记号" width="380" height="79" style="width:4.851em;height:auto;vertical-align:-0.319em"> 连续至 <img class="inline-scan" src="../../scans/p0498/i010.png" alt="原书行内记号" width="106" height="56" style="width:1.353em;height:auto;vertical-align:0.013em"> 阶导数，则 <img class="inline-scan" src="../notation/p0498/m015.png" alt="原书行内记号" width="218" height="84" style="width:2.783em;height:auto;vertical-align:-0.285em"> 是

[![原书图文，第 473 页](../../scans/p0498/b007.png)](../../scans/p0498/b007.png)

<img class="inline-scan" src="../../scans/p0498/i012.png" alt="原书行内记号" width="21" height="29" style="width:0.286em;height:auto;vertical-align:0.232em">我们需要验证由 <img class="inline-scan" src="../../scans/p0498/i014.png" alt="原书行内记号" width="112" height="63" style="width:1.527em;height:auto;vertical-align:-0.150em"> 给出的值 <img class="inline-scan" src="../../scans/p0498/i013.png" alt="原书行内记号" width="76" height="69" style="width:1.036em;height:auto;vertical-align:-0.245em"> 满足方程 <img class="inline-scan" src="../../scans/p0498/i015.png" alt="原书行内记号" width="138" height="64" style="width:1.882em;height:auto;vertical-align:-0.136em">，即对于任意序列 <a class="formula-context" data-focus="0.29968,0.00000,0.34410,0.05058" href="../../scans/p0498/b008.png" aria-label="在原书图中定位此式">见原式</a> ... 12, ...，恒等式

[![原书图文，第 473 页](../../scans/p0498/b008.png)](../../scans/p0498/b008.png)

满足。假设对于某个<img class="inline-scan" src="../notation/p0498/m016.png" alt="原书行内记号" width="59" height="64" style="width:0.805em;height:auto;vertical-align:-0.169em">我们必须证明，这是该情形下的恒等式<a class="formula-context" data-focus="0.40136,0.73466,0.47753,0.78813" href="../../scans/p0498/b008.png" aria-label="在原书图中定位此式">见原式</a>2 如同……一样[第 457 页](chapter-05.md#page-482)我们在此定义一般情形下的二项式系数（！）<img class="inline-scan" src="../notation/p0498/expr-08e56ea515ca59.png" alt="原书行内公式" width="35" height="63" style="width:0.477em;height:auto;vertical-align:-0.018em">并且位置整数<img class="inline-scan" src="../notation/p0498/expr-5002bbb9910646.png" alt="原书行内公式" width="40" height="53" style="width:0.545em;height:auto;vertical-align:0.050em">由（！）<a class="formula-context" data-focus="0.34023,0.90847,0.47192,0.96193" href="../../scans/p0498/b008.png" aria-label="在原书图中定位此式">见原式</a>...<img class="inline-scan" src="../notation/p0498/expr-2879f1deec2887.png" alt="原书行内公式" width="457" height="69" style="width:6.232em;height:auto;vertical-align:-0.100em">

<a id="page-499"></a>

## 第 474 页

[原始扫描页](../../scans/p0499.png)

对导数 <img class="inline-scan" src="../notation/p0499/m001.png" alt="原书行内记号" width="268" height="88" style="width:3.153em;height:auto;vertical-align:-0.275em"> 的近似，我们将在 [第 476 页](chapter-05.md#page-501) 中证明

[![原书图文，第 474 页](../../scans/p0499/b001.png)](../../scans/p0499/b001.png)

既然也

[![原书图文，第 474 页](../../scans/p0499/b002.png)](../../scans/p0499/b002.png)

我们看到，在此 <img class="inline-scan" src="../notation/p0499/m003.png" alt="原书行内记号" width="280" height="72" style="width:3.294em;height:auto;vertical-align:-0.169em"> 趋于泰勒 <img class="inline-scan" src="../notation/p0499/m004.png" alt="原书行内记号" width="554" height="82" style="width:6.518em;height:auto;vertical-align:-0.310em">，当 <img class="inline-scan" src="../notation/p0499/m005.png" alt="原书行内记号" width="39" height="59" style="width:0.459em;height:auto;vertical-align:-0.039em"> 趋于零时。

我们注意到，插值多项式的构造方式相同，前提是，或许，第一个<img class="inline-scan" src="../notation/p0499/m006.png" alt="原书行内记号" width="33" height="43" style="width:0.388em;height:auto;vertical-align:-0.039em">值<img class="inline-scan" src="../notation/p0499/m007.png" alt="原书行内记号" width="90" height="60" style="width:1.059em;height:auto;vertical-align:-0.239em">... ,<img class="inline-scan" src="../notation/p0499/m008.png" alt="原书行内记号" width="139" height="61" style="width:1.635em;height:auto;vertical-align:-0.251em">重合，且对应的值<img class="inline-scan" src="../notation/p0499/m009.png" alt="原书行内记号" width="213" height="84" style="width:2.506em;height:auto;vertical-align:-0.239em">...<img class="inline-scan" src="../notation/p0499/m010.png" alt="原书行内记号" width="219" height="93" style="width:2.576em;height:auto;vertical-align:-0.298em">预先给定<img class="inline-scan" src="../notation/p0499/expr-f473e2b80847df.png" alt="原书行内公式" width="437" height="87" style="width:5.141em;height:auto;vertical-align:-0.275em">... ,<a class="formula-context" data-focus="0.31199,0.00000,0.44152,0.06400" href="../../scans/p0499/b003.png" aria-label="在原书图中定位此式">见原式</a>与……的值重合

[![原书图文，第 474 页](../../scans/p0499/b003.png)](../../scans/p0499/b003.png)

对于给定的函数 j。对于 <img class="inline-scan" src="../notation/p0499/m011.png" alt="原书行内记号" width="143" height="86" style="width:1.682em;height:auto;vertical-align:-0.264em">，我们写出其形式，然后从方程中确定 <img class="inline-scan" src="../notation/p0499/m012.png" alt="原书行内记号" width="86" height="77" style="width:1.012em;height:auto;vertical-align:-0.216em">。

### A.II.3 余项的估计 {#chapter-05-s15}

对于上述讨论，这些数值 <img class="inline-scan" src="../notation/p0499/m013.png" alt="原书行内记号" width="194" height="81" style="width:2.282em;height:auto;vertical-align:-0.205em"> ... <img class="inline-scan" src="../notation/p0499/m014.png" alt="原书行内记号" width="105" height="80" style="width:1.235em;height:auto;vertical-align:-0.205em"> 最初是如何给出的并不重要。例如，如果这些值来自物理观测，那么构造插值多项式的问题仍可完全解决，从而在 <img class="inline-scan" src="../../scans/p0499/i007.png" alt="原书行内记号" width="142" height="83" style="width:1.671em;height:auto;vertical-align:-0.212em"> 中给出一个简单的光滑函数，该函数对所有 <img class="inline-scan" src="../../scans/p0499/i008.png" alt="原书行内记号" width="42" height="39" style="width:0.494em;height:auto;vertical-align:0.024em"> 均有定义，并在给定的点上取观测值，可用于“预测”其他 <img class="inline-scan" src="../../scans/p0499/i010.png" alt="原书行内记号" width="59" height="42" style="width:0.694em;height:auto;vertical-align:0.000em"> 上 <img class="inline-scan" src="../../scans/p0499/i009.png" alt="原书行内记号" width="152" height="85" style="width:1.788em;height:auto;vertical-align:-0.259em"> 的近似值。然而，如果 <img class="inline-scan" src="../../scans/p0499/i011.png" alt="原书行内记号" width="460" height="85" style="width:5.412em;height:auto;vertical-align:-0.247em">

[![原书图文，第 474 页](../../scans/p0499/b004.png)](../../scans/p0499/b004.png)

取给定的 <img class="inline-scan" src="../notation/p0499/expr-a595bffcca0000.png" alt="原书行内公式" width="201" height="70" style="width:2.365em;height:auto;vertical-align:-0.099em"> 个值 <img class="inline-scan" src="../notation/p0499/expr-287d02d0b2b5db.png" alt="原书行内公式" width="79" height="86" style="width:0.929em;height:auto;vertical-align:-0.264em"> 于给定的点 <img class="inline-scan" src="../notation/p0499/expr-ebd53590810a9e.png" alt="原书行内公式" width="77" height="61" style="width:0.906em;height:auto;vertical-align:-0.205em">，该定义对中间值 <img class="inline-scan" src="../../scans/p0499/i012.png" alt="原书行内记号" width="60" height="53" style="width:0.706em;height:auto;vertical-align:-0.153em"> 也适用，此时我们必须面对一个新的问题，即进行估计。

[![原书图文，第 474 页](../../scans/p0499/b005.png)](../../scans/p0499/b005.png)

差值 <img class="inline-scan" src="../notation/p0499/expr-e385097bb53f43.png" alt="原书行内公式" width="709" height="88" style="width:8.341em;height:auto;vertical-align:-0.286em"> 误差 <img class="inline-scan" src="../notation/p0499/expr-3e85656ea64d20.png" alt="原书行内公式" width="84" height="86" style="width:0.988em;height:auto;vertical-align:-0.286em"> 插值。我们最初只知道 <img class="inline-scan" src="../notation/p0499/m015.png" alt="原书行内记号" width="584" height="81" style="width:6.871em;height:auto;vertical-align:-0.216em"> ... <img class="inline-scan" src="../notation/p0499/m016.png" alt="原书行内记号" width="377" height="84" style="width:4.435em;height:auto;vertical-align:-0.227em">。为了能够说得更具体，我们必须对行为做出进一步的假设。

<a id="page-500"></a>

## 第 475 页

[原始扫描页](../../scans/p0500.png)

影响余项 <img class="inline-scan" src="../../scans/p0500/i002.png" alt="原书行内记号" width="171" height="79" style="width:2.094em;height:auto;vertical-align:-0.220em"> 的 <img class="inline-scan" src="../../scans/p0500/i001.png" alt="原书行内记号" width="472" height="86" style="width:5.780em;height:auto;vertical-align:-0.294em">，我们将因此假设在所考虑的区间内，<img class="inline-scan" src="../../scans/p0500/i003.png" alt="原书行内记号" width="151" height="85" style="width:1.849em;height:auto;vertical-align:-0.294em"> 具有至少 <img class="inline-scan" src="../notation/p0500/expr-fdf4dd12109c2f.png" alt="原书行内公式" width="336" height="86" style="width:4.093em;height:auto;vertical-align:-0.249em"> 阶的连续导数。

我们首先指出，对于常数 <img class="inline-scan" src="../notation/p0500/m001.png" alt="原书行内记号" width="55" height="55" style="width:0.673em;height:auto;vertical-align:-0.176em"> 的每一个取值，函数

[![原书图文，第 475 页](../../scans/p0500/b001.png)](../../scans/p0500/b001.png)

在 <img class="inline-scan" src="../notation/p0500/m002.png" alt="原书行内记号" width="201" height="70" style="width:2.461em;height:auto;vertical-align:-0.115em"> 个点 <img class="inline-scan" src="../notation/p0500/m003.png" alt="原书行内记号" width="91" height="60" style="width:1.114em;height:auto;vertical-align:-0.225em"> ... <img class="inline-scan" src="../notation/p0500/m004.png" alt="原书行内记号" width="139" height="60" style="width:1.702em;height:auto;vertical-align:-0.225em"> 处为零。现在任选一个值 <img class="inline-scan" src="../../scans/p0500/i005.png" alt="原书行内记号" width="42" height="57" style="width:0.514em;height:auto;vertical-align:-0.196em">。

[![原书图文，第 475 页](../../scans/p0500/b002.png)](../../scans/p0500/b002.png)

与 <img class="inline-scan" src="../notation/p0500/m005.png" alt="原书行内记号" width="502" height="61" style="width:6.147em;height:auto;vertical-align:-0.238em"> 不同，我们可以确定 <img class="inline-scan" src="../notation/p0500/m006.png" alt="原书行内记号" width="36" height="43" style="width:0.441em;height:auto;vertical-align:-0.017em">，使得 <img class="inline-scan" src="../notation/p0500/m007.png" alt="原书行内记号" width="341" height="81" style="width:4.176em;height:auto;vertical-align:-0.225em"> 成立，即，

[![原书图文，第 475 页](../../scans/p0500/b003.png)](../../scans/p0500/b003.png)

此时，<img class="inline-scan" src="../../scans/p0500/i007.png" alt="原书行内记号" width="153" height="78" style="width:1.873em;height:auto;vertical-align:-0.184em"> 在 <img class="inline-scan" src="../../scans/p0500/i006.png" alt="原书行内记号" width="206" height="70" style="width:2.522em;height:auto;vertical-align:-0.110em"> 个点处为零。我们将之前使用过的推广罗尔定理应用于 <img class="inline-scan" src="../../scans/p0500/i008.png" alt="原书行内记号" width="183" height="78" style="width:2.241em;height:auto;vertical-align:-0.208em">，由此可知，在 <img class="inline-scan" src="../../scans/p0500/i009.png" alt="原书行内记号" width="214" height="71" style="width:2.620em;height:auto;vertical-align:-0.110em"> 处存在一个介于最大值与最小值之间的数值。

[![原书图文，第 475 页](../../scans/p0500/b004.png)](../../scans/p0500/b004.png)

<img class="inline-scan" src="../notation/p0500/expr-bd3151c5d838f1.png" alt="原书行内公式" width="337" height="60" style="width:4.127em;height:auto;vertical-align:-0.250em"> 与 <img class="inline-scan" src="../notation/p0500/expr-2a701a821e99bc.png" alt="原书行内公式" width="184" height="60" style="width:2.253em;height:auto;vertical-align:-0.238em"> 使得 <img class="inline-scan" src="../notation/p0500/expr-3263825cbc3976.png" alt="原书行内公式" width="495" height="83" style="width:6.061em;height:auto;vertical-align:-0.225em">。由于 <img class="inline-scan" src="../notation/p0500/expr-d62f0a91a2c20f.png" alt="原书行内公式" width="703" height="86" style="width:8.608em;height:auto;vertical-align:-0.274em"> 且 <img class="inline-scan" src="../notation/p0500/m008.png" alt="原书行内记号" width="273" height="86" style="width:3.343em;height:auto;vertical-align:-0.274em"> 为 <img class="inline-scan" src="../../scans/p0500/i011.png" alt="原书行内记号" width="113" height="62" style="width:1.384em;height:auto;vertical-align:-0.012em"> 次多项式，其 <img class="inline-scan" src="../notation/p0500/expr-e4ee7750bbcc9e.png" alt="原书行内公式" width="336" height="81" style="width:4.114em;height:auto;vertical-align:-0.213em"> 阶导数恒为零，故我们有

[![原书图文，第 475 页](../../scans/p0500/b005.png)](../../scans/p0500/b005.png)

注意到 <img class="inline-scan" src="../notation/p0500/expr-ab1d5201b7d409.png" alt="原书行内公式" width="292" height="81" style="width:3.576em;height:auto;vertical-align:-0.250em"> 是 <img class="inline-scan" src="../notation/p0500/expr-294dfe976edd0a.png" alt="原书行内公式" width="289" height="81" style="width:3.539em;height:auto;vertical-align:-0.238em"> 的 <a class="formula-context" data-focus="0.36868,0.56597,0.50044,0.77672" href="../../scans/p0500/b005.png" aria-label="在原书图中定位此式">见原式</a> 阶导数……<img class="inline-scan" src="../notation/p0500/expr-e08ca9dfbf3a52.png" alt="原书行内公式" width="317" height="83" style="width:3.882em;height:auto;vertical-align:-0.262em">。因此，对于 <img class="inline-scan" src="../notation/p0500/expr-01ba719280f689.png" alt="原书行内公式" width="56" height="55" style="width:0.686em;height:auto;vertical-align:-0.189em">，我们得到了一个包含 <img class="inline-scan" src="../notation/p0500/m009.png" alt="原书行内记号" width="39" height="73" style="width:0.478em;height:auto;vertical-align:-0.140em"> 且以某种方式依赖于 <img class="inline-scan" src="../../scans/p0500/i013.png" alt="原书行内记号" width="60" height="57" style="width:0.735em;height:auto;vertical-align:-0.171em"> 的第二表达式 <a class="formula-context" data-focus="0.67806,0.78102,0.98672,0.99177" href="../../scans/p0500/b005.png" aria-label="在原书图中定位此式">见原式</a>。我们现在利用方程 <img class="inline-scan" src="../notation/p0500/m010.png" alt="原书行内记号" width="343" height="81" style="width:4.200em;height:auto;vertical-align:-0.225em">，其中 <img class="inline-scan" src="../notation/p0500/m011.png" alt="原书行内记号" width="44" height="58" style="width:0.539em;height:auto;vertical-align:-0.189em"> 是完全任意的，因此可以用 <img class="inline-scan" src="../notation/p0500/m012.png" alt="原书行内记号" width="62" height="55" style="width:0.758em;height:auto;vertical-align:-0.164em"> 替换，从而得到表示式

[![原书图文，第 475 页](../../scans/p0500/b006.png)](../../scans/p0500/b006.png)

其中 <img class="inline-scan" src="../notation/p0500/m013.png" alt="原书行内记号" width="39" height="73" style="width:0.478em;height:auto;vertical-align:-0.140em"> 是介于最小值与最大值之间的某个值。因此，对于给定的函数 <img class="inline-scan" src="../../scans/p0500/i017.png" alt="原书行内记号" width="149" height="79" style="width:1.824em;height:auto;vertical-align:-0.208em">，插值的一般问题已完全解决。对于 <img class="inline-scan" src="../notation/p0500/m014.png" alt="原书行内记号" width="151" height="80" style="width:1.849em;height:auto;vertical-align:-0.224em">，我们有如下表示式：

[![原书图文，第 475 页](../../scans/p0500/b007.png)](../../scans/p0500/b007.png)

其中系数 <img class="inline-scan" src="../notation/p0500/m015.png" alt="原书行内记号" width="239" height="78" style="width:2.927em;height:auto;vertical-align:-0.201em">，…，<img class="inline-scan" src="../notation/p0500/m016.png" alt="原书行内记号" width="95" height="80" style="width:1.163em;height:auto;vertical-align:-0.213em"> 可由 <img class="inline-scan" src="../notation/p0500/m017.png" alt="原书行内记号" width="57" height="79" style="width:0.698em;height:auto;vertical-align:-0.213em"> 在点 <img class="inline-scan" src="../notation/p0500/m018.png" alt="原书行内记号" width="484" height="60" style="width:5.927em;height:auto;vertical-align:-0.201em"> 处的值，通过 [第 472 页](chapter-05.md#page-497) 中的递推公式 <img class="inline-scan" src="../notation/p0500/m019.png" alt="原书行内记号" width="136" height="80" style="width:1.665em;height:auto;vertical-align:-0.213em"> 依次求得，而余项 <img class="inline-scan" src="../notation/p0500/m021.png" alt="原书行内记号" width="95" height="78" style="width:1.163em;height:auto;vertical-align:-0.213em"> 具有如下形式

[![原书图文，第 475 页](../../scans/p0500/b008.png)](../../scans/p0500/b008.png)

在最大值与最小值之间取一个合适的数 <img class="inline-scan" src="../../scans/p0500/i021.png" alt="原书行内记号" width="36" height="71" style="width:0.441em;height:auto;vertical-align:-0.110em">。

[![原书图文，第 475 页](../../scans/p0500/b009.png)](../../scans/p0500/b009.png)

<a id="page-501"></a>

## 第 476 页

[原始扫描页](../../scans/p0501.png)

如果我们取对应于 <img class="inline-scan" src="../notation/p0501/m002.png" alt="原书行内记号" width="150" height="81" style="width:1.765em;height:auto;vertical-align:-0.228em"> 的公式 <img class="inline-scan" src="../notation/p0501/m001.png" alt="原书行内记号" width="134" height="79" style="width:1.576em;height:auto;vertical-align:-0.217em">，将 <img class="inline-scan" src="../notation/p0501/m003.png" alt="原书行内记号" width="41" height="44" style="width:0.482em;height:auto;vertical-align:-0.052em"> 替换为 <img class="inline-scan" src="../notation/p0501/m004.png" alt="原书行内记号" width="26" height="61" style="width:0.306em;height:auto;vertical-align:-0.004em"> 后进行相减，则得到

[![原书图文，第 476 页](../../scans/p0501/b001.png)](../../scans/p0501/b001.png)

对于 <img class="inline-scan" src="../notation/p0501/m005.png" alt="原书行内记号" width="244" height="61" style="width:2.871em;height:auto;vertical-align:-0.204em">，我们有 <img class="inline-scan" src="../notation/p0501/m006.png" alt="原书行内记号" width="281" height="80" style="width:3.306em;height:auto;vertical-align:-0.216em">，因此对于系数 <img class="inline-scan" src="../notation/p0501/m007.png" alt="原书行内记号" width="93" height="79" style="width:1.094em;height:auto;vertical-align:-0.239em">（利用 <img class="inline-scan" src="../notation/p0501/m008.png" alt="原书行内记号" width="136" height="80" style="width:1.600em;height:auto;vertical-align:-0.227em"> 并将 <img class="inline-scan" src="../notation/p0501/m009.png" alt="原书行内记号" width="41" height="44" style="width:0.482em;height:auto;vertical-align:-0.016em"> 替换为 <img class="inline-scan" src="../notation/p0501/m010.png" alt="原书行内记号" width="235" height="79" style="width:2.765em;height:auto;vertical-align:-0.227em"> 时）的表示

[![原书图文，第 476 页](../../scans/p0501/b002.png)](../../scans/p0501/b002.png)

其中 <img class="inline-scan" src="../notation/p0501/m011.png" alt="原书行内记号" width="40" height="74" style="width:0.471em;height:auto;vertical-align:-0.122em"> 介于 <img class="inline-scan" src="../notation/p0501/m012.png" alt="原书行内记号" width="341" height="61" style="width:4.012em;height:auto;vertical-align:-0.217em"> 与 <img class="inline-scan" src="../notation/p0501/m013.png" alt="原书行内记号" width="97" height="61" style="width:1.141em;height:auto;vertical-align:-0.217em"> 的最小值与最大值之间；对于 <img class="inline-scan" src="../notation/p0501/m014.png" alt="原书行内记号" width="185" height="79" style="width:2.176em;height:auto;vertical-align:-0.205em"> 至 <img class="inline-scan" src="../notation/p0501/m015.png" alt="原书行内记号" width="356" height="79" style="width:4.188em;height:auto;vertical-align:-0.205em"> 也存在类似的表示。因此，我们认识到，如果点 <img class="inline-scan" src="../../scans/p0501/i009.png" alt="原书行内记号" width="494" height="59" style="width:5.812em;height:auto;vertical-align:-0.200em"> 趋于同一个点，也许是原点，那么我们的插值公式 <img class="inline-scan" src="../../scans/p0501/i010.png" alt="原书行内记号" width="132" height="79" style="width:1.553em;height:auto;vertical-align:-0.200em"> 就逐项地变为泰勒公式 <img class="inline-scan" src="../../scans/p0501/i011.png" alt="原书行内记号" width="486" height="84" style="width:5.718em;height:auto;vertical-align:-0.282em">，其余项采用拉格朗日形式 <img class="inline-scan" src="../../scans/p0501/i012.png" alt="原书行内记号" width="408" height="85" style="width:4.800em;height:auto;vertical-align:-0.271em">。因此，泰勒公式可视为牛顿插值公式的极限情形。

这个公式使几何学中常用的一个说法有了确切的意义。与曲线相接的密切抛物线

[![原书图文，第 476 页](../../scans/p0501/b003.png)](../../scans/p0501/b003.png)

给定曲线在一点上，若为 <img class="inline-scan" src="../notation/p0501/expr-4fb4e4368033fa.png" alt="原书行内公式" width="115" height="62" style="width:1.353em;height:auto;vertical-align:-0.004em"> 阶，则称其在该点处与给定曲线有 <img class="inline-scan" src="../notation/p0501/expr-c47e8066341d52.png" alt="原书行内公式" width="303" height="81" style="width:3.565em;height:auto;vertical-align:-0.204em"> 个连续重合点。实际上，若找到一个与该曲线在 <img class="inline-scan" src="../notation/p0501/expr-b1b9d3ea312e94.png" alt="原书行内公式" width="201" height="71" style="width:2.365em;height:auto;vertical-align:-0.134em"> 个点处重合的抛物线，并将这些点连接起来，便得到该渐近抛物线。从分析的角度看，这对应于从插值多项式过渡到泰勒多项式。同样地，我们可以对任意曲线的渐近作用进行刻画。例如，曲率圆就是那个与给定曲线有三个连续重合点的圆。

可以预期，插值公式能够给出在若干确定点处已知函数值的函数，在这些点之间以很高的精度取值（此时 <img class="inline-scan" src="../../scans/p0501/i013.png" alt="原书行内记号" width="326" height="87" style="width:3.835em;height:auto;vertical-align:-0.259em"> 和 <img class="inline-scan" src="../notation/p0501/m016.png" alt="原书行内记号" width="269" height="79" style="width:3.165em;height:auto;vertical-align:-0.240em"> 均有界）。如果数值 <img class="inline-scan" src="../notation/p0501/m017.png" alt="原书行内记号" width="43" height="40" style="width:0.506em;height:auto;vertical-align:0.019em"> 位于点 <img class="inline-scan" src="../notation/p0501/m018.png" alt="原书行内记号" width="335" height="58" style="width:3.941em;height:auto;vertical-align:-0.217em">、<img class="inline-scan" src="../notation/p0501/m019.png" alt="原书行内记号" width="97" height="59" style="width:1.141em;height:auto;vertical-align:-0.217em"> 的区间之外，我们称之为外推。通过这种外推，只要点 <img class="inline-scan" src="../../scans/p0501/i019.png" alt="原书行内记号" width="41" height="38" style="width:0.482em;height:auto;vertical-align:0.047em"> 足够接近给定的点，我们就能获得良好的吻合。泰勒公式在某种意义上对应于完全外推；一般而言，它仅适用于某点的邻域内。

### A.II.4 拉格朗日插值公式 {#chapter-05-s16}

[![原书图文，第 476 页](../../scans/p0501/b004.png)](../../scans/p0501/b004.png)

最后，我们通过一个与牛顿插值公式略有不同的公式——即拉格朗日提出的公式——来解决插值问题。该公式与牛顿插值公式的区别在于，每一项仅包含一个

<a id="page-502"></a>

## 第 477 页

[原始扫描页](../../scans/p0502.png)

给定函数的值。此外，该公式给出了 <img class="inline-scan" src="../notation/p0502/m001.png" alt="原书行内记号" width="143" height="86" style="width:1.682em;height:auto;vertical-align:-0.251em"> 的显式表达式，无需求解递归公式。为简洁起见，我们引入一个 <a class="formula-context" data-focus="0.56127,0.43214,0.69279,0.64464" href="../../scans/p0502/b001.png" aria-label="在原书图中定位此式">见原式</a> 次多项式

[![原书图文，第 477 页](../../scans/p0502/b001.png)](../../scans/p0502/b001.png)

对应于给定的点 <img class="inline-scan" src="../../scans/p0502/i001.png" alt="原书行内记号" width="87" height="58" style="width:1.024em;height:auto;vertical-align:-0.188em">，利用乘积法则求导，然后依次代入 <img class="inline-scan" src="../../scans/p0502/i002.png" alt="原书行内记号" width="42" height="38" style="width:0.494em;height:auto;vertical-align:0.035em"> 的值 <img class="inline-scan" src="../notation/p0502/m002.png" alt="原书行内记号" width="223" height="61" style="width:2.624em;height:auto;vertical-align:-0.228em">、<img class="inline-scan" src="../notation/p0502/m003.png" alt="原书行内记号" width="99" height="60" style="width:1.165em;height:auto;vertical-align:-0.228em">，我们得到关系式

[![原书图文，第 477 页](../../scans/p0502/b002.png)](../../scans/p0502/b002.png)

我们注意到

[![原书图文，第 477 页](../../scans/p0502/b003.png)](../../scans/p0502/b003.png)

是 <img class="inline-scan" src="../notation/p0502/m004.png" alt="原书行内记号" width="116" height="65" style="width:1.365em;height:auto;vertical-align:-0.005em"> 次多项式，在点 <img class="inline-scan" src="../notation/p0502/m005.png" alt="原书行内记号" width="257" height="65" style="width:3.024em;height:auto;vertical-align:-0.264em"> 处的值为 <img class="inline-scan" src="../notation/p0502/m006.png" alt="原书行内记号" width="54" height="76" style="width:0.635em;height:auto;vertical-align:-0.170em">，在其余点 <img class="inline-scan" src="../../scans/p0502/i009.png" alt="原书行内记号" width="88" height="60" style="width:1.035em;height:auto;vertical-align:-0.224em"> 处的值为 <img class="inline-scan" src="../../scans/p0502/i010.png" alt="原书行内记号" width="70" height="70" style="width:0.824em;height:auto;vertical-align:-0.165em">，那么表达式显然为

[![原书图文，第 477 页](../../scans/p0502/b004.png)](../../scans/p0502/b004.png)

这就是所求的插值多项式。这是拉格朗日插值公式。

### 习题 {#chapter-05-s17}

[![习题](../../scans/p0502/b005.png)](../../scans/p0502/b005.png)

[![原书图文，第 477 页](../../scans/p0502/b006.png)](../../scans/p0502/b006.png)

第 <img class="inline-scan" src="../notation/p0502/m007.png" alt="原书行内记号" width="156" height="69" style="width:1.839em;height:auto;vertical-align:-0.158em"> 节，第 <img class="inline-scan" src="../notation/p0502/m008.png" alt="原书行内记号" width="114" height="57" style="width:1.344em;height:auto;vertical-align:-0.028em"> <img class="inline-scan" src="../../scans/p0502/i011.png" alt="原书行内记号" width="54" height="56" style="width:0.635em;height:auto;vertical-align:0.000em"> 页：利用数学归纳法给出余项公式 <img class="inline-scan" src="../../scans/p0502/i012.png" alt="原书行内记号" width="143" height="70" style="width:1.682em;height:auto;vertical-align:-0.176em"> [第 452 页](chapter-05.md#page-477)， 的完整形式推导。

<img class="inline-scan" src="../../scans/p0502/i014.png" alt="原书行内记号" width="174" height="86" style="width:2.356em;height:auto;vertical-align:-0.190em"> 泰勒定理证明的变体) <img class="inline-scan" src="../notation/p0502/expr-c5ce3158b21707.png" alt="原书行内公式" width="90" height="75" style="width:1.059em;height:auto;vertical-align:-0.169em">若 <img class="inline-scan" src="../notation/p0502/expr-f11f73a8aa9077.png" alt="原书行内公式" width="140" height="83" style="width:1.647em;height:auto;vertical-align:-0.274em"> 在 <img class="inline-scan" src="../notation/p0502/expr-20bcb793271efb.png" alt="原书行内公式" width="384" height="71" style="width:4.518em;height:auto;vertical-align:-0.193em"> 上具有至 <img class="inline-scan" src="../notation/p0502/expr-152b4bb9aeadba.png" alt="原书行内公式" width="310" height="73" style="width:3.647em;height:auto;vertical-align:-0.180em"> 阶的连续导数，且 <a class="formula-context" data-focus="0.26494,0.18263,0.45612,0.42665" href="../../scans/p0502/b007.png" aria-label="在原书图中定位此式">见原式</a> ... <a class="formula-context" data-focus="0.52125,0.18263,0.69890,0.42665" href="../../scans/p0502/b007.png" aria-label="在原书图中定位此式">见原式</a>，而 <a class="formula-context" data-focus="0.79381,0.18263,0.98460,0.42665" href="../../scans/p0502/b007.png" aria-label="在原书图中定位此式">见原式</a> 在 <a class="formula-context" data-focus="0.06813,0.37900,0.14591,0.62302" href="../../scans/p0502/b007.png" aria-label="在原书图中定位此式">见原式</a> 上为 <img class="inline-scan" src="../notation/p0502/expr-0e9c2632b72411.png" alt="原书行内公式" width="83" height="56" style="width:0.976em;height:auto;vertical-align:-0.063em"> 常数，试证 <a class="formula-context" data-focus="0.61531,0.37900,0.98655,0.62302" href="../../scans/p0502/b007.png" aria-label="在原书图中定位此式">见原式</a> <a class="formula-context" data-focus="0.01218,0.58474,0.11625,0.82876" href="../../scans/p0502/b007.png" aria-label="在原书图中定位此式">见原式</a> ... , <img class="inline-scan" src="../notation/p0502/expr-b5eb9743d3d6f0.png" alt="原书行内公式" width="679" height="88" style="width:7.988em;height:auto;vertical-align:-0.286em"> ... , <img class="inline-scan" src="../notation/p0502/expr-b887606883adb0.png" alt="原书行内公式" width="548" height="84" style="width:6.447em;height:auto;vertical-align:-0.310em"> 对所有 <img class="inline-scan" src="../notation/p0502/expr-50005795bce374.png" alt="原书行内公式" width="39" height="59" style="width:0.459em;height:auto;vertical-align:-0.039em"> 均成立。

[![原书图文，第 477 页](../../scans/p0502/b007.png)](../../scans/p0502/b007.png)

<a id="page-503"></a>

## 第 478 页

[原始扫描页](../../scans/p0503.png)

<a class="formula-context" data-focus="0.04681,0.02612,0.19297,0.28096" href="../../scans/p0503/b001.png" aria-label="在原书图中定位此式">见原式</a> 为在 <img class="inline-scan" src="../notation/p0503/expr-5912c6d174dad8.png" alt="原书行内公式" width="353" height="69" style="width:4.604em;height:auto;vertical-align:-0.175em"> 上充分可微的函数，<a class="formula-context" data-focus="0.92347,0.02612,0.98734,0.28096" href="../../scans/p0503/b001.png" aria-label="在原书图中定位此式">见原式</a> 为 <img class="inline-scan" src="../notation/p0503/expr-30c72953300f14.png" alt="原书行内公式" width="141" height="83" style="width:1.839em;height:auto;vertical-align:-0.304em"> 在 <img class="inline-scan" src="../notation/p0503/expr-1e43eafa22b4fb.png" alt="原书行内公式" width="212" height="42" style="width:2.765em;height:auto;vertical-align:-0.030em"> 处的泰勒多项式。应用 <img class="inline-scan" src="../notation/p0503/expr-9c6ac580d6809c.png" alt="原书行内公式" width="89" height="75" style="width:1.161em;height:auto;vertical-align:-0.239em"> 的结论于 <a class="formula-context" data-focus="0.46244,0.48595,0.52553,0.74080" href="../../scans/p0503/b001.png" aria-label="在原书图中定位此式">见原式</a>，从而得到带余项的泰勒公式。

[![原书图文，第 478 页](../../scans/p0503/b001.png)](../../scans/p0503/b001.png)

余项的粗略估计。

<img class="inline-scan" src="../notation/p0503/m001.png" alt="原书行内记号" width="59" height="57" style="width:0.770em;height:auto;vertical-align:-0.018em"> 设 <img class="inline-scan" src="../notation/p0503/m002.png" alt="原书行内记号" width="142" height="83" style="width:1.852em;height:auto;vertical-align:-0.292em"> 在区间 <img class="inline-scan" src="../notation/p0503/m003.png" alt="原书行内记号" width="366" height="70" style="width:4.774em;height:auto;vertical-align:-0.201em"> 上具有连续导数，并设 <img class="inline-scan" src="../notation/p0503/expr-801db951316ff1.png" alt="原书行内公式" width="321" height="81" style="width:4.187em;height:auto;vertical-align:-0.304em"> 对 <img class="inline-scan" src="../notation/p0503/expr-c3b5e6c208426e.png" alt="原书行内公式" width="60" height="42" style="width:0.783em;height:auto;vertical-align:-0.030em"> 的每一个值均因此，若 <img class="inline-scan" src="../notation/p0503/expr-edcca95036ecf0.png" alt="原书行内公式" width="33" height="62" style="width:0.430em;height:auto;vertical-align:-0.096em"> 为区间内任意一点，则曲线在该点 <img class="inline-scan" src="../notation/p0503/expr-13cf10853af4b0.png" alt="原书行内公式" width="528" height="83" style="width:6.887em;height:auto;vertical-align:-0.371em"> 处的切线之下永不下降（利用三项泰勒展开）。4.由分部积分法推导出余项 <img class="inline-scan" src="../notation/p0503/expr-1c4dc5353cb6b5.png" alt="原书行内公式" width="87" height="69" style="width:1.135em;height:auto;vertical-align:-0.213em"> 的积分公式：

[![原书图文，第 478 页](../../scans/p0503/b002.png)](../../scans/p0503/b002.png)

<img class="inline-scan" src="../../scans/p0503/i003.png" alt="原书行内记号" width="58" height="55" style="width:0.757em;height:auto;vertical-align:-0.026em"> 分部积分公式

[![原书图文，第 478 页](../../scans/p0503/b003.png)](../../scans/p0503/b003.png)

从而得到

[![原书图文，第 478 页](../../scans/p0503/b004.png)](../../scans/p0503/b004.png)

<img class="inline-scan" src="../notation/p0503/expr-00f12377c08367.png" alt="原书行内公式" width="93" height="59" style="width:1.213em;height:auto;vertical-align:-0.031em"> 假设以某种方式获得了一个关于函数 <img class="inline-scan" src="../notation/p0503/expr-77f2e882263e06.png" alt="原书行内公式" width="142" height="82" style="width:1.852em;height:auto;vertical-align:-0.344em"> 的级数，即 <img class="inline-scan" src="../notation/p0503/expr-da7fc1060e9671.png" alt="原书行内公式" width="193" height="57" style="width:2.517em;height:auto;vertical-align:-0.240em"> ... , <img class="inline-scan" src="../notation/p0503/expr-7ae59856d72689.png" alt="原书行内公式" width="71" height="53" style="width:0.926em;height:auto;vertical-align:-0.201em"> 为常数，<img class="inline-scan" src="../notation/p0503/expr-6309ad68f276f3.png" alt="原书行内公式" width="176" height="73" style="width:2.296em;height:auto;vertical-align:-0.201em"> 是 <img class="inline-scan" src="../notation/p0503/expr-1bff869892df38.png" alt="原书行内公式" width="39" height="40" style="width:0.509em;height:auto;vertical-align:-0.018em"> 次连续可微的，且 <img class="inline-scan" src="../notation/p0503/expr-656a803148e9cd.png" alt="原书行内公式" width="427" height="74" style="width:5.539em;height:auto;vertical-align:-0.213em"> 当 <img class="inline-scan" src="../notation/p0503/expr-087c0b772c0a34.png" alt="原书行内公式" width="211" height="57" style="width:2.737em;height:auto;vertical-align:-0.044em"> 时趋于零。证明 <a class="formula-context" data-focus="0.57973,0.66935,0.88059,0.76013" href="../../scans/p0503/b004.png" aria-label="在原书图中定位此式">见原式</a> ... <img class="inline-scan" src="../notation/p0503/expr-8a8fba7c2058bb.png" alt="原书行内公式" width="123" height="71" style="width:1.596em;height:auto;vertical-align:-0.187em">，即该级数为泰勒级数。

5.5 节，第 453 页 <img class="inline-scan" src="../../scans/p0503/i004.png" alt="原书行内记号" width="53" height="55" style="width:0.691em;height:auto;vertical-align:-0.026em"> 求下列函数在 <a class="formula-context" data-focus="0.57478,0.00000,0.65863,0.09039" href="../../scans/p0503/b005.png" aria-label="在原书图中定位此式">见原式</a> 邻域内泰勒级数的前四个 <img class="inline-scan" src="../../scans/p0503/i005.png" alt="原书行内记号" width="122" height="40" style="width:1.591em;height:auto;vertical-align:-0.026em"> 零项。

[![原书图文，第 478 页](../../scans/p0503/b005.png)](../../scans/p0503/b005.png)

<img class="inline-scan" src="../notation/p0503/m004.png" alt="原书行内记号" width="57" height="57" style="width:0.743em;height:auto;vertical-align:-0.058em"> 求 <img class="inline-scan" src="../notation/p0503/m005.png" alt="原书行内记号" width="293" height="60" style="width:3.822em;height:auto;vertical-align:-0.044em"> 在 <img class="inline-scan" src="../notation/p0503/m006.png" alt="原书行内记号" width="195" height="56" style="width:2.543em;height:auto;vertical-align:-0.018em"> 附近的泰勒级数，参照 <img class="inline-scan" src="../notation/p0503/m007.png" alt="原书行内记号" width="113" height="68" style="width:1.474em;height:auto;vertical-align:-0.174em"> 题 <img class="inline-scan" src="../notation/p0503/m008.png" alt="原书行内记号" width="55" height="57" style="width:0.717em;height:auto;vertical-align:-0.030em"> <img class="inline-scan" src="../../scans/p0503/i007.png" alt="原书行内记号" width="89" height="56" style="width:1.161em;height:auto;vertical-align:-0.026em">。求 <img class="inline-scan" src="../../scans/p0503/i009.png" alt="原书行内记号" width="176" height="63" style="width:2.296em;height:auto;vertical-align:-0.013em"> 在 <img class="inline-scan" src="../notation/p0503/m009.png" alt="原书行内记号" width="194" height="56" style="width:2.530em;height:auto;vertical-align:-0.030em"> 附近的泰勒级数的前三个 <img class="inline-scan" src="../../scans/p0503/i008.png" alt="原书行内记号" width="122" height="39" style="width:1.591em;height:auto;vertical-align:-0.013em"> 为零的项，通过将 <img class="inline-scan" src="../notation/p0503/m010.png" alt="原书行内记号" width="152" height="59" style="width:1.983em;height:auto;vertical-align:-0.004em"> 的泰勒级数自乘得到。证明此过程。

[![原书图文，第 478 页](../../scans/p0503/b006.png)](../../scans/p0503/b006.png)

<img class="inline-scan" src="../notation/p0503/expr-3280c5b43a0289.png" alt="原书行内公式" width="91" height="58" style="width:1.187em;height:auto;vertical-align:-0.030em"> 利用关系式 <a class="formula-context" data-focus="0.68075,0.50277,0.92616,1.00000" href="../../scans/p0503/b006.png" aria-label="在原书图中定位此式">见原式</a> 求 <img class="inline-scan" src="../notation/p0503/expr-b27b5b6da97020.png" alt="原书行内公式" width="165" height="52" style="width:2.152em;height:auto;vertical-align:-0.017em"> 在 <img class="inline-scan" src="../notation/p0503/expr-17719250389d06.png" alt="原书行内公式" width="195" height="56" style="width:2.543em;height:auto;vertical-align:-0.030em"> 邻域内泰勒级数的前三个非零项，并证明该方法的合理性。

<a id="page-504"></a>

## 第 479 页

[原始扫描页](../../scans/p0504.png)

[![原书图文，第 479 页](../../scans/p0504/b001.png)](../../scans/p0504/b001.png)

<img class="inline-scan" src="../notation/p0504/expr-52616397a7694e.png" alt="原书行内公式" width="94" height="58" style="width:1.213em;height:auto;vertical-align:0.008em"> 求 <img class="inline-scan" src="../notation/p0504/expr-03a93d2c9d4c1a.png" alt="原书行内公式" width="228" height="79" style="width:2.942em;height:auto;vertical-align:-0.070em"> 在 <img class="inline-scan" src="../notation/p0504/expr-40cc3eafda15a5.png" alt="原书行内公式" width="195" height="56" style="width:2.516em;height:auto;vertical-align:-0.017em"> 邻域内泰勒级数的前三个非零项，方法是将对 <img class="inline-scan" src="../../scans/p0504/i001.png" alt="原书行内记号" width="181" height="51" style="width:2.335em;height:auto;vertical-align:-0.116em"> 的泰勒级数应用二项式定理，并证明该方法的合理性。

<img class="inline-scan" src="../../scans/p0504/i002.png" alt="原书行内记号" width="91" height="57" style="width:1.174em;height:auto;vertical-align:0.000em">求的泰勒级数<img class="inline-scan" src="../../scans/p0504/i003.png" alt="原书行内记号" width="361" height="74" style="width:4.658em;height:auto;vertical-align:-0.181em">比较第  节<img class="inline-scan" src="../notation/p0504/m001.png" alt="原书行内记号" width="113" height="70" style="width:1.458em;height:auto;vertical-align:-0.198em">问题<img class="inline-scan" src="../notation/p0504/m002.png" alt="原书行内记号" width="56" height="58" style="width:0.723em;height:auto;vertical-align:-0.069em">7. 求下列函数在邻域内的泰勒级数

[![原书图文，第 479 页](../../scans/p0504/b002.png)](../../scans/p0504/b002.png)

<img class="inline-scan" src="../notation/p0504/m003.png" alt="原书行内记号" width="93" height="59" style="width:1.200em;height:auto;vertical-align:-0.018em"> 估计在公式 9 的级数中使用前 <img class="inline-scan" src="../notation/p0504/m004.png" alt="原书行内记号" width="39" height="41" style="width:0.503em;height:auto;vertical-align:-0.044em"> 项所产生的误差。椭圆函数 <img class="inline-scan" src="../notation/p0504/expr-87228886d27d07.png" alt="原书行内公式" width="121" height="73" style="width:1.561em;height:auto;vertical-align:-0.173em"> 已在第 <img class="inline-scan" src="../notation/p0504/expr-d9e444baa6dae6.png" alt="原书行内公式" width="197" height="72" style="width:2.542em;height:auto;vertical-align:-0.186em"> 节中定义为椭圆积分的逆函数。

[![原书图文，第 479 页](../../scans/p0504/b003.png)](../../scans/p0504/b003.png)

求 <img class="inline-scan" src="../../scans/p0504/i005.png" alt="原书行内记号" width="119" height="72" style="width:1.535em;height:auto;vertical-align:-0.168em"> 的泰勒展开式，直至 <img class="inline-scan" src="../../scans/p0504/i006.png" alt="原书行内记号" width="52" height="56" style="width:0.671em;height:auto;vertical-align:-0.026em"> <img class="inline-scan" src="../../scans/p0504/i007.png" alt="原书行内记号" width="92" height="56" style="width:1.187em;height:auto;vertical-align:0.000em"> 次项。计算下列极限：

[![原书图文，第 479 页](../../scans/p0504/b004.png)](../../scans/p0504/b004.png)

<a class="formula-context" data-focus="0.04059,0.30411,0.09195,0.34124" href="../../scans/p0504/b004.png" aria-label="在原书图中定位此式">见原式</a> 求 <img class="inline-scan" src="../notation/p0504/expr-0b2816d6c141a8.png" alt="原书行内公式" width="379" height="75" style="width:4.890em;height:auto;vertical-align:-0.211em"> 关于 <img class="inline-scan" src="../notation/p0504/m005.png" alt="原书行内记号" width="113" height="74" style="width:1.430em;height:auto;vertical-align:-0.157em"> <a class="formula-context" data-focus="0.04137,0.38312,0.09195,0.42025" href="../../scans/p0504/b004.png" aria-label="在原书图中定位此式">见原式</a> 的泰勒级数的前三项。两个带相反电荷的粒子 <img class="inline-scan" src="../notation/p0504/expr-e692c065d7a750.png" alt="原书行内公式" width="242" height="62" style="width:3.123em;height:auto;vertical-align:-0.160em"> 相距 <a class="formula-context" data-focus="0.00901,0.41585,0.02348,0.45298" href="../../scans/p0504/b004.png" aria-label="在原书图中定位此式">见原式</a> 很近时，构成偶极矩为 <img class="inline-scan" src="../notation/p0504/expr-68a9508fa6ffe1.png" alt="原书行内公式" width="279" height="59" style="width:3.600em;height:auto;vertical-align:-0.044em"> 的电偶极子。证明在偶极子轴上距离中心 <img class="inline-scan" src="../notation/p0504/expr-402cc63953daac.png" alt="原书行内公式" width="32" height="39" style="width:0.413em;height:auto;vertical-align:-0.018em"> 处的电位 <a class="formula-context" data-focus="0.03743,0.48212,0.07113,0.51925" href="../../scans/p0504/b004.png" aria-label="在原书图中定位此式">见原式</a> 为 <img class="inline-scan" src="../notation/p0504/expr-10aa081459a35e.png" alt="原书行内公式" width="461" height="77" style="width:5.948em;height:auto;vertical-align:-0.186em">，其中 <img class="inline-scan" src="../notation/p0504/expr-c1306456ce5da8.png" alt="原书行内公式" width="27" height="32" style="width:0.348em;height:auto;vertical-align:-0.005em"> 约等于 <a class="formula-context" data-focus="0.03821,0.58112,0.07188,0.61825" href="../../scans/p0504/b004.png" aria-label="在原书图中定位此式">见原式</a>。在位于偶极子垂直平分线上的点是 <img class="inline-scan" src="../notation/p0504/expr-4602bf3a1c259f.png" alt="原书行内公式" width="57" height="59" style="width:0.735em;height:auto;vertical-align:-0.044em"> <img class="inline-scan" src="../notation/p0504/expr-830527b6c16430.png" alt="原书行内公式" width="88" height="75" style="width:1.135em;height:auto;vertical-align:-0.212em"> 在相对于中心的极坐标为 <img class="inline-scan" src="../notation/p0504/expr-09487c5f4d23f2.png" alt="原书行内公式" width="108" height="71" style="width:1.394em;height:auto;vertical-align:-0.199em"> 的点处偶极子的轴为 <a class="formula-context" data-focus="0.18431,0.64819,0.45110,0.68531" href="../../scans/p0504/b004.png" aria-label="在原书图中定位此式">见原式</a>，其中 <img class="inline-scan" src="../notation/p0504/expr-de5cd57c46116c.png" alt="原书行内公式" width="29" height="33" style="width:0.374em;height:auto;vertical-align:0.008em"> 近似等于（单个电荷 <img class="inline-scan" src="../notation/p0504/expr-474a179e295ee1.png" alt="原书行内公式" width="40" height="62" style="width:0.516em;height:auto;vertical-align:-0.302em"> 在距离该电荷 <img class="inline-scan" src="../notation/p0504/expr-0d24be940d18cf.png" alt="原书行内公式" width="34" height="39" style="width:0.439em;height:auto;vertical-align:-0.005em"> 处的点 <img class="inline-scan" src="../notation/p0504/expr-2efa88ee4bbc25.png" alt="原书行内公式" width="182" height="83" style="width:2.348em;height:auto;vertical-align:-0.262em"> 的势能，多个电荷的势能是各电荷势能之和。）

5.6 节，第 457 页 <img class="inline-scan" src="../notation/p0504/m006.png" alt="原书行内记号" width="58" height="58" style="width:0.748em;height:auto;vertical-align:-0.004em"> 证明：若 <img class="inline-scan" src="../notation/p0504/m007.png" alt="原书行内记号" width="297" height="82" style="width:3.832em;height:auto;vertical-align:-0.301em"> 与 <img class="inline-scan" src="../notation/p0504/m008.png" alt="原书行内记号" width="143" height="82" style="width:1.845em;height:auto;vertical-align:-0.314em"> 在 <img class="inline-scan" src="../notation/p0504/m009.png" alt="原书行内记号" width="197" height="41" style="width:2.542em;height:auto;vertical-align:-0.017em"> 处具有足够多的导数，则 <img class="inline-scan" src="../notation/p0504/expr-d70beaa52d1980.png" alt="原书行内公式" width="177" height="82" style="width:2.284em;height:auto;vertical-align:-0.288em"> 与 <i>x</i> 轴至少有 <img class="inline-scan" src="../notation/p0504/expr-7a1a347ee62b21.png" alt="原书行内公式" width="312" height="71" style="width:4.026em;height:auto;vertical-align:-0.159em"> 阶接触。

<a id="page-505"></a>

## 第 480 页

[原始扫描页](../../scans/p0505.png)

<img class="inline-scan" src="../notation/p0505/m001.png" alt="原书行内记号" width="59" height="58" style="width:0.761em;height:auto;vertical-align:-0.044em">曲线 <img class="inline-scan" src="../notation/p0505/m002.png" alt="原书行内记号" width="282" height="82" style="width:3.639em;height:auto;vertical-align:-0.341em"> 经过原点 <img class="inline-scan" src="../notation/p0505/m003.png" alt="原书行内记号" width="57" height="58" style="width:0.735em;height:auto;vertical-align:-0.057em">，并与 <i>x</i> 轴相切于点 <img class="inline-scan" src="../notation/p0505/expr-ba1ce01f73dbca.png" alt="原书行内公式" width="76" height="59" style="width:0.981em;height:auto;vertical-align:-0.043em">。证明曲线在原点处的曲率半径由下式给出：

[![原书图文，第 480 页](../../scans/p0505/b001.png)](../../scans/p0505/b001.png)

<img class="inline-scan" src="../../scans/p0505/i004.png" alt="原书行内记号" width="191" height="58" style="width:2.465em;height:auto;vertical-align:-0.013em"> 是一个与给定曲线在点 <img class="inline-scan" src="../../scans/p0505/i005.png" alt="原书行内记号" width="54" height="54" style="width:0.697em;height:auto;vertical-align:-0.013em"> 相切并穿过该曲线邻近点 <img class="inline-scan" src="../../scans/p0505/i006.png" alt="原书行内记号" width="53" height="66" style="width:0.684em;height:auto;vertical-align:-0.155em"> 的圆。证明圆 <img class="inline-scan" src="../notation/p0505/m005.png" alt="原书行内记号" width="63" height="55" style="width:0.813em;height:auto;vertical-align:-0.017em"> 在 <img class="inline-scan" src="../notation/p0505/m006.png" alt="原书行内记号" width="218" height="69" style="width:2.813em;height:auto;vertical-align:-0.198em"> 下的极限是曲线在 <img class="inline-scan" src="../notation/p0505/m007.png" alt="原书行内记号" width="69" height="57" style="width:0.890em;height:auto;vertical-align:-0.043em"> <img class="inline-scan" src="../../scans/p0505/i011.png" alt="原书行内记号" width="91" height="58" style="width:1.174em;height:auto;vertical-align:-0.026em"> 处的曲率圆。证明曲线与其密切圆在曲率半径取极大值或极小值的点的接触阶数至少为三。

<img class="inline-scan" src="../../scans/p0505/i012.png" alt="原书行内记号" width="90" height="57" style="width:1.161em;height:auto;vertical-align:-0.013em"> 证明：在曲率半径取极大值或极小值的点处，其密切圆除非接触阶数高于三阶，否则不会与曲线相交。

<img class="inline-scan" src="../../scans/p0505/i013.png" alt="原书行内记号" width="90" height="57" style="width:1.161em;height:auto;vertical-align:-0.026em"> 求下列函数的极大值与极小值：

[![原书图文，第 480 页](../../scans/p0505/b002.png)](../../scans/p0505/b002.png)

<img class="inline-scan" src="../notation/p0505/m008.png" alt="原书行内记号" width="91" height="60" style="width:1.174em;height:auto;vertical-align:-0.083em"> 求函数 <img class="inline-scan" src="../notation/p0505/m009.png" alt="原书行内记号" width="328" height="81" style="width:4.232em;height:auto;vertical-align:-0.186em"> 的最大值与最小值（参见第 <img class="inline-scan" src="../notation/p0505/m010.png" alt="原书行内记号" width="136" height="69" style="width:1.755em;height:auto;vertical-align:-0.160em"> 节，第 <img class="inline-scan" src="../notation/p0505/m011.png" alt="原书行内记号" width="116" height="62" style="width:1.497em;height:auto;vertical-align:-0.018em"> <img class="inline-scan" src="../notation/p0505/m012.png" alt="原书行内记号" width="54" height="57" style="width:0.697em;height:auto;vertical-align:-0.057em"> 页）。证明 <img class="inline-scan" src="../notation/p0505/m013.png" alt="原书行内记号" width="169" height="82" style="width:2.181em;height:auto;vertical-align:-0.341em"> 在区间 <img class="inline-scan" src="../notation/p0505/m014.png" alt="原书行内记号" width="162" height="70" style="width:2.090em;height:auto;vertical-align:-0.173em"> 上连续，且

[![原书图文，第 480 页](../../scans/p0505/b003.png)](../../scans/p0505/b003.png)

<img class="inline-scan" src="../../scans/p0505/i016.png" alt="原书行内记号" width="58" height="55" style="width:0.748em;height:auto;vertical-align:-0.039em"> 证明函数 <img class="inline-scan" src="../../scans/p0505/i017.png" alt="原书行内记号" width="611" height="75" style="width:7.884em;height:auto;vertical-align:-0.181em"> 在 <img class="inline-scan" src="../../scans/p0505/i018.png" alt="原书行内记号" width="211" height="57" style="width:2.723em;height:auto;vertical-align:0.000em"> 处连续。
