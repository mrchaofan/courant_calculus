# 第 7 章　无穷级数与无穷乘积

<a id="page-535"></a>

## 第 510 页

[原始扫描页](../../scans/p0535.png)

本书前面讨论的几何级数、泰勒级数和若干其他例子提示我们，可以从更一般的观点来研究分析中涉及*无穷级数*求和的极限过程。原则上，任何极限值

[![S 等于 n 趋于无穷大时 sₙ 的极限。](../../scans/openings/535-limit.png)](../../scans/openings/535-limit.png)

都可以写成无穷级数的和。只须令 <img class="inline-scan" src="../../scans/openings/535-difference.png" alt="aₙ = sₙ − sₙ₋₁" width="534" height="63" style="width:6.329em;height:auto;vertical-align:-0.226em">（其中 <img class="inline-scan" src="../../scans/openings/535-range.png" alt="n &gt; 1" width="201" height="70" style="width:2.382em;height:auto;vertical-align:-0.084em">），并令 <img class="inline-scan" src="../../scans/openings/535-initial.png" alt="a₁ = s₁" width="256" height="60" style="width:3.034em;height:auto;vertical-align:-0.167em">，就得到

[![sₙ = a₁ + a₂ + ⋯ + aₙ。](../../scans/openings/535-sum.png)](../../scans/openings/535-sum.png)

于是，*S* 就是前 *n* 项之和 <img class="inline-scan" src="../../scans/openings/535-partial.png" alt="sₙ," width="90" height="61" style="width:1.067em;height:auto;vertical-align:-0.204em"> 随 *n* 增大所趋向的极限。我们把这个事实表述为：*S* 是下列“无穷级数的和”：

[![a₁ + a₂ + a₃ + ⋯。](../../scans/openings/535-series.png)](../../scans/openings/535-series.png)

这种“无穷和”只是表示极限的一种方式，其中每一个新的近似值，都是由前一个近似值再加一项而得。因此，把一个数写成小数，原则上也只是把数 *a* 表示成无穷级数 <img class="inline-scan" src="../../scans/openings/535-decimal.png" alt="a = a₁ + a₂ + a₃ + ⋯," width="902" height="72" style="width:10.690em;height:auto;vertical-align:-0.197em"> 的和：当 <img class="inline-scan" src="../../scans/openings/535-bounds.png" alt="0 ≤ a ≤ 1," width="395" height="78" style="width:4.681em;height:auto;vertical-align:-0.197em"> 时，把第 *n* 项 <img class="inline-scan" src="../../scans/openings/535-term.png" alt="aₙ" width="79" height="60" style="width:0.936em;height:auto;vertical-align:-0.232em"> 写成 <img class="inline-scan" src="../../scans/openings/535-digit.png" alt="αₙ × 10⁻ⁿ" width="364" height="80" style="width:4.314em;height:auto;vertical-align:-0.208em">，其中 <img class="inline-scan" src="../../scans/openings/535-alpha.png" alt="αₙ" width="77" height="62" style="width:0.913em;height:auto;vertical-align:-0.244em"> 是从 0 到 9（含 0 和 9）之间的整数。

既然任何极限值都能写成无穷级数的和，专门研究级数似乎有些多余。然而，许多极限值恰好以这种无穷级数的形式自然出现，而且各项的构成规律格外简单。

<a id="page-536"></a>

## 第 511 页

[原始扫描页](../../scans/p0536.png)

[![原书图文，第 511 页](../../scans/p0536/b001.png)](../../scans/p0536/b001.png)

并非每一个级数都具有易于辨认的生成规律。例如，数字 <img class="inline-scan" src="../../scans/p0536/i001.png" alt="原书行内记号" width="49" height="36" style="width:0.571em;height:auto;vertical-align:0.012em"> 确实可以表示为十进制数（即一个 <img class="inline-scan" src="../../scans/p0536/i002.png" alt="原书行内记号" width="344" height="80" style="width:4.008em;height:auto;vertical-align:-0.198em"> 级数），但我们不知道是否存在一个简单的规律，使我们能够陈述该十进制中任意一位的值，比如第 <img class="inline-scan" src="../../scans/p0536/i003.png" alt="原书行内记号" width="253" height="76" style="width:2.948em;height:auto;vertical-align:-0.175em"> 位。如果，然而，

[![原书图文，第 511 页](../../scans/p0536/b002.png)](../../scans/p0536/b002.png)

我们考虑如下<img class="inline-scan" src="../../scans/p0536/i004.png" alt="原书行内记号" width="609" height="84" style="width:7.095em;height:auto;vertical-align:-0.256em">级数 for<img class="inline-scan" src="../../scans/p0536/i005.png" alt="原书行内记号" width="118" height="85" style="width:1.375em;height:auto;vertical-align:-0.221em">相反，我们有一个具有完全清晰的生成规律的表达式。<img class="inline-scan" src="../../scans/p0536/i006.png" alt="原书行内记号" width="284" height="82" style="width:3.309em;height:auto;vertical-align:-0.210em">

[![原书图文，第 511 页](../../scans/p0536/b003.png)](../../scans/p0536/b003.png)

与无穷级数类似，其中通过不断累加新项来形成极限的近似值，还有无穷乘积，其中通过不断乘以新因子来获得极限的近似值。然而，我们将不深入探讨无穷乘积的一般理论；本章和第八章 <img class="inline-scan" src="../../scans/p0536/i007.png" alt="原书行内记号" width="35" height="60" style="width:0.408em;height:auto;vertical-align:0.000em"> 的主要主题是无穷级数。

### 7.1 收敛与发散的概念 {#chapter-07-s1}

[![原书图文，第 511 页](../../scans/p0536/b004.png)](../../scans/p0536/b004.png)

<img class="inline-scan" src="../notation/p0536/m001.png" alt="原书行内记号" width="63" height="43" style="width:0.734em;height:auto;vertical-align:-0.040em"> 基本概念柯西收敛准则。我们考虑一个无穷级数，其“通项”为 <img class="inline-scan" src="../notation/p0536/m002.png" alt="原书行内记号" width="110" height="62" style="width:1.282em;height:auto;vertical-align:-0.225em">，此时 <img class="inline-scan" src="../notation/p0536/m003.png" alt="原书行内记号" width="217" height="66" style="width:2.528em;height:auto;vertical-align:-0.039em"> 的形式为

[![原书图文，第 511 页](../../scans/p0536/b005.png)](../../scans/p0536/b005.png)

右侧带有求和符号的符号仅是左侧表达式的一种简写形式。

如果随着 <img class="inline-scan" src="../notation/p0536/m004.png" alt="原书行内记号" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.040em"> 增加，<img class="inline-scan" src="../../scans/p0536/i010.png" alt="原书行内记号" width="109" height="65" style="width:1.270em;height:auto;vertical-align:-0.023em"> 部分和

[![原书图文，第 511 页](../../scans/p0536/b006.png)](../../scans/p0536/b006.png)

趋近于极限

[![原书图文，第 511 页](../../scans/p0536/b007.png)](../../scans/p0536/b007.png)

我们称该级数收敛；否则称其发散。在前一种情形下，我们将 <img class="inline-scan" src="../notation/p0536/m005.png" alt="原书行内记号" width="54" height="62" style="width:0.629em;height:auto;vertical-align:-0.016em"> 称为该级数的和。

我们早已遇到过许多收敛级数的例子；

[![原书图文，第 511 页](../../scans/p0536/b008.png)](../../scans/p0536/b008.png)

例如，几何级数 <a class="formula-context" data-focus="0.49154,0.00000,0.68274,0.49567" href="../../scans/p0536/b008.png" aria-label="在原书图中定位此式">见原式</a> ...，当 <img class="inline-scan" src="../notation/p0536/expr-c743f3159523f5.png" alt="原书行内公式" width="267" height="85" style="width:3.111em;height:auto;vertical-align:-0.273em"> 时收敛于和 <img class="inline-scan" src="../notation/p0536/expr-f9e5ffe9b32b1d.png" alt="原书行内公式" width="318" height="88" style="width:3.705em;height:auto;vertical-align:-0.284em">；<img class="inline-scan" src="../notation/p0536/expr-ff48c28ca703b8.png" alt="原书行内公式" width="196" height="85" style="width:2.284em;height:auto;vertical-align:-0.261em"> 的级数、<img class="inline-scan" src="../notation/p0536/expr-1bdf5b4c43d512.png" alt="原书行内公式" width="56" height="57" style="width:0.652em;height:auto;vertical-align:-0.133em"> 的级数以及其他级数。

在无穷级数的语言中，柯西收敛判别法 <img class="inline-scan" src="../../scans/p0536/i012.png" alt="原书行内记号" width="109" height="78" style="width:1.270em;height:auto;vertical-align:-0.151em"> 第 <img class="inline-scan" src="../notation/p0536/m007.png" alt="原书行内记号" width="286" height="87" style="width:3.332em;height:auto;vertical-align:-0.273em"> 章表述如下：

[![原书图文，第 511 页](../../scans/p0536/b009.png)](../../scans/p0536/b009.png)

<img class="inline-scan" src="../../scans/p0536/i014.png" alt="原书行内记号" width="20" height="29" style="width:0.282em;height:auto;vertical-align:0.296em"> 出于形式上的考虑，我们包含这样一种可能性：某些数 <img class="inline-scan" src="../../scans/p0536/i015.png" alt="原书行内记号" width="66" height="44" style="width:0.932em;height:auto;vertical-align:-0.099em"> 可能是

[![原书图文，第 511 页](../../scans/p0536/b010.png)](../../scans/p0536/b010.png)

零。如果从索引 <img class="inline-scan" src="../notation/p0536/expr-eab8ad7d86ffb0.png" alt="原书行内公式" width="59" height="52" style="width:0.833em;height:auto;vertical-align:-0.033em"> 开始的所有项（即当 <img class="inline-scan" src="../notation/p0536/expr-0dbec5329fe863.png" alt="原书行内公式" width="228" height="66" style="width:3.219em;height:auto;vertical-align:-0.160em"> 时）都为零，我们称该级数为终止级数。

<a id="page-537"></a>

## 第 512 页

[原始扫描页](../../scans/p0537.png)

<img class="inline-scan" src="../../scans/p0537/i001.png" alt="原书行内记号" width="56" height="61" style="width:0.686em;height:auto;vertical-align:-0.012em"> 级 <img class="inline-scan" src="../../scans/p0537/i002.png" alt="原书行内记号" width="41" height="43" style="width:0.502em;height:auto;vertical-align:-0.012em"> 收敛的充分必要条件是数

[![原书图文，第 512 页](../../scans/p0537/b001.png)](../../scans/p0537/b001.png)

<img class="inline-scan" src="../notation/p0537/expr-f6e91518ba1ddd.png" alt="原书行内公式" width="303" height="81" style="width:3.710em;height:auto;vertical-align:-0.225em"> 变得任意小，<img class="inline-scan" src="../notation/p0537/expr-aa871bffa95402.png" alt="原书行内公式" width="133" height="86" style="width:1.629em;height:auto;vertical-align:-0.287em"> 和 <img class="inline-scan" src="../notation/p0537/expr-246c0050b100ae.png" alt="原书行内公式" width="42" height="44" style="width:0.514em;height:auto;vertical-align:-0.029em"> 被选得足够大。

换句话说：<img class="inline-scan" src="../../scans/p0537/i003.png" alt="原书行内记号" width="54" height="61" style="width:0.661em;height:auto;vertical-align:-0.012em"> 级数收敛，当且仅当满足如下条件：对于 <img class="inline-scan" src="../../scans/p0537/i004.png" alt="原书行内记号" width="41" height="42" style="width:0.502em;height:auto;vertical-align:-0.012em"> 任一给定的正数 <img class="inline-scan" src="../../scans/p0537/i005.png" alt="原书行内记号" width="133" height="69" style="width:1.629em;height:auto;vertical-align:-0.147em">，总可以选取 <img class="inline-scan" src="../notation/p0537/m001.png" alt="原书行内记号" width="85" height="44" style="width:1.041em;height:auto;vertical-align:-0.004em"> 指标 <img class="inline-scan" src="../notation/p0537/m002.png" alt="原书行内记号" width="460" height="84" style="width:5.633em;height:auto;vertical-align:-0.237em">，使得 <img class="inline-scan" src="../notation/p0537/m003.png" alt="原书行内记号" width="44" height="44" style="width:0.539em;height:auto;vertical-align:-0.016em"> 如下方式，上述表达式 <img class="inline-scan" src="../notation/p0537/m004.png" alt="原书行内记号" width="311" height="82" style="width:3.808em;height:auto;vertical-align:-0.224em">。

[![原书图文，第 512 页](../../scans/p0537/b002.png)](../../scans/p0537/b002.png)

仅当 <img class="inline-scan" src="../notation/p0537/expr-8ccbda05c9fa67.png" alt="原书行内公式" width="682" height="74" style="width:8.351em;height:auto;vertical-align:-0.114em"> 成立时，<img class="inline-scan" src="../notation/p0537/expr-49b06e914b5356.png" alt="原书行内公式" width="54" height="53" style="width:0.661em;height:auto;vertical-align:-0.175em"> 小于。我们可以通过 <img class="inline-scan" src="../notation/p0537/expr-9c0db5bc7863a1.png" alt="原书行内公式" width="214" height="87" style="width:2.675em;height:auto;vertical-align:-0.280em"> 的几何级数来说明收敛性判别法。如果我们选择 <a class="formula-context" data-focus="0.35438,0.00000,0.47420,0.12208" href="../../scans/p0537/b003.png" aria-label="在原书图中定位此式">见原式</a>，则只需取 <img class="inline-scan" src="../notation/p0537/expr-da745359bd9c6b.png" alt="原书行内公式" width="234" height="59" style="width:2.925em;height:auto;vertical-align:-0.018em">。对于

[![原书图文，第 512 页](../../scans/p0537/b003.png)](../../scans/p0537/b003.png)

并且如果 <img class="inline-scan" src="../notation/p0537/expr-ba38045f479ae4.png" alt="原书行内公式" width="213" height="61" style="width:2.663em;height:auto;vertical-align:0.107em">如果我们取 <img class="inline-scan" src="../../scans/p0537/i009.png" alt="原书行内记号" width="27" height="31" style="width:0.338em;height:auto;vertical-align:0.025em"> 等于 <img class="inline-scan" src="../../scans/p0537/i010.png" alt="原书行内记号" width="139" height="79" style="width:1.738em;height:auto;vertical-align:-0.250em">，那么取 <img class="inline-scan" src="../../scans/p0537/i011.png" alt="原书行内记号" width="38" height="56" style="width:0.475em;height:auto;vertical-align:-0.013em"> 作为 <img class="inline-scan" src="../../scans/p0537/i012.png" alt="原书行内记号" width="76" height="68" style="width:0.950em;height:auto;vertical-align:-0.175em"> 的对应值就足够了，这很容易验证。

显然，级数收敛的一个必要条件是

[![原书图文，第 512 页](../../scans/p0537/b004.png)](../../scans/p0537/b004.png)

否则，该收敛准则显然无法对……成立。

[![原书图文，第 512 页](../../scans/p0537/b005.png)](../../scans/p0537/b005.png)

<img class="inline-scan" src="../notation/p0537/expr-695256253f8d1a.png" alt="原书行内公式" width="419" height="70" style="width:5.216em;height:auto;vertical-align:-0.117em"> 但这只是必要条件，绝非充分条件；相反，很容易找到一般项 <img class="inline-scan" src="../notation/p0537/m005.png" alt="原书行内记号" width="78" height="61" style="width:0.971em;height:auto;vertical-align:-0.254em"> 随 <img class="inline-scan" src="../notation/p0537/m007.png" alt="原书行内记号" width="42" height="44" style="width:0.523em;height:auto;vertical-align:-0.042em"> 增大而趋于 <img class="inline-scan" src="../notation/p0537/m006.png" alt="原书行内记号" width="44" height="62" style="width:0.548em;height:auto;vertical-align:-0.042em"> 的无穷级数，但其和不存在，因为部分和 <img class="inline-scan" src="../../scans/p0537/i014.png" alt="原书行内记号" width="69" height="59" style="width:0.863em;height:auto;vertical-align:-0.225em"> 随 <img class="inline-scan" src="../notation/p0537/m008.png" alt="原书行内记号" width="42" height="44" style="width:0.525em;height:auto;vertical-align:-0.030em"> 增大而无界。

举例。一个例子是级数

[![原书图文，第 512 页](../../scans/p0537/b006.png)](../../scans/p0537/b006.png)

其通项为 <a class="formula-context" data-focus="0.40615,0.46782,0.47968,0.60841" href="../../scans/p0537/b006.png" aria-label="在原书图中定位此式">见原式</a>。我们立即看到，当 <img class="inline-scan" src="../../scans/p0537/i017.png" alt="原书行内记号" width="38" height="41" style="width:0.472em;height:auto;vertical-align:-0.012em"> 增大时，<img class="inline-scan" src="../notation/p0537/m009.png" alt="原书行内记号" width="116" height="64" style="width:1.441em;height:auto;vertical-align:-0.029em"> 项的部分和会超过任何界限，因此该级数发散。

<a id="page-538"></a>

## 第 513 页

[原始扫描页](../../scans/p0538.png)

对于调和级数的经典例子，同样的结论也成立。

[![原书图文，第 513 页](../../scans/p0538/b001.png)](../../scans/p0538/b001.png)

由于 n 和 <img class="inline-scan" src="../notation/p0538/m001.png" alt="原书行内记号" width="272" height="62" style="width:3.169em;height:auto;vertical-align:-0.040em"> 可以选取使得 <img class="inline-scan" src="../../scans/p0538/i002.png" alt="原书行内记号" width="80" height="79" style="width:0.932em;height:auto;vertical-align:-0.221em"> 任意大，故级数发散，因为柯西判别法不适用；事实上，<img class="inline-scan" src="../notation/p0538/m002.png" alt="原书行内记号" width="115" height="64" style="width:1.340em;height:auto;vertical-align:-0.016em"> 项的部分和显然趋于无穷大，因为各项均为正。另一方面，由相同数字构成的交错级数

[![原书图文，第 513 页](../../scans/p0538/b002.png)](../../scans/p0538/b002.png)

收敛 <img class="inline-scan" src="../notation/p0538/m003.png" alt="原书行内记号" width="229" height="81" style="width:2.668em;height:auto;vertical-align:-0.213em"> 第 <img class="inline-scan" src="../notation/p0538/m004.png" alt="原书行内记号" width="348" height="86" style="width:4.054em;height:auto;vertical-align:-0.283em"> 章，其和为 <img class="inline-scan" src="../notation/p0538/m005.png" alt="原书行内记号" width="199" height="86" style="width:2.318em;height:auto;vertical-align:-0.272em">。发散级数中并非每一项都……<img class="inline-scan" src="../notation/p0538/expr-24eadc18360183.png" alt="原书行内公式" width="70" height="62" style="width:0.816em;height:auto;vertical-align:-0.213em">趋于<img class="inline-scan" src="../notation/p0538/expr-9826fcf58e17a0.png" alt="原书行内公式" width="152" height="65" style="width:1.771em;height:auto;vertical-align:-0.097em">或<img class="inline-scan" src="../notation/p0538/m006.png" alt="原书行内记号" width="176" height="48" style="width:2.050em;height:auto;vertical-align:-0.040em">因此，在该级数中我们看到，部分和 <img class="inline-scan" src="../../scans/p0538/i004.png" alt="原书行内记号" width="66" height="60" style="width:0.769em;height:auto;vertical-align:-0.233em"> 交替地取值为 <img class="inline-scan" src="../notation/p0538/m007.png" alt="原书行内记号" width="28" height="61" style="width:0.326em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0538/m008.png" alt="原书行内记号" width="42" height="62" style="width:0.489em;height:auto;vertical-align:-0.028em">；由于这种前后振荡，它既不趋于确定的极限，其数值也不超过任何界限而无限增大。

以下事实虽然显而易见，但非常重要，应予注意。级数 <img class="inline-scan" src="../../scans/p0538/i006.png" alt="原书行内记号" width="42" height="42" style="width:0.509em;height:auto;vertical-align:-0.012em"> 的收敛或发散，不因插入 <img class="inline-scan" src="../../scans/p0538/i007.png" alt="原书行内记号" width="40" height="42" style="width:0.485em;height:auto;vertical-align:-0.024em"> 有限项或删去 <img class="inline-scan" src="../../scans/p0538/i008.png" alt="原书行内记号" width="40" height="41" style="width:0.485em;height:auto;vertical-align:0.000em"> 有限项而改变。就收敛或发散而言，无论我们从第 <img class="inline-scan" src="../notation/p0538/m009.png" alt="原书行内记号" width="92" height="62" style="width:1.072em;height:auto;vertical-align:-0.225em"> 项、第 <img class="inline-scan" src="../notation/p0538/m010.png" alt="原书行内记号" width="89" height="59" style="width:1.037em;height:auto;vertical-align:-0.179em"> 项、第 <img class="inline-scan" src="../../scans/p0538/i010.png" alt="原书行内记号" width="88" height="59" style="width:1.025em;height:auto;vertical-align:-0.210em"> 项还是任意其他项开始求和，都毫无影响。

[![原书图文，第 513 页](../../scans/p0538/b003.png)](../../scans/p0538/b003.png)

<img class="inline-scan" src="../../scans/p0538/i011.png" alt="原书行内记号" width="60" height="61" style="width:0.727em;height:auto;vertical-align:-0.024em"> 绝对收敛与条件收敛

[![原书图文，第 513 页](../../scans/p0538/b004.png)](../../scans/p0538/b004.png)

调和级数 <img class="inline-scan" src="../notation/p0538/m011.png" alt="原书行内记号" width="297" height="81" style="width:3.460em;height:auto;vertical-align:-0.237em"> ! <img class="inline-scan" src="../notation/p0538/m012.png" alt="原书行内记号" width="66" height="65" style="width:0.769em;height:auto;vertical-align:-0.132em"> ! ... 发散，但如果改变每一项的符号，则所得的关于 <img class="inline-scan" src="../notation/p0538/m013.png" alt="原书行内记号" width="181" height="84" style="width:2.109em;height:auto;vertical-align:-0.248em"> 的级数收敛。

[![原书图文，第 513 页](../../scans/p0538/b005.png)](../../scans/p0538/b005.png)

另一方面，当 0 ≤ q < 1 时，几何级数 1 − q + q² − q³ + ⋯ 收敛，其和为 1/(1 + q)。若将所有的符号都改为正号，就得到级数

[![原书图文，第 513 页](../../scans/p0538/b006.png)](../../scans/p0538/b006.png)

这也是收敛的，其和为 <img class="inline-scan" src="../notation/p0538/m014.png" alt="原书行内记号" width="337" height="88" style="width:3.926em;height:auto;vertical-align:-0.249em">。

<a id="page-539"></a>

## 第 514 页

[原始扫描页](../../scans/p0539.png)

此处出现一种我们必须加以考察的区别。对于各项均为正项的级数，只有两种可能的情况：要么它收敛，要么部分和随着 <img class="inline-scan" src="../../scans/p0539/i001.png" alt="原书行内记号" width="39" height="42" style="width:0.454em;height:auto;vertical-align:-0.035em"> 的增加而趋于无穷大。对于部分和，由于它是单调递增数列，若它们保持 <img class="inline-scan" src="../../scans/p0539/i002.png" alt="原书行内记号" width="323" height="78" style="width:3.763em;height:auto;vertical-align:-0.198em">，则必收敛。当且仅当各项随着 <img class="inline-scan" src="../../scans/p0539/i003.png" alt="原书行内记号" width="40" height="41" style="width:0.466em;height:auto;vertical-align:0.000em"> 的增加足够快地趋于零时，级数才收敛；另一方面，若各项根本不趋于零，或趋于零的速度太慢，则级数发散。然而，对于某些项为正、某些项为负的级数，变号可能引起收敛，即由于正项导致部分和增加过多，但被负项所补偿，使得

[![原书图文，第 514 页](../../scans/p0539/b001.png)](../../scans/p0539/b001.png)

作为最终结果，一个确定的极限被逼近。

为了更好地理解这一点，我们考虑一个具有正项和负项的级数 <img class="inline-scan" src="../notation/p0539/m001.png" alt="原书行内记号" width="69" height="66" style="width:0.804em;height:auto;vertical-align:-0.296em">，并构造一个与之比较的级数，该级数具有相同的项，但所有项均为正号，即

[![原书图文，第 514 页](../../scans/p0539/b002.png)](../../scans/p0539/b002.png)

|a| <img class="inline-scan" src="../notation/p0539/m002.png" alt="原书行内记号" width="66" height="65" style="width:0.651em;height:auto;vertical-align:-0.014em"> |a| <img class="inline-scan" src="../notation/p0539/m003.png" alt="原书行内记号" width="64" height="64" style="width:0.631em;height:auto;vertical-align:-0.014em"> ... <img class="inline-scan" src="../notation/p0539/m004.png" alt="原书行内记号" width="332" height="137" style="width:3.274em;height:auto;vertical-align:-0.182em"> 如果该级数收敛，则对于足够大的 n 和 <img class="inline-scan" src="../notation/p0539/m005.png" alt="原书行内记号" width="251" height="70" style="width:2.924em;height:auto;vertical-align:-0.191em">，表达式

[![原书图文，第 514 页](../../scans/p0539/b003.png)](../../scans/p0539/b003.png)

一定可以任意小，因为有如下关系：

[![原书图文，第 514 页](../../scans/p0539/b004.png)](../../scans/p0539/b004.png)

左边的表达式也任意小，因此由柯西

[![原书图文，第 514 页](../../scans/p0539/b005.png)](../../scans/p0539/b005.png)

检验原级！<img class="inline-scan" src="../notation/p0539/m006.png" alt="原书行内记号" width="70" height="67" style="width:0.816em;height:auto;vertical-align:-0.284em"> 收敛。在这种情况下，称原级绝对收敛。其收敛性源于各项的绝对小，而与符号的改变无关。

另一方面，如果项为 l_{n}a_{n} 的级数发散而原级数仍收敛，则称原级数条件收敛。条件收敛源于异号项相互抵消。

莱布尼茨判别法。对于条件收敛，莱布尼茨判别法经常是有用的：

如果 <img class="inline-scan" src="../../scans/p0539/i008.png" alt="原书行内记号" width="40" height="43" style="width:0.485em;height:auto;vertical-align:0.000em"> 级各项的符号是交替的，并且它们的绝对值 <img class="inline-scan" src="../notation/p0539/expr-51ee7d4c4e77aa.png" alt="原书行内公式" width="268" height="83" style="width:3.248em;height:auto;vertical-align:-0.186em"> 单调趋于 <img class="inline-scan" src="../notation/p0539/expr-e6d22c737f0903.png" alt="原书行内公式" width="483" height="85" style="width:5.855em;height:auto;vertical-align:-0.246em">，那么

[![原书图文，第 514 页](../../scans/p0539/b007.png)](../../scans/p0539/b007.png)

级数！<img class="inline-scan" src="../notation/p0539/m007.png" alt="原书行内记号" width="67" height="62" style="width:0.781em;height:auto;vertical-align:-0.215em"> 收敛。[例如：莱布尼茨级数，<img class="inline-scan" src="../notation/p0539/m008.png" alt="原书行内记号" width="417" height="88" style="width:4.858em;height:auto;vertical-align:-0.296em">]

<a id="page-540"></a>

## 第 515 页

[原始扫描页](../../scans/p0540.png)

[![原书图文，第 515 页](../../scans/p0540/b001.png)](../../scans/p0540/b001.png)

对于证明，我们假设 a <img class="inline-scan" src="../notation/p0540/expr-4f7726b452ece7.png" alt="原书行内公式" width="211" height="77" style="width:2.584em;height:auto;vertical-align:-0.200em">，这并不限制论证的普遍性，并将级数写成如下形式

[![原书图文，第 515 页](../../scans/p0540/b002.png)](../../scans/p0540/b002.png)

其中所有项 <img class="inline-scan" src="../../scans/p0540/i001.png" alt="原书行内记号" width="75" height="79" style="width:0.918em;height:auto;vertical-align:-0.245em"> 均为正，<img class="inline-scan" src="../../scans/p0540/i002.png" alt="原书行内记号" width="77" height="79" style="width:0.943em;height:auto;vertical-align:-0.220em"> 趋于零，且条件 <img class="inline-scan" src="../notation/p0540/m001.png" alt="原书行内记号" width="349" height="85" style="width:4.273em;height:auto;vertical-align:-0.311em"> 成立。若我们将项以两种不同的方式分组

[![原书图文，第 515 页](../../scans/p0540/b003.png)](../../scans/p0540/b003.png)

我们看到，部分和 <a class="formula-context" data-focus="0.54962,0.24154,0.68816,0.30497" href="../../scans/p0540/b003.png" aria-label="在原书图中定位此式">见原式</a> 满足以下两个关系：另一方面，<img class="inline-scan" src="../notation/p0540/m002.png" alt="原书行内记号" width="571" height="81" style="width:6.985em;height:auto;vertical-align:-0.225em"> 和 <img class="inline-scan" src="../notation/p0540/m003.png" alt="原书行内记号" width="588" height="84" style="width:7.193em;height:auto;vertical-align:-0.201em">。奇数项部分和 <img class="inline-scan" src="../notation/p0540/m004.png" alt="原书行内记号" width="320" height="59" style="width:3.918em;height:auto;vertical-align:-0.250em"> 因此构成一个单调递减数列，见图 7.1。交错级数的收敛性。

因此，该序列在没有任何情况下低于数值 <img class="inline-scan" src="../../scans/p0540/i004.png" alt="原书行内记号" width="88" height="58" style="width:1.078em;height:auto;vertical-align:-0.220em">，故该序列具有极限 <img class="inline-scan" src="../notation/p0540/m005.png" alt="原书行内记号" width="358" height="86" style="width:4.384em;height:auto;vertical-align:-0.299em">。偶数部分和 <img class="inline-scan" src="../notation/p0540/m006.png" alt="原书行内记号" width="320" height="60" style="width:3.918em;height:auto;vertical-align:-0.201em"> 同样构成一个单调递增数列，其各项均不超过固定数 <img class="inline-scan" src="../notation/p0540/m007.png" alt="原书行内记号" width="80" height="59" style="width:0.980em;height:auto;vertical-align:-0.238em">，因此该数列必有一个极限值 <img class="inline-scan" src="../../scans/p0540/i010.png" alt="原书行内记号" width="95" height="65" style="width:1.163em;height:auto;vertical-align:0.061em">。由于数 <img class="inline-scan" src="../notation/p0540/m008.png" alt="原书行内记号" width="97" height="61" style="width:1.188em;height:auto;vertical-align:-0.250em"> 与 <img class="inline-scan" src="../notation/p0540/m009.png" alt="原书行内记号" width="164" height="63" style="width:2.008em;height:auto;vertical-align:-0.274em"> 仅相差一个

[![原书图文，第 515 页](../../scans/p0540/b004.png)](../../scans/p0540/b004.png)

数<img class="inline-scan" src="../notation/p0540/expr-d9e81bec5cb6ba.png" alt="原书行内公式" width="172" height="84" style="width:2.106em;height:auto;vertical-align:-0.274em">趋近于<a class="formula-context" data-focus="0.44614,0.04132,0.47534,1.00000" href="../../scans/p0540/b004.png" aria-label="在原书图中定位此式">见原式</a>当<img class="inline-scan" src="../notation/p0540/expr-b1e1150cc5fbc3.png" alt="原书行内公式" width="41" height="43" style="width:0.502em;height:auto;vertical-align:-0.017em">增加，极限值 L 和<img class="inline-scan" src="../../scans/p0540/i012.png" alt="原书行内记号" width="74" height="65" style="width:0.906em;height:auto;vertical-align:-0.049em">彼此相等。也就是说，偶项部分和与奇项部分和趋于同一极限，我们现将其记为 <img class="inline-scan" src="../notation/p0540/m010.png" alt="原书行内记号" width="177" height="81" style="width:2.167em;height:auto;vertical-align:-0.225em"> 图 <img class="inline-scan" src="../notation/p0540/m011.png" alt="原书行内记号" width="151" height="80" style="width:1.849em;height:auto;vertical-align:-0.176em">。然而，这暗示我们的级数是收敛的，正如前述；它的

[![原书图文，第 515 页](../../scans/p0540/b005.png)](../../scans/p0540/b005.png)

和是 <img class="inline-scan" src="../notation/p0540/m012.png" alt="原书行内记号" width="68" height="62" style="width:0.833em;height:auto;vertical-align:-0.054em"> <img class="inline-scan" src="../notation/p0540/m013.png" alt="原书行内记号" width="32" height="35" style="width:0.430em;height:auto;vertical-align:0.276em"> 阿贝尔判别法。一个包含莱布尼茨判别法作为特例的级数收敛判别法是阿贝尔收敛判别法。设 <img class="inline-scan" src="../notation/p0540/m014.png" alt="原书行内记号" width="334" height="68" style="width:4.090em;height:auto;vertical-align:-0.238em"> ... 为一个无穷级数，其部分和 <img class="inline-scan" src="../notation/p0540/m015.png" alt="原书行内记号" width="333" height="67" style="width:4.078em;height:auto;vertical-align:-0.250em"> ... <img class="inline-scan" src="../notation/p0540/m016.png" alt="原书行内记号" width="154" height="64" style="width:1.886em;height:auto;vertical-align:-0.201em"> 独立于 <img class="inline-scan" src="../notation/p0540/m017.png" alt="原书行内记号" width="57" height="40" style="width:0.698em;height:auto;vertical-align:0.056em"> 有界。设 <img class="inline-scan" src="../notation/p0540/m018.png" alt="原书行内记号" width="198" height="62" style="width:2.424em;height:auto;vertical-align:-0.286em"> ... 为一列正数，单调递减趋于零。那么，无穷级数

[![原书图文，第 515 页](../../scans/p0540/b006.png)](../../scans/p0540/b006.png)

<a id="page-541"></a>

## 第 516 页

[原始扫描页](../../scans/p0541.png)

[![原书图文，第 516 页](../../scans/p0541/b001.png)](../../scans/p0541/b001.png)

收敛。对于特殊级数 <a class="formula-context" data-focus="0.43330,0.00000,0.56666,0.53500" href="../../scans/p0541/b001.png" aria-label="在原书图中定位此式">见原式</a> ... <a class="formula-context" data-focus="0.62386,0.00000,0.93503,0.53500" href="../../scans/p0541/b001.png" aria-label="在原书图中定位此式">见原式</a> ...，我们发现 <img class="inline-scan" src="../notation/p0541/expr-e7071cfed70792.png" alt="原书行内公式" width="525" height="77" style="width:6.140em;height:auto;vertical-align:-0.274em"> ... 收敛，这是莱布尼茨判别法。若应用柯西判别法，利用“分部求和”来估计，则证明即得。

[![原书图文，第 516 页](../../scans/p0541/b002.png)](../../scans/p0541/b002.png)

其中 M 是各 |sᵢ| 的一个上界。由于 pₙ₊₁ → 0，由柯西准则可知级数 (2) 收敛。

<img class="inline-scan" src="../notation/p0541/m004.png" alt="原书行内记号" width="117" height="64" style="width:1.363em;height:auto;vertical-align:-0.039em"> 结论，我们关于绝对收敛与条件收敛之间的根本区别再作一般性说明。

[![原书图文，第 516 页](../../scans/p0541/b003.png)](../../scans/p0541/b003.png)

收敛性。我们考虑一个收敛级数 <a class="formula-context" data-focus="0.59563,0.36039,0.66587,0.50670" href="../../scans/p0541/b003.png" aria-label="在原书图中定位此式">见原式</a>。我们将级数的正项记为 <img class="inline-scan" src="../notation/p0541/m005.png" alt="原书行内记号" width="496" height="65" style="width:5.779em;height:auto;vertical-align:-0.238em">，负项记为 <img class="inline-scan" src="../notation/p0541/m006.png" alt="原书行内记号" width="160" height="66" style="width:1.864em;height:auto;vertical-align:-0.249em"> <img class="inline-scan" src="../notation/p0541/expr-4b8f2f22530475.png" alt="原书行内公式" width="355" height="67" style="width:4.136em;height:auto;vertical-align:-0.249em">，……如果我们构造给定级数的第 <img class="inline-scan" src="../notation/p0541/expr-ae5ac59ac11001.png" alt="原书行内公式" width="117" height="65" style="width:1.363em;height:auto;vertical-align:0.007em"> 个部分和 <a class="formula-context" data-focus="0.68219,0.78925,0.81917,0.93556" href="../../scans/p0541/b003.png" aria-label="在原书图中定位此式">见原式</a>，那么其中包含若干项，例如 <img class="inline-scan" src="../../scans/p0541/i004.png" alt="原书行内记号" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.175em"> 个正项和若干项，

[![原书图文，第 516 页](../../scans/p0541/b004.png)](../../scans/p0541/b004.png)

说负项中必须出现 <img class="inline-scan" src="../notation/p0541/expr-962d633f39e748.png" alt="原书行内公式" width="93" height="81" style="width:1.083em;height:auto;vertical-align:-0.190em">，其中 <img class="inline-scan" src="../notation/p0541/expr-d94e4591e51705.png" alt="原书行内公式" width="478" height="76" style="width:5.569em;height:auto;vertical-align:-0.120em"> 此外，如果级数中正项的个数以及负项的个数都是无限的，那么两个数 <img class="inline-scan" src="../notation/p0541/m007.png" alt="原书行内记号" width="64" height="67" style="width:0.746em;height:auto;vertical-align:-0.027em"> 和 <img class="inline-scan" src="../../scans/p0541/i006.png" alt="原书行内记号" width="73" height="65" style="width:0.850em;height:auto;vertical-align:-0.047em"> 将随着 <img class="inline-scan" src="../../scans/p0541/i007.png" alt="原书行内记号" width="40" height="42" style="width:0.466em;height:auto;vertical-align:-0.023em"> 的增加而无界地增大。我们立刻看到

[![原书图文，第 516 页](../../scans/p0541/b005.png)](../../scans/p0541/b005.png)

部分和 <img class="inline-scan" src="../notation/p0541/expr-37a4bd7ccdf498.png" alt="原书行内公式" width="70" height="63" style="width:0.816em;height:auto;vertical-align:-0.237em"> 仅仅等于正项级数的部分和 <a class="formula-context" data-focus="0.88135,0.04569,0.94086,0.13848" href="../../scans/p0541/b005.png" aria-label="在原书图中定位此式">见原式</a> 加上负项级数的部分和 <a class="formula-context" data-focus="0.71619,0.18075,0.81314,0.27354" href="../../scans/p0541/b005.png" aria-label="在原书图中定位此式">见原式</a>。如果给定的级数绝对收敛，那么正项级数 <a class="formula-context" data-focus="0.18373,0.44922,0.24229,0.54201" href="../../scans/p0541/b005.png" aria-label="在原书图中定位此式">见原式</a> 和负项绝对值级数 <a class="formula-context" data-focus="0.09342,0.58435,0.15456,0.67714" href="../../scans/p0541/b005.png" aria-label="在原书图中定位此式">见原式</a> 必然都收敛。因为如下<img class="inline-scan" src="../notation/p0541/expr-7cfc2a44872dab.png" alt="原书行内公式" width="65" height="44" style="width:0.757em;height:auto;vertical-align:-0.028em">增加，则部分和<a class="formula-context" data-focus="0.01136,0.72129,0.07475,0.81408" href="../../scans/p0541/b005.png" aria-label="在原书图中定位此式">见原式</a>且<a class="formula-context" data-focus="0.15136,0.72129,0.21136,0.81408" href="../../scans/p0541/b005.png" aria-label="在原书图中定位此式">见原式</a>是单调不减数列，其上界为……绝对收敛级数的和随后简单地等于仅由正项组成的级数的和加上仅由负项组成的级数的和，或者说，等于正项级数与负项级数之差。

<a id="page-542"></a>

## 第 517 页

[原始扫描页](../../scans/p0542.png)

[![原书图文，第 517 页](../../scans/p0542/b001.png)](../../scans/p0542/b001.png)

对于 <a class="formula-context" data-focus="0.10678,0.30567,0.41658,0.77815" href="../../scans/p0542/b001.png" aria-label="在原书图中定位此式">见原式</a>，当 <img class="inline-scan" src="../notation/p0542/expr-2fb418d55bc658.png" alt="原书行内公式" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.005em"> 增加时，<img class="inline-scan" src="../notation/p0542/expr-6bd26bb4c371aa.png" alt="原书行内公式" width="64" height="67" style="width:0.746em;height:auto;vertical-align:-0.005em"> 和 <img class="inline-scan" src="../notation/p0542/expr-d97aebc489fea0.png" alt="原书行内公式" width="74" height="68" style="width:0.862em;height:auto;vertical-align:-0.016em"> 也随之增加至无穷大，因此左边的极限必须等于右边两个和的差。如果级数中只包含有限个特定符号的项，事实便相应地简化。另一方面，如果级数不绝对收敛，但条件收敛，那么级数

[![原书图文，第 517 页](../../scans/p0542/b002.png)](../../scans/p0542/b002.png)

<a class="formula-context" data-focus="0.01566,0.23595,0.07869,0.75615" href="../../scans/p0542/b002.png" aria-label="在原书图中定位此式">见原式</a> 与 <a class="formula-context" data-focus="0.14749,0.23595,0.20850,0.75615" href="../../scans/p0542/b002.png" aria-label="在原书图中定位此式">见原式</a> 必须均发散。若两者均收敛，则级数将绝对收敛，这与我们的假设相悖。若仅

[![原书图文，第 517 页](../../scans/p0542/b003.png)](../../scans/p0542/b003.png)

若一个发散，记为 <a class="formula-context" data-focus="0.26403,0.06566,0.33495,0.21386" href="../../scans/p0542/b003.png" aria-label="在原书图中定位此式">见原式</a>，而另一个收敛，则正负部分分离，<a class="formula-context" data-focus="0.41623,0.28149,0.67160,0.42969" href="../../scans/p0542/b003.png" aria-label="在原书图中定位此式">见原式</a> 表明该级数不可能收敛；因为随着 <img class="inline-scan" src="../notation/p0542/m001.png" alt="原书行内记号" width="41" height="44" style="width:0.478em;height:auto;vertical-align:-0.016em"> 增加，<img class="inline-scan" src="../notation/p0542/m002.png" alt="原书行内记号" width="62" height="67" style="width:0.722em;height:auto;vertical-align:-0.016em"> 和! <img class="inline-scan" src="../notation/p0542/m003.png" alt="原书行内记号" width="79" height="66" style="width:0.920em;height:auto;vertical-align:-0.273em"> 会趋于无穷大，而项 <a class="formula-context" data-focus="0.42356,0.77945,0.48512,0.92765" href="../../scans/p0542/b003.png" aria-label="在原书图中定位此式">见原式</a> 会趋于一个确定的极限，因此部分和 <img class="inline-scan" src="../../scans/p0542/i001.png" alt="原书行内记号" width="70" height="59" style="width:0.816em;height:auto;vertical-align:-0.198em"> 也会趋于无穷大。

因此我们看到，<img class="inline-scan" src="../../scans/p0542/i002.png" alt="原书行内记号" width="41" height="43" style="width:0.497em;height:auto;vertical-align:-0.024em"> 条件收敛级数不能是

[![原书图文，第 517 页](../../scans/p0542/b004.png)](../../scans/p0542/b004.png)

认为 <img class="inline-scan" src="../notation/p0542/m004.png" alt="原书行内记号" width="77" height="45" style="width:0.933em;height:auto;vertical-align:-0.029em"> 由 <img class="inline-scan" src="../notation/p0542/m005.png" alt="原书行内记号" width="446" height="89" style="width:5.406em;height:auto;vertical-align:-0.308em"> 两个收敛级数，一个由其正项组成，另一个由其负项的绝对值组成。

与此事实密切相关的是绝对收敛与条件收敛级数之间的另一差异，我们将简要地

[![原书图文，第 517 页](../../scans/p0542/b005.png)](../../scans/p0542/b005.png)

<img class="inline-scan" src="../notation/p0542/m006.png" alt="原书行内记号" width="99" height="63" style="width:1.153em;height:auto;vertical-align:-0.027em"> 项的重新排列 有限和具有这样的性质：我们可以改变项的顺序，或者说，可以随意重新排列项，而和的值保持不变。产生如下问题：无穷级数项的次序改变的确切含义是什么？这样的重排是否改变和的值？虽然在有限和中中不存在困难，例如，可以按逆序相加各项，但在无穷级数中则不存在这种可能性；因为没有最后一项可以开始。现在，无穷级数改变求和次序仅意味着：我们说级数 a <img class="inline-scan" src="../notation/p0542/m008.png" alt="原书行内记号" width="475" height="69" style="width:5.938em;height:auto;vertical-align:-0.218em"> ... 经重排变换为级数 <img class="inline-scan" src="../notation/p0542/m009.png" alt="原书行内记号" width="335" height="76" style="width:4.188em;height:auto;vertical-align:-0.218em"> <img class="inline-scan" src="../notation/p0542/m010.png" alt="原书行内记号" width="156" height="75" style="width:1.950em;height:auto;vertical-align:-0.230em"> ...，前提是第一个级数的每一项 <img class="inline-scan" src="../notation/p0542/m011.png" alt="原书行内记号" width="71" height="54" style="width:0.888em;height:auto;vertical-align:-0.205em"> 在第二个级数中恰好出现一次，反之亦然。例如，<img class="inline-scan" src="../notation/p0542/m012.png" alt="原书行内记号" width="71" height="54" style="width:0.888em;height:auto;vertical-align:-0.168em"> 的位移量可能随着 <img class="inline-scan" src="../../scans/p0542/i018.png" alt="原书行内记号" width="38" height="38" style="width:0.475em;height:auto;vertical-align:0.000em"> 的增加而趋于无穷大；唯一重要的是，<img class="inline-scan" src="../../scans/p0542/i019.png" alt="原书行内记号" width="73" height="57" style="width:0.913em;height:auto;vertical-align:-0.225em"> 必须出现在新级数的某一项中。如果某些项在级数中移至较后的位置，那么其他项也必须相应地移至……

<a id="page-543"></a>

## 第 518 页

[原始扫描页](../../scans/p0543.png)

先前的位置。例如，该级数

[![原书图文，第 518 页](../../scans/p0543/b001.png)](../../scans/p0543/b001.png)

是几何级数 <img class="inline-scan" src="../notation/p0543/m002.png" alt="原书行内记号" width="448" height="86" style="width:5.600em;height:auto;vertical-align:-0.329em"> 的 <img class="inline-scan" src="../notation/p0543/m001.png" alt="原书行内记号" width="500" height="86" style="width:6.250em;height:auto;vertical-align:-0.317em">。

关于改变求和次序，绝对收敛级数与条件收敛级数之间存在一个根本性的区别。

在绝对收敛级数的项重排中，不影响其收敛性，且级数和的值保持不变，这完全等同于 <img class="inline-scan" src="../notation/p0543/m004.png" alt="原书行内记号" width="152" height="54" style="width:1.940em;height:auto;vertical-align:-0.031em"> 有限和的情况。

另一方面，对于条件收敛级数，通过级数的适当重排，其和的值可以任意改变，

[![原书图文，第 518 页](../../scans/p0543/b002.png)](../../scans/p0543/b002.png)

并且，该级数甚至可以使其发散，如果这是所期望的话。

上述事实中的第一条，关于绝对收敛级数，是容易建立的。让我们首先假设，我们的级数仅由正项组成，

[![原书图文，第 518 页](../../scans/p0543/b003.png)](../../scans/p0543/b003.png)

并考虑第 <img class="inline-scan" src="../notation/p0543/expr-e14c2e7b351a6d.png" alt="原书行内公式" width="107" height="58" style="width:1.338em;height:auto;vertical-align:-0.030em"> 个部分和 <a class="formula-context" data-focus="0.45849,0.10796,0.51836,0.36328" href="../../scans/p0543/b003.png" aria-label="在原书图中定位此式">见原式</a> ! <a class="formula-context" data-focus="0.56076,0.10796,0.59312,0.36328" href="../../scans/p0543/b003.png" aria-label="在原书图中定位此式">见原式</a>。该部分和的所有项均出现在重排级数的第 <img class="inline-scan" src="../notation/p0543/expr-5128db43373239.png" alt="原书行内公式" width="128" height="58" style="width:1.600em;height:auto;vertical-align:-0.017em"> 个部分和 <a class="formula-context" data-focus="0.43004,0.61882,0.49333,0.87414" href="../../scans/p0543/b003.png" aria-label="在原书图中定位此式">见原式</a> ! <a class="formula-context" data-focus="0.53570,0.61882,0.56141,0.87414" href="../../scans/p0543/b003.png" aria-label="在原书图中定位此式">见原式</a> 中，只要 <img class="inline-scan" src="../../scans/p0543/i005.png" alt="原书行内记号" width="58" height="38" style="width:0.725em;height:auto;vertical-align:-0.013em"> 取得足够大即可。因此 <img class="inline-scan" src="../../scans/p0543/i006.png" alt="原书行内记号" width="265" height="65" style="width:3.313em;height:auto;vertical-align:-0.175em"> 另一方面，我们

[![原书图文，第 518 页](../../scans/p0543/b004.png)](../../scans/p0543/b004.png)

可以确定一个足够大的指标 <img class="inline-scan" src="../notation/p0543/expr-be53a8dedb4026.png" alt="原书行内公式" width="60" height="54" style="width:0.750em;height:auto;vertical-align:-0.005em">，使得前一个级数的部分和 <a class="formula-context" data-focus="0.71511,0.17877,0.78195,0.51799" href="../../scans/p0543/b004.png" aria-label="在原书图中定位此式">见原式</a> ! <a class="formula-context" data-focus="0.82439,0.17877,0.84968,0.51799" href="../../scans/p0543/b004.png" aria-label="在原书图中定位此式">见原式</a> 包含所有的项 <img class="inline-scan" src="../notation/p0543/m005.png" alt="原书行内记号" width="475" height="75" style="width:5.938em;height:auto;vertical-align:-0.217em">。因此，<img class="inline-scan" src="../notation/p0543/m006.png" alt="原书行内记号" width="455" height="72" style="width:5.688em;height:auto;vertical-align:-0.179em"> 成立，其中 <img class="inline-scan" src="../notation/p0543/m007.png" alt="原书行内记号" width="51" height="56" style="width:0.638em;height:auto;vertical-align:-0.042em"> 为第一级级数的和。因此，对于所有充分大的 <img class="inline-scan" src="../notation/p0543/m008.png" alt="原书行内记号" width="60" height="40" style="width:0.750em;height:auto;vertical-align:-0.004em"> 值，我们有 <img class="inline-scan" src="../../scans/p0543/i009.png" alt="原书行内记号" width="444" height="68" style="width:5.550em;height:auto;vertical-align:-0.163em">；由于 <img class="inline-scan" src="../../scans/p0543/i010.png" alt="原书行内记号" width="62" height="52" style="width:0.775em;height:auto;vertical-align:-0.163em"> 可以与 <img class="inline-scan" src="../notation/p0543/m009.png" alt="原书行内记号" width="52" height="56" style="width:0.650em;height:auto;vertical-align:0.008em"> 相差任意小的量，因此重排级数也收敛，事实上收敛于与原级数相同的极限 <img class="inline-scan" src="../../scans/p0543/i012.png" alt="原书行内记号" width="51" height="55" style="width:0.638em;height:auto;vertical-align:-0.013em">。

若绝对收敛级数同时含有正项与负项，事实上可将其视为两个仅含正项的级数之差。由于原级数的重排中，这两个级数各自仅发生重排，因而仍收敛于原值，故原级数重排后亦收敛于同一值。由前述情形可知，新级数绝对收敛，因此它是两个重排后的正项级数之差。

对初学者而言，刚刚证明的事实可能显得微不足道。然而，可以通过一个反例来表明：该命题确实需要证明，且在此证明中绝对收敛性是不可或缺的。我们取熟知的 <img class="inline-scan" src="../../scans/p0543/i017.png" alt="原书行内记号" width="194" height="79" style="width:2.425em;height:auto;vertical-align:-0.275em"> 级数，并将其乘以因子 <img class="inline-scan" src="../../scans/p0543/i018.png" alt="原书行内记号" width="55" height="79" style="width:0.688em;height:auto;vertical-align:-0.188em">，结果如下：

[![原书图文，第 518 页](../../scans/p0543/b005.png)](../../scans/p0543/b005.png)

对于每一个 <img class="inline-scan" src="../notation/p0543/expr-0532ae96d5dba0.png" alt="原书行内公式" width="191" height="60" style="width:2.605em;height:auto;vertical-align:-0.127em">，将满足 <img class="inline-scan" src="../notation/p0543/expr-a2938e69eb3a84.png" alt="原书行内公式" width="449" height="66" style="width:6.123em;height:auto;vertical-align:-0.182em"> 的项 <img class="inline-scan" src="../notation/p0543/expr-e8e64b6cea2a00.png" alt="原书行内公式" width="62" height="73" style="width:0.845em;height:auto;vertical-align:-0.291em"> 按逆序写出。

<a id="page-544"></a>

## 第 519 页

[原始扫描页](../../scans/p0544.png)

并相加，将垂直排列的项合并 <img class="inline-scan" src="../../scans/p0544/i001.png" alt="原书行内记号" width="320" height="62" style="width:4.085em;height:auto;vertical-align:-0.026em">，于是我们得到

[![原书图文，第 519 页](../../scans/p0544/b001.png)](../../scans/p0544/b001.png)

显然，这一级数可以通过重新排列原级数而得到，然而级数和的值却乘以了因子 n!。

不难想象，这一看似矛盾的发现对十八世纪的数学家们产生了何种影响：他们习惯于在不考虑级数收敛性的情况下处理无穷级数。

<img class="inline-scan" src="../../scans/p0544/i002.png" alt="原书行内记号" width="144" height="56" style="width:1.838em;height:auto;vertical-align:-0.013em"> 将给出关于条件收敛级数项序改变时其和的变化 <img class="inline-scan" src="../../scans/p0544/i003.png" alt="原书行内记号" width="141" height="72" style="width:1.800em;height:auto;vertical-align:-0.204em"> 的定理的证明，尽管我们无需使用此结果。设 <img class="inline-scan" src="../notation/p0544/m001.png" alt="原书行内记号" width="206" height="62" style="width:2.630em;height:auto;vertical-align:-0.261em"> … 为级数的正项，<img class="inline-scan" src="../notation/p0544/m002.png" alt="原书行内记号" width="324" height="62" style="width:4.136em;height:auto;vertical-align:-0.261em"> … 为级数的负项。由于绝对值 <img class="inline-scan" src="../../scans/p0544/i006.png" alt="原书行内记号" width="101" height="71" style="width:1.289em;height:auto;vertical-align:-0.166em"> 随 <img class="inline-scan" src="../notation/p0544/m004.png" alt="原书行内记号" width="39" height="40" style="width:0.498em;height:auto;vertical-align:-0.018em"> 增大而趋于 <img class="inline-scan" src="../notation/p0544/m003.png" alt="原书行内记号" width="40" height="57" style="width:0.511em;height:auto;vertical-align:-0.005em">，因此数 <img class="inline-scan" src="../notation/p0544/m005.png" alt="原书行内记号" width="83" height="62" style="width:1.060em;height:auto;vertical-align:-0.312em"> 与 <img class="inline-scan" src="../notation/p0544/m006.png" alt="原书行内记号" width="72" height="63" style="width:0.919em;height:auto;vertical-align:-0.324em"> 也必须随 <img class="inline-scan" src="../notation/p0544/m008.png" alt="原书行内记号" width="38" height="40" style="width:0.485em;height:auto;vertical-align:-0.031em"> 增大而趋于 <img class="inline-scan" src="../notation/p0544/m007.png" alt="原书行内记号" width="41" height="57" style="width:0.523em;height:auto;vertical-align:-0.031em">。正如我们早已

[![原书图文，第 519 页](../../scans/p0544/b002.png)](../../scans/p0544/b002.png)

此外，可知级数 <img class="inline-scan" src="../notation/p0544/m009.png" alt="原书行内记号" width="74" height="61" style="width:0.945em;height:auto;vertical-align:-0.285em"> 必发散，且 <img class="inline-scan" src="../notation/p0544/m010.png" alt="原书行内记号" width="86" height="63" style="width:1.098em;height:auto;vertical-align:-0.298em"> 亦如此。现在我们可以很容易地找到原级数的一个重排，使其和为任意数 <img class="inline-scan" src="../../scans/p0544/i010.png" alt="原书行内记号" width="38" height="38" style="width:0.485em;height:auto;vertical-align:-0.013em">。假设，具体而言，<img class="inline-scan" src="../../scans/p0544/i011.png" alt="原书行内记号" width="36" height="38" style="width:0.460em;height:auto;vertical-align:-0.013em"> 为正。然后，我们将前 <img class="inline-scan" src="../../scans/p0544/i012.png" alt="原书行内记号" width="63" height="54" style="width:0.804em;height:auto;vertical-align:-0.217em"> 个正项相加，数量恰好足以使……

[![原书图文，第 519 页](../../scans/p0544/b003.png)](../../scans/p0544/b003.png)

级数 <a class="formula-context" data-focus="0.11665,0.26567,0.17586,0.75525" href="../../scans/p0544/b003.png" aria-label="在原书图中定位此式">见原式</a> 的和大于 <img class="inline-scan" src="../notation/p0544/expr-83ad4b1ce7828e.png" alt="原书行内公式" width="58" height="40" style="width:0.740em;height:auto;vertical-align:-0.018em">。由于级数 <a class="formula-context" data-focus="0.60415,0.26567,0.66492,0.75525" href="../../scans/p0544/b003.png" aria-label="在原书图中定位此式">见原式</a> 随着项数 <img class="inline-scan" src="../notation/p0544/expr-f6bb7ea0320a4f.png" alt="原书行内公式" width="64" height="56" style="width:0.817em;height:auto;vertical-align:-0.209em"> 的增加而趋于无穷大，因此总可以通过增加项数，使部分和大于 <img class="inline-scan" src="../../scans/p0544/i013.png" alt="原书行内记号" width="57" height="39" style="width:0.728em;height:auto;vertical-align:0.000em">。此时，总和将与精确值 <img class="inline-scan" src="../notation/p0544/m011.png" alt="原书行内记号" width="41" height="50" style="width:0.523em;height:auto;vertical-align:-0.133em"> 相差 <img class="inline-scan" src="../notation/p0544/m012.png" alt="原书行内记号" width="130" height="70" style="width:1.660em;height:auto;vertical-align:-0.363em">。

[![原书图文，第 519 页](../../scans/p0544/b004.png)](../../scans/p0544/b004.png)

至多。我们现在只需添加少量的负项 <img class="inline-scan" src="../notation/p0544/m013.png" alt="原书行内记号" width="210" height="92" style="width:2.681em;height:auto;vertical-align:-0.324em">，以确保和 <a class="formula-context" data-focus="0.07134,0.57676,0.16268,0.79537" href="../../scans/p0544/b004.png" aria-label="在原书图中定位此式">见原式</a> ! <a class="formula-context" data-focus="0.20893,0.57676,0.23367,0.79537" href="../../scans/p0544/b004.png" aria-label="在原书图中定位此式">见原式</a> 小于 <img class="inline-scan" src="../notation/p0544/expr-29864503794ac1.png" alt="原书行内公式" width="66" height="54" style="width:0.843em;height:auto;vertical-align:-0.158em">；这也是可能的，如下文由级数 <img class="inline-scan" src="../../scans/p0544/i015.png" alt="原书行内记号" width="83" height="61" style="width:1.060em;height:auto;vertical-align:-0.281em"> 的发散性所表明。这个和与 <img class="inline-scan" src="../../scans/p0544/i016.png" alt="原书行内记号" width="38" height="38" style="width:0.485em;height:auto;vertical-align:0.013em"> 的差现在是

[![原书图文，第 519 页](../../scans/p0544/b005.png)](../../scans/p0544/b005.png)

<img class="inline-scan" src="../notation/p0544/m014.png" alt="原书行内记号" width="113" height="68" style="width:1.443em;height:auto;vertical-align:-0.336em"> 至多。我们现在只需添加其他若干正项 <img class="inline-scan" src="../notation/p0544/m015.png" alt="原书行内记号" width="76" height="63" style="width:0.970em;height:auto;vertical-align:-0.272em">，使得部分和再次大于 <img class="inline-scan" src="../../scans/p0544/i017.png" alt="原书行内记号" width="57" height="51" style="width:0.728em;height:auto;vertical-align:-0.179em">，因为正项级数发散。此时部分和与 <img class="inline-scan" src="../../scans/p0544/i018.png" alt="原书行内记号" width="38" height="38" style="width:0.485em;height:auto;vertical-align:0.000em"> 之差为

[![原书图文，第 519 页](../../scans/p0544/b006.png)](../../scans/p0544/b006.png)

<img class="inline-scan" src="../notation/p0544/m016.png" alt="原书行内记号" width="107" height="68" style="width:1.366em;height:auto;vertical-align:-0.350em"> 至多。我们再次仅添加足够的负项 <img class="inline-scan" src="../notation/p0544/m017.png" alt="原书行内记号" width="55" height="11" style="width:0.702em;height:auto;vertical-align:0.212em"> ! <img class="inline-scan" src="../notation/p0544/m018.png" alt="原书行内记号" width="85" height="62" style="width:1.085em;height:auto;vertical-align:-0.299em">，使其紧跟在先前使用过的最后一项之后，从而使总和再次小于 <img class="inline-scan" src="../../scans/p0544/i019.png" alt="原书行内记号" width="57" height="51" style="width:0.728em;height:auto;vertical-align:-0.153em">，并继续以同样的方式进行。由此所得的和的值将围绕数 <img class="inline-scan" src="../../scans/p0544/i020.png" alt="原书行内记号" width="56" height="49" style="width:0.715em;height:auto;vertical-align:-0.153em"> 振荡，而当过程进行到足够远时，振荡将仅发生在任意窄的界限之间；因为，由于项 <img class="inline-scan" src="../notation/p0544/m019.png" alt="原书行内记号" width="75" height="61" style="width:0.957em;height:auto;vertical-align:-0.261em"> 和 <img class="inline-scan" src="../notation/p0544/m020.png" alt="原书行内记号" width="67" height="61" style="width:0.855em;height:auto;vertical-align:-0.273em"> 本身在 <img class="inline-scan" src="../notation/p0544/m022.png" alt="原书行内记号" width="32" height="36" style="width:0.409em;height:auto;vertical-align:0.033em"> 充分大时趋于 <img class="inline-scan" src="../notation/p0544/m021.png" alt="原书行内记号" width="40" height="57" style="width:0.511em;height:auto;vertical-align:-0.005em">，所以振荡发生的区间的长度也将趋于 <img class="inline-scan" src="../../scans/p0544/i023.png" alt="原书行内记号" width="57" height="56" style="width:0.728em;height:auto;vertical-align:0.000em">。因此，定理得证。

[![原书图文，第 519 页](../../scans/p0544/b007.png)](../../scans/p0544/b007.png)

<img class="inline-scan" src="../../scans/p0544/i024.png" alt="原书行内记号" width="20" height="29" style="width:0.279em;height:auto;vertical-align:0.335em"> 关于级数的加法，参见第 <img class="inline-scan" src="../../scans/p0544/i025.png" alt="原书行内记号" width="136" height="57" style="width:1.898em;height:auto;vertical-align:-0.070em"> 节。

<a id="page-545"></a>

## 第 520 页

[原始扫描页](../../scans/p0545.png)

同样，我们也可以重新排列级数，使其发散：我们只需选取足够多的正项，使其相对于负项的数量足够大，以至于相互抵消不再发生。

<img class="inline-scan" src="../../scans/p0545/i001.png" alt="原书行内记号" width="62" height="61" style="width:0.744em;height:auto;vertical-align:-0.048em"> 无穷级数的运算 显然，两个收敛的无穷级数 <img class="inline-scan" src="../notation/p0545/m001.png" alt="原书行内记号" width="359" height="73" style="width:4.183em;height:auto;vertical-align:-0.203em"> ... <img class="inline-scan" src="../notation/p0545/m002.png" alt="原书行内记号" width="151" height="62" style="width:1.759em;height:auto;vertical-align:-0.028em"> 和 <a class="formula-context" data-focus="0.07666,0.00000,0.21883,0.17832" href="../../scans/p0545/b001.png" aria-label="在原书图中定位此式">见原式</a> ... <img class="inline-scan" src="../notation/p0545/expr-4ff32d285502c0.png" alt="原书行内公式" width="161" height="61" style="width:1.876em;height:auto;vertical-align:-0.039em"> 可以逐项相加，即由项 <img class="inline-scan" src="../notation/p0545/expr-d31a6701da187f.png" alt="原书行内公式" width="478" height="81" style="width:5.569em;height:auto;vertical-align:-0.214em"> 构成的级数收敛，且其值为 <img class="inline-scan" src="../notation/p0545/m003.png" alt="原书行内记号" width="365" height="76" style="width:4.252em;height:auto;vertical-align:-0.156em"> 的 <img class="inline-scan" src="../notation/p0545/m004.png" alt="原书行内记号" width="195" height="64" style="width:2.272em;height:auto;vertical-align:-0.005em">。

[![原书图文，第 520 页](../../scans/p0545/b001.png)](../../scans/p0545/b001.png)

同样可以清楚地看到，若将一个收敛无穷级数的每一项都乘以同一个常数，则该级数依然收敛，且其和也乘以该常数。

对于这些运算，收敛是绝对收敛还是条件收敛并不重要。另一方面，进一步的研究表明，采用计算有限和时所使用的方法将两个无穷级数相乘，并不一定能得到一个收敛的级数，其值为

[![原书图文，第 520 页](../../scans/p0545/b002.png)](../../scans/p0545/b002.png)

乘积的，除非至少有一个级数是绝对收敛的 <img class="inline-scan" src="../notation/p0545/m005.png" alt="原书行内记号" width="111" height="81" style="width:1.293em;height:auto;vertical-align:-0.214em"> 附录，[第 555 页](chapter-07.md#page-580)。

### 7.2 绝对收敛与发散的判别法 {#chapter-07-s2}

在第 <img class="inline-scan" src="../../scans/p0545/i003.png" alt="原书行内记号" width="148" height="62" style="width:1.724em;height:auto;vertical-align:-0.023em"> 节中，我们早已遇到过莱布尼茨关于级数条件收敛的有用判别法。在随后的章节中，我们将仅考虑涉及绝对收敛的准则。

<img class="inline-scan" src="../../scans/p0545/i004.png" alt="原书行内记号" width="60" height="42" style="width:0.720em;height:auto;vertical-align:-0.036em"> 比较判别法。优级项：上述关于收敛性的所有讨论，都依赖于将所考察的级数与另一个级数进行比较；这个级数被选取为：其收敛性易于判定。一般比较判别法可表述如下：

[![原书图文，第 520 页](../../scans/p0545/b004.png)](../../scans/p0545/b004.png)

如果数 <img class="inline-scan" src="../notation/p0545/expr-eded3653f176e0.png" alt="原书行内公式" width="333" height="79" style="width:4.078em;height:auto;vertical-align:-0.201em"> 全为正且级数 <a class="formula-context" data-focus="0.77821,0.07744,0.84029,0.23177" href="../../scans/p0545/b004.png" aria-label="在原书图中定位此式">见原式</a> 收敛，并且对于所有值 <img class="inline-scan" src="../notation/p0545/expr-df1a876958dfc2.png" alt="原书行内公式" width="157" height="86" style="width:1.922em;height:auto;vertical-align:-0.274em">，级数 <a class="formula-context" data-focus="0.47837,0.66326,0.57549,0.81759" href="../../scans/p0545/b004.png" aria-label="在原书图中定位此式">见原式</a> 绝对收敛。

<img class="inline-scan" src="../../scans/p0545/i005.png" alt="原书行内记号" width="22" height="31" style="width:0.307em;height:auto;vertical-align:0.307em"> 这个定理实际上不过是重述了如下事实 <img class="inline-scan" src="../notation/p0545/m007.png" alt="原书行内记号" width="93" height="65" style="width:1.298em;height:auto;vertical-align:-0.186em"> 第 <img class="inline-scan" src="../../scans/p0545/i007.png" alt="原书行内记号" width="245" height="72" style="width:3.419em;height:auto;vertical-align:-0.265em"> 章：两个项之和的极限等于它们极限之和。

<a id="page-546"></a>

## 第 521 页

[原始扫描页](../../scans/p0546.png)

由柯西判别法，证明几乎变得平凡。若 <img class="inline-scan" src="../../scans/p0546/i001.png" alt="原书行内记号" width="254" height="72" style="width:2.988em;height:auto;vertical-align:-0.176em">，则我们有

[![原书图文，第 521 页](../../scans/p0546/b001.png)](../../scans/p0546/b001.png)

由于级数 <img class="inline-scan" src="../notation/p0546/m001.png" alt="原书行内记号" width="78" height="81" style="width:0.918em;height:auto;vertical-align:-0.227em"> 收敛，只要 n 和 <img class="inline-scan" src="../notation/p0546/expr-226a68583c1277.png" alt="原书行内公式" width="65" height="44" style="width:0.765em;height:auto;vertical-align:-0.051em"> 充分大，右端项就任意小。由此可知，对于这样的 n 和 <img class="inline-scan" src="../notation/p0546/m002.png" alt="原书行内记号" width="65" height="44" style="width:0.765em;height:auto;vertical-align:-0.052em"> 值，左端项也同样任意小，因此由柯西判别法可知所给级数收敛。该级数是绝对收敛的，因为我们的论证同样适用于绝对值级数 <img class="inline-scan" src="../notation/p0546/m003.png" alt="原书行内记号" width="138" height="81" style="width:1.624em;height:auto;vertical-align:-0.192em"> 的收敛性。关于下述事实的类似证明可留给读者。

[![原书图文，第 521 页](../../scans/p0546/b002.png)](../../scans/p0546/b002.png)

如果级数 <a class="formula-context" data-focus="0.24555,0.44241,0.27834,0.66613" href="../../scans/p0546/b002.png" aria-label="在原书图中定位此式">见原式</a> 发散，那么级数 <a class="formula-context" data-focus="0.66013,0.44241,0.72463,0.66613" href="../../scans/p0546/b002.png" aria-label="在原书图中定位此式">见原式</a> 一定不是 <img class="inline-scan" src="../notation/p0546/expr-87b16d76a86fdc.png" alt="原书行内公式" width="184" height="64" style="width:2.208em;height:auto;vertical-align:-0.017em"> 绝对收敛的。

有时，上述各项均为 <img class="inline-scan" src="../../scans/p0546/i004.png" alt="原书行内记号" width="77" height="79" style="width:0.906em;height:auto;vertical-align:-0.212em"> 的级数被称为主级数，而各项为 <img class="inline-scan" src="../../scans/p0546/i005.png" alt="原书行内记号" width="310" height="58" style="width:3.647em;height:auto;vertical-align:-0.012em"> 的级数被称为从属级数，而各项为 <img class="inline-scan" src="../../scans/p0546/i006.png" alt="原书行内记号" width="95" height="59" style="width:1.118em;height:auto;vertical-align:-0.200em"> 的级数则被称为从属级数。

[![原书图文，第 521 页](../../scans/p0546/b003.png)](../../scans/p0546/b003.png)

<img class="inline-scan" src="../../scans/p0546/i007.png" alt="原书行内记号" width="60" height="60" style="width:0.720em;height:auto;vertical-align:-0.024em"> 通过几何级数进行收敛性判别。在应用该判别法时，最常用作上界的比较级数即为几何级数。我们立即得到如下定理。

[![原书图文，第 521 页](../../scans/p0546/b004.png)](../../scans/p0546/b004.png)

定理。级数 ! <a class="formula-context" data-focus="0.40120,0.55788,0.46104,0.80151" href="../../scans/p0546/b004.png" aria-label="在原书图中定位此式">见原式</a> 绝对收敛，如果从 <img class="inline-scan" src="../notation/p0546/expr-cf04ec301cadf2.png" alt="原书行内公式" width="43" height="44" style="width:0.711em;height:auto;vertical-align:-0.022em"> 的某一项起，<img class="inline-scan" src="../../scans/p0546/i008.png" alt="原书行内记号" width="42" height="42" style="width:0.504em;height:auto;vertical-align:0.000em"> 具有如下形式的关系

[![原书图文，第 521 页](../../scans/p0546/b005.png)](../../scans/p0546/b005.png)

成立，其中 <img class="inline-scan" src="../../scans/p0546/i009.png" alt="原书行内记号" width="191" height="57" style="width:2.292em;height:auto;vertical-align:-0.012em"> 为正数且独立于 <img class="inline-scan" src="../../scans/p0546/i010.png" alt="原书行内记号" width="351" height="85" style="width:4.212em;height:auto;vertical-align:-0.276em"> 任何小于 <img class="inline-scan" src="../../scans/p0546/i011.png" alt="原书行内记号" width="52" height="60" style="width:0.624em;height:auto;vertical-align:-0.024em"> 的固定正数之比和根判别法。此判别法通常表述为以下两种形式之一：

[![原书图文，第 521 页](../../scans/p0546/b006.png)](../../scans/p0546/b006.png)

以下较弱形式的定义：级数 <img class="inline-scan" src="../notation/p0546/m004.png" alt="原书行内记号" width="78" height="61" style="width:0.918em;height:auto;vertical-align:-0.205em"> 绝对收敛，如果从某一项起，存在如下形式的关系

[![原书图文，第 521 页](../../scans/p0546/b007.png)](../../scans/p0546/b007.png)

成立，其中 <img class="inline-scan" src="../../scans/p0546/i012.png" alt="原书行内记号" width="40" height="63" style="width:0.471em;height:auto;vertical-align:-0.247em"> 再次为一个小于 <img class="inline-scan" src="../../scans/p0546/i013.png" alt="原书行内记号" width="24" height="59" style="width:0.282em;height:auto;vertical-align:0.012em"> 的正数且与 <img class="inline-scan" src="../notation/p0546/m005.png" alt="原书行内记号" width="62" height="56" style="width:0.729em;height:auto;vertical-align:-0.169em"> 无关；或者：从某一项起，关系的形式为

[![原书图文，第 521 页](../../scans/p0546/b008.png)](../../scans/p0546/b008.png)

<a id="page-547"></a>

## 第 522 页

[原始扫描页](../../scans/p0547.png)

成立，其中 <img class="inline-scan" src="../../scans/p0547/i001.png" alt="原书行内记号" width="41" height="63" style="width:0.478em;height:auto;vertical-align:-0.268em"> 是一个小于 <img class="inline-scan" src="../../scans/p0547/i002.png" alt="原书行内记号" width="53" height="61" style="width:0.617em;height:auto;vertical-align:-0.023em"> 的正数。特别地，若关系形式为

[![原书图文，第 522 页](../../scans/p0547/b001.png)](../../scans/p0547/b001.png)

或者为真。

这些陈述可按如下方式轻易建立。假设准则 <img class="inline-scan" src="../../scans/p0547/i003.png" alt="原书行内记号" width="156" height="79" style="width:1.817em;height:auto;vertical-align:-0.210em"> 比值判别法，从……起满足

[![原书图文，第 522 页](../../scans/p0547/b002.png)](../../scans/p0547/b002.png)

从下标 no 开始，即当 <img class="inline-scan" src="../notation/p0547/expr-ca05f3ec71e72f.png" alt="原书行内公式" width="255" height="72" style="width:2.971em;height:auto;vertical-align:-0.214em"> 时，为简便起见，我们设 <img class="inline-scan" src="../notation/p0547/m001.png" alt="原书行内记号" width="485" height="96" style="width:5.650em;height:auto;vertical-align:-0.343em"> 并发现

[![原书图文，第 522 页](../../scans/p0547/b003.png)](../../scans/p0547/b003.png)

如此等等；因此

[![原书图文，第 522 页](../../scans/p0547/b004.png)](../../scans/p0547/b004.png)

于是，当 <img class="inline-scan" src="../notation/p0547/expr-2aa22f118ff77f.png" alt="原书行内公式" width="258" height="74" style="width:3.006em;height:auto;vertical-align:-0.237em">，且取 <img class="inline-scan" src="../notation/p0547/expr-f844cf5dfbaa28.png" alt="原书行内公式" width="370" height="89" style="width:4.311em;height:auto;vertical-align:-0.307em"> |b₀| 时，就证明了我们的论断。对于判别法 <img class="inline-scan" src="../../scans/p0547/i006.png" alt="原书行内记号" width="156" height="80" style="width:1.817em;height:auto;vertical-align:-0.210em">，即根值判别法，

[![原书图文，第 522 页](../../scans/p0547/b005.png)](../../scans/p0547/b005.png)

我们立即得到 <img class="inline-scan" src="../notation/p0547/expr-2371590845c9b1.png" alt="原书行内公式" width="333" height="87" style="width:3.880em;height:auto;vertical-align:-0.284em">，我们的陈述随之立即成立。

最后，为了证明判据 <img class="inline-scan" src="../../scans/p0547/i007.png" alt="原书行内记号" width="113" height="81" style="width:1.317em;height:auto;vertical-align:-0.221em">，我们考虑一个任意的

[![原书图文，第 522 页](../../scans/p0547/b006.png)](../../scans/p0547/b006.png)

满足 <img class="inline-scan" src="../notation/p0547/expr-2e8100e95256ce.png" alt="原书行内公式" width="394" height="87" style="width:4.590em;height:auto;vertical-align:-0.273em"> 的 <img class="inline-scan" src="../notation/p0547/expr-7c7a04be0484bd.png" alt="原书行内公式" width="42" height="66" style="width:0.489em;height:auto;vertical-align:-0.249em"> 个数于是，从某个 n_0 开始，即当 <a class="formula-context" data-focus="0.09384,0.27845,0.34264,0.45915" href="../../scans/p0547/b006.png" aria-label="在原书图中定位此式">见原式</a> 分别蕴含 <a class="formula-context" data-focus="0.51243,0.27845,0.53635,0.45915" href="../../scans/p0547/b006.png" aria-label="在原书图中定位此式">见原式</a> <a class="formula-context" data-focus="0.52736,0.27845,0.66205,0.45915" href="../../scans/p0547/b006.png" aria-label="在原书图中定位此式">见原式</a> 和 <a class="formula-context" data-focus="0.74242,0.27845,0.88262,0.45915" href="../../scans/p0547/b006.png" aria-label="在原书图中定位此式">见原式</a> 时，由于从某一项起，<a class="formula-context" data-focus="0.74620,0.55184,0.83543,0.73254" href="../../scans/p0547/b006.png" aria-label="在原书图中定位此式">见原式</a> 或 <img class="inline-scan" src="../notation/p0547/expr-0e93118f2088c9.png" alt="原书行内公式" width="192" height="99" style="width:2.237em;height:auto;vertical-align:-0.192em"> 的值与 <img class="inline-scan" src="../notation/p0547/m002.png" alt="原书行内记号" width="48" height="64" style="width:0.559em;height:auto;vertical-align:-0.005em"> 之差的绝对值小于 <img class="inline-scan" src="../notation/p0547/m003.png" alt="原书行内记号" width="285" height="88" style="width:3.320em;height:auto;vertical-align:-0.261em">。该命题随后基于已证结果得以确立。

[![原书图文，第 522 页](../../scans/p0547/b007.png)](../../scans/p0547/b007.png)

我们要强调，由原始判据 <img class="inline-scan" src="../notation/p0547/m005.png" alt="原书行内记号" width="352" height="85" style="width:4.101em;height:auto;vertical-align:-0.260em"> 导出的四个判据 <img class="inline-scan" src="../notation/p0547/m004.png" alt="原书行内记号" width="423" height="77" style="width:4.928em;height:auto;vertical-align:-0.190em"> 彼此不等价，也不等价于原始判据，即它们不能相互推导。我们将很快通过例子看到，如果一个级数满足其中一个条件，它未必满足其他所有条件。

<a id="page-548"></a>

## 第 523 页

[原始扫描页](../../scans/p0548.png)

为完备起见，可以指出：若从某一项起，级数必然发散。

[![原书图文，第 523 页](../../scans/p0548/b001.png)](../../scans/p0548/b001.png)

对于某个正数 <img class="inline-scan" src="../../scans/p0548/i001.png" alt="原书行内记号" width="55" height="55" style="width:0.672em;height:auto;vertical-align:-0.183em">，或者从某一项开始

[![原书图文，第 523 页](../../scans/p0548/b002.png)](../../scans/p0548/b002.png)

或者，如果 <img class="inline-scan" src="../notation/p0548/m001.png" alt="原书行内记号" width="47" height="64" style="width:0.576em;height:auto;vertical-align:-0.029em"> 大于 <img class="inline-scan" src="../../scans/p0548/i003.png" alt="原书行内记号" width="51" height="60" style="width:0.624em;height:auto;vertical-align:-0.012em">，那么，正如我们立即认识到的那样，在这样的级数中，当 <img class="inline-scan" src="../../scans/p0548/i004.png" alt="原书行内记号" width="39" height="41" style="width:0.478em;height:auto;vertical-align:-0.012em"> 增加时，各项不可能趋于零；因此，该级数必然发散。（在这种情况下，该级数甚至不可能条件收敛。）

我们的判别法提供了级数绝对收敛的充分条件；也就是说，当这些条件满足时，我们可以断定该级数绝对收敛。然而，它们并非必要条件；也就是说，可以构造出绝对收敛但不满足这些条件的级数。

因此，关于……的知识

[![原书图文，第 523 页](../../scans/p0548/b003.png)](../../scans/p0548/b003.png)

这并不蕴含关于级数收敛性的任何信息。这样的级数可能收敛，也可能发散。例如，级数

[![原书图文，第 523 页](../../scans/p0548/b004.png)](../../scans/p0548/b004.png)

对于满足 <a class="formula-context" data-focus="0.14853,0.44678,0.34977,0.57940" href="../../scans/p0548/b004.png" aria-label="在原书图中定位此式">见原式</a> 和 <a class="formula-context" data-focus="0.41603,0.44678,0.62702,0.57940" href="../../scans/p0548/b004.png" aria-label="在原书图中定位此式">见原式</a> 发散的情况，正如我们在 [第 513 页](chapter-07.md#page-538)。 中所见；另一方面，正如我们即将看到的，满足相同关系的级数 <a class="formula-context" data-focus="0.81229,0.65788,0.89960,0.79049" href="../../scans/p0548/b004.png" aria-label="在原书图中定位此式">见原式</a> 是收敛的。

作为我们判别法的应用实例，我们首先考虑级数

[![原书图文，第 523 页](../../scans/p0548/b005.png)](../../scans/p0548/b005.png)

对于这一级数

[![原书图文，第 523 页](../../scans/p0548/b006.png)](../../scans/p0548/b006.png)

若 <img class="inline-scan" src="../notation/p0548/m002.png" alt="原书行内记号" width="221" height="82" style="width:2.706em;height:auto;vertical-align:-0.286em"> 成立，则级数收敛；且该结论亦适用于比值判别法和根判别法，即便在较弱的形式 <img class="inline-scan" src="../../scans/p0548/i005.png" alt="原书行内记号" width="105" height="70" style="width:1.286em;height:auto;vertical-align:-0.171em"> 下也成立。

<a id="page-549"></a>

## 第 524 页

[原始扫描页](../../scans/p0549.png)

另一方面，如果我们考虑级数

[![原书图文，第 524 页](../../scans/p0549/b001.png)](../../scans/p0549/b001.png)

当 <img class="inline-scan" src="../notation/p0549/expr-e80580f72f9e1d.png" alt="原书行内公式" width="414" height="87" style="width:4.823em;height:auto;vertical-align:-0.296em"> 时，我们不再能通过比值判别法证明收敛性；此时 <a class="formula-context" data-focus="0.14331,0.49439,0.41264,0.66606" href="../../scans/p0549/b001.png" aria-label="在原书图中定位此式">见原式</a> 成立。然而，根判别法立即给出 <img class="inline-scan" src="../notation/p0549/m001.png" alt="原书行内记号" width="526" height="98" style="width:6.128em;height:auto;vertical-align:-0.272em">，并表明只要满足 <img class="inline-scan" src="../notation/p0549/m002.png" alt="原书行内记号" width="249" height="82" style="width:2.901em;height:auto;vertical-align:-0.295em">，该级数即收敛，这一点我们本也可直接观察到。

<img class="inline-scan" src="../../scans/p0549/i001.png" alt="原书行内记号" width="55" height="43" style="width:0.660em;height:auto;vertical-align:-0.036em"> 与 <img class="inline-scan" src="../../scans/p0549/i002.png" alt="原书行内记号" width="304" height="80" style="width:3.648em;height:auto;vertical-align:-0.216em"> 的比较

[![原书图文，第 524 页](../../scans/p0549/b002.png)](../../scans/p0549/b002.png)

我们现在转而讨论一种研究收敛性的完全不同的方法。我们将针对级数这一典型、特别简单且重要的情形来说明该方法。

[![原书图文，第 524 页](../../scans/p0549/b003.png)](../../scans/p0549/b003.png)

其中通项为<img class="inline-scan" src="../notation/p0549/m003.png" alt="原书行内记号" width="79" height="61" style="width:0.920em;height:auto;vertical-align:-0.213em">为<img class="inline-scan" src="../notation/p0549/m004.png" alt="原书行内记号" width="226" height="83" style="width:2.633em;height:auto;vertical-align:-0.225em">为一个正数。为了研究该级数的收敛或发散，我们考虑函数 <img class="inline-scan" src="../notation/p0549/m005.png" alt="原书行内记号" width="308" height="84" style="width:3.588em;height:auto;vertical-align:-0.238em"> 的图形，并在 <i>x</i> 轴上标出积分横坐标 <img class="inline-scan" src="../notation/p0549/m007.png" alt="原书行内记号" width="482" height="76" style="width:5.616em;height:auto;vertical-align:-0.156em">……我们首先构造矩形，其

[![原书图文，第 524 页](../../scans/p0549/b004.png)](../../scans/p0549/b004.png)

在 x 轴（n > 1） 上以区间 n − 1 ≤ x ≤ n 为底、以 1/n<sup>α</sup> 为高作矩形，再把它的面积与另一图形的面积比较。后一个图形由 x 轴 上的同一区间、两端的纵线和曲线 y = 1/x<sup>α</sup> 围成（这个

[![原书图文，第 524 页](../../scans/p0549/b005.png)](../../scans/p0549/b005.png)

区域如图 7.2 所示。其次，我们构造图 7.2。级数与积分的比较。

<img class="inline-scan" src="../../scans/p0549/i013.png" alt="原书行内记号" width="22" height="31" style="width:0.303em;height:auto;vertical-align:0.290em"> 与此有关，另请参阅第 <img class="inline-scan" src="../../scans/p0549/i014.png" alt="原书行内记号" width="279" height="72" style="width:3.848em;height:auto;vertical-align:-0.331em"> 章的附录。

<a id="page-550"></a>

## 第 525 页

[原始扫描页](../../scans/p0550.png)

[![原书图文，第 525 页](../../scans/p0550/b001.png)](../../scans/p0550/b001.png)

高为 <img class="inline-scan" src="../notation/p0550/expr-36c38d24bd428c.png" alt="原书行内公式" width="326" height="87" style="width:3.912em;height:auto;vertical-align:-0.269em">、底为区间 <img class="inline-scan" src="../notation/p0550/expr-5ea24add872fcc.png" alt="原书行内公式" width="673" height="77" style="width:8.076em;height:auto;vertical-align:-0.209em"> 的矩形，并同样将其与位于该区间上方、位于曲线下方的区域面积进行比较（该区域在图 <img class="inline-scan" src="../../scans/p0550/i001.png" alt="原书行内记号" width="154" height="84" style="width:1.848em;height:auto;vertical-align:-0.264em"> 中以交叉线填充）。在前一种情形中，曲线下的面积显然大于矩形的面积；在后一种情形中，它小于矩形的面积。换句话说，

[![原书图文，第 525 页](../../scans/p0550/b002.png)](../../scans/p0550/b002.png)

写下这些不等式，其中 <a class="formula-context" data-focus="0.52638,0.73432,0.69161,1.00000" href="../../scans/p0550/b002.png" aria-label="在原书图中定位此式">见原式</a> 对应 n = 1, 2, 3；<img class="inline-scan" src="../notation/p0550/expr-e8d3c6900a0b4a.png" alt="原书行内公式" width="85" height="57" style="width:1.020em;height:auto;vertical-align:-0.185em"> 对应 m；<img class="inline-scan" src="../notation/p0550/m001.png" alt="原书行内记号" width="321" height="77" style="width:3.852em;height:auto;vertical-align:-0.185em"> 对应 n = 2, 3；<img class="inline-scan" src="../notation/p0550/m002.png" alt="原书行内记号" width="85" height="56" style="width:1.020em;height:auto;vertical-align:-0.173em"> 对应 m，并将它们相加，我们得到如下估计：

[![原书图文，第 525 页](../../scans/p0550/b003.png)](../../scans/p0550/b003.png)

第 <img class="inline-scan" src="../notation/p0550/expr-80a45b1227c00a.png" alt="原书行内公式" width="138" height="64" style="width:1.656em;height:auto;vertical-align:-0.004em"> 个部分和 <a class="formula-context" data-focus="0.29734,0.06994,0.46837,0.19086" href="../../scans/p0550/b003.png" aria-label="在原书图中定位此式">见原式</a>现在，随着 <img class="inline-scan" src="../notation/p0550/expr-0716b21d8ecc00.png" alt="原书行内公式" width="65" height="44" style="width:0.780em;height:auto;vertical-align:-0.064em"> 增加，积分 <a class="formula-context" data-focus="0.50112,0.68421,0.61506,0.80513" href="../../scans/p0550/b003.png" aria-label="在原书图中定位此式">见原式</a> 趋于有限极限或趋于无穷大，这取决于 <img class="inline-scan" src="../notation/p0550/expr-7496e74f5683ff.png" alt="原书行内公式" width="202" height="70" style="width:2.424em;height:auto;vertical-align:-0.112em"> 还是 <img class="inline-scan" src="../notation/p0550/expr-9e334ba02b01a4.png" alt="原书行内公式" width="229" height="78" style="width:2.748em;height:auto;vertical-align:-0.208em">。因此，数列 <img class="inline-scan" src="../../scans/p0550/i003.png" alt="原书行内记号" width="83" height="61" style="width:0.996em;height:auto;vertical-align:-0.216em"> 的单调序列是有界的或

[![原书图文，第 525 页](../../scans/p0550/b004.png)](../../scans/p0550/b004.png)

是否超过所有界限，取决于 <img class="inline-scan" src="../notation/p0550/expr-c8cfe8a65ef402.png" alt="原书行内公式" width="201" height="69" style="width:2.412em;height:auto;vertical-align:-0.100em"> 还是 <img class="inline-scan" src="../notation/p0550/expr-449fafa960f719.png" alt="原书行内公式" width="251" height="77" style="width:3.012em;height:auto;vertical-align:-0.172em">，因此我们有如下定理。

定理。倒数幂级数

[![原书图文，第 525 页](../../scans/p0550/b005.png)](../../scans/p0550/b005.png)

当且仅当 <a class="formula-context" data-focus="0.35329,0.50633,0.47371,0.71302" href="../../scans/p0550/b005.png" aria-label="在原书图中定位此式">见原式</a> 时收敛；对于 <img class="inline-scan" src="../notation/p0550/m003.png" alt="原书行内记号" width="201" height="61" style="width:2.412em;height:auto;vertical-align:-0.017em">，调和级数的发散性（我们此前已通过另一种方式证明了它）是直接的推论；同样地，

[![原书图文，第 525 页](../../scans/p0550/b006.png)](../../scans/p0550/b006.png)

收敛，而级数 <a class="formula-context" data-focus="0.36053,0.64371,0.62728,0.73840" href="../../scans/p0550/b006.png" aria-label="在原书图中定位此式">见原式</a> ... 发散。

<img class="inline-scan" src="../notation/p0550/expr-f9af1c48624077.png" alt="原书行内公式" width="138" height="64" style="width:1.656em;height:auto;vertical-align:-0.004em"> 收敛级数''<a class="formula-context" data-focus="0.39393,0.85591,0.41913,0.95060" href="../../scans/p0550/b006.png" aria-label="在原书图中定位此式">见原式</a> 对于<img class="inline-scan" src="../notation/p0550/expr-d975221f531e1b.png" alt="原书行内公式" width="202" height="69" style="width:2.424em;height:auto;vertical-align:-0.100em"> 频繁<img class="inline-scan" src="../notation/p0550/expr-c37da85ace5add.png" alt="原书行内公式" width="65" height="85" style="width:0.780em;height:auto;vertical-align:-0.256em"> 作为收敛性研究中的比较级数。例如，我们立刻看到

<a id="page-551"></a>

## 第 526 页

[原始扫描页](../../scans/p0551.png)

当 α > 1 时，只要各系数的绝对值 |<i>c</i><sub>ν</sub>| 始终小于一个与 ν 无关的固定界，级数 <math><mrow><munderover><mo>∑</mo><mrow><mi>ν</mi><mo>=</mo><mn>1</mn></mrow><mi>∞</mi></munderover><mfrac><msub><mi>c</mi><mi>ν</mi></msub><msup><mi>ν</mi><mi>α</mi></msup></mfrac></mrow></math> 就绝对收敛。

**欧拉常数。** 在估计式（6）中取 α = 1，立即可知，数列 <i>C</i><sub>n</sub> = 1 + 1/2 + 1/3 + ⋯ + 1/<i>n</i> − log <i>n</i> = <i>s</i><sub>n</sub> − log <i>n</i> > log(<i>n</i> + 1) − log <i>n</i> > 0 有下界。再由不等式

<div class="equation-chain"><math><mrow><mfrac><mn>1</mn><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></mfrac><mo>&lt;</mo><msubsup><mo>∫</mo><mi>n</mi><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></msubsup><mfrac><mrow><mi>d</mi><mi>x</mi></mrow><mi>x</mi></mfrac></mrow></math><math><mrow><mo>=</mo><mi>log</mi><mo>(</mo><mi>n</mi><mo>+</mo><mn>1</mn><mo>)</mo><mo>−</mo><mi>log</mi><mi>n</mi></mrow></math><math><mrow><mo>=</mo><mfrac><mn>1</mn><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></mfrac><mo>+</mo><msub><mi>C</mi><mi>n</mi></msub><mo>−</mo><msub><mi>C</mi><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></msub></mrow></math></div>

可知这个数列单调递减，因此必有极限

[![n 趋于无穷时，Cₙ 的极限为欧拉常数 C。](../scans/zh-reviewed/d551-1.png)](../scans/zh-reviewed/d551-1.png)

数 <i>C</i> 的值为 0.5772…，称为**欧拉常数**。对于 π 和 <i>e</i> 等分析学中的其他重要常数，人们已经找到了具有简单构造规律的其他表达式，而对于欧拉常数，还没有找到这样的表达式。<i>C</i> 究竟是有理数还是无理数，至今仍然未知。

### 7.3 函数列 {#chapter-07-s3}

前面曾多次强调，极限过程既能用较简单的数来近似表示已知的数，也能把已知数的集合扩充为一个更广的集合。在分析学中，除了研究由常数组成的数列或无穷级数的极限之外，同样重要的是研究函数列的极限，以及各项都是变量 <i>x</i> 的函数的级数的极限。泰勒级数以及一般的幂级数都是这种级数。用较简单的函数逼近给定的函数需要这样的极限过程；定义新函数并给出它们的解析表示，也往往必须借助函数列的极限概念，即当 <i>n</i> → ∞ 时，<i>f</i>(<i>x</i>) = lim <i>f</i><sub>n</sub>(<i>x</i>)。等价地，我们可以把 <i>f</i>(<i>x</i>) 看作无穷级数 <math><mrow><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><munderover><mo>∑</mo><mrow><mi>r</mi><mo>=</mo><mn>1</mn></mrow><mi>∞</mi></munderover><msub><mi>g</mi><mi>r</mi></msub><mo>(</mo><mi>x</mi><mo>)</mo></mrow></math> 的和，而把 <i>f</i><sub>n</sub>(<i>x</i>) 看作它的部分和。这里，<i>n</i> > 1 时 <i>g</i><sub>n</sub>(<i>x</i>) = <i>f</i><sub>n</sub>(<i>x</i>) − <i>f</i><sub>n−1</sub>(<i>x</i>)，而 <i>g</i>₁(<i>x</i>) = <i>f</i>₁(<i>x</i>)。

下面讨论精确的定义和几何解释。

<a id="page-552"></a>

## 第 527 页

[原始扫描页](../../scans/p0552.png)

#### a. 函数和曲线的极限过程

**定义。** 如果对于区间 <i>a</i> ≤ <i>x</i> ≤ <i>b</i> 内的每一个点 <i>x</i>，数值 <i>f</i><sub>n</sub>(<i>x</i>) 都按通常的意义收敛到 <i>f</i>(<i>x</i>)，就说函数列 <i>f</i>₁(<i>x</i>)、<i>f</i>₂(<i>x</i>)、… 在这个区间上收敛到极限函数 <i>f</i>(<i>x</i>)。这时记作 lim<sub>n→∞</sub> <i>f</i><sub>n</sub>(<i>x</i>) = <i>f</i>(<i>x</i>)。根据柯西判别准则（参见[第 75 页](chapter-01.md#page-100)），不借助极限函数 <i>f</i>(<i>x</i>) 本身，也可以表述函数列的收敛性：函数列收敛到一个极限函数，当且仅当对区间内的每一点 <i>x</i> 和每一正数 ε，只要 <i>n</i> 与 <i>m</i> 取得足够大，也就是说都大于某个数 <i>N</i>，便有 |<i>f</i><sub>n</sub>(<i>x</i>) − <i>f</i><sub>m</sub>(<i>x</i>)| < ε。这个数 <i>N</i> = <i>N</i>(ε, <i>x</i>) 通常依赖于 ε 和 <i>x</i>，并且随着 ε 趋于零而无限增大。

我们已经多次遇到函数列的极限。这里只举两个例子。其一，对于无理数 α，幂 <i>x</i><sup>α</sup> 由下式定义：

[![x 的 α 次幂是 x 的 rₙ 次幂在 n 趋于无穷时的极限。](../scans/zh-reviewed/d552-1.png)](../scans/zh-reviewed/d552-1.png)

其中 <i>r</i>₁、<i>r</i>₂、…、<i>r</i><sub>n</sub>、… 是趋于 α 的有理数列。其二是等式

[![e 的 x 次幂是 (1 + x/n) 的 n 次幂在 n 趋于无穷时的极限。](../scans/zh-reviewed/d552-2.png)](../scans/zh-reviewed/d552-2.png)

其右端的逼近函数 <i>f</i><sub>n</sub>(<i>x</i>) 是 <i>n</i> 次多项式。

函数可以用曲线来表示，这提示我们也可以谈曲线列的极限。例如，我们可以把上述极限函数 <i>x</i><sup>α</sup> 和 <i>e</i><sup>x</sup> 的图像分别看作函数 <i>x</i><sup><i>r</i><sub>n</sub></sup> 和 (1 + <i>x</i>/<i>n</i>)<sup>n</sup> 的图像的极限曲线。

然而，函数的取极限过程与曲线的取极限过程之间有一个微妙的区别。直到十九世纪中叶，人们才清楚地认识到这一点。我们先用一个例子加以说明，在下一节再作系统的讨论。

考察区间 0 ≤ <i>x</i> ≤ 1 上的函数

[![fₙ(x) = xⁿ，n = 1, 2, …。](../scans/zh-reviewed/d552-3.png)](../scans/zh-reviewed/d552-3.png)

这些函数都是连续的，并且极限函数 lim<sub>n→∞</sub> <i>f</i><sub>n</sub>(<i>x</i>) = <i>f</i>(<i>x</i>) 存在。然而这个极限函数并不

<a id="page-553"></a>

## 第 528 页

[原始扫描页](../../scans/p0553.png)

连续。事实上，由于对一切 <i>n</i> 都有 <i>f</i><sub>n</sub>(1) = 1，所以极限值为

[![f(1) = 1。](../scans/zh-reviewed/d553-1.png)](../scans/zh-reviewed/d553-1.png)

另一方面，在 0 ≤ <i>x</i> < 1 时，极限 <i>f</i>(<i>x</i>) = lim<sub>n→∞</sub> <i>f</i><sub>n</sub>(<i>x</i>) = 0，这在第一章[第 65 页](chapter-01.md#page-90)已经见过。因此，<i>f</i>(<i>x</i>) 是不连续函数，它在 <i>x</i> = 1 时取值 1，而在区间内其余各点都取值 0。

[![图 7.3　极限曲线与极限函数；图中标出了 C₁、C₂、C₄、Cₙ 和 C。](../scans/zh-reviewed/d553-2.png)](../scans/zh-reviewed/d553-2.png)

*图 7.3　极限曲线与极限函数*

从几何上看，函数 <i>y</i> = <i>f</i><sub>n</sub>(<i>x</i>) 的图像 <i>C</i><sub>n</sub> 表明了这种不连续性。这些图像都是连续曲线（参见[第 66 页图 1.44](chapter-01.md#page-91)），都通过原点以及 <i>x</i> = 1、<i>y</i> = 1 的点；随着 <i>n</i> 增大，它们越来越贴近 <i>x</i> 轴。这些**曲线**确实有一条极限曲线 <i>C</i>，而且这条曲线完全是连续的。如图 7.3 所示，它由 <i>x</i> 轴上 <i>x</i> = 0 到 <i>x</i> = 1 之间的线段，以及直线 <i>x</i> = 1 上 <i>y</i> = 0 到 <i>y</i> = 1 之间的线段组成。因此，**曲线**收敛到一条带有竖直线段的**连续**极限曲线，而**函数**则收敛到一个**不连续**的极限函数。由此可见，极限函数的不连续性，在极限曲线上表现为出现了一段垂直于 <i>x</i> 轴的线段。这条极限曲线不是极限函数的图像：对于出现这条竖直线段的那个 <i>x</i> 值，曲线上有无穷多个 <i>y</i> 值与之对应，而函数只有一个值。

<a id="page-554"></a>

## 第 529 页

[原始扫描页](../../scans/p0554.png)

因此，函数 <img class="inline-scan" src="../../scans/p0554/i001.png" alt="原书行内记号" width="175" height="87" style="width:2.039em;height:auto;vertical-align:-0.245em"> 的图像序列的极限，不同于这些函数的极限 <img class="inline-scan" src="../../scans/p0554/i002.png" alt="原书行内记号" width="152" height="85" style="width:1.771em;height:auto;vertical-align:-0.268em"> 的图像。

相应地，当然，无穷级数也成立。

### 7.4 一致收敛与非一致收敛 {#chapter-07-s4}

<img class="inline-scan" src="../../scans/p0554/i003.png" alt="原书行内记号" width="59" height="41" style="width:0.715em;height:auto;vertical-align:-0.061em"> 一般性说明与定义 函数收敛概念与数列收敛概念的区别

[![原书图文，第 529 页](../../scans/p0554/b001.png)](../../scans/p0554/b001.png)

曲线的收敛性是一个现象，如图 7.4 所示。为了说明一致收敛。

学生应当清楚地掌握这一点。这涉及所谓的一致收敛问题，即函数序列或函数项级数的非一致收敛性，我们将对此进行较为详细的讨论。

函数 <img class="inline-scan" src="../../scans/p0554/i004.png" alt="原书行内记号" width="152" height="84" style="width:1.771em;height:auto;vertical-align:-0.245em"> 是序列 <img class="inline-scan" src="../notation/p0554/m001.png" alt="原书行内记号" width="392" height="87" style="width:4.567em;height:auto;vertical-align:-0.261em"> 在区间 <img class="inline-scan" src="../notation/p0554/m002.png" alt="原书行内记号" width="375" height="91" style="width:4.369em;height:auto;vertical-align:-0.343em"> 中的极限，按定义仅意味着通常的极限

[![原书图文，第 529 页](../../scans/p0554/b002.png)](../../scans/p0554/b002.png)

关系式 <img class="inline-scan" src="../notation/p0554/m003.png" alt="原书行内记号" width="585" height="87" style="width:6.816em;height:auto;vertical-align:-0.273em"> 在区间中每一点 <img class="inline-scan" src="../notation/p0554/m004.png" alt="原书行内记号" width="42" height="40" style="width:0.489em;height:auto;vertical-align:0.019em"> 均成立。

这种收敛性是序列在点 <img class="inline-scan" src="../../scans/p0554/i007.png" alt="原书行内记号" width="60" height="42" style="width:0.699em;height:auto;vertical-align:-0.023em"> 处的局部性质。然而，要求我们的逼近不仅具有单纯的局部收敛性，而是满足稍多一些的条件是自然的：如果我们指定一个任意的

[![原书图文，第 529 页](../../scans/p0554/b003.png)](../../scans/p0554/b003.png)

精度度量 <img class="inline-scan" src="../notation/p0554/m005.png" alt="原书行内记号" width="53" height="51" style="width:0.617em;height:auto;vertical-align:-0.168em">，则从某个指标 <img class="inline-scan" src="../notation/p0554/m006.png" alt="原书行内记号" width="70" height="61" style="width:0.816em;height:auto;vertical-align:-0.040em"> 起，所有的函 <img class="inline-scan" src="../notation/p0554/expr-a4b3f37f247822.png" alt="原书行内公式" width="363" height="87" style="width:4.229em;height:auto;vertical-align:-0.260em"> 都应位于 <img class="inline-scan" src="../notation/p0554/expr-2a97582369a137.png" alt="原书行内公式" width="1122" height="87" style="width:13.072em;height:auto;vertical-align:-0.260em"> 内，对所有 <img class="inline-scan" src="../notation/p0554/m007.png" alt="原书行内记号" width="62" height="55" style="width:0.722em;height:auto;vertical-align:-0.144em"> 的值均成立，使得它们的图像 <img class="inline-scan" src="../notation/p0554/m008.png" alt="原书行内记号" width="326" height="88" style="width:3.798em;height:auto;vertical-align:-0.260em"> 完全位于图 <img class="inline-scan" src="../notation/p0554/m009.png" alt="原书行内记号" width="122" height="65" style="width:1.421em;height:auto;vertical-align:-0.027em"> 所示的条带中。如果逼近的精度能够使得在区间内处处至少等于一个预先给定的正数 <img class="inline-scan" src="../../scans/p0554/i017.png" alt="原书行内记号" width="51" height="50" style="width:0.594em;height:auto;vertical-align:-0.151em">，那么……

<a id="page-555"></a>

## 第 530 页

[原始扫描页](../../scans/p0555.png)

如果能对所有的 x 同时做到这一点，也就是说，处处选取同一个与 x 无关的数 N(ε)，就称这种逼近是**一致的**。¹ 若当 n → ∞ 时，fₙ(x) 在 a ≤ x ≤ b 上一致收敛于 f(x)，那么，对每个 ε > 0，都有一个相应的数 N = N(ε)，使所有 n > N 和区间内所有的 x 同时满足 |f(x) − fₙ(x)| < ε。十九世纪中叶，赛德尔等人指出函数列的收敛未必像人们想当然地以为的那样是一致的，许多人对此颇感意外。

#### 非一致收敛的例子

考察非一致收敛的实例，有助于理解一致收敛的概念。

**(a)** 第一个例子就是刚才考察过的函数列 fₙ(x) = xⁿ。在区间 0 ≤ x ≤ 1 上，它的极限函数在 0 ≤ x < 1 时取 f(x) = 0，在 x = 1 时取 f(1) = 1。这个函数列在区间的每一点都收敛。也就是说，对任意 ε > 0 和任意固定的 x = ξ，只要 n 足够大，就一定有 |ξⁿ − f(ξ)| < ε。

但这种逼近并不一致。取 ε = ½。无论 n 取得多大，总可以找到一点 x = η ≠ 1，使 |ηⁿ − f(η)| = ηⁿ > ½。事实上，凡 1 > η > (½)<sup>1/n</sup> 的点 x = η 都有这一性质。因此，无法把 n 取得足够大，使 f(x) 与 fₙ(x) 的差的绝对值在**整个区间**上都小于 ½。

参看这些函数的图像（图 7.3），就容易理解这一现象。无论 n 多大，只要 ξ 从左侧充分接近 1，fₙ(ξ) 的值就会非常接近 1，因此无法很好地逼近 f(ξ)，因为后者等于 0。

下面的函数在 x = 1 和 x = −1 的邻域也表现出同样的性质，这一点容易验证。

[![函数列的通项](../scans/zh-edited/p0555-reciprocal.png)](../scans/zh-edited/p0555-reciprocal.png)

其极限函数在 |x| < 1 时取 f(x) = 1，在 |x| = 1 时取 f(x) = ½，在 |x| > 1 时取 f(x) = 0。

**(b)** 在以上两例中，收敛的非一致性都与极限函数的不连续性有关。不过，也很容易构造一个连续函数列，它收敛于连续的极限函数，而收敛仍然不是一致的。我们只考察下页所给的区间。

¹ 可与[第 41 页](chapter-01.md#page-66)一致连续性的类似定义比较：在那里，同一个 δ(ε) 可以取得与 x 无关。

<a id="page-556"></a>

## 第 531 页

[原始扫描页](../../scans/p0556.png)

在区间 0 ≤ x ≤ 1 上，对 n ≥ 2 定义函数如下。

[![函数在三个子区间上的定义，包括各端点](../scans/zh-edited/p0556-piecewise.png)](../scans/zh-edited/p0556-piecewise.png)

开始时可以任意选择 α 的值，但一旦选定，对数列的所有项都要保持这个值不变。在 x 轴上的区间 0 ≤ x ≤ 2/n，函数图像是两条线段构成的屋顶形折线；从 x = 2/n 起，它与 x 轴重合（图 7.5）。

[![图 7.5，函数图像的顶点高为 n 的 α−1 次幂，底边从 0 至 2/n](../scans/zh-edited/p0556-figure-7-5.png)](../scans/zh-edited/p0556-figure-7-5.png)

**图 7.5**　非一致收敛示意图。

图像最高点的高度是 n<sup>α−1</sup>。若 α < 1，随着 n 增大，高度趋于零，图像便趋于 x 轴，函数 fₙ(x) 一致收敛于极限函数 f(x) = 0。

若 α = 1，对每个 n，顶点的高度都是 1。若 α > 1，顶点的高度随 n 增大而无限增大。

不过，无论怎样选取 α，数列 f₁(x), f₂(x), … 始终逐点趋于极限函数 f(x) = 0。事实上，若 x > 0，当 n 足够大时便有 2/n < x，于是 x 落在图像的屋顶形部分以外，fₙ(x) = 0。当 x = 0 时，所有函数值 fₙ(x) 也都等于 0。因此两种情形下都有 fₙ(x) → 0（n → ∞）。

然而，若 α ≥ 1，收敛一定不是一致的。显然，不可能把 n 取得足够大，使 |f(x) − fₙ(x)| = fₙ(x) 在区间内**处处**小于 ½。

<a id="page-557"></a>

## 第 532 页

[原始扫描页](../../scans/p0557.png)

<img class="inline-scan" src="../../scans/p0557/i001.png" alt="原书行内记号" width="83" height="71" style="width:1.083em;height:auto;vertical-align:-0.209em"> 该函数序列表现出完全相同的行为

[![原书图文，第 532 页](../../scans/p0557/b001.png)](../../scans/p0557/b001.png)

其中，与前一种情况不同，序列中的每一个函数都由单一的解析表达式表示。此处同样有方程

[![原书图文，第 532 页](../../scans/p0557/b002.png)](../../scans/p0557/b002.png)

<img class="inline-scan" src="../notation/p0557/m001.png" alt="原书行内记号" width="448" height="83" style="width:5.843em;height:auto;vertical-align:-0.330em"> 对每一个正的 <img class="inline-scan" src="../notation/p0557/m002.png" alt="原书行内记号" width="58" height="54" style="width:0.757em;height:auto;vertical-align:-0.187em"> 值均成立，因为随着 <img class="inline-scan" src="../notation/p0557/m003.png" alt="原书行内记号" width="39" height="40" style="width:0.509em;height:auto;vertical-align:-0.030em"> 的增加，图 <img class="inline-scan" src="../notation/p0557/m004.png" alt="原书行内记号" width="91" height="55" style="width:1.241em;height:auto;vertical-align:-0.101em"> 中的序列 <img class="inline-scan" src="../notation/p0557/m005.png" alt="原书行内记号" width="473" height="77" style="width:6.450em;height:auto;vertical-align:-0.333em"> 的函数 <img class="inline-scan" src="../notation/p0557/m006.png" alt="原书行内记号" width="138" height="56" style="width:1.800em;height:auto;vertical-align:-0.043em"> 趋于零的速度比任何 <img class="inline-scan" src="../../scans/p0557/i003.png" alt="原书行内记号" width="231" height="74" style="width:3.013em;height:auto;vertical-align:-0.170em"> 次幂都快。第 <img class="inline-scan" src="../notation/p0557/m007.png" alt="原书行内记号" width="436" height="81" style="width:5.687em;height:auto;vertical-align:-0.318em"> 节。对于 <img class="inline-scan" src="../notation/p0557/m008.png" alt="原书行内记号" width="213" height="69" style="width:2.778em;height:auto;vertical-align:-0.175em">，我们有 <img class="inline-scan" src="../notation/p0557/m009.png" alt="原书行内记号" width="570" height="83" style="width:7.435em;height:auto;vertical-align:-0.305em">，因此

[![原书图文，第 532 页](../../scans/p0557/b003.png)](../../scans/p0557/b003.png)

对于区间 <img class="inline-scan" src="../notation/p0557/m011.png" alt="原书行内记号" width="369" height="67" style="width:4.813em;height:auto;vertical-align:-0.175em"> 内 <img class="inline-scan" src="../notation/p0557/m010.png" alt="原书行内记号" width="42" height="37" style="width:0.548em;height:auto;vertical-align:0.008em"> 的每一个值，其中 <img class="inline-scan" src="../notation/p0557/m012.png" alt="原书行内记号" width="40" height="40" style="width:0.522em;height:auto;vertical-align:-0.018em"> 为任意正数。但此处收敛至极限函数并非一致。

对于点 <img class="inline-scan" src="../notation/p0557/m013.png" alt="原书行内记号" width="256" height="74" style="width:3.339em;height:auto;vertical-align:-0.227em">（此处 <img class="inline-scan" src="../notation/p0557/m014.png" alt="原书行内记号" width="163" height="82" style="width:2.126em;height:auto;vertical-align:-0.331em"> 取得最大值），我们有

[![原书图文，第 532 页](../../scans/p0557/b004.png)](../../scans/p0557/b004.png)

因此我们认识到，如果 <img class="inline-scan" src="../notation/p0557/m015.png" alt="原书行内记号" width="209" height="68" style="width:2.726em;height:auto;vertical-align:-0.200em"> 收敛是非均匀的，那么对于每一条曲线 <img class="inline-scan" src="../../scans/p0557/i004.png" alt="原书行内记号" width="320" height="80" style="width:4.174em;height:auto;vertical-align:-0.300em">，无论 <img class="inline-scan" src="../../scans/p0557/i005.png" alt="原书行内记号" width="38" height="37" style="width:0.496em;height:auto;vertical-align:0.000em"> 选得多么大，该曲线都将包含点（即随 <img class="inline-scan" src="../notation/p0557/expr-90d7564a041092.png" alt="原书行内公式" width="63" height="70" style="width:0.822em;height:auto;vertical-align:-0.175em"> 变化的点 <img class="inline-scan" src="../notation/p0557/expr-8d73b9b5bac539.png" alt="原书行内公式" width="273" height="75" style="width:3.561em;height:auto;vertical-align:-0.227em">），在该点处 <a class="formula-context" data-focus="0.79355,0.00000,0.97590,0.28524" href="../../scans/p0557/b005.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书图文，第 532 页](../../scans/p0557/b005.png)](../../scans/p0557/b005.png)

<img class="inline-scan" src="../notation/p0557/m018.png" alt="原书行内记号" width="97" height="72" style="width:1.265em;height:auto;vertical-align:-0.187em"> 一致收敛与非一致收敛的概念，当然可以推广到无穷级数。我们说，一个级数

[![原书图文，第 532 页](../../scans/p0557/b006.png)](../../scans/p0557/b006.png)

<a id="page-558"></a>

## 第 533 页

[原始扫描页](../../scans/p0558.png)

是否一致收敛，还是不一致收敛，取决于其部分和 <img class="inline-scan" src="../notation/p0558/m001.png" alt="原书行内记号" width="129" height="59" style="width:1.683em;height:auto;vertical-align:-0.004em"> 的行为 <img class="inline-scan" src="../../scans/p0558/i002.png" alt="原书行内记号" width="180" height="81" style="width:2.348em;height:auto;vertical-align:-0.352em">。一个非一致收敛级数的简单例子是

[![原书图文，第 533 页](../../scans/p0558/b001.png)](../../scans/p0558/b001.png)

对于 <img class="inline-scan" src="../notation/p0558/expr-6b4c98f9d8ac22.png" alt="原书行内公式" width="196" height="57" style="width:2.557em;height:auto;vertical-align:-0.082em">，每一个部分 <a class="formula-context" data-focus="0.31888,0.10604,0.54437,0.14782" href="../../scans/p0558/b001.png" aria-label="在原书图中定位此式">见原式</a> ... <a class="formula-context" data-focus="0.60642,0.10604,0.81653,0.14782" href="../../scans/p0558/b001.png" aria-label="在原书图中定位此式">见原式</a> 的值均为 <img class="inline-scan" src="../notation/p0558/m002.png" alt="原书行内记号" width="68" height="70" style="width:0.887em;height:auto;vertical-align:-0.214em">，因此 <img class="inline-scan" src="../notation/p0558/m003.png" alt="原书行内记号" width="317" height="81" style="width:4.135em;height:auto;vertical-align:-0.318em">。对于 <img class="inline-scan" src="../notation/p0558/m004.png" alt="原书行内记号" width="196" height="61" style="width:2.557em;height:auto;vertical-align:-0.071em">，该级数仅仅是一个几何级数。图 7.7。收敛于具有可去跳跃间断点的函数。

利用正比式 <img class="inline-scan" src="../../scans/p0558/i003.png" alt="原书行内记号" width="502" height="75" style="width:6.548em;height:auto;vertical-align:-0.222em">，我们可以因此用基本法则对其求和，从而对每一个 <img class="inline-scan" src="../notation/p0558/m005.png" alt="原书行内记号" width="320" height="62" style="width:4.174em;height:auto;vertical-align:-0.069em"> 得到和。

[![原书图文，第 533 页](../../scans/p0558/b002.png)](../../scans/p0558/b002.png)

因此，极限函数 <img class="inline-scan" src="../../scans/p0558/i005.png" alt="原书行内记号" width="139" height="79" style="width:1.813em;height:auto;vertical-align:-0.300em"> 在除 <img class="inline-scan" src="../../scans/p0558/i006.png" alt="原书行内记号" width="193" height="55" style="width:2.517em;height:auto;vertical-align:0.000em"> 外的每处均由下式给出：

[![原书图文，第 533 页](../../scans/p0558/b003.png)](../../scans/p0558/b003.png)

表达式 <img class="inline-scan" src="../notation/p0558/expr-6a2ee5d969cc02.png" alt="原书行内公式" width="495" height="85" style="width:6.457em;height:auto;vertical-align:-0.330em">，而 <img class="inline-scan" src="../notation/p0558/expr-c1aed77bc21c85.png" alt="原书行内公式" width="322" height="81" style="width:4.200em;height:auto;vertical-align:-0.330em">，因此它在原点处有一个可去间断点。

同样地，在每一个包含的区间内，我们都有非一致收敛。

[![原书图文，第 533 页](../../scans/p0558/b004.png)](../../scans/p0558/b004.png)

原点。对于差值 <img class="inline-scan" src="../notation/p0558/m006.png" alt="原书行内记号" width="666" height="81" style="width:8.687em;height:auto;vertical-align:-0.305em">，在 <img class="inline-scan" src="../notation/p0558/m008.png" alt="原书行内记号" width="213" height="70" style="width:2.778em;height:auto;vertical-align:-0.175em"> 处恒等于 <img class="inline-scan" src="../notation/p0558/m007.png" alt="原书行内记号" width="45" height="56" style="width:0.587em;height:auto;vertical-align:-0.005em">，而在 <img class="inline-scan" src="../../scans/p0558/i007.png" alt="原书行内记号" width="56" height="51" style="width:0.730em;height:auto;vertical-align:-0.170em"> 的其他取值处则由表达式 <img class="inline-scan" src="../notation/p0558/expr-4532afcd237a88.png" alt="原书行内公式" width="696" height="77" style="width:9.078em;height:auto;vertical-align:-0.214em"> 给出，读者可自行验证。如果要求该表达式小于，比如说 <img class="inline-scan" src="../../scans/p0558/i009.png" alt="原书行内记号" width="54" height="78" style="width:0.704em;height:auto;vertical-align:-0.222em">，那么对于每一个固定的 <img class="inline-scan" src="../../scans/p0558/i010.png" alt="原书行内记号" width="38" height="36" style="width:0.496em;height:auto;vertical-align:0.052em"> 值，这可以通过选择足够大的 <img class="inline-scan" src="../notation/p0558/m009.png" alt="原书行内记号" width="38" height="40" style="width:0.496em;height:auto;vertical-align:-0.031em"> 来实现。但我们找不到足够大的 <img class="inline-scan" src="../../scans/p0558/i012.png" alt="原书行内记号" width="45" height="37" style="width:0.587em;height:auto;vertical-align:0.000em"> 值，使得 <img class="inline-scan" src="../../scans/p0558/i013.png" alt="原书行内记号" width="149" height="70" style="width:1.943em;height:auto;vertical-align:-0.183em"> 处处小于 <img class="inline-scan" src="../../scans/p0558/i014.png" alt="原书行内记号" width="62" height="76" style="width:0.809em;height:auto;vertical-align:-0.209em">；因为无论选取 <img class="inline-scan" src="../../scans/p0558/i015.png" alt="原书行内记号" width="53" height="50" style="width:0.691em;height:auto;vertical-align:-0.143em"> 的何值（无论多么大），只要取 <img class="inline-scan" src="../notation/p0558/m010.png" alt="原书行内记号" width="46" height="36" style="width:0.600em;height:auto;vertical-align:0.047em"> 足够接近 <img class="inline-scan" src="../../scans/p0558/i019.png" alt="原书行内记号" width="55" height="55" style="width:0.717em;height:auto;vertical-align:0.000em">，就能使 <img class="inline-scan" src="../../scans/p0558/i016.png" alt="原书行内记号" width="148" height="70" style="width:1.930em;height:auto;vertical-align:-0.183em"> 大于 <img class="inline-scan" src="../../scans/p0558/i017.png" alt="原书行内记号" width="28" height="78" style="width:0.365em;height:auto;vertical-align:-0.209em">。因此，在 <img class="inline-scan" src="../../scans/p0558/i020.png" alt="原书行内记号" width="32" height="78" style="width:0.417em;height:auto;vertical-align:-0.196em"> 精度内的均匀逼近是不可能的。

[![原书图文，第 533 页](../../scans/p0558/b005.png)](../../scans/p0558/b005.png)

如果考虑 <img class="inline-scan" src="../notation/p0558/m011.png" alt="原书行内记号" width="475" height="82" style="width:6.196em;height:auto;vertical-align:-0.318em"> 曲线 <img class="inline-scan" src="../notation/p0558/m012.png" alt="原书行内记号" width="101" height="70" style="width:1.317em;height:auto;vertical-align:-0.162em"> 图，事情就清楚了。

<img class="inline-scan" src="../notation/p0558/m013.png" alt="原书行内记号" width="141" height="68" style="width:1.839em;height:auto;vertical-align:-0.187em"> 这些曲线，除在 <img class="inline-scan" src="../notation/p0558/m014.png" alt="原书行内记号" width="213" height="68" style="width:2.778em;height:auto;vertical-align:-0.200em"> 附近外，都越来越接近抛物线。

<a id="page-559"></a>

## 第 534 页

[原始扫描页](../../scans/p0559.png)

[![原书图文，第 534 页](../../scans/p0559/b001.png)](../../scans/p0559/b001.png)

<img class="inline-scan" src="../notation/p0559/m001.png" alt="原书行内记号" width="382" height="76" style="width:4.584em;height:auto;vertical-align:-0.196em"> 随 <img class="inline-scan" src="../notation/p0559/m002.png" alt="原书行内记号" width="40" height="40" style="width:0.480em;height:auto;vertical-align:-0.040em"> 增大；然而，在 <img class="inline-scan" src="../notation/p0559/m003.png" alt="原书行内记号" width="213" height="69" style="width:2.556em;height:auto;vertical-align:-0.172em"> 附近，曲线向原点发出越来越窄的分支，且随着 <img class="inline-scan" src="../../scans/p0559/i001.png" alt="原书行内记号" width="37" height="38" style="width:0.444em;height:auto;vertical-align:0.000em"> 增大，该分支越来越紧密地趋近于某一条直线，即 <i>y</i> 轴的一部分，因此对于极限曲线，我们得到抛物线加上一条垂直向下延伸至原点的线性分支。

作为非一致收敛的又一例，我们提及级数

[![原书图文，第 534 页](../../scans/p0559/b002.png)](../../scans/p0559/b002.png)

∑<sub>ν=0</sub><sup>∞</sup> g<sub>ν</sub>(x)，其中当 ν ≥ 1 时，g<sub>ν</sub>(x) = x<sup>ν</sup> − x<sup>ν−1</sup>，并取 g₀(x) = 1，定义区间为 0 ≤ x ≤ 1。这一级数的部分和是函数 x<sup>ν</sup>，我们已在第 530 页的例 (a) 中考察过。

**b. 一致收敛的一个判别法**　前面的讨论表明，一致收敛是数列或级数的一种特殊性质，并非所有数列和级数都具有这种性质。现在针对无穷级数重述一致收敛的定义。级数

[![原书图文，第 534 页](../../scans/p0559/b003.png)](../../scans/p0559/b003.png)

一致收敛于区间 <img class="inline-scan" src="../../scans/p0559/i005.png" alt="原书行内记号" width="456" height="85" style="width:5.472em;height:auto;vertical-align:-0.276em"> 上的函数 <img class="inline-scan" src="../../scans/p0559/i006.png" alt="原书行内记号" width="209" height="87" style="width:2.508em;height:auto;vertical-align:-0.288em"> 可以用一个固定项与足够多的项之和来近似，其近似误差在 <img class="inline-scan" src="../notation/p0559/m011.png" alt="原书行内记号" width="33" height="38" style="width:0.396em;height:auto;vertical-align:-0.017em"> 以内（其中 <img class="inline-scan" src="../notation/p0559/m012.png" alt="原书行内记号" width="33" height="37" style="width:0.396em;height:auto;vertical-align:-0.005em"> 为任意小的正数）。

[![原书图文，第 534 页](../../scans/p0559/b004.png)](../../scans/p0559/b004.png)

大量项 <a class="formula-context" data-focus="0.33439,0.00000,0.43976,0.97841" href="../../scans/p0559/b004.png" aria-label="在原书图中定位此式">见原式</a> ... <img class="inline-scan" src="../notation/p0559/expr-ef8be2921fbc54.png" alt="原书行内公式" width="601" height="87" style="width:7.212em;height:auto;vertical-align:-0.292em"> 与 <img class="inline-scan" src="../notation/p0559/expr-bd9de7b1465e0d.png" alt="原书行内公式" width="43" height="41" style="width:0.516em;height:auto;vertical-align:-0.004em"> 无关，在区间内。

我们再次有一个用于一致收敛性的判别法（柯西判别法），该判别法无需知道极限函数 <img class="inline-scan" src="../../scans/p0559/i008.png" alt="原书行内记号" width="179" height="86" style="width:2.148em;height:auto;vertical-align:-0.276em">；级数一致收敛（等价地，函数序列 <img class="inline-scan" src="../../scans/p0559/i009.png" alt="原书行内记号" width="174" height="85" style="width:2.088em;height:auto;vertical-align:-0.264em">

[![原书图文，第 534 页](../../scans/p0559/b005.png)](../../scans/p0559/b005.png)

一致收敛）的充要条件是：任给正数 <img class="inline-scan" src="../../scans/p0559/i010.png" alt="原书行内记号" width="32" height="35" style="width:0.384em;height:auto;vertical-align:0.000em">，只要 n 和 <img class="inline-scan" src="../notation/p0559/m014.png" alt="原书行内记号" width="63" height="42" style="width:0.756em;height:auto;vertical-align:-0.029em"> 大于某个与 <img class="inline-scan" src="../notation/p0559/m016.png" alt="原书行内记号" width="61" height="43" style="width:0.732em;height:auto;vertical-align:-0.053em"> 无关的数 <img class="inline-scan" src="../notation/p0559/m015.png" alt="原书行内记号" width="70" height="61" style="width:0.840em;height:auto;vertical-align:-0.053em">，差的绝对值 <img class="inline-scan" src="../notation/p0559/m013.png" alt="原书行内记号" width="506" height="88" style="width:6.072em;height:auto;vertical-align:-0.304em"> 在整个区间内就都小于这个正数。的确，假如一致收敛，只要取 n 和 m 充分大，就能使 <img class="inline-scan" src="../notation/p0559/m017.png" alt="原书行内记号" width="470" height="87" style="width:5.640em;height:auto;vertical-align:-0.305em">和 <img class="inline-scan" src="../notation/p0559/m018.png" alt="原书行内记号" width="486" height="89" style="width:5.832em;height:auto;vertical-align:-0.293em"> 都小于 <img class="inline-scan" src="../notation/p0559/m019.png" alt="原书行内记号" width="100" height="84" style="width:1.200em;height:auto;vertical-align:-0.233em">。这里对 n 和 <img class="inline-scan" src="../notation/p0559/m020.png" alt="原书行内记号" width="65" height="43" style="width:0.780em;height:auto;vertical-align:-0.029em"> 的要求只是它们大于某个与 <img class="inline-scan" src="../notation/p0559/expr-99c916b8a264d6.png" alt="原书行内公式" width="61" height="55" style="width:0.732em;height:auto;vertical-align:-0.161em"> 无关的 N，因而 |fₙ(x) − fₘ(x)| &lt; ε。反之，如果只要 <img class="inline-scan" src="../notation/p0559/expr-59514abb9076db.png" alt="原书行内公式" width="42" height="42" style="width:0.504em;height:auto;vertical-align:-0.029em"> 和 <img class="inline-scan" src="../notation/p0559/expr-1fa7b53e99a5c6.png" alt="原书行内公式" width="63" height="42" style="width:0.756em;height:auto;vertical-align:-0.005em"> 均大于 <img class="inline-scan" src="../notation/p0559/expr-1cc6cc0ec55c1d.png" alt="原书行内公式" width="83" height="73" style="width:0.996em;height:auto;vertical-align:-0.173em">，对所有 <img class="inline-scan" src="../notation/p0559/expr-689aa771cf6021.png" alt="原书行内公式" width="41" height="40" style="width:0.492em;height:auto;vertical-align:0.019em"> 都有 |fₙ(x) − fₘ(x)| &lt; ε，那么固定任一 <img class="inline-scan" src="../notation/p0559/expr-1de6b6c9110886.png" alt="原书行内公式" width="241" height="68" style="width:2.892em;height:auto;vertical-align:-0.113em">，让 <img class="inline-scan" src="../notation/p0559/m021.png" alt="原书行内记号" width="64" height="43" style="width:0.768em;height:auto;vertical-align:-0.029em"> 无限增大，就得到关系式

[![原书图文，第 534 页](../../scans/p0559/b006.png)](../../scans/p0559/b006.png)

对于每一个 <img class="inline-scan" src="../../scans/p0559/i021.png" alt="原书行内记号" width="60" height="61" style="width:0.720em;height:auto;vertical-align:-0.144em"> 的值，使得收敛是均匀的。

正如我们将看到的，正是这一一致收敛的条件，使得无穷级数及其他函数极限过程成为分析中方便而有用的工具。幸运的是，在极限过程中

<a id="page-560"></a>

## 第 535 页

[原始扫描页](../../scans/p0560.png)

在分析及其应用中通常遇到的过程中，非一致收敛仅发生在孤立的例外点上，就目前的阶段而言，这几乎不会给我们造成困扰。

通常，级数的均匀收敛性是通过下述准则建立的（将级数与常数项级数比较）：

[![原书图文，第 535 页](../../scans/p0560/b001.png)](../../scans/p0560/b001.png)

如果级数 <img class="inline-scan" src="../notation/p0560/m003.png" alt="原书行内记号" width="168" height="86" style="width:1.957em;height:auto;vertical-align:-0.261em"> 的各项满足条件 <img class="inline-scan" src="../notation/p0560/m004.png" alt="原书行内记号" width="424" height="87" style="width:4.940em;height:auto;vertical-align:-0.273em">，其中数字 <img class="inline-scan" src="../../scans/p0560/i005.png" alt="原书行内记号" width="24" height="28" style="width:0.280em;height:auto;vertical-align:-0.221em"> 是正数且构成 <img class="inline-scan" src="../notation/p0560/m005.png" alt="原书行内记号" width="44" height="57" style="width:0.513em;height:auto;vertical-align:-0.039em"> 收敛的

[![原书图文，第 535 页](../../scans/p0560/b002.png)](../../scans/p0560/b002.png)

级数 <img class="inline-scan" src="../notation/p0560/m006.png" alt="原书行内记号" width="94" height="60" style="width:1.095em;height:auto;vertical-align:-0.213em"> 收敛时，级数 <img class="inline-scan" src="../notation/p0560/m007.png" alt="原书行内记号" width="173" height="87" style="width:2.016em;height:auto;vertical-align:-0.283em"> 一致收敛（且绝对收敛）。

因为此时我们有

[![原书图文，第 535 页](../../scans/p0560/b003.png)](../../scans/p0560/b003.png)

并且由于柯西判别法，只要选取足够大的 n 和 <img class="inline-scan" src="../notation/p0560/expr-ec22c2db0fd5dd.png" alt="原书行内公式" width="231" height="65" style="width:2.745em;height:auto;vertical-align:-0.100em">，和 <img class="inline-scan" src="../notation/p0560/m008.png" alt="原书行内记号" width="69" height="65" style="width:0.820em;height:auto;vertical-align:-0.278em"> 就可以任意小，这恰好表达了一致收敛的充要条件。

[![原书图文，第 535 页](../../scans/p0560/b004.png)](../../scans/p0560/b004.png)

一个例子是几何级数<a class="formula-context" data-focus="0.74232,0.00000,0.92489,0.98938" href="../../scans/p0560/b004.png" aria-label="在原书图中定位此式">见原式</a>其中<img class="inline-scan" src="../notation/p0560/m009.png" alt="原书行内记号" width="42" height="37" style="width:0.499em;height:auto;vertical-align:0.019em">限制在区间<img class="inline-scan" src="../../scans/p0560/i008.png" alt="原书行内记号" width="305" height="79" style="width:3.624em;height:auto;vertical-align:-0.285em">为任意小于的<img class="inline-scan" src="../notation/p0560/m010.png" alt="原书行内记号" width="51" height="57" style="width:0.606em;height:auto;vertical-align:-0.016em">此时，级数的各项在数值上均小于或等于收敛的几何级数 <img class="inline-scan" src="../../scans/p0560/i010.png" alt="原书行内记号" width="128" height="79" style="width:1.521em;height:auto;vertical-align:-0.285em"> 的各项。另一个例子是“三角级数”。

[![原书图文，第 535 页](../../scans/p0560/b005.png)](../../scans/p0560/b005.png)

只要 <img class="inline-scan" src="../notation/p0560/m011.png" alt="原书行内记号" width="275" height="72" style="width:3.267em;height:auto;vertical-align:-0.183em"> 成立，其中 <img class="inline-scan" src="../notation/p0560/m012.png" alt="原书行内记号" width="36" height="41" style="width:0.428em;height:auto;vertical-align:-0.041em"> 是一个与 <img class="inline-scan" src="../notation/p0560/m013.png" alt="原书行内记号" width="57" height="41" style="width:0.677em;height:auto;vertical-align:-0.041em"> 无关的正常数，那么我们就有

[![原书图文，第 535 页](../../scans/p0560/b006.png)](../../scans/p0560/b006.png)

因此，三角级数的一致收敛与绝对收敛

[![原书图文，第 535 页](../../scans/p0560/b007.png)](../../scans/p0560/b007.png)

由级数的收敛性可得 <img class="inline-scan" src="../notation/p0560/expr-dac40eaa4561df.png" alt="原书行内公式" width="103" height="150" style="width:1.224em;height:auto;vertical-align:-0.598em"> <img class="inline-scan" src="../../scans/p0560/i013.png" alt="原书行内记号" width="54" height="41" style="width:0.635em;height:auto;vertical-align:0.000em">。和的连续性 <img class="inline-scan" src="../notation/p0560/m014.png" alt="原书行内记号" width="150" height="78" style="width:1.765em;height:auto;vertical-align:-0.217em"> 一致收敛的连续函数项级数。一致收敛的意义在于，一致收敛的级数在许多方面表现得与有限个函数的和完全一样。因此，例如，一个

<a id="page-561"></a>

## 第 536 页

[原始扫描页](../../scans/p0561.png)

有限个连续函数的和本身仍是连续的，相应地，我们有如下定理。

[![原书图文，第 536 页](../../scans/p0561/b001.png)](../../scans/p0561/b001.png)

定理。若各项均为连续函数的级数在一个区间上一致收敛，它的和也是一个连续函数。

证明。证明相当简单。我们将级数细分

[![原书图文，第 536 页](../../scans/p0561/b002.png)](../../scans/p0561/b002.png)

进入第 <img class="inline-scan" src="../notation/p0561/m006.png" alt="原书行内记号" width="118" height="65" style="width:1.375em;height:auto;vertical-align:-0.050em"> 项的部分和 <img class="inline-scan" src="../notation/p0561/m007.png" alt="原书行内记号" width="177" height="87" style="width:2.062em;height:auto;vertical-align:-0.283em"> 加上余项 <img class="inline-scan" src="../notation/p0561/m008.png" alt="原书行内记号" width="210" height="83" style="width:2.447em;height:auto;vertical-align:-0.237em">。通常地，<a class="formula-context" data-focus="0.00653,0.71069,0.22702,0.99921" href="../../scans/p0561/b002.png" aria-label="在原书图中定位此式">见原式</a>……<img class="inline-scan" src="../notation/p0561/expr-bb1d1cbd9168a3.png" alt="原书行内公式" width="289" height="87" style="width:3.367em;height:auto;vertical-align:-0.283em">。如果现在给定任意正数 <img class="inline-scan" src="../notation/p0561/expr-bfb28ab4aee7b5.png" alt="原书行内公式" width="34" height="38" style="width:0.396em;height:auto;vertical-align:-0.015em">，那么我们可以利用一致收敛性选取一个足够大的数 <img class="inline-scan" src="../notation/p0561/m009.png" alt="原书行内记号" width="42" height="43" style="width:0.489em;height:auto;vertical-align:-0.040em">，使得在整个区间上余项小于 <img class="inline-scan" src="../../scans/p0561/i003.png" alt="原书行内记号" width="101" height="82" style="width:1.177em;height:auto;vertical-align:-0.221em">，因此

[![原书图文，第 536 页](../../scans/p0561/b003.png)](../../scans/p0561/b003.png)

对于区间内的每一对数 <img class="inline-scan" src="../notation/p0561/m010.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.007em"> 和 <img class="inline-scan" src="../notation/p0561/m011.png" alt="原书行内记号" width="209" height="72" style="width:2.435em;height:auto;vertical-align:-0.121em">。部分和 <img class="inline-scan" src="../../scans/p0561/i005.png" alt="原书行内记号" width="177" height="85" style="width:2.062em;height:auto;vertical-align:-0.280em"> 由有限个连续函数的和构成，因此是连续的；因此，对于区间内的每一点 <img class="inline-scan" src="../../scans/p0561/i006.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em">，我们可以选择一个足够小的正数 <img class="inline-scan" src="../../scans/p0561/i007.png" alt="原书行内记号" width="37" height="62" style="width:0.431em;height:auto;vertical-align:0.000em">，使得

[![原书图文，第 536 页](../../scans/p0561/b004.png)](../../scans/p0561/b004.png)

若 <img class="inline-scan" src="../notation/p0561/expr-c3c90962029253.png" alt="原书行内公式" width="249" height="80" style="width:2.901em;height:auto;vertical-align:-0.190em"> 成立且点 <img class="inline-scan" src="../notation/p0561/expr-4057dd28d9364c.png" alt="原书行内公式" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.031em"> 与 <img class="inline-scan" src="../notation/p0561/expr-80f47e407c53d1.png" alt="原书行内公式" width="209" height="71" style="width:2.435em;height:auto;vertical-align:-0.085em"> 位于该区间内，则由此可得 <img class="inline-scan" src="../notation/p0561/expr-883c8098473e41.png" alt="原书行内公式" width="1181" height="89" style="width:12.699em;height:auto;vertical-align:-0.219em"> 蕴含 <a class="formula-context" data-focus="0.63089,0.01876,0.94329,0.47992" href="../../scans/p0561/b005.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书图文，第 536 页](../../scans/p0561/b005.png)](../../scans/p0561/b005.png)

这表达了我们的函数的连续性。

这个定理的重要性在于：当我们回顾之前例子中，非一致收敛的连续函数项级数的和未必是连续函数时，这一点便变得清晰。从前一结论可知：若收敛的连续函数项级数的和在某点不连续，则在该点的任何邻域内，该级数均非一致收敛。因此，凡是用连续函数项级数表示不连续函数的表示法，都必须基于使用 <img class="inline-scan" src="../notation/p0561/m012.png" alt="原书行内记号" width="135" height="45" style="width:1.573em;height:auto;vertical-align:-0.028em"> 非一致收敛的极限。

[![原书图文，第 536 页](../../scans/p0561/b006.png)](../../scans/p0561/b006.png)

<img class="inline-scan" src="../../scans/p0561/i008.png" alt="原书行内记号" width="60" height="62" style="width:0.706em;height:auto;vertical-align:-0.035em"> 一致收敛级数的逐项积分 有限个连续函数的和可以逐项积分；也就是说，对逐项积分所得的和求积分

<a id="page-562"></a>

## 第 537 页

[原始扫描页](../../scans/p0562.png)

逐项分别积分并求和。在一致收敛的连续函数无穷级数中，只要该级数在积分区间上一致收敛，上述方法同样适用。

[![原书图文，第 537 页](../../scans/p0562/b001.png)](../../scans/p0562/b001.png)

<a class="formula-context" data-focus="0.04056,0.27205,0.06086,0.37742" href="../../scans/p0562/b001.png" aria-label="在原书图中定位此式">见原式</a> 级数 <a class="formula-context" data-focus="0.16052,0.27205,0.36278,0.37742" href="../../scans/p0562/b001.png" aria-label="在原书图中定位此式">见原式</a> 若一致收敛于 <img class="inline-scan" src="../notation/p0562/expr-7dac740e2f0419.png" alt="原书行内公式" width="161" height="60" style="width:1.894em;height:auto;vertical-align:-0.005em"> 区间，则可在该区间内逐项积分；或者更精确地说，<img class="inline-scan" src="../notation/p0562/expr-022f330b66b12c.png" alt="原书行内公式" width="122" height="86" style="width:1.435em;height:auto;vertical-align:-0.251em"> 与 <img class="inline-scan" src="../notation/p0562/expr-bd5c9c3b1232ef.png" alt="原书行内公式" width="43" height="41" style="width:0.506em;height:auto;vertical-align:0.031em"> 为一致收敛区间内的两个数，此时 <a class="formula-context" data-focus="0.06161,0.68527,0.19191,0.79064" href="../../scans/p0562/b001.png" aria-label="在原书图中定位此式">见原式</a> 收敛，且 <a class="formula-context" data-focus="0.34955,0.68527,0.50728,0.79064" href="../../scans/p0562/b001.png" aria-label="在原书图中定位此式">见原式</a> 关于 <img class="inline-scan" src="../notation/p0562/expr-584b6f1bfed578.png" alt="原书行内公式" width="71" height="120" style="width:0.835em;height:auto;vertical-align:-0.145em"> 一致收敛，其和等于 <a class="formula-context" data-focus="0.31419,0.83825,0.49878,0.94362" href="../../scans/p0562/b001.png" aria-label="在原书图中定位此式">见原式</a>。为证明此结论，我们如前所述写作

[![原书图文，第 537 页](../../scans/p0562/b002.png)](../../scans/p0562/b002.png)

我们已假设级数的各项是连续的；因此，根据第 <img class="inline-scan" src="../../scans/p0562/i001.png" alt="原书行内记号" width="140" height="61" style="width:1.631em;height:auto;vertical-align:-0.035em"> 节，其和也是连续的，因而可积。现在，若 <img class="inline-scan" src="../notation/p0562/m003.png" alt="原书行内记号" width="33" height="37" style="width:0.384em;height:auto;vertical-align:-0.005em"> 为任意正数，则存在一个数 <img class="inline-scan" src="../notation/p0562/m004.png" alt="原书行内记号" width="72" height="61" style="width:0.839em;height:auto;vertical-align:-0.028em">，使得

[![原书图文，第 537 页](../../scans/p0562/b003.png)](../../scans/p0562/b003.png)

对于每一个 <img class="inline-scan" src="../notation/p0562/expr-e0bb2596be8230.png" alt="原书行内公式" width="239" height="67" style="width:2.784em;height:auto;vertical-align:-0.074em">，不等式 <img class="inline-scan" src="../notation/p0562/expr-6f6bb0bdc08cd5.png" alt="原书行内公式" width="395" height="83" style="width:4.602em;height:auto;vertical-align:-0.214em"> 对区间内每一个 <img class="inline-scan" src="../../scans/p0562/i006.png" alt="原书行内记号" width="40" height="39" style="width:0.466em;height:auto;vertical-align:0.000em"> 的值均成立。由积分中值定理，我们有

[![原书图文，第 537 页](../../scans/p0562/b004.png)](../../scans/p0562/b004.png)

其中 <img class="inline-scan" src="../notation/p0562/m005.png" alt="原书行内记号" width="28" height="65" style="width:0.326em;height:auto;vertical-align:-0.050em"> 为积分区间的长度。由于有限和 <img class="inline-scan" src="../../scans/p0562/i008.png" alt="原书行内记号" width="174" height="85" style="width:2.027em;height:auto;vertical-align:-0.268em"> 的积分可以逐项进行，由此我们得到

[![原书图文，第 537 页](../../scans/p0562/b005.png)](../../scans/p0562/b005.png)

但由于 <img class="inline-scan" src="../../scans/p0562/i009.png" alt="原书行内记号" width="60" height="61" style="width:0.699em;height:auto;vertical-align:-0.023em"> 可以任意小，这表明

[![原书图文，第 537 页](../../scans/p0562/b006.png)](../../scans/p0562/b006.png)

这正是所要证明的。

[![原书图文，第 537 页](../../scans/p0562/b007.png)](../../scans/p0562/b007.png)

<img class="inline-scan" src="../../scans/p0562/i010.png" alt="原书行内记号" width="20" height="29" style="width:0.279em;height:auto;vertical-align:0.279em"> 注意，在此定理中我们必须取定积分。因此，例如，

[![原书图文，第 537 页](../../scans/p0562/b008.png)](../../scans/p0562/b008.png)

级数 <img class="inline-scan" src="../notation/p0562/m006.png" alt="原书行内记号" width="230" height="94" style="width:3.209em;height:auto;vertical-align:-0.410em"> 在满足 <img class="inline-scan" src="../notation/p0562/m007.png" alt="原书行内记号" width="295" height="75" style="width:4.116em;height:auto;vertical-align:-0.313em"> 的条件下一致收敛；然而，对每一项求不定积分 <a class="formula-context" data-focus="0.09062,0.39499,0.23968,0.57122" href="../../scans/p0562/b008.png" aria-label="在原书图中定位此式">见原式</a> 并加上常数 <img class="inline-scan" src="../notation/p0562/expr-b5ee80dda7888f.png" alt="原书行内公式" width="111" height="37" style="width:1.549em;height:auto;vertical-align:-0.019em">，却导致一般发散的级数 <a class="formula-context" data-focus="0.20194,0.69007,0.25031,0.86630" href="../../scans/p0562/b008.png" aria-label="在原书图中定位此式">见原式</a>。

<a id="page-563"></a>

## 第 538 页

[原始扫描页](../../scans/p0563.png)

如果我们不处理无穷级数，而是处理函数序列，那么我们的结果可以表述如下：

如果在一个区间内，函数序列 f₁(x)，f₂(x)，……一致收敛到极限函数 f(x)，则

[![原书图文，第 538 页](../../scans/p0563/b001.png)](../../scans/p0563/b001.png)

对于每一对位于该区间内的数 <img class="inline-scan" src="../notation/p0563/m006.png" alt="原书行内记号" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.005em"> 和 <img class="inline-scan" src="../notation/p0563/m007.png" alt="原书行内记号" width="41" height="64" style="width:0.478em;height:auto;vertical-align:-0.028em">；换句话说，<img class="inline-scan" src="../../scans/p0563/i003.png" alt="原书行内记号" width="88" height="42" style="width:1.025em;height:auto;vertical-align:-0.035em"> 此时可以交换积分运算与取极限的顺序。

这一事实并非平凡。从十八世纪占主导地位的朴素观点来看，确实可以毫不怀疑地认为这两个过程的交换是可行的；然而，只要瞥一眼 <img class="inline-scan" src="../../scans/p0563/i004.png" alt="原书行内记号" width="134" height="57" style="width:1.675em;height:auto;vertical-align:-0.025em"> 中的例子，我们就会发现，在非一致收敛的情况下，前述等式可能不再成立。我们只需考虑例 <img class="inline-scan" src="../../scans/p0563/i005.png" alt="原书行内记号" width="299" height="78" style="width:3.738em;height:auto;vertical-align:-0.288em">，其中极限函数的积分为 <img class="inline-scan" src="../notation/p0563/m008.png" alt="原书行内记号" width="56" height="69" style="width:0.700em;height:auto;vertical-align:-0.179em">，而函数 <img class="inline-scan" src="../../scans/p0563/i007.png" alt="原书行内记号" width="162" height="80" style="width:2.025em;height:auto;vertical-align:-0.300em"> 在区间 <img class="inline-scan" src="../../scans/p0563/i008.png" alt="原书行内记号" width="371" height="69" style="width:4.638em;height:auto;vertical-align:-0.163em"> 上的积分——即图 <img class="inline-scan" src="../../scans/p0563/i009.png" alt="原书行内记号" width="114" height="66" style="width:1.425em;height:auto;vertical-align:-0.150em"> 中三角形的面积——其值为

[![原书图文，第 538 页](../../scans/p0563/b002.png)](../../scans/p0563/b002.png)

当 <img class="inline-scan" src="../notation/p0563/m009.png" alt="原书行内记号" width="194" height="66" style="width:2.425em;height:auto;vertical-align:-0.142em"> 时，它不趋于零。此处我们立即从图中看出，<a class="formula-context" data-focus="0.79832,0.58906,0.92590,0.72352" href="../../scans/p0563/b002.png" aria-label="在原书图中定位此式">见原式</a> 与 <a class="formula-context" data-focus="0.02404,0.79354,0.21301,0.92800" href="../../scans/p0563/b002.png" aria-label="在原书图中定位此式">见原式</a> 之间产生差异的原因在于收敛的非一致性。另一方面，通过考虑满足 <img class="inline-scan" src="../notation/p0563/m010.png" alt="原书行内记号" width="365" height="71" style="width:4.563em;height:auto;vertical-align:-0.154em"> 的 <img class="inline-scan" src="../../scans/p0563/i010.png" alt="原书行内记号" width="37" height="32" style="width:0.463em;height:auto;vertical-align:0.050em"> 的取值，我们看到方程 <a class="formula-context" data-focus="0.30845,0.12376,0.66801,0.34547" href="../../scans/p0563/b003.png" aria-label="在原书图中定位此式">见原式</a> 可以成立，尽管

[![原书图文，第 538 页](../../scans/p0563/b003.png)](../../scans/p0563/b003.png)

收敛是非均匀的。作为另一个例子，级数 <a class="formula-context" data-focus="0.88341,0.45171,0.98950,0.67342" href="../../scans/p0563/b003.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0563/m011.png" alt="原书行内记号" width="821" height="85" style="width:10.263em;height:auto;vertical-align:-0.305em"> 对于 <img class="inline-scan" src="../notation/p0563/m012.png" alt="原书行内记号" width="681" height="81" style="width:8.513em;height:auto;vertical-align:-0.318em"> 可以在极限 <img class="inline-scan" src="../notation/p0563/m013.png" alt="原书行内记号" width="39" height="56" style="width:0.488em;height:auto;vertical-align:-0.030em"> 和 <img class="inline-scan" src="../notation/p0563/m014.png" alt="原书行内记号" width="51" height="70" style="width:0.638em;height:auto;vertical-align:-0.193em"> 之间逐项积分，尽管它并不一致收敛。因此，虽然一致收敛是逐项可积的充分条件，但绝非必要条件。

[![原书图文，第 538 页](../../scans/p0563/b004.png)](../../scans/p0563/b004.png)

<img class="inline-scan" src="../../scans/p0563/i013.png" alt="原书行内记号" width="55" height="41" style="width:0.647em;height:auto;vertical-align:-0.024em"> 无穷级数的逐项求导

一致收敛的级数或函数列在求导方面的性质，与它们在下述运算中的性质截然不同：

[![原书图文，第 538 页](../../scans/p0563/b005.png)](../../scans/p0563/b005.png)

积分。例如，函数序列 f(x) <a class="formula-context" data-focus="0.85513,0.30082,0.98963,0.78381" href="../../scans/p0563/b005.png" aria-label="在原书图中定位此式">见原式</a> 必然一致收敛于极限函数 <img class="inline-scan" src="../../scans/p0563/i014.png" alt="原书行内记号" width="337" height="86" style="width:4.213em;height:auto;vertical-align:-0.263em">，但

<a id="page-564"></a>

## 第 539 页

[原始扫描页](../../scans/p0564.png)

[![原书图文，第 539 页](../../scans/p0564/b001.png)](../../scans/p0564/b001.png)

导数 <img class="inline-scan" src="../notation/p0564/m001.png" alt="原书行内记号" width="636" height="88" style="width:7.556em;height:auto;vertical-align:-0.278em"> 显然并不处处收敛于极限函数的导数 <img class="inline-scan" src="../../scans/p0564/i001.png" alt="原书行内记号" width="662" height="87" style="width:7.865em;height:auto;vertical-align:-0.273em">，正如考虑 <img class="inline-scan" src="../notation/p0564/m002.png" alt="原书行内记号" width="230" height="63" style="width:2.733em;height:auto;vertical-align:-0.051em"> 所示。因此，尽管收敛是均匀的，我们也不能交换求导与取极限的过程。

相应的结论对无穷级数同样成立。例如，级数

[![原书图文，第 539 页](../../scans/p0564/b002.png)](../../scans/p0564/b002.png)

是绝对且一致收敛的，因为其各项在数值上并非……

[![原书图文，第 539 页](../../scans/p0564/b003.png)](../../scans/p0564/b003.png)

大于 <img class="inline-scan" src="../notation/p0564/expr-984968e4154974.png" alt="原书行内公式" width="28" height="55" style="width:0.333em;height:auto;vertical-align:0.032em"> 的 <img class="inline-scan" src="../notation/p0564/expr-eb8bc7e92ecd2e.png" alt="原书行内公式" width="110" height="65" style="width:1.307em;height:auto;vertical-align:0.020em"> 项的收敛级数 <a class="formula-context" data-focus="0.70240,0.29420,0.91880,0.79669" href="../../scans/p0564/b003.png" aria-label="在原书图中定位此式">见原式</a>……

然而，如果我们对级数逐项求导，我们将得到

[![原书图文，第 539 页](../../scans/p0564/b004.png)](../../scans/p0564/b004.png)

这显然在 <img class="inline-scan" src="../../scans/p0564/i006.png" alt="原书行内记号" width="226" height="61" style="width:2.685em;height:auto;vertical-align:-0.024em"> 处发散。唯一有用的判据，即在特殊情形下保证逐项求导是允许的，由下述定理给出。

[![原书图文，第 539 页](../../scans/p0564/b005.png)](../../scans/p0564/b005.png)

<img class="inline-scan" src="../notation/p0564/expr-75d0ad0550d934.png" alt="原书行内公式" width="193" height="85" style="width:2.363em;height:auto;vertical-align:-0.273em"> 对 <img class="inline-scan" src="../notation/p0564/expr-d62f8093fafe30.png" alt="原书行内公式" width="42" height="43" style="width:0.514em;height:auto;vertical-align:-0.016em"> 一致收敛的无穷级数 <a class="formula-context" data-focus="0.70383,0.27443,0.91873,0.75248" href="../../scans/p0564/b005.png" aria-label="在原书图中定位此式">见原式</a> 逐项求导，可得 <img class="inline-scan" src="../../scans/p0564/i007.png" alt="原书行内记号" width="40" height="40" style="width:0.490em;height:auto;vertical-align:-0.024em"> 一致收敛的连续项级数 <a class="formula-context" data-focus="0.02182,0.15966,0.22039,0.47784" href="../../scans/p0564/b006.png" aria-label="在原书图中定位此式">见原式</a> 此时该级数的和等于导数。

[![原书图文，第 539 页](../../scans/p0564/b006.png)](../../scans/p0564/b006.png)

前级数之和。

因此，本定理 <img class="inline-scan" src="../../scans/p0564/i008.png" alt="原书行内记号" width="316" height="83" style="width:3.754em;height:auto;vertical-align:-0.273em"> 要求：在对级数逐项求导之后，仍需考察求导结果是否为一致收敛的级数。

该定理的证明几乎是平凡的。因为根据第 <img class="inline-scan" src="../notation/p0564/m005.png" alt="原书行内记号" width="146" height="64" style="width:1.735em;height:auto;vertical-align:-0.029em"> 节中的定理，我们可以对求导后所得的级数逐项积分。回顾 <img class="inline-scan" src="../../scans/p0564/i010.png" alt="原书行内记号" width="501" height="87" style="width:5.952em;height:auto;vertical-align:-0.285em">，我们得到

[![原书图文，第 539 页](../../scans/p0564/b007.png)](../../scans/p0564/b007.png)

既然对于区间一致收敛的每一个 <img class="inline-scan" src="../../scans/p0564/i011.png" alt="原书行内记号" width="41" height="38" style="width:0.487em;height:auto;vertical-align:0.012em"> 值都成立，那么

[![原书图文，第 539 页](../../scans/p0564/b008.png)](../../scans/p0564/b008.png)

这正是所要证明的。

<a id="page-565"></a>

## 第 540 页

[原始扫描页](../../scans/p0565.png)

### 7.5 幂级数 {#chapter-07-s5}

幂级数在无穷级数中占据着极其重要的地位。所谓幂级数，是指如下类型的级数：

[![原书图文，第 540 页](../../scans/p0565/b001.png)](../../scans/p0565/b001.png)

<img class="inline-scan" src="../../scans/p0565/i001.png" alt="原书行内记号" width="133" height="78" style="width:1.628em;height:auto;vertical-align:-0.233em"> 的幂级数，或更一般地

[![原书图文，第 540 页](../../scans/p0565/b002.png)](../../scans/p0565/b002.png)

以 <img class="inline-scan" src="../notation/p0565/m001.png" alt="原书行内记号" width="384" height="83" style="width:4.702em;height:auto;vertical-align:-0.250em"> 为幂级数，其中 <img class="inline-scan" src="../notation/p0565/m002.png" alt="原书行内记号" width="72" height="61" style="width:0.882em;height:auto;vertical-align:-0.225em"> 为固定数。如果在上述级数中引入 <img class="inline-scan" src="../notation/p0565/m003.png" alt="原书行内记号" width="404" height="79" style="width:4.947em;height:auto;vertical-align:-0.213em"> 作为新变量，它便成为关于新变量 <img class="inline-scan" src="../notation/p0565/expr-bbe127d293b907.png" alt="原书行内公式" width="58" height="76" style="width:0.710em;height:auto;vertical-align:-0.164em"> 的幂级数 <a class="formula-context" data-focus="0.09306,0.58613,0.18047,0.70307" href="../../scans/p0565/b002.png" aria-label="在原书图中定位此式">见原式</a>，因此我们可以不失一般性地仅关注形式为 <a class="formula-context" data-focus="0.71491,0.76274,0.81099,0.87968" href="../../scans/p0565/b002.png" aria-label="在原书图中定位此式">见原式</a> 的幂级数。

在第 <img class="inline-scan" src="../../scans/p0565/i002.png" alt="原书行内记号" width="337" height="85" style="width:4.127em;height:auto;vertical-align:-0.294em"> 章中，我们研究了函数由多项式进行的近似表示，从而导出了函数的泰勒级数展开，而这些级数实际上是幂级数。在本节中，我们将更详细地研究幂级数，并将获得某些重要函数的级数展开，其方法比之前更为简便。

<img class="inline-scan" src="../../scans/p0565/i003.png" alt="原书行内记号" width="61" height="42" style="width:0.718em;height:auto;vertical-align:-0.047em"> 幂级数的收敛性质 <img class="inline-scan" src="../../scans/p0565/i004.png" alt="原书行内记号" width="564" height="62" style="width:6.635em;height:auto;vertical-align:-0.012em"> 收敛性 存在某些幂级数，它们在 <img class="inline-scan" src="../../scans/p0565/i005.png" alt="原书行内记号" width="82" height="43" style="width:1.004em;height:auto;vertical-align:-0.024em"> 的 <img class="inline-scan" src="../../scans/p0565/i006.png" alt="原书行内记号" width="42" height="40" style="width:0.514em;height:auto;vertical-align:0.037em"> 值处收敛，当然，<img class="inline-scan" src="../notation/p0565/m004.png" alt="原书行内记号" width="229" height="75" style="width:2.804em;height:auto;vertical-align:-0.201em"> 除外，例如，级数

[![原书图文，第 540 页](../../scans/p0565/b003.png)](../../scans/p0565/b003.png)

若 <img class="inline-scan" src="../notation/p0565/expr-b169ee8a74783b.png" alt="原书行内公式" width="230" height="76" style="width:2.813em;height:auto;vertical-align:-0.213em"> 成立，则存在一个整数 <img class="inline-scan" src="../notation/p0565/expr-8fe97e090bfe3f.png" alt="原书行内公式" width="71" height="62" style="width:0.869em;height:auto;vertical-align:-0.029em">，使得 <img class="inline-scan" src="../notation/p0565/expr-dc7bf877623617.png" alt="原书行内公式" width="357" height="83" style="width:4.367em;height:auto;vertical-align:-0.225em">。因此，所有满足 <img class="inline-scan" src="../notation/p0565/expr-7fb93738cb37c2.png" alt="原书行内公式" width="239" height="69" style="width:2.927em;height:auto;vertical-align:-0.140em"> 的 <img class="inline-scan" src="../notation/p0565/expr-2864285aa32552.png" alt="原书行内公式" width="160" height="60" style="width:1.959em;height:auto;vertical-align:-0.078em"> 项的绝对值均大于 1，事实上，随着 <img class="inline-scan" src="../notation/p0565/m005.png" alt="原书行内记号" width="42" height="44" style="width:0.514em;height:auto;vertical-align:-0.066em"> 的增加，<img class="inline-scan" src="../notation/p0565/m006.png" alt="原书行内记号" width="155" height="60" style="width:1.898em;height:auto;vertical-align:-0.054em"> 将趋于无穷大，因此该级数不收敛。

另一方面，存在对 <img class="inline-scan" src="../../scans/p0565/i011.png" alt="原书行内记号" width="70" height="56" style="width:0.857em;height:auto;vertical-align:-0.184em"> 的每一个值都收敛的级数，例如指数函数的幂级数。

[![原书图文，第 540 页](../../scans/p0565/b004.png)](../../scans/p0565/b004.png)

其对于 <img class="inline-scan" src="../../scans/p0565/i012.png" alt="原书行内记号" width="42" height="39" style="width:0.514em;height:auto;vertical-align:0.049em"> 的每一个值，收敛性可直接由比值

[![原书图文，第 540 页](../../scans/p0565/b005.png)](../../scans/p0565/b005.png)

检验（判据 <img class="inline-scan" src="../notation/p0565/expr-04b0299ea59c36.png" alt="原书行内公式" width="384" height="87" style="width:4.702em;height:auto;vertical-align:-0.286em">）第 <img class="inline-scan" src="../notation/p0565/expr-ea31bf3ec84211.png" alt="原书行内公式" width="335" height="80" style="width:4.102em;height:auto;vertical-align:-0.200em"> 项除以第 <img class="inline-scan" src="../notation/p0565/expr-8163c231e7fb4b.png" alt="原书行内公式" width="115" height="66" style="width:1.408em;height:auto;vertical-align:0.008em"> 项等于 <img class="inline-scan" src="../notation/p0565/m007.png" alt="原书行内记号" width="128" height="85" style="width:1.567em;height:auto;vertical-align:-0.286em">，而不论选取何数 <img class="inline-scan" src="../notation/p0565/m008.png" alt="原书行内记号" width="45" height="42" style="width:0.551em;height:auto;vertical-align:0.008em">，此比值均随 <img class="inline-scan" src="../notation/p0565/m009.png" alt="原书行内记号" width="40" height="43" style="width:0.481em;height:auto;vertical-align:-0.052em"> 增大而趋于零。

<a id="page-566"></a>

## 第 541 页

[原始扫描页](../../scans/p0566.png)

幂级数关于收敛性的行为由下述基本定理表述。

[![原书图文，第 541 页](../../scans/p0566/b001.png)](../../scans/p0566/b001.png)

如果关于 x 的幂级数在某一点 x = ξ 时收敛，那么对满足 |x| < |ξ| 的每个 x，它都绝对收敛，而且它在每个区间 |x| ≤ η 上一致收敛，其中 η 是 任意小于 |ξ| 的正数。这里可以选取 η 任意接近 |ξ|。

[![原书图文，第 541 页](../../scans/p0566/b002.png)](../../scans/p0566/b002.png)

证明很简单。如果级数 ∑<sub>ν=0</sub><sup>∞</sup> c<sub>ν</sub>ξ<sup>ν</sup> 收敛，它的项在 n 增大时趋于零。因而还有一个较弱的结论：各项的绝对值都有一个与 ν 无关的上界 M，即 |c<sub>ν</sub>ξ<sup>ν</sup>| < M。现在任取一个满足 0 < q < 1 的数 q，并把 x 限制在区间 |x| ≤ q|ξ| 内，则 |c<sub>ν</sub>x<sup>ν</sup>| ≤ |c<sub>ν</sub>ξ<sup>ν</sup>|q<sup>ν</sup> < Mq<sup>ν</sup>。在此区间内，

[![原书图文，第 541 页](../../scans/p0566/b003.png)](../../scans/p0566/b003.png)

因此，级数 <img class="inline-scan" src="../notation/p0566/m015.png" alt="原书行内记号" width="56" height="64" style="width:0.652em;height:auto;vertical-align:-0.005em"> c<sub>ν</sub>x<sup>ν</sup> 的各项的绝对值小于收敛几何级数 <img class="inline-scan" src="../../scans/p0566/i007.png" alt="原书行内记号" width="221" height="88" style="width:2.575em;height:auto;vertical-align:-0.280em"> 的相应项。由535的定理可知，下列级数绝对收敛并且一致收敛：

[![原书图文，第 541 页](../../scans/p0566/b004.png)](../../scans/p0566/b004.png)

便可推出该级数在区间 −q|ξ| ≤ x ≤ q|ξ| 中绝对且一致收敛。

如果幂级数并非处处收敛，即存在一个值 <img class="inline-scan" src="../notation/p0566/m019.png" alt="原书行内记号" width="136" height="41" style="width:1.584em;height:auto;vertical-align:-0.004em">，使得级数在此发散，那么对于所有满足 <img class="inline-scan" src="../../scans/p0566/i014.png" alt="原书行内记号" width="311" height="77" style="width:3.623em;height:auto;vertical-align:-0.186em"> 的 <img class="inline-scan" src="../notation/p0566/m020.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.020em"> 值，级数也必须发散。倘若对于这样的 <img class="inline-scan" src="../notation/p0566/m021.png" alt="原书行内记号" width="61" height="57" style="width:0.711em;height:auto;vertical-align:-0.155em"> 值级数收敛，则由前述定理可知，它必须对数值上更小的值也收敛。

[![原书图文，第 541 页](../../scans/p0566/b005.png)](../../scans/p0566/b005.png)

较小的值 <a class="formula-context" data-focus="0.20318,0.00000,0.22577,1.00000" href="../../scans/p0566/b005.png" aria-label="在原书图中定位此式">见原式</a>。由此我们认识到，如果一个幂级数在至少一个 <img class="inline-scan" src="../../scans/p0566/i016.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.035em"> 值（该值不等于 <img class="inline-scan" src="../../scans/p0566/i017.png" alt="原书行内记号" width="41" height="60" style="width:0.478em;height:auto;vertical-align:0.000em">）处收敛，而在至少一个 <img class="inline-scan" src="../../scans/p0566/i018.png" alt="原书行内记号" width="40" height="39" style="width:0.466em;height:auto;vertical-align:0.012em"> 值处发散，那么它有一个收敛区间；也就是说，一个确定的正

[![原书图文，第 541 页](../../scans/p0566/b006.png)](../../scans/p0566/b006.png)

存在一个 <img class="inline-scan" src="../notation/p0566/expr-2e0a8551ab6ee4.png" alt="原书行内公式" width="41" height="58" style="width:0.478em;height:auto;vertical-align:-0.248em">，使得对于 <img class="inline-scan" src="../notation/p0566/expr-837c79c817ccbf.png" alt="原书行内公式" width="253" height="81" style="width:2.948em;height:auto;vertical-align:-0.214em"> 级数发散，而对于 <img class="inline-scan" src="../notation/p0566/expr-7f6bb407836381.png" alt="原书行内公式" width="254" height="82" style="width:2.959em;height:auto;vertical-align:-0.260em"> 级数收敛。对于 <img class="inline-scan" src="../notation/p0566/expr-790ce4ecaa0bc4.png" alt="原书行内公式" width="252" height="82" style="width:2.936em;height:auto;vertical-align:-0.237em">，不能作出一般性陈述。这里 <img class="inline-scan" src="../../scans/p0566/i019.png" alt="原书行内记号" width="41" height="56" style="width:0.478em;height:auto;vertical-align:-0.268em"> 仅是使级数收敛的那些 <img class="inline-scan" src="../../scans/p0566/i020.png" alt="原书行内记号" width="43" height="38" style="width:0.501em;height:auto;vertical-align:0.035em"> 值的最小上界（由于关于 [第 98 页](chapter-01.md#page-123) 的定理，使级数收敛的 <img class="inline-scan" src="../../scans/p0566/i022.png" alt="原书行内记号" width="40" height="39" style="width:0.466em;height:auto;vertical-align:0.035em"> 值构成有界集，因此这样的最小上界存在）。极限情形，即级数收敛的那些情形

[![原书图文，第 541 页](../../scans/p0566/b007.png)](../../scans/p0566/b007.png)

仅对 <img class="inline-scan" src="../notation/p0566/m023.png" alt="原书行内记号" width="209" height="62" style="width:2.435em;height:auto;vertical-align:-0.028em"> 以及那些处处收敛的情况，用符号 <img class="inline-scan" src="../notation/p0566/m024.png" alt="原书行内记号" width="208" height="83" style="width:2.423em;height:auto;vertical-align:-0.249em"> 和 <img class="inline-scan" src="../notation/p0566/m025.png" alt="原书行内记号" width="732" height="89" style="width:8.528em;height:auto;vertical-align:-0.273em"> <img class="inline-scan" src="../../scans/p0566/i024.png" alt="原书行内记号" width="22" height="30" style="width:0.307em;height:auto;vertical-align:0.293em"> 表示。有可能直接从级数的系数 <img class="inline-scan" src="../notation/p0566/m026.png" alt="原书行内记号" width="58" height="50" style="width:0.809em;height:auto;vertical-align:-0.187em"> 求出这个收敛区间。如果极限 <img class="inline-scan" src="../notation/p0566/m027.png" alt="原书行内记号" width="308" height="82" style="width:4.298em;height:auto;vertical-align:-0.187em"> 存在，那么

[![原书图文，第 541 页](../../scans/p0566/b008.png)](../../scans/p0566/b008.png)

对于一般情形，参见问题 <img class="inline-scan" src="../../scans/p0566/i025.png" alt="原书行内记号" width="285" height="72" style="width:3.977em;height:auto;vertical-align:-0.279em">。

<a id="page-567"></a>

## 第 542 页

[原始扫描页](../../scans/p0567.png)

例如，对于几何级数 <img class="inline-scan" src="../notation/p0567/m001.png" alt="原书行内记号" width="459" height="67" style="width:5.508em;height:auto;vertical-align:-0.101em">……，在收敛区间的端点处，我们有 <img class="inline-scan" src="../../scans/p0567/i002.png" alt="原书行内记号" width="213" height="72" style="width:2.556em;height:auto;vertical-align:-0.216em">，级数发散。同样地，对于反正切函数的级数 <img class="inline-scan" src="../../scans/p0567/i003.png" alt="原书行内记号" width="270" height="79" style="width:3.240em;height:auto;vertical-align:-0.288em">

[![原书图文，第 542 页](../../scans/p0567/b001.png)](../../scans/p0567/b001.png)

我们有 <img class="inline-scan" src="../notation/p0567/m002.png" alt="原书行内记号" width="207" height="74" style="width:2.484em;height:auto;vertical-align:-0.209em">，且在收敛区间的两个端点 <img class="inline-scan" src="../notation/p0567/m003.png" alt="原书行内记号" width="263" height="61" style="width:3.156em;height:auto;vertical-align:-0.077em"> 处级数收敛，这一点我们立刻从莱布尼茨判别法中即可看出。

[![原书图文，第 542 页](../../scans/p0567/b002.png)](../../scans/p0567/b002.png)

由一致收敛性，我们得出一个重要的事实：在其收敛区间（如果存在的话）内，幂级数表示一个连续函数。

[![原书图文，第 542 页](../../scans/p0567/b003.png)](../../scans/p0567/b003.png)

<img class="inline-scan" src="../notation/p0567/m004.png" alt="原书行内记号" width="63" height="62" style="width:0.749em;height:auto;vertical-align:-0.040em"> 幂级数的积分与求导。由于收敛的均匀性，<img class="inline-scan" src="../../scans/p0567/i008.png" alt="原书行内记号" width="49" height="58" style="width:0.579em;height:auto;vertical-align:-0.035em"> 总是可以积分 <img class="inline-scan" src="../notation/p0567/m006.png" alt="原书行内记号" width="42" height="43" style="width:0.494em;height:auto;vertical-align:-0.017em"> 幂级数。

[![原书图文，第 542 页](../../scans/p0567/b004.png)](../../scans/p0567/b004.png)

在收敛区间内任意完全包含于该收敛区间的闭区间上逐项求和。由此我们得到函数

[![原书图文，第 542 页](../../scans/p0567/b005.png)](../../scans/p0567/b005.png)

对于其中 <img class="inline-scan" src="../../scans/p0567/i010.png" alt="原书行内记号" width="104" height="58" style="width:1.224em;height:auto;vertical-align:-0.035em"> 也可能逐项对其 <img class="inline-scan" src="../../scans/p0567/i011.png" alt="原书行内记号" width="41" height="42" style="width:0.482em;height:auto;vertical-align:-0.012em"> 幂级数求导，从而得到方程

[![原书图文，第 542 页](../../scans/p0567/b006.png)](../../scans/p0567/b006.png)

为了证明这一断言，我们只需证明：若 <img class="inline-scan" src="../../scans/p0567/i012.png" alt="原书行内记号" width="41" height="39" style="width:0.492em;height:auto;vertical-align:0.024em"> 限制在收敛区间内完全包含的某个区间上，则右侧级数一致收敛。假设 <img class="inline-scan" src="../notation/p0567/m007.png" alt="原书行内记号" width="37" height="72" style="width:0.444em;height:auto;vertical-align:-0.089em"> 是

[![原书图文，第 542 页](../../scans/p0567/b007.png)](../../scans/p0567/b007.png)

一个数，它离 <img class="inline-scan" src="../notation/p0567/m008.png" alt="原书行内记号" width="43" height="58" style="width:0.516em;height:auto;vertical-align:-0.257em"> 任意近，对于该数 <img class="inline-scan" src="../notation/p0567/m009.png" alt="原书行内记号" width="223" height="94" style="width:2.676em;height:auto;vertical-align:-0.281em"> 收敛；

如前所述，各数 |<i>c</i><sub>ν</sub>ξ<sup>ν</sup>| 都小于一个与 ν 无关的界 <i>M</i>，因此 |<i>c</i><sub>ν</sub>ξ<sup>ν−1</sup>| &lt; <i>M</i>/|ξ| = <i>N</i>。任取 <i>q</i> 使 0 &lt; <i>q</i> &lt; 1。如果把 <i>x</i> 限制在区间 |<i>x</i>| ≤ <i>q</i>|ξ| 内，

<a id="page-568"></a>

## 第 543 页

[原始扫描页](../../scans/p0568.png)

无穷级数 <img class="inline-scan" src="../../scans/p0568/i001.png" alt="原书行内记号" width="134" height="80" style="width:1.592em;height:auto;vertical-align:-0.214em"> 的各项不大于……

[![原书图文，第 543 页](../../scans/p0568/b001.png)](../../scans/p0568/b001.png)

级数 ∑<sub>ν=1</sub><sup>∞</sup> |νc<sub>ν</sub> <img class="inline-scan" src="../notation/p0568/m001.png" alt="原书行内记号" width="345" height="90" style="width:4.099em;height:auto;vertical-align:-0.326em"> 的各项，因而小于下列级数的相应项：

[![原书图文，第 543 页](../../scans/p0568/b002.png)](../../scans/p0568/b002.png)

!<a class="formula-context" data-focus="0.05402,0.11513,0.15314,0.36763" href="../../scans/p0568/b002.png" aria-label="在原书图中定位此式">见原式</a>然而，在这最后一个数列中，比值是<img class="inline-scan" src="../notation/p0568/expr-b443f7dec5e3a1.png" alt="原书行内公式" width="335" height="80" style="width:3.980em;height:auto;vertical-align:-0.242em">项至<img class="inline-scan" src="../notation/p0568/expr-89f2b07c0d8ffc.png" alt="原书行内公式" width="115" height="64" style="width:1.366em;height:auto;vertical-align:-0.052em">项是<a class="formula-context" data-focus="0.27537,0.49013,0.42817,0.74263" href="../../scans/p0568/b002.png" aria-label="在原书图中定位此式">见原式</a>趋于<img class="inline-scan" src="../notation/p0568/expr-9347a8a34af854.png" alt="原书行内公式" width="41" height="66" style="width:0.487em;height:auto;vertical-align:-0.290em">当<img class="inline-scan" src="../notation/p0568/expr-5e6654e0c32cf7.png" alt="原书行内公式" width="42" height="43" style="width:0.499em;height:auto;vertical-align:-0.029em">增加。由于 <img class="inline-scan" src="../notation/p0568/expr-3845d9d7d8ae52.png" alt="原书行内公式" width="393" height="85" style="width:4.669em;height:auto;vertical-align:-0.326em">，由判别法 <img class="inline-scan" src="../notation/p0568/expr-bad086a7bcc036.png" alt="原书行内公式" width="164" height="79" style="width:1.949em;height:auto;vertical-align:-0.195em"> 可知此级数收敛。因此，经求导所得的级数一致收敛，且根据[第 539 页](chapter-07.md#page-564)中的定理，它表示函数<img class="inline-scan" src="../../scans/p0568/i005.png" alt="原书行内记号" width="172" height="87" style="width:2.044em;height:auto;vertical-align:-0.297em">的导数<img class="inline-scan" src="../../scans/p0568/i004.png" alt="原书行内记号" width="173" height="87" style="width:2.055em;height:auto;vertical-align:-0.285em">，从而证明了我们的断言。

若将此结果再次应用于幂级数

[![原书图文，第 543 页](../../scans/p0568/b003.png)](../../scans/p0568/b003.png)

我们发现，逐项求导后得到

[![原书图文，第 543 页](../../scans/p0568/b004.png)](../../scans/p0568/b004.png)

并且，继续这一过程，我们得到如下定理：由 <img class="inline-scan" src="../../scans/p0568/i006.png" alt="原书行内记号" width="40" height="41" style="width:0.480em;height:auto;vertical-align:-0.024em"> 幂级数表示的每一个函数，均可在收敛区间内任意次求导，且求导运算可以逐项进行。<img class="inline-scan" src="../../scans/p0568/i008.png" alt="原书行内记号" width="23" height="36" style="width:0.276em;height:auto;vertical-align:0.312em"> <img class="inline-scan" src="../../scans/p0568/i009.png" alt="原书行内记号" width="54" height="42" style="width:0.648em;height:auto;vertical-align:-0.072em"> 幂级数的运算

[![原书图文，第 543 页](../../scans/p0568/b005.png)](../../scans/p0568/b005.png)

前述关于幂级数敛散性的定理为将幂级数如同多项式一样进行运算提供了 <img class="inline-scan" src="../notation/p0568/m002.png" alt="原书行内记号" width="123" height="64" style="width:1.461em;height:auto;vertical-align:-0.040em"> 依据。显然，两个幂级数可以通过对相应系数进行加法或减法运算来相加或相减（参见 [第 520 页](chapter-07.md#page-545)）。同样可以清楚地看到，幂级数如同其他任何收敛级数一样，可以通过将每一项乘以该常数因子来乘以常数因子。另一方面，两个幂级数的乘法与除法需要更详细的探讨，为此我们

[![原书图文，第 543 页](../../scans/p0568/b006.png)](../../scans/p0568/b006.png)

<img class="inline-scan" src="../../scans/p0568/i015.png" alt="原书行内记号" width="21" height="29" style="width:0.296em;height:auto;vertical-align:0.254em"> 作为 <img class="inline-scan" src="../../scans/p0568/i016.png" alt="原书行内记号" width="99" height="52" style="width:1.398em;height:auto;vertical-align:0.014em"> 导数的显式表达式，我们得到

[![原书图文，第 543 页](../../scans/p0568/b007.png)](../../scans/p0568/b007.png)

或者，用稍有不同的形式，

[![原书图文，第 543 页](../../scans/p0568/b008.png)](../../scans/p0568/b008.png)

这两个公式经常有用。

<a id="page-569"></a>

## 第 544 页

[原始扫描页](../../scans/p0569.png)

[![原书图文，第 544 页](../../scans/p0569/b001.png)](../../scans/p0569/b001.png)

请参阅附录 <img class="inline-scan" src="../../scans/p0569/i001.png" alt="原书行内记号" width="298" height="84" style="width:3.649em;height:auto;vertical-align:-0.294em">。此处仅在不加证明的情况下提及两个幂级数

[![原书图文，第 544 页](../../scans/p0569/b002.png)](../../scans/p0569/b002.png)

并且可以像多项式那样相乘。具体而言，我们有如下定理：在这两个级数收敛区间的公共部分内，其乘积由收敛的

[![原书图文，第 544 页](../../scans/p0569/b003.png)](../../scans/p0569/b003.png)

幂级数 <a class="formula-context" data-focus="0.18417,0.05584,0.27989,0.17231" href="../../scans/p0569/b003.png" aria-label="在原书图中定位此式">见原式</a>，其系数 <img class="inline-scan" src="../notation/p0569/expr-55bba2cabfd018.png" alt="原书行内公式" width="62" height="65" style="width:0.752em;height:auto;vertical-align:-0.284em"> 由公式 <img class="inline-scan" src="../notation/p0569/m001.png" alt="原书行内记号" width="63" height="62" style="width:0.734em;height:auto;vertical-align:-0.040em"> 给出。幂级数展开的唯一性：在幂级数理论中，以下事实具有重要意义：如果

[![原书图文，第 544 页](../../scans/p0569/b004.png)](../../scans/p0569/b004.png)

两个幂级数 <a class="formula-context" data-focus="0.24875,0.16697,0.33818,0.49918" href="../../scans/p0569/b004.png" aria-label="在原书图中定位此式">见原式</a> 和 <a class="formula-context" data-focus="0.40604,0.16697,0.49577,0.49918" href="../../scans/p0569/b004.png" aria-label="在原书图中定位此式">见原式</a> 均在包含点 <img class="inline-scan" src="../notation/p0569/m003.png" alt="原书行内记号" width="210" height="62" style="width:2.556em;height:auto;vertical-align:-0.029em"> 的某个区间内收敛，若在该区间内这两个级数表示同一个函数 <img class="inline-scan" src="../../scans/p0569/i004.png" alt="原书行内记号" width="171" height="88" style="width:2.094em;height:auto;vertical-align:-0.294em">，则它们是恒等的，即，

[![原书图文，第 544 页](../../scans/p0569/b005.png)](../../scans/p0569/b005.png)

方程 <img class="inline-scan" src="../notation/p0569/expr-15889e11e3c9d3.png" alt="原书行内公式" width="281" height="81" style="width:3.441em;height:auto;vertical-align:-0.238em"> 对 <img class="inline-scan" src="../notation/p0569/expr-9b60f5e4d3942a.png" alt="原书行内公式" width="60" height="43" style="width:0.735em;height:auto;vertical-align:-0.030em"> 的每一个值均成立。换句话说：

<img class="inline-scan" src="../notation/p0569/m004.png" alt="原书行内记号" width="57" height="62" style="width:0.691em;height:auto;vertical-align:-0.028em"> 函数 <img class="inline-scan" src="../notation/p0569/m005.png" alt="原书行内记号" width="152" height="89" style="width:1.842em;height:auto;vertical-align:-0.295em"> 可以表示为 <img class="inline-scan" src="../notation/p0569/m007.png" alt="原书行内记号" width="155" height="86" style="width:1.879em;height:auto;vertical-align:-0.295em"> 幂级数，<img class="inline-scan" src="../notation/p0569/m008.png" alt="原书行内记号" width="224" height="60" style="width:2.715em;height:auto;vertical-align:-0.040em"> 仅有一种方式，<img class="inline-scan" src="../notation/p0569/expr-eadebfbd986d1c.png" alt="原书行内公式" width="149" height="88" style="width:1.790em;height:auto;vertical-align:-0.281em"> 全部。

简言之：函数由幂级数表示是“唯一”的。

对于证明，我们只需注意到两个幂级数之差

[![原书图文，第 544 页](../../scans/p0569/b006.png)](../../scans/p0569/b006.png)

级数，即幂级数 <a class="formula-context" data-focus="0.47874,0.11252,0.66921,0.33678" href="../../scans/p0569/b006.png" aria-label="在原书图中定位此式">见原式</a>，其系数为 <a class="formula-context" data-focus="0.92398,0.11252,0.98934,0.33678" href="../../scans/p0569/b006.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0569/m009.png" alt="原书行内记号" width="285" height="87" style="width:3.490em;height:auto;vertical-align:-0.311em">，在区间内表示该函数；即，该幂级数在区间内处处收敛于极限 <img class="inline-scan" src="../../scans/p0569/i006.png" alt="原书行内记号" width="42" height="60" style="width:0.514em;height:auto;vertical-align:0.000em">。对于 <img class="inline-scan" src="../../scans/p0569/i007.png" alt="原书行内记号" width="225" height="73" style="width:2.755em;height:auto;vertical-align:-0.159em"> 而言，级数的和必须为 <img class="inline-scan" src="../notation/p0569/m010.png" alt="原书行内记号" width="72" height="75" style="width:0.882em;height:auto;vertical-align:-0.151em">，即 <img class="inline-scan" src="../notation/p0569/m011.png" alt="原书行内记号" width="248" height="80" style="width:3.037em;height:auto;vertical-align:-0.224em">，因此 <img class="inline-scan" src="../notation/p0569/m012.png" alt="原书行内记号" width="283" height="81" style="width:3.465em;height:auto;vertical-align:-0.224em">。我们现在求导

<a id="page-570"></a>

## 第 545 页

[原始扫描页](../../scans/p0570.png)

[![原书图文，第 545 页](../../scans/p0570/b001.png)](../../scans/p0570/b001.png)

在区间内部对级数逐项求导，得到 φ′(x) = ∑<sub>ν=1</sub><sup>∞</sup> νc<sub>ν</sub>x<sup>ν−1</sup>。

然而，<img class="inline-scan" src="../notation/p0570/expr-358c3a1c393b01.png" alt="原书行内公式" width="169" height="87" style="width:2.113em;height:auto;vertical-align:-0.267em"> 在整个区间内也恒等于零；因此，对于 <a class="formula-context" data-focus="0.86014,0.52039,0.94849,0.75979" href="../../scans/p0570/b001.png" aria-label="在原书图中定位此式">见原式</a> 而言，特别地，我们有 <img class="inline-scan" src="../notation/p0570/expr-af0487b3d87c5c.png" alt="原书行内公式" width="231" height="79" style="width:2.888em;height:auto;vertical-align:-0.229em"> 或 <img class="inline-scan" src="../notation/p0570/expr-d365ff84d9f65a.png" alt="原书行内公式" width="280" height="80" style="width:3.500em;height:auto;vertical-align:-0.229em">。继续这一求导并随后代入 <img class="inline-scan" src="../../scans/p0570/i001.png" alt="原书行内记号" width="229" height="74" style="width:2.856em;height:auto;vertical-align:-0.175em"> 的过程，我们依次发现所有系数 <img class="inline-scan" src="../notation/p0570/m001.png" alt="原书行内记号" width="62" height="65" style="width:0.775em;height:auto;vertical-align:-0.293em"> 均等于零，从而证明了该定理。

此外，我们可以从上述讨论中得出以下结论：如果我们对级数 <img class="inline-scan" src="../../scans/p0570/i004.png" alt="原书行内记号" width="480" height="87" style="width:5.966em;height:auto;vertical-align:-0.286em"> 求 <img class="inline-scan" src="../../scans/p0570/i003.png" alt="原书行内记号" width="107" height="63" style="width:1.330em;height:auto;vertical-align:-0.025em"> 阶导数，并将 <img class="inline-scan" src="../notation/p0570/m002.png" alt="原书行内记号" width="227" height="76" style="width:2.800em;height:auto;vertical-align:-0.178em"> 代入，则立即得到

[![原书图文，第 545 页](../../scans/p0570/b002.png)](../../scans/p0570/b002.png)

即，每一个在除 <img class="inline-scan" src="../notation/p0570/m003.png" alt="原书行内记号" width="293" height="63" style="width:3.663em;height:auto;vertical-align:-0.017em"> 以外的点收敛的幂级数，都是其所表示函数的泰勒级数。

展开式的唯一性对应于系数可以用函数本身表示这一事实。

[![原书图文，第 545 页](../../scans/p0570/b003.png)](../../scans/p0570/b003.png)

对于函数<img class="inline-scan" src="../../scans/p0570/i007.png" alt="原书行内记号" width="139" height="78" style="width:1.738em;height:auto;vertical-align:-0.275em">可以表示为幂级数的，自拉格朗日首先认识到这类函数的重要性以来，人们便使用了“解析函数”这一名称。具体而言，<img class="inline-scan" src="../../scans/p0570/i008.png" alt="原书行内记号" width="140" height="78" style="width:1.750em;height:auto;vertical-align:-0.275em">称为在……的邻域内解析的<img class="inline-scan" src="../../scans/p0570/i009.png" alt="原书行内记号" width="195" height="38" style="width:2.438em;height:auto;vertical-align:-0.025em">如果在此邻域内，展开的<img class="inline-scan" src="../notation/p0570/m004.png" alt="原书行内记号" width="143" height="82" style="width:1.788em;height:auto;vertical-align:-0.317em">作为

[![原书图文，第 545 页](../../scans/p0570/b004.png)](../../scans/p0570/b004.png)

<img class="inline-scan" src="../notation/p0570/m005.png" alt="原书行内记号" width="40" height="40" style="width:0.500em;height:auto;vertical-align:-0.030em"> 是可能的。<a class="formula-context" data-focus="0.35997,0.00000,0.39703,0.99550" href="../../scans/p0570/b004.png" aria-label="在原书图中定位此式">见原式</a> 上的收敛幂级数。那些既非处处解析也非处处解析的函数在分析和应用中扮演着重要角色（参见第 <img class="inline-scan" src="../../scans/p0570/i011.png" alt="原书行内记号" width="79" height="68" style="width:0.988em;height:auto;vertical-align:-0.150em"> 章）。解析函数尤其重要，因为它们与多项式共享许多简单的性质。

[![原书图文，第 545 页](../../scans/p0570/b005.png)](../../scans/p0570/b005.png)

例如，一个不恒为零的解析函数，在 <img class="inline-scan" src="../notation/p0570/m006.png" alt="原书行内记号" width="212" height="40" style="width:2.650em;height:auto;vertical-align:-0.042em"> 处必有一个非零的导数。设 <img class="inline-scan" src="../notation/p0570/m007.png" alt="原书行内记号" width="31" height="38" style="width:0.388em;height:auto;vertical-align:-0.017em"> 为满足 <img class="inline-scan" src="../notation/p0570/m008.png" alt="原书行内记号" width="396" height="80" style="width:4.950em;height:auto;vertical-align:-0.304em"> 的最小数。此时，若 <img class="inline-scan" src="../notation/p0570/m009.png" alt="原书行内记号" width="54" height="81" style="width:0.675em;height:auto;vertical-align:-0.304em"> 在点 <img class="inline-scan" src="../notation/p0570/m011.png" alt="原书行内记号" width="212" height="51" style="width:2.650em;height:auto;vertical-align:-0.142em"> 处具有 <img class="inline-scan" src="../notation/p0570/m010.png" alt="原书行内记号" width="31" height="39" style="width:0.388em;height:auto;vertical-align:-0.004em"> 阶零点，则它可以表示为乘积 <img class="inline-scan" src="../notation/p0570/m012.png" alt="原书行内记号" width="670" height="81" style="width:8.375em;height:auto;vertical-align:-0.305em">，其中 <img class="inline-scan" src="../notation/p0570/m013.png" alt="原书行内记号" width="140" height="81" style="width:1.750em;height:auto;vertical-align:-0.305em"> 是

[![原书图文，第 545 页](../../scans/p0570/b006.png)](../../scans/p0570/b006.png)

对于 <a class="formula-context" data-focus="0.27778,0.49274,0.56832,0.69700" href="../../scans/p0570/b006.png" aria-label="在原书图中定位此式">见原式</a>，解析函数不为零。（参见第 <img class="inline-scan" src="../notation/p0570/m014.png" alt="原书行内记号" width="323" height="80" style="width:4.038em;height:auto;vertical-align:-0.280em"> 章。事实上，从相应的幂级数收敛性可直接推出可以提取幂因子 <img class="inline-scan" src="../notation/p0570/m015.png" alt="原书行内记号" width="270" height="72" style="width:3.375em;height:auto;vertical-align:-0.143em">。）

此外，由收敛幂级数在 <img class="inline-scan" src="../../scans/p0570/i015.png" alt="原书行内记号" width="157" height="79" style="width:1.963em;height:auto;vertical-align:-0.263em"> 处的连续性可知，因子 <img class="inline-scan" src="../notation/p0570/m016.png" alt="原书行内记号" width="139" height="80" style="width:1.738em;height:auto;vertical-align:-0.305em"> 在 <img class="inline-scan" src="../notation/p0570/m017.png" alt="原书行内记号" width="215" height="50" style="width:2.688em;height:auto;vertical-align:-0.118em"> 的某个适当小邻域内不能为零；或者说，零点 <img class="inline-scan" src="../notation/p0570/m018.png" alt="原书行内记号" width="219" height="81" style="width:2.738em;height:auto;vertical-align:-0.318em"> 是孤立的，除非当然 <img class="inline-scan" src="../notation/p0570/m019.png" alt="原书行内记号" width="55" height="80" style="width:0.688em;height:auto;vertical-align:-0.305em"> 恒等于零。

由于该结论对函数 <img class="inline-scan" src="../../scans/p0570/i023.png" alt="原书行内记号" width="162" height="79" style="width:2.025em;height:auto;vertical-align:-0.300em"> 同样成立，因此可知，在有限区间内，解析函数是分段单调的，即它不能无限次地改变其单调性；因此，函数 <img class="inline-scan" src="../../scans/p0570/i024.png" alt="原书行内记号" width="282" height="80" style="width:3.525em;height:auto;vertical-align:-0.250em"> 的图像在有限区间内不可能与一条常数直线 <img class="inline-scan" src="../../scans/p0570/i025.png" alt="原书行内记号" width="128" height="50" style="width:1.600em;height:auto;vertical-align:-0.138em">（或任何直线）有无限多个交点。

<a id="page-571"></a>

## 第 546 页

[原始扫描页](../../scans/p0571.png)

人们可以注意到，这些最后的断言对于非解析函数未必成立，例如对于 <img class="inline-scan" src="../notation/p0571/expr-b32ab0dd58a3cc.png" alt="原书行内公式" width="655" height="88" style="width:7.782em;height:auto;vertical-align:-0.218em"> 在邻域内。

[![原书图文，第 546 页](../../scans/p0571/b001.png)](../../scans/p0571/b001.png)

### 7.6 函数的幂级数展开、待定系数法及实例 {#chapter-07-s6}

每个幂级数在其收敛区间内都表示一个连续函数，且它的各阶导数也都连续。现在讨论反过来的问题，即如何把给定函数展开为幂级数。原则上可以用泰勒定理来做，但实际计算第 n 阶导数和估计余项往往都很困难。下面这个办法常常较为简便：先试写 f(x) = ∑<sub>ν=0</sub><sup>∞</sup> c<sub>ν</sub>x<sup>ν</sup>，其中各系数 c<sub>ν</sub> 暂时未知。然后利用

[![原书图文，第 546 页](../../scans/p0571/b002.png)](../../scans/p0571/b002.png)

已知 <img class="inline-scan" src="../../scans/p0571/i003.png" alt="原书行内记号" width="449" height="86" style="width:5.335em;height:auto;vertical-align:-0.285em"> 的某些性质，我们确定其系数，进而证明级数的收敛性。该级数表示一个函数，只需再证明该函数与 <img class="inline-scan" src="../../scans/p0571/i008.png" alt="原书行内记号" width="321" height="85" style="width:3.814em;height:auto;vertical-align:-0.273em"> 相同。由于幂级数展开的唯一性，我们知道除了刚刚找到的那个级数外，没有其他级数能成为所需的展开式。实际上，我们此前已经得到了该级数。

[![原书图文，第 546 页](../../scans/p0571/b003.png)](../../scans/p0571/b003.png)

用本章思想相关的办法来求 <img class="inline-scan" src="../notation/p0571/expr-203122f2f4076a.png" alt="原书行内公式" width="305" height="74" style="width:3.624em;height:auto;vertical-align:-0.253em"> 和 <img class="inline-scan" src="../notation/p0571/expr-7bc6bd5e91ed5d.png" alt="原书行内公式" width="393" height="88" style="width:4.669em;height:auto;vertical-align:-0.289em">。

因为我们逐项积分了这些函数的导数级数，而这些级数我们已知是几何级数。现在我们将考虑该方法的一些例子。

<img class="inline-scan" src="../notation/p0571/m001.png" alt="原书行内记号" width="64" height="46" style="width:0.776em;height:auto;vertical-align:-0.041em">指数函数正如我们在第 <img class="inline-scan" src="../notation/p0571/m002.png" alt="原书行内记号" width="56" height="72" style="width:0.671em;height:auto;vertical-align:-0.196em"> 章第 <img class="inline-scan" src="../notation/p0571/m003.png" alt="原书行内记号" width="354" height="80" style="width:4.244em;height:auto;vertical-align:-0.292em"> 节中所见，函数 <img class="inline-scan" src="../../scans/p0571/i016.png" alt="原书行内记号" width="217" height="67" style="width:2.602em;height:auto;vertical-align:-0.132em"> 完全由微分方程 <img class="inline-scan" src="../../scans/p0571/i017.png" alt="原书行内记号" width="215" height="64" style="width:2.554em;height:auto;vertical-align:-0.154em"> 及关于 <img class="inline-scan" src="../notation/p0571/m005.png" alt="原书行内记号" width="214" height="58" style="width:2.543em;height:auto;vertical-align:-0.041em"> 的初值条件 <img class="inline-scan" src="../notation/p0571/m004.png" alt="原书行内记号" width="186" height="69" style="width:2.210em;height:auto;vertical-align:-0.171em"> 所刻画。我们可以直接利用这些性质来求指数函数的幂级数。我们的问题是寻找一个函数 <img class="inline-scan" src="../../scans/p0571/i019.png" alt="原书行内记号" width="142" height="81" style="width:1.687em;height:auto;vertical-align:-0.285em">，使得 <img class="inline-scan" src="../notation/p0571/m006.png" alt="原书行内记号" width="401" height="83" style="width:4.764em;height:auto;vertical-align:-0.302em"> 且 <img class="inline-scan" src="../notation/p0571/m007.png" alt="原书行内记号" width="314" height="82" style="width:3.731em;height:auto;vertical-align:-0.302em"> 成立。如果我们暂时写出带有待定系数的级数

[![原书图文，第 546 页](../../scans/p0571/b005.png)](../../scans/p0571/b005.png)

并对其进行微分，我们得到

[![原书图文，第 546 页](../../scans/p0571/b006.png)](../../scans/p0571/b006.png)

由于根据假设这两个幂级数必须相同，我们得到方程

[![原书图文，第 546 页](../../scans/p0571/b007.png)](../../scans/p0571/b007.png)

<a id="page-572"></a>

## 第 547 页

[原始扫描页](../../scans/p0572.png)

对所有 <img class="inline-scan" src="../../scans/p0572/i001.png" alt="原书行内记号" width="214" height="73" style="width:2.732em;height:auto;vertical-align:-0.217em"> 的值均成立。若注意到由于关系 <img class="inline-scan" src="../notation/p0572/m001.png" alt="原书行内记号" width="290" height="81" style="width:3.702em;height:auto;vertical-align:-0.311em">，系数 <img class="inline-scan" src="../notation/p0572/m002.png" alt="原书行内记号" width="61" height="56" style="width:0.779em;height:auto;vertical-align:-0.247em"> 必须取值为 <img class="inline-scan" src="../notation/p0572/m003.png" alt="原书行内记号" width="51" height="70" style="width:0.651em;height:auto;vertical-align:-0.196em">，那么我们可以依次计算所有系数，并得到幂级数。

[![原书图文，第 547 页](../../scans/p0572/b001.png)](../../scans/p0572/b001.png)

正如比值判别法所轻易表明，该级数对所有 <img class="inline-scan" src="../notation/p0572/m004.png" alt="原书行内记号" width="42" height="38" style="width:0.536em;height:auto;vertical-align:0.046em"> 的值均收敛，因此表示一个函数，对于该函数，关系式 <img class="inline-scan" src="../../scans/p0572/i012.png" alt="原书行内记号" width="429" height="82" style="width:5.477em;height:auto;vertical-align:-0.294em"> <img class="inline-scan" src="../../scans/p0572/i013.png" alt="原书行内记号" width="287" height="79" style="width:3.664em;height:auto;vertical-align:-0.281em"> 实际上成立。（在此，我们故意避免使用此前关于指数展开所学的任何内容。）

[![原书图文，第 547 页](../../scans/p0572/b002.png)](../../scans/p0572/b002.png)

由于只有函数 <img class="inline-scan" src="../../scans/p0572/i014.png" alt="原书行内记号" width="63" height="54" style="width:0.804em;height:auto;vertical-align:-0.026em"> 具有这些性质，我们很容易推导出

[![原书图文，第 547 页](../../scans/p0572/b003.png)](../../scans/p0572/b003.png)

函数 <img class="inline-scan" src="../notation/p0572/expr-11ab5c16db45b6.png" alt="原书行内公式" width="143" height="81" style="width:1.826em;height:auto;vertical-align:-0.323em"> 与 <img class="inline-scan" src="../notation/p0572/expr-885f023a6086a7.png" alt="原书行内公式" width="81" height="56" style="width:1.034em;height:auto;vertical-align:-0.068em"> <img class="inline-scan" src="../notation/p0572/m005.png" alt="原书行内记号" width="63" height="62" style="width:0.764em;height:auto;vertical-align:-0.029em"> 恒等。二项式级数 我们现在可以回到二项式级数（第 <img class="inline-scan" src="../notation/p0572/m006.png" alt="原书行内记号" width="449" height="80" style="width:5.732em;height:auto;vertical-align:-0.298em"> 节，此时采用待定系数法）。我们希望能将函数 <img class="inline-scan" src="../../scans/p0572/i016.png" alt="原书行内记号" width="527" height="80" style="width:6.728em;height:auto;vertical-align:-0.306em"> 展开为幂级数，因此

[![原书图文，第 547 页](../../scans/p0572/b004.png)](../../scans/p0572/b004.png)

系数 <img class="inline-scan" src="../../scans/p0572/i017.png" alt="原书行内记号" width="59" height="56" style="width:0.753em;height:auto;vertical-align:-0.230em"> 待定。我们现在注意到，我们的函数显然满足关系式

[![原书图文，第 547 页](../../scans/p0572/b005.png)](../../scans/p0572/b005.png)

另一方面，若逐项对 <img class="inline-scan" src="../../scans/p0572/i018.png" alt="原书行内记号" width="140" height="79" style="width:1.787em;height:auto;vertical-align:-0.306em"> 的级数求导并乘以 <img class="inline-scan" src="../../scans/p0572/i019.png" alt="原书行内记号" width="258" height="72" style="width:3.294em;height:auto;vertical-align:-0.179em">，则可得

[![原书图文，第 547 页](../../scans/p0572/b006.png)](../../scans/p0572/b006.png)

并且由于这两个关于 <img class="inline-scan" src="../../scans/p0572/i020.png" alt="原书行内记号" width="392" height="80" style="width:5.004em;height:auto;vertical-align:-0.294em"> 的幂级数必须相同，

[![原书图文，第 547 页](../../scans/p0572/b007.png)](../../scans/p0572/b007.png)

现在可以确定 <img class="inline-scan" src="../../scans/p0572/i021.png" alt="原书行内记号" width="228" height="72" style="width:2.911em;height:auto;vertical-align:-0.217em">，因为我们的级数在 <img class="inline-scan" src="../notation/p0572/m008.png" alt="原书行内记号" width="214" height="71" style="width:2.732em;height:auto;vertical-align:-0.171em"> 处必须具有值 <img class="inline-scan" src="../notation/p0572/m007.png" alt="原书行内记号" width="23" height="57" style="width:0.294em;height:auto;vertical-align:0.008em">，因此我们依次得到表达式

[![原书图文，第 547 页](../../scans/p0572/b008.png)](../../scans/p0572/b008.png)

对于系数，并且一般地，正如容易证明的那样，我们有

[![原书图文，第 547 页](../../scans/p0572/b009.png)](../../scans/p0572/b009.png)

<a id="page-573"></a>

## 第 548 页

[原始扫描页](../../scans/p0573.png)

[![原书图文，第 548 页](../../scans/p0573/b001.png)](../../scans/p0573/b001.png)

将这些系数代入，我们得到级数 <a class="formula-context" data-focus="0.89876,0.33061,0.98349,0.76870" href="../../scans/p0573/b001.png" aria-label="在原书图中定位此式">见原式</a>，我们尚未研究该级数的收敛性，并证明它

[![原书图文，第 548 页](../../scans/p0573/b002.png)](../../scans/p0573/b002.png)

实际上表示 <img class="inline-scan" src="../notation/p0573/expr-6e327d04cfc337.png" alt="原书行内公式" width="289" height="74" style="width:3.770em;height:auto;vertical-align:-0.200em">。由比值判别法可知，当 <img class="inline-scan" src="../../scans/p0573/i001.png" alt="原书行内记号" width="36" height="32" style="width:0.470em;height:auto;vertical-align:0.052em"> 不是正整数时，若 <img class="inline-scan" src="../../scans/p0573/i002.png" alt="原书行内记号" width="221" height="69" style="width:2.883em;height:auto;vertical-align:-0.143em"> 成立则级数收敛，若 <img class="inline-scan" src="../../scans/p0573/i003.png" alt="原书行内记号" width="254" height="69" style="width:3.313em;height:auto;vertical-align:-0.143em"> 成立则级数发散；此时第 <img class="inline-scan" src="../../scans/p0573/i004.png" alt="原书行内记号" width="306" height="70" style="width:3.991em;height:auto;vertical-align:-0.183em"> 项的比值为

[![原书图文，第 548 页](../../scans/p0573/b003.png)](../../scans/p0573/b003.png)

项到第 <img class="inline-scan" src="../notation/p0573/m001.png" alt="原书行内记号" width="106" height="58" style="width:1.383em;height:auto;vertical-align:-0.018em"> 项为 <img class="inline-scan" src="../notation/p0573/m002.png" alt="原书行内记号" width="58" height="53" style="width:0.757em;height:auto;vertical-align:-0.175em">，且该表达式的绝对值当 <img class="inline-scan" src="../notation/p0573/m004.png" alt="原书行内记号" width="40" height="40" style="width:0.522em;height:auto;vertical-align:-0.030em"> 趋于无穷大时趋于 <img class="inline-scan" src="../notation/p0573/m003.png" alt="原书行内记号" width="71" height="71" style="width:0.926em;height:auto;vertical-align:-0.174em">。¹因此，若 <img class="inline-scan" src="../../scans/p0573/i007.png" alt="原书行内记号" width="163" height="69" style="width:2.126em;height:auto;vertical-align:-0.170em"> 该级数

[![原书图文，第 548 页](../../scans/p0573/b004.png)](../../scans/p0573/b004.png)

表示一个<img class="inline-scan" src="../notation/p0573/expr-2aae963a4fd4f2.png" alt="原书行内公式" width="421" height="81" style="width:5.491em;height:auto;vertical-align:-0.318em">满足该条件的<img class="inline-scan" src="../notation/p0573/expr-83a57ed5e40713.png" alt="原书行内公式" width="693" height="82" style="width:9.039em;height:auto;vertical-align:-0.344em">如下由系数的构造法得出。<img class="inline-scan" src="../../scans/p0573/i009.png" alt="原书行内记号" width="656" height="79" style="width:8.557em;height:auto;vertical-align:-0.300em">连同这两个条件，保证了<img class="inline-scan" src="../../scans/p0573/i010.png" alt="原书行内记号" width="419" height="79" style="width:5.465em;height:auto;vertical-align:-0.313em">与……相同<img class="inline-scan" src="../notation/p0573/m005.png" alt="原书行内记号" width="290" height="73" style="width:3.710em;height:auto;vertical-align:-0.196em">因为若代入

[![原书图文，第 548 页](../../scans/p0573/b005.png)](../../scans/p0573/b005.png)

我们发现

[![原书图文，第 548 页](../../scans/p0573/b006.png)](../../scans/p0573/b006.png)

因此，<img class="inline-scan" src="../notation/p0573/m006.png" alt="原书行内记号" width="132" height="73" style="width:1.722em;height:auto;vertical-align:-0.174em"> 是一个常数，事实上，它恒等于 <img class="inline-scan" src="../notation/p0573/m007.png" alt="原书行内记号" width="50" height="71" style="width:0.652em;height:auto;vertical-align:-0.187em">，因为 <img class="inline-scan" src="../notation/p0573/m008.png" alt="原书行内记号" width="302" height="73" style="width:3.939em;height:auto;vertical-align:-0.187em">。由此我们证明了，对于 <img class="inline-scan" src="../../scans/p0573/i017.png" alt="原书行内记号" width="220" height="68" style="width:2.870em;height:auto;vertical-align:-0.170em">

[![原书图文，第 548 页](../../scans/p0573/b007.png)](../../scans/p0573/b007.png)

这就是二项式级数。

此处我们指出二项式级数的以下特殊情况：几何级数

[![原书图文，第 548 页](../../scans/p0573/b008.png)](../../scans/p0573/b008.png)

该级数

[![原书图文，第 548 页](../../scans/p0573/b009.png)](../../scans/p0573/b009.png)

<img class="inline-scan" src="../../scans/p0573/i018.png" alt="原书行内记号" width="21" height="30" style="width:0.274em;height:auto;vertical-align:0.261em">在此，我们不加证明地陈述该级数收敛的充要条件。如果指数 <img class="inline-scan" src="../../scans/p0573/i019.png" alt="原书行内记号" width="36" height="33" style="width:0.470em;height:auto;vertical-align:-0.026em"> 是整数 <img class="inline-scan" src="../../scans/p0573/i020.png" alt="原书行内记号" width="111" height="62" style="width:1.448em;height:auto;vertical-align:-0.143em">，则级数终止，因此对所有 <img class="inline-scan" src="../../scans/p0573/i021.png" alt="原书行内记号" width="36" height="32" style="width:0.470em;height:auto;vertical-align:0.013em"> 的值均有效（即成为普通的二项式定理）。对于 <img class="inline-scan" src="../notation/p0573/m009.png" alt="原书行内记号" width="38" height="36" style="width:0.496em;height:auto;vertical-align:-0.018em"> 的所有其他值，

[![原书图文，第 548 页](../../scans/p0573/b010.png)](../../scans/p0573/b010.png)

当 |x| < 1 时，级数绝对收敛；当 |x| > 1 时，级数发散。对于 x = +1，若 α > 0，则绝对收敛；若 −1 < α < 0，则条件收敛；若 α ≤ −1，则发散。最后，在 x = −1 处，若 α > 0，则级数绝对收敛，

[![原书图文，第 548 页](../../scans/p0573/b011.png)](../../scans/p0573/b011.png)

若 <img class="inline-scan" src="../notation/p0573/expr-5e60c3ff00d156.png" alt="原书行内公式" width="194" height="59" style="width:2.530em;height:auto;vertical-align:-0.070em">，则发散。

<a id="page-574"></a>

## 第 549 页

[原始扫描页](../../scans/p0574.png)

这也可以通过对几何级数求导而得到；并且该级数

[![原书图文，第 549 页](../../scans/p0574/b001.png)](../../scans/p0574/b001.png)

其中前两项或前三项构成有用的近似。

[![原书图文，第 549 页](../../scans/p0574/b002.png)](../../scans/p0574/b002.png)

<img class="inline-scan" src="../notation/p0574/m001.png" alt="原书行内记号" width="58" height="44" style="width:0.682em;height:auto;vertical-align:-0.051em"> 关于 <img class="inline-scan" src="../notation/p0574/m002.png" alt="原书行内记号" width="308" height="64" style="width:3.624em;height:auto;vertical-align:-0.051em"> 的级数。该级数可通过将 <img class="inline-scan" src="../notation/p0574/m003.png" alt="原书行内记号" width="391" height="95" style="width:4.888em;height:auto;vertical-align:-0.218em"> 按二项式级数展开而轻易获得。

[![原书图文，第 549 页](../../scans/p0574/b003.png)](../../scans/p0574/b003.png)

当 <img class="inline-scan" src="../../scans/p0574/i005.png" alt="原书行内记号" width="234" height="69" style="width:2.925em;height:auto;vertical-align:-0.150em"> 时该级数收敛，且当 <img class="inline-scan" src="../../scans/p0574/i006.png" alt="原书行内记号" width="385" height="81" style="width:4.813em;height:auto;vertical-align:-0.275em"> 时该级数一致收敛。在 <img class="inline-scan" src="../notation/p0574/m004.png" alt="原书行内记号" width="40" height="57" style="width:0.500em;height:auto;vertical-align:-0.030em"> 与 <img class="inline-scan" src="../notation/p0574/m005.png" alt="原书行内记号" width="59" height="53" style="width:0.738em;height:auto;vertical-align:-0.168em"> 之间逐项积分，我们得到

[![原书图文，第 549 页](../../scans/p0574/b004.png)](../../scans/p0574/b004.png)

由比值判别法可知，<img class="inline-scan" src="../../scans/p0574/i008.png" alt="原书行内记号" width="245" height="70" style="width:3.063em;height:auto;vertical-align:-0.175em"> 时此级数收敛，而 <img class="inline-scan" src="../../scans/p0574/i009.png" alt="原书行内记号" width="245" height="70" style="width:3.063em;height:auto;vertical-align:-0.163em"> 时发散。若从泰勒定理出发导出这个级数，就会麻烦得多，因为余项难以估计。

[![原书图文，第 549 页](../../scans/p0574/b005.png)](../../scans/p0574/b005.png)

<img class="inline-scan" src="../notation/p0574/m006.png" alt="原书行内记号" width="62" height="64" style="width:0.729em;height:auto;vertical-align:-0.028em"> 关于 <img class="inline-scan" src="../notation/p0574/m007.png" alt="原书行内记号" width="1128" height="113" style="width:13.271em;height:auto;vertical-align:-0.275em"> 的级数，我们通过类似的方法得到这个展开式。利用二项式定理，我们写出 <img class="inline-scan" src="../../scans/p0574/i010.png" alt="原书行内记号" width="297" height="69" style="width:3.713em;height:auto;vertical-align:-0.175em"> 的导数的级数。

[![原书图文，第 549 页](../../scans/p0574/b006.png)](../../scans/p0574/b006.png)

然后逐项积分。由此我们得到展开式

[![原书图文，第 549 页](../../scans/p0574/b007.png)](../../scans/p0574/b007.png)

其收敛区间为 <img class="inline-scan" src="../../scans/p0574/i011.png" alt="原书行内记号" width="410" height="60" style="width:5.125em;height:auto;vertical-align:-0.063em">。

<a id="page-575"></a>

## 第 550 页

[原始扫描页](../../scans/p0575.png)

<img class="inline-scan" src="../../scans/p0575/i001.png" alt="原书行内记号" width="54" height="41" style="width:0.648em;height:auto;vertical-align:-0.012em"> 级数乘法的例子 函数的展开式

[![原书图文，第 550 页](../../scans/p0575/b001.png)](../../scans/p0575/b001.png)

这是幂级数乘法法则应用的一个简单例子。我们只需将幂级数相乘即可。

[![原书图文，第 550 页](../../scans/p0575/b002.png)](../../scans/p0575/b002.png)

通过几何级数

[![原书图文，第 550 页](../../scans/p0575/b003.png)](../../scans/p0575/b003.png)

正如读者可自行验证，我们得到如下惊人的展开式：

[![原书图文，第 550 页](../../scans/p0575/b004.png)](../../scans/p0575/b004.png)

对于 <img class="inline-scan" src="../notation/p0575/m001.png" alt="原书行内记号" width="247" height="72" style="width:3.187em;height:auto;vertical-align:-0.134em"> <img class="inline-scan" src="../../scans/p0575/i002.png" alt="原书行内记号" width="62" height="76" style="width:0.744em;height:auto;vertical-align:-0.168em">，<img class="inline-scan" src="../../scans/p0575/i003.png" alt="原书行内记号" width="499" height="76" style="width:5.988em;height:auto;vertical-align:-0.204em"> 积分（椭圆积分）的例子：在前面的应用中 <img class="inline-scan" src="../../scans/p0575/i004.png" alt="原书行内记号" width="386" height="78" style="width:4.981em;height:auto;vertical-align:-0.284em">，我们遇到了椭圆积分。

[![原书图文，第 550 页](../../scans/p0575/b005.png)](../../scans/p0575/b005.png)

对于 <img class="inline-scan" src="../notation/p0575/expr-04e11d0bb89500.png" alt="原书行内公式" width="271" height="75" style="width:3.497em;height:auto;vertical-align:-0.173em"> <img class="inline-scan" src="../../scans/p0575/i005.png" alt="原书行内记号" width="121" height="68" style="width:1.561em;height:auto;vertical-align:-0.168em">，单摆的振荡周期。为了计算该积分，我们可以先将被积函数按二项式定理展开，从而得到

[![原书图文，第 550 页](../../scans/p0575/b006.png)](../../scans/p0575/b006.png)

由于 <img class="inline-scan" src="../notation/p0575/m002.png" alt="原书行内记号" width="274" height="75" style="width:3.535em;height:auto;vertical-align:-0.186em"> 恒不大于 <img class="inline-scan" src="../../scans/p0575/i008.png" alt="原书行内记号" width="67" height="61" style="width:0.865em;height:auto;vertical-align:-0.013em">，故该级数对 <img class="inline-scan" src="../../scans/p0575/i009.png" alt="原书行内记号" width="57" height="67" style="width:0.735em;height:auto;vertical-align:-0.168em"> 的所有取值均一致收敛，且可逐项积分：

[![原书图文，第 550 页](../../scans/p0575/b007.png)](../../scans/p0575/b007.png)

<a id="page-576"></a>

## 第 551 页

[原始扫描页](../../scans/p0576.png)

此处出现的积分值已预先计算 <img class="inline-scan" src="../../scans/p0576/i001.png" alt="原书行内记号" width="440" height="81" style="width:5.228em;height:auto;vertical-align:-0.285em"> <img class="inline-scan" src="../../scans/p0576/i002.png" alt="原书行内记号" width="244" height="78" style="width:2.910em;height:auto;vertical-align:-0.286em">。若代入其值，则得

[![原书图文，第 551 页](../../scans/p0576/b001.png)](../../scans/p0576/b001.png)

### 7.7 复项幂级数 {#chapter-07-s7}

<img class="inline-scan" src="../../scans/p0576/i003.png" alt="原书行内记号" width="59" height="42" style="width:0.694em;height:auto;vertical-align:-0.047em"> 将复数项引入幂级数。三角函数的复表示法。某些幂级数表示的函数乍看似乎毫无关联，但欧拉通过赋予变量 <img class="inline-scan" src="../../scans/p0576/i004.png" alt="原书行内记号" width="60" height="42" style="width:0.713em;height:auto;vertical-align:-0.036em"> 复数值（特别是纯虚数值），在它们之间建立了纯粹的形式联系。我们将首先描述欧拉这一形式上却最为显著且富有成效的发现，暂不受到严谨性问题的阻碍。随后，我们将指出更为严谨的论证。

这种类型的第一种关系是：若在 <img class="inline-scan" src="../../scans/p0576/i006.png" alt="原书行内记号" width="66" height="54" style="width:0.784em;height:auto;vertical-align:0.000em"> 的级数中将数量 <img class="inline-scan" src="../../scans/p0576/i005.png" alt="原书行内记号" width="42" height="39" style="width:0.499em;height:auto;vertical-align:0.036em"> 替换为一个纯虚数 <img class="inline-scan" src="../notation/p0576/m001.png" alt="原书行内记号" width="91" height="86" style="width:1.081em;height:auto;vertical-align:-0.230em">，其中 <img class="inline-scan" src="../notation/p0576/m002.png" alt="原书行内记号" width="50" height="85" style="width:0.594em;height:auto;vertical-align:-0.241em"> 为实数，则可得。如果我们回顾虚数单位 <img class="inline-scan" src="../../scans/p0576/i008.png" alt="原书行内记号" width="40" height="70" style="width:0.475em;height:auto;vertical-align:-0.154em"> 的基本方程，即

[![原书图文，第 551 页](../../scans/p0576/b003.png)](../../scans/p0576/b003.png)

由 <img class="inline-scan" src="../notation/p0576/expr-50df3bc86ddb27.png" alt="原书行内公式" width="322" height="76" style="width:3.826em;height:auto;vertical-align:-0.171em"> 推得 <img class="inline-scan" src="../notation/p0576/expr-7030e18e9e0f58.png" alt="原书行内公式" width="859" height="77" style="width:10.206em;height:auto;vertical-align:-0.183em">，……，随后将级数中的实部与虚部分开，我们得到

[![原书图文，第 551 页](../../scans/p0576/b004.png)](../../scans/p0576/b004.png)

或换一种形式，

[![原书图文，第 551 页](../../scans/p0576/b005.png)](../../scans/p0576/b005.png)

这是众所周知且重要的“欧拉公式”，它是分析学中的一个里程碑；迄今为止，它纯粹是形式上的。¹ 它与 <img class="inline-scan" src="../notation/p0576/m003.png" alt="原书行内记号" width="103" height="60" style="width:1.224em;height:auto;vertical-align:0.007em"> 莫维定理 <img class="inline-scan" src="../notation/p0576/m004.png" alt="原书行内记号" width="292" height="86" style="width:3.469em;height:auto;vertical-align:-0.290em"> 相容，该定理由方程表示

[![原书图文，第 551 页](../../scans/p0576/b006.png)](../../scans/p0576/b006.png)

借助欧拉公式，该方程仅表明

[![原书图文，第 551 页](../../scans/p0576/b007.png)](../../scans/p0576/b007.png)

对于纯虚数值 <img class="inline-scan" src="../../scans/p0576/i011.png" alt="原书行内记号" width="544" height="84" style="width:6.463em;height:auto;vertical-align:-0.190em">，该结论依然成立。

[![原书图文，第 551 页](../../scans/p0576/b008.png)](../../scans/p0576/b008.png)

对于 <img class="inline-scan" src="../notation/p0576/m005.png" alt="原书行内记号" width="191" height="68" style="width:2.665em;height:auto;vertical-align:-0.256em"> 的一个推论是公式 <img class="inline-scan" src="../notation/p0576/m006.png" alt="原书行内记号" width="316" height="72" style="width:4.409em;height:auto;vertical-align:-0.158em">，即三个最重要的常数 <img class="inline-scan" src="../notation/p0576/m007.png" alt="原书行内记号" width="118" height="48" style="width:1.647em;height:auto;vertical-align:-0.158em"> 和 <img class="inline-scan" src="../notation/p0576/m008.png" alt="原书行内记号" width="38" height="52" style="width:0.530em;height:auto;vertical-align:-0.019em"> 之间一个引人注目的关系。

<a id="page-577"></a>

## 第 552 页

[原始扫描页](../../scans/p0577.png)

应当指出，该欧拉公式与加法公式 <img class="inline-scan" src="../notation/p0577/m001.png" alt="原书行内记号" width="533" height="72" style="width:6.210em;height:auto;vertical-align:-0.097em"> 可在无需进一步论证的情况下严格使用。

[![原书图文，第 552 页](../../scans/p0577/b001.png)](../../scans/p0577/b001.png)

只需定义 <img class="inline-scan" src="../notation/p0577/expr-4e66b0dcb537e8.png" alt="原书行内公式" width="96" height="68" style="width:1.118em;height:auto;vertical-align:-0.028em"> 为复数 <img class="inline-scan" src="../notation/p0577/expr-e76ca30efaa7fd.png" alt="原书行内公式" width="558" height="89" style="width:6.501em;height:auto;vertical-align:-0.273em">。此定义与指数运算的普通规则一致。特别是，关于 <img class="inline-scan" src="../../scans/p0577/i004.png" alt="原书行内记号" width="35" height="42" style="width:0.408em;height:auto;vertical-align:-0.035em"> 的幂的普通乘法法则恰好提供了简洁的三角恒等式表达式，即由 <img class="inline-scan" src="../notation/p0577/m002.png" alt="原书行内记号" width="82" height="65" style="width:0.955em;height:auto;vertical-align:-0.040em"> 给出的莫维公式，该公式本身具有完全初等的性质。因此，在缺乏对复变函数更一般分析的情况下，我们在使用欧拉公式时便已立于安全之地，正如下一章所述。

[![原书图文，第 552 页](../../scans/p0577/b002.png)](../../scans/p0577/b002.png)

更一般地，我们可以为任意一个定义指数函数

[![原书图文，第 552 页](../../scans/p0577/b003.png)](../../scans/p0577/b003.png)

任意复指数 <img class="inline-scan" src="../notation/p0577/expr-be25dfcaf8845d.png" alt="原书行内公式" width="233" height="73" style="width:2.715em;height:auto;vertical-align:-0.179em">（其中 <img class="inline-scan" src="../notation/p0577/expr-26c0e7da0dd286.png" alt="原书行内公式" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.020em"> 与 y 为实数）由公式

[![原书图文，第 552 页](../../scans/p0577/b004.png)](../../scans/p0577/b004.png)

如果我们将 <img class="inline-scan" src="../../scans/p0577/i007.png" alt="原书行内记号" width="177" height="43" style="width:2.062em;height:auto;vertical-align:-0.023em"> 的幂级数中的变量 <img class="inline-scan" src="../../scans/p0577/i006.png" alt="原书行内记号" width="42" height="38" style="width:0.489em;height:auto;vertical-align:0.012em"> 替换为纯虚数 <img class="inline-scan" src="../notation/p0577/m003.png" alt="原书行内记号" width="66" height="60" style="width:0.769em;height:auto;vertical-align:-0.040em">，我们立刻得到 <img class="inline-scan" src="../../scans/p0577/i009.png" alt="原书行内记号" width="251" height="74" style="width:2.924em;height:auto;vertical-align:-0.151em"> 的级数；这一关系可以用方程表示

[![原书图文，第 552 页](../../scans/p0577/b005.png)](../../scans/p0577/b005.png)

同样地，我们得到

[![原书图文，第 552 页](../../scans/p0577/b006.png)](../../scans/p0577/b006.png)

既然欧拉公式也给出 <img class="inline-scan" src="../notation/p0577/m004.png" alt="原书行内记号" width="808" height="88" style="width:9.414em;height:auto;vertical-align:-0.248em">，我们就得到三角函数的指数表达式，

[![原书图文，第 552 页](../../scans/p0577/b007.png)](../../scans/p0577/b007.png)

这些表达式与双曲函数的指数表达式完全类似，事实上，它们通过下式被转化为它们：

[![原书图文，第 552 页](../../scans/p0577/b008.png)](../../scans/p0577/b008.png)

相应的形式关系当然也可以为函数 <img class="inline-scan" src="../notation/p0577/m005.png" alt="原书行内记号" width="719" height="78" style="width:8.377em;height:auto;vertical-align:-0.180em"> coth <img class="inline-scan" src="../notation/p0577/m006.png" alt="原书行内记号" width="62" height="53" style="width:0.722em;height:auto;vertical-align:-0.168em"> 获得，这些函数由...连接。

[![原书图文，第 552 页](../../scans/p0577/b009.png)](../../scans/p0577/b009.png)

方程 <a class="formula-context" data-focus="0.15413,0.51880,0.40319,0.85761" href="../../scans/p0577/b009.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0577/expr-634f9cc015086c.png" alt="原书行内公式" width="432" height="60" style="width:5.033em;height:auto;vertical-align:-0.015em">。最后，类似的等式也可以用于反三角函数和双曲函数。例如，从

[![原书图文，第 552 页](../../scans/p0577/b010.png)](../../scans/p0577/b010.png)

<a id="page-578"></a>

## 第 553 页

[原始扫描页](../../scans/p0578.png)

我们立即发现

[![原书图文，第 553 页](../../scans/p0578/b001.png)](../../scans/p0578/b001.png)

如果对方程两边取对数，然后将 <img class="inline-scan" src="../../scans/p0578/i001.png" alt="原书行内记号" width="42" height="39" style="width:0.504em;height:auto;vertical-align:-0.024em"> 代入 <img class="inline-scan" src="../notation/p0578/m001.png" alt="原书行内记号" width="44" height="60" style="width:0.528em;height:auto;vertical-align:-0.245em"> 的位置，将 <img class="inline-scan" src="../notation/p0578/m002.png" alt="原书行内记号" width="308" height="55" style="width:3.696em;height:auto;vertical-align:-0.053em"> 代入 <img class="inline-scan" src="../../scans/p0578/i003.png" alt="原书行内记号" width="61" height="54" style="width:0.732em;height:auto;vertical-align:-0.156em"> 的位置，我们就得到方程

[![原书图文，第 553 页](../../scans/p0578/b002.png)](../../scans/p0578/b002.png)

这表达了反正切函数与对数函数之间一个显著的联系。如果已知 <a class="formula-context" data-focus="0.71727,0.06261,0.98763,0.18109" href="../../scans/p0578/b003.png" aria-label="在原书图中定位此式">见原式</a> 的幂级数

[![原书图文，第 553 页](../../scans/p0578/b003.png)](../../scans/p0578/b003.png)

我们将 <img class="inline-scan" src="../notation/p0578/m003.png" alt="原书行内记号" width="43" height="41" style="width:0.516em;height:auto;vertical-align:-0.016em"> 替换为 <img class="inline-scan" src="../notation/p0578/m004.png" alt="原书行内记号" width="81" height="71" style="width:0.972em;height:auto;vertical-align:-0.184em">，实际上便得到了 <img class="inline-scan" src="../notation/p0578/m005.png" alt="原书行内记号" width="356" height="66" style="width:4.272em;height:auto;vertical-align:-0.172em"> 的幂级数。这些关系目前仍具有纯粹的形式性质，自然要求对它们所要传达的意义作出更精确的陈述。然而，我们已在上面看到，通过采用适当的定义，这些关系获得了令人满意的严格意义。

<img class="inline-scan" src="../../scans/p0578/i004.png" alt="原书行内记号" width="195" height="62" style="width:2.340em;height:auto;vertical-align:-0.036em"> 瞥视关于 <img class="inline-scan" src="../../scans/p0578/i005.png" alt="原书行内记号" width="41" height="41" style="width:0.492em;height:auto;vertical-align:-0.012em"> 复变函数的广义理论

[![原书图文，第 553 页](../../scans/p0578/b004.png)](../../scans/p0578/b004.png)

虽然前一节所指的纯粹形式观点本身并无异议，但仍有必要认识到，上述公式中不仅包含单纯的形式联系。这一目标导向了复变函数的一般理论，我们（为求简洁起见）称之为所谓以 <img class="inline-scan" src="../../scans/p0578/i006.png" alt="原书行内记号" width="41" height="41" style="width:0.492em;height:auto;vertical-align:-0.012em"> 为复变量的解析函数的一般理论。作为出发点，我们可以采用关于具有复变量和复系数的幂级数理论的一般讨论。只要定义了复数域中的极限概念，构建这样的幂级数理论便毫无困难；事实上，它几乎完全平行于实幂级数的理论。然而，由于我们在下文将不再使用这些内容，我们将仅在此陈述某些事实，省略证明。结果表明，以下

<a id="page-579"></a>

## 第 554 页

[原始扫描页](../../scans/p0579.png)

把第 7.5a 节的定理推广到复幂级数，就得到下面的结论。

**如果幂级数在某个复数 <i>x</i> = ξ 处收敛，那么对每一个满足 |<i>x</i>| < |ξ| 的 <i>x</i>，它都绝对收敛。若它在某个 <i>x</i> = ξ 处发散，那么对每一个满足 |<i>x</i>| > |ξ| 的 <i>x</i>，它都发散。一个幂级数如果并非处处收敛，却在 <i>x</i> = 0 以外的某点收敛，就有一个收敛圆。也就是说，存在一个数 ρ > 0，使级数在 |<i>x</i>| < ρ 时绝对收敛，在 |<i>x</i>| > ρ 时发散。**

一旦建立了用幂级数表示的复变函数的概念，并制订了这种函数的运算法则，我们就可以直接用在实数 <i>x</i> 上表示相应函数的那些幂级数，来定义复变量 <i>x</i> 的函数 <i>e</i><sup><i>x</i></sup>、sin <i>x</i>、cos <i>x</i>、arc tan <i>x</i> 等。

下面用两个例子说明，引入复变量如何帮助我们理解初等函数的性质。表示 1/(1 + <i>x</i>²) 的几何级数，在 <i>x</i> 离开区间 −1 ≤ <i>x</i> ≤ 1 后不再收敛；arc tan <i>x</i> 的级数也是如此。可是，这两个函数在收敛区间的端点并没有奇异的表现。事实上，对一切实数 <i>x</i>，这两个函数及其各阶导数都是连续的。相比之下，1/(1 − <i>x</i>²) 和 log(1 − <i>x</i>) 的级数为什么在 <i>x</i> 越过 1 时不再收敛，是很容易理解的，因为函数在这里趋于无穷。

如果也考虑 <i>x</i> 的复数值，就能立刻看清楚，为什么反正切的级数和级数 ∑<sub>ν=0</sub><sup>∞</sup>(−1)<sup>ν</sup><i>x</i><sup>2ν</sup> 在 |<i>x</i>| > 1 时发散。当 <i>x</i> = <i>i</i> 时，这两个函数趋于无穷，因而不可能用收敛级数来表示。根据收敛圆定理，当 |<i>x</i>| > |<i>i</i>| = 1 时，级数必定发散。特别地，对于实数 <i>x</i>，级数在区间 −1 ≤ <i>x</i> ≤ 1 以外发散。

再看一个例子。函数在 <i>x</i> ≠ 0 时取 <i>f</i>(<i>x</i>) = <i>e</i><sup>−1/<i>x</i>²</sup>，在原点取 <i>f</i>(0) = 0（见[第 462 页](chapter-05.md#page-487)）。它尽管十分光滑，却不能展开成泰勒级数。事实上，一旦把纯虚数 <i>x</i> = <i>i</i>ξ 也考虑进来，这个函数就不再连续。这时它变为 <i>e</i><sup>1/ξ²</sup>，当 ξ → 0 时无限增大。由此可见，无论原点的邻域取得多么小，都不可能有一个关于 <i>x</i> 的幂级数，能在这个邻域内的所有复数 <i>x</i> 处表示该函数。

关于复变函数和复幂级数的理论，这里就谈到这些。

<a id="page-580"></a>

## 第 555 页

[原始扫描页](../../scans/p0580.png)

### 附录 {#chapter-07-s8}

[![附录](../../scans/p0580/b001.png)](../../scans/p0580/b001.png)

### A.1 级数的乘法与除法 {#chapter-07-s9}

[![A.1 级数的乘法与除法](../../scans/p0580/b002.png)](../../scans/p0580/b002.png)

<img class="inline-scan" src="../../scans/p0580/i001.png" alt="原书行内记号" width="63" height="41" style="width:0.741em;height:auto;vertical-align:-0.035em"> 绝对收敛级数的乘法

[![原书图文，第 555 页](../../scans/p0580/b003.png)](../../scans/p0580/b003.png)

设  为两个绝对收敛级数。连同这些级数，我们考虑其对应的绝对值收敛级数。

[![原书图文，第 555 页](../../scans/p0580/b004.png)](../../scans/p0580/b004.png)

并且，我们进一步设定

[![原书图文，第 555 页](../../scans/p0580/b005.png)](../../scans/p0580/b005.png)

并且我们断言级数 <a class="formula-context" data-focus="0.34159,0.73172,0.40208,0.86658" href="../../scans/p0580/b005.png" aria-label="在原书图中定位此式">见原式</a> 绝对收敛，且其和等于 <img class="inline-scan" src="../notation/p0580/m001.png" alt="原书行内记号" width="127" height="57" style="width:1.621em;height:auto;vertical-align:-0.119em">。为了证明这一点，我们将写下该级数。

[![原书图文，第 555 页](../../scans/p0580/b006.png)](../../scans/p0580/b006.png)

其 <img class="inline-scan" src="../notation/p0580/m002.png" alt="原书行内记号" width="133" height="64" style="width:1.698em;height:auto;vertical-align:-0.031em"> 部分和为 <img class="inline-scan" src="../../scans/p0580/i003.png" alt="原书行内记号" width="189" height="68" style="width:2.413em;height:auto;vertical-align:-0.179em">，我们断言其绝对收敛。对于相应的级数的部分和，其绝对值单调递增；第 <img class="inline-scan" src="../../scans/p0580/i004.png" alt="原书行内记号" width="130" height="61" style="width:1.660em;height:auto;vertical-align:-0.026em"> 个部分和等于 <img class="inline-scan" src="../notation/p0580/m003.png" alt="原书行内记号" width="193" height="80" style="width:2.464em;height:auto;vertical-align:-0.208em">，它小于 <img class="inline-scan" src="../../scans/p0580/i006.png" alt="原书行内记号" width="107" height="63" style="width:1.366em;height:auto;vertical-align:-0.038em">（并且趋于 <img class="inline-scan" src="../../scans/p0580/i007.png" alt="原书行内记号" width="149" height="76" style="width:1.902em;height:auto;vertical-align:-0.191em">）。因此，取绝对值的级数收敛，而上述写出的级数绝对收敛。该级数的和显然为 <img class="inline-scan" src="../../scans/p0580/i008.png" alt="原书行内记号" width="124" height="67" style="width:1.583em;height:auto;vertical-align:-0.166em">，因为其 <img class="inline-scan" src="../../scans/p0580/i009.png" alt="原书行内记号" width="131" height="62" style="width:1.672em;height:auto;vertical-align:0.000em"> 部分和为 <img class="inline-scan" src="../../scans/p0580/i010.png" alt="原书行内记号" width="188" height="67" style="width:2.400em;height:auto;vertical-align:-0.153em">，且当 <img class="inline-scan" src="../notation/p0580/m005.png" alt="原书行内记号" width="39" height="39" style="width:0.498em;height:auto;vertical-align:-0.031em"> 趋于 <img class="inline-scan" src="../notation/p0580/m006.png" alt="原书行内记号" width="82" height="42" style="width:1.047em;height:auto;vertical-align:-0.031em"> 时趋于 <img class="inline-scan" src="../notation/p0580/m004.png" alt="原书行内记号" width="110" height="56" style="width:1.404em;height:auto;vertical-align:-0.031em">。我们现在交换项的顺序，这对于绝对收敛级数是允许的，并将连续的项括在一起。在收敛级数中，我们可以任意多地将连续项分组，而不会改变级数的收敛性或改变其和，因为如果我们把例如前 <img class="inline-scan" src="../notation/p0580/m007.png" alt="原书行内记号" width="505" height="80" style="width:6.447em;height:auto;vertical-align:-0.273em"> 项与后 <img class="inline-scan" src="../notation/p0580/m008.png" alt="原书行内记号" width="213" height="74" style="width:2.719em;height:auto;vertical-align:-0.184em"> 项分组，那么在形成部分和时，我们将省略那些原本落在 <img class="inline-scan" src="../notation/p0580/m009.png" alt="原书行内记号" width="65" height="52" style="width:0.830em;height:auto;vertical-align:-0.171em"> 和 <img class="inline-scan" src="../notation/p0580/m010.png" alt="原书行内记号" width="100" height="52" style="width:1.277em;height:auto;vertical-align:-0.158em"> 之间的部分和，这不会影响收敛性或改变极限的值。此外，若在插入括号之前级数是绝对收敛的，则它依然

<a id="page-581"></a>

## 第 556 页

[原始扫描页](../../scans/p0581.png)

绝对收敛。由于级数

[![原书图文，第 556 页](../../scans/p0581/b001.png)](../../scans/p0581/b001.png)

由此方式由上述级数构成，所需的证明即告完成。

<img class="inline-scan" src="../../scans/p0581/i001.png" alt="原书行内记号" width="96" height="61" style="width:1.129em;height:auto;vertical-align:-0.035em"> 幂级数的乘法与除法。我们定理的主要用途在于幂级数理论。下述断言是其直接推论：两个幂级数的乘积

[![原书图文，第 556 页](../../scans/p0581/b002.png)](../../scans/p0581/b002.png)

在两个幂级数的公共收敛区间内，它被表示为

[![原书图文，第 556 页](../../scans/p0581/b003.png)](../../scans/p0581/b003.png)

由第三项幂级数 <a class="formula-context" data-focus="0.38523,0.06866,0.47401,0.21530" href="../../scans/p0581/b003.png" aria-label="在原书图中定位此式">见原式</a> 的级数，其系数由 <img class="inline-scan" src="../notation/p0581/expr-d042b91cf47621.png" alt="原书行内公式" width="31" height="36" style="width:0.396em;height:auto;vertical-align:0.250em"> 给出。至于幂级数的除法，我们也可以将上述两个幂级数的商表示为一个幂级数 <a class="formula-context" data-focus="0.65746,0.77705,0.75295,0.92370" href="../../scans/p0581/b003.png" aria-label="在原书图中定位此式">见原式</a>，前提是 <img class="inline-scan" src="../notation/p0581/expr-9b9f51364fe84c.png" alt="原书行内公式" width="83" height="76" style="width:1.060em;height:auto;vertical-align:-0.259em"> 分母的常数项不为零。在后一种情形，这种表示法通常是不可能的；因为分母为零，它在 <img class="inline-scan" src="../../scans/p0581/i002.png" alt="原书行内记号" width="194" height="55" style="width:2.477em;height:auto;vertical-align:-0.026em"> 处无法收敛，另一方面，每一个幂级数必须在 <img class="inline-scan" src="../notation/p0581/m001.png" alt="原书行内记号" width="241" height="70" style="width:3.077em;height:auto;vertical-align:-0.171em"> 处收敛。幂级数的系数

[![原书图文，第 556 页](../../scans/p0581/b004.png)](../../scans/p0581/b004.png)

可以通过记住 <a class="formula-context" data-focus="0.54558,0.75089,0.62930,0.91580" href="../../scans/p0581/b004.png" aria-label="在原书图中定位此式">见原式</a> · <a class="formula-context" data-focus="0.65198,0.75089,0.87633,0.91580" href="../../scans/p0581/b004.png" aria-label="在原书图中定位此式">见原式</a> 来计算，因此以下方程必须成立：

[![原书图文，第 556 页](../../scans/p0581/b005.png)](../../scans/p0581/b005.png)

由这些方程中的第一个，可轻易求得 <img class="inline-scan" src="../notation/p0581/m002.png" alt="原书行内记号" width="65" height="62" style="width:0.830em;height:auto;vertical-align:-0.286em">；由第二个方程求得 <img class="inline-scan" src="../../scans/p0581/i003.png" alt="原书行内记号" width="82" height="60" style="width:1.047em;height:auto;vertical-align:-0.268em"> 的值；由第三个方程（利用 <img class="inline-scan" src="../notation/p0581/m003.png" alt="原书行内记号" width="65" height="62" style="width:0.830em;height:auto;vertical-align:-0.299em"> 和 <img class="inline-scan" src="../notation/p0581/m004.png" alt="原书行内记号" width="91" height="81" style="width:1.162em;height:auto;vertical-align:-0.286em"> 的值）求得 <img class="inline-scan" src="../../scans/p0581/i005.png" alt="原书行内记号" width="80" height="60" style="width:1.021em;height:auto;vertical-align:-0.268em"> 的值，等等。为了严格论证两个幂级数除以第三个幂级数的表达式 <img class="inline-scan" src="../../scans/p0581/i006.png" alt="原书行内记号" width="88" height="40" style="width:1.123em;height:auto;vertical-align:-0.026em">，必须研究

[![原书图文，第 556 页](../../scans/p0581/b006.png)](../../scans/p0581/b006.png)

形式计算幂级数 <a class="formula-context" data-focus="0.69497,0.24024,0.78580,0.71984" href="../../scans/p0581/b006.png" aria-label="在原书图中定位此式">见原式</a> 的收敛性。然而，我们

<a id="page-582"></a>

## 第 557 页

[原始扫描页](../../scans/p0582.png)

不再进一步使用该结果，仅陈述商级数确实在原点附近的某个区间内收敛。证明略去。

[![原书图文，第 557 页](../../scans/p0582/b001.png)](../../scans/p0582/b001.png)

### A.2 无穷级数与反常积分 {#chapter-07-s10}

无穷级数及其相关概念在广义积分理论中具有简单的应用和类比。

[![原书图文，第 557 页](../../scans/p0582/b002.png)](../../scans/p0582/b002.png)

积分 <img class="inline-scan" src="../notation/p0582/m001.png" alt="原书行内记号" width="109" height="80" style="width:1.295em;height:auto;vertical-align:-0.231em"> 第 <img class="inline-scan" src="../notation/p0582/m002.png" alt="原书行内记号" width="353" height="86" style="width:4.194em;height:auto;vertical-align:-0.302em"> 章 我们仅考虑收敛积分且积分区间为无穷区间的情况，例如一个

[![原书图文，第 557 页](../../scans/p0582/b003.png)](../../scans/p0582/b003.png)

<a class="formula-context" data-focus="0.28648,0.22795,0.43594,0.73805" href="../../scans/p0582/b003.png" aria-label="在原书图中定位此式">见原式</a> 形式的积分，若将积分区间分割为趋于 <img class="inline-scan" src="../notation/p0582/expr-5af71325b6ea20.png" alt="原书行内公式" width="174" height="68" style="width:2.067em;height:auto;vertical-align:-0.158em"> 的数列 <img class="inline-scan" src="../../scans/p0582/i002.png" alt="原书行内记号" width="517" height="76" style="width:6.143em;height:auto;vertical-align:-0.178em">，则可将反常积分写成如下形式

[![原书图文，第 557 页](../../scans/p0582/b004.png)](../../scans/p0582/b004.png)

其中我们无穷级数的每一项都是一个积分；

[![原书图文，第 557 页](../../scans/p0582/b005.png)](../../scans/p0582/b005.png)

如此等等。无论我们如何选择点 <img class="inline-scan" src="../notation/p0582/m003.png" alt="原书行内记号" width="89" height="62" style="width:1.057em;height:auto;vertical-align:-0.301em">，这一结论均成立。因此，我们可以以多种方式将收敛型反常积分的概念与无穷级数的概念联系起来。

选择点 <img class="inline-scan" src="../../scans/p0582/i009.png" alt="原书行内记号" width="67" height="63" style="width:0.796em;height:auto;vertical-align:-0.261em"> 的方式特别方便，使得被积函数在每一个子区间内不改变符号。

[![原书图文，第 557 页](../../scans/p0582/b006.png)](../../scans/p0582/b006.png)

级数！若如此，则对应于我们函数绝对值的积分，

[![原书图文，第 557 页](../../scans/p0582/b007.png)](../../scans/p0582/b007.png)

因此，我们自然地引出如下概念：一个广义积分 <a class="formula-context" data-focus="0.11239,0.12669,0.29444,0.37481" href="../../scans/p0582/b008.png" aria-label="在原书图中定位此式">见原式</a> 称为 <img class="inline-scan" src="../notation/p0582/expr-cfb3bc846c44d1.png" alt="原书行内公式" width="191" height="64" style="width:2.315em;height:auto;vertical-align:-0.028em"> 绝对收敛，如果积分

[![原书图文，第 557 页](../../scans/p0582/b008.png)](../../scans/p0582/b008.png)

<img class="inline-scan" src="../notation/p0582/m004.png" alt="原书行内记号" width="300" height="87" style="width:3.564em;height:auto;vertical-align:-0.277em"> 收敛。否则，如果我们的积分在某种意义上存在，我们称其为条件收敛。

前面考虑过的某些积分 <img class="inline-scan" src="../notation/p0582/m005.png" alt="原书行内记号" width="283" height="86" style="width:3.362em;height:auto;vertical-align:-0.289em"> 至 <img class="inline-scan" src="../notation/p0582/m006.png" alt="原书行内记号" width="167" height="82" style="width:1.984em;height:auto;vertical-align:-0.218em">，例如

[![原书图文，第 557 页](../../scans/p0582/b009.png)](../../scans/p0582/b009.png)

绝对收敛。

<a id="page-583"></a>

## 第 558 页

[原始扫描页](../../scans/p0583.png)

另一方面，重要的“狄利克雷”积分

[![原书图文，第 558 页](../../scans/p0583/b001.png)](../../scans/p0583/b001.png)

在 [第 309 页](chapter-03.md#page-334)， 页上研究的是条件收敛积分的典型例子。收敛的最简单证明是将其归约为一个

[![原书图文，第 558 页](../../scans/p0583/b002.png)](../../scans/p0583/b002.png)

绝对收敛的积分：我们写出 <a class="formula-context" data-focus="0.66922,0.00263,0.98760,0.99252" href="../../scans/p0583/b002.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../../scans/p0583/i002.png" alt="原书行内记号" width="375" height="84" style="width:4.592em;height:auto;vertical-align:-0.233em"> 并利用分部积分，将 <img class="inline-scan" src="../../scans/p0583/i003.png" alt="原书行内记号" width="45" height="60" style="width:0.551em;height:auto;vertical-align:-0.024em"> 转化为绝对收敛的形式。

[![原书图文，第 558 页](../../scans/p0583/b003.png)](../../scans/p0583/b003.png)

（注意：新的被积函数在 <img class="inline-scan" src="../../scans/p0583/i004.png" alt="原书行内记号" width="208" height="61" style="width:2.543em;height:auto;vertical-align:-0.024em"> 处连续地趋于极限 <img class="inline-scan" src="../notation/p0583/m001.png" alt="原书行内记号" width="39" height="80" style="width:0.478em;height:auto;vertical-align:-0.225em">，且在 <img class="inline-scan" src="../notation/p0583/m003.png" alt="原书行内记号" width="298" height="81" style="width:3.645em;height:auto;vertical-align:-0.237em"> 处以 <img class="inline-scan" src="../notation/p0583/m002.png" alt="原书行内记号" width="110" height="61" style="width:1.346em;height:auto;vertical-align:0.007em"> 的阶趋于零。）

[![原书图文，第 558 页](../../scans/p0583/b004.png)](../../scans/p0583/b004.png)

* 收敛性还有另一种证明。把从 0 到 A 的区间用点 x<sub>ν</sub> = νπ（ν = 0, 1, 2, …, μ<sub>A</sub>）分割，其中 μ<sub>A</sub> 是满足 μ<sub>A</sub>π ≤ A 的最大整数。这样就把积分分成了若干项，每项形如

[![原书图文，第 558 页](../../scans/p0583/b005.png)](../../scans/p0583/b005.png)

对于 <img class="inline-scan" src="../notation/p0583/expr-731ad8a070f442.png" alt="原书行内公式" width="307" height="75" style="width:3.759em;height:auto;vertical-align:-0.176em">……，以及一个形如 <img class="inline-scan" src="../../scans/p0583/i006.png" alt="原书行内记号" width="102" height="79" style="width:1.248em;height:auto;vertical-align:-0.257em"> 的余项

[![原书图文，第 558 页](../../scans/p0583/b006.png)](../../scans/p0583/b006.png)

显然，量 <img class="inline-scan" src="../../scans/p0583/i007.png" alt="原书行内记号" width="67" height="66" style="width:0.820em;height:auto;vertical-align:-0.282em"> 的符号是交替的，因为 <img class="inline-scan" src="../notation/p0583/m011.png" alt="原书行内记号" width="164" height="65" style="width:2.008em;height:auto;vertical-align:-0.042em"> 在连续区间内交替为正和负。此外，<a class="formula-context" data-focus="0.01162,0.00821,0.19455,0.16134" href="../../scans/p0583/b007.png" aria-label="在原书图中定位此式">见原式</a> 在应用变换 <a class="formula-context" data-focus="0.70524,0.00821,0.86190,0.16134" href="../../scans/p0583/b007.png" aria-label="在原书图中定位此式">见原式</a> 后，我们有

[![原书图文，第 558 页](../../scans/p0583/b007.png)](../../scans/p0583/b007.png)

因此，由莱布尼茨判别法可知 <img class="inline-scan" src="../../scans/p0583/i009.png" alt="原书行内记号" width="124" height="88" style="width:1.518em;height:auto;vertical-align:-0.269em"> 收敛。此外，余项 <img class="inline-scan" src="../notation/p0583/m012.png" alt="原书行内记号" width="101" height="80" style="width:1.237em;height:auto;vertical-align:-0.238em"> 的绝对值

[![原书图文，第 558 页](../../scans/p0583/b008.png)](../../scans/p0583/b008.png)

<a id="page-584"></a>

## 第 559 页

[原始扫描页](../../scans/p0584.png)

[![原书图文，第 559 页](../../scans/p0584/b001.png)](../../scans/p0584/b001.png)

并且该式当 <img class="inline-scan" src="../notation/p0584/m002.png" alt="原书行内记号" width="56" height="62" style="width:0.659em;height:auto;vertical-align:-0.039em"> 增大时趋于 <img class="inline-scan" src="../notation/p0584/m001.png" alt="原书行内记号" width="44" height="62" style="width:0.518em;height:auto;vertical-align:-0.039em">。因此，若令 <img class="inline-scan" src="../../scans/p0584/i002.png" alt="原书行内记号" width="55" height="60" style="width:0.647em;height:auto;vertical-align:-0.012em"> 趋于 <img class="inline-scan" src="../../scans/p0584/i003.png" alt="原书行内记号" width="69" height="42" style="width:0.812em;height:auto;vertical-align:0.000em">，则在

[![原书图文，第 559 页](../../scans/p0584/b002.png)](../../scans/p0584/b002.png)

右端趋于极限 <img class="inline-scan" src="../../scans/p0584/i004.png" alt="原书行内记号" width="123" height="87" style="width:1.447em;height:auto;vertical-align:-0.259em">，因此积分收敛。但它不是绝对收敛的，因为 |a<sub>ν</sub>| > ∫<sub>(ν−1)π</sub><sup>νπ</sup> |sin x|/(νπ) dx = 2/(νπ)，由此可知 <img class="inline-scan" src="../notation/p0584/expr-3ec626c12496a3.png" alt="原书行内公式" width="205" height="95" style="width:2.412em;height:auto;vertical-align:-0.264em"> 发散。

[![原书图文，第 559 页](../../scans/p0584/b003.png)](../../scans/p0584/b003.png)

### A.3 无穷乘积 {#chapter-07-s11}

[![A.3 无穷乘积](../../scans/p0584/b004.png)](../../scans/p0584/b004.png)

[![原书图文，第 559 页](../../scans/p0584/b005.png)](../../scans/p0584/b005.png)

在本章引言 <img class="inline-scan" src="../../scans/p0584/i005.png" alt="原书行内记号" width="295" height="85" style="width:3.471em;height:auto;vertical-align:-0.271em"> 中，我们指出无穷级数仅是表示数或函数的一种方法，尽管这是一种特别重要的方法。作为另一种此类过程的例子，我们考虑无穷乘积。此处不给出证明。

在 [第 281 页](chapter-03.md#page-306) 中，我们遇到了华里斯乘积，

[![原书图文，第 559 页](../../scans/p0584/b006.png)](../../scans/p0584/b006.png)

其中，数 <img class="inline-scan" src="../../scans/p0584/i007.png" alt="原书行内记号" width="117" height="85" style="width:1.376em;height:auto;vertical-align:-0.235em"> 表示为“无穷乘积”。一般而言，由无穷乘积的值

[![原书图文，第 559 页](../../scans/p0584/b007.png)](../../scans/p0584/b007.png)

我们指的是“部分积”序列的极限。

[![原书图文，第 559 页](../../scans/p0584/b008.png)](../../scans/p0584/b008.png)

只要它存在。

因子 <img class="inline-scan" src="../notation/p0584/m004.png" alt="原书行内记号" width="481" height="62" style="width:5.659em;height:auto;vertical-align:-0.204em"> 当然也可以是变量 <img class="inline-scan" src="../notation/p0584/m005.png" alt="原书行内记号" width="62" height="45" style="width:0.729em;height:auto;vertical-align:-0.063em"> 的函数。一个特别有趣的例子是函数 <img class="inline-scan" src="../../scans/p0584/i010.png" alt="原书行内记号" width="181" height="74" style="width:2.129em;height:auto;vertical-align:-0.141em"> 的“无穷乘积”。

[![原书图文，第 559 页](../../scans/p0584/b009.png)](../../scans/p0584/b009.png)

我们将在第 <img class="inline-scan" src="../../scans/p0584/i011.png" alt="原书行内记号" width="393" height="84" style="width:4.624em;height:auto;vertical-align:-0.271em"> 节中得到这一结果。ζ 函数的无穷乘积在数论中有重要作用。为了沿用数论中通行的记法，这里把自变量记为 <img class="inline-scan" src="../../scans/p0584/i012.png" alt="原书行内记号" width="47" height="50" style="width:0.553em;height:auto;vertical-align:-0.141em">，并定义

<a id="page-585"></a>

## 第 560 页

[原始扫描页](../../scans/p0585.png)

黎曼的 zeta 函数，对于 <img class="inline-scan" src="../../scans/p0585/i001.png" alt="原书行内记号" width="201" height="67" style="width:2.461em;height:auto;vertical-align:-0.159em">，由表达式

[![原书图文，第 560 页](../../scans/p0585/b001.png)](../../scans/p0585/b001.png)

我们知道（第 <img class="inline-scan" src="../../scans/p0585/i002.png" alt="原书行内记号" width="384" height="79" style="width:4.702em;height:auto;vertical-align:-0.269em"> 节）：当 <img class="inline-scan" src="../../scans/p0585/i003.png" alt="原书行内记号" width="201" height="58" style="width:2.461em;height:auto;vertical-align:-0.073em"> 时，右侧级数收敛。若 <img class="inline-scan" src="../notation/p0585/m001.png" alt="原书行内记号" width="54" height="64" style="width:0.661em;height:auto;vertical-align:-0.274em"> 为任意大于 <img class="inline-scan" src="../notation/p0585/m002.png" alt="原书行内记号" width="55" height="75" style="width:0.673em;height:auto;vertical-align:-0.189em"> 的数，则我们得到方程

[![原书图文，第 560 页](../../scans/p0585/b002.png)](../../scans/p0585/b002.png)

将左边按公比为 <img class="inline-scan" src="../../scans/p0585/i004.png" alt="原书行内记号" width="128" height="75" style="width:1.567em;height:auto;vertical-align:-0.282em"> 的几何级数展开，若我们设想该级数对所有素数 <img class="inline-scan" src="../../scans/p0585/i005.png" alt="原书行内记号" width="425" height="59" style="width:5.204em;height:auto;vertical-align:-0.245em"> 按大小递增顺序写出，并将由此形成的所有等式 <img class="inline-scan" src="../../scans/p0585/i007.png" alt="原书行内记号" width="281" height="82" style="width:3.441em;height:auto;vertical-align:-0.318em"> 相乘，则在左边得到一个形如……的乘积。

[![原书图文，第 560 页](../../scans/p0585/b003.png)](../../scans/p0585/b003.png)

在不停止以论证过程的情况下，我们将方程右边的级数相乘；我们得到一个项的和。

[![原书图文，第 560 页](../../scans/p0585/b004.png)](../../scans/p0585/b004.png)

其中 <img class="inline-scan" src="../notation/p0585/expr-d09940eaf39e72.png" alt="原书行内公式" width="308" height="83" style="width:3.771em;height:auto;vertical-align:-0.299em"> … 为任意非负整数；此外，我们记得，根据一个初等定理，每一个整数 <img class="inline-scan" src="../../scans/p0585/i008.png" alt="原书行内记号" width="182" height="58" style="width:2.229em;height:auto;vertical-align:-0.049em"> 都可以唯一地表示为

[![原书图文，第 560 页](../../scans/p0585/b005.png)](../../scans/p0585/b005.png)

一种方式是将不同素数 <img class="inline-scan" src="../notation/p0585/expr-fc0d3227cc1ee5.png" alt="原书行内公式" width="851" height="90" style="width:10.420em;height:auto;vertical-align:-0.335em"> 的幂相乘。因此，我们 <img class="inline-scan" src="../../scans/p0585/i009.png" alt="原书行内记号" width="128" height="69" style="width:1.567em;height:auto;vertical-align:-0.135em"> 右边的乘积再次是函数 <img class="inline-scan" src="../../scans/p0585/i010.png" alt="原书行内记号" width="123" height="77" style="width:1.506em;height:auto;vertical-align:-0.269em">，从而我们得到欧拉著名的“乘积形式”。

[![原书图文，第 560 页](../../scans/p0585/b006.png)](../../scans/p0585/b006.png)

这种“乘积形式”，其推导在此仅作了简要概述，实际上是将黎曼ζ函数表示为无穷乘积，因为素数的个数是无限的。

在无穷乘积的一般理论中，通常排除乘积 <img class="inline-scan" src="../../scans/p0585/i011.png" alt="原书行内记号" width="399" height="62" style="width:4.886em;height:auto;vertical-align:-0.294em"> 的极限为零的情况。因此，它是

[![原书图文，第 560 页](../../scans/p0585/b007.png)](../../scans/p0585/b007.png)

特别重要的是，因子 <img class="inline-scan" src="../notation/p0585/m003.png" alt="原书行内记号" width="88" height="62" style="width:1.078em;height:auto;vertical-align:-0.261em"> 均不应为零。为了使乘积收敛，因子 <img class="inline-scan" src="../notation/p0585/m004.png" alt="原书行内记号" width="76" height="62" style="width:0.887em;height:auto;vertical-align:-0.250em"> 必须相应地随着 <img class="inline-scan" src="../notation/p0585/m006.png" alt="原书行内记号" width="41" height="43" style="width:0.502em;height:auto;vertical-align:-0.017em"> 的增加而趋于 <img class="inline-scan" src="../notation/p0585/m005.png" alt="原书行内记号" width="25" height="61" style="width:0.306em;height:auto;vertical-align:-0.005em">。既然必要时可以省略有限个因子（这与收敛性问题无关），我们可以假设 <img class="inline-scan" src="../../scans/p0585/i013.png" alt="原书行内记号" width="260" height="78" style="width:3.184em;height:auto;vertical-align:-0.208em">。以下适用于本例的一个几乎平凡的定理：

级数收敛的充分必要条件是

[![原书图文，第 560 页](../../scans/p0585/b008.png)](../../scans/p0585/b008.png)

乘积 <a class="formula-context" data-focus="0.12578,0.13914,0.20530,0.41597" href="../../scans/p0585/b008.png" aria-label="在原书图中定位此式">见原式</a>，其中 <a class="formula-context" data-focus="0.30731,0.13914,0.40726,0.41597" href="../../scans/p0585/b008.png" aria-label="在原书图中定位此式">见原式</a> 表示级数 <a class="formula-context" data-focus="0.63702,0.13914,0.74995,0.41597" href="../../scans/p0585/b008.png" aria-label="在原书图中定位此式">见原式</a> 收敛。

对于该级数的部分和 <img class="inline-scan" src="../notation/p0585/m007.png" alt="原书行内记号" width="978" height="94" style="width:11.976em;height:auto;vertical-align:-0.310em"> 将趋于

<a id="page-586"></a>

## 第 561 页

[原始扫描页](../../scans/p0586.png)

当且仅当部分积 <img class="inline-scan" src="../notation/p0586/m001.png" alt="原书行内记号" width="374" height="66" style="width:4.675em;height:auto;vertical-align:-0.279em"> 具有正极限，从而由对数函数的连续性推得。

在研究收敛性时，通常适用如下充分条件：<img class="inline-scan" src="../notation/p0586/expr-a034a17e2f96e7.png" alt="原书行内公式" width="457" height="85" style="width:5.677em;height:auto;vertical-align:-0.303em"> 其中，乘积

[![原书图文，第 561 页](../../scans/p0586/b001.png)](../../scans/p0586/b001.png)

收敛，如果级数

[![原书图文，第 561 页](../../scans/p0586/b002.png)](../../scans/p0586/b002.png)

收敛，且因子 <a class="formula-context" data-focus="0.35101,0.71913,0.46573,0.98533" href="../../scans/p0586/b002.png" aria-label="在原书图中定位此式">见原式</a> 不为零。在证明中，若必要，在删去有限个因子之后，可设每个 |Xv| <img class="inline-scan" src="../notation/p0586/expr-ebd27460795901.png" alt="原书行内公式" width="155" height="79" style="width:1.938em;height:auto;vertical-align:-0.167em">。此时我们有 <a class="formula-context" data-focus="0.37855,0.02350,0.41528,0.50591" href="../../scans/p0586/b003.png" aria-label="在原书图中定位此式">见原式</a> |Xv| <img class="inline-scan" src="../notation/p0586/expr-cad11be1532c16.png" alt="原书行内公式" width="157" height="80" style="width:1.963em;height:auto;vertical-align:-0.179em">。由中值定理

[![原书图文，第 561 页](../../scans/p0586/b003.png)](../../scans/p0586/b003.png)

因此

[![|log(1 + α_ν)| = |α_ν/(1 + θα_ν)| ≤ |α_ν|/(1 − |α_ν|) ≤ 2|α_ν|](../scans/zh-reviewed/e586-estimate.png)](../scans/zh-reviewed/e586-estimate.png)

[![原书图文，第 561 页](../../scans/p0586/b004.png)](../../scans/p0586/b004.png)

于是由级数 <img class="inline-scan" src="../scans/zh-reviewed/e586-sum-moduli.png" alt="从 ν = 1 到 ∞ 对 |α_ν| 求和" style="width:2.805em;height:auto;vertical-align:middle"> 收敛，可知级数 <img class="inline-scan" src="../scans/zh-reviewed/e586-sum-logs.png" alt="从 ν = 1 到 ∞ 对 log(1 + α_ν) 求和" style="width:6.646em;height:auto;vertical-align:middle"> 也收敛。

由我们的判别式可知，上述关于 <img class="inline-scan" src="../../scans/p0586/i003.png" alt="原书行内记号" width="199" height="57" style="width:2.488em;height:auto;vertical-align:-0.013em"> 的无穷乘积 <img class="inline-scan" src="../../scans/p0586/i002.png" alt="原书行内记号" width="124" height="72" style="width:1.550em;height:auto;vertical-align:-0.175em"> 对所有 <img class="inline-scan" src="../../scans/p0586/i004.png" alt="原书行内记号" width="40" height="35" style="width:0.500em;height:auto;vertical-align:0.013em"> 的值均收敛，除了 <img class="inline-scan" src="../notation/p0586/m002.png" alt="原书行内记号" width="539" height="70" style="width:6.738em;height:auto;vertical-align:-0.193em">……，此时乘积中的因子为零。至于黎曼 <img class="inline-scan" src="../notation/p0586/m003.png" alt="原书行内记号" width="347" height="70" style="width:4.338em;height:auto;vertical-align:-0.168em"> 在 <img class="inline-scan" src="../notation/p0586/m004.png" alt="原书行内记号" width="203" height="79" style="width:2.538em;height:auto;vertical-align:-0.305em"> 和 <img class="inline-scan" src="../../scans/p0586/i007.png" alt="原书行内记号" width="177" height="58" style="width:2.213em;height:auto;vertical-align:-0.025em"> 的情形，我们很容易发现

[![原书图文，第 561 页](../../scans/p0586/b005.png)](../../scans/p0586/b005.png)

现在，如果令 <img class="inline-scan" src="../notation/p0586/expr-11b191e614b772.png" alt="原书行内公式" width="50" height="62" style="width:0.625em;height:auto;vertical-align:-0.305em"> 取所有素数，则级数 <a class="formula-context" data-focus="0.66838,0.48379,0.71948,0.62643" href="../../scans/p0586/b005.png" aria-label="在原书图中定位此式">见原式</a> 必须收敛，因为其各项仅构成收敛级数 <a class="formula-context" data-focus="0.67121,0.78096,0.75021,0.92361" href="../../scans/p0586/b005.png" aria-label="在原书图中定位此式">见原式</a> 的一部分。因此，当 <img class="inline-scan" src="../notation/p0586/m006.png" alt="原书行内记号" width="176" height="59" style="width:2.200em;height:auto;vertical-align:-0.068em"> 成立时，<img class="inline-scan" src="../notation/p0586/m005.png" alt="原书行内记号" width="265" height="81" style="width:3.313em;height:auto;vertical-align:-0.293em"> 中乘积的收敛性得证。由级数 <img class="inline-scan" src="../notation/p0586/m007.png" alt="原书行内记号" width="107" height="72" style="width:1.338em;height:auto;vertical-align:-0.168em"> 在 <img class="inline-scan" src="../notation/p0586/m008.png" alt="原书行内记号" width="178" height="57" style="width:2.225em;height:auto;vertical-align:-0.018em"> 处（即调和级数）发散这一事实，我们可以得出一个惊人的结论：素数倒数级数，即级数

[![原书图文，第 561 页](../../scans/p0586/b006.png)](../../scans/p0586/b006.png)

发散。顺便说一句，这表明素数的个数是无限的。事实上，如果素数倒数级数收敛，那么级数

<a id="page-587"></a>

## 第 562 页

[原始扫描页](../../scans/p0587.png)

带有项的

[![原书图文，第 562 页](../../scans/p0587/b001.png)](../../scans/p0587/b001.png)

是可收敛的，因为 <img class="inline-scan" src="../notation/p0587/m001.png" alt="原书行内记号" width="234" height="79" style="width:3.019em;height:auto;vertical-align:-0.289em"> 且

[![原书图文，第 562 页](../../scans/p0587/b002.png)](../../scans/p0587/b002.png)

因此，根据我们的判别法，无穷乘积

[![原书图文，第 562 页](../../scans/p0587/b003.png)](../../scans/p0587/b003.png)

将是收敛的；但这样一来，调和级数也将收敛，这是不可能的。

### A.4 与伯努利数有关的级数 {#chapter-07-s12}

[![A.4 与伯努利数有关的级数](../../scans/p0587/b004.png)](../../scans/p0587/b004.png)

迄今为止，我们尚未为某些初等函数给出幂级数展开式，例如 <img class="inline-scan" src="../../scans/p0587/i002.png" alt="原书行内记号" width="180" height="49" style="width:2.323em;height:auto;vertical-align:-0.026em">。原因是其中出现的数值系数并非具有简单的形式。我们可以将这些系数，以及若干其他函数级数中的系数，用所谓的伯努利数来表示。这些是奇特的有理数，具有某种隐蔽的生成规律，并在分析学的许多部分中出现。

获得它们的最简单方法是展开函数

[![原书图文，第 562 页](../../scans/p0587/b005.png)](../../scans/p0587/b005.png)

在一个形式为 [[M]] 的形式幂级数中

[![原书图文，第 562 页](../../scans/p0587/b006.png)](../../scans/p0587/b006.png)

如果我们将此方程写成如下形式

[![原书图文，第 562 页](../../scans/p0587/b007.png)](../../scans/p0587/b007.png)

并将 <img class="inline-scan" src="../notation/p0587/m002.png" alt="原书行内记号" width="232" height="70" style="width:2.994em;height:auto;vertical-align:-0.172em"> 的幂级数代入右侧，我们便得到关于 <img class="inline-scan" src="../notation/p0587/m003.png" alt="原书行内记号" width="143" height="73" style="width:1.845em;height:auto;vertical-align:-0.146em"> 的一个递推关系式。

[![原书图文，第 562 页](../../scans/p0587/b008.png)](../../scans/p0587/b008.png)

<a id="page-588"></a>

## 第 563 页

[原始扫描页](../../scans/p0588.png)

对于 <img class="inline-scan" src="../notation/p0588/m001.png" alt="原书行内记号" width="505" height="83" style="width:6.516em;height:auto;vertical-align:-0.263em">，可以依次容易地计算出 <img class="inline-scan" src="../../scans/p0588/i002.png" alt="原书行内记号" width="111" height="78" style="width:1.432em;height:auto;vertical-align:-0.181em">。这些有理数称为伯努利数。¹ 它们是理性的，因为在它们的构造中只涉及有理运算；正如我们很容易看出，除了 <img class="inline-scan" src="../../scans/p0588/i004.png" alt="原书行内记号" width="205" height="58" style="width:2.645em;height:auto;vertical-align:-0.013em"> 以外的所有奇数下标处它们都为零。前几个是

[![原书图文，第 563 页](../../scans/p0588/b001.png)](../../scans/p0588/b001.png)

我们必须满足于对这些问题中这些数如何参与幂级数的一简要提示。首先，利用变换

[![原书图文，第 563 页](../../scans/p0588/b002.png)](../../scans/p0588/b002.png)

得到

[![原书图文，第 563 页](../../scans/p0588/b003.png)](../../scans/p0588/b003.png)

（该公式证明了：当 <a class="formula-context" data-focus="0.56777,0.73515,0.64696,0.98856" href="../../scans/p0588/b003.png" aria-label="在原书图中定位此式">见原式</a> 满足 <a class="formula-context" data-focus="0.36923,0.73515,0.51077,0.98856" href="../../scans/p0588/b003.png" aria-label="在原书图中定位此式">见原式</a> 时，<img class="inline-scan" src="../notation/p0588/expr-e670d9d0746f5b.png" alt="原书行内公式" width="444" height="79" style="width:5.729em;height:auto;vertical-align:-0.172em"> 是 <img class="inline-scan" src="../notation/p0588/m002.png" alt="原书行内记号" width="86" height="71" style="width:1.110em;height:auto;vertical-align:-0.211em"> 的偶函数。）如果我们把 <img class="inline-scan" src="../notation/p0588/m003.png" alt="原书行内记号" width="43" height="38" style="width:0.555em;height:auto;vertical-align:-0.005em"> 替换为 <img class="inline-scan" src="../notation/p0588/m004.png" alt="原书行内记号" width="96" height="69" style="width:1.239em;height:auto;vertical-align:-0.199em">，我们就得到级数

[![原书图文，第 563 页](../../scans/p0588/b004.png)](../../scans/p0588/b004.png)

有效，正如可以证明的那样，对于 <img class="inline-scan" src="../../scans/p0588/i008.png" alt="原书行内记号" width="254" height="69" style="width:3.277em;height:auto;vertical-align:-0.168em">，由此，通过将 <img class="inline-scan" src="../notation/p0588/m005.png" alt="原书行内记号" width="42" height="38" style="width:0.542em;height:auto;vertical-align:0.060em"> 替换为 <img class="inline-scan" src="../notation/p0588/m006.png" alt="原书行内记号" width="141" height="66" style="width:1.819em;height:auto;vertical-align:-0.107em">，我们

[![原书图文，第 563 页](../../scans/p0588/b005.png)](../../scans/p0588/b005.png)

借助方程 <img class="inline-scan" src="../notation/p0588/m007.png" alt="原书行内记号" width="826" height="59" style="width:10.658em;height:auto;vertical-align:-0.070em">，我们现在得到如下结果：它适用于 <img class="inline-scan" src="../notation/p0588/expr-46eddde09c9f09.png" alt="原书行内公式" width="258" height="143" style="width:3.329em;height:auto;vertical-align:-0.612em">。关于更多信息，请参阅第 <img class="inline-scan" src="../../scans/p0588/i010.png" alt="原书行内记号" width="31" height="56" style="width:0.400em;height:auto;vertical-align:0.013em"> 章以及更多

[![原书图文，第 563 页](../../scans/p0588/b006.png)](../../scans/p0588/b006.png)

详尽的专著。2 <img class="inline-scan" src="../../scans/p0588/i011.png" alt="原书行内记号" width="21" height="30" style="width:0.300em;height:auto;vertical-align:0.300em"> 在稍有不同的记号下 <img class="inline-scan" src="../../scans/p0588/i012.png" alt="原书行内记号" width="244" height="74" style="width:3.486em;height:auto;vertical-align:-0.329em">，基本公式将被写成

[![原书图文，第 563 页](../../scans/p0588/b007.png)](../../scans/p0588/b007.png)

<img class="inline-scan" src="../../scans/p0588/i013.png" alt="原书行内记号" width="21" height="30" style="width:0.304em;height:auto;vertical-align:0.260em"> 例如可参阅 K. Knopp 的《无穷级数理论与应用》，第 183 页，Blackie &amp; Son, Ltd., 1928；另见 K. Knopp 的《无穷数列与级数》，Dover

[![原书图文，第 563 页](../../scans/p0588/b008.png)](../../scans/p0588/b008.png)

<a id="page-589"></a>

## 第 564 页

[原始扫描页](../../scans/p0589.png)

[![原书图文，第 564 页](../../scans/p0589/b001.png)](../../scans/p0589/b001.png)

### 习题 {#chapter-07-s13}

[![习题](../../scans/p0589/b002.png)](../../scans/p0589/b002.png)

第 7.1 节，第 511 页 1. 证明

[![原书图文，第 564 页](../../scans/p0589/b003.png)](../../scans/p0589/b003.png)

<img class="inline-scan" src="../notation/p0589/expr-87a9ee789bf336.png" alt="原书行内公式" width="95" height="69" style="width:1.267em;height:auto;vertical-align:-0.205em"> 习题 <a class="formula-context" data-focus="0.19393,0.76397,0.32070,0.91031" href="../../scans/p0589/b003.png" aria-label="在原书图中定位此式">见原式</a>，并利用该结果证明 <a class="formula-context" data-focus="0.68558,0.76397,0.74519,0.91031" href="../../scans/p0589/b003.png" aria-label="在原书图中定位此式">见原式</a> 收敛。

<img class="inline-scan" src="../../scans/p0589/i001.png" alt="原书行内记号" width="58" height="56" style="width:0.773em;height:auto;vertical-align:-0.067em"> 利用问题 <img class="inline-scan" src="../../scans/p0589/i002.png" alt="原书行内记号" width="22" height="54" style="width:0.293em;height:auto;vertical-align:0.000em"> 的结果，求出……的上界和下界。

[![原书图文，第 564 页](../../scans/p0589/b004.png)](../../scans/p0589/b004.png)

3. 证明 <a class="formula-context" data-focus="0.22899,0.11342,0.34769,0.14949" href="../../scans/p0589/b004.png" aria-label="在原书图中定位此式">见原式</a>。4. 对于 <img class="inline-scan" src="../notation/p0589/expr-2705dc0322e101.png" alt="原书行内公式" width="38" height="35" style="width:0.507em;height:auto;vertical-align:-0.045em"> 的哪些值，级数 <a class="formula-context" data-focus="0.53880,0.19882,0.80314,0.23469" href="../../scans/p0589/b004.png" aria-label="在原书图中定位此式">见原式</a> ... 收敛？

5. 证明：若 <a class="formula-context" data-focus="0.26087,0.28890,0.32709,0.32477" href="../../scans/p0589/b004.png" aria-label="在原书图中定位此式">见原式</a> 收敛，且 <a class="formula-context" data-focus="0.54294,0.28890,0.74076,0.32477" href="../../scans/p0589/b004.png" aria-label="在原书图中定位此式">见原式</a> ... <img class="inline-scan" src="../notation/p0589/expr-e6a850d96d0e42.png" alt="原书行内公式" width="170" height="65" style="width:2.267em;height:auto;vertical-align:-0.192em">，则它也收敛，且其极限为 <a class="formula-context" data-focus="0.32892,0.45473,0.39778,0.49060" href="../../scans/p0589/b004.png" aria-label="在原书图中定位此式">见原式</a>。

6. 级数 <a class="formula-context" data-focus="0.24346,0.54879,0.53880,0.58466" href="../../scans/p0589/b004.png" aria-label="在原书图中定位此式">见原式</a> 是否收敛？

7. 级数 <a class="formula-context" data-focus="0.24285,0.64681,0.44210,0.68268" href="../../scans/p0589/b004.png" aria-label="在原书图中定位此式">见原式</a> 是否收敛？

8.证明：若 <a class="formula-context" data-focus="0.25305,0.74167,0.33165,0.77754" href="../../scans/p0589/b004.png" aria-label="在原书图中定位此式">见原式</a> 收敛，则 <a class="formula-context" data-focus="0.59329,0.74167,0.66114,0.77754" href="../../scans/p0589/b004.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0589/m001.png" alt="原书行内记号" width="187" height="72" style="width:2.493em;height:auto;vertical-align:-0.245em"> 亦收敛。如果 <img class="inline-scan" src="../notation/p0589/m002.png" alt="原书行内记号" width="72" height="53" style="width:0.960em;height:auto;vertical-align:-0.245em"> 是项为正的单增数列，当 <a class="formula-context" data-focus="0.02488,0.86442,0.11454,0.90029" href="../../scans/p0589/b004.png" aria-label="在原书图中定位此式">见原式</a> 数列 <a class="formula-context" data-focus="0.20087,0.86442,0.48499,0.90029" href="../../scans/p0589/b004.png" aria-label="在原书图中定位此式">见原式</a> … 收敛时。

<img class="inline-scan" src="../notation/p0589/expr-71bf96575b279a.png" alt="原书行内公式" width="87" height="71" style="width:1.160em;height:auto;vertical-align:-0.245em"> 给出一个单调递减数列的例子，该数列满足 <a class="formula-context" data-focus="0.84857,0.92740,0.96146,0.96327" href="../../scans/p0589/b004.png" aria-label="在原书图中定位此式">见原式</a>，但其级数发散。

<img class="inline-scan" src="../../scans/p0589/i003.png" alt="原书行内记号" width="81" height="70" style="width:1.080em;height:auto;vertical-align:-0.240em"> 证明：若允许递减数列，则即使 <a class="formula-context" data-focus="0.46684,0.00000,0.61203,0.18450" href="../../scans/p0589/b005.png" aria-label="在原书图中定位此式">见原式</a> 成立，仍有可能得到收敛的级数。

[![原书图文，第 564 页](../../scans/p0589/b005.png)](../../scans/p0589/b005.png)

10. 若级数 <a class="formula-context" data-focus="0.25852,0.48312,0.32716,0.68357" href="../../scans/p0589/b005.png" aria-label="在原书图中定位此式">见原式</a> 的各项为正且递减，则该级数收敛，则

<a id="page-590"></a>

## 第 565 页

[原始扫描页](../../scans/p0590.png)

**11.** 证明级数 ∑<sub>ν=1</sub><sup>∞</sup> sin(π/ν) 发散。

**12.** 证明：如果 ∑a<sub>ν</sub> 收敛，且 b₁, b₂, b₃, … 是有界的单调数列，那么 ∑a<sub>ν</sub>b<sub>ν</sub> 收敛。进一步证明，若 S = ∑a<sub>ν</sub>b<sub>ν</sub>，且 ∑a<sub>ν</sub> ≤ M，则 |S| ≤ Mb₁。

**13.** 如果下列级数收敛，就称数列 {aₙ} 具有**有界变差**。

[![从 i = 1 到无穷大对相邻两项之差的绝对值求和](../scans/zh-reviewed/590-variation.png)](../scans/zh-reviewed/590-variation.png)

(a) 证明具有有界变差的数列 {aₙ} 必收敛。

(b) 举出一个发散的无穷级数 ∑aᵢ，使其各项 aᵢ 构成的数列具有有界变差。

(c) 证明戴德金对阿贝尔收敛判别法（见第 515 页）所作的如下推广：若级数 ∑aᵢ 的部分和在有限的界之间振荡，且 {pᵢ} 是一个具有有界变差、收敛于零的数列，则级数 ∑aᵢpᵢ 收敛。

(d) 证明对于任意给定的实数 x，下列两个无穷级数都收敛。

[![第 13(d) 题：分别以 sin(nx) 和 cos(nx) 为分子的两个交错级数，分母均为 log n](../scans/zh-reviewed/590-trig-log.png)](../scans/zh-reviewed/590-trig-log.png)

**14.** 讨论下列六个级数的敛散性。

[![第 14 题 (a) 至 (c)：分子分别为 (−1)^ν、(−1)^ν cos(θ/ν)、cos(νθ)，分母均为 ν](../scans/zh-reviewed/590-six-a-c.png)](../scans/zh-reviewed/590-six-a-c.png)

[![第 14 题 (d) 至 (f)：分子分别为 sin(νθ)、(−1)^ν cos(νθ)、(−1)^ν sin(νθ)，分母均为 ν](../scans/zh-reviewed/590-six-d-f.png)](../scans/zh-reviewed/590-six-d-f.png)

**15.** 级数 1 − ½ + ⅓ − ¼ + ⅕ − ⅙ + ⋯ 的和为 log 2。求下列两种重排所得级数的和。

[![第 15 题的两种重排，第一种依次取一项正项、两项负项，第二种依次取三项正项、三项负项](../scans/zh-reviewed/590-rearrange.png)](../scans/zh-reviewed/590-rearrange.png)

**16.** 判断下列两个级数收敛还是发散。

[![第 16 题的两个级数，均连续取两个正项再取一个负项，第二个级数中负项的分子为 2](../scans/zh-reviewed/590-two-series.png)](../scans/zh-reviewed/590-two-series.png)

**第 7.2 节（第 520 页）**

**1.** 证明级数 ∑<sub>ν=2</sub><sup>∞</sup> 1/[ν(log ν)<sup>α</sup>] 在 α > 1 时收敛，在 α ≤ 1 时发散。

<a id="page-591"></a>

## 第 566 页

[原始扫描页](../../scans/p0591.png)

[![原书图文，第 566 页](../../scans/p0591/b001.png)](../../scans/p0591/b001.png)

2.证明：当 <a class="formula-context" data-focus="0.29483,0.10491,0.42349,0.27521" href="../../scans/p0591/b001.png" aria-label="在原书图中定位此式">见原式</a> 时，级数 <img class="inline-scan" src="../notation/p0591/expr-018bdcce003344.png" alt="原书行内公式" width="184" height="60" style="width:2.140em;height:auto;vertical-align:-0.015em"> 收敛，而当 <img class="inline-scan" src="../notation/p0591/m001.png" alt="原书行内记号" width="59" height="58" style="width:0.770em;height:auto;vertical-align:-0.030em"> 时发散。证明：若 <img class="inline-scan" src="../notation/p0591/m002.png" alt="原书行内记号" width="40" height="39" style="width:0.522em;height:auto;vertical-align:-0.017em"> 为任意大于 <img class="inline-scan" src="../notation/p0591/m003.png" alt="原书行内记号" width="26" height="58" style="width:0.339em;height:auto;vertical-align:-0.043em"> 的整数，且 <img class="inline-scan" src="../notation/p0591/m004.png" alt="原书行内记号" width="100" height="72" style="width:1.304em;height:auto;vertical-align:-0.253em"> 定义如下：

<a class="formula-context" data-focus="0.28863,0.02854,0.36838,0.10054" href="../../scans/p0591/b002.png" aria-label="在原书图中定位此式">见原式</a> 若 <a class="formula-context" data-focus="0.40831,0.02854,0.42281,0.10054" href="../../scans/p0591/b002.png" aria-label="在原书图中定位此式">见原式</a> 不是 <img class="inline-scan" src="../notation/p0591/expr-f56ca9eb77d2f0.png" alt="原书行内公式" width="50" height="52" style="width:0.732em;height:auto;vertical-align:-0.152em"> <a class="formula-context" data-focus="0.26201,0.08905,0.47991,0.16982" href="../../scans/p0591/b002.png" aria-label="在原书图中定位此式">见原式</a> 的因子，则 <img class="inline-scan" src="../notation/p0591/expr-f941cdf2757f0a.png" alt="原书行内公式" width="40" height="40" style="width:0.522em;height:auto;vertical-align:-0.084em"> 是 <img class="inline-scan" src="../notation/p0591/expr-ad00856e56d52c.png" alt="原书行内公式" width="52" height="41" style="width:0.678em;height:auto;vertical-align:-0.097em"> 的因子。

[![原书图文，第 566 页](../../scans/p0591/b002.png)](../../scans/p0591/b002.png)

4. 证明级数 ∑<sub>ν=2</sub><sup>∞</sup> [log(ν + 1) − log ν]/(log ν)² 收敛。

5. 证明级数 ∑<sub>ν=1</sub><sup>∞</sup> (1 · 2 · 3 ⋯ ν)/[(α + 1)(α + 2) ⋯ (α + ν)] 当 α > 1 时收敛，而当 α ≤ 1 时发散。

*6. 与级数 ∑<sub>ν=1</sub><sup>∞</sup> 1/ν<sup>α</sup> 比较，证明下述判别法。

若对于某个与 <img class="inline-scan" src="../notation/p0591/expr-df0b83260070ff.png" alt="原书行内公式" width="59" height="52" style="width:0.770em;height:auto;vertical-align:-0.175em"> 无关的固定数 <img class="inline-scan" src="../notation/p0591/expr-2709df8f9f77e7.png" alt="原书行内公式" width="183" height="60" style="width:2.387em;height:auto;vertical-align:-0.071em">，当 <a class="formula-context" data-focus="0.10199,0.87746,0.31634,0.95823" href="../../scans/p0591/b002.png" aria-label="在原书图中定位此式">见原式</a> 成立时，对于每一个充分大的 <img class="inline-scan" src="../../scans/p0591/i002.png" alt="原书行内记号" width="55" height="48" style="width:0.717em;height:auto;vertical-align:-0.157em">，级数 <img class="inline-scan" src="../../scans/p0591/i003.png" alt="原书行内记号" width="112" height="74" style="width:1.461em;height:auto;vertical-align:-0.248em"> 绝对收敛；若

[![原书图文，第 566 页](../../scans/p0591/b003.png)](../../scans/p0591/b003.png)

<a class="formula-context" data-focus="0.15593,0.03483,0.25849,0.10849" href="../../scans/p0591/b003.png" aria-label="在原书图中定位此式">见原式</a> 对每一个充分大的 <img class="inline-scan" src="../notation/p0591/expr-5a76c4c73adade.png" alt="原书行内公式" width="39" height="40" style="width:0.509em;height:auto;vertical-align:-0.017em"> 和某个与 <img class="inline-scan" src="../notation/p0591/m008.png" alt="原书行内记号" width="56" height="52" style="width:0.730em;height:auto;vertical-align:-0.188em"> 无关的数 <img class="inline-scan" src="../notation/p0591/expr-f9ffe80dc2c10b.png" alt="原书行内公式" width="184" height="61" style="width:2.400em;height:auto;vertical-align:-0.043em">，级数 <img class="inline-scan" src="../notation/p0591/m009.png" alt="原书行内记号" width="115" height="76" style="width:1.500em;height:auto;vertical-align:-0.253em"> 不绝对收敛。

7. 证明级数 <a class="formula-context" data-focus="0.39726,0.27983,0.49650,0.35349" href="../../scans/p0591/b003.png" aria-label="在原书图中定位此式">见原式</a> 收敛。

<img class="inline-scan" src="../notation/p0591/m010.png" alt="原书行内记号" width="58" height="58" style="width:0.757em;height:auto;vertical-align:-0.043em"> 下列级数对 <img class="inline-scan" src="../notation/p0591/m011.png" alt="原书行内记号" width="40" height="35" style="width:0.522em;height:auto;vertical-align:0.009em"> 的哪些值收敛？

9. 通过与级数 <a class="formula-context" data-focus="0.47749,0.87864,0.56634,0.95230" href="../../scans/p0591/b003.png" aria-label="在原书图中定位此式">见原式</a> 的比较，证明以下判别法：

级数 <img class="inline-scan" src="../notation/p0591/m012.png" alt="原书行内记号" width="50" height="54" style="width:0.652em;height:auto;vertical-align:0.034em"> 收敛或发散，取决于

[![原书图文，第 566 页](../../scans/p0591/b004.png)](../../scans/p0591/b004.png)

大于 <img class="inline-scan" src="../notation/p0591/expr-f82b53fd7949ca.png" alt="原书行内公式" width="183" height="61" style="width:2.387em;height:auto;vertical-align:-0.084em"> 或小于 <a class="formula-context" data-focus="0.44262,0.70385,0.51188,0.97208" href="../../scans/p0591/b004.png" aria-label="在原书图中定位此式">见原式</a> 的每一个充分大的 <img class="inline-scan" src="../notation/p0591/expr-19f128d059d656.png" alt="原书行内公式" width="57" height="40" style="width:0.743em;height:auto;vertical-align:0.008em"> <img class="inline-scan" src="../../scans/p0591/i005.png" alt="原书行内记号" width="90" height="56" style="width:1.174em;height:auto;vertical-align:-0.065em">，从问题 <img class="inline-scan" src="../../scans/p0591/i007.png" alt="原书行内记号" width="55" height="56" style="width:0.717em;height:auto;vertical-align:0.000em"> <img class="inline-scan" src="../notation/p0591/m013.png" alt="原书行内记号" width="93" height="57" style="width:1.213em;height:auto;vertical-align:-0.058em"> 的判别法推导 <img class="inline-scan" src="../../scans/p0591/i006.png" alt="原书行内记号" width="104" height="58" style="width:1.357em;height:auto;vertical-align:-0.039em"> 根判别法。证明以下比较判别法：若正项级数 <img class="inline-scan" src="../notation/p0591/m014.png" alt="原书行内记号" width="114" height="75" style="width:1.487em;height:auto;vertical-align:-0.227em"> 收敛，且

[![原书图文，第 566 页](../../scans/p0591/b005.png)](../../scans/p0591/b005.png)

<a id="page-592"></a>

## 第 567 页

[原始扫描页](../../scans/p0592.png)

从某一项起，级数 <img class="inline-scan" src="../../scans/p0592/i001.png" alt="原书行内记号" width="113" height="74" style="width:1.443em;height:auto;vertical-align:-0.230em"> 绝对收敛；若 <img class="inline-scan" src="../../scans/p0592/i002.png" alt="原书行内记号" width="112" height="74" style="width:1.430em;height:auto;vertical-align:-0.230em"> 发散，则

[![原书图文，第 567 页](../../scans/p0592/b001.png)](../../scans/p0592/b001.png)

从某一项起，级数 <img class="inline-scan" src="../../scans/p0592/i003.png" alt="原书行内记号" width="114" height="74" style="width:1.455em;height:auto;vertical-align:-0.243em"> 不是绝对收敛的。

<img class="inline-scan" src="../notation/p0592/expr-638a58b47e677a.png" alt="原书行内公式" width="131" height="61" style="width:1.672em;height:auto;vertical-align:-0.030em"> 通过比较 <a class="formula-context" data-focus="0.28098,0.31206,0.42489,0.74927" href="../../scans/p0592/b002.png" aria-label="在原书图中定位此式">见原式</a> 证明“拉贝判别法”：

[![原书图文，第 567 页](../../scans/p0592/b002.png)](../../scans/p0592/b002.png)

取与 <i>n</i> 无关的某个 ε > 0。若对一切充分大的 <i>n</i>，量 <i>n</i>(|<i>a</i><sub><i>n</i></sub>|/|<i>a</i><sub><i>n</i>+1</sub>| − 1) 都大于 1 + ε，则级数 ∑|<i>a</i><sub>ν</sub>| 收敛；若该量都小于 1 − ε，则级数发散。

**13.** 与级数 ∑ 1/[ν(log ν)<sup>α</sup>] 比较，证明以下判别法：

[![原书图文，第 567 页](../../scans/p0592/b003.png)](../../scans/p0592/b003.png)

级数 <img class="inline-scan" src="../../scans/p0592/i005.png" alt="原书行内记号" width="170" height="75" style="width:2.170em;height:auto;vertical-align:-0.230em"> 的收敛或发散取决于

[![原书图文，第 567 页](../../scans/p0592/b004.png)](../../scans/p0592/b004.png)

大于 <img class="inline-scan" src="../notation/p0592/m004.png" alt="原书行内记号" width="182" height="62" style="width:2.323em;height:auto;vertical-align:-0.082em"> 或小于 <img class="inline-scan" src="../notation/p0592/m005.png" alt="原书行内记号" width="182" height="58" style="width:2.323em;height:auto;vertical-align:-0.044em"> 的每一个充分大的 <img class="inline-scan" src="../notation/p0592/m006.png" alt="原书行内记号" width="55" height="41" style="width:0.702em;height:auto;vertical-align:-0.044em"> <img class="inline-scan" src="../notation/p0592/m007.png" alt="原书行内记号" width="95" height="59" style="width:1.213em;height:auto;vertical-align:-0.044em"> 都成立。证明高斯判别法：

[![原书图文，第 567 页](../../scans/p0592/b005.png)](../../scans/p0592/b005.png)

如果……那么……<img class="inline-scan" src="../notation/p0592/expr-037cb12da5cd94.png" alt="原书行内公式" width="118" height="73" style="width:1.506em;height:auto;vertical-align:-0.158em">是有界的，并且<img class="inline-scan" src="../notation/p0592/expr-57db81305e24cd.png" alt="原书行内公式" width="181" height="60" style="width:2.311em;height:auto;vertical-align:-0.056em">与……无关<img class="inline-scan" src="../notation/p0592/expr-d450da57920938.png" alt="原书行内公式" width="58" height="52" style="width:0.740em;height:auto;vertical-align:-0.171em">的<img class="inline-scan" src="../notation/p0592/expr-72af7fdaafc491.png" alt="原书行内公式" width="167" height="71" style="width:2.132em;height:auto;vertical-align:-0.171em">收敛，如果<img class="inline-scan" src="../notation/p0592/m008.png" alt="原书行内记号" width="216" height="69" style="width:2.757em;height:auto;vertical-align:-0.133em">发散，如果<img class="inline-scan" src="../notation/p0592/m009.png" alt="原书行内记号" width="215" height="67" style="width:2.745em;height:auto;vertical-align:-0.146em">15.检验下列“超几何”级数的收敛性或发散性——第 7.4 节，第 529 页 1.序列 <a class="formula-context" data-focus="0.25298,0.94481,0.44872,1.00000" href="../../scans/p0592/b005.png" aria-label="在原书图中定位此式">见原式</a> ... 在区间 <img class="inline-scan" src="../notation/p0592/expr-ebe3c8c3a9be7b.png" alt="原书行内公式" width="340" height="65" style="width:4.340em;height:auto;vertical-align:-0.145em"> 上由方程定义

[![原书图文，第 567 页](../../scans/p0592/b006.png)](../../scans/p0592/b006.png)

<a id="page-593"></a>

## 第 568 页

[原始扫描页](../../scans/p0593.png)

(a) 证明该函数列在区间 0 ≤ x ≤ 1 上收敛，且极限函数连续。

*(b) 证明上述收敛是一致的。

*2. 设 f₀(x) 在区间 0 ≤ x ≤ a 上连续，按下式定义函数列 fₙ(x)。

[![原书图文，第 568 页](../../scans/p0593/b001.png)](../../scans/p0593/b001.png)

证明在每个固定区间 0 ≤ x ≤ a 上，该函数列都一致收敛于零。

[![原书图文，第 568 页](../../scans/p0593/b002.png)](../../scans/p0593/b002.png)

*3. 设 fₙ(x)，n = 1, 2, … 是一列在区间 a ≤ x ≤ b 上有连续导数的函数。证明：若 fₙ(x) 在区间的每一点都收敛，且对所有的 n 和 x，不等式 |fₙ′(x)| < M 都成立（其中 M 是常数），则收敛是一致的。

<img class="inline-scan" src="../notation/p0593/expr-4ee1671442b810.png" alt="原书行内公式" width="188" height="75" style="width:2.426em;height:auto;vertical-align:-0.186em"> 证明级数 <a class="formula-context" data-focus="0.39736,0.65999,0.46404,0.89724" href="../../scans/p0593/b003.png" aria-label="在原书图中定位此式">见原式</a> 在 <img class="inline-scan" src="../notation/p0593/expr-eed0aa5834c876.png" alt="原书行内公式" width="342" height="65" style="width:4.413em;height:auto;vertical-align:-0.108em"> 下一致收敛，

[![原书图文，第 568 页](../../scans/p0593/b003.png)](../../scans/p0593/b003.png)

<img class="inline-scan" src="../../scans/p0593/i011.png" alt="原书行内记号" width="181" height="59" style="width:2.335em;height:auto;vertical-align:-0.052em"> 任意固定数。

<img class="inline-scan" src="../notation/p0593/expr-e5cc1f13041072.png" alt="原书行内公式" width="87" height="71" style="width:1.123em;height:auto;vertical-align:-0.212em"> 证明导出的级数 <a class="formula-context" data-focus="0.51696,0.03793,0.64315,0.12676" href="../../scans/p0593/b004.png" aria-label="在原书图中定位此式">见原式</a> 一致收敛于

[![原书图文，第 568 页](../../scans/p0593/b004.png)](../../scans/p0593/b004.png)

<a class="formula-context" data-focus="0.01064,0.16592,0.14279,0.25474" href="../../scans/p0593/b004.png" aria-label="在原书图中定位此式">见原式</a> 与 <img class="inline-scan" src="../notation/p0593/expr-404389b9de2da0.png" alt="原书行内公式" width="29" height="32" style="width:0.374em;height:auto;vertical-align:-0.005em"> 为一个固定的正数。

*5. 证明级数 ∑ (cos νx)/ν<sup>α</sup>（α > 0）在区间 ε ≤ x ≤ 2π − ε 上一致收敛，其中 ε 是任意小的正数。

6. 当 ε、N 为给定的正数时，上述级数在 ε ≤ x ≤ N 上一致收敛。

<img class="inline-scan" src="../../scans/p0593/i012.png" alt="原书行内记号" width="58" height="56" style="width:0.748em;height:auto;vertical-align:-0.039em"> 求下列级数收敛的区域：

[![原书图文，第 568 页](../../scans/p0593/b005.png)](../../scans/p0593/b005.png)

<img class="inline-scan" src="../notation/p0593/expr-e14e4f4dd31f27.png" alt="原书行内公式" width="93" height="61" style="width:1.200em;height:auto;vertical-align:-0.031em"> 证明：若狄利克雷级数 <img class="inline-scan" src="../notation/p0593/expr-74a366a5d470cd.png" alt="原书行内公式" width="71" height="137" style="width:0.916em;height:auto;vertical-align:-0.625em"> 在 <img class="inline-scan" src="../notation/p0593/expr-0520158855e91e.png" alt="原书行内公式" width="239" height="56" style="width:3.084em;height:auto;vertical-align:-0.238em"> 处收敛，则它在任何 <a class="formula-context" data-focus="0.10923,0.82342,0.20208,0.91929" href="../../scans/p0593/b005.png" aria-label="在原书图中定位此式">见原式</a> 处也收敛；若它在 <a class="formula-context" data-focus="0.42362,0.82342,0.51416,0.91929" href="../../scans/p0593/b005.png" aria-label="在原书图中定位此式">见原式</a> 处发散，则它在任何 <a class="formula-context" data-focus="0.75138,0.82342,0.83934,0.91929" href="../../scans/p0593/b005.png" aria-label="在原书图中定位此式">见原式</a> 处也发散。因此，存在一个“收敛横坐标”，使得对于任何大于该值的 <img class="inline-scan" src="../notation/p0593/expr-329c999720da07.png" alt="原书行内公式" width="42" height="38" style="width:0.542em;height:auto;vertical-align:0.009em">，级数收敛，而对于任何小于该值的 <img class="inline-scan" src="../../scans/p0593/i013.png" alt="原书行内记号" width="39" height="36" style="width:0.503em;height:auto;vertical-align:0.026em">，级数发散。

[![原书图文，第 568 页](../../scans/p0593/b006.png)](../../scans/p0593/b006.png)

9. 若级数在 <img class="inline-scan" src="../notation/p0593/expr-7370eaf96b1b47.png" alt="原书行内公式" width="238" height="57" style="width:3.071em;height:auto;vertical-align:-0.262em"> 处收敛，则导数级数 <a class="formula-context" data-focus="0.69402,0.18423,0.84329,0.50273" href="../../scans/p0593/b006.png" aria-label="在原书图中定位此式">见原式</a> 在任意 <img class="inline-scan" src="../notation/p0593/m022.png" alt="原书行内记号" width="240" height="67" style="width:3.097em;height:auto;vertical-align:-0.211em"> 处收敛。

<a id="page-594"></a>

## 第 569 页

[原始扫描页](../../scans/p0594.png)

**第 7.5 节（第 540 页）**

**1.** 设幂级数 ∑aₙxⁿ 的收敛区间为 |x| < ρ，∑bₙxⁿ 的收敛区间为 |x| < ρ′，其中 ρ < ρ′。求幂级数 ∑(aₙ + bₙ)xⁿ 的收敛区间。

**2.** 若 a<sub>ν</sub> > 0 且 ∑a<sub>ν</sub> 收敛，则

[![x 从左侧趋于 1 时，∑a_ν x^ν 的极限等于 ∑a_ν](../scans/zh-reviewed/594-abel-limit.png)](../scans/zh-reviewed/594-abel-limit.png)

**3.** 若 a<sub>ν</sub> > 0 且 ∑a<sub>ν</sub> 发散，则

[![x 从左侧趋于 1 时，∑a_ν x^ν 的极限为无穷大](../scans/zh-reviewed/594-abel-infinity.png)](../scans/zh-reviewed/594-abel-infinity.png)

**\*4.** 证明阿贝尔定理：若 ∑a<sub>ν</sub>X<sup>ν</sup> 收敛，则 ∑a<sub>ν</sub>x<sup>ν</sup> 在 0 ≤ x ≤ X 上一致收敛。

**\*5.** 若 ∑a<sub>ν</sub>X<sup>ν</sup> 收敛，则当 x 从左侧趋于 X 时，∑a<sub>ν</sub>x<sup>ν</sup> 的极限等于 ∑a<sub>ν</sub>X<sup>ν</sup>。

**\*6.** 用幂级数的乘法证明下列等式。

(a) e<sup>x</sup>e<sup>y</sup> = e<sup>x+y</sup>。　(b) sin 2x = 2 sin x cos x。

**7.** 用二项级数计算 <img class="inline-scan" src="../scans/zh-reviewed/594-root.png" alt="√2，即 2 的平方根" width="123" height="96" style="width:1.476em;height:auto;vertical-align:-0.16em">，精确到小数点后四位。

**8.** 设 aₙ 为任意实数列，S 为其所有聚点构成的集合。S 的上确界 p 称为数列的上极限，记为 p = lim sup aₙ。证明幂级数 ∑<sub>n=0</sub><sup>∞</sup> cₙxⁿ 在 |x| < ρ 时收敛，在 |x| > ρ 时发散，其中

[![ρ 等于 |cₙ| 的 n 次方根的上极限的倒数，即 1 / lim sup |cₙ|^(1/n)](../scans/zh-reviewed/594-radius.png)](../scans/zh-reviewed/594-radius.png)

**附录（第 555 页）**

**1.** 证明 √(1 − x) 的幂级数在 x = 1 时仍然收敛。

**2.** 证明对每个正数 ε，都存在一个关于 x 的多项式，使它在区间 0 ≤ x ≤ 1 上与 √(1 − x) 的误差小于 ε。

**3.** 在第 2 题中令 x = 1 − t²，证明对每个正数 ε，都存在一个关于 t 的多项式，使它在区间 −1 ≤ t ≤ 1 上与 |t| 的误差小于 ε。

**4.** (a) 证明：若 f(x) 在 a ≤ x ≤ b 上连续，则对每个 ε > 0，都存在一个折线函数 ϕ(x)，使区间内所有 x 都满足 |f(x) − ϕ(x)| < ε。所谓折线函数，是指图像由有限条直线段在折点处相接而成的连续函数。

(b) 证明每个折线函数 ϕ(x) 都可以写成 ϕ(x) = a + bx + ∑cᵢ|x − xᵢ|，其中 xᵢ 是各折点的横坐标。

**5. 魏尔斯特拉斯逼近定理。** 利用上一题的结论证明：若 f(x) 在 a ≤ x ≤ b 上连续，则对每个正数 ε，都存在一个多项式 P(x)，使区间 a ≤ x ≤ b 内的每个 x 都满足 |f(x) − P(x)| < ε。

*提示*　用形如 (x − xᵣ) + |x − xᵣ| 的函数的线性组合逼近 f(x)。

<a id="page-595"></a>

## 第 570 页

[原始扫描页](../../scans/p0595.png)

<img class="inline-scan" src="../../scans/p0595/i001.png" alt="原书行内记号" width="56" height="56" style="width:0.723em;height:auto;vertical-align:-0.026em"> 证明下列无穷乘积收敛：

[![原书图文，第 570 页](../../scans/p0595/b001.png)](../../scans/p0595/b001.png)

如果 <img class="inline-scan" src="../notation/p0595/m001.png" alt="原书行内记号" width="237" height="83" style="width:2.997em;height:auto;vertical-align:-0.132em"> 成立，则请利用本书的方法证明 <a class="formula-context" data-focus="0.57162,0.84873,0.72991,0.94490" href="../../scans/p0595/b001.png" aria-label="在原书图中定位此式">见原式</a> 发散。

<img class="inline-scan" src="../notation/p0595/m002.png" alt="原书行内记号" width="57" height="58" style="width:0.735em;height:auto;vertical-align:-0.043em"> 证明恒等式

[![原书图文，第 570 页](../../scans/p0595/b002.png)](../../scans/p0595/b002.png)

其中 |x| &lt; 1。

*9. 考虑所有十进制表示中不含数字 9 的自然数。证明这些数的倒数之和收敛。

10. (a) 证明当 s &gt; 1 时，有 1 − 1/2<sup>s</sup> + 1/3<sup>s</sup> − 1/4<sup>s</sup> + ⋯ = (1 − 2<sup>1−s</sup>)ζ(s)，其中 ζ(s) 是第 560 页定义的 ζ 函数。

(b) 利用这个恒等式证明 lim<sub>s→1+</sub> (s − 1)ζ(s) = 1。

11. 收敛性的积分判别法。

(a) 设 f(x) 在 x ≥ 1 时为正且单调递减。证明反常

[![原书图文，第 570 页](../../scans/p0595/b003.png)](../../scans/p0595/b003.png)

积分 <a class="formula-context" data-focus="0.12044,0.49749,0.26315,0.83082" href="../../scans/p0595/b003.png" aria-label="在原书图中定位此式">见原式</a> 与无穷级数 <a class="formula-context" data-focus="0.56334,0.49749,0.65332,0.83082" href="../../scans/p0595/b003.png" aria-label="在原书图中定位此式">见原式</a> 要么都收敛，要么都发散。

<img class="inline-scan" src="../notation/p0595/expr-ef3567f2ba5230.png" alt="原书行内公式" width="88" height="70" style="width:1.135em;height:auto;vertical-align:-0.172em"> 证明，在这两种情况中，极限

[![原书图文，第 570 页](../../scans/p0595/b004.png)](../../scans/p0595/b004.png)

<img class="inline-scan" src="../notation/p0595/m009.png" alt="原书行内记号" width="84" height="72" style="width:1.084em;height:auto;vertical-align:-0.173em"> 应用此判别法证明该级数在 <img class="inline-scan" src="../notation/p0595/expr-bc3db5cb99eb08.png" alt="原书行内公式" width="184" height="60" style="width:2.374em;height:auto;vertical-align:-0.057em"> 时收敛，在 <a class="formula-context" data-focus="0.49516,0.88183,0.57530,0.98621" href="../../scans/p0595/b004.png" aria-label="在原书图中定位此式">见原式</a> 时发散。
