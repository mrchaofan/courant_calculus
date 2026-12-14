# 第 9 章　最简单振动的微分方程

<a id="page-658"></a>

## 第 633 页

[原始扫描页](../../scans/p0658.png)

前面我们已多次遇到*微分方程*，即要求从中确定某个未知函数的方程。方程中除了这个函数本身，还含有它的导数。

这类问题中最简单的是求已知函数 <img class="inline-scan" src="../../scans/openings/658-function.png" alt="f(x):" width="184" height="88" style="width:2.181em;height:auto;vertical-align:-0.274em"> 的不定积分，即求一个函数 <img class="inline-scan" src="../../scans/openings/658-primitive.png" alt="y = F(x)" width="316" height="82" style="width:3.745em;height:auto;vertical-align:-0.226em">，使它满足微分方程 <img class="inline-scan" src="../../scans/openings/658-equation.png" alt="y′ − f(x) = 0." width="513" height="89" style="width:6.080em;height:auto;vertical-align:-0.262em">此外，在第三章第 223 页，我们已经说明，形如 <img class="inline-scan" src="../../scans/openings/658-growth.png" alt="y′ = αy" width="281" height="82" style="width:3.330em;height:auto;vertical-align:-0.191em"> 的方程有指数函数解 <img class="inline-scan" src="../../scans/openings/658-solution.png" alt="y = ceᵅˣ," width="322" height="73" style="width:3.816em;height:auto;vertical-align:-0.216em">；我们还用微分方程刻画过三角函数（第 312 页）。如第四章所示（例如第 405 页），微分方程常常随力学问题而出现。实际上，纯数学的许多分支和应用数学的大部分领域都离不开微分方程。本章将考察若干最简单的振动所满足的微分方程，而暂不深入一般理论。这些方程不仅有理论价值，在应用数学中也极为重要。

以下的一般概念和定义值得记住。微分方程的一个*解*，是指把它代入方程后，方程便“恒等”成立的函数；也就是说，对于所考虑的自变量的一切取值，等式都成立。解有时也称为微分方程的*积分*，理由有二：首先，求解微分方程大体上是通常积分问题的推广；其次，在很多情况下，解确实是通过积分求得的。

<a id="page-659"></a>

## 第 634 页

[原始扫描页](../../scans/p0659.png)

### 9.1 力学和物理学中的振动问题 {#chapter-09-s1}

. <img class="inline-scan" src="../notation/p0659/m001.png" alt="原书行内记号" width="61" height="44" style="width:0.718em;height:auto;vertical-align:-0.040em">最简单的机械振动已在第 <img class="inline-scan" src="../../scans/p0659/i002.png" alt="原书行内记号" width="346" height="86" style="width:4.111em;height:auto;vertical-align:-0.273em"> 章中讨论过。我们考虑一个质量为 <img class="inline-scan" src="../../scans/p0659/i003.png" alt="原书行内记号" width="64" height="42" style="width:0.760em;height:auto;vertical-align:-0.036em"> 的质点，它可以在 <i>x</i> 轴上自由运动，并受到一个恢复力将其带回初始位置 <img class="inline-scan" src="../../scans/p0659/i005.png" alt="原书行内记号" width="208" height="61" style="width:2.471em;height:auto;vertical-align:0.000em">。我们曾假定该恢复力的大小与位移 <img class="inline-scan" src="../notation/p0659/m002.png" alt="原书行内记号" width="43" height="41" style="width:0.511em;height:auto;vertical-align:-0.005em"> 成正比，实际上将其设为 <img class="inline-scan" src="../notation/p0659/m003.png" alt="原书行内记号" width="179" height="75" style="width:2.127em;height:auto;vertical-align:-0.171em">，其中 <img class="inline-scan" src="../notation/p0659/m004.png" alt="原书行内记号" width="48" height="63" style="width:0.570em;height:auto;vertical-align:-0.040em"> 为正数，负号表明该力总是指向原点。我们现在假设还存在一个摩擦阻力，该阻力与粒子的速度 <img class="inline-scan" src="../notation/p0659/m005.png" alt="原书行内记号" width="346" height="86" style="width:4.111em;height:auto;vertical-align:-0.231em"> 成正比，且方向与速度相反。该力随后由如下形式的表达式给出：<img class="inline-scan" src="../../scans/p0659/i013.png" alt="原书行内记号" width="164" height="69" style="width:1.949em;height:auto;vertical-align:-0.166em">，其中 <img class="inline-scan" src="../../scans/p0659/i014.png" alt="原书行内记号" width="50" height="42" style="width:0.594em;height:auto;vertical-align:-0.048em"> 为正摩擦常数。最后，我们假设该粒子还受到一个随时间 <img class="inline-scan" src="../../scans/p0659/i015.png" alt="原书行内记号" width="436" height="86" style="width:5.180em;height:auto;vertical-align:-0.273em"> 变化的外力作用，其中 <img class="inline-scan" src="../../scans/p0659/i016.png" alt="原书行内记号" width="43" height="51" style="width:0.511em;height:auto;vertical-align:-0.012em"> 表示时间。因此，根据牛顿基本定律，质量 <img class="inline-scan" src="../../scans/p0659/i017.png" alt="原书行内记号" width="62" height="42" style="width:0.737em;height:auto;vertical-align:0.000em"> 与加速度 <img class="inline-scan" src="../../scans/p0659/i018.png" alt="原书行内记号" width="42" height="53" style="width:0.499em;height:auto;vertical-align:0.012em"> 的乘积必须等于总力，即弹性力、摩擦力与外力之和。这由方程表示

[![原书图文，第 634 页](../../scans/p0659/b001.png)](../../scans/p0659/b001.png)

该方程支配着粒子的运动。如果我们回顾微分方程的先前实例，例如积分

[![原书图文，第 634 页](../../scans/p0659/b002.png)](../../scans/p0659/b002.png)

对于 <img class="inline-scan" src="../notation/p0659/expr-e0571f248e4b5e.png" alt="原书行内公式" width="625" height="91" style="width:7.426em;height:auto;vertical-align:-0.266em"> 的问题，若通过 <img class="inline-scan" src="../notation/p0659/expr-e5e8f2aaddabe0.png" alt="原书行内公式" width="658" height="91" style="width:7.818em;height:auto;vertical-align:-0.254em"> 求解，或通过 [第 405 页](chapter-04.md#page-430)， 中的 <img class="inline-scan" src="../notation/p0659/expr-6d94b5cd155d92.png" alt="原书行内公式" width="486" height="72" style="width:5.774em;height:auto;vertical-align:-0.112em"> 求解特定微分方程，我们观察到这些问题拥有无穷多个互不相同的解。此处同样可以发现存在无穷多个解，这一事实表述如下。可以求得这个微分方程的通解（或完全积分）x(t)。它既依赖于自变量 t，也依赖于两个任意参数 c₁ 和 c₂，称为积分常数。给这些常数赋予特殊值，我们得到一个特解，而每一个解都可以通过给这些常数赋予特殊值来求得。

这一事实相当容易理解 <img class="inline-scan" src="../notation/p0659/m008.png" alt="原书行内记号" width="103" height="73" style="width:1.224em;height:auto;vertical-align:-0.171em"> 另见 [第 404 页](chapter-04.md#page-429)我们不能指望微分方程单独就能完全确定运动。相反，在某一给定时刻，譬如时刻 <img class="inline-scan" src="../../scans/p0659/i025.png" alt="原书行内记号" width="194" height="67" style="width:2.305em;height:auto;vertical-align:-0.143em">，我们应当能够任意选择初始位置 <img class="inline-scan" src="../../scans/p0659/i026.png" alt="原书行内记号" width="306" height="74" style="width:3.636em;height:auto;vertical-align:-0.178em"> 和初始速度 <img class="inline-scan" src="../../scans/p0659/i027.png" alt="原书行内记号" width="308" height="76" style="width:3.659em;height:auto;vertical-align:-0.214em">（简言之，即任意选择初始状态）；换句话说，在时刻 <img class="inline-scan" src="../../scans/p0659/i028.png" alt="原书行内记号" width="177" height="58" style="width:2.103em;height:auto;vertical-align:-0.012em">，我们应当能够从任意初始位置以任意速度启动该粒子。完成此事后，我们可以期待其余的

<a id="page-660"></a>

## 第 635 页

[原始扫描页](../../scans/p0660.png)

运动将被完全确定。一般解中的两个任意常数 <img class="inline-scan" src="../notation/p0660/m001.png" alt="原书行内记号" width="59" height="57" style="width:0.687em;height:auto;vertical-align:-0.213em"> 和 <img class="inline-scan" src="../notation/p0660/m002.png" alt="原书行内记号" width="60" height="58" style="width:0.699em;height:auto;vertical-align:-0.213em"> 恰好足以使我们能够选出满足这些初始条件的特解。在下一节我们将看到，这只能以一种方式进行。

若不存在外力，即若 <img class="inline-scan" src="../../scans/p0660/i002.png" alt="原书行内记号" width="327" height="84" style="width:3.810em;height:auto;vertical-align:-0.245em">，则称该运动为自由运动。此时微分方程称为齐次方程。若 <img class="inline-scan" src="../notation/p0660/m003.png" alt="原书行内记号" width="207" height="87" style="width:2.412em;height:auto;vertical-align:-0.308em"> 对所有 <img class="inline-scan" src="../../scans/p0660/i004.png" alt="原书行内记号" width="44" height="64" style="width:0.513em;height:auto;vertical-align:-0.163em"> 的值均不为零，则称该运动为受迫运动，且微分方程为非齐次方程。术语 <img class="inline-scan" src="../../scans/p0660/i005.png" alt="原书行内记号" width="141" height="84" style="width:1.643em;height:auto;vertical-align:-0.268em"> 有时也称为扰动项。

[![原书图文，第 635 页](../../scans/p0660/b001.png)](../../scans/p0660/b001.png)

<img class="inline-scan" src="../notation/p0660/m004.png" alt="原书行内记号" width="63" height="63" style="width:0.741em;height:auto;vertical-align:-0.027em"> 电振荡 上述类型的简单机械系统只能近似地实现。一个例子是

[![原书图文，第 635 页](../../scans/p0660/b002.png)](../../scans/p0660/b002.png)

摆，前提是振荡幅度很小。磁针的振荡、电话或麦克风振膜中心的振荡以及其他机械振动，都可以用上述类型的系统在一定精度内表示。但还有另一类现象，能非常精确地对应于我们的微分方程 <img class="inline-scan" src="../notation/p0660/m005.png" alt="原书行内记号" width="114" height="81" style="width:1.328em;height:auto;vertical-align:-0.214em">。这就是振荡电路。

图 9.1　振荡电路。

考察图 9.1 所示的电路，其电感为 <img class="inline-scan" src="../notation/p0660/expr-edc3f49ffb8271.png" alt="原书行内公式" width="73" height="61" style="width:0.850em;height:auto;vertical-align:-0.179em">，电阻为 <img class="inline-scan" src="../notation/p0660/expr-c9977dc90c01ae.png" alt="原书行内公式" width="63" height="58" style="width:0.734em;height:auto;vertical-align:-0.155em">，电容为 <img class="inline-scan" src="../notation/p0660/m006.png" alt="原书行内记号" width="314" height="86" style="width:3.658em;height:auto;vertical-align:-0.238em">。再假设电路受到一个外加电动势 <img class="inline-scan" src="../../scans/p0660/i007.png" alt="原书行内记号" width="130" height="85" style="width:1.515em;height:auto;vertical-align:-0.233em"> 的作用，它是时间 <img class="inline-scan" src="../../scans/p0660/i008.png" alt="原书行内记号" width="44" height="62" style="width:0.513em;height:auto;vertical-align:-0.151em"> 的已知函数，例如发电机提供的电压或电波所引起的电压。为了描述电路中的过程，我们用 <img class="inline-scan" src="../notation/p0660/m007.png" alt="原书行内记号" width="61" height="61" style="width:0.711em;height:auto;vertical-align:-0.016em"> 表示电容器两端的电压，用 <img class="inline-scan" src="../../scans/p0660/i010.png" alt="原书行内记号" width="77" height="76" style="width:0.897em;height:auto;vertical-align:-0.198em"> 表示电容器的电荷。它们之间的关系为

[![原书图文，第 635 页](../../scans/p0660/b003.png)](../../scans/p0660/b003.png)

由方程 <img class="inline-scan" src="../notation/p0660/m008.png" alt="原书行内记号" width="573" height="86" style="width:6.676em;height:auto;vertical-align:-0.238em"> 可知，电流 <img class="inline-scan" src="../notation/p0660/m009.png" alt="原书行内记号" width="52" height="72" style="width:0.606em;height:auto;vertical-align:-0.145em"> 与电压 <img class="inline-scan" src="../../scans/p0660/i011.png" alt="原书行内记号" width="59" height="59" style="width:0.687em;height:auto;vertical-align:-0.012em"> 同为时间的函数，其定义为电荷随时间的变化率，即电容器上电荷随时间的变化率。

[![原书图文，第 635 页](../../scans/p0660/b004.png)](../../scans/p0660/b004.png)

减小：<img class="inline-scan" src="../notation/p0660/expr-f5e33d5c86a703.png" alt="原书行内公式" width="1070" height="91" style="width:12.466em;height:auto;vertical-align:-0.215em"> 欧姆定律指出，电流与电阻的乘积等于电动势（电压）；即，它等于电容器电压 <img class="inline-scan" src="../../scans/p0660/i012.png" alt="原书行内记号" width="59" height="59" style="width:0.687em;height:auto;vertical-align:0.012em"> 减去自感产生的反电动势，再加上外部

[![原书图文，第 635 页](../../scans/p0660/b005.png)](../../scans/p0660/b005.png)

电动势 <img class="inline-scan" src="../notation/p0660/expr-d6efff06f44987.png" alt="原书行内公式" width="150" height="86" style="width:1.748em;height:auto;vertical-align:-0.248em">因此，我们得到方程 <a class="formula-context" data-focus="0.76934,0.00852,0.98281,0.52096" href="../../scans/p0660/b005.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0660/expr-1e6bdf0a001c69.png" alt="原书行内公式" width="131" height="87" style="width:1.526em;height:auto;vertical-align:-0.214em"> 或 <img class="inline-scan" src="../notation/p0660/expr-13d71962e1d92c.png" alt="原书行内公式" width="1161" height="93" style="width:13.526em;height:auto;vertical-align:-0.214em">，即 <a class="formula-context" data-focus="0.72684,0.51599,0.97352,1.00000" href="../../scans/p0660/b005.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../../scans/p0660/i013.png" alt="原书行内记号" width="269" height="85" style="width:3.134em;height:auto;vertical-align:-0.221em">，该方程由电路中的电压满足。因此我们看到

<a id="page-661"></a>

## 第 636 页

[原始扫描页](../../scans/p0661.png)

我们得到了一个类型恰好为 <img class="inline-scan" src="../../scans/p0661/i001.png" alt="原书行内记号" width="115" height="80" style="width:1.340em;height:auto;vertical-align:-0.210em"> 的微分方程。在这里，质量被电感所代替，摩擦力被电阻所代替，弹性常数被电容的倒数所代替，而外部电动势（除一个常数因子外）对应于外部力。如果电动势为零，则该微分方程是齐次的。

若将微分方程两边同时乘以 <img class="inline-scan" src="../notation/p0661/m001.png" alt="原书行内记号" width="187" height="86" style="width:2.179em;height:auto;vertical-align:-0.225em"> 并对时间求导，则对于电流 <img class="inline-scan" src="../notation/p0661/m002.png" alt="原书行内记号" width="43" height="63" style="width:0.501em;height:auto;vertical-align:-0.027em"> 可得相应的方程

[![原书图文，第 636 页](../../scans/p0661/b001.png)](../../scans/p0661/b001.png)

这与右侧电压的方程仅相差一个因子，而对于自由振荡 <img class="inline-scan" src="../../scans/p0661/i007.png" alt="原书行内记号" width="268" height="84" style="width:3.122em;height:auto;vertical-align:-0.221em"> 则具有完全相同的形式。

### 9.2 齐次方程的解与自由振动 {#chapter-09-s2}

[![原书图文，第 636 页](../../scans/p0661/b002.png)](../../scans/p0661/b002.png)

<img class="inline-scan" src="../notation/p0661/m003.png" alt="原书行内记号" width="64" height="44" style="width:0.753em;height:auto;vertical-align:-0.063em"> 形式解 我们可以很容易地获得齐次方程 <img class="inline-scan" src="../../scans/p0661/i009.png" alt="原书行内记号" width="93" height="81" style="width:1.083em;height:auto;vertical-align:-0.210em"> 的一个解。

[![原书图文，第 636 页](../../scans/p0661/b003.png)](../../scans/p0661/b003.png)

<img class="inline-scan" src="../notation/p0661/expr-a5268383f21e31.png" alt="原书行内公式" width="684" height="73" style="width:7.969em;height:auto;vertical-align:-0.145em"> 写成指数形式，通过确定常数 <img class="inline-scan" src="../notation/p0661/m004.png" alt="原书行内记号" width="42" height="66" style="width:0.489em;height:auto;vertical-align:-0.016em">，使得表达式 <img class="inline-scan" src="../notation/p0661/m005.png" alt="原书行内记号" width="265" height="69" style="width:3.087em;height:auto;vertical-align:-0.040em"> 成为解。若将此试探解及其导数 <img class="inline-scan" src="../notation/p0661/m006.png" alt="原书行内记号" width="675" height="81" style="width:7.864em;height:auto;vertical-align:-0.202em"> 代入微分方程，并消去公因子 <img class="inline-scan" src="../notation/p0661/m007.png" alt="原书行内记号" width="113" height="81" style="width:1.317em;height:auto;vertical-align:-0.190em">，则得到二次方程。

[![原书图文，第 636 页](../../scans/p0661/b004.png)](../../scans/p0661/b004.png)

对于 <img class="inline-scan" src="../notation/p0661/m008.png" alt="原书行内记号" width="58" height="67" style="width:0.676em;height:auto;vertical-align:-0.063em">，该方程的根为

[![原书图文，第 636 页](../../scans/p0661/b005.png)](../../scans/p0661/b005.png)

上述两个表达式 <img class="inline-scan" src="../notation/p0661/m009.png" alt="原书行内记号" width="286" height="68" style="width:3.332em;height:auto;vertical-align:-0.050em"> 和 <img class="inline-scan" src="../notation/p0661/m010.png" alt="原书行内记号" width="289" height="68" style="width:3.367em;height:auto;vertical-align:-0.050em"> 中，每一个至少在形式上都是该微分方程的一个特解，这可以通过反向进行计算来验证。现在会出现三种不同的情况：

[![原书图文，第 636 页](../../scans/p0661/b006.png)](../../scans/p0661/b006.png)

<img class="inline-scan" src="../notation/p0661/expr-150a11584d319f.png" alt="原书行内公式" width="635" height="73" style="width:8.374em;height:auto;vertical-align:-0.137em"> 此时，<img class="inline-scan" src="../notation/p0661/expr-84248ad4191049.png" alt="原书行内公式" width="67" height="83" style="width:0.884em;height:auto;vertical-align:-0.230em"> 和 <img class="inline-scan" src="../notation/p0661/expr-437c1e21fc5608.png" alt="原书行内公式" width="70" height="82" style="width:0.923em;height:auto;vertical-align:-0.216em"> 两个根是实数、负数且互不相等，我们得到微分方程的两个解，

[![原书图文，第 636 页](../../scans/p0661/b007.png)](../../scans/p0661/b007.png)

<img class="inline-scan" src="../notation/p0661/expr-432741f948b569.png" alt="原书行内公式" width="309" height="86" style="width:5.297em;height:auto;vertical-align:-0.316em"> 与 <img class="inline-scan" src="../notation/p0661/expr-b5f998df4c1b24.png" alt="原书行内公式" width="236" height="70" style="width:4.046em;height:auto;vertical-align:-0.076em"> 借助这两个解，我们可以立即构造一个包含两个任意常数的解。因为求导之后我们看到

[![原书图文，第 636 页](../../scans/p0661/b008.png)](../../scans/p0661/b008.png)

<a id="page-662"></a>

## 第 637 页

[原始扫描页](../../scans/p0662.png)

也是该微分方程的解。在第 <img class="inline-scan" src="../../scans/p0662/i001.png" alt="原书行内记号" width="99" height="61" style="width:1.153em;height:auto;vertical-align:-0.012em"> 节中，我们将证明，该表达式实际上确实是该方程的最一般解；也就是说，我们可以通过为 <img class="inline-scan" src="../notation/p0662/m001.png" alt="原书行内记号" width="63" height="59" style="width:0.734em;height:auto;vertical-align:-0.202em"> 和 <img class="inline-scan" src="../notation/p0662/m002.png" alt="原书行内记号" width="82" height="59" style="width:0.955em;height:auto;vertical-align:-0.202em"> 代入适当的数值来获得该方程的每一个解。

[![原书图文，第 637 页](../../scans/p0662/b001.png)](../../scans/p0662/b001.png)

<img class="inline-scan" src="../notation/p0662/expr-c947ae22683911.png" alt="原书行内公式" width="624" height="66" style="width:9.600em;height:auto;vertical-align:-0.097em"> 二次方程有重根。因此，起初我们仅有（除一个常数因子外）这一个

[![原书图文，第 637 页](../../scans/p0662/b002.png)](../../scans/p0662/b002.png)

解 <img class="inline-scan" src="../notation/p0662/expr-c799b4ecad3aea.png" alt="原书行内公式" width="623" height="83" style="width:7.258em;height:auto;vertical-align:-0.225em"> 但我们可以轻易验证，在此情形下该函数也是微分方程 <img class="inline-scan" src="../notation/p0662/m003.png" alt="原书行内记号" width="356" height="85" style="width:4.148em;height:auto;vertical-align:-0.272em"> 的解。因为我们可以发现

[![原书图文，第 637 页](../../scans/p0662/b003.png)](../../scans/p0662/b003.png)

通过代入，我们看到微分方程

[![原书图文，第 637 页](../../scans/p0662/b004.png)](../../scans/p0662/b004.png)

满足。那么表达式

[![原书图文，第 637 页](../../scans/p0662/b005.png)](../../scans/p0662/b005.png)

再次给出了微分方程的一个解，其中包含两个任意积分常数 <img class="inline-scan" src="../notation/p0662/m004.png" alt="原书行内记号" width="64" height="60" style="width:0.746em;height:auto;vertical-align:-0.214em"> 和 <img class="inline-scan" src="../notation/p0662/m005.png" alt="原书行内记号" width="81" height="59" style="width:0.944em;height:auto;vertical-align:-0.214em">。

[![原书图文，第 637 页](../../scans/p0662/b006.png)](../../scans/p0662/b006.png)

<img class="inline-scan" src="../notation/p0662/expr-8b54b3212f731f.png" alt="原书行内公式" width="623" height="71" style="width:9.585em;height:auto;vertical-align:-0.159em"> 我们将 <img class="inline-scan" src="../notation/p0662/expr-81504bc7c1c3fa.png" alt="原书行内公式" width="739" height="65" style="width:11.369em;height:auto;vertical-align:-0.036em"> 代入，从而得到微分方程的两个复数形式解，由下式给出：

[![原书图文，第 637 页](../../scans/p0662/b007.png)](../../scans/p0662/b007.png)

表达式 <img class="inline-scan" src="../notation/p0662/expr-c8615389eb97a5.png" alt="原书行内公式" width="713" height="89" style="width:8.307em;height:auto;vertical-align:-0.319em"> 和 <a class="formula-context" data-focus="0.57465,0.00000,0.85381,0.88441" href="../../scans/p0662/b007.png" aria-label="在原书图中定位此式">见原式</a> 公式

[![原书图文，第 637 页](../../scans/p0662/b008.png)](../../scans/p0662/b008.png)

给出了复数解 <img class="inline-scan" src="../notation/p0662/m006.png" alt="原书行内记号" width="66" height="60" style="width:0.769em;height:auto;vertical-align:-0.214em"> 的实部和虚部，一方面为表达式

[![原书图文，第 637 页](../../scans/p0662/b009.png)](../../scans/p0662/b009.png)

另一方面，表示

[![原书图文，第 637 页](../../scans/p0662/b010.png)](../../scans/p0662/b010.png)

从第二种表示形式可以看出，<img class="inline-scan" src="../notation/p0662/m007.png" alt="原书行内记号" width="64" height="59" style="width:0.746em;height:auto;vertical-align:-0.202em"> 和 <img class="inline-scan" src="../notation/p0662/m008.png" alt="原书行内记号" width="64" height="59" style="width:0.746em;height:auto;vertical-align:-0.202em"> 是微分方程的（实）解。直接通过求导和代入来验证这一点是一个简单的练习。

[![原书图文，第 637 页](../../scans/p0662/b011.png)](../../scans/p0662/b011.png)

我们自然地由此导出如下结论：<img class="inline-scan" src="../notation/p0662/expr-af599a03dbbc7e.png" alt="原书行内公式" width="490" height="75" style="width:6.759em;height:auto;vertical-align:-0.294em"> 若 <img class="inline-scan" src="../notation/p0662/expr-c573115ad86499.png" alt="原书行内公式" width="241" height="71" style="width:3.324em;height:auto;vertical-align:-0.156em"> 则表达式 <a class="formula-context" data-focus="0.24685,0.40144,0.49819,0.68300" href="../../scans/p0662/b011.png" aria-label="在原书图中定位此式">见原式</a> 亦表示一个解。如果现在令 <img class="inline-scan" src="../notation/p0662/expr-53bf3bc07ed24a.png" alt="原书行内公式" width="58" height="68" style="width:0.800em;height:auto;vertical-align:-0.171em"> 趋于 <img class="inline-scan" src="../notation/p0662/expr-edd427a7d328e9.png" alt="原书行内公式" width="59" height="67" style="width:0.814em;height:auto;vertical-align:-0.144em">，并将 <img class="inline-scan" src="../notation/p0662/expr-08855865b111fd.png" alt="原书行内公式" width="35" height="57" style="width:0.483em;height:auto;vertical-align:0.008em"> 代入 <img class="inline-scan" src="../notation/p0662/expr-52a13d99bc34d0.png" alt="原书行内公式" width="176" height="70" style="width:2.428em;height:auto;vertical-align:-0.171em"> 的位置，则我们的表达式变为 <img class="inline-scan" src="../notation/p0662/expr-39e72de6801541.png" alt="原书行内公式" width="471" height="78" style="width:6.497em;height:auto;vertical-align:-0.185em">。

<a id="page-663"></a>

## 第 638 页

[原始扫描页](../../scans/p0663.png)

从这两个特解，我们同样可以构成一个通解。

[![原书图文，第 638 页](../../scans/p0663/b002.png)](../../scans/p0663/b002.png)

带有两个任意常数 <img class="inline-scan" src="../notation/p0663/m001.png" alt="原书行内记号" width="63" height="59" style="width:0.771em;height:auto;vertical-align:-0.238em"> 和 <img class="inline-scan" src="../notation/p0663/m002.png" alt="原书行内记号" width="82" height="59" style="width:1.004em;height:auto;vertical-align:-0.225em">。这也可以写成如下形式：

[![原书图文，第 638 页](../../scans/p0663/b003.png)](../../scans/p0663/b003.png)

其中，我们令 <img class="inline-scan" src="../notation/p0663/m003.png" alt="原书行内记号" width="979" height="82" style="width:11.988em;height:auto;vertical-align:-0.224em"> 和 <img class="inline-scan" src="../notation/p0663/m004.png" alt="原书行内记号" width="135" height="77" style="width:1.653em;height:auto;vertical-align:-0.175em"> 为两个新量。回顾一下，我们此前已经遇到过这个解的特例。

[![原书图文，第 638 页](../../scans/p0663/b004.png)](../../scans/p0663/b004.png)

<img class="inline-scan" src="../../scans/p0663/i002.png" alt="原书行内记号" width="60" height="61" style="width:0.727em;height:auto;vertical-align:-0.024em"> 解的诠释

[![原书图文，第 638 页](../../scans/p0663/b005.png)](../../scans/p0663/b005.png)

在两种情况 <img class="inline-scan" src="../notation/p0663/m005.png" alt="原书行内记号" width="400" height="100" style="width:4.898em;height:auto;vertical-align:-0.127em"> 和 <img class="inline-scan" src="../notation/p0663/m006.png" alt="原书行内记号" width="378" height="100" style="width:4.629em;height:auto;vertical-align:-0.127em"> 下，解由指数曲线给出，或由函数 <img class="inline-scan" src="../../scans/p0663/i003.png" alt="原书行内记号" width="270" height="81" style="width:3.306em;height:auto;vertical-align:-0.159em"> 的图像给出，该函数在 <img class="inline-scan" src="../../scans/p0663/i004.png" alt="原书行内记号" width="24" height="51" style="width:0.294em;height:auto;vertical-align:-0.012em"> 取大值时类似于指数曲线，或由此类曲线的叠加给出。在这些情况下，该过程是非周期的；也就是说，随着时间增加，"距离" <img class="inline-scan" src="../../scans/p0663/i005.png" alt="原书行内记号" width="41" height="39" style="width:0.502em;height:auto;vertical-align:0.024em"> 渐近地趋近于值 <img class="inline-scan" src="../notation/p0663/m007.png" alt="原书行内记号" width="43" height="62" style="width:0.527em;height:auto;vertical-align:-0.028em">，而不会围绕值 <img class="inline-scan" src="../../scans/p0663/i007.png" alt="原书行内记号" width="224" height="61" style="width:2.743em;height:auto;vertical-align:-0.012em"> 振荡。因此，运动不是振荡的。摩擦或阻尼的作用如此之大，以至于弹性力无法引起振荡运动。

对于 <img class="inline-scan" src="../../scans/p0663/i008.png" alt="原书行内记号" width="392" height="101" style="width:4.800em;height:auto;vertical-align:-0.159em"> 而言，情况则截然不同，因为阻尼如此微小，以至于

[![原书图文，第 638 页](../../scans/p0663/b006.png)](../../scans/p0663/b006.png)

复根 <img class="inline-scan" src="../notation/p0663/expr-e57dbc085dcc1a.png" alt="原书行内公式" width="194" height="85" style="width:2.376em;height:auto;vertical-align:-0.262em"> 出现。此处表达式 <img class="inline-scan" src="../notation/p0663/expr-8e01370912956d.png" alt="原书行内公式" width="879" height="83" style="width:10.763em;height:auto;vertical-align:-0.262em"> 给出了阻尼简谐振动。这些是振荡，其

[![原书图文，第 638 页](../../scans/p0663/b007.png)](../../scans/p0663/b007.png)

图 9.2　阻尼简谐振动。

这些振动遵循正弦规律，角频率为 <img class="inline-scan" src="../notation/p0663/m008.png" alt="原书行内记号" width="716" height="109" style="width:8.767em;height:auto;vertical-align:-0.249em">，但振幅不再恒定，而由 <img class="inline-scan" src="../notation/p0663/m009.png" alt="原书行内记号" width="292" height="68" style="width:3.576em;height:auto;vertical-align:-0.090em"> 给出。振幅按指数规律衰减；<img class="inline-scan" src="../notation/p0663/m010.png" alt="原书行内记号" width="164" height="85" style="width:2.008em;height:auto;vertical-align:-0.238em"> 越大，衰减越快。物理文献常把这一阻尼因子称为阻尼振动的衰减常数，意指振幅的对数以速率 <img class="inline-scan" src="../notation/p0663/m011.png" alt="原书行内记号" width="183" height="85" style="width:2.241em;height:auto;vertical-align:-0.238em"> 减小。图 <img class="inline-scan" src="../../scans/p0663/i009.png" alt="原书行内记号" width="121" height="60" style="width:1.482em;height:auto;vertical-align:-0.012em"> 画出了这种阻尼振动。与前面一样，我们称

[![原书图文，第 638 页](../../scans/p0663/b008.png)](../../scans/p0663/b008.png)

数量 <img class="inline-scan" src="../notation/p0663/m012.png" alt="原书行内记号" width="327" height="85" style="width:4.004em;height:auto;vertical-align:-0.238em"> 为振荡的周期，数量 <img class="inline-scan" src="../notation/p0663/m013.png" alt="原书行内记号" width="75" height="64" style="width:0.918em;height:auto;vertical-align:-0.005em"> 为相位位移。对于特殊情形 <img class="inline-scan" src="../../scans/p0663/i014.png" alt="原书行内记号" width="200" height="61" style="width:2.449em;height:auto;vertical-align:0.000em">，我们再次得到简单

[![原书图文，第 638 页](../../scans/p0663/b009.png)](../../scans/p0663/b009.png)

频率为 <img class="inline-scan" src="../notation/p0663/m014.png" alt="原书行内记号" width="414" height="108" style="width:5.069em;height:auto;vertical-align:-0.224em"> 的简谐振荡，即无阻尼振荡系统的固有频率。

<a id="page-664"></a>

## 第 639 页

[原始扫描页](../../scans/p0664.png)

<img class="inline-scan" src="../../scans/p0664/i001.png" alt="原书行内记号" width="56" height="41" style="width:0.659em;height:auto;vertical-align:-0.012em"> 给定初始条件的满足。

解的唯一性。我们仍需证明，带有两个常数 <img class="inline-scan" src="../notation/p0664/m001.png" alt="原书行内记号" width="62" height="61" style="width:0.729em;height:auto;vertical-align:-0.240em"> 和 <img class="inline-scan" src="../../scans/p0664/i003.png" alt="原书行内记号" width="61" height="56" style="width:0.718em;height:auto;vertical-align:-0.188em"> 的解能够适应任何预先给定的初值，并且它代表了方程的所有可能解。假设我们需要找到一个解，该解在时间 <img class="inline-scan" src="../../scans/p0664/i004.png" alt="原书行内记号" width="191" height="60" style="width:2.247em;height:auto;vertical-align:0.000em"> 满足初始条件 <img class="inline-scan" src="../notation/p0664/m002.png" alt="原书行内记号" width="729" height="81" style="width:8.576em;height:auto;vertical-align:-0.240em">，其中数字 <img class="inline-scan" src="../notation/p0664/m003.png" alt="原书行内记号" width="71" height="59" style="width:0.835em;height:auto;vertical-align:-0.217em"> 和 <img class="inline-scan" src="../notation/p0664/m004.png" alt="原书行内记号" width="69" height="76" style="width:0.812em;height:auto;vertical-align:-0.228em"> 可以取任意值。因此，在 <img class="inline-scan" src="../../scans/p0664/i008.png" alt="原书行内记号" width="24" height="59" style="width:0.282em;height:auto;vertical-align:-0.012em"> 节的 <img class="inline-scan" src="../../scans/p0664/i009.png" alt="原书行内记号" width="431" height="86" style="width:5.071em;height:auto;vertical-align:-0.294em"> 情形下，我们必须设定

[![原书图文，第 639 页](../../scans/p0664/b001.png)](../../scans/p0664/b001.png)

对于常数 <img class="inline-scan" src="../notation/p0664/m005.png" alt="原书行内记号" width="64" height="59" style="width:0.753em;height:auto;vertical-align:-0.205em"> 和 <img class="inline-scan" src="../notation/p0664/m006.png" alt="原书行内记号" width="63" height="59" style="width:0.741em;height:auto;vertical-align:-0.205em">，我们相应地得到两个线性方程，且这两个方程有唯一解。

[![原书图文，第 639 页](../../scans/p0664/b002.png)](../../scans/p0664/b002.png)

在情形 <img class="inline-scan" src="../../scans/p0664/i011.png" alt="原书行内记号" width="39" height="60" style="width:0.459em;height:auto;vertical-align:-0.012em"> 下，同样的过程给出两个线性方程

[![原书图文，第 639 页](../../scans/p0664/b003.png)](../../scans/p0664/b003.png)

首先，<img class="inline-scan" src="../notation/p0664/m007.png" alt="原书行内记号" width="61" height="58" style="width:0.718em;height:auto;vertical-align:-0.192em"> 和 <img class="inline-scan" src="../notation/p0664/m008.png" alt="原书行内记号" width="62" height="59" style="width:0.729em;height:auto;vertical-align:-0.192em"> 可再次被唯一确定。最后，在情况 <img class="inline-scan" src="../notation/p0664/m009.png" alt="原书行内记号" width="37" height="63" style="width:0.435em;height:auto;vertical-align:-0.051em"> 下，确定常数的方程取如下形式：

[![原书图文，第 639 页](../../scans/p0664/b004.png)](../../scans/p0664/b004.png)

附带解答

[![原书图文，第 639 页](../../scans/p0664/b005.png)](../../scans/p0664/b005.png)

因此，我们已证明一般解可以适应任意给定的初始条件。我们仍需证明不存在其他解。为此，只需证明：对于给定的初始状态，绝不可能存在两个不同的解。

[![原书图文，第 639 页](../../scans/p0664/b006.png)](../../scans/p0664/b006.png)

如果存在两个这样的解 <img class="inline-scan" src="../notation/p0664/m010.png" alt="原书行内记号" width="122" height="79" style="width:1.435em;height:auto;vertical-align:-0.193em"> 和 <img class="inline-scan" src="../notation/p0664/m011.png" alt="原书行内记号" width="117" height="82" style="width:1.376em;height:auto;vertical-align:-0.217em">，且满足 <img class="inline-scan" src="../notation/p0664/m012.png" alt="原书行内记号" width="349" height="82" style="width:4.106em;height:auto;vertical-align:-0.228em"> <img class="inline-scan" src="../notation/p0664/m013.png" alt="原书行内记号" width="332" height="83" style="width:3.906em;height:auto;vertical-align:-0.217em"> 和 <img class="inline-scan" src="../notation/p0664/m014.png" alt="原书行内记号" width="728" height="83" style="width:8.565em;height:auto;vertical-align:-0.205em">，那么它们的差 <img class="inline-scan" src="../notation/p0664/m015.png" alt="原书行内记号" width="416" height="45" style="width:4.894em;height:auto;vertical-align:-0.028em"> 也将是微分方程的解，此时应有 <img class="inline-scan" src="../notation/p0664/m016.png" alt="原书行内记号" width="695" height="82" style="width:8.176em;height:auto;vertical-align:-0.204em">。因此，该解对应于静止的初始状态，即，在时间 <img class="inline-scan" src="../notation/p0664/m017.png" alt="原书行内记号" width="192" height="65" style="width:2.259em;height:auto;vertical-align:-0.039em"> 时，

<a id="page-665"></a>

## 第 640 页

[原始扫描页](../../scans/p0665.png)

粒子处于静止状态且速度为零。我们必须证明它永远无法自行开始运动。为此，我们将微分方程 <img class="inline-scan" src="../notation/p0665/expr-cb1e5ec7c25eae.png" alt="原书行内公式" width="726" height="72" style="width:8.458em;height:auto;vertical-align:-0.121em"> 的两边同时乘以 <img class="inline-scan" src="../notation/p0665/expr-4d1ddd30ff5604.png" alt="原书行内公式" width="98" height="64" style="width:1.142em;height:auto;vertical-align:-0.051em">，并回顾 <img class="inline-scan" src="../notation/p0665/m001.png" alt="原书行内记号" width="551" height="87" style="width:6.419em;height:auto;vertical-align:-0.226em"> 和 <img class="inline-scan" src="../notation/p0665/m002.png" alt="原书行内记号" width="568" height="86" style="width:6.617em;height:auto;vertical-align:-0.238em">。由此我们得到

[![原书图文，第 640 页](../../scans/p0665/b001.png)](../../scans/p0665/b001.png)

若在 <img class="inline-scan" src="../notation/p0665/m003.png" alt="原书行内记号" width="192" height="63" style="width:2.237em;height:auto;vertical-align:-0.039em"> 与 <img class="inline-scan" src="../notation/p0665/m004.png" alt="原书行内记号" width="195" height="53" style="width:2.272em;height:auto;vertical-align:-0.039em"> 之间进行积分，并采用初始条件 <img class="inline-scan" src="../notation/p0665/m005.png" alt="原书行内记号" width="529" height="81" style="width:6.163em;height:auto;vertical-align:-0.238em">，则我们有

[![原书图文，第 640 页](../../scans/p0665/b002.png)](../../scans/p0665/b002.png)

然而，如果在此时，该方程将导致矛盾。

[![原书图文，第 640 页](../../scans/p0665/b003.png)](../../scans/p0665/b003.png)

若在某个时刻 τ > 0，函数 <i>w</i> 的值不等于 0，就会发生矛盾：由于 <i>m</i>、<i>k</i> 和 <i>r</i> 均取正值，方程的左端应为正，而右端却为 零。因此，<i>w</i> = <i>u</i> − <i>v</i> 恒等于零，解的唯一性得证。

### 9.3 非齐次方程与受迫振动 {#chapter-09-s3}

[![原书图文，第 640 页](../../scans/p0665/b004.png)](../../scans/p0665/b004.png)

<img class="inline-scan" src="../notation/p0665/m008.png" alt="原书行内记号" width="62" height="42" style="width:0.729em;height:auto;vertical-align:-0.017em"> 一般性说明。在求解存在外力 <img class="inline-scan" src="../notation/p0665/m009.png" alt="原书行内记号" width="142" height="86" style="width:1.654em;height:auto;vertical-align:-0.284em"> 的问题之前，即求解非齐次方程之前，我们提出以下说明。

如果 w 和 <img class="inline-scan" src="../../scans/p0665/i003.png" alt="原书行内记号" width="33" height="40" style="width:0.384em;height:auto;vertical-align:0.000em"> 是非齐次方程的两个解，那么 <a class="formula-context" data-focus="0.29095,0.00000,0.30571,1.00000" href="../../scans/p0665/b005.png" aria-label="在原书图中定位此式">见原式</a> 满足齐次方程；这一点我们可从……看出。

[![原书图文，第 640 页](../../scans/p0665/b005.png)](../../scans/p0665/b005.png)

立即代入。反之，若 <img class="inline-scan" src="../notation/p0665/m010.png" alt="原书行内记号" width="41" height="43" style="width:0.478em;height:auto;vertical-align:-0.040em"> 是齐次方程的解，而 <img class="inline-scan" src="../../scans/p0665/i007.png" alt="原书行内记号" width="35" height="41" style="width:0.408em;height:auto;vertical-align:-0.012em"> 是非齐次方程的解，

[![原书图文，第 640 页](../../scans/p0665/b006.png)](../../scans/p0665/b006.png)

那么 <img class="inline-scan" src="../notation/p0665/expr-f6bd4d94da9dfb.png" alt="原书行内公式" width="382" height="64" style="width:4.450em;height:auto;vertical-align:-0.110em"> 也是非齐次方程的解。

因此，从非齐次方程的一个 <img class="inline-scan" src="../notation/p0665/m011.png" alt="原书行内记号" width="310" height="65" style="width:3.612em;height:auto;vertical-align:-0.051em"> 中，我们可以通过加上齐次方程的完全积分来获得它的所有解。因此，我们只需要求出非齐次方程的一个解。物理上，这意味着如果我们有一个由外力引起的受迫振荡，并在其上叠加一个任意的自由振荡（由齐次方程的解表示），我们就得到一个满足与原始受迫振荡相同的非齐次方程的现象。如果存在摩擦阻力，那么在振荡运动中，自由运动必须随着时间推移而衰减，这是由于阻尼因子 <img class="inline-scan" src="../../scans/p0665/i013.png" alt="原书行内记号" width="249" height="66" style="width:2.901em;height:auto;vertical-align:-0.023em"> 造成的。因此，对于

[![原书图文，第 640 页](../../scans/p0665/b007.png)](../../scans/p0665/b007.png)

<img class="inline-scan" src="../../scans/p0665/i014.png" alt="原书行内记号" width="20" height="30" style="width:0.273em;height:auto;vertical-align:0.300em"> 常称为特解或特积分。

<a id="page-666"></a>

## 第 641 页

[原始扫描页](../../scans/p0666.png)

对于受迫振动，叠加何种自由振动均无关紧要；随着时间推移，运动将始终趋向于同一最终状态。

其次，我们注意到力 <img class="inline-scan" src="../../scans/p0666/i001.png" alt="原书行内记号" width="139" height="85" style="width:1.668em;height:auto;vertical-align:-0.288em"> 的作用效果可以像力本身那样进行分解。所谓这一点，是指如下情况：若 <img class="inline-scan" src="../../scans/p0666/i002.png" alt="原书行内记号" width="666" height="86" style="width:7.992em;height:auto;vertical-align:-0.264em"> 为三个函数，使得

[![原书图文，第 641 页](../../scans/p0666/b001.png)](../../scans/p0666/b001.png)

如果 <img class="inline-scan" src="../../scans/p0666/i003.png" alt="原书行内记号" width="348" height="79" style="width:4.176em;height:auto;vertical-align:-0.204em"> 是微分方程 <img class="inline-scan" src="../../scans/p0666/i004.png" alt="原书行内记号" width="419" height="66" style="width:5.028em;height:auto;vertical-align:-0.084em"> <img class="inline-scan" src="../notation/p0666/expr-1c282a5fd2500e.png" alt="原书行内公式" width="353" height="87" style="width:4.236em;height:auto;vertical-align:-0.280em"> 的解，而 <img class="inline-scan" src="../notation/p0666/expr-c4180bd7001895.png" alt="原书行内公式" width="347" height="81" style="width:4.164em;height:auto;vertical-align:-0.220em"> 是方程 <a class="formula-context" data-focus="0.74767,0.00000,0.98932,0.28526" href="../../scans/p0666/b002.png" aria-label="在原书图中定位此式">见原式</a> <a class="formula-context" data-focus="0.00476,0.28526,0.07139,0.57098" href="../../scans/p0666/b002.png" aria-label="在原书图中定位此式">见原式</a> 的解，那么 <img class="inline-scan" src="../notation/p0666/expr-796a1c06788dd1.png" alt="原书行内公式" width="682" height="82" style="width:8.184em;height:auto;vertical-align:-0.220em"> 是微分方程的解。

[![原书图文，第 641 页](../../scans/p0666/b002.png)](../../scans/p0666/b002.png)

当然，如果 <img class="inline-scan" src="../../scans/p0666/i005.png" alt="原书行内记号" width="139" height="85" style="width:1.668em;height:auto;vertical-align:-0.288em"> 由若干项组成，上述结论同样成立。这一简单而重要的事实被称为叠加原理 <img class="inline-scan" src="../notation/p0666/m001.png" alt="原书行内记号" width="85" height="85" style="width:1.020em;height:auto;vertical-align:-0.293em">。只需瞥一眼方程本身，即可从该原理导出证明。通过将函数 <img class="inline-scan" src="../../scans/p0666/i007.png" alt="原书行内记号" width="139" height="85" style="width:1.668em;height:auto;vertical-align:-0.276em"> 分解为两个或多个项，我们从而可以将微分方程分解为若干个方程，在某些情况下，这些方程可能更容易处理。

[![原书图文，第 641 页](../../scans/p0666/b003.png)](../../scans/p0666/b003.png)

最重要的情形是周期外力 <img class="inline-scan" src="../notation/p0666/m002.png" alt="原书行内记号" width="161" height="86" style="width:1.932em;height:auto;vertical-align:-0.292em">。这样的周期外力可以通过傅里叶级数展开分解为纯周期分量，并且可以 <img class="inline-scan" src="../notation/p0666/m003.png" alt="原书行内记号" width="344" height="66" style="width:4.128em;height:auto;vertical-align:-0.053em"> 用有限个纯周期函数的和任意精确地逼近。因此，只要假设右端项具有如下形式，就足以求出该微分方程的解：

[![原书图文，第 641 页](../../scans/p0666/b004.png)](../../scans/p0666/b004.png)

或其中 <img class="inline-scan" src="../notation/p0666/m004.png" alt="原书行内记号" width="153" height="76" style="width:1.836em;height:auto;vertical-align:-0.172em"> 和 <img class="inline-scan" src="../notation/p0666/m005.png" alt="原书行内记号" width="57" height="41" style="width:0.684em;height:auto;vertical-align:-0.004em"> 为任意常数。

与其直接处理这些三角函数，不如采用复数记号，便可更简洁、清晰地求得解。<img class="inline-scan" src="../notation/p0666/m006.png" alt="原书行内记号" width="581" height="88" style="width:6.972em;height:auto;vertical-align:-0.292em"> 叠加原理表明，我们只需考虑微分方程

[![原书图文，第 641 页](../../scans/p0666/b005.png)](../../scans/p0666/b005.png)

其中，由 <img class="inline-scan" src="../../scans/p0666/i014.png" alt="原书行内记号" width="34" height="42" style="width:0.408em;height:auto;vertical-align:0.012em"> 表示任意实数或复数常数。这样的微分方程实际上代表两个实微分方程。例如，如果我们把右边拆成两项，取

[![原书图文，第 641 页](../../scans/p0666/b006.png)](../../scans/p0666/b006.png)

例如，<img class="inline-scan" src="../notation/p0666/expr-f9c7453b146f3c.png" alt="原书行内公式" width="194" height="61" style="width:2.328em;height:auto;vertical-align:-0.017em"> 并写出 <img class="inline-scan" src="../notation/p0666/expr-01e701158a6260.png" alt="原书行内公式" width="877" height="78" style="width:10.524em;height:auto;vertical-align:-0.173em">，那么 <img class="inline-scan" src="../notation/p0666/expr-f8df8e1a81e3dd.png" alt="原书行内公式" width="71" height="58" style="width:0.852em;height:auto;vertical-align:-0.209em"> 和 <img class="inline-scan" src="../notation/p0666/expr-50c899f65f8537.png" alt="原书行内公式" width="88" height="59" style="width:1.056em;height:auto;vertical-align:-0.209em"> 是以下两个实微分方程 <img class="inline-scan" src="../notation/p0666/expr-1ee4686eafd8a8.png" alt="原书行内公式" width="863" height="72" style="width:10.356em;height:auto;vertical-align:-0.125em"> <img class="inline-scan" src="../../scans/p0666/i015.png" alt="原书行内记号" width="21" height="31" style="width:0.286em;height:auto;vertical-align:0.286em"> 的解：只要它是连续的且分段光滑 <img class="inline-scan" src="../../scans/p0666/i016.png" alt="原书行内记号" width="247" height="73" style="width:3.368em;height:auto;vertical-align:-0.314em">，这是物理学中最重要的一类情况。

<a id="page-667"></a>

## 第 642 页

[原始扫描页](../../scans/p0667.png)

[![原书图文，第 642 页](../../scans/p0667/b001.png)](../../scans/p0667/b001.png)

与 <img class="inline-scan" src="../notation/p0667/expr-d5e8696a1b43bc.png" alt="原书行内公式" width="869" height="77" style="width:10.325em;height:auto;vertical-align:-0.135em"> 结合，形成复微分方程的解 <a class="formula-context" data-focus="0.81666,0.09385,0.98623,1.00000" href="../../scans/p0667/b001.png" aria-label="在原书图中定位此式">见原式</a>。反之，若我们先求解复数形式的微分方程，则解的实部给出函数 <img class="inline-scan" src="../../scans/p0667/i001.png" alt="原书行内记号" width="68" height="58" style="width:0.808em;height:auto;vertical-align:-0.178em">，虚部给出函数 <img class="inline-scan" src="../../scans/p0667/i002.png" alt="原书行内记号" width="88" height="58" style="width:1.046em;height:auto;vertical-align:-0.214em"> <img class="inline-scan" src="../../scans/p0667/i003.png" alt="原书行内记号" width="62" height="62" style="width:0.729em;height:auto;vertical-align:0.012em">。非齐次方程的解我们通过一种由直觉自然提示的方法来求解方程 <img class="inline-scan" src="../../scans/p0667/i004.png" alt="原书行内记号" width="96" height="79" style="width:1.141em;height:auto;vertical-align:-0.178em">。我们假设 <img class="inline-scan" src="../../scans/p0667/i005.png" alt="原书行内记号" width="36" height="41" style="width:0.428em;height:auto;vertical-align:0.012em"> 是实数，并且（暂时）假设 <img class="inline-scan" src="../../scans/p0667/i006.png" alt="原书行内记号" width="216" height="68" style="width:2.566em;height:auto;vertical-align:-0.119em">我们现在猜测，存在一种运动，其节奏与周期性的外力相同，因此我们尝试以如下形式求解该微分方程：

[![原书图文，第 642 页](../../scans/p0667/b002.png)](../../scans/p0667/b002.png)

在此，我们只需确定与时间无关的因子 <img class="inline-scan" src="../../scans/p0667/i012.png" alt="原书行内记号" width="68" height="55" style="width:0.808em;height:auto;vertical-align:-0.154em">。若将此表达式及其导数 <img class="inline-scan" src="../../scans/p0667/i013.png" alt="原书行内记号" width="135" height="56" style="width:1.604em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../../scans/p0667/i014.png" alt="原书行内记号" width="826" height="75" style="width:9.814em;height:auto;vertical-align:-0.131em"> 代入微分方程，并消去公共因子 <img class="inline-scan" src="../../scans/p0667/i015.png" alt="原书行内记号" width="129" height="64" style="width:1.533em;height:auto;vertical-align:0.000em">，则可得方程

[![原书图文，第 642 页](../../scans/p0667/b003.png)](../../scans/p0667/b003.png)

或者反过来，我们看到，对于 <img class="inline-scan" src="../../scans/p0667/i016.png" alt="原书行内记号" width="43" height="43" style="width:0.511em;height:auto;vertical-align:-0.012em"> 的这个值，表达式 <img class="inline-scan" src="../notation/p0667/m001.png" alt="原书行内记号" width="175" height="67" style="width:2.079em;height:auto;vertical-align:-0.029em"> 实际上是微分方程的一个解。然而，为了清楚地表达这一结果的含义，我们必须进行一些变换。

我们首先将复因子 <img class="inline-scan" src="../../scans/p0667/i018.png" alt="原书行内记号" width="44" height="43" style="width:0.523em;height:auto;vertical-align:0.000em"> 写成如下形式：

[![原书图文，第 642 页](../../scans/p0667/b004.png)](../../scans/p0667/b004.png)

其中，正的“畸变因子”<img class="inline-scan" src="../../scans/p0667/i019.png" alt="原书行内记号" width="42" height="39" style="width:0.499em;height:auto;vertical-align:-0.012em"> 和“相位位移”

[![原书图文，第 642 页](../../scans/p0667/b005.png)](../../scans/p0667/b005.png)

<img class="inline-scan" src="../notation/p0667/m002.png" alt="原书行内记号" width="99" height="64" style="width:1.176em;height:auto;vertical-align:0.019em"> 由给定的量 <img class="inline-scan" src="../notation/p0667/m003.png" alt="原书行内记号" width="295" height="77" style="width:3.505em;height:auto;vertical-align:-0.171em"> 通过方程表示

[![原书图文，第 642 页](../../scans/p0667/b006.png)](../../scans/p0667/b006.png)

用这种记号，我们的解取如下形式

[![原书图文，第 642 页](../../scans/p0667/b007.png)](../../scans/p0667/b007.png)

并且该结果的含义如下：对于力 <img class="inline-scan" src="../notation/p0667/m004.png" alt="原书行内记号" width="281" height="53" style="width:3.339em;height:auto;vertical-align:-0.028em">，有

[![原书图文，第 642 页](../../scans/p0667/b008.png)](../../scans/p0667/b008.png)

对应“效应”<img class="inline-scan" src="../notation/p0667/m005.png" alt="原书行内记号" width="565" height="83" style="width:6.713em;height:auto;vertical-align:-0.218em">，对应“力”<img class="inline-scan" src="../notation/p0667/m006.png" alt="原书行内记号" width="269" height="65" style="width:3.196em;height:auto;vertical-align:-0.016em">的效应为<img class="inline-scan" src="../notation/p0667/m007.png" alt="原书行内记号" width="552" height="82" style="width:6.558em;height:auto;vertical-align:-0.194em">。

<a id="page-668"></a>

## 第 643 页

[原始扫描页](../../scans/p0668.png)

因此我们看到，效应是力同类型的函数，即无阻尼振荡。该振荡与表示力的振荡不同，其振幅按 <img class="inline-scan" src="../notation/p0668/m001.png" alt="原书行内记号" width="42" height="40" style="width:0.504em;height:auto;vertical-align:-0.028em"> : <img class="inline-scan" src="../notation/p0668/m002.png" alt="原书行内记号" width="26" height="61" style="width:0.312em;height:auto;vertical-align:-0.040em"> 的比例增大，相位改变 <img class="inline-scan" src="../../scans/p0668/i002.png" alt="原书行内记号" width="115" height="64" style="width:1.380em;height:auto;vertical-align:-0.048em"> 角。当然，不使用复数记号也能得到相同的结果，但需付出稍长一些的计算代价。

根据本节开头的注记，求出这一个解即完全解决了问题；因为叠加任意自由振动，便可得到最一般的受迫振

[![原书图文，第 643 页](../../scans/p0668/b001.png)](../../scans/p0668/b001.png)

归纳结果，我们陈述如下：微分方程的完全积分

[![原书图文，第 643 页](../../scans/p0668/b002.png)](../../scans/p0668/b002.png)

（其中 <a class="formula-context" data-focus="0.11470,0.18453,0.50797,0.30657" href="../../scans/p0668/b002.png" aria-label="在原书图中定位此式">见原式</a> 当 <a class="formula-context" data-focus="0.60766,0.18453,0.65426,0.30657" href="../../scans/p0668/b002.png" aria-label="在原书图中定位此式">见原式</a> 时，齐次方程 <img class="inline-scan" src="../notation/p0668/expr-806135d4a292ae.png" alt="原书行内公式" width="683" height="70" style="width:8.196em;height:auto;vertical-align:-0.101em"> 的完全积分，而数量 <a class="formula-context" data-focus="0.90729,0.30979,0.92405,0.43432" href="../../scans/p0668/b002.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0668/m003.png" alt="原书行内记号" width="39" height="64" style="width:0.468em;height:auto;vertical-align:-0.005em"> 由方程定义。该一般解中的常数使我们能够使解适应任意初始状态，即，对于任意给定的 <img class="inline-scan" src="../notation/p0668/m004.png" alt="原书行内记号" width="70" height="60" style="width:0.840em;height:auto;vertical-align:-0.209em"> 和 <img class="inline-scan" src="../notation/p0668/m005.png" alt="原书行内记号" width="69" height="76" style="width:0.828em;height:auto;vertical-align:-0.209em"> 的值，常数可以选取为……）

[![原书图文，第 643 页](../../scans/p0668/b003.png)](../../scans/p0668/b003.png)

因此 <img class="inline-scan" src="../notation/p0668/m006.png" alt="原书行内记号" width="332" height="82" style="width:3.929em;height:auto;vertical-align:-0.229em"> 和 <img class="inline-scan" src="../notation/p0668/m007.png" alt="原书行内记号" width="348" height="83" style="width:4.118em;height:auto;vertical-align:-0.241em"> <img class="inline-scan" src="../notation/p0668/m008.png" alt="原书行内记号" width="57" height="43" style="width:0.698em;height:auto;vertical-align:-0.030em"> 共振曲线

[![原书图文，第 643 页](../../scans/p0668/b004.png)](../../scans/p0668/b004.png)

为了掌握我们所得到的解及其在应用中的意义，我们将研究失真因子 <img class="inline-scan" src="../notation/p0668/m009.png" alt="原书行内记号" width="44" height="42" style="width:0.528em;height:auto;vertical-align:-0.052em"> 作为“激励频率” <img class="inline-scan" src="../../scans/p0668/i006.png" alt="原书行内记号" width="75" height="52" style="width:0.900em;height:auto;vertical-align:-0.168em"> 的函数，即函数

[![原书图文，第 643 页](../../scans/p0668/b005.png)](../../scans/p0668/b005.png)

这种详尽的研究是由以下事实所驱动的：对于给定的常数 <img class="inline-scan" src="../notation/p0668/m010.png" alt="原书行内记号" width="242" height="75" style="width:2.904em;height:auto;vertical-align:-0.149em">，或者说，对于一个给定的“振荡系统”，我们可以认为该系统受到具有不同圆周频率的周期性激励力的作用，因此考虑这些广泛不同的激励力的微分方程的解是重要的。为了便于描述该函数，我们引入量 <img class="inline-scan" src="../notation/p0668/m011.png" alt="原书行内记号" width="457" height="108" style="width:5.484em;height:auto;vertical-align:-0.208em">。这个数 <img class="inline-scan" src="../notation/p0668/m012.png" alt="原书行内记号" width="86" height="58" style="width:1.032em;height:auto;vertical-align:-0.196em"> 是系统在阻尼 <img class="inline-scan" src="../../scans/p0668/i012.png" alt="原书行内记号" width="32" height="42" style="width:0.384em;height:auto;vertical-align:-0.012em"> 为零时进行自由振荡的圆周频率；或者，

<a id="page-669"></a>

## 第 644 页

[原始扫描页](../../scans/p0669.png)

简言之，无阻尼系统 <img class="inline-scan" src="../notation/p0669/m001.png" alt="原书行内记号" width="391" height="87" style="width:4.888em;height:auto;vertical-align:-0.304em"> 的自然频率；由于阻尼 <img class="inline-scan" src="../../scans/p0669/i002.png" alt="原书行内记号" width="53" height="54" style="width:0.617em;height:auto;vertical-align:-0.140em">，自由系统的实际频率并不等于 <img class="inline-scan" src="../notation/p0669/m002.png" alt="原书行内记号" width="105" height="59" style="width:1.223em;height:auto;vertical-align:-0.213em">，而是

[![原书图文，第 644 页](../../scans/p0669/b001.png)](../../scans/p0669/b001.png)

在此，我们假设 <a class="formula-context" data-focus="0.33227,0.73342,0.53466,1.00000" href="../../scans/p0669/b001.png" aria-label="在原书图中定位此式">见原式</a>（如果情况并非如此，则自由系统没有频率；它是非周期的。）

函数 <img class="inline-scan" src="../../scans/p0669/i004.png" alt="原书行内记号" width="162" height="84" style="width:1.887em;height:auto;vertical-align:-0.233em"> 随激励频率趋于无穷大而渐近趋于零值，事实上，它趋于零的

[![原书图文，第 644 页](../../scans/p0669/b002.png)](../../scans/p0669/b002.png)

阶 <img class="inline-scan" src="../notation/p0669/m003.png" alt="原书行内记号" width="167" height="85" style="width:1.946em;height:auto;vertical-align:-0.249em"> 此外，<img class="inline-scan" src="../notation/p0669/m004.png" alt="原书行内记号" width="411" height="87" style="width:4.788em;height:auto;vertical-align:-0.273em"> 换言之，一个频率为零且幅值为一的激励，即一个幅值为一的恒定激励，会引起振荡系统的位移量为 <img class="inline-scan" src="../notation/p0669/m005.png" alt="原书行内记号" width="126" height="85" style="width:1.468em;height:auto;vertical-align:-0.248em"> 在 <img class="inline-scan" src="../notation/p0669/m006.png" alt="原书行内记号" width="59" height="41" style="width:0.687em;height:auto;vertical-align:-0.004em"> 的正值区域内，导数 <img class="inline-scan" src="../../scans/p0669/i009.png" alt="原书行内记号" width="185" height="84" style="width:2.155em;height:auto;vertical-align:-0.245em"> 除在表达式的导数处外，不能为零

[![原书图文，第 644 页](../../scans/p0669/b003.png)](../../scans/p0669/b003.png)

<img class="inline-scan" src="../notation/p0669/expr-93574fd5114e08.png" alt="原书行内公式" width="675" height="84" style="width:7.864em;height:auto;vertical-align:-0.260em"> 为零，即对于值 <img class="inline-scan" src="../notation/p0669/expr-db9028b29a1ef9.png" alt="原书行内公式" width="434" height="79" style="width:5.056em;height:auto;vertical-align:-0.190em">，方程

[![原书图文，第 644 页](../../scans/p0669/b004.png)](../../scans/p0669/b004.png)

成立。为了使这样的值存在，在此情况下我们显然必须有 <img class="inline-scan" src="../notation/p0669/expr-d24222a49e5c48.png" alt="原书行内公式" width="527" height="77" style="width:6.540em;height:auto;vertical-align:-0.203em">。

[![原书图文，第 644 页](../../scans/p0669/b005.png)](../../scans/p0669/b005.png)

由于函数 <img class="inline-scan" src="../../scans/p0669/i010.png" alt="原书行内记号" width="160" height="85" style="width:1.864em;height:auto;vertical-align:-0.233em"> 处处为正，且在 <img class="inline-scan" src="../../scans/p0669/i011.png" alt="原书行内记号" width="75" height="53" style="width:0.874em;height:auto;vertical-align:-0.163em"> 的小值范围内单调递增，而在无穷远处趋于零，因此该值 <img class="inline-scan" src="../../scans/p0669/i012.png" alt="原书行内记号" width="82" height="57" style="width:0.955em;height:auto;vertical-align:-0.221em"> 必给出一个最大值。我们将此频率 <img class="inline-scan" src="../../scans/p0669/i013.png" alt="原书行内记号" width="83" height="56" style="width:0.967em;height:auto;vertical-align:-0.210em"> 称为系统的“共振频率”。

将此表达式代入 <img class="inline-scan" src="../../scans/p0669/i014.png" alt="原书行内记号" width="85" height="57" style="width:0.990em;height:auto;vertical-align:-0.198em">，我们发现最大值等于

[![原书图文，第 644 页](../../scans/p0669/b006.png)](../../scans/p0669/b006.png)

当 <img class="inline-scan" src="../notation/p0669/m007.png" alt="原书行内记号" width="219" height="75" style="width:2.551em;height:auto;vertical-align:-0.180em"> 时，该值趋于无穷大。对于 <img class="inline-scan" src="../../scans/p0669/i016.png" alt="原书行内记号" width="217" height="74" style="width:2.528em;height:auto;vertical-align:-0.163em">，即对于无阻尼振荡系统，函数 <img class="inline-scan" src="../../scans/p0669/i017.png" alt="原书行内记号" width="160" height="84" style="width:1.864em;height:auto;vertical-align:-0.233em"> 在值 <img class="inline-scan" src="../../scans/p0669/i018.png" alt="原书行内记号" width="287" height="57" style="width:3.344em;height:auto;vertical-align:-0.175em"> 处具有无穷间断。这是一个我们将稍后给予特殊讨论的极限情形。

函数 <img class="inline-scan" src="../../scans/p0669/i019.png" alt="原书行内记号" width="160" height="84" style="width:1.864em;height:auto;vertical-align:-0.233em"> 的图像称为系统的共振曲线。事实是，对于 <img class="inline-scan" src="../../scans/p0669/i020.png" alt="原书行内记号" width="268" height="57" style="width:3.122em;height:auto;vertical-align:-0.198em">（因此，对于自然频率附近 <img class="inline-scan" src="../notation/p0669/m008.png" alt="原书行内记号" width="35" height="42" style="width:0.408em;height:auto;vertical-align:-0.016em"> 的小值），<img class="inline-scan" src="../notation/p0669/m009.png" alt="原书行内记号" width="333" height="86" style="width:3.880em;height:auto;vertical-align:-0.225em"> 处的振幅畸变特别大，这是“共振现象”的数学表述；对于固定的 <img class="inline-scan" src="../notation/p0669/m010.png" alt="原书行内记号" width="63" height="43" style="width:0.734em;height:auto;vertical-align:-0.005em"> 和 <img class="inline-scan" src="../notation/p0669/m011.png" alt="原书行内记号" width="48" height="65" style="width:0.559em;height:auto;vertical-align:-0.005em"> 值，随着 <img class="inline-scan" src="../../scans/p0669/i024.png" alt="原书行内记号" width="32" height="42" style="width:0.373em;height:auto;vertical-align:0.000em"> 变得越来越小，这一现象表现得越来越明显。

<a id="page-670"></a>

## 第 645 页

[原始扫描页](../../scans/p0670.png)

[![原书图文，第 645 页](../../scans/p0670/b001.png)](../../scans/p0670/b001.png)

在图 9.3 中，我们绘制了一族共振曲线，它们均对应于数值 <img class="inline-scan" src="../notation/p0670/m001.png" alt="原书行内记号" width="206" height="58" style="width:2.575em;height:auto;vertical-align:-0.017em"> 和 <img class="inline-scan" src="../notation/p0670/m002.png" alt="原书行内记号" width="216" height="70" style="width:2.700em;height:auto;vertical-align:-0.154em">，因而也对应于 <img class="inline-scan" src="../notation/p0670/m003.png" alt="原书行内记号" width="248" height="75" style="width:3.100em;height:auto;vertical-align:-0.217em">，但具有不同的 <img class="inline-scan" src="../../scans/p0670/i002.png" alt="原书行内记号" width="259" height="77" style="width:3.238em;height:auto;vertical-align:-0.200em"> 值。我们看到，当 D 取小值时，在极限情况 <img class="inline-scan" src="../notation/p0670/m005.png" alt="原书行内记号" width="215" height="57" style="width:2.688em;height:auto;vertical-align:-0.005em"> 下，<img class="inline-scan" src="../notation/p0670/m004.png" alt="原书行内记号" width="233" height="70" style="width:2.913em;height:auto;vertical-align:-0.155em"> 附近会出现驻波共振；此时会有

[![原书图文，第 645 页](../../scans/p0670/b002.png)](../../scans/p0670/b002.png)

在 <img class="inline-scan" src="../notation/p0670/m006.png" alt="原书行内记号" width="147" height="74" style="width:1.838em;height:auto;vertical-align:-0.192em"> 的 <img class="inline-scan" src="../notation/p0670/m007.png" alt="原书行内记号" width="223" height="70" style="width:2.788em;height:auto;vertical-align:-0.167em"> 处出现无穷间断，而非最大值。随着 <img class="inline-scan" src="../notation/p0670/m008.png" alt="原书行内记号" width="60" height="56" style="width:0.750em;height:auto;vertical-align:-0.004em"> 的增加，激发频率 <img class="inline-scan" src="../notation/p0670/m009.png" alt="原书行内记号" width="219" height="41" style="width:3.285em;height:auto;vertical-align:-0.185em"> 图 9.3 共振曲线。

极大值向左移动，对于值 <img class="inline-scan" src="../../scans/p0670/i007.png" alt="原书行内记号" width="351" height="88" style="width:4.388em;height:auto;vertical-align:-0.175em">，我们有 <img class="inline-scan" src="../notation/p0670/m010.png" alt="原书行内记号" width="253" height="73" style="width:3.163em;height:auto;vertical-align:-0.205em">；在此最后情形中，切线水平的点已移动

[![原书图文，第 645 页](../../scans/p0670/b003.png)](../../scans/p0670/b003.png)

至原点，且最大值已消失。若 <img class="inline-scan" src="../notation/p0670/expr-e6a8ce3433b0f1.png" alt="原书行内公式" width="368" height="90" style="width:4.600em;height:auto;vertical-align:-0.193em"> 成立，则 <img class="inline-scan" src="../../scans/p0670/i013.png" alt="原书行内记号" width="193" height="70" style="width:2.413em;height:auto;vertical-align:-0.150em"> 无零点，共振曲线不再具有最大值，且共振不再发生。

一般而言，共振现象一旦满足条件即告终止

[![原书图文，第 645 页](../../scans/p0670/b004.png)](../../scans/p0670/b004.png)

变为真。在等号的情况下，共振曲线

[![原书图文，第 645 页](../../scans/p0670/b005.png)](../../scans/p0670/b005.png)

达到其最大高度 <img class="inline-scan" src="../notation/p0670/m011.png" alt="原书行内记号" width="383" height="86" style="width:4.788em;height:auto;vertical-align:-0.242em">，此时 <img class="inline-scan" src="../notation/p0670/m012.png" alt="原书行内记号" width="280" height="80" style="width:3.500em;height:auto;vertical-align:-0.217em"> 其切线是水平的，随后经过一段几乎水平的初始轨迹，它向零下降。

<a id="page-671"></a>

## 第 646 页

[原始扫描页](../../scans/p0671.png)

<img class="inline-scan" src="../../scans/p0671/i001.png" alt="原书行内记号" width="60" height="62" style="width:0.699em;height:auto;vertical-align:-0.023em"> 关于振荡的进一步讨论。然而，我们不能满足于上述讨论。为了真正理解受迫运动的现象，需要强调一个额外的观点。特解 <img class="inline-scan" src="../notation/p0671/m001.png" alt="原书行内记号" width="319" height="75" style="width:3.790em;height:auto;vertical-align:-0.087em"> 应被视为全解的极限状态，全解的

[![原书图文，第 646 页](../../scans/p0671/b001.png)](../../scans/p0671/b001.png)

随着时间推移，它越来越接近，因为自由

[![原书图文，第 646 页](../../scans/p0671/b002.png)](../../scans/p0671/b002.png)

振荡 <img class="inline-scan" src="../notation/p0671/expr-314ce4bdba0726.png" alt="原书行内公式" width="229" height="73" style="width:2.721em;height:auto;vertical-align:-0.195em"> 叠加于特解之上，随时间推移而逐渐消失。若 <img class="inline-scan" src="../../scans/p0671/i003.png" alt="原书行内记号" width="33" height="41" style="width:0.392em;height:auto;vertical-align:-0.012em"> 较小，则此消失过程缓慢；若 <img class="inline-scan" src="../../scans/p0671/i004.png" alt="原书行内记号" width="33" height="41" style="width:0.392em;height:auto;vertical-align:0.000em"> 较大，则此消失过程迅速。

让我们以例如，在运动的开始，即时刻 <img class="inline-scan" src="../../scans/p0671/i005.png" alt="原书行内记号" width="210" height="73" style="width:2.495em;height:auto;vertical-align:-0.143em">，系统处于静止，因此 <img class="inline-scan" src="../notation/p0671/m002.png" alt="原书行内记号" width="308" height="82" style="width:3.659em;height:auto;vertical-align:-0.231em"> 和 <img class="inline-scan" src="../notation/p0671/m003.png" alt="原书行内记号" width="323" height="83" style="width:3.838em;height:auto;vertical-align:-0.253em">。由此我们可以确定常数 <img class="inline-scan" src="../notation/p0671/m004.png" alt="原书行内记号" width="64" height="61" style="width:0.760em;height:auto;vertical-align:-0.253em"> 和 <img class="inline-scan" src="../notation/p0671/m005.png" alt="原书行内记号" width="84" height="58" style="width:0.998em;height:auto;vertical-align:-0.218em">，并且我们立刻看到它们并非同时为零。即使激励频率近似等于或精确等于 <img class="inline-scan" src="../../scans/p0671/i011.png" alt="原书行内记号" width="103" height="56" style="width:1.224em;height:auto;vertical-align:-0.190em">，以致发生共振，相对 <img class="inline-scan" src="../../scans/p0671/i013.png" alt="原书行内记号" width="1082" height="88" style="width:12.855em;height:auto;vertical-align:-0.273em"> 起初也不会出现。

[![原书图文，第 646 页](../../scans/p0671/b003.png)](../../scans/p0671/b003.png)

相反，它将被函数 C1U1 <img class="inline-scan" src="../notation/p0671/expr-921c1e19d0e118.png" alt="原书行内公式" width="247" height="73" style="width:2.935em;height:auto;vertical-align:-0.218em"> 所掩盖，并仅在该函数消失时首次显现；也就是说，当 <img class="inline-scan" src="../../scans/p0671/i015.png" alt="原书行内记号" width="32" height="40" style="width:0.380em;height:auto;vertical-align:0.000em"> 变小时，它将显现得更慢。

对于无阻尼系统，即当 <img class="inline-scan" src="../../scans/p0671/i016.png" alt="原书行内记号" width="218" height="73" style="width:2.590em;height:auto;vertical-align:-0.154em"> 时，我们的解在激励频率等于自然圆频率 <img class="inline-scan" src="../../scans/p0671/i017.png" alt="原书行内记号" width="431" height="109" style="width:5.121em;height:auto;vertical-align:-0.226em"> 时失效，此时 <img class="inline-scan" src="../../scans/p0671/i018.png" alt="原书行内记号" width="186" height="85" style="width:2.210em;height:auto;vertical-align:-0.214em"> 为无穷大。因此，我们无法获得一个

[![原书图文，第 646 页](../../scans/p0671/b004.png)](../../scans/p0671/b004.png)

方程 <img class="inline-scan" src="../notation/p0671/expr-7685aa1415a035.png" alt="原书行内公式" width="565" height="76" style="width:6.713em;height:auto;vertical-align:-0.170em"> 的解形式为 <img class="inline-scan" src="../notation/p0671/expr-99983a37fecbe0.png" alt="原书行内公式" width="185" height="68" style="width:2.198em;height:auto;vertical-align:-0.087em">。然而，我们可以立即得到一个形式为 <a class="formula-context" data-focus="0.83511,0.48539,0.98574,0.98539" href="../../scans/p0671/b004.png" aria-label="在原书图中定位此式">见原式</a> 的特解。若将此表达式代入微分方程，并记住

[![原书图文，第 646 页](../../scans/p0671/b005.png)](../../scans/p0671/b005.png)

有

[![原书图文，第 646 页](../../scans/p0671/b006.png)](../../scans/p0671/b006.png)

并且，由于 <img class="inline-scan" src="../notation/p0671/m006.png" alt="原书行内记号" width="340" height="76" style="width:4.040em;height:auto;vertical-align:-0.147em">，因此当无阻尼系统发生共振时，我们有 <img class="inline-scan" src="../notation/p0671/m007.png" alt="原书行内记号" width="43" height="44" style="width:0.532em;height:auto;vertical-align:-0.029em"> 解。

[![原书图文，第 646 页](../../scans/p0671/b007.png)](../../scans/p0671/b007.png)

采用实数记号，当 <a class="formula-context" data-focus="0.37203,0.39975,0.56738,0.56724" href="../../scans/p0671/b007.png" aria-label="在原书图中定位此式">见原式</a> 时，我们有

<a id="page-672"></a>

## 第 647 页

[原始扫描页](../../scans/p0672.png)

当 <img class="inline-scan" src="../notation/p0672/m001.png" alt="原书行内记号" width="477" height="94" style="width:5.724em;height:auto;vertical-align:-0.352em"> 时，我们有

[![原书图文，第 647 页](../../scans/p0672/b001.png)](../../scans/p0672/b001.png)

由此得到的函数可以看作一种振动，其振幅与时间成正比地增长。叠加在它上面的自由振动没有阻尼，因此不会衰减；但它始终保持原有的振幅，相对于这个特定受迫振动不断增大的振幅，便逐渐显得无足轻重。这时解在正、负两个界限之间往复振荡，界限的绝对值随时间不断增大。这就是无阻尼情形下共振函数出现无穷间断的实际意义。

[![原书图文，第 647 页](../../scans/p0672/b002.png)](../../scans/p0672/b002.png)

e. 关于记录仪器构造的几点说明

上一小节讨论的问题在物理和工程的许多应用中极为重要。对于检流计、地震仪、无线电接收机中的振荡电路和传声器振膜等装置，需要记录外部周期力引起的振动位移 <img class="inline-scan" src="../../scans/p0672/i003.png" alt="原书行内记号" width="41" height="35" style="width:0.492em;height:auto;vertical-align:0.048em">。在这些情形下，量 <img class="inline-scan" src="../../scans/p0672/i004.png" alt="原书行内记号" width="41" height="35" style="width:0.492em;height:auto;vertical-align:0.024em"> 满足我们的微分方程，至少在一阶

[![原书图文，第 647 页](../../scans/p0672/b003.png)](../../scans/p0672/b003.png)

如果 <img class="inline-scan" src="../notation/p0672/m002.png" alt="原书行内记号" width="55" height="56" style="width:0.660em;height:auto;vertical-align:-0.029em"> 是外部周期力的振荡周期，那么我们可以将该力展开为如下形式的傅里叶级数：

[![原书图文，第 647 页](../../scans/p0672/b004.png)](../../scans/p0672/b004.png)

或者，甚至更好，我们可以认为它可以用……来足够精确地表示

[![原书图文，第 647 页](../../scans/p0672/b005.png)](../../scans/p0672/b005.png)

一个仅由有限项组成的三角和 <a class="formula-context" data-focus="0.35127,0.21862,0.47378,0.74218" href="../../scans/p0672/b005.png" aria-label="在原书图中定位此式">见原式</a>。根据叠加原理 <img class="inline-scan" src="../../scans/p0672/i005.png" alt="原书行内记号" width="279" height="79" style="width:3.348em;height:auto;vertical-align:-0.288em">，微分方程的解 <img class="inline-scan" src="../../scans/p0672/i006.png" alt="原书行内记号" width="115" height="71" style="width:1.380em;height:auto;vertical-align:-0.180em">（除去叠加的自由振荡外）将由一个形如的无穷 <img class="inline-scan" src="../notation/p0672/m003.png" alt="原书行内记号" width="202" height="65" style="width:2.424em;height:auto;vertical-align:-0.041em"> 表示

[![原书图文，第 647 页](../../scans/p0672/b006.png)](../../scans/p0672/b006.png)

或近似地由如下形式的有限表达式

[![原书图文，第 647 页](../../scans/p0672/b007.png)](../../scans/p0672/b007.png)

<img class="inline-scan" src="../../scans/p0672/i007.png" alt="原书行内记号" width="21" height="30" style="width:0.293em;height:auto;vertical-align:0.335em"> 此处不讨论收敛性问题。

<a id="page-673"></a>

## 第 648 页

[原始扫描页](../../scans/p0673.png)

凭借我们之前的结果

[![原书图文，第 648 页](../../scans/p0673/b001.png)](../../scans/p0673/b001.png)

然后，我们可以按如下方式描述任意周期外力的作用：若将激励力分解为纯周期分量，即傅里叶级数的各项，则每一项都会经历其自身的振幅畸变和相位位移，随后各分量的效应以叠加方式相加。若我们仅关注振幅的畸变（相位位移在应用中仅为次要 <img class="inline-scan" src="../../scans/p0673/i001.png" alt="原书行内记号" width="394" height="83" style="width:5.030em;height:auto;vertical-align:-0.294em">，且同样可以像振幅畸变那样进行讨论），那么对共振曲线的研究就能提供关于运动方式的全部信息；对于非常大的记录装置，其镜像了外部激励力。

<img class="inline-scan" src="../notation/p0673/m001.png" alt="原书行内记号" width="27" height="58" style="width:0.345em;height:auto;vertical-align:-0.017em"> 或 <img class="inline-scan" src="../notation/p0673/m002.png" alt="原书行内记号" width="417" height="75" style="width:5.323em;height:auto;vertical-align:-0.208em"> 的值的 <img class="inline-scan" src="../notation/p0673/m003.png" alt="原书行内记号" width="43" height="37" style="width:0.549em;height:auto;vertical-align:0.020em"> 将受到激励频率的影响，其效应几乎难以察觉。另一方面，在 <img class="inline-scan" src="../../scans/p0673/i004.png" alt="原书行内记号" width="96" height="54" style="width:1.226em;height:auto;vertical-align:-0.217em"> 附近（即（圆周）共振频率）的所有激励频率，都将显著影响量 <img class="inline-scan" src="../notation/p0673/m004.png" alt="原书行内记号" width="61" height="42" style="width:0.779em;height:auto;vertical-align:-0.044em">。在物理测量和记录装置的构造中，常数 <img class="inline-scan" src="../notation/p0673/m005.png" alt="原书行内记号" width="154" height="51" style="width:1.966em;height:auto;vertical-align:-0.184em"> 和 <img class="inline-scan" src="../notation/p0673/m006.png" alt="原书行内记号" width="44" height="59" style="width:0.562em;height:auto;vertical-align:-0.044em"> 可供我们使用，至少在相当大的范围内如此。这些参数应被选取，使得共振曲线的形状尽可能适应所涉测量的特殊要求。此处有两个方面占主导地位。首先，希望该装置尽可能灵敏；也就是说，对于所有在问题中涉及的频率 <img class="inline-scan" src="../../scans/p0673/i008.png" alt="原书行内记号" width="48" height="35" style="width:0.613em;height:auto;vertical-align:0.013em">，<img class="inline-scan" src="../../scans/p0673/i009.png" alt="原书行内记号" width="37" height="33" style="width:0.472em;height:auto;vertical-align:0.038em"> 的值应尽可能大。对于 <img class="inline-scan" src="../notation/p0673/m007.png" alt="原书行内记号" width="69" height="51" style="width:0.881em;height:auto;vertical-align:-0.158em"> 的小值，正如我们所见，<img class="inline-scan" src="../../scans/p0673/i011.png" alt="原书行内记号" width="37" height="33" style="width:0.472em;height:auto;vertical-align:0.051em"> 近似地与 <img class="inline-scan" src="../../scans/p0673/i012.png" alt="原书行内记号" width="116" height="73" style="width:1.481em;height:auto;vertical-align:-0.179em"> 成正比，因此 <img class="inline-scan" src="../../scans/p0673/i013.png" alt="原书行内记号" width="98" height="73" style="width:1.251em;height:auto;vertical-align:-0.166em"> 是仪器对小激励频率灵敏度的度量。因此，灵敏度可以通过增加 <img class="inline-scan" src="../../scans/p0673/i014.png" alt="原书行内记号" width="116" height="73" style="width:1.481em;height:auto;vertical-align:-0.179em"> 来提高，即通过减弱恢复力。

另一个重要的点是相对于 <img class="inline-scan" src="../notation/p0673/m008.png" alt="原书行内记号" width="115" height="58" style="width:1.468em;height:auto;vertical-align:-0.005em"> 的必要性。

[![原书图文，第 648 页](../../scans/p0673/b003.png)](../../scans/p0673/b003.png)

<img class="inline-scan" src="../notation/p0673/expr-af327f93c4e1c9.png" alt="原书行内公式" width="230" height="56" style="width:2.936em;height:auto;vertical-align:-0.056em"> 我们假设表示式 <a class="formula-context" data-focus="0.63784,0.48204,0.91492,0.82017" href="../../scans/p0673/b003.png" aria-label="在原书图中定位此式">见原式</a> 是对激励力的恰当近似。此时，我们说该装置在记录激励力 <img class="inline-scan" src="../../scans/p0673/i016.png" alt="原书行内记号" width="130" height="79" style="width:1.660em;height:auto;vertical-align:-0.281em"> 时，若对所有圆周频率 <img class="inline-scan" src="../../scans/p0673/i017.png" alt="原书行内记号" width="447" height="78" style="width:5.706em;height:auto;vertical-align:-0.243em">，失真因子均近似为同一数值，则称其相对于失真而言是自由的。这一条件是必要的，如果我们希望直接从装置的行为推导出关于激励过程的结论；例如，若录音机或收音机要复现高低音，且其强度比近似正确。要求复现相对“无失真”的

[![原书图文，第 648 页](../../scans/p0673/b004.png)](../../scans/p0673/b004.png)

<img class="inline-scan" src="../../scans/p0673/i018.png" alt="原书行内记号" width="21" height="29" style="width:0.290em;height:auto;vertical-align:0.331em"> 例如，它是人类 <img class="inline-scan" src="../../scans/p0673/i019.png" alt="原书行内记号" width="110" height="39" style="width:1.517em;height:auto;vertical-align:0.000em"> 无法察觉的。

<a id="page-674"></a>

## 第 649 页

[原始扫描页](../../scans/p0674.png)

[![原书图文，第 649 页](../../scans/p0674/b001.png)](../../scans/p0674/b001.png)

永远无法完全满足，因为共振曲线的任何部分都不是完全水平的。然而，我们可以尝试选择仪器的常数 <img class="inline-scan" src="../notation/p0674/m001.png" alt="原书行内记号" width="255" height="71" style="width:3.290em;height:auto;vertical-align:-0.146em">，使得不发生显著的共振，并且曲线在起始处具有水平切线，从而使得 <img class="inline-scan" src="../../scans/p0674/i002.png" alt="原书行内记号" width="305" height="70" style="width:3.935em;height:auto;vertical-align:-0.219em"> 在小值 <img class="inline-scan" src="../../scans/p0674/i003.png" alt="原书行内记号" width="68" height="39" style="width:0.877em;height:auto;vertical-align:-0.013em"> 下近似保持恒定。正如我们上面所学，我们可以通过如下方式实现：

[![原书图文，第 649 页](../../scans/p0674/b002.png)](../../scans/p0674/b002.png)

给定常数 <img class="inline-scan" src="../../scans/p0674/i004.png" alt="原书行内记号" width="57" height="38" style="width:0.735em;height:auto;vertical-align:-0.026em"> 和常数 <img class="inline-scan" src="../../scans/p0674/i005.png" alt="原书行内记号" width="60" height="68" style="width:0.774em;height:auto;vertical-align:-0.155em">，我们可以通过适当调整摩擦 <img class="inline-scan" src="../../scans/p0674/i006.png" alt="原书行内记号" width="30" height="37" style="width:0.387em;height:auto;vertical-align:0.000em"> 来满足这一要求，例如，通过在电路中插入一个适当选择的电阻。因此，共振曲线表明 <img class="inline-scan" src="../notation/p0674/m002.png" alt="原书行内记号" width="72" height="53" style="width:0.929em;height:auto;vertical-align:-0.017em">，从频率 <img class="inline-scan" src="../../scans/p0674/i008.png" alt="原书行内记号" width="39" height="56" style="width:0.503em;height:auto;vertical-align:-0.039em"> 到未阻尼系统的自然圆频率 <img class="inline-scan" src="../notation/p0674/m003.png" alt="原书行内记号" width="78" height="57" style="width:1.006em;height:auto;vertical-align:-0.275em"> 附近的圆频率，该仪器几乎是无失真的，并且在此频率以上，阻尼是显著的。因此，我们通过在给定频率区间内首先选取 <img class="inline-scan" src="../../scans/p0674/i010.png" alt="原书行内记号" width="58" height="39" style="width:0.748em;height:auto;vertical-align:-0.039em"> 足够小、<img class="inline-scan" src="../../scans/p0674/i011.png" alt="原书行内记号" width="40" height="57" style="width:0.516em;height:auto;vertical-align:-0.013em"> 足够大，使得无阻尼系统的自然圆频率 <img class="inline-scan" src="../../scans/p0674/i012.png" alt="原书行内记号" width="76" height="55" style="width:0.981em;height:auto;vertical-align:-0.245em"> 大于所考虑的任何激励圆频率，然后选取一个阻尼因子，其值由公式 <img class="inline-scan" src="../notation/p0674/m004.png" alt="原书行内记号" width="483" height="64" style="width:6.232em;height:auto;vertical-align:-0.057em"> 给出，从而获得相对于畸变的相对自由。
