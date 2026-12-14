# 第 8 章　三角级数

<a id="page-596"></a>

## 第 571 页

[原始扫描页](../../scans/p0596.png)

由幂级数表示的函数，拉格朗日称之为“*解析函数*”，在分析中确实占有核心地位。不过，在许多场合，解析函数的范围过于狭窄。因此，傅里叶在其《热的解析理论》¹ 中指出、并用许多例子说明了下面这一事实，这对于整个数学及其种种应用都是一件大事。形如

[![公式（1）：常数项为 a₀/2，含正弦项与余弦项的三角级数。](../../scans/openings/596-fourier.png)](../../scans/openings/596-fourier.png)

的收敛*三角级数*，其系数 <img class="inline-scan" src="../../scans/openings/596-coeff.png" alt="aν, bν" width="182" height="87" style="width:2.157em;height:auto;vertical-align:-0.295em"> 为常数，能够表示很广一类“任意”函数 <img class="inline-scan" src="../../scans/openings/596-function.png" alt="f(x)," width="178" height="87" style="width:2.110em;height:auto;vertical-align:-0.272em">。这几乎囊括了我们具体研究的各种函数，无论它们是用几何方法、力学方法，还是用其他方法定义的。即使函数有跳跃间断，或者在不同区间内由不同的法则给出，也可以这样表示。

傅里叶作出这一惊人的发现之后，人们很快就认识到，“傅里叶级数”不仅是物理学和力学极其有力的工具，也孕育了许多优美的纯数学成果。1820 到 1830 年间，柯西，特别是狄利克雷，为傅里叶带有探索性质、尚欠完备的论证奠定了坚实基础，使这门重要的学问更易于研习。

¹ 参阅约瑟夫·傅里叶所著 *The Analytical Theory of Heat* 的英译本，Dover Publications 于 1955 年重印。

<a id="page-597"></a>

## 第 572 页

[原始扫描页](../../scans/p0597.png)

尽管用三角级数表示的函数看似具有“任意性”，但它们本质上仍受周期性条件的制约，其周期为 <img class="inline-scan" src="../../scans/p0597/i001.png" alt="原书行内记号" width="111" height="73" style="width:1.293em;height:auto;vertical-align:-0.151em">，因为级数的每一项都具有这一周期。然而，正如我们将要看到的，只要我们将函数仅仅考虑在一个有限区间内，并从中容易地将其延拓为周期函数，这一限制便不再重要。

本章对傅里叶级数理论提供初等介绍，略去更为精细的改进。

在简要讨论周期函数之后，我们将证明主要定理，该定理确立了三角级数展开对一类广泛函数的有效性。

在随后的章节中，我们将讨论一些较为高级的补充主题，如傅里叶级数的一致收敛与绝对收敛，以及任意连续函数的多项式逼近。在附录中，我们将讨论伯努利多项式的理论及其应用。

[![原书图文，第 572 页](../../scans/p0597/b001.png)](../../scans/p0597/b001.png)

### 8.1 周期函数 {#chapter-08-s1}

<img class="inline-scan" src="../../scans/p0597/i002.png" alt="原书行内记号" width="63" height="42" style="width:0.741em;height:auto;vertical-align:-0.035em"> 一般说明。周期延拓

[![原书图文，第 572 页](../../scans/p0597/b002.png)](../../scans/p0597/b002.png)

函数 <img class="inline-scan" src="../notation/p0597/m001.png" alt="原书行内记号" width="203" height="66" style="width:2.365em;height:auto;vertical-align:-0.027em"> 与 <img class="inline-scan" src="../notation/p0597/m002.png" alt="原书行内记号" width="220" height="46" style="width:2.563em;height:auto;vertical-align:-0.027em"> 是关于 <img class="inline-scan" src="../../scans/p0597/i004.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.023em"> 的周期函数，其公共周期为 <img class="inline-scan" src="../../scans/p0597/i005.png" alt="原书行内记号" width="118" height="73" style="width:1.375em;height:auto;vertical-align:-0.140em">；因此，任何形如 <img class="inline-scan" src="../notation/p0597/m003.png" alt="原书行内记号" width="95" height="81" style="width:1.107em;height:auto;vertical-align:-0.226em"> 的有限或收敛无穷级数也是周期的，其周期为 <img class="inline-scan" src="../../scans/p0597/i007.png" alt="原书行内记号" width="108" height="62" style="width:1.258em;height:auto;vertical-align:-0.023em">。我们现在就周期函数作一些一般性的观察，并补充前一章中所述内容。

[![原书图文，第 572 页](../../scans/p0597/b003.png)](../../scans/p0597/b003.png)

周期为 <img class="inline-scan" src="../../scans/p0597/i009.png" alt="原书行内记号" width="56" height="59" style="width:0.652em;height:auto;vertical-align:-0.012em"> 的 <img class="inline-scan" src="../../scans/p0597/i008.png" alt="原书行内记号" width="459" height="85" style="width:5.348em;height:auto;vertical-align:-0.268em"> 由方程表示

[![原书图文，第 572 页](../../scans/p0597/b004.png)](../../scans/p0597/b004.png)

对所有 <img class="inline-scan" src="../notation/p0597/m004.png" alt="原书行内记号" width="181" height="65" style="width:2.109em;height:auto;vertical-align:-0.039em"> 值均成立。具有周期 T 意味着 <img class="inline-scan" src="../notation/p0597/m005.png" alt="原书行内记号" width="299" height="88" style="width:3.484em;height:auto;vertical-align:-0.295em"> 也具有周期 <img class="inline-scan" src="../notation/p0597/m006.png" alt="原书行内记号" width="370" height="75" style="width:4.311em;height:auto;vertical-align:-0.156em"> ...、<img class="inline-scan" src="../notation/p0597/m007.png" alt="原书行内记号" width="211" height="74" style="width:2.458em;height:auto;vertical-align:-0.156em"> ...，且对所有整数 <img class="inline-scan" src="../notation/p0597/m008.png" alt="原书行内记号" width="85" height="44" style="width:0.990em;height:auto;vertical-align:-0.016em"> 均成立。在表示周期函数时，常将自变量 <img class="inline-scan" src="../notation/p0597/expr-4f2a742efce8b5.png" alt="原书行内公式" width="38" height="35" style="width:0.524em;height:auto;vertical-align:0.036em"> 视为圆周上的一点，而非直线上的点。

对于周期为 <img class="inline-scan" src="../../scans/p0597/i011.png" alt="原书行内记号" width="90" height="60" style="width:1.241em;height:auto;vertical-align:-0.152em"> 的函数 <img class="inline-scan" src="../../scans/p0597/i010.png" alt="原书行内记号" width="128" height="73" style="width:1.766em;height:auto;vertical-align:-0.290em">，我们考虑单位圆中心处由任意初始半径与圆周上动点的半径所夹的角 <img class="inline-scan" src="../../scans/p0597/i012.png" alt="原书行内记号" width="36" height="32" style="width:0.497em;height:auto;vertical-align:0.041em">；此时，周期性 <img class="inline-scan" src="../../scans/p0597/i013.png" alt="原书行内记号" width="194" height="72" style="width:2.676em;height:auto;vertical-align:-0.276em"> 意味着圆周上的每一点仅对应函数的一个值，尽管

[![原书图文，第 572 页](../../scans/p0597/b005.png)](../../scans/p0597/b005.png)

角 <img class="inline-scan" src="../notation/p0597/m009.png" alt="原书行内记号" width="39" height="35" style="width:0.538em;height:auto;vertical-align:0.037em"> 本身仅在 <img class="inline-scan" src="../notation/p0597/m010.png" alt="原书行内记号" width="91" height="54" style="width:1.255em;height:auto;vertical-align:-0.032em"> 的倍数范围内确定。

<a id="page-598"></a>

## 第 573 页

[原始扫描页](../../scans/p0598.png)

在特殊情况下，<img class="inline-scan" src="../../scans/p0598/i001.png" alt="原书行内记号" width="339" height="84" style="width:4.151em;height:auto;vertical-align:-0.269em"> 也可能具有更短的周期。例如，函数 <img class="inline-scan" src="../../scans/p0598/i002.png" alt="原书行内记号" width="370" height="83" style="width:4.531em;height:auto;vertical-align:-0.245em"> 具有周期 <img class="inline-scan" src="../../scans/p0598/i003.png" alt="原书行内记号" width="141" height="59" style="width:1.727em;height:auto;vertical-align:-0.037em"> 以及更小的周期。

[![原书图文，第 573 页](../../scans/p0598/b001.png)](../../scans/p0598/b001.png)

正如我们在第 <img class="inline-scan" src="../../scans/p0598/i004.png" alt="原书行内记号" width="327" height="83" style="width:4.004em;height:auto;vertical-align:-0.269em"> 章中所见，定义在闭区间 <img class="inline-scan" src="../notation/p0598/m001.png" alt="原书行内记号" width="397" height="77" style="width:4.861em;height:auto;vertical-align:-0.201em"> 上的函数 <img class="inline-scan" src="../../scans/p0598/i005.png" alt="原书行内记号" width="154" height="84" style="width:1.886em;height:auto;vertical-align:-0.282em"> 可以通过在原始区间 <img class="inline-scan" src="../notation/p0598/m005.png" alt="原书行内记号" width="376" height="77" style="width:4.604em;height:auto;vertical-align:-0.213em"> 之外、长度为 <img class="inline-scan" src="../notation/p0598/m004.png" alt="原书行内记号" width="58" height="60" style="width:0.710em;height:auto;vertical-align:-0.017em"> 的相继相邻区间上定义该函数，从而对所有 <img class="inline-scan" src="../notation/p0598/m003.png" alt="原书行内记号" width="43" height="41" style="width:0.527em;height:auto;vertical-align:0.007em"> 的值扩展为周期为 <img class="inline-scan" src="../notation/p0598/m002.png" alt="原书行内记号" width="381" height="64" style="width:4.665em;height:auto;vertical-align:-0.029em"> 的周期函数，扩展方式由周期性关系给出。

[![原书图文，第 573 页](../../scans/p0598/b002.png)](../../scans/p0598/b002.png)

扩展函数既不是唯一确定的，也不一定……

[![原书图文，第 573 页](../../scans/p0598/b003.png)](../../scans/p0598/b003.png)

在区间 <img class="inline-scan" src="../notation/p0598/expr-bb3d00f6313e36.png" alt="原书行内公式" width="1045" height="80" style="width:12.796em;height:auto;vertical-align:-0.213em"> 的端点处连续，其中区间长度为 <img class="inline-scan" src="../notation/p0598/m006.png" alt="原书行内记号" width="68" height="61" style="width:0.833em;height:auto;vertical-align:-0.028em">。我们必须考虑在点 <img class="inline-scan" src="../notation/p0598/expr-486ba3dbdec938.png" alt="原书行内公式" width="228" height="76" style="width:2.792em;height:auto;vertical-align:-0.189em"> 处具有跳跃间断点的函数 <img class="inline-scan" src="../notation/p0598/m007.png" alt="原书行内记号" width="157" height="86" style="width:1.922em;height:auto;vertical-align:-0.298em">，这些函数在点 <a class="formula-context" data-focus="0.97410,0.49539,0.99887,0.74287" href="../../scans/p0598/b003.png" aria-label="在原书图中定位此式">见原式</a> 的两侧连续，但不一定在点 <a class="formula-context" data-focus="0.75513,0.74756,0.77987,0.99554" href="../../scans/p0598/b003.png" aria-label="在原书图中定位此式">见原式</a> 本身处有定义或连续。

因此，本章将用到以下记号和 <img class="inline-scan" src="../../scans/p0598/i009.png" alt="原书行内记号" width="152" height="85" style="width:1.861em;height:auto;vertical-align:-0.282em"> 的定义：我们将 <a class="formula-context" data-focus="0.30633,0.09337,0.39752,0.18689" href="../../scans/p0598/b004.png" aria-label="在原书图中定位此式">见原式</a> 处的右极限和左极限 <img class="inline-scan" src="../notation/p0598/expr-1bb4b6ee29f80e.png" alt="原书行内公式" width="236" height="86" style="width:2.884em;height:auto;vertical-align:-0.298em"> 记为

[![原书图文，第 573 页](../../scans/p0598/b004.png)](../../scans/p0598/b004.png)

为方便起见，可按定义将 <img class="inline-scan" src="../notation/p0598/m009.png" alt="原书行内记号" width="59" height="85" style="width:0.722em;height:auto;vertical-align:-0.287em"> 的值赋为在间断点 <img class="inline-scan" src="../notation/p0598/expr-9ebfb532502afe.png" alt="原书行内公式" width="39" height="73" style="width:0.478em;height:auto;vertical-align:-0.140em"> 处的平均值，而不论 <img class="inline-scan" src="../notation/p0598/m010.png" alt="原书行内记号" width="155" height="86" style="width:1.898em;height:auto;vertical-align:-0.299em"> 原本可能具有的 <img class="inline-scan" src="../notation/p0598/m011.png" alt="原书行内记号" width="162" height="74" style="width:1.984em;height:auto;vertical-align:-0.140em"> 值如何。

在此约定下，我们可以将原函数从闭区间 <img class="inline-scan" src="../../scans/p0598/i010.png" alt="原书行内记号" width="396" height="76" style="width:4.849em;height:auto;vertical-align:-0.196em"> 周期延拓到 <img class="inline-scan" src="../../scans/p0598/i011.png" alt="原书行内记号" width="41" height="37" style="width:0.502em;height:auto;vertical-align:0.037em"> 的所有值，即使 <img class="inline-scan" src="../../scans/p0598/i012.png" alt="原书行内记号" width="437" height="85" style="width:5.351em;height:auto;vertical-align:-0.282em"> 也成立。我们只需关注 <img class="inline-scan" src="../../scans/p0598/i013.png" alt="原书行内记号" width="234" height="84" style="width:2.865em;height:auto;vertical-align:-0.294em"> 处的值，特别是在原本定义的 <img class="inline-scan" src="../../scans/p0598/i014.png" alt="原书行内记号" width="541" height="84" style="width:6.625em;height:auto;vertical-align:-0.294em"> 值不相等的跳跃间断点处；为了定义

[![原书图文，第 573 页](../../scans/p0598/b005.png)](../../scans/p0598/b005.png)

我们周期延拓时，需用均值 <img class="inline-scan" src="../notation/p0598/expr-61982a10c86493.png" alt="原书行内公式" width="510" height="88" style="width:6.245em;height:auto;vertical-align:-0.310em"> 代替数值 <img class="inline-scan" src="../notation/p0598/m012.png" alt="原书行内记号" width="153" height="85" style="width:1.873em;height:auto;vertical-align:-0.311em"> 和 <img class="inline-scan" src="../notation/p0598/m013.png" alt="原书行内记号" width="174" height="86" style="width:2.131em;height:auto;vertical-align:-0.311em"> <img class="inline-scan" src="../notation/p0598/m014.png" alt="原书行内记号" width="62" height="64" style="width:0.744em;height:auto;vertical-align:-0.028em">。在区间 <img class="inline-scan" src="../notation/p0598/m015.png" alt="原书行内记号" width="42" height="43" style="width:0.504em;height:auto;vertical-align:-0.028em"> 上的周期积分，周期函数 <img class="inline-scan" src="../../scans/p0598/i015.png" alt="原书行内记号" width="461" height="84" style="width:5.645em;height:auto;vertical-align:-0.269em"> 的图形显然在任意两个连续对应于一个周期的区间中具有相同的形状。这导出了一个重要事实：对于一个周期为 <img class="inline-scan" src="../notation/p0598/m017.png" alt="原书行内记号" width="57" height="61" style="width:0.698em;height:auto;vertical-align:-0.030em"> 的周期函数 <img class="inline-scan" src="../notation/p0598/m016.png" alt="原书行内记号" width="453" height="85" style="width:5.547em;height:auto;vertical-align:-0.299em"> 以及

[![原书图文，第 573 页](../../scans/p0598/b006.png)](../../scans/p0598/b006.png)

<a id="page-599"></a>

## 第 574 页

[原始扫描页](../../scans/p0599.png)

或者用文字表述：周期函数在一个长度为 <img class="inline-scan" src="../../scans/p0599/i001.png" alt="原书行内记号" width="54" height="58" style="width:0.629em;height:auto;vertical-align:0.000em"> 的周期区间上的积分，其值总是相同的，无论该区间位于何处。

[![原书图文，第 574 页](../../scans/p0599/b001.png)](../../scans/p0599/b001.png)

为了证明这一点，只需注意到，由于 f(ξ − T) = f(ξ)，作代换 x = ξ − T，对于任意的 α、β 都有下式。

图 8.1 一个完整周期上的积分。

特别是，对于 <a class="formula-context" data-focus="0.25725,0.85918,0.38471,0.90179" href="../../scans/p0599/b001.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0599/expr-db322c1d1ee1fa.png" alt="原书行内公式" width="216" height="84" style="width:2.517em;height:auto;vertical-align:-0.226em">，因此

[![原书图文，第 574 页](../../scans/p0599/b002.png)](../../scans/p0599/b002.png)

如所述。回顾积分的几何意义，图 <img class="inline-scan" src="../../scans/p0599/i002.png" alt="原书行内记号" width="123" height="64" style="width:1.433em;height:auto;vertical-align:-0.035em"> 使该陈述显而易见。

[![原书图文，第 574 页](../../scans/p0599/b003.png)](../../scans/p0599/b003.png)

<img class="inline-scan" src="../notation/p0599/m001.png" alt="原书行内记号" width="56" height="44" style="width:0.652em;height:auto;vertical-align:-0.004em"> 谐振动。我们将用来构造最一般函数的最简单的周期函数是函数 <img class="inline-scan" src="../notation/p0599/m002.png" alt="原书行内记号" width="305" height="65" style="width:3.553em;height:auto;vertical-align:-0.027em"> 和 <img class="inline-scan" src="../notation/p0599/m003.png" alt="原书行内记号" width="321" height="60" style="width:3.740em;height:auto;vertical-align:-0.179em">，或者更……

<a id="page-600"></a>

## 第 575 页

[原始扫描页](../../scans/p0600.png)

[![原书图文，第 575 页](../../scans/p0600/b001.png)](../../scans/p0600/b001.png)

通常 <img class="inline-scan" src="../notation/p0600/m001.png" alt="原书行内记号" width="419" height="82" style="width:4.882em;height:auto;vertical-align:-0.226em"> 为 a sin w(x -；<img class="inline-scan" src="../notation/p0600/m002.png" alt="原书行内记号" width="423" height="81" style="width:4.928em;height:auto;vertical-align:-0.226em"> 为 a cos w(x -，其中 <img class="inline-scan" src="../notation/p0600/m003.png" alt="原书行内记号" width="621" height="84" style="width:7.235em;height:auto;vertical-align:-0.249em"> 和' 为常数。这些函数表示“正弦振动”或简谐振动（或 <img class="inline-scan" src="../../scans/p0600/i001.png" alt="原书行内记号" width="456" height="78" style="width:5.445em;height:auto;vertical-align:-0.215em">振动的周期为 <img class="inline-scan" src="../notation/p0600/m004.png" alt="原书行内记号" width="373" height="86" style="width:4.346em;height:auto;vertical-align:-0.226em">。数 <img class="inline-scan" src="../notation/p0600/m005.png" alt="原书行内记号" width="57" height="41" style="width:0.664em;height:auto;vertical-align:-0.005em"> 称为圆周数或角度数

[![原书图文，第 575 页](../../scans/p0600/b002.png)](../../scans/p0600/b002.png)

频率为 <img class="inline-scan" src="../notation/p0600/expr-68600f300ac66d.png" alt="原书行内公式" width="381" height="65" style="width:4.439em;height:auto;vertical-align:-0.016em">；由于 <img class="inline-scan" src="../notation/p0600/expr-ee7ccade8da66d.png" alt="原书行内公式" width="421" height="87" style="width:4.905em;height:auto;vertical-align:-0.238em"> 是单位时间内的振动次数，即频率，故 <img class="inline-scan" src="../../scans/p0600/i006.png" alt="原书行内记号" width="55" height="40" style="width:0.641em;height:auto;vertical-align:-0.012em"> 为时间 <img class="inline-scan" src="../../scans/p0600/i007.png" alt="原书行内记号" width="109" height="60" style="width:1.270em;height:auto;vertical-align:0.000em"> 内的振动次数。数 <img class="inline-scan" src="../../scans/p0600/i008.png" alt="原书行内记号" width="40" height="45" style="width:0.466em;height:auto;vertical-align:0.000em"> 称为振动的振幅；

[![原书图文，第 575 页](../../scans/p0600/b003.png)](../../scans/p0600/b003.png)

它表示函数 <a class="formula-context" data-focus="0.74127,0.00000,0.88602,0.04810" href="../../scans/p0600/b003.png" aria-label="在原书图中定位此式">见原式</a> 的最大值。图 8.2。正弦振动。

<img class="inline-scan" src="../notation/p0600/m006.png" alt="原书行内记号" width="422" height="80" style="width:5.014em;height:auto;vertical-align:-0.218em"> ；), 因为正弦和余弦的最大值均为 <img class="inline-scan" src="../notation/p0600/m007.png" alt="原书行内记号" width="54" height="64" style="width:0.642em;height:auto;vertical-align:-0.063em"> ；数 <a class="formula-context" data-focus="0.19432,0.95208,0.26565,1.00000" href="../../scans/p0600/b003.png" aria-label="在原书图中定位此式">见原式</a> 称为相位，数 <img class="inline-scan" src="../notation/p0600/expr-d50d5198d2d854.png" alt="原书行内公式" width="98" height="72" style="width:1.142em;height:auto;vertical-align:-0.132em"> 称为相位位移或相移。

[![原书图文，第 575 页](../../scans/p0600/b004.png)](../../scans/p0600/b004.png)

我们通过在 <i>x</i> 轴上按 <img class="inline-scan" src="../notation/p0600/m009.png" alt="原书行内记号" width="27" height="62" style="width:0.315em;height:auto;vertical-align:-0.016em"> : <img class="inline-scan" src="../notation/p0600/m010.png" alt="原书行内记号" width="57" height="42" style="width:0.664em;height:auto;vertical-align:-0.016em"> 的比例拉伸正弦曲线，以及在 <i>y</i> 轴上按 <img class="inline-scan" src="../notation/p0600/m012.png" alt="原书行内记号" width="45" height="47" style="width:0.524em;height:auto;vertical-align:-0.028em"> : <img class="inline-scan" src="../notation/p0600/m013.png" alt="原书行内记号" width="28" height="89" style="width:0.326em;height:auto;vertical-align:-0.343em"> 的比例拉伸，从而图形地得到函数 <img class="inline-scan" src="../notation/p0600/m008.png" alt="原书行内记号" width="408" height="82" style="width:4.753em;height:auto;vertical-align:-0.238em">。然后，将曲线沿 <img class="inline-scan" src="../notation/p0600/m014.png" alt="原书行内记号" width="341" height="81" style="width:3.973em;height:auto;vertical-align:-0.226em"> 轴的正方向平移距离 .；，如图 <img class="inline-scan" src="../notation/p0600/m015.png" alt="原书行内记号" width="150" height="79" style="width:1.748em;height:auto;vertical-align:-0.214em"> 所示。利用三角函数的和差公式，我们也可以

[![原书图文，第 575 页](../../scans/p0600/b005.png)](../../scans/p0600/b005.png)

用 <img class="inline-scan" src="../notation/p0600/expr-f45cae19cbb14a.png" alt="原书行内公式" width="714" height="83" style="width:8.318em;height:auto;vertical-align:-0.226em"> 和分别用 <a class="formula-context" data-focus="0.01315,0.31580,0.29258,0.50001" href="../../scans/p0600/b005.png" aria-label="在原书图中定位此式">见原式</a> 来表达简谐振动，其中 <a class="formula-context" data-focus="0.40699,0.31580,0.61518,0.50001" href="../../scans/p0600/b005.png" aria-label="在原书图中定位此式">见原式</a> 和 <a class="formula-context" data-focus="0.70056,0.31580,0.88986,0.50001" href="../../scans/p0600/b005.png" aria-label="在原书图中定位此式">见原式</a> 反之，任何形如 <img class="inline-scan" src="../notation/p0600/expr-4e03ba6467790c.png" alt="原书行内公式" width="718" height="83" style="width:8.365em;height:auto;vertical-align:-0.226em"> 的函数代表一个 <img class="inline-scan" src="../../scans/p0600/i014.png" alt="原书行内记号" width="21" height="31" style="width:0.286em;height:auto;vertical-align:0.286em"> 上述任一公式单独（对所有 <img class="inline-scan" src="../notation/p0600/m016.png" alt="原书行内记号" width="38" height="37" style="width:0.518em;height:auto;vertical-align:-0.033em"> 的值和 ;) 取值）表示所有正弦振动；这两个公式是等价的，因为 <a class="formula-context" data-focus="0.78630,0.00000,0.81914,0.29984" href="../../scans/p0600/b006.png" aria-label="在原书图中定位此式">见原式</a>

[![原书图文，第 575 页](../../scans/p0600/b006.png)](../../scans/p0600/b006.png)

<img class="inline-scan" src="../../scans/p0600/i016.png" alt="原书行内记号" width="22" height="30" style="width:0.300em;height:auto;vertical-align:0.300em"> 请注意，我们区分频率与圆频率。

<a id="page-601"></a>

## 第 576 页

[原始扫描页](../../scans/p0601.png)

[![原书图文，第 576 页](../../scans/p0601/b001.png)](../../scans/p0601/b001.png)

正弦振动 <img class="inline-scan" src="../notation/p0601/m001.png" alt="原书行内记号" width="507" height="82" style="width:5.907em;height:auto;vertical-align:-0.226em">，其振幅为 <img class="inline-scan" src="../notation/p0601/m002.png" alt="原书行内记号" width="525" height="108" style="width:6.117em;height:auto;vertical-align:-0.226em">，相位位移为 <img class="inline-scan" src="../notation/p0601/m003.png" alt="原书行内记号" width="116" height="73" style="width:1.351em;height:auto;vertical-align:-0.110em">，由方程 <img class="inline-scan" src="../notation/p0601/m004.png" alt="原书行内记号" width="555" height="77" style="width:6.466em;height:auto;vertical-align:-0.168em"> 给出。

[![原书图文，第 576 页](../../scans/p0601/b002.png)](../../scans/p0601/b002.png)

<img class="inline-scan" src="../notation/p0601/expr-a14223319cc88c.png" alt="原书行内公式" width="481" height="86" style="width:5.604em;height:auto;vertical-align:-0.226em"> 利用表达式 <img class="inline-scan" src="../notation/p0601/expr-b9fe4b4a282575.png" alt="原书行内公式" width="687" height="84" style="width:8.004em;height:auto;vertical-align:-0.226em">，我们可以立即写出具有相同圆频率 <img class="inline-scan" src="../notation/p0601/m005.png" alt="原书行内记号" width="57" height="41" style="width:0.664em;height:auto;vertical-align:-0.005em"> 的两个或多个此类函数的和，将其视为另一个具有圆频率 <img class="inline-scan" src="../../scans/p0601/i006.png" alt="原书行内记号" width="74" height="41" style="width:0.862em;height:auto;vertical-align:-0.023em"> 的振动。正如前文所述，当我们要以参数形式表示闭合曲线时，周期函数便产生了。显然，它们可用于表示由圆周运动引起的现象，例如一个与飞轮同步的周期性重复过程；此外，它们与所有振动现象相关联。

### 8.2 简谐振动的叠加 {#chapter-08-s2}

[![8.2 简谐振动的叠加](../../scans/p0601/b004.png)](../../scans/p0601/b004.png)

<img class="inline-scan" src="../notation/p0601/m006.png" alt="原书行内记号" width="64" height="43" style="width:0.776em;height:auto;vertical-align:-0.029em"> 谐波。三角多项式。虽然许多振动是纯粹的正弦波 <img class="inline-scan" src="../notation/p0601/m007.png" alt="原书行内记号" width="421" height="88" style="width:4.905em;height:auto;vertical-align:-0.283em">，但大多数周期性运动的性质更为复杂，它们是通过“叠加”几个正弦振动获得的。在数学上，直线上坐标为 <img class="inline-scan" src="../../scans/p0601/i010.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.012em"> 的点的运动可以表示为若干个上述类型的纯周期函数的和。此时，该函数的谐波分量是叠加的（即，它们的纵坐标相加）。在这种叠加中，我们假设叠加振动的圆频率（当然也包括周期）互不相同，因为叠加两个具有相同圆频率的正弦振动会得到另一个具有相同圆频率的正弦振动，正如上面所示。

对于两个具有不同圆频率 <img class="inline-scan" src="../notation/p0601/m008.png" alt="原书行内记号" width="86" height="58" style="width:1.002em;height:auto;vertical-align:-0.214em"> 和 <img class="inline-scan" src="../notation/p0601/m009.png" alt="原书行内记号" width="104" height="57" style="width:1.212em;height:auto;vertical-align:-0.203em"> 的叠加振动，存在两种根本不同的可能性，这取决于 <img class="inline-scan" src="../../scans/p0601/i015.png" alt="原书行内记号" width="197" height="82" style="width:2.295em;height:auto;vertical-align:-0.210em"> 是否为有理数，或者说，正如我们所说，取决于频率是否可公度或不可公度。

作为第一种情况的例子，我们假设第二个圆频率是第一个的两倍：<img class="inline-scan" src="../../scans/p0601/i016.png" alt="原书行内记号" width="354" height="86" style="width:4.124em;height:auto;vertical-align:-0.175em">因此，第二振动的周期为第一振动周期的一半，<img class="inline-scan" src="../../scans/p0601/i017.png" alt="原书行内记号" width="743" height="85" style="width:8.656em;height:auto;vertical-align:-0.198em"> 即 T2 = T1/2；它不仅具有周期 <img class="inline-scan" src="../../scans/p0601/i018.png" alt="原书行内记号" width="74" height="74" style="width:0.862em;height:auto;vertical-align:-0.186em">，也具有双倍周期 <img class="inline-scan" src="../../scans/p0601/i019.png" alt="原书行内记号" width="95" height="75" style="width:1.107em;height:auto;vertical-align:-0.175em">，因为函数在此双倍周期后重复自身；由叠加形成的函数也必须具有周期 <img class="inline-scan" src="../notation/p0601/m010.png" alt="原书行内记号" width="96" height="76" style="width:1.118em;height:auto;vertical-align:-0.203em">。第二次振动，其圆周频率为第一次的两倍，周期为第一次的一半，称为第一次振动的 <img class="inline-scan" src="../notation/p0601/m011.png" alt="原书行内记号" width="204" height="87" style="width:2.377em;height:auto;vertical-align:-0.284em"> 谐波（基频）。

若引入另一个角频率为 <img class="inline-scan" src="../../scans/p0601/i025.png" alt="原书行内记号" width="354" height="77" style="width:4.124em;height:auto;vertical-align:-0.198em"> 的振动，相应的陈述亦成立。在此情形下，函数 <img class="inline-scan" src="../../scans/p0601/i026.png" alt="原书行内记号" width="289" height="77" style="width:3.367em;height:auto;vertical-align:-0.163em"> 必然以周期 <img class="inline-scan" src="../../scans/p0601/i027.png" alt="原书行内记号" width="430" height="84" style="width:5.010em;height:auto;vertical-align:-0.210em"> 重复自身。这样的振动

<a id="page-602"></a>

## 第 577 页

[原始扫描页](../../scans/p0602.png)

称为给定振动的二次谐波。同样，我们也可以

[![原书图文，第 577 页](../../scans/p0602/b001.png)](../../scans/p0602/b001.png)

考虑第三、第四、……、<img class="inline-scan" src="../notation/p0602/m001.png" alt="原书行内记号" width="333" height="81" style="width:3.996em;height:auto;vertical-align:-0.220em"> 次谐波，其圆周频率为 <img class="inline-scan" src="../notation/p0602/expr-f72f8cd3b2f80f.png" alt="原书行内公式" width="881" height="80" style="width:10.572em;height:auto;vertical-align:-0.208em">、<img class="inline-scan" src="../notation/p0602/expr-042ef568a5db3c.png" alt="原书行内公式" width="367" height="61" style="width:4.404em;height:auto;vertical-align:-0.220em">，并且可以具有任意相位位移。每一个这样的谐波必然

[![原书图文，第 577 页](../../scans/p0602/b002.png)](../../scans/p0602/b002.png)

在周期 <img class="inline-scan" src="../notation/p0602/expr-5673ca229c4c87.png" alt="原书行内公式" width="428" height="86" style="width:5.136em;height:auto;vertical-align:-0.256em"> 后重复自身，因此，通过叠加一系列振动所得到的每一个函数——这些振动的每一个都是给定基频的谐波 <img class="inline-scan" src="../../scans/p0602/i001.png" alt="原书行内记号" width="104" height="56" style="width:1.248em;height:auto;vertical-align:-0.192em">——本身也是一个周期函数，其周期为 <img class="inline-scan" src="../../scans/p0602/i002.png" alt="原书行内记号" width="430" height="83" style="width:5.160em;height:auto;vertical-align:-0.216em">。通过叠加基频到

[![原书图文，第 577 页](../../scans/p0602/b003.png)](../../scans/p0602/b003.png)

对于 <img class="inline-scan" src="../notation/p0602/m002.png" alt="原书行内记号" width="335" height="82" style="width:4.008em;height:auto;vertical-align:-0.232em"> 次谐波，我们得到一个以三角多项式形式出现的周期函数。

[![原书图文，第 577 页](../../scans/p0602/b004.png)](../../scans/p0602/b004.png)

（常数 <img class="inline-scan" src="../../scans/p0602/i003.png" alt="原书行内记号" width="137" height="84" style="width:1.644em;height:auto;vertical-align:-0.240em">，若不改变周期性，则附加于）

[![原书图文，第 577 页](../../scans/p0602/b005.png)](../../scans/p0602/b005.png)

是为了后面使用时方便。）这个函数含有 <img class="inline-scan" src="../notation/p0602/expr-b6f31e236eff1c.png" alt="原书行内公式" width="241" height="71" style="width:2.892em;height:auto;vertical-align:-0.101em"> 个任意常数 a<sub>ν</sub> 和 b<sub>ν</sub>，所以用它可以生成与原来的正弦曲线毫不相像的曲线。图 <img class="inline-scan" src="../notation/p0602/m004.png" alt="原书行内记号" width="100" height="64" style="width:1.200em;height:auto;vertical-align:-0.029em"> 至图 8.5 给出了图例。

[![原书图文，第 577 页](../../scans/p0602/b006.png)](../../scans/p0602/b006.png)

“谐波”一词指涉 <img class="inline-scan" src="../../scans/p0602/i006.png" alt="原书行内记号" width="361" height="74" style="width:4.332em;height:auto;vertical-align:-0.156em">，其中基频振动，其圆周频率为 <img class="inline-scan" src="../../scans/p0602/i007.png" alt="原书行内记号" width="54" height="39" style="width:0.648em;height:auto;vertical-align:0.012em">，对应于某一音高的音，而第一、第二、第三等谐波则对应于基频的谐波序列，即八度加五度、倍八度等。

一般而言，对于叠加的振动，若其圆频率之比为有理数，则这些圆频率均可表示为某一共同基本频率的整数倍。

[![原书图文，第 577 页](../../scans/p0602/b007.png)](../../scans/p0602/b007.png)

两个具有不可公度圆频率 <img class="inline-scan" src="../notation/p0602/m006.png" alt="原书行内记号" width="85" height="58" style="width:1.020em;height:auto;vertical-align:-0.233em"> 和 <img class="inline-scan" src="../notation/p0602/m007.png" alt="原书行内记号" width="105" height="57" style="width:1.260em;height:auto;vertical-align:-0.221em"> 的振动的叠加，却代表一种不同的现象。此处，正弦振动的叠加不再具有周期性。在不进行详细讨论的情况下，我们指出，这类函数具有“近似周期”的特征，或者说，它们是“几乎”

[![原书图文，第 577 页](../../scans/p0602/b008.png)](../../scans/p0602/b008.png)

最后，再说明正弦振动叠加时出现的一种现象，称为“拍”。设叠加的两个振动振幅都为 1，但角频率不同，

[![原书图文，第 577 页](../../scans/p0602/b009.png)](../../scans/p0602/b009.png)

在声学中，术语“泛音”也被使用。<img class="inline-scan" src="../../scans/p0602/i009.png" alt="原书行内记号" width="22" height="31" style="width:0.300em;height:auto;vertical-align:0.314em">

<a id="page-603"></a>

## 第 578 页

[原始扫描页](../../scans/p0603.png)

[![图 8.3 两种振动叠加的曲线](../../scans/p0603/b001.png)](../../scans/p0603/b001.png)

**图 8.3**　振动的叠加（图中比例对应于 ω = 1 的情形）。

*y*₁ = (π/2) sin(ω*x*)，*y*₂ = (π/2) sin(3ω*x*)，*y* = *y*₁ + *y*₂。

<a id="page-604"></a>

## 第 579 页

[原始扫描页](../../scans/p0604.png)

[![图 8.4 四条振动叠加曲线](../../scans/p0604/b001.png)](../../scans/p0604/b001.png)

**图 8.4**　振动的叠加。图中各曲线的表达式如下：

- I　sin *x* − (sin 2*x*)/2
- II　sin *x* − (sin 2*x*)/2 + (sin 3*x*)/3
- III　sin *x* − (sin 2*x*)/2 + (sin 3*x*)/3 − (sin 4*x*)/4
- IV　sin *x* − (sin 2*x*)/2 + (sin 3*x*)/3 − (sin 4*x*)/4 + (sin 5*x*)/5 − (sin 6*x*)/6 + (sin 7*x*)/7

<a id="page-605"></a>

## 第 580 页

[原始扫描页](../../scans/p0605.png)

[![图 8.5 振动的叠加与三角多项式](../../scans/p0605/b001.png)](../../scans/p0605/b001.png)

**图 8.5**　振动的叠加。图中的四条曲线依次对应于下面的级数取前 3、5、6、8 项所得到的三角多项式：

(sin *x*)/1 + 2(sin 2*x*)/2 + (sin 3*x*)/3 + (sin 5*x*)/5 + 2(sin 6*x*)/6 + (sin 7*x*)/7 + (sin 9*x*)/9 + 2(sin 10*x*)/10 + ⋯。

<a id="page-606"></a>

## 第 581 页

[原始扫描页](../../scans/p0606.png)

分别为 ω₁ 和 ω₂。为简单起见，设两者的 ξ 值也相同（见[第 575 页](chapter-08.md#page-600)；推广到任意相位的情形留给读者）。于是我们考察函数

[![原书图文，第 581 页](../../scans/p0606/b001.png)](../../scans/p0606/b001.png)

据熟知的三角公式，我们有

[![原书图文，第 581 页](../../scans/p0606/b002.png)](../../scans/p0606/b002.png)

该方程描述如下现象：

[![原书图文，第 581 页](../../scans/p0606/b003.png)](../../scans/p0606/b003.png)

我们有一个角频率为 <img class="inline-scan" src="../notation/p0606/expr-ae7bea90b4c2b0.png" alt="原书行内公式" width="391" height="82" style="width:4.555em;height:auto;vertical-align:-0.225em"> 的振动，图 8.6 展示了拍现象。

周期 <img class="inline-scan" src="../notation/p0606/m004.png" alt="原书行内记号" width="491" height="86" style="width:5.720em;height:auto;vertical-align:-0.226em"> 这种振动没有恒定的振幅，而是具有一个由表达式给出的变化的“振幅”

[![原书图文，第 581 页](../../scans/p0606/b004.png)](../../scans/p0606/b004.png)

其变化周期较长 <img class="inline-scan" src="../notation/p0606/m005.png" alt="原书行内记号" width="489" height="86" style="width:5.697em;height:auto;vertical-align:-0.248em">。当两个圆频率 <img class="inline-scan" src="../notation/p0606/m006.png" alt="原书行内记号" width="86" height="59" style="width:1.002em;height:auto;vertical-align:-0.214em"> 和 <img class="inline-scan" src="../notation/p0606/m007.png" alt="原书行内记号" width="85" height="59" style="width:0.990em;height:auto;vertical-align:-0.214em"> 时，这一描述尤为有用。

[![原书图文，第 581 页](../../scans/p0606/b005.png)](../../scans/p0606/b005.png)

<img class="inline-scan" src="../notation/p0606/m008.png" alt="原书行内记号" width="112" height="80" style="width:1.310em;height:auto;vertical-align:-0.226em"> 相对较大，而它们的差 <a class="formula-context" data-focus="0.59554,0.00000,0.66502,0.33015" href="../../scans/p0606/b005.png" aria-label="在原书图中定位此式">见原式</a> 很小。此时，振动 <img class="inline-scan" src="../notation/p0606/m009.png" alt="原书行内记号" width="683" height="81" style="width:7.957em;height:auto;vertical-align:-0.214em"> 的振幅随周期 <img class="inline-scan" src="../notation/p0606/expr-4ac6cabcb383e5.png" alt="原书行内公式" width="472" height="87" style="width:5.499em;height:auto;vertical-align:-0.237em"> 仅缓慢变化，且这种振幅的变化以周期性重复。

[![原书图文，第 581 页](../../scans/p0606/b006.png)](../../scans/p0606/b006.png)

长周期 <img class="inline-scan" src="../notation/p0606/m010.png" alt="原书行内记号" width="489" height="87" style="width:5.697em;height:auto;vertical-align:-0.225em"> 这些振幅的周期性变化称为拍。每个人在声学和电子学中都对这一现象有所了解。在无线电传输中，圆周频率 <img class="inline-scan" src="../notation/p0606/m011.png" alt="原书行内记号" width="86" height="59" style="width:1.002em;height:auto;vertical-align:-0.179em"> 和 <img class="inline-scan" src="../notation/p0606/m012.png" alt="原书行内记号" width="86" height="58" style="width:1.002em;height:auto;vertical-align:-0.179em"> 通常远高于 <img class="inline-scan" src="../../scans/p0606/i010.png" alt="原书行内记号" width="108" height="44" style="width:1.258em;height:auto;vertical-align:-0.012em"> 能够检测到的频率，

[![原书图文，第 581 页](../../scans/p0606/b007.png)](../../scans/p0606/b007.png)

然而，差值 <img class="inline-scan" src="../notation/p0606/m013.png" alt="原书行内记号" width="298" height="58" style="width:3.472em;height:auto;vertical-align:-0.190em"> 落在可听音的范围内。拍频随后产生可听音，而原始振动对 <img class="inline-scan" src="../../scans/p0606/i011.png" alt="原书行内记号" width="123" height="43" style="width:1.433em;height:auto;vertical-align:-0.012em"> 而言则不可察觉。图 <img class="inline-scan" src="../../scans/p0606/i012.png" alt="原书行内记号" width="121" height="63" style="width:1.410em;height:auto;vertical-align:-0.023em"> 以图形方式展示了拍频的一个实例。

<a id="page-607"></a>

## 第 582 页

[原始扫描页](../../scans/p0607.png)

### 8.3 复数表示法 {#chapter-08-s3}

[![原书图文，第 582 页](../../scans/p0607/b001.png)](../../scans/p0607/b001.png)

<img class="inline-scan" src="../notation/p0607/m001.png" alt="原书行内记号" width="65" height="42" style="width:0.780em;height:auto;vertical-align:-0.016em"> 一般性说明：利用欧拉公式，通过复数运算可简化三角函数的运算。

[![原书图文，第 582 页](../../scans/p0607/b002.png)](../../scans/p0607/b002.png)

或（参见第 <img class="inline-scan" src="../../scans/p0607/i001.png" alt="原书行内记号" width="364" height="84" style="width:4.368em;height:auto;vertical-align:-0.276em"> 章）。因此，我们可以将正弦波表示为

[![原书图文，第 582 页](../../scans/p0607/b003.png)](../../scans/p0607/b003.png)

振动可表示为复数量 <img class="inline-scan" src="../notation/p0607/m002.png" alt="原书行内记号" width="381" height="79" style="width:4.572em;height:auto;vertical-align:-0.221em"> 或 <img class="inline-scan" src="../notation/p0607/m003.png" alt="原书行内记号" width="315" height="81" style="width:3.780em;height:auto;vertical-align:-0.209em"> <img class="inline-scan" src="../../scans/p0607/i002.png" alt="原书行内记号" width="329" height="64" style="width:3.948em;height:auto;vertical-align:-0.024em">，其中 <img class="inline-scan" src="../notation/p0607/m004.png" alt="原书行内记号" width="188" height="57" style="width:2.256em;height:auto;vertical-align:-0.221em">、<img class="inline-scan" src="../notation/p0607/m005.png" alt="原书行内记号" width="101" height="73" style="width:1.212em;height:auto;vertical-align:-0.185em"> 分别代表振幅、圆频率和相位位移。归根结底，当然，从复数表达式中最终得到的是实振动，只需分离其实部与虚部即可。

复数记法的一个便利之处在于，对时间 <img class="inline-scan" src="../../scans/p0607/i004.png" alt="原书行内记号" width="42" height="39" style="width:0.504em;height:auto;vertical-align:0.012em"> 求导时，可将复数指数函数视为 <img class="inline-scan" src="../../scans/p0607/i005.png" alt="原书行内记号" width="24" height="58" style="width:0.288em;height:auto;vertical-align:-0.024em"> 为实常数进行求导；公式

[![原书图文，第 582 页](../../scans/p0607/b004.png)](../../scans/p0607/b004.png)

由正弦和余弦函数的导数公式可推得，这些结果可写成简洁形式：

[![原书图文，第 582 页](../../scans/p0607/b005.png)](../../scans/p0607/b005.png)

设 <img class="inline-scan" src="../notation/p0607/expr-986376ce033cad.png" alt="原书行内公式" width="133" height="64" style="width:1.596em;height:auto;vertical-align:-0.040em"> 为复值函数 <img class="inline-scan" src="../notation/p0607/expr-a6e069399e5a5d.png" alt="原书行内公式" width="162" height="82" style="width:1.944em;height:auto;vertical-align:-0.232em">，即 <img class="inline-scan" src="../notation/p0607/expr-ea5d1a09263fe4.png" alt="原书行内公式" width="701" height="89" style="width:8.412em;height:auto;vertical-align:-0.256em">，则其积分由下式自然定义：

[![原书图文，第 582 页](../../scans/p0607/b006.png)](../../scans/p0607/b006.png)

因此，当 <i>n</i> ≠ 0 时，

∫ <i>e</i><sup><i>inx</i></sup> d<i>x</i> = ∫ cos <i>nx</i> d<i>x</i> + <i>i</i> ∫ sin <i>nx</i> d<i>x</i>

　= (1/<i>n</i>) sin <i>nx</i> − (<i>i</i>/<i>n</i>) cos <i>nx</i> = (1/(<i>in</i>)) <i>e</i><sup><i>inx</i></sup>。

<a id="page-608"></a>

## 第 583 页

[原始扫描页](../../scans/p0608.png)

特别地，对于任意整数 <img class="inline-scan" src="../../scans/p0608/i001.png" alt="原书行内记号" width="40" height="42" style="width:0.500em;height:auto;vertical-align:-0.038em">，我们有 <img class="inline-scan" src="../notation/p0608/m001.png" alt="原书行内记号" width="212" height="72" style="width:2.634em;height:auto;vertical-align:-0.129em">。

[![原书图文，第 583 页](../../scans/p0608/b001.png)](../../scans/p0608/b001.png)

对于 <img class="inline-scan" src="../notation/p0608/m002.png" alt="原书行内记号" width="230" height="64" style="width:2.875em;height:auto;vertical-align:-0.004em">，更一般地，如果我们记住 <img class="inline-scan" src="../../scans/p0608/i002.png" alt="原书行内记号" width="732" height="78" style="width:9.149em;height:auto;vertical-align:-0.275em">，那么对于任意整数 <img class="inline-scan" src="../notation/p0608/m003.png" alt="原书行内记号" width="161" height="56" style="width:2.006em;height:auto;vertical-align:-0.191em">，有 <img class="inline-scan" src="../notation/p0608/m004.png" alt="原书行内记号" width="234" height="65" style="width:2.907em;height:auto;vertical-align:-0.103em">。

[![原书图文，第 583 页](../../scans/p0608/b002.png)](../../scans/p0608/b002.png)

当 <img class="inline-scan" src="../notation/p0608/m005.png" alt="原书行内记号" width="257" height="44" style="width:3.193em;height:auto;vertical-align:-0.029em"> 时，这些关系仅是三角函数正交关系的简洁表达（参见 [第 274 页](chapter-03.md#page-299)）。 <img class="inline-scan" src="../../scans/p0608/i004.png" alt="原书行内记号" width="122" height="61" style="width:1.479em;height:auto;vertical-align:0.012em"> 交流电的应用）。我们用一个重要例子来说明这些思想，将独立变量——时间——记为 <img class="inline-scan" src="../../scans/p0608/i005.png" alt="原书行内记号" width="24" height="46" style="width:0.300em;height:auto;vertical-align:-0.025em">，而不是 <img class="inline-scan" src="../../scans/p0608/i006.png" alt="原书行内记号" width="58" height="40" style="width:0.725em;height:auto;vertical-align:-0.038em">。我们考虑一个电阻为 <img class="inline-scan" src="../../scans/p0608/i007.png" alt="原书行内记号" width="54" height="54" style="width:0.675em;height:auto;vertical-align:-0.038em">、电感为 <img class="inline-scan" src="../notation/p0608/m006.png" alt="原书行内记号" width="71" height="68" style="width:0.888em;height:auto;vertical-align:-0.192em"> 的电路，在其上施加一个外部电动势（电压）<img class="inline-scan" src="../../scans/p0608/i009.png" alt="原书行内记号" width="57" height="54" style="width:0.713em;height:auto;vertical-align:-0.025em">。在直流电路中，电压 <img class="inline-scan" src="../notation/p0608/m007.png" alt="原书行内记号" width="58" height="56" style="width:0.725em;height:auto;vertical-align:-0.030em"> 为常数，电流 <img class="inline-scan" src="../notation/p0608/m008.png" alt="原书行内记号" width="41" height="57" style="width:0.513em;height:auto;vertical-align:-0.030em"> 由欧姆定律给出 <img class="inline-scan" src="../../scans/p0608/i014.png" alt="原书行内记号" width="272" height="57" style="width:3.400em;height:auto;vertical-align:0.013em">；然而，对于交流电，<img class="inline-scan" src="../../scans/p0608/i015.png" alt="原书行内记号" width="69" height="66" style="width:0.863em;height:auto;vertical-align:-0.163em"> 且因此 <img class="inline-scan" src="../notation/p0608/m009.png" alt="原书行内记号" width="52" height="69" style="width:0.650em;height:auto;vertical-align:-0.167em"> 是时间的函数 <img class="inline-scan" src="../../scans/p0608/i017.png" alt="原书行内记号" width="40" height="59" style="width:0.500em;height:auto;vertical-align:-0.175em">，欧姆定律则取广义形式 <img class="inline-scan" src="../../scans/p0608/i018.png" alt="原书行内记号" width="354" height="80" style="width:4.425em;height:auto;vertical-align:-0.288em">。

[![原书图文，第 583 页](../../scans/p0608/b003.png)](../../scans/p0608/b003.png)

我们考虑外部电动势 <img class="inline-scan" src="../../scans/p0608/i019.png" alt="原书行内记号" width="56" height="54" style="width:0.700em;height:auto;vertical-align:-0.025em">，它们是正弦的，

[![原书图文，第 583 页](../../scans/p0608/b004.png)](../../scans/p0608/b004.png)

圆周频率 <img class="inline-scan" src="../notation/p0608/m010.png" alt="原书行内记号" width="69" height="51" style="width:0.863em;height:auto;vertical-align:-0.192em"> 由 <img class="inline-scan" src="../notation/p0608/m011.png" alt="原书行内记号" width="252" height="50" style="width:3.150em;height:auto;vertical-align:-0.054em"> 或 <img class="inline-scan" src="../notation/p0608/m012.png" alt="原书行内记号" width="245" height="58" style="width:3.063em;height:auto;vertical-align:-0.042em"> 给出，并将这两种可能性形式地结合为复数形式。

[![原书图文，第 583 页](../../scans/p0608/b005.png)](../../scans/p0608/b005.png)

其中 <img class="inline-scan" src="../notation/p0608/m013.png" alt="原书行内记号" width="29" height="32" style="width:0.363em;height:auto;vertical-align:-0.005em"> 表示振幅。通常，允许振幅也取复数值也是有用的，此时

[![原书图文，第 583 页](../../scans/p0608/b006.png)](../../scans/p0608/b006.png)

我们可以像 <img class="inline-scan" src="../notation/p0608/m015.png" alt="原书行内记号" width="25" height="54" style="width:0.313em;height:auto;vertical-align:-0.043em"> 是一个实参数一样，对这一“复电压” <img class="inline-scan" src="../../scans/p0608/i021.png" alt="原书行内记号" width="58" height="54" style="width:0.725em;height:auto;vertical-align:0.013em"> 及相应的复电流 <img class="inline-scan" src="../notation/p0608/m014.png" alt="原书行内记号" width="40" height="57" style="width:0.500em;height:auto;vertical-align:-0.055em"> 进行操作。因此，复数量 <img class="inline-scan" src="../notation/p0608/m016.png" alt="原书行内记号" width="58" height="55" style="width:0.725em;height:auto;vertical-align:-0.005em"> 与 <img class="inline-scan" src="../notation/p0608/m017.png" alt="原书行内记号" width="40" height="57" style="width:0.500em;height:auto;vertical-align:-0.005em"> 之间复关系的意义在于：对应于电动势 <img class="inline-scan" src="../../scans/p0608/i028.png" alt="原书行内记号" width="254" height="48" style="width:3.175em;height:auto;vertical-align:-0.025em"> 的电流是 <img class="inline-scan" src="../notation/p0608/m018.png" alt="原书行内记号" width="51" height="69" style="width:0.638em;height:auto;vertical-align:-0.142em"> 的实部，而对应于电动势 <img class="inline-scan" src="../../scans/p0608/i030.png" alt="原书行内记号" width="242" height="57" style="width:3.025em;height:auto;vertical-align:0.013em"> 的电流是 <img class="inline-scan" src="../../scans/p0608/i031.png" alt="原书行内记号" width="48" height="55" style="width:0.600em;height:auto;vertical-align:-0.025em"> 的虚部。复电流由如下形式的表达式给出：

[![原书图文，第 583 页](../../scans/p0608/b007.png)](../../scans/p0608/b007.png)

<a id="page-609"></a>

## 第 584 页

[原始扫描页](../../scans/p0609.png)

这也是以圆频率 <img class="inline-scan" src="../../scans/p0609/i001.png" alt="原书行内记号" width="68" height="39" style="width:0.850em;height:auto;vertical-align:-0.025em"> 为周期的正弦函数。此时，<img class="inline-scan" src="../notation/p0609/m001.png" alt="原书行内记号" width="39" height="57" style="width:0.488em;height:auto;vertical-align:-0.030em"> 的形式导数为

[![原书图文，第 584 页](../../scans/p0609/b001.png)](../../scans/p0609/b001.png)

将这些量代入欧姆定律的广义形式 <img class="inline-scan" src="../../scans/p0609/i003.png" alt="原书行内记号" width="261" height="81" style="width:3.263em;height:auto;vertical-align:-0.288em"> 并除以因子 <img class="inline-scan" src="../../scans/p0609/i004.png" alt="原书行内记号" width="143" height="72" style="width:1.788em;height:auto;vertical-align:-0.163em">，我们得到方程

[![原书图文，第 584 页](../../scans/p0609/b002.png)](../../scans/p0609/b002.png)

或者，以及

[![原书图文，第 584 页](../../scans/p0609/b003.png)](../../scans/p0609/b003.png)

若将上述最后一个方程称为交流电的复数形式的欧姆定律，则需称该量为

[![原书图文，第 584 页](../../scans/p0609/b004.png)](../../scans/p0609/b004.png)

电路的复阻抗。此时欧姆定律与交流电相同：电流等于电压除以阻抗。

将复阻抗 <img class="inline-scan" src="../notation/p0609/expr-4319bf3284e688.png" alt="原书行内公式" width="74" height="57" style="width:0.925em;height:auto;vertical-align:-0.029em"> 写成 <img class="inline-scan" src="../notation/p0609/expr-5fd4018398712a.png" alt="原书行内公式" width="285" height="73" style="width:3.563em;height:auto;vertical-align:-0.167em"> 的形式

[![原书图文，第 584 页](../../scans/p0609/b005.png)](../../scans/p0609/b005.png)

在此我们得到

[![原书图文，第 584 页](../../scans/p0609/b006.png)](../../scans/p0609/b006.png)

根据此公式，电流的周期（及圆频率）与电压相同；电流的振幅 <img class="inline-scan" src="../../scans/p0609/i005.png" alt="原书行内记号" width="36" height="33" style="width:0.450em;height:auto;vertical-align:0.013em"> 与电动势的振幅 <img class="inline-scan" src="../notation/p0609/m002.png" alt="原书行内记号" width="27" height="32" style="width:0.338em;height:auto;vertical-align:0.007em"> 通过实数 <img class="inline-scan" src="../notation/p0609/m003.png" alt="原书行内记号" width="29" height="32" style="width:0.363em;height:auto;vertical-align:0.007em"> 相联系：

[![原书图文，第 584 页](../../scans/p0609/b007.png)](../../scans/p0609/b007.png)

此外，电流与电压之间存在相位差。电流达到最大值的时间并非与电压同时，而是晚于电压一个时间 <img class="inline-scan" src="../../scans/p0609/i008.png" alt="原书行内记号" width="111" height="74" style="width:1.388em;height:auto;vertical-align:-0.188em">，当然，同样的结论也适用于电压。

[![原书图文，第 584 页](../../scans/p0609/b008.png)](../../scans/p0609/b008.png)

最小值。在电工学中，量 <img class="inline-scan" src="../notation/p0609/m004.png" alt="原书行内记号" width="599" height="80" style="width:7.488em;height:auto;vertical-align:-0.068em"> 常称为电路的阻抗或交流电阻；对于圆频率 <img class="inline-scan" src="../../scans/p0609/i009.png" alt="原书行内记号" width="76" height="51" style="width:0.950em;height:auto;vertical-align:-0.163em">，相位差（通常以度为单位）有时称为 <img class="inline-scan" src="../../scans/p0609/i010.png" alt="原书行内记号" width="113" height="79" style="width:1.413em;height:auto;vertical-align:-0.275em">；如果振幅 <img class="inline-scan" src="../../scans/p0609/i011.png" alt="原书行内记号" width="27" height="31" style="width:0.338em;height:auto;vertical-align:0.013em"> 为复数，形式为

[![原书图文，第 584 页](../../scans/p0609/b009.png)](../../scans/p0609/b009.png)

<a id="page-610"></a>

## 第 585 页

[原始扫描页](../../scans/p0610.png)

因此，欧姆定律的形式并未发生任何本质改变，除了 <img class="inline-scan" src="../notation/p0610/m001.png" alt="原书行内记号" width="38" height="52" style="width:0.456em;height:auto;vertical-align:-0.185em"> 代表一个额外的相位偏移，此时我们有

[![原书图文，第 585 页](../../scans/p0610/b001.png)](../../scans/p0610/b001.png)

<img class="inline-scan" src="../../scans/p0610/i002.png" alt="原书行内记号" width="56" height="42" style="width:0.665em;height:auto;vertical-align:0.000em"> 三角多项式的复合记号 一种复合振动

[![原书图文，第 585 页](../../scans/p0610/b002.png)](../../scans/p0610/b002.png)

六) 由 <a class="formula-context" data-focus="0.39796,0.28764,0.81805,0.75750" href="../../scans/p0610/b002.png" aria-label="在原书图中定位此式">见原式</a> 及 <img class="inline-scan" src="../notation/p0610/expr-ae535ca5ef308b.png" alt="原书行内公式" width="232" height="81" style="width:2.835em;height:auto;vertical-align:-0.175em">（为简便起见，我们取 <img class="inline-scan" src="../../scans/p0610/i003.png" alt="原书行内记号" width="248" height="83" style="width:2.976em;height:auto;vertical-align:-0.216em">），可以将其化为复数形式，方法是代入

[![原书图文，第 585 页](../../scans/p0610/b003.png)](../../scans/p0610/b003.png)

因此，该表达式便具有更简单的形式

[![原书图文，第 585 页](../../scans/p0610/b004.png)](../../scans/p0610/b004.png)

其中复数 <img class="inline-scan" src="../../scans/p0610/i004.png" alt="原书行内记号" width="68" height="62" style="width:0.816em;height:auto;vertical-align:-0.288em"> 与实数 <img class="inline-scan" src="../../scans/p0610/i005.png" alt="原书行内记号" width="86" height="58" style="width:1.032em;height:auto;vertical-align:-0.204em"> <img class="inline-scan" src="../../scans/p0610/i006.png" alt="原书行内记号" width="93" height="67" style="width:1.116em;height:auto;vertical-align:-0.264em"> 通过以下方程相关联：

[![原书图文，第 585 页](../../scans/p0610/b005.png)](../../scans/p0610/b005.png)

对于 <a class="formula-context" data-focus="0.62568,0.17635,0.74597,0.29727" href="../../scans/p0610/b005.png" aria-label="在原书图中定位此式">见原式</a> …，<a class="formula-context" data-focus="0.82442,0.17635,0.84840,0.29727" href="../../scans/p0610/b005.png" aria-label="在原书图中定位此式">见原式</a>，解这些关于 <img class="inline-scan" src="../notation/p0610/m002.png" alt="原书行内记号" width="26" height="29" style="width:0.312em;height:auto;vertical-align:-0.281em"> 和 <img class="inline-scan" src="../notation/p0610/m003.png" alt="原书行内记号" width="107" height="85" style="width:1.284em;height:auto;vertical-align:-0.269em"> 的关系式，我们发现（当 <img class="inline-scan" src="../../scans/p0610/i007.png" alt="原书行内记号" width="135" height="60" style="width:1.620em;height:auto;vertical-align:0.000em"> 的情况已包含在内。）

反之，我们可以将任何形如

[![原书图文，第 585 页](../../scans/p0610/b006.png)](../../scans/p0610/b006.png)

作为用复数形式表示的振动叠加的函数。这一“叠加”的结果是实数当且仅当

[![原书图文，第 585 页](../../scans/p0610/b007.png)](../../scans/p0610/b007.png)

<img class="inline-scan" src="../notation/p0610/expr-fc7fe638a6e38f.png" alt="原书行内公式" width="302" height="79" style="width:3.624em;height:auto;vertical-align:-0.256em"> 为实数且 <img class="inline-scan" src="../notation/p0610/expr-2c8084885764e8.png" alt="原书行内公式" width="299" height="64" style="width:3.588em;height:auto;vertical-align:-0.256em"> 为纯虚数；即，若 <img class="inline-scan" src="../notation/p0610/expr-4639e132a26832.png" alt="原书行内公式" width="69" height="63" style="width:0.828em;height:auto;vertical-align:-0.244em"> 与 <img class="inline-scan" src="../notation/p0610/expr-8ffdb6ac37c040.png" alt="原书行内公式" width="111" height="63" style="width:1.332em;height:auto;vertical-align:-0.244em"> 为共轭复数。

<a id="page-611"></a>

## 第 586 页

[原始扫描页](../../scans/p0611.png)

[![原书图文，第 586 页](../../scans/p0611/b001.png)](../../scans/p0611/b001.png)

<img class="inline-scan" src="../notation/p0611/m001.png" alt="原书行内记号" width="159" height="64" style="width:1.908em;height:auto;vertical-align:-0.052em"> 三角公式 作为复数记号的应用，我们证明如下

[![原书图文，第 586 页](../../scans/p0611/b002.png)](../../scans/p0611/b002.png)

这在本章稍后将用到。该公式仅在……时有意义。<img class="inline-scan" src="../notation/p0611/m002.png" alt="原书行内记号" width="396" height="80" style="width:4.752em;height:auto;vertical-align:-0.221em">即，当<img class="inline-scan" src="../notation/p0611/m003.png" alt="原书行内记号" width="51" height="65" style="width:0.612em;height:auto;vertical-align:-0.017em">不具有以下任一值<img class="inline-scan" src="../notation/p0611/m004.png" alt="原书行内记号" width="508" height="76" style="width:6.096em;height:auto;vertical-align:-0.185em">. ..<img class="inline-scan" src="../notation/p0611/m005.png" alt="原书行内记号" width="17" height="19" style="width:0.204em;height:auto;vertical-align:-0.053em">然而，一旦公式得以确立

[![原书图文，第 586 页](../../scans/p0611/b003.png)](../../scans/p0611/b003.png)

对于 <img class="inline-scan" src="../notation/p0611/expr-875424edbd57b7.png" alt="原书行内公式" width="393" height="79" style="width:4.716em;height:auto;vertical-align:-0.209em">，我们得出结论：若将其在异常点的值定义为 <img class="inline-scan" src="../../scans/p0611/i008.png" alt="原书行内记号" width="176" height="80" style="width:2.112em;height:auto;vertical-align:-0.216em">，即 <img class="inline-scan" src="../../scans/p0611/i009.png" alt="原书行内记号" width="229" height="77" style="width:2.748em;height:auto;vertical-align:-0.216em">，则表达式 <img class="inline-scan" src="../notation/p0611/expr-d50a8b25b19840.png" alt="原书行内公式" width="827" height="84" style="width:9.924em;height:auto;vertical-align:-0.245em"> 是 <img class="inline-scan" src="../../scans/p0611/i006.png" alt="原书行内记号" width="40" height="39" style="width:0.480em;height:auto;vertical-align:-0.012em"> 的连续函数，对所有 <img class="inline-scan" src="../../scans/p0611/i007.png" alt="原书行内记号" width="62" height="52" style="width:0.744em;height:auto;vertical-align:-0.168em"> 均成立。为证此结论，我们将余弦函数替换为其指数表达式 <img class="inline-scan" src="../notation/p0611/expr-8a68bc57d6efb1.png" alt="原书行内公式" width="125" height="78" style="width:1.500em;height:auto;vertical-align:-0.196em">，即公式 <img class="inline-scan" src="../notation/p0611/expr-78df050f6fa4c5.png" alt="原书行内公式" width="176" height="80" style="width:2.112em;height:auto;vertical-align:-0.208em">，并将 <img class="inline-scan" src="../notation/p0611/expr-9059dba975b49c.png" alt="原书行内公式" width="255" height="84" style="width:3.060em;height:auto;vertical-align:-0.280em"> 替换为 <img class="inline-scan" src="../notation/p0611/expr-d004f7d094e45c.png" alt="原书行内公式" width="192" height="79" style="width:2.304em;height:auto;vertical-align:-0.196em">。

[![原书图文，第 586 页](../../scans/p0611/b004.png)](../../scans/p0611/b004.png)

在右边，我们有一个公比为的等比数列

[![原书图文，第 586 页](../../scans/p0611/b005.png)](../../scans/p0611/b005.png)

<img class="inline-scan" src="../notation/p0611/expr-4f03334a46b49f.png" alt="原书行内公式" width="923" height="88" style="width:11.076em;height:auto;vertical-align:-0.292em"> 因此，<img class="inline-scan" src="../notation/p0611/expr-89e995afe5cef0.png" alt="原书行内公式" width="42" height="66" style="width:0.504em;height:auto;vertical-align:-0.292em"> 仅当 <img class="inline-scan" src="../../scans/p0611/i010.png" alt="原书行内记号" width="762" height="74" style="width:9.144em;height:auto;vertical-align:-0.144em">，即 <img class="inline-scan" src="../../scans/p0611/i011.png" alt="原书行内记号" width="43" height="39" style="width:0.516em;height:auto;vertical-align:0.012em"> 取某个特殊值时，才能具有值 1。

[![原书图文，第 586 页](../../scans/p0611/b006.png)](../../scans/p0611/b006.png)

<img class="inline-scan" src="../notation/p0611/m006.png" alt="原书行内记号" width="497" height="76" style="width:5.964em;height:auto;vertical-align:-0.160em">……对于其余数值 <img class="inline-scan" src="../notation/p0611/m007.png" alt="原书行内记号" width="43" height="42" style="width:0.516em;height:auto;vertical-align:-0.016em">，普通求和公式给出

[![原书图文，第 586 页](../../scans/p0611/b007.png)](../../scans/p0611/b007.png)

将分子和分母同时乘以 <img class="inline-scan" src="../../scans/p0611/i012.png" alt="原书行内记号" width="176" height="69" style="width:2.112em;height:auto;vertical-align:-0.024em">，我们得到如下所述：

[![原书图文，第 586 页](../../scans/p0611/b008.png)](../../scans/p0611/b008.png)

在 0 ≤ t ≤ π 上对 σₙ(t) 积分，可得上面的公式 (15)。结果 π/2 与 n 无关，因为级数中每个余弦项的积分都是零。

<a id="page-612"></a>

## 第 587 页

[原始扫描页](../../scans/p0612.png)

### 8.4 傅里叶级数 {#chapter-08-s4}

<img class="inline-scan" src="../notation/p0612/m001.png" alt="原书行内记号" width="63" height="44" style="width:0.764em;height:auto;vertical-align:-0.052em"> 傅里叶系数 三角多项式

[![原书图文，第 587 页](../../scans/p0612/b001.png)](../../scans/p0612/b001.png)

阶为 <img class="inline-scan" src="../notation/p0612/expr-3a8698508fc7e3.png" alt="原书行内公式" width="42" height="43" style="width:0.504em;height:auto;vertical-align:-0.040em"> 的依赖于 <img class="inline-scan" src="../notation/p0612/expr-8a2bf06bce1fcf.png" alt="原书行内公式" width="240" height="71" style="width:2.880em;height:auto;vertical-align:-0.112em"> 系数 <img class="inline-scan" src="../notation/p0612/expr-a98083937a8aae.png" alt="原书行内公式" width="70" height="66" style="width:0.840em;height:auto;vertical-align:-0.280em"> 和 <img class="inline-scan" src="../notation/p0612/expr-88f0b2ecaedd89.png" alt="原书行内公式" width="88" height="86" style="width:1.056em;height:auto;vertical-align:-0.292em">值得注意的是，这些“傅里叶系数”可以简单地通过如下公式，仅用和的值 <img class="inline-scan" src="../notation/p0612/m002.png" alt="原书行内记号" width="155" height="87" style="width:1.860em;height:auto;vertical-align:-0.293em"> 来表示：

[![原书图文，第 587 页](../../scans/p0612/b002.png)](../../scans/p0612/b002.png)

若将 <img class="inline-scan" src="../notation/p0612/m003.png" alt="原书行内记号" width="136" height="83" style="width:1.632em;height:auto;vertical-align:-0.245em"> 乘以 <img class="inline-scan" src="../notation/p0612/m004.png" alt="原书行内记号" width="233" height="66" style="width:2.796em;height:auto;vertical-align:-0.293em"> 或 <img class="inline-scan" src="../notation/p0612/m005.png" alt="原书行内记号" width="219" height="86" style="width:2.628em;height:auto;vertical-align:-0.305em"> 后再进行积分，则证明即得。正交关系（参见 <img class="inline-scan" src="../../scans/p0612/i002.png" alt="原书行内记号" width="241" height="82" style="width:2.892em;height:auto;vertical-align:-0.276em">）直接给出表达式，因为只有满足 <img class="inline-scan" src="../../scans/p0612/i003.png" alt="原书行内记号" width="148" height="59" style="width:1.776em;height:auto;vertical-align:-0.264em"> 的项才产生非零值。

[![原书图文，第 587 页](../../scans/p0612/b003.png)](../../scans/p0612/b003.png)

在复数术语中

[![原书图文，第 587 页](../../scans/p0612/b004.png)](../../scans/p0612/b004.png)

对应的复傅里叶系数表达式为

[![原书图文，第 587 页](../../scans/p0612/b005.png)](../../scans/p0612/b005.png)

正如基于复正交关系所见，

[![原书图文，第 587 页](../../scans/p0612/b006.png)](../../scans/p0612/b006.png)

顺便一提，常数项 <img class="inline-scan" src="../../scans/p0612/i005.png" alt="原书行内记号" width="106" height="78" style="width:1.272em;height:auto;vertical-align:-0.180em"> 的记法中的因子 <img class="inline-scan" src="../../scans/p0612/i004.png" alt="原书行内记号" width="38" height="78" style="width:0.456em;height:auto;vertical-align:-0.168em"> 仅为了使公式 <img class="inline-scan" src="../../scans/p0612/i007.png" alt="原书行内记号" width="133" height="80" style="width:1.596em;height:auto;vertical-align:-0.216em"> 对 <img class="inline-scan" src="../notation/p0612/m006.png" alt="原书行内记号" width="138" height="82" style="width:1.656em;height:auto;vertical-align:-0.245em"> 的 <img class="inline-scan" src="../../scans/p0612/i008.png" alt="原书行内记号" width="154" height="61" style="width:1.848em;height:auto;vertical-align:-0.012em"> 成立。现在，我们被一个自然的问题引导至关于傅里叶级数的主要定理：即，通过令傅里叶多项式的次数 <img class="inline-scan" src="../../scans/p0612/i009.png" alt="原书行内记号" width="40" height="42" style="width:0.480em;height:auto;vertical-align:-0.024em">

[![原书图文，第 587 页](../../scans/p0612/b007.png)](../../scans/p0612/b007.png)

<img class="inline-scan" src="../notation/p0612/m007.png" alt="原书行内记号" width="137" height="84" style="width:1.644em;height:auto;vertical-align:-0.257em">趋于无穷大时，便有可能表示周期为 <img class="inline-scan" src="../../scans/p0612/i010.png" alt="原书行内记号" width="90" height="61" style="width:1.080em;height:auto;vertical-align:0.000em"> 的函数 <img class="inline-scan" src="../notation/p0612/m008.png" alt="原书行内记号" width="157" height="87" style="width:1.884em;height:auto;vertical-align:-0.293em">，且这些函数在其他方面本质上任意。

我们下一篇文章中的主要结果确实是：任何分段连续且具有分段连续的一阶和二阶导数的周期函数 <img class="inline-scan" src="../notation/p0612/m009.png" alt="原书行内记号" width="156" height="86" style="width:1.891em;height:auto;vertical-align:-0.284em">，都可以表示为 <img class="inline-scan" src="../../scans/p0612/i012.png" alt="原书行内记号" width="80" height="46" style="width:0.970em;height:auto;vertical-align:0.012em"> 个“傅里叶级数”的无穷级数。

[![原书图文，第 587 页](../../scans/p0612/b008.png)](../../scans/p0612/b008.png)

<a id="page-613"></a>

## 第 588 页

[原始扫描页](../../scans/p0613.png)

[![原书图文，第 588 页](../../scans/p0613/b001.png)](../../scans/p0613/b001.png)

或采用复数记法

[![原书图文，第 588 页](../../scans/p0613/b002.png)](../../scans/p0613/b002.png)

系数由 <img class="inline-scan" src="../notation/p0613/m001.png" alt="原书行内记号" width="134" height="81" style="width:1.576em;height:auto;vertical-align:-0.227em"> 和 <img class="inline-scan" src="../notation/p0613/m002.png" alt="原书行内记号" width="195" height="81" style="width:2.294em;height:auto;vertical-align:-0.227em"> <img class="inline-scan" src="../notation/p0613/m003.png" alt="原书行内记号" width="61" height="63" style="width:0.718em;height:auto;vertical-align:-0.039em"> 给出。基本引理：首先回顾区间上分段连续（或逐段连续）函数的定义，即除了区间内有限个跳跃间断点外均连续的函数。

我们再次回顾：一个周期函数 <img class="inline-scan" src="../../scans/p0613/i001.png" alt="原书行内记号" width="453" height="83" style="width:5.329em;height:auto;vertical-align:-0.271em"> 的值，在间断点处定义为两侧极限值的算术平均值，正如先前约定 <img class="inline-scan" src="../../scans/p0613/i002.png" alt="原书行内记号" width="578" height="84" style="width:6.800em;height:auto;vertical-align:-0.282em">。若能将整个区间划分为有限个子区间，使得 <img class="inline-scan" src="../../scans/p0613/i004.png" alt="原书行内记号" width="264" height="87" style="width:3.106em;height:auto;vertical-align:-0.271em"> 在每个开区间内连续，并在端点处趋于确定的极限，则称函数 <img class="inline-scan" src="../../scans/p0613/i003.png" alt="原书行内记号" width="151" height="84" style="width:1.776em;height:auto;vertical-align:-0.259em"> 为分段连续，且其一阶导数和二阶导数亦为分段连续。

证明主要定理的关键在于一个简单的命题。

引理。若函数 k(x) 及其一阶导数 k′(x) 在区间 a ≤ x ≤ b 上都分段连续，则积分

[![原书图文，第 588 页](../../scans/p0613/b003.png)](../../scans/p0613/b003.png)

趋于零 <img class="inline-scan" src="../notation/p0613/m010.png" alt="原书行内记号" width="365" height="66" style="width:4.515em;height:auto;vertical-align:-0.055em"> 证明。为证明此引理，我们使用分部积分法。假设 <img class="inline-scan" src="../notation/p0613/m011.png" alt="原书行内记号" width="47" height="63" style="width:0.553em;height:auto;vertical-align:-0.004em"> 和 <img class="inline-scan" src="../notation/p0613/m012.png" alt="原书行内记号" width="69" height="67" style="width:0.812em;height:auto;vertical-align:-0.027em"> 在 <img class="inline-scan" src="../notation/p0613/m013.png" alt="原书行内记号" width="396" height="78" style="width:4.659em;height:auto;vertical-align:-0.180em"> 上连续，则当 <img class="inline-scan" src="../notation/p0613/m014.png" alt="原书行内记号" width="40" height="65" style="width:0.471em;height:auto;vertical-align:-0.028em"> 增加时，右端显然趋于零。若<img class="inline-scan" src="../../scans/p0613/i007.png" alt="原书行内记号" width="143" height="78" style="width:1.682em;height:auto;vertical-align:-0.188em">或<img class="inline-scan" src="../notation/p0613/m015.png" alt="原书行内记号" width="165" height="82" style="width:1.941em;height:auto;vertical-align:-0.217em">有跳跃间断点<img class="inline-scan" src="../../scans/p0613/i009.png" alt="原书行内记号" width="36" height="71" style="width:0.424em;height:auto;vertical-align:-0.118em">在区间内，则我们通过这些点将其分割为若干部分。<img class="inline-scan" src="../../scans/p0613/i010.png" alt="原书行内记号" width="56" height="74" style="width:0.659em;height:auto;vertical-align:-0.141em">将我们的论证应用于各部分，并将结果相加。

省略证明，我们指出该引理实际上无需关于导数 <img class="inline-scan" src="../../scans/p0613/i011.png" alt="原书行内记号" width="169" height="69" style="width:2.157em;height:auto;vertical-align:-0.153em"> 的存在性假设，仅需 <img class="inline-scan" src="../../scans/p0613/i012.png" alt="原书行内记号" width="59" height="57" style="width:0.753em;height:auto;vertical-align:-0.026em"> 的分段连续性即可成立。在这些较温和的条件下，证明依赖于这样一个事实：当 <img class="inline-scan" src="../../scans/p0613/i013.png" alt="原书行内记号" width="188" height="79" style="width:2.400em;height:auto;vertical-align:-0.306em"> 时，函数 <img class="inline-scan" src="../../scans/p0613/i014.png" alt="原书行内记号" width="187" height="57" style="width:2.387em;height:auto;vertical-align:-0.013em"> 在长度为 <img class="inline-scan" src="../../scans/p0613/i015.png" alt="原书行内记号" width="120" height="71" style="width:1.532em;height:auto;vertical-align:-0.166em"> 的相继区间内交替为正和负。对于 <img class="inline-scan" src="../../scans/p0613/i016.png" alt="原书行内记号" width="34" height="53" style="width:0.434em;height:auto;vertical-align:0.051em"> 的较大值，由于 <img class="inline-scan" src="../notation/p0613/m016.png" alt="原书行内记号" width="150" height="73" style="width:1.915em;height:auto;vertical-align:-0.196em"> 的连续性，来自相邻区间的积分贡献几乎相互抵消。

<a id="page-614"></a>

## 第 589 页

[原始扫描页](../../scans/p0614.png)

[![原书图文，第 589 页](../../scans/p0614/b001.png)](../../scans/p0614/b001.png)

作为引理的推论，我们计算积分

[![原书图文，第 589 页](../../scans/p0614/b002.png)](../../scans/p0614/b002.png)

该广义积分由关系式定义：

[![原书图文，第 589 页](../../scans/p0614/b003.png)](../../scans/p0614/b003.png)

其中，关于广义积分 <img class="inline-scan" src="../../scans/p0614/i001.png" alt="原书行内记号" width="50" height="72" style="width:0.594em;height:auto;vertical-align:-0.154em"> 的收敛性，即当 <img class="inline-scan" src="../notation/p0614/m002.png" alt="原书行内记号" width="287" height="61" style="width:3.410em;height:auto;vertical-align:-0.028em"> 时 <img class="inline-scan" src="../notation/p0614/m001.png" alt="原书行内记号" width="97" height="79" style="width:1.152em;height:auto;vertical-align:-0.253em"> 的极限存在性，已在 [第 310 页](chapter-03.md#page-335)。 中得到证明。收敛性的证明基于分部积分法，此处可重新表述。如果，例如，<img class="inline-scan" src="../notation/p0614/expr-0bf3c32a531585.png" alt="原书行内公式" width="458" height="75" style="width:5.442em;height:auto;vertical-align:-0.170em"> 成立，我们有

[![原书图文，第 589 页](../../scans/p0614/b004.png)](../../scans/p0614/b004.png)

因此，当 <img class="inline-scan" src="../notation/p0614/m006.png" alt="原书行内记号" width="86" height="61" style="width:1.022em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0614/m007.png" alt="原书行内记号" width="71" height="63" style="width:0.844em;height:auto;vertical-align:-0.028em"> 都足够大时，<img class="inline-scan" src="../notation/p0614/m004.png" alt="原书行内记号" width="84" height="80" style="width:0.998em;height:auto;vertical-align:-0.242em"> 与 <img class="inline-scan" src="../notation/p0614/m005.png" alt="原书行内记号" width="100" height="80" style="width:1.188em;height:auto;vertical-align:-0.242em"> 相差任意小，故 <img class="inline-scan" src="../notation/p0614/m008.png" alt="原书行内记号" width="408" height="82" style="width:4.848em;height:auto;vertical-align:-0.254em"> 的存在性由柯西的

[![原书图文，第 589 页](../../scans/p0614/b005.png)](../../scans/p0614/b005.png)

收敛判别法。此外，令 <img class="inline-scan" src="../notation/p0614/m009.png" alt="原书行内记号" width="71" height="62" style="width:0.844em;height:auto;vertical-align:-0.029em"> 趋于无穷大时，在 <img class="inline-scan" src="../notation/p0614/m010.png" alt="原书行内记号" width="135" height="80" style="width:1.604em;height:auto;vertical-align:-0.219em"> 中我们得到关于 <img class="inline-scan" src="../../scans/p0614/i008.png" alt="原书行内记号" width="97" height="78" style="width:1.152em;height:auto;vertical-align:-0.226em"> 趋近其极限 <img class="inline-scan" src="../../scans/p0614/i009.png" alt="原书行内记号" width="57" height="58" style="width:0.677em;height:auto;vertical-align:-0.012em"> 的速率的估计。

[![原书图文，第 589 页](../../scans/p0614/b006.png)](../../scans/p0614/b006.png)

我们可以将 <img class="inline-scan" src="../notation/p0614/m011.png" alt="原书行内记号" width="42" height="61" style="width:0.499em;height:auto;vertical-align:-0.029em"> 的表达式改写为如下形式：<img class="inline-scan" src="../notation/p0614/m012.png" alt="原书行内记号" width="43" height="60" style="width:0.511em;height:auto;vertical-align:-0.017em"> 作为在固定有限区间上积分的极限。设 <img class="inline-scan" src="../../scans/p0614/i014.png" alt="原书行内记号" width="51" height="63" style="width:0.606em;height:auto;vertical-align:-0.261em"> 为任意正数；对于 <img class="inline-scan" src="../../scans/p0614/i015.png" alt="原书行内记号" width="286" height="86" style="width:3.398em;height:auto;vertical-align:-0.261em">，代入 <img class="inline-scan" src="../../scans/p0614/i016.png" alt="原书行内记号" width="666" height="76" style="width:7.913em;height:auto;vertical-align:-0.143em"> 可知

[![原书图文，第 589 页](../../scans/p0614/b007.png)](../../scans/p0614/b007.png)

<a id="page-615"></a>

## 第 590 页

[原始扫描页](../../scans/p0615.png)

固定正数 *p*，当 λ → ∞ 时，λ*p* → ∞，所以显然有

[![I 等于 λ 趋于无穷大时积分的极限](../../scans/p0615/b001.png)](../../scans/p0615/b001.png)

更确切地说，由式 (20a) 可得

[![积分与 I 之差的绝对值小于 2/(λp)](../../scans/p0615/b002.png)](../../scans/p0615/b002.png)

因此，对于任意正数 *p*，下式

[![从 0 到 p 对 sin(λx)/x 求积分](../../scans/p0615/b003.png)](../../scans/p0615/b003.png)

在 λ → ∞ 时都趋于同一个值 *I*。而且，只要把 *p* 限制在某个固定正数 *P* 以上，这一收敛关于 *p* 就是一致的。事实上，这时只要 λ > 2/(*P*ε)，积分值与极限 *I* 之差的绝对值就小于 ε。

现在，把第 588 页的引理应用于函数

[![k(x) = 1/x − 1/(2 sin(x/2))](../scans/zh-reviewed/615-kernel.png)](../scans/zh-reviewed/615-kernel.png)

令 *k*(0) = 0，则函数 *k*(*x*) 在 0 ≤ *x* < 2π 上连续，并且有连续的一阶导数（见第 466 页）。因此由引理可知，只要 0 ≤ *p* < 2π，积分

[![从 0 到 p 对 sin(λx)k(x) 求积分](../scans/zh-reviewed/615-kernel-integral.png)](../scans/zh-reviewed/615-kernel-integral.png)

在 λ → ∞ 时就趋于零。而且，由式 (18) 可知，这一收敛在 0 ≤ *p* ≤ π 上是一致的，因为 |*k*(*x*)| 与 |*k*′(*x*)| 在区间 0 ≤ *x* ≤ π 上都有界。结合前面的结果可知，对区间 0 < *p* < 2π 内的任意 *p*，都有

[![从 0 到 p 对 sin(λx)/(2 sin(x/2)) 求积分，其极限为 I](../scans/zh-reviewed/615-kernel-limit.png)](../scans/zh-reviewed/615-kernel-limit.png)

而且，当 *P* ≤ *p* ≤ π 时，收敛关于 *p* 是一致的，其中 *P* 是一个固定的正数。

当 *p* = π、λ = *n* + ½（*n* 为整数）时，我们已经计算过这个积分（见第 586 页式 (15)），得知它的值是 π/2，与 *n* 无关。因此，让 λ 取形如 *n* + ½ 的值趋于无穷大，就得到 *I* 的值为 π/2，即

[![公式（21）：从 0 到无穷大对 sin z / z 求积分，等于 π/2](../scans/zh-reviewed/615-dirichlet-integral.png)](../scans/zh-reviewed/615-dirichlet-integral.png)

<a id="page-616"></a>

## 第 591 页

[原始扫描页](../../scans/p0616.png)

此外，我们已证明

[![原书图文，第 591 页](../../scans/p0616/b001.png)](../../scans/p0616/b001.png)

其中，对于固定的正 <img class="inline-scan" src="../../scans/p0616/i001.png" alt="原书行内记号" width="55" height="59" style="width:0.673em;height:auto;vertical-align:0.012em">，<img class="inline-scan" src="../../scans/p0616/i002.png" alt="原书行内记号" width="240" height="82" style="width:2.939em;height:auto;vertical-align:-0.306em"> 的收敛是均匀的，且

[![原书图文，第 591 页](../../scans/p0616/b002.png)](../../scans/p0616/b002.png)

其中，对于 <img class="inline-scan" src="../../scans/p0616/i003.png" alt="原书行内记号" width="414" height="82" style="width:5.069em;height:auto;vertical-align:-0.269em"> <img class="inline-scan" src="../../scans/p0616/i004.png" alt="原书行内记号" width="59" height="61" style="width:0.722em;height:auto;vertical-align:0.000em">，傅里叶级数 <img class="inline-scan" src="../../scans/p0616/i005.png" alt="原书行内记号" width="311" height="84" style="width:3.808em;height:auto;vertical-align:-0.233em"> 的收敛是均匀的。

[![原书图文，第 591 页](../../scans/p0616/b003.png)](../../scans/p0616/b003.png)

图 8.7　函数 φ(x)。

刚得到的结果直接给出两个彼此相关的分段线性周期函数 <img class="inline-scan" src="../notation/p0616/m001.png" alt="原书行内记号" width="143" height="85" style="width:1.751em;height:auto;vertical-align:-0.249em">、<img class="inline-scan" src="../notation/p0616/m002.png" alt="原书行内记号" width="142" height="82" style="width:1.739em;height:auto;vertical-align:-0.249em"> 的傅里叶展开，它们定义在

区间 <img class="inline-scan" src="../notation/p0616/expr-8fda7af3b8f051.png" alt="原书行内公式" width="465" height="65" style="width:5.694em;height:auto;vertical-align:-0.078em"> 由 <a class="formula-context" data-focus="0.63621,0.81914,0.71622,0.86403" href="../../scans/p0616/b003.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0616/m003.png" alt="原书行内记号" width="209" height="63" style="width:2.559em;height:auto;vertical-align:-0.017em"> 定义，且适用于 <a class="formula-context" data-focus="0.63363,0.95656,0.72205,1.00000" href="../../scans/p0616/b003.png" aria-label="在原书图中定位此式">见原式</a>（见图 <img class="inline-scan" src="../notation/p0616/m004.png" alt="原书行内记号" width="101" height="62" style="width:1.237em;height:auto;vertical-align:0.007em"> 和 <img class="inline-scan" src="../notation/p0616/m005.png" alt="原书行内记号" width="149" height="79" style="width:1.824em;height:auto;vertical-align:-0.176em">）。第一个函数 <img class="inline-scan" src="../../scans/p0616/i007.png" alt="原书行内记号" width="67" height="84" style="width:0.820em;height:auto;vertical-align:-0.208em"> 周期性地延拓到区间之外

[![原书图文，第 591 页](../../scans/p0616/b004.png)](../../scans/p0616/b004.png)

<img class="inline-scan" src="../notation/p0616/expr-7f41b14801d22f.png" alt="原书行内公式" width="589" height="69" style="width:7.212em;height:auto;vertical-align:-0.152em"> 在端点处具有跳跃间断点，而 <img class="inline-scan" src="../notation/p0616/m006.png" alt="原书行内记号" width="142" height="82" style="width:1.709em;height:auto;vertical-align:-0.198em"> 在 <img class="inline-scan" src="../notation/p0616/m008.png" alt="原书行内记号" width="227" height="64" style="width:2.732em;height:auto;vertical-align:-0.005em"> 处发生 <img class="inline-scan" src="../notation/p0616/m007.png" alt="原书行内记号" width="93" height="63" style="width:1.119em;height:auto;vertical-align:0.007em"> 大小的跳跃。显然，这两个函数的周期延拓彼此通过

[![原书图文，第 591 页](../../scans/p0616/b005.png)](../../scans/p0616/b005.png)

<a id="page-617"></a>

## 第 592 页

[原始扫描页](../../scans/p0617.png)

对于 <img class="inline-scan" src="../notation/p0617/expr-b0882850d0a86e.png" alt="原书行内公式" width="141" height="85" style="width:1.743em;height:auto;vertical-align:-0.277em"> 的傅里叶级数展开，在 <a class="formula-context" data-focus="0.83618,0.02044,0.98670,0.18843" href="../../scans/p0617/b001.png" aria-label="在原书图中定位此式">见原式</a> 条件下，由公式 <img class="inline-scan" src="../notation/p0617/expr-ae13ae0c3bc4fb.png" alt="原书行内公式" width="459" height="87" style="width:5.655em;height:auto;vertical-align:-0.264em"> 和 <img class="inline-scan" src="../notation/p0617/expr-bc2ac00f5ebbe7.png" alt="原书行内公式" width="501" height="87" style="width:6.172em;height:auto;vertical-align:-0.301em"> 以及 <img class="inline-scan" src="../notation/p0617/expr-fe554a081b50e9.png" alt="原书行内公式" width="374" height="82" style="width:4.608em;height:auto;vertical-align:-0.251em">、<img class="inline-scan" src="../notation/p0617/m001.png" alt="原书行内记号" width="240" height="68" style="width:2.969em;height:auto;vertical-align:-0.252em"> 取极限 <img class="inline-scan" src="../notation/p0617/m002.png" alt="原书行内记号" width="269" height="49" style="width:3.328em;height:auto;vertical-align:-0.042em"> 即可直接得出。我们求傅里叶级数

[![原书图文，第 592 页](../../scans/p0617/b001.png)](../../scans/p0617/b001.png)

因此，该结论对 <img class="inline-scan" src="../../scans/p0617/i001.png" alt="原书行内记号" width="474" height="73" style="width:5.856em;height:auto;vertical-align:-0.185em"> 同样成立，因为等式两边均为 <img class="inline-scan" src="../../scans/p0617/i002.png" alt="原书行内记号" width="60" height="42" style="width:0.742em;height:auto;vertical-align:0.012em"> 的奇函数。级数在 <img class="inline-scan" src="../../scans/p0617/i003.png" alt="原书行内记号" width="441" height="76" style="width:5.456em;height:auto;vertical-align:-0.235em"> 处一致收敛。

[![原书图文，第 592 页](../../scans/p0617/b002.png)](../../scans/p0617/b002.png)

图 8.8　函数 χ(x)。

其中 <img class="inline-scan" src="../notation/p0617/expr-ea741dac087b40.png" alt="原书行内公式" width="52" height="41" style="width:0.643em;height:auto;vertical-align:-0.055em"> 是任意小的正数。当 <img class="inline-scan" src="../notation/p0617/expr-7f5491483b47ae.png" alt="原书行内公式" width="211" height="63" style="width:2.610em;height:auto;vertical-align:-0.055em"> 时，级数的各项

级数为零，因此和也为零，这与 <img class="inline-scan" src="../notation/p0617/m003.png" alt="原书行内记号" width="160" height="84" style="width:1.979em;height:auto;vertical-align:-0.264em"> 的定义一致。由于两边均以 <img class="inline-scan" src="../notation/p0617/m004.png" alt="原书行内记号" width="91" height="63" style="width:1.126em;height:auto;vertical-align:-0.041em"> 为周期，故恒等式 <img class="inline-scan" src="../notation/p0617/m005.png" alt="原书行内记号" width="177" height="82" style="width:2.190em;height:auto;vertical-align:-0.239em"> 成立，此时对

[![原书图文，第 592 页](../../scans/p0617/b003.png)](../../scans/p0617/b003.png)

展开式中的系数确实是公式 <img class="inline-scan" src="../../scans/p0617/i004.png" alt="原书行内记号" width="427" height="84" style="width:5.282em;height:auto;vertical-align:-0.285em"> 所定义的傅里叶系数，这一点很容易证实。

<img class="inline-scan" src="../../scans/p0617/i005.png" alt="原书行内记号" width="144" height="83" style="width:1.781em;height:auto;vertical-align:-0.235em"> 的傅里叶级数现已直接从……获得

[![原书图文，第 592 页](../../scans/p0617/b004.png)](../../scans/p0617/b004.png)

此处，只要点 <img class="inline-scan" src="../../scans/p0617/i006.png" alt="原书行内记号" width="41" height="39" style="width:0.507em;height:auto;vertical-align:0.025em"> 远离，收敛即为一致。

[![原书图文，第 592 页](../../scans/p0617/b005.png)](../../scans/p0617/b005.png)

从间断点 <img class="inline-scan" src="../notation/p0617/expr-80d017d2add384.png" alt="原书行内公式" width="301" height="65" style="width:3.724em;height:auto;vertical-align:-0.091em"> 出发，由条件 <img class="inline-scan" src="../notation/p0617/expr-1b2722c5dd6a93.png" alt="原书行内公式" width="467" height="79" style="width:5.777em;height:auto;vertical-align:-0.177em"> 出发，对于 <img class="inline-scan" src="../notation/p0617/m006.png" alt="原书行内记号" width="285" height="86" style="width:3.526em;height:auto;vertical-align:-0.240em">，我们再次得到莱布尼茨级数。

[![原书图文，第 592 页](../../scans/p0617/b006.png)](../../scans/p0617/b006.png)

应当指出，关于 <img class="inline-scan" src="../notation/p0617/m007.png" alt="原书行内记号" width="45" height="60" style="width:0.557em;height:auto;vertical-align:-0.239em"> 和 <img class="inline-scan" src="../notation/p0617/m008.png" alt="原书行内记号" width="50" height="86" style="width:0.619em;height:auto;vertical-align:-0.239em"> 的两个级数均不绝对收敛；事实上，<img class="inline-scan" src="../../scans/p0617/i009.png" alt="原书行内记号" width="297" height="84" style="width:3.674em;height:auto;vertical-align:-0.223em"> 的绝对值构成

<a id="page-618"></a>

## 第 593 页

[原始扫描页](../../scans/p0618.png)

发散的级数

[![原书图文，第 593 页](../../scans/p0618/b001.png)](../../scans/p0618/b001.png)

公式 <img class="inline-scan" src="../notation/p0618/m001.png" alt="原书行内记号" width="175" height="83" style="width:2.039em;height:auto;vertical-align:-0.249em"> 作为连续函数无穷级数的一个特例而引人注目：该级数对所有 <img class="inline-scan" src="../../scans/p0618/i002.png" alt="原书行内记号" width="41" height="38" style="width:0.478em;height:auto;vertical-align:0.023em"> 收敛，但其和为一个不连续函数，即分段线性函数 <img class="inline-scan" src="../notation/p0618/m002.png" alt="原书行内记号" width="164" height="85" style="width:1.911em;height:auto;vertical-align:-0.238em">。级数的每一项部分和都是连续的，因为任何有限个连续函数的和必然又是连续的。因为一致收敛的连续函数无穷级数具有 <img class="inline-scan" src="../../scans/p0618/i005.png" alt="原书行内记号" width="40" height="53" style="width:0.466em;height:auto;vertical-align:-0.012em"> 连续的项，所以傅里叶级数不可能在点 <img class="inline-scan" src="../../scans/p0618/i006.png" alt="原书行内记号" width="43" height="38" style="width:0.501em;height:auto;vertical-align:0.012em"> 的邻域内一致收敛，该点处 <img class="inline-scan" src="../../scans/p0618/i007.png" alt="原书行内记号" width="48" height="84" style="width:0.559em;height:auto;vertical-align:-0.245em"> 不连续，即对于

[![原书图文，第 593 页](../../scans/p0618/b002.png)](../../scans/p0618/b002.png)

<img class="inline-scan" src="../notation/p0618/expr-77ab341387221b.png" alt="原书行内公式" width="545" height="76" style="width:6.350em;height:auto;vertical-align:-0.190em"> 图 <img class="inline-scan" src="../notation/p0618/expr-bd2fe361a0ff6d.png" alt="原书行内公式" width="377" height="86" style="width:4.392em;height:auto;vertical-align:-0.295em"> 说明了逐次部分和——这些是三角多项式且为连续函数——如何在连续区间内一致地逼近分段线性函数 <img class="inline-scan" src="../notation/p0618/m003.png" alt="原书行内记号" width="183" height="85" style="width:2.132em;height:auto;vertical-align:-0.213em">，但在端点附近，这些函数的变化越来越剧烈。

<img class="inline-scan" src="../../scans/p0618/i009.png" alt="原书行内记号" width="56" height="41" style="width:0.679em;height:auto;vertical-align:-0.024em"> 傅里叶展开的主要定理

[![原书图文，第 593 页](../../scans/p0618/b003.png)](../../scans/p0618/b003.png)

傅里叶系数。经过前述准备后，可以很容易地确定一大类函数具有展开的可能性。对于周期为 <img class="inline-scan" src="../notation/p0618/m004.png" alt="原书行内记号" width="92" height="62" style="width:1.076em;height:auto;vertical-align:-0.028em"> 的函数 <img class="inline-scan" src="../../scans/p0618/i010.png" alt="原书行内记号" width="152" height="84" style="width:1.771em;height:auto;vertical-align:-0.256em">，这种展开的形式为

[![原书图文，第 593 页](../../scans/p0618/b004.png)](../../scans/p0618/b004.png)

或采用复数记法

[![原书图文，第 593 页](../../scans/p0618/b005.png)](../../scans/p0618/b005.png)

我们首先假设对于函数 <img class="inline-scan" src="../notation/p0618/m006.png" alt="原书行内记号" width="174" height="86" style="width:2.027em;height:auto;vertical-align:-0.284em">，存在 <img class="inline-scan" src="../notation/p0618/m005.png" alt="原书行内记号" width="177" height="81" style="width:2.062em;height:auto;vertical-align:-0.226em"> 或 <img class="inline-scan" src="../../scans/p0618/i012.png" alt="原书行内记号" width="176" height="81" style="width:2.050em;height:auto;vertical-align:-0.245em"> 形式的逐段一致收敛展开式。此时，我们可以通过将 <img class="inline-scan" src="../../scans/p0618/i015.png" alt="原书行内记号" width="257" height="61" style="width:2.994em;height:auto;vertical-align:-0.210em"> 分别乘以 <img class="inline-scan" src="../notation/p0618/m007.png" alt="原书行内记号" width="211" height="82" style="width:2.458em;height:auto;vertical-align:-0.238em"> 和 <img class="inline-scan" src="../notation/p0618/m008.png" alt="原书行内记号" width="68" height="59" style="width:0.792em;height:auto;vertical-align:-0.226em"> 来确定这些展开式中的系数。

[![原书图文，第 593 页](../../scans/p0618/b006.png)](../../scans/p0618/b006.png)

<img class="inline-scan" src="../notation/p0618/expr-a6d51e00667778.png" alt="原书行内公式" width="233" height="83" style="width:2.715em;height:auto;vertical-align:-0.261em"> 分别由 <img class="inline-scan" src="../notation/p0618/expr-11312e9e9e4a53.png" alt="原书行内公式" width="182" height="81" style="width:2.120em;height:auto;vertical-align:-0.180em"> 给出，并从 <img class="inline-scan" src="../notation/p0618/expr-40b7b276e43b3b.png" alt="原书行内公式" width="124" height="37" style="width:1.445em;height:auto;vertical-align:-0.016em"> 积分至 <img class="inline-scan" src="../notation/p0618/expr-d877f93f499eac.png" alt="原书行内公式" width="70" height="51" style="width:0.816em;height:auto;vertical-align:-0.180em">，利用正交关系（参见 <img class="inline-scan" src="../notation/p0618/m009.png" alt="原书行内记号" width="264" height="95" style="width:3.076em;height:auto;vertical-align:-0.273em"> 和 <img class="inline-scan" src="../notation/p0618/m010.png" alt="原书行内记号" width="147" height="80" style="width:1.713em;height:auto;vertical-align:-0.203em">，若 <img class="inline-scan" src="../notation/p0618/m011.png" alt="原书行内记号" width="215" height="85" style="width:2.446em;height:auto;vertical-align:-0.175em">）

[![原书图文，第 593 页](../../scans/p0618/b007.png)](../../scans/p0618/b007.png)

如果 <img class="inline-scan" src="../notation/p0618/m012.png" alt="原书行内记号" width="401" height="83" style="width:4.561em;height:auto;vertical-align:-0.175em">，那么如果 <img class="inline-scan" src="../notation/p0618/m013.png" alt="原书行内记号" width="235" height="61" style="width:2.820em;height:auto;vertical-align:-0.184em">。

<a id="page-619"></a>

## 第 594 页

[原始扫描页](../../scans/p0619.png)

将 <img class="inline-scan" src="../notation/p0619/m001.png" alt="原书行内记号" width="26" height="52" style="width:0.312em;height:auto;vertical-align:-0.040em"> 写为积分变量，我们立即得到公式

[![原书图文，第 594 页](../../scans/p0619/b001.png)](../../scans/p0619/b001.png)

对于 <a class="formula-context" data-focus="0.05529,0.38719,0.21662,0.51977" href="../../scans/p0619/b001.png" aria-label="在原书图中定位此式">见原式</a>……，而对于 <img class="inline-scan" src="../notation/p0619/m002.png" alt="原书行内记号" width="572" height="82" style="width:6.864em;height:auto;vertical-align:-0.221em">……。

由此可见，如果 f(x) 能展开为一致收敛的级数 (24a) 或 (24b)，那么系数的取值只能由公式 (26a) 和 (26b) 确定。即使还未证明这一试探性推导的合理性，对于区间 −π ≤ x ≤ π 上每个连续或分段连续的函数 f(x)，公式 (26a) 或 (26b) 也定义了数列 a<sub>ν</sub>、b<sub>ν</sub> 和 α<sub>ν</sub>，称为傅里叶系数。给定函数 f(x)，用 (26a, b) 定义的系数构成傅里叶部分和。

[![原书图文，第 594 页](../../scans/p0619/b002.png)](../../scans/p0619/b002.png)

或者，我们的任务是证明这些傅里叶级数实际上对 <img class="inline-scan" src="../../scans/p0619/i011.png" alt="原书行内记号" width="246" height="43" style="width:2.952em;height:auto;vertical-align:-0.012em"> 收敛，且其极限为 <img class="inline-scan" src="../../scans/p0619/i012.png" alt="原书行内记号" width="475" height="84" style="width:5.700em;height:auto;vertical-align:-0.264em">。我们现在陈述主要定理。傅里叶级数

[![原书图文，第 594 页](../../scans/p0619/b003.png)](../../scans/p0619/b003.png)

或由其傅里叶系数 <img class="inline-scan" src="../../scans/p0619/i013.png" alt="原书行内记号" width="473" height="79" style="width:5.975em;height:auto;vertical-align:-0.240em"> 构成，对于任何周期为 <img class="inline-scan" src="../../scans/p0619/i016.png" alt="原书行内记号" width="110" height="73" style="width:1.389em;height:auto;vertical-align:-0.152em"> 且一阶和二阶导数均分段连续的函数 <img class="inline-scan" src="../../scans/p0619/i015.png" alt="原书行内记号" width="154" height="84" style="width:1.945em;height:auto;vertical-align:-0.265em">，收敛于该函数的值 <img class="inline-scan" src="../notation/p0619/m015.png" alt="原书行内记号" width="158" height="88" style="width:1.996em;height:auto;vertical-align:-0.321em">。 <img class="inline-scan" src="../../scans/p0619/i017.png" alt="原书行内记号" width="24" height="38" style="width:0.303em;height:auto;vertical-align:0.303em">此处

[![原书图文，第 594 页](../../scans/p0619/b004.png)](../../scans/p0619/b004.png)

<img class="inline-scan" src="../../scans/p0619/i018.png" alt="原书行内记号" width="20" height="30" style="width:0.279em;height:auto;vertical-align:0.279em"> 我们再次指出，该定理可对更广泛的函数类加以证明（参见，例如，第 <img class="inline-scan" src="../../scans/p0619/i019.png" alt="原书行内记号" width="125" height="62" style="width:1.744em;height:auto;vertical-align:-0.153em"> 节）。然而，此处所陈述的结果已足以应付大多数应用。

[![原书图文，第 594 页](../../scans/p0619/b005.png)](../../scans/p0619/b005.png)

<a id="page-620"></a>

## 第 595 页

[原始扫描页](../../scans/p0620.png)

值 <img class="inline-scan" src="../notation/p0620/m001.png" alt="原书行内记号" width="402" height="87" style="width:5.062em;height:auto;vertical-align:-0.281em"> 间断点必须定义为

[![原书图文，第 595 页](../../scans/p0620/b001.png)](../../scans/p0620/b001.png)

<img class="inline-scan" src="../notation/p0620/expr-0d911a7d2fea5e.png" alt="原书行内公式" width="264" height="65" style="width:4.163em;height:auto;vertical-align:-0.022em"> 为证此，我们将 <a class="formula-context" data-focus="0.63601,0.52703,0.67998,0.62890" href="../../scans/p0620/b001.png" aria-label="在原书图中定位此式">见原式</a> 的“傅里叶多项式”中的系数替换为积分表达式 <img class="inline-scan" src="../../scans/p0620/i001.png" alt="原书行内记号" width="174" height="79" style="width:2.131em;height:auto;vertical-align:-0.220em">，然后交换积分与求和的顺序；于是我们得到

[![原书图文，第 595 页](../../scans/p0620/b002.png)](../../scans/p0620/b002.png)

或者，利用余弦的和公式，

[![原书图文，第 595 页](../../scans/p0620/b003.png)](../../scans/p0620/b003.png)

因此，由 [第 586 页](chapter-08.md#page-611) 中的求和公式 <img class="inline-scan" src="../notation/p0620/m005.png" alt="原书行内记号" width="138" height="81" style="width:1.690em;height:auto;vertical-align:-0.238em">，

[![原书图文，第 595 页](../../scans/p0620/b004.png)](../../scans/p0620/b004.png)

最后，设定 <a class="formula-context" data-focus="0.23180,0.74071,0.37154,0.99526" href="../../scans/p0620/b004.png" aria-label="在原书图中定位此式">见原式</a>，并回顾周期性允许我们将积分区间平移 <img class="inline-scan" src="../notation/p0620/m007.png" alt="原书行内记号" width="44" height="40" style="width:0.539em;height:auto;vertical-align:0.007em">（参见 [第 574 页](chapter-08.md#page-599)），我们得到

[![原书图文，第 595 页](../../scans/p0620/b005.png)](../../scans/p0620/b005.png)

其中 <img class="inline-scan" src="../notation/p0620/m009.png" alt="原书行内记号" width="44" height="41" style="width:0.539em;height:auto;vertical-align:0.008em"> 当然固定。

我们现在证明，当 <img class="inline-scan" src="../notation/p0620/m010.png" alt="原书行内记号" width="246" height="46" style="width:3.003em;height:auto;vertical-align:-0.028em"> 时，<img class="inline-scan" src="../../scans/p0620/i005.png" alt="原书行内记号" width="178" height="79" style="width:2.174em;height:auto;vertical-align:-0.232em"> 趋于 <img class="inline-scan" src="../notation/p0620/m011.png" alt="原书行内记号" width="183" height="87" style="width:2.234em;height:auto;vertical-align:-0.297em"> 或

[![原书图文，第 595 页](../../scans/p0620/b006.png)](../../scans/p0620/b006.png)

因为 <a class="formula-context" data-focus="0.16789,0.24028,0.60437,0.32256" href="../../scans/p0620/b006.png" aria-label="在原书图中定位此式">见原式</a> 对所有 <img class="inline-scan" src="../notation/p0620/expr-2267f135602ada.png" alt="原书行内公式" width="61" height="55" style="width:0.747em;height:auto;vertical-align:-0.152em"> 都有 <img class="inline-scan" src="../notation/p0620/expr-5b232b363a755f.png" alt="原书行内公式" width="128" height="78" style="width:1.567em;height:auto;vertical-align:-0.189em">，1 我们这里只给出 <a class="formula-context" data-focus="0.54711,0.92650,0.58569,0.99787" href="../../scans/p0620/b006.png" aria-label="在原书图中定位此式">见原式</a> 展开为 <img class="inline-scan" src="../notation/p0620/expr-2309b4a593f77a.png" alt="原书行内公式" width="167" height="65" style="width:2.358em;height:auto;vertical-align:-0.188em"> 的 <img class="inline-scan" src="../notation/p0620/expr-959eb6cba94897.png" alt="原书行内公式" width="148" height="66" style="width:2.089em;height:auto;vertical-align:-0.188em"> 的证明，随后由 <img class="inline-scan" src="../../scans/p0620/i007.png" alt="原书行内记号" width="517" height="75" style="width:7.299em;height:auto;vertical-align:-0.282em"> 中给出的代入得到。

<a id="page-621"></a>

## 第 596 页

[原始扫描页](../../scans/p0621.png)

[![原书图文，第 596 页](../../scans/p0621/b001.png)](../../scans/p0621/b001.png)

只须证明变量 t 的两个函数 [f(x + t) − f(x + 0)]/[2 sin(t/2)] 和 [f(x + t) − f(x − 0)]/[2 sin(t/2)] 连同它们的一阶导数，分别在区间 0 ≤ t ≤ π 和 −π ≤ t ≤ 0 上分段连续。那么由基本引理（第 588 页）可知，当 n → ∞ 时，右端两个积分都趋于零，从而得到公式

[![原书图文，第 596 页](../../scans/p0621/b002.png)](../../scans/p0621/b002.png)

因此，只要证明对于固定的 <img class="inline-scan" src="../notation/p0621/m008.png" alt="原书行内记号" width="43" height="40" style="width:0.516em;height:auto;vertical-align:0.008em">，由下式定义的 <img class="inline-scan" src="../../scans/p0621/i006.png" alt="原书行内记号" width="26" height="52" style="width:0.312em;height:auto;vertical-align:-0.036em"> 的函数，

[![原书图文，第 596 页](../../scans/p0621/b003.png)](../../scans/p0621/b003.png)

对于 <img class="inline-scan" src="../notation/p0621/expr-c69af8fcba8343.png" alt="原书行内公式" width="369" height="71" style="width:4.428em;height:auto;vertical-align:-0.076em">，若 <img class="inline-scan" src="../notation/p0621/expr-7b1dfb255e669b.png" alt="原书行内公式" width="442" height="71" style="width:5.304em;height:auto;vertical-align:-0.101em"> 分段连续且其一阶导数分段连续，则当 <img class="inline-scan" src="../../scans/p0621/i007.png" alt="原书行内记号" width="268" height="88" style="width:3.216em;height:auto;vertical-align:-0.276em"> 分段连续时，该函数分段连续。

为确定这些条件对商 <img class="inline-scan" src="../../scans/p0621/i008.png" alt="原书行内记号" width="132" height="84" style="width:1.584em;height:auto;vertical-align:-0.216em"> 成立，我们首先观察到分母仅在 <img class="inline-scan" src="../../scans/p0621/i009.png" alt="原书行内记号" width="211" height="73" style="width:2.532em;height:auto;vertical-align:-0.144em"> 处为零，因此 <img class="inline-scan" src="../notation/p0621/m009.png" alt="原书行内记号" width="49" height="88" style="width:0.588em;height:auto;vertical-align:-0.281em"> 及其一导数除可能在 <img class="inline-scan" src="../../scans/p0621/i011.png" alt="原书行内记号" width="210" height="61" style="width:2.520em;height:auto;vertical-align:-0.024em"> 附近外都是分段连续的。仅在奇点 <img class="inline-scan" src="../../scans/p0621/i012.png" alt="原书行内记号" width="193" height="62" style="width:2.316em;height:auto;vertical-align:0.000em"> 处才可能发生可微性的丧失。因此，我们只需证明：当 <img class="inline-scan" src="../../scans/p0621/i015.png" alt="原书行内记号" width="25" height="52" style="width:0.300em;height:auto;vertical-align:-0.024em"> 分别从正值或负值趋于零时，<img class="inline-scan" src="../../scans/p0621/i013.png" alt="原书行内记号" width="136" height="85" style="width:1.632em;height:auto;vertical-align:-0.252em"> 及其导数 <img class="inline-scan" src="../../scans/p0621/i014.png" alt="原书行内记号" width="159" height="83" style="width:1.908em;height:auto;vertical-align:-0.252em"> 均趋于极限。我们将确实证明这些极限存在，并且它们的值为

[![原书图文，第 596 页](../../scans/p0621/b004.png)](../../scans/p0621/b004.png)

分别

[![原书图文，第 596 页](../../scans/p0621/b005.png)](../../scans/p0621/b005.png)

对于证明，我们引入函数 get)，其中 <img class="inline-scan" src="../notation/p0621/m010.png" alt="原书行内记号" width="535" height="88" style="width:6.420em;height:auto;vertical-align:-0.244em"> 表示 cfo(t) = g(t)h(t)，而因子 <img class="inline-scan" src="../notation/p0621/m011.png" alt="原书行内记号" width="130" height="81" style="width:1.560em;height:auto;vertical-align:-0.232em"> 由

[![原书图文，第 596 页](../../scans/p0621/b006.png)](../../scans/p0621/b006.png)

对于 <img class="inline-scan" src="../notation/p0621/m012.png" alt="原书行内记号" width="213" height="74" style="width:2.556em;height:auto;vertical-align:-0.124em">，我们有（参见 <img class="inline-scan" src="../notation/p0621/m014.png" alt="原书行内记号" width="124" height="81" style="width:1.488em;height:auto;vertical-align:-0.245em"> 中的第 <img class="inline-scan" src="../notation/p0621/m013.png" alt="原书行内记号" width="342" height="86" style="width:4.104em;height:auto;vertical-align:-0.317em"> 章）一个具有连续性的函数，其

[![原书图文，第 596 页](../../scans/p0621/b007.png)](../../scans/p0621/b007.png)

在整个区间 −π ≤ t ≤ π 上具有连续导数，并且 h(0) = 1，h′(0) = 0。因此当 t → 0 时，g(t) 与

[![原书图文，第 596 页](../../scans/p0621/b008.png)](../../scans/p0621/b008.png)

<img class="inline-scan" src="../notation/p0621/expr-2695125d8a06ab.png" alt="原书行内公式" width="130" height="86" style="width:1.560em;height:auto;vertical-align:-0.232em"> 以及 <img class="inline-scan" src="../notation/p0621/expr-e41ec70af08dac.png" alt="原书行内公式" width="154" height="88" style="width:1.848em;height:auto;vertical-align:-0.292em"> 和 <img class="inline-scan" src="../notation/p0621/expr-2bb88cedac5df4.png" alt="原书行内公式" width="615" height="89" style="width:7.380em;height:auto;vertical-align:-0.280em"> 的那些也重合。

现在，在区间 <img class="inline-scan" src="../notation/p0621/expr-12fe8b50e1d57c.png" alt="原书行内公式" width="373" height="72" style="width:4.476em;height:auto;vertical-align:-0.136em"> 内（关于不定式的一般性论述，参见第 <img class="inline-scan" src="../notation/p0621/expr-e4d08e03d12df2.png" alt="原书行内公式" width="328" height="85" style="width:3.936em;height:auto;vertical-align:-0.268em"> 章），由中值定理

<a id="page-622"></a>

## 第 597 页

[原始扫描页](../../scans/p0622.png)

微积分

[![原书图文，第 597 页](../../scans/p0622/b001.png)](../../scans/p0622/b001.png)

在 <img class="inline-scan" src="../notation/p0622/m002.png" alt="原书行内记号" width="44" height="63" style="width:0.513em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0622/m003.png" alt="原书行内记号" width="55" height="66" style="width:0.641em;height:auto;vertical-align:-0.179em"> 之间有一个中间值 <img class="inline-scan" src="../notation/p0622/m001.png" alt="原书行内记号" width="40" height="74" style="width:0.466em;height:auto;vertical-align:-0.133em">，因此对于 <img class="inline-scan" src="../../scans/p0622/i002.png" alt="原书行内记号" width="44" height="64" style="width:0.513em;height:auto;vertical-align:-0.163em">，从而也有 <img class="inline-scan" src="../notation/p0622/m004.png" alt="原书行内记号" width="59" height="77" style="width:0.687em;height:auto;vertical-align:-0.168em"> 趋于零。

[![原书图文，第 597 页](../../scans/p0622/b002.png)](../../scans/p0622/b002.png)

对于导数，我们得到

[![原书图文，第 597 页](../../scans/p0622/b003.png)](../../scans/p0622/b003.png)

再次出现一个分子和分母都趋于零的表达式。

[![原书图文，第 597 页](../../scans/p0622/b004.png)](../../scans/p0622/b004.png)

对于 <img class="inline-scan" src="../notation/p0622/expr-6ba431c537c1ce.png" alt="原书行内公式" width="193" height="64" style="width:2.249em;height:auto;vertical-align:-0.051em"> 为零，且分别具有导数 <img class="inline-scan" src="../notation/p0622/expr-ef2d2b0755a071.png" alt="原书行内公式" width="350" height="90" style="width:4.078em;height:auto;vertical-align:-0.296em"> 和 <img class="inline-scan" src="../notation/p0622/expr-1f0d466a35e180.png" alt="原书行内公式" width="88" height="76" style="width:1.025em;height:auto;vertical-align:-0.180em">。

为确定 <img class="inline-scan" src="../../scans/p0622/i005.png" alt="原书行内记号" width="191" height="61" style="width:2.225em;height:auto;vertical-align:-0.012em"> 的极限，我们利用推广的中值定理 <img class="inline-scan" src="../../scans/p0622/i006.png" alt="原书行内记号" width="382" height="85" style="width:4.450em;height:auto;vertical-align:-0.268em"> 并求得

[![原书图文，第 597 页](../../scans/p0622/b005.png)](../../scans/p0622/b005.png)

当 <img class="inline-scan" src="../notation/p0622/m005.png" alt="原书行内记号" width="45" height="62" style="width:0.524em;height:auto;vertical-align:-0.248em"> 介于 <img class="inline-scan" src="../notation/p0622/m006.png" alt="原书行内记号" width="44" height="64" style="width:0.513em;height:auto;vertical-align:-0.027em"> 与 <img class="inline-scan" src="../notation/p0622/m007.png" alt="原书行内记号" width="45" height="54" style="width:0.524em;height:auto;vertical-align:-0.015em"> 之间时，对于 <img class="inline-scan" src="../notation/p0622/m008.png" alt="原书行内记号" width="194" height="63" style="width:2.260em;height:auto;vertical-align:-0.015em">，我们有 <img class="inline-scan" src="../notation/p0622/m009.png" alt="原书行内记号" width="233" height="82" style="width:2.715em;height:auto;vertical-align:-0.225em">；因此，如前所述，<img class="inline-scan" src="../notation/p0622/m010.png" alt="原书行内记号" width="1158" height="90" style="width:13.491em;height:auto;vertical-align:-0.283em">。同样的推理适用于 <img class="inline-scan" src="../../scans/p0622/i007.png" alt="原书行内记号" width="42" height="52" style="width:0.489em;height:auto;vertical-align:-0.012em"> 的负值。因此，我们应用引理的合法性得以确立，主要定理亦得证。

再次可以断言，所得结果对于微积分及其应用中产生的所有需求而言已绰绰有余。然而，自狄利克雷的原始工作起，数学家们的理论兴趣往往致力于更大的普遍性，即试图扩展函数的更广泛类。¹ 这些努力促使对函数和积分的概念进行了更精细的分析，并推动了高级傅里叶分析作为一门吸引人的专门领域的形成，不过，这必须超出本书的范围。

[![原书图文，第 597 页](../../scans/p0622/b006.png)](../../scans/p0622/b006.png)

<img class="inline-scan" src="../../scans/p0622/i009.png" alt="原书行内记号" width="21" height="30" style="width:0.293em;height:auto;vertical-align:0.293em"> 可以指出，存在不能展开为傅里叶级数的连续函数。此外，存在由收敛三角级数表示的函数 <img class="inline-scan" src="../../scans/p0622/i011.png" alt="原书行内记号" width="129" height="73" style="width:1.800em;height:auto;vertical-align:-0.265em">，然而这些函数并非具有表达式 <img class="inline-scan" src="../../scans/p0622/i012.png" alt="原书行内记号" width="116" height="63" style="width:1.619em;height:auto;vertical-align:-0.167em"> 作为系数的傅里叶级数。这样的例子表明，对于精细的研究，有必要区分一般的三角级数与特定的傅里叶级数。对我们而言，它们还说明了比连续性条件更为严格的限制确实是适当的，尽管我们在主要定理中以及在第 <img class="inline-scan" src="../notation/p0622/m011.png" alt="原书行内记号" width="88" height="54" style="width:1.228em;height:auto;vertical-align:-0.046em"> 节给出的扩展中所假设的限制实际上比真正需要的要严厉得多。（关于一般理论，参见）

[![原书图文，第 597 页](../../scans/p0622/b007.png)](../../scans/p0622/b007.png)

三角级论，A. 齐格蒙德著，切萨皮出版 <img class="inline-scan" src="../notation/p0622/m012.png" alt="原书行内记号" width="329" height="65" style="width:4.591em;height:auto;vertical-align:-0.144em">。

<a id="page-623"></a>

## 第 598 页

[原始扫描页](../../scans/p0623.png)

### 8.5 傅里叶级数的例子 {#chapter-08-s5}

[![8.5 傅里叶级数的例子](../../scans/p0623/b001.png)](../../scans/p0623/b001.png)

[![原书图文，第 598 页](../../scans/p0623/b002.png)](../../scans/p0623/b002.png)

<img class="inline-scan" src="../notation/p0623/m001.png" alt="原书行内记号" width="64" height="44" style="width:0.768em;height:auto;vertical-align:-0.052em"> 前言 我们假设，对于函数 <img class="inline-scan" src="../notation/p0623/m002.png" alt="原书行内记号" width="155" height="87" style="width:1.842em;height:auto;vertical-align:-0.314em">，其周期为 <img class="inline-scan" src="../notation/p0623/m003.png" alt="原书行内记号" width="111" height="63" style="width:1.319em;height:auto;vertical-align:-0.052em">。如果 <img class="inline-scan" src="../notation/p0623/m004.png" alt="原书行内记号" width="154" height="87" style="width:1.830em;height:auto;vertical-align:-0.290em"> 是偶函数 <img class="inline-scan" src="../../scans/p0623/i003.png" alt="原书行内记号" width="363" height="84" style="width:4.313em;height:auto;vertical-align:-0.273em">，那么显然 <img class="inline-scan" src="../../scans/p0623/i004.png" alt="原书行内记号" width="392" height="85" style="width:4.657em;height:auto;vertical-align:-0.285em"> 是奇函数，<img class="inline-scan" src="../notation/p0623/m005.png" alt="原书行内记号" width="531" height="86" style="width:6.309em;height:auto;vertical-align:-0.290em"> 是偶函数，因此

[![原书图文，第 598 页](../../scans/p0623/b003.png)](../../scans/p0623/b003.png)

我们得到一个“余弦级数”。另一方面，如果函数 <img class="inline-scan" src="../notation/p0623/m006.png" alt="原书行内记号" width="158" height="88" style="width:1.877em;height:auto;vertical-align:-0.313em"> 是奇函数，那么

[![原书图文，第 598 页](../../scans/p0623/b004.png)](../../scans/p0623/b004.png)

我们得到一个“正弦 <img class="inline-scan" src="../notation/p0623/m007.png" alt="原书行内记号" width="281" height="64" style="width:3.339em;height:auto;vertical-align:-0.052em"> <img class="inline-scan" src="../notation/p0623/m008.png" alt="原书行内记号" width="61" height="63" style="width:0.732em;height:auto;vertical-align:-0.041em"> 展开式”，对于函数 <img class="inline-scan" src="../notation/p0623/m010.png" alt="原书行内记号" width="339" height="86" style="width:4.068em;height:auto;vertical-align:-0.269em">，当函数为偶函数 <img class="inline-scan" src="../../scans/p0623/i008.png" alt="原书行内记号" width="88" height="74" style="width:1.046em;height:auto;vertical-align:-0.154em"> 时，通过两次分部积分可得

[![原书图文，第 598 页](../../scans/p0623/b005.png)](../../scans/p0623/b005.png)

从而得到展开式

[![原书图文，第 598 页](../../scans/p0623/b006.png)](../../scans/p0623/b006.png)

逐项微分该级数并除以 <img class="inline-scan" src="../../scans/p0623/i009.png" alt="原书行内记号" width="59" height="72" style="width:0.701em;height:auto;vertical-align:-0.154em">，我们形式地恢复了先前为 <img class="inline-scan" src="../../scans/p0623/i011.png" alt="原书行内记号" width="327" height="85" style="width:3.885em;height:auto;vertical-align:-0.250em"> 得到的级数 <img class="inline-scan" src="../../scans/p0623/i010.png" alt="原书行内记号" width="459" height="84" style="width:5.453em;height:auto;vertical-align:-0.285em">。

[![原书图文，第 598 页](../../scans/p0623/b007.png)](../../scans/p0623/b007.png)

（见图 <img class="inline-scan" src="../../scans/p0623/i012.png" alt="原书行内记号" width="149" height="76" style="width:1.770em;height:auto;vertical-align:-0.190em">。对于此奇函数，我们有

[![原书图文，第 598 页](../../scans/p0623/b008.png)](../../scans/p0623/b008.png)

因此，如果<img class="inline-scan" src="../notation/p0623/expr-daaa1201ea0076.png" alt="原书行内公式" width="385" height="76" style="width:5.310em;height:auto;vertical-align:-0.295em">最初仅在区间内给出<img class="inline-scan" src="../notation/p0623/expr-898933c1e1b8bb.png" alt="原书行内公式" width="343" height="62" style="width:4.731em;height:auto;vertical-align:-0.116em">因此，我们可以将其延拓至区间<img class="inline-scan" src="../../scans/p0623/i013.png" alt="原书行内记号" width="382" height="57" style="width:5.269em;height:auto;vertical-align:-0.083em">要么作为奇函数，要么作为偶函数，因此对于较小的区间<img class="inline-scan" src="../../scans/p0623/i014.png" alt="原书行内记号" width="322" height="57" style="width:4.441em;height:auto;vertical-align:-0.097em">或者可以得到一个正弦级数，或者可以得到一个余弦级数。

<a id="page-624"></a>

## 第 599 页

[原始扫描页](../../scans/p0624.png)

[![原书图文，第 599 页](../../scans/p0624/b001.png)](../../scans/p0624/b001.png)

图 8.9。

利用公式

[![原书图文，第 599 页](../../scans/p0624/b002.png)](../../scans/p0624/b002.png)

我们发现 <a class="formula-context" data-focus="0.16199,0.23970,0.22029,0.32073" href="../../scans/p0624/b002.png" aria-label="在原书图中定位此式">见原式</a>。因此，我们得到级数

[![原书图文，第 599 页](../../scans/p0624/b003.png)](../../scans/p0624/b003.png)

将针对 <img class="inline-scan" src="../notation/p0624/m001.png" alt="原书行内记号" width="314" height="87" style="width:3.731em;height:auto;vertical-align:-0.254em"> 求得的级数 <img class="inline-scan" src="../../scans/p0624/i001.png" alt="原书行内记号" width="471" height="84" style="width:5.596em;height:auto;vertical-align:-0.285em"> 相加，可得

[![原书图文，第 599 页](../../scans/p0624/b004.png)](../../scans/p0624/b004.png)

当在区间 <img class="inline-scan" src="../../scans/p0624/i004.png" alt="原书行内记号" width="454" height="63" style="width:5.394em;height:auto;vertical-align:-0.083em"> 内等于 <img class="inline-scan" src="../../scans/p0624/i003.png" alt="原书行内记号" width="241" height="43" style="width:2.863em;height:auto;vertical-align:0.012em"> 的函数被周期延拓至该区间之外时，其表现出的不连续点 <img class="inline-scan" src="../notation/p0624/m002.png" alt="原书行内记号" width="109" height="79" style="width:1.295em;height:auto;vertical-align:-0.194em"> 图 <img class="inline-scan" src="../notation/p0624/m003.png" alt="原书行内记号" width="134" height="79" style="width:1.592em;height:auto;vertical-align:-0.218em"> 与函数 <img class="inline-scan" src="../notation/p0624/m004.png" alt="原书行内记号" width="142" height="86" style="width:1.687em;height:auto;vertical-align:-0.242em"> 所考虑的情形相同

[![原书图文，第 599 页](../../scans/p0624/b005.png)](../../scans/p0624/b005.png)

在 <img class="inline-scan" src="../notation/p0624/expr-d7d475e70f75d9.png" alt="原书行内公式" width="162" height="64" style="width:1.925em;height:auto;vertical-align:-0.028em"> 节的早些时候，另一方面，函数 <img class="inline-scan" src="../notation/p0624/expr-060ca48836b39d.png" alt="原书行内公式" width="462" height="80" style="width:5.489em;height:auto;vertical-align:-0.194em">

<a id="page-625"></a>

## 第 600 页

[原始扫描页](../../scans/p0625.png)

周期延拓后，函数在区间端点处仍保持连续，事实上其导数也保持连续，因为不连续点被因子 <img class="inline-scan" src="../../scans/p0625/i001.png" alt="原书行内记号" width="354" height="73" style="width:4.165em;height:auto;vertical-align:-0.153em"> 消除，而该因子及其导数均在区间端点处为零。这解释了为何级数 <img class="inline-scan" src="../notation/p0625/m001.png" alt="原书行内记号" width="135" height="81" style="width:1.588em;height:auto;vertical-align:-0.216em"> 对所有 <img class="inline-scan" src="../notation/p0625/m002.png" alt="原书行内记号" width="62" height="57" style="width:0.729em;height:auto;vertical-align:-0.169em"> 一致收敛，这一点显而易见，

[![原书图文，第 600 页](../../scans/p0625/b001.png)](../../scans/p0625/b001.png)

比较 <a class="formula-context" data-focus="0.18545,0.08819,0.30239,0.14534" href="../../scans/p0625/b001.png" aria-label="在原书图中定位此式">见原式</a> 级数 <a class="formula-context" data-focus="0.40365,0.08819,0.44614,0.14534" href="../../scans/p0625/b001.png" aria-label="在原书图中定位此式">见原式</a> 的常数项 <a class="formula-context" data-focus="0.68998,0.08819,0.90847,0.14534" href="../../scans/p0625/b001.png" aria-label="在原书图中定位此式">见原式</a>……

<img class="inline-scan" src="../notation/p0625/expr-b98288bb19baf4.png" alt="原书行内公式" width="63" height="65" style="width:0.734em;height:auto;vertical-align:-0.051em">函数 <img class="inline-scan" src="../notation/p0625/expr-ef8e073c06d7af.png" alt="原书行内公式" width="361" height="88" style="width:4.206em;height:auto;vertical-align:-0.284em">。对于这个偶函数，<img class="inline-scan" src="../notation/p0625/expr-8ee06b351b4a42.png" alt="原书行内公式" width="247" height="80" style="width:2.906em;height:auto;vertical-align:-0.204em">，且 a<sub>ν</sub> = (2/π) ∫<sub>0</sub><sup>π</sup> x cos(νx) dx。分部积分即得右边的积分值：若 <img class="inline-scan" src="../notation/p0625/m003.png" alt="原书行内记号" width="38" height="42" style="width:0.447em;height:auto;vertical-align:-0.028em"> 为偶数且 <img class="inline-scan" src="../notation/p0625/m004.png" alt="原书行内记号" width="158" height="77" style="width:1.859em;height:auto;vertical-align:-0.193em">，则值为零；若 ν 为奇数，则为 −2/ν²。

代入 <img class="inline-scan" src="../notation/p0625/m006.png" alt="原书行内记号" width="230" height="75" style="width:2.706em;height:auto;vertical-align:-0.169em">，我们得到如下著名的公式：

[![原书图文，第 600 页](../../scans/p0625/b002.png)](../../scans/p0625/b002.png)

<img class="inline-scan" src="../../scans/p0625/i003.png" alt="原书行内记号" width="152" height="62" style="width:1.771em;height:auto;vertical-align:-0.035em"> 分段常数函数 由方程定义的函数

[![原书图文，第 600 页](../../scans/p0625/b003.png)](../../scans/p0625/b003.png)

对于图 <img class="inline-scan" src="../notation/p0625/m007.png" alt="原书行内记号" width="381" height="85" style="width:4.482em;height:auto;vertical-align:-0.275em"> 所示的 <a class="formula-context" data-focus="0.69269,0.01548,0.98954,0.26126" href="../../scans/p0625/b003.png" aria-label="在原书图中定位此式">见原式</a>，它是奇函数。因此 <img class="inline-scan" src="../notation/p0625/m008.png" alt="原书行内记号" width="232" height="80" style="width:2.729em;height:auto;vertical-align:-0.217em"> 和 <img class="inline-scan" src="../notation/p0625/m009.png" alt="原书行内记号" width="112" height="64" style="width:1.318em;height:auto;vertical-align:-0.039em"> 是偶函数。

[![原书图文，第 600 页](../../scans/p0625/b004.png)](../../scans/p0625/b004.png)

<img class="inline-scan" src="../notation/p0625/m010.png" alt="原书行内记号" width="189" height="67" style="width:2.224em;height:auto;vertical-align:-0.027em"> 奇函数，

<a id="page-626"></a>

## 第 601 页

[原始扫描页](../../scans/p0626.png)

[![原书图文，第 601 页](../../scans/p0626/b001.png)](../../scans/p0626/b001.png)

因此，该函数的傅里叶级数为 <img class="inline-scan" src="../notation/p0626/expr-49d700185c996c.png" alt="原书行内公式" width="279" height="80" style="width:3.348em;height:auto;vertical-align:-0.208em">；特别地，这再次给出了莱布尼茨级数。

图 8.10。

级数 <img class="inline-scan" src="../../scans/p0626/i001.png" alt="原书行内记号" width="132" height="76" style="width:1.584em;height:auto;vertical-align:-0.180em"> 可利用逐项求导，从 <img class="inline-scan" src="../../scans/p0626/i003.png" alt="原书行内记号" width="154" height="77" style="width:1.848em;height:auto;vertical-align:-0.180em"> 中给出的 <img class="inline-scan" src="../../scans/p0626/i002.png" alt="原书行内记号" width="73" height="77" style="width:0.876em;height:auto;vertical-align:-0.204em"> 的级数形式地推导出来。

[![原书图文，第 601 页](../../scans/p0626/b002.png)](../../scans/p0626/b002.png)

<img class="inline-scan" src="../notation/p0626/m001.png" alt="原书行内记号" width="63" height="78" style="width:0.741em;height:auto;vertical-align:-0.204em">函数 sin <img class="inline-scan" src="../notation/p0626/m002.png" alt="原书行内记号" width="58" height="78" style="width:0.682em;height:auto;vertical-align:-0.180em">偶函数 <img class="inline-scan" src="../notation/p0626/m003.png" alt="原书行内记号" width="557" height="86" style="width:6.684em;height:auto;vertical-align:-0.292em"> 在区间 <img class="inline-scan" src="../notation/p0626/m004.png" alt="原书行内记号" width="60" height="78" style="width:0.720em;height:auto;vertical-align:-0.220em"> 上可以展开为余弦级数，其系数 <img class="inline-scan" src="../../scans/p0626/i004.png" alt="原书行内记号" width="66" height="61" style="width:0.792em;height:auto;vertical-align:-0.216em"> 由下述计算给出：

[![原书图文，第 601 页](../../scans/p0626/b003.png)](../../scans/p0626/b003.png)

如果 <img class="inline-scan" src="../notation/p0626/m005.png" alt="原书行内记号" width="36" height="41" style="width:0.432em;height:auto;vertical-align:-0.017em"> 是奇数，如果 <img class="inline-scan" src="../notation/p0626/m006.png" alt="原书行内记号" width="35" height="41" style="width:0.420em;height:auto;vertical-align:-0.017em"> 是偶数。

因此，我们将 <img class="inline-scan" src="../../scans/p0626/i005.png" alt="原书行内记号" width="75" height="61" style="width:0.900em;height:auto;vertical-align:-0.012em"> 写在 <img class="inline-scan" src="../../scans/p0626/i006.png" alt="原书行内记号" width="53" height="52" style="width:0.636em;height:auto;vertical-align:-0.168em"> 的位置上。

[![原书图文，第 601 页](../../scans/p0626/b004.png)](../../scans/p0626/b004.png)

<a id="page-627"></a>

## 第 602 页

[原始扫描页](../../scans/p0627.png)

<img class="inline-scan" src="../../scans/p0627/i001.png" alt="原书行内记号" width="66" height="58" style="width:0.776em;height:auto;vertical-align:-0.200em"> <img class="inline-scan" src="../../scans/p0627/i002.png" alt="原书行内记号" width="249" height="65" style="width:2.929em;height:auto;vertical-align:-0.259em"> 的展开，余切函数的部分分式分解，正弦函数的无穷乘积。

[![原书图文，第 602 页](../../scans/p0627/b001.png)](../../scans/p0627/b001.png)

函数 <img class="inline-scan" src="../notation/p0627/expr-ba3791618659f9.png" alt="原书行内公式" width="510" height="87" style="width:6.059em;height:auto;vertical-align:-0.253em"> 在 <img class="inline-scan" src="../notation/p0627/expr-a85139afb485e8.png" alt="原书行内公式" width="484" height="70" style="width:5.751em;height:auto;vertical-align:-0.158em"> 范围内，当 <img class="inline-scan" src="../notation/p0627/expr-d0aae2b1fd82f4.png" alt="原书行内公式" width="51" height="61" style="width:0.606em;height:auto;vertical-align:-0.253em"> 不是整数时，它是偶函数；因此 <img class="inline-scan" src="../notation/p0627/m001.png" alt="原书行内记号" width="254" height="81" style="width:3.018em;height:auto;vertical-align:-0.230em"> 而

[![原书图文，第 602 页](../../scans/p0627/b002.png)](../../scans/p0627/b002.png)

因此，我们有

[![原书图文，第 602 页](../../scans/p0627/b003.png)](../../scans/p0627/b003.png)

该函数以 <img class="inline-scan" src="../../scans/p0627/i004.png" alt="原书行内记号" width="91" height="60" style="width:1.081em;height:auto;vertical-align:-0.024em"> 为周期，从区间……延拓

[![原书图文，第 602 页](../../scans/p0627/b004.png)](../../scans/p0627/b004.png)

<img class="inline-scan" src="../notation/p0627/expr-00b3acfeb12d8d.png" alt="原书行内公式" width="464" height="65" style="width:5.513em;height:auto;vertical-align:-0.111em"> 在点 <img class="inline-scan" src="../notation/p0627/expr-6085b7cfad2c1b.png" alt="原书行内公式" width="317" height="65" style="width:3.766em;height:auto;vertical-align:-0.111em"> 处保持连续。将 <img class="inline-scan" src="../notation/p0627/m002.png" alt="原书行内记号" width="237" height="55" style="width:2.816em;height:auto;vertical-align:-0.171em"> 代入方程两边并除以 <img class="inline-scan" src="../notation/p0627/m003.png" alt="原书行内记号" width="241" height="82" style="width:2.863em;height:auto;vertical-align:-0.254em">，并将 <img class="inline-scan" src="../notation/p0627/m004.png" alt="原书行内记号" width="43" height="40" style="width:0.511em;height:auto;vertical-align:-0.005em"> 写作 <img class="inline-scan" src="../../scans/p0627/i005.png" alt="原书行内记号" width="71" height="58" style="width:0.844em;height:auto;vertical-align:-0.214em">，我们得到方程

[![原书图文，第 602 页](../../scans/p0627/b005.png)](../../scans/p0627/b005.png)

这是将余元切分解为部分分式（类似于在第 <img class="inline-scan" src="../../scans/p0627/i006.png" alt="原书行内记号" width="352" height="84" style="width:4.182em;height:auto;vertical-align:-0.285em"> 章中讨论的有理函数的有限部分分式分解），这是分析学中一个非常重要的公式。

我们将该级数写成如下形式

[![原书图文，第 602 页](../../scans/p0627/b006.png)](../../scans/p0627/b006.png)

如果 <img class="inline-scan" src="../notation/p0627/expr-6a3e363080f4cd.png" alt="原书行内公式" width="44" height="40" style="width:0.523em;height:auto;vertical-align:0.019em"> 位于区间 <a class="formula-context" data-focus="0.32207,0.58430,0.54020,0.79428" href="../../scans/p0627/b006.png" aria-label="在原书图中定位此式">见原式</a> 内，则右端的第 <a class="formula-context" data-focus="0.60368,0.58430,0.64804,0.79428" href="../../scans/p0627/b006.png" aria-label="在原书图中定位此式">见原式</a> 项的绝对值小于 <img class="inline-scan" src="../notation/p0627/m005.png" alt="原书行内记号" width="503" height="87" style="width:5.976em;height:auto;vertical-align:-0.289em">。因此，该级数在此区间内一致收敛，并可逐项积分。将等式两边同时乘以 <img class="inline-scan" src="../../scans/p0627/i007.png" alt="原书行内记号" width="49" height="35" style="width:0.582em;height:auto;vertical-align:0.024em"> 并积分，我们得到

[![原书图文，第 602 页](../../scans/p0627/b007.png)](../../scans/p0627/b007.png)

<a id="page-628"></a>

## 第 603 页

[原始扫描页](../../scans/p0628.png)

在左侧和

[![原书图文，第 603 页](../../scans/p0628/b001.png)](../../scans/p0628/b001.png)

在右边。因此

[![原书图文，第 603 页](../../scans/p0628/b002.png)](../../scans/p0628/b002.png)

如果我们从对数过渡到指数函数，则有

[![原书图文，第 603 页](../../scans/p0628/b003.png)](../../scans/p0628/b003.png)

因此，我们得到了著名的正弦无穷乘积表达式。1 在此结果中，代入 <img class="inline-scan" src="../notation/p0628/m001.png" alt="原书行内记号" width="229" height="80" style="width:2.748em;height:auto;vertical-align:-0.209em">，即可得到华里斯乘积。

[![原书图文，第 603 页](../../scans/p0628/b004.png)](../../scans/p0628/b004.png)

如前在 [第 281 页](chapter-03.md#page-306)。 中所推导

[![原书图文，第 603 页](../../scans/p0628/b005.png)](../../scans/p0628/b005.png)

<img class="inline-scan" src="../notation/p0628/m002.png" alt="原书行内记号" width="63" height="62" style="width:0.741em;height:auto;vertical-align:-0.051em"> 进一步举例 通过类似前述的简要计算，我们获得进一步的展开式例子。

由 <img class="inline-scan" src="../notation/p0628/expr-b7f92f2fe92e59.png" alt="原书行内公式" width="817" height="87" style="width:9.804em;height:auto;vertical-align:-0.292em"> 定义的 <img class="inline-scan" src="../notation/p0628/expr-6614ae3ea8b257.png" alt="原书行内公式" width="622" height="87" style="width:7.464em;height:auto;vertical-align:-0.292em"> 在 <a class="formula-context" data-focus="0.88908,0.00000,0.98460,0.16528" href="../../scans/p0628/b006.png" aria-label="在原书图中定位此式">见原式</a> <a class="formula-context" data-focus="0.00820,0.16528,0.09352,0.33251" href="../../scans/p0628/b006.png" aria-label="在原书图中定位此式">见原式</a> 范围内可展开为级数

[![原书图文，第 603 页](../../scans/p0628/b006.png)](../../scans/p0628/b006.png)

将 <img class="inline-scan" src="../notation/p0628/m003.png" alt="原书行内记号" width="258" height="79" style="width:3.096em;height:auto;vertical-align:-0.197em"> 代入并利用关系式 <img class="inline-scan" src="../notation/p0628/m004.png" alt="原书行内记号" width="972" height="83" style="width:11.664em;height:auto;vertical-align:-0.245em">，可得正割函数的部分分式分解，即函数 <img class="inline-scan" src="../../scans/p0628/i002.png" alt="原书行内记号" width="340" height="83" style="width:4.080em;height:auto;vertical-align:-0.252em"> 的分解；该展开式为

[![原书图文，第 603 页](../../scans/p0628/b007.png)](../../scans/p0628/b007.png)

在此，我们将 <img class="inline-scan" src="../notation/p0628/m005.png" alt="原书行内记号" width="43" height="40" style="width:0.516em;height:auto;vertical-align:0.007em"> 写在了 <img class="inline-scan" src="../notation/p0628/m006.png" alt="原书行内记号" width="109" height="84" style="width:1.308em;height:auto;vertical-align:-0.257em"> <img class="inline-scan" src="../../scans/p0628/i003.png" alt="原书行内记号" width="20" height="30" style="width:0.276em;height:auto;vertical-align:0.317em"> 的位置上。这个公式特别有趣，因为它直接表明函数 <img class="inline-scan" src="../../scans/p0628/i004.png" alt="原书行内记号" width="175" height="52" style="width:2.414em;height:auto;vertical-align:0.000em"> 在点 <img class="inline-scan" src="../notation/p0628/m007.png" alt="原书行内记号" width="487" height="65" style="width:6.717em;height:auto;vertical-align:-0.184em"> 处为零……在这方面，它对应于多项式在已知其根时的因式分解。

<a id="page-629"></a>

## 第 604 页

[原始扫描页](../../scans/p0629.png)

与 <img class="inline-scan" src="../notation/p0629/m001.png" alt="原书行内记号" width="136" height="82" style="width:1.584em;height:auto;vertical-align:-0.225em"> 和 <img class="inline-scan" src="../notation/p0629/m002.png" alt="原书行内记号" width="134" height="82" style="width:1.561em;height:auto;vertical-align:-0.213em"> 类似的级数，对应于双曲函数 <img class="inline-scan" src="../../scans/p0629/i002.png" alt="原书行内记号" width="273" height="83" style="width:3.181em;height:auto;vertical-align:-0.256em"> 和 <a class="formula-context" data-focus="0.07787,0.00000,0.39449,0.16162" href="../../scans/p0629/b001.png" aria-label="在原书图中定位此式">见原式</a> 为

[![原书图文，第 604 页](../../scans/p0629/b001.png)](../../scans/p0629/b001.png)

### 8.6 收敛性的进一步讨论 {#chapter-08-s6}

[![原书图文，第 604 页](../../scans/p0629/b002.png)](../../scans/p0629/b002.png)

对傅里叶系数 <img class="inline-scan" src="../../scans/p0629/i003.png" alt="原书行内记号" width="185" height="87" style="width:2.155em;height:auto;vertical-align:-0.291em"> 的更细致考察，很容易得出以下关于第 <img class="inline-scan" src="../../scans/p0629/i004.png" alt="原书行内记号" width="427" height="84" style="width:4.975em;height:auto;vertical-align:-0.268em"> <img class="inline-scan" src="../../scans/p0629/i005.png" alt="原书行内记号" width="93" height="79" style="width:1.083em;height:auto;vertical-align:-0.221em"> 节主要定理的推论。傅里叶级数 <img class="inline-scan" src="../../scans/p0629/i006.png" alt="原书行内记号" width="426" height="85" style="width:4.963em;height:auto;vertical-align:-0.268em"> 对所有满足如下放宽条件的周期函数收敛于 <img class="inline-scan" src="../../scans/p0629/i007.png" alt="原书行内记号" width="151" height="85" style="width:1.759em;height:auto;vertical-align:-0.280em">，即 <img class="inline-scan" src="../../scans/p0629/i008.png" alt="原书行内记号" width="154" height="85" style="width:1.794em;height:auto;vertical-align:-0.256em"> 及其一阶导数 <img class="inline-scan" src="../notation/p0629/m003.png" alt="原书行内记号" width="179" height="89" style="width:2.085em;height:auto;vertical-align:-0.284em"> 仅分段连续，或者说，函数仅分段光滑。

<img class="inline-scan" src="../notation/p0629/m004.png" alt="原书行内记号" width="96" height="82" style="width:1.118em;height:auto;vertical-align:-0.248em"> 若周期性的分段光滑 <img class="inline-scan" src="../../scans/p0629/i011.png" alt="原书行内记号" width="455" height="84" style="width:5.301em;height:auto;vertical-align:-0.268em"> 是连续的，则收敛是绝对且一致的。

<img class="inline-scan" src="../../scans/p0629/i012.png" alt="原书行内记号" width="90" height="80" style="width:1.049em;height:auto;vertical-align:-0.233em"> 若分段光滑函数 <img class="inline-scan" src="../../scans/p0629/i013.png" alt="原书行内记号" width="156" height="86" style="width:1.817em;height:auto;vertical-align:-0.268em"> 存在跳跃间断点，则在不包含间断点的每个闭区间上，收敛是均匀的。

[![原书图文，第 604 页](../../scans/p0629/b004.png)](../../scans/p0629/b004.png)

<img class="inline-scan" src="../../scans/p0629/i014.png" alt="原书行内记号" width="93" height="80" style="width:1.083em;height:auto;vertical-align:-0.210em"> 的证明依赖于贝塞尔的一个简单不等式，而 <img class="inline-scan" src="../notation/p0629/m005.png" alt="原书行内记号" width="96" height="81" style="width:1.118em;height:auto;vertical-align:-0.238em"> 和 <img class="inline-scan" src="../notation/p0629/m006.png" alt="原书行内记号" width="92" height="82" style="width:1.072em;height:auto;vertical-align:-0.238em"> 的证明则需要用到第 <img class="inline-scan" src="../../scans/p0629/i016.png" alt="原书行内记号" width="436" height="84" style="width:5.080em;height:auto;vertical-align:-0.280em"> 节的结果。

[![原书图文，第 604 页](../../scans/p0629/b005.png)](../../scans/p0629/b005.png)

<img class="inline-scan" src="../notation/p0629/m007.png" alt="原书行内记号" width="63" height="64" style="width:0.734em;height:auto;vertical-align:-0.063em"> 贝塞尔不等式 该不等式给出了任意分段连续（未必可导）函数的傅里叶系数的界限。它断言

[![原书图文，第 604 页](../../scans/p0629/b006.png)](../../scans/p0629/b006.png)

其中，上界 <a class="formula-context" data-focus="0.25236,0.72064,0.52700,0.90825" href="../../scans/p0629/b006.png" aria-label="在原书图中定位此式">见原式</a> 是由函数 <img class="inline-scan" src="../../scans/p0629/i017.png" alt="原书行内记号" width="148" height="84" style="width:1.724em;height:auto;vertical-align:-0.280em"> 确定的一个常数，既不依赖于各个傅里叶系数 <img class="inline-scan" src="../../scans/p0629/i018.png" alt="原书行内记号" width="193" height="85" style="width:2.249em;height:auto;vertical-align:-0.256em">，也不依赖于数 <img class="inline-scan" src="../../scans/p0629/i019.png" alt="原书行内记号" width="59" height="42" style="width:0.687em;height:auto;vertical-align:0.000em">。在复傅里叶系数 <img class="inline-scan" src="../../scans/p0629/i020.png" alt="原书行内记号" width="374" height="78" style="width:4.357em;height:auto;vertical-align:-0.163em"> [第 585 页](chapter-08.md#page-610)， 的情况下，贝塞尔不等式可立即写成如下形式：

[![原书图文，第 604 页](../../scans/p0629/b007.png)](../../scans/p0629/b007.png)

<a id="page-630"></a>

## 第 605 页

[原始扫描页](../../scans/p0630.png)

不等式是显然事实  的直接推论

[![原书图文，第 605 页](../../scans/p0630/b001.png)](../../scans/p0630/b001.png)

我们通过展开积分号下的平方，并结合正交关系 <img class="inline-scan" src="../../scans/p0630/i001.png" alt="原书行内记号" width="400" height="83" style="width:4.800em;height:auto;vertical-align:-0.264em"> 以及傅里叶系数的定义 <img class="inline-scan" src="../notation/p0630/m001.png" alt="原书行内记号" width="426" height="85" style="width:5.112em;height:auto;vertical-align:-0.304em"> 来评估该积分；通过对各项进行积分，我们立即得到上述形式 (38) 的贝塞尔不等式。

由于贝塞尔不等式左端随 <img class="inline-scan" src="../notation/p0630/m002.png" alt="原书行内记号" width="42" height="43" style="width:0.504em;height:auto;vertical-align:-0.053em"> 单调递增，而上界 <img class="inline-scan" src="../../scans/p0630/i004.png" alt="原书行内记号" width="110" height="61" style="width:1.320em;height:auto;vertical-align:-0.012em"> 固定，故可取极限 <img class="inline-scan" src="../../scans/p0630/i005.png" alt="原书行内记号" width="246" height="44" style="width:2.952em;height:auto;vertical-align:-0.036em"> 并推知该不等式

[![原书图文，第 605 页](../../scans/p0630/b003.png)](../../scans/p0630/b003.png)

是有效的。不等式 (39) 对分段连续的 <img class="inline-scan" src="../notation/p0630/m003.png" alt="原书行内记号" width="441" height="88" style="width:5.292em;height:auto;vertical-align:-0.292em"> 的傅里叶系数成立，即使 <img class="inline-scan" src="../notation/p0630/m004.png" alt="原书行内记号" width="360" height="85" style="width:4.320em;height:auto;vertical-align:-0.280em"> 不能由级数 <img class="inline-scan" src="../notation/p0630/m005.png" alt="原书行内记号" width="178" height="81" style="width:2.136em;height:auto;vertical-align:-0.233em"> 或 <img class="inline-scan" src="../notation/p0630/m006.png" alt="原书行内记号" width="196" height="79" style="width:2.352em;height:auto;vertical-align:-0.221em"> 表示。顺便说一下，我们将在第 <img class="inline-scan" src="../../scans/p0630/i007.png" alt="原书行内记号" width="145" height="62" style="width:1.740em;height:auto;vertical-align:-0.024em"> 节中证明，若将不等式符号改为等号，贝塞尔不等式 <img class="inline-scan" src="../../scans/p0630/i008.png" alt="原书行内记号" width="133" height="78" style="width:1.596em;height:auto;vertical-align:-0.192em"> 依然有效。

<img class="inline-scan" src="../../scans/p0630/i009.png" alt="原书行内记号" width="91" height="57" style="width:1.110em;height:auto;vertical-align:-0.037em"> 推论 <img class="inline-scan" src="../notation/p0630/m007.png" alt="原书行内记号" width="288" height="77" style="width:3.512em;height:auto;vertical-align:-0.225em"> 和 <img class="inline-scan" src="../notation/p0630/m008.png" alt="原书行内记号" width="103" height="76" style="width:1.256em;height:auto;vertical-align:-0.225em"> 的证明 假设 <img class="inline-scan" src="../notation/p0630/m009.png" alt="原书行内记号" width="157" height="86" style="width:1.884em;height:auto;vertical-align:-0.268em"> 本身是连续的，我们将贝塞尔不等式应用于其分段连续的导数 <img class="inline-scan" src="../../scans/p0630/i012.png" alt="原书行内记号" width="421" height="85" style="width:5.052em;height:auto;vertical-align:-0.288em">，该导数具有

[![原书图文，第 605 页](../../scans/p0630/b004.png)](../../scans/p0630/b004.png)

傅里叶系数 <img class="inline-scan" src="../notation/p0630/expr-a5c3201f7b7ee5.png" alt="原书行内公式" width="843" height="88" style="width:10.116em;height:auto;vertical-align:-0.304em">，正如我们立即通过分部积分法（因为积分项相互抵消）所发现的那样：

[![原书图文，第 605 页](../../scans/p0630/b005.png)](../../scans/p0630/b005.png)

同样适用于 <img class="inline-scan" src="../notation/p0630/m010.png" alt="原书行内记号" width="89" height="87" style="width:1.068em;height:auto;vertical-align:-0.293em">。[此处我们利用了 <img class="inline-scan" src="../../scans/p0630/i014.png" alt="原书行内记号" width="205" height="83" style="width:2.460em;height:auto;vertical-align:-0.252em"> 的连续性和周期性。因此我们有]

[![原书图文，第 605 页](../../scans/p0630/b006.png)](../../scans/p0630/b006.png)

这一结果使我们能够构造一个具有常正项的傅里叶级数 <img class="inline-scan" src="../../scans/p0630/i015.png" alt="原书行内记号" width="229" height="84" style="width:2.748em;height:auto;vertical-align:-0.276em"> 的主大，根据 [第 535 页](chapter-07.md#page-560)，它保证了如 <img class="inline-scan" src="../../scans/p0630/i017.png" alt="原书行内记号" width="112" height="77" style="width:1.344em;height:auto;vertical-align:-0.192em"> 中所陈述的绝对一致收敛性。事实上，我们有

<a id="page-631"></a>

## 第 606 页

[原始扫描页](../../scans/p0631.png)

首先，利用 <img class="inline-scan" src="../notation/p0631/m002.png" alt="原书行内记号" width="585" height="86" style="width:6.816em;height:auto;vertical-align:-0.295em"> 不等式处理 <img class="inline-scan" src="../notation/p0631/m001.png" alt="原书行内记号" width="107" height="64" style="width:1.247em;height:auto;vertical-align:-0.015em"> 的调和振荡。

[![原书图文，第 606 页](../../scans/p0631/b001.png)](../../scans/p0631/b001.png)

然后利用不等式

[![原书图文，第 606 页](../../scans/p0631/b002.png)](../../scans/p0631/b002.png)

取 p = 1/ν，q = ν√(a<sub>ν</sub>² + b<sub>ν</sub>²)，便有 所有 ν 都满足 |a<sub>ν</sub> cos νx + b<sub>ν</sub> sin νx| ≤ (1/ν) ν√(a<sub>ν</sub>² + b<sub>ν</sub>²)。

[![原书图文，第 606 页](../../scans/p0631/b003.png)](../../scans/p0631/b003.png)

由于对 <img class="inline-scan" src="../../scans/p0631/i003.png" alt="原书行内记号" width="34" height="39" style="width:0.396em;height:auto;vertical-align:0.023em"> 求和的最后一项级数收敛，因此我们构造了一个优级数。因此傅里叶级数

[![原书图文，第 606 页](../../scans/p0631/b004.png)](../../scans/p0631/b004.png)

一致收敛。此时，其和为 <img class="inline-scan" src="../../scans/p0631/i004.png" alt="原书行内记号" width="127" height="82" style="width:1.480em;height:auto;vertical-align:-0.221em">，它是关于 <img class="inline-scan" src="../../scans/p0631/i005.png" alt="原书行内记号" width="61" height="41" style="width:0.711em;height:auto;vertical-align:0.000em"> 的连续函数。为了证明实际上 <img class="inline-scan" src="../../scans/p0631/i006.png" alt="原书行内记号" width="391" height="85" style="width:4.555em;height:auto;vertical-align:-0.268em">，我们采用一种技巧，即考虑积分函数。

[![原书图文，第 606 页](../../scans/p0631/b005.png)](../../scans/p0631/b005.png)

显然，F(x) 在 −π ≤ x ≤ π 上连续。而且由上式可知，F 在 x = −π 和 x = π 处取相同的值。因此，F 的周期延拓是连续的。又因 F 的一阶、二阶导数分段连续，函数 F 可以用它的傅里叶级数表示。同前面一样，利用分部积分可知，当 ν ≠ 0 时，F 的傅里叶系数为 −(1/ν)b<sub>ν</sub> 和 (1/ν)a<sub>ν</sub>，因而有

[![原书图文，第 606 页](../../scans/p0631/b006.png)](../../scans/p0631/b006.png)

带某些常数系数 <img class="inline-scan" src="../../scans/p0631/i015.png" alt="原书行内记号" width="104" height="76" style="width:1.212em;height:auto;vertical-align:-0.186em"> 现在，通过形式逐项求导所得的级数已知一致收敛。

<a id="page-632"></a>

## 第 607 页

[原始扫描页](../../scans/p0632.png)

[![原书图文，第 607 页](../../scans/p0632/b001.png)](../../scans/p0632/b001.png)

因此，形式上的逐项求导是合法的（参见 [第 539 页](chapter-07.md#page-564)），我们得到所需的关系式。

[![原书图文，第 607 页](../../scans/p0632/b002.png)](../../scans/p0632/b002.png)

为证明关于 <img class="inline-scan" src="../notation/p0632/m001.png" alt="原书行内记号" width="60" height="85" style="width:0.713em;height:auto;vertical-align:-0.265em"> 的剩余结论，即分段连续且导数分段连续 <a class="formula-context" data-focus="0.66919,0.77540,0.69640,0.99593" href="../../scans/p0632/b002.png" aria-label="在原书图中定位此式">见原式</a>，我们回顾一下，根据我们之前的结果，对于第 <img class="inline-scan" src="../notation/p0632/m002.png" alt="原书行内记号" width="150" height="64" style="width:1.782em;height:auto;vertical-align:-0.052em"> 节中的周期函数 <img class="inline-scan" src="../../scans/p0632/i002.png" alt="原书行内记号" width="137" height="80" style="width:1.628em;height:auto;vertical-align:-0.214em"> 这些结论成立，因此对于在点 <img class="inline-scan" src="../notation/p0632/m005.png" alt="原书行内记号" width="269" height="86" style="width:3.196em;height:auto;vertical-align:-0.277em"> 处发生跳跃 <img class="inline-scan" src="../notation/p0632/m004.png" alt="原书行内记号" width="92" height="62" style="width:1.093em;height:auto;vertical-align:-0.029em"> 的函数 <img class="inline-scan" src="../notation/p0632/m003.png" alt="原书行内记号" width="305" height="82" style="width:3.624em;height:auto;vertical-align:-0.254em"> 也成立。如果现在<img class="inline-scan" src="../notation/p0632/m006.png" alt="原书行内记号" width="457" height="86" style="width:5.430em;height:auto;vertical-align:-0.253em">遭受跳跃<img class="inline-scan" src="../notation/p0632/m007.png" alt="原书行内记号" width="212" height="84" style="width:2.519em;height:auto;vertical-align:-0.218em">... ,<img class="inline-scan" src="../notation/p0632/m008.png" alt="原书行内记号" width="97" height="83" style="width:1.152em;height:auto;vertical-align:-0.206em">

[![原书图文，第 607 页](../../scans/p0632/b003.png)](../../scans/p0632/b003.png)

在点 <img class="inline-scan" src="../notation/p0632/expr-09a50dd506a931.png" alt="原书行内公式" width="509" height="81" style="width:6.048em;height:auto;vertical-align:-0.124em"> 处，<a class="formula-context" data-focus="0.52680,0.64791,0.98646,0.89668" href="../../scans/p0632/b003.png" aria-label="在原书图中定位此式">见原式</a> 满足 <img class="inline-scan" src="../../scans/p0632/i003.png" alt="原书行内记号" width="92" height="77" style="width:1.093em;height:auto;vertical-align:-0.190em"> 的条件，因此其傅里叶级数一致收敛，从而证明了关于 <img class="inline-scan" src="../notation/p0632/m010.png" alt="原书行内记号" width="175" height="86" style="width:2.079em;height:auto;vertical-align:-0.302em"> <img class="inline-scan" src="../../scans/p0632/i005.png" alt="原书行内记号" width="61" height="60" style="width:0.739em;height:auto;vertical-align:-0.024em"> 的 <img class="inline-scan" src="../notation/p0632/m009.png" alt="原书行内记号" width="240" height="81" style="width:2.851em;height:auto;vertical-align:-0.231em"> 中傅里叶系数数量级的陈述。

傅里叶级数的微分。前述关于收敛性的讨论揭示了一个一般事实：当傅里叶系数 <img class="inline-scan" src="../../scans/p0632/i006.png" alt="原书行内记号" width="178" height="83" style="width:2.115em;height:auto;vertical-align:-0.309em"> 所对应的函数 <img class="inline-scan" src="../notation/p0632/m011.png" alt="原书行内记号" width="157" height="86" style="width:1.865em;height:auto;vertical-align:-0.314em"> 越光滑时，随着 <img class="inline-scan" src="../../scans/p0632/i007.png" alt="原书行内记号" width="265" height="56" style="width:3.149em;height:auto;vertical-align:-0.178em"> 的增加，这些系数收敛到零的速度越快；所谓“更光滑”，即指该周期函数 <img class="inline-scan" src="../notation/p0632/m012.png" alt="原书行内记号" width="155" height="87" style="width:1.842em;height:auto;vertical-align:-0.302em"> 的更多阶导数是连续的。相应地，函数越光滑，其傅里叶级数的收敛性越好。我们精确地陈述如下：如果周期函数 <img class="inline-scan" src="../../scans/p0632/i010.png" alt="原书行内记号" width="149" height="84" style="width:1.770em;height:auto;vertical-align:-0.285em"> 具有直到 <img class="inline-scan" src="../../scans/p0632/i011.png" alt="原书行内记号" width="44" height="62" style="width:0.523em;height:auto;vertical-align:-0.012em"> 阶的连续导数，

[![原书图文，第 607 页](../../scans/p0632/b004.png)](../../scans/p0632/b004.png)

且阶为的逐段连续导数<img class="inline-scan" src="../notation/p0632/expr-415192786ae473.png" alt="原书行内公式" width="233" height="75" style="width:2.768em;height:auto;vertical-align:-0.170em">存在一个界<img class="inline-scan" src="../notation/p0632/m013.png" alt="原书行内记号" width="75" height="73" style="width:0.891em;height:auto;vertical-align:-0.182em">仅依赖于<img class="inline-scan" src="../notation/p0632/m014.png" alt="原书行内记号" width="248" height="87" style="width:2.947em;height:auto;vertical-align:-0.289em">且<img class="inline-scan" src="../notation/p0632/m015.png" alt="原书行内记号" width="66" height="76" style="width:0.784em;height:auto;vertical-align:-0.170em">使得

[![原书图文，第 607 页](../../scans/p0632/b005.png)](../../scans/p0632/b005.png)

若采用分部积分法，证明再次变得几乎显而易见（见上文）。为求简洁，我们采用复数记法

[![原书图文，第 607 页](../../scans/p0632/b006.png)](../../scans/p0632/b006.png)

并依次分部积分，直到被积函数中出现因子 <img class="inline-scan" src="../../scans/p0632/i014.png" alt="原书行内记号" width="301" height="86" style="width:3.576em;height:auto;vertical-align:-0.285em">。由于 <img class="inline-scan" src="../../scans/p0632/i015.png" alt="原书行内记号" width="174" height="85" style="width:2.067em;height:auto;vertical-align:-0.261em"> <img class="inline-scan" src="../../scans/p0632/i016.png" alt="原书行内记号" width="198" height="86" style="width:2.352em;height:auto;vertical-align:-0.285em"> 等函数的周期性与连续性，边界项相互抵消，且

[![原书图文，第 607 页](../../scans/p0632/b007.png)](../../scans/p0632/b007.png)

<a id="page-633"></a>

## 第 608 页

[原始扫描页](../../scans/p0633.png)

[![原书图文，第 608 页](../../scans/p0633/b001.png)](../../scans/p0633/b001.png)

因此，若 <img class="inline-scan" src="../notation/p0633/m001.png" alt="原书行内记号" width="94" height="79" style="width:1.139em;height:auto;vertical-align:-0.210em"> 是 <img class="inline-scan" src="../notation/p0633/m002.png" alt="原书行内记号" width="368" height="88" style="width:4.461em;height:auto;vertical-align:-0.271em"> 的一个上界，则 <img class="inline-scan" src="../notation/p0633/m003.png" alt="原书行内记号" width="349" height="87" style="width:4.230em;height:auto;vertical-align:-0.210em"> 局部有界，由此推出不等式 (40)。

另一个显著结果是：当 <img class="inline-scan" src="../notation/p0633/expr-7714898af565f2.png" alt="原书行内公式" width="215" height="72" style="width:2.606em;height:auto;vertical-align:-0.113em"> 时，傅里叶级数可以逐项求导 <a class="formula-context" data-focus="0.43460,0.75356,0.47451,0.99386" href="../../scans/p0633/b001.png" aria-label="在原书图中定位此式">见原式</a> 次，所得结果即为导函数的傅里叶级数。为了证明这一点，我们观察到

[![原书图文，第 608 页](../../scans/p0633/b002.png)](../../scans/p0633/b002.png)

所有这些微分级数均以 <a class="formula-context" data-focus="0.89564,0.28171,0.98666,0.76700" href="../../scans/p0633/b002.png" aria-label="在原书图中定位此式">见原式</a> 为控制级数收敛，因此自身绝对且一致收敛 <img class="inline-scan" src="../../scans/p0633/i001.png" alt="原书行内记号" width="112" height="78" style="width:1.358em;height:auto;vertical-align:-0.230em"> 第 <img class="inline-scan" src="../../scans/p0633/i002.png" alt="原书行内记号" width="350" height="84" style="width:4.242em;height:auto;vertical-align:-0.303em"> 章的判别法。

### 8.7 用三角多项式和代数多项式逼近 {#chapter-08-s7}

[![8.7 用三角多项式和代数多项式逼近](../../scans/p0633/b003.png)](../../scans/p0633/b003.png)

<img class="inline-scan" src="../../scans/p0633/i003.png" alt="原书行内记号" width="68" height="61" style="width:0.833em;height:auto;vertical-align:-0.037em"> 关于函数表示的一般性说明

[![原书图文，第 608 页](../../scans/p0633/b004.png)](../../scans/p0633/b004.png)

自微积分的早期以来，如何限制函数概念——即要求“显式表达式”的可能性——一直是一个具有挑战性的问题。函数往往并非以解析形式给出，而是通过几何或机械构造，或通过对其图像进行几何描述来给出；这种描述在不同区间内可能具有不同的性质。

傅里叶级论的发现是十九世纪早期朝着解答这一古老问题迈出的最具启发性的步伐；它表明，确实“任意”函数——其限制远少于“解析”函数——可以用收敛的傅里叶级数表示。然而，即便是傅里叶级数也无法涵盖所有连续函数：正如我们未加证明地指出的那样，可以定义那些傅里叶级数（由傅里叶系数构成）不收敛的连续函数。

放弃仅通过累加高阶项来实现逼近的无穷级数原理，这一点尤为令人惊讶，因为对于任何连续函数，我们……<img class="inline-scan" src="../notation/p0633/m004.png" alt="原书行内记号" width="463" height="87" style="width:5.612em;height:auto;vertical-align:-0.259em">构造逼近的三角多项式或有理多项式<img class="inline-scan" src="../notation/p0633/m005.png" alt="原书行内记号" width="187" height="82" style="width:2.267em;height:auto;vertical-align:-0.186em">阶<img class="inline-scan" src="../notation/p0633/m006.png" alt="原书行内记号" width="42" height="43" style="width:0.509em;height:auto;vertical-align:-0.078em">收敛于<img class="inline-scan" src="../../scans/p0633/i010.png" alt="原书行内记号" width="243" height="45" style="width:2.945em;height:auto;vertical-align:-0.036em">在闭区间上一致地到

[![原书图文，第 608 页](../../scans/p0633/b005.png)](../../scans/p0633/b005.png)

给定的 <img class="inline-scan" src="../notation/p0633/m007.png" alt="原书行内记号" width="479" height="86" style="width:5.806em;height:auto;vertical-align:-0.308em"> <img class="inline-scan" src="../notation/p0633/m008.png" alt="原书行内记号" width="61" height="62" style="width:0.747em;height:auto;vertical-align:-0.066em">魏尔斯特拉斯逼近定理，我们将证明以下与之密切相关的定理。

[![原书图文，第 608 页](../../scans/p0633/b006.png)](../../scans/p0633/b006.png)

<img class="inline-scan" src="../notation/p0633/m009.png" alt="原书行内记号" width="94" height="79" style="width:1.139em;height:auto;vertical-align:-0.272em">如果 <img class="inline-scan" src="../notation/p0633/m010.png" alt="原书行内记号" width="155" height="86" style="width:1.879em;height:auto;vertical-align:-0.320em"> 是闭区间 <img class="inline-scan" src="../notation/p0633/m011.png" alt="原书行内记号" width="52" height="73" style="width:0.630em;height:auto;vertical-align:-0.114em"> 上的连续函数，而该闭区间包含于更大的区间 <img class="inline-scan" src="../notation/p0633/expr-e220c1a532d18e.png" alt="原书行内公式" width="483" height="67" style="width:5.855em;height:auto;vertical-align:-0.137em"> 中，那么 <a class="formula-context" data-focus="0.73063,0.35729,0.74223,0.67158" href="../../scans/p0633/b006.png" aria-label="在原书图中定位此式">见原式</a> 可以在 <img class="inline-scan" src="../notation/p0633/expr-9f48438c9e13e3.png" alt="原书行内公式" width="40" height="60" style="width:0.485em;height:auto;vertical-align:0.057em"> 上被一个周期为 <img class="inline-scan" src="../notation/p0633/m012.png" alt="原书行内记号" width="92" height="62" style="width:1.115em;height:auto;vertical-align:0.031em"> 的三角多项式以足够高的阶数 <img class="inline-scan" src="../notation/p0633/m013.png" alt="原书行内记号" width="62" height="45" style="width:0.752em;height:auto;vertical-align:-0.028em"> 一致逼近。

<a id="page-634"></a>

## 第 609 页

[原始扫描页](../../scans/p0634.png)

<img class="inline-scan" src="../notation/p0634/m001.png" alt="原书行内记号" width="95" height="81" style="width:1.118em;height:auto;vertical-align:-0.227em"> 任何在闭区间 <img class="inline-scan" src="../notation/p0634/m003.png" alt="原书行内记号" width="42" height="62" style="width:0.494em;height:auto;vertical-align:-0.027em"> 上连续的 <img class="inline-scan" src="../notation/p0634/m002.png" alt="原书行内记号" width="461" height="87" style="width:5.424em;height:auto;vertical-align:-0.298em"> 都可以用 <img class="inline-scan" src="../notation/p0634/m005.png" alt="原书行内记号" width="61" height="44" style="width:0.718em;height:auto;vertical-align:-0.027em"> 的 <img class="inline-scan" src="../notation/p0634/m004.png" alt="原书行内记号" width="151" height="79" style="width:1.776em;height:auto;vertical-align:-0.204em"> 在 <img class="inline-scan" src="../../scans/p0634/i004.png" alt="原书行内记号" width="39" height="59" style="width:0.459em;height:auto;vertical-align:-0.024em"> 上一致逼近。这个由魏尔斯特拉斯提出的陈述，可以补充如下（参见 [第 539 页](chapter-07.md#page-564)）：

[![原书图文，第 609 页](../../scans/p0634/b001.png)](../../scans/p0634/b001.png)

<img class="inline-scan" src="../notation/p0634/m006.png" alt="原书行内记号" width="130" height="81" style="width:1.529em;height:auto;vertical-align:-0.227em">如果 <img class="inline-scan" src="../notation/p0634/m007.png" alt="原书行内记号" width="157" height="86" style="width:1.847em;height:auto;vertical-align:-0.298em"> 在 <img class="inline-scan" src="../notation/p0634/m008.png" alt="原书行内记号" width="41" height="61" style="width:0.482em;height:auto;vertical-align:-0.027em"> 上具有连续导数，则可以选择逼近多项式，使得导数多项式 <img class="inline-scan" src="../notation/p0634/m009.png" alt="原书行内记号" width="213" height="84" style="width:2.506em;height:auto;vertical-align:-0.227em"> 一致逼近导数 <img class="inline-scan" src="../notation/p0634/m010.png" alt="原书行内记号" width="179" height="89" style="width:2.106em;height:auto;vertical-align:-0.286em">。

<img class="inline-scan" src="../../scans/p0634/i007.png" alt="原书行内记号" width="93" height="80" style="width:1.094em;height:auto;vertical-align:-0.212em"> 的证明相当直接。我们首先用分段线性函数来逼近 <img class="inline-scan" src="../notation/p0634/m011.png" alt="原书行内记号" width="155" height="87" style="width:1.824em;height:auto;vertical-align:-0.286em">，其图形是一个内接于 <img class="inline-scan" src="../../scans/p0634/i010.png" alt="原书行内记号" width="154" height="84" style="width:1.812em;height:auto;vertical-align:-0.259em"> 图形 <img class="inline-scan" src="../../scans/p0634/i009.png" alt="原书行内记号" width="185" height="80" style="width:2.176em;height:auto;vertical-align:-0.212em"> 的多边形（见图 <img class="inline-scan" src="../notation/p0634/m012.png" alt="原书行内记号" width="189" height="82" style="width:2.224em;height:auto;vertical-align:-0.227em">）。显然，<img class="inline-scan" src="../notation/p0634/m013.png" alt="原书行内记号" width="187" height="83" style="width:2.200em;height:auto;vertical-align:-0.227em"> 与 <img class="inline-scan" src="../../scans/p0634/i012.png" alt="原书行内记号" width="156" height="85" style="width:1.835em;height:auto;vertical-align:-0.259em"> 不同。

[![原书图文，第 609 页](../../scans/p0634/b002.png)](../../scans/p0634/b002.png)

绝对地，小于任意选定的一个误差界 <img class="inline-scan" src="../notation/p0634/m014.png" alt="原书行内记号" width="121" height="86" style="width:1.424em;height:auto;vertical-align:-0.240em">，图 8.11 连续函数用多边形逼近。

多边形的顶点位于等间距点 <img class="inline-scan" src="../notation/p0634/m015.png" alt="原书行内记号" width="342" height="59" style="width:4.024em;height:auto;vertical-align:-0.205em">、<img class="inline-scan" src="../notation/p0634/m016.png" alt="原书行内记号" width="78" height="61" style="width:0.918em;height:auto;vertical-align:-0.228em"> 和

[![原书图文，第 609 页](../../scans/p0634/b003.png)](../../scans/p0634/b003.png)

<img class="inline-scan" src="../notation/p0634/m017.png" alt="原书行内记号" width="74" height="66" style="width:0.871em;height:auto;vertical-align:-0.274em"> 选得足够小，这是由于 <a class="formula-context" data-focus="0.20416,0.00000,0.34316,1.00000" href="../../scans/p0634/b003.png" aria-label="在原书图中定位此式">见原式</a> 的连续性使得 <img class="inline-scan" src="../notation/p0634/m018.png" alt="原书行内记号" width="41" height="61" style="width:0.482em;height:auto;vertical-align:-0.017em"> 上的连续函数 <img class="inline-scan" src="../notation/p0634/m019.png" alt="原书行内记号" width="472" height="87" style="width:5.553em;height:auto;vertical-align:-0.275em"> 一致连续（参见第 100 页）。下一步是如图连接较大区间的端点 <img class="inline-scan" src="../notation/p0634/m020.png" alt="原书行内记号" width="125" height="38" style="width:1.471em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0634/m021.png" alt="原书行内记号" width="51" height="37" style="width:0.600em;height:auto;vertical-align:-0.028em">，从而将 <img class="inline-scan" src="../../scans/p0634/i018.png" alt="原书行内记号" width="187" height="80" style="width:2.200em;height:auto;vertical-align:-0.224em"> 扩展为分段线性函数，该函数在闭区间 <img class="inline-scan" src="../../scans/p0634/i020.png" alt="原书行内记号" width="492" height="72" style="width:5.788em;height:auto;vertical-align:-0.188em"> 内仍称为 <img class="inline-scan" src="../../scans/p0634/i019.png" alt="原书行内记号" width="204" height="81" style="width:2.400em;height:auto;vertical-align:-0.212em">；由于该函数在两个端点处均为零，因此现在可以将其周期延拓，并根据第 <img class="inline-scan" src="../../scans/p0634/i021.png" alt="原书行内记号" width="160" height="73" style="width:1.882em;height:auto;vertical-align:-0.153em"> 节，可以展开为一致收敛的傅里叶级数，其多项式部分 <img class="inline-scan" src="../../scans/p0634/i022.png" alt="原书行内记号" width="193" height="80" style="width:2.271em;height:auto;vertical-align:-0.212em"> 与 <img class="inline-scan" src="../../scans/p0634/i023.png" alt="原书行内记号" width="185" height="79" style="width:2.176em;height:auto;vertical-align:-0.188em"> 的绝对差小于 <img class="inline-scan" src="../notation/p0634/m022.png" alt="原书行内记号" width="100" height="86" style="width:1.176em;height:auto;vertical-align:-0.228em">，当

[![原书图文，第 609 页](../../scans/p0634/b004.png)](../../scans/p0634/b004.png)

<a class="formula-context" data-focus="0.00859,0.03154,0.03261,0.53900" href="../../scans/p0634/b004.png" aria-label="在原书图中定位此式">见原式</a> 足够大。现在 <a class="formula-context" data-focus="0.43741,0.03154,0.98352,0.53900" href="../../scans/p0634/b004.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0634/m023.png" alt="原书行内记号" width="95" height="83" style="width:1.119em;height:auto;vertical-align:-0.240em"> 成立，即 <img class="inline-scan" src="../notation/p0634/m024.png" alt="原书行内记号" width="292" height="84" style="width:3.439em;height:auto;vertical-align:-0.276em">。为了证明 <img class="inline-scan" src="../../scans/p0634/i025.png" alt="原书行内记号" width="91" height="79" style="width:1.071em;height:auto;vertical-align:-0.224em">，我们将有限和 <img class="inline-scan" src="../notation/p0634/m025.png" alt="原书行内记号" width="193" height="84" style="width:2.271em;height:auto;vertical-align:-0.228em"> 中的每一项，按照第 <img class="inline-scan" src="../../scans/p0634/i027.png" alt="原书行内记号" width="420" height="84" style="width:4.941em;height:auto;vertical-align:-0.282em"> 节，将三角函数 <img class="inline-scan" src="../notation/p0634/m026.png" alt="原书行内记号" width="214" height="44" style="width:2.518em;height:auto;vertical-align:-0.017em"> 和 <img class="inline-scan" src="../notation/p0634/m027.png" alt="原书行内记号" width="197" height="64" style="width:2.318em;height:auto;vertical-align:-0.017em"> 分别替换为

[![原书图文，第 609 页](../../scans/p0634/b005.png)](../../scans/p0634/b005.png)

<img class="inline-scan" src="../notation/p0634/m028.png" alt="原书行内记号" width="22" height="31" style="width:0.311em;height:auto;vertical-align:0.277em">当 <img class="inline-scan" src="../notation/p0634/m029.png" alt="原书行内记号" width="34" height="52" style="width:0.480em;height:auto;vertical-align:-0.062em"> 为整个区间 <img class="inline-scan" src="../notation/p0634/m030.png" alt="原书行内记号" width="454" height="61" style="width:6.409em;height:auto;vertical-align:-0.161em"> 时，上述结论在假设 <img class="inline-scan" src="../notation/p0634/m031.png" alt="原书行内记号" width="443" height="76" style="width:6.254em;height:auto;vertical-align:-0.329em"> 成立时依然成立。此处我们如前一样选取一个逼近多边形 <img class="inline-scan" src="../notation/p0634/m032.png" alt="原书行内记号" width="155" height="66" style="width:2.188em;height:auto;vertical-align:-0.174em">，

[![原书图文，第 609 页](../../scans/p0634/b006.png)](../../scans/p0634/b006.png)

仅选取 <img class="inline-scan" src="../notation/p0634/m033.png" alt="原书行内记号" width="1021" height="75" style="width:14.414em;height:auto;vertical-align:-0.301em">

<a id="page-635"></a>

## 第 610 页

[原始扫描页](../../scans/p0635.png)

具有一致小余项的泰勒多项式；因此，结合这些最后的近似，我们构造了一个多项式 <img class="inline-scan" src="../notation/p0635/m001.png" alt="原书行内记号" width="201" height="83" style="width:2.412em;height:auto;vertical-align:-0.245em"> 用于

[![原书图文，第 610 页](../../scans/p0635/b001.png)](../../scans/p0635/b001.png)

其中 <img class="inline-scan" src="../notation/p0635/expr-48a3748f22c68a.png" alt="原书行内公式" width="788" height="85" style="width:9.456em;height:auto;vertical-align:-0.233em">，此时我们必须选取 <img class="inline-scan" src="../notation/p0635/expr-57711a01d9abd4.png" alt="原书行内公式" width="71" height="62" style="width:0.852em;height:auto;vertical-align:-0.005em"> 足够大，以达到精度 <img class="inline-scan" src="../../scans/p0635/i002.png" alt="原书行内记号" width="120" height="82" style="width:1.440em;height:auto;vertical-align:-0.228em">。结合后，我们确实有较小的

[![原书图文，第 610 页](../../scans/p0635/b002.png)](../../scans/p0635/b002.png)

<img class="inline-scan" src="../notation/p0635/expr-175b1b14a840a6.png" alt="原书行内公式" width="955" height="88" style="width:11.403em;height:auto;vertical-align:-0.279em"> 若 <img class="inline-scan" src="../notation/p0635/expr-a6acd4bfd07d6f.png" alt="原书行内公式" width="65" height="44" style="width:0.776em;height:auto;vertical-align:-0.005em"> 选取使得 <img class="inline-scan" src="../notation/p0635/expr-15b9f9690d86e4.png" alt="原书行内公式" width="749" height="88" style="width:8.943em;height:auto;vertical-align:-0.256em"> <img class="inline-scan" src="../../scans/p0635/i003.png" alt="原书行内记号" width="343" height="80" style="width:4.035em;height:auto;vertical-align:-0.247em"> 三角多项式的傅里叶多项式逼近算术平均定理 <img class="inline-scan" src="../../scans/p0635/i004.png" alt="原书行内记号" width="94" height="81" style="width:1.128em;height:auto;vertical-align:-0.240em"> 节 <img class="inline-scan" src="../../scans/p0635/i005.png" alt="原书行内记号" width="146" height="62" style="width:1.752em;height:auto;vertical-align:-0.036em"> 的定理可由对逼近多项式的直接且较为明确的构造非常简单地证明，该构造由 <img class="inline-scan" src="../notation/p0635/m002.png" alt="原书行内记号" width="72" height="63" style="width:0.864em;height:auto;vertical-align:-0.017em"> 费耶的如下显著定理提供。

定理。若 Sₙ(x) 是周期连续函数 f(x) 的第 n个傅里叶多项式，则算术平均值

[![原书图文，第 610 页](../../scans/p0635/b003.png)](../../scans/p0635/b003.png)

一致收敛 <img class="inline-scan" src="../notation/p0635/m004.png" alt="原书行内记号" width="230" height="86" style="width:2.905em;height:auto;vertical-align:-0.307em"> 于 <img class="inline-scan" src="../notation/p0635/m005.png" alt="原书行内记号" width="280" height="44" style="width:3.537em;height:auto;vertical-align:-0.042em">。该定理通过平均化普通傅里叶近似中可能出现的任何扰动振荡，从而保证收敛性。

**证明。**　此处的证明与傅里叶展开基本定理的证明相似。

[![原书图文，第 610 页](../../scans/p0635/b004.png)](../../scans/p0635/b004.png)

这里的证明更简单，因为原来使用的振荡核 <img class="inline-scan" src="../scans/zh-reviewed/e635-dirichlet.png" alt="sin((n + ½)x) / (2 sin(x/2))" style="width:5.366em;height:auto;vertical-align:middle"> 在这里换成了正的“费耶尔核” <img class="inline-scan" src="../scans/zh-reviewed/e635-fejer.png" alt="sₙ(t) = [sin((n+1)t/2) / (2 sin(t/2))]² · 2/(n+1)" style="width:13.854em;height:auto;vertical-align:middle">。我们先考察下面的函数。

[![原书图文，第 610 页](../../scans/p0635/b005.png)](../../scans/p0635/b005.png)

[第 586 页](chapter-08.md#page-611) 的函数 σ<sub><i>n</i></sub>(α) = ½ + cos α + ⋯ + cos <i>n</i>α，由余弦的加法公式可写成

[![σₙ(α) 的三种等价表达式](../scans/zh-reviewed/e635-cosine-sum.png)](../scans/zh-reviewed/e635-cosine-sum.png)

于是得到下式。

[![原书图文，第 610 页](../../scans/p0635/b006.png)](../../scans/p0635/b006.png)

<a id="page-636"></a>

## 第 611 页

[原始扫描页](../../scans/p0636.png)

[![原书图文，第 611 页](../../scans/p0636/b001.png)](../../scans/p0636/b001.png)

由于根据 <img class="inline-scan" src="../notation/p0636/m001.png" alt="原书行内记号" width="816" height="87" style="width:9.695em;height:auto;vertical-align:-0.290em"> 的定义，可得

[![原书图文，第 611 页](../../scans/p0636/b002.png)](../../scans/p0636/b002.png)

因此

[![原书图文，第 611 页](../../scans/p0636/b003.png)](../../scans/p0636/b003.png)

对任意正 <img class="inline-scan" src="../notation/p0636/m002.png" alt="原书行内记号" width="39" height="64" style="width:0.463em;height:auto;vertical-align:-0.016em">，

[![原书图文，第 611 页](../../scans/p0636/b004.png)](../../scans/p0636/b004.png)

现在对于<img class="inline-scan" src="../../scans/p0636/i002.png" alt="原书行内记号" width="151" height="85" style="width:1.794em;height:auto;vertical-align:-0.297em">连续，连续性是均匀的，我们可以选择一个 15，使得<img class="inline-scan" src="../notation/p0636/expr-df67e6fc193c6e.png" alt="原书行内公式" width="815" height="88" style="width:9.683em;height:auto;vertical-align:-0.302em">对所有<img class="inline-scan" src="../notation/p0636/expr-1d6cb1d1df3ba1.png" alt="原书行内公式" width="43" height="41" style="width:0.511em;height:auto;vertical-align:0.031em">在<img class="inline-scan" src="../notation/p0636/expr-415d0be0f1b63a.png" alt="原书行内公式" width="272" height="80" style="width:3.232em;height:auto;vertical-align:-0.183em">并且对于<img class="inline-scan" src="../notation/p0636/expr-73924c74dfab9b.png" alt="原书行内公式" width="256" height="82" style="width:3.042em;height:auto;vertical-align:-0.219em">此外，它是有界的，比如说<img class="inline-scan" src="../notation/p0636/expr-544dbe877da1ac.png" alt="原书行内公式" width="333" height="87" style="width:3.956em;height:auto;vertical-align:-0.254em">由于根据它的定义

[![原书图文，第 611 页](../../scans/p0636/b005.png)](../../scans/p0636/b005.png)

对于 <img class="inline-scan" src="../notation/p0636/expr-abcd31ec97a728.png" alt="原书行内公式" width="411" height="80" style="width:4.883em;height:auto;vertical-align:0.209em">，利用 <img class="inline-scan" src="../notation/p0636/m003.png" alt="原书行内记号" width="236" height="83" style="width:2.804em;height:auto;vertical-align:-0.231em"> 我们发现

<a id="page-637"></a>

## 第 612 页

[原始扫描页](../../scans/p0637.png)

[![原书图文，第 612 页](../../scans/p0637/b001.png)](../../scans/p0637/b001.png)

当 <img class="inline-scan" src="../notation/p0637/m001.png" alt="原书行内记号" width="40" height="43" style="width:0.471em;height:auto;vertical-align:-0.017em"> 充分大时，定理得证。

<img class="inline-scan" src="../../scans/p0637/i002.png" alt="原书行内记号" width="97" height="62" style="width:1.141em;height:auto;vertical-align:-0.012em"> 均方逼近与帕塞瓦尔恒等式

[![原书图文，第 612 页](../../scans/p0637/b002.png)](../../scans/p0637/b002.png)

两个函数 <img class="inline-scan" src="../notation/p0637/m002.png" alt="原书行内记号" width="144" height="86" style="width:1.694em;height:auto;vertical-align:-0.274em"> 与 <img class="inline-scan" src="../notation/p0637/m003.png" alt="原书行内记号" width="138" height="82" style="width:1.624em;height:auto;vertical-align:-0.227em"> 在它们连续的闭区间 <img class="inline-scan" src="../notation/p0637/m004.png" alt="原书行内记号" width="41" height="61" style="width:0.482em;height:auto;vertical-align:-0.027em"> 中的邻近程度，可通过 <img class="inline-scan" src="../notation/p0637/m005.png" alt="原书行内记号" width="438" height="85" style="width:5.153em;height:auto;vertical-align:-0.275em"> 的最大值来衡量，以便考察一致收敛性。将连续函数 <img class="inline-scan" src="../notation/p0637/m006.png" alt="原书行内记号" width="144" height="86" style="width:1.694em;height:auto;vertical-align:-0.264em"> 在 <img class="inline-scan" src="../notation/p0637/m007.png" alt="原书行内记号" width="41" height="61" style="width:0.482em;height:auto;vertical-align:-0.040em"> 上的最大绝对值称为其最大范数。我们可以将函数序列 <img class="inline-scan" src="../../scans/p0637/i011.png" alt="原书行内记号" width="79" height="84" style="width:0.929em;height:auto;vertical-align:-0.259em"> 一致收敛于函数 <img class="inline-scan" src="../notation/p0637/m008.png" alt="原书行内记号" width="59" height="86" style="width:0.694em;height:auto;vertical-align:-0.287em"> 表述为：当 <img class="inline-scan" src="../notation/p0637/m009.png" alt="原书行内记号" width="247" height="46" style="width:2.906em;height:auto;vertical-align:-0.028em"> 时，差的最大范数 <img class="inline-scan" src="../notation/p0637/m010.png" alt="原书行内记号" width="234" height="87" style="width:2.753em;height:auto;vertical-align:-0.240em">（或 <img class="inline-scan" src="../notation/p0637/m011.png" alt="原书行内记号" width="283" height="86" style="width:3.329em;height:auto;vertical-align:-0.240em">）趋于零。

对于傅里叶逼近（以及本卷范围之外的一些其他重要数学理论），自然地考虑用于两个函数偏差的另一个度量或“范数”，或者更确切地说，考虑函数 <img class="inline-scan" src="../../scans/p0637/i019.png" alt="原书行内记号" width="142" height="83" style="width:1.671em;height:auto;vertical-align:-0.235em"> 与恒等于零的函数之间的“距离”。这就是由平均值定义的“二次平均”或“均方范数” <img class="inline-scan" src="../../scans/p0637/i020.png" alt="原书行内记号" width="297" height="85" style="width:3.494em;height:auto;vertical-align:-0.212em">。

[![原书图文，第 612 页](../../scans/p0637/b003.png)](../../scans/p0637/b003.png)

其中 <img class="inline-scan" src="../notation/p0637/m012.png" alt="原书行内记号" width="26" height="65" style="width:0.306em;height:auto;vertical-align:-0.052em"> 是区间 <img class="inline-scan" src="../../scans/p0637/i022.png" alt="原书行内记号" width="50" height="60" style="width:0.588em;height:auto;vertical-align:-0.035em"> 的长度。它比最大范数粗糙，因为它的“小”并不意味着函数处处都小。

例如，xⁿ 在区间 I：0 ≤ x ≤ 1 上的范数为

[![原书图文，第 612 页](../../scans/p0637/b004.png)](../../scans/p0637/b004.png)

值 <img class="inline-scan" src="../notation/p0637/expr-e985dca37c9bda.png" alt="原书行内公式" width="404" height="88" style="width:4.753em;height:auto;vertical-align:-0.240em">，可通过选取 <img class="inline-scan" src="../notation/p0637/expr-ce77951cca4193.png" alt="原书行内公式" width="42" height="43" style="width:0.494em;height:auto;vertical-align:-0.017em"> 足够大使其任意小，而函数 <img class="inline-scan" src="../../scans/p0637/i025.png" alt="原书行内记号" width="75" height="54" style="width:0.882em;height:auto;vertical-align:0.012em"> 在 <img class="inline-scan" src="../notation/p0637/m016.png" alt="原书行内记号" width="227" height="63" style="width:2.671em;height:auto;vertical-align:-0.028em"> 处等于 <img class="inline-scan" src="../notation/p0637/m015.png" alt="原书行内记号" width="26" height="61" style="width:0.306em;height:auto;vertical-align:-0.017em">。如果二次范数 <img class="inline-scan" src="../notation/p0637/m017.png" alt="原书行内记号" width="317" height="86" style="width:3.729em;height:auto;vertical-align:-0.275em"> 随着 <img class="inline-scan" src="../notation/p0637/m018.png" alt="原书行内记号" width="269" height="58" style="width:3.165em;height:auto;vertical-align:-0.134em"> 趋于零，则称 <img class="inline-scan" src="../notation/p0637/m019.png" alt="原书行内记号" width="81" height="86" style="width:0.953em;height:auto;vertical-align:-0.252em"> 依二次均方趋于 <img class="inline-scan" src="../notation/p0637/m020.png" alt="原书行内记号" width="62" height="85" style="width:0.729em;height:auto;vertical-align:-0.252em">。

平方范数可用作“距离”，因为它满足三角不等式，对应于数的三角不等式（见 第 14 页）。对任意两个函数 f 和 g，不等式 ‖f + g‖ ≤ ‖f‖ + ‖g‖ 很容易导出。事实上，将不等式 pq ≤ ½(p² + q²) 应用于 p = f(x)/‖f‖，q = g(x)/‖g‖，

[![原书图文，第 612 页](../../scans/p0637/b005.png)](../../scans/p0637/b005.png)

并对 <img class="inline-scan" src="../notation/p0637/m024.png" alt="原书行内记号" width="51" height="73" style="width:0.600em;height:auto;vertical-align:-0.169em"> 积分，我们得到

<a id="page-638"></a>

## 第 613 页

[原始扫描页](../../scans/p0638.png)

[![原书图文，第 613 页](../../scans/p0638/b001.png)](../../scans/p0638/b001.png)

或者，借助这些概念，我们可以阐明第 <img class="inline-scan" src="../../scans/p0638/i001.png" alt="原书行内记号" width="166" height="62" style="width:1.992em;height:auto;vertical-align:0.000em"> 节中的贝塞尔不等式。我们首先证明：给定一个分段连续的 <img class="inline-scan" src="../notation/p0638/m001.png" alt="原书行内记号" width="462" height="86" style="width:5.544em;height:auto;vertical-align:-0.280em"> 函数，其均方逼近中距离最近的三角多项式是……

[![原书图文，第 613 页](../../scans/p0638/b002.png)](../../scans/p0638/b002.png)

阶为 <img class="inline-scan" src="../notation/p0638/m002.png" alt="原书行内记号" width="42" height="44" style="width:0.494em;height:auto;vertical-align:0.043em"> 的 [具有 <img class="inline-scan" src="../notation/p0638/m003.png" alt="原书行内记号" width="1604" height="90" style="width:18.852em;height:auto;vertical-align:-0.215em"> 且系数 <img class="inline-scan" src="../../scans/p0638/i002.png" alt="原书行内记号" width="180" height="86" style="width:2.160em;height:auto;vertical-align:-0.276em"> 任意选取] 的傅里叶

[![原书图文，第 613 页](../../scans/p0638/b003.png)](../../scans/p0638/b003.png)

其中 <img class="inline-scan" src="../notation/p0638/m004.png" alt="原书行内记号" width="207" height="87" style="width:2.484em;height:auto;vertical-align:-0.292em"> 与 <img class="inline-scan" src="../notation/p0638/m005.png" alt="原书行内记号" width="69" height="64" style="width:0.828em;height:auto;vertical-align:-0.292em"> 分别为实傅里叶系数与复傅里叶系数，它们由 <img class="inline-scan" src="../notation/p0638/m006.png" alt="原书行内记号" width="61" height="85" style="width:0.732em;height:auto;vertical-align:-0.280em"> 通过公式 <img class="inline-scan" src="../notation/p0638/m007.png" alt="原书行内记号" width="426" height="88" style="width:5.112em;height:auto;vertical-align:-0.292em"> 分别确定。

该证明采用复数记号书写以求简洁，利用区间 <img class="inline-scan" src="../notation/p0638/m008.png" alt="原书行内记号" width="436" height="79" style="width:5.232em;height:auto;vertical-align:-0.209em"> 中的正交关系 <img class="inline-scan" src="../../scans/p0638/i004.png" alt="原书行内记号" width="133" height="78" style="width:1.596em;height:auto;vertical-align:-0.204em"> 即可轻易得出；此处涉及函数 <img class="inline-scan" src="../notation/p0638/m009.png" alt="原书行内记号" width="148" height="66" style="width:1.776em;height:auto;vertical-align:-0.089em">。

[![原书图文，第 613 页](../../scans/p0638/b004.png)](../../scans/p0638/b004.png)

<a id="page-639"></a>

## 第 614 页

[原始扫描页](../../scans/p0639.png)

显然，当 <img class="inline-scan" src="../../scans/p0639/i001.png" alt="原书行内记号" width="71" height="85" style="width:0.835em;height:auto;vertical-align:-0.282em"> 取为在点处的傅里叶系数时，该最后一个表达式达到最小；即，对于点 <img class="inline-scan" src="../../scans/p0639/i002.png" alt="原书行内记号" width="186" height="86" style="width:2.188em;height:auto;vertical-align:-0.282em">，或者等价地，

[![原书图文，第 614 页](../../scans/p0639/b001.png)](../../scans/p0639/b001.png)

现在我们可以利用上述所得的逼近结果来证明帕尔塞瓦尔定理。

贝塞尔不等式

[![原书图文，第 614 页](../../scans/p0639/b002.png)](../../scans/p0639/b002.png)

对于 <img class="inline-scan" src="../notation/p0639/m001.png" alt="原书行内记号" width="245" height="46" style="width:3.000em;height:auto;vertical-align:-0.016em"> 变为任何周期为 <img class="inline-scan" src="../notation/p0639/expr-c72eea6445fb94.png" alt="原书行内公式" width="93" height="63" style="width:1.174em;height:auto;vertical-align:-0.042em"> 且在所有 <img class="inline-scan" src="../notation/p0639/expr-39000feff415d1.png" alt="原书行内公式" width="60" height="44" style="width:0.757em;height:auto;vertical-align:-0.055em"> 处连续的函数 <a class="formula-context" data-focus="0.24133,0.48970,0.34030,0.56689" href="../../scans/p0639/b002.png" aria-label="在原书图中定位此式">见原式</a> 的帕塞瓦尔等式。证明。根据三角多项式的魏尔斯特拉斯逼近定理，我们可以选取一个多项式序列 <img class="inline-scan" src="../notation/p0639/m002.png" alt="原书行内记号" width="85" height="79" style="width:1.000em;height:auto;vertical-align:-0.239em">，使得 <img class="inline-scan" src="../notation/p0639/m003.png" alt="原书行内记号" width="781" height="87" style="width:9.188em;height:auto;vertical-align:-0.299em"> 在 <img class="inline-scan" src="../notation/p0639/m004.png" alt="原书行内记号" width="61" height="44" style="width:0.718em;height:auto;vertical-align:-0.040em"> 上一致趋于零。因此，然而，根据我们刚才的结果，傅里叶多项式

[![原书图文，第 614 页](../../scans/p0639/b003.png)](../../scans/p0639/b003.png)

给出在所有 <img class="inline-scan" src="../notation/p0639/m006.png" alt="原书行内记号" width="115" height="65" style="width:1.353em;height:auto;vertical-align:-0.040em"> 阶傅里叶多项式中均方意义下最接近的逼近 <img class="inline-scan" src="../notation/p0639/m005.png" alt="原书行内记号" width="231" height="87" style="width:2.718em;height:auto;vertical-align:-0.299em">，因此由此可知：对积分项进行平方，如同 [第 613 页](chapter-08.md#page-638)， 所述，我们得到帕塞瓦尔

[![原书图文，第 614 页](../../scans/p0639/b004.png)](../../scans/p0639/b004.png)

最后，我们指出，即使 <img class="inline-scan" src="../notation/p0639/m007.png" alt="原书行内记号" width="158" height="87" style="width:1.859em;height:auto;vertical-align:-0.311em"> 具有若干跳跃间断点，帕塞瓦尔关系依然成立。简单证明从略。

[![原书图文，第 614 页](../../scans/p0639/b005.png)](../../scans/p0639/b005.png)

### 附录一 {#chapter-08-s8}

[![附录一](../../scans/p0639/b006.png)](../../scans/p0639/b006.png)

### A.I.1 周期区间的扩展与傅里叶积分定理 {#chapter-08-s9}

[![A.I.1 周期区间的扩展与傅里叶积分定理](../../scans/p0639/b007.png)](../../scans/p0639/b007.png)

我们周期函数的基本区间 <img class="inline-scan" src="../../scans/p0639/i005.png" alt="原书行内记号" width="463" height="72" style="width:5.447em;height:auto;vertical-align:-0.165em"> 可以是

[![原书图文，第 614 页](../../scans/p0639/b008.png)](../../scans/p0639/b008.png)

用任意区间 <img class="inline-scan" src="../notation/p0639/m008.png" alt="原书行内记号" width="492" height="74" style="width:5.788em;height:auto;vertical-align:-0.157em"> 代替，通过变换

<a id="page-640"></a>

## 第 615 页

[原始扫描页](../../scans/p0640.png)

<img class="inline-scan" src="../../scans/p0640/i001.png" alt="原书行内记号" width="345" height="83" style="width:4.019em;height:auto;vertical-align:-0.221em"> 长度为 <img class="inline-scan" src="../../scans/p0640/i002.png" alt="原书行内记号" width="97" height="60" style="width:1.130em;height:auto;vertical-align:0.000em"> 的区间被变换为区间 <img class="inline-scan" src="../../scans/p0640/i003.png" alt="原书行内记号" width="485" height="73" style="width:5.650em;height:auto;vertical-align:-0.198em">，周期为 <img class="inline-scan" src="../../scans/p0640/i005.png" alt="原书行内记号" width="96" height="61" style="width:1.118em;height:auto;vertical-align:-0.012em"> 的函数 <img class="inline-scan" src="../../scans/p0640/i004.png" alt="原书行内记号" width="154" height="85" style="width:1.794em;height:auto;vertical-align:-0.268em"> 被变换为周期为 <img class="inline-scan" src="../notation/p0640/m002.png" alt="原书行内记号" width="110" height="63" style="width:1.282em;height:auto;vertical-align:-0.015em"> 的函数 <img class="inline-scan" src="../notation/p0640/m001.png" alt="原书行内记号" width="795" height="90" style="width:9.262em;height:auto;vertical-align:-0.272em">。主要定理，以复数形式表述为 <img class="inline-scan" src="../notation/p0640/m003.png" alt="原书行内记号" width="126" height="80" style="width:1.468em;height:auto;vertical-align:-0.225em"> 公式 <img class="inline-scan" src="../notation/p0640/m004.png" alt="原书行内记号" width="475" height="87" style="width:5.534em;height:auto;vertical-align:-0.295em"> 蕴含

[![原书图文，第 615 页](../../scans/p0640/b001.png)](../../scans/p0640/b001.png)

因此，通过这一变换

[![原书图文，第 615 页](../../scans/p0640/b002.png)](../../scans/p0640/b002.png)

其中积分变量被替换为 <img class="inline-scan" src="../../scans/p0640/i006.png" alt="原书行内记号" width="334" height="85" style="width:3.891em;height:auto;vertical-align:-0.245em">。关系式 <img class="inline-scan" src="../../scans/p0640/i007.png" alt="原书行内记号" width="134" height="81" style="width:1.561em;height:auto;vertical-align:-0.221em"> 对每一段光滑的函数均有效。

[![原书图文，第 615 页](../../scans/p0640/b003.png)](../../scans/p0640/b003.png)

我们设定 <img class="inline-scan" src="../notation/p0640/m005.png" alt="原书行内记号" width="914" height="90" style="width:10.649em;height:auto;vertical-align:-0.273em">，并将 <img class="inline-scan" src="../notation/p0640/m006.png" alt="原书行内记号" width="136" height="82" style="width:1.584em;height:auto;vertical-align:-0.203em"> 写成如下形式：<a class="formula-context" data-focus="0.08579,0.59630,0.38605,0.67621" href="../../scans/p0640/b003.png" aria-label="在原书图中定位此式">见原式</a>。现在，对于极限的正式过渡为<img class="inline-scan" src="../notation/p0640/expr-bc2424341d0315.png" alt="原书行内公式" width="262" height="61" style="width:3.529em;height:auto;vertical-align:-0.059em">或<a class="formula-context" data-focus="0.16642,0.72031,0.33648,0.78943" href="../../scans/p0640/b003.png" aria-label="在原书图中定位此式">见原式</a>这是显然的，由此得到傅里叶积分公式，该公式将在第 X 卷中予以严格证明。<img class="inline-scan" src="../notation/p0640/m007.png" alt="原书行内记号" width="64" height="63" style="width:0.746em;height:auto;vertical-align:-0.040em">对于一大类函数 f，该公式可写成更清晰的对称形式，即 a 与 b 之间的一对互逆积分关系：<img class="inline-scan" src="../../scans/p0640/i010.png" alt="原书行内记号" width="459" height="85" style="width:5.348em;height:auto;vertical-align:-0.291em">而其“傅里叶变换”<img class="inline-scan" src="../../scans/p0640/i011.png" alt="原书行内记号" width="177" height="79" style="width:2.062em;height:auto;vertical-align:-0.198em">

[![原书图文，第 615 页](../../scans/p0640/b004.png)](../../scans/p0640/b004.png)

傅里叶积分公式 <img class="inline-scan" src="../../scans/p0640/i012.png" alt="原书行内记号" width="133" height="81" style="width:1.550em;height:auto;vertical-align:-0.221em"> 可以写成一种形式，其中不使用虚指数。我们只需使用表达式

[![原书图文，第 615 页](../../scans/p0640/b005.png)](../../scans/p0640/b005.png)

<a id="page-641"></a>

## 第 616 页

[原始扫描页](../../scans/p0641.png)

[![原书图文，第 616 页](../../scans/p0641/b001.png)](../../scans/p0641/b001.png)

由于 <img class="inline-scan" src="../notation/p0641/m001.png" alt="原书行内记号" width="416" height="81" style="width:5.094em;height:auto;vertical-align:-0.237em"> 是 <img class="inline-scan" src="../notation/p0641/m002.png" alt="原书行内记号" width="42" height="43" style="width:0.514em;height:auto;vertical-align:-0.041em"> 的奇函数，而 <img class="inline-scan" src="../notation/p0641/m003.png" alt="原书行内记号" width="431" height="81" style="width:5.278em;height:auto;vertical-align:-0.261em"> 是 <img class="inline-scan" src="../notation/p0641/expr-b81b39b812c7f7.png" alt="原书行内公式" width="151" height="66" style="width:1.830em;height:auto;vertical-align:-0.137em"> 的偶函数，因此对 <img class="inline-scan" src="../notation/p0641/expr-d6705195ac1f7b.png" alt="原书行内公式" width="42" height="44" style="width:0.514em;height:auto;vertical-align:-0.016em"> 从 <a class="formula-context" data-focus="0.64902,0.52278,0.65964,0.99168" href="../../scans/p0641/b001.png" aria-label="在原书图中定位此式">见原式</a> 到该项的积分贡献为零；而对方程项进行积分，则所得结果为从 <img class="inline-scan" src="../notation/p0641/m005.png" alt="原书行内记号" width="43" height="62" style="width:0.527em;height:auto;vertical-align:-0.053em"> 积分至 <img class="inline-scan" src="../notation/p0641/m006.png" alt="原书行内记号" width="91" height="47" style="width:1.114em;height:auto;vertical-align:-0.065em"> 所得值的两倍。故

[![原书图文，第 616 页](../../scans/p0641/b002.png)](../../scans/p0641/b002.png)

### A.I.2 间断点处的吉布斯现象 {#chapter-08-s10}

[![A.I.2 间断点处的吉布斯现象](../../scans/p0641/b003.png)](../../scans/p0641/b003.png)

傅里叶级数在跳跃间断点附近的收敛性质表现出一个显著的特征，吉布斯正是通过考察傅里叶多项式的图形而发现了这一特征。

[![原书图文，第 616 页](../../scans/p0641/b004.png)](../../scans/p0641/b004.png)

正如第 <img class="inline-scan" src="../../scans/p0641/i002.png" alt="原书行内记号" width="288" height="83" style="width:3.527em;height:auto;vertical-align:-0.282em"> 章中所强调的，收敛序列在极限函数的间断点附近，其收敛是不均匀的

[![原书图文，第 616 页](../../scans/p0641/b005.png)](../../scans/p0641/b005.png)

函数可以通过逼近函数的连续图如何未能趋近于极限函数的不连续图这一方式加以直观理解。

在傅里叶级数中，这些图并不简单地趋近于

[![原书图文，第 616 页](../../scans/p0641/b006.png)](../../scans/p0641/b006.png)

图 <img class="inline-scan" src="../notation/p0641/expr-ba6ec55bea68d8.png" alt="原书行内公式" width="232" height="87" style="width:2.841em;height:auto;vertical-align:-0.299em"> 补充了连接两端点的垂直线段 <img class="inline-scan" src="../notation/p0641/expr-eda297ac0f01c3.png" alt="原书行内公式" width="210" height="72" style="width:2.571em;height:auto;vertical-align:-0.115em">，位于跳跃点 <img class="inline-scan" src="../notation/p0641/m007.png" alt="原书行内记号" width="368" height="86" style="width:4.506em;height:auto;vertical-align:-0.286em">。相反，图 <img class="inline-scan" src="../notation/p0641/m008.png" alt="原书行内记号" width="85" height="79" style="width:1.041em;height:auto;vertical-align:-0.237em"> 显示的是波浪，这些波浪在 <img class="inline-scan" src="../notation/p0641/expr-e056204da60275.png" alt="原书行内公式" width="38" height="73" style="width:0.465em;height:auto;vertical-align:-0.139em"> 附近超过 <img class="inline-scan" src="../notation/p0641/expr-3c0e5ff5d6a7f6.png" alt="原书行内公式" width="1126" height="86" style="width:13.788em;height:auto;vertical-align:-0.286em"> 左右两侧的值，超出量约为跳跃总高度的 <img class="inline-scan" src="../../scans/p0641/i005.png" alt="原书行内记号" width="118" height="79" style="width:1.442em;height:auto;vertical-align:-0.232em">。因此，

[![原书图文，第 616 页](../../scans/p0641/b007.png)](../../scans/p0641/b007.png)

逼近图不仅近似于由 <a class="formula-context" data-focus="0.72401,0.00121,0.78143,1.00000" href="../../scans/p0641/b007.png" aria-label="在原书图中定位此式">见原式</a> 的图像加上在 <img class="inline-scan" src="../../scans/p0641/i006.png" alt="原书行内记号" width="226" height="74" style="width:2.767em;height:auto;vertical-align:-0.159em"> 处的垂直线段所构成的图像，而且会越过连接 <img class="inline-scan" src="../notation/p0641/m009.png" alt="原书行内记号" width="158" height="86" style="width:1.933em;height:auto;vertical-align:-0.311em"> 图像上这两点的连线段。

[![原书图文，第 616 页](../../scans/p0641/b008.png)](../../scans/p0641/b008.png)

两端；见图 <img class="inline-scan" src="../notation/p0641/m010.png" alt="原书行内记号" width="105" height="63" style="width:1.278em;height:auto;vertical-align:-0.042em">、<img class="inline-scan" src="../notation/p0641/m011.png" alt="原书行内记号" width="419" height="86" style="width:5.099em;height:auto;vertical-align:-0.297em"> 和 <img class="inline-scan" src="../notation/p0641/m012.png" alt="原书行内记号" width="139" height="65" style="width:1.692em;height:auto;vertical-align:-0.029em">。这一情况的数学分析是简单的，只需讨论函数 <img class="inline-scan" src="../../scans/p0641/i011.png" alt="原书行内记号" width="138" height="79" style="width:1.690em;height:auto;vertical-align:-0.220em"> 的间断点，该函数在第 <img class="inline-scan" src="../../scans/p0641/i012.png" alt="原书行内记号" width="149" height="64" style="width:1.824em;height:auto;vertical-align:-0.012em"> 节中已被归约为所有跳跃间断点，详见[第 607 页](chapter-08.md#page-632)。函数 <img class="inline-scan" src="../notation/p0641/m013.png" alt="原书行内记号" width="179" height="83" style="width:2.192em;height:auto;vertical-align:-0.250em"> 对于正 <img class="inline-scan" src="../notation/p0641/m014.png" alt="原书行内记号" width="43" height="41" style="width:0.527em;height:auto;vertical-align:0.032em"> 是 <img class="inline-scan" src="../notation/p0641/m015.png" alt="原书行内记号" width="126" height="78" style="width:1.543em;height:auto;vertical-align:-0.189em"> 公式 <img class="inline-scan" src="../notation/p0641/m016.png" alt="原书行内记号" width="471" height="87" style="width:5.767em;height:auto;vertical-align:-0.274em"> 给出的

[![原书图文，第 616 页](../../scans/p0641/b009.png)](../../scans/p0641/b009.png)

通过对公式 <img class="inline-scan" src="../../scans/p0641/i014.png" alt="原书行内记号" width="420" height="83" style="width:5.143em;height:auto;vertical-align:-0.269em"> 进行积分，我们得到

[![原书图文，第 616 页](../../scans/p0641/b010.png)](../../scans/p0641/b010.png)

<a id="page-642"></a>

## 第 617 页

[原始扫描页](../../scans/p0642.png)

因此，余项 <img class="inline-scan" src="../notation/p0642/m001.png" alt="原书行内记号" width="781" height="83" style="width:9.099em;height:auto;vertical-align:-0.226em"> 具有如下形式

[![原书图文，第 617 页](../../scans/p0642/b001.png)](../../scans/p0642/b001.png)

其中，由于表达式 <img class="inline-scan" src="../notation/p0642/m002.png" alt="原书行内记号" width="191" height="82" style="width:2.225em;height:auto;vertical-align:-0.226em"> 为 <img class="inline-scan" src="../notation/p0642/m003.png" alt="原书行内记号" width="368" height="86" style="width:4.287em;height:auto;vertical-align:-0.238em">，且该函数分段连续，其一阶导数亦分段连续，故由 [第 588 页](chapter-08.md#page-613) 中的引理可知，<img class="inline-scan" src="../notation/p0642/expr-1f12fb91a9b369.png" alt="原书行内公式" width="175" height="83" style="width:2.039em;height:auto;vertical-align:-0.238em"> 在 <img class="inline-scan" src="../notation/p0642/expr-059c4119e56950.png" alt="原书行内公式" width="248" height="47" style="width:2.889em;height:auto;vertical-align:-0.028em"> 时趋于零，且该收敛对 <img class="inline-scan" src="../notation/p0642/expr-d056144731526b.png" alt="原书行内公式" width="406" height="72" style="width:4.730em;height:auto;vertical-align:-0.086em"> 一致成立。

[![原书图文，第 617 页](../../scans/p0642/b002.png)](../../scans/p0642/b002.png)

对每一个正的 <img class="inline-scan" src="../notation/p0642/m004.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.019em">，当 <img class="inline-scan" src="../notation/p0642/m005.png" alt="原书行内记号" width="245" height="46" style="width:2.854em;height:auto;vertical-align:-0.016em"> 趋于零时（参见 [第 589 页](chapter-08.md#page-614)），收敛，然而收敛并非一致。显然，导数

[![原书图文，第 617 页](../../scans/p0642/b003.png)](../../scans/p0642/b003.png)

<img class="inline-scan" src="../notation/p0642/expr-8e8e56c4e291ca.png" alt="原书行内公式" width="176" height="83" style="width:2.050em;height:auto;vertical-align:-0.226em"> 在点 <img class="inline-scan" src="../notation/p0642/expr-ff5fcf41e7712e.png" alt="原书行内公式" width="638" height="86" style="width:7.433em;height:auto;vertical-align:-0.238em"> 处为零，其中 <img class="inline-scan" src="../notation/p0642/expr-8cada8f0ae282d.png" alt="原书行内公式" width="404" height="77" style="width:4.707em;height:auto;vertical-align:-0.156em">。

不难看到，更精确地说，<img class="inline-scan" src="../../scans/p0642/i002.png" alt="原书行内记号" width="174" height="79" style="width:2.027em;height:auto;vertical-align:-0.210em"> 在点 <img class="inline-scan" src="../../scans/p0642/i003.png" alt="原书行内记号" width="453" height="59" style="width:5.278em;height:auto;vertical-align:-0.186em"> 处取得极小值，在点 <img class="inline-scan" src="../../scans/p0642/i004.png" alt="原书行内记号" width="380" height="57" style="width:4.427em;height:auto;vertical-align:-0.163em"> 处取得极大值。此外，<img class="inline-scan" src="../../scans/p0642/i005.png" alt="原书行内记号" width="80" height="60" style="width:0.932em;height:auto;vertical-align:-0.163em"> 在极小值点处的值构成一个递增数列。因此，<img class="inline-scan" src="../../scans/p0642/i006.png" alt="原书行内记号" width="172" height="80" style="width:2.004em;height:auto;vertical-align:-0.198em"> 对于正 <img class="inline-scan" src="../../scans/p0642/i007.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:-0.012em"> 的“绝对”最小值为

[![原书图文，第 617 页](../../scans/p0642/b004.png)](../../scans/p0642/b004.png)

当 <img class="inline-scan" src="../../scans/p0642/i008.png" alt="原书行内记号" width="40" height="41" style="width:0.466em;height:auto;vertical-align:0.012em"> 很大时，余项 <img class="inline-scan" src="../../scans/p0642/i009.png" alt="原书行内记号" width="66" height="58" style="width:0.769em;height:auto;vertical-align:-0.198em"> 近似等于 <img class="inline-scan" src="../../scans/p0642/i010.png" alt="原书行内记号" width="97" height="60" style="width:1.130em;height:auto;vertical-align:-0.198em">。因此，当 <img class="inline-scan" src="../notation/p0642/m007.png" alt="原书行内记号" width="44" height="44" style="width:0.513em;height:auto;vertical-align:-0.005em"> 很大时，逼近多项式 <img class="inline-scan" src="../../scans/p0642/i012.png" alt="原书行内记号" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.198em"> 超过函数 <img class="inline-scan" src="../notation/p0642/m008.png" alt="原书行内记号" width="48" height="61" style="width:0.559em;height:auto;vertical-align:-0.226em"> 约 <img class="inline-scan" src="../notation/p0642/m009.png" alt="原书行内记号" width="316" height="84" style="width:3.682em;height:auto;vertical-align:-0.238em">，即超过函数在零点处右极限与左极限之差约 <img class="inline-scan" src="../../scans/p0642/i015.png" alt="原书行内记号" width="119" height="79" style="width:1.386em;height:auto;vertical-align:-0.221em">。因此，函数 Six) 图像的振荡分支确实超过了函数 <img class="inline-scan" src="../../scans/p0642/i017.png" alt="原书行内记号" width="140" height="82" style="width:1.631em;height:auto;vertical-align:-0.210em"> 图像的高度，并表现出上述所述的极限现象。

不难看到，和 <img class="inline-scan" src="../../scans/p0642/i018.png" alt="原书行内记号" width="180" height="80" style="width:2.097em;height:auto;vertical-align:-0.210em"> 的费耶尔平均项是不存在吉布斯现象的。

<a id="page-643"></a>

## 第 618 页

[原始扫描页](../../scans/p0643.png)

### A.I.3 傅里叶级数的积分 {#chapter-08-s11}

[![A.I.3 傅里叶级数的积分](../../scans/p0643/b001.png)](../../scans/p0643/b001.png)

前面已经看到（第 536 页），无穷级数如果一致收敛，就可以逐项积分。对于傅里叶级数，还有一个值得注意的结果：它总是可以逐项积分。具体地说，如果 f(x) 是区间 −π ≤ x ≤ π 上的分段连续函数，它的形式傅里叶展开为

[![原书图文，第 618 页](../../scans/p0643/b002.png)](../../scans/p0643/b002.png)

此时，对于任意两点 <img class="inline-scan" src="../notation/p0643/m004.png" alt="原书行内记号" width="210" height="60" style="width:2.495em;height:auto;vertical-align:-0.195em">，傅里叶级数可以逐项积分。此外，当 <img class="inline-scan" src="../../scans/p0643/i007.png" alt="原书行内记号" width="89" height="57" style="width:1.057em;height:auto;vertical-align:-0.202em"> 固定时，右侧的级数在 <img class="inline-scan" src="../../scans/p0643/i006.png" alt="原书行内记号" width="68" height="57" style="width:0.808em;height:auto;vertical-align:-0.214em"> 上一致收敛。该定理的显著之处在于：我们不仅不需要假设级数的一致收敛性，甚至不需要利用其收敛性。

为证明该定理，仿照 [第 606 页](chapter-08.md#page-631) 定义如下。

[![原书图文，第 618 页](../../scans/p0643/b003.png)](../../scans/p0643/b003.png)

<img class="inline-scan" src="../notation/p0643/m005.png" alt="原书行内记号" width="149" height="82" style="width:1.788em;height:auto;vertical-align:-0.257em">它是连续的，且具有分段连续的导数；此外，它满足条件<img class="inline-scan" src="../notation/p0643/m006.png" alt="原书行内记号" width="702" height="81" style="width:8.424em;height:auto;vertical-align:-0.221em">因此，当它被周期延拓时，它保持连续。因此，傅里叶级数

[![原书图文，第 618 页](../../scans/p0643/b004.png)](../../scans/p0643/b004.png)

<img class="inline-scan" src="../notation/p0643/m007.png" alt="原书行内记号" width="150" height="84" style="width:1.800em;height:auto;vertical-align:-0.269em"> 的级数一致收敛于 <img class="inline-scan" src="../../scans/p0643/i011.png" alt="原书行内记号" width="167" height="79" style="width:2.004em;height:auto;vertical-align:-0.216em">。利用分部积分法，对于 <img class="inline-scan" src="../notation/p0643/m008.png" alt="原书行内记号" width="221" height="76" style="width:2.652em;height:auto;vertical-align:-0.185em">，我们得到如下数值：

[![原书图文，第 618 页](../../scans/p0643/b005.png)](../../scans/p0643/b005.png)

对于傅里叶系数。因此，该级数

[![原书图文，第 618 页](../../scans/p0643/b006.png)](../../scans/p0643/b006.png)

F(x₂) − F(x₁) = ∑<sub>ν=1</sub><sup>∞</sup> [A<sub>ν</sub>(cos νx₂ − cos νx₁) + B<sub>ν</sub>(sin νx₂ − sin νx₁)]

= ∑<sub>ν=1</sub><sup>∞</sup> [−(b<sub>ν</sub>/ν)(cos νx₂ − cos νx₁) + (a<sub>ν</sub>/ν)(sin νx₂ − sin νx₁)]

<a id="page-644"></a>

## 第 619 页

[原始扫描页](../../scans/p0644.png)

在 <img class="inline-scan" src="../notation/p0644/expr-657de92911e082.png" alt="原书行内公式" width="61" height="44" style="width:0.747em;height:auto;vertical-align:-0.016em"> 上一致收敛。将 <img class="inline-scan" src="../notation/p0644/expr-2e4242dfe118f6.png" alt="原书行内公式" width="151" height="81" style="width:1.849em;height:auto;vertical-align:-0.224em"> 替换为 <a class="formula-context" data-focus="0.67040,0.10852,0.93262,0.30452" href="../../scans/p0644/b001.png" aria-label="在原书图中定位此式">见原式</a>，我们得到关系式

[![原书图文，第 619 页](../../scans/p0644/b001.png)](../../scans/p0644/b001.png)

正如断言的那样。

### 附录二 {#chapter-08-s12}

[![附录二](../../scans/p0644/b002.png)](../../scans/p0644/b002.png)

### A.II.1 伯努利多项式及其应用 {#chapter-08-s13}

[![A.II.1 伯努利多项式及其应用](../../scans/p0644/b003.png)](../../scans/p0644/b003.png)

<img class="inline-scan" src="../../scans/p0644/i001.png" alt="原书行内记号" width="61" height="41" style="width:0.739em;height:auto;vertical-align:-0.012em"> 定义与傅里叶展开 在推导泰勒级数 <img class="inline-scan" src="../../scans/p0644/i002.png" alt="原书行内记号" width="285" height="84" style="width:3.490em;height:auto;vertical-align:-0.282em"> 时，多项式

[![原书图文，第 619 页](../../scans/p0644/b004.png)](../../scans/p0644/b004.png)

在 <img class="inline-scan" src="../notation/p0644/m002.png" alt="原书行内记号" width="43" height="40" style="width:0.521em;height:auto;vertical-align:0.019em"> 中，带有参数 <img class="inline-scan" src="../notation/p0644/m003.png" alt="原书行内记号" width="40" height="73" style="width:0.485em;height:auto;vertical-align:-0.138em"> 的 <img class="inline-scan" src="../notation/p0644/m001.png" alt="原书行内记号" width="966" height="86" style="width:11.709em;height:auto;vertical-align:-0.247em"> 发挥了作用。该多项式序列由以下条件刻画：每一个多项式 <img class="inline-scan" src="../../scans/p0644/i003.png" alt="原书行内记号" width="159" height="80" style="width:1.947em;height:auto;vertical-align:-0.269em"> 都是 <img class="inline-scan" src="../../scans/p0644/i004.png" alt="原书行内记号" width="109" height="76" style="width:1.335em;height:auto;vertical-align:-0.233em"> 的原函数，即 <img class="inline-scan" src="../../scans/p0644/i005.png" alt="原书行内记号" width="351" height="86" style="width:4.298em;height:auto;vertical-align:-0.306em">。

[![原书图文，第 619 页](../../scans/p0644/b005.png)](../../scans/p0644/b005.png)

<img class="inline-scan" src="../notation/p0644/m004.png" alt="原书行内记号" width="208" height="81" style="width:2.539em;height:auto;vertical-align:-0.211em"> 并且此外，<img class="inline-scan" src="../notation/p0644/m005.png" alt="原书行内记号" width="353" height="81" style="width:4.309em;height:auto;vertical-align:-0.224em"> 和 <img class="inline-scan" src="../notation/p0644/m006.png" alt="原书行内记号" width="364" height="81" style="width:4.444em;height:auto;vertical-align:-0.224em">。我们现在通过逐次积分构造另一组引人注目的多项式——伯努利多项式，随后将其扩展为周期函数并展开为傅里叶级数。

伯努利多项式 <img class="inline-scan" src="../notation/p0644/m007.png" alt="原书行内记号" width="200" height="87" style="width:2.449em;height:auto;vertical-align:-0.274em"> 对于 <img class="inline-scan" src="../notation/p0644/m008.png" alt="原书行内记号" width="396" height="77" style="width:4.849em;height:auto;vertical-align:-0.201em"> 由以下关系递归定义：

[![原书图文，第 619 页](../../scans/p0644/b006.png)](../../scans/p0644/b006.png)

对于 <img class="inline-scan" src="../notation/p0644/expr-aeb495a6fa8195.png" alt="原书行内公式" width="229" height="70" style="width:2.804em;height:auto;vertical-align:-0.090em"> 已知的 <img class="inline-scan" src="../notation/p0644/m009.png" alt="原书行内记号" width="235" height="86" style="width:2.878em;height:auto;vertical-align:-0.212em">……，<img class="inline-scan" src="../notation/p0644/m010.png" alt="原书行内记号" width="84" height="85" style="width:1.029em;height:auto;vertical-align:-0.212em"> 条件 <img class="inline-scan" src="../notation/p0644/m011.png" alt="原书行内记号" width="178" height="81" style="width:2.180em;height:auto;vertical-align:-0.188em"> 在积分常数任意性内确定 <img class="inline-scan" src="../notation/p0644/m012.png" alt="原书行内记号" width="86" height="86" style="width:1.053em;height:auto;vertical-align:-0.212em">；该常数随后由条件 <img class="inline-scan" src="../../scans/p0644/i007.png" alt="原书行内记号" width="193" height="78" style="width:2.363em;height:auto;vertical-align:-0.220em"> 完全确定。我们立即由归纳法看到，<img class="inline-scan" src="../../scans/p0644/i008.png" alt="原书行内记号" width="84" height="83" style="width:1.029em;height:auto;vertical-align:-0.220em"> 是一个次数为 <img class="inline-scan" src="../../scans/p0644/i009.png" alt="原书行内记号" width="112" height="62" style="width:1.371em;height:auto;vertical-align:-0.012em"> 的多项式，其系数为有理数。第一个伯努利多项式很容易计算：

[![原书图文，第 619 页](../../scans/p0644/b007.png)](../../scans/p0644/b007.png)

对于 <img class="inline-scan" src="../notation/p0644/m013.png" alt="原书行内记号" width="229" height="75" style="width:2.804em;height:auto;vertical-align:-0.163em">，由 <img class="inline-scan" src="../notation/p0644/m014.png" alt="原书行内记号" width="261" height="80" style="width:3.196em;height:auto;vertical-align:-0.212em"> 我们有

[![原书图文，第 619 页](../../scans/p0644/b008.png)](../../scans/p0644/b008.png)

<a id="page-645"></a>

## 第 620 页

[原始扫描页](../../scans/p0645.png)

因此，多项式 <img class="inline-scan" src="../../scans/p0645/i001.png" alt="原书行内记号" width="84" height="83" style="width:0.979em;height:auto;vertical-align:-0.198em"> 可从基本区间进行延拓

[![原书图文，第 620 页](../../scans/p0645/b001.png)](../../scans/p0645/b001.png)

<img class="inline-scan" src="../notation/p0645/expr-822e9e3d286045.png" alt="原书行内公式" width="370" height="78" style="width:4.311em;height:auto;vertical-align:-0.226em"> 对所有的 <img class="inline-scan" src="../notation/p0645/expr-78d8ccbb7849c3.png" alt="原书行内公式" width="43" height="42" style="width:0.501em;height:auto;vertical-align:-0.005em"> 作为连续周期函数 <img class="inline-scan" src="../notation/p0645/expr-082e0e3b28cbc5.png" alt="原书行内公式" width="182" height="83" style="width:2.120em;height:auto;vertical-align:-0.273em">，其周期为 <img class="inline-scan" src="../notation/p0645/m001.png" alt="原书行内记号" width="52" height="75" style="width:0.606em;height:auto;vertical-align:-0.179em">，称为伯努利函数，而函数 <img class="inline-scan" src="../../scans/p0645/i003.png" alt="原书行内记号" width="173" height="81" style="width:2.016em;height:auto;vertical-align:-0.233em"> 与不连续函数 <a class="formula-context" data-focus="0.63924,0.08577,0.84443,0.25658" href="../../scans/p0645/b002.png" aria-label="在原书图中定位此式">见原式</a> 及 <img class="inline-scan" src="../notation/p0645/expr-b307eff01bcd85.png" alt="原书行内公式" width="127" height="78" style="width:1.480em;height:auto;vertical-align:-0.213em"> 重合。

[![原书图文，第 620 页](../../scans/p0645/b002.png)](../../scans/p0645/b002.png)

公式 <img class="inline-scan" src="../notation/p0645/m002.png" alt="原书行内记号" width="467" height="86" style="width:5.441em;height:auto;vertical-align:-0.272em"> 可表示为傅里叶级数。通过逐次积分，我们由此得到

[![原书图文，第 620 页](../../scans/p0645/b003.png)](../../scans/p0645/b003.png)

对于偶数 <img class="inline-scan" src="../notation/p0645/m003.png" alt="原书行内记号" width="63" height="56" style="width:0.734em;height:auto;vertical-align:-0.155em">，对于奇数 <img class="inline-scan" src="../notation/p0645/m004.png" alt="原书行内记号" width="61" height="44" style="width:0.711em;height:auto;vertical-align:-0.039em">，在原始区间 <img class="inline-scan" src="../../scans/p0645/i004.png" alt="原书行内记号" width="367" height="76" style="width:4.276em;height:auto;vertical-align:-0.175em"> 内，周期函数 <img class="inline-scan" src="../notation/p0645/m005.png" alt="原书行内记号" width="169" height="84" style="width:1.969em;height:auto;vertical-align:-0.238em"> 与伯努利多项式 <img class="inline-scan" src="../../scans/p0645/i006.png" alt="原书行内记号" width="186" height="85" style="width:2.167em;height:auto;vertical-align:-0.221em"> 相同。对于 <img class="inline-scan" src="../notation/p0645/m006.png" alt="原书行内记号" width="65" height="56" style="width:0.757em;height:auto;vertical-align:-0.168em">，偶数 <img class="inline-scan" src="../notation/p0645/m007.png" alt="原书行内记号" width="52" height="61" style="width:0.606em;height:auto;vertical-align:-0.214em"> 是偶函数；对于 <img class="inline-scan" src="../notation/p0645/m008.png" alt="原书行内记号" width="41" height="44" style="width:0.478em;height:auto;vertical-align:-0.005em">，奇数 <img class="inline-scan" src="../notation/p0645/m009.png" alt="原书行内记号" width="87" height="61" style="width:1.014em;height:auto;vertical-align:-0.214em"> 是奇函数；等价地

[![原书图文，第 620 页](../../scans/p0645/b004.png)](../../scans/p0645/b004.png)

后承的伯努利多项式中的常数项构成一个值得注意的有理数序列。

[![原书图文，第 620 页](../../scans/p0645/b005.png)](../../scans/p0645/b005.png)

我们立即从傅里叶展开式得到

[![原书图文，第 620 页](../../scans/p0645/b006.png)](../../scans/p0645/b006.png)

对于奇数 <img class="inline-scan" src="../notation/p0645/m010.png" alt="原书行内记号" width="314" height="75" style="width:3.658em;height:auto;vertical-align:-0.156em">，……；对于偶数 <img class="inline-scan" src="../notation/p0645/expr-a4fdd2dda1e9f2.png" alt="原书行内公式" width="315" height="76" style="width:3.670em;height:auto;vertical-align:-0.180em">，……。

此外，显然，当 <img class="inline-scan" src="../notation/p0645/m011.png" alt="原书行内记号" width="293" height="75" style="width:3.414em;height:auto;vertical-align:-0.168em"> 为偶数时，<img class="inline-scan" src="../notation/p0645/m012.png" alt="原书行内记号" width="119" height="80" style="width:1.386em;height:auto;vertical-align:-0.203em"> 的符号交替。

对于随 <img class="inline-scan" src="../../scans/p0645/i010.png" alt="原书行内记号" width="62" height="54" style="width:0.722em;height:auto;vertical-align:-0.128em"> 增大而迅速减小的数 <img class="inline-scan" src="../../scans/p0645/i009.png" alt="原书行内记号" width="76" height="79" style="width:0.885em;height:auto;vertical-align:-0.210em">，雅各布·伯努利引入了以下更为适宜的

[![原书图文，第 620 页](../../scans/p0645/b007.png)](../../scans/p0645/b007.png)

我们称之为伯努利数。数字 <img class="inline-scan" src="../notation/p0645/m013.png" alt="原书行内记号" width="273" height="81" style="width:3.181em;height:auto;vertical-align:-0.179em"> <img class="inline-scan" src="../../scans/p0645/i011.png" alt="原书行内记号" width="397" height="79" style="width:4.625em;height:auto;vertical-align:-0.245em"> 与前述引入的伯努利数相同，

<a id="page-646"></a>

## 第 621 页

[原始扫描页](../../scans/p0646.png)

[第 562 页](chapter-07.md#page-587) 将在稍后变得明显。特别是，

[![原书图文，第 621 页](../../scans/p0646/b001.png)](../../scans/p0646/b001.png)

作为公式 <img class="inline-scan" src="../../scans/p0646/i002.png" alt="原书行内记号" width="192" height="79" style="width:2.304em;height:auto;vertical-align:-0.216em"> 的推论，我们有

[![原书图文，第 621 页](../../scans/p0646/b002.png)](../../scans/p0646/b002.png)

黎曼 <img class="inline-scan" src="../../scans/p0646/i003.png" alt="原书行内记号" width="525" height="87" style="width:6.300em;height:auto;vertical-align:-0.312em"> 对整数 <img class="inline-scan" src="../notation/p0646/m001.png" alt="原书行内记号" width="241" height="66" style="width:2.892em;height:auto;vertical-align:-0.053em"> 的一个显式表示（参见 [第 560 页](chapter-07.md#page-585)），通过已知数字获得。例如，我们得到如下惊人的公式：

[![原书图文，第 621 页](../../scans/p0646/b003.png)](../../scans/p0646/b003.png)

并且由于 <img class="inline-scan" src="../notation/p0646/m003.png" alt="原书行内记号" width="270" height="58" style="width:3.240em;height:auto;vertical-align:-0.161em">，数列 <img class="inline-scan" src="../notation/p0646/m004.png" alt="原书行内记号" width="79" height="82" style="width:0.948em;height:auto;vertical-align:-0.245em"> 趋于零，而数列 <img class="inline-scan" src="../notation/p0646/m005.png" alt="原书行内记号" width="91" height="79" style="width:1.092em;height:auto;vertical-align:-0.245em"> 趋于无穷大。首先，我们有 <img class="inline-scan" src="../notation/p0646/expr-e2a56497ad1c84.png" alt="原书行内公式" width="250" height="70" style="width:3.000em;height:auto;vertical-align:-0.125em">。由于 <img class="inline-scan" src="../notation/p0646/expr-ed00d98045c915.png" alt="原书行内公式" width="435" height="81" style="width:5.220em;height:auto;vertical-align:-0.245em">，当 <img class="inline-scan" src="../notation/p0646/expr-cc7648d21e3891.png" alt="原书行内公式" width="269" height="58" style="width:3.228em;height:auto;vertical-align:-0.209em"> 时，我们有 <img class="inline-scan" src="../notation/p0646/expr-b784b8b74994eb.png" alt="原书行内公式" width="294" height="80" style="width:3.528em;height:auto;vertical-align:-0.269em">，而 <img class="inline-scan" src="../notation/p0646/m006.png" alt="原书行内记号" width="360" height="86" style="width:4.320em;height:auto;vertical-align:-0.268em">。此外，正如容易看出那样，右端趋于无穷大。

<img class="inline-scan" src="../../scans/p0646/i010.png" alt="原书行内记号" width="96" height="61" style="width:1.164em;height:auto;vertical-align:0.012em"> 生成函数；三角函数与双曲余切函数的泰勒级数。伯努利数与多项式以一种优雅的方式导出了余切函数及相关函数的泰勒展开。这些展开式最简便地通过所谓的生成函数来实现。

<a id="page-647"></a>

## 第 622 页

[原始扫描页](../../scans/p0647.png)

伯努利函数的函数，即函数

[![原书图文，第 622 页](../../scans/p0647/b001.png)](../../scans/p0647/b001.png)

这是以参数 <img class="inline-scan" src="../../scans/p0647/i002.png" alt="原书行内记号" width="42" height="50" style="width:0.504em;height:auto;vertical-align:-0.012em"> 的伯努利函数为系数的 <img class="inline-scan" src="../../scans/p0647/i001.png" alt="原书行内记号" width="31" height="39" style="width:0.372em;height:auto;vertical-align:0.012em"> 的幂级数。基于方程组 <img class="inline-scan" src="../../scans/p0647/i004.png" alt="原书行内记号" width="135" height="79" style="width:1.620em;height:auto;vertical-align:-0.228em"> 的傅里叶展开，我们有如下估计：

[![原书图文，第 622 页](../../scans/p0647/b002.png)](../../scans/p0647/b002.png)

<img class="inline-scan" src="../notation/p0647/m001.png" alt="原书行内记号" width="107" height="65" style="width:1.284em;height:auto;vertical-align:-0.029em"> 所有 <img class="inline-scan" src="../notation/p0647/m002.png" alt="原书行内记号" width="46" height="65" style="width:0.552em;height:auto;vertical-align:-0.173em"> 和 <img class="inline-scan" src="../notation/p0647/m003.png" alt="原书行内记号" width="239" height="76" style="width:2.868em;height:auto;vertical-align:-0.185em">，因此级数 <img class="inline-scan" src="../../scans/p0647/i007.png" alt="原书行内记号" width="209" height="81" style="width:2.508em;height:auto;vertical-align:-0.204em"> 的 <img class="inline-scan" src="../../scans/p0647/i006.png" alt="原书行内记号" width="115" height="63" style="width:1.380em;height:auto;vertical-align:-0.036em"> 项的绝对值小于 <img class="inline-scan" src="../../scans/p0647/i008.png" alt="原书行内记号" width="369" height="84" style="width:4.428em;height:auto;vertical-align:-0.228em">。因此，对所有<img class="inline-scan" src="../../scans/p0647/i009.png" alt="原书行内记号" width="24" height="50" style="width:0.288em;height:auto;vertical-align:-0.012em">幂级数的收敛半径在<img class="inline-scan" src="../../scans/p0647/i010.png" alt="原书行内记号" width="32" height="39" style="width:0.384em;height:auto;vertical-align:0.024em">至少是<img class="inline-scan" src="../../scans/p0647/i011.png" alt="原书行内记号" width="110" height="73" style="width:1.320em;height:auto;vertical-align:-0.168em">正如与级数比较所见

[![原书图文，第 622 页](../../scans/p0647/b003.png)](../../scans/p0647/b003.png)

由于对于固定的 <img class="inline-scan" src="../notation/p0647/expr-e04f0dc409008f.png" alt="原书行内公式" width="33" height="42" style="width:0.396em;height:auto;vertical-align:0.007em">，当 <img class="inline-scan" src="../notation/p0647/expr-b1ab8a6e560536.png" alt="原书行内公式" width="290" height="79" style="width:3.480em;height:auto;vertical-align:-0.221em"> 成立时，<img class="inline-scan" src="../notation/p0647/expr-88dd9ebc6126ac.png" alt="原书行内公式" width="217" height="81" style="width:2.604em;height:auto;vertical-align:-0.233em"> 的级数存在一个与 <img class="inline-scan" src="../../scans/p0647/i012.png" alt="原书行内记号" width="42" height="63" style="width:0.504em;height:auto;vertical-align:-0.168em"> 无关的收敛优级数，因此由一般理论（参见 [第 535 页](chapter-07.md#page-560)）可知，该级数对所有 <img class="inline-scan" src="../../scans/p0647/i014.png" alt="原书行内记号" width="42" height="51" style="width:0.504em;height:auto;vertical-align:-0.024em"> 一致收敛。因此，它在此区域内可以逐项积分；若所得级数也一致收敛，则也可以逐项求导。我们使用

[![原书图文，第 622 页](../../scans/p0647/b004.png)](../../scans/p0647/b004.png)

这一事实用于确定 <img class="inline-scan" src="../notation/p0647/m005.png" alt="原书行内记号" width="211" height="80" style="width:2.532em;height:auto;vertical-align:-0.220em"> 的显式公式（参见 [第 539 页](chapter-07.md#page-564)）。对 <img class="inline-scan" src="../notation/p0647/expr-00373a4b596c46.png" alt="原书行内公式" width="27" height="52" style="width:0.324em;height:auto;vertical-align:-0.016em"> 逐项求导，形式上可得：当 <img class="inline-scan" src="../notation/p0647/expr-645685ee94bcf3.png" alt="原书行内公式" width="356" height="72" style="width:4.272em;height:auto;vertical-align:-0.136em"> 时，（而当 <img class="inline-scan" src="../notation/p0647/m007.png" alt="原书行内记号" width="192" height="63" style="width:2.304em;height:auto;vertical-align:-0.004em"> 或 <img class="inline-scan" src="../notation/p0647/m008.png" alt="原书行内记号" width="404" height="83" style="width:4.848em;height:auto;vertical-align:-0.232em"> 时则无导数）。

[![原书图文，第 622 页](../../scans/p0647/b005.png)](../../scans/p0647/b005.png)

该级数具有与原级数相同的形式，且显然一致收敛，因此逐项求导是合理的。因此

[![原书图文，第 622 页](../../scans/p0647/b006.png)](../../scans/p0647/b006.png)

对于每一个固定的 <img class="inline-scan" src="../notation/p0647/expr-63f1663aa8ec87.png" alt="原书行内公式" width="32" height="41" style="width:0.384em;height:auto;vertical-align:0.032em">，满足 <img class="inline-scan" src="../notation/p0647/expr-fb873069bc97c7.png" alt="原书行内公式" width="290" height="79" style="width:3.480em;height:auto;vertical-align:-0.208em">，且对于 <img class="inline-scan" src="../notation/p0647/expr-19a08ad8434178.png" alt="原书行内公式" width="381" height="75" style="width:4.572em;height:auto;vertical-align:-0.160em">，生成函数 <img class="inline-scan" src="../notation/p0647/m009.png" alt="原书行内记号" width="211" height="81" style="width:2.532em;height:auto;vertical-align:-0.220em"> 满足微分方程 <img class="inline-scan" src="../notation/p0647/m010.png" alt="原书行内记号" width="573" height="84" style="width:6.876em;height:auto;vertical-align:-0.232em">。该微分方程的通解为 <img class="inline-scan" src="../notation/p0647/m011.png" alt="原书行内记号" width="322" height="80" style="width:3.864em;height:auto;vertical-align:-0.172em">，其中 <img class="inline-scan" src="../notation/p0647/m012.png" alt="原书行内记号" width="37" height="44" style="width:0.444em;height:auto;vertical-align:-0.016em"> 是

<a id="page-648"></a>

## 第 623 页

[原始扫描页](../../scans/p0648.png)

一个其值依赖于 <img class="inline-scan" src="../../scans/p0648/i001.png" alt="原书行内记号" width="32" height="40" style="width:0.384em;height:auto;vertical-align:0.024em"> 作为参数（参见 [第 223 页](chapter-03.md#page-248)）的因子（223 页）。为了确定 <img class="inline-scan" src="../notation/p0648/m002.png" alt="原书行内记号" width="55" height="56" style="width:0.660em;height:auto;vertical-align:-0.173em">，我们需要对 <img class="inline-scan" src="../notation/p0648/m003.png" alt="原书行内记号" width="210" height="81" style="width:2.520em;height:auto;vertical-align:-0.221em"> 的级数关于 <img class="inline-scan" src="../notation/p0648/m004.png" alt="原书行内记号" width="25" height="53" style="width:0.300em;height:auto;vertical-align:-0.041em"> 进行积分，积分区间为

[![原书图文，第 623 页](../../scans/p0648/b001.png)](../../scans/p0648/b001.png)

因此，<img class="inline-scan" src="../notation/p0648/m005.png" alt="原书行内记号" width="505" height="87" style="width:6.060em;height:auto;vertical-align:-0.257em">，我们得到最终结果。令 <img class="inline-scan" src="../notation/p0648/m006.png" alt="原书行内记号" width="192" height="64" style="width:2.304em;height:auto;vertical-align:-0.040em"> 代入此表达式，我们得到函数 f 的泰勒级数

[![原书图文，第 623 页](../../scans/p0648/b002.png)](../../scans/p0648/b002.png)

既然 <img class="inline-scan" src="../notation/p0648/m007.png" alt="原书行内记号" width="338" height="81" style="width:4.056em;height:auto;vertical-align:-0.220em"> 成立，则在两边同时加上 <img class="inline-scan" src="../notation/p0648/m008.png" alt="原书行内记号" width="74" height="79" style="width:0.888em;height:auto;vertical-align:-0.208em"> 可得

[![原书图文，第 623 页](../../scans/p0648/b003.png)](../../scans/p0648/b003.png)

顺便一提，该公式表明，<img class="inline-scan" src="../../scans/p0648/i006.png" alt="原书行内记号" width="432" height="81" style="width:5.184em;height:auto;vertical-align:-0.228em"> 即为在 [第 562 页](chapter-07.md#page-587)。 中引入的伯努利数。由于 <img class="inline-scan" src="../notation/p0648/m010.png" alt="原书行内记号" width="227" height="81" style="width:2.724em;height:auto;vertical-align:-0.233em"> 和 <img class="inline-scan" src="../notation/p0648/m011.png" alt="原书行内记号" width="245" height="81" style="width:2.940em;height:auto;vertical-align:-0.233em">，对于奇数 <img class="inline-scan" src="../notation/p0648/m012.png" alt="原书行内记号" width="63" height="57" style="width:0.756em;height:auto;vertical-align:-0.184em">，我们有

[![原书图文，第 623 页](../../scans/p0648/b004.png)](../../scans/p0648/b004.png)

因此，我们得到了双曲余切函数的泰勒级数，该级数已在 [第 563 页](chapter-07.md#page-588)； 中给出；其泰勒系数与伯努利数有简单的关系；我们现在已证明，该展开式对

[![原书图文，第 623 页](../../scans/p0648/b005.png)](../../scans/p0648/b005.png)

<a id="page-649"></a>

## 第 624 页

[原始扫描页](../../scans/p0649.png)

同样，我们得到普通（三角）余切函数的泰勒级数。我们从 <img class="inline-scan" src="../notation/p0649/expr-0ec8b7c641fc00.png" alt="原书行内公式" width="705" height="88" style="width:8.545em;height:auto;vertical-align:-0.271em"> 开始，利用生成函数

[![原书图文，第 624 页](../../scans/p0649/b001.png)](../../scans/p0649/b001.png)

二次求导后，我们发现 <img class="inline-scan" src="../../scans/p0649/i002.png" alt="原书行内记号" width="56" height="60" style="width:0.679em;height:auto;vertical-align:-0.012em"> 满足微分方程

[![原书图文，第 624 页](../../scans/p0649/b002.png)](../../scans/p0649/b002.png)

<img class="inline-scan" src="../notation/p0649/expr-a11107a8ed4344.png" alt="原书行内公式" width="683" height="86" style="width:8.279em;height:auto;vertical-align:-0.234em"> 的通解为 <img class="inline-scan" src="../notation/p0649/expr-6ab973ccbecc05.png" alt="原书行内公式" width="916" height="84" style="width:11.103em;height:auto;vertical-align:-0.258em">，其中 <img class="inline-scan" src="../notation/p0649/m001.png" alt="原书行内记号" width="42" height="45" style="width:0.509em;height:auto;vertical-align:-0.029em"> 和 <img class="inline-scan" src="../notation/p0649/m002.png" alt="原书行内记号" width="41" height="64" style="width:0.497em;height:auto;vertical-align:-0.041em"> 不依赖于 <img class="inline-scan" src="../../scans/p0649/i004.png" alt="原书行内记号" width="25" height="51" style="width:0.303em;height:auto;vertical-align:-0.036em">，但可能依赖于 <img class="inline-scan" src="../../scans/p0649/i005.png" alt="原书行内记号" width="31" height="39" style="width:0.376em;height:auto;vertical-align:0.000em"> 作为参数。至

[![原书图文，第 624 页](../../scans/p0649/b003.png)](../../scans/p0649/b003.png)

确定 <img class="inline-scan" src="../notation/p0649/expr-96042c27fc9665.png" alt="原书行内公式" width="45" height="44" style="width:0.545em;height:auto;vertical-align:-0.029em"> 和 <img class="inline-scan" src="../notation/p0649/expr-d520031ab6ecea.png" alt="原书行内公式" width="42" height="65" style="width:0.509em;height:auto;vertical-align:-0.041em">，我们使用两个条件。第一个，<a class="formula-context" data-focus="0.74737,0.24611,0.98525,0.73865" href="../../scans/p0649/b003.png" aria-label="在原书图中定位此式">见原式</a>，是通过逐项积分得到的。第二个，

[![原书图文，第 624 页](../../scans/p0649/b004.png)](../../scans/p0649/b004.png)

对于所有的 <img class="inline-scan" src="../notation/p0649/m003.png" alt="原书行内记号" width="53" height="56" style="width:0.642em;height:auto;vertical-align:-0.186em">，通过逐项求导来求导，在此过程中我们利用这样一个事实：对于 <a class="formula-context" data-focus="0.12516,0.62336,0.21485,0.77831" href="../../scans/p0649/b004.png" aria-label="在原书图中定位此式">见原式</a> 这些条件意味着

[![原书图文，第 624 页](../../scans/p0649/b005.png)](../../scans/p0649/b005.png)

因此，对于 <a class="formula-context" data-focus="0.16834,0.40200,0.44536,0.55840" href="../../scans/p0649/b005.png" aria-label="在原书图中定位此式">见原式</a>，我们将细节留给读者。

若在此公式中令 <img class="inline-scan" src="../../scans/p0649/i006.png" alt="原书行内记号" width="193" height="61" style="width:2.339em;height:auto;vertical-align:-0.024em">，则得余切函数的泰勒展开式（参见 [第 563 页](chapter-07.md#page-588)） 中的 <a class="formula-context" data-focus="0.37637,0.00099,0.48946,0.18067" href="../../scans/p0649/b006.png" aria-label="在原书图中定位此式">见原式</a>）。

[![原书图文，第 624 页](../../scans/p0649/b006.png)](../../scans/p0649/b006.png)

<img class="inline-scan" src="../notation/p0649/m004.png" alt="原书行内记号" width="56" height="44" style="width:0.652em;height:auto;vertical-align:-0.015em">是<img class="inline-scan" src="../notation/p0649/m005.png" alt="原书行内记号" width="574" height="64" style="width:6.687em;height:auto;vertical-align:-0.015em">求和公式在第二节<img class="inline-scan" src="../../scans/p0649/i007.png" alt="原书行内记号" width="146" height="63" style="width:1.770em;height:auto;vertical-align:-0.036em">我们利用分部积分法逐次推导了泰勒公式。在以下对欧拉一个著名公式的类似推导中，涉及伯努利多项式，或者说它们的周期

[![原书图文，第 624 页](../../scans/p0649/b007.png)](../../scans/p0649/b007.png)

扩展 <img class="inline-scan" src="../notation/p0649/m006.png" alt="原书行内记号" width="191" height="83" style="width:2.315em;height:auto;vertical-align:-0.235em"> 取多项式 <img class="inline-scan" src="../notation/p0649/m007.png" alt="原书行内记号" width="377" height="87" style="width:4.570em;height:auto;vertical-align:-0.199em"> 的前面位置。因此，我们通过变量 <img class="inline-scan" src="../../scans/p0649/i008.png" alt="原书行内记号" width="24" height="50" style="width:0.291em;height:auto;vertical-align:0.012em"> 的变换，将 [第 450 页](chapter-05.md#page-475) 中的 <img class="inline-scan" src="../notation/p0649/m008.png" alt="原书行内记号" width="43" height="44" style="width:0.521em;height:auto;vertical-align:-0.040em"> 和 <img class="inline-scan" src="../notation/p0649/m009.png" alt="原书行内记号" width="43" height="64" style="width:0.521em;height:auto;vertical-align:-0.040em"> 分别替换为 <img class="inline-scan" src="../notation/p0649/m011.png" alt="原书行内记号" width="43" height="62" style="width:0.521em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0649/m012.png" alt="原书行内记号" width="54" height="75" style="width:0.655em;height:auto;vertical-align:-0.186em">，这是始终可行的。

[![原书图文，第 624 页](../../scans/p0649/b008.png)](../../scans/p0649/b008.png)

变量 <img class="inline-scan" src="../notation/p0649/expr-6257cc70c74327.png" alt="原书行内公式" width="718" height="86" style="width:8.703em;height:auto;vertical-align:-0.259em">，因此它不是本质变化。

<a id="page-650"></a>

## 第 625 页

[原始扫描页](../../scans/p0650.png)

与其从关系开始，

[![原书图文，第 625 页](../../scans/p0650/b001.png)](../../scans/p0650/b001.png)

这将对应于我们之前推导的泰勒公式，我们从关系式开始

[![原书图文，第 625 页](../../scans/p0650/b002.png)](../../scans/p0650/b002.png)

这导致了更大的对称性。由于 <a class="formula-context" data-focus="0.07211,0.12437,0.27726,0.20233" href="../../scans/p0650/b003.png" aria-label="在原书图中定位此式">见原式</a>，分部积分的公式为

[![原书图文，第 625 页](../../scans/p0650/b003.png)](../../scans/p0650/b003.png)

对于 <img class="inline-scan" src="../notation/p0650/m001.png" alt="原书行内记号" width="1397" height="88" style="width:16.764em;height:auto;vertical-align:-0.281em"> 可得（参见第 <img class="inline-scan" src="../notation/p0650/m002.png" alt="原书行内记号" width="59" height="76" style="width:0.708em;height:auto;vertical-align:-0.173em"> 章或左端和的偏差的显式表达式）

[![原书图文，第 625 页](../../scans/p0650/b004.png)](../../scans/p0650/b004.png)

由于 <img class="inline-scan" src="../../scans/p0650/i001.png" alt="原书行内记号" width="182" height="82" style="width:2.184em;height:auto;vertical-align:-0.252em"> 的周期性，对应公式对任意两个连续整数之间的区间均成立，因此我们立即得到

[![原书图文，第 625 页](../../scans/p0650/b005.png)](../../scans/p0650/b005.png)

或者对于任何区间 <img class="inline-scan" src="../notation/p0650/m003.png" alt="原书行内记号" width="393" height="78" style="width:4.716em;height:auto;vertical-align:-0.173em">，其中 <img class="inline-scan" src="../notation/p0650/m004.png" alt="原书行内记号" width="42" height="43" style="width:0.504em;height:auto;vertical-align:-0.005em"> 和 <img class="inline-scan" src="../notation/p0650/m005.png" alt="原书行内记号" width="41" height="64" style="width:0.492em;height:auto;vertical-align:-0.005em"> 为整数，因此我们得到左和（在矩形内切矩形情形下为面积）与...之间的精确表达式。

<a id="page-651"></a>

## 第 626 页

[原始扫描页](../../scans/p0651.png)

（增函数）以及右端的第一项（曲线下的面积）；公式 <img class="inline-scan" src="../../scans/p0651/i001.png" alt="原书行内记号" width="176" height="79" style="width:2.050em;height:auto;vertical-align:-0.210em"> 是……的最简单形式。

[![原书图文，第 626 页](../../scans/p0651/b001.png)](../../scans/p0651/b001.png)

的<img class="inline-scan" src="../notation/p0651/m001.png" alt="原书行内记号" width="568" height="65" style="width:6.816em;height:auto;vertical-align:-0.041em">求和公式。

自然地，我们可以通过重复分部积分来改进这一结果。对表达式 <a class="formula-context" data-focus="0.58126,0.08449,0.80043,0.24982" href="../../scans/p0651/b002.png" aria-label="在原书图中定位此式">见原式</a> 进行积分，并设定 <img class="inline-scan" src="../notation/p0651/m002.png" alt="原书行内记号" width="322" height="88" style="width:3.796em;height:auto;vertical-align:-0.287em"> 和 <img class="inline-scan" src="../notation/p0651/m003.png" alt="原书行内记号" width="499" height="83" style="width:5.882em;height:auto;vertical-align:-0.251em">，我们得到

[![原书图文，第 626 页](../../scans/p0651/b002.png)](../../scans/p0651/b002.png)

由于第一项具有如下形式

[![原书图文，第 626 页](../../scans/p0651/b003.png)](../../scans/p0651/b003.png)

第二项可再次分部积分，得到

[![原书图文，第 626 页](../../scans/p0651/b004.png)](../../scans/p0651/b004.png)

此处，由于 <img class="inline-scan" src="../../scans/p0651/i002.png" alt="原书行内记号" width="254" height="79" style="width:2.959em;height:auto;vertical-align:-0.198em">，第一个表达式为零；我们再次分部积分，得到

[![原书图文，第 626 页](../../scans/p0651/b005.png)](../../scans/p0651/b005.png)

重复此操作，直至达到 <img class="inline-scan" src="../../scans/p0651/i003.png" alt="原书行内记号" width="125" height="59" style="width:1.456em;height:auto;vertical-align:-0.198em">，我们便得到欧拉求和公式的一般形式。

[![原书图文，第 626 页](../../scans/p0651/b006.png)](../../scans/p0651/b006.png)

其中余项 <img class="inline-scan" src="../../scans/p0651/i004.png" alt="原书行内记号" width="87" height="77" style="width:1.014em;height:auto;vertical-align:-0.221em"> 可写成以下两种形式之一

[![原书图文，第 626 页](../../scans/p0651/b007.png)](../../scans/p0651/b007.png)

或者写成式（60a）。

#### d. 应用与渐近表达式

**收敛展开式。** 欧拉求和公式可用于不同的情形。首先，若在 <i>k</i> → ∞ 时有 <i>R</i><sub><i>k</i></sub> → 0，那么无穷级数

[![原书图文，第 626 页](../../scans/p0651/b008.png)](../../scans/p0651/b008.png)

<a id="page-652"></a>

## 第 627 页

[原始扫描页](../../scans/p0652.png)

收敛，且该公式提供了一种以闭式表达相应级数和的方法，或将定函数表示为级数。

不收敛的级数展开。其次，更为重要的是，余项 <img class="inline-scan" src="../notation/p0652/m001.png" alt="原书行内记号" width="90" height="78" style="width:1.080em;height:auto;vertical-align:-0.244em"> 未必随着 <img class="inline-scan" src="../../scans/p0652/i002.png" alt="原书行内记号" width="281" height="74" style="width:3.372em;height:auto;vertical-align:-0.156em"> 趋于零，因为上述级数未必收敛。然而，有时会出现这样的情况：起初绝对值 <img class="inline-scan" src="../../scans/p0652/i007.png" alt="原书行内记号" width="120" height="78" style="width:1.440em;height:auto;vertical-align:-0.216em"> 随 <img class="inline-scan" src="../../scans/p0652/i008.png" alt="原书行内记号" width="65" height="74" style="width:0.780em;height:auto;vertical-align:-0.132em"> 的增加而减小，且对于适当选取的 <img class="inline-scan" src="../../scans/p0652/i010.png" alt="原书行内记号" width="46" height="62" style="width:0.552em;height:auto;vertical-align:-0.024em"> 值，<img class="inline-scan" src="../../scans/p0652/i009.png" alt="原书行内记号" width="122" height="79" style="width:1.464em;height:auto;vertical-align:-0.192em"> 非常小，而 <img class="inline-scan" src="../../scans/p0652/i011.png" alt="原书行内记号" width="122" height="77" style="width:1.464em;height:auto;vertical-align:-0.204em"> 则较晚（当 <img class="inline-scan" src="../../scans/p0652/i012.png" alt="原书行内记号" width="72" height="80" style="width:0.864em;height:auto;vertical-align:-0.240em"> 很大时）开始强烈增加。在这种情况下，求和公式可以成为数值计算的重要工具；虽然无法像收敛级数那样获得任意高的精度，但我们仍然可以将左边的值计算到误差不超过最小值 <img class="inline-scan" src="../../scans/p0652/i013.png" alt="原书行内记号" width="146" height="77" style="width:1.752em;height:auto;vertical-align:-0.204em"> 的范围内，这通常是一种令人满意的精度。我们将考察这两种现象的实例。

例。指数函数。我们首先考虑函数 <img class="inline-scan" src="../../scans/p0652/i014.png" alt="原书行内记号" width="381" height="84" style="width:4.572em;height:auto;vertical-align:-0.264em">，对于某些固定的 <img class="inline-scan" src="../notation/p0652/m002.png" alt="原书行内记号" width="521" height="65" style="width:6.252em;height:auto;vertical-align:-0.029em"> 和 <img class="inline-scan" src="../notation/p0652/m003.png" alt="原书行内记号" width="230" height="75" style="width:2.760em;height:auto;vertical-align:-0.161em">，对于任意数 <img class="inline-scan" src="../notation/p0652/m004.png" alt="原书行内记号" width="67" height="75" style="width:0.804em;height:auto;vertical-align:-0.161em">，我们得到关系式

[![原书图文，第 627 页](../../scans/p0652/b002.png)](../../scans/p0652/b002.png)

其中，由于 <a class="formula-context" data-focus="0.09667,0.78112,0.47263,0.83737" href="../../scans/p0652/b002.png" aria-label="在原书图中定位此式">见原式</a>，可得 <img class="inline-scan" src="../notation/p0652/m005.png" alt="原书行内记号" width="272" height="80" style="width:3.264em;height:auto;vertical-align:-0.233em">，至少对于 <img class="inline-scan" src="../../scans/p0652/i018.png" alt="原书行内记号" width="310" height="76" style="width:3.720em;height:auto;vertical-align:-0.180em"> 成立。因此，对于这些 <img class="inline-scan" src="../notation/p0652/m006.png" alt="原书行内记号" width="53" height="56" style="width:0.636em;height:auto;vertical-align:-0.161em"> 的值，我们可以让 <img class="inline-scan" src="../../scans/p0652/i020.png" alt="原书行内记号" width="44" height="61" style="width:0.528em;height:auto;vertical-align:0.000em"> 在求和公式中增长至无穷大，从而得到

[![原书图文，第 627 页](../../scans/p0652/b003.png)](../../scans/p0652/b003.png)

<a id="page-653"></a>

## 第 628 页

[原始扫描页](../../scans/p0653.png)

[![原书图文，第 628 页](../../scans/p0653/b001.png)](../../scans/p0653/b001.png)

对于函数 <img class="inline-scan" src="../notation/p0653/m001.png" alt="原书行内记号" width="366" height="86" style="width:4.436em;height:auto;vertical-align:-0.258em">，已有其他方法求得一个公式 <img class="inline-scan" src="../notation/p0653/expr-00028899538b7a.png" alt="原书行内公式" width="297" height="87" style="width:3.600em;height:auto;vertical-align:-0.271em">。注意，这里的收敛区间仍为 |z| &lt; 2π。

e. 自然数的幂和；伯努利数的递推公式

当右端的级数只有有限项时，就得到一个更简单的收敛欧拉求和公式的例子。特别地，当 <img class="inline-scan" src="../../scans/p0653/i002.png" alt="原书行内记号" width="152" height="85" style="width:1.842em;height:auto;vertical-align:-0.291em"> 是 r 次多项式且 r ≥ 1 时，f<sup>(r+1)</sup>(x) 恒等于零。我们选取 <img class="inline-scan" src="../notation/p0653/expr-273d57e4be9106.png" alt="原书行内公式" width="901" height="88" style="width:10.921em;height:auto;vertical-align:-0.308em"> 和 <img class="inline-scan" src="../notation/p0653/expr-7c78fec3a2bf68.png" alt="原书行内公式" width="267" height="79" style="width:3.236em;height:auto;vertical-align:-0.198em">。为简化起见，我们再次引入先前在 <img class="inline-scan" src="../notation/p0653/expr-4905e06efcfce2.png" alt="原书行内公式" width="296" height="86" style="width:3.588em;height:auto;vertical-align:-0.296em"> 中定义的伯努利数序列 <img class="inline-scan" src="../notation/p0653/expr-267d47171f2a53.png" alt="原书行内公式" width="134" height="81" style="width:1.624em;height:auto;vertical-align:-0.198em">，即 <img class="inline-scan" src="../notation/p0653/expr-2492551be35a02.png" alt="原书行内公式" width="460" height="82" style="width:5.576em;height:auto;vertical-align:-0.235em">，对所有 <img class="inline-scan" src="../notation/p0653/m002.png" alt="原书行内记号" width="62" height="44" style="width:0.745em;height:auto;vertical-align:-0.029em"> 均成立。注意到

[![原书图文，第 628 页](../../scans/p0653/b002.png)](../../scans/p0653/b002.png)

我们看到，欧拉公式 <img class="inline-scan" src="../../scans/p0653/i005.png" alt="原书行内记号" width="133" height="80" style="width:1.612em;height:auto;vertical-align:-0.230em"> 取如下形式：

[![原书图文，第 628 页](../../scans/p0653/b003.png)](../../scans/p0653/b003.png)

该公式可写成符号形式如下：

[![原书图文，第 628 页](../../scans/p0653/b004.png)](../../scans/p0653/b004.png)

其中，括号内的项应正式展开为二项式定理，且每一个“幂”<img class="inline-scan" src="../notation/p0653/m003.png" alt="原书行内记号" width="131" height="67" style="width:1.588em;height:auto;vertical-align:-0.029em"> 均应替换为相应的伯努利数 <img class="inline-scan" src="../../scans/p0653/i007.png" alt="原书行内记号" width="145" height="78" style="width:1.758em;height:auto;vertical-align:-0.206em">。例如，

[![原书图文，第 628 页](../../scans/p0653/b005.png)](../../scans/p0653/b005.png)

通过设定 <img class="inline-scan" src="../notation/p0653/m004.png" alt="原书行内记号" width="228" height="74" style="width:2.764em;height:auto;vertical-align:-0.175em">，公式 <img class="inline-scan" src="../notation/p0653/m005.png" alt="原书行内记号" width="137" height="79" style="width:1.661em;height:auto;vertical-align:-0.223em"> 具有如下形式

<a id="page-654"></a>

## 第 629 页

[原始扫描页](../../scans/p0654.png)

或

[![原书图文，第 629 页](../../scans/p0654/b001.png)](../../scans/p0654/b001.png)

对于所有的 <img class="inline-scan" src="../notation/p0654/expr-02e81902dd93e2.png" alt="原书行内公式" width="218" height="64" style="width:2.616em;height:auto;vertical-align:-0.016em">，即 [第 562 页](chapter-07.md#page-587)。 <img class="inline-scan" src="../../scans/p0654/i001.png" alt="原书行内记号" width="63" height="76" style="width:0.788em;height:auto;vertical-align:-0.188em"> 中给出的 <img class="inline-scan" src="../notation/p0654/expr-ce83add7912c52.png" alt="原书行内公式" width="128" height="82" style="width:1.536em;height:auto;vertical-align:-0.256em"> 的递推公式，以及欧拉常数与斯特林级数。<img class="inline-scan" src="../../scans/p0654/i002.png" alt="原书行内记号" width="579" height="62" style="width:6.948em;height:auto;vertical-align:-0.024em"> 公式在第二种情况，即发散情况下的一个应用实例，由函数 <img class="inline-scan" src="../notation/p0654/m001.png" alt="原书行内记号" width="388" height="88" style="width:4.656em;height:auto;vertical-align:-0.292em"> 给出，其中 <img class="inline-scan" src="../notation/p0654/expr-0ecbd195ff7cf9.png" alt="原书行内公式" width="484" height="76" style="width:5.814em;height:auto;vertical-align:-0.149em">。由 <img class="inline-scan" src="../notation/p0654/expr-d78012cfd211aa.png" alt="原书行内公式" width="177" height="80" style="width:2.126em;height:auto;vertical-align:-0.197em"> 可知。

[![原书图文，第 629 页](../../scans/p0654/b002.png)](../../scans/p0654/b002.png)

或者，当 <img class="inline-scan" src="../notation/p0654/m002.png" alt="原书行内记号" width="247" height="46" style="width:2.964em;height:auto;vertical-align:-0.017em"> 时，右侧的积分收敛，因为对于所有的 <img class="inline-scan" src="../../scans/p0654/i007.png" alt="原书行内记号" width="70" height="56" style="width:0.840em;height:auto;vertical-align:-0.168em">，<img class="inline-scan" src="../notation/p0654/m003.png" alt="原书行内记号" width="399" height="83" style="width:4.788em;height:auto;vertical-align:-0.233em"> 成立，因此被积函数的绝对值始终小于收敛积分 <a class="formula-context" data-focus="0.49024,0.08127,0.60592,0.25889" href="../../scans/p0654/b003.png" aria-label="在原书图中定位此式">见原式</a> 的绝对值。因此，我们在

[![原书图文，第 629 页](../../scans/p0654/b003.png)](../../scans/p0654/b003.png)

一个确定的常数 <img class="inline-scan" src="../../scans/p0654/i008.png" alt="原书行内记号" width="72" height="72" style="width:0.864em;height:auto;vertical-align:-0.180em"> 欧拉常数，已在 [第 526 页](chapter-07.md#page-551)。 中引入。于是我们得到两个结果：调和级数与对数具有相同的增长阶，两者均发散至无穷，并且两者之差有一个显式表达式。

[![原书图文，第 629 页](../../scans/p0654/b004.png)](../../scans/p0654/b004.png)

注意，当 n → ∞ 时，Rₙ 至少是一阶无穷小。

当我们利用公式 <img class="inline-scan" src="../notation/p0654/m006.png" alt="原书行内记号" width="421" height="87" style="width:5.052em;height:auto;vertical-align:-0.281em"> 得到 <img class="inline-scan" src="../notation/p0654/m004.png" alt="原书行内记号" width="587" height="86" style="width:7.044em;height:auto;vertical-align:-0.269em"> <img class="inline-scan" src="../notation/p0654/m005.png" alt="原书行内记号" width="470" height="76" style="width:5.640em;height:auto;vertical-align:-0.173em"> 时，便获得一个更为重要的应用。然后

[![原书图文，第 629 页](../../scans/p0654/b005.png)](../../scans/p0654/b005.png)

<a id="page-655"></a>

## 第 630 页

[原始扫描页](../../scans/p0655.png)

在两边加上 <img class="inline-scan" src="../notation/p0655/m001.png" alt="原书行内记号" width="173" height="85" style="width:2.055em;height:auto;vertical-align:-0.277em">，我们得到

[![原书图文，第 630 页](../../scans/p0655/b001.png)](../../scans/p0655/b001.png)

其中，当 <img class="inline-scan" src="../notation/p0655/expr-b1b0f7b669eec9.png" alt="原书行内公式" width="233" height="76" style="width:2.768em;height:auto;vertical-align:-0.170em"> 时，瑕积分收敛，因为函数 <img class="inline-scan" src="../../scans/p0655/i002.png" alt="原书行内记号" width="279" height="83" style="width:3.315em;height:auto;vertical-align:-0.238em"> 是周期函数，因此对所有 <img class="inline-scan" src="../notation/p0655/m002.png" alt="原书行内记号" width="43" height="40" style="width:0.511em;height:auto;vertical-align:0.020em"> 均有界（参见 [第 307 页](chapter-03.md#page-332)）。若注意到由 <img class="inline-scan" src="../notation/p0655/m004.png" alt="原书行内记号" width="133" height="80" style="width:1.580em;height:auto;vertical-align:-0.219em"> 可知当 <img class="inline-scan" src="../notation/p0655/m005.png" alt="原书行内记号" width="247" height="46" style="width:2.935em;height:auto;vertical-align:-0.029em"> 时，我们可以求出常数 <img class="inline-scan" src="../../scans/p0655/i004.png" alt="原书行内记号" width="64" height="60" style="width:0.760em;height:auto;vertical-align:-0.250em"> 的值。

[![原书图文，第 630 页](../../scans/p0655/b002.png)](../../scans/p0655/b002.png)

因此，我们从斯特林公式 <img class="inline-scan" src="../../scans/p0655/i006.png" alt="原书行内记号" width="392" height="85" style="width:4.657em;height:auto;vertical-align:-0.273em">（或直接由

[![原书图文，第 630 页](../../scans/p0655/b003.png)](../../scans/p0655/b003.png)

华里斯关于 <img class="inline-scan" src="../notation/p0655/m006.png" alt="原书行内记号" width="51" height="37" style="width:0.606em;height:auto;vertical-align:-0.016em"> 的乘积，如 [第 280 页](chapter-03.md#page-305) 所述，即 <img class="inline-scan" src="../notation/p0655/m008.png" alt="原书行内记号" width="511" height="107" style="width:6.071em;height:auto;vertical-align:-0.289em">。如果仍将伯努利数 <img class="inline-scan" src="../notation/p0655/m009.png" alt="原书行内记号" width="119" height="80" style="width:1.414em;height:auto;vertical-align:-0.254em"> 表示为 <img class="inline-scan" src="../notation/p0655/m010.png" alt="原书行内记号" width="611" height="82" style="width:7.259em;height:auto;vertical-align:-0.254em">（参见公式 <img class="inline-scan" src="../../scans/p0655/i008.png" alt="原书行内记号" width="154" height="78" style="width:1.830em;height:auto;vertical-align:-0.214em"> [第 620 页](chapter-08.md#page-645)），我们就得到所谓的斯特林级数。

[![原书图文，第 630 页](../../scans/p0655/b004.png)](../../scans/p0655/b004.png)

该公式是斯特林公式的改进。对于任意固定的正整数 <img class="inline-scan" src="../../scans/p0655/i010.png" alt="原书行内记号" width="45" height="62" style="width:0.535em;height:auto;vertical-align:-0.024em"> 和足够大的 <img class="inline-scan" src="../../scans/p0655/i011.png" alt="原书行内记号" width="39" height="41" style="width:0.463em;height:auto;vertical-align:-0.024em">，求和中的各项趋于零。

[![原书图文，第 630 页](../../scans/p0655/b005.png)](../../scans/p0655/b005.png)

分别具有 <img class="inline-scan" src="../notation/p0655/m011.png" alt="原书行内记号" width="1012" height="86" style="width:12.024em;height:auto;vertical-align:-0.242em"> 阶余项 <img class="inline-scan" src="../notation/p0655/m012.png" alt="原书行内记号" width="155" height="82" style="width:1.842em;height:auto;vertical-align:-0.230em"> 以 <img class="inline-scan" src="../notation/p0655/m013.png" alt="原书行内记号" width="180" height="86" style="width:2.139em;height:auto;vertical-align:-0.230em"> 的速率趋于零，因为 <img class="inline-scan" src="../notation/p0655/m014.png" alt="原书行内记号" width="274" height="85" style="width:3.255em;height:auto;vertical-align:-0.253em"> 是有界函数。因此，对于固定的 <img class="inline-scan" src="../../scans/p0655/i014.png" alt="原书行内记号" width="46" height="63" style="width:0.547em;height:auto;vertical-align:-0.036em"> 和极大的 <img class="inline-scan" src="../../scans/p0655/i015.png" alt="原书行内记号" width="39" height="40" style="width:0.463em;height:auto;vertical-align:-0.012em">，求和中的每一项都将远大于其后的各项，且余项将小于求和中的所有项。因此，我们得到一个如下形式的近似公式：

[![原书图文，第 630 页](../../scans/p0655/b006.png)](../../scans/p0655/b006.png)

然而，这种展开式不应被视为收敛无穷级数。它仅在渐近意义上正确：即如果我们截断级数，保留固定项数，例如 <img class="inline-scan" src="../notation/p0655/m015.png" alt="原书行内记号" width="48" height="64" style="width:0.570em;height:auto;vertical-align:-0.017em"> 项，那么误差 <img class="inline-scan" src="../../scans/p0655/i017.png" alt="原书行内记号" width="60" height="58" style="width:0.713em;height:auto;vertical-align:-0.214em"> 与所有保留的项相比是小的，前提是 <img class="inline-scan" src="../../scans/p0655/i018.png" alt="原书行内记号" width="39" height="40" style="width:0.463em;height:auto;vertical-align:0.000em"> 足够大。我们永远无法使误差

<a id="page-656"></a>

## 第 631 页

[原始扫描页](../../scans/p0656.png)

对于固定的 <img class="inline-scan" src="../../scans/p0656/i001.png" alt="原书行内记号" width="40" height="41" style="width:0.500em;height:auto;vertical-align:-0.025em">，通过取越来越多的项，使其任意小。事实上，无穷级数 <img class="inline-scan" src="../../scans/p0656/i002.png" alt="原书行内记号" width="133" height="80" style="width:1.663em;height:auto;vertical-align:-0.225em"> 是发散的，这一点我们可以立即从 [第 621 页](chapter-08.md#page-646) 页上关于伯努利数的估计看出。对于给定的大 <img class="inline-scan" src="../notation/p0656/m001.png" alt="原书行内记号" width="40" height="42" style="width:0.498em;height:auto;vertical-align:-0.054em">，存在一个可能使用的级数项的最优数量。因此，对于中等大小的 <img class="inline-scan" src="../../scans/p0656/i005.png" alt="原书行内记号" width="39" height="41" style="width:0.487em;height:auto;vertical-align:-0.025em">，我们有近似式

[![原书图文，第 631 页](../../scans/p0656/b001.png)](../../scans/p0656/b001.png)

对于非常大的 <img class="inline-scan" src="../../scans/p0656/i006.png" alt="原书行内记号" width="39" height="41" style="width:0.486em;height:auto;vertical-align:-0.025em">，公式

[![原书图文，第 631 页](../../scans/p0656/b002.png)](../../scans/p0656/b002.png)

给出更精确的近似值等。

### 习题 {#chapter-08-s14}

[![习题](../../scans/p0656/b003.png)](../../scans/p0656/b003.png)

[![原书图文，第 631 页](../../scans/p0656/b004.png)](../../scans/p0656/b004.png)

第 8.1 节，第 572 页 1. 周期函数 <img class="inline-scan" src="../notation/p0656/expr-92266cc239610b.png" alt="原书行内公式" width="105" height="81" style="width:1.313em;height:auto;vertical-align:-0.305em"> 的基本周期 <img class="inline-scan" src="../notation/p0656/expr-013e26e2bd668c.png" alt="原书行内公式" width="53" height="55" style="width:0.663em;height:auto;vertical-align:-0.018em"> 定义为该函数所有正周期的下确界。证明：

<img class="inline-scan" src="../notation/p0656/m002.png" alt="原书行内记号" width="89" height="71" style="width:1.113em;height:auto;vertical-align:-0.205em">如果 <img class="inline-scan" src="../notation/p0656/m003.png" alt="原书行内记号" width="216" height="69" style="width:2.700em;height:auto;vertical-align:-0.205em">，则 <img class="inline-scan" src="../notation/p0656/m004.png" alt="原书行内记号" width="52" height="55" style="width:0.650em;height:auto;vertical-align:-0.043em"> 是一个周期。<img class="inline-scan" src="../notation/p0656/m005.png" alt="原书行内记号" width="89" height="71" style="width:1.113em;height:auto;vertical-align:-0.193em">如果 <img class="inline-scan" src="../notation/p0656/m006.png" alt="原书行内记号" width="217" height="70" style="width:2.713em;height:auto;vertical-align:-0.193em"> 成立，则每一个其他周期都是 <img class="inline-scan" src="../notation/p0656/m007.png" alt="原书行内记号" width="61" height="57" style="width:0.763em;height:auto;vertical-align:-0.055em"> <a class="formula-context" data-focus="0.03785,0.00000,0.06992,0.24323" href="../../scans/p0656/b005.png" aria-label="在原书图中定位此式">见原式</a> 的整数倍。如果 <a class="formula-context" data-focus="0.12624,0.00000,0.20475,0.24323" href="../../scans/p0656/b005.png" aria-label="在原书图中定位此式">见原式</a> 成立，且 <img class="inline-scan" src="../notation/p0656/expr-8f854038d32e7b.png" alt="原书行内公式" width="55" height="81" style="width:0.688em;height:auto;vertical-align:-0.293em"> 在任意点连续，则 <img class="inline-scan" src="../notation/p0656/expr-e8497833f81d5b.png" alt="原书行内公式" width="55" height="82" style="width:0.688em;height:auto;vertical-align:-0.305em"> 为常数。

[![原书图文，第 631 页](../../scans/p0656/b005.png)](../../scans/p0656/b005.png)

<img class="inline-scan" src="../notation/p0656/m008.png" alt="原书行内记号" width="60" height="56" style="width:0.750em;height:auto;vertical-align:-0.017em"> 证明 <img class="inline-scan" src="../notation/p0656/m009.png" alt="原书行内记号" width="110" height="80" style="width:1.375em;height:auto;vertical-align:-0.292em"> 具有不可公度的周期 <img class="inline-scan" src="../notation/p0656/m010.png" alt="原书行内记号" width="73" height="71" style="width:0.913em;height:auto;vertical-align:-0.217em">，且 <img class="inline-scan" src="../notation/p0656/m011.png" alt="原书行内记号" width="86" height="71" style="width:1.075em;height:auto;vertical-align:-0.217em"> 则基本周期 <img class="inline-scan" src="../notation/p0656/expr-7dd15807e503e6.png" alt="原书行内公式" width="52" height="55" style="width:0.650em;height:auto;vertical-align:-0.030em"> 为零。举一个非常数且具有不可公度周期的函数的例子。

<img class="inline-scan" src="../notation/p0656/m012.png" alt="原书行内记号" width="58" height="58" style="width:0.725em;height:auto;vertical-align:-0.029em"> 设 <img class="inline-scan" src="../notation/p0656/m013.png" alt="原书行内记号" width="54" height="80" style="width:0.675em;height:auto;vertical-align:-0.279em"> 与 <img class="inline-scan" src="../notation/p0656/m014.png" alt="原书行内记号" width="51" height="62" style="width:0.638em;height:auto;vertical-align:-0.292em"> 的基本周期分别为 <img class="inline-scan" src="../notation/p0656/m015.png" alt="原书行内记号" width="40" height="40" style="width:0.500em;height:auto;vertical-align:-0.017em"> 与 <img class="inline-scan" src="../notation/p0656/m016.png" alt="原书行内记号" width="57" height="69" style="width:0.713em;height:auto;vertical-align:-0.154em">。若 <img class="inline-scan" src="../notation/p0656/m017.png" alt="原书行内记号" width="39" height="40" style="width:0.488em;height:auto;vertical-align:-0.029em"> 与 <img class="inline-scan" src="../notation/p0656/m018.png" alt="原书行内记号" width="40" height="59" style="width:0.500em;height:auto;vertical-align:-0.042em"> 可公度，设 <img class="inline-scan" src="../notation/p0656/m019.png" alt="原书行内记号" width="330" height="82" style="width:4.125em;height:auto;vertical-align:-0.280em">，其中 <img class="inline-scan" src="../notation/p0656/m020.png" alt="原书行内记号" width="49" height="63" style="width:0.613em;height:auto;vertical-align:-0.293em"> 与 <img class="inline-scan" src="../notation/p0656/m021.png" alt="原书行内记号" width="41" height="62" style="width:0.513em;height:auto;vertical-align:-0.280em"> 互质。

[![原书图文，第 631 页](../../scans/p0656/b006.png)](../../scans/p0656/b006.png)

整数，然后通过举例说明 <img class="inline-scan" src="../notation/p0656/expr-3fbe9c5e77dcfe.png" alt="原书行内公式" width="197" height="80" style="width:2.463em;height:auto;vertical-align:-0.293em"> 可以具有任何值 <img class="inline-scan" src="../notation/p0656/m022.png" alt="原书行内记号" width="138" height="75" style="width:1.725em;height:auto;vertical-align:-0.218em"> 作为其基本周期，其中 <img class="inline-scan" src="../notation/p0656/m023.png" alt="原书行内记号" width="438" height="80" style="width:5.475em;height:auto;vertical-align:-0.305em"> 和 <img class="inline-scan" src="../notation/p0656/m024.png" alt="原书行内记号" width="39" height="40" style="width:0.488em;height:auto;vertical-align:-0.030em"> 是任意自然数。第 8.5 节，第 598 页 <img class="inline-scan" src="../../scans/p0656/i018.png" alt="原书行内记号" width="54" height="55" style="width:0.675em;height:auto;vertical-align:-0.013em"> 求函数 <img class="inline-scan" src="../../scans/p0656/i019.png" alt="原书行内记号" width="339" height="79" style="width:4.238em;height:auto;vertical-align:-0.288em"> 在区间上的傅里叶级数。

[![原书图文，第 631 页](../../scans/p0656/b007.png)](../../scans/p0656/b007.png)

<img class="inline-scan" src="../notation/p0656/expr-7de5066fa35d24.png" alt="原书行内公式" width="341" height="65" style="width:4.263em;height:auto;vertical-align:-0.118em"> 作为纯正弦级数和作为纯余弦级数。

<img class="inline-scan" src="../../scans/p0656/i020.png" alt="原书行内记号" width="56" height="55" style="width:0.700em;height:auto;vertical-align:-0.025em"> 说明如何将定义在任意有界区间上的函数表示为傅里叶级数。

<img class="inline-scan" src="../../scans/p0656/i021.png" alt="原书行内记号" width="55" height="55" style="width:0.688em;height:auto;vertical-align:0.000em"> 从关系式……获得余弦的无穷乘积。

[![原书图文，第 631 页](../../scans/p0656/b008.png)](../../scans/p0656/b008.png)

<img class="inline-scan" src="../../scans/p0656/i022.png" alt="原书行内记号" width="57" height="55" style="width:0.713em;height:auto;vertical-align:0.000em"> 利用正弦和余弦的无穷乘积，求

[![原书图文，第 631 页](../../scans/p0656/b009.png)](../../scans/p0656/b009.png)

5. 用部分分式表示双曲余切。

<a id="page-657"></a>

## 第 632 页

[原始扫描页](../../scans/p0657.png)

<img class="inline-scan" src="../../scans/p0657/i001.png" alt="原书行内记号" width="57" height="55" style="width:0.713em;height:auto;vertical-align:-0.013em"> 确定傅里叶级数系数的特殊性质

[![原书图文，第 632 页](../../scans/p0657/b001.png)](../../scans/p0657/b001.png)

偶函数与奇函数的展开式 <a class="formula-context" data-focus="0.55232,0.00000,0.79629,0.37594" href="../../scans/p0657/b001.png" aria-label="在原书图中定位此式">见原式</a> 第 8.6 节，第 604 页 <img class="inline-scan" src="../../scans/p0657/i002.png" alt="原书行内记号" width="54" height="55" style="width:0.675em;height:auto;vertical-align:-0.038em"> 研究傅里叶展开的收敛性

[![原书图文，第 632 页](../../scans/p0657/b002.png)](../../scans/p0657/b002.png)

函数 <a class="formula-context" data-focus="0.21485,0.38520,0.40964,0.53758" href="../../scans/p0657/b002.png" aria-label="在原书图中定位此式">见原式</a> 的。

第 8.7 节，第 608 页

1. 证明分段光滑函数 <img class="inline-scan" src="../notation/p0657/expr-848ea7002d204e.png" alt="原书行内公式" width="57" height="83" style="width:0.713em;height:auto;vertical-align:-0.304em"> 的帕塞瓦尔等式，其中 <a class="formula-context" data-focus="0.97186,0.85187,0.98326,1.00000" href="../../scans/p0657/b002.png" aria-label="在原书图中定位此式">见原式</a> 可具有若干个间断点。

附录 <img class="inline-scan" src="../notation/p0657/m001.png" alt="原书行内记号" width="140" height="70" style="width:1.750em;height:auto;vertical-align:-0.180em"> 第 <img class="inline-scan" src="../notation/p0657/m002.png" alt="原书行内记号" width="114" height="58" style="width:1.425em;height:auto;vertical-align:-0.030em"> 页 1. 证明

[![原书图文，第 632 页](../../scans/p0657/b003.png)](../../scans/p0657/b003.png)

<img class="inline-scan" src="../notation/p0657/m003.png" alt="原书行内记号" width="61" height="59" style="width:0.763em;height:auto;vertical-align:-0.043em"> 证明对于 <img class="inline-scan" src="../notation/p0657/m004.png" alt="原书行内记号" width="182" height="67" style="width:2.275em;height:auto;vertical-align:-0.143em">，<img class="inline-scan" src="../../scans/p0657/i003.png" alt="原书行内记号" width="57" height="57" style="width:0.713em;height:auto;vertical-align:-0.025em"> 成立。利用余切函数的部分分式表达式，将 <img class="inline-scan" src="../../scans/p0657/i004.png" alt="原书行内记号" width="305" height="49" style="width:3.813em;height:auto;vertical-align:-0.025em"> 展开为 <img class="inline-scan" src="../../scans/p0657/i005.png" alt="原书行内记号" width="56" height="40" style="width:0.700em;height:auto;vertical-align:-0.025em"> 的幂级数。通过与 [第 625 页](chapter-08.md#page-650)， 中给出的级数进行比较，表明

[![原书图文，第 632 页](../../scans/p0657/b004.png)](../../scans/p0657/b004.png)

4. 证明 5. 证明 <img class="inline-scan" src="../../scans/p0657/i006.png" alt="原书行内记号" width="56" height="55" style="width:0.700em;height:auto;vertical-align:-0.025em"> 利用正弦和余弦的无穷乘积，证明

[![原书图文，第 632 页](../../scans/p0657/b005.png)](../../scans/p0657/b005.png)

7. 证明
