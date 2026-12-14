# 第 6 章　数值方法

<a id="page-506"></a>

## 第 481 页

[原始扫描页](../../scans/p0506.png)

求解一个分析问题，其实很难说有真正完结的时候。证明解的存在性和某些基本性质，通常已足以令人满意，但总还有相关问题等着回答。例如，当解由一个极限过程（如积分）给出时，我们就要问，怎样实际算出这个极限的近似值，又怎样估计近似的精度。这些问题在理论上有根本意义。如果要用分析来描述和控制自然现象，就更加绕不开它们，因为原则上我们也只能近似地描述这些现象。

因此，要把求解推进到能够给出数值答案并估计精度的阶段，是一项重大的挑战。

近来，高速自动计算机的出现极大地推动了“数值分析”的理论与实践，各种教科书对此都有论述。¹ 不过，几个世纪以来，许多第一流的数学家，如牛顿、欧拉，尤其是高斯，早已为数值方法作出了重大贡献。

在这一卷中，我们无法全面介绍数值分析，但至少要讨论其中几个简单的经典结果。

¹ 例如可参阅 Hildebrand 的 *Introduction to Numerical Analysis*（McGraw-Hill，1956），Householder 的 *Principles of Numerical Analysis*（McGraw-Hill，1953），以及 Whittaker 和 Robinson 的 *The Calculus of Observations*（Blackie and Sons，1929）。

<a id="page-507"></a>

## 第 482 页

[原始扫描页](../../scans/p0507.png)

### 6.1 积分的数值计算 {#chapter-06-s1}

虽然第 <img class="inline-scan" src="../../scans/p0507/i001.png" alt="原书行内记号" width="59" height="74" style="width:0.708em;height:auto;vertical-align:-0.144em"> 章的理论保证了（连续）函数积分的存在性，但这类积分或 <img class="inline-scan" src="../notation/p0507/m001.png" alt="原书行内记号" width="506" height="89" style="width:6.072em;height:auto;vertical-align:-0.304em"> 的求值，除极少数情况外，无法用初等函数实现。因此，我们必须设计数值积分的方法，并用于估算数值近似的精度。

[![原书图文，第 482 页](../../scans/p0507/b001.png)](../../scans/p0507/b001.png)

为近似计算积分

[![原书图文，第 482 页](../../scans/p0507/b002.png)](../../scans/p0507/b002.png)

在 <img class="inline-scan" src="../notation/p0507/m002.png" alt="原书行内记号" width="229" height="77" style="width:2.748em;height:auto;vertical-align:-0.172em"> 的条件下，我们将区间 <img class="inline-scan" src="../notation/p0507/m003.png" alt="原书行内记号" width="372" height="77" style="width:4.464em;height:auto;vertical-align:-0.172em"> 用 <img class="inline-scan" src="../notation/p0507/expr-d98a19b10c369e.png" alt="原书行内公式" width="201" height="70" style="width:2.362em;height:auto;vertical-align:-0.098em"> 个分点划分为 <img class="inline-scan" src="../notation/p0507/m004.png" alt="原书行内记号" width="41" height="43" style="width:0.492em;height:auto;vertical-align:-0.004em"> 个等分，每份长度为 <img class="inline-scan" src="../notation/p0507/expr-8b14c2256f08da.png" alt="原书行内公式" width="498" height="86" style="width:5.853em;height:auto;vertical-align:-0.215em">。

[![原书图文，第 482 页](../../scans/p0507/b003.png)](../../scans/p0507/b003.png)

因此，计算积分 <img class="inline-scan" src="../../scans/p0507/i005.png" alt="原书行内记号" width="48" height="60" style="width:0.576em;height:auto;vertical-align:-0.012em"> 的问题便归结为求得对条带 <img class="inline-scan" src="../../scans/p0507/i006.png" alt="原书行内记号" width="67" height="81" style="width:0.804em;height:auto;vertical-align:-0.264em"> 面积的优良近似，这些条带的宽度为 <img class="inline-scan" src="../../scans/p0507/i007.png" alt="原书行内记号" width="39" height="62" style="width:0.468em;height:auto;vertical-align:0.000em">，而整个区域由 <img class="inline-scan" src="../../scans/p0507/i008.png" alt="原书行内记号" width="60" height="60" style="width:0.720em;height:auto;vertical-align:0.000em"> 表示。

[![原书图文，第 482 页](../../scans/p0507/b004.png)](../../scans/p0507/b004.png)

<img class="inline-scan" src="../notation/p0507/m005.png" alt="原书行内记号" width="63" height="44" style="width:0.771em;height:auto;vertical-align:-0.053em"> 矩形逼近 通过仿照积分的原始定义，最直接的逼近方法给出如下关系式

[![原书图文，第 482 页](../../scans/p0507/b005.png)](../../scans/p0507/b005.png)

其中，为简便起见，我们设

[![原书图文，第 482 页](../../scans/p0507/b006.png)](../../scans/p0507/b006.png)

<img class="inline-scan" src="../../scans/p0507/i009.png" alt="原书行内记号" width="21" height="31" style="width:0.286em;height:auto;vertical-align:0.245em"> “求积”一词意指“平方”的过程，即通过寻找一个面积相等的正方形来度量曲线内部的面积（正如“化圆为方”问题那样）。

<a id="page-508"></a>

## 第 483 页

[原始扫描页](../../scans/p0508.png)

此处（以及在本章中）符号 <img class="inline-scan" src="../notation/p0508/m001.png" alt="原书行内记号" width="70" height="41" style="width:0.840em;height:auto;vertical-align:-0.016em"> 表示“近似相等”。

为了估计这个近似值的精度或“误差”，假定 f(x) 在区间 a ≤ x ≤ b 上连续，且导数一致有界，即 |f′(x)| ≤ M₁。于是容易证明如下不等式（见 第 507 页第 6.1 节习题 4）。

[![原书图文，第 483 页](../../scans/p0508/b001.png)](../../scans/p0508/b001.png)

因此，积分由有限和逼近的精度为“网宽”的 <img class="inline-scan" src="../../scans/p0508/i004.png" alt="原书行内记号" width="40" height="62" style="width:0.480em;height:auto;vertical-align:-0.012em"> 阶，其中“网宽”为第 X 章的术语。

[![原书图文，第 483 页](../../scans/p0508/b002.png)](../../scans/p0508/b002.png)

<img class="inline-scan" src="../notation/p0508/m007.png" alt="原书行内记号" width="62" height="63" style="width:0.737em;height:auto;vertical-align:-0.029em"> 改进的 <img class="inline-scan" src="../notation/p0508/m008.png" alt="原书行内记号" width="974" height="79" style="width:11.572em;height:auto;vertical-align:-0.242em"> 法则：若用细长的梯形而非矩形条带来近似 <img class="inline-scan" src="../../scans/p0508/i005.png" alt="原书行内记号" width="68" height="81" style="width:0.816em;height:auto;vertical-align:-0.264em"> 的面积，如图 <img class="inline-scan" src="../../scans/p0508/i006.png" alt="原书行内记号" width="163" height="61" style="width:1.956em;height:auto;vertical-align:-0.024em"> 所示，则只需付出几乎相同的努力，即可获得更好的近似。此时，近似公式（梯形公式）为

[![原书图文，第 483 页](../../scans/p0508/b003.png)](../../scans/p0508/b003.png)

由于除首项和末项外的每一个函数值均出现两次。

一种通常比梯形公式更精确一点的近似是：用一条上界为曲线在该点处切线的梯形来近似 <img class="inline-scan" src="../../scans/p0508/i007.png" alt="原书行内记号" width="106" height="62" style="width:1.272em;height:auto;vertical-align:-0.012em"> 条带。

[![原书图文，第 483 页](../../scans/p0508/b004.png)](../../scans/p0508/b004.png)

该切点是区间 x<sub>ν−1</sub> ≤ x ≤ x<sub>ν</sub> 的中点 x<sub>ν−1</sub> + h/2。这个梯形的面积等于

[![原书图文，第 483 页](../../scans/p0508/b005.png)](../../scans/p0508/b005.png)

通过加法，我们得到切线公式，

[![原书图文，第 483 页](../../scans/p0508/b006.png)](../../scans/p0508/b006.png)

正如我们在 [第 486 页](chapter-06.md#page-511)， 中将看到，该近似的精度为

[![原书图文，第 483 页](../../scans/p0508/b007.png)](../../scans/p0508/b007.png)

若 f 的二阶导数在区间 a ≤ x ≤ b 上连续，且对某个常数 M₂ 有 |f″(x)| < M₂，则误差的阶为 h²。最后提一下著名的辛普森近似法，只须略增一点计算量，就能得到精确得多的近似值。

<a id="page-509"></a>

## 第 484 页

[原始扫描页](../../scans/p0509.png)

[![原书图文，第 484 页](../../scans/p0509/b001.png)](../../scans/p0509/b001.png)

图 6.1　(a) 梯形公式；(b) 切线公式。

<a id="page-510"></a>

## 第 485 页

[原始扫描页](../../scans/p0510.png)

[![原书图文，第 485 页](../../scans/p0510/b001.png)](../../scans/p0510/b001.png)

图 6.2　辛普森求积公式。

如果 <img class="inline-scan" src="../notation/p0510/expr-95005834410c9d.png" alt="原书行内公式" width="60" height="86" style="width:0.706em;height:auto;vertical-align:-0.287em"> 的四阶导数存在且在 <img class="inline-scan" src="../notation/p0510/m001.png" alt="原书行内记号" width="111" height="78" style="width:1.306em;height:auto;vertical-align:-0.228em"> 上被常数一致有界，则 <img class="inline-scan" src="../notation/p0510/m002.png" alt="原书行内记号" width="277" height="62" style="width:3.259em;height:auto;vertical-align:-0.040em"> 的辛普森公式为

[![原书图文，第 485 页](../../scans/p0510/b002.png)](../../scans/p0510/b002.png)

若用区域组成的近似来推导，该公式便可轻易获得。

[![原书图文，第 485 页](../../scans/p0510/b003.png)](../../scans/p0510/b003.png)

由 <img class="inline-scan" src="../notation/p0510/expr-71f222b6d4c016.png" alt="原书行内公式" width="108" height="64" style="width:1.271em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0510/expr-77a284cf48a2cf.png" alt="原书行内公式" width="330" height="81" style="width:3.882em;height:auto;vertical-align:-0.228em"> 条带，通过一个宽度为 <img class="inline-scan" src="../notation/p0510/expr-d8a536c1339b28.png" alt="原书行内公式" width="82" height="65" style="width:0.965em;height:auto;vertical-align:-0.040em"> 的条带，其上界为抛物线，该抛物线在三个横坐标 <img class="inline-scan" src="../notation/p0510/m004.png" alt="原书行内记号" width="159" height="65" style="width:1.871em;height:auto;vertical-align:-0.252em"> <img class="inline-scan" src="../notation/p0510/expr-9c79db52ced90c.png" alt="原书行内公式" width="519" height="86" style="width:6.106em;height:auto;vertical-align:-0.239em"> 和 <img class="inline-scan" src="../notation/p0510/expr-aac88e557cd00b.png" alt="原书行内公式" width="612" height="86" style="width:7.200em;height:auto;vertical-align:-0.239em"> 处与 <img class="inline-scan" src="../notation/p0510/m003.png" alt="原书行内记号" width="60" height="86" style="width:0.706em;height:auto;vertical-align:-0.264em"> 重合（见图 <img class="inline-scan" src="../notation/p0510/expr-3fdaddf89f25cb.png" alt="原书行内公式" width="151" height="80" style="width:1.776em;height:auto;vertical-align:-0.180em">）。牛顿插值公式 <img class="inline-scan" src="../notation/p0510/m005.png" alt="原书行内记号" width="278" height="89" style="width:3.271em;height:auto;vertical-align:-0.287em"> 给出了该抛物线的方程：

[![原书图文，第 485 页](../../scans/p0510/b004.png)](../../scans/p0510/b004.png)

因此，我们有近似式

[![原书图文，第 485 页](../../scans/p0510/b005.png)](../../scans/p0510/b005.png)

<a id="page-511"></a>

## 第 486 页

[原始扫描页](../../scans/p0511.png)

对于偶数 <img class="inline-scan" src="../../scans/p0511/i001.png" alt="原书行内记号" width="268" height="60" style="width:3.122em;height:auto;vertical-align:-0.023em">，该公式现已通过将所有上述项相加而获得。

[![原书图文，第 486 页](../../scans/p0511/b001.png)](../../scans/p0511/b001.png)

<img class="inline-scan" src="../notation/p0511/expr-21ce080db42a3d.png" alt="原书行内公式" width="393" height="76" style="width:4.579em;height:auto;vertical-align:-0.190em"> 的近似值……，<img class="inline-scan" src="../notation/p0511/expr-77229a06de15c7.png" alt="原书行内公式" width="263" height="63" style="width:3.064em;height:auto;vertical-align:-0.050em"> 或所有条带的面积。

[![原书图文，第 486 页](../../scans/p0511/b002.png)](../../scans/p0511/b002.png)

估算我们近似的精度并不困难。每一重积分法都是通过用易于积分的函数 <img class="inline-scan" src="../../scans/p0511/i006.png" alt="原书行内记号" width="143" height="80" style="width:1.666em;height:auto;vertical-align:-0.198em">（即多项式）来近似区间内的 <img class="inline-scan" src="../notation/p0511/m001.png" alt="原书行内记号" width="461" height="86" style="width:5.371em;height:auto;vertical-align:-0.295em">。因此，可通过估计 <img class="inline-scan" src="../notation/p0511/m002.png" alt="原书行内记号" width="483" height="89" style="width:5.627em;height:auto;vertical-align:-0.283em"> 来获得积分公式的误差估计。在切线公式 <img class="inline-scan" src="../notation/p0511/m003.png" alt="原书行内记号" width="288" height="87" style="width:3.355em;height:auto;vertical-align:-0.308em"> 中，我们在区间 <img class="inline-scan" src="../notation/p0511/m005.png" alt="原书行内记号" width="292" height="82" style="width:3.402em;height:auto;vertical-align:-0.225em"> 内用其在中点 <img class="inline-scan" src="../notation/p0511/m006.png" alt="原书行内记号" width="380" height="84" style="width:4.427em;height:auto;vertical-align:-0.225em"> 处的切线代替了 <img class="inline-scan" src="../notation/p0511/m004.png" alt="原书行内记号" width="152" height="85" style="width:1.771em;height:auto;vertical-align:-0.284em">，即，用

[![原书图文，第 486 页](../../scans/p0511/b003.png)](../../scans/p0511/b003.png)

由带拉格朗日余项的泰勒定理

[![原书图文，第 486 页](../../scans/p0511/b004.png)](../../scans/p0511/b004.png)

其中 <img class="inline-scan" src="../notation/p0511/m007.png" alt="原书行内记号" width="39" height="73" style="width:0.454em;height:auto;vertical-align:-0.120em"> 介于 <img class="inline-scan" src="../notation/p0511/m008.png" alt="原书行内记号" width="45" height="41" style="width:0.524em;height:auto;vertical-align:0.020em"> 与 <img class="inline-scan" src="../notation/p0511/m009.png" alt="原书行内记号" width="325" height="89" style="width:3.786em;height:auto;vertical-align:-0.260em"> 之间。因此，对应于单个条带的误差估计为

[![原书图文，第 486 页](../../scans/p0511/b005.png)](../../scans/p0511/b005.png)

对于切线公式中由各种 <img class="inline-scan" src="../notation/p0511/m010.png" alt="原书行内记号" width="326" height="68" style="width:3.798em;height:auto;vertical-align:-0.050em"> 引起的总误差，我们由此得出其上界。

[![原书图文，第 486 页](../../scans/p0511/b006.png)](../../scans/p0511/b006.png)

<img class="inline-scan" src="../../scans/p0511/i013.png" alt="原书行内记号" width="21" height="31" style="width:0.290em;height:auto;vertical-align:0.221em"> 这是使用近似公式所固有的总误差，即所谓截断误差；在实践中，由于计算过程中的舍入还会产生额外的误差。舍入误差的总效应最可能随着所取步数的增加而增加，即随着 <img class="inline-scan" src="../../scans/p0511/i014.png" alt="原书行内记号" width="53" height="62" style="width:0.731em;height:auto;vertical-align:-0.138em"> 的减小而增加，而截断误差

[![原书图文，第 486 页](../../scans/p0511/b007.png)](../../scans/p0511/b007.png)

<a id="page-512"></a>

## 第 487 页

[原始扫描页](../../scans/p0512.png)

[![原书图文，第 487 页](../../scans/p0512/b001.png)](../../scans/p0512/b001.png)

我们以此推导作为模型，用于估算其他求积公式的误差。在梯形公式 <img class="inline-scan" src="../../scans/p0512/i001.png" alt="原书行内记号" width="95" height="79" style="width:1.175em;height:auto;vertical-align:-0.223em"> 中，我们在区间 <img class="inline-scan" src="../../scans/p0512/i003.png" alt="原书行内记号" width="296" height="85" style="width:3.662em;height:auto;vertical-align:-0.235em"> 内用线性插值多项式来逼近 <img class="inline-scan" src="../notation/p0512/m001.png" alt="原书行内记号" width="153" height="87" style="width:1.893em;height:auto;vertical-align:-0.339em">。

[![原书图文，第 487 页](../../scans/p0512/b002.png)](../../scans/p0512/b002.png)

由插值公式 <img class="inline-scan" src="../notation/p0512/m002.png" alt="原书行内记号" width="721" height="88" style="width:8.920em;height:auto;vertical-align:-0.265em"> 的余项误差估计及 <img class="inline-scan" src="../notation/p0512/m003.png" alt="原书行内记号" width="229" height="74" style="width:2.833em;height:auto;vertical-align:-0.178em"> 可知

[![原书图文，第 487 页](../../scans/p0512/b003.png)](../../scans/p0512/b003.png)

其中 <img class="inline-scan" src="../notation/p0512/m004.png" alt="原书行内记号" width="39" height="73" style="width:0.482em;height:auto;vertical-align:-0.079em"> 介于 <img class="inline-scan" src="../notation/p0512/m005.png" alt="原书行内记号" width="139" height="65" style="width:1.720em;height:auto;vertical-align:-0.265em"> 与 <img class="inline-scan" src="../notation/p0512/m006.png" alt="原书行内记号" width="88" height="64" style="width:1.089em;height:auto;vertical-align:-0.265em"> 之间。因此，误差的绝对值

[![原书图文，第 487 页](../../scans/p0512/b004.png)](../../scans/p0512/b004.png)

在计算 <img class="inline-scan" src="../notation/p0512/m007.png" alt="原书行内记号" width="71" height="85" style="width:0.875em;height:auto;vertical-align:-0.301em"> 时，误差至多为，此时总误差至多为 <img class="inline-scan" src="../../scans/p0512/i008.png" alt="原书行内记号" width="40" height="41" style="width:0.493em;height:auto;vertical-align:-0.025em"> 倍该数量：

[![原书图文，第 487 页](../../scans/p0512/b005.png)](../../scans/p0512/b005.png)

同样的技巧可以应用于辛普森法则 <img class="inline-scan" src="../../scans/p0512/i009.png" alt="原书行内记号" width="114" height="79" style="width:1.410em;height:auto;vertical-align:-0.223em">，其中取 <img class="inline-scan" src="../notation/p0512/m008.png" alt="原书行内记号" width="145" height="86" style="width:1.794em;height:auto;vertical-align:-0.190em"> 为在点 <img class="inline-scan" src="../notation/p0512/m010.png" alt="原书行内记号" width="287" height="66" style="width:3.551em;height:auto;vertical-align:-0.276em"> 上与 <img class="inline-scan" src="../notation/p0512/m009.png" alt="原书行内记号" width="60" height="86" style="width:0.742em;height:auto;vertical-align:-0.276em"> 重合的二次多项式。

[![原书图文，第 487 页](../../scans/p0512/b006.png)](../../scans/p0512/b006.png)

<img class="inline-scan" src="../notation/p0512/expr-21b68ee528fb8d.png" alt="原书行内公式" width="411" height="86" style="width:5.053em;height:auto;vertical-align:-0.251em"> 至 <img class="inline-scan" src="../notation/p0512/expr-94ec735954fbac.png" alt="原书行内公式" width="225" height="83" style="width:2.766em;height:auto;vertical-align:-0.263em"> 的误差为 <img class="inline-scan" src="../notation/p0512/expr-d56901f14a8eea.png" alt="原书行内公式" width="88" height="65" style="width:1.082em;height:auto;vertical-align:-0.030em"> 量级。实际上，然而，误差估计可通过一个数量级加以改进，

[![原书图文，第 487 页](../../scans/p0512/b007.png)](../../scans/p0512/b007.png)

采用一个三次多项式 <img class="inline-scan" src="../notation/p0512/expr-96be3822c5e6e5.png" alt="原书行内公式" width="144" height="87" style="width:1.781em;height:auto;vertical-align:-0.265em">，该多项式在区间 <img class="inline-scan" src="../notation/p0512/m011.png" alt="原书行内记号" width="330" height="85" style="width:4.082em;height:auto;vertical-align:-0.277em"> 内对 <a class="formula-context" data-focus="0.97127,0.01863,0.98307,0.97903" href="../../scans/p0512/b007.png" aria-label="在原书图中定位此式">见原式</a> 的逼近效果优于二次多项式，且仍保持相同的积分值，从而导出对积分 <img class="inline-scan" src="../notation/p0512/m012.png" alt="原书行内记号" width="64" height="61" style="width:0.792em;height:auto;vertical-align:-0.017em"> 的相同逼近公式 <img class="inline-scan" src="../../scans/p0512/i015.png" alt="原书行内记号" width="92" height="79" style="width:1.138em;height:auto;vertical-align:-0.235em">。我们仅使用插值多项式，该多项式在点 <img class="inline-scan" src="../notation/p0512/expr-0a549ddd65c0ab.png" alt="原书行内公式" width="441" height="65" style="width:5.456em;height:auto;vertical-align:-0.240em"> 处与 <img class="inline-scan" src="../notation/p0512/expr-5ce61450019a7c.png" alt="原书行内公式" width="153" height="85" style="width:1.893em;height:auto;vertical-align:-0.215em"> 一致，且对于 <img class="inline-scan" src="../notation/p0512/expr-ae12fab06a0171.png" alt="原书行内公式" width="522" height="90" style="width:6.458em;height:auto;vertical-align:-0.265em">，其形式为

[![原书图文，第 487 页](../../scans/p0512/b008.png)](../../scans/p0512/b008.png)

此处前三项表示与 <img class="inline-scan" src="../notation/p0512/m013.png" alt="原书行内记号" width="60" height="85" style="width:0.742em;height:auto;vertical-align:-0.240em"> 在三点 <img class="inline-scan" src="../notation/p0512/m014.png" alt="原书行内记号" width="466" height="65" style="width:5.765em;height:auto;vertical-align:-0.253em"> 处相符的二次插值多项式。常数 <img class="inline-scan" src="../notation/p0512/m015.png" alt="原书行内记号" width="89" height="80" style="width:1.101em;height:auto;vertical-align:-0.228em"> 需由条件 <img class="inline-scan" src="../notation/p0512/m016.png" alt="原书行内记号" width="532" height="90" style="width:6.581em;height:auto;vertical-align:-0.290em"> 确定。最后一项

[![原书图文，第 487 页](../../scans/p0512/b009.png)](../../scans/p0512/b009.png)

显然，它是 <img class="inline-scan" src="../notation/p0512/m017.png" alt="原书行内记号" width="235" height="67" style="width:2.895em;height:auto;vertical-align:-0.300em"> 的奇函数，因此对 <img class="inline-scan" src="../notation/p0512/expr-636b4ec1aa0521.png" alt="原书行内公式" width="235" height="86" style="width:2.907em;height:auto;vertical-align:-0.264em"> 与 <img class="inline-scan" src="../notation/p0512/expr-864365ec7d91d3.png" alt="原书行内公式" width="257" height="87" style="width:3.179em;height:auto;vertical-align:-0.264em"> 之间的积分没有贡献。对于

<a id="page-513"></a>

## 第 488 页

[原始扫描页](../../scans/p0513.png)

在逼近 <img class="inline-scan" src="../notation/p0513/m001.png" alt="原书行内记号" width="60" height="86" style="width:0.713em;height:auto;vertical-align:-0.265em"> 的误差中，我们则有估计 <img class="inline-scan" src="../notation/p0513/m002.png" alt="原书行内记号" width="300" height="82" style="width:3.564em;height:auto;vertical-align:-0.253em"> [第 475 页](chapter-05.md#page-500)，其中 <img class="inline-scan" src="../notation/p0513/expr-73c03a6c4da0bb.png" alt="原书行内公式" width="207" height="63" style="width:2.459em;height:auto;vertical-align:-0.016em"> 且两个插值点重合。

[![原书图文，第 488 页](../../scans/p0513/b001.png)](../../scans/p0513/b001.png)

由此得到对 <img class="inline-scan" src="../../scans/p0513/i005.png" alt="原书行内记号" width="327" height="82" style="width:3.885em;height:auto;vertical-align:-0.214em"> 计算误差的估计

[![原书图文，第 488 页](../../scans/p0513/b002.png)](../../scans/p0513/b002.png)

因此，对于总误差的估计为

[![原书图文，第 488 页](../../scans/p0513/b003.png)](../../scans/p0513/b003.png)

自然，我们可以通过用更高阶的多项式逼近 <img class="inline-scan" src="../../scans/p0513/i006.png" alt="原书行内记号" width="453" height="84" style="width:5.382em;height:auto;vertical-align:-0.261em"> 中的函数 f(x)，从而获得更高的精度。

举例。我们将这些方法应用于以下计算：

[![原书图文，第 488 页](../../scans/p0513/b004.png)](../../scans/p0513/b004.png)

把区间 1 ≤ x ≤ 2 等分成十份，每份长 h = 1/10，再用梯形公式 (6)，就得到

[![原书图文，第 488 页](../../scans/p0513/b005.png)](../../scans/p0513/b005.png)

由于被积函数图形的凸侧朝向 <i>x</i> 轴，该值过大。

<a id="page-514"></a>

## 第 489 页

[原始扫描页](../../scans/p0514.png)

利用切线规则 <img class="inline-scan" src="../../scans/p0514/i001.png" alt="原书行内记号" width="93" height="79" style="width:1.139em;height:auto;vertical-align:-0.208em">，我们有

[![原书图文，第 489 页](../../scans/p0514/b001.png)](../../scans/p0514/b001.png)

由于曲线的凸性，该值过小。

对于同样的剖分，利用辛普森法则 <img class="inline-scan" src="../../scans/p0514/i002.png" alt="原书行内记号" width="115" height="86" style="width:1.408em;height:auto;vertical-align:-0.220em"> 我们可以得到一个更为精确的结果。我们有

[![原书图文，第 489 页](../../scans/p0514/b002.png)](../../scans/p0514/b002.png)

实际上

[![原书图文，第 489 页](../../scans/p0514/b003.png)](../../scans/p0514/b003.png)

<a id="page-515"></a>

## 第 490 页

[原始扫描页](../../scans/p0515.png)

### 6.2 数值方法的其他例子 {#chapter-06-s2}

<img class="inline-scan" src="../../scans/p0515/i001.png" alt="原书行内记号" width="60" height="42" style="width:0.706em;height:auto;vertical-align:-0.024em"> “误差演算”“误差演算”不过是微分学基本事实的一个数值应用：一个 <img class="inline-scan" src="../../scans/p0515/i002.png" alt="原书行内记号" width="451" height="85" style="width:5.522em;height:auto;vertical-align:-0.269em"> 若在某点附近可微分足够多次，则可用线性函数表示，其误差高于一阶；可用二次函数表示，其误差高于二阶，依此类推。

考虑函数 <img class="inline-scan" src="../notation/p0515/m001.png" alt="原书行内记号" width="323" height="86" style="width:3.955em;height:auto;vertical-align:-0.287em"> 的线性近似。若 <img class="inline-scan" src="../notation/p0515/expr-23c774f8030d6d.png" alt="原书行内公式" width="1205" height="90" style="width:14.755em;height:auto;vertical-align:-0.287em">，则由泰勒定理可得

[![原书图文，第 490 页](../../scans/p0515/b001.png)](../../scans/p0515/b001.png)

其中 <img class="inline-scan" src="../notation/p0515/expr-18a7e46aa62fde.png" alt="原书行内公式" width="864" height="83" style="width:10.580em;height:auto;vertical-align:-0.213em"> 是一个中间值，其精确程度不必更高。若 <img class="inline-scan" src="../../scans/p0515/i004.png" alt="原书行内记号" width="269" height="64" style="width:3.294em;height:auto;vertical-align:0.000em"> 很小，则可得实用的近似值。

[![原书图文，第 490 页](../../scans/p0515/b002.png)](../../scans/p0515/b002.png)

因此，我们将差商替换为与其近似相等的导数，并将 <img class="inline-scan" src="../../scans/p0515/i005.png" alt="原书行内记号" width="42" height="57" style="width:0.514em;height:auto;vertical-align:-0.196em"> 的增量替换为关于 <img class="inline-scan" src="../../scans/p0515/i006.png" alt="原书行内记号" width="61" height="64" style="width:0.747em;height:auto;vertical-align:-0.012em"> 的与其近似相等的线性表达式。这一简单事实以如下方式用于数值计算。假设两个物理量 <img class="inline-scan" src="../../scans/p0515/i007.png" alt="原书行内记号" width="42" height="39" style="width:0.514em;height:auto;vertical-align:0.024em"> 和 y 由关系 <img class="inline-scan" src="../notation/p0515/m002.png" alt="原书行内记号" width="325" height="87" style="width:3.980em;height:auto;vertical-align:-0.299em"> 相关联。随后，我们询问测量 <img class="inline-scan" src="../../scans/p0515/i009.png" alt="原书行内记号" width="42" height="40" style="width:0.513em;height:auto;vertical-align:0.012em"> 的误差对 <img class="inline-scan" src="../../scans/p0515/i010.png" alt="原书行内记号" width="61" height="58" style="width:0.746em;height:auto;vertical-align:-0.208em"> 的确定有何影响。如果不用“真值”<img class="inline-scan" src="../../scans/p0515/i011.png" alt="原书行内记号" width="43" height="39" style="width:0.526em;height:auto;vertical-align:0.012em">，而改用不精确的值 <img class="inline-scan" src="../../scans/p0515/i012.png" alt="原书行内记号" width="226" height="75" style="width:2.767em;height:auto;vertical-align:-0.171em">，那么相应的 <img class="inline-scan" src="../../scans/p0515/i013.png" alt="原书行内记号" width="42" height="57" style="width:0.514em;height:auto;vertical-align:-0.196em"> 的值与

[![原书图文，第 490 页](../../scans/p0515/b003.png)](../../scans/p0515/b003.png)

真值 <img class="inline-scan" src="../notation/p0515/expr-de769e43816ae6.png" alt="原书行内公式" width="305" height="87" style="width:3.727em;height:auto;vertical-align:-0.298em"> 的修正量为 <img class="inline-scan" src="../notation/p0515/expr-09b473419c5583.png" alt="原书行内公式" width="809" height="89" style="width:9.886em;height:auto;vertical-align:-0.298em">；因此，误差近似地由上述关系给出。

我们通过……来举例说明这类线性近似的实用性。

[![原书图文，第 490 页](../../scans/p0515/b004.png)](../../scans/p0515/b004.png)

例。<img class="inline-scan" src="../notation/p0515/m003.png" alt="原书行内记号" width="98" height="81" style="width:1.200em;height:auto;vertical-align:-0.213em"> 在三角形 <img class="inline-scan" src="../notation/p0515/m004.png" alt="原书行内记号" width="306" height="82" style="width:3.747em;height:auto;vertical-align:-0.213em"> 图 <img class="inline-scan" src="../notation/p0515/m005.png" alt="原书行内记号" width="131" height="80" style="width:1.604em;height:auto;vertical-align:-0.201em"> 中，假设边长 <img class="inline-scan" src="../notation/p0515/m006.png" alt="原书行内记号" width="36" height="43" style="width:0.441em;height:auto;vertical-align:-0.005em"> 被精确测量，而角 <img class="inline-scan" src="../../scans/p0515/i017.png" alt="原书行内记号" width="208" height="42" style="width:2.547em;height:auto;vertical-align:0.012em"> 仅测量到误差 <img class="inline-scan" src="../notation/p0515/m007.png" alt="原书行内记号" width="156" height="74" style="width:1.901em;height:auto;vertical-align:-0.090em"> 以内。相应的误差是多少？

[![原书图文，第 490 页](../../scans/p0515/b005.png)](../../scans/p0515/b005.png)

在第三边 <img class="inline-scan" src="../notation/p0515/expr-70373c0c23ed7b.png" alt="原书行内公式" width="1113" height="106" style="width:13.601em;height:auto;vertical-align:-0.175em"> 的值中？

我们有 <img class="inline-scan" src="../../scans/p0515/i019.png" alt="原书行内记号" width="769" height="83" style="width:9.416em;height:auto;vertical-align:-0.208em"> 百分比误差因此为

[![原书图文，第 490 页](../../scans/p0515/b006.png)](../../scans/p0515/b006.png)

<a id="page-516"></a>

## 第 491 页

[原始扫描页](../../scans/p0516.png)

[![原书图文，第 491 页](../../scans/p0516/b001.png)](../../scans/p0516/b001.png)

在特殊情况下，当 <img class="inline-scan" src="../notation/p0516/m001.png" alt="原书行内记号" width="292" height="64" style="width:3.402em;height:auto;vertical-align:-0.040em"> 米、<img class="inline-scan" src="../notation/p0516/m002.png" alt="原书行内记号" width="285" height="65" style="width:3.320em;height:auto;vertical-align:-0.028em"> 米和 <img class="inline-scan" src="../notation/p0516/m003.png" alt="原书行内记号" width="302" height="82" style="width:3.518em;height:auto;vertical-align:-0.168em"> 时，我们有 <img class="inline-scan" src="../notation/p0516/m004.png" alt="原书行内记号" width="646" height="80" style="width:7.526em;height:auto;vertical-align:-0.203em"> 米，因此如果 <img class="inline-scan" src="../notation/p0516/m005.png" alt="原书行内记号" width="107" height="68" style="width:1.247em;height:auto;vertical-align:-0.075em"> 能以 <img class="inline-scan" src="../notation/p0516/m006.png" alt="原书行内记号" width="76" height="63" style="width:0.885em;height:auto;vertical-align:-0.040em"> 秒的精度测量 <img class="inline-scan" src="../notation/p0516/m007.png" alt="原书行内记号" width="129" height="58" style="width:1.503em;height:auto;vertical-align:-0.179em">，也就是说，如果我们发现最坏情况下的误差约为 <a class="formula-context" data-focus="0.45202,0.48341,0.57378,0.52987" href="../../scans/p0516/b001.png" aria-label="在原书图中定位此式">见原式</a> 图 6.3。

<img class="inline-scan" src="../../scans/p0516/i001.png" alt="原书行内记号" width="94" height="79" style="width:1.095em;height:auto;vertical-align:-0.198em"> 以下实例说明了线性化在处理物理问题时的效用。

[![原书图文，第 491 页](../../scans/p0516/b002.png)](../../scans/p0516/b002.png)

实验表明，若金属棒在温度为<img class="inline-scan" src="../notation/p0516/expr-0413acc032a873.png" alt="原书行内公式" width="72" height="69" style="width:0.839em;height:auto;vertical-align:-0.214em">因此，在温度<img class="inline-scan" src="../notation/p0516/expr-804bfd456aeb3b.png" alt="原书行内公式" width="25" height="53" style="width:0.291em;height:auto;vertical-align:-0.015em">其长度将为<img class="inline-scan" src="../notation/p0516/expr-cff844e78011a6.png" alt="原书行内公式" width="741" height="85" style="width:8.633em;height:auto;vertical-align:-0.225em">其中<img class="inline-scan" src="../notation/p0516/m008.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.028em">仅依赖于杆的长度及其构成材料。现在，若一个摆钟在温度 <img class="inline-scan" src="../../scans/p0516/i005.png" alt="原书行内记号" width="72" height="68" style="width:0.839em;height:auto;vertical-align:-0.198em"> 下保持正确时间，当温度升高至 <img class="inline-scan" src="../../scans/p0516/i006.png" alt="原书行内记号" width="100" height="76" style="width:1.165em;height:auto;vertical-align:-0.175em"> 时，它每天将损失多少秒？对于振荡周期 <img class="inline-scan" src="../../scans/p0516/i007.png" alt="原书行内记号" width="129" height="80" style="width:1.503em;height:auto;vertical-align:-0.221em">，我们有（参见 [第 411 页](chapter-04.md#page-436)）。

[![原书图文，第 491 页](../../scans/p0516/b003.png)](../../scans/p0516/b003.png)

因此，若长度的改变为 <img class="inline-scan" src="../../scans/p0516/i009.png" alt="原书行内记号" width="99" height="79" style="width:1.153em;height:auto;vertical-align:-0.151em">，则相应地，振荡周期的改变为

[![原书图文，第 491 页](../../scans/p0516/b004.png)](../../scans/p0516/b004.png)

<a id="page-517"></a>

## 第 492 页

[原始扫描页](../../scans/p0517.png)

[![原书图文，第 492 页](../../scans/p0517/b001.png)](../../scans/p0517/b001.png)

其中 <img class="inline-scan" src="../notation/p0517/expr-4dd48627c8ac23.png" alt="原书行内公式" width="780" height="84" style="width:9.551em;height:auto;vertical-align:-0.201em"> 和 <img class="inline-scan" src="../notation/p0517/expr-05691f9f7341b2.png" alt="原书行内公式" width="611" height="85" style="width:7.482em;height:auto;vertical-align:-0.213em"> 为每振荡损失的时间。每秒损失的时间为 <img class="inline-scan" src="../notation/p0517/m001.png" alt="原书行内记号" width="547" height="87" style="width:6.698em;height:auto;vertical-align:-0.262em">，因此一天内时钟损失 <img class="inline-scan" src="../notation/p0517/m002.png" alt="原书行内记号" width="1137" height="85" style="width:13.922em;height:auto;vertical-align:-0.225em"> 秒。

在此情形以及许多其他情形中，当所考虑之函数为若干因子的乘积时，我们可在求导之前对等式两边取对数，从而简化计算。在此例中，我们有

[![原书图文，第 492 页](../../scans/p0517/b002.png)](../../scans/p0517/b002.png)

求导后，我们有

[![原书图文，第 492 页](../../scans/p0517/b003.png)](../../scans/p0517/b003.png)

将 <img class="inline-scan" src="../notation/p0517/m003.png" alt="原书行内记号" width="192" height="84" style="width:2.351em;height:auto;vertical-align:-0.250em"> 替换为 <img class="inline-scan" src="../notation/p0517/m004.png" alt="原书行内记号" width="228" height="85" style="width:2.792em;height:auto;vertical-align:-0.250em">，便与前述结果一致。

[![原书图文，第 492 页](../../scans/p0517/b004.png)](../../scans/p0517/b004.png)

另一个例子，利用特殊的虚构装置，是经典的，尽管或许已被现代计算机所取代。

[![原书图文，第 492 页](../../scans/p0517/b005.png)](../../scans/p0517/b005.png)

莱布尼茨级数 <a class="formula-context" data-focus="0.27941,0.00000,0.60929,1.00000" href="../../scans/p0517/b005.png" aria-label="在原书图中定位此式">见原式</a> … <img class="inline-scan" src="../notation/p0517/expr-8baba45ac17a4f.png" alt="原书行内公式" width="294" height="80" style="width:3.600em;height:auto;vertical-align:-0.287em"> 第 5.2 节 <img class="inline-scan" src="../../scans/p0517/i001.png" alt="原书行内记号" width="259" height="79" style="width:3.171em;height:auto;vertical-align:-0.294em"> 利用反正切函数的级数，不适合用于计算 <img class="inline-scan" src="../../scans/p0517/i002.png" alt="原书行内记号" width="58" height="45" style="width:0.710em;height:auto;vertical-align:-0.159em">，因为其收敛速度极慢。然而，我们可以通过下述技巧较容易地计算 <img class="inline-scan" src="../../scans/p0517/i003.png" alt="原书行内记号" width="40" height="30" style="width:0.490em;height:auto;vertical-align:0.024em">。如果，在正切的加法公式中，

[![原书图文，第 492 页](../../scans/p0517/b006.png)](../../scans/p0517/b006.png)

我们引入反函数 <img class="inline-scan" src="../notation/p0517/m005.png" alt="原书行内记号" width="950" height="72" style="width:11.633em;height:auto;vertical-align:-0.176em">，我们得到公式

[![原书图文，第 492 页](../../scans/p0517/b007.png)](../../scans/p0517/b007.png)

现在，选取 <img class="inline-scan" src="../notation/p0517/m006.png" alt="原书行内记号" width="38" height="39" style="width:0.465em;height:auto;vertical-align:0.007em"> 和 <img class="inline-scan" src="../notation/p0517/m007.png" alt="原书行内记号" width="33" height="39" style="width:0.404em;height:auto;vertical-align:0.007em"> 使得 <img class="inline-scan" src="../notation/p0517/m008.png" alt="原书行内记号" width="716" height="75" style="width:8.767em;height:auto;vertical-align:-0.189em"> 成立，从而在右端得到数值 <img class="inline-scan" src="../notation/p0517/m009.png" alt="原书行内记号" width="105" height="75" style="width:1.286em;height:auto;vertical-align:-0.201em">；若 <img class="inline-scan" src="../notation/p0517/m010.png" alt="原书行内记号" width="38" height="40" style="width:0.465em;height:auto;vertical-align:-0.030em"> 和 <img class="inline-scan" src="../notation/p0517/m011.png" alt="原书行内记号" width="33" height="40" style="width:0.404em;height:auto;vertical-align:-0.030em"> 为小量，则我们可以通过已知级数轻易计算左端。例如，若像欧拉那样设定 <img class="inline-scan" src="../notation/p0517/expr-e97661be064a48.png" alt="原书行内公式" width="442" height="80" style="width:5.412em;height:auto;vertical-align:-0.200em">，则我们得到

[![原书图文，第 492 页](../../scans/p0517/b008.png)](../../scans/p0517/b008.png)

如果我们进一步注意到 <a class="formula-context" data-focus="0.33537,0.74246,0.37262,0.91319" href="../../scans/p0517/b008.png" aria-label="在原书图中定位此式">见原式</a> : <a class="formula-context" data-focus="0.43956,0.74246,0.49262,0.91319" href="../../scans/p0517/b008.png" aria-label="在原书图中定位此式">见原式</a> '

<a id="page-518"></a>

## 第 493 页

[原始扫描页](../../scans/p0518.png)

我们有 <a class="formula-context" data-focus="0.11949,0.00863,0.55512,0.11037" href="../../scans/p0518/b001.png" aria-label="在原书图中定位此式">见原式</a>，因此由 <img class="inline-scan" src="../notation/p0518/expr-dbe1029a39170a.png" alt="原书行内公式" width="107" height="73" style="width:1.294em;height:auto;vertical-align:-0.197em"> 可知

[![原书图文，第 493 页](../../scans/p0518/b001.png)](../../scans/p0518/b001.png)

利用此公式，维加计算了从 <img class="inline-scan" src="../notation/p0518/m001.png" alt="原书行内记号" width="42" height="32" style="width:0.504em;height:auto;vertical-align:-0.016em"> 位到 <img class="inline-scan" src="../notation/p0518/m002.png" alt="原书行内记号" width="109" height="58" style="width:1.308em;height:auto;vertical-align:-0.064em"> 位的数值。

借助方程 <a class="formula-context" data-focus="0.41795,0.47770,0.66365,0.58027" href="../../scans/p0518/b001.png" aria-label="在原书图中定位此式">见原式</a>，我们进一步得到或：此展开式对于通过级数计算 <img class="inline-scan" src="../../scans/p0518/i001.png" alt="原书行内记号" width="41" height="30" style="width:0.492em;height:auto;vertical-align:0.012em"> 极为有用。

[![原书图文，第 493 页](../../scans/p0518/b002.png)](../../scans/p0518/b002.png)

<img class="inline-scan" src="../notation/p0518/expr-e63abceb9aa303.png" alt="原书行内公式" width="1018" height="78" style="width:12.216em;height:auto;vertical-align:-0.197em"> …；因为若将 <img class="inline-scan" src="../notation/p0518/expr-750e0d5330eb5b.png" alt="原书行内公式" width="42" height="38" style="width:0.504em;height:auto;vertical-align:-0.005em"> 替换为 <img class="inline-scan" src="../notation/p0518/expr-f4392e5e60eaeb.png" alt="原书行内公式" width="61" height="82" style="width:0.732em;height:auto;vertical-align:-0.257em"> 或 1，我们便能用极少的项获得很高的精度，因为各项迅速减小。

对这类巧妙却人为的运算不特别感兴趣的读者，或许仅满足于理解其原理即可。

<img class="inline-scan" src="../notation/p0518/m003.png" alt="原书行内记号" width="96" height="64" style="width:1.129em;height:auto;vertical-align:-0.040em"> 对数计算 为了进行对数的数值计算，我们将对数级数 <img class="inline-scan" src="../notation/p0518/m005.png" alt="原书行内记号" width="576" height="87" style="width:6.912em;height:auto;vertical-align:-0.304em"> 进行变换。

[![原书图文，第 493 页](../../scans/p0518/b003.png)](../../scans/p0518/b003.png)

其中 <img class="inline-scan" src="../notation/p0518/m006.png" alt="原书行内记号" width="399" height="76" style="width:4.788em;height:auto;vertical-align:-0.160em"> 通过代换

[![原书图文，第 493 页](../../scans/p0518/b004.png)](../../scans/p0518/b004.png)

进入级数

[![原书图文，第 493 页](../../scans/p0518/b005.png)](../../scans/p0518/b005.png)

其中 <img class="inline-scan" src="../notation/p0518/expr-d4baae3340ab2a.png" alt="原书行内公式" width="432" height="88" style="width:5.184em;height:auto;vertical-align:-0.293em"> 或 <img class="inline-scan" src="../notation/p0518/expr-9372f11c2e45c7.png" alt="原书行内公式" width="264" height="87" style="width:3.168em;height:auto;vertical-align:-0.281em">如果 <img class="inline-scan" src="../notation/p0518/expr-759f20df81cd29.png" alt="原书行内公式" width="53" height="65" style="width:0.636em;height:auto;vertical-align:-0.281em"> 是整数且 <a class="formula-context" data-focus="0.79528,0.82444,0.88116,0.99957" href="../../scans/p0518/b005.png" aria-label="在原书图中定位此式">见原式</a> 可以分解为更小的整数因子（例如，如果 <img class="inline-scan" src="../../scans/p0518/i006.png" alt="原书行内记号" width="207" height="82" style="width:2.484em;height:auto;vertical-align:-0.264em"> 是偶数），那么这一级数通过更小的整数的对数以及一个项衰减极快、因此仅用少数几项即可计算其和足够精确的级数，来表达 <img class="inline-scan" src="../../scans/p0518/i007.png" alt="原书行内记号" width="50" height="62" style="width:0.600em;height:auto;vertical-align:-0.240em"> 的对数。因此，我们可以依次计算任意素数的对数，进而计算任意数的对数，前提是已经计算出 <img class="inline-scan" src="../../scans/p0518/i008.png" alt="原书行内记号" width="175" height="82" style="width:2.100em;height:auto;vertical-align:-0.252em"> 的值（例如，通过其积分）。

[![原书图文，第 493 页](../../scans/p0518/b006.png)](../../scans/p0518/b006.png)

表示，如 [第 489 页](chapter-06.md#page-514) 所述。

<a id="page-519"></a>

## 第 494 页

[原始扫描页](../../scans/p0519.png)

这一确定 <img class="inline-scan" src="../../scans/p0519/i001.png" alt="原书行内记号" width="178" height="82" style="width:2.136em;height:auto;vertical-align:-0.276em"> 的精度，较之由余项的一般公式，更易于通过几何级数来估计。对于级数的余项 <img class="inline-scan" src="../../scans/p0519/i002.png" alt="原书行内记号" width="96" height="79" style="width:1.152em;height:auto;vertical-align:-0.264em">，即指在项 <img class="inline-scan" src="../notation/p0519/m001.png" alt="原书行内记号" width="490" height="87" style="width:5.880em;height:auto;vertical-align:-0.304em"> 之后的所有项之和，我们有

[![原书图文，第 494 页](../../scans/p0519/b001.png)](../../scans/p0519/b001.png)

并且该公式立即给出了误差的所需估计。

[![原书图文，第 494 页](../../scans/p0519/b002.png)](../../scans/p0519/b002.png)

让我们以计算 <img class="inline-scan" src="../notation/p0519/m002.png" alt="原书行内记号" width="188" height="80" style="width:2.256em;height:auto;vertical-align:-0.305em"> 为例（假设 <img class="inline-scan" src="../notation/p0519/m003.png" alt="原书行内记号" width="168" height="80" style="width:2.016em;height:auto;vertical-align:-0.317em"> 和 <img class="inline-scan" src="../../scans/p0519/i003.png" alt="原书行内记号" width="158" height="79" style="width:1.896em;height:auto;vertical-align:-0.276em"> 已数值求出），利用级数的前四项。我们有

[![原书图文，第 494 页](../../scans/p0519/b003.png)](../../scans/p0519/b003.png)

因此，误差的估计给出

[![原书图文，第 494 页](../../scans/p0519/b004.png)](../../scans/p0519/b004.png)

然而，我们注意到，我们相加的这四个数中的每一个，其精度仅达到 <img class="inline-scan" src="../../scans/p0519/i004.png" alt="原书行内记号" width="308" height="73" style="width:3.696em;height:auto;vertical-align:-0.168em"> 的误差范围内，因此计算所得的 <img class="inline-scan" src="../../scans/p0519/i005.png" alt="原书行内记号" width="156" height="78" style="width:1.872em;height:auto;vertical-align:-0.276em"> 的末位可能错误 <img class="inline-scan" src="../../scans/p0519/i006.png" alt="原书行内记号" width="55" height="56" style="width:0.660em;height:auto;vertical-align:-0.012em">。事实上，末位也是正确的。

### 6.3 方程的数值解法 {#chapter-06-s3}

关于方程 <img class="inline-scan" src="../notation/p0519/m004.png" alt="原书行内记号" width="340" height="87" style="width:4.080em;height:auto;vertical-align:-0.293em"> 的数值解法，我们补充几点说明：此处 <img class="inline-scan" src="../notation/p0519/m005.png" alt="原书行内记号" width="152" height="85" style="width:1.824em;height:auto;vertical-align:-0.257em"> 不必为多项式。我们从某个根的一个初步近似值 <img class="inline-scan" src="../../scans/p0519/i009.png" alt="原书行内记号" width="68" height="57" style="width:0.816em;height:auto;vertical-align:-0.192em"> 出发，随后改进这一近似。关于根的初次近似是如何选取的，以及该近似有多精确，可以暂且不论。例如，我们可以取一个粗略的猜测，或者更好些，从……获得初次近似。

[![原书图文，第 494 页](../../scans/p0519/b005.png)](../../scans/p0519/b005.png)

当然，我们只关心 <img class="inline-scan" src="../notation/p0519/expr-41d629c8eb4f11.png" alt="原书行内公式" width="292" height="77" style="width:4.122em;height:auto;vertical-align:-0.301em"> 实根的确定。

<a id="page-520"></a>

## 第 495 页

[原始扫描页](../../scans/p0520.png)

函数 <img class="inline-scan" src="../../scans/p0520/i001.png" alt="原书行内记号" width="321" height="84" style="width:3.740em;height:auto;vertical-align:-0.268em"> 的图像与 <i>x</i> 轴的交点即所求的根。

然后，我们尝试通过一个过程或映射来改进近似，该过程将值 <img class="inline-scan" src="../../scans/p0520/i003.png" alt="原书行内记号" width="69" height="58" style="width:0.804em;height:auto;vertical-align:-0.210em"> 映射为“二次近似”，并重复此过程。数值求解 <img class="inline-scan" src="../../scans/p0520/i004.png" alt="原书行内记号" width="632" height="86" style="width:7.363em;height:auto;vertical-align:-0.268em"> 即反复执行此类连续近似（或者说“迭代”该过程），期望迭代值 <img class="inline-scan" src="../notation/p0520/m001.png" alt="原书行内记号" width="337" height="60" style="width:3.926em;height:auto;vertical-align:-0.213em">、<img class="inline-scan" src="../notation/p0520/m002.png" alt="原书行内记号" width="78" height="60" style="width:0.909em;height:auto;vertical-align:-0.225em"> 收敛至根。我们将考察各种此类方法，并简要讨论其精度。

[![原书图文，第 495 页](../../scans/p0520/b001.png)](../../scans/p0520/b001.png)

**a. 牛顿法**

**方法说明**　牛顿迭代法基于微分学的一个基本思想，即在切点的邻近用切线代替曲线。设 x₀ 是方程 f(x) = 0 的根 ξ 的第一个近似值。考虑函数 y = f(x) 图像上坐标为 x = x₀，y = f(x₀) 的点。为了更准确地求出曲线与 x 轴 的交点 ξ，我们作曲线在 x = x₀，y = f(x₀) 处的切线，求出它与 x 轴 的交点 x₁。该交点的横坐标 x₁ 是方程的根 ξ 的一个新近似值，在适当条件下比 x₀ 更准确。

[![原书图文，第 495 页](../../scans/p0520/b002.png)](../../scans/p0520/b002.png)

从图 6.4 立即得到下式，并由此得到新的近似值。

[![原书图文，第 495 页](../../scans/p0520/b003.png)](../../scans/p0520/b003.png)

以 <img class="inline-scan" src="../../scans/p0520/i019.png" alt="原书行内记号" width="68" height="57" style="width:0.792em;height:auto;vertical-align:-0.210em"> 作为近似值，我们重复该过程以求得 <img class="inline-scan" src="../notation/p0520/m007.png" alt="原书行内记号" width="767" height="89" style="width:8.936em;height:auto;vertical-align:-0.249em">，依此类推。

这一过程的实用性主要取决于曲线 <img class="inline-scan" src="../notation/p0520/m008.png" alt="原书行内记号" width="323" height="86" style="width:3.763em;height:auto;vertical-align:-0.273em"> 的性质。在图 <img class="inline-scan" src="../../scans/p0520/i023.png" alt="原书行内记号" width="104" height="62" style="width:1.212em;height:auto;vertical-align:0.000em"> 所示的情形中，逐次逼近 <img class="inline-scan" src="../notation/p0520/m009.png" alt="原书行内记号" width="78" height="61" style="width:0.909em;height:auto;vertical-align:-0.226em"> 以不断提高的精度收敛于所需的

[![原书图文，第 495 页](../../scans/p0520/b004.png)](../../scans/p0520/b004.png)

然而，图 <img class="inline-scan" src="../../scans/p0520/i024.png" alt="原书行内记号" width="99" height="62" style="width:1.153em;height:auto;vertical-align:-0.023em"> 表明，若对初值 <img class="inline-scan" src="../../scans/p0520/i025.png" alt="原书行内记号" width="88" height="60" style="width:1.025em;height:auto;vertical-align:-0.210em"> 作合理的选取，我们的构造未必能收敛到所需的根。因此，有必要一般地考察牛顿法在何种情形下能提供对方程解的有用近似。

<a id="page-521"></a>

## 第 496 页

[原始扫描页](../../scans/p0521.png)

[![原书图文，第 496 页](../../scans/p0521/b001.png)](../../scans/p0521/b001.png)

图 6.4　牛顿近似法。

图 6.5。

牛顿法的二次收敛性 假设在根的 <img class="inline-scan" src="../notation/p0521/m001.png" alt="原书行内记号" width="39" height="74" style="width:0.454em;height:auto;vertical-align:-0.133em"> 附近的一个足够宽的区间内，二阶导数 <img class="inline-scan" src="../../scans/p0521/i002.png" alt="原书行内记号" width="186" height="86" style="width:2.167em;height:auto;vertical-align:-0.256em"> 不是“太大”，而一阶导数 <img class="inline-scan" src="../../scans/p0521/i003.png" alt="原书行内记号" width="179" height="87" style="width:2.085em;height:auto;vertical-align:-0.268em"> 不是“太小”，那么关于牛顿近似的主要事实是

[![原书图文，第 496 页](../../scans/p0521/b002.png)](../../scans/p0521/b002.png)

那些相继的“误差”

<a id="page-522"></a>

## 第 497 页

[原始扫描页](../../scans/p0522.png)

[![原书图文，第 497 页](../../scans/p0522/b001.png)](../../scans/p0522/b001.png)

二次收敛于零，即满足 <img class="inline-scan" src="../../scans/p0522/i001.png" alt="原书行内记号" width="466" height="83" style="width:5.564em;height:auto;vertical-align:-0.239em">，其中 <img class="inline-scan" src="../../scans/p0522/i002.png" alt="原书行内记号" width="69" height="58" style="width:0.828em;height:auto;vertical-align:-0.240em"> 为固定常数。这表明收敛速度极快；若将不等式改写为 <img class="inline-scan" src="../../scans/p0522/i004.png" alt="原书行内记号" width="563" height="83" style="width:6.756em;height:auto;vertical-align:-0.228em"> 的形式，则意味着，对于

[![原书图文，第 497 页](../../scans/p0522/b002.png)](../../scans/p0522/b002.png)

例如，当 <img class="inline-scan" src="../notation/p0522/expr-f922af70bebe2a.png" alt="原书行内公式" width="467" height="84" style="width:5.604em;height:auto;vertical-align:-0.256em"> 成立时，我们有 <img class="inline-scan" src="../notation/p0522/expr-ea7b022a0951d7.png" alt="原书行内公式" width="584" height="85" style="width:7.008em;height:auto;vertical-align:-0.256em">，即 <img class="inline-scan" src="../../scans/p0522/i005.png" alt="原书行内记号" width="128" height="61" style="width:1.536em;height:auto;vertical-align:-0.252em"> 中“有效数字”的个数在每一步都翻倍。

二次收敛性的证明是直接的。从关系式 <img class="inline-scan" src="../notation/p0522/expr-c80656ae4414d0.png" alt="原书行内公式" width="888" height="91" style="width:10.656em;height:auto;vertical-align:-0.257em"> 和 <a class="formula-context" data-focus="0.55633,0.00748,0.68174,0.27848" href="../../scans/p0522/b003.png" aria-label="在原书图中定位此式">见原式</a> 我们可以得出

[![原书图文，第 497 页](../../scans/p0522/b003.png)](../../scans/p0522/b003.png)

由泰勒公式

[![原书图文，第 497 页](../../scans/p0522/b004.png)](../../scans/p0522/b004.png)

其中 <img class="inline-scan" src="../notation/p0522/m001.png" alt="原书行内记号" width="44" height="62" style="width:0.528em;height:auto;vertical-align:-0.257em"> 介于 <img class="inline-scan" src="../notation/p0522/m002.png" alt="原书行内记号" width="40" height="73" style="width:0.480em;height:auto;vertical-align:-0.125em"> 与 <img class="inline-scan" src="../notation/p0522/m003.png" alt="原书行内记号" width="99" height="62" style="width:1.188em;height:auto;vertical-align:-0.245em"> 之间。因此，为建立收敛性，我们假设 <img class="inline-scan" src="../../scans/p0522/i006.png" alt="原书行内记号" width="77" height="68" style="width:0.924em;height:auto;vertical-align:-0.324em"> 已经属于一个固定的区间 <img class="inline-scan" src="../notation/p0522/expr-bf8959f2ec4bcf.png" alt="原书行内公式" width="702" height="80" style="width:8.424em;height:auto;vertical-align:-0.149em">，在此区间内 <img class="inline-scan" src="../notation/p0522/expr-d5975e142f563d.png" alt="原书行内公式" width="123" height="89" style="width:1.476em;height:auto;vertical-align:-0.257em"> 取得最大值 <img class="inline-scan" src="../notation/p0522/expr-2e3e785637725b.png" alt="原书行内公式" width="128" height="77" style="width:1.536em;height:auto;vertical-align:-0.173em"> <a class="formula-context" data-focus="0.01230,0.19789,0.05845,0.40032" href="../../scans/p0522/b005.png" aria-label="在原书图中定位此式">见原式</a>，<img class="inline-scan" src="../notation/p0522/expr-c89bd99c20f203.png" alt="原书行内公式" width="112" height="58" style="width:1.344em;height:auto;vertical-align:-0.185em"> 取得正的最小值，并且 <img class="inline-scan" src="../notation/p0522/expr-0c6788e9fff514.png" alt="原书行内公式" width="38" height="65" style="width:0.456em;height:auto;vertical-align:-0.005em"> 如此小，使得 <img class="inline-scan" src="../notation/p0522/expr-84a5444851dba0.png" alt="原书行内公式" width="493" height="84" style="width:5.916em;height:auto;vertical-align:-0.173em"> 成立。将 <img class="inline-scan" src="../notation/p0522/expr-84cbfc8c9bec69.png" alt="原书行内公式" width="445" height="85" style="width:5.340em;height:auto;vertical-align:-0.197em"> 代入，我们得到 <a class="formula-context" data-focus="0.64354,0.40437,0.74662,0.60680" href="../../scans/p0522/b005.png" aria-label="在原书图中定位此式">见原式</a>，并

[![原书图文，第 497 页](../../scans/p0522/b005.png)](../../scans/p0522/b005.png)

首先，该不等式表明 <img class="inline-scan" src="../../scans/p0522/i007.png" alt="原书行内记号" width="146" height="62" style="width:1.752em;height:auto;vertical-align:-0.252em"> 再次属于由 <img class="inline-scan" src="../notation/p0522/m005.png" alt="原书行内记号" width="39" height="73" style="width:0.468em;height:auto;vertical-align:-0.137em"> 定义的同一个 <img class="inline-scan" src="../notation/p0522/m004.png" alt="原书行内记号" width="560" height="87" style="width:6.720em;height:auto;vertical-align:-0.293em">，因此论证可以重复进行。因此，如果只有 <img class="inline-scan" src="../notation/p0522/m006.png" alt="原书行内记号" width="70" height="60" style="width:0.840em;height:auto;vertical-align:-0.221em"> 位于 <img class="inline-scan" src="../notation/p0522/m008.png" alt="原书行内记号" width="58" height="76" style="width:0.696em;height:auto;vertical-align:-0.173em"> 的 <img class="inline-scan" src="../notation/p0522/m007.png" alt="原书行内记号" width="560" height="86" style="width:6.720em;height:auto;vertical-align:-0.269em"> 中，那么随后的所有 <img class="inline-scan" src="../../scans/p0522/i011.png" alt="原书行内记号" width="77" height="59" style="width:0.924em;height:auto;vertical-align:-0.216em"> 也将如此。由 <img class="inline-scan" src="../../scans/p0522/i012.png" alt="原书行内记号" width="545" height="84" style="width:6.540em;height:auto;vertical-align:-0.228em"> 可推出 <img class="inline-scan" src="../notation/p0522/m009.png" alt="原书行内记号" width="570" height="88" style="width:6.840em;height:auto;vertical-align:-0.257em"> 成立，这意味着 <img class="inline-scan" src="../../scans/p0522/i014.png" alt="原书行内记号" width="244" height="80" style="width:2.928em;height:auto;vertical-align:-0.252em"> 或 <img class="inline-scan" src="../../scans/p0522/i015.png" alt="原书行内记号" width="272" height="78" style="width:3.264em;height:auto;vertical-align:-0.228em">；此外，误差将满足二次衰减律 <img class="inline-scan" src="../../scans/p0522/i016.png" alt="原书行内记号" width="537" height="82" style="width:6.444em;height:auto;vertical-align:-0.228em">。因此，显然牛顿法将为我们提供一个序列 <img class="inline-scan" src="../../scans/p0522/i017.png" alt="原书行内记号" width="77" height="59" style="width:0.924em;height:auto;vertical-align:-0.240em">，该序列一定

[![原书图文，第 497 页](../../scans/p0522/b006.png)](../../scans/p0522/b006.png)

收敛于解 <img class="inline-scan" src="../notation/p0522/expr-79b1321addb3b9.png" alt="原书行内公式" width="40" height="73" style="width:0.480em;height:auto;vertical-align:-0.149em">，前提是 <img class="inline-scan" src="../notation/p0522/expr-68fa3b22a6bafa.png" alt="原书行内公式" width="79" height="89" style="width:0.948em;height:auto;vertical-align:-0.305em"> 和 <img class="inline-scan" src="../notation/p0522/expr-70fb0dfdf48edd.png" alt="原书行内公式" width="89" height="89" style="width:1.068em;height:auto;vertical-align:-0.305em"> 存在，且在 <img class="inline-scan" src="../notation/p0522/m010.png" alt="原书行内记号" width="58" height="76" style="width:0.696em;height:auto;vertical-align:-0.161em"> 附近连续，<img class="inline-scan" src="../notation/p0522/m011.png" alt="原书行内记号" width="361" height="89" style="width:4.332em;height:auto;vertical-align:-0.281em"> 成立，且 <img class="inline-scan" src="../notation/p0522/m012.png" alt="原书行内记号" width="71" height="60" style="width:0.852em;height:auto;vertical-align:-0.221em"> 已足够接近 <img class="inline-scan" src="../../scans/p0522/i020.png" alt="原书行内记号" width="158" height="71" style="width:1.896em;height:auto;vertical-align:-0.120em">。逼近的二次特性往往是牛顿法相对于其他方法的一个显著优势（参见 [第 503 页](chapter-06.md#page-528)）。

[![原书图文，第 497 页](../../scans/p0522/b007.png)](../../scans/p0522/b007.png)

<img class="inline-scan" src="../../scans/p0522/i022.png" alt="原书行内记号" width="97" height="62" style="width:1.141em;height:auto;vertical-align:0.000em"> 假设法牛顿法是较旧方法“假设法”的极限情况，在该方法中，割线代替切线。假设我们已知在所需与 <i>x</i> 轴相交点附近的两个点 <img class="inline-scan" src="../notation/p0522/m013.png" alt="原书行内记号" width="236" height="82" style="width:2.832em;height:auto;vertical-align:-0.208em"> 和 <img class="inline-scan" src="../notation/p0522/m014.png" alt="原书行内记号" width="236" height="81" style="width:2.832em;height:auto;vertical-align:-0.196em">。如果我们用连接这两点的割线代替曲线，则该割线与

<a id="page-523"></a>

## 第 498 页

[原始扫描页](../../scans/p0523.png)

[![原书图文，第 498 页](../../scans/p0523/b001.png)](../../scans/p0523/b001.png)

图 6.6　试位法。

与 <i>x</i> 轴的割线可以是对方程所需 <img class="inline-scan" src="../notation/p0523/m001.png" alt="原书行内记号" width="174" height="68" style="width:2.128em;height:auto;vertical-align:-0.042em"> 的改进近似。对于交点的横坐标 <img class="inline-scan" src="../notation/p0523/m002.png" alt="原书行内记号" width="39" height="72" style="width:0.477em;height:auto;vertical-align:-0.127em">，我们有（图 <img class="inline-scan" src="../../scans/p0523/i006.png" alt="原书行内记号" width="128" height="79" style="width:1.567em;height:auto;vertical-align:-0.208em">）

[![原书图文，第 498 页](../../scans/p0523/b002.png)](../../scans/p0523/b002.png)

从而导出

[![原书图文，第 498 页](../../scans/p0523/b003.png)](../../scans/p0523/b003.png)

或该公式通过由 <img class="inline-scan" src="../notation/p0523/m004.png" alt="原书行内记号" width="72" height="61" style="width:0.882em;height:auto;vertical-align:-0.238em"> 和 <img class="inline-scan" src="../notation/p0523/m005.png" alt="原书行内记号" width="89" height="58" style="width:1.090em;height:auto;vertical-align:-0.189em"> 确定进一步的近似 <img class="inline-scan" src="../notation/p0523/m003.png" alt="原书行内记号" width="38" height="73" style="width:0.465em;height:auto;vertical-align:-0.152em">，构成了假位法。当函数值一正一负时（如图 <img class="inline-scan" src="../notation/p0523/m006.png" alt="原书行内记号" width="121" height="76" style="width:1.482em;height:auto;vertical-align:-0.163em"> 所示），该公式非常有用，其中

[![原书图文，第 498 页](../../scans/p0523/b004.png)](../../scans/p0523/b004.png)

<img class="inline-scan" src="../../scans/p0523/i010.png" alt="原书行内记号" width="20" height="29" style="width:0.273em;height:auto;vertical-align:0.259em"> 这本质上就是线性插值法应用于反函数。

<a id="page-524"></a>

## 第 499 页

[原始扫描页](../../scans/p0524.png)

牛顿近似公式作为 <img class="inline-scan" src="../../scans/p0524/i001.png" alt="原书行内记号" width="281" height="58" style="width:3.274em;height:auto;vertical-align:-0.163em"> 的分母在公式 <img class="inline-scan" src="../../scans/p0524/i002.png" alt="原书行内记号" width="133" height="80" style="width:1.550em;height:auto;vertical-align:-0.186em"> 右侧第二项中的极限情形，当 <img class="inline-scan" src="../notation/p0524/m002.png" alt="原书行内记号" width="70" height="59" style="width:0.816em;height:auto;vertical-align:-0.202em"> 趋于 <img class="inline-scan" src="../../scans/p0524/i004.png" alt="原书行内记号" width="87" height="59" style="width:1.014em;height:auto;vertical-align:-0.198em"> 时趋于 <img class="inline-scan" src="../notation/p0524/m001.png" alt="原书行内记号" width="208" height="88" style="width:2.423em;height:auto;vertical-align:-0.272em">。虽然假位法可被视为比牛顿法更初等，但后者具有极大的便利之处：仅需一个 <img class="inline-scan" src="../../scans/p0524/i005.png" alt="原书行内记号" width="41" height="40" style="width:0.478em;height:auto;vertical-align:0.012em"> 的值作为初始近似，而无需两个。

[![原书图文，第 499 页](../../scans/p0524/b001.png)](../../scans/p0524/b001.png)

<img class="inline-scan" src="../../scans/p0524/i006.png" alt="原书行内记号" width="55" height="42" style="width:0.647em;height:auto;vertical-align:-0.012em"> 迭代法与迭代方案。现在，我们转向一种求解方程的广泛方案，该方程写作如下形式

[![原书图文，第 499 页](../../scans/p0524/b002.png)](../../scans/p0524/b002.png)

其中 <img class="inline-scan" src="../notation/p0524/m003.png" alt="原书行内记号" width="50" height="86" style="width:0.583em;height:auto;vertical-align:-0.238em"> 是一个连续且导数连续的函数。形如 <img class="inline-scan" src="../../scans/p0524/i008.png" alt="原书行内记号" width="318" height="84" style="width:3.705em;height:auto;vertical-align:-0.280em"> 的方程的解可以归结为

[![原书图文，第 499 页](../../scans/p0524/b003.png)](../../scans/p0524/b003.png)

<img class="inline-scan" src="../notation/p0524/expr-261c65ec8a5e42.png" alt="原书行内公式" width="313" height="87" style="width:3.622em;height:auto;vertical-align:-0.213em"> 若将 <img class="inline-scan" src="../notation/p0524/expr-6c252e85874836.png" alt="原书行内公式" width="703" height="92" style="width:8.135em;height:auto;vertical-align:-0.294em"> 代入，其中 <img class="inline-scan" src="../notation/p0524/expr-fc6a61efdc68fe.png" alt="原书行内公式" width="131" height="80" style="width:1.516em;height:auto;vertical-align:-0.201em"> 为任意非零函数。

在特别具有启发性的迭代方法中，我们再次从一个适当选取的初始逼近值 <img class="inline-scan" src="../../scans/p0524/i009.png" alt="原书行内记号" width="68" height="59" style="width:0.792em;height:auto;vertical-align:-0.210em"> 出发，然后通过下述条件确定一个值序列 <img class="inline-scan" src="../../scans/p0524/i010.png" alt="原书行内记号" width="445" height="57" style="width:5.184em;height:auto;vertical-align:-0.186em">：

[![原书图文，第 499 页](../../scans/p0524/b004.png)](../../scans/p0524/b004.png)

如果这个“迭代”序列 <img class="inline-scan" src="../notation/p0524/m004.png" alt="原书行内记号" width="79" height="61" style="width:0.920em;height:auto;vertical-align:-0.248em"> 收敛于一个极限 <img class="inline-scan" src="../notation/p0524/m005.png" alt="原书行内记号" width="59" height="77" style="width:0.687em;height:auto;vertical-align:-0.179em">，那么 <img class="inline-scan" src="../notation/p0524/m006.png" alt="原书行内记号" width="303" height="87" style="width:3.530em;height:auto;vertical-align:-0.248em"> 就是方程的一个解，因为此时 <img class="inline-scan" src="../notation/p0524/m007.png" alt="原书行内记号" width="447" height="86" style="width:5.208em;height:auto;vertical-align:-0.272em"> 和 <img class="inline-scan" src="../notation/p0524/m008.png" alt="原书行内记号" width="585" height="87" style="width:6.816em;height:auto;vertical-align:-0.248em"> 成立，这是由于函数 <img class="inline-scan" src="../../scans/p0524/i011.png" alt="原书行内记号" width="67" height="90" style="width:0.781em;height:auto;vertical-align:-0.245em"> 的连续性。在迭代过程中，序列 <img class="inline-scan" src="../notation/p0524/m009.png" alt="原书行内记号" width="78" height="63" style="width:0.909em;height:auto;vertical-align:-0.249em"> 在非常一般的条件下收敛于解：若第一次近似 <img class="inline-scan" src="../notation/p0524/m010.png" alt="原书行内记号" width="72" height="60" style="width:0.839em;height:auto;vertical-align:-0.226em"> 位于关于解 <img class="inline-scan" src="../notation/p0524/m012.png" alt="原书行内记号" width="58" height="77" style="width:0.676em;height:auto;vertical-align:-0.191em"> 的区间 <img class="inline-scan" src="../notation/p0524/m011.png" alt="原书行内记号" width="363" height="66" style="width:4.229em;height:auto;vertical-align:-0.051em"> 内，且

[![原书图文，第 499 页](../../scans/p0524/b005.png)](../../scans/p0524/b005.png)

设有一个常数 <img class="inline-scan" src="../notation/p0524/expr-25b7649827c5ae.png" alt="原书行内公式" width="227" height="83" style="width:2.645em;height:auto;vertical-align:-0.238em">，则 <img class="inline-scan" src="../notation/p0524/expr-a893a444a4809b.png" alt="原书行内公式" width="79" height="61" style="width:0.920em;height:auto;vertical-align:-0.203em"> 收敛于 <a class="formula-context" data-focus="0.62907,0.84711,0.65019,1.00000" href="../../scans/p0524/b005.png" aria-label="在原书图中定位此式">见原式</a>。假设 <img class="inline-scan" src="../../scans/p0524/i013.png" alt="原书行内记号" width="68" height="59" style="width:0.792em;height:auto;vertical-align:-0.198em"> 位于 <img class="inline-scan" src="../../scans/p0524/i014.png" alt="原书行内记号" width="61" height="73" style="width:0.711em;height:auto;vertical-align:-0.151em"> 中，我们有

[![原书图文，第 499 页](../../scans/p0524/b006.png)](../../scans/p0524/b006.png)

¹ 有时称为逐次逼近法。这种方法在许多不同的数学问题中都用来解各种方程。

² 虽然 ξ 未知，我们往往仍能预先确定这样一个区间。

<a id="page-525"></a>

## 第 500 页

[原始扫描页](../../scans/p0525.png)

由中值定理，此方程右端等于 <img class="inline-scan" src="../notation/p0525/m001.png" alt="原书行内记号" width="481" height="87" style="width:5.709em;height:auto;vertical-align:-0.241em">，其中 <img class="inline-scan" src="../notation/p0525/m002.png" alt="原书行内记号" width="45" height="57" style="width:0.534em;height:auto;vertical-align:-0.016em"> 位于 <img class="inline-scan" src="../notation/p0525/m003.png" alt="原书行内记号" width="62" height="63" style="width:0.736em;height:auto;vertical-align:-0.039em"> 内。因此，根据我们的假设

[![原书图文，第 500 页](../../scans/p0525/b001.png)](../../scans/p0525/b001.png)

因此，<img class="inline-scan" src="../../scans/p0525/i001.png" alt="原书行内记号" width="70" height="58" style="width:0.808em;height:auto;vertical-align:-0.162em"> 属于 <img class="inline-scan" src="../../scans/p0525/i002.png" alt="原书行内记号" width="61" height="73" style="width:0.704em;height:auto;vertical-align:-0.150em">，并且也……

[![原书图文，第 500 页](../../scans/p0525/b002.png)](../../scans/p0525/b002.png)

通常，我们得到

[![原书图文，第 500 页](../../scans/p0525/b003.png)](../../scans/p0525/b003.png)

既然 <img class="inline-scan" src="../notation/p0525/m004.png" alt="原书行内记号" width="246" height="85" style="width:2.838em;height:auto;vertical-align:-0.281em"> 且 <img class="inline-scan" src="../notation/p0525/m005.png" alt="原书行内记号" width="270" height="60" style="width:3.115em;height:auto;vertical-align:-0.200em">，我们的断言得证。

此外，从前面的论述可知，迭代序列

[![原书图文，第 500 页](../../scans/p0525/b004.png)](../../scans/p0525/b004.png)

<img class="inline-scan" src="../notation/p0525/expr-9c36c5415f68f9.png" alt="原书行内公式" width="79" height="65" style="width:0.912em;height:auto;vertical-align:-0.235em"> 在 <img class="inline-scan" src="../notation/p0525/expr-750a5c78a98619.png" alt="原书行内公式" width="325" height="87" style="width:3.750em;height:auto;vertical-align:-0.235em"> 关于 <img class="inline-scan" src="../notation/p0525/expr-dfcb443abb2c99.png" alt="原书行内公式" width="70" height="79" style="width:0.808em;height:auto;vertical-align:-0.189em"> 的区间内不收敛，若 <img class="inline-scan" src="../notation/p0525/expr-1a524941300bd1.png" alt="原书行内公式" width="339" height="88" style="width:3.912em;height:auto;vertical-align:-0.259em"> 我们无法作出一般性陈述。

吸引与排斥不动点 将迭代过程视为映射或变换来考虑是有益的。函数 <img class="inline-scan" src="../../scans/p0525/i004.png" alt="原书行内记号" width="310" height="85" style="width:3.577em;height:auto;vertical-align:-0.254em"> 表示一个变换，它将数轴上的点 <img class="inline-scan" src="../../scans/p0525/i005.png" alt="原书行内记号" width="43" height="40" style="width:0.496em;height:auto;vertical-align:0.012em"> 映射为数轴上的像点 <img class="inline-scan" src="../../scans/p0525/i006.png" alt="原书行内记号" width="43" height="58" style="width:0.496em;height:auto;vertical-align:-0.196em">（参见 [第 20 页](chapter-01.md#page-45)）。解 <img class="inline-scan" src="../../scans/p0525/i008.png" alt="原书行内记号" width="38" height="72" style="width:0.438em;height:auto;vertical-align:-0.127em"> 即为一个在变换 <img class="inline-scan" src="../../scans/p0525/i009.png" alt="原书行内记号" width="68" height="85" style="width:0.785em;height:auto;vertical-align:-0.231em"> 下保持不变的点，即所谓不动点，因此该问题转化为求映射的不动点；此问题是可解的。

[![原书图文，第 500 页](../../scans/p0525/b005.png)](../../scans/p0525/b005.png)

通过迭代，正如我们所见，<img class="inline-scan" src="../notation/p0525/expr-fc5792f1128105.png" alt="原书行内公式" width="563" height="90" style="width:6.496em;height:auto;vertical-align:-0.246em">。

映射 <img class="inline-scan" src="../../scans/p0525/i010.png" alt="原书行内记号" width="311" height="85" style="width:3.588em;height:auto;vertical-align:-0.208em"> 将根或不动点的邻域映为

[![原书图文，第 500 页](../../scans/p0525/b006.png)](../../scans/p0525/b006.png)

点 <img class="inline-scan" src="../notation/p0525/expr-6bb7f0b51ea1dd.png" alt="原书行内公式" width="42" height="74" style="width:0.485em;height:auto;vertical-align:-0.097em"> 具有如下性质：对于 <img class="inline-scan" src="../notation/p0525/expr-372249989ea9d2.png" alt="原书行内公式" width="554" height="90" style="width:6.392em;height:auto;vertical-align:-0.259em">，它是收缩的，即减小原始点与不动点之间的距离。这类收缩映射的不动点称为吸引不动点。通过迭代构造它们的收敛性如同公比为 <img class="inline-scan" src="../../scans/p0525/i011.png" alt="原书行内记号" width="58" height="65" style="width:0.669em;height:auto;vertical-align:-0.277em"> 的几何级数项。若根 <img class="inline-scan" src="../../scans/p0525/i012.png" alt="原书行内记号" width="56" height="75" style="width:0.646em;height:auto;vertical-align:-0.138em"> 或我们变换的相应不动点

[![原书图文，第 500 页](../../scans/p0525/b007.png)](../../scans/p0525/b007.png)

在区间内，<img class="inline-scan" src="../notation/p0525/expr-d7a018ad57bca6.png" alt="原书行内公式" width="379" height="87" style="width:4.373em;height:auto;vertical-align:-0.247em"> 成立，其中 <img class="inline-scan" src="../notation/p0525/expr-333fec761d7c0f.png" alt="原书行内公式" width="34" height="43" style="width:0.392em;height:auto;vertical-align:-0.016em"> 是大于 1 的常数，此时变换是扩张的，迭代过程发散，该不动点称为排斥点。

如果在不动点处有 <img class="inline-scan" src="../../scans/p0525/i013.png" alt="原书行内记号" width="392" height="85" style="width:4.523em;height:auto;vertical-align:-0.208em">，则无法对迭代的收敛性作出一般性陈述；这类不动点有时被称为中性不动点。

必须强调以下观察：一个不动点 <img class="inline-scan" src="../../scans/p0525/i014.png" alt="原书行内记号" width="37" height="71" style="width:0.427em;height:auto;vertical-align:-0.092em"> 的

[![原书图文，第 500 页](../../scans/p0525/b008.png)](../../scans/p0525/b008.png)

映射 <img class="inline-scan" src="../notation/p0525/m006.png" alt="原书行内记号" width="51" height="85" style="width:0.588em;height:auto;vertical-align:-0.212em"> 自动也是映射 <img class="inline-scan" src="../notation/p0525/m007.png" alt="原书行内记号" width="70" height="62" style="width:0.808em;height:auto;vertical-align:-0.236em"> 的逆映射的不动点：<img class="inline-scan" src="../notation/p0525/expr-e1711cd44f7b7c.png" alt="原书行内公式" width="330" height="85" style="width:3.489em;height:auto;vertical-align:-0.174em">。如果 <img class="inline-scan" src="../notation/p0525/expr-b5002e0284a123.png" alt="原书行内公式" width="367" height="86" style="width:3.880em;height:auto;vertical-align:-0.184em"> 在根 <img class="inline-scan" src="../notation/p0525/expr-a0be22f4cf0a1f.png" alt="原书行内公式" width="40" height="74" style="width:0.423em;height:auto;vertical-align:-0.078em"> 的邻域内成立，且 <a class="formula-context" data-focus="0.01305,0.66445,0.13298,1.00000" href="../../scans/p0525/b008.png" aria-label="在原书图中定位此式">见原式</a> 是 <img class="inline-scan" src="../notation/p0525/expr-08ab2670904b3b.png" alt="原书行内公式" width="69" height="86" style="width:0.796em;height:auto;vertical-align:-0.223em"> 的反函数，那么 <img class="inline-scan" src="../notation/p0525/expr-816dc1d1acff78.png" alt="原书行内公式" width="393" height="87" style="width:4.535em;height:auto;vertical-align:-0.223em">。因此，<a class="formula-context" data-focus="0.89181,0.66445,0.90511,1.00000" href="../../scans/p0525/b008.png" aria-label="在原书图中定位此式">见原式</a> 是该逆映射的吸引不动点，并且可以将原本发散的迭代方案替换为一个收敛的方案。

<a id="page-526"></a>

## 第 501 页

[原始扫描页](../../scans/p0526.png)

[![原书图文，第 501 页](../../scans/p0526/b001.png)](../../scans/p0526/b001.png)

图 6.7　曲线 y = tan x 与 y = x 的交点 (ξ, ξ)。

对于逆映射，也是如此。作为例子，我们考察方程

[![原书图文，第 501 页](../../scans/p0526/b002.png)](../../scans/p0526/b002.png)

从函数 <img class="inline-scan" src="../notation/p0526/m005.png" alt="原书行内记号" width="211" height="60" style="width:2.435em;height:auto;vertical-align:-0.201em"> 和 <img class="inline-scan" src="../notation/p0526/m006.png" alt="原书行内记号" width="355" height="72" style="width:4.096em;height:auto;vertical-align:-0.201em"> 的图像可以清楚地看到，它们在区间 <img class="inline-scan" src="../notation/p0526/expr-e63fde7a79a4a7.png" alt="原书行内公式" width="460" height="80" style="width:5.308em;height:auto;vertical-align:-0.155em"> 的某处相交，因此我们的方程在该区间内有一个根 <img class="inline-scan" src="../notation/p0526/m007.png" alt="原书行内记号" width="40" height="74" style="width:0.462em;height:auto;vertical-align:-0.142em">（图 <img class="inline-scan" src="../notation/p0526/m008.png" alt="原书行内记号" width="150" height="82" style="width:1.731em;height:auto;vertical-align:-0.223em">）。由于对区间内任意点 <img class="inline-scan" src="../notation/p0526/m009.png" alt="原书行内记号" width="72" height="61" style="width:0.831em;height:auto;vertical-align:-0.224em"> 进行迭代过程均不收敛。然而，若将方程写成反形式（此处使用符号 <img class="inline-scan" src="../../scans/p0526/i001.png" alt="原书行内记号" width="324" height="54" style="width:3.738em;height:auto;vertical-align:-0.012em"> 表示主分支），我们便能得到一个收敛的迭代序列。

[![原书图文，第 501 页](../../scans/p0526/b003.png)](../../scans/p0526/b003.png)

由于此处由 <img class="inline-scan" src="../notation/p0526/m010.png" alt="原书行内记号" width="807" height="77" style="width:9.312em;height:auto;vertical-align:-0.235em"> 定义、且例如由 <img class="inline-scan" src="../notation/p0526/m011.png" alt="原书行内记号" width="266" height="61" style="width:3.069em;height:auto;vertical-align:-0.188em"> 给出的序列收敛于 <img class="inline-scan" src="../notation/p0526/m012.png" alt="原书行内记号" width="57" height="74" style="width:0.658em;height:auto;vertical-align:-0.119em">。

<a id="page-527"></a>

## 第 502 页

[原始扫描页](../../scans/p0527.png)

<img class="inline-scan" src="../../scans/p0527/i001.png" alt="原书行内记号" width="59" height="60" style="width:0.715em;height:auto;vertical-align:-0.012em"> 迭代与牛顿法 如前所述，方程 <img class="inline-scan" src="../notation/p0527/m001.png" alt="原书行内记号" width="324" height="87" style="width:3.850em;height:auto;vertical-align:-0.277em"> 的解可以化为方程 <img class="inline-scan" src="../notation/p0527/m002.png" alt="原书行内记号" width="312" height="87" style="width:3.707em;height:auto;vertical-align:-0.253em"> 的解，如果我们为 <img class="inline-scan" src="../notation/p0527/m003.png" alt="原书行内记号" width="50" height="87" style="width:0.594em;height:auto;vertical-align:-0.253em"> 选择任意形如

[![原书图文，第 502 页](../../scans/p0527/b001.png)](../../scans/p0527/b001.png)

其中 <img class="inline-scan" src="../notation/p0527/m004.png" alt="原书行内记号" width="131" height="84" style="width:1.556em;height:auto;vertical-align:-0.241em"> 是一个不取零值的函数。若要通过迭代求解所得方程 <img class="inline-scan" src="../notation/p0527/m005.png" alt="原书行内记号" width="313" height="86" style="width:3.719em;height:auto;vertical-align:-0.241em">，则必须通过适当选取 <img class="inline-scan" src="../notation/p0527/expr-73c4b26dff7e78.png" alt="原书行内公式" width="131" height="81" style="width:1.556em;height:auto;vertical-align:-0.206em">，使得映射 <img class="inline-scan" src="../notation/p0527/expr-eb78fe313941a7.png" alt="原书行内公式" width="51" height="87" style="width:0.606em;height:auto;vertical-align:-0.253em"> 的不动点 <a class="formula-context" data-focus="0.49718,0.00000,0.52207,0.26939" href="../../scans/p0527/b002.png" aria-label="在原书图中定位此式">见原式</a> 是“吸引”的，即 <img class="inline-scan" src="../notation/p0527/expr-ba2b2826d0c34f.png" alt="原书行内公式" width="395" height="87" style="width:4.693em;height:auto;vertical-align:-0.230em">。现在对于解 <img class="inline-scan" src="../notation/p0527/expr-0d72a9b24142a5.png" alt="原书行内公式" width="466" height="87" style="width:5.537em;height:auto;vertical-align:-0.277em">，我们有

[![原书图文，第 502 页](../../scans/p0527/b002.png)](../../scans/p0527/b002.png)

最简单的选择是取 <img class="inline-scan" src="../../scans/p0527/i009.png" alt="原书行内记号" width="128" height="79" style="width:1.521em;height:auto;vertical-align:-0.202em"> 为 <img class="inline-scan" src="../notation/p0527/m006.png" alt="原书行内记号" width="238" height="90" style="width:2.828em;height:auto;vertical-align:-0.314em">，此时

[![原书图文，第 502 页](../../scans/p0527/b003.png)](../../scans/p0527/b003.png)

当然 <img class="inline-scan" src="../notation/p0527/expr-186031ff630c51.png" alt="原书行内公式" width="558" height="87" style="width:6.630em;height:auto;vertical-align:-0.242em"> 这种 <img class="inline-scan" src="../notation/p0527/expr-934ca826cc81c5.png" alt="原书行内公式" width="131" height="82" style="width:1.556em;height:auto;vertical-align:-0.207em"> 的选择导致迭代序列

[![原书图文，第 502 页](../../scans/p0527/b004.png)](../../scans/p0527/b004.png)

这正是牛顿法中的逼近序列 <img class="inline-scan" src="../../scans/p0527/i011.png" alt="原书行内记号" width="415" height="86" style="width:4.931em;height:auto;vertical-align:-0.297em">。对于误差 <img class="inline-scan" src="../notation/p0527/expr-b22f8202a0ffc2.png" alt="原书行内公式" width="450" height="81" style="width:5.347em;height:auto;vertical-align:-0.230em">，我们有如下估计：其中 <img class="inline-scan" src="../notation/p0527/expr-f7f51db2798c47.png" alt="原书行内公式" width="42" height="65" style="width:0.499em;height:auto;vertical-align:-0.265em"> 是 <a class="formula-context" data-focus="0.39723,0.34807,0.47467,0.46143" href="../../scans/p0527/b005.png" aria-label="在原书图中定位此式">见原式</a> 在端点为 <a class="formula-context" data-focus="0.91170,0.34807,0.93883,0.46143" href="../../scans/p0527/b005.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0527/m007.png" alt="原书行内记号" width="100" height="61" style="width:1.188em;height:auto;vertical-align:-0.242em"> 的区间上的最大值。由于此处

[![原书图文，第 502 页](../../scans/p0527/b005.png)](../../scans/p0527/b005.png)

并且由 <img class="inline-scan" src="../notation/p0527/m008.png" alt="原书行内记号" width="1247" height="88" style="width:14.642em;height:auto;vertical-align:-0.275em"> 可知，<img class="inline-scan" src="../notation/p0527/m009.png" alt="原书行内记号" width="42" height="65" style="width:0.493em;height:auto;vertical-align:-0.287em"> 本身为 <img class="inline-scan" src="../../scans/p0527/i012.png" alt="原书行内记号" width="99" height="79" style="width:1.176em;height:auto;vertical-align:-0.214em"> 同阶，从而再次确认牛顿法逼近的二次特性。

对于 <img class="inline-scan" src="../../scans/p0527/i013.png" alt="原书行内记号" width="128" height="81" style="width:1.521em;height:auto;vertical-align:-0.214em"> 的另一个简单选择是取常数 <img class="inline-scan" src="../../scans/p0527/i014.png" alt="原书行内记号" width="267" height="86" style="width:3.172em;height:auto;vertical-align:-0.273em">，从而得到递推公式。

[![原书图文，第 502 页](../../scans/p0527/b006.png)](../../scans/p0527/b006.png)

这里<img class="inline-scan" src="../notation/p0527/m010.png" alt="原书行内记号" width="1069" height="91" style="width:12.701em;height:auto;vertical-align:-0.278em">若其连续且不为零，我们将得到一个吸引不动点<img class="inline-scan" src="../notation/p0527/expr-602079bb37997d.png" alt="原书行内公式" width="40" height="72" style="width:0.475em;height:auto;vertical-align:-0.100em">如果我们的初始近似<img class="inline-scan" src="../notation/p0527/expr-6fa5d58cfe42b2.png" alt="原书行内公式" width="72" height="61" style="width:0.855em;height:auto;vertical-align:-0.219em">已经非常接近解了<a class="formula-context" data-focus="0.51441,0.55275,0.53927,0.67101" href="../../scans/p0527/b006.png" aria-label="在原书图中定位此式">见原式</a>那

<a id="page-528"></a>

## 第 503 页

[原始扫描页](../../scans/p0528.png)

[![原书图文，第 503 页](../../scans/p0528/b001.png)](../../scans/p0528/b001.png)

该迭代序列比牛顿法所用的序列要简单一些；然而，其收敛速度将慢得多，类似于等比数列的收敛速度，正如大多数迭代情形一样。

[![原书图文，第 503 页](../../scans/p0528/b002.png)](../../scans/p0528/b002.png)

举例。例如，我们考虑三次方程

[![原书图文，第 503 页](../../scans/p0528/b003.png)](../../scans/p0528/b003.png)

由于 <a class="formula-context" data-focus="0.08995,0.41190,0.54095,0.71574" href="../../scans/p0528/b003.png" aria-label="在原书图中定位此式">见原式</a>，在区间 <img class="inline-scan" src="../notation/p0528/expr-72f9821ecb4053.png" alt="原书行内公式" width="396" height="71" style="width:4.614em;height:auto;vertical-align:-0.109em"> 内必然存在一个根 <a class="formula-context" data-focus="0.65770,0.41190,0.67176,0.71574" href="../../scans/p0528/b003.png" aria-label="在原书图中定位此式">见原式</a>。由于 <a class="formula-context" data-focus="0.38821,0.69533,0.98609,0.99917" href="../../scans/p0528/b003.png" aria-label="在原书图中定位此式">见原式</a>，该区间仅包含一个根。用牛顿法，从近似值 <img class="inline-scan" src="../notation/p0528/expr-fec51ede44c2ca.png" alt="原书行内公式" width="237" height="79" style="width:2.761em;height:auto;vertical-align:-0.226em"> 开始，依次

[![原书图文，第 503 页](../../scans/p0528/b004.png)](../../scans/p0528/b004.png)

由于 <img class="inline-scan" src="../notation/p0528/m001.png" alt="原书行内记号" width="756" height="87" style="width:8.808em;height:auto;vertical-align:-0.248em">，根 <img class="inline-scan" src="../notation/p0528/m002.png" alt="原书行内记号" width="40" height="74" style="width:0.466em;height:auto;vertical-align:-0.120em"> 位于 <img class="inline-scan" src="../notation/p0528/m003.png" alt="原书行内记号" width="42" height="63" style="width:0.489em;height:auto;vertical-align:-0.027em"> 与 <img class="inline-scan" src="../notation/p0528/m004.png" alt="原书行内记号" width="125" height="64" style="width:1.456em;height:auto;vertical-align:-0.039em"> 之间。在区间 <img class="inline-scan" src="../notation/p0528/m005.png" alt="原书行内记号" width="524" height="80" style="width:6.105em;height:auto;vertical-align:-0.156em"> 内，更遑论在区间 <img class="inline-scan" src="../notation/p0528/m006.png" alt="原书行内记号" width="363" height="73" style="width:4.229em;height:auto;vertical-align:-0.145em"> <img class="inline-scan" src="../notation/p0528/expr-4f5a1d0e78a133.png" alt="原书行内公式" width="463" height="77" style="width:5.394em;height:auto;vertical-align:-0.145em"> 内，我们有如下估计。由此 <img class="inline-scan" src="../notation/p0528/m007.png" alt="原书行内记号" width="584" height="87" style="width:6.804em;height:auto;vertical-align:-0.272em"> 可知

[![原书图文，第 503 页](../../scans/p0528/b005.png)](../../scans/p0528/b005.png)

若 <img class="inline-scan" src="../notation/p0528/m008.png" alt="原书行内记号" width="534" height="82" style="width:6.221em;height:auto;vertical-align:-0.168em"> 成立，且 <img class="inline-scan" src="../notation/p0528/m009.png" alt="原书行内记号" width="904" height="82" style="width:10.532em;height:auto;vertical-align:-0.180em"> 成立，则我们依次得出

[![原书图文，第 503 页](../../scans/p0528/b006.png)](../../scans/p0528/b006.png)

如果这种近似程度不够，我们就得到进一步的

[![原书图文，第 503 页](../../scans/p0528/b007.png)](../../scans/p0528/b007.png)

近似 <img class="inline-scan" src="../notation/p0528/expr-de34729946bf3b.png" alt="原书行内公式" width="71" height="59" style="width:0.827em;height:auto;vertical-align:-0.191em">，误差为 <img class="inline-scan" src="../notation/p0528/expr-76276c0d9f2d28.png" alt="原书行内公式" width="1368" height="86" style="width:15.938em;height:auto;vertical-align:-0.249em">。所有 <img class="inline-scan" src="../notation/p0528/m010.png" alt="原书行内记号" width="79" height="61" style="width:0.920em;height:auto;vertical-align:-0.214em"> 在 <img class="inline-scan" src="../notation/p0528/m011.png" alt="原书行内记号" width="72" height="60" style="width:0.839em;height:auto;vertical-align:-0.191em"> 之后均大于 <img class="inline-scan" src="../../scans/p0528/i003.png" alt="原书行内记号" width="38" height="71" style="width:0.443em;height:auto;vertical-align:-0.105em">，这从 <img class="inline-scan" src="../notation/p0528/m012.png" alt="原书行内记号" width="86" height="89" style="width:1.002em;height:auto;vertical-align:-0.261em"> 与 f" 均为正数这一事实显而易见，由此推得

[![原书图文，第 503 页](../../scans/p0528/b008.png)](../../scans/p0528/b008.png)

改用假设法则 <img class="inline-scan" src="../notation/p0528/m013.png" alt="原书行内记号" width="443" height="87" style="width:5.161em;height:auto;vertical-align:-0.319em"> 应用于数值 <img class="inline-scan" src="../../scans/p0528/i005.png" alt="原书行内记号" width="182" height="59" style="width:2.120em;height:auto;vertical-align:-0.198em">，我们求得割线（连接点 <img class="inline-scan" src="../notation/p0528/expr-fef5aedd9d453f.png" alt="原书行内公式" width="330" height="88" style="width:3.845em;height:auto;vertical-align:-0.249em"> 与 <a class="formula-context" data-focus="0.45118,0.00000,0.61428,0.27345" href="../../scans/p0528/b009.png" aria-label="在原书图中定位此式">见原式</a>）与 <i>x</i> 轴的交点 <img class="inline-scan" src="../../scans/p0528/i006.png" alt="原书行内记号" width="38" height="70" style="width:0.443em;height:auto;vertical-align:-0.093em">。

[![原书图文，第 503 页](../../scans/p0528/b009.png)](../../scans/p0528/b009.png)

<a id="page-529"></a>

## 第 504 页

[原始扫描页](../../scans/p0529.png)

由于曲线在所考虑的区间内是凸的，割线位于曲线上方，因此近似值 <img class="inline-scan" src="../../scans/p0529/i006.png" alt="原书行内记号" width="39" height="72" style="width:0.450em;height:auto;vertical-align:-0.104em"> 必须小于根 <img class="inline-scan" src="../../scans/p0529/i007.png" alt="原书行内记号" width="56" height="72" style="width:0.646em;height:auto;vertical-align:-0.115em">。作为第二个例子，我们来求解方程

[![原书图文，第 504 页](../../scans/p0529/b001.png)](../../scans/p0529/b001.png)

我们有 <img class="inline-scan" src="../notation/p0529/m001.png" alt="原书行内记号" width="465" height="87" style="width:5.365em;height:auto;vertical-align:-0.259em"> 和 <img class="inline-scan" src="../notation/p0529/m002.png" alt="原书行内记号" width="488" height="87" style="width:5.631em;height:auto;vertical-align:-0.259em">，因此采用 <img class="inline-scan" src="../notation/p0529/m003.png" alt="原书行内记号" width="300" height="80" style="width:3.462em;height:auto;vertical-align:-0.201em"> 作为第一次近似值。利用十进对数表，我们得到相继的近似值。

[![原书图文，第 504 页](../../scans/p0529/b002.png)](../../scans/p0529/b002.png)

### 附录 {#chapter-06-s4}

[![附录](../../scans/p0529/b003.png)](../../scans/p0529/b003.png)

### A.1 斯特林公式 {#chapter-06-s5}

[![A.1 斯特林公式](../../scans/p0529/b004.png)](../../scans/p0529/b004.png)

在许多应用中，特别是在统计学和概率论中，我们发现有必要将 <img class="inline-scan" src="../notation/p0529/m004.png" alt="原书行内记号" width="71" height="64" style="width:0.819em;height:auto;vertical-align:-0.005em"> 近似为 <img class="inline-scan" src="../../scans/p0529/i009.png" alt="原书行内记号" width="60" height="42" style="width:0.692em;height:auto;vertical-align:-0.023em"> 的初等函数。这样的表达式由下述定理给出，该定理以其发现者斯特林命名（另见

[![原书图文，第 504 页](../../scans/p0529/b005.png)](../../scans/p0529/b005.png)

更确切地说，

[![原书图文，第 504 页](../../scans/p0529/b006.png)](../../scans/p0529/b006.png)

换句话说，当 <img class="inline-scan" src="../../scans/p0529/i011.png" alt="原书行内记号" width="40" height="41" style="width:0.462em;height:auto;vertical-align:-0.012em"> 的值很大时，表达式 <img class="inline-scan" src="../notation/p0529/m005.png" alt="原书行内记号" width="70" height="63" style="width:0.808em;height:auto;vertical-align:-0.074em"> 与 <img class="inline-scan" src="../notation/p0529/m006.png" alt="原书行内记号" width="495" height="102" style="width:5.712em;height:auto;vertical-align:-0.178em"> 仅相差一个很小的百分比——正如我们所说，这两个表达式是渐近相等的——同时，因子 <a class="formula-context" data-focus="0.00839,0.00000,0.13129,0.53969" href="../../scans/p0529/b007.png" aria-label="在原书图中定位此式">见原式</a> 给出了该近似精度的估计。

[![原书图文，第 504 页](../../scans/p0529/b007.png)](../../scans/p0529/b007.png)

若试图计算曲线 <img class="inline-scan" src="../notation/p0529/m007.png" alt="原书行内记号" width="388" height="88" style="width:4.477em;height:auto;vertical-align:-0.282em"> 下方的面积，我们将得出这一惊人的公式。通过积分 <img class="inline-scan" src="../notation/p0529/m008.png" alt="原书行内记号" width="264" height="87" style="width:3.046em;height:auto;vertical-align:-0.270em">，我们发现 <img class="inline-scan" src="../notation/p0529/m009.png" alt="原书行内记号" width="118" height="80" style="width:1.362em;height:auto;vertical-align:-0.212em"> 该曲线在纵线 <img class="inline-scan" src="../notation/p0529/m010.png" alt="原书行内记号" width="201" height="62" style="width:2.319em;height:auto;vertical-align:0.007em"> 与之间下方的确切面积为。

[![原书图文，第 504 页](../../scans/p0529/b008.png)](../../scans/p0529/b008.png)

<img class="inline-scan" src="../../scans/p0529/i020.png" alt="原书行内记号" width="22" height="31" style="width:0.300em;height:auto;vertical-align:0.286em"> 此处所用的方法是欧拉 - 麦克劳林公式的一个特例，该公式将在第 <img class="inline-scan" src="../../scans/p0529/i022.png" alt="原书行内记号" width="285" height="72" style="width:3.886em;height:auto;vertical-align:-0.273em"> 章中讨论。

<a id="page-530"></a>

## 第 505 页

[原始扫描页](../../scans/p0530.png)

<img class="inline-scan" src="../notation/p0530/m001.png" alt="原书行内记号" width="231" height="57" style="width:2.678em;height:auto;vertical-align:-0.167em"> 由下式给出：

[![原书图文，第 505 页](../../scans/p0530/b001.png)](../../scans/p0530/b001.png)

然而，若我们用梯形法则来估算面积，即建立

[![原书图文，第 505 页](../../scans/p0530/b002.png)](../../scans/p0530/b002.png)

在 <img class="inline-scan" src="../notation/p0530/expr-4c31ad26d0f0f0.png" alt="原书行内公式" width="500" height="77" style="width:5.769em;height:auto;vertical-align:-0.166em"> …、<img class="inline-scan" src="../notation/p0530/expr-eb4f13f1fdd130.png" alt="原书行内公式" width="210" height="43" style="width:2.423em;height:auto;vertical-align:-0.005em"> 处的纵坐标，如图 6.8 所示，我们得到面积 <img class="inline-scan" src="../../scans/p0530/i003.png" alt="原书行内记号" width="526" height="87" style="width:6.069em;height:auto;vertical-align:-0.288em"> 的近似值 <img class="inline-scan" src="../../scans/p0530/i002.png" alt="原书行内记号" width="84" height="78" style="width:0.969em;height:auto;vertical-align:-0.219em">。

[![原书图文，第 505 页](../../scans/p0530/b003.png)](../../scans/p0530/b003.png)

如果我们作一个合理的假设，即 <img class="inline-scan" src="../notation/p0530/m002.png" alt="原书行内记号" width="97" height="80" style="width:1.119em;height:auto;vertical-align:-0.224em"> 与 <img class="inline-scan" src="../notation/p0530/m003.png" alt="原书行内记号" width="85" height="80" style="width:0.981em;height:auto;vertical-align:-0.235em"> 属于同一

[![原书图文，第 505 页](../../scans/p0530/b004.png)](../../scans/p0530/b004.png)

量级，我们立刻发现 <img class="inline-scan" src="../notation/p0530/m004.png" alt="原书行内记号" width="70" height="63" style="width:0.808em;height:auto;vertical-align:-0.061em"> 和 <img class="inline-scan" src="../notation/p0530/m005.png" alt="原书行内记号" width="315" height="69" style="width:3.635em;height:auto;vertical-align:-0.073em"> 属于图 6.8。

同数量级，这实质上就是斯特林公式所陈述的。

[![原书图文，第 505 页](../../scans/p0530/b005.png)](../../scans/p0530/b005.png)

为使这一论证精确，我们首先证明差值 <img class="inline-scan" src="../notation/p0530/m006.png" alt="原书行内记号" width="517" height="79" style="width:6.483em;height:auto;vertical-align:-0.205em"> 是有界的，由此将立即得出 <img class="inline-scan" src="../notation/p0530/m007.png" alt="原书行内记号" width="266" height="80" style="width:3.360em;height:auto;vertical-align:-0.206em"> 与 <img class="inline-scan" src="../notation/p0530/m008.png" alt="原书行内记号" width="420" height="85" style="width:5.305em;height:auto;vertical-align:-0.206em"> 同阶于 <img class="inline-scan" src="../notation/p0530/m009.png" alt="原书行内记号" width="118" height="81" style="width:1.491em;height:auto;vertical-align:-0.219em">。<img class="inline-scan" src="../notation/p0530/m010.png" alt="原书行内记号" width="74" height="60" style="width:0.854em;height:auto;vertical-align:-0.201em"> 是曲线下方面积与……之差。

[![原书图文，第 505 页](../../scans/p0530/b006.png)](../../scans/p0530/b006.png)

割线下的面积在条带 <img class="inline-scan" src="../notation/p0530/expr-a4feed9a7b559c.png" alt="原书行内公式" width="570" height="73" style="width:6.577em;height:auto;vertical-align:-0.097em"> 中。由于曲线是凹的且位于割线之上，<img class="inline-scan" src="../notation/p0530/m011.png" alt="原书行内记号" width="335" height="64" style="width:3.865em;height:auto;vertical-align:-0.247em"> 为正，且 <img class="inline-scan" src="../notation/p0530/expr-512c07535788f0.png" alt="原书行内公式" width="42" height="43" style="width:0.531em;height:auto;vertical-align:0.059em"> .. <a class="formula-context" data-focus="0.04975,0.72612,0.51699,0.86261" href="../../scans/p0530/b006.png" aria-label="在原书图中定位此式">见原式</a> ... <img class="inline-scan" src="../notation/p0530/expr-a0843e154e57aa.png" alt="原书行内公式" width="607" height="82" style="width:7.667em;height:auto;vertical-align:-0.156em"> 是单调 <img class="inline-scan" src="../notation/p0530/m012.png" alt="原书行内记号" width="73" height="60" style="width:0.842em;height:auto;vertical-align:-0.211em"> 显然小于递增。此外，差值 <a class="formula-context" data-focus="0.64289,0.85202,0.71615,1.00000" href="../../scans/p0530/b006.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0530/m013.png" alt="原书行内记号" width="110" height="80" style="width:1.269em;height:auto;vertical-align:-0.177em"> 图 <img class="inline-scan" src="../notation/p0530/m014.png" alt="原书行内记号" width="130" height="80" style="width:1.500em;height:auto;vertical-align:-0.188em"> 小于切线下方面积与……之差。

<a id="page-531"></a>

## 第 506 页

[原始扫描页](../../scans/p0531.png)

[![原书图文，第 506 页](../../scans/p0531/b001.png)](../../scans/p0531/b001.png)

图 6.9。

在 <img class="inline-scan" src="../notation/p0531/m001.png" alt="原书行内记号" width="381" height="79" style="width:4.439em;height:auto;vertical-align:-0.213em"> 处以及割线下的面积；因此我们得到不等式

[![原书图文，第 506 页](../../scans/p0531/b002.png)](../../scans/p0531/b002.png)

将不等式 <img class="inline-scan" src="../notation/p0531/m002.png" alt="原书行内记号" width="320" height="76" style="width:3.728em;height:auto;vertical-align:-0.167em"> 至 <img class="inline-scan" src="../notation/p0531/m003.png" alt="原书行内记号" width="206" height="74" style="width:2.400em;height:auto;vertical-align:-0.167em"> 相加，我们发现右端除两项外其余项均相互抵消，且（由于 <img class="inline-scan" src="../notation/p0531/expr-a16e1cbffad824.png" alt="原书行内公式" width="284" height="80" style="width:3.331em;height:auto;vertical-align:-0.216em"> 我们有

[![原书图文，第 506 页](../../scans/p0531/b003.png)](../../scans/p0531/b003.png)

由于 <img class="inline-scan" src="../notation/p0531/m004.png" alt="原书行内记号" width="78" height="60" style="width:0.909em;height:auto;vertical-align:-0.237em"> 有界，且此外单调递增，因此它趋于一个极限 <img class="inline-scan" src="../notation/p0531/m005.png" alt="原书行内记号" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.027em">，当 <img class="inline-scan" src="../notation/p0531/m006.png" alt="原书行内记号" width="269" height="47" style="width:3.134em;height:auto;vertical-align:-0.039em"> 趋于无穷大时。关于 <img class="inline-scan" src="../notation/p0531/m007.png" alt="原书行内记号" width="336" height="65" style="width:3.915em;height:auto;vertical-align:-0.272em"> 的不等式现在给出了

[![原书图文，第 506 页](../../scans/p0531/b004.png)](../../scans/p0531/b004.png)

由于根据定义 <a class="formula-context" data-focus="0.31507,0.43098,0.52273,0.55089" href="../../scans/p0531/b004.png" aria-label="在原书图中定位此式">见原式</a>，由 <a class="formula-context" data-focus="0.73968,0.43098,0.87405,0.55089" href="../../scans/p0531/b004.png" aria-label="在原书图中定位此式">见原式</a> 或 <img class="inline-scan" src="../notation/p0531/m008.png" alt="原书行内记号" width="672" height="88" style="width:7.829em;height:auto;vertical-align:-0.283em"> 可知，序列 <img class="inline-scan" src="../../scans/p0531/i002.png" alt="原书行内记号" width="78" height="56" style="width:0.909em;height:auto;vertical-align:-0.210em"> 是单调递减的，并趋于极限

[![原书图文，第 506 页](../../scans/p0531/b005.png)](../../scans/p0531/b005.png)

<a id="page-532"></a>

## 第 507 页

[原始扫描页](../../scans/p0532.png)

于是得到下列双边估计。

[![α n 的 n 加二分之一次方乘以 e 的负 n 次方，小于 n!；n! 又小于左端乘以 1 + 1/(4n)](../../scans/p0532/b001.png)](../../scans/p0532/b001.png)

现在只剩下求极限 *a* 的确切值。为此，利用第 3 章第 282 页的公式 (80)，即

[![√π = lim（n → ∞）(n!)² 2²ⁿ / ((2n)! √n)](../scans/zh-reviewed/532-wallis.png)](../scans/zh-reviewed/532-wallis.png)

把 *n*! 换成 αₙ *n*<sup>n+1/2</sup> *e*<sup>−n</sup>，把 (2*n*)! 换成 α<sub>2n</sub> 2<sup>2n+1/2</sup> *n*<sup>2n+1/2</sup> *e*<sup>−2n</sup>，立刻得到

[![√π = lim（n → ∞）αₙ² / (α₂ₙ √2) = α² / (α √2)](../../scans/p0532/b003.png)](../../scans/p0532/b003.png)

由此可得 α = √(2π)。斯特林公式至此证毕。

斯特林公式除了有理论意义，也适合在 *n* 很大时计算 *n*!。只要利用对数计算斯特林表达式的值，就能省去大量整数的连乘，运算次数大为减少。以 *n* = 10 为例，用七位对数表算得斯特林表达式的值为 3598696，而 10! 的精确值为 3628800。百分误差略低于 (5/6)%。

### 习题 {#chapter-06-s6}

**第 6.1 节（第 482 页）**

**1.** 证明：若 *f*″(*x*) ≥ 0，则梯形公式给出的近似值偏大，切线公式给出的近似值偏小。两者均以 *f* 的积分精确值为准。

**2.** 要用辛普森公式把下列各式算准到小数点后 *p* 位，试估计所需的步长 *h* = (*b* − *a*)/*n*。

[![(a) log 2 等于从 1 到 2 对 1/x 的积分](../scans/zh-reviewed/532-simpson-a.png)](../scans/zh-reviewed/532-simpson-a.png)

[![(b) π 等于从 0 到 1 对 1/(1 + x²) 的积分的四倍](../scans/zh-reviewed/532-simpson-b.png)](../scans/zh-reviewed/532-simpson-b.png)

**3.** 为了计算下列椭圆积分，并使误差不超过 ε，试用 *k* 和 *s*（*k* < 1，*s* < 1）估计所需的取点数。

[![u(s) 等于从 0 到 s 对 1/√((1 − x²)(1 − k²x²)) 的积分](../../scans/p0532/b007.png)](../../scans/p0532/b007.png)

**4.** 设 *f*(*x*) 在区间 α ≤ *x* ≤ α + *h* 上连续，且导数一致有界，即 |*f*′(*x*)| ≤ *M*₁，其中 *M*₁ 为常数。证明对任意固定的点 ξ，只要 α ≤ ξ ≤ α + *h*，就有下列估计（原式续见[第 508 页](chapter-06.md#page-533)）。

[![从 α 到 α+h 对 f(x) 的积分与 h f(ξ) 之差的绝对值不超过 M₁h²/2](../scans/zh-reviewed/532-exercise4.png)](../scans/zh-reviewed/532-exercise4.png)

<a id="page-533"></a>

## 第 508 页

[原始扫描页](../../scans/p0533.png)

对于任意固定点 ξ，只要 α ≤ ξ ≤ α + h，就有下述估计。

[![原书图文，第 508 页](../../scans/p0533/b001.png)](../../scans/p0533/b001.png)

5. 数值计算 <a class="formula-context" data-focus="0.21009,0.52044,0.35310,0.66179" href="../../scans/p0533/b001.png" aria-label="在原书图中定位此式">见原式</a>，使其误差不超过 <img class="inline-scan" src="../notation/p0533/expr-fe69d6606021fd.png" alt="原书行内公式" width="190" height="74" style="width:2.426em;height:auto;vertical-align:-0.183em">。
6.2 节，第 490 页 <img class="inline-scan" src="../../scans/p0533/i002.png" alt="原书行内记号" width="53" height="55" style="width:0.677em;height:auto;vertical-align:-0.013em">
单摆的周期由

[![原书图文，第 508 页](../../scans/p0533/b002.png)](../../scans/p0533/b002.png)

其中 <i>l</i> 是摆长。如果这个摆驱动的钟每天快一分钟，求 <i>l</i> 所需的修正量。

**2.** 为了测量一座山丘的高度，从平地上观测山顶一座高 100 米的塔。塔底的仰角为 42°，塔身所张的角为 6°。求所测山高的误差界

[![原书图文，第 508 页](../../scans/p0533/b003.png)](../../scans/p0533/b003.png)

高度测定中的误差，若角度<img class="inline-scan" src="../notation/p0533/expr-d74880c1d49c9b.png" alt="原书行内公式" width="106" height="58" style="width:1.353em;height:auto;vertical-align:-0.031em">受 [[M 数字]] 误差的影响<img class="inline-scan" src="../notation/p0533/m004.png" alt="原书行内记号" width="104" height="63" style="width:1.307em;height:auto;vertical-align:-0.017em">6.3 节，第 494 页<img class="inline-scan" src="../../scans/p0533/i009.png" alt="原书行内记号" width="180" height="70" style="width:2.298em;height:auto;vertical-align:-0.179em">为求解方程<img class="inline-scan" src="../../scans/p0533/i010.png" alt="原书行内记号" width="301" height="80" style="width:3.843em;height:auto;vertical-align:-0.294em">说明如何最佳地选择该常数<img class="inline-scan" src="../notation/p0533/m005.png" alt="原书行内记号" width="40" height="41" style="width:0.511em;height:auto;vertical-align:-0.056em">使得迭代方案

[![原书图文，第 508 页](../../scans/p0533/b004.png)](../../scans/p0533/b004.png)

在解的邻域内尽可能快地收敛。

<img class="inline-scan" src="../../scans/p0533/i012.png" alt="原书行内记号" width="85" height="69" style="width:1.085em;height:auto;vertical-align:-0.166em"> 将此方法应用于求解关于 <img class="inline-scan" src="../../scans/p0533/i013.png" alt="原书行内记号" width="136" height="86" style="width:1.736em;height:auto;vertical-align:-0.153em"> 的方程。

[![原书图文，第 508 页](../../scans/p0533/b005.png)](../../scans/p0533/b005.png)

<img class="inline-scan" src="../../scans/p0533/i014.png" alt="原书行内记号" width="81" height="69" style="width:1.034em;height:auto;vertical-align:-0.179em">证明若<img class="inline-scan" src="../../scans/p0533/i015.png" alt="原书行内记号" width="199" height="63" style="width:2.540em;height:auto;vertical-align:-0.115em">使得每一步迭代所得方案中精确小数位数至少翻倍。<img class="inline-scan" src="../../scans/p0533/i016.png" alt="原书行内记号" width="103" height="70" style="width:1.315em;height:auto;vertical-align:-0.191em"><img class="inline-scan" src="../../scans/p0533/i017.png" alt="原书行内记号" width="183" height="70" style="width:2.336em;height:auto;vertical-align:-0.179em">说明如何最佳地选择一个多项式

[![原书图文，第 508 页](../../scans/p0533/b006.png)](../../scans/p0533/b006.png)

因此，关于 <a class="formula-context" data-focus="0.42949,0.31022,0.48219,0.49134" href="../../scans/p0533/b006.png" aria-label="在原书图中定位此式">见原式</a> 的迭代方案在解的邻域内收敛速度最快。

[![原书图文，第 508 页](../../scans/p0533/b007.png)](../../scans/p0533/b007.png)

<img class="inline-scan" src="../notation/p0533/expr-e9a6b5b0057875.png" alt="原书行内公式" width="86" height="71" style="width:1.098em;height:auto;vertical-align:-0.197em"> 估计收敛的速率。<img class="inline-scan" src="../notation/p0533/expr-13cc661479b372.png" alt="原书行内公式" width="83" height="70" style="width:1.060em;height:auto;vertical-align:-0.196em"> 说明如何通过适当选择更高次的多项式来进一步提高收敛性。<img class="inline-scan" src="../notation/p0533/m006.png" alt="原书行内记号" width="138" height="80" style="width:1.762em;height:auto;vertical-align:-0.298em"> 这些多项式。

<a id="page-534"></a>

## 第 509 页

[原始扫描页](../../scans/p0534.png)

<img class="inline-scan" src="../../scans/p0534/i001.png" alt="原书行内记号" width="56" height="56" style="width:0.707em;height:auto;vertical-align:0.000em"> 研究类似于问题 <img class="inline-scan" src="../notation/p0534/m001.png" alt="原书行内记号" width="24" height="59" style="width:0.303em;height:auto;vertical-align:-0.030em"> 和 <img class="inline-scan" src="../notation/p0534/m002.png" alt="原书行内记号" width="39" height="58" style="width:0.493em;height:auto;vertical-align:-0.018em"> 类型的方案，用于计算 <a class="formula-context" data-focus="0.19650,0.00321,0.24894,0.06067" href="../../scans/p0534/b001.png" aria-label="在原书图中定位此式">见原式</a>。第 <img class="inline-scan" src="../notation/p0534/m003.png" alt="原书行内记号" width="137" height="70" style="width:1.731em;height:auto;vertical-align:-0.168em"> 节，第 <img class="inline-scan" src="../notation/p0534/m004.png" alt="原书行内记号" width="114" height="59" style="width:1.440em;height:auto;vertical-align:-0.042em"> 页。

[![原书图文，第 509 页](../../scans/p0534/b001.png)](../../scans/p0534/b001.png)

1.证明<a class="formula-context" data-focus="0.21889,0.18992,0.37972,0.24660" href="../../scans/p0534/b001.png" aria-label="在原书图中定位此式">见原式</a><img class="inline-scan" src="../notation/p0534/m005.png" alt="原书行内记号" width="93" height="60" style="width:1.175em;height:auto;vertical-align:-0.030em">通过考虑<a class="formula-context" data-focus="0.37845,0.32596,0.65674,0.38264" href="../../scans/p0534/b001.png" aria-label="在原书图中定位此式">见原式</a>证明如下：其中<img class="inline-scan" src="../notation/p0534/m006.png" alt="原书行内记号" width="74" height="55" style="width:0.935em;height:auto;vertical-align:-0.207em">被一个正数从下界有界。证明：当 <img class="inline-scan" src="../notation/p0534/expr-1f0dbcb4a4c17b.png" alt="原书行内公式" width="273" height="71" style="width:3.448em;height:auto;vertical-align:-0.156em"> 充分大时，<img class="inline-scan" src="../notation/p0534/m007.png" alt="原书行内记号" width="73" height="54" style="width:0.922em;height:auto;vertical-align:-0.195em"> 单调递减；<img class="inline-scan" src="../notation/p0534/expr-a1971c093aa361.png" alt="原书行内公式" width="72" height="54" style="width:0.909em;height:auto;vertical-align:-0.168em"> 的极限为 3。求 log <a class="formula-context" data-focus="0.59137,0.68992,0.67639,0.74660" href="../../scans/p0534/b001.png" aria-label="在原书图中定位此式">见原式</a> 4 的近似表达式。证明：<a class="formula-context" data-focus="0.85492,0.82118,0.90583,0.87786" href="../../scans/p0534/b001.png" aria-label="在原书图中定位此式">见原式</a> 的展开式中 <img class="inline-scan" src="../notation/p0534/expr-28047835afbae7.png" alt="原书行内公式" width="73" height="51" style="width:0.922em;height:auto;vertical-align:0.033em"> 的系数渐近地由 <a class="formula-context" data-focus="0.32846,0.91192,0.39703,0.96861" href="../../scans/p0534/b001.png" aria-label="在原书图中定位此式">见原式</a> 给出。
