# 第 3 章　微积分的方法

<a id="page-226"></a>

## 第 201 页

[原始扫描页](../../scans/p0226.png)

### A 部分　初等函数的微分与积分 {#chapter-03-s1}

### 3.1 最简单的求导法则及其应用 {#chapter-03-s2}

积分问题通常比求导问题更为重要，但就形式上的运算而言，求导较为容易。因此，自然的做法是先学会给尽可能广泛的函数求导，再利用微积分基本定理（第 2.9 节），把求导得出的结果用于计算积分。以下几节将讨论基本定理的这些应用。在一定意义上，我们将从头开始，以若干通用的求导法则为基础，系统地建立积分方法。

***a. 求导法则***

设函数 <img class="inline-scan" src="../../scans/openings/226-f.png" alt="f(x)" width="151" height="82" style="width:1.790em;height:auto;vertical-align:-0.208em"> 和 <img class="inline-scan" src="../../scans/openings/226-g.png" alt="g(x)" width="142" height="86" style="width:1.683em;height:auto;vertical-align:-0.268em"> 在所考察的区间内可导。下面是基本的求导法则。

*法则 1　常数因子。* 对任意常数 *c*，函数 <img class="inline-scan" src="../../scans/openings/226-phi.png" alt="ϕ(x) = cf(x)" width="440" height="86" style="width:5.215em;height:auto;vertical-align:-0.272em"> 可导，并且

[![公式（1）：常数与函数相乘的求导法则。](../../scans/openings/226-rule.png)](../../scans/openings/226-rule.png)

这个法则的证明很直接，已在第二章第 165 页给出。

<a id="page-227"></a>

## 第 202 页

[原始扫描页](../../scans/p0227.png)

[![原书图文，第 202 页](../../scans/p0227/b001.png)](../../scans/p0227/b001.png)

规则 2。导数 <img class="inline-scan" src="../notation/p0227/expr-0944ae7204d6ef.png" alt="原书行内公式" width="147" height="80" style="width:1.759em;height:auto;vertical-align:-0.208em"> 的加法法则。若 <img class="inline-scan" src="../notation/p0227/expr-6728ee0fc70a1a.png" alt="原书行内公式" width="688" height="90" style="width:8.231em;height:auto;vertical-align:-0.292em"> 成立，则 <a class="formula-context" data-focus="0.89700,0.08680,0.95201,0.99862" href="../../scans/p0227/b001.png" aria-label="在原书图中定位此式">见原式</a> 是可微的，且

[![原书图文，第 202 页](../../scans/p0227/b002.png)](../../scans/p0227/b002.png)

也就是说，微分运算与加法运算是可交换的。同样的结论也适用于有限个 <img class="inline-scan" src="../../scans/p0227/i001.png" alt="原书行内记号" width="39" height="43" style="width:0.454em;height:auto;vertical-align:-0.023em"> 可微函数的和。

[![原书图文，第 202 页](../../scans/p0227/b003.png)](../../scans/p0227/b003.png)

由此我们得到

[![原书图文，第 202 页](../../scans/p0227/b004.png)](../../scans/p0227/b004.png)

证明是显然的，这由导数的定义即可得出。

规则 <img class="inline-scan" src="../notation/p0227/m001.png" alt="原书行内记号" width="61" height="63" style="width:0.716em;height:auto;vertical-align:-0.028em"> 导数 <img class="inline-scan" src="../notation/p0227/m002.png" alt="原书行内记号" width="149" height="80" style="width:1.750em;height:auto;vertical-align:-0.204em"> 乘积。若 <img class="inline-scan" src="../notation/p0227/m003.png" alt="原书行内记号" width="562" height="89" style="width:6.599em;height:auto;vertical-align:-0.275em"> 成立，则 <img class="inline-scan" src="../notation/p0227/m004.png" alt="原书行内记号" width="142" height="86" style="width:1.667em;height:auto;vertical-align:-0.240em"> 可微，且

[![原书图文，第 202 页](../../scans/p0227/b005.png)](../../scans/p0227/b005.png)

证明由方程  得出。

[![原书图文，第 202 页](../../scans/p0227/b006.png)](../../scans/p0227/b006.png)

在此表达式中取 <img class="inline-scan" src="../notation/p0227/m005.png" alt="原书行内记号" width="209" height="66" style="width:2.435em;height:auto;vertical-align:-0.028em"> 的极限，可得 <img class="inline-scan" src="../notation/p0227/m006.png" alt="原书行内记号" width="262" height="87" style="width:3.052em;height:auto;vertical-align:-0.273em">。如果我们在 <img class="inline-scan" src="../notation/p0227/m007.png" alt="原书行内记号" width="241" height="65" style="width:2.808em;height:auto;vertical-align:-0.027em"> 处用 <img class="inline-scan" src="../notation/p0227/m008.png" alt="原书行内记号" width="240" height="86" style="width:2.796em;height:auto;vertical-align:-0.237em"> <img class="inline-scan" src="../notation/p0227/m009.png" alt="原书行内记号" width="309" height="87" style="width:3.600em;height:auto;vertical-align:-0.295em"> 进行除法，该公式将变得更加优雅。于是我们得到

[![原书图文，第 202 页](../../scans/p0227/b007.png)](../../scans/p0227/b007.png)

利用微分记号（见第 <img class="inline-scan" src="../../scans/p0227/i011.png" alt="原书行内记号" width="354" height="86" style="width:4.124em;height:auto;vertical-align:-0.245em"> 章），我们亦可将 <img class="inline-scan" src="../notation/p0227/m010.png" alt="原书行内记号" width="243" height="87" style="width:2.831em;height:auto;vertical-align:-0.273em"> 改写为

[![原书图文，第 202 页](../../scans/p0227/b008.png)](../../scans/p0227/b008.png)

通过归纳法，我们得到由 <img class="inline-scan" src="../notation/p0227/m011.png" alt="原书行内记号" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.005em"> 个因式的乘积的导数表达式，该表达式由 <img class="inline-scan" src="../../scans/p0227/i013.png" alt="原书行内记号" width="38" height="41" style="width:0.443em;height:auto;vertical-align:0.000em"> 项组成，每一项由一个因式的导数乘以其余所有因式构成。

[![原书图文，第 202 页](../../scans/p0227/b009.png)](../../scans/p0227/b009.png)

<img class="inline-scan" src="../../scans/p0227/i014.png" alt="原书行内记号" width="19" height="34" style="width:0.262em;height:auto;vertical-align:0.221em"> 当然，我们必须假设 <img class="inline-scan" src="../../scans/p0227/i015.png" alt="原书行内记号" width="120" height="70" style="width:1.655em;height:auto;vertical-align:-0.207em"> 处处不等于零。

<a id="page-228"></a>

## 第 203 页

[原始扫描页](../../scans/p0228.png)

原积：

[![原书图文，第 203 页](../../scans/p0228/b001.png)](../../scans/p0228/b001.png)

或除以 <a class="formula-context" data-focus="0.26165,0.59592,0.48541,0.67816" href="../../scans/p0228/b001.png" aria-label="在原书图中定位此式">见原式</a>……<img class="inline-scan" src="../notation/p0228/expr-27e709d1d410e1.png" alt="原书行内公式" width="179" height="85" style="width:2.118em;height:auto;vertical-align:-0.242em">，这在 <img class="inline-scan" src="../notation/p0228/m001.png" alt="原书行内记号" width="328" height="87" style="width:3.897em;height:auto;vertical-align:-0.253em"> 处有效。通过反复应用乘积求导法则，我们可以获得二阶导数及更高阶导数的公式。对于二阶导数，我们有

[![原书图文，第 203 页](../../scans/p0228/b002.png)](../../scans/p0228/b002.png)

莱布尼茨法则。读者应利用归纳法证明，乘积的 <img class="inline-scan" src="../../scans/p0228/i001.png" alt="原书行内记号" width="115" height="62" style="width:1.366em;height:auto;vertical-align:0.012em"> 阶导数可按如下法则（莱布尼茨法则）求得：

[![原书图文，第 203 页](../../scans/p0228/b003.png)](../../scans/p0228/b003.png)

这里 <a class="formula-context" data-focus="0.10098,0.42589,0.22306,0.50270" href="../../scans/p0228/b003.png" aria-label="在原书图中定位此式">见原式</a> (;) <a class="formula-context" data-focus="0.31008,0.42589,0.53290,0.50270" href="../../scans/p0228/b003.png" aria-label="在原书图中定位此式">见原式</a> 等表示二项式 <img class="inline-scan" src="../notation/p0228/expr-dd748373f24845.png" alt="原书行内公式" width="109" height="47" style="width:1.295em;height:auto;vertical-align:0.055em"> 法则 <img class="inline-scan" src="../notation/p0228/m002.png" alt="原书行内记号" width="64" height="64" style="width:0.776em;height:auto;vertical-align:-0.053em"> 导数 <img class="inline-scan" src="../notation/p0228/m003.png" alt="原书行内记号" width="136" height="80" style="width:1.648em;height:auto;vertical-align:-0.223em"> 商。对于商

<a id="page-229"></a>

## 第 204 页

[原始扫描页](../../scans/p0229.png)

下述规则成立：函数 <img class="inline-scan" src="../../scans/p0229/i001.png" alt="原书行内记号" width="140" height="84" style="width:1.631em;height:auto;vertical-align:-0.233em"> 在 <img class="inline-scan" src="../../scans/p0229/i002.png" alt="原书行内记号" width="141" height="85" style="width:1.643em;height:auto;vertical-align:-0.256em"> 不为零的每一点处可微，且

[![原书图文，第 204 页](../../scans/p0229/b001.png)](../../scans/p0229/b001.png)

如果 <img class="inline-scan" src="../notation/p0229/m001.png" alt="原书行内记号" width="331" height="85" style="width:3.856em;height:auto;vertical-align:-0.248em">，它可以写成

[![原书图文，第 204 页](../../scans/p0229/b002.png)](../../scans/p0229/b002.png)

证明。如果假设 <img class="inline-scan" src="../../scans/p0229/i005.png" alt="原书行内记号" width="162" height="85" style="width:1.887em;height:auto;vertical-align:-0.245em"> 可微，则可以对 <img class="inline-scan" src="../notation/p0229/m002.png" alt="原书行内记号" width="557" height="90" style="width:6.489em;height:auto;vertical-align:-0.296em"> 应用乘积法则，从而得出

[![原书图文，第 204 页](../../scans/p0229/b003.png)](../../scans/p0229/b003.png)

将 <img class="inline-scan" src="../notation/p0229/m003.png" alt="原书行内记号" width="314" height="89" style="width:3.658em;height:auto;vertical-align:-0.283em"> 代入右侧的 <img class="inline-scan" src="../notation/p0229/m004.png" alt="原书行内记号" width="143" height="87" style="width:1.666em;height:auto;vertical-align:-0.260em"> 并解出 <img class="inline-scan" src="../notation/p0229/m005.png" alt="原书行内记号" width="189" height="87" style="width:2.202em;height:auto;vertical-align:-0.260em">，我们得到规则 <img class="inline-scan" src="../notation/p0229/m006.png" alt="原书行内记号" width="64" height="64" style="width:0.746em;height:auto;vertical-align:-0.051em">。我们可以证明 <img class="inline-scan" src="../../scans/p0229/i007.png" alt="原书行内记号" width="140" height="85" style="width:1.631em;height:auto;vertical-align:-0.256em"> 的可微性，以及相应的法则，如果我们

[![原书图文，第 204 页](../../scans/p0229/b004.png)](../../scans/p0229/b004.png)

若现在令 <img class="inline-scan" src="../../scans/p0229/i008.png" alt="原书行内记号" width="39" height="64" style="width:0.454em;height:auto;vertical-align:-0.035em"> 趋于零，则得到上述结论；因为根据假设，分母不趋于零，而是趋于极限 <img class="inline-scan" src="../../scans/p0229/i009.png" alt="原书行内记号" width="234" height="84" style="width:2.726em;height:auto;vertical-align:-0.303em">，而分子的两项分别趋于极限 <img class="inline-scan" src="../notation/p0229/m007.png" alt="原书行内记号" width="313" height="90" style="width:3.647em;height:auto;vertical-align:-0.284em"> 和 <img class="inline-scan" src="../../scans/p0229/i011.png" alt="原书行内记号" width="334" height="88" style="width:3.891em;height:auto;vertical-align:-0.303em">。这既证明了左侧极限的存在性，也证明了求导公式。

<img class="inline-scan" src="../../scans/p0229/i012.png" alt="原书行内记号" width="61" height="62" style="width:0.763em;height:auto;vertical-align:-0.050em"> 有理函数的求导首先，我们再次推导公式

[![原书图文，第 204 页](../../scans/p0229/b005.png)](../../scans/p0229/b005.png)

对于每一个正整数 <img class="inline-scan" src="../notation/p0229/m008.png" alt="原书行内记号" width="63" height="55" style="width:0.734em;height:auto;vertical-align:-0.156em">，应用乘积求导法则。我们将 <img class="inline-scan" src="../notation/p0229/m009.png" alt="原书行内记号" width="78" height="57" style="width:0.909em;height:auto;vertical-align:-0.016em"> 视为由 <img class="inline-scan" src="../notation/p0229/m010.png" alt="原书行内记号" width="41" height="43" style="width:0.478em;height:auto;vertical-align:-0.028em"> 个因子相乘，即 <img class="inline-scan" src="../notation/p0229/m011.png" alt="原书行内记号" width="459" height="71" style="width:5.348em;height:auto;vertical-align:-0.156em">，从而得到

[![原书图文，第 204 页](../../scans/p0229/b006.png)](../../scans/p0229/b006.png)

<a id="page-230"></a>

## 第 205 页

[原始扫描页](../../scans/p0230.png)

函数 <img class="inline-scan" src="../../scans/p0230/i001.png" alt="原书行内记号" width="74" height="52" style="width:0.879em;height:auto;vertical-align:0.012em"> 的二阶导数可由该公式得出，并

[![原书图文，第 205 页](../../scans/p0230/b001.png)](../../scans/p0230/b001.png)

继续，我们得到高阶导数。从这些公式中的最后一个可以看出，<img class="inline-scan" src="../../scans/p0230/i002.png" alt="原书行内记号" width="112" height="61" style="width:1.331em;height:auto;vertical-align:-0.024em">阶导数 <img class="inline-scan" src="../../scans/p0230/i003.png" alt="原书行内记号" width="77" height="53" style="width:0.915em;height:auto;vertical-align:0.024em"> 是一个常数，而 <img class="inline-scan" src="../../scans/p0230/i004.png" alt="原书行内记号" width="332" height="81" style="width:3.945em;height:auto;vertical-align:-0.202em">阶导数处处为零。

利用我们前两条规则以及幂的求导规则，我们

[![原书图文，第 205 页](../../scans/p0230/b002.png)](../../scans/p0230/b002.png)

可以微分任意多项式 <a class="formula-context" data-focus="0.48900,0.00000,0.81106,0.98050" href="../../scans/p0230/b002.png" aria-label="在原书图中定位此式">见原式</a> ... <img class="inline-scan" src="../notation/p0230/expr-c22002d5ae8b14.png" alt="原书行内公式" width="247" height="75" style="width:2.935em;height:auto;vertical-align:-0.219em">，得到

[![原书图文，第 205 页](../../scans/p0230/b003.png)](../../scans/p0230/b003.png)

如此继续。

任何有理函数的导数现已可用以下方法求得：

[![原书图文，第 205 页](../../scans/p0230/b004.png)](../../scans/p0230/b004.png)

借助商法则。特别地，我们再次推导出函数 <img class="inline-scan" src="../notation/p0230/m001.png" alt="原书行内记号" width="78" height="56" style="width:0.927em;height:auto;vertical-align:-0.017em"> 的求导公式，其中 <img class="inline-scan" src="../notation/p0230/m002.png" alt="原书行内记号" width="310" height="44" style="width:3.683em;height:auto;vertical-align:-0.041em"> 为负整数。

应用商法则，并结合常数导数等于零的事实，可得结果

[![原书图文，第 205 页](../../scans/p0230/b005.png)](../../scans/p0230/b005.png)

或者，若取 <img class="inline-scan" src="../notation/p0230/m003.png" alt="原书行内记号" width="333" height="57" style="width:3.956em;height:auto;vertical-align:-0.183em">，该式在形式上与 <img class="inline-scan" src="../../scans/p0230/i005.png" alt="原书行内记号" width="39" height="41" style="width:0.463em;height:auto;vertical-align:-0.012em"> 取正值时的结果一致，也与前述 <img class="inline-scan" src="../notation/p0230/m004.png" alt="原书行内记号" width="290" height="87" style="width:3.446em;height:auto;vertical-align:-0.289em"> <img class="inline-scan" src="../notation/p0230/m005.png" alt="原书行内记号" width="57" height="44" style="width:0.691em;height:auto;vertical-align:-0.053em"> 中给出的结果一致。三角函数的导数 对于三角函数 <img class="inline-scan" src="../notation/p0230/m007.png" alt="原书行内记号" width="162" height="64" style="width:1.925em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0230/m008.png" alt="原书行内记号" width="178" height="46" style="width:2.115em;height:auto;vertical-align:-0.016em">，我们已得到 <img class="inline-scan" src="../notation/p0230/m009.png" alt="原书行内记号" width="269" height="86" style="width:3.196em;height:auto;vertical-align:-0.289em"> 导数公式。

[![原书图文，第 205 页](../../scans/p0230/b006.png)](../../scans/p0230/b006.png)

<a id="page-231"></a>

## 第 206 页

[原始扫描页](../../scans/p0231.png)

利用商的求导法则，现在可以求下列函数的导数：

[![正切和余切的商式](../scans/zh-edited/231-tan-cot.png)](../scans/zh-edited/231-tan-cot.png)

按这个法则，第一个函数的导数为

[![用商的法则求正切的导数](../scans/zh-edited/231-tan-quotient.png)](../scans/zh-edited/231-tan-quotient.png)

所以

[![正切的求导公式](../scans/zh-edited/231-tan-derivative.png)](../scans/zh-edited/231-tan-derivative.png)

同理可得

[![余切的求导公式](../scans/zh-edited/231-cot-derivative.png)](../scans/zh-edited/231-cot-derivative.png)

与 sin <i>x</i>、cos <i>x</i>、tan <i>x</i> 和 cot <i>x</i> 的求导公式相对应，有下列积分公式。

[![四个三角函数积分公式](../scans/zh-edited/231-integrals.png)](../scans/zh-edited/231-integrals.png)

根据[第 2.9 节第 190 页](chapter-02.md#page-215)的基本公式，由这些等式就能算出任意给定上下限之间的定积分。唯一的限制是，使用后两个公式时，积分区间不能包含被积函数的不连续点：对倒数第二个公式，要避开 π/2 的奇数倍；对最后一个公式，要避开 π/2 的偶数倍。例如，

[![余弦函数在区间上的定积分](../scans/zh-edited/231-definite.png)](../scans/zh-edited/231-definite.png)

### 3.2 反函数的导数 {#chapter-03-s3}

#### a. 一般公式

我们在[第 45 页](chapter-01.md#page-70)已经看到，连续函数 <i>y</i> = <i>f</i>(<i>x</i>) 在它单调的每个区间上都有连续的反函数。确切地说：

**若连续函数 <i>y</i> = <i>f</i>(<i>x</i>) 在区间 <i>a</i> ≤ <i>x</i> ≤ <i>b</i> 上单调，且 <i>f</i>(<i>a</i>) = α、<i>f</i>(<i>b</i>) = β，那么 <i>f</i> 有反函数，并且这个反函数在 α 和 β 之间的区间上既连续又单调。**

如[第 177 页](chapter-02.md#page-202)所指出的，导数的符号提供了一种简单的判别方法，可以确定函数何时单调，从而何时有反函数。可微函数是连续的，而它单调的条件是

<a id="page-232"></a>

## 第 207 页

[原始扫描页](../../scans/p0232.png)

在区间 <img class="inline-scan" src="../../scans/p0232/i001.png" alt="原书行内记号" width="384" height="83" style="width:4.518em;height:auto;vertical-align:-0.224em"> 上递增，即导数大于零；在区间上单调递减，对于 <img class="inline-scan" src="../../scans/p0232/i002.png" alt="原书行内记号" width="396" height="82" style="width:4.659em;height:auto;vertical-align:-0.200em"> 处处小于零。

我们现在将通过证明如下定理来刻画反函数的导数。

定理。若函数 <img class="inline-scan" src="../../scans/p0232/i004.png" alt="原书行内记号" width="301" height="79" style="width:3.724em;height:auto;vertical-align:-0.198em"> 在区间内可微，则

[![原书图文，第 207 页](../../scans/p0232/b001.png)](../../scans/p0232/b001.png)

a &lt; x &lt; b 内可微，且在整个区间上始终有 f′(x) &gt; 0 或始终有 f′(x) &lt; 0，那么反函数 x = φ(y) 在它的定义区间内部的每一点也都有导数。函数 y = f(x) 和它的反函数 x = φ(y) 的导数满足关系 f′(x) · φ′(y) = 1

[![原书图文，第 207 页](../../scans/p0232/b002.png)](../../scans/p0232/b002.png)

对应的值 <img class="inline-scan" src="../notation/p0232/m007.png" alt="原书行内记号" width="146" height="60" style="width:1.806em;height:auto;vertical-align:-0.228em"> 此关系亦可写成如下形式

[![原书图文，第 207 页](../../scans/p0232/b003.png)](../../scans/p0232/b003.png)

上述公式再次说明了莱布尼茨记号的适用性：符号商 <img class="inline-scan" src="../../scans/p0232/i015.png" alt="原书行内记号" width="192" height="83" style="width:2.259em;height:auto;vertical-align:-0.212em"> 在公式中可像真正的分数一样处理。

证明。该定理的证明是简单的。将导数写为差商的极限，我们有

[![原书图文，第 207 页](../../scans/p0232/b004.png)](../../scans/p0232/b004.png)

其中 <img class="inline-scan" src="../notation/p0232/expr-51a9ed8a4bebbe.png" alt="原书行内公式" width="43" height="42" style="width:0.506em;height:auto;vertical-align:-0.005em">、<img class="inline-scan" src="../notation/p0232/expr-1dd49edb7e24b0.png" alt="原书行内公式" width="325" height="80" style="width:3.824em;height:auto;vertical-align:-0.205em">、<img class="inline-scan" src="../notation/p0232/expr-3f5112ca7e8a1b.png" alt="原书行内公式" width="69" height="59" style="width:0.812em;height:auto;vertical-align:-0.205em"> 和 <a class="formula-context" data-focus="0.48581,0.70330,0.61072,0.99809" href="../../scans/p0232/b004.png" aria-label="在原书图中定位此式">见原式</a> 分别对应 <img class="inline-scan" src="../notation/p0232/expr-8032ee64a7da25.png" alt="原书行内公式" width="236" height="66" style="width:2.776em;height:auto;vertical-align:-0.028em"> 的对应值对。根据假设，这些极限值中的第一个不等于零。由于连续性 <img class="inline-scan" src="../notation/p0232/m008.png" alt="原书行内记号" width="389" height="82" style="width:4.576em;height:auto;vertical-align:-0.228em"> 和 <img class="inline-scan" src="../notation/p0232/m009.png" alt="原书行内记号" width="334" height="86" style="width:3.929em;height:auto;vertical-align:-0.240em">，关系 <img class="inline-scan" src="../notation/p0232/m010.png" alt="原书行内记号" width="236" height="60" style="width:2.776em;height:auto;vertical-align:-0.205em"> 与 <img class="inline-scan" src="../notation/p0232/m011.png" alt="原书行内记号" width="236" height="60" style="width:2.776em;height:auto;vertical-align:-0.205em"> 是等价的。因此，极限

[![原书图文，第 207 页](../../scans/p0232/b005.png)](../../scans/p0232/b005.png)

存在且等于 <img class="inline-scan" src="../notation/p0232/m012.png" alt="原书行内记号" width="252" height="90" style="width:2.965em;height:auto;vertical-align:-0.287em">。另一方面，右侧的极限值按定义是反函数的导数 <img class="inline-scan" src="../../scans/p0232/i017.png" alt="原书行内记号" width="163" height="85" style="width:1.918em;height:auto;vertical-align:-0.224em">。

[![原书图文，第 207 页](../../scans/p0232/b006.png)](../../scans/p0232/b006.png)

函数 <img class="inline-scan" src="../notation/p0232/m013.png" alt="原书行内记号" width="164" height="86" style="width:1.929em;height:auto;vertical-align:-0.252em"> 且我们的公式得证。

公式的简单几何意义在……中清晰地展现出来。

[![原书图文，第 207 页](../../scans/p0232/b007.png)](../../scans/p0232/b007.png)

图 <img class="inline-scan" src="../notation/p0232/m014.png" alt="原书行内记号" width="121" height="64" style="width:1.424em;height:auto;vertical-align:-0.027em">曲线 <img class="inline-scan" src="../notation/p0232/m015.png" alt="原书行内记号" width="302" height="87" style="width:3.553em;height:auto;vertical-align:-0.274em"> 或 <img class="inline-scan" src="../notation/p0232/m016.png" alt="原书行内记号" width="312" height="87" style="width:3.671em;height:auto;vertical-align:-0.227em"> 的切线与正 <i>x</i> 轴成角 <img class="inline-scan" src="../notation/p0232/m017.png" alt="原书行内记号" width="44" height="42" style="width:0.518em;height:auto;vertical-align:-0.004em">，与正 <i>y</i> 轴成角 <img class="inline-scan" src="../../scans/p0232/i020.png" alt="原书行内记号" width="44" height="82" style="width:0.518em;height:auto;vertical-align:-0.200em">；从函数导数的几何意义作为切线斜率来看

[![原书图文，第 207 页](../../scans/p0232/b008.png)](../../scans/p0232/b008.png)

由于角 <img class="inline-scan" src="../notation/p0232/m018.png" alt="原书行内记号" width="43" height="41" style="width:0.506em;height:auto;vertical-align:-0.016em"> 与 <img class="inline-scan" src="../notation/p0232/m019.png" alt="原书行内记号" width="46" height="84" style="width:0.541em;height:auto;vertical-align:-0.227em"> 之和为 <img class="inline-scan" src="../notation/p0232/m020.png" alt="原书行内记号" width="734" height="85" style="width:8.635em;height:auto;vertical-align:-0.227em">，且该关系式恰等价于我们的求导公式。

<a id="page-233"></a>

## 第 208 页

[原始扫描页](../../scans/p0233.png)

[![原书图文，第 208 页](../../scans/p0233/b001.png)](../../scans/p0233/b001.png)

图 3.1　反函数的求导。

临界点。迄今为止，我们明确假设 <img class="inline-scan" src="../notation/p0233/m001.png" alt="原书行内记号" width="343" height="84" style="width:3.996em;height:auto;vertical-align:-0.226em"> 或

[![原书图文，第 208 页](../../scans/p0233/b002.png)](../../scans/p0233/b002.png)

<img class="inline-scan" src="../notation/p0233/expr-bbf4753705e4d6.png" alt="原书行内公式" width="366" height="85" style="width:4.264em;height:auto;vertical-align:-0.238em"> 即，<img class="inline-scan" src="../notation/p0233/expr-990d4aea3a8037.png" alt="原书行内公式" width="176" height="84" style="width:2.050em;height:auto;vertical-align:-0.226em"> 从不为零。那么，如果 <img class="inline-scan" src="../notation/p0233/m002.png" alt="原书行内记号" width="384" height="90" style="width:4.474em;height:auto;vertical-align:-0.296em"> 成立，会发生什么情况？如果在某区间内处处有 <img class="inline-scan" src="../notation/p0233/m003.png" alt="原书行内记号" width="341" height="89" style="width:3.973em;height:auto;vertical-align:-0.284em">，则 <img class="inline-scan" src="../notation/p0233/m004.png" alt="原书行内记号" width="62" height="87" style="width:0.722em;height:auto;vertical-align:-0.284em"> 在该区间内为常数，因此没有反函数，因为区间内 <img class="inline-scan" src="../notation/p0233/m005.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.005em"> 的每一个值都对应着 <img class="inline-scan" src="../../scans/p0233/i002.png" alt="原书行内记号" width="43" height="57" style="width:0.501em;height:auto;vertical-align:-0.163em"> 的同一个值。如果 <img class="inline-scan" src="../notation/p0233/m006.png" alt="原书行内记号" width="341" height="89" style="width:3.973em;height:auto;vertical-align:-0.284em"> 仅在孤立的“临界”点成立（且假设 f'ex) 连续），那么根据通过这些点时 <img class="inline-scan" src="../../scans/p0233/i008.png" alt="原书行内记号" width="171" height="89" style="width:1.992em;height:auto;vertical-align:-0.291em"> 是否改变符号，可分为两种情况。在第一类情形中，该点将一个函数单调递增的点与另一个函数单调递减的点分隔开来。在这样的点的邻域内，不存在单值反函数。在第二种情形中，导数为零并不与函数的单调性相矛盾 <img class="inline-scan" src="../../scans/p0233/i010.png" alt="原书行内记号" width="323" height="79" style="width:3.763em;height:auto;vertical-align:-0.186em">，因此存在单值反函数。然而，反函数在该对应点处不再可微；事实上，其导数在此处为无穷大。函数 <img class="inline-scan" src="../notation/p0233/m007.png" alt="原书行内记号" width="236" height="80" style="width:2.750em;height:auto;vertical-align:-0.191em"> 和 <img class="inline-scan" src="../notation/p0233/m008.png" alt="原书行内记号" width="237" height="78" style="width:2.761em;height:auto;vertical-align:-0.168em"> 在点 <img class="inline-scan" src="../../scans/p0233/i012.png" alt="原书行内记号" width="207" height="60" style="width:2.412em;height:auto;vertical-align:0.012em"> 处提供了两种类型的例子。

图 3.2 和图 3.3 说明了两个函数经过原点时的行为，同时表明函数 <img class="inline-scan" src="../notation/p0233/m009.png" alt="原书行内记号" width="236" height="79" style="width:2.750em;height:auto;vertical-align:-0.190em"> 具有单值反函数，而另一个函数

[![原书图文，第 208 页](../../scans/p0233/b004.png)](../../scans/p0233/b004.png)

<img class="inline-scan" src="../notation/p0233/m010.png" alt="原书行内记号" width="236" height="80" style="width:2.750em;height:auto;vertical-align:-0.190em"> 不成立。

<a id="page-234"></a>

## 第 209 页

[原始扫描页](../../scans/p0234.png)

[![图 3.2 与图 3.3](../../scans/p0234/b001.png)](../../scans/p0234/b001.png)

**图 3.2**　抛物线 *y* = *x*²。

**图 3.3**　三次抛物线 *y* = *x*³。

<a id="page-235"></a>

## 第 210 页

[原始扫描页](../../scans/p0235.png)

<img class="inline-scan" src="../../scans/p0235/i001.png" alt="原书行内记号" width="61" height="61" style="width:0.763em;height:auto;vertical-align:0.000em">反幂的 <img class="inline-scan" src="../notation/p0235/m001.png" alt="原书行内记号" width="84" height="79" style="width:1.050em;height:auto;vertical-align:-0.218em"> 次方：第 <img class="inline-scan" src="../notation/p0235/m002.png" alt="原书行内记号" width="115" height="64" style="width:1.438em;height:auto;vertical-align:-0.030em"> 次幂的 <img class="inline-scan" src="../notation/p0235/m003.png" alt="原书行内记号" width="115" height="64" style="width:1.438em;height:auto;vertical-align:-0.043em"> 根。最简单的例子是函数 <img class="inline-scan" src="../notation/p0235/m004.png" alt="原书行内记号" width="246" height="73" style="width:3.012em;height:auto;vertical-align:-0.237em"> 在正整数 <img class="inline-scan" src="../../scans/p0235/i005.png" alt="原书行内记号" width="69" height="55" style="width:0.845em;height:auto;vertical-align:-0.147em"> 时的反函数，首先假设 <img class="inline-scan" src="../../scans/p0235/i006.png" alt="原书行内记号" width="62" height="54" style="width:0.759em;height:auto;vertical-align:-0.171em"> 为正，因此也有

[![原书图文，第 210 页](../../scans/p0235/b001.png)](../../scans/p0235/b001.png)

<img class="inline-scan" src="../notation/p0235/expr-21700c061fb657.png" alt="原书行内公式" width="228" height="77" style="width:2.792em;height:auto;vertical-align:-0.212em"> 在此条件下，<img class="inline-scan" src="../notation/p0235/expr-df84cfb38f2d5c.png" alt="原书行内公式" width="64" height="81" style="width:0.784em;height:auto;vertical-align:-0.212em"> 恒为正，因此对于 <img class="inline-scan" src="../../scans/p0235/i007.png" alt="原书行内记号" width="40" height="57" style="width:0.490em;height:auto;vertical-align:-0.184em"> 的所有正数值，均可构造唯一的反函数。

[![原书图文，第 210 页](../../scans/p0235/b002.png)](../../scans/p0235/b002.png)

该反函数的导数可由上述一般法则立即求得，如下所示：

[![原书图文，第 210 页](../../scans/p0235/b003.png)](../../scans/p0235/b003.png)

如果现在改变记号，再次将自变量记为 <img class="inline-scan" src="../../scans/p0235/i009.png" alt="原书行内记号" width="61" height="55" style="width:0.747em;height:auto;vertical-align:-0.171em">，那么我们可以最终写出

[![原书图文，第 210 页](../../scans/p0235/b004.png)](../../scans/p0235/b004.png)

这与在 [第 164 页](chapter-02.md#page-189)。 页所得的结果一致。对于 <img class="inline-scan" src="../notation/p0235/expr-7b4b7bbf47924e.png" alt="原书行内公式" width="227" height="75" style="width:2.780em;height:auto;vertical-align:-0.163em">，点 <img class="inline-scan" src="../notation/p0235/expr-a4875a45946e04.png" alt="原书行内公式" width="208" height="62" style="width:2.547em;height:auto;vertical-align:-0.016em"> 需要特殊考虑。如果 <img class="inline-scan" src="../notation/p0235/expr-db5889c00b547a.png" alt="原书行内公式" width="45" height="42" style="width:0.551em;height:auto;vertical-align:0.008em"> 从正值趋于零，那么 <img class="inline-scan" src="../../scans/p0235/i010.png" alt="原书行内记号" width="334" height="82" style="width:4.090em;height:auto;vertical-align:-0.245em"> 显然会趋于无穷大；这与下述事实相符：对于

[![原书图文，第 210 页](../../scans/p0235/b005.png)](../../scans/p0235/b005.png)

<img class="inline-scan" src="../notation/p0235/expr-84abbea5b64772.png" alt="原书行内公式" width="199" height="70" style="width:2.437em;height:auto;vertical-align:-0.126em"> 第 <img class="inline-scan" src="../notation/p0235/expr-2f596c0f1e5a41.png" alt="原书行内公式" width="115" height="63" style="width:1.408em;height:auto;vertical-align:-0.028em"> 次幂 <img class="inline-scan" src="../notation/p0235/expr-bd9911d193dc4e.png" alt="原书行内公式" width="353" height="83" style="width:4.322em;height:auto;vertical-align:-0.237em"> 的导数在原点处为零。几何上，这意味着当 <img class="inline-scan" src="../notation/p0235/expr-a51ba1eec2f7a8.png" alt="原书行内公式" width="200" height="71" style="width:2.449em;height:auto;vertical-align:-0.151em"> 时，曲线 <img class="inline-scan" src="../notation/p0235/expr-9143c12a2515d3.png" alt="原书行内公式" width="299" height="82" style="width:3.661em;height:auto;vertical-align:-0.224em"> 在原点处与 <i>y</i> 轴相切 <img class="inline-scan" src="../notation/p0235/m007.png" alt="原书行内记号" width="109" height="80" style="width:1.335em;height:auto;vertical-align:-0.212em"> 图 <img class="inline-scan" src="../notation/p0235/m008.png" alt="原书行内记号" width="406" height="86" style="width:4.971em;height:auto;vertical-align:-0.310em">。

[![原书图文，第 210 页](../../scans/p0235/b006.png)](../../scans/p0235/b006.png)

应当指出，当 <img class="inline-scan" src="../notation/p0235/expr-f898fb3ec8960a.png" alt="原书行内公式" width="42" height="43" style="width:0.514em;height:auto;vertical-align:-0.016em"> 为奇数时，假设 <img class="inline-scan" src="../notation/p0235/expr-f86226bdd998ad.png" alt="原书行内公式" width="210" height="71" style="width:2.571em;height:auto;vertical-align:-0.114em"> 可以省略，此时函数 <img class="inline-scan" src="../../scans/p0235/i013.png" alt="原书行内记号" width="243" height="72" style="width:2.976em;height:auto;vertical-align:-0.208em"> 是单调的，并在整个实数域上具有反函数。公式

[![原书图文，第 210 页](../../scans/p0235/b007.png)](../../scans/p0235/b007.png)

对于 <img class="inline-scan" src="../../scans/p0235/i014.png" alt="原书行内记号" width="60" height="56" style="width:0.735em;height:auto;vertical-align:-0.196em"> 的负值，上述结论依然成立；但对于 <img class="inline-scan" src="../../scans/p0235/i015.png" alt="原书行内记号" width="497" height="74" style="width:6.086em;height:auto;vertical-align:-0.159em">，我们有 <img class="inline-scan" src="../../scans/p0235/i016.png" alt="原书行内记号" width="466" height="82" style="width:5.701em;height:auto;vertical-align:-0.245em">，这对应于反函数在点 <img class="inline-scan" src="../../scans/p0235/i018.png" alt="原书行内记号" width="226" height="74" style="width:2.767em;height:auto;vertical-align:-0.196em"> 处的无穷大导数 <img class="inline-scan" src="../../scans/p0235/i017.png" alt="原书行内记号" width="189" height="83" style="width:2.312em;height:auto;vertical-align:-0.232em">。

[![原书图文，第 210 页](../../scans/p0235/b008.png)](../../scans/p0235/b008.png)

<img class="inline-scan" src="../notation/p0235/m009.png" alt="原书行内记号" width="56" height="42" style="width:0.700em;height:auto;vertical-align:-0.043em"> 反三角函数 <img class="inline-scan" src="../notation/p0235/m010.png" alt="原书行内记号" width="959" height="64" style="width:11.988em;height:auto;vertical-align:-0.043em"> 为了构造三角函数的反函数，我们再次

[![原书图文，第 210 页](../../scans/p0235/b009.png)](../../scans/p0235/b009.png)

考虑 <img class="inline-scan" src="../notation/p0235/m011.png" alt="原书行内记号" width="643" height="76" style="width:7.873em;height:auto;vertical-align:-0.200em"> 和 <img class="inline-scan" src="../notation/p0235/m012.png" alt="原书行内记号" width="190" height="56" style="width:2.327em;height:auto;vertical-align:-0.041em"> 的图像。从图 <img class="inline-scan" src="../notation/p0235/m013.png" alt="原书行内记号" width="354" height="86" style="width:4.335em;height:auto;vertical-align:-0.322em"> 和 <img class="inline-scan" src="../notation/p0235/m014.png" alt="原书行内记号" width="371" height="85" style="width:4.543em;height:auto;vertical-align:-0.310em"> 中我们立刻看到，对于这些函数中的每一个，

[![原书图文，第 210 页](../../scans/p0235/b010.png)](../../scans/p0235/b010.png)

<img class="inline-scan" src="../../scans/p0235/i020.png" alt="原书行内记号" width="19" height="29" style="width:0.265em;height:auto;vertical-align:0.279em"> 图示将有助于读者克服在讨论反函数的“多值性”时固有的轻微困难。

<a id="page-236"></a>

## 第 211 页

[原始扫描页](../../scans/p0236.png)

若要谈论唯一的反函数，则必须选取一个确定的区间；因为若不然，与 <img class="inline-scan" src="../notation/p0236/m001.png" alt="原书行内记号" width="206" height="58" style="width:2.400em;height:auto;vertical-align:-0.190em"> 平行的 <i>x</i> 轴将曲线切割出无数个点，或者根本没有切割点。

反正弦与反余弦 例如，对于函数 <img class="inline-scan" src="../notation/p0236/m003.png" alt="原书行内记号" width="352" height="79" style="width:4.101em;height:auto;vertical-align:-0.226em">（见图 <img class="inline-scan" src="../notation/p0236/m004.png" alt="原书行内记号" width="153" height="80" style="width:1.783em;height:auto;vertical-align:-0.214em">），其导数

[![原书图文，第 211 页](../../scans/p0236/b001.png)](../../scans/p0236/b001.png)

<img class="inline-scan" src="../notation/p0236/expr-393384d6e9ca36.png" alt="原书行内公式" width="370" height="83" style="width:4.311em;height:auto;vertical-align:-0.203em"> 在区间 <img class="inline-scan" src="../notation/p0236/expr-517d0ae69d50fd.png" alt="原书行内公式" width="620" height="87" style="width:7.223em;height:auto;vertical-align:-0.249em"> 内为正；在此区间内，<img class="inline-scan" src="../notation/p0236/m005.png" alt="原书行内记号" width="335" height="79" style="width:3.903em;height:auto;vertical-align:-0.214em"> 具有反函数，我们将其记为！

图 3.4　y = sin x 的图像，实线表示主值所对应的部分。

（读 <img class="inline-scan" src="../notation/p0236/m008.png" alt="原书行内记号" width="109" height="45" style="width:1.270em;height:auto;vertical-align:-0.039em"> 正弦 <img class="inline-scan" src="../notation/p0236/m009.png" alt="原书行内记号" width="73" height="61" style="width:0.850em;height:auto;vertical-align:-0.202em">，这意味着正弦值为 <img class="inline-scan" src="../../scans/p0236/i008.png" alt="原书行内记号" width="89" height="78" style="width:1.037em;height:auto;vertical-align:-0.198em"> 的角）该函数从 <img class="inline-scan" src="../notation/p0236/m010.png" alt="原书行内记号" width="190" height="86" style="width:2.214em;height:auto;vertical-align:-0.225em"> 到 <img class="inline-scan" src="../notation/p0236/m011.png" alt="原书行内记号" width="190" height="85" style="width:2.214em;height:auto;vertical-align:-0.237em"> 随 <img class="inline-scan" src="../notation/p0236/m012.png" alt="原书行内记号" width="44" height="61" style="width:0.513em;height:auto;vertical-align:-0.202em"> 单调递增。

[![原书图文，第 211 页](../../scans/p0236/b002.png)](../../scans/p0236/b002.png)

遍历从 <img class="inline-scan" src="../notation/p0236/expr-553fc6161da991.png" alt="原书行内公式" width="105" height="61" style="width:1.223em;height:auto;vertical-align:-0.005em"> 到 <img class="inline-scan" src="../notation/p0236/expr-beb9236d1a0227.png" alt="原书行内公式" width="131" height="72" style="width:1.526em;height:auto;vertical-align:-0.121em"> 的区间。若我们想强调在此特定区间内考虑的是正弦的逆函数，则称正弦的 <img class="inline-scan" src="../../scans/p0236/i010.png" alt="原书行内记号" width="107" height="43" style="width:1.247em;height:auto;vertical-align:-0.012em"> 弧的主值。对于其他区间

[![原书图文，第 211 页](../../scans/p0236/b003.png)](../../scans/p0236/b003.png)

其中 <img class="inline-scan" src="../notation/p0236/expr-0b5af6329ed48d.png" alt="原书行内公式" width="162" height="65" style="width:1.887em;height:auto;vertical-align:-0.039em"> 是单调的，例如，在区间 <img class="inline-scan" src="../notation/p0236/expr-27a768fecc294a.png" alt="原书行内公式" width="661" height="85" style="width:7.701em;height:auto;vertical-align:-0.225em"> 内，我们得到 <img class="inline-scan" src="../../scans/p0236/i011.png" alt="原书行内记号" width="107" height="43" style="width:1.247em;height:auto;vertical-align:-0.012em"> 正弦函数的另一个反函数或“分支”；若不确切地规定反函数值应所在的区间，符号 <img class="inline-scan" src="../../scans/p0236/i012.png" alt="原书行内记号" width="106" height="43" style="width:1.235em;height:auto;vertical-align:-0.012em"> 正弦就不表示一个确定的函数，而是事实上表示无限多个值。²

[![原书图文，第 211 页](../../scans/p0236/b004.png)](../../scans/p0236/b004.png)

反正弦函数 <img class="inline-scan" src="../notation/p0236/m013.png" alt="原书行内记号" width="308" height="78" style="width:3.588em;height:auto;vertical-align:-0.180em"> 的多值性可由下述陈述描述：对于正弦函数的每一个值 <img class="inline-scan" src="../../scans/p0236/i014.png" alt="原书行内记号" width="42" height="57" style="width:0.489em;height:auto;vertical-align:-0.186em">，不仅对应一个特定的角 <img class="inline-scan" src="../../scans/p0236/i015.png" alt="原书行内记号" width="41" height="40" style="width:0.478em;height:auto;vertical-align:0.023em">。

[![原书图文，第 211 页](../../scans/p0236/b005.png)](../../scans/p0236/b005.png)

但还包括任何形如 <img class="inline-scan" src="../notation/p0236/expr-d0961196d707ff.png" alt="原书行内公式" width="305" height="72" style="width:3.553em;height:auto;vertical-align:-0.110em"> 或 <img class="inline-scan" src="../notation/p0236/expr-a6242dce93d852.png" alt="原书行内公式" width="545" height="81" style="width:6.350em;height:auto;vertical-align:-0.203em"> 的角，其中 <img class="inline-scan" src="../notation/p0236/expr-a89467032dd02d.png" alt="原书行内公式" width="48" height="64" style="width:0.559em;height:auto;vertical-align:-0.016em"> 为任意整数 <img class="inline-scan" src="../notation/p0236/m014.png" alt="原书行内记号" width="111" height="81" style="width:1.293em;height:auto;vertical-align:-0.191em"> 图 <img class="inline-scan" src="../notation/p0236/m015.png" alt="原书行内记号" width="154" height="79" style="width:1.794em;height:auto;vertical-align:-0.180em">。

[![原书图文，第 211 页](../../scans/p0236/b006.png)](../../scans/p0236/b006.png)

<img class="inline-scan" src="../../scans/p0236/i017.png" alt="原书行内记号" width="21" height="30" style="width:0.290em;height:auto;vertical-align:0.276em">符号记法<img class="inline-scan" src="../../scans/p0236/i018.png" alt="原书行内记号" width="338" height="63" style="width:4.662em;height:auto;vertical-align:-0.152em">也用于不存在与倒数函数混淆危险的地方<img class="inline-scan" src="../../scans/p0236/i019.png" alt="原书行内记号" width="206" height="66" style="width:2.841em;height:auto;vertical-align:-0.166em"><img class="inline-scan" src="../../scans/p0236/i020.png" alt="原书行内记号" width="21" height="30" style="width:0.290em;height:auto;vertical-align:0.290em">有时松散地称为多值函数。

<a id="page-237"></a>

## 第 212 页

[原始扫描页](../../scans/p0237.png)

[![原书图文，第 212 页](../../scans/p0237/b001.png)](../../scans/p0237/b001.png)

图 3.5　y = arc sin x 的图像，实线表示主值所对应的部分。

函数 <img class="inline-scan" src="../../scans/p0237/i001.png" alt="原书行内记号" width="458" height="76" style="width:5.442em;height:auto;vertical-align:-0.178em"> 的导数可由 <img class="inline-scan" src="../../scans/p0237/i002.png" alt="原书行内记号" width="239" height="85" style="width:2.840em;height:auto;vertical-align:-0.285em"> 如下求得：

[![原书图文，第 212 页](../../scans/p0237/b002.png)](../../scans/p0237/b002.png)

若仅局限于……，则取平方根为正。

[![原书图文，第 212 页](../../scans/p0237/b003.png)](../../scans/p0237/b003.png)

至第一个提及的区间，即 <img class="inline-scan" src="../notation/p0237/expr-a7788594c3ae99.png" alt="原书行内公式" width="647" height="84" style="width:7.687em;height:auto;vertical-align:-0.195em">。最后，我们将独立变量的名称从 <img class="inline-scan" src="../notation/p0237/m003.png" alt="原书行内记号" width="43" height="59" style="width:0.511em;height:auto;vertical-align:-0.207em"> 改为常用的 <img class="inline-scan" src="../notation/p0237/m004.png" alt="原书行内记号" width="42" height="40" style="width:0.499em;height:auto;vertical-align:0.019em">（图 <img class="inline-scan" src="../notation/p0237/m005.png" alt="原书行内记号" width="159" height="79" style="width:1.889em;height:auto;vertical-align:-0.207em">），此时 <img class="inline-scan" src="../notation/p0237/m006.png" alt="原书行内记号" width="323" height="65" style="width:3.838em;height:auto;vertical-align:-0.029em"> 的导数为

[![原书图文，第 212 页](../../scans/p0237/b004.png)](../../scans/p0237/b004.png)

如果相反，我们选择了对应于将 <img class="inline-scan" src="../notation/p0237/m007.png" alt="原书行内记号" width="183" height="54" style="width:2.553em;height:auto;vertical-align:-0.074em"> 代入 <img class="inline-scan" src="../notation/p0237/m008.png" alt="原书行内记号" width="56" height="48" style="width:0.781em;height:auto;vertical-align:-0.158em"> 的区间 <img class="inline-scan" src="../notation/p0237/expr-124cae10d820da.png" alt="原书行内公式" width="496" height="67" style="width:6.921em;height:auto;vertical-align:-0.186em">，那么我们就必须使用负平方根，因为在此区间内 <img class="inline-scan" src="../notation/p0237/m009.png" alt="原书行内记号" width="151" height="39" style="width:2.107em;height:auto;vertical-align:-0.032em"> 为负。

<a id="page-238"></a>

## 第 213 页

[原始扫描页](../../scans/p0238.png)

由……表示

[![原书图文，第 213 页](../../scans/p0238/b001.png)](../../scans/p0238/b001.png)

此处假定 <img class="inline-scan" src="../notation/p0238/m001.png" alt="原书行内记号" width="110" height="47" style="width:1.282em;height:auto;vertical-align:-0.028em"> 的正弦为其主值，介于 <img class="inline-scan" src="../notation/p0238/m002.png" alt="原书行内记号" width="193" height="85" style="width:2.249em;height:auto;vertical-align:-0.226em"> 与 <img class="inline-scan" src="../notation/p0238/m003.png" alt="原书行内记号" width="213" height="86" style="width:2.482em;height:auto;vertical-align:-0.226em"> 之间，且平方根符号取正号。

图 3.6　y = arc cos x 的图像，实线表示主值所对应的部分。

对于函数 <img class="inline-scan" src="../../scans/p0238/i001.png" alt="原书行内记号" width="362" height="57" style="width:4.217em;height:auto;vertical-align:-0.175em"> 的反函数，在再次交换名称 <img class="inline-scan" src="../notation/p0238/m006.png" alt="原书行内记号" width="43" height="42" style="width:0.501em;height:auto;vertical-align:-0.005em"> 与 <img class="inline-scan" src="../notation/p0238/m007.png" alt="原书行内记号" width="68" height="80" style="width:0.792em;height:auto;vertical-align:-0.203em"> 后，由 <img class="inline-scan" src="../notation/p0238/m008.png" alt="原书行内记号" width="346" height="58" style="width:4.031em;height:auto;vertical-align:-0.168em"> 得到公式

[![原书图文，第 213 页](../../scans/p0238/b002.png)](../../scans/p0238/b002.png)

以完全相同的方式。此处，若 <img class="inline-scan" src="../../scans/p0238/i003.png" alt="原书行内记号" width="302" height="44" style="width:3.518em;height:auto;vertical-align:-0.035em"> 的取值介于 <img class="inline-scan" src="../notation/p0238/m009.png" alt="原书行内记号" width="42" height="62" style="width:0.489em;height:auto;vertical-align:-0.004em"> 与 <img class="inline-scan" src="../notation/p0238/m010.png" alt="原书行内记号" width="52" height="38" style="width:0.606em;height:auto;vertical-align:-0.004em"> 之间，则取根号的负号（并非如……）

[![原书图文，第 213 页](../../scans/p0238/b003.png)](../../scans/p0238/b003.png)

<img class="inline-scan" src="../notation/p0238/m011.png" alt="原书行内记号" width="317" height="77" style="width:3.693em;height:auto;vertical-align:-0.190em"> 介于 <img class="inline-scan" src="../notation/p0238/m012.png" alt="原书行内记号" width="189" height="84" style="width:2.202em;height:auto;vertical-align:-0.214em"> 与 <img class="inline-scan" src="../notation/p0238/m013.png" alt="原书行内记号" width="351" height="84" style="width:4.089em;height:auto;vertical-align:-0.202em"> 之间的情况，见图 <img class="inline-scan" src="../notation/p0238/m014.png" alt="原书行内记号" width="150" height="80" style="width:1.748em;height:auto;vertical-align:-0.190em">。

<a id="page-239"></a>

## 第 214 页

[原始扫描页](../../scans/p0239.png)

在趋近端点时，导数变为无穷大。

[![原书图文，第 214 页](../../scans/p0239/b001.png)](../../scans/p0239/b001.png)

<img class="inline-scan" src="../notation/p0239/m001.png" alt="原书行内记号" width="284" height="63" style="width:3.277em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0239/m002.png" alt="原书行内记号" width="311" height="77" style="width:3.588em;height:auto;vertical-align:-0.178em"> 对应于反正弦函数和反余弦函数的图像在这些点处具有垂直切线这一事实。

反正切与余切 我们处理正切和余切的反函数，在

[![原书图文，第 214 页](../../scans/p0239/b002.png)](../../scans/p0239/b002.png)

函数 <img class="inline-scan" src="../notation/p0239/m003.png" alt="原书行内记号" width="367" height="70" style="width:4.235em;height:auto;vertical-align:-0.211em"> 具有处处类似的性质，其正导数 <img class="inline-scan" src="../notation/p0239/expr-f478cdbd7f65cb.png" alt="原书行内公式" width="266" height="87" style="width:3.069em;height:auto;vertical-align:-0.235em"> 在 <a class="formula-context" data-focus="0.46120,0.04426,0.66626,0.09221" href="../../scans/p0239/b002.png" aria-label="在原书图中定位此式">见原式</a> 上存在唯一的反函数。图 3.7 展示了 <a class="formula-context" data-focus="0.34964,0.95277,0.50353,0.99380" href="../../scans/p0239/b002.png" aria-label="在原书图中定位此式">见原式</a> 的图像（实线表示主值）。

在区间 <img class="inline-scan" src="../../scans/p0239/i001.png" alt="原书行内记号" width="618" height="83" style="width:7.131em;height:auto;vertical-align:-0.173em"> 内，我们称此反函数为（主支）<img class="inline-scan" src="../notation/p0239/m004.png" alt="原书行内记号" width="492" height="71" style="width:5.677em;height:auto;vertical-align:-0.166em">。从图 <img class="inline-scan" src="../notation/p0239/m005.png" alt="原书行内记号" width="101" height="64" style="width:1.165em;height:auto;vertical-align:-0.062em"> 中我们当即看到，

[![原书图文，第 214 页](../../scans/p0239/b003.png)](../../scans/p0239/b003.png)

对于每一个 <img class="inline-scan" src="../notation/p0239/expr-ba8ae89be33ae9.png" alt="原书行内公式" width="44" height="41" style="width:0.508em;height:auto;vertical-align:0.018em">，我们本可以代替 <img class="inline-scan" src="../notation/p0239/expr-8696cbb120b9e5.png" alt="原书行内公式" width="44" height="59" style="width:0.508em;height:auto;vertical-align:-0.189em"> 选择 <img class="inline-scan" src="../notation/p0239/expr-1f25e7599b6ad0.png" alt="原书行内公式" width="266" height="78" style="width:3.069em;height:auto;vertical-align:-0.212em"> 中的任何一个值（其中 <img class="inline-scan" src="../notation/p0239/m006.png" alt="原书行内记号" width="47" height="64" style="width:0.542em;height:auto;vertical-align:-0.039em"> 为整数）。同样，函数 <img class="inline-scan" src="../notation/p0239/m007.png" alt="原书行内记号" width="341" height="70" style="width:3.935em;height:auto;vertical-align:-0.212em"> 具有反函数 <img class="inline-scan" src="../notation/p0239/m008.png" alt="原书行内记号" width="473" height="70" style="width:5.458em;height:auto;vertical-align:-0.201em">，若要求其值落在从 <img class="inline-scan" src="../notation/p0239/m009.png" alt="原书行内记号" width="43" height="63" style="width:0.496em;height:auto;vertical-align:0.007em"> 到 <img class="inline-scan" src="../notation/p0239/m010.png" alt="原书行内记号" width="78" height="57" style="width:0.900em;height:auto;vertical-align:-0.132em"> 的区间内，则该反函数是唯一的；否则，<img class="inline-scan" src="../../scans/p0239/i015.png" alt="原书行内记号" width="302" height="55" style="width:3.485em;height:auto;vertical-align:-0.023em"> 的多值性与 <img class="inline-scan" src="../../scans/p0239/i016.png" alt="原书行内记号" width="322" height="55" style="width:3.715em;height:auto;vertical-align:-0.012em"> 相同。微分公式如下：

[![原书图文，第 214 页](../../scans/p0239/b004.png)](../../scans/p0239/b004.png)

<a id="page-240"></a>

## 第 215 页

[原始扫描页](../../scans/p0240.png)

或者最后，如果再次将自变量记为 <img class="inline-scan" src="../../scans/p0240/i001.png" alt="原书行内记号" width="63" height="55" style="width:0.756em;height:auto;vertical-align:-0.168em">，

[![原书图文，第 215 页](../../scans/p0240/b001.png)](../../scans/p0240/b001.png)

#### d. 相应的积分公式

用不定积分来表示，刚才导出的公式可以写成如下形式。

[![原书图文，第 215 页](../../scans/p0240/b002.png)](../../scans/p0240/b002.png)

虽然每行中的两个公式通过相同的不定积分表达了不同的函数，但它们并不矛盾。事实上，它们说明了我们要早些时候学到的内容（参见第 <img class="inline-scan" src="../../scans/p0240/i003.png" alt="原书行内记号" width="147" height="78" style="width:1.764em;height:auto;vertical-align:-0.216em"> 节）：所有同一函数的不定积分仅相差常数；在此，这些常数是 <img class="inline-scan" src="../notation/p0240/expr-3861bdc4a95934.png" alt="原书行内公式" width="117" height="83" style="width:1.404em;height:auto;vertical-align:-0.221em">，因为 <a class="formula-context" data-focus="0.43079,0.00000,0.98672,0.49385" href="../../scans/p0240/b003.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书图文，第 215 页](../../scans/p0240/b003.png)](../../scans/p0240/b003.png)

不定积分的公式可立即用于计算定积分，正如 [第 143 页](chapter-02.md#page-168)。 中所见。特别是，

[![原书图文，第 215 页](../../scans/p0240/b004.png)](../../scans/p0240/b004.png)

如果我们设定 <img class="inline-scan" src="../notation/p0240/m001.png" alt="原书行内记号" width="456" height="76" style="width:5.467em;height:auto;vertical-align:-0.161em">，并回顾 <img class="inline-scan" src="../notation/p0240/m002.png" alt="原书行内记号" width="342" height="62" style="width:4.100em;height:auto;vertical-align:-0.017em"> 和 <img class="inline-scan" src="../notation/p0240/m003.png" alt="原书行内记号" width="435" height="85" style="width:5.215em;height:auto;vertical-align:-0.221em">，我们就得到这个显著的公式。

[![原书图文，第 215 页](../../scans/p0240/b005.png)](../../scans/p0240/b005.png)

最初源于圆的考虑而出现的数 <img class="inline-scan" src="../../scans/p0240/i005.png" alt="原书行内记号" width="68" height="48" style="width:0.816em;height:auto;vertical-align:-0.168em">，通过此公式与……建立起一种非常简单的关系。

[![原书图文，第 215 页](../../scans/p0240/b006.png)](../../scans/p0240/b006.png)

有理函数 <img class="inline-scan" src="../notation/p0240/expr-47d371c27c5f2c.png" alt="原书行内公式" width="368" height="84" style="width:4.416em;height:auto;vertical-align:-0.233em"> 表示图 <img class="inline-scan" src="../notation/p0240/m004.png" alt="原书行内记号" width="121" height="62" style="width:1.452em;height:auto;vertical-align:-0.041em"> 中标出的面积。关于 <img class="inline-scan" src="../notation/p0240/m005.png" alt="原书行内记号" width="71" height="50" style="width:0.852em;height:auto;vertical-align:-0.173em"> 的公式，我们将稍后返回，<img class="inline-scan" src="../notation/p0240/m006.png" alt="原书行内记号" width="286" height="88" style="width:3.432em;height:auto;vertical-align:-0.305em"> 它是微积分威力早期成就之一。

更一般地，本节中的积分公式使我们能够纯粹地通过解析方法定义三角函数，无需引用三角形或圆形等几何对象。例如，

<a id="page-241"></a>

## 第 216 页

[原始扫描页](../../scans/p0241.png)

角度 <img class="inline-scan" src="../notation/p0241/m001.png" alt="原书行内记号" width="42" height="60" style="width:0.489em;height:auto;vertical-align:-0.214em"> 与其正切 <img class="inline-scan" src="../notation/p0241/m002.png" alt="原书行内记号" width="363" height="72" style="width:4.229em;height:auto;vertical-align:-0.238em"> 之间的关系完全由方程

[![原书图文，第 216 页](../../scans/p0241/b001.png)](../../scans/p0241/b001.png)

（至少在 <img class="inline-scan" src="../../scans/p0241/i004.png" alt="原书行内记号" width="645" height="82" style="width:7.515em;height:auto;vertical-align:-0.198em"> 范围内）借助这一关系，我们现在可以无需诉诸直观，定义直角中的角度 <img class="inline-scan" src="../../scans/p0241/i005.png" alt="原书行内记号" width="42" height="57" style="width:0.489em;height:auto;vertical-align:-0.198em"> 的一个数值。

[![原书图文，第 216 页](../../scans/p0241/b002.png)](../../scans/p0241/b002.png)

直角三角形的邻边长为 <img class="inline-scan" src="../notation/p0241/m003.png" alt="原书行内记号" width="43" height="45" style="width:0.501em;height:auto;vertical-align:-0.027em">，对边长为 <img class="inline-scan" src="../notation/p0241/m004.png" alt="原书行内记号" width="42" height="64" style="width:0.489em;height:auto;vertical-align:-0.027em">，并且 <img class="inline-scan" src="../notation/p0241/m005.png" alt="原书行内记号" width="297" height="85" style="width:3.460em;height:auto;vertical-align:-0.260em">

图 3.8　用面积表示 π/2。

这种基于数值量的分析定义，使得在高等分析中，无论是否采用几何构造的定义，使用角度和三角函数都是合法的。

<img class="inline-scan" src="../../scans/p0241/i006.png" alt="原书行内记号" width="57" height="41" style="width:0.705em;height:auto;vertical-align:-0.037em"> 指数函数的导数与积分 在第 <img class="inline-scan" src="../../scans/p0241/i007.png" alt="原书行内记号" width="325" height="91" style="width:3.786em;height:auto;vertical-align:-0.268em"> 章中，我们将指数函数作为对数的逆函数引入。严格来说，关系 <img class="inline-scan" src="../notation/p0241/m006.png" alt="原书行内记号" width="232" height="75" style="width:2.703em;height:auto;vertical-align:-0.191em"> 和 <img class="inline-scan" src="../../scans/p0241/i009.png" alt="原书行内记号" width="339" height="82" style="width:3.950em;height:auto;vertical-align:-0.280em"> 被定义为等价。因此，它们的导数满足关系式 <img class="inline-scan" src="../../scans/p0241/i010.png" alt="原书行内记号" width="512" height="84" style="width:5.965em;height:auto;vertical-align:-0.268em">。

[![原书图文，第 216 页](../../scans/p0241/b003.png)](../../scans/p0241/b003.png)

因此，指数函数等于其导数：

[![原书图文，第 216 页](../../scans/p0241/b004.png)](../../scans/p0241/b004.png)

<a id="page-242"></a>

## 第 217 页

[原始扫描页](../../scans/p0242.png)

[![原书图文，第 217 页](../../scans/p0242/b001.png)](../../scans/p0242/b001.png)

更一般地，对任意正数 <img class="inline-scan" src="../notation/p0242/m001.png" alt="原书行内记号" width="43" height="45" style="width:0.501em;height:auto;vertical-align:-0.040em">，函数 <img class="inline-scan" src="../notation/p0242/m002.png" alt="原书行内记号" width="138" height="60" style="width:1.608em;height:auto;vertical-align:-0.214em">aˣ 的反函数为

[![原书图文，第 217 页](../../scans/p0242/b002.png)](../../scans/p0242/b002.png)

并且 <img class="inline-scan" src="../notation/p0242/m003.png" alt="原书行内记号" width="71" height="62" style="width:0.827em;height:auto;vertical-align:-0.028em"> 的导数为

[![原书图文，第 217 页](../../scans/p0242/b003.png)](../../scans/p0242/b003.png)

因此，对于任意正常数 <img class="inline-scan" src="../../scans/p0242/i002.png" alt="原书行内记号" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.023em">，函数 <img class="inline-scan" src="../notation/p0242/m004.png" alt="原书行内记号" width="137" height="59" style="width:1.596em;height:auto;vertical-align:-0.225em"> 的导数与该函数本身成正比。比例因子 <img class="inline-scan" src="../notation/p0242/m005.png" alt="原书行内记号" width="175" height="85" style="width:2.039em;height:auto;vertical-align:-0.295em"> 在 <img class="inline-scan" src="../notation/p0242/m007.png" alt="原书行内记号" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.027em"> 为数值 <img class="inline-scan" src="../notation/p0242/m008.png" alt="原书行内记号" width="56" height="45" style="width:0.652em;height:auto;vertical-align:-0.039em"> 时为 <img class="inline-scan" src="../notation/p0242/m006.png" alt="原书行内记号" width="25" height="63" style="width:0.291em;height:auto;vertical-align:-0.027em">；在 [第 223 页](chapter-03.md#page-248) 我们将证明，反之，任何与其导数成正比的函数必为指数函数。

[![原书图文，第 217 页](../../scans/p0242/b004.png)](../../scans/p0242/b004.png)

形式 <img class="inline-scan" src="../notation/p0242/m010.png" alt="原书行内记号" width="290" height="76" style="width:3.379em;height:auto;vertical-align:-0.226em">，其中 <img class="inline-scan" src="../notation/p0242/m011.png" alt="原书行内记号" width="36" height="43" style="width:0.419em;height:auto;vertical-align:-0.028em"> 表示一个常数因子。

由微积分基本定理，我们再次可将导数公式 <img class="inline-scan" src="../../scans/p0242/i006.png" alt="原书行内记号" width="161" height="61" style="width:1.876em;height:auto;vertical-align:-0.023em"> 和 <img class="inline-scan" src="../../scans/p0242/i007.png" alt="原书行内记号" width="71" height="57" style="width:0.827em;height:auto;vertical-align:-0.023em"> 的公式转化为不定积分的公式。

[![原书图文，第 217 页](../../scans/p0242/b005.png)](../../scans/p0242/b005.png)

### 3.3 复合函数的求导法则 {#chapter-03-s4}

[![原书图文，第 217 页](../../scans/p0242/b006.png)](../../scans/p0242/b006.png)

运用前面的法则，可以对已知导数的函数作有理运算，并求出所得函数的导数。要为分析中的其他函数写出显式的导数公式，还须建立复合函数的一般求导法则。我们经常遇到由简单函数复合而成的函数 f(x)（见第 1 章第 52 页），即 f(x) = g(ϕ(x))。这里，ϕ(x) 定义在闭区间 a ≤ x ≤ b 上，取值范围为 σ ≤ ϕ ≤ β，而 g(ϕ) 定义在后一个区间上。

在此背景下，有必要记住将函数解释为“算子”或映射。正如第 <img class="inline-scan" src="../../scans/p0242/i016.png" alt="原书行内记号" width="53" height="73" style="width:0.617em;height:auto;vertical-align:-0.128em"> 章所述，我们将复合函数简单地写为

[![原书图文，第 217 页](../../scans/p0242/b007.png)](../../scans/p0242/b007.png)

并称 <img class="inline-scan" src="../../scans/p0242/i017.png" alt="原书行内记号" width="96" height="88" style="width:1.118em;height:auto;vertical-align:-0.256em"> 为算子或映射的（符号）“积”

[![原书图文，第 217 页](../../scans/p0242/b008.png)](../../scans/p0242/b008.png)

<a id="page-243"></a>

## 第 218 页

[原始扫描页](../../scans/p0243.png)

[![原书图文，第 218 页](../../scans/p0243/b001.png)](../../scans/p0243/b001.png)

<img class="inline-scan" src="../notation/p0243/m001.png" alt="原书行内记号" width="63" height="63" style="width:0.741em;height:auto;vertical-align:-0.027em">对于在其各自定义区间上连续的函数 <img class="inline-scan" src="../notation/p0243/m002.png" alt="原书行内记号" width="50" height="65" style="width:0.612em;height:auto;vertical-align:-0.274em"> 和 <img class="inline-scan" src="../notation/p0243/m003.png" alt="原书行内记号" width="49" height="86" style="width:0.600em;height:auto;vertical-align:-0.250em">，复合函数 <img class="inline-scan" src="../../scans/p0243/i002.png" alt="原书行内记号" width="511" height="87" style="width:6.257em;height:auto;vertical-align:-0.294em"> 也是连续的（参见第 <img class="inline-scan" src="../../scans/p0243/i003.png" alt="原书行内记号" width="301" height="85" style="width:3.686em;height:auto;vertical-align:-0.306em"> 章）。

[![原书图文，第 218 页](../../scans/p0243/b002.png)](../../scans/p0243/b002.png)

现在假设函数 <img class="inline-scan" src="../notation/p0243/m004.png" alt="原书行内记号" width="143" height="85" style="width:1.751em;height:auto;vertical-align:-0.249em"> 和 <img class="inline-scan" src="../notation/p0243/m005.png" alt="原书行内记号" width="151" height="89" style="width:1.849em;height:auto;vertical-align:-0.298em"> 不仅连续，而且可微。由此我们得到以下基本定理，即微分的链式法则：

[![原书图文，第 218 页](../../scans/p0243/b003.png)](../../scans/p0243/b003.png)

函数 <img class="inline-scan" src="../notation/p0243/m006.png" alt="原书行内记号" width="598" height="90" style="width:7.475em;height:auto;vertical-align:-0.293em"> 可微，其导数由方程给出

[![原书图文，第 218 页](../../scans/p0243/b004.png)](../../scans/p0243/b004.png)

或者，在莱布尼茨记法中，

[![原书图文，第 218 页](../../scans/p0243/b005.png)](../../scans/p0243/b005.png)

因此，复合函数 <img class="inline-scan" src="../../scans/p0243/i006.png" alt="原书行内记号" width="40" height="41" style="width:0.500em;height:auto;vertical-align:-0.025em"> 的导数等于其各分量函数导数的乘积。或者：函数符号乘积的导数等于其各函数相对于各自独立变量的实际导数之积。

直观上，这条链式法则是非常合理的。数量 <img class="inline-scan" src="../../scans/p0243/i008.png" alt="原书行内记号" width="258" height="84" style="width:3.159em;height:auto;vertical-align:-0.245em"> <img class="inline-scan" src="../../scans/p0243/i009.png" alt="原书行内记号" width="371" height="84" style="width:4.543em;height:auto;vertical-align:-0.245em"> 是局部比率，表示小区间在映射 <img class="inline-scan" src="../notation/p0243/m009.png" alt="原书行内记号" width="68" height="86" style="width:0.833em;height:auto;vertical-align:-0.273em"> 下的放大倍数。同样，<img class="inline-scan" src="../notation/p0243/m010.png" alt="原书行内记号" width="174" height="89" style="width:2.131em;height:auto;vertical-align:-0.298em"> 是映射 <img class="inline-scan" src="../notation/p0243/m011.png" alt="原书行内记号" width="67" height="65" style="width:0.820em;height:auto;vertical-align:-0.298em"> 给出的放大倍数。首先应用 <img class="inline-scan" src="../../scans/p0243/i012.png" alt="原书行内记号" width="48" height="84" style="width:0.588em;height:auto;vertical-align:-0.233em">。然后 <img class="inline-scan" src="../../scans/p0243/i013.png" alt="原书行内记号" width="47" height="64" style="width:0.576em;height:auto;vertical-align:-0.269em"> 对 <i>x</i>-区间先进行 <img class="inline-scan" src="../notation/p0243/m013.png" alt="原书行内记号" width="386" height="86" style="width:4.727em;height:auto;vertical-align:-0.249em">，再扩大所得的 <img class="inline-scan" src="../../scans/p0243/i015.png" alt="原书行内记号" width="583" height="87" style="width:7.139em;height:auto;vertical-align:-0.257em">，从而得到总放大倍数为 <img class="inline-scan" src="../../scans/p0243/i016.png" alt="原书行内记号" width="138" height="87" style="width:1.690em;height:auto;vertical-align:-0.269em">，这必须是复合映射 <img class="inline-scan" src="../notation/p0243/m014.png" alt="原书行内记号" width="211" height="88" style="width:2.584em;height:auto;vertical-align:-0.274em"> 的放大倍数。该定理可从导数的定义直接得出。

[![原书图文，第 218 页](../../scans/p0243/b006.png)](../../scans/p0243/b006.png)

事实上，若在所考虑的闭 <i>x</i> 区间上假设 <img class="inline-scan" src="../notation/p0243/m015.png" alt="原书行内记号" width="334" height="86" style="width:4.090em;height:auto;vertical-align:-0.238em">，则直觉上几乎显而易见。此时，对于 <img class="inline-scan" src="../notation/p0243/m017.png" alt="原书行内记号" width="652" height="82" style="width:7.984em;height:auto;vertical-align:-0.213em">，由中值定理可知

[![原书图文，第 218 页](../../scans/p0243/b007.png)](../../scans/p0243/b007.png)

并且，借助 <a class="formula-context" data-focus="0.17724,0.23460,0.44820,0.37725" href="../../scans/p0243/b007.png" aria-label="在原书图中定位此式">见原式</a> 和 <a class="formula-context" data-focus="0.52221,0.23460,0.76566,0.37725" href="../../scans/p0243/b007.png" aria-label="在原书图中定位此式">见原式</a>，我们可以写出一个有意义的恒等式，因为 <img class="inline-scan" src="../notation/p0243/m018.png" alt="原书行内记号" width="293" height="86" style="width:3.588em;height:auto;vertical-align:-0.212em">。现在，由 <img class="inline-scan" src="../notation/p0243/m019.png" alt="原书行内记号" width="274" height="86" style="width:3.355em;height:auto;vertical-align:-0.188em"> 可知 <img class="inline-scan" src="../../scans/p0243/i018.png" alt="原书行内记号" width="296" height="75" style="width:3.624em;height:auto;vertical-align:-0.184em">，即由 <img class="inline-scan" src="../../scans/p0243/i019.png" alt="原书行内记号" width="290" height="59" style="width:3.551em;height:auto;vertical-align:-0.220em">，因此由 <img class="inline-scan" src="../../scans/p0243/i020.png" alt="原书行内记号" width="264" height="65" style="width:3.233em;height:auto;vertical-align:-0.012em">，差商趋于相应的导数，定理得证。

<a id="page-244"></a>

## 第 219 页

[原始扫描页](../../scans/p0244.png)

为了不必明确假定 <img class="inline-scan" src="../../scans/p0244/i001.png" alt="原书行内记号" width="332" height="84" style="width:3.831em;height:auto;vertical-align:-0.219em">，可以采用以下稍为巧妙的办法，避免做除以 Δφ 的运算。

由 <img class="inline-scan" src="../../scans/p0244/i003.png" alt="原书行内记号" width="149" height="88" style="width:1.719em;height:auto;vertical-align:-0.254em"> 在点 <img class="inline-scan" src="../notation/p0244/m001.png" alt="原书行内记号" width="50" height="87" style="width:0.577em;height:auto;vertical-align:-0.234em"> 处可微的假设，我们有

[![原书图文，第 219 页](../../scans/p0244/b001.png)](../../scans/p0244/b001.png)

可知，固定 φ，把 ε = Δg/Δφ − g′(φ) 看作 Δφ 的函数时，它在 Δφ ≠ 0 时有定义，且当 Δφ → 0 时其极限为零。若规定 Δφ = 0 时 <img class="inline-scan" src="../notation/p0244/m006.png" alt="原书行内记号" width="201" height="63" style="width:2.319em;height:auto;vertical-align:0.008em">，则不论 Δφ 取何值，都有

[![原书图文，第 219 页](../../scans/p0244/b002.png)](../../scans/p0244/b002.png)

同样地，对于固定的 <img class="inline-scan" src="../notation/p0244/m008.png" alt="原书行内记号" width="62" height="58" style="width:0.715em;height:auto;vertical-align:-0.189em">，

[![原书图文，第 219 页](../../scans/p0244/b003.png)](../../scans/p0244/b003.png)

其中 <img class="inline-scan" src="../notation/p0244/m009.png" alt="原书行内记号" width="372" height="82" style="width:4.292em;height:auto;vertical-align:-0.211em">于是对 <img class="inline-scan" src="../notation/p0244/m010.png" alt="原书行内记号" width="266" height="74" style="width:3.069em;height:auto;vertical-align:-0.096em">，且 <img class="inline-scan" src="../notation/p0244/m011.png" alt="原书行内记号" width="339" height="87" style="width:3.912em;height:auto;vertical-align:-0.246em"> 时，有上式。当 <img class="inline-scan" src="../notation/p0244/m012.png" alt="原书行内记号" width="101" height="67" style="width:1.165em;height:auto;vertical-align:-0.005em"> 取非零值趋于零时，有 <img class="inline-scan" src="../notation/p0244/m013.png" alt="原书行内记号" width="124" height="64" style="width:1.431em;height:auto;vertical-align:-0.039em"> Δφ <img class="inline-scan" src="../notation/p0244/m014.png" alt="原书行内记号" width="138" height="63" style="width:1.592em;height:auto;vertical-align:-0.051em">，因而 <img class="inline-scan" src="../notation/p0244/m015.png" alt="原书行内记号" width="361" height="77" style="width:4.165em;height:auto;vertical-align:-0.224em">。由此得到下面的等式，链式法则也就得到了证明。

通过反复应用我们的规则，我们立即将其推广到由两个以上函数复合而成的函数。例如，如果

[![原书图文，第 219 页](../../scans/p0244/b004.png)](../../scans/p0244/b004.png)

那么，<a class="formula-context" data-focus="0.08234,0.60435,0.38028,1.00000" href="../../scans/p0244/b004.png" aria-label="在原书图中定位此式">见原式</a> 是 <img class="inline-scan" src="../notation/p0244/expr-d475d232262de9.png" alt="原书行内公式" width="72" height="58" style="width:0.831em;height:auto;vertical-align:-0.166em"> 的复合函数，其导数由下述法则给出：

[![原书图文，第 219 页](../../scans/p0244/b005.png)](../../scans/p0244/b005.png)

对于由任意多个函数复合而成的函数，类似的结论也成立。

<img class="inline-scan" src="../../scans/p0244/i013.png" alt="原书行内记号" width="38" height="39" style="width:0.483em;height:auto;vertical-align:0.025em"> 的高阶导数。复合函数 <img class="inline-scan" src="../../scans/p0244/i014.png" alt="原书行内记号" width="376" height="80" style="width:4.775em;height:auto;vertical-align:-0.279em"> 可通过反复应用链式法则及前述规则轻易求得：

[![原书图文，第 219 页](../../scans/p0244/b006.png)](../../scans/p0244/b006.png)

对于 <img class="inline-scan" src="../../scans/p0244/i015.png" alt="原书行内记号" width="95" height="67" style="width:1.188em;height:auto;vertical-align:-0.138em"> 等类似的公式，可以依次推导得出。

<a id="page-245"></a>

## 第 220 页

[原始扫描页](../../scans/p0245.png)

最后，让我们考察两个互为逆函数的复合。函数 <img class="inline-scan" src="../notation/p0245/expr-493784adffc99a.png" alt="原书行内公式" width="142" height="86" style="width:1.704em;height:auto;vertical-align:-0.281em"> 是 <a class="formula-context" data-focus="0.58912,0.00000,0.98616,0.32285" href="../../scans/p0245/b001.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0245/m001.png" alt="原书行内记号" width="63" height="46" style="width:0.743em;height:auto;vertical-align:-0.051em"> 的逆函数。由此可得，

[![原书图文，第 220 页](../../scans/p0245/b001.png)](../../scans/p0245/b001.png)

这正是第 <img class="inline-scan" src="../../scans/p0245/i001.png" alt="原书行内记号" width="391" height="83" style="width:4.692em;height:auto;vertical-align:-0.288em"> 节例中的结果。作为一个简单但重要的应用实例，

[![原书图文，第 220 页](../../scans/p0245/b002.png)](../../scans/p0245/b002.png)

链式法则：对任意实数幂 <img class="inline-scan" src="../notation/p0245/expr-5e43d6396d4cc1.png" alt="原书行内公式" width="358" height="81" style="width:4.296em;height:auto;vertical-align:-0.232em"> 求导，结果为 <img class="inline-scan" src="../notation/p0245/expr-16d0384ad73a9b.png" alt="原书行内公式" width="63" height="42" style="width:0.756em;height:auto;vertical-align:-0.040em">。在 <img class="inline-scan" src="../../scans/p0245/i002.png" alt="原书行内记号" width="326" height="84" style="width:3.912em;height:auto;vertical-align:-0.288em"> 中我们定义了

[![原书图文，第 220 页](../../scans/p0245/b003.png)](../../scans/p0245/b003.png)

我们同时也证明了对于 <a class="formula-context" data-focus="0.33524,0.31977,0.86770,0.50704" href="../../scans/p0245/b003.png" aria-label="在原书图中定位此式">见原式</a>，e'll 是 <img class="inline-scan" src="../notation/p0245/m002.png" alt="原书行内记号" width="69" height="54" style="width:0.828em;height:auto;vertical-align:-0.005em"> 的复合函数 <img class="inline-scan" src="../../scans/p0245/i004.png" alt="原书行内记号" width="379" height="90" style="width:4.548em;height:auto;vertical-align:-0.276em">。应用链式法则，我们得到一般公式

[![原书图文，第 220 页](../../scans/p0245/b004.png)](../../scans/p0245/b004.png)

因此，我们若试图直接从无理数 <img class="inline-scan" src="../../scans/p0245/i005.png" alt="原书行内记号" width="66" height="52" style="width:0.792em;height:auto;vertical-align:0.000em"> 的 <img class="inline-scan" src="../../scans/p0245/i006.png" alt="原书行内记号" width="41" height="39" style="width:0.492em;height:auto;vertical-align:-0.012em"> 定义出发，即将其视为有理指数幂的极限，则只能艰难地证明下述结果。

这一求导的直接结果再次是积分公式 <a class="formula-context" data-focus="0.28358,0.00000,0.31047,0.30791" href="../../scans/p0245/b005.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书图文，第 220 页](../../scans/p0245/b005.png)](../../scans/p0245/b005.png)

作为第二个例子，我们考虑或 <img class="inline-scan" src="../notation/p0245/expr-529982b2ce3937.png" alt="原书行内公式" width="306" height="111" style="width:3.618em;height:auto;vertical-align:-0.205em">。

[![原书图文，第 220 页](../../scans/p0245/b006.png)](../../scans/p0245/b006.png)

<a id="page-246"></a>

## 第 221 页

[原始扫描页](../../scans/p0246.png)

其中 <a class="formula-context" data-focus="0.10023,0.02135,0.26113,0.23827" href="../../scans/p0246/b001.png" aria-label="在原书图中定位此式">见原式</a> 且 <img class="inline-scan" src="../notation/p0246/expr-78519f68f1e15e.png" alt="原书行内公式" width="468" height="72" style="width:5.616em;height:auto;vertical-align:-0.124em">，链式法则给出

[![原书图文，第 221 页](../../scans/p0246/b001.png)](../../scans/p0246/b001.png)

以下简要计算给出了进一步的例子。

[![原书图文，第 221 页](../../scans/p0246/b002.png)](../../scans/p0246/b002.png)

<img class="inline-scan" src="../notation/p0246/expr-2777677172c4f1.png" alt="原书行内公式" width="507" height="85" style="width:6.084em;height:auto;vertical-align:-0.293em">这个 <a class="formula-context" data-focus="0.34163,0.78508,0.46061,0.83108" href="../../scans/p0246/b002.png" aria-label="在原书图中定位此式">见原式</a> 可以表示为 <a class="formula-context" data-focus="0.77345,0.78508,0.83895,0.83108" href="../../scans/p0246/b002.png" aria-label="在原书图中定位此式">见原式</a>，当 <img class="inline-scan" src="../notation/p0246/expr-49aad866a1726e.png" alt="原书行内公式" width="211" height="71" style="width:2.532em;height:auto;vertical-align:-0.101em"> 时；也可以表示为 <img class="inline-scan" src="../notation/p0246/expr-ace7acaa3e4b7e.png" alt="原书行内公式" width="315" height="86" style="width:3.761em;height:auto;vertical-align:-0.291em">，当 <img class="inline-scan" src="../notation/p0246/expr-8f336a22d6a3c9.png" alt="原书行内公式" width="228" height="70" style="width:2.722em;height:auto;vertical-align:-0.124em"> 时。对于 <a class="formula-context" data-focus="0.47153,0.83091,0.55340,0.87714" href="../../scans/p0246/b002.png" aria-label="在原书图中定位此式">见原式</a>，对于 <img class="inline-scan" src="../notation/p0246/m001.png" alt="原书行内记号" width="210" height="72" style="width:2.520em;height:auto;vertical-align:-0.148em">，我们利用链式法则得到

[![原书图文，第 221 页](../../scans/p0246/b003.png)](../../scans/p0246/b003.png)

因此，一般地，对于 <img class="inline-scan" src="../../scans/p0246/i002.png" alt="原书行内记号" width="205" height="68" style="width:2.460em;height:auto;vertical-align:-0.120em">

[![原书图文，第 221 页](../../scans/p0246/b004.png)](../../scans/p0246/b004.png)

<img class="inline-scan" src="../../scans/p0246/i003.png" alt="原书行内记号" width="360" height="76" style="width:4.320em;height:auto;vertical-align:-0.216em"> 根据 <img class="inline-scan" src="../notation/p0246/m002.png" alt="原书行内记号" width="71" height="60" style="width:0.852em;height:auto;vertical-align:-0.052em"> 的定义（参见 [第 152 页](chapter-02.md#page-177)），我们有

[![原书图文，第 221 页](../../scans/p0246/b005.png)](../../scans/p0246/b005.png)

函数 <a class="formula-context" data-focus="0.19155,0.51659,0.24545,0.74471" href="../../scans/p0246/b005.png" aria-label="在原书图中定位此式">见原式</a> 仅在 <img class="inline-scan" src="../notation/p0246/expr-ba6219ec2fa8d2.png" alt="原书行内公式" width="196" height="65" style="width:2.735em;height:auto;vertical-align:-0.172em"> 上有定义，而 <img class="inline-scan" src="../notation/p0246/expr-8955025ca6ffcb.png" alt="原书行内公式" width="179" height="79" style="width:2.498em;height:auto;vertical-align:-0.298em"> 在除 <img class="inline-scan" src="../notation/p0246/expr-aca1134487839d.png" alt="原书行内公式" width="197" height="54" style="width:2.749em;height:auto;vertical-align:-0.005em"> 外的所有地方均有定义。

<a id="page-247"></a>

## 第 222 页

[原始扫描页](../../scans/p0247.png)

其中 <img class="inline-scan" src="../notation/p0247/m001.png" alt="原书行内记号" width="554" height="91" style="width:6.454em;height:auto;vertical-align:-0.284em"> 则

[![原书图文，第 222 页](../../scans/p0247/b001.png)](../../scans/p0247/b001.png)

同样的结果已在 [第 217 页](chapter-03.md#page-242) 页 217 通过反函数导数法则获得。

[![原书图文，第 222 页](../../scans/p0247/b002.png)](../../scans/p0247/b002.png)

在 <a class="formula-context" data-focus="0.07895,0.20794,0.38667,0.29107" href="../../scans/p0247/b002.png" aria-label="在原书图中定位此式">见原式</a> 的条件下，我们求得：例如，当 <a class="formula-context" data-focus="0.28358,0.71641,0.50435,0.79954" href="../../scans/p0247/b002.png" aria-label="在原书图中定位此式">见原式</a> 时，我们有 <img class="inline-scan" src="../../scans/p0247/i002.png" alt="原书行内记号" width="55" height="41" style="width:0.673em;height:auto;vertical-align:0.000em">。微积分中的广义中值定理 作为链式法则的应用，我们推导出微积分中的广义中值定理。考虑两个函数<img class="inline-scan" src="../notation/p0247/m003.png" alt="原书行内记号" width="142" height="74" style="width:1.813em;height:auto;vertical-align:-0.196em">且<img class="inline-scan" src="../notation/p0247/m004.png" alt="原书行内记号" width="163" height="73" style="width:2.081em;height:auto;vertical-align:-0.196em">在闭区间上连续<img class="inline-scan" src="../../scans/p0247/i005.png" alt="原书行内记号" width="163" height="70" style="width:2.081em;height:auto;vertical-align:-0.191em">的<i>x</i>负轴，且在该区间的内部可微。我们假设 <img class="inline-scan" src="../../scans/p0247/i007.png" alt="原书行内记号" width="161" height="71" style="width:2.055em;height:auto;vertical-align:-0.179em"> 为正。微积分中的普通中值定理分别应用于 <img class="inline-scan" src="../notation/p0247/m005.png" alt="原书行内记号" width="57" height="57" style="width:0.728em;height:auto;vertical-align:-0.030em"> 和 <img class="inline-scan" src="../notation/p0247/m006.png" alt="原书行内记号" width="54" height="58" style="width:0.689em;height:auto;vertical-align:-0.017em">。

[![原书图文，第 222 页](../../scans/p0247/b003.png)](../../scans/p0247/b003.png)

提供了差商 <a class="formula-context" data-focus="0.65971,0.14111,0.83315,0.35475" href="../../scans/p0247/b003.png" aria-label="在原书图中定位此式">见原式</a> 的表达式，其中 <img class="inline-scan" src="../notation/p0247/m007.png" alt="原书行内记号" width="37" height="62" style="width:0.472em;height:auto;vertical-align:-0.119em"> 和 <img class="inline-scan" src="../notation/p0247/m008.png" alt="原书行内记号" width="39" height="51" style="width:0.498em;height:auto;vertical-align:-0.170em"> 是开区间 <img class="inline-scan" src="../../scans/p0247/i010.png" alt="原书行内记号" width="184" height="69" style="width:2.349em;height:auto;vertical-align:-0.140em"> 中的适当中间值。广义中值定理指出，我们可以将差商写成更简单的形式。

[![原书图文，第 222 页](../../scans/p0247/b004.png)](../../scans/p0247/b004.png)

其中 <img class="inline-scan" src="../notation/p0247/m009.png" alt="原书行内记号" width="78" height="56" style="width:0.996em;height:auto;vertical-align:-0.044em"> 和 <img class="inline-scan" src="../notation/p0247/m010.png" alt="原书行内记号" width="74" height="58" style="width:0.945em;height:auto;vertical-align:-0.056em"> 在同一中间值处取值。

为证此，我们将 <img class="inline-scan" src="../../scans/p0247/i013.png" alt="原书行内记号" width="293" height="72" style="width:3.740em;height:auto;vertical-align:-0.166em"> 引入为 <img class="inline-scan" src="../../scans/p0247/i014.png" alt="原书行内记号" width="64" height="54" style="width:0.817em;height:auto;vertical-align:0.013em"> 的独立变量。由假设 <img class="inline-scan" src="../notation/p0247/m011.png" alt="原书行内记号" width="228" height="60" style="width:2.911em;height:auto;vertical-align:-0.068em"> 可知，函数 <img class="inline-scan" src="../notation/p0247/m012.png" alt="原书行内记号" width="294" height="73" style="width:3.753em;height:auto;vertical-align:-0.132em"> 在区间 <img class="inline-scan" src="../../scans/p0247/i018.png" alt="原书行内记号" width="177" height="68" style="width:2.260em;height:auto;vertical-align:-0.166em"> 上是单调的，因此它具有反函数 <img class="inline-scan" src="../../scans/p0247/i019.png" alt="原书行内记号" width="281" height="79" style="width:3.587em;height:auto;vertical-align:-0.255em">。

[![原书图文，第 222 页](../../scans/p0247/b005.png)](../../scans/p0247/b005.png)

定义于区间 <img class="inline-scan" src="../notation/p0247/m013.png" alt="原书行内记号" width="177" height="70" style="width:2.260em;height:auto;vertical-align:-0.170em"> 处 <img class="inline-scan" src="../notation/p0247/m014.png" alt="原书行内记号" width="668" height="76" style="width:8.528em;height:auto;vertical-align:-0.196em"> 的复合

<a id="page-248"></a>

## 第 223 页

[原始扫描页](../../scans/p0248.png)

[![原书图文，第 223 页](../../scans/p0248/b001.png)](../../scans/p0248/b001.png)

因此，函数 <img class="inline-scan" src="../notation/p0248/m001.png" alt="原书行内记号" width="477" height="82" style="width:5.557em;height:auto;vertical-align:-0.296em"> 在区间 <img class="inline-scan" src="../notation/p0248/m003.png" alt="原书行内记号" width="179" height="82" style="width:2.085em;height:auto;vertical-align:-0.179em"> 内对 <img class="inline-scan" src="../notation/p0248/m002.png" alt="原书行内记号" width="39" height="41" style="width:0.454em;height:auto;vertical-align:-0.051em"> 有定义。由通常的均值定理可知，

[![原书图文，第 223 页](../../scans/p0248/b002.png)](../../scans/p0248/b002.png)

其中 <img class="inline-scan" src="../notation/p0248/m004.png" alt="原书行内记号" width="41" height="52" style="width:0.479em;height:auto;vertical-align:-0.168em"> 是介于 <img class="inline-scan" src="../notation/p0248/m005.png" alt="原书行内记号" width="39" height="37" style="width:0.456em;height:auto;vertical-align:0.007em"> 与 <img class="inline-scan" src="../notation/p0248/m006.png" alt="原书行内记号" width="60" height="72" style="width:0.701em;height:auto;vertical-align:-0.168em"> 之间的一个适当值。由链式法则，我们推得：对于值 <img class="inline-scan" src="../notation/p0248/m007.png" alt="原书行内记号" width="192" height="52" style="width:2.237em;height:auto;vertical-align:-0.156em">，存在一个值 <img class="inline-scan" src="../notation/p0248/m008.png" alt="原书行内记号" width="373" height="84" style="width:4.346em;height:auto;vertical-align:-0.273em">，该值位于区间 <img class="inline-scan" src="../notation/p0248/m009.png" alt="原书行内记号" width="187" height="74" style="width:2.179em;height:auto;vertical-align:-0.155em"> 内。因此 <img class="inline-scan" src="../notation/p0248/m010.png" alt="原书行内记号" width="623" height="85" style="width:7.258em;height:auto;vertical-align:-0.283em"> 与广义中值定理

### 3.4 指数函数的若干应用 {#chapter-03-s5}

一些涉及指数函数的杂题将阐明该函数在各种情况中的基本重要性。

[![原书图文，第 223 页](../../scans/p0248/b003.png)](../../scans/p0248/b003.png)

<img class="inline-scan" src="../../scans/p0248/i001.png" alt="原书行内记号" width="62" height="43" style="width:0.775em;height:auto;vertical-align:-0.038em"> 利用 <img class="inline-scan" src="../../scans/p0248/i002.png" alt="原书行内记号" width="42" height="41" style="width:0.525em;height:auto;vertical-align:-0.025em"> 微分方程定义指数函数。我们可以利用一个简单性质来定义指数函数，该性质的使用使得在许多特例中无需进行繁琐的论证。

<img class="inline-scan" src="../notation/p0248/m011.png" alt="原书行内记号" width="130" height="81" style="width:1.608em;height:auto;vertical-align:-0.239em"> 函数 <img class="inline-scan" src="../notation/p0248/m012.png" alt="原书行内记号" width="303" height="83" style="width:3.748em;height:auto;vertical-align:-0.227em"> 满足 <img class="inline-scan" src="../notation/p0248/m013.png" alt="原书行内记号" width="83" height="44" style="width:1.027em;height:auto;vertical-align:-0.029em"> 形式的方程

[![原书图文，第 223 页](../../scans/p0248/b004.png)](../../scans/p0248/b004.png)

若 <img class="inline-scan" src="../notation/p0248/m015.png" alt="原书行内记号" width="192" height="61" style="width:2.375em;height:auto;vertical-align:-0.042em"> 为常数，则 <img class="inline-scan" src="../notation/p0248/m016.png" alt="原书行内记号" width="44" height="60" style="width:0.544em;height:auto;vertical-align:-0.215em"> 具有如下形式：其中 <img class="inline-scan" src="../notation/p0248/expr-f6bb68e53256dc.png" alt="原书行内公式" width="126" height="61" style="width:1.559em;height:auto;vertical-align:-0.055em"> 亦为 <img class="inline-scan" src="../notation/p0248/expr-8f6bc80d3ec5a1.png" alt="原书行内公式" width="43" height="44" style="width:0.532em;height:auto;vertical-align:-0.042em"> 常数；反之，每一形如 <img class="inline-scan" src="../notation/p0248/expr-574c33ccd64526.png" alt="原书行内公式" width="132" height="62" style="width:1.633em;height:auto;vertical-align:-0.030em"> 的函数均满足方程 <img class="inline-scan" src="../../scans/p0248/i003.png" alt="原书行内记号" width="296" height="81" style="width:3.662em;height:auto;vertical-align:-0.198em">。

[![原书图文，第 223 页](../../scans/p0248/b005.png)](../../scans/p0248/b005.png)

由于 <img class="inline-scan" src="../notation/p0248/m017.png" alt="原书行内记号" width="251" height="89" style="width:2.924em;height:auto;vertical-align:-0.284em"> 表达了函数与其导数之间的关系，因此它被称为指数函数的微分方程。

显然，<img class="inline-scan" src="../notation/p0248/m018.png" alt="原书行内记号" width="302" height="77" style="width:3.518em;height:auto;vertical-align:-0.203em"> 对任意常数 <img class="inline-scan" src="../notation/p0248/m019.png" alt="原书行内记号" width="56" height="46" style="width:0.652em;height:auto;vertical-align:-0.040em"> 均满足该方程；反之，没有其他函数满足微分方程 <img class="inline-scan" src="../notation/p0248/m020.png" alt="原书行内记号" width="467" height="96" style="width:5.441em;height:auto;vertical-align:-0.343em">。若 <img class="inline-scan" src="../notation/p0248/m021.png" alt="原书行内记号" width="45" height="61" style="width:0.524em;height:auto;vertical-align:-0.203em"> 是这样一个函数，我们考虑函数 <img class="inline-scan" src="../notation/p0248/m022.png" alt="原书行内记号" width="362" height="91" style="width:4.217em;height:auto;vertical-align:-0.202em">。于是我们有

[![原书图文，第 223 页](../../scans/p0248/b006.png)](../../scans/p0248/b006.png)

然而，右边为零，因为我们假设

[![原书图文，第 223 页](../../scans/p0248/b007.png)](../../scans/p0248/b007.png)

<img class="inline-scan" src="../notation/p0248/expr-a4fbf435e3d383.png" alt="原书行内公式" width="306" height="83" style="width:3.565em;height:auto;vertical-align:-0.190em"> 因此 <img class="inline-scan" src="../notation/p0248/expr-735bc1fa2dffcc.png" alt="原书行内公式" width="252" height="80" style="width:2.936em;height:auto;vertical-align:-0.155em">，由 <img class="inline-scan" src="../notation/p0248/expr-bebd67ab5107e4.png" alt="原书行内公式" width="302" height="85" style="width:3.518em;height:auto;vertical-align:-0.272em"> 可知 <img class="inline-scan" src="../notation/p0248/expr-5806541605506c.png" alt="原书行内公式" width="35" height="45" style="width:0.408em;height:auto;vertical-align:-0.015em"> 为常数，且 <a class="formula-context" data-focus="0.93796,0.00000,0.98369,1.00000" href="../../scans/p0248/b007.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../../scans/p0248/i007.png" alt="原书行内记号" width="129" height="59" style="width:1.503em;height:auto;vertical-align:-0.023em"> 正如我们所欲证明的那样。

我们现在将此定理应用于若干例子。

<a id="page-249"></a>

## 第 224 页

[原始扫描页](../../scans/p0249.png)

[![原书图文，第 224 页](../../scans/p0249/b001.png)](../../scans/p0249/b001.png)

<img class="inline-scan" src="../notation/p0249/m001.png" alt="原书行内记号" width="62" height="63" style="width:0.759em;height:auto;vertical-align:-0.017em"> 连续复利。

放射性衰变

如果每隔一定时间将利息并入本金，本金就会在各个结息时刻跳跃式地增长。设利率的百分数为 100α，并设每年年末将利息并入本金，则原始本金 <img class="inline-scan" src="../../scans/p0249/i003.png" alt="原书行内记号" width="24" height="61" style="width:0.280em;height:auto;vertical-align:-0.047em"> 经过 <img class="inline-scan" src="../../scans/p0249/i002.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.012em"> 年后的本利和为

[![原书图文，第 224 页](../../scans/p0249/b002.png)](../../scans/p0249/b002.png)

然而，如果本金不是在每年年末，而是在每年的第 <img class="inline-scan" src="../../scans/p0249/i004.png" alt="原书行内记号" width="114" height="61" style="width:1.328em;height:auto;vertical-align:0.000em"> 个部分年末加入利息，那么经过 <img class="inline-scan" src="../../scans/p0249/i005.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.012em"> 年后，本金将变为

[![原书图文，第 224 页](../../scans/p0249/b003.png)](../../scans/p0249/b003.png)

为简便起见，取 <img class="inline-scan" src="../notation/p0249/m002.png" alt="原书行内记号" width="202" height="62" style="width:2.353em;height:auto;vertical-align:-0.005em">，我们发现主根 <img class="inline-scan" src="../notation/p0249/m003.png" alt="原书行内记号" width="26" height="62" style="width:0.303em;height:auto;vertical-align:-0.016em"> 在一年后增至

[![原书图文，第 224 页](../../scans/p0249/b004.png)](../../scans/p0249/b004.png)

如果我们现在令 <img class="inline-scan" src="../../scans/p0249/i008.png" alt="原书行内记号" width="38" height="40" style="width:0.443em;height:auto;vertical-align:-0.023em"> 增加到无界，也就是说，如果我们让利息以更短更短的间隔计息，那么极限情形在某种意义上意味着复利在每个瞬间都被计息；因此，一年后的总额将是原本金的 <img class="inline-scan" src="../../scans/p0249/i009.png" alt="原书行内记号" width="63" height="55" style="width:0.734em;height:auto;vertical-align:-0.023em"> 倍（参见 [第 153 页](chapter-02.md#page-178)）。同样地，若利息按此方式计算，原本金为 <img class="inline-scan" src="../../scans/p0249/i011.png" alt="原书行内记号" width="22" height="59" style="width:0.256em;height:auto;vertical-align:-0.012em">，经过 <img class="inline-scan" src="../../scans/p0249/i012.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em"> 年后将增长至 <img class="inline-scan" src="../notation/p0249/m005.png" alt="原书行内记号" width="124" height="72" style="width:1.445em;height:auto;vertical-align:-0.168em">。此处 <img class="inline-scan" src="../notation/p0249/m006.png" alt="原书行内记号" width="45" height="41" style="width:0.524em;height:auto;vertical-align:-0.005em"> 可为任意数，无论其为整数或非整数。第 <img class="inline-scan" src="../../scans/p0249/i014.png" alt="原书行内记号" width="143" height="62" style="width:1.666em;height:auto;vertical-align:-0.035em"> 节的论述构成了一个框架，便于将此类例子纳入其中。我们考虑一个量，该量由数值 <img class="inline-scan" src="../notation/p0249/m007.png" alt="原书行内记号" width="63" height="59" style="width:0.734em;height:auto;vertical-align:-0.214em"> 给出，且随时间增加（或减少），使得该量增加（或减少）的速率与该总量成正比。此时，若以时间为自变量 <img class="inline-scan" src="../../scans/p0249/i016.png" alt="原书行内记号" width="62" height="54" style="width:0.722em;height:auto;vertical-align:-0.163em">，则可得如下形式的速率定律 <img class="inline-scan" src="../../scans/p0249/i017.png" alt="原书行内记号" width="274" height="80" style="width:3.192em;height:auto;vertical-align:-0.186em">，其中 <img class="inline-scan" src="../../scans/p0249/i018.png" alt="原书行内记号" width="61" height="51" style="width:0.711em;height:auto;vertical-align:-0.151em"> 为比例因子，其正负取决于该量是增加还是减少。因此，依照第 <img class="inline-scan" src="../../scans/p0249/i019.png" alt="原书行内记号" width="145" height="62" style="width:1.689em;height:auto;vertical-align:-0.012em"> 节，量 <img class="inline-scan" src="../../scans/p0249/i020.png" alt="原书行内记号" width="41" height="57" style="width:0.478em;height:auto;vertical-align:-0.175em"> 本身可由一个公式表示

[![原书图文，第 224 页](../../scans/p0249/b005.png)](../../scans/p0249/b005.png)

其中，常数 <img class="inline-scan" src="../../scans/p0249/i021.png" alt="原书行内记号" width="34" height="41" style="width:0.396em;height:auto;vertical-align:-0.012em"> 的含义若考虑时刻 <img class="inline-scan" src="../notation/p0249/m008.png" alt="原书行内记号" width="226" height="63" style="width:2.633em;height:auto;vertical-align:-0.027em"> 则立即显而易见；在该时刻 <img class="inline-scan" src="../notation/p0249/m009.png" alt="原书行内记号" width="280" height="77" style="width:3.262em;height:auto;vertical-align:-0.179em">，我们发现

<a id="page-250"></a>

## 第 225 页

[原始扫描页](../../scans/p0250.png)

[![原书图文，第 225 页](../../scans/p0250/b001.png)](../../scans/p0250/b001.png)

<img class="inline-scan" src="../notation/p0250/m001.png" alt="原书行内记号" width="233" height="60" style="width:2.768em;height:auto;vertical-align:-0.218em"> 是所考虑时间段的起始时刻的量，因此我们可以写成

[![原书图文，第 225 页](../../scans/p0250/b002.png)](../../scans/p0250/b002.png)

一个典型的例子是放射性衰变。总数量 <img class="inline-scan" src="../../scans/p0250/i001.png" alt="原书行内记号" width="42" height="57" style="width:0.499em;height:auto;vertical-align:-0.190em"> 的放射性物质减少的速率，在任何时刻都与该时刻存在的总数量成正比；这是先验上合理的，因为物质的每一部分都以与其他任何部分相同的速度减少。因此，物质数量 <img class="inline-scan" src="../notation/p0250/m002.png" alt="原书行内记号" width="43" height="58" style="width:0.511em;height:auto;vertical-align:-0.207em"> 作为时间的函数满足如下形式的关系式 <img class="inline-scan" src="../notation/p0250/m003.png" alt="原书行内记号" width="378" height="81" style="width:4.491em;height:auto;vertical-align:-0.195em">，其中 <img class="inline-scan" src="../notation/p0250/m004.png" alt="原书行内记号" width="46" height="63" style="width:0.547em;height:auto;vertical-align:-0.017em"> 取正值，因为我们处理的是递减量。因此，物质的数量由 <img class="inline-scan" src="../notation/p0250/m005.png" alt="原书行内记号" width="137" height="59" style="width:1.628em;height:auto;vertical-align:-0.194em"> 表示为时间的函数，其中 <img class="inline-scan" src="../notation/p0250/m006.png" alt="原书行内记号" width="72" height="60" style="width:0.855em;height:auto;vertical-align:-0.206em"> 为所考虑时间段的起始时刻物质的量。

[![原书图文，第 225 页](../../scans/p0250/b003.png)](../../scans/p0250/b003.png)

经过一定时间 <img class="inline-scan" src="../notation/p0250/m007.png" alt="原书行内记号" width="42" height="37" style="width:0.499em;height:auto;vertical-align:-0.005em">，放射性物质的量将减少至其原始量的一半。这种所谓的半衰期由方程给出

[![原书图文，第 225 页](../../scans/p0250/b004.png)](../../scans/p0250/b004.png)

由此我们立即得到 <img class="inline-scan" src="../notation/p0250/m008.png" alt="原书行内记号" width="483" height="89" style="width:5.739em;height:auto;vertical-align:-0.265em"> <img class="inline-scan" src="../../scans/p0250/i009.png" alt="原书行内记号" width="55" height="42" style="width:0.660em;height:auto;vertical-align:-0.036em">。<img class="inline-scan" src="../../scans/p0250/i010.png" alt="原书行内记号" width="42" height="41" style="width:0.504em;height:auto;vertical-align:-0.012em"> 体向 <img class="inline-scan" src="../../scans/p0250/i011.png" alt="原书行内记号" width="42" height="41" style="width:0.504em;height:auto;vertical-align:0.000em"> 周围介质的冷却或加热。指数函数出现的另一个典型例子是物体的冷却，例如，一块温度均匀的金属板浸入温度较低的很大浴槽中。我们假设周围浴槽很大，其温度不受冷却过程的影响。我们进一步假设，在每一时刻，浸入体的各部分温度相同，且温度变化的速率与物体温度和周围介质温度之差成正比（牛顿冷却定律）。

如果我们将时间记为 <img class="inline-scan" src="../../scans/p0250/i013.png" alt="原书行内记号" width="40" height="39" style="width:0.475em;height:auto;vertical-align:0.000em">，而将温差记为

[![原书图文，第 225 页](../../scans/p0250/b005.png)](../../scans/p0250/b005.png)

物体和浴盆由 <img class="inline-scan" src="../notation/p0250/m009.png" alt="原书行内记号" width="323" height="82" style="width:3.838em;height:auto;vertical-align:-0.243em"> 该冷却定律表示为方程

[![原书图文，第 225 页](../../scans/p0250/b006.png)](../../scans/p0250/b006.png)

其中 <img class="inline-scan" src="../notation/p0250/m010.png" alt="原书行内记号" width="45" height="64" style="width:0.535em;height:auto;vertical-align:-0.041em"> 为一个正常数（其值是该物质的一种物理特性）。从这一微分方程出发，该方程表达了在给定瞬间冷却过程的影响，借助公式 <img class="inline-scan" src="../notation/p0250/m011.png" alt="原书行内记号" width="372" height="89" style="width:4.420em;height:auto;vertical-align:-0.302em"> 我们得到一个“积分定律”，该定律给出了任意时刻 <img class="inline-scan" src="../../scans/p0250/i016.png" alt="原书行内记号" width="42" height="38" style="width:0.499em;height:auto;vertical-align:0.024em"> 的温度，形式如下

[![原书图文，第 225 页](../../scans/p0250/b007.png)](../../scans/p0250/b007.png)

<a id="page-251"></a>

## 第 226 页

[原始扫描页](../../scans/p0251.png)

[![原书图文，第 226 页](../../scans/p0251/b001.png)](../../scans/p0251/b001.png)

这表明温度呈“指数”下降并趋于等于外部温度。发生这一过程的快慢由数值 <img class="inline-scan" src="../../scans/p0251/i001.png" alt="原书行内记号" width="65" height="64" style="width:0.757em;height:auto;vertical-align:-0.023em"> 表示。如同以往，常数 <img class="inline-scan" src="../../scans/p0251/i002.png" alt="原书行内记号" width="34" height="42" style="width:0.396em;height:auto;vertical-align:0.012em"> 的意义是时刻 <img class="inline-scan" src="../../scans/p0251/i003.png" alt="原书行内记号" width="228" height="75" style="width:2.656em;height:auto;vertical-align:-0.198em"> <img class="inline-scan" src="../notation/p0251/m001.png" alt="原书行内记号" width="254" height="61" style="width:2.959em;height:auto;vertical-align:-0.179em"> 的初始温度，因此我们的冷却定律可写成如下形式

[![原书图文，第 226 页](../../scans/p0251/b002.png)](../../scans/p0251/b002.png)

显然，同样的讨论也适用于物体的加热。唯一的区别在于，在此情况下，初始温差 <img class="inline-scan" src="../notation/p0251/m002.png" alt="原书行内记号" width="72" height="60" style="width:0.839em;height:auto;vertical-align:-0.238em"> 为负值而非正值。

<img class="inline-scan" src="../../scans/p0251/i005.png" alt="原书行内记号" width="61" height="62" style="width:0.739em;height:auto;vertical-align:-0.036em"> 大气压随地球表面以上高度的变化

[![原书图文，第 226 页](../../scans/p0251/b003.png)](../../scans/p0251/b003.png)

指数公式的又一实例出现在大气压随高度变化时：我们利用 <img class="inline-scan" src="../../scans/p0251/i006.png" alt="原书行内记号" width="93" height="81" style="width:1.083em;height:auto;vertical-align:-0.198em"> 中的物理事实，即大气压等于单位面积表面上方垂直空气柱的重量，并利用 <img class="inline-scan" src="../notation/p0251/m003.png" alt="原书行内记号" width="95" height="84" style="width:1.107em;height:auto;vertical-align:-0.202em"> 中的波义耳定律，该定律指出，给定高度处空气的 <img class="inline-scan" src="../../scans/p0251/i008.png" alt="原书行内记号" width="51" height="63" style="width:0.594em;height:auto;vertical-align:-0.245em"> 压强

[![原书图文，第 226 页](../../scans/p0251/b004.png)](../../scans/p0251/b004.png)

恒定的温度与空气的密度 <img class="inline-scan" src="../notation/p0251/expr-dbbea90fe96560.png" alt="原书行内公式" width="45" height="44" style="width:0.524em;height:auto;vertical-align:-0.016em"> 成正比。波义耳定律用符号表示为 <img class="inline-scan" src="../notation/p0251/m004.png" alt="原书行内记号" width="284" height="66" style="width:3.309em;height:auto;vertical-align:-0.284em">，其中 <img class="inline-scan" src="../notation/p0251/m005.png" alt="原书行内记号" width="45" height="44" style="width:0.524em;height:auto;vertical-align:-0.028em"> 是一个依赖于空气特定物理性质的常数。我们的问题是确定 <img class="inline-scan" src="../../scans/p0251/i010.png" alt="原书行内记号" width="312" height="84" style="width:3.635em;height:auto;vertical-align:-0.268em"> 作为地表以上高度 <img class="inline-scan" src="../../scans/p0251/i011.png" alt="原书行内记号" width="52" height="63" style="width:0.606em;height:auto;vertical-align:-0.012em"> 的函数。

如果通过<img class="inline-scan" src="../notation/p0251/m006.png" alt="原书行内记号" width="84" height="66" style="width:0.979em;height:auto;vertical-align:-0.308em">我们用符号  表示地球表面的大气压，即单位面积所支撑的空气柱的总重量，<img class="inline-scan" src="../../scans/p0251/i013.png" alt="原书行内记号" width="47" height="63" style="width:0.548em;height:auto;vertical-align:-0.291em">引力常数，以及由<img class="inline-scan" src="../../scans/p0251/i014.png" alt="原书行内记号" width="137" height="79" style="width:1.596em;height:auto;vertical-align:-0.198em">地球高度 A 处空气的密度，的<img class="inline-scan" src="../notation/p0251/m007.png" alt="原书行内记号" width="257" height="88" style="width:2.994em;height:auto;vertical-align:-0.261em">从列顶向下至高度<a class="formula-context" data-focus="0.10595,0.25512,0.12251,0.43807" href="../../scans/p0251/b005.png" aria-label="在原书图中定位此式">见原式</a>由积分给出<a class="formula-context" data-focus="0.45796,0.25512,0.61540,0.43807" href="../../scans/p0251/b005.png" aria-label="在原书图中定位此式">见原式</a>因此，高度为 <img class="inline-scan" src="../notation/p0251/expr-8ee257f35a9bf9.png" alt="原书行内公式" width="42" height="65" style="width:0.489em;height:auto;vertical-align:-0.040em"> 处的压强为

[![原书图文，第 226 页](../../scans/p0251/b005.png)](../../scans/p0251/b005.png)

通过对微分运算，可得压力 <img class="inline-scan" src="../notation/p0251/expr-2b147b97c0aa2b.png" alt="原书行内公式" width="314" height="90" style="width:3.658em;height:auto;vertical-align:-0.318em"> 与密度 <img class="inline-scan" src="../notation/p0251/expr-7a29f171a00991.png" alt="原书行内公式" width="167" height="82" style="width:1.946em;height:auto;vertical-align:-0.237em"> 之间的如下关系：

[![原书图文，第 226 页](../../scans/p0251/b006.png)](../../scans/p0251/b006.png)

我们现在利用波义耳定律消去方程中的量 <img class="inline-scan" src="../../scans/p0251/i015.png" alt="原书行内记号" width="42" height="43" style="width:0.489em;height:auto;vertical-align:0.023em">，从而得到一个仅含未知压力函数的方程 <img class="inline-scan" src="../../scans/p0251/i016.png" alt="原书行内记号" width="489" height="88" style="width:5.697em;height:auto;vertical-align:-0.256em">。由 <img class="inline-scan" src="../notation/p0251/m008.png" alt="原书行内记号" width="505" height="87" style="width:5.884em;height:auto;vertical-align:-0.272em"> 可知

[![原书图文，第 226 页](../../scans/p0251/b007.png)](../../scans/p0251/b007.png)

<img class="inline-scan" src="../../scans/p0251/i017.png" alt="原书行内记号" width="198" height="77" style="width:2.700em;height:auto;vertical-align:-0.300em"> 是高度为 <img class="inline-scan" src="../../scans/p0251/i018.png" alt="原书行内记号" width="49" height="56" style="width:0.668em;height:auto;vertical-align:0.014em"> 时单位体积空气的重量。

<a id="page-252"></a>

## 第 227 页

[原始扫描页](../../scans/p0252.png)

若如上所述，我们将地表处的压强记为 <img class="inline-scan" src="../../scans/p0252/i001.png" alt="原书行内记号" width="153" height="84" style="width:1.783em;height:auto;vertical-align:-0.245em">，并令其等于 <img class="inline-scan" src="../notation/p0252/m001.png" alt="原书行内记号" width="99" height="66" style="width:1.153em;height:auto;vertical-align:-0.283em">，则立即可得 <img class="inline-scan" src="../notation/p0252/m002.png" alt="原书行内记号" width="250" height="65" style="width:2.913em;height:auto;vertical-align:-0.273em">，从而

[![原书图文，第 227 页](../../scans/p0252/b001.png)](../../scans/p0252/b001.png)

取对数得

[![原书图文，第 227 页](../../scans/p0252/b002.png)](../../scans/p0252/b002.png)

这两个公式应用十分频繁。例如，若已知常数 <img class="inline-scan" src="../notation/p0252/m003.png" alt="原书行内记号" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.039em">，它们使我们能够从气压计读数确定某地的高度，或者通过测量两地的大气压力来确定两地的高度差。同样，若已知大气压力和高度 <img class="inline-scan" src="../../scans/p0252/i009.png" alt="原书行内记号" width="39" height="63" style="width:0.454em;height:auto;vertical-align:-0.012em">，我们可以确定常数 <img class="inline-scan" src="../notation/p0252/m004.png" alt="原书行内记号" width="62" height="56" style="width:0.722em;height:auto;vertical-align:-0.168em">，该常数在气体理论中具有重要意义。

<img class="inline-scan" src="../../scans/p0252/i011.png" alt="原书行内记号" width="56" height="40" style="width:0.679em;height:auto;vertical-align:-0.024em"> <img class="inline-scan" src="../../scans/p0252/i012.png" alt="原书行内记号" width="41" height="41" style="width:0.497em;height:auto;vertical-align:-0.012em"> 的进展 化学中的反应 我们现在考虑一个来自化学的例子，即所谓的单分子反应。我们假设一种物质溶解在大量的溶剂中，例如一定量的蔗糖溶解在水中。如果发生化学反应，则在此情况下化学质量作用定律指出：反应速率与反应物的量成正比。我们假设蔗糖在催化作用下转化为转化糖，并用 <img class="inline-scan" src="../../scans/p0252/i014.png" alt="原书行内记号" width="135" height="78" style="width:1.573em;height:auto;vertical-align:-0.221em"> 表示在时刻 <img class="inline-scan" src="../../scans/p0252/i015.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em"> 仍保持未转化的蔗糖的量。因此，反应速度为 <img class="inline-scan" src="../../scans/p0252/i016.png" alt="原书行内记号" width="282" height="83" style="width:3.285em;height:auto;vertical-align:-0.221em">，并且根据质量作用定律，其方程形式为

[![原书图文，第 227 页](../../scans/p0252/b003.png)](../../scans/p0252/b003.png)

成立，其中 <img class="inline-scan" src="../../scans/p0252/i017.png" alt="原书行内记号" width="45" height="63" style="width:0.524em;height:auto;vertical-align:-0.012em"> 是依赖于反应物质的常数。由此瞬时或微分定律，我们立即得到，如同在 [第 223 页](chapter-03.md#page-248)， 中那样，一个积分定律，它给出了蔗糖量作为时间的函数：

[![原书图文，第 227 页](../../scans/p0252/b004.png)](../../scans/p0252/b004.png)

该公式清楚地表明，化学反应渐近地趋于其最终状态 <img class="inline-scan" src="../notation/p0252/m006.png" alt="原书行内记号" width="229" height="75" style="width:2.668em;height:auto;vertical-align:-0.179em">，即反应物的完全转化。常数 <img class="inline-scan" src="../../scans/p0252/i024.png" alt="原书行内记号" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.035em"> 显然是时间 <img class="inline-scan" src="../../scans/p0252/i025.png" alt="原书行内记号" width="228" height="61" style="width:2.656em;height:auto;vertical-align:0.000em"> 时存在的蔗糖量。

<a id="page-253"></a>

## 第 228 页

[原始扫描页](../../scans/p0253.png)

<img class="inline-scan" src="../../scans/p0253/i001.png" alt="原书行内记号" width="65" height="77" style="width:0.780em;height:auto;vertical-align:-0.192em"> 接通或断开一个电路。作为最后一个例子，我们考虑当电路接通时直接电流的增长，或当电路断开时其衰减。如果 <img class="inline-scan" src="../notation/p0253/m002.png" alt="原书行内记号" width="59" height="60" style="width:0.708em;height:auto;vertical-align:-0.005em"> 是电路的电阻，<img class="inline-scan" src="../../scans/p0253/i004.png" alt="原书行内记号" width="57" height="59" style="width:0.684em;height:auto;vertical-align:-0.012em"> 是电动势（电压），则电流 <img class="inline-scan" src="../notation/p0253/m003.png" alt="原书行内记号" width="41" height="61" style="width:0.492em;height:auto;vertical-align:-0.028em"> 从原来的零值逐渐增加到稳态终值 <img class="inline-scan" src="../../scans/p0253/i008.png" alt="原书行内记号" width="156" height="79" style="width:1.872em;height:auto;vertical-align:-0.204em">。因此，我们必须将 <img class="inline-scan" src="../notation/p0253/m004.png" alt="原书行内记号" width="42" height="60" style="width:0.504em;height:auto;vertical-align:-0.052em"> 视为时间 <img class="inline-scan" src="../../scans/p0253/i010.png" alt="原书行内记号" width="59" height="41" style="width:0.708em;height:auto;vertical-align:-0.012em"> 的函数。电流的增长取决于电路的自感；电路具有一个特征常数 <img class="inline-scan" src="../../scans/p0253/i011.png" alt="原书行内记号" width="75" height="71" style="width:0.900em;height:auto;vertical-align:-0.204em">，即自感系数，其性质如下：当电流

[![原书图文，第 228 页](../../scans/p0253/b001.png)](../../scans/p0253/b001.png)

增加，一个大小为 <img class="inline-scan" src="../notation/p0253/m005.png" alt="原书行内记号" width="278" height="85" style="width:3.336em;height:auto;vertical-align:-0.269em"> 的电动势与外部电动势 <img class="inline-scan" src="../../scans/p0253/i012.png" alt="原书行内记号" width="71" height="70" style="width:0.852em;height:auto;vertical-align:-0.144em"> 相抗衡而产生。根据欧姆定律，即电阻与电流的乘积在每一时刻等于实际有效电压，我们得到关系式

[![原书图文，第 228 页](../../scans/p0253/b002.png)](../../scans/p0253/b002.png)

我们立即得出 <img class="inline-scan" src="../notation/p0253/m006.png" alt="原书行内记号" width="743" height="90" style="width:8.916em;height:auto;vertical-align:-0.292em">，因此由 <img class="inline-scan" src="../notation/p0253/m007.png" alt="原书行内记号" width="556" height="86" style="width:6.672em;height:auto;vertical-align:-0.316em"> <img class="inline-scan" src="../notation/p0253/m008.png" alt="原书行内记号" width="651" height="98" style="width:7.812em;height:auto;vertical-align:-0.316em"> 回顾 <img class="inline-scan" src="../notation/p0253/m009.png" alt="原书行内记号" width="316" height="80" style="width:3.792em;height:auto;vertical-align:-0.220em"> 我们得出 <img class="inline-scan" src="../notation/p0253/m010.png" alt="原书行内记号" width="529" height="88" style="width:6.348em;height:auto;vertical-align:-0.304em">，从而我们得到表达式

[![原书图文，第 228 页](../../scans/p0253/b003.png)](../../scans/p0253/b003.png)

对于电流作为时间的函数。

该表达式表明，当电路闭合时，电流渐近地趋于其稳态值 <img class="inline-scan" src="../../scans/p0253/i013.png" alt="原书行内记号" width="138" height="82" style="width:1.656em;height:auto;vertical-align:-0.204em">。

### 3.5 双曲函数 {#chapter-03-s6}

[![原书图文，第 228 页](../../scans/p0253/b004.png)](../../scans/p0253/b004.png)

<img class="inline-scan" src="../notation/p0253/m011.png" alt="原书行内记号" width="63" height="42" style="width:0.756em;height:auto;vertical-align:-0.041em"> 分析定义：在许多应用中，指数函数以如下形式的组合出现

[![原书图文，第 228 页](../../scans/p0253/b005.png)](../../scans/p0253/b005.png)

引入这些及类似的组合作为特殊函数是方便的；我们按如下方式记号表示它们：

[![原书图文，第 228 页](../../scans/p0253/b006.png)](../../scans/p0253/b006.png)

<a id="page-254"></a>

## 第 229 页

[原始扫描页](../../scans/p0254.png)

[![原书图文，第 229 页](../../scans/p0254/b001.png)](../../scans/p0254/b001.png)

图 3.9。

我们称它们分别为双曲正弦、双曲余弦、双曲正切和双曲余切。函数 <img class="inline-scan" src="../../scans/p0254/i001.png" alt="原书行内记号" width="226" height="75" style="width:2.685em;height:auto;vertical-align:-0.178em"> <img class="inline-scan" src="../notation/p0254/m001.png" alt="原书行内记号" width="243" height="75" style="width:2.887em;height:auto;vertical-align:-0.183em"> 与 <img class="inline-scan" src="../notation/p0254/m002.png" alt="原书行内记号" width="224" height="64" style="width:2.661em;height:auto;vertical-align:-0.041em"> 对所有 <img class="inline-scan" src="../../scans/p0254/i003.png" alt="原书行内记号" width="61" height="55" style="width:0.725em;height:auto;vertical-align:-0.190em"> 的数值均有定义，而对于 <img class="inline-scan" src="../notation/p0254/m003.png" alt="原书行内记号" width="43" height="42" style="width:0.511em;height:auto;vertical-align:-0.029em"> 的余切函数，必须排除点 <img class="inline-scan" src="../notation/p0254/m004.png" alt="原书行内记号" width="193" height="62" style="width:2.293em;height:auto;vertical-align:-0.029em">。这些名称的选择是为了表达与三角函数的一种类比关系；正是这种类比关系——我们将要详细研究它——使得对我们的新函数给予特殊考虑成为必要。在图 <img class="inline-scan" src="../notation/p0254/m005.png" alt="原书行内记号" width="311" height="77" style="width:3.695em;height:auto;vertical-align:-0.171em"> 和图 <img class="inline-scan" src="../notation/p0254/m006.png" alt="原书行内记号" width="136" height="63" style="width:1.616em;height:auto;vertical-align:-0.017em"> 中展示了双曲函数的图像；图 <img class="inline-scan" src="../../scans/p0254/i007.png" alt="原书行内记号" width="100" height="62" style="width:1.188em;height:auto;vertical-align:0.000em"> 中的虚线是函数 <img class="inline-scan" src="../notation/p0254/m007.png" alt="原书行内记号" width="331" height="80" style="width:3.933em;height:auto;vertical-align:-0.195em"> 和 <img class="inline-scan" src="../notation/p0254/m008.png" alt="原书行内记号" width="390" height="81" style="width:4.634em;height:auto;vertical-align:-0.219em"> 的图像，由此可以很容易地构造出函数 <img class="inline-scan" src="../notation/p0254/m009.png" alt="原书行内记号" width="208" height="65" style="width:2.471em;height:auto;vertical-align:-0.041em"> 和 <img class="inline-scan" src="../notation/p0254/m010.png" alt="原书行内记号" width="225" height="64" style="width:2.673em;height:auto;vertical-align:-0.041em"> 的图像。

<img class="inline-scan" src="../../scans/p0254/i011.png" alt="原书行内记号" width="243" height="64" style="width:2.887em;height:auto;vertical-align:-0.024em"> 显然是一个 <img class="inline-scan" src="../../scans/p0254/i012.png" alt="原书行内记号" width="468" height="78" style="width:5.560em;height:auto;vertical-align:-0.202em">，即当 <img class="inline-scan" src="../../scans/p0254/i013.png" alt="原书行内记号" width="42" height="40" style="width:0.499em;height:auto;vertical-align:0.024em"> 被 <img class="inline-scan" src="../notation/p0254/m011.png" alt="原书行内记号" width="133" height="56" style="width:1.580em;height:auto;vertical-align:-0.158em"> 替换时函数值保持不变；而 <img class="inline-scan" src="../notation/p0254/m012.png" alt="原书行内记号" width="207" height="64" style="width:2.459em;height:auto;vertical-align:-0.028em"> 是一个奇函数，即当 <img class="inline-scan" src="../../scans/p0254/i015.png" alt="原书行内记号" width="42" height="39" style="width:0.499em;height:auto;vertical-align:0.036em"> 被 <img class="inline-scan" src="../../scans/p0254/i016.png" alt="原书行内记号" width="252" height="80" style="width:2.994em;height:auto;vertical-align:-0.202em"> 替换时函数值改变符号。

[![原书图文，第 229 页](../../scans/p0254/b003.png)](../../scans/p0254/b003.png)

<a id="page-255"></a>

## 第 230 页

[原始扫描页](../../scans/p0255.png)

[![原书图文，第 230 页](../../scans/p0255/b001.png)](../../scans/p0255/b001.png)

图 3.10。

图 3.11。

<a id="page-256"></a>

## 第 231 页

[原始扫描页](../../scans/p0256.png)

按定义，该函数

[![原书图文，第 231 页](../../scans/p0256/b001.png)](../../scans/p0256/b001.png)

对于 <img class="inline-scan" src="../../scans/p0256/i001.png" alt="原书行内记号" width="59" height="43" style="width:0.708em;height:auto;vertical-align:-0.036em"> 的所有值，它是正的且不小于一；它具有最小值。

[![原书图文，第 231 页](../../scans/p0256/b002.png)](../../scans/p0256/b002.png)

当 <img class="inline-scan" src="../notation/p0256/expr-06fc76e546f528.png" alt="原书行内公式" width="695" height="64" style="width:8.340em;height:auto;vertical-align:-0.040em"> 时，<img class="inline-scan" src="../notation/p0256/m001.png" alt="原书行内记号" width="225" height="64" style="width:2.700em;height:auto;vertical-align:-0.052em"> 与 <img class="inline-scan" src="../notation/p0256/m002.png" alt="原书行内记号" width="209" height="65" style="width:2.508em;height:auto;vertical-align:-0.052em"> 之间的基本关系为

[![原书图文，第 231 页](../../scans/p0256/b003.png)](../../scans/p0256/b003.png)

这直接由定义得出。如果现在用 <img class="inline-scan" src="../../scans/p0256/i003.png" alt="原书行内记号" width="24" height="49" style="width:0.288em;height:auto;vertical-align:-0.012em"> 代替 <img class="inline-scan" src="../../scans/p0256/i004.png" alt="原书行内记号" width="42" height="39" style="width:0.504em;height:auto;vertical-align:0.012em"> 来表示自变量，并写成

[![原书图文，第 231 页](../../scans/p0256/b004.png)](../../scans/p0256/b004.png)

有

[![原书图文，第 231 页](../../scans/p0256/b005.png)](../../scans/p0256/b005.png)

即，坐标为 <img class="inline-scan" src="../notation/p0256/m003.png" alt="原书行内记号" width="798" height="79" style="width:9.576em;height:auto;vertical-align:-0.209em"> 的点沿双曲线 <img class="inline-scan" src="../notation/p0256/m004.png" alt="原书行内记号" width="422" height="80" style="width:5.064em;height:auto;vertical-align:-0.209em"> 运动，当 <img class="inline-scan" src="../notation/p0256/m005.png" alt="原书行内记号" width="27" height="52" style="width:0.324em;height:auto;vertical-align:-0.017em"> 取遍从 <img class="inline-scan" src="../notation/p0256/expr-a8975f87e7f156.png" alt="原书行内公式" width="151" height="44" style="width:1.812em;height:auto;vertical-align:0.007em"> 到 <img class="inline-scan" src="../notation/p0256/expr-93cc4c82a13731.png" alt="原书行内公式" width="173" height="64" style="width:2.076em;height:auto;vertical-align:-0.113em"> 的全部数值时。根据定义方程，<img class="inline-scan" src="../../scans/p0256/i005.png" alt="原书行内记号" width="229" height="75" style="width:2.748em;height:auto;vertical-align:-0.192em"> 及我们的公式表明 <img class="inline-scan" src="../../scans/p0256/i006.png" alt="原书行内记号" width="42" height="57" style="width:0.504em;height:auto;vertical-align:-0.192em"> 取遍整个

[![原书图文，第 231 页](../../scans/p0256/b006.png)](../../scans/p0256/b006.png)

值尺度 <img class="inline-scan" src="../notation/p0256/expr-bd80acebf7e325.png" alt="原书行内公式" width="151" height="44" style="width:1.812em;height:auto;vertical-align:-0.004em"> 至 <img class="inline-scan" src="../notation/p0256/expr-4dbee032007b4f.png" alt="原书行内公式" width="152" height="65" style="width:1.824em;height:auto;vertical-align:-0.124em"> 随 <img class="inline-scan" src="../notation/p0256/expr-bf429b62739fd0.png" alt="原书行内公式" width="25" height="53" style="width:0.300em;height:auto;vertical-align:-0.028em"> 而变化；因为若 <img class="inline-scan" src="../notation/p0256/expr-7c0842b6b47a4d.png" alt="原书行内公式" width="26" height="52" style="width:0.312em;height:auto;vertical-align:-0.016em"> 趋于无穷大，则 <img class="inline-scan" src="../notation/p0256/m006.png" alt="原书行内记号" width="85" height="81" style="width:1.020em;height:auto;vertical-align:-0.209em"> 也随之趋于无穷大，而 <img class="inline-scan" src="../notation/p0256/m007.png" alt="原书行内记号" width="106" height="67" style="width:1.272em;height:auto;vertical-align:-0.041em"> 趋于零。因此，我们可以更精确地表述：

当 <img class="inline-scan" src="../notation/p0256/expr-4d35fb6e600e80.png" alt="原书行内公式" width="25" height="52" style="width:0.300em;height:auto;vertical-align:-0.016em"> 从 <img class="inline-scan" src="../notation/p0256/expr-afc7d2098d3279.png" alt="原书行内公式" width="151" height="44" style="width:1.812em;height:auto;vertical-align:0.008em"> 变化到 <img class="inline-scan" src="../notation/p0256/expr-aaf3db587f83e0.png" alt="原书行内公式" width="174" height="69" style="width:2.088em;height:auto;vertical-align:-0.160em"> 时，方程 <img class="inline-scan" src="../notation/p0256/expr-3a58db668e4495.png" alt="原书行内公式" width="788" height="80" style="width:9.456em;height:auto;vertical-align:-0.172em"> 给出双曲线的一支，即右支。

[![原书图文，第 231 页](../../scans/p0256/b007.png)](../../scans/p0256/b007.png)

<img class="inline-scan" src="../../scans/p0256/i008.png" alt="原书行内记号" width="60" height="61" style="width:0.750em;height:auto;vertical-align:-0.025em"> 加法公式与微分公式 由定义我们得到双曲函数的加法公式：

[![原书图文，第 231 页](../../scans/p0256/b008.png)](../../scans/p0256/b008.png)

若写成，则证明可立即得出。

[![原书图文，第 231 页](../../scans/p0256/b009.png)](../../scans/p0256/b009.png)

并将这些方程插入

[![原书图文，第 231 页](../../scans/p0256/b010.png)](../../scans/p0256/b010.png)

在这些公式与相应的三角函数公式之间，存在着显著的类比。加法定理中唯一的区别在于第一个公式中有一个符号的差异。

<a id="page-257"></a>

## 第 232 页

[原始扫描页](../../scans/p0257.png)

相应的类比也适用于微分公式。记住 <img class="inline-scan" src="../../scans/p0257/i001.png" alt="原书行内记号" width="478" height="82" style="width:5.736em;height:auto;vertical-align:-0.252em">，我们很容易得出

[![原书图文，第 232 页](../../scans/p0257/b001.png)](../../scans/p0257/b001.png)

由前两个方程可直接得出，<img class="inline-scan" src="../../scans/p0257/i002.png" alt="原书行内记号" width="389" height="74" style="width:4.668em;height:auto;vertical-align:-0.216em"> 和 <img class="inline-scan" src="../notation/p0257/m001.png" alt="原书行内记号" width="376" height="77" style="width:4.508em;height:auto;vertical-align:-0.173em"> 是微分方程的解。

[![原书图文，第 232 页](../../scans/p0257/b002.png)](../../scans/p0257/b002.png)

这再次仅与所满足的类似方程在符号上有所不同。

[![原书图文，第 232 页](../../scans/p0257/b003.png)](../../scans/p0257/b003.png)

通过三角函数 <img class="inline-scan" src="../notation/p0257/m002.png" alt="原书行内记号" width="178" height="46" style="width:2.136em;height:auto;vertical-align:-0.064em"> 和 <img class="inline-scan" src="../notation/p0257/m003.png" alt="原书行内记号" width="163" height="64" style="width:1.956em;height:auto;vertical-align:-0.052em">（参见 [第 171 页](chapter-02.md#page-196)）。 <img class="inline-scan" src="../../scans/p0257/i004.png" alt="原书行内记号" width="59" height="41" style="width:0.753em;height:auto;vertical-align:-0.013em"> 反双曲函数，第 171 页）。

[![原书图文，第 232 页](../../scans/p0257/b004.png)](../../scans/p0257/b004.png)

对于双曲函数 <img class="inline-scan" src="../notation/p0257/m005.png" alt="原书行内记号" width="804" height="77" style="width:9.648em;height:auto;vertical-align:-0.209em">，存在对应的反函数，我们将其记为

[![原书图文，第 232 页](../../scans/p0257/b005.png)](../../scans/p0257/b005.png)

由于函数 <img class="inline-scan" src="../notation/p0257/m006.png" alt="原书行内记号" width="193" height="64" style="width:2.316em;height:auto;vertical-align:-0.041em"> 在区间 <img class="inline-scan" src="../notation/p0257/expr-daf41349a20df4.png" alt="原书行内公式" width="615" height="69" style="width:7.380em;height:auto;vertical-align:-0.173em"> 上单调 <img class="inline-scan" src="../notation/p0257/m007.png" alt="原书行内记号" width="380" height="89" style="width:4.560em;height:auto;vertical-align:-0.317em">，因此对于 <img class="inline-scan" src="../../scans/p0257/i005.png" alt="原书行内记号" width="69" height="58" style="width:0.828em;height:auto;vertical-align:-0.192em"> 的所有值，其逆函数是唯一确定的；另一方面，只需观察图形（见

[![原书图文，第 232 页](../../scans/p0257/b006.png)](../../scans/p0257/b006.png)

图 <img class="inline-scan" src="../notation/p0257/expr-1fc270f8d7ee5a.png" alt="原书行内公式" width="398" height="86" style="width:4.776em;height:auto;vertical-align:-0.292em"> 表明 <img class="inline-scan" src="../notation/p0257/expr-b49f2b798ebb4c.png" alt="原书行内公式" width="468" height="64" style="width:5.616em;height:auto;vertical-align:-0.040em"> 并非唯一确定，而是存在符号歧义，因为对于给定的 <img class="inline-scan" src="../notation/p0257/m008.png" alt="原书行内记号" width="43" height="40" style="width:0.516em;height:auto;vertical-align:-0.005em"> 值，不仅对应着数 <img class="inline-scan" src="../../scans/p0257/i007.png" alt="原书行内记号" width="23" height="49" style="width:0.276em;height:auto;vertical-align:-0.012em">，还对应着数 <img class="inline-scan" src="../notation/p0257/m009.png" alt="原书行内记号" width="119" height="52" style="width:1.428em;height:auto;vertical-align:-0.041em">。由于 <img class="inline-scan" src="../notation/p0257/m010.png" alt="原书行内记号" width="366" height="77" style="width:4.392em;height:auto;vertical-align:-0.185em"> 对于所有 <img class="inline-scan" src="../notation/p0257/m011.png" alt="原书行内记号" width="46" height="64" style="width:0.552em;height:auto;vertical-align:-0.161em"> 值，其逆 <img class="inline-scan" src="../notation/p0257/m012.png" alt="原书行内记号" width="316" height="63" style="width:3.792em;height:auto;vertical-align:-0.017em"> 仅定义于

[![原书图文，第 232 页](../../scans/p0257/b007.png)](../../scans/p0257/b007.png)

我们可以很容易地通过把数量 <img class="inline-scan" src="../notation/p0257/m013.png" alt="原书行内记号" width="231" height="67" style="width:2.772em;height:auto;vertical-align:-0.029em"> 视为定义中的量，将这些反函数用对数来表示。

[![原书图文，第 232 页](../../scans/p0257/b008.png)](../../scans/p0257/b008.png)

作为未知量，并求解这些（二次）方程以求得 <img class="inline-scan" src="../../scans/p0257/i009.png" alt="原书行内记号" width="66" height="42" style="width:0.792em;height:auto;vertical-align:0.012em">。

[![原书图文，第 232 页](../../scans/p0257/b009.png)](../../scans/p0257/b009.png)

由于 <img class="inline-scan" src="../notation/p0257/m014.png" alt="原书行内记号" width="228" height="66" style="width:2.736em;height:auto;vertical-align:-0.029em"> 只能取正值，因此第二个方程中的平方根必须取正号，而

[![原书图文，第 232 页](../../scans/p0257/b010.png)](../../scans/p0257/b010.png)

符号 <img class="inline-scan" src="../../scans/p0257/i011.png" alt="原书行内记号" width="19" height="30" style="width:0.268em;height:auto;vertical-align:0.268em"> 等，<img class="inline-scan" src="../../scans/p0257/i012.png" alt="原书行内记号" width="261" height="62" style="width:3.685em;height:auto;vertical-align:-0.155em"> 等，<img class="inline-scan" src="../notation/p0257/m015.png" alt="原书行内记号" width="79" height="54" style="width:1.115em;height:auto;vertical-align:-0.033em"> 注，[第 54 页](chapter-01.md#page-79)。 第 54 页。

[![原书图文，第 232 页](../../scans/p0257/b011.png)](../../scans/p0257/b011.png)

<a id="page-258"></a>

## 第 233 页

[原始扫描页](../../scans/p0258.png)

首先，符号之一均可能（这对应于上述的不确定性）。在对数形式中，<img class="inline-scan" src="../../scans/p0258/i001.png" alt="原书行内记号" width="342" height="84" style="width:4.188em;height:auto;vertical-align:-0.294em"> 因此

[![原书图文，第 233 页](../../scans/p0258/b001.png)](../../scans/p0258/b001.png)

在 <img class="inline-scan" src="../../scans/p0258/i002.png" alt="原书行内记号" width="315" height="62" style="width:3.857em;height:auto;vertical-align:-0.024em"> 的情况下，变量 <img class="inline-scan" src="../../scans/p0258/i003.png" alt="原书行内记号" width="40" height="38" style="width:0.490em;height:auto;vertical-align:0.012em"> 被限制在区间 <img class="inline-scan" src="../notation/p0258/m001.png" alt="原书行内记号" width="230" height="77" style="width:2.816em;height:auto;vertical-align:-0.213em"> 内，而 <img class="inline-scan" src="../notation/p0258/m002.png" alt="原书行内记号" width="302" height="78" style="width:3.698em;height:auto;vertical-align:-0.201em"> 对所有 <img class="inline-scan" src="../../scans/p0258/i005.png" alt="原书行内记号" width="60" height="56" style="width:0.735em;height:auto;vertical-align:-0.196em"> 的值均有定义。方程 <img class="inline-scan" src="../notation/p0258/m003.png" alt="原书行内记号" width="134" height="83" style="width:1.641em;height:auto;vertical-align:-0.250em"> 给出两个值，

[![原书图文，第 233 页](../../scans/p0258/b002.png)](../../scans/p0258/b002.png)

并且对于 <img class="inline-scan" src="../notation/p0258/m004.png" alt="原书行内记号" width="336" height="76" style="width:4.114em;height:auto;vertical-align:-0.200em">，对应于 <img class="inline-scan" src="../notation/p0258/m005.png" alt="原书行内记号" width="336" height="65" style="width:4.114em;height:auto;vertical-align:-0.053em"> 的两个分支。由于

[![原书图文，第 233 页](../../scans/p0258/b003.png)](../../scans/p0258/b003.png)

这两个 <img class="inline-scan" src="../../scans/p0258/i009.png" alt="原书行内记号" width="313" height="62" style="width:3.833em;height:auto;vertical-align:-0.012em"> 值的和为零，这与前述 <img class="inline-scan" src="../../scans/p0258/i010.png" alt="原书行内记号" width="24" height="50" style="width:0.294em;height:auto;vertical-align:-0.012em"> 符号的歧义相一致。

双曲正切与双曲余切的逆函数可以类似地定义，并且也可以用对数表示。我们将这些函数记为 <img class="inline-scan" src="../notation/p0258/m006.png" alt="原书行内记号" width="333" height="63" style="width:4.078em;height:auto;vertical-align:-0.042em"> 和 <img class="inline-scan" src="../notation/p0258/m007.png" alt="原书行内记号" width="74" height="46" style="width:0.906em;height:auto;vertical-align:-0.042em">，用 <img class="inline-scan" src="../notation/p0258/m008.png" alt="原书行内记号" width="70" height="57" style="width:0.857em;height:auto;vertical-align:-0.176em"> 表示双曲余切；通过处处用 <img class="inline-scan" src="../notation/p0258/m009.png" alt="原书行内记号" width="62" height="57" style="width:0.759em;height:auto;vertical-align:-0.189em"> 表示自变量，我们便可轻易地得到

[![原书图文，第 233 页](../../scans/p0258/b004.png)](../../scans/p0258/b004.png)

在区间 <img class="inline-scan" src="../notation/p0258/expr-cb29529b866604.png" alt="原书行内公式" width="471" height="75" style="width:5.767em;height:auto;vertical-align:-0.152em"> 内，在区间 <img class="inline-scan" src="../notation/p0258/expr-eebffb9a0fb65f.png" alt="原书行内公式" width="569" height="76" style="width:6.967em;height:auto;vertical-align:-0.152em"> 内，这些反函数的求导可由读者自行完成；他可以使用反函数求导法则，或者结合这些反函数的对数表达式使用链式法则。若 <img class="inline-scan" src="../../scans/p0258/i012.png" alt="原书行内记号" width="42" height="40" style="width:0.514em;height:auto;vertical-align:0.024em"> 为自变量，则结果为

[![原书图文，第 233 页](../../scans/p0258/b005.png)](../../scans/p0258/b005.png)

后两个公式并不矛盾，因为第一个仅对 <img class="inline-scan" src="../../scans/p0258/i013.png" alt="原书行内记号" width="435" height="70" style="width:5.327em;height:auto;vertical-align:-0.110em"> 成立，而第二个仅对 <img class="inline-scan" src="../notation/p0258/m010.png" alt="原书行内记号" width="281" height="72" style="width:3.441em;height:auto;vertical-align:-0.091em"> 和 <img class="inline-scan" src="../notation/p0258/m011.png" alt="原书行内记号" width="221" height="72" style="width:2.706em;height:auto;vertical-align:-0.079em"> 成立。导数 <img class="inline-scan" src="../../scans/p0258/i015.png" alt="原书行内记号" width="376" height="91" style="width:4.604em;height:auto;vertical-align:-0.306em"> 的两个值，由公式中的符号 <img class="inline-scan" src="../../scans/p0258/i016.png" alt="原书行内记号" width="62" height="63" style="width:0.759em;height:auto;vertical-align:-0.147em"> 表示，对应于该函数的两个不同分支。

[![原书图文，第 233 页](../../scans/p0258/b006.png)](../../scans/p0258/b006.png)

<a id="page-259"></a>

## 第 234 页

[原始扫描页](../../scans/p0259.png)

[![原书图文，第 234 页](../../scans/p0259/b001.png)](../../scans/p0259/b001.png)

<img class="inline-scan" src="../notation/p0259/m001.png" alt="原书行内记号" width="64" height="63" style="width:0.777em;height:auto;vertical-align:-0.054em"> 进一步的类比 双曲函数与三角函数之间的相似性并非偶然。当我们考虑这些函数的虚数自变量时，这些类比的更深层来源便显现出来，正如我们将在后面的第 <img class="inline-scan" src="../../scans/p0259/i001.png" alt="原书行内记号" width="159" height="60" style="width:1.852em;height:auto;vertical-align:-0.012em"> 节中所做的那样。那时我们将能够

[![原书图文，第 234 页](../../scans/p0259/b002.png)](../../scans/p0259/b002.png)

为了将 <img class="inline-scan" src="../notation/p0259/expr-6de4cea8120911.png" alt="原书行内公式" width="224" height="64" style="width:2.610em;height:auto;vertical-align:-0.027em"> 与 <img class="inline-scan" src="../notation/p0259/expr-38991bbc0ee57f.png" alt="原书行内公式" width="253" height="81" style="width:2.948em;height:auto;vertical-align:-0.213em"> 对应起来，并将 <img class="inline-scan" src="../notation/p0259/expr-39e681d3888abe.png" alt="原书行内公式" width="209" height="65" style="width:2.435em;height:auto;vertical-align:-0.039em"> 与 <img class="inline-scan" src="../notation/p0259/expr-032ad22687fb61.png" alt="原书行内公式" width="430" height="86" style="width:5.010em;height:auto;vertical-align:-0.237em"> 对应起来，其中 <img class="inline-scan" src="../../scans/p0259/i002.png" alt="原书行内记号" width="357" height="99" style="width:4.159em;height:auto;vertical-align:-0.128em">这一事实表明，每一个涉及三角函数的关系，都有双曲函数的对应关系。其中许多类比具有有趣的几何或物理解释。（另见第 <img class="inline-scan" src="../../scans/p0259/i003.png" alt="原书行内记号" width="357" height="84" style="width:4.159em;height:auto;vertical-align:-0.268em"> 章。在上述将双曲线表示为数量 <img class="inline-scan" src="../notation/p0259/m002.png" alt="原书行内记号" width="47" height="65" style="width:0.548em;height:auto;vertical-align:-0.179em"> 的表示中，我们并未赋予“参数”<img class="inline-scan" src="../notation/p0259/m003.png" alt="原书行内记号" width="27" height="52" style="width:0.315em;height:auto;vertical-align:-0.051em"> 本身任何几何意义。）我们现在回到这个问题，并发现三角函数与双曲函数之间又存在一个进一步的类比。

[![原书图文，第 234 页](../../scans/p0259/b003.png)](../../scans/p0259/b003.png)

如果我们将方程 <img class="inline-scan" src="../notation/p0259/expr-10301ec550a307.png" alt="原书行内公式" width="420" height="80" style="width:4.893em;height:auto;vertical-align:-0.214em"> 所表示的圆通过参数 <img class="inline-scan" src="../notation/p0259/m004.png" alt="原书行内记号" width="26" height="53" style="width:0.303em;height:auto;vertical-align:-0.028em"> 表示为 <img class="inline-scan" src="../../scans/p0259/i007.png" alt="原书行内记号" width="731" height="77" style="width:8.517em;height:auto;vertical-align:-0.186em"> 的形式，那么我们可以将数量 <img class="inline-scan" src="../notation/p0259/m005.png" alt="原书行内记号" width="26" height="53" style="width:0.303em;height:auto;vertical-align:-0.028em"> 解释为一个角，或者解释为沿圆周测量的弧长 <img class="inline-scan" src="../../scans/p0259/i009.png" alt="原书行内记号" width="107" height="44" style="width:1.247em;height:auto;vertical-align:-0.012em">；然而，我们也可以将 <img class="inline-scan" src="../../scans/p0259/i010.png" alt="原书行内记号" width="24" height="50" style="width:0.280em;height:auto;vertical-align:-0.012em"> 视为与该角相对应的圆扇形面积的两倍，该面积的正负取决于角是正还是负。

[![原书图文，第 234 页](../../scans/p0259/b004.png)](../../scans/p0259/b004.png)

我们现在同样指出，对于双曲函数，

[![原书图文，第 234 页](../../scans/p0259/b005.png)](../../scans/p0259/b005.png)

数量 <img class="inline-scan" src="../notation/p0259/expr-b62eb15daab612.png" alt="原书行内公式" width="27" height="53" style="width:0.315em;height:auto;vertical-align:-0.050em"> 是双曲线 <img class="inline-scan" src="../notation/p0259/expr-ac928b0b63cafd.png" alt="原书行内公式" width="423" height="80" style="width:4.928em;height:auto;vertical-align:-0.202em"> 中如图 <img class="inline-scan" src="../../scans/p0259/i015.png" alt="原书行内记号" width="188" height="65" style="width:2.190em;height:auto;vertical-align:-0.035em"> 所示阴影部分对应的双曲扇形的两倍。这就是 <img class="inline-scan" src="../../scans/p0259/i016.png" alt="原书行内记号" width="23" height="50" style="width:0.268em;height:auto;vertical-align:-0.023em"> 在此方面的解释。

[![原书图文，第 234 页](../../scans/p0259/b006.png)](../../scans/p0259/b006.png)

那些解释了为何给反双曲函数命名为 <img class="inline-scan" src="../notation/p0259/expr-364b68d8af7831.png" alt="原书行内公式" width="468" height="65" style="width:5.452em;height:auto;vertical-align:-0.027em"> 和 <img class="inline-scan" src="../notation/p0259/expr-535ffe00b8c7ba.png" alt="原书行内公式" width="455" height="78" style="width:5.301em;height:auto;vertical-align:-0.179em"> 的区域。<img class="inline-scan" src="../../scans/p0259/i017.png" alt="原书行内记号" width="26" height="37" style="width:0.303em;height:auto;vertical-align:0.315em"> 若通过坐标变换将双曲线置于其渐近线作为坐标轴，则证明可轻易获得。

[![原书图文，第 234 页](../../scans/p0259/b007.png)](../../scans/p0259/b007.png)

或者，用这些新坐标，双曲线的方程为 <img class="inline-scan" src="../notation/p0259/m006.png" alt="原书行内记号" width="270" height="83" style="width:3.146em;height:auto;vertical-align:-0.215em">。因此，两个直角三角形 <img class="inline-scan" src="../notation/p0259/m007.png" alt="原书行内记号" width="175" height="78" style="width:2.039em;height:auto;vertical-align:-0.191em"> 和 <img class="inline-scan" src="../notation/p0259/m008.png" alt="原书行内记号" width="175" height="62" style="width:2.039em;height:auto;vertical-align:-0.005em"> 的面积均为 <img class="inline-scan" src="../../scans/p0259/i020.png" alt="原书行内记号" width="56" height="80" style="width:0.652em;height:auto;vertical-align:-0.163em">，因为 <img class="inline-scan" src="../notation/p0259/m009.png" alt="原书行内记号" width="126" height="78" style="width:1.468em;height:auto;vertical-align:-0.226em"> 和 <img class="inline-scan" src="../notation/p0259/m010.png" alt="原书行内记号" width="116" height="78" style="width:1.351em;height:auto;vertical-align:-0.215em"> 的长度分别为 <img class="inline-scan" src="../notation/p0259/m011.png" alt="原书行内记号" width="43" height="62" style="width:0.501em;height:auto;vertical-align:-0.249em"> 和 <img class="inline-scan" src="../notation/p0259/m012.png" alt="原书行内记号" width="166" height="85" style="width:1.934em;height:auto;vertical-align:-0.238em">，且面积在

[![原书图文，第 234 页](../../scans/p0259/b008.png)](../../scans/p0259/b008.png)

<img class="inline-scan" src="../../scans/p0259/i023.png" alt="原书行内记号" width="19" height="30" style="width:0.259em;height:auto;vertical-align:0.232em"> 对于另一种证明，参见 [第 372 页](chapter-04.md#page-397)。 <img class="inline-scan" src="../../scans/p0259/i025.png" alt="原书行内记号" width="20" height="30" style="width:0.273em;height:auto;vertical-align:0.245em">。正如符号 <img class="inline-scan" src="../../scans/p0259/i026.png" alt="原书行内记号" width="390" height="42" style="width:5.318em;height:auto;vertical-align:-0.014em"> 指代单位圆的 <img class="inline-scan" src="../../scans/p0259/i027.png" alt="原书行内记号" width="93" height="35" style="width:1.268em;height:auto;vertical-align:0.014em"> 一样，<img class="inline-scan" src="../notation/p0259/m013.png" alt="原书行内记号" width="398" height="55" style="width:5.427em;height:auto;vertical-align:-0.074em"> 指代与双曲线 <img class="inline-scan" src="../notation/p0259/m014.png" alt="原书行内记号" width="380" height="63" style="width:5.182em;height:auto;vertical-align:-0.169em"> 相关联的面积。顺便一提，<img class="inline-scan" src="../notation/p0259/m015.png" alt="原书行内记号" width="22" height="45" style="width:0.300em;height:auto;vertical-align:-0.045em"> 并非双曲线的 <img class="inline-scan" src="../../scans/p0259/i033.png" alt="原书行内记号" width="108" height="40" style="width:1.473em;height:auto;vertical-align:-0.027em"> 的长度。

<a id="page-260"></a>

## 第 235 页

[原始扫描页](../../scans/p0260.png)

[![图 3.12 与图 3.13](../../scans/p0260/b001.png)](../../scans/p0260/b001.png)

**图 3.12**　双曲线 *x*² − *y*² = 1 上的点 *P* = (cosh *t*, sinh *t*)。

**图 3.13**　双曲函数的几何图示。

<a id="page-261"></a>

## 第 236 页

[原始扫描页](../../scans/p0261.png)

问题与图 <img class="inline-scan" src="../../scans/p0261/i001.png" alt="原书行内记号" width="253" height="76" style="width:2.976em;height:auto;vertical-align:-0.188em"> 中的相等。显然，点 <img class="inline-scan" src="../../scans/p0261/i002.png" alt="原书行内记号" width="54" height="61" style="width:0.635em;height:auto;vertical-align:-0.012em"> 和 B 的坐标为

[![原书图文，第 236 页](../../scans/p0261/b001.png)](../../scans/p0261/b001.png)

并相应地，对于我们图形的两倍面积，我们由此得到

[![原书图文，第 236 页](../../scans/p0261/b002.png)](../../scans/p0261/b002.png)

但由 <img class="inline-scan" src="../notation/p0261/m001.png" alt="原书行内记号" width="600" height="86" style="width:7.059em;height:auto;vertical-align:-0.275em"> 可知，这等于 <img class="inline-scan" src="../notation/p0261/m002.png" alt="原书行内记号" width="43" height="65" style="width:0.506em;height:auto;vertical-align:-0.169em">，从而证明了我们的断言。

总之，可以指出，如图 <img class="inline-scan" src="../notation/p0261/m003.png" alt="原书行内记号" width="163" height="75" style="width:1.918em;height:auto;vertical-align:-0.192em"> 所示，双曲函数可以像三角函数在圆上那样，在双曲线上进行图形表示。

[![原书图文，第 236 页](../../scans/p0261/b003.png)](../../scans/p0261/b003.png)

### 3.6 极大值与极小值 {#chapter-03-s7}

我们首先考虑函数的极值理论，并结合二阶导数的几何讨论。

<img class="inline-scan" src="../../scans/p0261/i004.png" alt="原书行内记号" width="62" height="41" style="width:0.783em;height:auto;vertical-align:-0.013em"> 曲线的凸性与凹性 按定义，导数 <img class="inline-scan" src="../../scans/p0261/i005.png" alt="原书行内记号" width="588" height="82" style="width:6.918em;height:auto;vertical-align:-0.212em"> 表示曲线 <img class="inline-scan" src="../../scans/p0261/i006.png" alt="原书行内记号" width="323" height="86" style="width:3.800em;height:auto;vertical-align:-0.259em"> 的斜率。函数 <img class="inline-scan" src="../../scans/p0261/i007.png" alt="原书行内记号" width="175" height="87" style="width:2.059em;height:auto;vertical-align:-0.259em"> 的导数或曲线 <img class="inline-scan" src="../../scans/p0261/i008.png" alt="原书行内记号" width="301" height="86" style="width:3.541em;height:auto;vertical-align:-0.282em"> 的斜率由导数 <img class="inline-scan" src="../../scans/p0261/i009.png" alt="原书行内记号" width="403" height="87" style="width:4.741em;height:auto;vertical-align:-0.282em"> <img class="inline-scan" src="../notation/p0261/m004.png" alt="原书行内记号" width="664" height="85" style="width:7.812em;height:auto;vertical-align:-0.240em">、<img class="inline-scan" src="../notation/p0261/m005.png" alt="原书行内记号" width="173" height="83" style="width:2.035em;height:auto;vertical-align:-0.228em"> 的二阶导数及更高阶导数给出。如果二阶导数 <img class="inline-scan" src="../../scans/p0261/i014.png" alt="原书行内记号" width="183" height="88" style="width:2.153em;height:auto;vertical-align:-0.271em"> 在某点 <img class="inline-scan" src="../../scans/p0261/i015.png" alt="原书行内记号" width="198" height="43" style="width:2.329em;height:auto;vertical-align:-0.012em"> 处为正，由于连续性（我们假设）它在某 <img class="inline-scan" src="../notation/p0261/m006.png" alt="原书行内记号" width="519" height="88" style="width:6.106em;height:auto;vertical-align:-0.286em"> 内于该点 <img class="inline-scan" src="../notation/p0261/m007.png" alt="原书行内记号" width="280" height="63" style="width:3.294em;height:auto;vertical-align:-0.039em"> 处为正，在此邻域内导数 <img class="inline-scan" src="../notation/p0261/m008.png" alt="原书行内记号" width="178" height="91" style="width:2.094em;height:auto;vertical-align:-0.298em"> 随 <img class="inline-scan" src="../../scans/p0261/i022.png" alt="原书行内记号" width="60" height="42" style="width:0.706em;height:auto;vertical-align:-0.012em"> 的增大而增大。因此，曲线 <img class="inline-scan" src="../../scans/p0261/i023.png" alt="原书行内记号" width="301" height="84" style="width:3.541em;height:auto;vertical-align:-0.259em"> 的凸侧向下，或者“开口”向上。我们称函数 <img class="inline-scan" src="../../scans/p0261/i024.png" alt="原书行内记号" width="152" height="84" style="width:1.788em;height:auto;vertical-align:-0.271em"> 或曲线 <img class="inline-scan" src="../../scans/p0261/i025.png" alt="原书行内记号" width="300" height="83" style="width:3.529em;height:auto;vertical-align:-0.271em"> 为凸的。如果 <img class="inline-scan" src="../../scans/p0261/i026.png" alt="原书行内记号" width="183" height="87" style="width:2.153em;height:auto;vertical-align:-0.271em"> 为负，则曲线与

[![原书图文，第 236 页](../../scans/p0261/b004.png)](../../scans/p0261/b004.png)

函数是凹的。因此，当 <img class="inline-scan" src="../notation/p0261/expr-054eb1d221d634.png" alt="原书行内公式" width="569" height="89" style="width:6.694em;height:auto;vertical-align:-0.287em"> 时，曲线在点的邻域内位于切线上方；而当 <img class="inline-scan" src="../notation/p0261/expr-1453ea7d2ffc90.png" alt="原书行内公式" width="366" height="90" style="width:4.306em;height:auto;vertical-align:-0.275em"> <img class="inline-scan" src="../../scans/p0261/i027.png" alt="原书行内记号" width="20" height="30" style="width:0.276em;height:auto;vertical-align:0.234em"> 时，此处我们利用一个直观上显然的观察：一个在点 <img class="inline-scan" src="../../scans/p0261/i029.png" alt="原书行内记号" width="59" height="46" style="width:0.814em;height:auto;vertical-align:-0.124em"> 处取正值 <img class="inline-scan" src="../../scans/p0261/i028.png" alt="原书行内记号" width="125" height="73" style="width:1.724em;height:auto;vertical-align:-0.276em"> 的连续函数，对于 <img class="inline-scan" src="../../scans/p0261/i030.png" alt="原书行内记号" width="59" height="45" style="width:0.814em;height:auto;vertical-align:-0.138em"> 的充分小的邻域内的所有点（只要这些点属于 <img class="inline-scan" src="../../scans/p0261/i031.png" alt="原书行内记号" width="85" height="73" style="width:1.172em;height:auto;vertical-align:-0.276em"> 的定义域），也取正值。形式证明是简单的。由 <img class="inline-scan" src="../notation/p0261/m009.png" alt="原书行内记号" width="47" height="57" style="width:0.648em;height:auto;vertical-align:-0.309em"> 在 <img class="inline-scan" src="../notation/p0261/m010.png" alt="原书行内记号" width="61" height="46" style="width:0.841em;height:auto;vertical-align:-0.157em"> 处的连续性可知，对每一个正的 <img class="inline-scan" src="../../scans/p0261/i033.png" alt="原书行内记号" width="29" height="34" style="width:0.400em;height:auto;vertical-align:0.000em">

[![原书图文，第 236 页](../../scans/p0261/b005.png)](../../scans/p0261/b005.png)

不等式 <img class="inline-scan" src="../notation/p0261/expr-dff0296ab24627.png" alt="原书行内公式" width="540" height="78" style="width:7.448em;height:auto;vertical-align:-0.295em"> 在点 <img class="inline-scan" src="../notation/p0261/m012.png" alt="原书行内记号" width="80" height="47" style="width:1.103em;height:auto;vertical-align:-0.130em"> 的充分小的邻域 <img class="inline-scan" src="../notation/p0261/m011.png" alt="原书行内记号" width="374" height="72" style="width:5.159em;height:auto;vertical-align:-0.199em"> 内对所有 <img class="inline-scan" src="../notation/p0261/expr-69d1a1de626c11.png" alt="原书行内公式" width="39" height="35" style="width:0.538em;height:auto;vertical-align:0.022em"> 均成立。由于 <img class="inline-scan" src="../notation/p0261/m013.png" alt="原书行内记号" width="314" height="75" style="width:4.331em;height:auto;vertical-align:-0.282em">，我们可以为 <img class="inline-scan" src="../notation/p0261/m014.png" alt="原书行内记号" width="31" height="35" style="width:0.428em;height:auto;vertical-align:0.008em"> 选择值

[![原书图文，第 236 页](../../scans/p0261/b006.png)](../../scans/p0261/b006.png)

<img class="inline-scan" src="../notation/p0261/expr-d6a0c2f2762e34.png" alt="原书行内公式" width="199" height="74" style="width:2.745em;height:auto;vertical-align:-0.294em"> 使得 <img class="inline-scan" src="../notation/p0261/expr-92ffa474668d82.png" alt="原书行内公式" width="691" height="78" style="width:9.531em;height:auto;vertical-align:-0.294em"> 在某个邻域内。因此，由 <a class="formula-context" data-focus="0.89897,0.00000,0.97503,1.00000" href="../../scans/p0261/b006.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0261/m015.png" alt="原书行内记号" width="935" height="89" style="width:12.897em;height:auto;vertical-align:-0.405em"> 可知 <img class="inline-scan" src="../notation/p0261/m016.png" alt="原书行内记号" width="567" height="76" style="width:7.821em;height:auto;vertical-align:-0.253em">。

<a id="page-262"></a>

## 第 237 页

[原始扫描页](../../scans/p0262.png)

[![原书图文，第 237 页](../../scans/p0262/b001.png)](../../scans/p0262/b001.png)

图 3.14　(a) f″(x) > 0；(b) f″(x) < 0。

它位于切线之下（见图 <img class="inline-scan" src="../notation/p0262/m001.png" alt="原书行内记号" width="185" height="64" style="width:2.155em;height:auto;vertical-align:-0.027em"> 和 <img class="inline-scan" src="../notation/p0262/m002.png" alt="原书行内记号" width="339" height="83" style="width:3.950em;height:auto;vertical-align:-0.225em">，问题 <img class="inline-scan" src="../notation/p0262/m003.png" alt="原书行内记号" width="294" height="87" style="width:3.425em;height:auto;vertical-align:-0.318em"> 及第 5.6 节）。

拐点 仅需在满足 <img class="inline-scan" src="../../scans/p0262/i001.png" alt="原书行内记号" width="368" height="83" style="width:4.287em;height:auto;vertical-align:-0.210em"> 的点处给予特殊考虑。通过此类点时，二阶导数 <img class="inline-scan" src="../../scans/p0262/i002.png" alt="原书行内记号" width="179" height="87" style="width:2.085em;height:auto;vertical-align:-0.256em"> 通常会改变其符号。这样的点将是上述两种情况之间的过渡点；即，在一点的一侧，切线位于曲线上方，而在另一侧位于曲线下方，而在此点处，它

[![原书图文，第 237 页](../../scans/p0262/b002.png)](../../scans/p0262/b002.png)

穿过该曲线（见图 <img class="inline-scan" src="../notation/p0262/m004.png" alt="原书行内记号" width="191" height="80" style="width:2.225em;height:auto;vertical-align:-0.214em">）。这样的点称为曲线的拐点 <img class="inline-scan" src="../notation/p0262/m005.png" alt="原书行内记号" width="190" height="88" style="width:2.214em;height:auto;vertical-align:-0.296em">，相应的切线称为拐点切线。

图 3.15　拐点。

<a id="page-263"></a>

## 第 238 页

[原始扫描页](../../scans/p0263.png)

[![原书图文，第 238 页](../../scans/p0263/b001.png)](../../scans/p0263/b001.png)

最简单的例子是函数 <img class="inline-scan" src="../notation/p0263/m001.png" alt="原书行内记号" width="258" height="78" style="width:3.006em;height:auto;vertical-align:-0.202em"> 即立方抛物线，其 <i>x</i> 轴本身在拐点 <img class="inline-scan" src="../../scans/p0263/i002.png" alt="原书行内记号" width="206" height="60" style="width:2.400em;height:auto;vertical-align:0.000em"> 处是一条拐点切线（见图 <img class="inline-scan" src="../../scans/p0263/i003.png" alt="原书行内记号" width="406" height="84" style="width:4.730em;height:auto;vertical-align:-0.268em">）。另一个例子是函数 <img class="inline-scan" src="../notation/p0263/expr-d44f8945e8202c.png" alt="原书行内公式" width="768" height="86" style="width:8.948em;height:auto;vertical-align:-0.295em">，其

[![原书图文，第 238 页](../../scans/p0263/b002.png)](../../scans/p0263/b002.png)

<img class="inline-scan" src="../notation/p0263/m002.png" alt="原书行内记号" width="1395" height="89" style="width:16.252em;height:auto;vertical-align:-0.260em"> 由于符号 <img class="inline-scan" src="../notation/p0263/m003.png" alt="原书行内记号" width="262" height="83" style="width:3.052em;height:auto;vertical-align:-0.202em"> 在 <img class="inline-scan" src="../notation/p0263/m004.png" alt="原书行内记号" width="230" height="74" style="width:2.680em;height:auto;vertical-align:-0.168em"> 处改变，正弦曲线在原点处有一条倾斜角为 <img class="inline-scan" src="../../scans/p0263/i005.png" alt="原书行内记号" width="81" height="61" style="width:0.944em;height:auto;vertical-align:-0.023em"> 度的切线，该切线相对于 <i>x</i> 轴而言。然而，必须指出，可能存在点 <img class="inline-scan" src="../notation/p0263/m005.png" alt="原书行内记号" width="563" height="89" style="width:6.559em;height:auto;vertical-align:-0.283em">，且符号 <img class="inline-scan" src="../../scans/p0263/i008.png" alt="原书行内记号" width="250" height="86" style="width:2.913em;height:auto;vertical-align:-0.280em"> 随 <img class="inline-scan" src="../../scans/p0263/i009.png" alt="原书行内记号" width="60" height="52" style="width:0.699em;height:auto;vertical-align:-0.186em"> 的增加而不变，此时切线不与曲线相交，而是完全位于曲线的一侧。例如，曲线 <img class="inline-scan" src="../../scans/p0263/i010.png" alt="原书行内记号" width="235" height="78" style="width:2.738em;height:auto;vertical-align:-0.186em"> 虽然对于 <img class="inline-scan" src="../../scans/p0263/i013.png" alt="原书行内记号" width="225" height="61" style="width:2.621em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../../scans/p0263/i014.png" alt="原书行内记号" width="61" height="60" style="width:0.718em;height:auto;vertical-align:-0.047em"> 极大值和 <img class="inline-scan" src="../../scans/p0263/i015.png" alt="原书行内记号" width="634" height="61" style="width:7.459em;height:auto;vertical-align:-0.035em"> 极值，其二阶导数 <img class="inline-scan" src="../../scans/p0263/i012.png" alt="原书行内记号" width="453" height="88" style="width:5.278em;height:auto;vertical-align:-0.268em"> 为零，但整个位于 <i>x</i> 轴之上。驻点 函数 <img class="inline-scan" src="../notation/p0263/m006.png" alt="原书行内记号" width="152" height="81" style="width:1.771em;height:auto;vertical-align:-0.203em"> 在点 <img class="inline-scan" src="../notation/p0263/m007.png" alt="原书行内记号" width="40" height="74" style="width:0.466em;height:auto;vertical-align:-0.121em"> 处取得极大值，是指 <img class="inline-scan" src="../notation/p0263/m008.png" alt="原书行内记号" width="59" height="80" style="width:0.687em;height:auto;vertical-align:-0.203em"> 在点 <img class="inline-scan" src="../notation/p0263/m009.png" alt="原书行内记号" width="39" height="73" style="width:0.454em;height:auto;vertical-align:-0.144em"> 处的值不被 <img class="inline-scan" src="../notation/p0263/m010.png" alt="原书行内记号" width="58" height="79" style="width:0.676em;height:auto;vertical-align:-0.213em"> 在 <img class="inline-scan" src="../notation/p0263/m011.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:0.008em"> 中任何另一点 <img class="inline-scan" src="../notation/p0263/m012.png" alt="原书行内记号" width="42" height="41" style="width:0.489em;height:auto;vertical-align:0.020em"> 处的 <img class="inline-scan" src="../../scans/p0263/i023.png" alt="原书行内记号" width="1241" height="80" style="width:14.458em;height:auto;vertical-align:-0.198em"> 值所超过，其中 <img class="inline-scan" src="../notation/p0263/m013.png" alt="原书行内记号" width="117" height="80" style="width:1.363em;height:auto;vertical-align:-0.202em"> 有定义。<img class="inline-scan" src="../notation/p0263/m014.png" alt="原书行内记号" width="26" height="39" style="width:0.303em;height:auto;vertical-align:0.299em"> 同样地，

[![原书图文，第 238 页](../../scans/p0263/b003.png)](../../scans/p0263/b003.png)

<a class="formula-context" data-focus="0.00435,0.00000,0.01467,1.00000" href="../../scans/p0263/b003.png" aria-label="在原书图中定位此式">见原式</a> 在 <img class="inline-scan" src="../notation/p0263/expr-4cff73375237ce.png" alt="原书行内公式" width="40" height="72" style="width:0.466em;height:auto;vertical-align:-0.109em"> 处有极小值，当 <img class="inline-scan" src="../notation/p0263/expr-d57fc5f671dd5e.png" alt="原书行内公式" width="413" height="82" style="width:4.812em;height:auto;vertical-align:-0.190em"> 对定义域内所有 <img class="inline-scan" src="../notation/p0263/expr-0dfa60c89ad670.png" alt="原书行内公式" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.020em"> 均成立。术语“极值”用于涵盖极大值和极小值。

[![原书图文，第 238 页](../../scans/p0263/b004.png)](../../scans/p0263/b004.png)

例如，函数 <img class="inline-scan" src="../notation/p0263/m015.png" alt="原书行内记号" width="601" height="109" style="width:7.002em;height:auto;vertical-align:-0.226em"> 在 <img class="inline-scan" src="../../scans/p0263/i025.png" alt="原书行内记号" width="467" height="76" style="width:5.441em;height:auto;vertical-align:-0.198em"> 上有定义，其在 <img class="inline-scan" src="../../scans/p0263/i026.png" alt="原书行内记号" width="280" height="69" style="width:3.262em;height:auto;vertical-align:-0.105em"> 处取得极小值，在 <img class="inline-scan" src="../notation/p0263/m016.png" alt="原书行内记号" width="229" height="63" style="width:2.668em;height:auto;vertical-align:-0.028em"> 处取得极大值。很容易给出一些没有极大值的连续函数的例子。

[![原书图文，第 238 页](../../scans/p0263/b005.png)](../../scans/p0263/b005.png)

或有无极小值。因此，<img class="inline-scan" src="../notation/p0263/expr-e2a52ecc86b3d7.png" alt="原书行内公式" width="935" height="88" style="width:10.893em;height:auto;vertical-align:-0.284em">（图 <img class="inline-scan" src="../notation/p0263/expr-e116ba2b93bd03.png" alt="原书行内公式" width="387" height="88" style="width:4.509em;height:auto;vertical-align:-0.296em">）在区域 <img class="inline-scan" src="../notation/p0263/expr-0ee7114e1a1803.png" alt="原书行内公式" width="604" height="66" style="width:7.037em;height:auto;vertical-align:-0.133em"> 内没有最小值；函数 <a class="formula-context" data-focus="0.88988,0.32091,0.98855,0.66655" href="../../scans/p0263/b005.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0263/expr-02f7702f979333.png" alt="原书行内公式" width="102" height="83" style="width:1.188em;height:auto;vertical-align:-0.238em"> 在 <img class="inline-scan" src="../notation/p0263/expr-8fd0dc396ebb7b.png" alt="原书行内公式" width="412" height="72" style="width:4.800em;height:auto;vertical-align:-0.121em"> 上定义，它没有任何极值点。然而，我们回顾第 <img class="inline-scan" src="../../scans/p0263/i028.png" alt="原书行内记号" width="282" height="84" style="width:3.285em;height:auto;vertical-align:-0.291em"> 章中的魏尔斯特拉斯定理：一个在闭有界区间上定义的连续函数，在该区间上恒有最大值（同理，也有最小值）。

我们的目标是寻找一种方法来确定函数或曲线的极值。这一在几何、力学、物理学及其他领域中经常遇到的问题，是微积分在十七世纪发展起来的主要动力之一。

微积分并不提供直接选取函数 <img class="inline-scan" src="../../scans/p0263/i029.png" alt="原书行内记号" width="171" height="79" style="width:1.992em;height:auto;vertical-align:-0.198em"> 极值的方法，但它使我们能够定位所谓的相对极值点，而真正的最大值和最小值必然出现在这些点之中。点 <img class="inline-scan" src="../../scans/p0263/i030.png" alt="原书行内记号" width="37" height="71" style="width:0.431em;height:auto;vertical-align:-0.105em"> 是相对极大值（极小值）<img class="inline-scan" src="../../scans/p0263/i031.png" alt="原书行内记号" width="273" height="78" style="width:3.181em;height:auto;vertical-align:-0.163em">。

[![原书图文，第 238 页](../../scans/p0263/b006.png)](../../scans/p0263/b006.png)

我们称一个严格极大点 <img class="inline-scan" src="../notation/p0263/expr-1469871e6ffd8e.png" alt="原书行内公式" width="34" height="62" style="width:0.469em;height:auto;vertical-align:-0.115em">，如果对于定义域中所有不同于 <img class="inline-scan" src="../notation/p0263/m017.png" alt="原书行内记号" width="51" height="62" style="width:0.703em;height:auto;vertical-align:-0.101em"> 的 <img class="inline-scan" src="../notation/p0263/expr-89e6de61255f18.png" alt="原书行内公式" width="38" height="34" style="width:0.524em;height:auto;vertical-align:0.037em">，都有 <img class="inline-scan" src="../notation/p0263/expr-dbabbad484b9f7.png" alt="原书行内公式" width="350" height="75" style="width:4.828em;height:auto;vertical-align:-0.294em">。

<a id="page-264"></a>

## 第 239 页

[原始扫描页](../../scans/p0264.png)

其最大值（最小值）出现在 <img class="inline-scan" src="../../scans/p0264/i001.png" alt="原书行内记号" width="37" height="72" style="width:0.427em;height:auto;vertical-align:-0.115em">，此处比较的对象并非所有可能的值 <img class="inline-scan" src="../notation/p0264/m001.png" alt="原书行内记号" width="228" height="84" style="width:2.631em;height:auto;vertical-align:-0.224em">，而仅是 <img class="inline-scan" src="../notation/p0264/m002.png" alt="原书行内记号" width="227" height="84" style="width:2.619em;height:auto;vertical-align:-0.247em"> 在 <img class="inline-scan" src="../notation/p0264/m003.png" alt="原书行内记号" width="44" height="42" style="width:0.508em;height:auto;vertical-align:-0.005em"> 的某个邻域 <img class="inline-scan" src="../../scans/p0264/i004.png" alt="原书行内记号" width="153" height="72" style="width:1.765em;height:auto;vertical-align:-0.092em"> 内的值。所谓点 <img class="inline-scan" src="../../scans/p0264/i005.png" alt="原书行内记号" width="37" height="71" style="width:0.427em;height:auto;vertical-align:-0.115em"> 的邻域，此处指任何开区间。

[![原书图文，第 239 页](../../scans/p0264/b001.png)](../../scans/p0264/b001.png)

<img class="inline-scan" src="../notation/p0264/expr-cc7e6b13bf2e34.png" alt="原书行内公式" width="383" height="85" style="width:4.419em;height:auto;vertical-align:-0.224em"> 包含点 <img class="inline-scan" src="../notation/p0264/expr-d05ed32187c7f7.png" alt="原书行内公式" width="40" height="74" style="width:0.462em;height:auto;vertical-align:-0.120em">，但可能任意小。

此时，<img class="inline-scan" src="../notation/p0264/m005.png" alt="原书行内记号" width="58" height="80" style="width:0.669em;height:auto;vertical-align:-0.212em"> 的相对极值点 <img class="inline-scan" src="../notation/p0264/m004.png" alt="原书行内记号" width="40" height="73" style="width:0.462em;height:auto;vertical-align:-0.109em"> 是一个极值点。

[![原书图文，第 239 页](../../scans/p0264/b002.png)](../../scans/p0264/b002.png)

这里只考虑函数 f 定义域中充分接近 ξ¹ 的那些点。显然，函数的最大、最小值也都是相对极值。为免混淆，我们把函数 <img class="inline-scan" src="../notation/p0264/m008.png" alt="原书行内记号" width="61" height="87" style="width:0.704em;height:auto;vertical-align:-0.293em"> 在整个定义域上的最大、最小值称为绝对最大值和绝对最小值（见图 3.16）。

图 3.16　定义在区间 [a, b] 上的函数。它在 x = a，x₂，x₄，x₆ 处取得相对极小值，在 x₁，x₃、x₅，b 处取得相对极大值，在 b 处取得绝对最大值，在 x₄ 处取得绝对最小值。

从几何上说，相对极大值和相对极小值若不在定义区间的端点处，就分别对应于曲线的波峰和波谷。从图 <img class="inline-scan" src="../../scans/p0264/i018.png" alt="原书行内记号" width="141" height="63" style="width:1.627em;height:auto;vertical-align:-0.023em"> 可以看出，一点 <img class="inline-scan" src="../../scans/p0264/i019.png" alt="原书行内记号" width="69" height="58" style="width:0.796em;height:auto;vertical-align:-0.185em"> 处的相对极大值完全可能小于另一点 x₂ 处的相对极小值。这个图还说明，连续函数的相对极大值与相对极小值交替出现：两个相继的相对极大值之间总有一个相对极小值。

设 f(x) 是定义在闭区间 a ≤ x ≤ b 上的可导函数。立刻可以看出，如果某个相对极值点位于

[![原书图文，第 239 页](../../scans/p0264/b004.png)](../../scans/p0264/b004.png)

¹ 相对极大值点 ξ 的严格定义是：存在一个包含 ξ 的开区间，对该区间内所有使 <i>f</i> 有定义的 <i>x</i>，都有 <i>f</i>(ξ) ≥ <i>f</i>(<i>x</i>)。

<a id="page-265"></a>

## 第 240 页

[原始扫描页](../../scans/p0265.png)

[![原书图文，第 240 页](../../scans/p0265/b001.png)](../../scans/p0265/b001.png)

位于区间内部的曲线上，其切线必须是水平的。（正式证明见下文。）因此，条件

[![原书图文，第 240 页](../../scans/p0265/b002.png)](../../scans/p0265/b002.png)

在点 <img class="inline-scan" src="../notation/p0265/m001.png" alt="原书行内记号" width="38" height="73" style="width:0.447em;height:auto;vertical-align:-0.121em"> 处取得相对极值的 <img class="inline-scan" src="../notation/p0265/m002.png" alt="原书行内记号" width="396" height="73" style="width:4.659em;height:auto;vertical-align:-0.110em"> 是必要的。如果 <img class="inline-scan" src="../notation/p0265/m003.png" alt="原书行内记号" width="480" height="86" style="width:5.647em;height:auto;vertical-align:-0.274em"> 是相对极值且 <img class="inline-scan" src="../../scans/p0265/i003.png" alt="原书行内记号" width="35" height="71" style="width:0.412em;height:auto;vertical-align:-0.106em"> 与定义区间的端点重合，则 <img class="inline-scan" src="../../scans/p0265/i004.png" alt="原书行内记号" width="649" height="87" style="width:7.635em;height:auto;vertical-align:-0.271em"> 未必成立。我们只能断言：若左端点为相对极大（极小）点，则曲线在该点的斜率 <img class="inline-scan" src="../../scans/p0265/i009.png" alt="原书行内记号" width="172" height="96" style="width:2.024em;height:auto;vertical-align:-0.282em"> 不能为正（负）；若右端点 <img class="inline-scan" src="../../scans/p0265/i010.png" alt="原书行内记号" width="40" height="63" style="width:0.471em;height:auto;vertical-align:-0.024em"> 为相对极大（极小）点，则 <img class="inline-scan" src="../../scans/p0265/i011.png" alt="原书行内记号" width="334" height="88" style="width:3.929em;height:auto;vertical-align:-0.282em"> 不能为负（正）。

曲线上切点的<img class="inline-scan" src="../../scans/p0265/i012.png" alt="原书行内记号" width="302" height="79" style="width:3.553em;height:auto;vertical-align:-0.188em">是水平的，对应于根<img class="inline-scan" src="../../scans/p0265/i013.png" alt="原书行内记号" width="36" height="70" style="width:0.424em;height:auto;vertical-align:-0.106em">的<img class="inline-scan" src="../../scans/p0265/i014.png" alt="原书行内记号" width="686" height="86" style="width:8.071em;height:auto;vertical-align:-0.259em">称为

[![原书图文，第 240 页](../../scans/p0265/b003.png)](../../scans/p0265/b003.png)

<img class="inline-scan" src="../notation/p0265/m004.png" alt="原书行内记号" width="64" height="79" style="width:0.753em;height:auto;vertical-align:-0.227em"> 的临界点或驻点，<a class="formula-context" data-focus="0.32637,0.48439,0.33556,1.00000" href="../../scans/p0265/b003.png" aria-label="在原书图中定位此式">见原式</a> 的每一个相对极值，若为 <a class="formula-context" data-focus="0.97095,0.48439,0.98014,1.00000" href="../../scans/p0265/b003.png" aria-label="在原书图中定位此式">见原式</a> 定义域的内点，则均为驻点。因此：函数的绝对最大值或最小值 <img class="inline-scan" src="../notation/p0265/m006.png" alt="原书行内记号" width="84" height="78" style="width:1.038em;height:auto;vertical-align:-0.189em"> 要么与 <img class="inline-scan" src="../../scans/p0265/i016.png" alt="原书行内记号" width="40" height="42" style="width:0.495em;height:auto;vertical-align:-0.025em"> 临界点 <img class="inline-scan" src="../../scans/p0265/i017.png" alt="原书行内记号" width="83" height="77" style="width:1.027em;height:auto;vertical-align:-0.210em"> 函数重合，要么与 <img class="inline-scan" src="../../scans/p0265/i018.png" alt="原书行内记号" width="81" height="42" style="width:0.953em;height:auto;vertical-align:-0.024em"> 端点 <img class="inline-scan" src="../../scans/p0265/i019.png" alt="原书行内记号" width="82" height="77" style="width:0.965em;height:auto;vertical-align:-0.200em"> 其定义域重合。为了确定函数的绝对最大值（最小值），我们只需比较临界点的值 <img class="inline-scan" src="../notation/p0265/m007.png" alt="原书行内记号" width="212" height="80" style="width:2.494em;height:auto;vertical-align:-0.193em"> 两个端点的值，并看这些值中哪个最大（最小）。如果 <img class="inline-scan" src="../notation/p0265/m008.png" alt="原书行内记号" width="57" height="79" style="width:0.671em;height:auto;vertical-align:-0.217em"> 在有限个点上导数不存在，我们只需将这些点加入极值可能出现的点的列表中，并检查这些点处 <img class="inline-scan" src="../notation/p0265/m009.png" alt="原书行内记号" width="58" height="79" style="width:0.682em;height:auto;vertical-align:-0.205em"> 的值。因此，求函数极值的主要工作便归结为求该函数的导数的零点，而这些零点通常只有有限个。

为了举一个简单的例子，让我们确定最大值和最小值

[![原书图文，第 240 页](../../scans/p0265/b004.png)](../../scans/p0265/b004.png)

<img class="inline-scan" src="../notation/p0265/m010.png" alt="原书行内记号" width="1005" height="84" style="width:11.824em;height:auto;vertical-align:-0.240em"> 在区间 <img class="inline-scan" src="../notation/p0265/m011.png" alt="原书行内记号" width="468" height="76" style="width:5.506em;height:auto;vertical-align:-0.181em"> 内的值此处，临界点，即方程 <img class="inline-scan" src="../notation/p0265/m012.png" alt="原书行内记号" width="1139" height="91" style="width:13.400em;height:auto;vertical-align:-0.287em"> 的根，位于 <img class="inline-scan" src="../notation/p0265/expr-d4a6d549c91d27.png" alt="原书行内公式" width="592" height="76" style="width:6.965em;height:auto;vertical-align:-0.181em">。计算 <a class="formula-context" data-focus="0.84104,0.65886,0.85196,1.00000" href="../../scans/p0265/b004.png" aria-label="在原书图中定位此式">见原式</a> 在这些点的值以及区间的端点值，我们发现

[![原书图文，第 240 页](../../scans/p0265/b005.png)](../../scans/p0265/b005.png)

显然，点 <a class="formula-context" data-focus="0.37813,0.78552,0.49219,1.00000" href="../../scans/p0265/b005.png" aria-label="在原书图中定位此式">见原式</a> 对应相对极小值，而相对极大值出现在点 <img class="inline-scan" src="../notation/p0265/m013.png" alt="原书行内记号" width="209" height="63" style="width:2.459em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0265/m014.png" alt="原书行内记号" width="311" height="71" style="width:3.659em;height:auto;vertical-align:-0.099em"> 处。函数在区间端点处的最大值为 <img class="inline-scan" src="../notation/p0265/m015.png" alt="原书行内记号" width="129" height="74" style="width:1.518em;height:auto;vertical-align:-0.134em">，在点 <img class="inline-scan" src="../notation/p0265/m016.png" alt="原书行内记号" width="310" height="75" style="width:3.647em;height:auto;vertical-align:-0.158em"> 处的最小值为 <img class="inline-scan" src="../notation/p0265/m017.png" alt="原书行内记号" width="176" height="62" style="width:2.071em;height:auto;vertical-align:-0.005em">（见图 <img class="inline-scan" src="../../scans/p0265/i034.png" alt="原书行内记号" width="189" height="77" style="width:2.224em;height:auto;vertical-align:-0.141em">）。若不诉诸直观，仅凭纯分析

[![原书图文，第 240 页](../../scans/p0265/b006.png)](../../scans/p0265/b006.png)

方法就能证明：只要 ξ 是函数定义域内部的一个相对极值点，并且 f 在 ξ 处可微，就有 f′(ξ) = 0。（参见

<a id="page-266"></a>

## 第 241 页

[原始扫描页](../../scans/p0266.png)

[![原书图文，第 241 页](../../scans/p0266/b001.png)](../../scans/p0266/b001.png)

图 3.17　y = (x⁶ − 3x²)/10。

参见罗尔定理中完全类似的论证，第 175 页。） 若函数 <img class="inline-scan" src="../../scans/p0266/i002.png" alt="原书行内记号" width="149" height="82" style="width:1.753em;height:auto;vertical-align:-0.212em"> 在 <img class="inline-scan" src="../../scans/p0266/i003.png" alt="原书行内记号" width="57" height="75" style="width:0.671em;height:auto;vertical-align:-0.176em"> 处取得相对极大值，则对一切充分小且非零的 <img class="inline-scan" src="../../scans/p0266/i004.png" alt="原书行内记号" width="40" height="63" style="width:0.471em;height:auto;vertical-align:0.000em">，表达式 <img class="inline-scan" src="../notation/p0266/expr-f899d4eebc40fe.png" alt="原书行内公式" width="583" height="82" style="width:7.604em;height:auto;vertical-align:-0.239em"> 必为负或为零。因此，

[![原书图文，第 241 页](../../scans/p0266/b002.png)](../../scans/p0266/b002.png)

对于 <img class="inline-scan" src="../notation/p0266/expr-0579d526af2046.png" alt="原书行内公式" width="230" height="77" style="width:2.706em;height:auto;vertical-align:-0.170em">，而对于 <img class="inline-scan" src="../notation/p0266/m003.png" alt="原书行内记号" width="229" height="74" style="width:2.694em;height:auto;vertical-align:-0.134em">。因此，若 <img class="inline-scan" src="../../scans/p0266/i006.png" alt="原书行内记号" width="41" height="63" style="width:0.482em;height:auto;vertical-align:-0.012em"> 从正值趋于零，则极限不能为正；若 <img class="inline-scan" src="../../scans/p0266/i007.png" alt="原书行内记号" width="40" height="64" style="width:0.471em;height:auto;vertical-align:0.000em"> 从负值趋于零，则极限不能为负。然而，既然我们已假定在 <img class="inline-scan" src="../../scans/p0266/i008.png" alt="原书行内记号" width="38" height="70" style="width:0.447em;height:auto;vertical-align:-0.106em"> 处的导数存在，这两个极限必须相等，事实上等于值 <img class="inline-scan" src="../../scans/p0266/i009.png" alt="原书行内记号" width="195" height="81" style="width:2.294em;height:auto;vertical-align:-0.176em">，因此该值只能为零；我们必须 <img class="inline-scan" src="../notation/p0266/m004.png" alt="原书行内记号" width="526" height="84" style="width:6.188em;height:auto;vertical-align:-0.205em">。类似的证明适用于相对极小值。证明还表明，如果左端点 <img class="inline-scan" src="../../scans/p0266/i011.png" alt="原书行内记号" width="203" height="71" style="width:2.388em;height:auto;vertical-align:-0.094em"> 是相对

[![原书图文，第 241 页](../../scans/p0266/b003.png)](../../scans/p0266/b003.png)

若为极大值（极小值）点，则在 <img class="inline-scan" src="../notation/p0266/m005.png" alt="原书行内记号" width="947" height="89" style="width:11.141em;height:auto;vertical-align:-0.274em"> 处，若右端点 <img class="inline-scan" src="../../scans/p0266/i012.png" alt="原书行内记号" width="38" height="62" style="width:0.447em;height:auto;vertical-align:0.012em"> 为相对极大值（极小值）点，则

[![原书图文，第 241 页](../../scans/p0266/b004.png)](../../scans/p0266/b004.png)

<a id="page-267"></a>

## 第 242 页

[原始扫描页](../../scans/p0267.png)

[![原书图文，第 242 页](../../scans/p0267/b001.png)](../../scans/p0267/b001.png)

条件 <img class="inline-scan" src="../notation/p0267/m001.png" alt="原书行内记号" width="341" height="83" style="width:4.051em;height:auto;vertical-align:-0.218em"> 虽然刻画了临界点，但绝非相对极值出现的充分条件。可能存在导数为零的点，即切线水平的点，尽管曲线在该点既无相对极大值也无相对极小值。这种情况发生在给定点的曲线具有水平拐点切线并穿过该曲线时，例如在……

[![原书图文，第 242 页](../../scans/p0267/b002.png)](../../scans/p0267/b002.png)

函数 <img class="inline-scan" src="../notation/p0267/expr-4f92920e4d22fb.png" alt="原书行内公式" width="236" height="77" style="width:2.804em;height:auto;vertical-align:-0.182em"> 在点 <img class="inline-scan" src="../notation/p0267/expr-e71d4b43d2c33c.png" alt="原书行内公式" width="226" height="63" style="width:2.685em;height:auto;vertical-align:-0.039em"> 处下列判别给出了临界点成为相对极大点或相对极小点的条件。它适用于具有连续导数 <img class="inline-scan" src="../../scans/p0267/i002.png" alt="原书行内记号" width="79" height="86" style="width:0.939em;height:auto;vertical-align:-0.273em"> 的连续函数 <img class="inline-scan" src="../notation/p0267/m002.png" alt="原书行内记号" width="65" height="86" style="width:0.772em;height:auto;vertical-align:-0.277em">，该导数至多在 <img class="inline-scan" src="../notation/p0267/m003.png" alt="原书行内记号" width="230" height="86" style="width:2.733em;height:auto;vertical-align:-0.265em"> 个点上为零；或者更一般地，适用于导数 <img class="inline-scan" src="../notation/p0267/m004.png" alt="原书行内记号" width="61" height="85" style="width:0.725em;height:auto;vertical-align:-0.253em"> 至多在有限个点上变号的可微函数 <img class="inline-scan" src="../notation/p0267/m005.png" alt="原书行内记号" width="81" height="88" style="width:0.962em;height:auto;vertical-align:-0.253em">：

<img class="inline-scan" src="../notation/p0267/m006.png" alt="原书行内记号" width="591" height="82" style="width:7.465em;height:auto;vertical-align:-0.231em"> 在 <img class="inline-scan" src="../notation/p0267/m007.png" alt="原书行内记号" width="43" height="43" style="width:0.543em;height:auto;vertical-align:-0.042em"> 的相对极值点为内点 <img class="inline-scan" src="../notation/p0267/m008.png" alt="原书行内记号" width="149" height="81" style="width:1.882em;height:auto;vertical-align:-0.269em"> 其

[![原书图文，第 242 页](../../scans/p0267/b003.png)](../../scans/p0267/b003.png)

定义域 <img class="inline-scan" src="../notation/p0267/expr-a2a6438cfdd44e.png" alt="原书行内公式" width="67" height="86" style="width:0.846em;height:auto;vertical-align:-0.307em"> 且仅 <img class="inline-scan" src="../notation/p0267/expr-96490d511a5a3f.png" alt="原书行内公式" width="71" height="86" style="width:0.897em;height:auto;vertical-align:-0.307em"> 导数 <a class="formula-context" data-focus="0.48452,0.01398,0.55063,0.97357" href="../../scans/p0267/b003.png" aria-label="在原书图中定位此式">见原式</a> 变号 <img class="inline-scan" src="../notation/p0267/expr-6ea95cbada431b.png" alt="原书行内公式" width="135" height="44" style="width:1.705em;height:auto;vertical-align:-0.055em"> 经过该点；特别地，若 <img class="inline-scan" src="../notation/p0267/m010.png" alt="原书行内记号" width="40" height="72" style="width:0.505em;height:auto;vertical-align:-0.143em"> 附近导数在 <img class="inline-scan" src="../../scans/p0267/i012.png" alt="原书行内记号" width="38" height="69" style="width:0.480em;height:auto;vertical-align:-0.101em"> 左侧为负而在右侧为正，则函数有 <img class="inline-scan" src="../../scans/p0267/i010.png" alt="原书行内记号" width="40" height="41" style="width:0.505em;height:auto;vertical-align:-0.025em"> 相对极小值，而在相反情况下则有 <img class="inline-scan" src="../notation/p0267/m011.png" alt="原书行内记号" width="42" height="43" style="width:0.531em;height:auto;vertical-align:-0.043em"> 极大值。

我们利用中值定理严格地证明这一点。首先，

[![原书图文，第 242 页](../../scans/p0267/b004.png)](../../scans/p0267/b004.png)

我们观察到，在 <img class="inline-scan" src="../notation/p0267/expr-eb6735de72092f.png" alt="原书行内公式" width="38" height="73" style="width:0.451em;height:auto;vertical-align:-0.112em"> 的左侧和右侧分别存在区间 <img class="inline-scan" src="../notation/p0267/expr-5c491141c0f081.png" alt="原书行内公式" width="400" height="80" style="width:4.752em;height:auto;vertical-align:-0.207em"> 和 <img class="inline-scan" src="../notation/p0267/expr-038a069830048b.png" alt="原书行内公式" width="421" height="80" style="width:5.002em;height:auto;vertical-align:-0.183em">，在每个区间内 <img class="inline-scan" src="../notation/p0267/expr-b878e1ca2557ab.png" alt="原书行内公式" width="175" height="83" style="width:2.079em;height:auto;vertical-align:-0.207em"> 仅有一个符号，因为 <img class="inline-scan" src="../notation/p0267/expr-cac9f70d1e65fb.png" alt="原书行内公式" width="80" height="82" style="width:0.950em;height:auto;vertical-align:-0.195em"> 仅在有限个点上为零。（如果存在这样的点，可以把 <img class="inline-scan" src="../notation/p0267/m012.png" alt="原书行内记号" width="65" height="79" style="width:0.772em;height:auto;vertical-align:-0.206em"> 和 <img class="inline-scan" src="../notation/p0267/m013.png" alt="原书行内记号" width="66" height="79" style="width:0.784em;height:auto;vertical-align:-0.218em"> 取为两侧最接近 <img class="inline-scan" src="../notation/p0267/m014.png" alt="原书行内记号" width="39" height="73" style="width:0.463em;height:auto;vertical-align:-0.123em"> 的 f′ 的零点。）若

[![原书图文，第 242 页](../../scans/p0267/b005.png)](../../scans/p0267/b005.png)

在这两个区间内，符号 <img class="inline-scan" src="../notation/p0267/expr-fda64c9d66aa41.png" alt="原书行内公式" width="251" height="89" style="width:2.982em;height:auto;vertical-align:-0.290em"> 不同；<img class="inline-scan" src="../notation/p0267/expr-a52f4853dba955.png" alt="原书行内公式" width="581" height="86" style="width:6.903em;height:auto;vertical-align:-0.290em"> <img class="inline-scan" src="../notation/p0267/expr-287a4578d38d51.png" alt="原书行内公式" width="675" height="90" style="width:8.020em;height:auto;vertical-align:-0.290em"> 对所有数值小的 <img class="inline-scan" src="../notation/p0267/m015.png" alt="原书行内记号" width="60" height="76" style="width:0.713em;height:auto;vertical-align:-0.159em"> 具有相同的符号，无论 <img class="inline-scan" src="../notation/p0267/m016.png" alt="原书行内记号" width="40" height="65" style="width:0.475em;height:auto;vertical-align:-0.029em"> 是正还是负，因此 <img class="inline-scan" src="../../scans/p0267/i018.png" alt="原书行内记号" width="37" height="70" style="width:0.440em;height:auto;vertical-align:-0.095em"> 是一个相对极值。

[![原书图文，第 242 页](../../scans/p0267/b006.png)](../../scans/p0267/b006.png)

<img class="inline-scan" src="../notation/p0267/expr-9e42f4480a29b7.png" alt="原书行内公式" width="233" height="88" style="width:2.768em;height:auto;vertical-align:-0.289em"> 在两个区间内符号相同，则 <img class="inline-scan" src="../notation/p0267/expr-b0864ac40c177f.png" alt="原书行内公式" width="396" height="90" style="width:4.705em;height:auto;vertical-align:-0.301em"> 在 <img class="inline-scan" src="../notation/p0267/expr-0154a71573e9e8.png" alt="原书行内公式" width="41" height="66" style="width:0.487em;height:auto;vertical-align:-0.028em"> 改变符号时改变符号，因此 <img class="inline-scan" src="../notation/p0267/expr-f874b4227bcde9.png" alt="原书行内公式" width="467" height="81" style="width:5.549em;height:auto;vertical-align:-0.218em"> 在一侧大于 <img class="inline-scan" src="../notation/p0267/expr-5e6cc69b45af50.png" alt="原书行内公式" width="320" height="81" style="width:3.802em;height:auto;vertical-align:-0.230em">，在另一侧小于 <img class="inline-scan" src="../../scans/p0267/i019.png" alt="原书行内记号" width="314" height="79" style="width:3.731em;height:auto;vertical-align:-0.226em">，且不存在极值。因此，我们的定理得证。

同时我们看到，<img class="inline-scan" src="../../scans/p0267/i020.png" alt="原书行内记号" width="240" height="80" style="width:2.961em;height:auto;vertical-align:-0.247em"> 是函数在该点 <img class="inline-scan" src="../notation/p0267/expr-8343be94f85b83.png" alt="原书行内公式" width="151" height="76" style="width:1.907em;height:auto;vertical-align:-0.182em"> 处取得极大值或极小值，其中 <a class="formula-context" data-focus="0.97013,0.00262,0.97872,0.19415" href="../../scans/p0267/b007.png" aria-label="在原书图中定位此式">见原式</a> 是可微的，且符号改变仅发生在 <img class="inline-scan" src="../notation/p0267/m023.png" alt="原书行内记号" width="252" height="83" style="width:3.183em;height:auto;vertical-align:-0.233em"> 的 <img class="inline-scan" src="../notation/p0267/m024.png" alt="原书行内记号" width="138" height="73" style="width:1.743em;height:auto;vertical-align:-0.119em"> 处。

[![原书图文，第 242 页](../../scans/p0267/b007.png)](../../scans/p0267/b007.png)

本证明所依据的均值定理，只要 <a class="formula-context" data-focus="0.10555,0.79647,0.16102,1.00000" href="../../scans/p0267/b007.png" aria-label="在原书图中定位此式">见原式</a> 在应用该定理的区间端点处不可导，而 <img class="inline-scan" src="../../scans/p0267/i021.png" alt="原书行内记号" width="293" height="78" style="width:3.481em;height:auto;vertical-align:-0.190em"> 在该区间其余所有点处可导，仍可适用；因此，若 <img class="inline-scan" src="../../scans/p0267/i022.png" alt="原书行内记号" width="175" height="81" style="width:2.079em;height:auto;vertical-align:-0.190em"> 在 <img class="inline-scan" src="../../scans/p0267/i023.png" alt="原书行内记号" width="226" height="70" style="width:2.685em;height:auto;vertical-align:-0.107em"> 处不存在，该证明依然成立。例如，函数 <img class="inline-scan" src="../../scans/p0267/i024.png" alt="原书行内记号" width="246" height="77" style="width:2.923em;height:auto;vertical-align:-0.178em"> 在 <img class="inline-scan" src="../../scans/p0267/i025.png" alt="原书行内记号" width="228" height="72" style="width:2.709em;height:auto;vertical-align:-0.107em"> 处取得最小值。

[![原书图文，第 242 页](../../scans/p0267/b008.png)](../../scans/p0267/b008.png)

由于 <img class="inline-scan" src="../notation/p0267/expr-6e279f1d8e3e4e.png" alt="原书行内公式" width="232" height="82" style="width:2.756em;height:auto;vertical-align:-0.194em"> 对于 <img class="inline-scan" src="../notation/p0267/expr-5939d3594ae099.png" alt="原书行内公式" width="207" height="69" style="width:2.459em;height:auto;vertical-align:-0.099em"> 且 <img class="inline-scan" src="../notation/p0267/expr-8bdbf8b4bda0f5.png" alt="原书行内公式" width="231" height="81" style="width:2.745em;height:auto;vertical-align:-0.194em"> 对于 <img class="inline-scan" src="../notation/p0267/expr-783836785818bd.png" alt="原书行内公式" width="359" height="80" style="width:4.265em;height:auto;vertical-align:-0.182em">，见图 <img class="inline-scan" src="../notation/p0267/expr-98716c22f6cc65.png" alt="原书行内公式" width="480" height="87" style="width:5.703em;height:auto;vertical-align:-0.253em">。函数 <img class="inline-scan" src="../../scans/p0267/i026.png" alt="原书行内记号" width="323" height="97" style="width:3.838em;height:auto;vertical-align:-0.190em"> 同样在点 <img class="inline-scan" src="../../scans/p0267/i027.png" alt="原书行内记号" width="227" height="73" style="width:2.697em;height:auto;vertical-align:-0.119em"> 处取得最小值，尽管其导数 <img class="inline-scan" src="../../scans/p0267/i028.png" alt="原书行内记号" width="177" height="87" style="width:2.103em;height:auto;vertical-align:-0.226em"> 在该点为无穷大 <img class="inline-scan" src="../notation/p0267/m025.png" alt="原书行内记号" width="112" height="80" style="width:1.331em;height:auto;vertical-align:-0.206em"> 图 <img class="inline-scan" src="../notation/p0267/m026.png" alt="原书行内记号" width="465" height="87" style="width:5.525em;height:auto;vertical-align:-0.277em">。

<a id="page-268"></a>

## 第 243 页

[原始扫描页](../../scans/p0268.png)

判断临界点 <img class="inline-scan" src="../notation/p0268/m001.png" alt="原书行内记号" width="40" height="72" style="width:0.475em;height:auto;vertical-align:-0.136em"> 是相对极大值还是相对极小值的最简单方法，是考察该点的二阶导数。

[![原书图文，第 243 页](../../scans/p0268/b001.png)](../../scans/p0268/b001.png)

点。直观地看，如果 <img class="inline-scan" src="../notation/p0268/m002.png" alt="原书行内记号" width="363" height="83" style="width:4.313em;height:auto;vertical-align:-0.218em"> 成立，则 <img class="inline-scan" src="../notation/p0268/m003.png" alt="原书行内记号" width="60" height="78" style="width:0.713em;height:auto;vertical-align:-0.218em"> 在 <img class="inline-scan" src="../notation/p0268/expr-f7346fc8a3cc41.png" alt="原书行内公式" width="496" height="81" style="width:5.893em;height:auto;vertical-align:-0.183em"> 处取得相对极大值，在 <img class="inline-scan" src="../notation/p0268/expr-bf033cb3efbf9d.png" alt="原书行内公式" width="430" height="83" style="width:5.109em;height:auto;vertical-align:-0.195em"> 处取得相对极小值。因为在第一种情形中，该曲线在该点的邻域内完全位于切线之下，而在第二种情形中，该曲线完全位于切线之上。这一结果可从前面的判别式分析得出，前提是 <img class="inline-scan" src="../notation/p0268/m004.png" alt="原书行内记号" width="152" height="85" style="width:1.806em;height:auto;vertical-align:-0.278em"> 与 <img class="inline-scan" src="../notation/p0268/m005.png" alt="原书行内记号" width="164" height="88" style="width:1.949em;height:auto;vertical-align:-0.266em"> 连续且 <img class="inline-scan" src="../../scans/p0268/i003.png" alt="原书行内记号" width="182" height="87" style="width:2.162em;height:auto;vertical-align:-0.273em"> 存在。对于 <img class="inline-scan" src="../notation/p0268/expr-242bdb32830d7c.png" alt="原书行内公式" width="395" height="89" style="width:4.693em;height:auto;vertical-align:-0.265em"> 以及 <img class="inline-scan" src="../notation/p0268/expr-1006bf187c96bc.png" alt="原书行内公式" width="503" height="91" style="width:5.976em;height:auto;vertical-align:-0.253em">，我们有

[![原书图文，第 243 页](../../scans/p0268/b002.png)](../../scans/p0268/b002.png)

由此可知<a class="formula-context" data-focus="0.23635,0.59055,0.45905,0.72796" href="../../scans/p0268/b002.png" aria-label="在原书图中定位此式">见原式</a>对所有<a class="formula-context" data-focus="0.58416,0.59055,0.66600,0.72796" href="../../scans/p0268/b002.png" aria-label="在原书图中定位此式">见原式</a>其绝对值足够小；<img class="inline-scan" src="../notation/p0268/expr-6846568e48c697.png" alt="原书行内公式" width="547" height="96" style="width:6.499em;height:auto;vertical-align:-0.207em">且<img class="inline-scan" src="../notation/p0268/expr-1115ed516f98f5.png" alt="原书行内公式" width="41" height="65" style="width:0.487em;height:auto;vertical-align:-0.029em">在邻域内具有相同的符号<img class="inline-scan" src="../notation/p0268/m006.png" alt="原书行内记号" width="156" height="73" style="width:1.853em;height:auto;vertical-align:-0.147em">对于<img class="inline-scan" src="../notation/p0268/m007.png" alt="原书行内记号" width="42" height="40" style="width:0.499em;height:auto;vertical-align:0.007em">附近<img class="inline-scan" src="../notation/p0268/m008.png" alt="原书行内记号" width="39" height="72" style="width:0.463em;height:auto;vertical-align:-0.124em">的<img class="inline-scan" src="../notation/p0268/m009.png" alt="原书行内记号" width="528" height="82" style="width:6.273em;height:auto;vertical-align:-0.219em">必须是负的，对于<img class="inline-scan" src="../notation/p0268/m010.png" alt="原书行内记号" width="43" height="41" style="width:0.511em;height:auto;vertical-align:-0.005em">在……的左侧<img class="inline-scan" src="../../scans/p0268/i005.png" alt="原书行内记号" width="56" height="74" style="width:0.665em;height:auto;vertical-align:-0.154em">且为正<img class="inline-scan" src="../../scans/p0268/i006.png" alt="原书行内记号" width="41" height="39" style="width:0.487em;height:auto;vertical-align:0.024em">在……的右侧<img class="inline-scan" src="../notation/p0268/m011.png" alt="原书行内记号" width="69" height="78" style="width:0.820em;height:auto;vertical-align:-0.195em">这意味着在……处存在一个相对极小值。<img class="inline-scan" src="../../scans/p0268/i008.png" alt="原书行内记号" width="56" height="71" style="width:0.665em;height:auto;vertical-align:-0.131em">当 <img class="inline-scan" src="../../scans/p0268/i009.png" alt="原书行内记号" width="181" height="81" style="width:2.150em;height:auto;vertical-align:-0.202em"> 为一阶且为时，情况尤为简单。

[![原书图文，第 243 页](../../scans/p0268/b003.png)](../../scans/p0268/b003.png)

在函数 f 定义于其上的整个区间 <img class="inline-scan" src="../notation/p0268/m012.png" alt="原书行内记号" width="172" height="80" style="width:2.044em;height:auto;vertical-align:-0.206em"> 内，符号相同：

<img class="inline-scan" src="../notation/p0268/m013.png" alt="原书行内记号" width="57" height="61" style="width:0.705em;height:auto;vertical-align:-0.042em"> 点 <img class="inline-scan" src="../notation/p0268/m014.png" alt="原书行内记号" width="140" height="72" style="width:1.732em;height:auto;vertical-align:-0.141em"> 处 <img class="inline-scan" src="../notation/p0268/m015.png" alt="原书行内记号" width="78" height="83" style="width:0.965em;height:auto;vertical-align:-0.228em"> 为零 <img class="inline-scan" src="../notation/p0268/m016.png" alt="原书行内记号" width="128" height="59" style="width:1.584em;height:auto;vertical-align:-0.030em"> 极大值点 <img class="inline-scan" src="../notation/p0268/m017.png" alt="原书行内记号" width="575" height="84" style="width:7.113em;height:auto;vertical-align:-0.240em"> 在整个区间内（或其曲线为凹），而 <img class="inline-scan" src="../notation/p0268/m018.png" alt="原书行内记号" width="44" height="43" style="width:0.544em;height:auto;vertical-align:-0.030em"> 极小值点则非在整个区间内 <img class="inline-scan" src="../notation/p0268/expr-3c82cca3a81c70.png" alt="原书行内公式" width="353" height="89" style="width:4.367em;height:auto;vertical-align:-0.302em">（即 <img class="inline-scan" src="../notation/p0268/expr-dad8fe4b6f8d98.png" alt="原书行内公式" width="180" height="86" style="width:2.227em;height:auto;vertical-align:-0.290em"> 曲线为凸）

[![原书图文，第 243 页](../../scans/p0268/b004.png)](../../scans/p0268/b004.png)

确实，若 <img class="inline-scan" src="../notation/p0268/expr-d5a89eb557325f.png" alt="原书行内公式" width="352" height="83" style="width:4.182em;height:auto;vertical-align:-0.219em">，则函数 <img class="inline-scan" src="../notation/p0268/expr-35ec0c806b1b1b.png" alt="原书行内公式" width="174" height="83" style="width:2.067em;height:auto;vertical-align:-0.219em"> 单调递减，因而其仅有 <img class="inline-scan" src="../notation/p0268/expr-d1f17234b7d841.png" alt="原书行内公式" width="40" height="71" style="width:0.475em;height:auto;vertical-align:-0.124em"> 一个零点。<img class="inline-scan" src="../notation/p0268/expr-49bfb0e7ee6f39.png" alt="原书行内公式" width="622" height="83" style="width:7.390em;height:auto;vertical-align:-0.207em"> 对于 <img class="inline-scan" src="../notation/p0268/expr-79d747c0cb97a7.png" alt="原书行内公式" width="396" height="77" style="width:4.705em;height:auto;vertical-align:-0.171em">，而 <img class="inline-scan" src="../notation/p0268/expr-3eaa0bf7008db4.png" alt="原书行内公式" width="252" height="84" style="width:2.994em;height:auto;vertical-align:-0.242em"> 对于 <img class="inline-scan" src="../notation/p0268/expr-3298b8fd802e2c.png" alt="原书行内公式" width="391" height="77" style="width:4.646em;height:auto;vertical-align:-0.194em">。由中值定理，这再次表明 <img class="inline-scan" src="../notation/p0268/m019.png" alt="原书行内记号" width="569" height="79" style="width:6.760em;height:auto;vertical-align:-0.242em"> 对于 <img class="inline-scan" src="../notation/p0268/m020.png" alt="原书行内记号" width="229" height="76" style="width:2.721em;height:auto;vertical-align:-0.195em">，因此 <img class="inline-scan" src="../notation/p0268/m021.png" alt="原书行内记号" width="39" height="72" style="width:0.463em;height:auto;vertical-align:-0.147em"> 成为一个严格极大值点。<img class="inline-scan" src="../notation/p0268/m022.png" alt="原书行内记号" width="60" height="78" style="width:0.713em;height:auto;vertical-align:-0.218em"> 的最小值必须与端点之一重合，因为除了 <img class="inline-scan" src="../../scans/p0268/i023.png" alt="原书行内记号" width="55" height="71" style="width:0.653em;height:auto;vertical-align:-0.107em"> 之外没有其他临界点。同样的论证

[![原书图文，第 243 页](../../scans/p0268/b005.png)](../../scans/p0268/b005.png)

适用于 f" <img class="inline-scan" src="../notation/p0268/expr-a6b02cb2e0f2b5.png" alt="原书行内公式" width="138" height="70" style="width:1.640em;height:auto;vertical-align:-0.123em"> 在区间内的情况。

例 1. 在所有底边给定且面积给定的三角形中，求周长最小的那个。

为了解决这个问题，我们取给定的底边 <img class="inline-scan" src="../../scans/p0268/i025.png" alt="原书行内记号" width="115" height="61" style="width:1.366em;height:auto;vertical-align:0.000em"> 作为 <i>x</i> 轴，并将 <img class="inline-scan" src="../../scans/p0268/i026.png" alt="原书行内记号" width="114" height="59" style="width:1.354em;height:auto;vertical-align:0.000em"> 的中点作为原点（见图 <img class="inline-scan" src="../notation/p0268/m023.png" alt="原书行内记号" width="189" height="79" style="width:2.246em;height:auto;vertical-align:-0.207em">）。若 <img class="inline-scan" src="../notation/p0268/m024.png" alt="原书行内记号" width="59" height="62" style="width:0.701em;height:auto;vertical-align:-0.017em"> 为三角形的顶点，<img class="inline-scan" src="../../scans/p0268/i028.png" alt="原书行内记号" width="39" height="61" style="width:0.463em;height:auto;vertical-align:-0.024em"> 为其高（由高和底边确定），<img class="inline-scan" src="../notation/p0268/m025.png" alt="原书行内记号" width="182" height="80" style="width:2.162em;height:auto;vertical-align:-0.218em"> 为顶点的坐标，则三角形两边 <img class="inline-scan" src="../notation/p0268/m026.png" alt="原书行内记号" width="123" height="62" style="width:1.461em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0268/m027.png" alt="原书行内记号" width="119" height="62" style="width:1.414em;height:auto;vertical-align:-0.028em"> 之和由下式给出：

[![原书图文，第 243 页](../../scans/p0268/b007.png)](../../scans/p0268/b007.png)

<a id="page-269"></a>

## 第 244 页

[原始扫描页](../../scans/p0269.png)

[![原书图文，第 244 页](../../scans/p0269/b001.png)](../../scans/p0269/b001.png)

图 3.18。

其中 <img class="inline-scan" src="../notation/p0269/m001.png" alt="原书行内记号" width="83" height="63" style="width:1.016em;height:auto;vertical-align:-0.016em"> 为底边的长度。由此我们得到

[![原书图文，第 244 页](../../scans/p0269/b002.png)](../../scans/p0269/b002.png)

我们当即看到：(1) <a class="formula-context" data-focus="0.37095,0.91393,0.43553,1.00000" href="../../scans/p0269/b002.png" aria-label="在原书图中定位此式">见原式</a> 为零，(2) <img class="inline-scan" src="../notation/p0269/expr-9ce33eb6bef470.png" alt="原书行内公式" width="182" height="82" style="width:2.229em;height:auto;vertical-align:-0.250em"> 恒为正；因此在 <img class="inline-scan" src="../../scans/p0269/i002.png" alt="原书行内记号" width="207" height="60" style="width:2.535em;height:auto;vertical-align:-0.024em"> 处取得极小值（参见 [第 243 页](chapter-03.md#page-268)）。此极小值由此等腰三角形给出。

同样地，我们得出：在所有具有给定周长和给定底边的三角形中，等腰三角形的面积最大。

例 <img class="inline-scan" src="../notation/p0269/m002.png" alt="原书行内记号" width="60" height="62" style="width:0.735em;height:auto;vertical-align:-0.042em"> 求直线上一点，使其到两给定定点的距离之和为最小。

给定一条直线和该直线同侧的两个定点 <img class="inline-scan" src="../notation/p0269/m003.png" alt="原书行内记号" width="56" height="60" style="width:0.686em;height:auto;vertical-align:-0.030em"> 与 <img class="inline-scan" src="../notation/p0269/m004.png" alt="原书行内记号" width="57" height="61" style="width:0.698em;height:auto;vertical-align:-0.042em">。现欲在直线上求一点 P，使得

[![原书图文，第 244 页](../../scans/p0269/b003.png)](../../scans/p0269/b003.png)

距离 <img class="inline-scan" src="../notation/p0269/expr-0d5aaa62fadb65.png" alt="原书行内公式" width="346" height="69" style="width:4.237em;height:auto;vertical-align:-0.115em"> 具有最小可能值。1 我们取给定的直线作为 <i>x</i> 轴，并采用图 <img class="inline-scan" src="../../scans/p0269/i008.png" alt="原书行内记号" width="161" height="63" style="width:1.971em;height:auto;vertical-align:-0.012em"> 中的记号。此时，所问的距离由下式给出：

[![原书图文，第 244 页](../../scans/p0269/b004.png)](../../scans/p0269/b004.png)

<img class="inline-scan" src="../notation/p0269/m005.png" alt="原书行内记号" width="21" height="31" style="width:0.300em;height:auto;vertical-align:0.238em">若 <img class="inline-scan" src="../notation/p0269/m006.png" alt="原书行内记号" width="46" height="53" style="width:0.657em;height:auto;vertical-align:-0.033em"> 与 <img class="inline-scan" src="../notation/p0269/m007.png" alt="原书行内记号" width="47" height="51" style="width:0.671em;height:auto;vertical-align:-0.019em"> 位于直线的两侧，则 <img class="inline-scan" src="../../scans/p0269/i010.png" alt="原书行内记号" width="47" height="49" style="width:0.671em;height:auto;vertical-align:0.014em"> 显然即为直线与线段 <img class="inline-scan" src="../../scans/p0269/i011.png" alt="原书行内记号" width="111" height="50" style="width:1.586em;height:auto;vertical-align:0.000em"> 的交集。

<a id="page-270"></a>

## 第 245 页

[原始扫描页](../../scans/p0270.png)

[![原书图文，第 245 页](../../scans/p0270/b001.png)](../../scans/p0270/b001.png)

图 3.19　反射定律。

于是我们得到

[![原书图文，第 245 页](../../scans/p0270/b002.png)](../../scans/p0270/b002.png)

方程 <img class="inline-scan" src="../notation/p0270/m001.png" alt="原书行内记号" width="661" height="91" style="width:7.701em;height:auto;vertical-align:-0.308em"> 意味着，因此直线 <img class="inline-scan" src="../notation/p0270/m002.png" alt="原书行内记号" width="109" height="62" style="width:1.270em;height:auto;vertical-align:-0.040em"> 与 <img class="inline-scan" src="../notation/p0270/m003.png" alt="原书行内记号" width="111" height="61" style="width:1.293em;height:auto;vertical-align:-0.040em"> 必须与给定直线成相等的角。<img class="inline-scan" src="../../scans/p0270/i002.png" alt="原书行内记号" width="182" height="81" style="width:2.120em;height:auto;vertical-align:-0.210em"> 的正号表明我们确实具有一个至少

[![原书图文，第 245 页](../../scans/p0270/b003.png)](../../scans/p0270/b003.png)

本问题的解与光的反射定律密切相关。根据光学中一个重要的原理，即费马的光程最短原理，光线的路径由下述性质确定：在给定条件下，光线从点 <img class="inline-scan" src="../notation/p0270/m004.png" alt="原书行内记号" width="56" height="61" style="width:0.652em;height:auto;vertical-align:-0.016em"> 传播到点 <img class="inline-scan" src="../notation/p0270/m005.png" alt="原书行内记号" width="59" height="78" style="width:0.687em;height:auto;vertical-align:-0.215em"> 所需的时间必须为最小值。若附加条件要求光线在从 <img class="inline-scan" src="../notation/p0270/m006.png" alt="原书行内记号" width="56" height="61" style="width:0.652em;height:auto;vertical-align:-0.005em"> 到 <img class="inline-scan" src="../notation/p0270/m007.png" alt="原书行内记号" width="57" height="61" style="width:0.664em;height:auto;vertical-align:0.007em"> 的路径中经过给定直线（例如镜面）上的某一点，则我们会看到，最短的时间是沿着入射角等于反射角的射线传播的。

<a id="page-271"></a>

## 第 246 页

[原始扫描页](../../scans/p0271.png)

[![原书图文，第 246 页](../../scans/p0271/b001.png)](../../scans/p0271/b001.png)

例 <img class="inline-scan" src="../notation/p0271/m001.png" alt="原书行内记号" width="61" height="62" style="width:0.755em;height:auto;vertical-align:-0.029em">折射定律 <img class="inline-scan" src="../notation/p0271/m002.png" alt="原书行内记号" width="504" height="81" style="width:6.235em;height:auto;vertical-align:-0.214em"> 设有两点 <img class="inline-scan" src="../notation/p0271/m003.png" alt="原书行内记号" width="54" height="60" style="width:0.642em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0271/m004.png" alt="原书行内记号" width="57" height="59" style="width:0.677em;height:auto;vertical-align:-0.016em"> 位于 <i>x</i> 轴两侧。从 <img class="inline-scan" src="../notation/p0271/m005.png" alt="原书行内记号" width="54" height="60" style="width:0.642em;height:auto;vertical-align:-0.028em"> 到 <img class="inline-scan" src="../notation/p0271/m006.png" alt="原书行内记号" width="57" height="60" style="width:0.677em;height:auto;vertical-align:-0.028em"> 的路径，若要求在 <i>x</i> 轴一侧的速度为 <img class="inline-scan" src="../notation/p0271/m008.png" alt="原书行内记号" width="62" height="57" style="width:0.737em;height:auto;vertical-align:-0.206em">，另一侧的速度为 <img class="inline-scan" src="../notation/p0271/m009.png" alt="原书行内记号" width="62" height="58" style="width:0.737em;height:auto;vertical-align:-0.206em">，且所需时间最短，该路径为何？

显然，这条最短路径必须由两段直线组成，这两段直线在 <img class="inline-scan" src="../../scans/p0271/i006.png" alt="原书行内记号" width="53" height="59" style="width:0.630em;height:auto;vertical-align:-0.012em"> 轴上的点 <i>x</i> 处相交。采用如下记号

[![原书图文，第 246 页](../../scans/p0271/b002.png)](../../scans/p0271/b002.png)

由图 3.20 可得两个 <a class="formula-context" data-focus="0.42454,0.00973,0.98473,0.06111" href="../../scans/p0271/b002.png" aria-label="在原书图中定位此式">见原式</a> 表达式：J h^2 + x^2 和 J h^2 + (a - x)^2。图 3.20。折射定律。

对于长度 <img class="inline-scan" src="../../scans/p0271/i008.png" alt="原书行内记号" width="290" height="71" style="width:3.446em;height:auto;vertical-align:-0.154em"> 分别，我们通过将两段路径的长度除以相应的速度，然后相加，从而求得沿此路径通过的时间；

[![原书图文，第 246 页](../../scans/p0271/b003.png)](../../scans/p0271/b003.png)

通过求导，我们得到

[![原书图文，第 246 页](../../scans/p0271/b004.png)](../../scans/p0271/b004.png)

<img class="inline-scan" src="../../scans/p0271/i009.png" alt="原书行内记号" width="20" height="29" style="width:0.276em;height:auto;vertical-align:0.207em"> 虽然前面的例子也可以用初等几何来处理，但这一例若不借助微积分则不易处理。

<a id="page-272"></a>

## 第 247 页

[原始扫描页](../../scans/p0272.png)

[![原书图文，第 247 页](../../scans/p0272/b001.png)](../../scans/p0272/b001.png)

正如图 <img class="inline-scan" src="../notation/p0272/m001.png" alt="原书行内记号" width="165" height="76" style="width:1.960em;height:auto;vertical-align:-0.170em"> 所示，方程 <img class="inline-scan" src="../notation/p0272/m002.png" alt="原书行内记号" width="363" height="84" style="width:4.313em;height:auto;vertical-align:-0.206em">，即方程

[![原书图文，第 247 页](../../scans/p0272/b002.png)](../../scans/p0272/b002.png)

等价于条件 <a class="formula-context" data-focus="0.51638,0.42687,0.58620,0.57650" href="../../scans/p0272/b002.png" aria-label="在原书图中定位此式">见原式</a> ) <a class="formula-context" data-focus="0.61607,0.42687,0.94294,0.57650" href="../../scans/p0272/b002.png" aria-label="在原书图中定位此式">见原式</a> 或读者应验证事实，即只有一个点

[![原书图文，第 247 页](../../scans/p0272/b003.png)](../../scans/p0272/b003.png)

满足此条件，且该点确实给出所需的最小值。

图 3.21　椭圆上到长轴上一给定点距离最短的点。

我们这一例的物理意义再次由光的最短时间原理给出。光线在两点之间传播时，其轨迹是所需时间最短的路径。若 <img class="inline-scan" src="../notation/p0272/m003.png" alt="原书行内记号" width="63" height="60" style="width:0.749em;height:auto;vertical-align:-0.231em"> 和 <img class="inline-scan" src="../notation/p0272/m004.png" alt="原书行内记号" width="63" height="59" style="width:0.749em;height:auto;vertical-align:-0.231em"> 分别表示光线在两种光学介质边界两侧的速率，则光线的轨迹将由我们的结果给出，即斯涅尔定律的一种形式。

[![原书图文，第 247 页](../../scans/p0272/b004.png)](../../scans/p0272/b004.png)

例 4。求椭圆上距离其长轴上给定某点最近的点（见图 <img class="inline-scan" src="../../scans/p0272/i004.png" alt="原书行内记号" width="187" height="77" style="width:2.222em;height:auto;vertical-align:-0.202em">）。将椭圆取为如下形式：

[![原书图文，第 247 页](../../scans/p0272/b005.png)](../../scans/p0272/b005.png)

<a id="page-273"></a>

## 第 248 页

[原始扫描页](../../scans/p0273.png)

并给定主轴上的点 <img class="inline-scan" src="../../scans/p0273/i001.png" alt="原书行内记号" width="195" height="88" style="width:2.340em;height:auto;vertical-align:-0.324em">，我们求得椭圆上任意点 <img class="inline-scan" src="../../scans/p0273/i002.png" alt="原书行内记号" width="178" height="78" style="width:2.136em;height:auto;vertical-align:-0.204em"> 到点 <img class="inline-scan" src="../../scans/p0273/i003.png" alt="原书行内记号" width="194" height="78" style="width:2.328em;height:auto;vertical-align:-0.240em"> 的距离表达式为

[![原书图文，第 248 页](../../scans/p0273/b001.png)](../../scans/p0273/b001.png)

其中 <img class="inline-scan" src="../notation/p0273/m001.png" alt="原书行内记号" width="465" height="74" style="width:5.580em;height:auto;vertical-align:-0.184em"> 表示 -a ~ x ~ a。函数 <img class="inline-scan" src="../../scans/p0273/i005.png" alt="原书行内记号" width="347" height="79" style="width:4.164em;height:auto;vertical-align:-0.216em"> 是凸的 <img class="inline-scan" src="../notation/p0273/m002.png" alt="原书行内记号" width="326" height="89" style="width:3.912em;height:auto;vertical-align:-0.316em">它对于相同的 <img class="inline-scan" src="../notation/p0273/m003.png" alt="原书行内记号" width="44" height="41" style="width:0.528em;height:auto;vertical-align:-0.016em"> 具有与 <img class="inline-scan" src="../notation/p0273/m004.png" alt="原书行内记号" width="49" height="64" style="width:0.588em;height:auto;vertical-align:-0.052em"> 本身相同的最小值。唯一的临界点为

[![原书图文，第 248 页](../../scans/p0273/b002.png)](../../scans/p0273/b002.png)

在 <img class="inline-scan" src="../notation/p0273/m005.png" alt="原书行内记号" width="636" height="85" style="width:7.609em;height:auto;vertical-align:-0.207em"> 处，若该点位于 <img class="inline-scan" src="../notation/p0273/m006.png" alt="原书行内记号" width="62" height="75" style="width:0.742em;height:auto;vertical-align:-0.171em"> 的定义域内，则代表极小值点；否则，<img class="inline-scan" src="../../scans/p0273/i009.png" alt="原书行内记号" width="46" height="62" style="width:0.552em;height:auto;vertical-align:-0.024em"> 的极小值对应于离 <img class="inline-scan" src="../../scans/p0273/i010.png" alt="原书行内记号" width="53" height="42" style="width:0.636em;height:auto;vertical-align:-0.024em"> 最近的主轴端点。因此，我们求得极小距离的值为

[![原书图文，第 248 页](../../scans/p0273/b003.png)](../../scans/p0273/b003.png)

### 3.7 函数的数量级 {#chapter-03-s8}

[![3.7 函数的数量级](../../scans/p0273/b004.png)](../../scans/p0273/b004.png)

函数在自变量取大值时的行为差异，引出了“数量级”的概念。由于这一内容极其重要，尽管它不直接联系到积分或“的”这一概念，此处仍值得简要讨论。

[![原书图文，第 248 页](../../scans/p0273/b005.png)](../../scans/p0273/b005.png)

<img class="inline-scan" src="../../scans/p0273/i011.png" alt="原书行内记号" width="60" height="41" style="width:0.742em;height:auto;vertical-align:-0.012em"> 数量级的概念。最简单的情况。

[![原书图文，第 248 页](../../scans/p0273/b006.png)](../../scans/p0273/b006.png)

如果变量 <img class="inline-scan" src="../notation/p0273/expr-4ebe912bb5e11b.png" alt="原书行内公式" width="43" height="41" style="width:0.516em;height:auto;vertical-align:-0.004em"> 增加到无界，那么对于 <img class="inline-scan" src="../notation/p0273/expr-f07953b6b8053c.png" alt="原书行内公式" width="229" height="73" style="width:2.748em;height:auto;vertical-align:-0.184em">，函数 <img class="inline-scan" src="../notation/p0273/m007.png" alt="原书行内记号" width="604" height="84" style="width:7.248em;height:auto;vertical-align:-0.293em"> 也增加到无界。然而，它们以本质上不同的方式增加。例如，函数 <img class="inline-scan" src="../notation/p0273/m008.png" alt="原书行内记号" width="70" height="61" style="width:0.840em;height:auto;vertical-align:-0.005em"> 比 <img class="inline-scan" src="../../scans/p0273/i016.png" alt="原书行内记号" width="96" height="73" style="width:1.152em;height:auto;vertical-align:-0.156em">“高阶无穷大”，所谓“高阶无穷大”是指：当 <img class="inline-scan" src="../../scans/p0273/i017.png" alt="原书行内记号" width="41" height="38" style="width:0.492em;height:auto;vertical-align:0.036em"> 增大时，商 <img class="inline-scan" src="../../scans/p0273/i018.png" alt="原书行内记号" width="161" height="82" style="width:1.932em;height:auto;vertical-align:-0.216em"> 本身趋于无穷大。同样，函数 <img class="inline-scan" src="../../scans/p0273/i019.png" alt="原书行内记号" width="67" height="52" style="width:0.804em;height:auto;vertical-align:0.036em"> 以更高阶趋于无穷

[![原书图文，第 248 页](../../scans/p0273/b007.png)](../../scans/p0273/b007.png)

比 <img class="inline-scan" src="../notation/p0273/expr-a4e2d3aa40da5c.png" alt="原书行内公式" width="71" height="65" style="width:0.852em;height:auto;vertical-align:0.019em"> 大，若 <img class="inline-scan" src="../notation/p0273/expr-a70af9e58a58f5.png" alt="原书行内公式" width="398" height="83" style="width:4.776em;height:auto;vertical-align:-0.221em"> 等。

通常地，对于两个函数 <img class="inline-scan" src="../notation/p0273/m009.png" alt="原书行内记号" width="151" height="81" style="width:1.812em;height:auto;vertical-align:-0.209em"> 和 <img class="inline-scan" src="../notation/p0273/m010.png" alt="原书行内记号" width="164" height="85" style="width:1.968em;height:auto;vertical-align:-0.269em">，若它们的绝对值随 <img class="inline-scan" src="../../scans/p0273/i021.png" alt="原书行内记号" width="41" height="38" style="width:0.492em;height:auto;vertical-align:0.024em"> 增大而无界增长，则称 <img class="inline-scan" src="../notation/p0273/m011.png" alt="原书行内记号" width="303" height="80" style="width:3.636em;height:auto;vertical-align:-0.221em"> 比 <img class="inline-scan" src="../notation/p0273/m013.png" alt="原书行内记号" width="141" height="85" style="width:1.692em;height:auto;vertical-align:-0.281em"> 高无穷大 <img class="inline-scan" src="../notation/p0273/m012.png" alt="原书行内记号" width="135" height="79" style="width:1.620em;height:auto;vertical-align:-0.221em"> 阶，前提是当 <img class="inline-scan" src="../notation/p0273/m014.png" alt="原书行内记号" width="245" height="43" style="width:2.940em;height:auto;vertical-align:-0.005em"> 时，商 <img class="inline-scan" src="../notation/p0273/m015.png" alt="原书行内记号" width="347" height="89" style="width:4.164em;height:auto;vertical-align:-0.293em"> 增大而无界；我们称 <img class="inline-scan" src="../../scans/p0273/i027.png" alt="原书行内记号" width="289" height="78" style="width:3.468em;height:auto;vertical-align:-0.192em"> 比 <img class="inline-scan" src="../../scans/p0273/i029.png" alt="原书行内记号" width="140" height="83" style="width:1.680em;height:auto;vertical-align:-0.252em"> 低无穷大 <img class="inline-scan" src="../../scans/p0273/i028.png" alt="原书行内记号" width="130" height="61" style="width:1.560em;height:auto;vertical-align:0.012em"> 阶，前提是商 <img class="inline-scan" src="../../scans/p0273/i030.png" alt="原书行内记号" width="343" height="86" style="width:4.116em;height:auto;vertical-align:-0.252em"> 随 <img class="inline-scan" src="../../scans/p0273/i031.png" alt="原书行内记号" width="41" height="39" style="width:0.492em;height:auto;vertical-align:0.060em"> 增大而趋于零；并且我们将说，当 <img class="inline-scan" src="../../scans/p0273/i032.png" alt="原书行内记号" width="40" height="38" style="width:0.480em;height:auto;vertical-align:0.036em"> 增加时，若商 <img class="inline-scan" src="../../scans/p0273/i033.png" alt="原书行内记号" width="347" height="87" style="width:4.164em;height:auto;vertical-align:-0.264em"> 趋于无穷大，则这两个函数为同阶无穷大。

<a id="page-274"></a>

## 第 249 页

[原始扫描页](../../scans/p0274.png)

具有一个不同于零的极限，或者至少保持在两个

[![原书图文，第 249 页](../../scans/p0274/b001.png)](../../scans/p0274/b001.png)

具有固定正界限。例如，函数 <a class="formula-context" data-focus="0.74871,0.00263,0.98682,0.99253" href="../../scans/p0274/b001.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0274/m001.png" alt="原书行内记号" width="172" height="82" style="width:2.106em;height:auto;vertical-align:-0.237em">，其中 <img class="inline-scan" src="../notation/p0274/m002.png" alt="原书行内记号" width="228" height="75" style="width:2.792em;height:auto;vertical-align:-0.188em"> 将与函数同阶。

[![原书图文，第 249 页](../../scans/p0274/b002.png)](../../scans/p0274/b002.png)

<img class="inline-scan" src="../notation/p0274/expr-402948a274e0a6.png" alt="原书行内公式" width="363" height="85" style="width:4.445em;height:auto;vertical-align:-0.261em"> 对于商 <img class="inline-scan" src="../notation/p0274/expr-49043d6b2021cc.png" alt="原书行内公式" width="1184" height="89" style="width:14.498em;height:auto;vertical-align:-0.273em">，当 <img class="inline-scan" src="../notation/p0274/expr-756666ac11e6d0.png" alt="原书行内公式" width="278" height="57" style="width:3.404em;height:auto;vertical-align:-0.163em"> 时其极限为 <img class="inline-scan" src="../notation/p0274/expr-11ea87e71252c6.png" alt="原书行内公式" width="75" height="78" style="width:0.918em;height:auto;vertical-align:-0.200em">；另一方面，函数 <img class="inline-scan" src="../notation/p0274/expr-26173d7564bcdb.png" alt="原书行内公式" width="394" height="73" style="width:4.825em;height:auto;vertical-align:-0.126em"> 变为比函数 <img class="inline-scan" src="../../scans/p0274/i002.png" alt="原书行内记号" width="418" height="72" style="width:5.118em;height:auto;vertical-align:-0.110em"> 高阶无穷大。

[![原书图文，第 249 页](../../scans/p0274/b003.png)](../../scans/p0274/b003.png)

两个 <img class="inline-scan" src="../notation/p0274/m003.png" alt="原书行内记号" width="480" height="80" style="width:5.872em;height:auto;vertical-align:-0.237em"> 之和与 <img class="inline-scan" src="../notation/p0274/m004.png" alt="原书行内记号" width="548" height="86" style="width:6.703em;height:auto;vertical-align:-0.286em"> 之和的阶高于 <img class="inline-scan" src="../../scans/p0274/i003.png" alt="原书行内记号" width="163" height="84" style="width:1.996em;height:auto;vertical-align:-0.257em">，则其阶与 <img class="inline-scan" src="../notation/p0274/m005.png" alt="原书行内记号" width="171" height="80" style="width:2.094em;height:auto;vertical-align:-0.237em"> 相同。对于

[![原书图文，第 249 页](../../scans/p0274/b004.png)](../../scans/p0274/b004.png)

<a class="formula-context" data-focus="0.01154,0.01151,0.54684,0.53003" href="../../scans/p0274/b004.png" aria-label="在原书图中定位此式">见原式</a> 且由假设可知，当 <img class="inline-scan" src="../notation/p0274/m006.png" alt="原书行内记号" width="44" height="40" style="width:0.539em;height:auto;vertical-align:0.021em"> 增大时，该表达式趋于 1。

<img class="inline-scan" src="../../scans/p0274/i006.png" alt="原书行内记号" width="59" height="60" style="width:0.701em;height:auto;vertical-align:-0.024em">指数函数与对数函数的数量级我们可能会倾向于通过一个尺度来度量函数的数量级，将量 <img class="inline-scan" src="../../scans/p0274/i009.png" alt="原书行内记号" width="41" height="38" style="width:0.502em;height:auto;vertical-align:0.037em"> 的数量级定为 1，将幂 <img class="inline-scan" src="../../scans/p0274/i010.png" alt="原书行内记号" width="364" height="77" style="width:4.457em;height:auto;vertical-align:-0.208em"> 的数量级定为 <img class="inline-scan" src="../../scans/p0274/i011.png" alt="原书行内记号" width="60" height="40" style="width:0.735em;height:auto;vertical-align:-0.024em"> 一个 <img class="inline-scan" src="../../scans/p0274/i012.png" alt="原书行内记号" width="112" height="60" style="width:1.371em;height:auto;vertical-align:-0.012em"> 次多项显然具有数量级 <img class="inline-scan" src="../notation/p0274/m007.png" alt="原书行内记号" width="71" height="58" style="width:0.869em;height:auto;vertical-align:-0.176em"> 一个有理函数，其分子次数比分母次数高 <img class="inline-scan" src="../notation/p0274/m008.png" alt="原书行内记号" width="41" height="66" style="width:0.502em;height:auto;vertical-align:-0.041em"> 的，其数量级为 <img class="inline-scan" src="../../scans/p0274/i015.png" alt="原书行内记号" width="59" height="63" style="width:0.722em;height:auto;vertical-align:-0.012em">。然而，事实证明，试图用上述标度来描述任意函数的数量级，必然失败。因为存在某些函数，其增长阶数高于 <img class="inline-scan" src="../notation/p0274/m009.png" alt="原书行内记号" width="71" height="56" style="width:0.869em;height:auto;vertical-align:-0.005em"> 的 <img class="inline-scan" src="../notation/p0274/m010.png" alt="原书行内记号" width="63" height="55" style="width:0.771em;height:auto;vertical-align:-0.189em"> 的幂，无论 <img class="inline-scan" src="../../scans/p0274/i017.png" alt="原书行内记号" width="41" height="39" style="width:0.502em;height:auto;vertical-align:-0.012em"> 选得多么大；同样，也存在某些函数，其增长阶数低于 <img class="inline-scan" src="../../scans/p0274/i018.png" alt="原书行内记号" width="89" height="70" style="width:1.090em;height:auto;vertical-align:-0.171em"> 的幂，无论正数 <img class="inline-scan" src="../../scans/p0274/i019.png" alt="原书行内记号" width="42" height="39" style="width:0.514em;height:auto;vertical-align:-0.024em"> 选得多么小。因此，这些函数将不适合我们的尺度。

在不深入探讨详细理论的情况下，我们陈述如下：

[![原书图文，第 249 页](../../scans/p0274/b005.png)](../../scans/p0274/b005.png)

定理。<img class="inline-scan" src="../notation/p0274/m011.png" alt="原书行内记号" width="241" height="78" style="width:3.077em;height:auto;vertical-align:-0.248em">任意一个大于 1 的数，则商<img class="inline-scan" src="../notation/p0274/m012.png" alt="原书行内记号" width="138" height="85" style="width:1.762em;height:auto;vertical-align:-0.273em">趋于无穷<img class="inline-scan" src="../notation/p0274/m014.png" alt="原书行内记号" width="140" height="44" style="width:1.787em;height:auto;vertical-align:-0.031em">增加。

证明。为此，我们构造一个函数

[![原书图文，第 249 页](../../scans/p0274/b006.png)](../../scans/p0274/b006.png)

显然，只需证明当 <img class="inline-scan" src="../notation/p0274/expr-77b22652f4e3b6.png" alt="原书行内公式" width="44" height="41" style="width:0.539em;height:auto;vertical-align:-0.017em"> 趋于 <img class="inline-scan" src="../notation/p0274/expr-24fff603afa493.png" alt="原书行内公式" width="172" height="64" style="width:2.106em;height:auto;vertical-align:-0.140em"> 时，<img class="inline-scan" src="../../scans/p0274/i021.png" alt="原书行内记号" width="140" height="84" style="width:1.714em;height:auto;vertical-align:-0.245em"> 趋于无穷大。为此，我们考虑导数。

[![原书图文，第 249 页](../../scans/p0274/b007.png)](../../scans/p0274/b007.png)

<a id="page-275"></a>

## 第 250 页

[原始扫描页](../../scans/p0275.png)

并注意到，对于 <img class="inline-scan" src="../notation/p0275/m001.png" alt="原书行内记号" width="571" height="90" style="width:6.652em;height:auto;vertical-align:-0.273em">，该值不小于正数 <img class="inline-scan" src="../notation/p0275/m002.png" alt="原书行内记号" width="258" height="87" style="width:3.006em;height:auto;vertical-align:-0.272em">；因此，对于 <img class="inline-scan" src="../notation/p0275/m003.png" alt="原书行内记号" width="205" height="76" style="width:2.388em;height:auto;vertical-align:-0.202em"> 有

[![原书图文，第 250 页](../../scans/p0275/b001.png)](../../scans/p0275/b001.png)

当 <img class="inline-scan" src="../../scans/p0275/i008.png" alt="原书行内记号" width="266" height="45" style="width:3.099em;height:auto;vertical-align:-0.035em"> 时，右端变为无穷大。我们给出这个重要定理的第二个证明：<img class="inline-scan" src="../notation/p0275/m004.png" alt="原书行内记号" width="401" height="101" style="width:4.672em;height:auto;vertical-align:-0.155em">。

[![原书图文，第 250 页](../../scans/p0275/b002.png)](../../scans/p0275/b002.png)

<img class="inline-scan" src="../notation/p0275/expr-72f20962f7ce55.png" alt="原书行内公式" width="396" height="77" style="width:4.614em;height:auto;vertical-align:-0.144em">有<img class="inline-scan" src="../notation/p0275/expr-c3bb1bd4fd3287.png" alt="原书行内公式" width="200" height="73" style="width:2.330em;height:auto;vertical-align:-0.109em">且<img class="inline-scan" src="../notation/p0275/expr-d8bf127455ac6e.png" alt="原书行内公式" width="227" height="74" style="width:2.645em;height:auto;vertical-align:-0.120em">设<img class="inline-scan" src="../notation/p0275/expr-d0eebd0b6ae577.png" alt="原书行内公式" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.027em">是那个整数，使得<img class="inline-scan" src="../notation/p0275/expr-b4875a4b886a9b.png" alt="原书行内公式" width="571" height="77" style="width:6.652em;height:auto;vertical-align:-0.155em">我们可以取<img class="inline-scan" src="../notation/p0275/expr-05a3ca63e6d134.png" alt="原书行内公式" width="229" height="76" style="width:2.668em;height:auto;vertical-align:-0.155em">从而<img class="inline-scan" src="../notation/p0275/expr-1a12b8b0b67e30.png" alt="原书行内公式" width="228" height="77" style="width:2.656em;height:auto;vertical-align:-0.179em">应用引理：[第 64 页](chapter-01.md#page-89)，有

[![原书图文，第 250 页](../../scans/p0275/b003.png)](../../scans/p0275/b003.png)

从而

[![原书图文，第 250 页](../../scans/p0275/b004.png)](../../scans/p0275/b004.png)

因此，它随 <img class="inline-scan" src="../../scans/p0275/i013.png" alt="原书行内记号" width="59" height="43" style="width:0.687em;height:auto;vertical-align:-0.035em"> 趋于无穷大。由刚刚证明的事实，许多其他结论随之成立。例如：对于

[![原书图文，第 250 页](../../scans/p0275/b005.png)](../../scans/p0275/b005.png)

每一个正指数 <img class="inline-scan" src="../notation/p0275/expr-52949618d9fd89.png" alt="原书行内公式" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.016em"> 和每一个数 <img class="inline-scan" src="../notation/p0275/expr-e962a5069cc16f.png" alt="原书行内公式" width="200" height="71" style="width:2.330em;height:auto;vertical-align:-0.121em">，商 <img class="inline-scan" src="../notation/p0275/expr-a77e3a1f92018e.png" alt="原书行内公式" width="166" height="84" style="width:1.934em;height:auto;vertical-align:-0.238em"> 随着 <img class="inline-scan" src="../../scans/p0275/i014.png" alt="原书行内记号" width="43" height="38" style="width:0.501em;height:auto;vertical-align:0.023em"> 的增加而趋于无穷大；也就是说，

[![原书图文，第 250 页](../../scans/p0275/b006.png)](../../scans/p0275/b006.png)

定理。指数函数比任何 <img class="inline-scan" src="../../scans/p0275/i015.png" alt="原书行内记号" width="57" height="43" style="width:0.698em;height:auto;vertical-align:-0.037em"> 的幂级数大 <img class="inline-scan" src="../notation/p0275/m006.png" alt="原书行内记号" width="131" height="86" style="width:1.678em;height:auto;vertical-align:-0.325em">。

[![原书图文，第 250 页](../../scans/p0275/b007.png)](../../scans/p0275/b007.png)

对于证明，我们只需证明表达式中的九次方根，即

[![原书图文，第 250 页](../../scans/p0275/b008.png)](../../scans/p0275/b008.png)

趋于无穷大。然而，这直接从前面的定理得出，只需将 <img class="inline-scan" src="../../scans/p0275/i017.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.023em"> 替换为 <img class="inline-scan" src="../../scans/p0275/i018.png" alt="原书行内记号" width="298" height="83" style="width:3.472em;height:auto;vertical-align:-0.210em">。以同样的方式，我们证明如下定理。对于每一个正的 <img class="inline-scan" src="../../scans/p0275/i019.png" alt="原书行内记号" width="42" height="38" style="width:0.489em;height:auto;vertical-align:-0.012em"> 值，当 <img class="inline-scan" src="../../scans/p0275/i021.png" alt="原书行内记号" width="277" height="55" style="width:3.227em;height:auto;vertical-align:-0.140em"> 时，商 <img class="inline-scan" src="../../scans/p0275/i020.png" alt="原书行内记号" width="321" height="88" style="width:3.740em;height:auto;vertical-align:-0.268em"> 趋于零，即

[![原书图文，第 250 页](../../scans/p0275/b009.png)](../../scans/p0275/b009.png)

定理。对数变为无穷大时，其阶数低于任意小的正幂的 <img class="inline-scan" src="../../scans/p0275/i022.png" alt="原书行内记号" width="59" height="42" style="width:0.722em;height:auto;vertical-align:0.000em"> 的 <img class="inline-scan" src="../notation/p0275/m007.png" alt="原书行内记号" width="168" height="80" style="width:2.158em;height:auto;vertical-align:-0.235em">。

[![原书图文，第 250 页](../../scans/p0275/b010.png)](../../scans/p0275/b010.png)

证明。若将 <img class="inline-scan" src="../notation/p0275/expr-d9602078605336.png" alt="原书行内公式" width="339" height="84" style="width:4.351em;height:auto;vertical-align:-0.299em"> 设定为使得我们的商转化为 <img class="inline-scan" src="../../scans/p0275/i023.png" alt="原书行内记号" width="178" height="83" style="width:2.074em;height:auto;vertical-align:-0.210em">，则只需再设定 <img class="inline-scan" src="../notation/p0275/m009.png" alt="原书行内记号" width="261" height="68" style="width:3.041em;height:auto;vertical-align:-0.144em">，即可得证。

<a id="page-276"></a>

## 第 251 页

[原始扫描页](../../scans/p0276.png)

<img class="inline-scan" src="../../scans/p0276/i001.png" alt="原书行内记号" width="227" height="74" style="width:2.645em;height:auto;vertical-align:-0.140em"> 且我们的商 <img class="inline-scan" src="../../scans/p0276/i002.png" alt="原书行内记号" width="137" height="82" style="width:1.596em;height:auto;vertical-align:-0.210em"> 当 <img class="inline-scan" src="../../scans/p0276/i003.png" alt="原书行内记号" width="43" height="58" style="width:0.501em;height:auto;vertical-align:-0.186em"> 趋于无穷大时趋于零。由于 <img class="inline-scan" src="../notation/p0276/m001.png" alt="原书行内记号" width="44" height="59" style="width:0.513em;height:auto;vertical-align:-0.202em"> 随着 <img class="inline-scan" src="../../scans/p0276/i005.png" alt="原书行内记号" width="42" height="40" style="width:0.489em;height:auto;vertical-align:0.000em"> 趋于无穷大，我们的定理得证。

基于这些结果，我们可以构造出数量级远大于指数函数及其他数量级远小于对数函数的函数。例如，函数 <img class="inline-scan" src="../../scans/p0276/i006.png" alt="原书行内记号" width="127" height="69" style="width:1.480em;height:auto;vertical-align:-0.012em"> 的数量级高于指数函数，而函数 <img class="inline-scan" src="../../scans/p0276/i007.png" alt="原书行内记号" width="304" height="83" style="width:3.542em;height:auto;vertical-align:-0.268em"> 的数量级低于对数；此外，我们可以像这样重复这一过程任意多次，将符号 <img class="inline-scan" src="../notation/p0276/m002.png" alt="原书行内记号" width="37" height="43" style="width:0.431em;height:auto;vertical-align:-0.016em"> 或 <img class="inline-scan" src="../notation/p0276/m003.png" alt="原书行内记号" width="112" height="84" style="width:1.305em;height:auto;vertical-align:-0.273em"> 堆叠到任意程度。

[![原书图文，第 251 页](../../scans/p0276/b001.png)](../../scans/p0276/b001.png)

所有函数 <img class="inline-scan" src="../notation/p0276/m004.png" alt="原书行内记号" width="1266" height="90" style="width:14.750em;height:auto;vertical-align:-0.284em"> 等，当 <img class="inline-scan" src="../../scans/p0276/i009.png" alt="原书行内记号" width="62" height="55" style="width:0.722em;height:auto;vertical-align:-0.151em"> 充分大时，最终都会变得任意大，但增长得越来越慢。例如，取 <img class="inline-scan" src="../../scans/p0276/i010.png" alt="原书行内记号" width="41" height="40" style="width:0.478em;height:auto;vertical-align:0.012em"> 为巨大的数 <img class="inline-scan" src="../../scans/p0276/i011.png" alt="原书行内记号" width="330" height="63" style="width:3.845em;height:auto;vertical-align:-0.023em">，我们发现 <img class="inline-scan" src="../../scans/p0276/i012.png" alt="原书行内记号" width="175" height="83" style="width:2.039em;height:auto;vertical-align:-0.268em"> 约为 <img class="inline-scan" src="../notation/p0276/m005.png" alt="原书行内记号" width="142" height="75" style="width:1.654em;height:auto;vertical-align:-0.168em">，而 <img class="inline-scan" src="../notation/p0276/m006.png" alt="原书行内记号" width="358" height="87" style="width:4.171em;height:auto;vertical-align:-0.284em"> 仅约为 <img class="inline-scan" src="../../scans/p0276/i014.png" alt="原书行内记号" width="124" height="62" style="width:1.445em;height:auto;vertical-align:-0.023em">。

[![原书图文，第 251 页](../../scans/p0276/b002.png)](../../scans/p0276/b002.png)

<img class="inline-scan" src="../notation/p0276/m007.png" alt="原书行内记号" width="58" height="44" style="width:0.682em;height:auto;vertical-align:-0.028em"> 一般性说明 上述讨论表明，不可能为所有函数分配确定的数值作为其数量级，使得对于两个函数，数量级较大的那个函数具有较大的数值。例如，如果函数 <img class="inline-scan" src="../../scans/p0276/i015.png" alt="原书行内记号" width="42" height="40" style="width:0.489em;height:auto;vertical-align:0.012em"> 的数量级为

[![原书图文，第 251 页](../../scans/p0276/b003.png)](../../scans/p0276/b003.png)

为 1，而函数 <img class="inline-scan" src="../notation/p0276/expr-21ede19ca561ef.png" alt="原书行内公式" width="139" height="61" style="width:1.619em;height:auto;vertical-align:-0.005em"> 的数量级为 <img class="inline-scan" src="../notation/p0276/expr-cd7ffc8f02d431.png" alt="原书行内公式" width="219" height="75" style="width:2.551em;height:auto;vertical-align:-0.191em">，那么函数 <img class="inline-scan" src="../notation/p0276/m008.png" alt="原书行内记号" width="238" height="85" style="width:2.773em;height:auto;vertical-align:-0.296em"> 的数量级就必定大于

[![原书图文，第 251 页](../../scans/p0276/b004.png)](../../scans/p0276/b004.png)

无论 <img class="inline-scan" src="../notation/p0276/expr-b8bda2b677174f.png" alt="原书行内公式" width="32" height="37" style="width:0.373em;height:auto;vertical-align:-0.005em"> 选得多么小，<img class="inline-scan" src="../notation/p0276/expr-e8f6b23ddf1fc0.png" alt="原书行内公式" width="198" height="70" style="width:2.307em;height:auto;vertical-align:-0.121em"> 的 1 都大于它。但这样的数是不存在的。

此外，不难看到，函数甚至根本不需要具有明确的量级相对次序。例如，函数

[![原书图文，第 251 页](../../scans/p0276/b005.png)](../../scans/p0276/b005.png)

<img class="inline-scan" src="../notation/p0276/expr-92668337e52ab5.png" alt="原书行内公式" width="1268" height="85" style="width:14.773em;height:auto;vertical-align:-0.249em"> 随 <img class="inline-scan" src="../notation/p0276/expr-75c69cc1252873.png" alt="原书行内公式" width="45" height="42" style="width:0.524em;height:auto;vertical-align:0.007em"> 增大而不趋于任何确定的极限；相反地，对于 <img class="inline-scan" src="../notation/p0276/m009.png" alt="原书行内记号" width="261" height="44" style="width:3.041em;height:auto;vertical-align:-0.040em">（其中 <img class="inline-scan" src="../notation/p0276/m010.png" alt="原书行内记号" width="42" height="43" style="width:0.489em;height:auto;vertical-align:-0.040em"> 为整数），其值为

[![原书图文，第 251 页](../../scans/p0276/b006.png)](../../scans/p0276/b006.png)

是 <img class="inline-scan" src="../notation/p0276/expr-d3eef1ba18e5dc.png" alt="原书行内公式" width="173" height="85" style="width:2.016em;height:auto;vertical-align:-0.203em">，而对于 <img class="inline-scan" src="../notation/p0276/expr-a975980e75cb0e.png" alt="原书行内公式" width="482" height="81" style="width:5.616em;height:auto;vertical-align:-0.168em"> 则是 <img class="inline-scan" src="../notation/p0276/expr-f2bb3cf784a6bd.png" alt="原书行内公式" width="1005" height="85" style="width:11.709em;height:auto;vertical-align:-0.180em">。尽管分子和分母都趋于无穷，但商既保持在正有界之间，也不趋于零，也不趋于无穷。因此，分子既不与分母同阶，也不比分母低阶，也不比分母高阶。这种看似令人惊讶的情况仅仅意味着，我们的定义并非设计成能够比较任意一对函数。这并非缺陷；我们无意比较此类 1 的阶。另一个简单的证明可以提出：当 <a class="formula-context" data-focus="0.57380,0.11641,0.64393,0.35883" href="../../scans/p0276/b007.png" aria-label="在原书图中定位此式">见原式</a> 且 <img class="inline-scan" src="../notation/p0276/expr-b719038261c2e6.png" alt="原书行内公式" width="172" height="60" style="width:2.345em;height:auto;vertical-align:-0.087em"> 时

[![原书图文，第 251 页](../../scans/p0276/b007.png)](../../scans/p0276/b007.png)

如果我们选取 <img class="inline-scan" src="../../scans/p0276/i018.png" alt="原书行内记号" width="29" height="34" style="width:0.395em;height:auto;vertical-align:-0.014em"> 等于 <img class="inline-scan" src="../../scans/p0276/i019.png" alt="原书行内记号" width="36" height="33" style="width:0.491em;height:auto;vertical-align:0.027em">，并将该不等式的两边同时除以 <img class="inline-scan" src="../../scans/p0276/i020.png" alt="原书行内记号" width="82" height="58" style="width:1.118em;height:auto;vertical-align:-0.136em">，那么

[![原书图文，第 251 页](../../scans/p0276/b008.png)](../../scans/p0276/b008.png)

由此可知 <img class="inline-scan" src="../notation/p0276/m011.png" alt="原书行内记号" width="427" height="76" style="width:5.823em;height:auto;vertical-align:-0.318em"> 当 <img class="inline-scan" src="../notation/p0276/m012.png" alt="原书行内记号" width="236" height="38" style="width:3.218em;height:auto;vertical-align:-0.059em"> 时。

<a id="page-277"></a>

## 第 252 页

[原始扫描页](../../scans/p0277.png)

作为分子和分母的函数；已知其中一个的值，我们无法获得关于另一个的任何有用信息。

<img class="inline-scan" src="../../scans/p0277/i006.png" alt="原书行内记号" width="62" height="61" style="width:0.767em;height:auto;vertical-align:-0.049em"> 任意点邻域内 <img class="inline-scan" src="../../scans/p0277/i007.png" alt="原书行内记号" width="40" height="42" style="width:0.495em;height:auto;vertical-align:-0.037em"> 函数的数量级。正如我们可以比较函数在 <img class="inline-scan" src="../../scans/p0277/i008.png" alt="原书行内记号" width="246" height="43" style="width:2.866em;height:auto;vertical-align:-0.023em"> 处的行为，我们也可以比较在有限点趋于无穷的函数。

[![原书图文，第 252 页](../../scans/p0277/b001.png)](../../scans/p0277/b001.png)

我们称函数 <img class="inline-scan" src="../notation/p0277/expr-7967cca442fb1d.png" alt="原书行内公式" width="592" height="85" style="width:6.897em;height:auto;vertical-align:-0.213em"> 在点 <img class="inline-scan" src="../../scans/p0277/i009.png" alt="原书行内记号" width="228" height="75" style="width:2.656em;height:auto;vertical-align:-0.163em"> 处为第一类无穷大，相应地，函数

[![原书图文，第 252 页](../../scans/p0277/b002.png)](../../scans/p0277/b002.png)

<img class="inline-scan" src="../notation/p0277/expr-c7575a1d1abc24.png" alt="原书行内公式" width="345" height="86" style="width:4.019em;height:auto;vertical-align:-0.249em"> 在 <img class="inline-scan" src="../notation/p0277/expr-e49973a887c954.png" alt="原书行内公式" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.040em"> 为正时，以 <img class="inline-scan" src="../notation/p0277/expr-9d5df4916d44a5.png" alt="原书行内公式" width="65" height="56" style="width:0.757em;height:auto;vertical-align:-0.180em"> 为阶趋于无穷。

于是我们认识到，函数 <img class="inline-scan" src="../../scans/p0277/i010.png" alt="原书行内记号" width="223" height="71" style="width:2.598em;height:auto;vertical-align:-0.035em"> 在 <img class="inline-scan" src="../../scans/p0277/i011.png" alt="原书行内记号" width="220" height="71" style="width:2.563em;height:auto;vertical-align:-0.175em"> 下变为

[![原书图文，第 252 页](../../scans/p0277/b003.png)](../../scans/p0277/b003.png)

高阶无穷大，而函数 <img class="inline-scan" src="../notation/p0277/m001.png" alt="原书行内记号" width="379" height="87" style="width:4.416em;height:auto;vertical-align:-0.284em"> 为比所有这些幂都低阶的无穷小；也就是说，极限关系

[![原书图文，第 252 页](../../scans/p0277/b004.png)](../../scans/p0277/b004.png)

为证实这一点，我们只需将 <img class="inline-scan" src="../notation/p0277/m002.png" alt="原书行内记号" width="510" height="85" style="width:5.942em;height:auto;vertical-align:-0.214em"> 代入，此时我们的陈述便归结为关于 [第 249 页](chapter-03.md#page-274)， 的已知定理，因为

[![原书图文，第 252 页](../../scans/p0277/b005.png)](../../scans/p0277/b005.png)

并且当 <img class="inline-scan" src="../notation/p0277/m005.png" alt="原书行内记号" width="44" height="42" style="width:0.513em;height:auto;vertical-align:0.019em"> 趋于 <img class="inline-scan" src="../notation/p0277/m006.png" alt="原书行内记号" width="167" height="73" style="width:1.946em;height:auto;vertical-align:-0.121em"> 时，<img class="inline-scan" src="../notation/p0277/m004.png" alt="原书行内记号" width="44" height="59" style="width:0.513em;height:auto;vertical-align:-0.191em"> 趋于无穷大（通过将一点 <img class="inline-scan" src="../../scans/p0277/i015.png" alt="原书行内记号" width="37" height="70" style="width:0.431em;height:auto;vertical-align:-0.105em"> 处的行为归结为无穷远处的行为的方法）

[![原书图文，第 252 页](../../scans/p0277/b006.png)](../../scans/p0277/b006.png)

代入 <img class="inline-scan" src="../notation/p0277/m007.png" alt="原书行内记号" width="480" height="85" style="width:5.592em;height:auto;vertical-align:-0.225em"> 经常证明是有用的。)

<img class="inline-scan" src="../../scans/p0277/i016.png" alt="原书行内记号" width="58" height="42" style="width:0.718em;height:auto;vertical-align:-0.025em"> 趋于零的 <img class="inline-scan" src="../../scans/p0277/i017.png" alt="原书行内记号" width="40" height="41" style="width:0.495em;height:auto;vertical-align:-0.025em"> 函数的数量级（或微小性）

[![原书图文，第 252 页](../../scans/p0277/b007.png)](../../scans/p0277/b007.png)

正如我们借助“阶”的概念来描述函数趋于无穷的方式，我们也可以规定函数趋于零的方式。我们说，当 <img class="inline-scan" src="../notation/p0277/m008.png" alt="原书行内记号" width="246" height="45" style="width:2.866em;height:auto;vertical-align:-0.039em"> 时，数量 <img class="inline-scan" src="../notation/p0277/m009.png" alt="原书行内记号" width="103" height="84" style="width:1.200em;height:auto;vertical-align:-0.225em"> 以第一阶趋于零；数量 <img class="inline-scan" src="../notation/p0277/m010.png" alt="原书行内记号" width="133" height="70" style="width:1.550em;height:auto;vertical-align:-0.190em">，其中 <img class="inline-scan" src="../notation/p0277/m011.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.039em"> 为正，以 <img class="inline-scan" src="../../scans/p0277/i021.png" alt="原书行内记号" width="61" height="41" style="width:0.711em;height:auto;vertical-align:-0.012em"> 阶趋于零。我们再次发现，函数 <img class="inline-scan" src="../../scans/p0277/i022.png" alt="原书行内记号" width="232" height="87" style="width:2.703em;height:auto;vertical-align:-0.280em"> 比任意幂 <img class="inline-scan" src="../notation/p0277/m012.png" alt="原书行内记号" width="112" height="54" style="width:1.386em;height:auto;vertical-align:0.021em"> 低 <img class="inline-scan" src="../../scans/p0277/i023.png" alt="原书行内记号" width="41" height="42" style="width:0.507em;height:auto;vertical-align:0.000em"> 阶趋于零，即，对于每一个正 <img class="inline-scan" src="../notation/p0277/m013.png" alt="原书行内记号" width="45" height="41" style="width:0.524em;height:auto;vertical-align:-0.015em">，关系式

[![原书图文，第 252 页](../../scans/p0277/b008.png)](../../scans/p0277/b008.png)

同样地，我们说对于 <img class="inline-scan" src="../notation/p0277/m014.png" alt="原书行内记号" width="209" height="73" style="width:2.435em;height:auto;vertical-align:-0.109em">，量 <img class="inline-scan" src="../notation/p0277/m015.png" alt="原书行内记号" width="209" height="72" style="width:2.435em;height:auto;vertical-align:-0.109em"> 以 <img class="inline-scan" src="../notation/p0277/m016.png" alt="原书行内记号" width="91" height="80" style="width:1.060em;height:auto;vertical-align:-0.203em"> 的 <img class="inline-scan" src="../notation/p0277/m017.png" alt="原书行内记号" width="62" height="43" style="width:0.722em;height:auto;vertical-align:-0.040em"> 阶趋于零。有了我们的结果，一阶量 <a class="formula-context" data-focus="0.39654,0.74973,0.44269,0.97913" href="../../scans/p0277/b008.png" aria-label="在原书图中定位此式">见原式</a>

<a id="page-278"></a>

## 第 253 页

[原始扫描页](../../scans/p0278.png)

容易证明这些关系。

[![原书图文，第 253 页](../../scans/p0278/b001.png)](../../scans/p0278/b001.png)

通常表述如下：

[![原书图文，第 253 页](../../scans/p0278/b002.png)](../../scans/p0278/b002.png)

<img class="inline-scan" src="../notation/p0278/m001.png" alt="原书行内记号" width="736" height="90" style="width:8.659em;height:auto;vertical-align:-0.286em"> 在 <img class="inline-scan" src="../notation/p0278/m002.png" alt="原书行内记号" width="513" height="65" style="width:6.035em;height:auto;vertical-align:-0.027em"> 比任何幂 <img class="inline-scan" src="../notation/p0278/m003.png" alt="原书行内记号" width="171" height="81" style="width:2.012em;height:auto;vertical-align:-0.217em"> 的指数函数 <img class="inline-scan" src="../notation/p0278/m004.png" alt="原书行内记号" width="195" height="76" style="width:2.294em;height:auto;vertical-align:-0.017em"> 在 <img class="inline-scan" src="../notation/p0278/m005.png" alt="原书行内记号" width="144" height="53" style="width:1.694em;height:auto;vertical-align:-0.017em"> 比任何幂 <img class="inline-scan" src="../../scans/p0278/i001.png" alt="原书行内记号" width="61" height="42" style="width:0.718em;height:auto;vertical-align:-0.024em"> 高阶地趋于零。

[![原书图文，第 253 页](../../scans/p0278/b003.png)](../../scans/p0278/b003.png)

<img class="inline-scan" src="../notation/p0278/m006.png" alt="原书行内记号" width="64" height="80" style="width:0.753em;height:auto;vertical-align:-0.228em"> 量级 <img class="inline-scan" src="../notation/p0278/m007.png" alt="原书行内记号" width="157" height="67" style="width:1.847em;height:auto;vertical-align:-0.052em"> 与 <img class="inline-scan" src="../notation/p0278/m008.png" alt="原书行内记号" width="596" height="81" style="width:7.012em;height:auto;vertical-align:-0.217em"> 量级：一种方便地指出一个 <img class="inline-scan" src="../../scans/p0278/i002.png" alt="原书行内记号" width="450" height="82" style="width:5.400em;height:auto;vertical-align:-0.240em"> 为较低量级的

[![原书图文，第 253 页](../../scans/p0278/b004.png)](../../scans/p0278/b004.png)

比函数 <img class="inline-scan" src="../notation/p0278/expr-11fe67c1a366d2.png" alt="原书行内公式" width="144" height="87" style="width:1.728em;height:auto;vertical-align:-0.293em"> 的阶高时，记为 <img class="inline-scan" src="../notation/p0278/expr-557e6b85cefa74.png" alt="原书行内公式" width="329" height="89" style="width:3.948em;height:auto;vertical-align:-0.293em">。该符号方程仅表明商 <img class="inline-scan" src="../../scans/p0278/i003.png" alt="原书行内记号" width="414" height="86" style="width:4.968em;height:auto;vertical-align:-0.264em"> 的极限为零，并可被有效地用于趋于零或趋于无穷大的函数，以及趋于无穷大或趋近于值 <img class="inline-scan" src="../../scans/p0278/i005.png" alt="原书行内记号" width="83" height="72" style="width:0.996em;height:auto;vertical-align:-0.132em"> 的自变量 <img class="inline-scan" src="../../scans/p0278/i004.png" alt="原书行内记号" width="41" height="39" style="width:0.492em;height:auto;vertical-align:0.024em">。我们可以用这种记法重写前一节中的许多结果；例如，

[![原书图文，第 253 页](../../scans/p0278/b005.png)](../../scans/p0278/b005.png)

第一式取 α &lt; β，第二式取 α &gt; 0，第四式中 x 从正的一侧趋于零。这个由 E. 朗道引入的记号，便于表示近似公式中误差的数量级。例如，

[![原书图文，第 253 页](../../scans/p0278/b006.png)](../../scans/p0278/b006.png)

例如，<img class="inline-scan" src="../notation/p0278/m011.png" alt="原书行内记号" width="248" height="45" style="width:2.976em;height:auto;vertical-align:-0.328em"> 表示 x 趋于 00 的关系

[![原书图文，第 253 页](../../scans/p0278/b007.png)](../../scans/p0278/b007.png)

<img class="inline-scan" src="../../scans/p0278/i007.png" alt="原书行内记号" width="20" height="30" style="width:0.273em;height:auto;vertical-align:0.314em"> 字母 <img class="inline-scan" src="../../scans/p0278/i008.png" alt="原书行内记号" width="34" height="36" style="width:0.464em;height:auto;vertical-align:0.014em"> 被选用来暗示单词“序”。注意，关系

[![原书图文，第 253 页](../../scans/p0278/b008.png)](../../scans/p0278/b008.png)

<img class="inline-scan" src="../notation/p0278/m012.png" alt="原书行内记号" width="270" height="75" style="width:3.682em;height:auto;vertical-align:-0.277em"> 对于高阶消失，意味着 <img class="inline-scan" src="../notation/p0278/m013.png" alt="原书行内记号" width="441" height="75" style="width:6.014em;height:auto;vertical-align:-0.277em">。

<a id="page-279"></a>

## 第 254 页

[原始扫描页](../../scans/p0279.png)

同样地，对于在点 <img class="inline-scan" src="../../scans/p0279/i002.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.023em"> 处可导的函数 f，其增量与微分之间的关系可写成如下形式：

[![原书图文，第 254 页](../../scans/p0279/b001.png)](../../scans/p0279/b001.png)

对于 <img class="inline-scan" src="../notation/p0279/m001.png" alt="原书行内记号" width="226" height="67" style="width:2.633em;height:auto;vertical-align:-0.040em">，同样有用的符号记号是 <img class="inline-scan" src="../notation/p0279/m002.png" alt="原书行内记号" width="330" height="89" style="width:3.845em;height:auto;vertical-align:-0.296em">，用以表明 <img class="inline-scan" src="../../scans/p0279/i003.png" alt="原书行内记号" width="150" height="80" style="width:1.748em;height:auto;vertical-align:-0.186em"> 至多为 <img class="inline-scan" src="../../scans/p0279/i004.png" alt="原书行内记号" width="246" height="85" style="width:2.866em;height:auto;vertical-align:-0.268em"> 的量级，即商 <img class="inline-scan" src="../../scans/p0279/i005.png" alt="原书行内记号" width="316" height="86" style="width:3.682em;height:auto;vertical-align:-0.233em"> 在 <img class="inline-scan" src="../notation/p0279/m004.png" alt="原书行内记号" width="345" height="87" style="width:4.019em;height:auto;vertical-align:-0.273em"> 中 <img class="inline-scan" src="../notation/p0279/m003.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.019em"> 的取值范围内有界。符号的使用

[![原书图文，第 254 页](../../scans/p0279/b002.png)](../../scans/p0279/b002.png)

<img class="inline-scan" src="../notation/p0279/expr-1967f27c938638.png" alt="原书行内公式" width="58" height="63" style="width:0.676em;height:auto;vertical-align:-0.016em"> 同样非常灵活。因此，短语 <img class="inline-scan" src="../notation/p0279/expr-69b5fcedfa905b.png" alt="原书行内公式" width="359" height="89" style="width:4.183em;height:auto;vertical-align:-0.284em"> 针对 <img class="inline-scan" src="../notation/p0279/expr-ee23861430f976.png" alt="原书行内公式" width="290" height="61" style="width:3.379em;height:auto;vertical-align:-0.016em"> 意味着：<img class="inline-scan" src="../../scans/p0279/i007.png" alt="原书行内记号" width="417" height="88" style="width:4.858em;height:auto;vertical-align:-0.268em"> 对所有足够大的 <img class="inline-scan" src="../notation/p0279/m005.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.016em"> 有界，正如在 <img class="inline-scan" src="../notation/p0279/m006.png" alt="原书行内记号" width="269" height="46" style="width:3.134em;height:auto;vertical-align:0.054em"> 中所述。同样地，<a class="formula-context" data-focus="0.15388,0.23336,0.29495,0.36490" href="../../scans/p0279/b003.png" aria-label="在原书图中定位此式">见原式</a> 针对 <img class="inline-scan" src="../notation/p0279/expr-e28adc6ba71e1c.png" alt="原书行内公式" width="254" height="73" style="width:2.959em;height:auto;vertical-align:-0.109em"> 意味着：<a class="formula-context" data-focus="0.63205,0.23336,0.67266,0.36490" href="../../scans/p0279/b003.png" aria-label="在原书图中定位此式">见原式</a> 在点 <img class="inline-scan" src="../notation/p0279/m007.png" alt="原书行内记号" width="210" height="73" style="width:2.447em;height:auto;vertical-align:-0.133em"> 的足够小的邻域内有界，正如在 <img class="inline-scan" src="../notation/p0279/m008.png" alt="原书行内记号" width="228" height="64" style="width:2.656em;height:auto;vertical-align:-0.063em"> 中所述。

[![原书图文，第 254 页](../../scans/p0279/b003.png)](../../scans/p0279/b003.png)

更一般地，我们可以利用方程 f <img class="inline-scan" src="../notation/p0279/m009.png" alt="原书行内记号" width="256" height="92" style="width:2.983em;height:auto;vertical-align:-0.331em"> 来表明在 <i>x</i> 轴的任意区间内存在 <img class="inline-scan" src="../notation/p0279/m010.png" alt="原书行内记号" width="185" height="88" style="width:2.155em;height:auto;vertical-align:-0.273em">，而无需要求 <img class="inline-scan" src="../notation/p0279/m012.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.005em"> 趋于极限。因此

[![原书图文，第 254 页](../../scans/p0279/b004.png)](../../scans/p0279/b004.png)

对于 <a class="formula-context" data-focus="0.58732,0.01662,0.75763,0.31604" href="../../scans/p0279/b004.png" aria-label="在原书图中定位此式">见原式</a>，对于 <img class="inline-scan" src="../notation/p0279/expr-1403e14cf2061b.png" alt="原书行内公式" width="297" height="156" style="width:3.460em;height:auto;vertical-align:-0.749em">，一些涉及符号 <img class="inline-scan" src="../notation/p0279/m013.png" alt="原书行内记号" width="41" height="43" style="width:0.478em;height:auto;vertical-align:-0.040em"> 的早期例子现在可以加以完善，以便借助以下方法给出对误差的更精确估计：

[![原书图文，第 254 页](../../scans/p0279/b005.png)](../../scans/p0279/b005.png)

符号 <img class="inline-scan" src="../notation/p0279/m014.png" alt="原书行内记号" width="78" height="62" style="width:0.909em;height:auto;vertical-align:-0.040em"> 因此，对于函数 f，当 <img class="inline-scan" src="../notation/p0279/m015.png" alt="原书行内记号" width="309" height="84" style="width:3.600em;height:auto;vertical-align:-0.214em"> 时，它在 <img class="inline-scan" src="../notation/p0279/m016.png" alt="原书行内记号" width="229" height="65" style="width:2.668em;height:auto;vertical-align:-0.050em"> 上是有定义且连续的。

[![原书图文，第 254 页](../../scans/p0279/b006.png)](../../scans/p0279/b006.png)

其他例子是

[![原书图文，第 254 页](../../scans/p0279/b007.png)](../../scans/p0279/b007.png)

对所有 <img class="inline-scan" src="../notation/p0279/m017.png" alt="原书行内记号" width="61" height="44" style="width:0.711em;height:auto;vertical-align:-0.040em">，相同的记号可用于数列 a_n，令下标 <img class="inline-scan" src="../../scans/p0279/i017.png" alt="原书行内记号" width="40" height="42" style="width:0.466em;height:auto;vertical-align:0.023em"> 趋于无穷。随后我们将遇到一些有趣的此类“渐近”公式，其误差项为高阶。

[![原书图文，第 254 页](../../scans/p0279/b008.png)](../../scans/p0279/b008.png)

（参见504关于 <img class="inline-scan" src="../notation/p0279/m019.png" alt="原书行内记号" width="71" height="63" style="width:0.827em;height:auto;vertical-align:-0.028em"> 的斯特林公式）。一个著名的渐近定律²

¹ 请注意，f <img class="inline-scan" src="../notation/p0279/expr-9cb09a07dd294d.png" alt="原书行内公式" width="221" height="76" style="width:3.014em;height:auto;vertical-align:-0.306em"> 并不意味着 <img class="inline-scan" src="../notation/p0279/expr-3dbb6608c155ef.png" alt="原书行内公式" width="99" height="75" style="width:1.350em;height:auto;vertical-align:-0.306em"> 的极限为 1，甚至不能保证这个商有任何极限。²本书中无法给出证明。参见 A. <img class="inline-scan" src="../notation/p0279/m023.png" alt="原书行内记号" width="65" height="53" style="width:0.886em;height:auto;vertical-align:-0.032em"> 英格汉姆，《<img class="inline-scan" src="../notation/p0279/m024.png" alt="原书行内记号" width="73" height="77" style="width:0.995em;height:auto;vertical-align:-0.264em"> 素数分布》，剑桥大学出版社，<img class="inline-scan" src="../notation/p0279/m025.png" alt="原书行内记号" width="152" height="54" style="width:2.073em;height:auto;vertical-align:-0.032em">。

<a id="page-280"></a>

## 第 255 页

[原始扫描页](../../scans/p0280.png)

已在第 <img class="inline-scan" src="../../scans/p0280/i001.png" alt="原书行内记号" width="262" height="84" style="width:3.052em;height:auto;vertical-align:-0.280em"> 章提及，小于 <img class="inline-scan" src="../../scans/p0280/i003.png" alt="原书行内记号" width="40" height="40" style="width:0.466em;height:auto;vertical-align:0.012em"> 的素数个数 <img class="inline-scan" src="../notation/p0280/m001.png" alt="原书行内记号" width="145" height="81" style="width:1.689em;height:auto;vertical-align:-0.225em"> 近似由 <img class="inline-scan" src="../../scans/p0280/i004.png" alt="原书行内记号" width="312" height="87" style="width:3.635em;height:auto;vertical-align:-0.268em"> 给出。此处误差的数量级也已确定，我们得到了更精确的结果。

[![原书图文，第 255 页](../../scans/p0280/b001.png)](../../scans/p0280/b001.png)

### 附录 {#chapter-03-s9}

[![附录](../../scans/p0280/b002.png)](../../scans/p0280/b002.png)

[![原书图文，第 255 页](../../scans/p0280/b003.png)](../../scans/p0280/b003.png)

理解微积分严格发展的困难，源于一个基本困境：虽然诸如连续性、光滑性等基本概念和程序是由强有力的直觉需求所驱动的，但它们必须被精确化，以便具有任何逻辑意义；而由此产生的严格定义可能会涵盖超出直觉范畴的现象。因此，严格的连续性概念必然需要一种抽象程度，这在“连通曲线”的朴素观念中并未完全体现；而可微性概念比曲线光滑的模糊观念所暗示的更为严格、更为抽象。此类差异是不可避免的，并且可能会 <img class="inline-scan" src="../../scans/p0280/i005.png" alt="原书行内记号" width="107" height="55" style="width:1.247em;height:auto;vertical-align:-0.012em"> 初学者的耐心或那些对逻辑敏锐度并非首要关注者的理解。然而，我们希望通过表明，甚至令人意外的是，简单且直观可理解的情形也要求精确与细致，从而向读者阐明对精确性的需求。

[![原书图文，第 255 页](../../scans/p0280/b004.png)](../../scans/p0280/b004.png)

### A.1 若干特殊函数 {#chapter-03-s10}

[![A.1 若干特殊函数](../../scans/p0280/b005.png)](../../scans/p0280/b005.png)

通常，这类例子不必用单个解析函数来表述。

[![原书图文，第 255 页](../../scans/p0280/b006.png)](../../scans/p0280/b006.png)

表达式（参见图 <img class="inline-scan" src="../notation/p0280/m002.png" alt="原书行内记号" width="373" height="87" style="width:4.346em;height:auto;vertical-align:-0.308em"> 和 <img class="inline-scan" src="../notation/p0280/m003.png" alt="原书行内记号" width="413" height="88" style="width:4.812em;height:auto;vertical-align:-0.308em">）。然而，此处我们希望通过由基本函数构造的非常简单的表达式来表征各种典型的间断点以及“异常”或出乎意料的现象。我们从一个其中不存在间断点的例子开始。

[![原书图文，第 255 页](../../scans/p0280/b007.png)](../../scans/p0280/b007.png)

<img class="inline-scan" src="../notation/p0280/m004.png" alt="原书行内记号" width="64" height="44" style="width:0.796em;height:auto;vertical-align:-0.066em">函数 <img class="inline-scan" src="../notation/p0280/m005.png" alt="原书行内记号" width="348" height="95" style="width:4.327em;height:auto;vertical-align:-0.253em">该函数 <img class="inline-scan" src="../notation/p0280/m006.png" alt="原书行内记号" width="113" height="80" style="width:1.317em;height:auto;vertical-align:-0.214em"> 图 <img class="inline-scan" src="../notation/p0280/m007.png" alt="原书行内记号" width="169" height="80" style="width:1.969em;height:auto;vertical-align:-0.214em"> 最初仅对 <img class="inline-scan" src="../../scans/p0280/i007.png" alt="原书行内记号" width="39" height="39" style="width:0.454em;height:auto;vertical-align:0.000em"> 的非零值有定义，且显然当 <img class="inline-scan" src="../../scans/p0280/i008.png" alt="原书行内记号" width="226" height="61" style="width:2.633em;height:auto;vertical-align:0.000em"> 时其极限为零。

[![原书图文，第 255 页](../../scans/p0280/b008.png)](../../scans/p0280/b008.png)

由于变换 <img class="inline-scan" src="../notation/p0280/expr-2796293ba85a78.png" alt="原书行内公式" width="297" height="85" style="width:3.460em;height:auto;vertical-align:-0.237em">，我们的函数变为 <img class="inline-scan" src="../notation/p0280/expr-2a59df2cdf3cac.png" alt="原书行内公式" width="273" height="84" style="width:3.181em;height:auto;vertical-align:-0.190em">，且

<a id="page-281"></a>

## 第 256 页

[原始扫描页](../../scans/p0281.png)

<img class="inline-scan" src="../notation/p0281/m001.png" alt="原书行内记号" width="429" height="70" style="width:5.148em;height:auto;vertical-align:-0.017em"> 因此，很自然地，我们要将我们的函数扩展，使其为

[![原书图文，第 256 页](../../scans/p0281/b001.png)](../../scans/p0281/b001.png)

在点 <img class="inline-scan" src="../notation/p0281/expr-cf51f8b8b6e5a7.png" alt="原书行内公式" width="209" height="63" style="width:2.508em;height:auto;vertical-align:-0.029em"> 处连续，通过定义该点处函数的值；由链式法则，我们的函数在 <img class="inline-scan" src="../notation/p0281/expr-0459689683b5f0.png" alt="原书行内公式" width="210" height="71" style="width:2.520em;height:auto;vertical-align:-0.148em"> 处的导数为 <a class="formula-context" data-focus="0.91922,0.64773,0.97287,0.82824" href="../../scans/p0281/b001.png" aria-label="在原书图中定位此式">见原式</a> <a class="formula-context" data-focus="0.01123,0.82102,0.34189,1.00000" href="../../scans/p0281/b001.png" aria-label="在原书图中定位此式">见原式</a>。如果 <img class="inline-scan" src="../notation/p0281/expr-4f458591df9236.png" alt="原书行内公式" width="43" height="40" style="width:0.516em;height:auto;vertical-align:-0.028em"> 趋于零，那么该导数也趋于零，这一点可从 [第 250 页](chapter-03.md#page-275)。 中立即得出。在点 <img class="inline-scan" src="../../scans/p0281/i002.png" alt="原书行内记号" width="207" height="59" style="width:2.484em;height:auto;vertical-align:-0.012em"> 处。

[![原书图文，第 256 页](../../scans/p0281/b002.png)](../../scans/p0281/b002.png)

它本身，导数也可以连续地定义为零。

图 3.22。

对于高阶导数，当 <img class="inline-scan" src="../notation/p0281/expr-e504eac171d8d2.png" alt="原书行内公式" width="228" height="75" style="width:2.736em;height:auto;vertical-align:-0.184em"> 时，我们显然总是得到函数 <img class="inline-scan" src="../notation/p0281/expr-226d99b63e5079.png" alt="原书行内公式" width="185" height="81" style="width:2.220em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0281/expr-033090cd319414.png" alt="原书行内公式" width="121" height="84" style="width:1.452em;height:auto;vertical-align:-0.232em"> 中多项式的乘积，而过渡到极限 <img class="inline-scan" src="../../scans/p0281/i003.png" alt="原书行内记号" width="205" height="60" style="width:2.460em;height:auto;vertical-align:-0.024em"> 总是给出极限零。因此，所有高阶导数均在该点 <img class="inline-scan" src="../notation/p0281/m003.png" alt="原书行内记号" width="227" height="62" style="width:2.724em;height:auto;vertical-align:-0.017em"> 处为零，如同 <img class="inline-scan" src="../notation/p0281/m002.png" alt="原书行内记号" width="84" height="82" style="width:1.008em;height:auto;vertical-align:-0.209em"> 所示。因此，我们的函数处处连续，并可任意次可导，然而在该点 <img class="inline-scan" src="../notation/p0281/m004.png" alt="原书行内记号" width="208" height="61" style="width:2.496em;height:auto;vertical-align:-0.017em"> 处，它连同其所有导数均趋于零，却并不恒等于零。我们稍后将意识到（见第 5 章附录 1.1），这种行为是多么令人惊讶或“反常”的。

[![原书图文，第 256 页](../../scans/p0281/b004.png)](../../scans/p0281/b004.png)

<img class="inline-scan" src="../notation/p0281/m005.png" alt="原书行内记号" width="63" height="62" style="width:0.741em;height:auto;vertical-align:-0.064em">函数 <img class="inline-scan" src="../notation/p0281/m006.png" alt="原书行内记号" width="320" height="84" style="width:3.765em;height:auto;vertical-align:-0.240em">，显而易见，对于 <img class="inline-scan" src="../../scans/p0281/i011.png" alt="原书行内记号" width="40" height="38" style="width:0.480em;height:auto;vertical-align:0.036em"> 的正值，该函数表现得与前述函数相同；当 <img class="inline-scan" src="../../scans/p0281/i012.png" alt="原书行内记号" width="41" height="38" style="width:0.492em;height:auto;vertical-align:0.024em"> 从一侧趋于零时，函数趋于零，且其所有导数亦如此。如果我们定义函数在 <img class="inline-scan" src="../notation/p0281/m007.png" alt="原书行内记号" width="213" height="62" style="width:2.556em;height:auto;vertical-align:-0.029em"> 处的值为 <img class="inline-scan" src="../notation/p0281/m008.png" alt="原书行内记号" width="325" height="80" style="width:3.900em;height:auto;vertical-align:-0.221em">，那么点 <img class="inline-scan" src="../notation/p0281/m009.png" alt="原书行内记号" width="208" height="61" style="width:2.496em;height:auto;vertical-align:0.019em"> 处的一切右导数均值为零。当 <img class="inline-scan" src="../../scans/p0281/i015.png" alt="原书行内记号" width="40" height="38" style="width:0.480em;height:auto;vertical-align:0.024em"> 从负值趋于零时，情况则完全不同；此时函数及其所有导数均变为无穷大，且在点 <img class="inline-scan" src="../../scans/p0281/i016.png" alt="原书行内记号" width="206" height="60" style="width:2.472em;height:auto;vertical-align:0.000em"> 处的左导数不存在。在

<a id="page-282"></a>

## 第 257 页

[原始扫描页](../../scans/p0282.png)

因此，点 <img class="inline-scan" src="../../scans/p0282/i001.png" alt="原书行内记号" width="227" height="73" style="width:2.645em;height:auto;vertical-align:-0.163em"> 处的函数具有某种非凡的……

[![原书图文，第 257 页](../../scans/p0282/b001.png)](../../scans/p0282/b001.png)

不连续，这与在 <img class="inline-scan" src="../notation/p0282/m001.png" alt="原书行内记号" width="482" height="89" style="width:5.616em;height:auto;vertical-align:-0.296em"> 图 <img class="inline-scan" src="../notation/p0282/m002.png" alt="原书行内记号" width="187" height="81" style="width:2.179em;height:auto;vertical-align:-0.214em"> 图 3.23 中考虑的有理函数的无穷不连续截然不同。

<img class="inline-scan" src="../notation/p0282/expr-3eab2a311730da.png" alt="原书行内公式" width="57" height="43" style="width:0.671em;height:auto;vertical-align:-0.016em"> 双曲正切函数 <a class="formula-context" data-focus="0.26771,0.92720,0.41711,0.97856" href="../../scans/p0282/b001.png" aria-label="在原书图中定位此式">见原式</a> 正如在 [第 65 页](chapter-01.md#page-90)， 中所见，具有“跳跃”间断点的函数可以通过简单函数取极限而得到。定义在 [第 151 页](chapter-02.md#page-176) 上的指数函数连同函数的复合原理，为我们提供了另一种方法：从基本函数构造具有此类间断点的函数，而无需再进行任何取极限的过程。这样的一个例子是函数

[![原书图文，第 257 页](../../scans/p0282/b002.png)](../../scans/p0282/b002.png)

并且它在点 <a class="formula-context" data-focus="0.40410,0.72189,0.49242,1.00000" href="../../scans/p0282/b002.png" aria-label="在原书图中定位此式">见原式</a> 处的行为函数最初在此点未定义。若通过 <img class="inline-scan" src="../../scans/p0282/i005.png" alt="原书行内记号" width="70" height="54" style="width:0.816em;height:auto;vertical-align:-0.163em"> 的正值趋向于点 <img class="inline-scan" src="../notation/p0282/m003.png" alt="原书行内记号" width="209" height="62" style="width:2.435em;height:auto;vertical-align:-0.015em">，则显然得到极限 <img class="inline-scan" src="../../scans/p0282/i006.png" alt="原书行内记号" width="60" height="72" style="width:0.699em;height:auto;vertical-align:-0.163em">；另一方面，若通过 <img class="inline-scan" src="../../scans/p0282/i007.png" alt="原书行内记号" width="207" height="60" style="width:2.412em;height:auto;vertical-align:0.000em"> 的负值趋向于该点，则得到极限 <img class="inline-scan" src="../notation/p0282/m004.png" alt="原书行内记号" width="133" height="62" style="width:1.550em;height:auto;vertical-align:-0.016em">。因此，该点 <img class="inline-scan" src="../notation/p0282/m005.png" alt="原书行内记号" width="210" height="63" style="width:2.447em;height:auto;vertical-align:-0.016em"> 是一个跳跃间断点；当 <img class="inline-scan" src="../../scans/p0282/i012.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.035em"> 经过 <img class="inline-scan" src="../../scans/p0282/i013.png" alt="原书行内记号" width="40" height="61" style="width:0.466em;height:auto;vertical-align:0.000em"> 时，函数值跃变 <img class="inline-scan" src="../notation/p0282/m006.png" alt="原书行内记号" width="177" height="79" style="width:2.062em;height:auto;vertical-align:-0.180em">。图 <img class="inline-scan" src="../notation/p0282/m007.png" alt="原书行内记号" width="194" height="79" style="width:2.260em;height:auto;vertical-align:-0.203em"> 所示。另一方面，导数

[![原书图文，第 257 页](../../scans/p0282/b003.png)](../../scans/p0282/b003.png)

<a id="page-283"></a>

## 第 258 页

[原始扫描页](../../scans/p0283.png)

[![原书图文，第 258 页](../../scans/p0283/b001.png)](../../scans/p0283/b001.png)

图 3.24。

从两侧趋近于零的极限，如下所示 <img class="inline-scan" src="../notation/p0283/m001.png" alt="原书行内记号" width="198" height="65" style="width:2.307em;height:auto;vertical-align:-0.015em">

[![原书图文，第 258 页](../../scans/p0283/b002.png)](../../scans/p0283/b002.png)

<img class="inline-scan" src="../notation/p0283/m002.png" alt="原书行内记号" width="64" height="64" style="width:0.768em;height:auto;vertical-align:-0.040em"> 函数 <img class="inline-scan" src="../notation/p0283/m003.png" alt="原书行内记号" width="520" height="84" style="width:6.240em;height:auto;vertical-align:-0.232em"> <img class="inline-scan" src="../../scans/p0283/i005.png" alt="原书行内记号" width="79" height="61" style="width:0.920em;height:auto;vertical-align:-0.023em"> 函数情形

[![原书图文，第 258 页](../../scans/p0283/b003.png)](../../scans/p0283/b003.png)

前一个间断点由因子 <img class="inline-scan" src="../../scans/p0283/i006.png" alt="原书行内记号" width="60" height="44" style="width:0.699em;height:auto;vertical-align:-0.023em"> 消除。该函数在 <img class="inline-scan" src="../../scans/p0283/i007.png" alt="原书行内记号" width="206" height="60" style="width:2.400em;height:auto;vertical-align:0.000em"> 时从两侧均趋于零，因此我们可以再次恰当地定义 <img class="inline-scan" src="../../scans/p0283/i008.png" alt="原书行内记号" width="134" height="79" style="width:1.561em;height:auto;vertical-align:-0.210em"> 等于零。此时我们的函数在 <img class="inline-scan" src="../../scans/p0283/i009.png" alt="原书行内记号" width="227" height="73" style="width:2.645em;height:auto;vertical-align:-0.163em"> 处连续，但其一阶导数

[![原书图文，第 258 页](../../scans/p0283/b004.png)](../../scans/p0283/b004.png)

该函数具有与前例相同类型的间断点。该函数的图像是一条在点 <img class="inline-scan" src="../notation/p0283/m006.png" alt="原书行内记号" width="207" height="62" style="width:2.412em;height:auto;vertical-align:-0.028em"> 处具有角点 <img class="inline-scan" src="../notation/p0283/m004.png" alt="原书行内记号" width="111" height="81" style="width:1.293em;height:auto;vertical-align:-0.203em"> 的曲线 <img class="inline-scan" src="../notation/p0283/m005.png" alt="原书行内记号" width="199" height="79" style="width:2.318em;height:auto;vertical-align:-0.180em"> 图。该函数在该点没有实际的导数，但存在右导数，其值为 <img class="inline-scan" src="../notation/p0283/expr-fcb4f71963c7b8.png" alt="原书行内公式" width="105" height="71" style="width:1.223em;height:auto;vertical-align:-0.121em">，以及左导数，其值为

[![原书图文，第 258 页](../../scans/p0283/b005.png)](../../scans/p0283/b005.png)

另一个“跳跃”间断点的例子由函数 <img class="inline-scan" src="../notation/p0283/expr-d44e583bc04899.png" alt="原书行内公式" width="464" height="69" style="width:6.400em;height:auto;vertical-align:-0.211em"> 给出，当 <img class="inline-scan" src="../notation/p0283/expr-e6daffa63fed64.png" alt="原书行内公式" width="38" height="34" style="width:0.524em;height:auto;vertical-align:0.023em"> 时，其值为 <a class="formula-context" data-focus="0.34560,0.81079,0.36734,0.98981" href="../../scans/p0283/b005.png" aria-label="在原书图中定位此式">见原式</a>。

<a id="page-284"></a>

## 第 259 页

[原始扫描页](../../scans/p0284.png)

[![原书图文，第 259 页](../../scans/p0284/b001.png)](../../scans/p0284/b001.png)

图 3.25。

<img class="inline-scan" src="../notation/p0284/m001.png" alt="原书行内记号" width="59" height="43" style="width:0.694em;height:auto;vertical-align:-0.040em"> 函数 <img class="inline-scan" src="../notation/p0284/m002.png" alt="原书行内记号" width="811" height="85" style="width:9.541em;height:auto;vertical-align:-0.240em"> 我们早已看到，该函数并非由有限个单调段组成——可以说，它既非“分段”单调，也非“逐段”单调——但它却是连续的 <img class="inline-scan" src="../../scans/p0284/i001.png" alt="原书行内记号" width="206" height="89" style="width:2.448em;height:auto;vertical-align:-0.297em">，如图 <img class="inline-scan" src="../../scans/p0284/i002.png" alt="原书行内记号" width="182" height="78" style="width:2.162em;height:auto;vertical-align:-0.190em"> 所示。其一阶导数

[![原书图文，第 259 页](../../scans/p0284/b002.png)](../../scans/p0284/b002.png)

相反，在 <img class="inline-scan" src="../../scans/p0284/i003.png" alt="原书行内记号" width="237" height="73" style="width:2.816em;height:auto;vertical-align:-0.166em"> 处存在间断；当 <img class="inline-scan" src="../../scans/p0284/i004.png" alt="原书行内记号" width="41" height="39" style="width:0.487em;height:auto;vertical-align:0.024em"> 趋于零时，该导数在两条包络曲线之间持续振荡，其中一条

[![原书图文，第 259 页](../../scans/p0284/b003.png)](../../scans/p0284/b003.png)

为正且一个为负，它们各自分别趋于 <img class="inline-scan" src="../notation/p0284/expr-2073268ecb4e7c.png" alt="原书行内公式" width="152" height="64" style="width:1.806em;height:auto;vertical-align:-0.136em"> 和 <img class="inline-scan" src="../notation/p0284/expr-6c26b19f6f3a58.png" alt="原书行内公式" width="152" height="44" style="width:1.806em;height:auto;vertical-align:-0.052em">。在点 <img class="inline-scan" src="../notation/p0284/m003.png" alt="原书行内记号" width="208" height="62" style="width:2.471em;height:auto;vertical-align:-0.029em"> 处，差商为 <img class="inline-scan" src="../notation/p0284/m004.png" alt="原书行内记号" width="953" height="85" style="width:11.913em;height:auto;vertical-align:-0.243em">，因为该表达式在 <img class="inline-scan" src="../notation/p0284/m005.png" alt="原书行内记号" width="27" height="62" style="width:0.321em;height:auto;vertical-align:-0.005em"> 与 <img class="inline-scan" src="../notation/p0284/m006.png" alt="原书行内记号" width="105" height="62" style="width:1.248em;height:auto;vertical-align:-0.005em"> 之间无穷多次地来回摆动，当 <img class="inline-scan" src="../notation/p0284/m007.png" alt="原书行内记号" width="227" height="77" style="width:2.697em;height:auto;vertical-align:-0.171em"> 时，该函数既无右导数，亦无左导数。

[![原书图文，第 259 页](../../scans/p0284/b004.png)](../../scans/p0284/b004.png)

在 <img class="inline-scan" src="../notation/p0284/expr-a1a31091a24dd6.png" alt="原书行内公式" width="228" height="63" style="width:2.688em;height:auto;vertical-align:-0.017em"> 处的导数

### A.2 关于函数可微性的说明 {#chapter-03-s11}

一个既连续又具有导数的函数的导数

[![原书图文，第 259 页](../../scans/p0284/b005.png)](../../scans/p0284/b005.png)

在每一区间点上未必连续。

作为一个简单的例子，我们考虑由 <img class="inline-scan" src="../notation/p0284/m008.png" alt="原书行内记号" width="210" height="70" style="width:2.495em;height:auto;vertical-align:-0.135em"> 给出的函数

[![原书图文，第 259 页](../../scans/p0284/b006.png)](../../scans/p0284/b006.png)

且

<a id="page-285"></a>

## 第 260 页

[原始扫描页](../../scans/p0285.png)

该函数处处有定义且连续。对于所有 <img class="inline-scan" src="../../scans/p0285/i001.png" alt="原书行内记号" width="44" height="40" style="width:0.513em;height:auto;vertical-align:0.058em"> 不等于零的值，导数由表达式给出

[![原书图文，第 260 页](../../scans/p0285/b001.png)](../../scans/p0285/b001.png)

当 <img class="inline-scan" src="../notation/p0285/m001.png" alt="原书行内记号" width="45" height="41" style="width:0.524em;height:auto;vertical-align:0.008em"> 趋于零时，<img class="inline-scan" src="../../scans/p0285/i003.png" alt="原书行内记号" width="172" height="81" style="width:2.004em;height:auto;vertical-align:-0.210em"> 没有极限。如果另一方面，我们

[![原书图文，第 260 页](../../scans/p0285/b002.png)](../../scans/p0285/b002.png)

构造差商 <img class="inline-scan" src="../notation/p0285/m002.png" alt="原书行内记号" width="1501" height="91" style="width:17.487em;height:auto;vertical-align:-0.283em"> 图 3.26。

我们立刻看到，当 <img class="inline-scan" src="../../scans/p0285/i004.png" alt="原书行内记号" width="39" height="65" style="width:0.454em;height:auto;vertical-align:-0.023em"> 趋于零时，它也趋于零。因此，导数在 <img class="inline-scan" src="../notation/p0285/m003.png" alt="原书行内记号" width="209" height="62" style="width:2.435em;height:auto;vertical-align:-0.016em"> 处存在，其值为 <img class="inline-scan" src="../notation/p0285/m004.png" alt="原书行内记号" width="61" height="63" style="width:0.711em;height:auto;vertical-align:-0.028em">。为了直观地理解这一反常行为的原因，我们将函数以图形表示 <img class="inline-scan" src="../notation/p0285/m005.png" alt="原书行内记号" width="110" height="81" style="width:1.282em;height:auto;vertical-align:-0.215em"> 图 <img class="inline-scan" src="../notation/p0285/m006.png" alt="原书行内记号" width="191" height="80" style="width:2.225em;height:auto;vertical-align:-0.215em">。它在曲线 <img class="inline-scan" src="../notation/p0285/m007.png" alt="原书行内记号" width="236" height="79" style="width:2.750em;height:auto;vertical-align:-0.215em"> 和 <img class="inline-scan" src="../notation/p0285/m008.png" alt="原书行内记号" width="339" height="78" style="width:3.950em;height:auto;vertical-align:-0.203em"> 之间振荡，并交替地与它们相切。因此，曲线上各波峰的高度与其到原点的距离之比越来越小。然而，这些波并不会变得平坦，因为它们的斜率由导数给出

[![原书图文，第 260 页](../../scans/p0285/b003.png)](../../scans/p0285/b003.png)

<a id="page-286"></a>

## 第 261 页

[原始扫描页](../../scans/p0286.png)

[![原书图文，第 261 页](../../scans/p0286/b001.png)](../../scans/p0286/b001.png)

在点 <img class="inline-scan" src="../notation/p0286/expr-0124abc106986b.png" alt="原书行内公式" width="368" height="83" style="width:4.287em;height:auto;vertical-align:-0.214em"> 处等于 <img class="inline-scan" src="../notation/p0286/expr-651ea02460eac7.png" alt="原书行内公式" width="106" height="62" style="width:1.235em;height:auto;vertical-align:-0.028em">，其中 <img class="inline-scan" src="../notation/p0286/expr-89d5edf43a63ee.png" alt="原书行内公式" width="430" height="84" style="width:5.010em;height:auto;vertical-align:-0.214em">；在点 <img class="inline-scan" src="../notation/p0286/expr-503b2246ba6169.png" alt="原书行内公式" width="588" height="85" style="width:6.851em;height:auto;vertical-align:-0.214em"> 处等于 <img class="inline-scan" src="../notation/p0286/expr-01a36c4c5cddbb.png" alt="原书行内公式" width="105" height="72" style="width:1.223em;height:auto;vertical-align:-0.098em">，其中 <img class="inline-scan" src="../notation/p0286/expr-82af8b3a3ee162.png" alt="原书行内公式" width="510" height="84" style="width:5.942em;height:auto;vertical-align:-0.191em">。与此处所举例证的可能性（即导数处处存在却不连续）形成对照，我们陈述如下简单定理，该定理阐明了先前一系列例子和讨论。

[![原书图文，第 261 页](../../scans/p0286/b002.png)](../../scans/p0286/b002.png)

定理。若在点 x = a 的一个邻域中，函数 f(x) 连续，在 x ≠ a 时又有导数f′(x)，且满足 lim<sub>x→a</sub> f′(x) = b，那么导数 f′(x) 也存在于

[![原书图文，第 261 页](../../scans/p0286/b003.png)](../../scans/p0286/b003.png)

点 <img class="inline-scan" src="../notation/p0286/m007.png" alt="原书行内记号" width="41" height="40" style="width:0.546em;height:auto;vertical-align:-0.031em"> 同样，<img class="inline-scan" src="../notation/p0286/m008.png" alt="原书行内记号" width="449" height="82" style="width:5.980em;height:auto;vertical-align:-0.311em"> 证明。证明直接由中值定理得出。

[![原书图文，第 261 页](../../scans/p0286/b004.png)](../../scans/p0286/b004.png)

因为我们有 <img class="inline-scan" src="../notation/p0286/expr-9a92780b5a09ca.png" alt="原书行内公式" width="908" height="85" style="width:11.592em;height:auto;vertical-align:-0.324em">，其中 <img class="inline-scan" src="../notation/p0286/expr-95495d2d6fe522.png" alt="原书行内公式" width="34" height="62" style="width:0.434em;height:auto;vertical-align:-0.107em"> 是介于 <img class="inline-scan" src="../notation/p0286/expr-52a597aaf6521c.png" alt="原书行内公式" width="40" height="40" style="width:0.511em;height:auto;vertical-align:-0.056em"> 与 <img class="inline-scan" src="../notation/p0286/expr-50266fa383ca53.png" alt="原书行内公式" width="210" height="63" style="width:2.681em;height:auto;vertical-align:-0.107em"> 之间的一个值。如果 <img class="inline-scan" src="../notation/p0286/expr-a1322d226f33bf.png" alt="原书行内公式" width="40" height="59" style="width:0.511em;height:auto;vertical-align:-0.056em"> 依假设趋于零，那么 <img class="inline-scan" src="../notation/p0286/expr-2d6b8fab4f285c.png" alt="原书行内公式" width="158" height="84" style="width:2.017em;height:auto;vertical-align:-0.324em"> 趋于 <img class="inline-scan" src="../notation/p0286/expr-9c70361f6e8427.png" alt="原书行内公式" width="59" height="70" style="width:0.753em;height:auto;vertical-align:-0.184em">，我们的陈述便随之成立。

一个类似的定理也可得证：若函数 <img class="inline-scan" src="../../scans/p0286/i005.png" alt="原书行内记号" width="142" height="80" style="width:1.813em;height:auto;vertical-align:-0.294em"> 在 <img class="inline-scan" src="../../scans/p0286/i006.png" alt="原书行内记号" width="345" height="65" style="width:4.404em;height:auto;vertical-align:-0.140em"> 上连续，且在 <img class="inline-scan" src="../../scans/p0286/i007.png" alt="原书行内记号" width="346" height="60" style="width:4.417em;height:auto;vertical-align:-0.051em"> 内当 <img class="inline-scan" src="../../scans/p0286/i008.png" alt="原书行内记号" width="39" height="35" style="width:0.498em;height:auto;vertical-align:0.013em"> 趋于 <img class="inline-scan" src="../../scans/p0286/i009.png" alt="原书行内记号" width="56" height="49" style="width:0.715em;height:auto;vertical-align:-0.140em"> 时导数趋于无穷大，则右差商 <img class="inline-scan" src="../notation/p0286/m009.png" alt="原书行内记号" width="640" height="84" style="width:8.170em;height:auto;vertical-align:-0.337em"> 亦当 <img class="inline-scan" src="../notation/p0286/m010.png" alt="原书行内记号" width="40" height="58" style="width:0.511em;height:auto;vertical-align:0.008em"> 趋于零时趋于无穷大，因此在 <img class="inline-scan" src="../../scans/p0286/i014.png" alt="原书行内记号" width="211" height="38" style="width:2.694em;height:auto;vertical-align:0.000em"> 处不存在有限的右导数。该命题的几何意义是：在具有（有限）坐标 <img class="inline-scan" src="../notation/p0286/m011.png" alt="原书行内记号" width="246" height="81" style="width:3.140em;height:auto;vertical-align:-0.323em"> 的点处，曲线具有垂直切线。

### B 部分 积分技巧 {#chapter-03-s12}

[![B 部分 积分技巧](../../scans/p0286/b005.png)](../../scans/p0286/b005.png)

显函数一类函数可由基本 <img class="inline-scan" src="../notation/p0286/m012.png" alt="原书行内记号" width="354" height="67" style="width:4.124em;height:auto;vertical-align:-0.040em"> 经反复有理运算构造而成，即加法、乘法、除法，此外还包括求反函数和复合函数的运算。由此得到的函数

[![原书图文，第 261 页](../../scans/p0286/b006.png)](../../scans/p0286/b006.png)

由“显式”函数类或“闭 <img class="inline-scan" src="../notation/p0286/m013.png" alt="原书行内记号" width="494" height="89" style="width:5.755em;height:auto;vertical-align:-0.296em">"类描述。本章第一部分的结果指出一个相当一般的结论：每一个显式函数均可求导，且其导函数仍为显式函数。

因此，我们已经相当全面地掌握了微分运算，即“算法”。然而，逆过程，即

[![原书图文，第 261 页](../../scans/p0286/b007.png)](../../scans/p0286/b007.png)

<img class="inline-scan" src="../../scans/p0286/i020.png" alt="原书行内记号" width="20" height="30" style="width:0.276em;height:auto;vertical-align:0.290em"> 应强调，“初等”函数与“显式”函数及其他函数之间的区别本身具有一定的任意性。对我们而言，“初等”函数一词仅指有理函数、三角函数和指数函数，以及它们的反函数。

<img class="inline-scan" src="../../scans/p0286/i021.png" alt="原书行内记号" width="21" height="31" style="width:0.290em;height:auto;vertical-align:0.290em"> 这个名字表明，我们将遇到许多其他函数，它们不能以这种方式表示，但可以通过极限过程（如无穷级数）构造出来。

<a id="page-287"></a>

## 第 262 页

[原始扫描页](../../scans/p0287.png)

积分，一般而言更为重要，并构成主要挑战。在某种程度上，这一挑战通过微积分基本定理得到解决：对每一个求导公式 <img class="inline-scan" src="../../scans/p0287/i001.png" alt="原书行内记号" width="439" height="84" style="width:5.216em;height:auto;vertical-align:-0.226em">，都存在一个对应的原函数公式 <img class="inline-scan" src="../notation/p0287/m001.png" alt="原书行内记号" width="405" height="84" style="width:4.812em;height:auto;vertical-align:-0.254em"> 或积分公式：

[![原书图文，第 262 页](../../scans/p0287/b002.png)](../../scans/p0287/b002.png)

（更精确地说，我们有 <a class="formula-context" data-focus="0.40912,0.67260,0.68790,0.89312" href="../../scans/p0287/b002.png" aria-label="在原书图中定位此式">见原式</a> 常数）。因此，随着微分公式的进一步推导，更多的显式函数可以以显式函数的形式进行积分。一个积分表列于 [第 264 页](chapter-03.md#page-289)，原则上，虽然不切实际且令人困惑，但扩展这样的表格并非难事。

在微积分发展的早期阶段，许多数学家试图为每一个显式给出的函数，以显式或封闭形式求出其积分或原函数。

在原则上认识到这一问题无法求解之前，需要花费一些时间；相反地，对于一些相当初等的被积函数，其积分根本无法用初等函数表示（参见 [第 298 页](chapter-03.md#page-323)）。因此，研究由初等函数经积分过程生成的新类型函数，便成为推动分析学发展的重要动力。尽管如此，人们渴望对给定的显式函数进行积分——在可行的情况下，以显式方式给出结果，避免陷入繁琐的查表或数值计算——从而催生了一些简单的技巧，这些技巧为变换给定积分提供了一定的灵活性；事实上，这些技巧使我们能够将积分化归为积分表中的某个初等积分。

第 <img class="inline-scan" src="../notation/p0287/m002.png" alt="原书行内记号" width="100" height="63" style="width:1.188em;height:auto;vertical-align:-0.063em"> 节将致力于发展这些有用的工具。在此方面，初学者应警惕仅仅记忆通过运用这些技术工具所得出的众多公式。学生应将精力转向获得对积分方法的清晰理解，并学习如何应用它们。此外，他应记住，即使通过这些工具进行积分是不可能的，积分依然存在（至少对于所有连续函数而言），并且实际上可以通过数值方法计算到任意所需的精度程度，这些方法将在后面进一步展开（第 6.1 节）。

在本章的 <img class="inline-scan" src="../../scans/p0287/i028.png" alt="原书行内记号" width="57" height="61" style="width:0.677em;height:auto;vertical-align:-0.059em"> 部分，我们将努力扩展对积分和积分的概念，而不论解积分技巧的问题。

<a id="page-288"></a>

## 第 263 页

[原始扫描页](../../scans/p0288.png)

### 3.8 基本积分表 {#chapter-03-s13}

[![基本积分表，左栏为被积函数，右栏为相应的原函数](../scans/zh-edited/288-integrals.png)](../scans/zh-edited/288-integrals.png)

<a id="page-289"></a>

## 第 264 页

[原始扫描页](../../scans/p0289.png)

3.8 基本积分表前面所证明的每一个求导公式，都对应着一个等价的积分公式。由于这些基本积分在积分术中反复作为素材被使用，我们将它们汇集于表中。右栏包含若干基本函数，左栏则列出相应的导数。若从左向右阅读该表，则在右栏中获得左栏函数的不定积分。

我们同时也提醒读者注意微积分基本定理，该定理在第 <img class="inline-scan" src="../../scans/p0289/i005.png" alt="原书行内记号" width="125" height="72" style="width:1.485em;height:auto;vertical-align:-0.154em"> 节中已予证明，特别是，任何定积分均可由不定积分 <img class="inline-scan" src="../notation/p0289/m001.png" alt="原书行内记号" width="146" height="80" style="width:1.735em;height:auto;vertical-align:-0.230em"> 通过公式  获得。

[![原书图文，第 264 页](../../scans/p0289/b002.png)](../../scans/p0289/b002.png)

在下列各节中，我们将设法以某种方式将给定函数的积分计算归结到我们在表中汇集的初等积分。除了仅凭经验才能学到的特殊技巧外，这种归结主要基于两种有用的方法：“代换”和“分部积分”。这两种方法中的每一种都能使我们以多种方式变换一个给定的积分 <img class="inline-scan" src="../../scans/p0289/i006.png" alt="原书行内记号" width="65" height="74" style="width:0.772em;height:auto;vertical-align:-0.154em">；这类变换的主要目的通常是将给定的积分，经过一步或一系列步骤，归结到上述的一个或多个 <img class="inline-scan" src="../notation/p0289/m002.png" alt="原书行内记号" width="385" height="87" style="width:4.574em;height:auto;vertical-align:-0.325em"> 积分公式。

### 3.9 换元积分法 {#chapter-03-s14}

复合函数的积分 这些方法中的第一种是引入 <img class="inline-scan" src="../../scans/p0289/i009.png" alt="原书行内记号" width="41" height="42" style="width:0.487em;height:auto;vertical-align:-0.036em"> 新变量（即换元法或变换法）。它的目的是将复合函数的积分——例如函数的

[![原书图文，第 264 页](../../scans/p0289/b003.png)](../../scans/p0289/b003.png)

<img class="inline-scan" src="../notation/p0289/expr-d45c1724f50d9d.png" alt="原书行内公式" width="205" height="44" style="width:2.485em;height:auto;vertical-align:-0.029em"> 或 <img class="inline-scan" src="../notation/p0289/expr-6055f6dc441915.png" alt="原书行内公式" width="400" height="73" style="width:4.848em;height:auto;vertical-align:-0.126em"> 中较简单的函数。

<img class="inline-scan" src="../../scans/p0289/i010.png" alt="原书行内记号" width="63" height="41" style="width:0.764em;height:auto;vertical-align:0.000em"> 代换公式。<img class="inline-scan" src="../../scans/p0289/i011.png" alt="原书行内记号" width="41" height="41" style="width:0.497em;height:auto;vertical-align:0.000em"> 复合函数的积分。复合函数的积分法则源于相应的微分链式法则。对于一个复合函数

[![原书图文，第 264 页](../../scans/p0289/b004.png)](../../scans/p0289/b004.png)

<img class="inline-scan" src="../../scans/p0289/i012.png" alt="原书行内记号" width="26" height="39" style="width:0.363em;height:auto;vertical-align:0.307em"> 本章我们不讨论这样一个稍有不同的问题：在事先未求出一般原函数的情况下，计算某些特殊的定积分。

<a id="page-290"></a>

## 第 265 页

[原始扫描页](../../scans/p0290.png)

<img class="inline-scan" src="../notation/p0290/m001.png" alt="原书行内记号" width="530" height="85" style="width:6.175em;height:auto;vertical-align:-0.248em"> 我们有（参见 [第 218 页](chapter-03.md#page-243)）

[![原书图文，第 265 页](../../scans/p0290/b001.png)](../../scans/p0290/b001.png)

使该公式成立，只需函数 <img class="inline-scan" src="../notation/p0290/m003.png" alt="原书行内记号" width="316" height="86" style="width:3.682em;height:auto;vertical-align:-0.272em"> 与 <img class="inline-scan" src="../notation/p0290/m004.png" alt="原书行内记号" width="148" height="81" style="width:1.724em;height:auto;vertical-align:-0.213em"> 在其变量 <img class="inline-scan" src="../../scans/p0290/i008.png" alt="原书行内记号" width="160" height="54" style="width:1.864em;height:auto;vertical-align:-0.186em"> 上分别连续可微，且 <img class="inline-scan" src="../../scans/p0290/i009.png" alt="原书行内记号" width="145" height="78" style="width:1.689em;height:auto;vertical-align:-0.198em"> 在函数 <img class="inline-scan" src="../notation/p0290/m005.png" alt="原书行内记号" width="314" height="86" style="width:3.658em;height:auto;vertical-align:-0.226em"> 所取的值 <img class="inline-scan" src="../../scans/p0290/i010.png" alt="原书行内记号" width="41" height="38" style="width:0.478em;height:auto;vertical-align:0.023em"> 处有定义（即，函数 <img class="inline-scan" src="../../scans/p0290/i012.png" alt="原书行内记号" width="47" height="84" style="width:0.548em;height:auto;vertical-align:-0.221em"> 的值域必须属于 <img class="inline-scan" src="../notation/p0290/expr-759b38c6555f26.png" alt="原书行内公式" width="103" height="80" style="width:1.200em;height:auto;vertical-align:-0.214em"> 的定义域）。在 <img class="inline-scan" src="../notation/p0290/expr-177271e5b007dc.png" alt="原书行内公式" width="212" height="43" style="width:2.470em;height:auto;vertical-align:-0.040em"> 与 <img class="inline-scan" src="../notation/p0290/m006.png" alt="原书行内记号" width="234" height="86" style="width:2.775em;height:auto;vertical-align:-0.218em"> 之间对该公式进行积分，可得

[![原书图文，第 265 页](../../scans/p0290/b002.png)](../../scans/p0290/b002.png)

如果此处

[![原书图文，第 265 页](../../scans/p0290/b003.png)](../../scans/p0290/b003.png)

有

[![原书图文，第 265 页](../../scans/p0290/b004.png)](../../scans/p0290/b004.png)

设定 <img class="inline-scan" src="../notation/p0290/m007.png" alt="原书行内记号" width="432" height="84" style="width:5.184em;height:auto;vertical-align:-0.244em">，我们得到基本换元公式。

[![原书图文，第 265 页](../../scans/p0290/b005.png)](../../scans/p0290/b005.png)

或者，用莱布尼茨记法并带有微分，可写为：

[![原书图文，第 265 页](../../scans/p0290/b006.png)](../../scans/p0290/b006.png)

这里 <img class="inline-scan" src="../notation/p0290/m008.png" alt="原书行内记号" width="314" height="87" style="width:3.658em;height:auto;vertical-align:-0.249em"> 可以是任何在区间 <img class="inline-scan" src="../../scans/p0290/i018.png" alt="原书行内记号" width="48" height="61" style="width:0.559em;height:auto;vertical-align:-0.047em">（端点为 <img class="inline-scan" src="../notation/p0290/m009.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0290/m010.png" alt="原书行内记号" width="75" height="84" style="width:0.874em;height:auto;vertical-align:-0.249em">）上定义且具有连续导数的函数，它将这两个端点分别映为 <img class="inline-scan" src="../notation/p0290/m011.png" alt="原书行内记号" width="208" height="43" style="width:2.423em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0290/m012.png" alt="原书行内记号" width="208" height="64" style="width:2.423em;height:auto;vertical-align:-0.040em">；函数 <img class="inline-scan" src="../notation/p0290/m013.png" alt="原书行内记号" width="153" height="81" style="width:1.783em;height:auto;vertical-align:-0.226em"> 被假定为在一个包含所有点 <img class="inline-scan" src="../../scans/p0290/i027.png" alt="原书行内记号" width="45" height="60" style="width:0.524em;height:auto;vertical-align:-0.012em"> 在映射 <img class="inline-scan" src="../notation/p0290/m015.png" alt="原书行内记号" width="68" height="87" style="width:0.792em;height:auto;vertical-align:-0.260em"> 下像的区间 <img class="inline-scan" src="../notation/p0290/m014.png" alt="原书行内记号" width="42" height="60" style="width:0.489em;height:auto;vertical-align:-0.016em"> 上连续。对于 <img class="inline-scan" src="../notation/p0290/m016.png" alt="原书行内记号" width="147" height="90" style="width:1.713em;height:auto;vertical-align:-0.330em">，我们可以取任意原函数。

[![原书图文，第 265 页](../../scans/p0290/b007.png)](../../scans/p0290/b007.png)

函数<img class="inline-scan" src="../notation/p0290/m017.png" alt="原书行内记号" width="171" height="81" style="width:1.979em;height:auto;vertical-align:-0.225em">正如应当注意到的，代入法则<img class="inline-scan" src="../../scans/p0290/i029.png" alt="原书行内记号" width="133" height="81" style="width:1.550em;height:auto;vertical-align:-0.198em">并不要求该映射<img class="inline-scan" src="../../scans/p0290/i030.png" alt="原书行内记号" width="310" height="84" style="width:3.612em;height:auto;vertical-align:-0.198em">将点映射到点之间<img class="inline-scan" src="../notation/p0290/m018.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.008em">且<img class="inline-scan" src="../notation/p0290/m019.png" alt="原书行内记号" width="45" height="83" style="width:0.524em;height:auto;vertical-align:-0.214em">仅在两点之间<img class="inline-scan" src="../notation/p0290/m020.png" alt="原书行内记号" width="265" height="76" style="width:3.087em;height:auto;vertical-align:-0.156em">或者不同的值<img class="inline-scan" src="../../scans/p0290/i033.png" alt="原书行内记号" width="39" height="49" style="width:0.454em;height:auto;vertical-align:-0.082em">被映到不同的<img class="inline-scan" src="../../scans/p0290/i034.png" alt="原书行内记号" width="71" height="56" style="width:0.827em;height:auto;vertical-align:-0.140em">重要的是，<img class="inline-scan" src="../notation/p0290/m021.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.005em">且<img class="inline-scan" src="../notation/p0290/m022.png" alt="原书行内记号" width="46" height="83" style="width:0.536em;height:auto;vertical-align:-0.203em">被映射到<img class="inline-scan" src="../../scans/p0290/i036.png" alt="原书行内记号" width="40" height="42" style="width:0.466em;height:auto;vertical-align:0.012em">并且带<img class="inline-scan" src="../../scans/p0290/i037.png" alt="原书行内记号" width="304" height="79" style="width:3.542em;height:auto;vertical-align:-0.186em">定义于以下数值<img class="inline-scan" src="../notation/p0290/m023.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.015em">由……取<img class="inline-scan" src="../notation/p0290/m024.png" alt="原书行内记号" width="145" height="85" style="width:1.689em;height:auto;vertical-align:-0.248em">对于<img class="inline-scan" src="../notation/p0290/m025.png" alt="原书行内记号" width="41" height="44" style="width:0.478em;height:auto;vertical-align:-0.039em">在……之间<img class="inline-scan" src="../notation/p0290/m026.png" alt="原书行内记号" width="42" height="40" style="width:0.489em;height:auto;vertical-align:-0.027em">并且 <img class="inline-scan" src="../notation/p0290/m027.png" alt="原书行内记号" width="64" height="84" style="width:0.746em;height:auto;vertical-align:-0.248em"> 就不定积分而言，换元法则的形式为

[![原书图文，第 265 页](../../scans/p0290/b008.png)](../../scans/p0290/b008.png)

<a id="page-291"></a>

## 第 266 页

[原始扫描页](../../scans/p0291.png)

微分符号

[![原书图文，第 266 页](../../scans/p0291/b001.png)](../../scans/p0291/b001.png)

并且，如果我们形式地在分子中消去符号 <img class="inline-scan" src="../../scans/p0291/i001.png" alt="原书行内记号" width="83" height="63" style="width:1.016em;height:auto;vertical-align:-0.012em">，它们便变得相同。

[![原书图文，第 266 页](../../scans/p0291/b002.png)](../../scans/p0291/b002.png)

且分母。

举例。我们将公式 <img class="inline-scan" src="../notation/p0291/m001.png" alt="原书行内记号" width="134" height="83" style="width:1.608em;height:auto;vertical-align:-0.208em"> 应用于被积函数 <img class="inline-scan" src="../notation/p0291/m002.png" alt="原书行内记号" width="388" height="91" style="width:4.656em;height:auto;vertical-align:-0.280em">，并在所考虑的区间内假设 <img class="inline-scan" src="../notation/p0291/m004.png" alt="原书行内记号" width="313" height="86" style="width:3.833em;height:auto;vertical-align:-0.261em">，作代换 <img class="inline-scan" src="../notation/p0291/m003.png" alt="原书行内记号" width="336" height="86" style="width:4.114em;height:auto;vertical-align:-0.261em">；然后

[![原书图文，第 266 页](../../scans/p0291/b003.png)](../../scans/p0291/b003.png)

或者将变量 <img class="inline-scan" src="../../scans/p0291/i002.png" alt="原书行内记号" width="40" height="42" style="width:0.490em;height:auto;vertical-align:-0.024em"> 的名称再次改为 <img class="inline-scan" src="../../scans/p0291/i003.png" alt="原书行内记号" width="61" height="55" style="width:0.747em;height:auto;vertical-align:-0.159em">。

[![原书图文，第 266 页](../../scans/p0291/b004.png)](../../scans/p0291/b004.png)

如果在此重要公式中代入特定的函数，例如 <img class="inline-scan" src="../notation/p0291/m005.png" alt="原书行内记号" width="943" height="90" style="width:11.547em;height:auto;vertical-align:-0.311em"> 或 <img class="inline-scan" src="../notation/p0291/m006.png" alt="原书行内记号" width="466" height="87" style="width:5.706em;height:auto;vertical-align:-0.262em">，我们将得到！

[![原书图文，第 266 页](../../scans/p0291/b005.png)](../../scans/p0291/b005.png)

∫ tan <i>x</i> d<i>x</i> = −log |cos <i>x</i>|。

**更多例子。**

[![原书图文，第 266 页](../../scans/p0291/b006.png)](../../scans/p0291/b006.png)

<img class="inline-scan" src="../notation/p0291/expr-30bb3ebfc4b2ce.png" alt="原书行内公式" width="515" height="82" style="width:6.975em;height:auto;vertical-align:-0.331em"> 由此得 <img class="inline-scan" src="../notation/p0291/expr-2d35e0076655ff.png" alt="原书行内公式" width="405" height="84" style="width:5.485em;height:auto;vertical-align:-0.304em"> 我们最后考虑

[![原书图文，第 266 页](../../scans/p0291/b007.png)](../../scans/p0291/b007.png)

这里 <img class="inline-scan" src="../notation/p0291/expr-6633e24ad5bde6.png" alt="原书行内公式" width="569" height="73" style="width:7.672em;height:auto;vertical-align:-0.194em">，因此 <img class="inline-scan" src="../../scans/p0291/i004.png" alt="原书行内记号" width="21" height="29" style="width:0.286em;height:auto;vertical-align:0.232em">。这些公式及下列公式均可通过验证对结果求导即得被积函数来轻易证明。

<a id="page-292"></a>

## 第 267 页

[原始扫描页](../../scans/p0292.png)

同样的代换 <img class="inline-scan" src="../../scans/p0292/i001.png" alt="原书行内记号" width="306" height="57" style="width:3.747em;height:auto;vertical-align:-0.012em"> 对任何在区间 <img class="inline-scan" src="../notation/p0292/m001.png" alt="原书行内记号" width="400" height="65" style="width:4.898em;height:auto;vertical-align:-0.164em"> 上连续的 <img class="inline-scan" src="../../scans/p0292/i002.png" alt="原书行内记号" width="425" height="80" style="width:5.204em;height:auto;vertical-align:-0.294em"> 均给出

[![原书图文，第 267 页](../../scans/p0292/b001.png)](../../scans/p0292/b001.png)

在此取 <img class="inline-scan" src="../notation/p0292/m002.png" alt="原书行内记号" width="192" height="57" style="width:2.351em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0292/m003.png" alt="原书行内记号" width="232" height="71" style="width:2.841em;height:auto;vertical-align:-0.175em">，我们得到一个例子，说明如何将代入公式应用于映射函数 <img class="inline-scan" src="../notation/p0292/expr-04c3c72fc51544.png" alt="原书行内公式" width="713" height="72" style="width:8.731em;height:auto;vertical-align:-0.213em"> 在整个区间 <img class="inline-scan" src="../notation/p0292/m004.png" alt="原书行内记号" width="368" height="70" style="width:4.506em;height:auto;vertical-align:-0.201em"> 上非单调的情形。我们得到其他形式的法则。在许多应用中，待求的积分以如下形式给出：

[![原书图文，第 267 页](../../scans/p0292/b002.png)](../../scans/p0292/b002.png)

其中被积函数以复合函数 <img class="inline-scan" src="../../scans/p0292/i004.png" alt="原书行内记号" width="233" height="83" style="width:2.853em;height:auto;vertical-align:-0.269em"> 的形式出现，且不含额外的因子 <img class="inline-scan" src="../../scans/p0292/i005.png" alt="原书行内记号" width="183" height="83" style="width:2.241em;height:auto;vertical-align:-0.245em">。若能将被积函数 <img class="inline-scan" src="../../scans/p0292/i007.png" alt="原书行内记号" width="233" height="82" style="width:2.853em;height:auto;vertical-align:-0.257em"> 写成 <img class="inline-scan" src="../../scans/p0292/i008.png" alt="原书行内记号" width="615" height="87" style="width:7.531em;height:auto;vertical-align:-0.318em"> 的形式，则我们可以应用替换法则 <img class="inline-scan" src="../../scans/p0292/i006.png" alt="原书行内记号" width="133" height="79" style="width:1.629em;height:auto;vertical-align:-0.220em">。这可以在假设函数 <img class="inline-scan" src="../notation/p0292/m005.png" alt="原书行内记号" width="313" height="86" style="width:3.756em;height:auto;vertical-align:-0.256em"> 具有连续导数 <img class="inline-scan" src="../notation/p0292/m006.png" alt="原书行内记号" width="176" height="88" style="width:2.112em;height:auto;vertical-align:-0.268em"> 且该导数不恒为零的前提下总是实现的。因此，存在一个逆函数 <img class="inline-scan" src="../../scans/p0292/i012.png" alt="原书行内记号" width="310" height="82" style="width:3.796em;height:auto;vertical-align:-0.245em">，其连续

[![原书图文，第 267 页](../../scans/p0292/b003.png)](../../scans/p0292/b003.png)

导数 <img class="inline-scan" src="../notation/p0292/expr-d213d26c450b6d.png" alt="原书行内公式" width="866" height="87" style="width:10.604em;height:auto;vertical-align:-0.261em"> 取 <img class="inline-scan" src="../notation/p0292/expr-2d262163081590.png" alt="原书行内公式" width="153" height="87" style="width:1.873em;height:auto;vertical-align:-0.286em"> 为函数 <img class="inline-scan" src="../notation/p0292/m007.png" alt="原书行内记号" width="305" height="85" style="width:3.735em;height:auto;vertical-align:-0.262em">，我们确实有 <img class="inline-scan" src="../notation/p0292/m008.png" alt="原书行内记号" width="1319" height="90" style="width:16.151em;height:auto;vertical-align:-0.323em">，并从代入法则得到

[![原书图文，第 267 页](../../scans/p0292/b004.png)](../../scans/p0292/b004.png)

引入假设 <img class="inline-scan" src="../../scans/p0292/i013.png" alt="原书行内记号" width="332" height="84" style="width:4.065em;height:auto;vertical-align:-0.245em"> 是为了防止公式 <img class="inline-scan" src="../../scans/p0292/i015.png" alt="原书行内记号" width="133" height="78" style="width:1.629em;height:auto;vertical-align:-0.196em"> 中的表达式 <img class="inline-scan" src="../notation/p0292/m009.png" alt="原书行内记号" width="192" height="83" style="width:2.351em;height:auto;vertical-align:-0.238em"> 变为无穷大。

初学者必须切记，在积分中将 <img class="inline-scan" src="../notation/p0292/m010.png" alt="原书行内记号" width="42" height="43" style="width:0.514em;height:auto;vertical-align:-0.041em"> 代入 <img class="inline-scan" src="../notation/p0292/m011.png" alt="原书行内记号" width="144" height="83" style="width:1.763em;height:auto;vertical-align:-0.261em"> 时，不仅要将旧变量 <img class="inline-scan" src="../../scans/p0292/i017.png" alt="原书行内记号" width="42" height="38" style="width:0.514em;height:auto;vertical-align:0.024em"> 用新变量 <img class="inline-scan" src="../../scans/p0292/i018.png" alt="原书行内记号" width="59" height="53" style="width:0.722em;height:auto;vertical-align:-0.184em"> 表示，然后关于此新变量进行积分；相反，在积分之前，必须乘以原变量 <img class="inline-scan" src="../../scans/p0292/i019.png" alt="原书行内记号" width="41" height="39" style="width:0.502em;height:auto;vertical-align:0.012em"> 关于新变量 <img class="inline-scan" src="../../scans/p0292/i020.png" alt="原书行内记号" width="59" height="41" style="width:0.722em;height:auto;vertical-align:-0.012em"> 的导数。这当然暗示了莱布尼茨记号 <a class="formula-context" data-focus="0.44970,0.12531,0.65896,0.30285" href="../../scans/p0292/b005.png" aria-label="在原书图中定位此式">见原式</a> 在定积分中

[![原书图文，第 267 页](../../scans/p0292/b005.png)](../../scans/p0292/b005.png)

我们必须不要忘记将 <img class="inline-scan" src="../notation/p0292/m012.png" alt="原书行内记号" width="125" height="76" style="width:1.531em;height:auto;vertical-align:-0.188em"> 的 <img class="inline-scan" src="../notation/p0292/m013.png" alt="原书行内记号" width="42" height="41" style="width:0.514em;height:auto;vertical-align:-0.004em"> 的上下限改为 <img class="inline-scan" src="../notation/p0292/m014.png" alt="原书行内记号" width="315" height="83" style="width:3.857em;height:auto;vertical-align:-0.249em"> 和 <img class="inline-scan" src="../notation/p0292/m015.png" alt="原书行内记号" width="314" height="83" style="width:3.845em;height:auto;vertical-align:-0.249em"> 的 <img class="inline-scan" src="../notation/p0292/m016.png" alt="原书行内记号" width="61" height="44" style="width:0.747em;height:auto;vertical-align:-0.029em"> 的相应上下限。

<a id="page-293"></a>

## 第 268 页

[原始扫描页](../../scans/p0293.png)

举例。为了计算 <img class="inline-scan" src="../../scans/p0293/i001.png" alt="原书行内记号" width="347" height="91" style="width:4.206em;height:auto;vertical-align:-0.291em">，我们取 <img class="inline-scan" src="../notation/p0293/m001.png" alt="原书行内记号" width="481" height="72" style="width:5.830em;height:auto;vertical-align:-0.186em"> 和 <img class="inline-scan" src="../notation/p0293/m002.png" alt="原书行内记号" width="414" height="72" style="width:5.054em;height:auto;vertical-align:-0.164em">。我们有

[![原书图文，第 268 页](../../scans/p0293/b001.png)](../../scans/p0293/b001.png)

如果我们现在将 <img class="inline-scan" src="../notation/p0293/m003.png" alt="原书行内记号" width="230" height="58" style="width:2.788em;height:auto;vertical-align:-0.041em"> 引入积分作为新变量，那么它变换成的不是 <img class="inline-scan" src="../notation/p0293/m004.png" alt="原书行内记号" width="300" height="76" style="width:3.636em;height:auto;vertical-align:-0.210em">，而是这个；当然，这可以立即通过对方程右边求导来验证。

若对变量 <img class="inline-scan" src="../notation/p0293/m005.png" alt="原书行内记号" width="41" height="37" style="width:0.497em;height:auto;vertical-align:0.032em"> 在零到 <img class="inline-scan" src="../notation/p0293/m006.png" alt="原书行内记号" width="122" height="76" style="width:1.479em;height:auto;vertical-align:-0.210em"> 的范围内进行积分，则变量 <img class="inline-scan" src="../notation/p0293/m007.png" alt="原书行内记号" width="235" height="59" style="width:2.848em;height:auto;vertical-align:-0.029em"> 的相应积分限为零到 <img class="inline-scan" src="../notation/p0293/m008.png" alt="原书行内记号" width="104" height="75" style="width:1.261em;height:auto;vertical-align:-0.199em">，此时我们得到

[![原书图文，第 268 页](../../scans/p0293/b002.png)](../../scans/p0293/b002.png)

另一个简单例子是积分 ∫₁⁴ dx/√x。取 u = ψ(x) = √x，从而 x = ϕ(u) = u²。因为 ϕ′(u) = 2u，可以得到上式。再来看函数 sin(1/x) 在区间 ½ ≤ x ≤ 1 上的积分。取 u = 1/x，也就是 x = 1/u，dx = −du/u²，便有

[![原书图文，第 268 页](../../scans/p0293/b003.png)](../../scans/p0293/b003.png)

<img class="inline-scan" src="../notation/p0293/m009.png" alt="原书行内记号" width="244" height="62" style="width:2.958em;height:auto;vertical-align:-0.040em"> 另一种推导 <img class="inline-scan" src="../notation/p0293/m010.png" alt="原书行内记号" width="636" height="79" style="width:7.709em;height:auto;vertical-align:-0.222em"> 公式 我们的积分公式 <img class="inline-scan" src="../../scans/p0293/i006.png" alt="原书行内记号" width="134" height="79" style="width:1.624em;height:auto;vertical-align:-0.230em"> 通过稍微改变记号，也可以直接解释，其基础是将定积分理解为极限 <img class="inline-scan" src="../../scans/p0293/i007.png" alt="原书行内记号" width="131" height="62" style="width:1.588em;height:auto;vertical-align:-0.036em"> 求和，而不是从 <img class="inline-scan" src="../notation/p0293/m011.png" alt="原书行内记号" width="549" height="65" style="width:6.655em;height:auto;vertical-align:-0.053em"> 链式法则推导得出。为了计算积分

[![原书图文，第 268 页](../../scans/p0293/b004.png)](../../scans/p0293/b004.png)

（对于情形 <img class="inline-scan" src="../../scans/p0293/i008.png" alt="原书行内记号" width="254" height="78" style="width:3.079em;height:auto;vertical-align:-0.194em">，我们从区间 <img class="inline-scan" src="../notation/p0293/m012.png" alt="原书行内记号" width="396" height="77" style="width:4.800em;height:auto;vertical-align:-0.211em"> 的任意剖分开始，然后使剖分越来越细。）我们按如下方式选取这些分割。如果函数 <img class="inline-scan" src="../notation/p0293/m013.png" alt="原书行内记号" width="312" height="83" style="width:3.782em;height:auto;vertical-align:-0.272em"> 被假定为单调递增，那么在 <i>x</i> 轴上的区间 <img class="inline-scan" src="../../scans/p0293/i014.png" alt="原书行内记号" width="372" height="76" style="width:4.509em;height:auto;vertical-align:-0.170em"> 与一个

[![原书图文，第 268 页](../../scans/p0293/b005.png)](../../scans/p0293/b005.png)

<img class="inline-scan" src="../../scans/p0293/i016.png" alt="原书行内记号" width="20" height="31" style="width:0.279em;height:auto;vertical-align:0.251em"> 由此所得的结果仍局限于单调变换，因此不如链规则提供的公式 <img class="inline-scan" src="../../scans/p0293/i017.png" alt="原书行内记号" width="112" height="62" style="width:1.563em;height:auto;vertical-align:-0.167em"> 那样具有普遍性（见 [第 265 页](chapter-03.md#page-290)）。

<a id="page-294"></a>

## 第 269 页

[原始扫描页](../../scans/p0294.png)

[![原书图文，第 269 页](../../scans/p0294/b001.png)](../../scans/p0294/b001.png)

与 u = ψ(x) 的取值区间 α ≤ u ≤ β 一一对应，其中 α = ψ(a)，β = ψ(b)。把 x 区间 等分成 n 个长度为 Δx¹ 的小区间，于是 就得到 u 区间 的一个对应分割。一般说来，这些对应的小区间并不等长。把 x 区间 的分点记为

[![原书图文，第 269 页](../../scans/p0294/b002.png)](../../scans/p0294/b002.png)

并且对应 <img class="inline-scan" src="../notation/p0294/m011.png" alt="原书行内记号" width="218" height="65" style="width:2.540em;height:auto;vertical-align:-0.027em"> 的长度为

[![原书图文，第 269 页](../../scans/p0294/b003.png)](../../scans/p0294/b003.png)

我们考虑的积分则是和的极限

[![原书图文，第 269 页](../../scans/p0294/b004.png)](../../scans/p0294/b004.png)

其中，值 <img class="inline-scan" src="../../scans/p0294/i005.png" alt="原书行内记号" width="60" height="79" style="width:0.699em;height:auto;vertical-align:-0.210em"> 从 <img class="inline-scan" src="../../scans/p0294/i006.png" alt="原书行内记号" width="107" height="62" style="width:1.247em;height:auto;vertical-align:-0.012em"> 子区间中任意选取的

[![原书图文，第 269 页](../../scans/p0294/b005.png)](../../scans/p0294/b005.png)

<img class="inline-scan" src="../notation/p0294/expr-6fc9a21c1f34c0.png" alt="原书行内公式" width="489" height="65" style="width:5.697em;height:auto;vertical-align:-0.039em"> 我们现在将此和写成如下形式 <a class="formula-context" data-focus="0.75617,0.26158,0.84648,0.74515" href="../../scans/p0294/b005.png" aria-label="在原书图中定位此式">见原式</a> ) <a class="formula-context" data-focus="0.86975,0.26158,0.97570,0.74515" href="../../scans/p0294/b005.png" aria-label="在原书图中定位此式">见原式</a> ，其中 <img class="inline-scan" src="../notation/p0294/m012.png" alt="原书行内记号" width="379" height="88" style="width:4.416em;height:auto;vertical-align:-0.307em"> 由微分中值定理

[![原书图文，第 269 页](../../scans/p0294/b006.png)](../../scans/p0294/b006.png)

微积分 <img class="inline-scan" src="../notation/p0294/expr-a905b92a41f45f.png" alt="原书行内公式" width="603" height="90" style="width:7.025em;height:auto;vertical-align:-0.283em"> 中，<img class="inline-scan" src="../notation/p0294/expr-d5c3a64a11e01f.png" alt="原书行内公式" width="68" height="61" style="width:0.792em;height:auto;vertical-align:-0.225em"> 是变量 <img class="inline-scan" src="../../scans/p0294/i008.png" alt="原书行内记号" width="39" height="41" style="width:0.454em;height:auto;vertical-align:-0.012em"> 在 <img class="inline-scan" src="../../scans/p0294/i009.png" alt="原书行内记号" width="107" height="62" style="width:1.247em;height:auto;vertical-align:-0.012em"> 子区间 <img class="inline-scan" src="../notation/p0294/m013.png" alt="原书行内记号" width="468" height="66" style="width:5.452em;height:auto;vertical-align:-0.039em"> 中适当选取的中间值，而 <img class="inline-scan" src="../notation/p0294/m014.png" alt="原书行内记号" width="316" height="86" style="width:3.682em;height:auto;vertical-align:-0.248em"> 表示 <img class="inline-scan" src="../notation/p0294/m015.png" alt="原书行内记号" width="331" height="84" style="width:3.856em;height:auto;vertical-align:-0.237em"> 的逆函数。如果我们现在这样选取值 <img class="inline-scan" src="../../scans/p0294/i015.png" alt="原书行内记号" width="65" height="85" style="width:0.757em;height:auto;vertical-align:-0.268em">，使得 <img class="inline-scan" src="../notation/p0294/m016.png" alt="原书行内记号" width="63" height="65" style="width:0.734em;height:auto;vertical-align:-0.272em"> 与 <img class="inline-scan" src="../notation/p0294/m017.png" alt="原书行内记号" width="72" height="66" style="width:0.839em;height:auto;vertical-align:-0.283em"> 重合，即 <img class="inline-scan" src="../../scans/p0294/i017.png" alt="原书行内记号" width="374" height="87" style="width:4.357em;height:auto;vertical-align:-0.268em"> <img class="inline-scan" src="../notation/p0294/m018.png" alt="原书行内记号" width="395" height="92" style="width:4.602em;height:auto;vertical-align:-0.295em">，那么我们的和便具有如下形式

[![原书图文，第 269 页](../../scans/p0294/b007.png)](../../scans/p0294/b007.png)

如果在此处取极限，令 <img class="inline-scan" src="../../scans/p0294/i021.png" alt="原书行内记号" width="299" height="77" style="width:3.484em;height:auto;vertical-align:-0.163em">，我们就得到表达式

[![原书图文，第 269 页](../../scans/p0294/b008.png)](../../scans/p0294/b008.png)

作为极限值，即作为我们所考虑的积分的值，这与前述公式 <img class="inline-scan" src="../../scans/p0294/i022.png" alt="原书行内记号" width="136" height="82" style="width:1.584em;height:auto;vertical-align:-0.210em"> 一致。

因此，我们得到如下结果。

[![原书图文，第 269 页](../../scans/p0294/b009.png)](../../scans/p0294/b009.png)

**定理**　设 h(u) 是 u 在区间 α ≤ u ≤ β 上的连续函数。若 函数 u = ψ(x) 连续且单调，并在 a ≤ x ≤ b 上具有一个连续、处处不为零的导数 du/dx，且……

¹ 证明并不要求各小区间长度相等。

<img class="inline-scan" src="../../scans/p0294/i024.png" alt="原书行内记号" width="20" height="30" style="width:0.273em;height:auto;vertical-align:0.286em"> 该极限存在（对于 <img class="inline-scan" src="../../scans/p0294/i025.png" alt="原书行内记号" width="254" height="66" style="width:3.464em;height:auto;vertical-align:-0.164em">），并且是积分，因为由于一致

[![原书图文，第 269 页](../../scans/p0294/b010.png)](../../scans/p0294/b010.png)

<img class="inline-scan" src="../notation/p0294/expr-c4aea743cbe024.png" alt="原书行内公式" width="265" height="67" style="width:3.614em;height:auto;vertical-align:-0.210em"> 的连续性：<img class="inline-scan" src="../notation/p0294/expr-7dbc680d18c987.png" alt="原书行内公式" width="112" height="74" style="width:1.527em;height:auto;vertical-align:-0.251em"> 的最大长度随 <img class="inline-scan" src="../notation/p0294/expr-19113734544f66.png" alt="原书行内公式" width="104" height="60" style="width:1.418em;height:auto;vertical-align:-0.033em"> 趋于零。

<a id="page-295"></a>

## 第 270 页

[原始扫描页](../../scans/p0295.png)

<img class="inline-scan" src="../notation/p0295/m001.png" alt="原书行内记号" width="321" height="84" style="width:3.852em;height:auto;vertical-align:-0.245em"> 与 <img class="inline-scan" src="../notation/p0295/m002.png" alt="原书行内记号" width="338" height="85" style="width:4.056em;height:auto;vertical-align:-0.245em"> 则

[![原书图文，第 270 页](../../scans/p0295/b001.png)](../../scans/p0295/b001.png)

这一推导体现了莱布尼茨记号的启发式优点。为了执行代换 <img class="inline-scan" src="../../scans/p0295/i001.png" alt="原书行内记号" width="330" height="83" style="width:3.960em;height:auto;vertical-align:-0.240em">，我们只需将 <img class="inline-scan" src="../../scans/p0295/i002.png" alt="原书行内记号" width="353" height="82" style="width:4.236em;height:auto;vertical-align:-0.216em"> 写在 <img class="inline-scan" src="../../scans/p0295/i003.png" alt="原书行内记号" width="102" height="76" style="width:1.224em;height:auto;vertical-align:-0.180em"> 的位置，并将积分限从 <img class="inline-scan" src="../../scans/p0295/i004.png" alt="原书行内记号" width="44" height="39" style="width:0.528em;height:auto;vertical-align:0.036em"> 的原值改为 <img class="inline-scan" src="../../scans/p0295/i005.png" alt="原书行内记号" width="59" height="42" style="width:0.708em;height:auto;vertical-align:-0.024em"> <img class="inline-scan" src="../notation/p0295/m003.png" alt="原书行内记号" width="58" height="43" style="width:0.718em;height:auto;vertical-align:-0.029em"> 的相应值。例如。利用代换法则，我们可以在许多情况下计算

[![原书图文，第 270 页](../../scans/p0295/b002.png)](../../scans/p0295/b002.png)

若给定积分 <img class="inline-scan" src="../notation/p0295/expr-a62fa4f36b571a.png" alt="原书行内公式" width="302" height="92" style="width:3.624em;height:auto;vertical-align:-0.305em">，通过合适的代换 <img class="inline-scan" src="../notation/p0295/m004.png" alt="原书行内记号" width="315" height="86" style="width:3.780em;height:auto;vertical-align:-0.257em"> 将其化为表中某个初等积分，则称该积分为可积的。

是否存在这样的代换以及如何寻找它们，是那些无法给出一般性答案的问题；这倒不如说，实践与灵机一动，相较于系统方法，更能发挥其作用。

[![原书图文，第 270 页](../../scans/p0295/b003.png)](../../scans/p0295/b003.png)

例如，我们通过公式 <img class="inline-scan" src="../notation/p0295/m005.png" alt="原书行内记号" width="2083" height="87" style="width:24.996em;height:auto;vertical-align:-0.244em"> 来计算 <a class="formula-context" data-focus="0.48085,0.26080,0.64755,0.53034" href="../../scans/p0295/b003.png" aria-label="在原书图中定位此式">见原式</a>，其中利用我们表中的第 <img class="inline-scan" src="../../scans/p0295/i009.png" alt="原书行内记号" width="70" height="61" style="width:0.840em;height:auto;vertical-align:-0.012em"> 号，可得

[![原书图文，第 270 页](../../scans/p0295/b004.png)](../../scans/p0295/b004.png)

对于 <img class="inline-scan" src="../notation/p0295/expr-3b8bd530afc66b.png" alt="原书行内公式" width="326" height="81" style="width:3.912em;height:auto;vertical-align:-0.148em">，通过同样的代换，我们同样得到

[![原书图文，第 270 页](../../scans/p0295/b005.png)](../../scans/p0295/b005.png)

对于 <img class="inline-scan" src="../notation/p0295/expr-02cbe927e55f90.png" alt="原书行内公式" width="324" height="79" style="width:3.888em;height:auto;vertical-align:-0.136em">，对于 <a class="formula-context" data-focus="0.59915,0.62716,0.72681,0.70338" href="../../scans/p0295/b005.png" aria-label="在原书图中定位此式">见原式</a>，对于 <img class="inline-scan" src="../notation/p0295/expr-50373f8b215d31.png" alt="原书行内公式" width="325" height="80" style="width:3.900em;height:auto;vertical-align:-0.125em"> <img class="inline-scan" src="../../scans/p0295/i010.png" alt="原书行内记号" width="20" height="30" style="width:0.279em;height:auto;vertical-align:0.223em">。为求简洁，我们再次冒昧地将符号 <img class="inline-scan" src="../notation/p0295/m006.png" alt="原书行内记号" width="72" height="54" style="width:1.005em;height:auto;vertical-align:0.009em"> 和 <img class="inline-scan" src="../notation/p0295/m007.png" alt="原书行内记号" width="73" height="54" style="width:1.019em;height:auto;vertical-align:0.023em"> 分别写出，即 <img class="inline-scan" src="../../scans/p0295/i012.png" alt="原书行内记号" width="410" height="68" style="width:5.721em;height:auto;vertical-align:-0.237em"> 代替 <img class="inline-scan" src="../../scans/p0295/i013.png" alt="原书行内记号" width="819" height="72" style="width:11.428em;height:auto;vertical-align:-0.251em">。

<a id="page-296"></a>

## 第 271 页

[原始扫描页](../../scans/p0296.png)

那些经常出现的公式，可以通过对方程右边求导来轻易验证。

### 3.10 换元积分法的更多例子 {#chapter-03-s15}

在本节中，我们收集若干例题，供读者仔细思考以作练习。

通过代换 <img class="inline-scan" src="../notation/p0296/m001.png" alt="原书行内记号" width="896" height="76" style="width:10.971em;height:auto;vertical-align:-0.152em">，我们推导出

[![原书图文，第 271 页](../../scans/p0296/b001.png)](../../scans/p0296/b001.png)

在这些公式中，我们必须在三个位置都取正号，或者在三个位置都取负号。

通过代入 <img class="inline-scan" src="../notation/p0296/expr-c24c01944658b0.png" alt="原书行内公式" width="1040" height="76" style="width:12.735em;height:auto;vertical-align:-0.201em">，我们得到

[![原书图文，第 271 页](../../scans/p0296/b002.png)](../../scans/p0296/b002.png)

同样地，通过代换 <img class="inline-scan" src="../../scans/p0296/i001.png" alt="原书行内记号" width="896" height="70" style="width:10.971em;height:auto;vertical-align:-0.147em"> 我们得到

[![原书图文，第 271 页](../../scans/p0296/b003.png)](../../scans/p0296/b003.png)

（34）　∫ tan <i>x</i> d<i>x</i> = −log |cos <i>x</i>|。

再作换元 <i>u</i> = sin <i>x</i>，d<i>u</i> = cos <i>x</i> d<i>x</i>，得到

[![原书图文，第 271 页](../../scans/p0296/b004.png)](../../scans/p0296/b004.png)

<img class="inline-scan" src="../../scans/p0296/i003.png" alt="原书行内记号" width="519" height="79" style="width:6.355em;height:auto;vertical-align:-0.294em"> 利用类似的代换 <img class="inline-scan" src="../../scans/p0296/i004.png" alt="原书行内记号" width="791" height="71" style="width:9.686em;height:auto;vertical-align:-0.122em"> <img class="inline-scan" src="../notation/p0296/m002.png" alt="原书行内记号" width="80" height="59" style="width:0.980em;height:auto;vertical-align:-0.042em"> 和 <img class="inline-scan" src="../notation/p0296/m003.png" alt="原书行内记号" width="907" height="71" style="width:11.106em;height:auto;vertical-align:-0.164em">，我们得到公式

[![原书图文，第 271 页](../../scans/p0296/b005.png)](../../scans/p0296/b005.png)

（37）　∫ coth <i>x</i> d<i>x</i> = log |sinh <i>x</i>|。

<a id="page-297"></a>

## 第 272 页

[原始扫描页](../../scans/p0297.png)

[![原书图文，第 272 页](../../scans/p0297/b001.png)](../../scans/p0297/b001.png)

凭借代换 <img class="inline-scan" src="../notation/p0297/m001.png" alt="原书行内记号" width="1196" height="77" style="width:14.950em;height:auto;vertical-align:-0.204em">，我们得到两个公式

[![原书图文，第 272 页](../../scans/p0297/b002.png)](../../scans/p0297/b002.png)

我们计算该积分。

[![原书图文，第 272 页](../../scans/p0297/b003.png)](../../scans/p0297/b003.png)

通过写出 <a class="formula-context" data-focus="0.16082,0.74890,0.81663,1.00000" href="../../scans/p0297/b003.png" aria-label="在原书图中定位此式">见原式</a> 并将 <img class="inline-scan" src="../notation/p0297/m002.png" alt="原书行内记号" width="451" height="75" style="width:5.638em;height:auto;vertical-align:-0.205em"> 设为 <img class="inline-scan" src="../notation/p0297/m003.png" alt="原书行内记号" width="665" height="79" style="width:8.313em;height:auto;vertical-align:-0.205em">，积分便变为

[![原书图文，第 272 页](../../scans/p0297/b004.png)](../../scans/p0297/b004.png)

如果我们把 <img class="inline-scan" src="../notation/p0297/m004.png" alt="原书行内记号" width="41" height="37" style="width:0.513em;height:auto;vertical-align:0.007em"> 替换为 <img class="inline-scan" src="../notation/p0297/m005.png" alt="原书行内记号" width="276" height="75" style="width:3.450em;height:auto;vertical-align:-0.205em">，该公式变为

[![原书图文，第 272 页](../../scans/p0297/b005.png)](../../scans/p0297/b005.png)

代换 <img class="inline-scan" src="../../scans/p0297/i005.png" alt="原书行内记号" width="229" height="55" style="width:2.863em;height:auto;vertical-align:-0.013em"> 给出，若我们同时应用已知的三角函数

[![原书图文，第 272 页](../../scans/p0297/b006.png)](../../scans/p0297/b006.png)

公式 <img class="inline-scan" src="../notation/p0297/expr-819a444379c587.png" alt="原书行内公式" width="719" height="68" style="width:8.988em;height:auto;vertical-align:-0.092em"> 和 <img class="inline-scan" src="../notation/p0297/expr-8d74a4f9f54e81.png" alt="原书行内公式" width="725" height="76" style="width:9.063em;height:auto;vertical-align:-0.179em"> 是常用的公式。

[![原书图文，第 272 页](../../scans/p0297/b007.png)](../../scans/p0297/b007.png)

并且，通过代入 <img class="inline-scan" src="../../scans/p0297/i006.png" alt="原书行内记号" width="364" height="56" style="width:4.532em;height:auto;vertical-align:-0.174em"> 等价于 <img class="inline-scan" src="../../scans/p0297/i007.png" alt="原书行内记号" width="494" height="61" style="width:6.150em;height:auto;vertical-align:-0.149em">，或更

[![原书图文，第 272 页](../../scans/p0297/b008.png)](../../scans/p0297/b008.png)

通常，<img class="inline-scan" src="../notation/p0297/expr-10b184c6dccfd9.png" alt="原书行内公式" width="712" height="81" style="width:8.900em;height:auto;vertical-align:-0.218em"> 我们可以将其化简为

<a id="page-298"></a>

## 第 273 页

[原始扫描页](../../scans/p0298.png)

分别对应这些公式。由此我们得到

[![原书图文，第 273 页](../../scans/p0298/b001.png)](../../scans/p0298/b001.png)

同样地，通过代入 <img class="inline-scan" src="../../scans/p0298/i001.png" alt="原书行内记号" width="450" height="62" style="width:5.625em;height:auto;vertical-align:-0.013em">，我们得到公式

[![原书图文，第 273 页](../../scans/p0298/b002.png)](../../scans/p0298/b002.png)

并代入 <img class="inline-scan" src="../../scans/p0298/i002.png" alt="原书行内记号" width="439" height="63" style="width:5.488em;height:auto;vertical-align:-0.025em">

[![原书图文，第 273 页](../../scans/p0298/b003.png)](../../scans/p0298/b003.png)

代换 <img class="inline-scan" src="../../scans/p0298/i003.png" alt="原书行内记号" width="909" height="83" style="width:11.363em;height:auto;vertical-align:-0.225em"> 导致公式

[![原书图文，第 273 页](../../scans/p0298/b004.png)](../../scans/p0298/b004.png)

最后，我们考虑这三个积分。

[![原书图文，第 273 页](../../scans/p0298/b005.png)](../../scans/p0298/b005.png)

其中 <img class="inline-scan" src="../notation/p0298/m001.png" alt="原书行内记号" width="64" height="44" style="width:0.800em;height:auto;vertical-align:-0.068em"> 和 <img class="inline-scan" src="../notation/p0298/m002.png" alt="原书行内记号" width="41" height="43" style="width:0.513em;height:auto;vertical-align:-0.055em"> 为正整数。利用熟知的三角公式，可将上述每一个积分分为两部分，写成

[![原书图文，第 273 页](../../scans/p0298/b006.png)](../../scans/p0298/b006.png)

若现在利用代换 <img class="inline-scan" src="../notation/p0298/m003.png" alt="原书行内记号" width="494" height="80" style="width:6.162em;height:auto;vertical-align:-0.179em"> 和 <img class="inline-scan" src="../notation/p0298/m004.png" alt="原书行内记号" width="138" height="43" style="width:1.721em;height:auto;vertical-align:0.046em">，

[![原书图文，第 273 页](../../scans/p0298/b007.png)](../../scans/p0298/b007.png)

<img class="inline-scan" src="../notation/p0298/m005.png" alt="原书行内记号" width="330" height="79" style="width:4.352em;height:auto;vertical-align:-0.242em"> 分别，我们直接得到如下方程组：

<a id="page-299"></a>

## 第 274 页

[原始扫描页](../../scans/p0299.png)

[![原书图文，第 274 页](../../scans/p0299/b001.png)](../../scans/p0299/b001.png)

若 <img class="inline-scan" src="../notation/p0299/m001.png" alt="原书行内记号" width="261" height="68" style="width:2.991em;height:auto;vertical-align:-0.141em">，若 <img class="inline-scan" src="../notation/p0299/m002.png" alt="原书行内记号" width="268" height="58" style="width:3.125em;height:auto;vertical-align:-0.167em">，若 <img class="inline-scan" src="../notation/p0299/m003.png" alt="原书行内记号" width="258" height="69" style="width:3.009em;height:auto;vertical-align:-0.156em">，若 <img class="inline-scan" src="../notation/p0299/expr-1e1499bd613f0e.png" alt="原书行内公式" width="260" height="45" style="width:3.032em;height:auto;vertical-align:-0.005em">。如果，特别地，我们从 <img class="inline-scan" src="../notation/p0299/m004.png" alt="原书行内记号" width="125" height="39" style="width:1.531em;height:auto;vertical-align:-0.029em"> 积分到 <img class="inline-scan" src="../notation/p0299/m005.png" alt="原书行内记号" width="143" height="69" style="width:1.751em;height:auto;vertical-align:-0.189em">，则由这些公式我们得到如下极其重要的关系：当 <img class="inline-scan" src="../notation/p0299/m006.png" alt="原书行内记号" width="257" height="67" style="width:2.997em;height:auto;vertical-align:-0.145em"> 时。

[![原书图文，第 274 页](../../scans/p0299/b002.png)](../../scans/p0299/b002.png)

如果 <img class="inline-scan" src="../notation/p0299/m007.png" alt="原书行内记号" width="256" height="66" style="width:2.985em;height:auto;vertical-align:-0.145em">，如果 <img class="inline-scan" src="../notation/p0299/m008.png" alt="原书行内记号" width="254" height="44" style="width:2.962em;height:auto;vertical-align:-0.016em">，这些是三角函数的正交关系，我们将在第 <img class="inline-scan" src="../../scans/p0299/i002.png" alt="原书行内记号" width="159" height="63" style="width:1.947em;height:auto;vertical-align:-0.037em"> 节再次遇到它们。

### 3.11 分部积分法 {#chapter-03-s16}

[![原书图文，第 274 页](../../scans/p0299/b003.png)](../../scans/p0299/b003.png)

<img class="inline-scan" src="../notation/p0299/m009.png" alt="原书行内记号" width="63" height="44" style="width:0.764em;height:auto;vertical-align:-0.016em"> 通式 处理积分问题的第二种广泛使用的方法，以积分形式表述了乘积求导法则：

[![原书图文，第 274 页](../../scans/p0299/b004.png)](../../scans/p0299/b004.png)

<a id="page-300"></a>

## 第 275 页

[原始扫描页](../../scans/p0300.png)

相应的积分公式为 <img class="inline-scan" src="../../scans/p0300/i001.png" alt="原书行内记号" width="383" height="85" style="width:4.551em;height:auto;vertical-align:-0.273em">。

[![原书图文，第 275 页](../../scans/p0300/b001.png)](../../scans/p0300/b001.png)

或者，使用莱布尼茨的微分记号，这变为

[![原书图文，第 275 页](../../scans/p0300/b002.png)](../../scans/p0300/b002.png)

这个公式将被称为分部积分公式。它将一个积分的计算转化为另一个积分的计算。由于给定的被积函数可以以多种方式视为 <img class="inline-scan" src="../../scans/p0300/i002.png" alt="原书行内记号" width="592" height="88" style="width:7.034em;height:auto;vertical-align:-0.285em">，因此该公式为我们提供了一种有效工具，用于积分的变换。

写成定积分的公式，分部积分公式为

[![原书图文，第 275 页](../../scans/p0300/b003.png)](../../scans/p0300/b003.png)

这可以通过在区间 <img class="inline-scan" src="../notation/p0300/m001.png" alt="原书行内记号" width="43" height="43" style="width:0.511em;height:auto;vertical-align:-0.041em"> 到 <img class="inline-scan" src="../notation/p0300/m002.png" alt="原书行内记号" width="42" height="64" style="width:0.499em;height:auto;vertical-align:-0.041em"> 之间对乘积导数公式直接积分，或者通过在公式 <img class="inline-scan" src="../../scans/p0300/i005.png" alt="原书行内记号" width="153" height="77" style="width:1.818em;height:auto;vertical-align:-0.190em"> 中于点 <img class="inline-scan" src="../notation/p0300/m003.png" alt="原书行内记号" width="40" height="63" style="width:0.475em;height:auto;vertical-align:-0.017em"> 和 <img class="inline-scan" src="../notation/p0300/m004.png" alt="原书行内记号" width="43" height="43" style="width:0.511em;height:auto;vertical-align:-0.029em"> 处形成差值来得到。我们可以对公式 <img class="inline-scan" src="../../scans/p0300/i006.png" alt="原书行内记号" width="204" height="80" style="width:2.424em;height:auto;vertical-align:-0.190em"> 给出一个简单的几何解释。让我们假设 <img class="inline-scan" src="../notation/p0300/m005.png" alt="原书行内记号" width="302" height="80" style="width:3.588em;height:auto;vertical-align:-0.219em"> 和 <img class="inline-scan" src="../notation/p0300/m006.png" alt="原书行内记号" width="294" height="85" style="width:3.493em;height:auto;vertical-align:-0.290em"> 是单调的，并且

[![原书图文，第 275 页](../../scans/p0300/b004.png)](../../scans/p0300/b004.png)

<a class="formula-context" data-focus="0.00589,0.00000,0.56718,0.99048" href="../../scans/p0300/b004.png" aria-label="在原书图中定位此式">见原式</a> 此时我们可以求出第一个函数的反函数，并将其代入第二个方程，从而得到 <img class="inline-scan" src="../notation/p0300/m007.png" alt="原书行内记号" width="35" height="40" style="width:0.416em;height:auto;vertical-align:-0.017em"> 作为 <img class="inline-scan" src="../notation/p0300/m008.png" alt="原书行内记号" width="63" height="58" style="width:0.749em;height:auto;vertical-align:-0.195em"> 的函数。我们假设该函数是单调递增的。既然 <img class="inline-scan" src="../notation/p0300/m009.png" alt="原书行内记号" width="472" height="83" style="width:5.608em;height:auto;vertical-align:-0.243em"> 且 <img class="inline-scan" src="../notation/p0300/m010.png" alt="原书行内记号" width="464" height="89" style="width:5.513em;height:auto;vertical-align:-0.302em">，分部积分的公式可写为 <img class="inline-scan" src="../notation/p0300/m011.png" alt="原书行内记号" width="103" height="80" style="width:1.224em;height:auto;vertical-align:-0.219em">，而代入法则 <img class="inline-scan" src="../notation/p0300/m012.png" alt="原书行内记号" width="448" height="87" style="width:5.323em;height:auto;vertical-align:-0.302em">。

[![原书图文，第 275 页](../../scans/p0300/b005.png)](../../scans/p0300/b005.png)

与图 <img class="inline-scan" src="../../scans/p0300/i010.png" alt="原书行内记号" width="163" height="73" style="width:1.937em;height:auto;vertical-align:-0.166em"> 中阐明的关系一致。

[![原书图文，第 275 页](../../scans/p0300/b006.png)](../../scans/p0300/b006.png)

面积 <a class="formula-context" data-focus="0.08959,0.03789,0.50116,0.96449" href="../../scans/p0300/b006.png" aria-label="在原书图中定位此式">见原式</a> 面积 <a class="formula-context" data-focus="0.60742,0.03789,0.75527,0.96449" href="../../scans/p0300/b006.png" aria-label="在原书图中定位此式">见原式</a> 面积 <img class="inline-scan" src="../notation/p0300/expr-786901d8d02517.png" alt="原书行内公式" width="259" height="77" style="width:3.077em;height:auto;vertical-align:-0.218em">

<a id="page-301"></a>

## 第 276 页

[原始扫描页](../../scans/p0301.png)

[![原书图文，第 276 页](../../scans/p0301/b001.png)](../../scans/p0301/b001.png)

图 3.27。

以下例可作为初步说明：

[![原书图文，第 276 页](../../scans/p0301/b002.png)](../../scans/p0301/b002.png)

∫ log x dx = ∫ log <img class="inline-scan" src="../notation/p0301/expr-1627d948ec4014.png" alt="原书行内公式" width="43" height="38" style="width:0.501em;height:auto;vertical-align:0.077em"> · <img class="inline-scan" src="../notation/p0301/expr-e23f2541827309.png" alt="原书行内公式" width="149" height="60" style="width:1.736em;height:auto;vertical-align:0.019em">采用这样的写法，是为了表明我们取 f(x) = log x。

[![原书图文，第 276 页](../../scans/p0301/b003.png)](../../scans/p0301/b003.png)

<a class="formula-context" data-focus="0.00842,0.00000,0.19129,0.98468" href="../../scans/p0301/b003.png" aria-label="在原书图中定位此式">见原式</a> 因此我们有 <img class="inline-scan" src="../notation/p0301/expr-71a24a759cf8ea.png" alt="原书行内公式" width="1005" height="85" style="width:12.563em;height:auto;vertical-align:-0.318em"> 此时我们的公式变为

[![原书图文，第 276 页](../../scans/p0301/b004.png)](../../scans/p0301/b004.png)

因此，上述表达式即为对数函数的不定积分，这一点可通过求导立即验证。

<img class="inline-scan" src="../../scans/p0301/i002.png" alt="原书行内记号" width="62" height="60" style="width:0.752em;height:auto;vertical-align:-0.024em"> 分部积分法的进一步示例 <img class="inline-scan" src="../notation/p0301/m001.png" alt="原书行内记号" width="858" height="85" style="width:10.781em;height:auto;vertical-align:-0.319em"> 我们 <img class="inline-scan" src="../notation/p0301/m002.png" alt="原书行内记号" width="839" height="85" style="width:10.542em;height:auto;vertical-align:-0.307em"> 且

[![原书图文，第 276 页](../../scans/p0301/b005.png)](../../scans/p0301/b005.png)

同样地，我们得到

[![原书图文，第 276 页](../../scans/p0301/b006.png)](../../scans/p0301/b006.png)

且

<a id="page-302"></a>

## 第 277 页

[原始扫描页](../../scans/p0302.png)

对于 <img class="inline-scan" src="../notation/p0302/m001.png" alt="原书行内记号" width="809" height="84" style="width:10.113em;height:auto;vertical-align:-0.330em">，我们有如下关系式

[![原书图文，第 277 页](../../scans/p0302/b001.png)](../../scans/p0302/b001.png)

在此我们必须假设 <img class="inline-scan" src="../notation/p0302/m002.png" alt="原书行内记号" width="285" height="61" style="width:3.563em;height:auto;vertical-align:-0.080em">。对于 <img class="inline-scan" src="../notation/p0302/m003.png" alt="原书行内记号" width="262" height="57" style="width:3.275em;height:auto;vertical-align:-0.043em">，我们将右边的积分转移到左边，于是得到 <img class="inline-scan" src="../../scans/p0302/i001.png" alt="原书行内记号" width="97" height="71" style="width:1.213em;height:auto;vertical-align:-0.175em">。

[![原书图文，第 277 页](../../scans/p0302/b002.png)](../../scans/p0302/b002.png)

我们利用 <img class="inline-scan" src="../notation/p0302/expr-3282608b11d05b.png" alt="原书行内公式" width="1100" height="83" style="width:13.750em;height:auto;vertical-align:-0.318em"> 计算积分 <a class="formula-context" data-focus="0.35427,0.45897,0.51419,0.59066" href="../../scans/p0302/b002.png" aria-label="在原书图中定位此式">见原式</a>。因此，右端的积分可按 <img class="inline-scan" src="../../scans/p0302/i002.png" alt="原书行内记号" width="402" height="81" style="width:5.025em;height:auto;vertical-align:-0.313em"> 的方法进行，从而求得

[![原书图文，第 277 页](../../scans/p0302/b003.png)](../../scans/p0302/b003.png)

同样地，我们求得

[![原书图文，第 277 页](../../scans/p0302/b004.png)](../../scans/p0302/b004.png)

并且许多其他类似类型的。

以下诸例性质略有不同：此处反复进行分部积分，使我们回到原积分，从而得到一个方程。

由此我们得到

[![原书图文，第 277 页](../../scans/p0302/b006.png)](../../scans/p0302/b006.png)

解此方程以求积分 <a class="formula-context" data-focus="0.48955,0.57844,0.66971,0.69595" href="../../scans/p0302/b006.png" aria-label="在原书图中定位此式">见原式</a>。以类似方式可得，

[![原书图文，第 277 页](../../scans/p0302/b007.png)](../../scans/p0302/b007.png)

<a id="page-303"></a>

## 第 278 页

[原始扫描页](../../scans/p0303.png)

[![原书图文，第 278 页](../../scans/p0303/b001.png)](../../scans/p0303/b001.png)

作为最后一个例子，我们推导出一个显著的公式，将和 <img class="inline-scan" src="../notation/p0303/m001.png" alt="原书行内记号" width="384" height="82" style="width:4.562em;height:auto;vertical-align:-0.290em"> 表示为定积分（而不是由基本公式给出的差 <img class="inline-scan" src="../notation/p0303/m002.png" alt="原书行内记号" width="384" height="82" style="width:4.562em;height:auto;vertical-align:-0.290em">）。分部积分法将被应用于

[![原书图文，第 278 页](../../scans/p0303/b002.png)](../../scans/p0303/b002.png)

引入 <img class="inline-scan" src="../notation/p0303/m003.png" alt="原书行内记号" width="1001" height="83" style="width:11.893em;height:auto;vertical-align:-0.289em"> 并拥有一个常数 <img class="inline-scan" src="../notation/p0303/m004.png" alt="原书行内记号" width="60" height="40" style="width:0.713em;height:auto;vertical-align:-0.028em">。

此时，对于不定积分我们有

[![原书图文，第 278 页](../../scans/p0303/b003.png)](../../scans/p0303/b003.png)

并且对于介于 <img class="inline-scan" src="../notation/p0303/m005.png" alt="原书行内记号" width="40" height="41" style="width:0.475em;height:auto;vertical-align:-0.052em"> 与 <img class="inline-scan" src="../notation/p0303/m006.png" alt="原书行内记号" width="39" height="59" style="width:0.463em;height:auto;vertical-align:-0.052em"> 之间的积分

[![原书图文，第 278 页](../../scans/p0303/b004.png)](../../scans/p0303/b004.png)

若对任意 <img class="inline-scan" src="../notation/p0303/m007.png" alt="原书行内记号" width="41" height="40" style="width:0.487em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0303/m008.png" alt="原书行内记号" width="37" height="59" style="width:0.440em;height:auto;vertical-align:-0.040em">，取 <img class="inline-scan" src="../notation/p0303/m009.png" alt="原书行内记号" width="59" height="40" style="width:0.701em;height:auto;vertical-align:-0.028em"> 为介于 <img class="inline-scan" src="../notation/p0303/m011.png" alt="原书行内记号" width="40" height="41" style="width:0.476em;height:auto;vertical-align:-0.029em"> 与 <img class="inline-scan" src="../notation/p0303/m012.png" alt="原书行内记号" width="58" height="71" style="width:0.690em;height:auto;vertical-align:-0.172em"> 之间的平均值 <img class="inline-scan" src="../notation/p0303/m010.png" alt="原书行内记号" width="502" height="76" style="width:5.964em;height:auto;vertical-align:-0.206em">，则读者不难验证，我们得到

[![原书图文，第 278 页](../../scans/p0303/b005.png)](../../scans/p0303/b005.png)

<img class="inline-scan" src="../notation/p0303/m013.png" alt="原书行内记号" width="62" height="63" style="width:0.744em;height:auto;vertical-align:-0.041em"> 递推公式在许多情况下，被积函数不仅依赖于自变量，而且依赖于一个整数下标 <img class="inline-scan" src="../../scans/p0303/i009.png" alt="原书行内记号" width="70" height="55" style="width:0.832em;height:auto;vertical-align:-0.154em">；在对分部积分时，我们有时得到的不是积分的值，而是另一个类似的表达式，其中下标 <img class="inline-scan" src="../../scans/p0303/i010.png" alt="原书行内记号" width="38" height="41" style="width:0.451em;height:auto;vertical-align:-0.024em"> 的值变小。因此，经过若干步骤后，我们可能会得到一个可以通过积分表 [第 263 页](chapter-03.md#page-288)。 处理的积分。这样的过程称为递推。

以下举例说明：通过反复分部积分，我们可以计算三角积分。

[![原书图文，第 278 页](../../scans/p0303/b006.png)](../../scans/p0303/b006.png)

前提是 <img class="inline-scan" src="../notation/p0303/m014.png" alt="原书行内记号" width="64" height="43" style="width:0.760em;height:auto;vertical-align:-0.029em"> 和 <img class="inline-scan" src="../notation/p0303/m015.png" alt="原书行内记号" width="41" height="42" style="width:0.487em;height:auto;vertical-align:-0.017em"> 为正整数。对于 <img class="inline-scan" src="../notation/p0303/m016.png" alt="原书行内记号" width="779" height="88" style="width:9.255em;height:auto;vertical-align:-0.278em"> <img class="inline-scan" src="../notation/p0303/m017.png" alt="原书行内记号" width="433" height="86" style="width:5.145em;height:auto;vertical-align:-0.290em">，我们求得第一个积分为

[![原书图文，第 278 页](../../scans/p0303/b007.png)](../../scans/p0303/b007.png)

<a id="page-304"></a>

## 第 279 页

[原始扫描页](../../scans/p0304.png)

右边可以写成如下形式

[![原书图文，第 279 页](../../scans/p0304/b001.png)](../../scans/p0304/b001.png)

因此，得到一个递推关系：

[![原书图文，第 279 页](../../scans/p0304/b002.png)](../../scans/p0304/b002.png)

该公式使我们能够逐步降低被积函数中的指数，直至最终得到积分或

[![原书图文，第 279 页](../../scans/p0304/b003.png)](../../scans/p0304/b003.png)

取决于 <img class="inline-scan" src="../../scans/p0304/i004.png" alt="原书行内记号" width="40" height="41" style="width:0.480em;height:auto;vertical-align:-0.012em"> 是奇数还是偶数。以类似的方式，我们得到相应的递推公式。

[![原书图文，第 279 页](../../scans/p0304/b004.png)](../../scans/p0304/b004.png)

并且特别是，我们计算积分

[![原书图文，第 279 页](../../scans/p0304/b005.png)](../../scans/p0304/b005.png)

并且，正如我们之前通过代入法所做的那样 <img class="inline-scan" src="../../scans/p0304/i005.png" alt="原书行内记号" width="531" height="88" style="width:6.372em;height:auto;vertical-align:-0.288em">

[![原书图文，第 279 页](../../scans/p0304/b006.png)](../../scans/p0304/b006.png)

无需赘言，双曲函数的相应积分可按完全相同的方法计算：

[![原书图文，第 279 页](../../scans/p0304/b007.png)](../../scans/p0304/b007.png)

<a id="page-305"></a>

## 第 280 页

[原始扫描页](../../scans/p0305.png)

以下变换给出了进一步的递推公式：

[![原书图文，第 280 页](../../scans/p0305/b001.png)](../../scans/p0305/b001.png)

<img class="inline-scan" src="../../scans/p0305/i001.png" alt="原书行内记号" width="57" height="41" style="width:0.721em;height:auto;vertical-align:-0.038em"> 华里斯关于 <img class="inline-scan" src="../../scans/p0305/i002.png" alt="原书行内记号" width="48" height="36" style="width:0.607em;height:auto;vertical-align:0.000em"> 的无穷乘积

[![原书图文，第 280 页](../../scans/p0305/b002.png)](../../scans/p0305/b002.png)

当 <img class="inline-scan" src="../notation/p0305/expr-95d0752769c317.png" alt="原书行内公式" width="200" height="72" style="width:2.424em;height:auto;vertical-align:-0.125em"> 时，积分 <img class="inline-scan" src="../notation/p0305/expr-6e92a04169803f.png" alt="原书行内公式" width="39" height="91" style="width:0.473em;height:auto;vertical-align:-0.283em"> sin<sup>n</sup> <img class="inline-scan" src="../notation/p0305/expr-40a4b1fa0810b7.png" alt="原书行内公式" width="147" height="64" style="width:1.782em;height:auto;vertical-align:-0.028em"> 的递推公式给出了数 <img class="inline-scan" src="../../scans/p0305/i003.png" alt="原书行内记号" width="49" height="35" style="width:0.594em;height:auto;vertical-align:0.012em"> 的一个很有意思的“无穷乘积”表达式。在公式

[![原书图文，第 280 页](../../scans/p0305/b003.png)](../../scans/p0305/b003.png)

我们插入极限 <img class="inline-scan" src="../notation/p0305/m001.png" alt="原书行内记号" width="42" height="63" style="width:0.509em;height:auto;vertical-align:-0.052em"> 和 <img class="inline-scan" src="../notation/p0305/m002.png" alt="原书行内记号" width="139" height="85" style="width:1.685em;height:auto;vertical-align:-0.246em">，从而得到

[![原书图文，第 280 页](../../scans/p0305/b004.png)](../../scans/p0305/b004.png)

对于 <img class="inline-scan" src="../notation/p0305/expr-38aa2797beed29.png" alt="原书行内公式" width="226" height="70" style="width:2.739em;height:auto;vertical-align:-0.089em">，如果我们反复应用递归公式，并区分情况 <a class="formula-context" data-focus="0.26748,0.00000,0.37278,0.15679" href="../../scans/p0305/b005.png" aria-label="在原书图中定位此式">见原式</a> 和 <a class="formula-context" data-focus="0.44507,0.00000,0.62304,0.15679" href="../../scans/p0305/b005.png" aria-label="在原书图中定位此式">见原式</a>，我们得到

[![原书图文，第 280 页](../../scans/p0305/b005.png)](../../scans/p0305/b005.png)

由此

[![原书图文，第 280 页](../../scans/p0305/b006.png)](../../scans/p0305/b006.png)

<a id="page-306"></a>

## 第 281 页

[原始扫描页](../../scans/p0306.png)

通过除法可得

[![原书图文，第 281 页](../../scans/p0306/b001.png)](../../scans/p0306/b001.png)

右侧两个积分的商随着 <img class="inline-scan" src="../notation/p0306/m002.png" alt="原书行内记号" width="65" height="43" style="width:0.813em;height:auto;vertical-align:-0.043em"> 的增加而收敛于 <img class="inline-scan" src="../notation/p0306/m001.png" alt="原书行内记号" width="26" height="61" style="width:0.325em;height:auto;vertical-align:-0.018em">，这一点可从下述考虑中看出。

在区间 <img class="inline-scan" src="../notation/p0306/m003.png" alt="原书行内记号" width="476" height="84" style="width:5.950em;height:auto;vertical-align:-0.255em"> 中，当 <img class="inline-scan" src="../notation/p0306/m004.png" alt="原书行内记号" width="521" height="77" style="width:6.513em;height:auto;vertical-align:-0.180em"> 成立时，我们有

[![原书图文，第 281 页](../../scans/p0306/b002.png)](../../scans/p0306/b002.png)

如果我们将每一项除以 <a class="formula-context" data-focus="0.45005,0.50697,0.48069,0.57674" href="../../scans/p0306/b002.png" aria-label="在原书图中定位此式">见原式</a> 和 <a class="formula-context" data-focus="0.49079,0.50697,0.67447,0.57674" href="../../scans/p0306/b002.png" aria-label="在原书图中定位此式">见原式</a>，并注意到通过这样做，我们有

[![原书图文，第 281 页](../../scans/p0306/b003.png)](../../scans/p0306/b003.png)

由此得出上述陈述。

因此，关系

[![原书图文，第 281 页](../../scans/p0306/b004.png)](../../scans/p0306/b004.png)

这个乘积公式（由瓦里斯提出），凭借其简单的形成法则，给出了数字 <img class="inline-scan" src="../../scans/p0306/i003.png" alt="原书行内记号" width="49" height="36" style="width:0.613em;height:auto;vertical-align:0.013em"> 与整数之间一个极为显著的关系。

关于 <img class="inline-scan" src="../notation/p0306/expr-e2be5888eab41e.png" alt="原书行内公式" width="121" height="101" style="width:1.424em;height:auto;vertical-align:-0.122em"> 的积，由此我们可以推导出同样显著的表达式 <img class="inline-scan" src="../notation/p0306/expr-dd230b8336b7ee.png" alt="原书行内公式" width="267" height="101" style="width:3.338em;height:auto;vertical-align:-0.142em">。如果我们注意到

[![原书图文，第 281 页](../../scans/p0306/b005.png)](../../scans/p0306/b005.png)

<a id="page-307"></a>

## 第 282 页

[原始扫描页](../../scans/p0307.png)

我们可以写成

[![原书图文，第 282 页](../../scans/p0307/b001.png)](../../scans/p0307/b001.png)

开平方，然后将分子和分母乘以 <img class="inline-scan" src="../notation/p0307/m001.png" alt="原书行内记号" width="41" height="62" style="width:0.506em;height:auto;vertical-align:-0.066em">。<img class="inline-scan" src="../notation/p0307/m002.png" alt="原书行内记号" width="43" height="63" style="width:0.531em;height:auto;vertical-align:-0.066em">……<img class="inline-scan" src="../notation/p0307/m003.png" alt="原书行内记号" width="346" height="79" style="width:4.272em;height:auto;vertical-align:-0.251em">，我们得到

[![原书图文，第 282 页](../../scans/p0307/b002.png)](../../scans/p0307/b002.png)

由此我们最终得到

[![原书图文，第 282 页](../../scans/p0307/b003.png)](../../scans/p0307/b003.png)

瓦利斯乘积的一种形式，我们将稍后用到 <img class="inline-scan" src="../notation/p0307/m004.png" alt="原书行内记号" width="110" height="80" style="width:1.361em;height:auto;vertical-align:-0.240em"> 章 <img class="inline-scan" src="../notation/p0307/m005.png" alt="原书行内记号" width="60" height="75" style="width:0.742em;height:auto;vertical-align:-0.203em">

[![原书图文，第 282 页](../../scans/p0307/b004.png)](../../scans/p0307/b004.png)

### 3.12 有理函数的积分 {#chapter-03-s17}

[![3.12 有理函数的积分](../../scans/p0307/b005.png)](../../scans/p0307/b005.png)

在十七世纪和十八世纪，数学家们致力于发现一类初等显式函数，这些函数能够被显式地积分。当时发明了许多巧妙的技巧，同时为更深刻的理解奠定了基础。后来人们意识到，以封闭形式对所有显式函数进行积分既不可达，也并非真正重要的目标，因此，与这类问题相关的繁琐技术逐渐被淡化。然而，一个重要的普遍结果依然存在：

所有关于变量 <img class="inline-scan" src="../notation/p0307/m007.png" alt="原书行内记号" width="44" height="40" style="width:0.539em;height:auto;vertical-align:-0.004em"> 的有理函数 <img class="inline-scan" src="../notation/p0307/m006.png" alt="原书行内记号" width="316" height="80" style="width:3.869em;height:auto;vertical-align:-0.237em"> 均可用表 <img class="inline-scan" src="../../scans/p0307/i005.png" alt="原书行内记号" width="122" height="59" style="width:1.494em;height:auto;vertical-align:-0.012em"> 中列出的基本积分显式地积分。这一一般性结果可以在复变函数更高级的理论背景下更容易地获得。然而，仍然值得用仅涉及实变量的方法简要推导一个初等证明。

<a id="page-308"></a>

## 第 283 页

[原始扫描页](../../scans/p0308.png)

有理函数是如下形式的函数：

[![原书图文，第 283 页](../../scans/p0308/b001.png)](../../scans/p0308/b001.png)

其中 <img class="inline-scan" src="../notation/p0308/m001.png" alt="原书行内记号" width="151" height="80" style="width:1.849em;height:auto;vertical-align:-0.212em"> 和 <img class="inline-scan" src="../notation/p0308/m002.png" alt="原书行内记号" width="142" height="85" style="width:1.739em;height:auto;vertical-align:-0.286em"> 为多项式：

正如我们所知，每一个多项式都可以一次积分，其积分结果本身仍是一个多项式。因此，我们只需考虑那些分母 <img class="inline-scan" src="../../scans/p0308/i001.png" alt="原书行内记号" width="140" height="84" style="width:1.714em;height:auto;vertical-align:-0.282em"> 不是常数的有理函数。此外，我们总可以假设分子的次数小于分母 <img class="inline-scan" src="../../scans/p0308/i002.png" alt="原书行内记号" width="38" height="41" style="width:0.465em;height:auto;vertical-align:0.000em"> 的次数。否则，将多项式 <img class="inline-scan" src="../notation/p0308/m003.png" alt="原书行内记号" width="151" height="81" style="width:1.849em;height:auto;vertical-align:-0.249em"> 除以多项式 <img class="inline-scan" src="../../scans/p0308/i004.png" alt="原书行内记号" width="162" height="84" style="width:1.984em;height:auto;vertical-align:-0.294em">，我们将得到一个余项。

[![原书图文，第 283 页](../../scans/p0308/b002.png)](../../scans/p0308/b002.png)

次数小于 <img class="inline-scan" src="../notation/p0308/expr-ae925aef16650f.png" alt="原书行内公式" width="71" height="57" style="width:0.869em;height:auto;vertical-align:-0.175em">，换句话说，我们可以 <img class="inline-scan" src="../notation/p0308/expr-d1f101bcbb8d88.png" alt="原书行内公式" width="1000" height="86" style="width:12.245em;height:auto;vertical-align:-0.310em">，其中 <img class="inline-scan" src="../notation/p0308/m004.png" alt="原书行内记号" width="135" height="86" style="width:1.653em;height:auto;vertical-align:-0.286em"> 和 <img class="inline-scan" src="../notation/p0308/m005.png" alt="原书行内记号" width="128" height="84" style="width:1.567em;height:auto;vertical-align:-0.224em"> 也是多项式，且 <img class="inline-scan" src="../notation/p0308/m006.png" alt="原书行内记号" width="129" height="80" style="width:1.580em;height:auto;vertical-align:-0.224em"> 的次数小于 <img class="inline-scan" src="../../scans/p0308/i007.png" alt="原书行内记号" width="59" height="41" style="width:0.722em;height:auto;vertical-align:-0.024em">。于是，积分 <img class="inline-scan" src="../../scans/p0308/i008.png" alt="原书行内记号" width="391" height="86" style="width:4.788em;height:auto;vertical-align:-0.282em"> 被归结为多项式 <img class="inline-scan" src="../notation/p0308/m007.png" alt="原书行内记号" width="136" height="86" style="width:1.665em;height:auto;vertical-align:-0.287em"> 的积分与“真”分式 <img class="inline-scan" src="../../scans/p0308/i010.png" alt="原书行内记号" width="310" height="87" style="width:3.796em;height:auto;vertical-align:-0.294em"> 的积分。我们进一步注意到，<img class="inline-scan" src="../../scans/p0308/i011.png" alt="原书行内记号" width="617" height="87" style="width:7.555em;height:auto;vertical-align:-0.269em"> 可以表示为函数 <img class="inline-scan" src="../notation/p0308/m008.png" alt="原书行内记号" width="302" height="90" style="width:3.698em;height:auto;vertical-align:-0.287em"> 的和，因此我们只需考虑被积函数为

[![原书图文，第 283 页](../../scans/p0308/b003.png)](../../scans/p0308/b003.png)

<img class="inline-scan" src="../notation/p0308/m009.png" alt="原书行内记号" width="64" height="42" style="width:0.784em;height:auto;vertical-align:-0.054em"> 基本类型 我们分步进行，以处理 <img class="inline-scan" src="../../scans/p0308/i013.png" alt="原书行内记号" width="154" height="79" style="width:1.886em;height:auto;vertical-align:-0.208em"> 类型的最一般有理函数的积分，首先仅研究分母为 <img class="inline-scan" src="../notation/p0308/m010.png" alt="原书行内记号" width="142" height="86" style="width:1.739em;height:auto;vertical-align:-0.311em"> 这种特别简单类型的函数

[![原书图文，第 283 页](../../scans/p0308/b004.png)](../../scans/p0308/b004.png)

或其中 <img class="inline-scan" src="../notation/p0308/m011.png" alt="原书行内记号" width="40" height="43" style="width:0.490em;height:auto;vertical-align:-0.042em"> 为任意正整数。

对此情形，我们可以进而将稍为一般的下述情形归约至

[![原书图文，第 283 页](../../scans/p0308/b005.png)](../../scans/p0308/b005.png)

其中 <img class="inline-scan" src="../notation/p0308/expr-80befee66b6c29.png" alt="原书行内公式" width="637" height="89" style="width:7.800em;height:auto;vertical-align:-0.299em"> 为线性表达式的幂，<img class="inline-scan" src="../notation/p0308/expr-5686ccdd295a4e.png" alt="原书行内公式" width="255" height="83" style="width:3.122em;height:auto;vertical-align:-0.213em"> <img class="inline-scan" src="../notation/p0308/expr-6c791eaca2d672.png" alt="原书行内公式" width="289" height="81" style="width:3.539em;height:auto;vertical-align:-0.250em"> 或 <img class="inline-scan" src="../notation/p0308/expr-65f4d8c8da0597.png" alt="原书行内公式" width="896" height="86" style="width:10.971em;height:auto;vertical-align:-0.299em"> 为二次表达式的幂，<img class="inline-scan" src="../notation/p0308/expr-555dd425a55008.png" alt="原书行内公式" width="284" height="65" style="width:3.478em;height:auto;vertical-align:-0.017em"> 为二次型。一个二次型 <img class="inline-scan" src="../notation/p0308/expr-2c4641841830ca.png" alt="原书行内公式" width="678" height="68" style="width:9.460em;height:auto;vertical-align:-0.215em"> 称为正定的，如果对于所有实数 <img class="inline-scan" src="../../scans/p0308/i016.png" alt="原书行内记号" width="36" height="32" style="width:0.502em;height:auto;vertical-align:0.042em">，它取值为同号，即，如果方程

[![原书图文，第 283 页](../../scans/p0308/b006.png)](../../scans/p0308/b006.png)

<img class="inline-scan" src="../notation/p0308/m012.png" alt="原书行内记号" width="274" height="67" style="width:3.823em;height:auto;vertical-align:-0.215em"> 没有实根。为此，判别式 <img class="inline-scan" src="../notation/p0308/m013.png" alt="原书行内记号" width="231" height="55" style="width:3.380em;height:auto;vertical-align:-0.049em"> 为正数是充分必要的。这当然可以从根的显式公式 <img class="inline-scan" src="../notation/p0308/m014.png" alt="原书行内记号" width="612" height="91" style="width:7.897em;height:auto;vertical-align:-0.172em"> 得出。等价地，一个确定的二次表达式是指不能分解为两个实线性因子的表达式。

<a id="page-309"></a>

## 第 284 页

[原始扫描页](../../scans/p0309.png)

[![原书图文，第 284 页](../../scans/p0309/b001.png)](../../scans/p0309/b001.png)

表达式。如果 <img class="inline-scan" src="../notation/p0309/expr-26c618fee2db55.png" alt="原书行内公式" width="618" height="87" style="width:7.416em;height:auto;vertical-align:-0.257em"> 成立，则将 <img class="inline-scan" src="../notation/p0309/expr-35de7e3476d051.png" alt="原书行内公式" width="422" height="83" style="width:5.064em;height:auto;vertical-align:-0.245em"> 引入作为新变量。于是 <img class="inline-scan" src="../notation/p0309/expr-49afa894058a43.png" alt="原书行内公式" width="381" height="83" style="width:4.572em;height:auto;vertical-align:-0.197em"> 与 <img class="inline-scan" src="../notation/p0309/expr-637de4905e694c.png" alt="原书行内公式" width="510" height="84" style="width:6.120em;height:auto;vertical-align:-0.233em"> 也是线性函数 <img class="inline-scan" src="../../scans/p0309/i001.png" alt="原书行内记号" width="166" height="71" style="width:1.992em;height:auto;vertical-align:-0.084em">，每个分子 <img class="inline-scan" src="../../scans/p0309/i002.png" alt="原书行内记号" width="151" height="84" style="width:1.812em;height:auto;vertical-align:-0.252em"> 都变为同次数的多项式 <img class="inline-scan" src="../../scans/p0309/i003.png" alt="原书行内记号" width="143" height="85" style="width:1.716em;height:auto;vertical-align:-0.276em">，因此，

[![原书图文，第 284 页](../../scans/p0309/b002.png)](../../scans/p0309/b002.png)

在第二种情形下，我们写下

[![原书图文，第 284 页](../../scans/p0309/b003.png)](../../scans/p0309/b003.png)

既然我们假设该表达式为二次型且正定，<img class="inline-scan" src="../notation/p0309/m001.png" alt="原书行内记号" width="273" height="67" style="width:3.244em;height:auto;vertical-align:-0.029em"> 必须为正，<img class="inline-scan" src="../notation/p0309/m002.png" alt="原书行内记号" width="230" height="71" style="width:2.733em;height:auto;vertical-align:-0.124em"> 成立。通过引入新变量

[![原书图文，第 284 页](../../scans/p0309/b004.png)](../../scans/p0309/b004.png)

我们得到一个分母为 <img class="inline-scan" src="../../scans/p0309/i004.png" alt="原书行内记号" width="587" height="83" style="width:7.044em;height:auto;vertical-align:-0.240em"> 的积分。因此，为了积分那些分母为线性表达式幂或特定二次表达式幂的有理函数，只需能够积分以下类型的函数：

[![原书图文，第 284 页](../../scans/p0309/b005.png)](../../scans/p0309/b005.png)

事实上，我们将看到，甚至这些类型的函数也不必一般地处理，因为我们可以将每一个有理函数的积分归结为以下三种特殊形式的函数的积分，即 <img class="inline-scan" src="../../scans/p0309/i005.png" alt="原书行内记号" width="219" height="61" style="width:2.628em;height:auto;vertical-align:0.000em">。因此，我们现在考虑这三种表达式的积分。

[![原书图文，第 284 页](../../scans/p0309/b006.png)](../../scans/p0309/b006.png)

<img class="inline-scan" src="../../scans/p0309/i006.png" alt="原书行内记号" width="60" height="62" style="width:0.735em;height:auto;vertical-align:-0.037em"> 基本类型的积分

[![原书图文，第 284 页](../../scans/p0309/b007.png)](../../scans/p0309/b007.png)

第一类函数的积分，<img class="inline-scan" src="../notation/p0309/m003.png" alt="原书行内记号" width="149" height="75" style="width:1.788em;height:auto;vertical-align:-0.209em"> 立即给出表达式 <img class="inline-scan" src="../notation/p0309/m004.png" alt="原书行内记号" width="196" height="81" style="width:2.352em;height:auto;vertical-align:-0.269em">，若 <img class="inline-scan" src="../notation/p0309/m005.png" alt="原书行内记号" width="210" height="68" style="width:2.520em;height:auto;vertical-align:-0.137em">；若 <img class="inline-scan" src="../notation/p0309/m007.png" alt="原书行内记号" width="210" height="69" style="width:2.520em;height:auto;vertical-align:-0.149em">，则给出表达式 <img class="inline-scan" src="../notation/p0309/m006.png" alt="原书行内记号" width="500" height="78" style="width:6.000em;height:auto;vertical-align:-0.197em">；因此，在这两种情况下，积分仍是初等函数。第三类函数可通过引入新变量 <img class="inline-scan" src="../../scans/p0309/i008.png" alt="原书行内记号" width="382" height="73" style="width:4.584em;height:auto;vertical-align:-0.132em"> 而直接积分，由此可得 <img class="inline-scan" src="../notation/p0309/m008.png" alt="原书行内记号" width="363" height="66" style="width:4.356em;height:auto;vertical-align:-0.101em">，若 <img class="inline-scan" src="../notation/p0309/m009.png" alt="原书行内记号" width="211" height="69" style="width:2.532em;height:auto;vertical-align:-0.137em">

[![原书图文，第 284 页](../../scans/p0309/b008.png)](../../scans/p0309/b008.png)

如果 <img class="inline-scan" src="../notation/p0309/m010.png" alt="原书行内记号" width="210" height="62" style="width:2.520em;height:auto;vertical-align:-0.040em">

<a id="page-310"></a>

## 第 285 页

[原始扫描页](../../scans/p0310.png)

最后，为了计算积分

[![原书图文，第 285 页](../../scans/p0310/b001.png)](../../scans/p0310/b001.png)

其中 <img class="inline-scan" src="../notation/p0310/m001.png" alt="原书行内记号" width="40" height="40" style="width:0.511em;height:auto;vertical-align:-0.018em"> 取大于 1 的任意值，我们采用如下递归方法：

如果我们把

[![原书图文，第 285 页](../../scans/p0310/b002.png)](../../scans/p0310/b002.png)

从而

[![原书图文，第 285 页](../../scans/p0310/b003.png)](../../scans/p0310/b003.png)

我们可以利用公式 <img class="inline-scan" src="../notation/p0310/m002.png" alt="原书行内记号" width="126" height="72" style="width:1.602em;height:auto;vertical-align:-0.209em"> 在 [第 275 页](chapter-03.md#page-300) 上通过分部积分来变换等式右边，

[![原书图文，第 285 页](../../scans/p0310/b004.png)](../../scans/p0310/b004.png)

因此，正如我们刚才所发现的，

[![原书图文，第 285 页](../../scans/p0310/b005.png)](../../scans/p0310/b005.png)

因此，我们得到

[![原书图文，第 285 页](../../scans/p0310/b006.png)](../../scans/p0310/b006.png)

因此，积分 <img class="inline-scan" src="../../scans/p0310/i001.png" alt="原书行内记号" width="62" height="68" style="width:0.791em;height:auto;vertical-align:-0.166em"> 的计算便归结为积分 <img class="inline-scan" src="../../scans/p0310/i002.png" alt="原书行内记号" width="146" height="70" style="width:1.864em;height:auto;vertical-align:-0.204em"> 的计算。若 <img class="inline-scan" src="../notation/p0310/m004.png" alt="原书行内记号" width="339" height="62" style="width:4.328em;height:auto;vertical-align:-0.082em"> 成立，则对后一积分应用同样的过程，并继续下去，直至最后得到表达式

[![原书图文，第 285 页](../../scans/p0310/b007.png)](../../scans/p0310/b007.png)

因此我们看到，<img class="inline-scan" src="../notation/p0310/m005.png" alt="原书行内记号" width="376" height="84" style="width:4.800em;height:auto;vertical-align:-0.286em"> 可以显式地表示为有理函数与函数 <img class="inline-scan" src="../../scans/p0310/i008.png" alt="原书行内记号" width="298" height="49" style="width:3.804em;height:auto;vertical-align:-0.026em"> 的组合。顺便说一下，我们也可以直接对函数 <img class="inline-scan" src="../notation/p0310/m006.png" alt="原书行内记号" width="351" height="77" style="width:4.481em;height:auto;vertical-align:-0.222em"> 进行积分，利用代换 <img class="inline-scan" src="../notation/p0310/m007.png" alt="原书行内记号" width="333" height="62" style="width:4.251em;height:auto;vertical-align:-0.184em">，此时我们应当得到 <img class="inline-scan" src="../notation/p0310/m008.png" alt="原书行内记号" width="446" height="64" style="width:5.694em;height:auto;vertical-align:-0.044em"> 和 <img class="inline-scan" src="../notation/p0310/m009.png" alt="原书行内记号" width="635" height="78" style="width:8.106em;height:auto;vertical-align:-0.197em">，从而

[![原书图文，第 285 页](../../scans/p0310/b008.png)](../../scans/p0310/b008.png)

我们已经学过 <img class="inline-scan" src="../notation/p0310/m010.png" alt="原书行内记号" width="532" height="81" style="width:6.792em;height:auto;vertical-align:-0.324em"> 如何计算这个积分。

<img class="inline-scan" src="../notation/p0310/m011.png" alt="原书行内记号" width="22" height="32" style="width:0.311em;height:auto;vertical-align:0.235em"> 函数 <img class="inline-scan" src="../notation/p0310/m012.png" alt="原书行内记号" width="328" height="67" style="width:4.631em;height:auto;vertical-align:-0.202em"> 的积分可以同样计算；通过相应的递推方法，将其化为积分

[![原书图文，第 285 页](../../scans/p0310/b009.png)](../../scans/p0310/b009.png)

（或 <img class="inline-scan" src="../notation/p0310/m013.png" alt="原书行内记号" width="64" height="40" style="width:0.904em;height:auto;vertical-align:-0.033em"> 双曲余切 <img class="inline-scan" src="../notation/p0310/m014.png" alt="原书行内记号" width="78" height="65" style="width:1.101em;height:auto;vertical-align:-0.174em">）

<a id="page-311"></a>

## 第 286 页

[原始扫描页](../../scans/p0311.png)

[![原书图文，第 286 页](../../scans/p0311/b001.png)](../../scans/p0311/b001.png)

<img class="inline-scan" src="../notation/p0311/m001.png" alt="原书行内记号" width="57" height="44" style="width:0.720em;height:auto;vertical-align:-0.042em"> 部分分式 我们现在处于能够积分最一般的有理函数的地位。我们利用这样一个事实：每一个这样的函数都可以表示为所谓 <img class="inline-scan" src="../../scans/p0311/i001.png" alt="原书行内记号" width="572" height="84" style="width:6.664em;height:auto;vertical-align:-0.268em"> 之和，即表示为一个多项式与有限个有理函数之和，其中每一个有理函数的分母要么是线性表达式的幂，分子为常数；要么是分母为确定的二次表达式的幂，分子为线性函数。如果分子的次数 <img class="inline-scan" src="../../scans/p0311/i002.png" alt="原书行内记号" width="149" height="79" style="width:1.736em;height:auto;vertical-align:-0.198em"> 小于分母的次数 <img class="inline-scan" src="../../scans/p0311/i003.png" alt="原书行内记号" width="165" height="84" style="width:1.922em;height:auto;vertical-align:-0.256em">，则该多项式不出现。我们已知如何对每一个部分分式进行积分。因为根据 [第 284 页](chapter-03.md#page-309)，分母

[![原书图文，第 286 页](../../scans/p0311/b002.png)](../../scans/p0311/b002.png)

可以化归为特殊形式 <img class="inline-scan" src="../notation/p0311/expr-abf70f96353b05.png" alt="原书行内公式" width="77" height="56" style="width:0.897em;height:auto;vertical-align:-0.004em"> 和 <img class="inline-scan" src="../notation/p0311/expr-a5bd8f2ea07d5a.png" alt="原书行内公式" width="346" height="81" style="width:4.031em;height:auto;vertical-align:-0.225em"> 之一，此时该分式是基本类型在区间上积分的线性组合。

[![原书图文，第 286 页](../../scans/p0311/b003.png)](../../scans/p0311/b003.png)

我们将不给出关于这种分解为部分分式可能性的通性证明。我们仅将定理的表述弄得让读者能够理解，并通过实例展示如何在典型情况下进行部分分式分解。实际上，只处理相对简单的函数，否则计算会变得过于繁琐。

正如初等代数所熟知的，每一个实系数多项式 <img class="inline-scan" src="../notation/p0311/m002.png" alt="原书行内记号" width="142" height="89" style="width:1.654em;height:auto;vertical-align:-0.283em"> 都可以写成 <img class="inline-scan" src="../notation/p0311/m003.png" alt="原书行内记号" width="198" height="70" style="width:2.307em;height:auto;vertical-align:-0.074em"> 的形式。

[![原书图文，第 286 页](../../scans/p0311/b004.png)](../../scans/p0311/b004.png)

这里，各不相同的数 α₁，<img class="inline-scan" src="../notation/p0311/m004.png" alt="原书行内记号" width="223" height="57" style="width:2.598em;height:auto;vertical-align:-0.214em"> 是方程 <img class="inline-scan" src="../../scans/p0311/i009.png" alt="原书行内记号" width="330" height="85" style="width:3.845em;height:auto;vertical-align:-0.291em"> 的实根，正整数 <img class="inline-scan" src="../../scans/p0311/i010.png" alt="原书行内记号" width="296" height="78" style="width:3.449em;height:auto;vertical-align:-0.198em"> 表示这些根的重数

[![原书图文，第 286 页](../../scans/p0311/b005.png)](../../scans/p0311/b005.png)

这些根；因子 <img class="inline-scan" src="../notation/p0311/expr-f20f360a359225.png" alt="原书行内公式" width="534" height="88" style="width:6.221em;height:auto;vertical-align:-0.296em"> 表示确定的二次表达式，其中任意两个不相同，且具有共轭复根，而正整数 <img class="inline-scan" src="../../scans/p0311/i011.png" alt="原书行内记号" width="315" height="58" style="width:3.670em;height:auto;vertical-align:-0.210em"> 给出这些表达式的重数。

[![原书图文，第 286 页](../../scans/p0311/b006.png)](../../scans/p0311/b006.png)

我们假设分母是以这种形式给出的，或者我们通过计算实根和虚根将其化为这种形式。让我们进一步假设分子 <img class="inline-scan" src="../notation/p0311/m005.png" alt="原书行内记号" width="152" height="81" style="width:1.771em;height:auto;vertical-align:-0.215em"> 的次数低于分母 <img class="inline-scan" src="../../scans/p0311/i013.png" alt="原书行内记号" width="404" height="85" style="width:4.707em;height:auto;vertical-align:-0.268em"> 的次数。那么，关于部分分式分解的定理可以表述如下：对于每一个

[![原书图文，第 286 页](../../scans/p0311/b007.png)](../../scans/p0311/b007.png)

<img class="inline-scan" src="../../scans/p0311/i014.png" alt="原书行内记号" width="18" height="29" style="width:0.254em;height:auto;vertical-align:0.268em"> 所谓代数基本定理的实际证明并不属于代数范畴。它最简便地借助于复变函数论的方法来实现。

<a id="page-312"></a>

## 第 287 页

[原始扫描页](../../scans/p0312.png)

[![原书图文，第 287 页](../../scans/p0312/b001.png)](../../scans/p0312/b001.png)

因子 <img class="inline-scan" src="../notation/p0312/m001.png" alt="原书行内记号" width="315" height="84" style="width:3.670em;height:auto;vertical-align:-0.214em">，其中 <img class="inline-scan" src="../notation/p0312/m002.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:-0.005em"> 是重数为 <img class="inline-scan" src="../notation/p0312/m003.png" alt="原书行内记号" width="42" height="78" style="width:0.489em;height:auto;vertical-align:-0.168em"> 的实根之一，可以确定如下形式的表达式

[![原书图文，第 287 页](../../scans/p0312/b002.png)](../../scans/p0312/b002.png)

并且对于我们乘积中每一个被提升为 <img class="inline-scan" src="../../scans/p0312/i001.png" alt="原书行内记号" width="32" height="40" style="width:0.373em;height:auto;vertical-align:0.000em"> 次幂的二次因子 <a class="formula-context" data-focus="0.45885,0.76347,0.75780,0.99916" href="../../scans/p0312/b002.png" aria-label="在原书图中定位此式">见原式</a>，我们可以确定一个表达式，

[![原书图文，第 287 页](../../scans/p0312/b003.png)](../../scans/p0312/b003.png)

以这种方式，使得 <img class="inline-scan" src="../../scans/p0312/i002.png" alt="原书行内记号" width="617" height="88" style="width:7.188em;height:auto;vertical-align:-0.280em"> 是这些表达式的总和，而 <img class="inline-scan" src="../notation/p0312/m004.png" alt="原书行内记号" width="396" height="87" style="width:4.614em;height:auto;vertical-align:-0.260em"> 为常数。换言之，商 <img class="inline-scan" src="../../scans/p0312/i004.png" alt="原书行内记号" width="314" height="86" style="width:3.658em;height:auto;vertical-align:-0.233em"> 可表示为若干分式之和，其中每一个分式均属于 <img class="inline-scan" src="../notation/p0312/m005.png" alt="原书行内记号" width="255" height="66" style="width:2.971em;height:auto;vertical-align:-0.040em"> 所列类型中的某一种。在特定情况下，通过直接观察即可进行部分分式分解。如果，对于 <img class="inline-scan" src="../notation/p0312/m006.png" alt="原书行内记号" width="794" height="87" style="width:10.977em;height:auto;vertical-align:-0.337em">，我们立刻看到

[![原书图文，第 287 页](../../scans/p0312/b004.png)](../../scans/p0312/b004.png)

从而

[![原书图文，第 287 页](../../scans/p0312/b005.png)](../../scans/p0312/b005.png)

<img class="inline-scan" src="../../scans/p0312/i006.png" alt="原书行内记号" width="19" height="29" style="width:0.265em;height:auto;vertical-align:0.293em">我们给出一种方法的简要概述，该方法可以在不借助复变函数论的情况下，证明这种分解为部分分数的可能性，前提是 <img class="inline-scan" src="../notation/p0312/expr-be03dd8eff5b85.png" alt="原书行内公式" width="127" height="73" style="width:1.772em;height:auto;vertical-align:-0.312em"> 能够完全分解为一次因式之积。如果 <a class="formula-context" data-focus="0.90182,0.00000,0.98623,0.08157" href="../../scans/p0312/b006.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0312/m007.png" alt="原书行内记号" width="370" height="67" style="width:5.550em;height:auto;vertical-align:-0.201em"> 且 <img class="inline-scan" src="../notation/p0312/m008.png" alt="原书行内记号" width="282" height="67" style="width:4.230em;height:auto;vertical-align:-0.201em">，则在方程的右端

[![原书图文，第 287 页](../../scans/p0312/b006.png)](../../scans/p0312/b006.png)

显然，分子在<img class="inline-scan" src="../notation/p0312/expr-5193f81e2bf1f4.png" alt="原书行内公式" width="208" height="49" style="width:2.902em;height:auto;vertical-align:-0.200em">因此，它呈如下形式：<img class="inline-scan" src="../notation/p0312/m009.png" alt="原书行内记号" width="873" height="74" style="width:13.095em;height:auto;vertical-align:-0.321em">也是多项式，整数<img class="inline-scan" src="../notation/p0312/m010.png" alt="原书行内记号" width="649" height="75" style="width:9.735em;height:auto;vertical-align:-0.366em"><img class="inline-scan" src="../notation/p0312/m011.png" alt="原书行内记号" width="673" height="77" style="width:9.391em;height:auto;vertical-align:-0.299em">这使我们得以继续这一过程，我们可以不断降低幂的指数。

[![原书图文，第 287 页](../../scans/p0312/b007.png)](../../scans/p0312/b007.png)

<img class="inline-scan" src="../notation/p0312/m012.png" alt="原书行内记号" width="229" height="66" style="width:3.435em;height:auto;vertical-align:-0.170em"> 出现在分母中，直到最终不再留下这样的因子。对剩余的分数，我们针对 <img class="inline-scan" src="../../scans/p0312/i007.png" alt="原书行内记号" width="142" height="71" style="width:1.981em;height:auto;vertical-align:-0.321em"> 的另一个根重复上述过程，并对 <img class="inline-scan" src="../../scans/p0312/i008.png" alt="原书行内记号" width="198" height="70" style="width:2.763em;height:auto;vertical-align:-0.265em"> 的每一个不同因子执行此操作。不仅对实根，也对复根进行此操作，并通过合并共轭复分数，最终得到部分分式的完全分解。

<a id="page-313"></a>

## 第 288 页

[原始扫描页](../../scans/p0313.png)

[![原书图文，第 288 页](../../scans/p0313/b001.png)](../../scans/p0313/b001.png)

更一般地，如果 <img class="inline-scan" src="../notation/p0313/m001.png" alt="原书行内记号" width="759" height="82" style="width:9.108em;height:auto;vertical-align:-0.280em">，即如果 <img class="inline-scan" src="../notation/p0313/m002.png" alt="原书行内记号" width="140" height="81" style="width:1.680em;height:auto;vertical-align:-0.304em"> 是一个具有两个实根 <img class="inline-scan" src="../notation/p0313/m003.png" alt="原书行内记号" width="38" height="35" style="width:0.456em;height:auto;vertical-align:0.008em"> 和 <img class="inline-scan" src="../notation/p0313/m004.png" alt="原书行内记号" width="59" height="70" style="width:0.708em;height:auto;vertical-align:-0.196em"> 的非定二次型，那么我们有

[![原书图文，第 288 页](../../scans/p0313/b002.png)](../../scans/p0313/b002.png)

从而

[![原书图文，第 288 页](../../scans/p0313/b003.png)](../../scans/p0313/b003.png)

<img class="inline-scan" src="../../scans/p0313/i002.png" alt="原书行内记号" width="61" height="60" style="width:0.771em;height:auto;vertical-align:-0.025em"> 部分分式分解的例子。

待定系数法

[![原书图文，第 288 页](../../scans/p0313/b004.png)](../../scans/p0313/b004.png)

若 <img class="inline-scan" src="../notation/p0313/m005.png" alt="原书行内记号" width="1336" height="87" style="width:13.416em;height:auto;vertical-align:-0.255em">，且 <img class="inline-scan" src="../notation/p0313/m006.png" alt="原书行内记号" width="271" height="74" style="width:2.721em;height:auto;vertical-align:-0.235em"> 时 <img class="inline-scan" src="../notation/p0313/m007.png" alt="原书行内记号" width="215" height="77" style="width:2.159em;height:auto;vertical-align:-0.175em">，即方程 <img class="inline-scan" src="../notation/p0313/m008.png" alt="原书行内记号" width="313" height="86" style="width:3.756em;height:auto;vertical-align:-0.305em"> 仅有单重实根，且 <img class="inline-scan" src="../notation/p0313/m009.png" alt="原书行内记号" width="152" height="80" style="width:1.824em;height:auto;vertical-align:-0.233em"> 为任意 <img class="inline-scan" src="../notation/p0313/expr-9a6ae24c260c49.png" alt="原书行内公式" width="133" height="69" style="width:1.596em;height:auto;vertical-align:-0.197em"> 次多项式，则部分分式展开具有简单形式。

[![原书图文，第 288 页](../../scans/p0313/b005.png)](../../scans/p0313/b005.png)

我们得到系数 <img class="inline-scan" src="../notation/p0313/m010.png" alt="原书行内记号" width="203" height="59" style="width:2.436em;height:auto;vertical-align:-0.221em"> ... 的显式表达式，前提是

[![原书图文，第 288 页](../../scans/p0313/b006.png)](../../scans/p0313/b006.png)

将此方程两边同时乘以 <img class="inline-scan" src="../notation/p0313/m011.png" alt="原书行内记号" width="315" height="80" style="width:3.780em;height:auto;vertical-align:-0.221em">，消去分子和分母中的公因子 <img class="inline-scan" src="../notation/p0313/m012.png" alt="原书行内记号" width="294" height="81" style="width:3.528em;height:auto;vertical-align:-0.221em">，并将 <img class="inline-scan" src="../../scans/p0313/i004.png" alt="原书行内记号" width="259" height="57" style="width:3.108em;height:auto;vertical-align:-0.204em"> 代入，于是得到

[![原书图文，第 288 页](../../scans/p0313/b007.png)](../../scans/p0313/b007.png)

读者将从积的求导法则中观察到，等式右边的分母是 <img class="inline-scan" src="../../scans/p0313/i005.png" alt="原书行内记号" width="218" height="87" style="width:2.616em;height:auto;vertical-align:-0.288em">，即函数 <img class="inline-scan" src="../notation/p0313/m013.png" alt="原书行内记号" width="141" height="84" style="width:1.692em;height:auto;vertical-align:-0.257em"> 在点 <img class="inline-scan" src="../notation/p0313/m014.png" alt="原书行内记号" width="260" height="59" style="width:3.120em;height:auto;vertical-align:-0.209em"> 处的导数。类似地，对于 <img class="inline-scan" src="../notation/p0313/m015.png" alt="原书行内记号" width="219" height="62" style="width:2.628em;height:auto;vertical-align:-0.245em"> 的公式……，由此得到的显式部分分式展开。

[![原书图文，第 288 页](../../scans/p0313/b008.png)](../../scans/p0313/b008.png)

作为分母的一个典型例子<img class="inline-scan" src="../../scans/p0313/i009.png" alt="原书行内记号" width="140" height="80" style="width:1.680em;height:auto;vertical-align:-0.264em">对于具有重根的情况，我们考虑函数<img class="inline-scan" src="../notation/p0313/m016.png" alt="原书行内记号" width="427" height="77" style="width:5.124em;height:auto;vertical-align:-0.197em">它具有一个表示

[![原书图文，第 288 页](../../scans/p0313/b009.png)](../../scans/p0313/b009.png)

依照 [第 287 页](chapter-03.md#page-312)，若将此方程两边同乘以 <img class="inline-scan" src="../notation/p0313/m017.png" alt="原书行内记号" width="333" height="75" style="width:4.593em;height:auto;vertical-align:-0.199em">，则得方程

[![原书图文，第 288 页](../../scans/p0313/b010.png)](../../scans/p0313/b010.png)

<a id="page-314"></a>

## 第 289 页

[原始扫描页](../../scans/p0314.png)

对所有 <img class="inline-scan" src="../../scans/p0314/i001.png" alt="原书行内记号" width="57" height="48" style="width:0.735em;height:auto;vertical-align:-0.168em"> 的值均成立，由此我们必须确定系数 <img class="inline-scan" src="../../scans/p0314/i002.png" alt="原书行内记号" width="138" height="68" style="width:1.781em;height:auto;vertical-align:-0.194em"> <img class="inline-scan" src="../../scans/p0314/i003.png" alt="原书行内记号" width="50" height="37" style="width:0.645em;height:auto;vertical-align:-0.013em">。此条件除非多项式的所有系数

[![原书图文，第 289 页](../../scans/p0314/b001.png)](../../scans/p0314/b001.png)

<img class="inline-scan" src="../notation/p0314/expr-83fccbbcd03009.png" alt="原书行内公式" width="998" height="77" style="width:12.877em;height:auto;vertical-align:-0.212em"> 为零；即，我们必须有 <a class="formula-context" data-focus="0.87676,0.00000,0.99014,0.50395" href="../../scans/p0314/b001.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0314/m001.png" alt="原书行内记号" width="650" height="61" style="width:8.193em;height:auto;vertical-align:-0.093em"> 或 <img class="inline-scan" src="../notation/p0314/m002.png" alt="原书行内记号" width="885" height="71" style="width:11.155em;height:auto;vertical-align:-0.169em">。因此我们得到分解，从而，<a class="formula-context" data-focus="0.23352,0.38570,0.26041,0.56056" href="../../scans/p0314/b002.png" aria-label="在原书图中定位此式">见原式</a>

[![原书图文，第 289 页](../../scans/p0314/b002.png)](../../scans/p0314/b002.png)

接下来，我们将分母含有复根的函数 <img class="inline-scan" src="../../scans/p0314/i004.png" alt="原书行内记号" width="408" height="74" style="width:5.265em;height:auto;vertical-align:-0.181em"> 按照方程进行分解

[![原书图文，第 289 页](../../scans/p0314/b003.png)](../../scans/p0314/b003.png)

对于系数，我们得到 <a class="formula-context" data-focus="0.48828,0.42919,0.87317,0.58524" href="../../scans/p0314/b003.png" aria-label="在原书图中定位此式">见原式</a>，因此

[![原书图文，第 289 页](../../scans/p0314/b004.png)](../../scans/p0314/b004.png)

作为第三个例子，我们考虑函数 <img class="inline-scan" src="../notation/p0314/m003.png" alt="原书行内记号" width="349" height="78" style="width:4.503em;height:auto;vertical-align:-0.212em">，其积分即使在莱布尼茨时代也是一个挑战。我们可以将分母表示为两个二次 <img class="inline-scan" src="../notation/p0314/m004.png" alt="原书行内记号" width="279" height="65" style="width:3.600em;height:auto;vertical-align:-0.056em"> 的乘积。

[![原书图文，第 289 页](../../scans/p0314/b005.png)](../../scans/p0314/b005.png)

因此，我们知道，部分分式分解将具有如下形式：

[![原书图文，第 289 页](../../scans/p0314/b006.png)](../../scans/p0314/b006.png)

为了确定系数 <img class="inline-scan" src="../notation/p0314/m005.png" alt="原书行内记号" width="305" height="70" style="width:3.935em;height:auto;vertical-align:-0.173em">，我们使用方程 1。<img class="inline-scan" src="../notation/p0314/expr-bffdce2075d043.png" alt="原书行内公式" width="198" height="64" style="width:2.731em;height:auto;vertical-align:-0.102em"> 分解为实二次因式，对应于分解为共轭复线性因式，其中是 <a class="formula-context" data-focus="0.35228,0.92845,0.39693,0.99073" href="../../scans/p0314/b006.png" aria-label="在原书图中定位此式">见原式</a> 的第八个根且是 <img class="inline-scan" src="../notation/p0314/expr-071a6aff1fb162.png" alt="原书行内公式" width="89" height="52" style="width:1.228em;height:auto;vertical-align:-0.032em"> 的第四个根（参见 [第 105 页](chapter-01.md#page-130)）。

<a id="page-315"></a>

## 第 290 页

[原始扫描页](../../scans/p0315.png)

由这些值满足

[![原书图文，第 290 页](../../scans/p0315/b001.png)](../../scans/p0315/b001.png)

因此，我们有

[![原书图文，第 290 页](../../scans/p0315/b002.png)](../../scans/p0315/b002.png)

并且，应用 [第 284 页](chapter-03.md#page-309)， 中给出的方法，我们得到

[![原书图文，第 290 页](../../scans/p0315/b003.png)](../../scans/p0315/b003.png)

这可以通过求导来轻易验证。

前述实例阐明了一种有理函数 <img class="inline-scan" src="../../scans/p0315/i002.png" alt="原书行内记号" width="313" height="81" style="width:3.913em;height:auto;vertical-align:-0.313em"> 积分的一般方法。我们首先进行分拆，并将问题归结为 J 的次数小于 <img class="inline-scan" src="../../scans/p0315/i004.png" alt="原书行内记号" width="65" height="60" style="width:0.813em;height:auto;vertical-align:-0.288em"> 的次数的情形。我们将 <img class="inline-scan" src="../../scans/p0315/i005.png" alt="原书行内记号" width="139" height="79" style="width:1.738em;height:auto;vertical-align:-0.288em"> 分解为一次因式和确定的二次因式的乘积，并将这些因式的乘积写成这些因式的幂的形式。我们写出 <img class="inline-scan" src="../notation/p0315/m001.png" alt="原书行内记号" width="108" height="82" style="width:1.350em;height:auto;vertical-align:-0.279em"> 的适当部分分式表示，其中待定系数为 <img class="inline-scan" src="../notation/p0315/m002.png" alt="原书行内记号" width="214" height="71" style="width:2.675em;height:auto;vertical-align:-0.179em">。用 <img class="inline-scan" src="../notation/p0315/m003.png" alt="原书行内记号" width="140" height="82" style="width:1.750em;height:auto;vertical-align:-0.304em"> 乘上式，并将所得多项式恒等式中同次幂的系数进行比较，我们得到一个关于未知系数的线性方程组；如果部分分式展开的形式确实正确，那么该方程组应当恰好足以确定这些系数。此时，我们已准备好对所得的每一个部分 <img class="inline-scan" src="../../scans/p0315/i017.png" alt="原书行内记号" width="392" height="83" style="width:4.900em;height:auto;vertical-align:-0.338em"> 应用前述规则进行积分。

### 3.13 其他几类函数的积分 {#chapter-03-s18}

a. 关于圆和双曲线的有理表示<sup>1</sup>的初步说明

其他一些函数类的积分也能化为有理函数的积分。为理解这种化简，我们先说明三角函数和双曲函数的几个基本事实。若令 t = tan(x/2)，由初等三角学可得以下简单公式：

[![原书图文，第 290 页](../../scans/p0315/b004.png)](../../scans/p0315/b004.png)

<img class="inline-scan" src="../notation/p0315/m004.png" alt="原书行内记号" width="22" height="31" style="width:0.307em;height:auto;vertical-align:0.261em"> 有时称为“统一化”。

<a id="page-316"></a>

## 第 291 页

[原始扫描页](../../scans/p0316.png)

确实，从

[![原书图文，第 291 页](../../scans/p0316/b001.png)](../../scans/p0316/b001.png)

并且，从基本公式

[![原书图文，第 291 页](../../scans/p0316/b002.png)](../../scans/p0316/b002.png)

我们得到这些方程。它们表明 <img class="inline-scan" src="../notation/p0316/m001.png" alt="原书行内记号" width="164" height="65" style="width:1.968em;height:auto;vertical-align:-0.041em"> 和 <img class="inline-scan" src="../notation/p0316/m002.png" alt="原书行内记号" width="181" height="46" style="width:2.172em;height:auto;vertical-align:-0.041em"> 均可用数量 <img class="inline-scan" src="../../scans/p0316/i002.png" alt="原书行内记号" width="413" height="82" style="width:5.109em;height:auto;vertical-align:-0.235em"> 有理地表示。对它们求导，我们有

[![原书图文，第 291 页](../../scans/p0316/b003.png)](../../scans/p0316/b003.png)

从而

[![原书图文，第 291 页](../../scans/p0316/b004.png)](../../scans/p0316/b004.png)

因此，导数 <img class="inline-scan" src="../notation/p0316/m003.png" alt="原书行内记号" width="177" height="84" style="width:2.124em;height:auto;vertical-align:-0.221em"> 也是关于 <img class="inline-scan" src="../notation/p0316/m004.png" alt="原书行内记号" width="47" height="55" style="width:0.564em;height:auto;vertical-align:-0.041em"> <img class="inline-scan" src="../../scans/p0316/i003.png" alt="原书行内记号" width="160" height="57" style="width:1.920em;height:auto;vertical-align:-0.012em"> 的有理表达式；我们公式的几何表示及其几何意义如图 <img class="inline-scan" src="../../scans/p0316/i004.png" alt="原书行内记号" width="154" height="56" style="width:1.848em;height:auto;vertical-align:0.000em"> 所示。此处展示了位于 <img class="inline-scan" src="../notation/p0316/m006.png" alt="原书行内记号" width="294" height="80" style="width:3.528em;height:auto;vertical-align:-0.280em"> 平面上的圆 <img class="inline-scan" src="../notation/p0316/m005.png" alt="原书行内记号" width="385" height="68" style="width:4.620em;height:auto;vertical-align:-0.064em">。如果 <img class="inline-scan" src="../../scans/p0316/i006.png" alt="原书行内记号" width="40" height="35" style="width:0.480em;height:auto;vertical-align:0.036em"> 表示图中 <img class="inline-scan" src="../../scans/p0316/i007.png" alt="原书行内记号" width="154" height="55" style="width:1.848em;height:auto;vertical-align:-0.012em"> 的角，那么 <img class="inline-scan" src="../notation/p0316/m007.png" alt="原书行内记号" width="318" height="43" style="width:3.816em;height:auto;vertical-align:-0.041em"> 和 <img class="inline-scan" src="../notation/p0316/m008.png" alt="原书行内记号" width="320" height="60" style="width:3.840em;height:auto;vertical-align:-0.041em">

[![原书图文，第 291 页](../../scans/p0316/b005.png)](../../scans/p0316/b005.png)

图 3.28 所示，顶点在点 <img class="inline-scan" src="../notation/p0316/m010.png" alt="原书行内记号" width="498" height="69" style="width:5.976em;height:auto;vertical-align:-0.173em"> 处的角 <img class="inline-scan" src="../notation/p0316/m009.png" alt="原书行内记号" width="154" height="58" style="width:1.848em;height:auto;vertical-align:-0.041em"> 等于 <img class="inline-scan" src="../notation/p0316/m011.png" alt="原书行内记号" width="122" height="75" style="width:1.464em;height:auto;vertical-align:-0.221em">。三角函数的参数表示。

<a id="page-317"></a>

## 第 292 页

[原始扫描页](../../scans/p0317.png)

一个初等几何定理，我们可以从中读出几何的

[![原书图文，第 292 页](../../scans/p0317/b001.png)](../../scans/p0317/b001.png)

参数 <img class="inline-scan" src="../notation/p0317/m001.png" alt="原书行内记号" width="25" height="47" style="width:0.313em;height:auto;vertical-align:-0.018em"> 的意义如图；<img class="inline-scan" src="../notation/p0317/m002.png" alt="原书行内记号" width="571" height="81" style="width:7.138em;height:auto;vertical-align:-0.268em"> 处 <img class="inline-scan" src="../notation/p0317/m003.png" alt="原书行内记号" width="54" height="55" style="width:0.675em;height:auto;vertical-align:-0.068em"> 为点 <img class="inline-scan" src="../../scans/p0317/i002.png" alt="原书行内记号" width="52" height="53" style="width:0.650em;height:auto;vertical-align:-0.013em"> 在 <img class="inline-scan" src="../../scans/p0317/i001.png" alt="原书行内记号" width="48" height="55" style="width:0.600em;height:auto;vertical-align:-0.013em"> 上向 <img class="inline-scan" src="../../scans/p0317/i003.png" alt="原书行内记号" width="203" height="58" style="width:2.538em;height:auto;vertical-align:-0.088em"> 的“投影”。如果点 <img class="inline-scan" src="../notation/p0317/m004.png" alt="原书行内记号" width="55" height="55" style="width:0.688em;height:auto;vertical-align:0.007em"> 从 <img class="inline-scan" src="../../scans/p0317/i005.png" alt="原书行内记号" width="47" height="54" style="width:0.588em;height:auto;vertical-align:0.000em"> 出发并沿正向绕行一周，即当 <img class="inline-scan" src="../../scans/p0317/i006.png" alt="原书行内记号" width="40" height="35" style="width:0.500em;height:auto;vertical-align:0.063em"> 遍历从 <img class="inline-scan" src="../notation/p0317/m005.png" alt="原书行内记号" width="101" height="31" style="width:1.263em;height:auto;vertical-align:0.008em"> 到 <img class="inline-scan" src="../notation/p0317/m006.png" alt="原书行内记号" width="117" height="60" style="width:1.463em;height:auto;vertical-align:-0.179em"> 的区间时，量 <img class="inline-scan" src="../../scans/p0317/i008.png" alt="原书行内记号" width="22" height="45" style="width:0.275em;height:auto;vertical-align:-0.050em"> 将恰好一次遍历从 <img class="inline-scan" src="../notation/p0317/m007.png" alt="原书行内记号" width="131" height="54" style="width:1.638em;height:auto;vertical-align:-0.093em"> 到 <img class="inline-scan" src="../notation/p0317/m008.png" alt="原书行内记号" width="131" height="54" style="width:1.638em;height:auto;vertical-align:-0.118em"> 的全部数值范围。（注意，点 <img class="inline-scan" src="../../scans/p0317/i010.png" alt="原书行内记号" width="47" height="55" style="width:0.588em;height:auto;vertical-align:0.000em"> 本身对应于 <img class="inline-scan" src="../../scans/p0317/i011.png" alt="原书行内记号" width="332" height="68" style="width:4.150em;height:auto;vertical-align:-0.163em">）这里给出了圆 <img class="inline-scan" src="../notation/p0317/m009.png" alt="原书行内记号" width="163" height="70" style="width:2.038em;height:auto;vertical-align:-0.179em"> 上一般点 <img class="inline-scan" src="../notation/p0317/m010.png" alt="原书行内记号" width="384" height="69" style="width:4.800em;height:auto;vertical-align:-0.104em"> 的表示，该表示基于有理数

[![原书图文，第 292 页](../../scans/p0317/b002.png)](../../scans/p0317/b002.png)

是参数 t 的有理函数 u = (1 − t²)/(1 + t²) 和 v = 2t/(1 + t²)。这些公式定义了一个从 t 轴 到 u,v 平面 内的圆的有理映射（它相当于把第 21 页所述的球面球极投影降到二维时得到的映射）。圆的这一有理表示显然基于如下恒等式：

[![原书图文，第 292 页](../../scans/p0317/b003.png)](../../scans/p0317/b003.png)

有趣的是，这个公式在数论中也具有重要意义，因为

[![原书图文，第 292 页](../../scans/p0317/b004.png)](../../scans/p0317/b004.png)

为每个整数 <img class="inline-scan" src="../notation/p0317/m014.png" alt="原书行内记号" width="25" height="47" style="width:0.313em;height:auto;vertical-align:-0.017em"> 生成满足恒等式 <img class="inline-scan" src="../../scans/p0317/i020.png" alt="原书行内记号" width="437" height="73" style="width:5.463em;height:auto;vertical-align:-0.150em"> 的毕达哥拉斯整数 <img class="inline-scan" src="../notation/p0317/m015.png" alt="原书行内记号" width="653" height="77" style="width:8.163em;height:auto;vertical-align:-0.204em"> 和 <img class="inline-scan" src="../../scans/p0317/i019.png" alt="原书行内记号" width="343" height="85" style="width:4.288em;height:auto;vertical-align:-0.300em">，即确定一个三边可公度的直角三角形。因此，<img class="inline-scan" src="../notation/p0317/m016.png" alt="原书行内记号" width="178" height="57" style="width:2.225em;height:auto;vertical-align:-0.043em"> 引出了众所周知的

[![原书图文，第 292 页](../../scans/p0317/b005.png)](../../scans/p0317/b005.png)

对于 <img class="inline-scan" src="../notation/p0317/m017.png" alt="原书行内记号" width="688" height="71" style="width:8.600em;height:auto;vertical-align:-0.180em"> 的三重 <img class="inline-scan" src="../notation/p0317/m018.png" alt="原书行内记号" width="178" height="56" style="width:2.225em;height:auto;vertical-align:-0.030em">，我们得到 <img class="inline-scan" src="../notation/p0317/m019.png" alt="原书行内记号" width="758" height="71" style="width:9.475em;height:auto;vertical-align:-0.193em"> 等等。

值得注意的是，而且绝非偶然，同一个代数恒等式在闭形式积分、几何和数论等截然不同的领域中都具有重要性。以这种方式联系不同的领域是现代数学的典型趋势，尽管我们这一特定例子可追溯至古代。

同样，我们可以表示双曲函数

[![原书图文，第 292 页](../../scans/p0317/b006.png)](../../scans/p0317/b006.png)

并作为第三个量的有理函数，<img class="inline-scan" src="../notation/p0317/expr-1d16a0bd8c5691.png" alt="原书行内公式" width="725" height="81" style="width:9.044em;height:auto;vertical-align:-0.230em">。最明显的方法是设定 <img class="inline-scan" src="../notation/p0317/m020.png" alt="原书行内记号" width="253" height="73" style="width:3.163em;height:auto;vertical-align:-0.205em">，使得我们得到 <img class="inline-scan" src="../notation/p0317/m021.png" alt="原书行内记号" width="209" height="64" style="width:2.613em;height:auto;vertical-align:-0.030em"> 和 <img class="inline-scan" src="../notation/p0317/m022.png" alt="原书行内记号" width="242" height="64" style="width:3.025em;height:auto;vertical-align:-0.030em"> 的有理表达式。此处同样 <img class="inline-scan" src="../../scans/p0317/i026.png" alt="原书行内记号" width="428" height="83" style="width:5.350em;height:auto;vertical-align:-0.250em"> 关于 <img class="inline-scan" src="../../scans/p0317/i027.png" alt="原书行内记号" width="58" height="37" style="width:0.725em;height:auto;vertical-align:-0.013em"> 是有理函数。然而，通过引入量 <img class="inline-scan" src="../../scans/p0317/i028.png" alt="原书行内记号" width="118" height="49" style="width:1.475em;height:auto;vertical-align:0.025em"> <a class="formula-context" data-focus="0.01028,0.01034,0.42203,0.20456" href="../../scans/p0317/b007.png" aria-label="在原书图中定位此式">见原式</a>，我们获得与三角函数更密切的类比，随后我们得到公式

[![原书图文，第 292 页](../../scans/p0317/b007.png)](../../scans/p0317/b007.png)

通过对 <a class="formula-context" data-focus="0.27045,0.79254,0.46879,0.99088" href="../../scans/p0317/b007.png" aria-label="在原书图中定位此式">见原式</a> 求导，我们得到如下结果：如同在 [第 291 页](chapter-03.md#page-316)； 的 <a class="formula-context" data-focus="0.72665,0.79254,0.83729,0.99088" href="../../scans/p0317/b007.png" aria-label="在原书图中定位此式">见原式</a> 中所述，该有理表达式

[![原书图文，第 292 页](../../scans/p0317/b008.png)](../../scans/p0317/b008.png)

<a id="page-318"></a>

## 第 293 页

[原始扫描页](../../scans/p0318.png)

[![原书图文，第 293 页](../../scans/p0318/b001.png)](../../scans/p0318/b001.png)

图 3.29　双曲函数的参数表示。

对于导数 <img class="inline-scan" src="../../scans/p0318/i001.png" alt="原书行内记号" width="196" height="82" style="width:2.352em;height:auto;vertical-align:-0.216em">，此处变量 <img class="inline-scan" src="../../scans/p0318/i002.png" alt="原书行内记号" width="23" height="50" style="width:0.276em;height:auto;vertical-align:-0.024em"> 的几何意义与它在三角函数中的意义相似，这一点从图 <img class="inline-scan" src="../../scans/p0318/i003.png" alt="原书行内记号" width="163" height="61" style="width:1.956em;height:auto;vertical-align:0.000em"> 中即可一目了然。这里给出了双曲线 <a class="formula-context" data-focus="0.82311,0.00000,0.99275,0.33503" href="../../scans/p0318/b002.png" aria-label="在原书图中定位此式">见原式</a> 的有理表示。

[![原书图文，第 293 页](../../scans/p0318/b002.png)](../../scans/p0318/b002.png)

在 <a class="formula-context" data-focus="0.11708,0.33503,0.24079,0.67060" href="../../scans/p0318/b002.png" aria-label="在原书图中定位此式">见原式</a> 中，通过方程 <a class="formula-context" data-focus="0.69018,0.33503,0.92564,0.67060" href="../../scans/p0318/b002.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0318/m001.png" alt="原书行内记号" width="557" height="84" style="width:6.684em;height:auto;vertical-align:-0.208em">曲线右支上的点具有 <img class="inline-scan" src="../../scans/p0318/i004.png" alt="原书行内记号" width="831" height="75" style="width:9.972em;height:auto;vertical-align:-0.144em"> 的形式，对应于 <img class="inline-scan" src="../../scans/p0318/i005.png" alt="原书行内记号" width="26" height="50" style="width:0.312em;height:auto;vertical-align:0.000em"> 的值。

[![原书图文，第 293 页](../../scans/p0318/b003.png)](../../scans/p0318/b003.png)

当 <img class="inline-scan" src="../notation/p0318/expr-4a915dcf000b51.png" alt="原书行内公式" width="256" height="80" style="width:3.072em;height:auto;vertical-align:-0.172em"> 时，另一分支由 <img class="inline-scan" src="../notation/p0318/expr-45b1230d4faf2e.png" alt="原书行内公式" width="256" height="79" style="width:3.072em;height:auto;vertical-align:-0.196em"> 给出。我们现在转向我们的积分问题。

[![原书图文，第 293 页](../../scans/p0318/b004.png)](../../scans/p0318/b004.png)

设 <img class="inline-scan" src="../notation/p0318/m002.png" alt="原书行内记号" width="499" height="81" style="width:5.988em;height:auto;vertical-align:-0.197em"> 表示一个关于两个函数 <img class="inline-scan" src="../notation/p0318/m003.png" alt="原书行内记号" width="159" height="65" style="width:1.908em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0318/m004.png" alt="原书行内记号" width="195" height="58" style="width:2.340em;height:auto;vertical-align:-0.172em"> 的有理式，即由这两个函数、常数经过有理运算构成的表达式，例如

[![原书图文，第 293 页](../../scans/p0318/b005.png)](../../scans/p0318/b005.png)

<a id="page-319"></a>

## 第 294 页

[原始扫描页](../../scans/p0319.png)

如果应用代换 <img class="inline-scan" src="../../scans/p0319/i001.png" alt="原书行内记号" width="416" height="82" style="width:4.943em;height:auto;vertical-align:-0.214em">，则积分

[![原书图文，第 294 页](../../scans/p0319/b001.png)](../../scans/p0319/b001.png)

被转化为积分

[![原书图文，第 294 页](../../scans/p0319/b002.png)](../../scans/p0319/b002.png)

并且，在积分号之下，我们现在得到了一个关于 <img class="inline-scan" src="../../scans/p0319/i002.png" alt="原书行内记号" width="42" height="50" style="width:0.499em;height:auto;vertical-align:-0.048em"> 的有理函数。因此，原则上我们已经求出了该表达式的积分，因为现在我们可以利用前一节所述的方法进行积分。

[![原书图文，第 294 页](../../scans/p0319/b003.png)](../../scans/p0319/b003.png)

同样地，如果 <img class="inline-scan" src="../../scans/p0319/i003.png" alt="原书行内记号" width="583" height="80" style="width:6.927em;height:auto;vertical-align:-0.226em"> 是关于双曲函数 <img class="inline-scan" src="../notation/p0319/m001.png" alt="原书行内记号" width="224" height="63" style="width:2.661em;height:auto;vertical-align:-0.040em"> 和 <img class="inline-scan" src="../notation/p0319/m002.png" alt="原书行内记号" width="228" height="75" style="width:2.709em;height:auto;vertical-align:-0.182em"> 的有理式，我们可以通过代换 <img class="inline-scan" src="../notation/p0319/m003.png" alt="原书行内记号" width="458" height="83" style="width:5.442em;height:auto;vertical-align:-0.241em"> 来求其积分。回顾 <img class="inline-scan" src="../notation/p0319/m004.png" alt="原书行内记号" width="304" height="87" style="width:3.612em;height:auto;vertical-align:-0.290em">，我们有

[![原书图文，第 294 页](../../scans/p0319/b004.png)](../../scans/p0319/b004.png)

（根据前文所述，我们也可以将 <img class="inline-scan" src="../../scans/p0319/i006.png" alt="原书行内记号" width="232" height="57" style="width:2.756em;height:auto;vertical-align:-0.012em"> 引入为一个新的变量，并用 <img class="inline-scan" src="../../scans/p0319/i008.png" alt="原书行内记号" width="87" height="78" style="width:1.034em;height:auto;vertical-align:-0.202em"> 来表示 <img class="inline-scan" src="../notation/p0319/m005.png" alt="原书行内记号" width="226" height="63" style="width:2.685em;height:auto;vertical-align:-0.041em"> 和 <img class="inline-scan" src="../notation/p0319/m006.png" alt="原书行内记号" width="210" height="64" style="width:2.495em;height:auto;vertical-align:-0.052em">。积分再一次简化为有理函数的积分。）

[![原书图文，第 294 页](../../scans/p0319/b005.png)](../../scans/p0319/b005.png)

积分 <img class="inline-scan" src="../notation/p0319/expr-e3c0bb67f46ddb.png" alt="原书行内公式" width="670" height="113" style="width:7.960em;height:auto;vertical-align:-0.266em"> 可通过代换化为第 <img class="inline-scan" src="../notation/p0319/m007.png" alt="原书行内记号" width="183" height="64" style="width:2.174em;height:auto;vertical-align:-0.041em"> 节所讨论的类型。

[![原书图文，第 294 页](../../scans/p0319/b006.png)](../../scans/p0319/b006.png)

从这一阶段起，变换 <img class="inline-scan" src="../notation/p0319/m008.png" alt="原书行内记号" width="395" height="83" style="width:4.693em;height:auto;vertical-align:-0.242em"> 使我们能够对方程进行有理函数的积分。顺便一提，我们可以使用代换  将降次过程一步完成，而不是分两步进行。

[![原书图文，第 294 页](../../scans/p0319/b007.png)](../../scans/p0319/b007.png)

也就是说，我们可以直接将 <a class="formula-context" data-focus="0.46120,0.71695,0.61594,0.85252" href="../../scans/p0319/b007.png" aria-label="在原书图中定位此式">见原式</a> 引入作为新变量，从而得到一个有理被积函数。

<a id="page-320"></a>

## 第 295 页

[原始扫描页](../../scans/p0320.png)

[![原书图文，第 295 页](../../scans/p0320/b001.png)](../../scans/p0320/b001.png)

积分 <img class="inline-scan" src="../notation/p0320/expr-036106b012ea59.png" alt="原书行内公式" width="684" height="116" style="width:8.047em;height:auto;vertical-align:-0.298em"> 经代换 <img class="inline-scan" src="../notation/p0320/m001.png" alt="原书行内记号" width="394" height="64" style="width:4.635em;height:auto;vertical-align:-0.039em"> 变换为第 <img class="inline-scan" src="../notation/p0320/m002.png" alt="原书行内记号" width="199" height="64" style="width:2.341em;height:auto;vertical-align:-0.051em"> 节所讨论的类型。在此，我们同样可以通过引入直接达到我们的目标。

[![原书图文，第 295 页](../../scans/p0320/b002.png)](../../scans/p0320/b002.png)

积分 <img class="inline-scan" src="../notation/p0320/expr-f77097ba0ca8f4.png" alt="原书行内公式" width="723" height="114" style="width:8.506em;height:auto;vertical-align:-0.274em"> 经变换 <img class="inline-scan" src="../../scans/p0320/i005.png" alt="原书行内记号" width="377" height="63" style="width:4.435em;height:auto;vertical-align:-0.035em"> 化为第 <img class="inline-scan" src="../../scans/p0320/i006.png" alt="原书行内记号" width="497" height="85" style="width:5.847em;height:auto;vertical-align:-0.282em"> 节所讨论的类型，因此可用初等函数积分。除了通过代换 <img class="inline-scan" src="../notation/p0320/m003.png" alt="原书行内记号" width="244" height="58" style="width:2.871em;height:auto;vertical-align:-0.028em"> 或 <img class="inline-scan" src="../notation/p0320/m004.png" alt="原书行内记号" width="467" height="86" style="width:5.494em;height:auto;vertical-align:-0.240em"> 将积分进一步化为有理函数积分外，我们也可以通过其中任意一种代换，在一步内直接得到有理函数的积分。

[![原书图文，第 295 页](../../scans/p0320/b003.png)](../../scans/p0320/b003.png)

积分 <img class="inline-scan" src="../notation/p0320/expr-3c2c0fb40cf37e.png" alt="原书行内公式" width="956" height="115" style="width:11.247em;height:auto;vertical-align:-0.287em">，其被积表达式关于 <img class="inline-scan" src="../../scans/p0320/i007.png" alt="原书行内记号" width="41" height="39" style="width:0.482em;height:auto;vertical-align:0.000em"> 为有理函数，且关于 <img class="inline-scan" src="../../scans/p0320/i008.png" alt="原书行内记号" width="41" height="38" style="width:0.482em;height:auto;vertical-align:0.024em"> 的任意二次多项式的平方根为代数函数，可立即化为前述类型之一。我们记作 <img class="inline-scan" src="../../scans/p0320/i009.png" alt="原书行内记号" width="382" height="85" style="width:4.494em;height:auto;vertical-align:-0.271em">。

[![原书图文，第 295 页](../../scans/p0320/b004.png)](../../scans/p0320/b004.png)

若 <img class="inline-scan" src="../notation/p0320/expr-efd4e95b72887d.png" alt="原书行内公式" width="446" height="72" style="width:4.479em;height:auto;vertical-align:-0.074em"> 成立，则我们通过变换 <img class="inline-scan" src="../notation/p0320/m005.png" alt="原书行内记号" width="858" height="109" style="width:10.094em;height:auto;vertical-align:-0.228em"> 引入新变量 <a class="formula-context" data-focus="0.71746,0.38101,0.73154,0.54721" href="../../scans/p0320/b004.png" aria-label="在原书图中定位此式">见原式</a>，此时根式变为 <a class="formula-context" data-focus="0.21840,0.71814,0.40205,0.86000" href="../../scans/p0320/b004.png" aria-label="在原书图中定位此式">见原式</a>。因此，当我们用 <img class="inline-scan" src="../notation/p0320/m006.png" alt="原书行内记号" width="38" height="73" style="width:0.447em;height:auto;vertical-align:-0.122em"> 表示时，我们的积分属于第 <img class="inline-scan" src="../notation/p0320/m007.png" alt="原书行内记号" width="188" height="65" style="width:2.212em;height:auto;vertical-align:-0.028em"> 节的类型。常数 <img class="inline-scan" src="../notation/p0320/m008.png" alt="原书行内记号" width="43" height="43" style="width:0.506em;height:auto;vertical-align:-0.005em"> 在此必须为正，以便平方根具有实数值。

如果 <img class="inline-scan" src="../notation/p0320/expr-b4e59a71099067.png" alt="原书行内公式" width="461" height="78" style="width:5.424em;height:auto;vertical-align:-0.170em"> 且 <img class="inline-scan" src="../notation/p0320/expr-1e6fc8dc24dd97.png" alt="原书行内公式" width="229" height="75" style="width:2.694em;height:auto;vertical-align:-0.170em">，则通过公式

[![原书图文，第 295 页](../../scans/p0320/b005.png)](../../scans/p0320/b005.png)

我们看到，被积函数在 <img class="inline-scan" src="../../scans/p0320/i010.png" alt="原书行内记号" width="41" height="39" style="width:0.482em;height:auto;vertical-align:0.035em"> 之初即为有理函数。

<a id="page-321"></a>

## 第 296 页

[原始扫描页](../../scans/p0321.png)

[![原书图文，第 296 页](../../scans/p0321/b001.png)](../../scans/p0321/b001.png)

最后，若 <img class="inline-scan" src="../notation/p0321/m001.png" alt="原书行内记号" width="459" height="77" style="width:5.348em;height:auto;vertical-align:-0.145em"> 成立，则令 <img class="inline-scan" src="../notation/p0321/m002.png" alt="原书行内记号" width="837" height="108" style="width:9.751em;height:auto;vertical-align:-0.203em">，从而得到该根式的表达式为 <img class="inline-scan" src="../notation/p0321/m003.png" alt="原书行内记号" width="770" height="112" style="width:8.971em;height:auto;vertical-align:-0.260em">。如果 <img class="inline-scan" src="../notation/p0321/m004.png" alt="原书行内记号" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.039em"> 为正，则我们的积分便归结为第 <img class="inline-scan" src="../../scans/p0321/i001.png" alt="原书行内记号" width="207" height="73" style="width:2.412em;height:auto;vertical-align:-0.163em"> 节所述的类型；另一方面，如果 <img class="inline-scan" src="../notation/p0321/m005.png" alt="原书行内记号" width="43" height="43" style="width:0.501em;height:auto;vertical-align:-0.027em"> 为负，则将根式写成如下形式

[![原书图文，第 296 页](../../scans/p0321/b002.png)](../../scans/p0321/b002.png)

并看到该积分因此被归为第 <img class="inline-scan" src="../../scans/p0321/i003.png" alt="原书行内记号" width="205" height="64" style="width:2.388em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../../scans/p0321/i004.png" alt="原书行内记号" width="96" height="61" style="width:1.188em;height:auto;vertical-align:-0.037em"> 节所述的类型。有理函数积分的进一步例子 我们将简要提及另外两类可以通过归化为有理函数进行积分的函数：<img class="inline-scan" src="../../scans/p0321/i005.png" alt="原书行内记号" width="92" height="80" style="width:1.072em;height:auto;vertical-align:-0.198em"> 有理表达式。

[![原书图文，第 296 页](../../scans/p0321/b003.png)](../../scans/p0321/b003.png)

涉及两个不同的线性表达式的平方根，<img class="inline-scan" src="../notation/p0321/expr-c0fabdfec5bae1.png" alt="原书行内公式" width="506" height="108" style="width:5.895em;height:auto;vertical-align:-0.202em"> <img class="inline-scan" src="../notation/p0321/m006.png" alt="原书行内记号" width="554" height="110" style="width:6.454em;height:auto;vertical-align:-0.237em"> 形式为 <img class="inline-scan" src="../notation/p0321/m007.png" alt="原书行内记号" width="940" height="97" style="width:10.951em;height:auto;vertical-align:-0.190em"> 的表达式，其中 <img class="inline-scan" src="../notation/p0321/m008.png" alt="原书行内记号" width="332" height="82" style="width:3.868em;height:auto;vertical-align:-0.226em"> 为常数。在第一类中，我们引入新变量 <img class="inline-scan" src="../notation/p0321/expr-7b9b6d15541b60.png" alt="原书行内公式" width="511" height="110" style="width:5.953em;height:auto;vertical-align:-0.238em">，使得 <a class="formula-context" data-focus="0.44823,0.01890,0.63057,0.12336" href="../../scans/p0321/b004.png" aria-label="在原书图中定位此式">见原式</a> 成立，从而

[![原书图文，第 296 页](../../scans/p0321/b004.png)](../../scans/p0321/b004.png)

并且 <a class="formula-context" data-focus="0.57980,0.23796,0.71596,0.34243" href="../../scans/p0321/b004.png" aria-label="在原书图中定位此式">见原式</a>，则其为第 <img class="inline-scan" src="../../scans/p0321/i007.png" alt="原书行内记号" width="202" height="83" style="width:2.353em;height:auto;vertical-align:-0.233em"> 节所讨论的类型。若在第二种类型中引入新变量

[![原书图文，第 296 页](../../scans/p0321/b005.png)](../../scans/p0321/b005.png)

我们有，并立即得到公式

[![原书图文，第 296 页](../../scans/p0321/b006.png)](../../scans/p0321/b006.png)

这是有理函数的积分。

<a id="page-322"></a>

## 第 297 页

[原始扫描页](../../scans/p0322.png)

<img class="inline-scan" src="../../scans/p0322/i001.png" alt="原书行内记号" width="44" height="61" style="width:0.550em;height:auto;vertical-align:-0.025em"> 关于例子的评论 前述讨论主要具有理论意义。在复杂的表达式中，实际计算将过于繁琐。因此，在可能的情况下，利用被积函数的特殊形式来简化工作是方便的。例如，

[![原书图文，第 297 页](../../scans/p0322/b001.png)](../../scans/p0322/b001.png)

为了积分 <img class="inline-scan" src="../notation/p0322/expr-c1b7a3ff13561d.png" alt="原书行内公式" width="815" height="84" style="width:9.683em;height:auto;vertical-align:-0.219em">，使用代换 <img class="inline-scan" src="../notation/p0322/m001.png" alt="原书行内记号" width="331" height="55" style="width:3.933em;height:auto;vertical-align:-0.051em"> 比 [第 294 页](chapter-03.md#page-319)； 中给出的代换更优，因为 <img class="inline-scan" src="../notation/p0322/m003.png" alt="原书行内记号" width="191" height="65" style="width:2.269em;height:auto;vertical-align:-0.039em"> 和 <img class="inline-scan" src="../notation/p0322/m004.png" alt="原书行内记号" width="206" height="65" style="width:2.448em;height:auto;vertical-align:-0.063em"> 可以表示为 <img class="inline-scan" src="../../scans/p0322/i002.png" alt="原书行内记号" width="198" height="66" style="width:2.352em;height:auto;vertical-align:-0.154em"> 的有理函数，因此无需返回到 <img class="inline-scan" src="../notation/p0322/m005.png" alt="原书行内记号" width="416" height="85" style="width:4.943em;height:auto;vertical-align:-0.218em">。对每一个由这些表达式构成的表达式，上述结论同样成立。

[![原书图文，第 297 页](../../scans/p0322/b002.png)](../../scans/p0322/b002.png)

有理地 <img class="inline-scan" src="../notation/p0322/m006.png" alt="原书行内记号" width="739" height="78" style="width:8.780em;height:auto;vertical-align:-0.182em"> 和 <img class="inline-scan" src="../notation/p0322/m007.png" alt="原书行内记号" width="381" height="65" style="width:4.527em;height:auto;vertical-align:-0.051em">。此外，在计算许多积分时，若三角形式可行，则应优先采用三角形式而非有理形式。

[![原书图文，第 297 页](../../scans/p0322/b003.png)](../../scans/p0322/b003.png)

通过某种简单的递推方法求得。例如，虽然 <img class="inline-scan" src="../notation/p0322/expr-36fbb5b12e8643.png" alt="原书行内公式" width="666" height="117" style="width:7.913em;height:auto;vertical-align:-0.302em"> 中的被积函数可以化为有理形式，但最好写成 <img class="inline-scan" src="../notation/p0322/expr-1d026b1fcfb75e.png" alt="原书行内公式" width="327" height="66" style="width:3.885em;height:auto;vertical-align:-0.052em"> 并将其化为 <img class="inline-scan" src="../notation/p0322/expr-f1c59d87b2c4b6.png" alt="原书行内公式" width="37" height="93" style="width:0.440em;height:auto;vertical-align:-0.302em"> <img class="inline-scan" src="../notation/p0322/expr-8623e04fd8c3cb.png" alt="原书行内公式" width="473" height="76" style="width:5.620em;height:auto;vertical-align:-0.195em"> 的形式，因为这样可以用 [第 279 页](chapter-03.md#page-304) 上的递推方法轻松处理（或者利用加法公式将正弦和余弦的幂次化为多倍角的正弦和余弦）。

对于积分的求值

[![原书图文，第 297 页](../../scans/p0322/b004.png)](../../scans/p0322/b004.png)

我们不引用一般理论，而是直接写出

[![原书图文，第 297 页](../../scans/p0322/b005.png)](../../scans/p0322/b005.png)

因此，积分将具有如下形式

[![原书图文，第 297 页](../../scans/p0322/b006.png)](../../scans/p0322/b006.png)

引入新变量 <img class="inline-scan" src="../../scans/p0322/i007.png" alt="原书行内记号" width="193" height="61" style="width:2.293em;height:auto;vertical-align:-0.036em"> 后，我们发现 <img class="inline-scan" src="../notation/p0322/m008.png" alt="原书行内记号" width="701" height="84" style="width:8.329em;height:auto;vertical-align:-0.266em"> 积分的值为

[![原书图文，第 297 页](../../scans/p0322/b007.png)](../../scans/p0322/b007.png)

1 对于 <a class="formula-context" data-focus="0.08110,0.65778,0.37370,0.83848" href="../../scans/p0322/b007.png" aria-label="在原书图中定位此式">见原式</a>，当然可以用 [x] 的有理式来表达

<a id="page-323"></a>

## 第 298 页

[原始扫描页](../../scans/p0323.png)

### C 部分 积分理论的进一步发展 {#chapter-03-s19}

[![原书图文，第 298 页](../../scans/p0323/b001.png)](../../scans/p0323/b001.png)

### 3.14 初等函数的积分 {#chapter-03-s20}

[![3.14 初等函数的积分](../../scans/p0323/b002.png)](../../scans/p0323/b002.png)

<img class="inline-scan" src="../../scans/p0323/i001.png" alt="原书行内记号" width="63" height="41" style="width:0.788em;height:auto;vertical-align:-0.050em"> 通过积分定义函数。

椭圆积分与函数。在已经给出的那些可以通过降阶化为有理函数进行积分的函数类型的例子之后，我们实际上已经列举完了那些能够用初等函数表示其不定积分的函数。试图将如下形式的**不定积分**表示为

[![原书图文，第 298 页](../../scans/p0323/b003.png)](../../scans/p0323/b003.png)

或者用初等函数表示已失败；在十九世纪，最终证明了实际上不可能用初等函数来进行这些积分。

因此，若积分学的目标在于显式地积分函数，我们便会陷入僵局。然而，这种受限的目标并无内在的合理性；它具有人为的性质。我们知道，每一个连续函数的积分作为极限是存在的，并且本身是上限的连续函数，无论该积分能否用初等函数表示。初等函数的显著特征基于这样一个事实：它们的性质易于识别，它们应用于数值问题的计算因有方便的表格而得以简化，或者它们能够以极大的精度被轻易地计算出来。

[![原书图文，第 298 页](../../scans/p0323/b004.png)](../../scans/p0323/b004.png)

按我们意愿的精度。

每当一个函数的积分无法用我们已熟知的函数来表示时，就没有理由不将这个积分引入为一个新的“高阶”函数，这实际上不过是为该积分赋予一个名称罢了。引入这样一个新函数是否便利，取决于它所具有的性质、它出现的频率，以及它在理论和实践中被运算的难易程度。在

<a id="page-324"></a>

## 第 299 页

[原始扫描页](../../scans/p0324.png)

领会积分过程是生成新函数的一般原理。

我们已从处理初等函数中熟悉这一原理。因此，我们被迫 <img class="inline-scan" src="../../scans/p0324/i001.png" alt="原书行内记号" width="262" height="85" style="width:3.113em;height:auto;vertical-align:-0.285em"> 引入 <img class="inline-scan" src="../../scans/p0324/i002.png" alt="原书行内记号" width="100" height="81" style="width:1.188em;height:auto;vertical-align:-0.226em"> 的积分作为一个新函数，我们称之为对数，并由此容易地推导出其性质。我们也可以以类似方式引入三角函数，仅需利用有理函数、积分过程以及反演过程。为此，我们只需取以下方程之一：

[![原书图文，第 299 页](../../scans/p0324/b001.png)](../../scans/p0324/b001.png)

或者，作为函数 <img class="inline-scan" src="../notation/p0324/m001.png" alt="原书行内记号" width="308" height="55" style="width:3.659em;height:auto;vertical-align:-0.040em"> 或 <img class="inline-scan" src="../notation/p0324/m002.png" alt="原书行内记号" width="293" height="65" style="width:3.481em;height:auto;vertical-align:-0.040em"> 的定义，然后通过反演获得三角函数。通过这一过程，这些函数的定义便与直观的几何（特别是与“角”的直观概念）分离开来，但我们仍遗留有待独立于几何之外发展其性质的任务。1（稍后，在第 <img class="inline-scan" src="../../scans/p0324/i004.png" alt="原书行内记号" width="138" height="61" style="width:1.640em;height:auto;vertical-align:-0.036em"> 节中，我们将给出关于三角函数的另一种纯分析讨论。）

[![原书图文，第 299 页](../../scans/p0324/b002.png)](../../scans/p0324/b002.png)

<img class="inline-scan" src="../notation/p0324/expr-848cdf505c3c7b.png" alt="原书行内公式" width="35" height="38" style="width:0.429em;height:auto;vertical-align:0.301em"> 椭圆积分 第一个导致超越初等函数集的重要例子由椭圆积分给出。这些是积分，其被积函数有理依赖于三次或四次多项式的平方根。在这些积分中，函数

[![原书图文，第 299 页](../../scans/p0324/b003.png)](../../scans/p0324/b003.png)

已变得尤为重要。其逆函数 <img class="inline-scan" src="../notation/p0324/m003.png" alt="原书行内记号" width="132" height="80" style="width:1.568em;height:auto;vertical-align:-0.194em"> 同样发挥着重要作用。² 该函数 <img class="inline-scan" src="../../scans/p0324/i007.png" alt="原书行内记号" width="130" height="78" style="width:1.545em;height:auto;vertical-align:-0.190em"> 已被像初等函数那样彻底地考察并制表。<img class="inline-scan" src="../../scans/p0324/i008.png" alt="原书行内记号" width="26" height="36" style="width:0.309em;height:auto;vertical-align:0.356em">

[![原书图文，第 299 页](../../scans/p0324/b004.png)](../../scans/p0324/b004.png)

<img class="inline-scan" src="../../scans/p0324/i009.png" alt="原书行内记号" width="20" height="30" style="width:0.286em;height:auto;vertical-align:0.229em"> 我们在此不探讨这些思想的建立。基本步骤是证明反函数的加法公式，即对于正弦函数和余弦函数。

[![原书图文，第 299 页](../../scans/p0324/b005.png)](../../scans/p0324/b005.png)

<a class="formula-context" data-focus="0.01146,0.48232,0.02104,1.00000" href="../../scans/p0324/b005.png" aria-label="在原书图中定位此式">见原式</a> 对于特殊值 <img class="inline-scan" src="../notation/p0324/expr-e898067711415a.png" alt="原书行内公式" width="176" height="54" style="width:2.514em;height:auto;vertical-align:-0.019em">，我们分别得到 <img class="inline-scan" src="../notation/p0324/expr-31b2e97d84e34f.png" alt="原书行内公式" width="454" height="66" style="width:6.486em;height:auto;vertical-align:-0.176em"> 和 <img class="inline-scan" src="../notation/p0324/expr-f98ef9b1944dd0.png" alt="原书行内公式" width="352" height="65" style="width:5.029em;height:auto;vertical-align:-0.119em">。

<img class="inline-scan" src="../../scans/p0324/i010.png" alt="原书行内记号" width="22" height="29" style="width:0.314em;height:auto;vertical-align:0.257em">函数<img class="inline-scan" src="../../scans/p0324/i011.png" alt="原书行内记号" width="127" height="63" style="width:1.814em;height:auto;vertical-align:-0.214em">所谓雅可比椭圆函数之一<img class="inline-scan" src="../../scans/p0324/i012.png" alt="原书行内记号" width="291" height="72" style="width:4.157em;height:auto;vertical-align:-0.286em">通常用符号表示<img class="inline-scan" src="../../scans/p0324/i013.png" alt="原书行内记号" width="119" height="37" style="width:1.700em;height:auto;vertical-align:-0.043em">以表明它是普通正弦函数的推广。

<a id="page-325"></a>

## 第 300 页

[原始扫描页](../../scans/p0325.png)

它是所谓椭圆函数的原型，这些函数在复变函数论中占据中心地位，并在许多物理应用中出现（例如，在与

[![原书图文，第 300 页](../../scans/p0325/b001.png)](../../scans/p0325/b001.png)

单摆的运动；参见 [第 410 页](chapter-04.md#page-435)。“椭圆积分”这一名称源于此类积分出现在计算椭圆弧长 <img class="inline-scan" src="../../scans/p0325/i001.png" alt="原书行内记号" width="108" height="44" style="width:1.309em;height:auto;vertical-align:-0.048em"> 的问题中。

[![原书图文，第 300 页](../../scans/p0325/b002.png)](../../scans/p0325/b002.png)

我们进一步指出，那些乍看之下似乎截然不同的积分，经过一个简单的代换后，结果竟是椭圆积分。

例如，积分 <a class="formula-context" data-focus="0.38761,0.00000,0.41450,0.29699" href="../../scans/p0325/b003.png" aria-label="在原书图中定位此式">见原式</a>

[![原书图文，第 300 页](../../scans/p0325/b003.png)](../../scans/p0325/b003.png)

通过代换 <img class="inline-scan" src="../../scans/p0325/i002.png" alt="原书行内记号" width="376" height="73" style="width:4.852em;height:auto;vertical-align:-0.194em"> 变换为积分

[![原书图文，第 300 页](../../scans/p0325/b004.png)](../../scans/p0325/b004.png)

积分

[![原书图文，第 300 页](../../scans/p0325/b005.png)](../../scans/p0325/b005.png)

通过代入 <img class="inline-scan" src="../notation/p0325/m002.png" alt="原书行内记号" width="304" height="59" style="width:3.923em;height:auto;vertical-align:-0.030em">，变为

[![原书图文，第 300 页](../../scans/p0325/b006.png)](../../scans/p0325/b006.png)

最后，积分

[![原书图文，第 300 页](../../scans/p0325/b007.png)](../../scans/p0325/b007.png)

通过代换 <img class="inline-scan" src="../notation/p0325/expr-c3fb4cc794cfb8.png" alt="原书行内公式" width="305" height="60" style="width:3.935em;height:auto;vertical-align:-0.031em"> 变为 <img class="inline-scan" src="../../scans/p0325/i004.png" alt="原书行内记号" width="60" height="60" style="width:0.720em;height:auto;vertical-align:-0.048em">。关于微分与积分的关系，应再插入一条注记。微分可被视为比积分更为基本的过程，因为它不使我们脱离“已知”函数的领域。另一方面，我们必须记住，任意连续函数的可微性绝非理所当然，而是一种严格的假设。事实上，正如我们所见，存在某些连续函数，它们在个别孤立点处不可微，而自魏尔斯特拉斯以来，

<a id="page-326"></a>

## 第 301 页

[原始扫描页](../../scans/p0326.png)

人们已构造出许多连续函数，它们处处不可导 ¹。相比之下，尽管用初等函数进行积分通常是不可能的，但我们至少可以确信：连续函数的积分是存在的。

总之，积分与微分不能简单地对立为较初等与较不初等的运算；从某些角度看，前者较初等，从其他角度看，后者较初等。

就积分的概念而言，我们将在下一节中摆脱被积函数处处连续的假设；我们将看到，它可以推广到具有间断点的广泛函数类。

### 3.15 积分概念的推广 {#chapter-03-s21}

[![3.15 积分概念的推广](../../scans/p0326/b001.png)](../../scans/p0326/b001.png)

<img class="inline-scan" src="../../scans/p0326/i002.png" alt="原书行内记号" width="62" height="41" style="width:0.752em;height:auto;vertical-align:-0.036em">引言。“广义”积分的定义 在第三章<img class="inline-scan" src="../notation/p0326/expr-b17a7f9a3184f1.png" alt="原书行内公式" width="321" height="85" style="width:3.740em;height:auto;vertical-align:-0.260em">我们<a class="formula-context" data-focus="0.38624,0.12733,0.61506,0.34694" href="../../scans/p0326/b002.png" aria-label="在原书图中定位此式">见原式</a>通过形成“黎曼

[![原书图文，第 301 页](../../scans/p0326/b002.png)](../../scans/p0326/b002.png)

基于将区间 <img class="inline-scan" src="../notation/p0326/m001.png" alt="原书行内记号" width="173" height="79" style="width:2.016em;height:auto;vertical-align:-0.203em"> 划分为 <img class="inline-scan" src="../notation/p0326/m002.png" alt="原书行内记号" width="41" height="44" style="width:0.478em;height:auto;vertical-align:-0.028em"> 个子区间，每个子区间长度为 <img class="inline-scan" src="../notation/p0326/m003.png" alt="原书行内记号" width="121" height="83" style="width:1.410em;height:auto;vertical-align:-0.226em">，并在这些子区间中选取中间点 <img class="inline-scan" src="../../scans/p0326/i005.png" alt="原书行内记号" width="60" height="80" style="width:0.699em;height:auto;vertical-align:-0.198em">。如果序列 <img class="inline-scan" src="../../scans/p0326/i006.png" alt="原书行内记号" width="84" height="77" style="width:0.979em;height:auto;vertical-align:-0.210em"> 趋于同一个极限 <img class="inline-scan" src="../notation/p0326/m004.png" alt="原书行内记号" width="108" height="88" style="width:1.258em;height:auto;vertical-align:-0.226em">，那么对于任意细分序列和中间点序列，只要最大值 <img class="inline-scan" src="../notation/p0326/m005.png" alt="原书行内记号" width="121" height="83" style="width:1.410em;height:auto;vertical-align:-0.203em"> 趋于

[![原书图文，第 301 页](../../scans/p0326/b003.png)](../../scans/p0326/b003.png)

趋于零，我们将 <a class="formula-context" data-focus="0.24682,0.23464,0.37650,0.74203" href="../../scans/p0326/b003.png" aria-label="在原书图中定位此式">见原式</a> 定义为该极限 <a class="formula-context" data-focus="0.59482,0.23464,0.65433,0.74203" href="../../scans/p0326/b003.png" aria-label="在原书图中定位此式">见原式</a>。当 <img class="inline-scan" src="../../scans/p0326/i009.png" alt="原书行内记号" width="150" height="80" style="width:1.748em;height:auto;vertical-align:-0.233em"> 在 <img class="inline-scan" src="../../scans/p0326/i010.png" alt="原书行内记号" width="195" height="78" style="width:2.272em;height:auto;vertical-align:-0.186em"> 上连续时，已证明该极限存在。然而，我们常常需要定义一个积分，其中 <img class="inline-scan" src="../../scans/p0326/i011.png" alt="原书行内记号" width="347" height="78" style="width:4.043em;height:auto;vertical-align:-0.198em"> 在闭区间 <img class="inline-scan" src="../notation/p0326/m006.png" alt="原书行内记号" width="40" height="60" style="width:0.466em;height:auto;vertical-align:-0.016em"> 上并非处处定义，或并非处处连续，或者积分区间延伸至无穷。例如，我们希望为诸如以下的表达式赋予恰当的意义：

[![原书图文，第 301 页](../../scans/p0326/b004.png)](../../scans/p0326/b004.png)

或或 <a class="formula-context" data-focus="0.62604,0.57129,0.84817,0.73769" href="../../scans/p0326/b004.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0326/m007.png" alt="原书行内记号" width="23" height="34" style="width:0.318em;height:auto;vertical-align:0.174em"> 比较 Titchmarsh，《函数论》，牛津，<img class="inline-scan" src="../notation/p0326/m008.png" alt="原书行内记号" width="153" height="64" style="width:2.115em;height:auto;vertical-align:-0.158em"> 节 <img class="inline-scan" src="../notation/p0326/m009.png" alt="原书行内记号" width="148" height="58" style="width:2.046em;height:auto;vertical-align:-0.061em"> 至

[![原书图文，第 301 页](../../scans/p0326/b005.png)](../../scans/p0326/b005.png)

<a id="page-327"></a>

## 第 302 页

[原始扫描页](../../scans/p0327.png)

我们首先将积分的概念推广到在开区间 <img class="inline-scan" src="../notation/p0327/m001.png" alt="原书行内记号" width="181" height="84" style="width:2.172em;height:auto;vertical-align:-0.220em"> 上连续，但不一定在端点 <img class="inline-scan" src="../notation/p0327/expr-bba25bc54064c9.png" alt="原书行内公式" width="151" height="76" style="width:1.812em;height:auto;vertical-align:-0.172em"> 处有定义或连续的函数。对于任意满足 <img class="inline-scan" src="../notation/p0327/expr-dc60d7bf72b498.png" alt="原书行内公式" width="131" height="77" style="width:1.572em;height:auto;vertical-align:-0.196em"> 且 <a class="formula-context" data-focus="0.86716,0.00000,0.98905,0.09266" href="../../scans/p0327/b001.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0327/expr-e5bdbfbfdaff90.png" alt="原书行内公式" width="212" height="82" style="width:2.544em;height:auto;vertical-align:-0.244em"> 的数，此时定义通常的（“严格”的）<a class="formula-context" data-focus="0.44701,0.09266,0.65432,0.18735" href="../../scans/p0327/b001.png" aria-label="在原书图中定位此式">见原式</a>。若

[![原书图文，第 302 页](../../scans/p0327/b001.png)](../../scans/p0327/b001.png)

当 <img class="inline-scan" src="../notation/p0327/expr-48b141332501b4.png" alt="原书行内公式" width="599" height="87" style="width:7.188em;height:auto;vertical-align:-0.257em"> 且 <a class="formula-context" data-focus="0.50242,0.48083,0.82176,0.57553" href="../../scans/p0327/b001.png" aria-label="在原书图中定位此式">见原式</a> 成立时，若 <img class="inline-scan" src="../notation/p0327/expr-76c61bc4c0d118.png" alt="原书行内公式" width="60" height="61" style="width:0.720em;height:auto;vertical-align:0.007em"> 独立于 <img class="inline-scan" src="../notation/p0327/m002.png" alt="原书行内记号" width="64" height="64" style="width:0.768em;height:auto;vertical-align:-0.280em"> 和 <img class="inline-scan" src="../notation/p0327/m003.png" alt="原书行内记号" width="68" height="87" style="width:0.816em;height:auto;vertical-align:-0.280em"> 的具体选择，则称 <img class="inline-scan" src="../notation/p0327/m004.png" alt="原书行内记号" width="117" height="63" style="width:1.404em;height:auto;vertical-align:0.008em"> 广义积分 <a class="formula-context" data-focus="0.26017,0.76114,0.35759,0.85583" href="../../scans/p0327/b001.png" aria-label="在原书图中定位此式">见原式</a> 收敛，其值为 <a class="formula-context" data-focus="0.76863,0.76114,0.79440,0.85583" href="../../scans/p0327/b001.png" aria-label="在原书图中定位此式">见原式</a>。分段连续的被积函数。如果，更 <img class="inline-scan" src="../notation/p0327/m005.png" alt="原书行内记号" width="498" height="89" style="width:6.161em;height:auto;vertical-align:-0.314em"> 定义且在 <img class="inline-scan" src="../../scans/p0327/i005.png" alt="原书行内记号" width="178" height="78" style="width:2.136em;height:auto;vertical-align:-0.204em"> 上连续，至多允许有限个例外

[![原书图文，第 302 页](../../scans/p0327/b002.png)](../../scans/p0327/b002.png)

对于中间点 <a class="formula-context" data-focus="0.33693,0.00000,0.49552,0.32469" href="../../scans/p0327/b002.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0327/expr-1c2a74e7adc070.png" alt="原书行内公式" width="61" height="87" style="width:0.732em;height:auto;vertical-align:-0.317em">，若在开区间 <a class="formula-context" data-focus="0.22873,0.49919,0.48293,0.83476" href="../../scans/p0327/b002.png" aria-label="在原书图中定位此式">见原式</a>、<img class="inline-scan" src="../notation/p0327/expr-29dc2b26564038.png" alt="原书行内公式" width="99" height="82" style="width:1.188em;height:auto;vertical-align:-0.233em">、<a class="formula-context" data-focus="0.56731,0.49919,0.59373,0.83476" href="../../scans/p0327/b002.png" aria-label="在原书图中定位此式">见原式</a> 中每一个均连续，则当且仅当这些子区间上的每一个广义积分均收敛时，定义 <a class="formula-context" data-focus="0.74676,0.49919,0.88391,0.83476" href="../../scans/p0327/b002.png" aria-label="在原书图中定位此式">见原式</a> 为这些子区间上广义积分之和。

[![原书图文，第 302 页](../../scans/p0327/b003.png)](../../scans/p0327/b003.png)

当 <a class="formula-context" data-focus="0.83624,0.16067,0.84503,0.32845" href="../../scans/p0327/b003.png" aria-label="在原书图中定位此式">见原式</a> 在开区间 <img class="inline-scan" src="../notation/p0327/m006.png" alt="原书行内记号" width="201" height="82" style="width:2.412em;height:auto;vertical-align:-0.232em"> 上连续且有界时，反常积分 <a class="formula-context" data-focus="0.39602,0.16067,0.49344,0.32845" href="../../scans/p0327/b003.png" aria-label="在原书图中定位此式">见原式</a> 总是收敛的。例如，该积分收敛。为证明这一一般性断言，为简便起见，我们可以假设 <img class="inline-scan" src="../notation/p0327/expr-828a8b560b5ae4.png" alt="原书行内公式" width="59" height="87" style="width:0.708em;height:auto;vertical-align:-0.304em"> 在 <img class="inline-scan" src="../notation/p0327/expr-868227a35bdcd0.png" alt="原书行内公式" width="60" height="77" style="width:0.720em;height:auto;vertical-align:-0.172em"> 处连续，但不一定在 <img class="inline-scan" src="../notation/p0327/expr-bbf97547adf245.png" alt="原书行内公式" width="61" height="44" style="width:0.732em;height:auto;vertical-align:-0.016em"> 处连续。因此，根据定义

[![原书图文，第 302 页](../../scans/p0327/b004.png)](../../scans/p0327/b004.png)

其中，当 <img class="inline-scan" src="../notation/p0327/expr-071c4e17a8b28c.png" alt="原书行内公式" width="380" height="72" style="width:4.560em;height:auto;vertical-align:-0.137em"> 成立时，<img class="inline-scan" src="../notation/p0327/expr-e687973df4ee54.png" alt="原书行内公式" width="153" height="80" style="width:1.836em;height:auto;vertical-align:-0.245em"> 定义为 <a class="formula-context" data-focus="0.57798,0.74740,0.72229,0.92132" href="../../scans/p0327/b004.png" aria-label="在原书图中定位此式">见原式</a>。若 M 是 |f| 的一个上界，αₙ 是一个趋于 a 的数列，则由积分中值定理可得 |F(αₙ) − F(αₘ)| ≤ M |αₙ − αₘ|。因此，由柯西收敛准则，极限 lim F(αₙ) 存在。由于这是

[![原书图文，第 302 页](../../scans/p0327/b005.png)](../../scans/p0327/b005.png)

对于任何收敛于 <img class="inline-scan" src="../notation/p0327/m011.png" alt="原书行内记号" width="61" height="55" style="width:0.732em;height:auto;vertical-align:-0.149em"> 的序列 <img class="inline-scan" src="../notation/p0327/m010.png" alt="原书行内记号" width="79" height="59" style="width:0.948em;height:auto;vertical-align:-0.221em">，都有 <img class="inline-scan" src="../notation/p0327/m012.png" alt="原书行内记号" width="286" height="82" style="width:3.432em;height:auto;vertical-align:-0.173em"> 存在。

事实上，当 f 在 <img class="inline-scan" src="../notation/p0327/m013.png" alt="原书行内记号" width="180" height="80" style="width:2.160em;height:auto;vertical-align:-0.161em"> 上连续且有界时，我们可以为端点 <img class="inline-scan" src="../notation/p0327/expr-9728805ea35ad3.png" alt="原书行内公式" width="124" height="76" style="width:1.488em;height:auto;vertical-align:-0.149em"> 任意赋值，并直接得到 <a class="formula-context" data-focus="0.86071,0.78722,0.99403,0.93173" href="../../scans/p0327/b005.png" aria-label="在原书图中定位此式">见原式</a>，将其定义为黎曼和的极限的“正常”积分。不难看到，对于连续且有界的 <img class="inline-scan" src="../notation/p0327/m014.png" alt="原书行内记号" width="61" height="86" style="width:0.732em;height:auto;vertical-align:-0.256em">，上述两个定义均适用且导出相同的值，这与 <img class="inline-scan" src="../../scans/p0327/i012.png" alt="原书行内记号" width="550" height="87" style="width:6.600em;height:auto;vertical-align:-0.264em"> 的选择无关。

<a id="page-328"></a>

## 第 303 页

[原始扫描页](../../scans/p0328.png)

这一结论对更一般的有界函数同样成立，这些函数在 <img class="inline-scan" src="../../scans/p0328/i001.png" alt="原书行内记号" width="178" height="82" style="width:2.074em;height:auto;vertical-align:-0.186em"> 上有定义且连续，至多可能在有限个点上例外。

[![原书图文，第 303 页](../../scans/p0328/b001.png)](../../scans/p0328/b001.png)

点的集合。特别是，当 <a class="formula-context" data-focus="0.77227,0.01878,0.78117,0.05769" href="../../scans/p0328/b001.png" aria-label="在原书图中定位此式">见原式</a> 仅存在有限个跳跃间断点时，<a class="formula-context" data-focus="0.35013,0.01878,0.48835,0.05769" href="../../scans/p0328/b001.png" aria-label="在原书图中定位此式">见原式</a> 总是存在的。图 3.30。具有间断点的函数的积分。

有限区间上函数瑕积分的敛散性

[![原书图文，第 303 页](../../scans/p0328/b002.png)](../../scans/p0328/b002.png)

仅在 <a class="formula-context" data-focus="0.42118,0.00000,0.43307,0.99631" href="../../scans/p0328/b002.png" aria-label="在原书图中定位此式">见原式</a> 趋于无穷时，才引起注意。

我们注意到，积分的几何意义是

[![原书图文，第 303 页](../../scans/p0328/b003.png)](../../scans/p0328/b003.png)

曲线下方的面积与对连续 <img class="inline-scan" src="../notation/p0328/m001.png" alt="原书行内记号" width="62" height="86" style="width:0.722em;height:auto;vertical-align:-0.249em"> 的诠释相同（图 <img class="inline-scan" src="../notation/p0328/m002.png" alt="原书行内记号" width="190" height="80" style="width:2.214em;height:auto;vertical-align:-0.191em"> <img class="inline-scan" src="../../scans/p0328/i002.png" alt="原书行内记号" width="60" height="63" style="width:0.735em;height:auto;vertical-align:-0.037em"> 具有无穷间断点的函数 我们从积分开始

[![原书图文，第 303 页](../../scans/p0328/b004.png)](../../scans/p0328/b004.png)

其中 <img class="inline-scan" src="../notation/p0328/m003.png" alt="原书行内记号" width="38" height="36" style="width:0.485em;height:auto;vertical-align:0.021em"> 为正数。被积函数 <img class="inline-scan" src="../../scans/p0328/i004.png" alt="原书行内记号" width="125" height="72" style="width:1.596em;height:auto;vertical-align:-0.191em"> 在 <img class="inline-scan" src="../../scans/p0328/i005.png" alt="原书行内记号" width="212" height="56" style="width:2.706em;height:auto;vertical-align:-0.026em"> 处变为无穷大。因此，我们必须通过从正极限 <img class="inline-scan" src="../../scans/p0328/i008.png" alt="原书行内记号" width="31" height="34" style="width:0.396em;height:auto;vertical-align:0.013em"> 计算积分 <img class="inline-scan" src="../../scans/p0328/i007.png" alt="原书行内记号" width="68" height="75" style="width:0.868em;height:auto;vertical-align:-0.281em"> 来定义 <img class="inline-scan" src="../../scans/p0328/i006.png" alt="原书行内记号" width="45" height="55" style="width:0.574em;height:auto;vertical-align:0.000em">。

<a id="page-329"></a>

## 第 304 页

[原始扫描页](../../scans/p0329.png)

至极限 <img class="inline-scan" src="../../scans/p0329/i001.png" alt="原书行内记号" width="50" height="67" style="width:0.638em;height:auto;vertical-align:-0.140em">，并最终令"趋于零。根据积分的基本规则，我们得到，前提是 <img class="inline-scan" src="../notation/p0329/m001.png" alt="原书行内记号" width="138" height="70" style="width:1.762em;height:auto;vertical-align:-0.208em">。

[![原书图文，第 304 页](../../scans/p0329/b001.png)](../../scans/p0329/b001.png)

我们立即认识到以下可能性：<img class="inline-scan" src="../notation/p0329/m002.png" alt="原书行内记号" width="90" height="71" style="width:1.149em;height:auto;vertical-align:-0.196em">大于<img class="inline-scan" src="../../scans/p0329/i004.png" alt="原书行内记号" width="58" height="66" style="width:0.740em;height:auto;vertical-align:-0.166em">因此，对于“<img class="inline-scan" src="../../scans/p0329/i005.png" alt="原书行内记号" width="126" height="54" style="width:1.609em;height:auto;vertical-align:0.013em">右端趋于无穷大。<img class="inline-scan" src="../notation/p0329/m003.png" alt="原书行内记号" width="89" height="71" style="width:1.136em;height:auto;vertical-align:-0.197em">小于<img class="inline-scan" src="../../scans/p0329/i007.png" alt="原书行内记号" width="58" height="66" style="width:0.740em;height:auto;vertical-align:-0.153em">

[![原书图文，第 304 页](../../scans/p0329/b002.png)](../../scans/p0329/b002.png)

因此，右端趋于极限 <img class="inline-scan" src="../notation/p0329/m004.png" alt="原书行内记号" width="211" height="76" style="width:2.694em;height:auto;vertical-align:-0.247em">。在第二种情形下，我们只需将此极限值取为积分。

[![原书图文，第 304 页](../../scans/p0329/b003.png)](../../scans/p0329/b003.png)

<a class="formula-context" data-focus="0.00729,0.09201,0.15100,0.26211" href="../../scans/p0329/b003.png" aria-label="在原书图中定位此式">见原式</a> 在第一种情形中，我们将说从 0 到 1 的积分不存在或发散。<img class="inline-scan" src="../notation/p0329/m005.png" alt="原书行内记号" width="89" height="73" style="width:1.136em;height:auto;vertical-align:-0.184em"> 在第三种情形中，当 <img class="inline-scan" src="../notation/p0329/m006.png" alt="原书行内记号" width="138" height="69" style="width:1.762em;height:auto;vertical-align:-0.184em"> 时，积分等于 <img class="inline-scan" src="../notation/p0329/m007.png" alt="原书行内记号" width="212" height="80" style="width:2.706em;height:auto;vertical-align:-0.273em">，因此对于" <img class="inline-scan" src="../notation/p0329/m008.png" alt="原书行内记号" width="126" height="57" style="width:1.609em;height:auto;vertical-align:-0.005em"> 不趋于一个极限，而是趋于无穷；也就是说，积分 <a class="formula-context" data-focus="0.45617,0.75445,0.54194,0.91597" href="../../scans/p0329/b003.png" aria-label="在原书图中定位此式">见原式</a> 不存在或是发散的。

另一个具有无穷间断点的被积函数的例子由 <img class="inline-scan" src="../notation/p0329/expr-ea186da5f37516.png" alt="原书行内公式" width="634" height="103" style="width:8.094em;height:auto;vertical-align:-0.312em"> 给出。我们发现

[![原书图文，第 304 页](../../scans/p0329/b004.png)](../../scans/p0329/b004.png)

对于"…… <img class="inline-scan" src="../notation/p0329/m009.png" alt="原书行内记号" width="59" height="69" style="width:0.753em;height:auto;vertical-align:-0.170em">，右端收敛于极限，<img class="inline-scan" src="../../scans/p0329/i009.png" alt="原书行内记号" width="128" height="73" style="width:1.634em;height:auto;vertical-align:-0.191em"> 因此这就是积分的值。

[![原书图文，第 304 页](../../scans/p0329/b005.png)](../../scans/p0329/b005.png)

尽管被积函数在点 <img class="inline-scan" src="../../scans/p0329/i010.png" alt="原书行内记号" width="211" height="56" style="width:2.694em;height:auto;vertical-align:0.013em"> <img class="inline-scan" src="../notation/p0329/m010.png" alt="原书行内记号" width="58" height="44" style="width:0.710em;height:auto;vertical-align:-0.041em"> 处变为无穷大，但解释 <img class="inline-scan" src="../notation/p0329/m011.png" alt="原书行内记号" width="76" height="43" style="width:0.931em;height:auto;vertical-align:-0.016em"> 区域面积时，广义积分可解释为由有界区域经极限过渡而定义的、延伸至无穷的区域面积。例如，前述关于函数 <img class="inline-scan" src="../../scans/p0329/i013.png" alt="原书行内记号" width="127" height="73" style="width:1.621em;height:auto;vertical-align:-0.179em"> 的结论表明，由 <i>x</i> 轴、直线 <img class="inline-scan" src="../notation/p0329/m013.png" alt="原书行内记号" width="214" height="68" style="width:2.732em;height:auto;vertical-align:-0.158em">、直线 <img class="inline-scan" src="../notation/p0329/m014.png" alt="原书行内记号" width="130" height="37" style="width:1.660em;height:auto;vertical-align:0.046em"> 以及曲线 <img class="inline-scan" src="../notation/p0329/m015.png" alt="原书行内记号" width="291" height="75" style="width:3.715em;height:auto;vertical-align:-0.158em"> 所围成的区域，当 <img class="inline-scan" src="../notation/p0329/m016.png" alt="原书行内记号" width="143" height="68" style="width:1.826em;height:auto;vertical-align:-0.158em"> 时趋于一个有限极限，前提是 <img class="inline-scan" src="../notation/p0329/m017.png" alt="原书行内记号" width="136" height="68" style="width:1.736em;height:auto;vertical-align:-0.120em">；而当 <img class="inline-scan" src="../notation/p0329/m018.png" alt="原书行内记号" width="138" height="65" style="width:1.762em;height:auto;vertical-align:-0.146em"> 时，该区域趋于无穷大。这一事实可简单表述如下：由 <i>x</i> 轴、<i>y</i> 轴、曲线 <img class="inline-scan" src="../../scans/p0329/i022.png" alt="原书行内记号" width="306" height="72" style="width:3.906em;height:auto;vertical-align:-0.191em"> 及直线 <img class="inline-scan" src="../../scans/p0329/i023.png" alt="原书行内记号" width="185" height="54" style="width:2.362em;height:auto;vertical-align:0.038em"> 所围成的区域是有限的。

[![原书图文，第 304 页](../../scans/p0329/b006.png)](../../scans/p0329/b006.png)

或者，根据 <img class="inline-scan" src="../notation/p0329/m021.png" alt="原书行内记号" width="110" height="60" style="width:1.404em;height:auto;vertical-align:-0.042em"> 或 <img class="inline-scan" src="../notation/p0329/m022.png" alt="原书行内记号" width="136" height="65" style="width:1.736em;height:auto;vertical-align:-0.094em">，是有限还是无限。当然，直觉无法给我们关于延伸至无穷的区域面积的有限性或无限性的可靠信息。图 <img class="inline-scan" src="../../scans/p0329/i024.png" alt="原书行内记号" width="123" height="56" style="width:1.570em;height:auto;vertical-align:0.051em"> 说明了这样一个事实：当 <img class="inline-scan" src="../notation/p0329/m023.png" alt="原书行内记号" width="109" height="61" style="width:1.391em;height:auto;vertical-align:-0.081em"> 时，我们曲线下的面积保持有限，而当 <img class="inline-scan" src="../notation/p0329/m024.png" alt="原书行内记号" width="112" height="65" style="width:1.430em;height:auto;vertical-align:-0.145em"> 时，该面积却是无限的，这一事实显然无法由几何直观所暗示。

[![原书图文，第 304 页](../../scans/p0329/b007.png)](../../scans/p0329/b007.png)

<a id="page-330"></a>

## 第 305 页

[原始扫描页](../../scans/p0330.png)

[![原书图文，第 305 页](../../scans/p0330/b001.png)](../../scans/p0330/b001.png)

图 3.31　反常积分的收敛与发散。

<img class="inline-scan" src="../notation/p0330/m001.png" alt="原书行内记号" width="64" height="62" style="width:0.753em;height:auto;vertical-align:-0.040em"> 敛性判别法 对于在点 <img class="inline-scan" src="../notation/p0330/expr-133bc0836f6ddd.png" alt="原书行内公式" width="195" height="59" style="width:2.489em;height:auto;vertical-align:-0.044em"> 处具有无穷间断点的 <img class="inline-scan" src="../notation/p0330/m002.png" alt="原书行内记号" width="426" height="83" style="width:5.438em;height:auto;vertical-align:-0.324em">，我们常常可以使用下述判别法来检验其敛性。

设函数 f(x) 在区间 a ≤ x < b 内连续，且 lim<sub>x→b</sub> f(x) = ∞。如果下述两种数都存在，则积分 ∫ₐᵇ f(x) dx 收敛：一个

[![原书图文，第 305 页](../../scans/p0330/b002.png)](../../scans/p0330/b002.png)

小于 1 的正数 μ，和一个与 x 无关的固定数 M，使得在区间 a ≤ x < b 内处处有不等式 |f(x)| ≤ M/(b − x)<sup>μ</sup>。

[![原书图文，第 305 页](../../scans/p0330/b003.png)](../../scans/p0330/b003.png)

换句话说，若函数 f(x) 在 x = b 处 趋于无穷，且其阶低于一阶，即对某个 μ < 1 有 f(x) = O[1/(b − x)<sup>μ</sup>]。另一方面，如果存在一个数 ν ≥ 1 和一个固定数 N，使不等式 f(x) ≥ N/(b − x)<sup>ν</sup> 在区间 a ≤ x < b 中处处成立，那么积分发散。换句话说，在点 x = b，正函数 f(x) 趋于无穷的阶至少为一阶。

证明几乎可以立即通过比较刚才讨论的非常简单的特例来完成。为了证明定理的第一部分，我们观察到，当 <a class="formula-context" data-focus="0.28418,0.00000,0.53713,0.26317" href="../../scans/p0330/b004.png" aria-label="在原书图中定位此式">见原式</a> 成立时，我们有

[![原书图文，第 305 页](../../scans/p0330/b004.png)](../../scans/p0330/b004.png)

因此，也有

[![原书图文，第 305 页](../../scans/p0330/b005.png)](../../scans/p0330/b005.png)

既然 <img class="inline-scan" src="../notation/p0330/m019.png" alt="原书行内记号" width="188" height="57" style="width:2.400em;height:auto;vertical-align:-0.042em"> 成立，则右侧的积分，该积分由 <img class="inline-scan" src="../notation/p0330/m020.png" alt="原书行内记号" width="223" height="80" style="width:2.847em;height:auto;vertical-align:-0.247em"> 得出。

[![原书图文，第 305 页](../../scans/p0330/b006.png)](../../scans/p0330/b006.png)

通过简单地将 <img class="inline-scan" src="../notation/p0330/m021.png" alt="原书行内记号" width="194" height="59" style="width:2.477em;height:auto;vertical-align:-0.030em"> 代入 <img class="inline-scan" src="../notation/p0330/m022.png" alt="原书行内记号" width="61" height="52" style="width:0.779em;height:auto;vertical-align:-0.157em">，其有极限，因此保持

<a id="page-331"></a>

## 第 306 页

[原始扫描页](../../scans/p0331.png)

有界。此外，中间积分的值随着 <img class="inline-scan" src="../../scans/p0331/i001.png" alt="原书行内记号" width="211" height="66" style="width:2.638em;height:auto;vertical-align:-0.150em"> 的增加而单调递增；由于它们也是有界的，因此它们必有一个极限，且积分

[![原书图文，第 306 页](../../scans/p0331/b001.png)](../../scans/p0331/b001.png)

收敛。此时，<img class="inline-scan" src="../notation/p0331/m001.png" alt="原书行内记号" width="378" height="76" style="width:4.725em;height:auto;vertical-align:-0.230em"> 的积分的收敛性也蕴含了 <a class="formula-context" data-focus="0.10391,0.81312,0.24050,0.94075" href="../../scans/p0331/b001.png" aria-label="在原书图中定位此式">见原式</a> 的收敛性。定理第二部分的证明留作习题。

[![原书图文，第 306 页](../../scans/p0331/b002.png)](../../scans/p0331/b002.png)

我们同样立刻看到，当积分的下界为无穷间断点时，完全类似的定理也成立。若无穷间断点位于积分区间的内部，我们只需以此点将区间分为两个子区间，然后分别对这些子区间应用上述考虑。

例如，我们考虑椭圆积分

[![原书图文，第 306 页](../../scans/p0331/b003.png)](../../scans/p0331/b003.png)

从恒等式 <a class="formula-context" data-focus="0.24630,0.73388,0.56340,1.00000" href="../../scans/p0331/b003.png" aria-label="在原书图中定位此式">见原式</a> 我们立刻看到，当 <img class="inline-scan" src="../notation/p0331/expr-7b9481df79f2ed.png" alt="原书行内公式" width="189" height="57" style="width:2.363em;height:auto;vertical-align:-0.030em"> 时，被积函数仅以 <img class="inline-scan" src="../../scans/p0331/i002.png" alt="原书行内记号" width="55" height="77" style="width:0.688em;height:auto;vertical-align:-0.200em"> 阶趋于无穷，由此可知该反常积分收敛。（对于 <img class="inline-scan" src="../../scans/p0331/i003.png" alt="原书行内记号" width="188" height="56" style="width:2.350em;height:auto;vertical-align:0.000em">，该积分发散。）

<img class="inline-scan" src="../../scans/p0331/i004.png" alt="原书行内记号" width="57" height="42" style="width:0.720em;height:auto;vertical-align:-0.038em"> 无穷积分区间 积分概念的另一个重要推广涉及无穷积分区间。为了给出精确的表述，我们引入如下记号：如果积分

[![原书图文，第 306 页](../../scans/p0331/b004.png)](../../scans/p0331/b004.png)

在 <img class="inline-scan" src="../notation/p0331/m002.png" alt="原书行内记号" width="44" height="43" style="width:0.550em;height:auto;vertical-align:-0.042em"> 固定的情况下，当 <img class="inline-scan" src="../notation/p0331/m003.png" alt="原书行内记号" width="286" height="73" style="width:3.575em;height:auto;vertical-align:-0.192em"> 趋于零时，我们定义 <img class="inline-scan" src="../notation/p0331/m004.png" alt="原书行内记号" width="142" height="80" style="width:1.775em;height:auto;vertical-align:-0.305em"> 在无穷区间 <img class="inline-scan" src="../notation/p0331/m005.png" alt="原书行内记号" width="212" height="66" style="width:2.650em;height:auto;vertical-align:-0.193em"> 上的积分为

[![原书图文，第 306 页](../../scans/p0331/b005.png)](../../scans/p0331/b005.png)

同样，这样的积分称为收敛。

举例。各种可能性的简单例子再次由函数 <a class="formula-context" data-focus="0.17946,0.00000,0.35007,0.28335" href="../../scans/p0331/b006.png" aria-label="在原书图中定位此式">见原式</a> 给出。

[![原书图文，第 306 页](../../scans/p0331/b006.png)](../../scans/p0331/b006.png)

<a id="page-332"></a>

## 第 307 页

[原始扫描页](../../scans/p0332.png)

此处我们看到，如果我们再次排除或为零的情况。<img class="inline-scan" src="../notation/p0332/m001.png" alt="原书行内记号" width="138" height="69" style="width:1.781em;height:auto;vertical-align:-0.186em">对于情形或，无穷积分存在。<img class="inline-scan" src="../notation/p0332/m002.png" alt="原书行内记号" width="138" height="69" style="width:1.781em;height:auto;vertical-align:-0.185em">并且，事实上，

[![原书图文，第 307 页](../../scans/p0332/b001.png)](../../scans/p0332/b001.png)

当或。<img class="inline-scan" src="../notation/p0332/m003.png" alt="原书行内记号" width="135" height="68" style="width:1.742em;height:auto;vertical-align:-0.159em"> 时，该积分不再存在。对于情形 <img class="inline-scan" src="../notation/p0332/m004.png" alt="原书行内记号" width="112" height="57" style="width:1.445em;height:auto;vertical-align:-0.030em">，积分再次显然不存在，因为 <img class="inline-scan" src="../../scans/p0332/i004.png" alt="原书行内记号" width="160" height="79" style="width:2.065em;height:auto;vertical-align:-0.297em"> 随 <img class="inline-scan" src="../../scans/p0332/i005.png" alt="原书行内记号" width="41" height="36" style="width:0.529em;height:auto;vertical-align:0.026em"> 趋于无穷。因此我们看到，就无穷区间上的积分而言，函数 <img class="inline-scan" src="../../scans/p0332/i006.png" alt="原书行内记号" width="123" height="72" style="width:1.587em;height:auto;vertical-align:-0.168em"> 的行为与积分至原点时的行为不同。这一陈述也得到图 <img class="inline-scan" src="../../scans/p0332/i007.png" alt="原书行内记号" width="149" height="56" style="width:1.923em;height:auto;vertical-align:-0.039em"> 的一瞥而显得合理。显然，随着或增大，曲线越趋近于 <i>x</i> 轴（当 <img class="inline-scan" src="../notation/p0332/m006.png" alt="原书行内记号" width="260" height="52" style="width:3.355em;height:auto;vertical-align:-0.185em"> 时），因此可以合理地认为，所考虑的曲边面积在或的足够大值时趋于一个确定的极限。

关于具有无穷限的积分存在的下述准则通常很有用。（我们再次假设，当 <img class="inline-scan" src="../notation/p0332/m007.png" alt="原书行内记号" width="60" height="54" style="width:0.774em;height:auto;vertical-align:-0.186em"> 足够大时，例如在 <img class="inline-scan" src="../notation/p0332/m008.png" alt="原书行内记号" width="214" height="67" style="width:2.761em;height:auto;vertical-align:-0.185em"> 时，被积函数是连续的。）

敛性判别

[![原书图文，第 307 页](../../scans/p0332/b002.png)](../../scans/p0332/b002.png)

如果函数 f(x) 在无穷远处趋于零的阶高于一阶，则积分 ∫ₐ<sup>∞</sup> f(x) dx 收敛。这就是说，存在一个数 ν > 1，使得对所有充分大的 x，都有 |f(x)| ≤ M/x<sup>ν</sup>，

[![原书图文，第 307 页](../../scans/p0332/b003.png)](../../scans/p0332/b003.png)

其中 <img class="inline-scan" src="../notation/p0332/expr-0f533e8c2d13aa.png" alt="原书行内公式" width="83" height="56" style="width:1.071em;height:auto;vertical-align:-0.017em"> 是一个与 <img class="inline-scan" src="../notation/p0332/expr-aeb352a1ad45d7.png" alt="原书行内公式" width="60" height="42" style="width:0.774em;height:auto;vertical-align:-0.030em"> 无关的常数。符号表示为：<a class="formula-context" data-focus="0.80519,0.28040,0.98884,0.74773" href="../../scans/p0332/b003.png" aria-label="在原书图中定位此式">见原式</a>。同样地，若函数保持正值且以不超过一阶的速度趋于零，即存在一个固定数

[![原书图文，第 307 页](../../scans/p0332/b004.png)](../../scans/p0332/b004.png)

<img class="inline-scan" src="../notation/p0332/expr-641e1a02779f56.png" alt="原书行内公式" width="216" height="61" style="width:2.784em;height:auto;vertical-align:-0.083em"> 使得 <img class="inline-scan" src="../notation/p0332/expr-9a851749ff6d35.png" alt="原书行内公式" width="359" height="81" style="width:4.627em;height:auto;vertical-align:-0.315em"> 这些准则的证明与前述论证完全平行，可留给读者。

[![原书图文，第 307 页](../../scans/p0332/b005.png)](../../scans/p0332/b005.png)

一个非常简单的例子是积分 <a class="formula-context" data-focus="0.60144,0.37844,0.77876,0.77930" href="../../scans/p0332/b005.png" aria-label="在原书图中定位此式">见原式</a>。被积函数在无穷远处以二阶趋于零。我们立刻看到，该积分

[![原书图文，第 307 页](../../scans/p0332/b006.png)](../../scans/p0332/b006.png)

收敛，对于 <a class="formula-context" data-focus="0.24131,0.13275,0.43219,0.33580" href="../../scans/p0332/b006.png" aria-label="在原书图中定位此式">见原式</a>'，因此另一个同样简单的例子是

[![原书图文，第 307 页](../../scans/p0332/b007.png)](../../scans/p0332/b007.png)

那么显然也有

[![原书图文，第 307 页](../../scans/p0332/b008.png)](../../scans/p0332/b008.png)

<a id="page-333"></a>

## 第 308 页

[原始扫描页](../../scans/p0333.png)

由于被积函数是偶函数。有趣的是，曲线与 <img class="inline-scan" src="../../scans/p0333/i001.png" alt="原书行内记号" width="485" height="74" style="width:5.820em;height:auto;vertical-align:-0.156em"> 及 <i>x</i> 轴（见图 <img class="inline-scan" src="../../scans/p0333/i003.png" alt="原书行内记号" width="361" height="79" style="width:4.332em;height:auto;vertical-align:-0.264em">）之间的面积——该面积延伸至无穷远——竟然等于半径为一的圆的面积。

[![原书图文，第 308 页](../../scans/p0333/b001.png)](../../scans/p0333/b001.png)

<img class="inline-scan" src="../notation/p0333/m001.png" alt="原书行内记号" width="66" height="79" style="width:0.842em;height:auto;vertical-align:-0.222em"> 伽玛函数 在分析学中另一个特别重要的例子是所谓的伽玛函数

[![原书图文，第 308 页](../../scans/p0333/b002.png)](../../scans/p0333/b002.png)

将积分区间分为从 <img class="inline-scan" src="../notation/p0333/m002.png" alt="原书行内记号" width="209" height="63" style="width:2.508em;height:auto;vertical-align:-0.041em"> 到 <img class="inline-scan" src="../notation/p0333/m003.png" alt="原书行内记号" width="202" height="62" style="width:2.424em;height:auto;vertical-align:-0.017em"> 的一部分和从 <img class="inline-scan" src="../notation/p0333/m004.png" alt="原书行内记号" width="201" height="63" style="width:2.412em;height:auto;vertical-align:-0.017em"> 到 <img class="inline-scan" src="../notation/p0333/m005.png" alt="原书行内记号" width="271" height="57" style="width:3.252em;height:auto;vertical-align:-0.161em"> 的另一部分，我们看到积分

[![原书图文，第 308 页](../../scans/p0333/b003.png)](../../scans/p0333/b003.png)

在前一部分中，显然收敛，因为 <img class="inline-scan" src="../notation/p0333/expr-bc1357042a2ca2.png" alt="原书行内公式" width="687" height="85" style="width:8.244em;height:auto;vertical-align:-0.221em"> 且 <img class="inline-scan" src="../notation/p0333/expr-9c0cbe132c8ec6.png" alt="原书行内公式" width="574" height="82" style="width:6.888em;height:auto;vertical-align:-0.269em"> 成立；对于第二部分的无穷区间，收敛准则同样满足；例如，当 <img class="inline-scan" src="../notation/p0333/m006.png" alt="原书行内记号" width="224" height="75" style="width:2.688em;height:auto;vertical-align:-0.161em"> 时，我们有 <a class="formula-context" data-focus="0.08201,0.00000,0.33374,0.38209" href="../../scans/p0333/b004.png" aria-label="在原书图中定位此式">见原式</a>，这是因为指数函数 <img class="inline-scan" src="../notation/p0333/expr-57743084c1ea6a.png" alt="原书行内公式" width="108" height="59" style="width:1.296em;height:auto;vertical-align:-0.065em"> 趋于零。

[![原书图文，第 308 页](../../scans/p0333/b004.png)](../../scans/p0333/b004.png)

比任何 <img class="inline-scan" src="../notation/p0333/expr-d9f1a861999bc5.png" alt="原书行内公式" width="473" height="84" style="width:5.676em;height:auto;vertical-align:-0.232em"> 次幂更高阶的（参见 [第 253 页](chapter-03.md#page-278)）。我们考虑的这个伽玛函数，其自变量为数字 <img class="inline-scan" src="../../scans/p0333/i010.png" alt="原书行内记号" width="40" height="41" style="width:0.480em;height:auto;vertical-align:-0.012em">（不必是整数），满足一个通过分部积分得到的显著关系，如下所示。首先，我们有（其中 <img class="inline-scan" src="../notation/p0333/expr-9928caeaf11045.png" alt="原书行内公式" width="446" height="81" style="width:5.352em;height:auto;vertical-align:-0.233em">

[![原书图文，第 308 页](../../scans/p0333/b005.png)](../../scans/p0333/b005.png)

如果我们取 <img class="inline-scan" src="../notation/p0333/m007.png" alt="原书行内记号" width="42" height="62" style="width:0.504em;height:auto;vertical-align:-0.016em"> 与 <img class="inline-scan" src="../notation/p0333/m008.png" alt="原书行内记号" width="57" height="61" style="width:0.684em;height:auto;vertical-align:-0.016em"> 之间的这一积分关系，然后让 <img class="inline-scan" src="../notation/p0333/m009.png" alt="原书行内记号" width="55" height="61" style="width:0.660em;height:auto;vertical-align:-0.016em"> 增加到超越一切界限，那么我们立即得到

[![原书图文，第 308 页](../../scans/p0333/b006.png)](../../scans/p0333/b006.png)

对于 <img class="inline-scan" src="../notation/p0333/expr-6e87820b10bacc.png" alt="原书行内公式" width="229" height="74" style="width:2.748em;height:auto;vertical-align:-0.197em">，由该递推公式，若 <img class="inline-scan" src="../../scans/p0333/i011.png" alt="原书行内记号" width="50" height="58" style="width:0.600em;height:auto;vertical-align:-0.228em"> 为整数且 <img class="inline-scan" src="../../scans/p0333/i012.png" alt="原书行内记号" width="405" height="79" style="width:4.860em;height:auto;vertical-align:-0.228em">，则

[![原书图文，第 308 页](../../scans/p0333/b007.png)](../../scans/p0333/b007.png)

特别是，如果 <img class="inline-scan" src="../notation/p0333/m010.png" alt="原书行内记号" width="41" height="43" style="width:0.492em;height:auto;vertical-align:-0.005em"> 是正整数，那么对于 <img class="inline-scan" src="../notation/p0333/m011.png" alt="原书行内记号" width="378" height="82" style="width:4.536em;height:auto;vertical-align:-0.233em">，并且由于我们有

[![原书图文，第 308 页](../../scans/p0333/b008.png)](../../scans/p0333/b008.png)

一个非常有用的表达式：用积分表示阶乘。

<a id="page-334"></a>

## 第 309 页

[原始扫描页](../../scans/p0334.png)

其他例子。积分

[![原书图文，第 309 页](../../scans/p0334/b001.png)](../../scans/p0334/b001.png)

此外，正如我们可以从我们的判别法中轻易推知的那样，它们也收敛。第一个与 <img class="inline-scan" src="../../scans/p0334/i001.png" alt="原书行内记号" width="200" height="77" style="width:2.553em;height:auto;vertical-align:-0.191em"> 相同，第二个与 <img class="inline-scan" src="../notation/p0334/m001.png" alt="原书行内记号" width="440" height="80" style="width:5.617em;height:auto;vertical-align:-0.208em"> 相同，在 <img class="inline-scan" src="../notation/p0334/m002.png" alt="原书行内记号" width="288" height="80" style="width:3.677em;height:auto;vertical-align:-0.234em"> 条件下，通过代入 <img class="inline-scan" src="../../scans/p0334/i003.png" alt="原书行内记号" width="835" height="86" style="width:10.660em;height:auto;vertical-align:-0.217em"> <img class="inline-scan" src="../notation/p0334/m003.png" alt="原书行内记号" width="69" height="60" style="width:0.863em;height:auto;vertical-align:-0.230em"> 可见。狄利克雷积分 在许多应用中，我们遇到那些收敛性不能直接从我们的判别法得出的积分。一个重要的例子由积分提供

[![原书图文，第 309 页](../../scans/p0334/b002.png)](../../scans/p0334/b002.png)

由狄利克雷所研究。如果上限不是无穷大而是有限的，那么该积分是收敛的，因为函数 <img class="inline-scan" src="../../scans/p0334/i005.png" alt="原书行内记号" width="263" height="73" style="width:3.357em;height:auto;vertical-align:-0.191em"> 对所有有限的 <img class="inline-scan" src="../../scans/p0334/i006.png" alt="原书行内记号" width="66" height="52" style="width:0.843em;height:auto;vertical-align:-0.191em"> 都是连续的。

[![原书图文，第 309 页](../../scans/p0334/b003.png)](../../scans/p0334/b003.png)

它由 <a class="formula-context" data-focus="0.32996,0.18496,0.50089,0.50688" href="../../scans/p0334/b003.png" aria-label="在原书图中定位此式">见原式</a> 给出，当 <a class="formula-context" data-focus="0.55816,0.18496,0.66078,0.50688" href="../../scans/p0334/b003.png" aria-label="在原书图中定位此式">见原式</a> 时。积分 <img class="inline-scan" src="../notation/p0334/m004.png" alt="原书行内记号" width="39" height="58" style="width:0.498em;height:auto;vertical-align:-0.056em"> 的收敛性是由于被积函数符号的周期性变化，这导致来自长度为 <img class="inline-scan" src="../../scans/p0334/i007.png" alt="原书行内记号" width="41" height="30" style="width:0.523em;height:auto;vertical-align:0.000em"> 的相邻区间的贡献几乎抵消。

[![原书图文，第 309 页](../../scans/p0334/b004.png)](../../scans/p0334/b004.png)

相互抵消（图 3.32）。因此，无限多个面积之和如图 3.32 所示，其图像为 <a class="formula-context" data-focus="0.57100,0.94276,0.67841,0.98161" href="../../scans/p0334/b004.png" aria-label="在原书图中定位此式">见原式</a>。

<a id="page-335"></a>

## 第 310 页

[原始扫描页](../../scans/p0335.png)

[![原书图文，第 310 页](../../scans/p0335/b001.png)](../../scans/p0335/b001.png)

在 <i>x</i> 轴与曲线 <a class="formula-context" data-focus="0.42555,0.20293,0.54636,0.52400" href="../../scans/p0335/b001.png" aria-label="在原书图中定位此式">见原式</a> 之间，若将 <i>x</i> 轴上方的面积计为正、<i>x</i> 轴下方的面积计为负，则其收敛。

所有面积的数值之和，即积分，

[![原书图文，第 310 页](../../scans/p0335/b002.png)](../../scans/p0335/b002.png)

（可以很容易地证明它是发散的。）

函数 <img class="inline-scan" src="../../scans/p0335/i001.png" alt="原书行内记号" width="150" height="58" style="width:1.875em;height:auto;vertical-align:-0.025em"> 的交替特性解释了其不定积分 <a class="formula-context" data-focus="0.35127,0.00000,0.37862,0.30400" href="../../scans/p0335/b003.png" aria-label="在原书图中定位此式">见原式</a> 的……

[![原书图文，第 310 页](../../scans/p0335/b003.png)](../../scans/p0335/b003.png)

对所有 <img class="inline-scan" src="../../scans/p0335/i002.png" alt="原书行内记号" width="58" height="40" style="width:0.725em;height:auto;vertical-align:-0.038em"> 有界。我们利用这一事实来估计该表达式。

[![原书图文，第 310 页](../../scans/p0335/b004.png)](../../scans/p0335/b004.png)

分部积分法表明

[![原书图文，第 310 页](../../scans/p0335/b005.png)](../../scans/p0335/b005.png)

因此，当右侧的积分显然收敛时。换句话说，积分 <img class="inline-scan" src="../../scans/p0335/i003.png" alt="原书行内记号" width="36" height="54" style="width:0.450em;height:auto;vertical-align:-0.025em"> 存在。在第 <img class="inline-scan" src="../../scans/p0335/i004.png" alt="原书行内记号" width="127" height="57" style="width:1.588em;height:auto;vertical-align:-0.038em"> 节中，我们将进一步阐明一个显著的事实：<img class="inline-scan" src="../notation/p0335/m003.png" alt="原书行内记号" width="36" height="55" style="width:0.450em;height:auto;vertical-align:-0.029em"> 的值为 <img class="inline-scan" src="../notation/p0335/m004.png" alt="原书行内记号" width="120" height="74" style="width:1.500em;height:auto;vertical-align:-0.204em"> <img class="inline-scan" src="../notation/p0335/m005.png" alt="原书行内记号" width="61" height="62" style="width:0.718em;height:auto;vertical-align:-0.040em"> 代入。菲涅尔积分。显然，关于变量代换等的所有规则，对于收敛的广义积分依然有效。通常，这类变换能够导致对于  的不同、更易处理的表达式。

[![原书图文，第 310 页](../../scans/p0335/b006.png)](../../scans/p0335/b006.png)

例如，为了计算

[![原书图文，第 310 页](../../scans/p0335/b007.png)](../../scans/p0335/b007.png)

我们引入新变量 <a class="formula-context" data-focus="0.43611,0.42676,0.52781,0.58159" href="../../scans/p0335/b007.png" aria-label="在原书图中定位此式">见原式</a> 并得到

<a id="page-336"></a>

## 第 311 页

[原始扫描页](../../scans/p0336.png)

在研究反常积分的另一个例子是菲涅尔积分，它们出现在衍射理论中。

[![原书图文，第 311 页](../../scans/p0336/b001.png)](../../scans/p0336/b001.png)

代换 <img class="inline-scan" src="../notation/p0336/m001.png" alt="原书行内记号" width="238" height="66" style="width:2.856em;height:auto;vertical-align:-0.029em"> 给出

[![原书图文，第 311 页](../../scans/p0336/b002.png)](../../scans/p0336/b002.png)

分部积分，我们得到

[![原书图文，第 311 页](../../scans/p0336/b003.png)](../../scans/p0336/b003.png)

由于 <img class="inline-scan" src="../notation/p0336/m002.png" alt="原书行内记号" width="58" height="62" style="width:0.696em;height:auto;vertical-align:-0.040em"> 趋于零而 <img class="inline-scan" src="../notation/p0336/m003.png" alt="原书行内记号" width="57" height="60" style="width:0.684em;height:auto;vertical-align:-0.040em"> 趋于无穷，正如狄利克雷积分的论证那样，可知积分 <img class="inline-scan" src="../notation/p0336/m004.png" alt="原书行内记号" width="80" height="77" style="width:0.960em;height:auto;vertical-align:-0.220em"> 收敛。积分 <img class="inline-scan" src="../../scans/p0336/i004.png" alt="原书行内记号" width="76" height="75" style="width:0.912em;height:auto;vertical-align:-0.204em"> 的收敛性以完全相同的方式得到证明。

这些菲涅尔积分表明，即使被积函数不趋于零，反常积分也可能存在，前提是<img class="inline-scan" src="../../scans/p0336/i005.png" alt="原书行内记号" width="266" height="44" style="width:3.192em;height:auto;vertical-align:0.000em">事实上，即使被积函数无界，反常积分也可能存在，如下例所示。

[![原书图文，第 311 页](../../scans/p0336/b004.png)](../../scans/p0336/b004.png)

当 <img class="inline-scan" src="../notation/p0336/m005.png" alt="原书行内记号" width="306" height="76" style="width:3.672em;height:auto;vertical-align:-0.172em">，即当 <img class="inline-scan" src="../notation/p0336/m006.png" alt="原书行内记号" width="796" height="101" style="width:9.552em;height:auto;vertical-align:-0.184em">……时，被积函数变为 <img class="inline-scan" src="../notation/p0336/m007.png" alt="原书行内记号" width="902" height="100" style="width:10.824em;height:auto;vertical-align:-0.197em">，因此被积函数是无界的。然而，通过代换 <img class="inline-scan" src="../notation/p0336/m008.png" alt="原书行内记号" width="255" height="77" style="width:3.060em;height:auto;vertical-align:-0.173em">，该积分被简化为

[![原书图文，第 311 页](../../scans/p0336/b005.png)](../../scans/p0336/b005.png)

我们刚刚证明了它是收敛的。

通过变量代换，反常积分常常可以转化为正常积分。例如，变换如下：

[![原书图文，第 311 页](../../scans/p0336/b006.png)](../../scans/p0336/b006.png)

另一方面，连续函数的积分可以转化为反常积分；这种情况发生在变换 <img class="inline-scan" src="../notation/p0336/m009.png" alt="原书行内记号" width="312" height="85" style="width:3.744em;height:auto;vertical-align:-0.244em"> 使得在积分区间的终点处导数 <img class="inline-scan" src="../notation/p0336/m010.png" alt="原书行内记号" width="166" height="86" style="width:1.992em;height:auto;vertical-align:-0.244em"> 为零，从而导致 <img class="inline-scan" src="../../scans/p0336/i018.png" alt="原书行内记号" width="191" height="82" style="width:2.292em;height:auto;vertical-align:-0.204em"> 为无穷大时。

<a id="page-337"></a>

## 第 312 页

[原始扫描页](../../scans/p0337.png)

### 3.16 三角函数的微分方程 {#chapter-03-s22}

<img class="inline-scan" src="../../scans/p0337/i001.png" alt="原书行内记号" width="62" height="64" style="width:0.759em;height:auto;vertical-align:-0.049em"> 关于微分方程的引言

[![原书图文，第 312 页](../../scans/p0337/b001.png)](../../scans/p0337/b001.png)

积分不过是进入一个更为广阔的领域的第一步：与其通过积分来反求微分，即求解方程 <img class="inline-scan" src="../../scans/p0337/i002.png" alt="原书行内记号" width="325" height="81" style="width:3.786em;height:auto;vertical-align:-0.198em"> 以求得 <img class="inline-scan" src="../notation/p0337/m001.png" alt="原书行内记号" width="151" height="82" style="width:1.759em;height:auto;vertical-align:-0.214em"> 的 <img class="inline-scan" src="../notation/p0337/m002.png" alt="原书行内记号" width="339" height="81" style="width:3.950em;height:auto;vertical-align:-0.214em">，不如致力于寻找函数 <img class="inline-scan" src="../../scans/p0337/i004.png" alt="原书行内记号" width="313" height="79" style="width:3.647em;height:auto;vertical-align:-0.198em">，使其满足 <img class="inline-scan" src="../../scans/p0337/i005.png" alt="原书行内记号" width="40" height="56" style="width:0.466em;height:auto;vertical-align:-0.175em"> 之间更为一般的相互关系。以及 <img class="inline-scan" src="../../scans/p0337/i006.png" alt="原书行内记号" width="60" height="56" style="width:0.699em;height:auto;vertical-align:-0.175em"> 的导数。这类“微分方程”不仅出现在应用问题中，也出现在严格的理论语境中。这些方程的研究深入超越了本书的框架：我们将回到一些基本的……

[![原书图文，第 312 页](../../scans/p0337/b002.png)](../../scans/p0337/b002.png)

微分方程理论的某些方面将在本卷及下一卷中讨论。目前，我们仅考虑一个简单而重要的例子。我们将讨论函数 <img class="inline-scan" src="../notation/p0337/m003.png" alt="原书行内记号" width="163" height="65" style="width:1.899em;height:auto;vertical-align:-0.051em"> 和 <img class="inline-scan" src="../notation/p0337/m004.png" alt="原书行内记号" width="199" height="56" style="width:2.318em;height:auto;vertical-align:-0.168em"> 的微分方程，这些函数我们已在前面提及。

[![原书图文，第 312 页](../../scans/p0337/b003.png)](../../scans/p0337/b003.png)

虽然初等三角学中这些函数及其性质是从几何观点出发的，但我们现在摒弃对几何直观的依赖，以简洁的方式将三角函数建立在精确的分析基础之上，这符合前述的发展趋势。

<img class="inline-scan" src="../notation/p0337/m005.png" alt="原书行内记号" width="282" height="64" style="width:3.453em;height:auto;vertical-align:-0.053em"> 与 <img class="inline-scan" src="../notation/p0337/m006.png" alt="原书行内记号" width="179" height="45" style="width:2.192em;height:auto;vertical-align:-0.041em"> 由 <img class="inline-scan" src="../../scans/p0337/i013.png" alt="原书行内记号" width="40" height="41" style="width:0.490em;height:auto;vertical-align:-0.024em"> 定义：微分方程与初始条件。我们考虑微分方程

[![原书图文，第 312 页](../../scans/p0337/b004.png)](../../scans/p0337/b004.png)

旨在刻画解 <img class="inline-scan" src="../../scans/p0337/i014.png" alt="原书行内记号" width="135" height="78" style="width:1.573em;height:auto;vertical-align:-0.198em">，我们将这些解识别为正弦函数和余弦函数。任何满足 <img class="inline-scan" src="../notation/p0337/m007.png" alt="原书行内记号" width="314" height="80" style="width:3.658em;height:auto;vertical-align:-0.203em"> 的函数

[![原书图文，第 312 页](../../scans/p0337/b005.png)](../../scans/p0337/b005.png)

该方程，即对于其中 <img class="inline-scan" src="../notation/p0337/expr-10ab68e063f7c1.png" alt="原书行内公式" width="639" height="83" style="width:7.445em;height:auto;vertical-align:-0.238em"> 成立，称为一个 <img class="inline-scan" src="../notation/p0337/expr-0123ec71f50782.png" alt="原书行内公式" width="317" height="67" style="width:3.693em;height:auto;vertical-align:-0.040em">。我们立刻意识到，与一个解 <img class="inline-scan" src="../notation/p0337/m008.png" alt="原书行内记号" width="314" height="80" style="width:3.658em;height:auto;vertical-align:-0.203em"> 一起，

[![原书图文，第 312 页](../../scans/p0337/b006.png)](../../scans/p0337/b006.png)

函数 <img class="inline-scan" src="../notation/p0337/expr-29e408f7a9dded.png" alt="原书行内公式" width="479" height="81" style="width:5.581em;height:auto;vertical-align:-0.214em"> 对于任意常数 <img class="inline-scan" src="../notation/p0337/expr-688e814667490f.png" alt="原书行内公式" width="40" height="65" style="width:0.466em;height:auto;vertical-align:-0.028em"> 也是一个解，这可以通过对 <img class="inline-scan" src="../notation/p0337/expr-96fb12f8fd8f9a.png" alt="原书行内公式" width="313" height="79" style="width:3.647em;height:auto;vertical-align:-0.203em"> 关于 <img class="inline-scan" src="../notation/p0337/expr-eb3a32dcfd7935.png" alt="原书行内公式" width="61" height="46" style="width:0.711em;height:auto;vertical-align:-0.016em"> 求两次导数立即验证。同样地，可以立即看出，当 <img class="inline-scan" src="../../scans/p0337/i017.png" alt="原书行内记号" width="145" height="77" style="width:1.689em;height:auto;vertical-align:-0.186em"> 时，导数 <img class="inline-scan" src="../../scans/p0337/i018.png" alt="原书行内记号" width="340" height="81" style="width:3.961em;height:auto;vertical-align:-0.175em"> 也是一个解，当然 <img class="inline-scan" src="../../scans/p0337/i019.png" alt="原书行内记号" width="181" height="77" style="width:2.109em;height:auto;vertical-align:-0.198em"> 乘以常数因子 <img class="inline-scan" src="../notation/p0337/m009.png" alt="原书行内记号" width="54" height="44" style="width:0.629em;height:auto;vertical-align:-0.028em"> 也是如此。此外，连同 <img class="inline-scan" src="../notation/p0337/m010.png" alt="原书行内记号" width="173" height="80" style="width:2.016em;height:auto;vertical-align:-0.191em"> 和 <img class="inline-scan" src="../notation/p0337/m011.png" alt="原书行内记号" width="171" height="80" style="width:1.992em;height:auto;vertical-align:-0.191em"> 一起，任何线性组合 <img class="inline-scan" src="../../scans/p0337/i022.png" alt="原书行内记号" width="328" height="78" style="width:3.821em;height:auto;vertical-align:-0.151em"> <img class="inline-scan" src="../../scans/p0337/i023.png" alt="原书行内记号" width="509" height="78" style="width:5.930em;height:auto;vertical-align:-0.198em"> 带有常数 <img class="inline-scan" src="../notation/p0337/m012.png" alt="原书行内记号" width="62" height="59" style="width:0.722em;height:auto;vertical-align:-0.215em">。并且 <img class="inline-scan" src="../notation/p0337/m013.png" alt="原书行内记号" width="64" height="58" style="width:0.746em;height:auto;vertical-align:-0.203em"> 是解。

[![原书图文，第 312 页](../../scans/p0337/b007.png)](../../scans/p0337/b007.png)

当然，所考虑函数的充分可微性是始终被理解的。<img class="inline-scan" src="../../scans/p0337/i025.png" alt="原书行内记号" width="20" height="30" style="width:0.279em;height:auto;vertical-align:0.251em">

<a id="page-338"></a>

## 第 313 页

[原始扫描页](../../scans/p0338.png)

为了从微分方程的许多解中选出一个特定的解，需要给定“初始条件”：当 <img class="inline-scan" src="../notation/p0338/m001.png" alt="原书行内记号" width="211" height="64" style="width:2.532em;height:auto;vertical-align:-0.016em"> 时，<img class="inline-scan" src="../notation/p0338/m002.png" alt="原书行内记号" width="313" height="81" style="width:3.756em;height:auto;vertical-align:-0.220em"> 与 <img class="inline-scan" src="../notation/p0338/m003.png" alt="原书行内记号" width="364" height="84" style="width:4.368em;height:auto;vertical-align:-0.232em"> 的值分别规定为 <img class="inline-scan" src="../notation/p0338/m004.png" alt="原书行内记号" width="43" height="44" style="width:0.516em;height:auto;vertical-align:-0.076em"> 和 <img class="inline-scan" src="../notation/p0338/m005.png" alt="原书行内记号" width="42" height="65" style="width:0.504em;height:auto;vertical-align:-0.088em">。我们首先陈述：

该解由这些初值唯一确定。为了证明这一点，我们首先提出一个适用于任意解 <img class="inline-scan" src="../../scans/p0338/i004.png" alt="原书行内记号" width="60" height="44" style="width:0.720em;height:auto;vertical-align:-0.048em"> 的一般性陈述。通过将微分方程乘以 <img class="inline-scan" src="../../scans/p0338/i005.png" alt="原书行内记号" width="104" height="65" style="width:1.248em;height:auto;vertical-align:-0.024em">，由于 <img class="inline-scan" src="../notation/p0338/expr-8bb8e71bb22217.png" alt="原书行内公式" width="474" height="85" style="width:5.688em;height:auto;vertical-align:-0.233em"> 和 <img class="inline-scan" src="../notation/p0338/expr-4ed60db2a2e5c2.png" alt="原书行内公式" width="420" height="84" style="width:5.040em;height:auto;vertical-align:-0.245em">，我们得到方程

[![原书图文，第 313 页](../../scans/p0338/b001.png)](../../scans/p0338/b001.png)

可以一次积分，并蕴含

[![原书图文，第 313 页](../../scans/p0338/b002.png)](../../scans/p0338/b002.png)

其中 <img class="inline-scan" src="../notation/p0338/m006.png" alt="原书行内记号" width="37" height="44" style="width:0.444em;height:auto;vertical-align:-0.028em"> 为常数，即不依赖于 <img class="inline-scan" src="../notation/p0338/m007.png" alt="原书行内记号" width="71" height="57" style="width:0.852em;height:auto;vertical-align:-0.184em">，因此 <img class="inline-scan" src="../notation/p0338/m008.png" alt="原书行内记号" width="37" height="42" style="width:0.444em;height:auto;vertical-align:-0.040em"> 必须与左端在 <img class="inline-scan" src="../../scans/p0338/i008.png" alt="原书行内记号" width="225" height="62" style="width:2.700em;height:auto;vertical-align:-0.024em"> 时具有相同的值。因此，对于任意解 <img class="inline-scan" src="../notation/p0338/m009.png" alt="原书行内记号" width="42" height="43" style="width:0.504em;height:auto;vertical-align:-0.029em">，我们有

[![原书图文，第 313 页](../../scans/p0338/b003.png)](../../scans/p0338/b003.png)

现在，假设有两个解 <img class="inline-scan" src="../notation/p0338/m010.png" alt="原书行内记号" width="69" height="58" style="width:0.828em;height:auto;vertical-align:-0.220em"> 和 <img class="inline-scan" src="../notation/p0338/m011.png" alt="原书行内记号" width="70" height="59" style="width:0.840em;height:auto;vertical-align:-0.232em"> 具有相同的初始

[![原书图文，第 313 页](../../scans/p0338/b004.png)](../../scans/p0338/b004.png)

条件：则差值 <img class="inline-scan" src="../notation/p0338/expr-cc93b9145d818c.png" alt="原书行内公式" width="422" height="59" style="width:5.064em;height:auto;vertical-align:-0.220em"> 是满足 <a class="formula-context" data-focus="0.89051,0.02950,0.99007,0.53455" href="../../scans/p0338/b004.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0338/expr-c870fecde45ec9.png" alt="原书行内公式" width="318" height="80" style="width:3.816em;height:auto;vertical-align:-0.221em"> 的解。因此，我们有 <img class="inline-scan" src="../notation/p0338/expr-6e193ec11dbd02.png" alt="原书行内公式" width="203" height="63" style="width:2.436em;height:auto;vertical-align:-0.053em">，且对于所有的 <img class="inline-scan" src="../notation/p0338/expr-dff38c33f83514.png" alt="原书行内公式" width="534" height="80" style="width:6.408em;height:auto;vertical-align:-0.197em">，这意味着 <img class="inline-scan" src="../notation/p0338/m012.png" alt="原书行内记号" width="200" height="63" style="width:2.400em;height:auto;vertical-align:-0.029em"> 和 <img class="inline-scan" src="../notation/p0338/m013.png" alt="原书行内记号" width="225" height="67" style="width:2.700em;height:auto;vertical-align:-0.041em">，这显然证明了我们的陈述。

我们现在定义函数 <img class="inline-scan" src="../notation/p0338/m014.png" alt="原书行内记号" width="164" height="65" style="width:1.968em;height:auto;vertical-align:-0.041em"> 和 <img class="inline-scan" src="../notation/p0338/m015.png" alt="原书行内记号" width="179" height="45" style="width:2.148em;height:auto;vertical-align:-0.029em"> 为微分方程 <img class="inline-scan" src="../../scans/p0338/i012.png" alt="原书行内记号" width="597" height="82" style="width:7.164em;height:auto;vertical-align:-0.204em"> 的解，其初始条件分别为 <a class="formula-context" data-focus="0.30415,0.00000,0.43985,0.19832" href="../../scans/p0338/b005.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书图文，第 313 页](../../scans/p0338/b005.png)](../../scans/p0338/b005.png)

并且对于 <img class="inline-scan" src="../notation/p0338/m016.png" alt="原书行内记号" width="365" height="57" style="width:4.376em;height:auto;vertical-align:-0.172em">，我们在此假定这样的解存在且任意次可微，因为其证明将在稍后以更一般的背景给出（参见第 <img class="inline-scan" src="../../scans/p0338/i014.png" alt="原书行内记号" width="179" height="77" style="width:2.148em;height:auto;vertical-align:-0.192em"> 节）。

[![原书图文，第 313 页](../../scans/p0338/b006.png)](../../scans/p0338/b006.png)

方程 <img class="inline-scan" src="../notation/p0338/expr-ef4574c877a29b.png" alt="原书行内公式" width="408" height="74" style="width:4.896em;height:auto;vertical-align:-0.125em"> 中，满足 <img class="inline-scan" src="../notation/p0338/expr-ac979766206c65.png" alt="原书行内公式" width="482" height="79" style="width:5.784em;height:auto;vertical-align:-0.173em"> 且当 <img class="inline-scan" src="../notation/p0338/expr-0153ad3127adae.png" alt="原书行内公式" width="211" height="63" style="width:2.532em;height:auto;vertical-align:-0.029em"> 时，<img class="inline-scan" src="../notation/p0338/expr-5a472329d2b3bd.png" alt="原书行内公式" width="41" height="43" style="width:0.492em;height:auto;vertical-align:-0.029em"> 的唯一解即为函数 <img class="inline-scan" src="../notation/p0338/expr-a0812ec8e26a47.png" alt="原书行内公式" width="776" height="73" style="width:9.312em;height:auto;vertical-align:-0.125em">。这证明了微分方程的每一个解都是 <img class="inline-scan" src="../../scans/p0338/i015.png" alt="原书行内记号" width="180" height="44" style="width:2.160em;height:auto;vertical-align:0.000em"> 的线性组合。

[![原书图文，第 313 页](../../scans/p0338/b007.png)](../../scans/p0338/b007.png)

并且 <img class="inline-scan" src="../notation/p0338/m017.png" alt="原书行内记号" width="181" height="65" style="width:2.172em;height:auto;vertical-align:-0.029em">现在，我们从微分方程 <img class="inline-scan" src="../notation/p0338/expr-8544f94b047a46.png" alt="原书行内公式" width="409" height="74" style="width:4.908em;height:auto;vertical-align:-0.113em"> 出发，推导出三角函数的基本性质。例如，将其应用于 [1]。顺便指出，我们可以直接从方程 <img class="inline-scan" src="../notation/p0338/expr-483c4565b49fc8.png" alt="原书行内公式" width="392" height="64" style="width:5.534em;height:auto;vertical-align:-0.147em"> 推断出这些事实，该方程对 <img class="inline-scan" src="../notation/p0338/expr-a6c2cb00c8ff53.png" alt="原书行内公式" width="138" height="54" style="width:1.948em;height:auto;vertical-align:-0.047em"> 以及 <img class="inline-scan" src="../notation/p0338/expr-7340b5995b769b.png" alt="原书行内公式" width="151" height="40" style="width:2.132em;height:auto;vertical-align:-0.047em"> 均成立，并且从其等价形式 <a class="formula-context" data-focus="0.88934,0.51474,0.98779,0.66283" href="../../scans/p0338/b008.png" aria-label="在原书图中定位此式">见原式</a> <a class="formula-context" data-focus="0.00820,0.68896,0.13569,0.83704" href="../../scans/p0338/b008.png" aria-label="在原书图中定位此式">见原式</a> 中，<img class="inline-scan" src="../notation/p0338/expr-85636103f7f9d0.png" alt="原书行内公式" width="140" height="54" style="width:1.976em;height:auto;vertical-align:-0.033em"> 和 <img class="inline-scan" src="../notation/p0338/expr-2187b6879019cc.png" alt="原书行内公式" width="151" height="39" style="width:2.132em;height:auto;vertical-align:-0.033em"> 的逆函数可立即得出。

[![原书图文，第 313 页](../../scans/p0338/b008.png)](../../scans/p0338/b008.png)

<a id="page-339"></a>

## 第 314 页

[原始扫描页](../../scans/p0339.png)

函数 <img class="inline-scan" src="../notation/p0339/m001.png" alt="原书行内记号" width="349" height="65" style="width:4.106em;height:auto;vertical-align:-0.017em"> 显然，对于 <img class="inline-scan" src="../notation/p0339/m002.png" alt="原书行内记号" width="43" height="43" style="width:0.506em;height:auto;vertical-align:-0.017em">，<img class="inline-scan" src="../notation/p0339/m003.png" alt="原书行内记号" width="226" height="67" style="width:2.659em;height:auto;vertical-align:-0.040em"> 也是一个解：<img class="inline-scan" src="../notation/p0339/expr-53c809947a6ba8.png" alt="原书行内公式" width="418" height="75" style="width:5.452em;height:auto;vertical-align:-0.110em"> 由于 <img class="inline-scan" src="../notation/p0339/expr-d90b073f8886d5.png" alt="原书行内公式" width="762" height="76" style="width:9.939em;height:auto;vertical-align:-0.123em">，我们有 <a class="formula-context" data-focus="0.88774,0.16112,0.98854,0.29180" href="../../scans/p0339/b001.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0339/m004.png" alt="原书行内记号" width="376" height="80" style="width:4.424em;height:auto;vertical-align:-0.204em">，而 <img class="inline-scan" src="../notation/p0339/m005.png" alt="原书行内记号" width="599" height="83" style="width:7.047em;height:auto;vertical-align:-0.204em">故

[![原书图文，第 314 页](../../scans/p0339/b001.png)](../../scans/p0339/b001.png)

同样，我们推导出 <img class="inline-scan" src="../notation/p0339/m006.png" alt="原书行内记号" width="792" height="85" style="width:9.318em;height:auto;vertical-align:-0.239em"> 三角学的中心定理是加法公式

[![原书图文，第 314 页](../../scans/p0339/b002.png)](../../scans/p0339/b002.png)

由此，根据我们的方法，可以立即得出：首先，函数

[![原书图文，第 314 页](../../scans/p0339/b003.png)](../../scans/p0339/b003.png)

<img class="inline-scan" src="../notation/p0339/expr-3a303ff76dbe7f.png" alt="原书行内公式" width="399" height="80" style="width:4.694em;height:auto;vertical-align:-0.193em">作为……的函数<img class="inline-scan" src="../notation/p0339/expr-794227498f2d85.png" alt="原书行内公式" width="63" height="57" style="width:0.741em;height:auto;vertical-align:-0.170em">其中<img class="inline-scan" src="../notation/p0339/expr-b6dee3fbcae5e2.png" alt="原书行内公式" width="44" height="58" style="width:0.518em;height:auto;vertical-align:-0.181em">暂时保持不变，是一个解<img class="inline-scan" src="../notation/p0339/expr-ede0f764e3cc8f.png" alt="原书行内公式" width="136" height="81" style="width:1.600em;height:auto;vertical-align:-0.217em">微分方程的<img class="inline-scan" src="../notation/p0339/expr-5f184adfc82847.png" alt="原书行内公式" width="409" height="74" style="width:4.812em;height:auto;vertical-align:-0.146em">满足的<img class="inline-scan" src="../notation/p0339/m007.png" alt="原书行内记号" width="210" height="62" style="width:2.471em;height:auto;vertical-align:-0.017em">初始条件<img class="inline-scan" src="../notation/p0339/m008.png" alt="原书行内记号" width="607" height="79" style="width:7.141em;height:auto;vertical-align:-0.217em">且<img class="inline-scan" src="../notation/p0339/m009.png" alt="原书行内记号" width="256" height="84" style="width:3.012em;height:auto;vertical-align:-0.240em"><img class="inline-scan" src="../../scans/p0339/i001.png" alt="原书行内记号" width="421" height="77" style="width:4.953em;height:auto;vertical-align:-0.176em">现在，正如前文所述立即验证的那样，满足 <img class="inline-scan" src="../notation/p0339/m010.png" alt="原书行内记号" width="307" height="81" style="width:3.612em;height:auto;vertical-align:-0.228em"> 和 <img class="inline-scan" src="../notation/p0339/expr-740294d46360f4.png" alt="原书行内公式" width="328" height="83" style="width:3.859em;height:auto;vertical-align:-0.216em"> 且等于 <img class="inline-scan" src="../notation/p0339/expr-39d458b4f302ee.png" alt="原书行内公式" width="611" height="71" style="width:7.188em;height:auto;vertical-align:-0.110em"> 的解只有一个。因此，对于我们的解 <img class="inline-scan" src="../notation/p0339/expr-48a4d1a474ca00.png" alt="原书行内公式" width="398" height="80" style="width:4.682em;height:auto;vertical-align:-0.204em">，我们立即得到表达式

[![原书图文，第 314 页](../../scans/p0339/b004.png)](../../scans/p0339/b004.png)

正如我们要证明的那样。

本节所述内容已足以表明，如何完全以分析方式引入三角函数，而无需任何几何参照。

在不进一步详述的情况下，我们指出以下结论：数 <img class="inline-scan" src="../../scans/p0339/i003.png" alt="原书行内记号" width="87" height="77" style="width:1.024em;height:auto;vertical-align:-0.188em"> 现已可定义为使 <img class="inline-scan" src="../notation/p0339/m012.png" alt="原书行内记号" width="364" height="63" style="width:4.282em;height:auto;vertical-align:-0.040em"> 成立的最小正 <img class="inline-scan" src="../notation/p0339/m011.png" alt="原书行内记号" width="44" height="40" style="width:0.518em;height:auto;vertical-align:-0.005em"> 值。三角函数的周期性同样可从分析学方法中轻易得出。

我们还会回到用无穷幂级数从分析上构造三角函数的问题（见[第 5.5 节 b](chapter-05.md#chapter-05-s5)）。

### 习题 {#chapter-03-s23}

[![习题](../../scans/p0339/b005.png)](../../scans/p0339/b005.png)

第 3.1 节，第 201 页

[![原书图文，第 314 页](../../scans/p0339/b006.png)](../../scans/p0339/b006.png)

<img class="inline-scan" src="../notation/p0339/m013.png" alt="原书行内记号" width="91" height="72" style="width:1.071em;height:auto;vertical-align:-0.170em">计算多项式<img class="inline-scan" src="../notation/p0339/m014.png" alt="原书行内记号" width="143" height="72" style="width:1.682em;height:auto;vertical-align:-0.170em">从方程<img class="inline-scan" src="../notation/p0339/m015.png" alt="原书行内记号" width="122" height="71" style="width:1.435em;height:auto;vertical-align:-0.157em">计算<img class="inline-scan" src="../notation/p0339/m016.png" alt="原书行内记号" width="141" height="72" style="width:1.659em;height:auto;vertical-align:-0.169em">从方程

[![原书图文，第 314 页](../../scans/p0339/b007.png)](../../scans/p0339/b007.png)

<a id="page-340"></a>

## 第 315 页

[原始扫描页](../../scans/p0340.png)

<img class="inline-scan" src="../../scans/p0340/i001.png" alt="原书行内记号" width="57" height="56" style="width:0.742em;height:auto;vertical-align:-0.026em">求如下极限：<img class="inline-scan" src="../../scans/p0340/i002.png" alt="原书行内记号" width="199" height="41" style="width:2.590em;height:auto;vertical-align:-0.026em">绝对值的<img class="inline-scan" src="../../scans/p0340/i003.png" alt="原书行内记号" width="105" height="57" style="width:1.367em;height:auto;vertical-align:-0.026em">导数 of<img class="inline-scan" src="../notation/p0340/m001.png" alt="原书行内记号" width="97" height="76" style="width:1.265em;height:auto;vertical-align:-0.201em">在点<img class="inline-scan" src="../notation/p0340/m002.png" alt="原书行内记号" width="213" height="59" style="width:2.778em;height:auto;vertical-align:-0.018em"><img class="inline-scan" src="../notation/p0340/m003.png" alt="原书行内记号" width="750" height="89" style="width:9.783em;height:auto;vertical-align:-0.331em">对所有<img class="inline-scan" src="../notation/p0340/m004.png" alt="原书行内记号" width="60" height="54" style="width:0.783em;height:auto;vertical-align:-0.188em">则 f 是一个次数至多为

[![原书图文，第 315 页](../../scans/p0340/b001.png)](../../scans/p0340/b001.png)

<img class="inline-scan" src="../notation/p0340/m005.png" alt="原书行内记号" width="213" height="69" style="width:2.763em;height:auto;vertical-align:-0.187em"> 反之亦然。

<img class="inline-scan" src="../../scans/p0340/i008.png" alt="原书行内记号" width="58" height="55" style="width:0.757em;height:auto;vertical-align:-0.052em"> 确定有理函数 <img class="inline-scan" src="../../scans/p0340/i009.png" alt="原书行内记号" width="30" height="37" style="width:0.391em;height:auto;vertical-align:-0.013em"> 的形式，使得

[![原书图文，第 315 页](../../scans/p0340/b002.png)](../../scans/p0340/b002.png)

5. 用归纳法证明，乘积的 <a class="formula-context" data-focus="0.44676,0.71181,0.48678,1.00000" href="../../scans/p0340/b002.png" aria-label="在原书图中定位此式">见原式</a> 阶导数可按如下法则（莱布尼茨法则）求得：

[![原书图文，第 315 页](../../scans/p0340/b003.png)](../../scans/p0340/b003.png)

这里 <a class="formula-context" data-focus="0.08465,0.37570,0.20149,0.44519" href="../../scans/p0340/b003.png" aria-label="在原书图中定位此式">见原式</a> (;) <a class="formula-context" data-focus="0.27896,0.37570,0.42089,0.44519" href="../../scans/p0340/b003.png" aria-label="在原书图中定位此式">见原式</a> 等表示二项式系数。

<img class="inline-scan" src="../notation/p0340/m006.png" alt="原书行内记号" width="59" height="57" style="width:0.731em;height:auto;vertical-align:0.058em">证明：！<img class="inline-scan" src="../notation/p0340/m007.png" alt="原书行内记号" width="238" height="65" style="width:2.950em;height:auto;vertical-align:0.046em">第 3.2 节，第 206 页<img class="inline-scan" src="../notation/p0340/m008.png" alt="原书行内记号" width="56" height="57" style="width:0.730em;height:auto;vertical-align:-0.069em">设<img class="inline-scan" src="../notation/p0340/m009.png" alt="原书行内记号" width="838" height="71" style="width:10.930em;height:auto;vertical-align:-0.200em">证明<img class="inline-scan" src="../notation/p0340/m010.png" alt="原书行内记号" width="71" height="71" style="width:0.926em;height:auto;vertical-align:-0.187em">可以表示为的线性组合<img class="inline-scan" src="../notation/p0340/m011.png" alt="原书行内记号" width="40" height="52" style="width:0.521em;height:auto;vertical-align:-0.175em">且<img class="inline-scan" src="../notation/p0340/m012.png" alt="原书行内记号" width="82" height="68" style="width:1.068em;height:auto;vertical-align:-0.188em">即，在……处<img class="inline-scan" src="../notation/p0340/m013.png" alt="原书行内记号" width="50" height="62" style="width:0.652em;height:auto;vertical-align:-0.304em">且<img class="inline-scan" src="../notation/p0340/m014.png" alt="原书行内记号" width="40" height="63" style="width:0.522em;height:auto;vertical-align:-0.317em">是常数。将所有高阶导数表示为的线性组合<img class="inline-scan" src="../notation/p0340/m015.png" alt="原书行内记号" width="62" height="66" style="width:0.793em;height:auto;vertical-align:-0.184em">且<img class="inline-scan" src="../notation/p0340/m016.png" alt="原书行内记号" width="60" height="52" style="width:0.768em;height:auto;vertical-align:-0.184em"><img class="inline-scan" src="../notation/p0340/m017.png" alt="原书行内记号" width="94" height="60" style="width:1.214em;height:auto;vertical-align:-0.057em">求<img class="inline-scan" src="../notation/p0340/m018.png" alt="原书行内记号" width="107" height="57" style="width:1.382em;height:auto;vertical-align:-0.044em">导数 of<img class="inline-scan" src="../notation/p0340/m019.png" alt="原书行内记号" width="272" height="60" style="width:3.513em;height:auto;vertical-align:-0.031em">在<img class="inline-scan" src="../notation/p0340/m020.png" alt="原书行内记号" width="213" height="69" style="width:2.751em;height:auto;vertical-align:-0.173em">然后，关于<img class="inline-scan" src="../notation/p0340/m021.png" alt="原书行内记号" width="348" height="76" style="width:4.495em;height:auto;vertical-align:-0.199em">

[![原书图文，第 315 页](../../scans/p0340/b004.png)](../../scans/p0340/b004.png)

3.3 节，第 217 页 <img class="inline-scan" src="../../scans/p0340/i012.png" alt="原书行内记号" width="54" height="55" style="width:0.704em;height:auto;vertical-align:-0.039em"> 求 <img class="inline-scan" src="../../scans/p0340/i013.png" alt="原书行内记号" width="350" height="85" style="width:4.565em;height:auto;vertical-align:-0.313em"> <img class="inline-scan" src="../notation/p0340/m022.png" alt="原书行内记号" width="60" height="57" style="width:0.783em;height:auto;vertical-align:-0.031em"> 的导数：<img class="inline-scan" src="../notation/p0340/m023.png" alt="原书行内记号" width="367" height="81" style="width:4.787em;height:auto;vertical-align:-0.305em">（即对数）

[![原书图文，第 315 页](../../scans/p0340/b005.png)](../../scans/p0340/b005.png)

将 <img class="inline-scan" src="../notation/p0340/expr-4ffe31f74b23a2.png" alt="原书行内公式" width="126" height="72" style="width:1.635em;height:auto;vertical-align:-0.187em"> 以 <img class="inline-scan" src="../notation/p0340/expr-1e05f276f43d70.png" alt="原书行内公式" width="515" height="72" style="width:6.681em;height:auto;vertical-align:-0.174em"> <img class="inline-scan" src="../../scans/p0340/i018.png" alt="原书行内记号" width="57" height="55" style="width:0.743em;height:auto;vertical-align:-0.039em"> 为底，系数 <img class="inline-scan" src="../../scans/p0340/i019.png" alt="原书行内记号" width="379" height="69" style="width:4.943em;height:auto;vertical-align:-0.170em"> 应满足什么条件，使得

[![原书图文，第 315 页](../../scans/p0340/b006.png)](../../scans/p0340/b006.png)

处处具有有限导数，且该导数永不等于零？

[![原书图文，第 315 页](../../scans/p0340/b007.png)](../../scans/p0340/b007.png)

4. 证明 <img class="inline-scan" src="../notation/p0340/expr-ff8f58990d61ff.png" alt="原书行内公式" width="828" height="84" style="width:10.800em;height:auto;vertical-align:-0.214em">，其中 <img class="inline-scan" src="../notation/p0340/expr-b0e94fd12397d3.png" alt="原书行内公式" width="158" height="73" style="width:2.061em;height:auto;vertical-align:-0.201em"> 是次数为 <img class="inline-scan" src="../notation/p0340/m024.png" alt="原书行内记号" width="55" height="40" style="width:0.717em;height:auto;vertical-align:-0.030em"> 的多项式。建立递推关系。

[![原书图文，第 315 页](../../scans/p0340/b008.png)](../../scans/p0340/b008.png)

<img class="inline-scan" src="../../scans/p0340/i021.png" alt="原书行内记号" width="92" height="57" style="width:1.200em;height:auto;vertical-align:0.013em"> 应用莱布尼茨法则至

[![原书图文，第 315 页](../../scans/p0340/b009.png)](../../scans/p0340/b009.png)

<a id="page-341"></a>

## 第 316 页

[原始扫描页](../../scans/p0341.png)

获得递推关系式

[![原书图文，第 316 页](../../scans/p0341/b001.png)](../../scans/p0341/b001.png)

<img class="inline-scan" src="../../scans/p0341/i001.png" alt="原书行内记号" width="91" height="57" style="width:1.174em;height:auto;vertical-align:0.000em"> 结合问题 <img class="inline-scan" src="../notation/p0341/m001.png" alt="原书行内记号" width="40" height="57" style="width:0.516em;height:auto;vertical-align:-0.030em"> 和 <img class="inline-scan" src="../notation/p0341/m002.png" alt="原书行内记号" width="56" height="68" style="width:0.723em;height:auto;vertical-align:-0.185em"> 的递推关系，得到微分方程

[![原书图文，第 316 页](../../scans/p0341/b002.png)](../../scans/p0341/b002.png)

满足 <img class="inline-scan" src="../notation/p0341/m003.png" alt="原书行内记号" width="178" height="72" style="width:2.297em;height:auto;vertical-align:-0.185em"> <img class="inline-scan" src="../../scans/p0341/i003.png" alt="原书行内记号" width="58" height="56" style="width:0.748em;height:auto;vertical-align:-0.013em">，求多项式解。

[![原书图文，第 316 页](../../scans/p0341/b003.png)](../../scans/p0341/b003.png)

微分方程 <a class="formula-context" data-focus="0.36206,0.13858,0.65198,0.24022" href="../../scans/p0341/b003.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0341/expr-817be145502360.png" alt="原书行内公式" width="95" height="58" style="width:1.086em;height:auto;vertical-align:0.007em"> 的若 <a class="formula-context" data-focus="0.12239,0.30406,0.26119,0.41882" href="../../scans/p0341/b003.png" aria-label="在原书图中定位此式">见原式</a> 且 <a class="formula-context" data-focus="0.29880,0.30406,0.47795,0.41882" href="../../scans/p0341/b003.png" aria-label="在原书图中定位此式">见原式</a> 成立，则证明关系式 <img class="inline-scan" src="../../scans/p0341/i004.png" alt="原书行内记号" width="58" height="55" style="width:0.748em;height:auto;vertical-align:-0.013em">。求多项式解。

[![原书图文，第 316 页](../../scans/p0341/b004.png)](../../scans/p0341/b004.png)

微分方程的

[![原书图文，第 316 页](../../scans/p0341/b005.png)](../../scans/p0341/b005.png)

10. 利用二项式定理确定多项式 <a class="formula-context" data-focus="0.45794,0.14215,0.80571,0.19705" href="../../scans/p0341/b005.png" aria-label="在原书图中定位此式">见原式</a>。

<img class="inline-scan" src="../notation/p0341/expr-08bc0f53565a6f.png" alt="原书行内公式" width="131" height="59" style="width:1.690em;height:auto;vertical-align:-0.056em"> 设 <a class="formula-context" data-focus="0.16075,0.27792,0.67636,0.33282" href="../../scans/p0341/b005.png" aria-label="在原书图中定位此式">见原式</a> ... <img class="inline-scan" src="../notation/p0341/expr-5a9892ffab7a81.png" alt="原书行内公式" width="95" height="63" style="width:1.226em;height:auto;vertical-align:-0.301em"> 证明 <img class="inline-scan" src="../notation/p0341/m004.png" alt="原书行内记号" width="55" height="56" style="width:0.710em;height:auto;vertical-align:-0.004em"> 第 3.4 节，第 223 页。该 <img class="inline-scan" src="../notation/p0341/m005.png" alt="原书行内记号" width="428" height="81" style="width:5.523em;height:auto;vertical-align:-0.301em"> 满足方程

[![原书图文，第 316 页](../../scans/p0341/b006.png)](../../scans/p0341/b006.png)

<img class="inline-scan" src="../notation/p0341/expr-7eebb5a58196be.png" alt="原书行内公式" width="342" height="82" style="width:4.413em;height:auto;vertical-align:-0.314em"> 是可微的，要么 <a class="formula-context" data-focus="0.59823,0.39358,0.74874,0.69165" href="../../scans/p0341/b006.png" aria-label="在原书图中定位此式">见原式</a>，要么 <img class="inline-scan" src="../notation/p0341/expr-d013308f77610f.png" alt="原书行内公式" width="369" height="79" style="width:4.761em;height:auto;vertical-align:-0.288em"> <img class="inline-scan" src="../notation/p0341/expr-fdd109cdc9e0e4.png" alt="原书行内公式" width="122" height="71" style="width:1.574em;height:auto;vertical-align:-0.185em">。如果 <img class="inline-scan" src="../notation/p0341/expr-1b76a4a8a849ac.png" alt="原书行内公式" width="150" height="81" style="width:1.935em;height:auto;vertical-align:-0.314em"> 是连续的，那么 <img class="inline-scan" src="../notation/p0341/expr-829647058d5459.png" alt="原书行内公式" width="300" height="81" style="width:3.871em;height:auto;vertical-align:-0.288em"> 或 <img class="inline-scan" src="../notation/p0341/expr-c919f832429f97.png" alt="原书行内公式" width="370" height="81" style="width:4.774em;height:auto;vertical-align:-0.288em"> 至少有一个成立。

<a id="page-342"></a>

## 第 317 页

[原始扫描页](../../scans/p0342.png)

[![原书图文，第 317 页](../../scans/p0342/b001.png)](../../scans/p0342/b001.png)

<img class="inline-scan" src="../../scans/p0342/i001.png" alt="原书行内记号" width="58" height="54" style="width:0.748em;height:auto;vertical-align:-0.013em"> 若一个可微的 <img class="inline-scan" src="../../scans/p0342/i002.png" alt="原书行内记号" width="426" height="79" style="width:5.497em;height:auto;vertical-align:-0.284em"> 满足方程

[![原书图文，第 317 页](../../scans/p0342/b002.png)](../../scans/p0342/b002.png)

<img class="inline-scan" src="../../scans/p0342/i003.png" alt="原书行内记号" width="57" height="55" style="width:0.735em;height:auto;vertical-align:-0.039em"> 证明：若 <img class="inline-scan" src="../../scans/p0342/i004.png" alt="原书行内记号" width="144" height="82" style="width:1.856em;height:auto;vertical-align:-0.309em"> 连续且

[![原书图文，第 317 页](../../scans/p0342/b003.png)](../../scans/p0342/b003.png)

<img class="inline-scan" src="../notation/p0342/m001.png" alt="原书行内记号" width="294" height="80" style="width:3.794em;height:auto;vertical-align:-0.301em"> 恒等于零。

**第 3.5 节，[第 228 页](chapter-03.md#page-253)**

1. 证明公式

sinh <i>a</i> + sinh <i>b</i> = 2 sinh((<i>a</i> + <i>b</i>)/2) cosh((<i>a</i> − <i>b</i>)/2)。

写出 sinh <i>a</i> − sinh <i>b</i>、cosh <i>a</i> + cosh <i>b</i>、cosh <i>a</i> − cosh <i>b</i> 的类似公式。

[![原书图文，第 317 页](../../scans/p0342/b005.png)](../../scans/p0342/b005.png)

<img class="inline-scan" src="../notation/p0342/m003.png" alt="原书行内记号" width="60" height="56" style="width:0.770em;height:auto;vertical-align:-0.031em">表达<img class="inline-scan" src="../notation/p0342/m004.png" alt="原书行内记号" width="410" height="71" style="width:5.262em;height:auto;vertical-align:-0.185em">就……而言<img class="inline-scan" src="../notation/p0342/m005.png" alt="原书行内记号" width="207" height="59" style="width:2.657em;height:auto;vertical-align:-0.031em">且<img class="inline-scan" src="../notation/p0342/m006.png" alt="原书行内记号" width="223" height="60" style="width:2.862em;height:auto;vertical-align:-0.044em">表达双曲余切<img class="inline-scan" src="../notation/p0342/expr-d2c219edbbe6b3.png" alt="原书行内公式" width="245" height="70" style="width:3.161em;height:auto;vertical-align:-0.186em">关于 coth 的表述<img class="inline-scan" src="../notation/p0342/expr-ca9ef2448f8cbe.png" alt="原书行内公式" width="41" height="39" style="width:0.529em;height:auto;vertical-align:-0.031em">且双曲余切<img class="inline-scan" src="../notation/p0342/expr-0c063402f2195c.png" alt="原书行内公式" width="58" height="58" style="width:0.748em;height:auto;vertical-align:-0.044em">表达<a class="formula-context" data-focus="0.14915,0.31726,0.23959,0.36517" href="../../scans/p0342/b005.png" aria-label="在原书图中定位此式">见原式</a>且<img class="inline-scan" src="../notation/p0342/expr-a06941c85da1bb.png" alt="原书行内公式" width="246" height="80" style="width:3.174em;height:auto;vertical-align:-0.249em">就……而言<img class="inline-scan" src="../notation/p0342/expr-18cfc32baa3d09.png" alt="原书行内公式" width="224" height="60" style="width:2.890em;height:auto;vertical-align:-0.043em"><img class="inline-scan" src="../notation/p0342/m007.png" alt="原书行内记号" width="61" height="57" style="width:0.787em;height:auto;vertical-align:-0.056em">计算悬链线所围成的面积<img class="inline-scan" src="../notation/p0342/m008.png" alt="原书行内记号" width="382" height="79" style="width:4.929em;height:auto;vertical-align:-0.198em">纵坐标<img class="inline-scan" src="../notation/p0342/m009.png" alt="原书行内记号" width="198" height="43" style="width:2.541em;height:auto;vertical-align:-0.044em">且<img class="inline-scan" src="../notation/p0342/m010.png" alt="原书行内记号" width="214" height="70" style="width:2.747em;height:auto;vertical-align:-0.185em">并且<i>x</i>轴。3.6 节，第 236 页 1.确定 <a class="formula-context" data-focus="0.84521,0.72633,0.98981,0.77424" href="../../scans/p0342/b005.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0342/expr-67801f0e70c247.png" alt="原书行内公式" width="57" height="63" style="width:0.735em;height:auto;vertical-align:-0.315em"> 的极大值、极小值及拐点。讨论 <a class="formula-context" data-focus="0.49480,0.76956,0.73489,0.81747" href="../../scans/p0342/b005.png" aria-label="在原书图中定位此式">见原式</a> 根的性质。2.给定抛物线 <img class="inline-scan" src="../notation/p0342/expr-0868d8e2f5f14c.png" alt="原书行内公式" width="574" height="84" style="width:7.406em;height:auto;vertical-align:-0.302em"> 及其内一点 <img class="inline-scan" src="../notation/p0342/expr-b24df729919002.png" alt="原书行内公式" width="531" height="71" style="width:6.852em;height:auto;vertical-align:-0.160em"> <a class="formula-context" data-focus="0.12972,0.86749,0.27240,0.91540" href="../../scans/p0342/b005.png" aria-label="在原书图中定位此式">见原式</a>，求从 <img class="inline-scan" src="../notation/p0342/expr-ca2c70e19553b3.png" alt="原书行内公式" width="55" height="56" style="width:0.710em;height:auto;vertical-align:-0.031em"> 到抛物线上一点 <img class="inline-scan" src="../notation/p0342/expr-0d8aed4b3c8f84.png" alt="原书行内公式" width="56" height="69" style="width:0.723em;height:auto;vertical-align:-0.186em">，再至抛物线焦点 <a class="formula-context" data-focus="0.90863,0.91072,0.99092,0.95864" href="../../scans/p0342/b005.png" aria-label="在原书图中定位此式">见原式</a> <a class="formula-context" data-focus="0.00712,0.95297,0.14129,1.00000" href="../../scans/p0342/b005.png" aria-label="在原书图中定位此式">见原式</a> 的最短路径（由两条线段组成）。证明：角 <img class="inline-scan" src="../notation/p0342/expr-3cbc9584526573.png" alt="原书行内公式" width="165" height="69" style="width:2.129em;height:auto;vertical-align:-0.186em"> 被抛物线的法线平分，且角 <img class="inline-scan" src="../../scans/p0342/i007.png" alt="原书行内记号" width="106" height="66" style="width:1.368em;height:auto;vertical-align:-0.181em"> 平行于抛物线的轴（抛物镜原理）。

<img class="inline-scan" src="../../scans/p0342/i008.png" alt="原书行内记号" width="58" height="54" style="width:0.748em;height:auto;vertical-align:-0.013em"> 在所有底边给定且顶角给定的三角形中，等腰三角形的面积最大。

<img class="inline-scan" src="../../scans/p0342/i009.png" alt="原书行内记号" width="57" height="55" style="width:0.735em;height:auto;vertical-align:-0.013em"> 在所有底边和面积给定的三角形中，等腰三角形的顶角最大。

<img class="inline-scan" src="../../scans/p0342/i010.png" alt="原书行内记号" width="91" height="56" style="width:1.174em;height:auto;vertical-align:0.000em"> 在所有面积给定的三角形中，等边三角形的周长最小。

<img class="inline-scan" src="../../scans/p0342/i011.png" alt="原书行内记号" width="91" height="56" style="width:1.174em;height:auto;vertical-align:-0.013em"> 在所有周长给定的三角形中，等边三角形的面积最大。

<img class="inline-scan" src="../../scans/p0342/i012.png" alt="原书行内记号" width="91" height="57" style="width:1.174em;height:auto;vertical-align:-0.026em"> 在所有内接于圆的三角形中，等边三角形的面积最大。

[![原书图文，第 317 页](../../scans/p0342/b006.png)](../../scans/p0342/b006.png)

8. 证明：若 <img class="inline-scan" src="../notation/p0342/expr-8d7c1a8eb1d462.png" alt="原书行内公式" width="197" height="79" style="width:2.542em;height:auto;vertical-align:-0.300em"> 且 <a class="formula-context" data-focus="0.39077,0.06198,0.53381,0.89981" href="../../scans/p0342/b006.png" aria-label="在原书图中定位此式">见原式</a>

<a id="page-343"></a>

## 第 318 页

[原始扫描页](../../scans/p0343.png)

<img class="inline-scan" src="../notation/p0343/m001.png" alt="原书行内记号" width="60" height="57" style="width:0.766em;height:auto;vertical-align:-0.043em"> 证明不等式 <img class="inline-scan" src="../notation/p0343/m002.png" alt="原书行内记号" width="1116" height="76" style="width:14.247em;height:auto;vertical-align:-0.209em"> <img class="inline-scan" src="../notation/p0343/m003.png" alt="原书行内记号" width="93" height="56" style="width:1.187em;height:auto;vertical-align:-0.042em"> 证明 <img class="inline-scan" src="../notation/p0343/m004.png" alt="原书行内记号" width="761" height="75" style="width:9.715em;height:auto;vertical-align:-0.208em">

[![原书图文，第 318 页](../../scans/p0343/b001.png)](../../scans/p0343/b001.png)

<img class="inline-scan" src="../notation/p0343/m005.png" alt="原书行内记号" width="131" height="58" style="width:1.672em;height:auto;vertical-align:-0.018em"> 给定 <img class="inline-scan" src="../notation/p0343/m006.png" alt="原书行内记号" width="502" height="74" style="width:6.409em;height:auto;vertical-align:-0.222em">……<img class="inline-scan" src="../notation/p0343/m007.png" alt="原书行内记号" width="285" height="72" style="width:3.638em;height:auto;vertical-align:-0.197em">，求 <img class="inline-scan" src="../notation/p0343/m008.png" alt="原书行内记号" width="212" height="60" style="width:2.706em;height:auto;vertical-align:-0.082em"> 的最小值。利用此结果，用数学归纳法证明 <img class="inline-scan" src="../../scans/p0343/i002.png" alt="原书行内记号" width="102" height="72" style="width:1.302em;height:auto;vertical-align:-0.191em">。

[![原书图文，第 318 页](../../scans/p0343/b002.png)](../../scans/p0343/b002.png)

.<img class="inline-scan" src="../notation/p0343/m009.png" alt="原书行内记号" width="221" height="97" style="width:2.821em;height:auto;vertical-align:-0.490em">给定<img class="inline-scan" src="../notation/p0343/m010.png" alt="原书行内记号" width="39" height="39" style="width:0.498em;height:auto;vertical-align:0.008em">定数<img class="inline-scan" src="../notation/p0343/m011.png" alt="原书行内记号" width="85" height="56" style="width:1.085em;height:auto;vertical-align:-0.209em">... ,<img class="inline-scan" src="../notation/p0343/m012.png" alt="原书行内记号" width="92" height="54" style="width:1.174em;height:auto;vertical-align:-0.171em">确定<img class="inline-scan" src="../notation/p0343/m013.png" alt="原书行内记号" width="40" height="37" style="width:0.511em;height:auto;vertical-align:0.059em">从而<img class="inline-scan" src="../notation/p0343/m014.png" alt="原书行内记号" width="384" height="97" style="width:4.902em;height:auto;vertical-align:-0.426em"><img class="inline-scan" src="../notation/p0343/m015.png" alt="原书行内记号" width="51" height="59" style="width:0.651em;height:auto;vertical-align:-0.055em">一个最小值。

<img class="inline-scan" src="../notation/p0343/m016.png" alt="原书行内记号" width="119" height="71" style="width:1.519em;height:auto;vertical-align:-0.170em"> 最小化 <img class="inline-scan" src="../notation/p0343/m017.png" alt="原书行内记号" width="451" height="94" style="width:5.757em;height:auto;vertical-align:-0.336em">，其中 <img class="inline-scan" src="../notation/p0343/m018.png" alt="原书行内记号" width="232" height="73" style="width:2.962em;height:auto;vertical-align:-0.196em"> <img class="inline-scan" src="../../scans/p0343/i003.png" alt="原书行内记号" width="91" height="55" style="width:1.162em;height:auto;vertical-align:0.000em"> 绘制该函数的图像

[![原书图文，第 318 页](../../scans/p0343/b003.png)](../../scans/p0343/b003.png)

证明该函数在 <img class="inline-scan" src="../../scans/p0343/i004.png" alt="原书行内记号" width="212" height="56" style="width:2.706em;height:auto;vertical-align:-0.026em"> 处连续。该函数是否有极大值、极小值或拐点？

<img class="inline-scan" src="../../scans/p0343/i005.png" alt="原书行内记号" width="128" height="57" style="width:1.634em;height:auto;vertical-align:-0.026em"> 求 <img class="inline-scan" src="../../scans/p0343/i006.png" alt="原书行内记号" width="35" height="33" style="width:0.447em;height:auto;vertical-align:0.026em"> 使得

[![原书图文，第 318 页](../../scans/p0343/b004.png)](../../scans/p0343/b004.png)

对所有正 <img class="inline-scan" src="../notation/p0343/expr-bc9582a3acffbd.png" alt="原书行内公式" width="61" height="42" style="width:0.779em;height:auto;vertical-align:-0.042em">（提示：已知 <img class="inline-scan" src="../notation/p0343/expr-d60c4a63e6d143.png" alt="原书行内公式" width="443" height="77" style="width:5.655em;height:auto;vertical-align:-0.208em"> 单调递减，<img class="inline-scan" src="../notation/p0343/expr-667cdcd8b859e4.png" alt="原书行内公式" width="377" height="77" style="width:4.813em;height:auto;vertical-align:-0.209em"> 单调递增，极限为 <img class="inline-scan" src="../notation/p0343/expr-b8c0b6d59b300b.png" alt="原书行内公式" width="35" height="40" style="width:0.447em;height:auto;vertical-align:-0.018em">。）

<img class="inline-scan" src="../../scans/p0343/i007.png" alt="原书行内记号" width="255" height="70" style="width:3.255em;height:auto;vertical-align:-0.191em"> 求一点，使得该点到三角形三边的距离之和为最小。

<a class="formula-context" data-focus="0.03836,0.05920,0.07185,0.13440" href="../../scans/p0343/b005.png" aria-label="在原书图中定位此式">见原式</a> 求使到各顶点的距离之和为 a 的点。

[![原书图文，第 318 页](../../scans/p0343/b005.png)](../../scans/p0343/b005.png)

16. 证明下列不等式：

在 <img class="inline-scan" src="../notation/p0343/m019.png" alt="原书行内记号" width="726" height="83" style="width:9.229em;height:auto;vertical-align:-0.309em"> 上 <img class="inline-scan" src="../notation/p0343/m020.png" alt="原书行内记号" width="185" height="71" style="width:2.352em;height:auto;vertical-align:-0.169em"> 证明：<img class="inline-scan" src="../notation/p0343/expr-0603c8ae1d4d70.png" alt="原书行内公式" width="89" height="71" style="width:1.136em;height:auto;vertical-align:-0.184em"> 每一条 <img class="inline-scan" src="../notation/p0343/expr-389dc78e691fc2.png" alt="原书行内公式" width="102" height="42" style="width:1.302em;height:auto;vertical-align:-0.044em"> 位于区间内的部分都位于连接其端点的弦之上。

<img class="inline-scan" src="../notation/p0343/expr-dc8cdfdf178831.png" alt="原书行内公式" width="88" height="70" style="width:1.123em;height:auto;vertical-align:-0.183em">在区间 <img class="inline-scan" src="../notation/p0343/expr-d4431b48be07d1.png" alt="原书行内公式" width="186" height="71" style="width:2.374em;height:auto;vertical-align:-0.157em"> <img class="inline-scan" src="../notation/p0343/expr-31bfc279a4adcf.png" alt="原书行内公式" width="128" height="59" style="width:1.634em;height:auto;vertical-align:-0.030em"> 内的任意一点，曲线位于该点的切线之下。设 f 为在区间 <img class="inline-scan" src="../notation/p0343/expr-8fbb76451c14c8.png" alt="原书行内公式" width="187" height="72" style="width:2.387em;height:auto;vertical-align:-0.157em"> <a class="formula-context" data-focus="0.03836,0.84807,0.07260,0.92327" href="../../scans/p0343/b005.png" aria-label="在原书图中定位此式">见原式</a> 上具有二阶导数的函数。证明：问题 22 中的条件 <img class="inline-scan" src="../notation/p0343/expr-a5b05d7799ac3c.png" alt="原书行内公式" width="41" height="40" style="width:0.523em;height:auto;vertical-align:-0.030em"> 或 <img class="inline-scan" src="../notation/p0343/expr-b6e6f48cdc9155.png" alt="原书行内公式" width="38" height="59" style="width:0.485em;height:auto;vertical-align:-0.042em"> 中至少有一个是充分的。

<a id="page-344"></a>

## 第 319 页

[原始扫描页](../../scans/p0344.png)

<img class="inline-scan" src="../../scans/p0344/i001.png" alt="原书行内记号" width="86" height="70" style="width:1.122em;height:auto;vertical-align:-0.183em"> 证明该条件

[![原书图文，第 319 页](../../scans/p0344/b001.png)](../../scans/p0344/b001.png)

对于 <img class="inline-scan" src="../notation/p0344/expr-3a90b093a2bedd.png" alt="原书行内公式" width="168" height="71" style="width:2.191em;height:auto;vertical-align:-0.187em"> 中所有的 <img class="inline-scan" src="../notation/p0344/expr-1ffae7a22ffa5e.png" alt="原书行内公式" width="43" height="38" style="width:0.561em;height:auto;vertical-align:0.009em"> 和 <img class="inline-scan" src="../notation/p0344/expr-0d60f6a058436c.png" alt="原书行内公式" width="42" height="53" style="width:0.548em;height:auto;vertical-align:-0.200em">，<a class="formula-context" data-focus="0.50366,0.70920,0.63484,0.97281" href="../../scans/p0344/b001.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0344/m001.png" alt="原书行内记号" width="130" height="60" style="width:1.696em;height:auto;vertical-align:-0.057em"> 是充分的。设 <img class="inline-scan" src="../notation/p0344/m002.png" alt="原书行内记号" width="140" height="70" style="width:1.826em;height:auto;vertical-align:-0.188em"> 为两个正数，<img class="inline-scan" src="../notation/p0344/m003.png" alt="原书行内记号" width="50" height="63" style="width:0.652em;height:auto;vertical-align:-0.318em"> 和 <img class="inline-scan" src="../notation/p0344/m004.png" alt="原书行内记号" width="40" height="63" style="width:0.522em;height:auto;vertical-align:-0.318em"> 为任意非零数 <img class="inline-scan" src="../notation/p0344/expr-3812a49dad6f38.png" alt="原书行内公式" width="218" height="78" style="width:2.834em;height:auto;vertical-align:-0.304em">。证明如下：

[![原书图文，第 319 页](../../scans/p0344/b002.png)](../../scans/p0344/b002.png)

对于 <img class="inline-scan" src="../notation/p0344/m005.png" alt="原书行内记号" width="34" height="55" style="width:0.443em;height:auto;vertical-align:0.021em"> 区间 <img class="inline-scan" src="../notation/p0344/m006.png" alt="原书行内记号" width="367" height="62" style="width:4.787em;height:auto;vertical-align:-0.057em"> 内的一切值（这是詹森不等式，它断言 <img class="inline-scan" src="../notation/p0344/expr-acdc6de9e281e0.png" alt="原书行内公式" width="115" height="79" style="width:1.500em;height:auto;vertical-align:-0.305em"> 次幂平均 <a class="formula-context" data-focus="0.90120,0.37728,0.98848,0.46827" href="../../scans/p0344/b002.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0344/expr-1192b0fa2861e4.png" alt="原书行内公式" width="426" height="78" style="width:5.944em;height:auto;vertical-align:-0.243em"> 关于两个正数 <img class="inline-scan" src="../notation/p0344/expr-ff35e4d7c7dd9c.png" alt="原书行内公式" width="123" height="70" style="width:1.716em;height:auto;vertical-align:-0.201em"> 的 <img class="inline-scan" src="../notation/p0344/expr-f2035a172f120d.png" alt="原书行内公式" width="93" height="81" style="width:1.298em;height:auto;vertical-align:-0.355em"> 是增函数。证明上述不等式中等号成立当且仅当 <img class="inline-scan" src="../notation/p0344/m007.png" alt="原书行内记号" width="213" height="58" style="width:2.778em;height:auto;vertical-align:-0.018em"> <img class="inline-scan" src="../notation/p0344/m008.png" alt="原书行内记号" width="97" height="68" style="width:1.261em;height:auto;vertical-align:-0.187em">。证明 <img class="inline-scan" src="../notation/p0344/m009.png" alt="原书行内记号" width="1132" height="80" style="width:14.717em;height:auto;vertical-align:-0.187em"> 22。定义 <img class="inline-scan" src="../notation/p0344/expr-9673f43e749df1.png" alt="原书行内公式" width="127" height="70" style="width:1.657em;height:auto;vertical-align:-0.161em"> 的零阶幂平均为 <img class="inline-scan" src="../notation/p0344/expr-33ccb02ae4a691.png" alt="原书行内公式" width="216" height="79" style="width:2.817em;height:auto;vertical-align:-0.174em">，可证琴生不等式适用于此情形，并根据 <img class="inline-scan" src="../notation/p0344/expr-7bd89d0789428b.png" alt="原书行内公式" width="190" height="79" style="width:2.780em;height:auto;vertical-align:-0.386em"> 与 <a class="formula-context" data-focus="0.06487,0.10579,0.14830,0.17974" href="../../scans/p0344/b003.png" aria-label="在原书图中定位此式">见原式</a> 分别变为 <img class="inline-scan" src="../notation/p0344/m010.png" alt="原书行内记号" width="66" height="70" style="width:0.861em;height:auto;vertical-align:-0.136em"> 与 <img class="inline-scan" src="../notation/p0344/m011.png" alt="原书行内记号" width="83" height="71" style="width:1.083em;height:auto;vertical-align:-0.123em"> <a class="formula-context" data-focus="0.11262,0.01430,0.48753,0.07767" href="../../scans/p0344/b003.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书图文，第 319 页](../../scans/p0344/b003.png)](../../scans/p0344/b003.png)

23. 证明不等式 <img class="inline-scan" src="../notation/p0344/m012.png" alt="原书行内记号" width="687" height="70" style="width:8.961em;height:auto;vertical-align:-0.175em">，且无需引用詹森不等式，并证明等号仅在 <img class="inline-scan" src="../notation/p0344/expr-2b8f5b2f89ae9b.png" alt="原书行内公式" width="213" height="58" style="width:2.778em;height:auto;vertical-align:-0.031em"> 时成立。（该不等式表明，<img class="inline-scan" src="../notation/p0344/expr-12f27e3019fd8c.png" alt="原书行内公式" width="277" height="84" style="width:3.613em;height:auto;vertical-align:-0.371em"> 的几何平均数小于相应的算术平均数。）

<img class="inline-scan" src="../notation/p0344/expr-201ee40fa154b3.png" alt="原书行内公式" width="132" height="59" style="width:1.722em;height:auto;vertical-align:-0.030em"> 设 <a class="formula-context" data-focus="0.15371,0.60086,0.16495,0.67195" href="../../scans/p0344/b003.png" aria-label="在原书图中定位此式">见原式</a> 在 <img class="inline-scan" src="../notation/p0344/expr-e5d1d49ae53541.png" alt="原书行内公式" width="163" height="71" style="width:2.126em;height:auto;vertical-align:-0.161em"> 上连续且为正，并设 <img class="inline-scan" src="../notation/p0344/expr-d1211b018a65a9.png" alt="原书行内公式" width="83" height="57" style="width:1.083em;height:auto;vertical-align:-0.017em"> 表示其最大值。证明第 3.7 节，第 248 页。<img class="inline-scan" src="../notation/p0344/m013.png" alt="原书行内记号" width="56" height="56" style="width:0.730em;height:auto;vertical-align:-0.017em">设<img class="inline-scan" src="../notation/p0344/m014.png" alt="原书行内记号" width="142" height="81" style="width:1.852em;height:auto;vertical-align:-0.304em">设为一个连续函数，该函数及其一阶导数均在此处为零，对于<img class="inline-scan" src="../../scans/p0344/i006.png" alt="原书行内记号" width="211" height="56" style="width:2.752em;height:auto;vertical-align:-0.039em">证明<img class="inline-scan" src="../../scans/p0344/i007.png" alt="原书行内记号" width="140" height="81" style="width:1.826em;height:auto;vertical-align:-0.326em">高阶趋于零<img class="inline-scan" src="../notation/p0344/m015.png" alt="原书行内记号" width="42" height="38" style="width:0.548em;height:auto;vertical-align:-0.005em">当

[![原书图文，第 319 页](../../scans/p0344/b004.png)](../../scans/p0344/b004.png)

2.证明：当 <img class="inline-scan" src="../notation/p0344/m016.png" alt="原书行内记号" width="174" height="76" style="width:2.270em;height:auto;vertical-align:-0.214em"> 等于 <img class="inline-scan" src="../notation/p0344/m017.png" alt="原书行内记号" width="59" height="68" style="width:0.770em;height:auto;vertical-align:-0.136em"> 时，<a class="formula-context" data-focus="0.22564,0.36901,0.69930,0.59566" href="../../scans/p0344/b004.png" aria-label="在原书图中定位此式">见原式</a> 与 <img class="inline-scan" src="../notation/p0344/m018.png" alt="原书行内记号" width="183" height="67" style="width:2.387em;height:auto;vertical-align:-0.149em"> 当 <img class="inline-scan" src="../notation/p0344/m019.png" alt="原书行内记号" width="243" height="43" style="width:3.170em;height:auto;vertical-align:-0.005em"> <img class="inline-scan" src="../../scans/p0344/i009.png" alt="原书行内记号" width="90" height="58" style="width:1.174em;height:auto;vertical-align:0.000em"> 时是同阶的。证明：<img class="inline-scan" src="../../scans/p0344/i010.png" alt="原书行内记号" width="62" height="53" style="width:0.809em;height:auto;vertical-align:0.013em"> 不是有理函数。<img class="inline-scan" src="../../scans/p0344/i011.png" alt="原书行内记号" width="91" height="58" style="width:1.187em;height:auto;vertical-align:0.000em"> 证明：<img class="inline-scan" src="../../scans/p0344/i012.png" alt="原书行内记号" width="63" height="54" style="width:0.822em;height:auto;vertical-align:0.000em"> 不能以 <img class="inline-scan" src="../notation/p0344/m020.png" alt="原书行内记号" width="42" height="37" style="width:0.548em;height:auto;vertical-align:0.034em"> 为系数的代数方程的解。

5.如果正函数 <a class="formula-context" data-focus="0.76057,0.02787,0.81099,0.30006" href="../../scans/p0344/b005.png" aria-label="在原书图中定位此式">见原式</a> 相对于 <img class="inline-scan" src="../notation/p0344/expr-4facf94a74bcb2.png" alt="原书行内公式" width="225" height="38" style="width:2.935em;height:auto;vertical-align:0.034em"> 的量级高于、等于或低于 <img class="inline-scan" src="../notation/p0344/expr-297c8f6162288b.png" alt="原书行内公式" width="111" height="66" style="width:1.448em;height:auto;vertical-align:-0.161em"> 的量级，则证明 <a class="formula-context" data-focus="0.75291,0.44824,0.88207,0.72043" href="../../scans/p0344/b005.png" aria-label="在原书图中定位此式">见原式</a> 相对于 <a class="formula-context" data-focus="0.59645,0.68472,0.66358,0.95720" href="../../scans/p0344/b005.png" aria-label="在原书图中定位此式">见原式</a> 具有相应的量级。

[![原书图文，第 319 页](../../scans/p0344/b005.png)](../../scans/p0344/b005.png)

<a id="page-345"></a>

## 第 320 页

[原始扫描页](../../scans/p0345.png)

6. 比较 <img class="inline-scan" src="../notation/p0345/expr-9e3911db70f692.png" alt="原书行内公式" width="220" height="38" style="width:2.839em;height:auto;vertical-align:0.021em"> 中 <a class="formula-context" data-focus="0.72210,0.07059,0.84154,0.17048" href="../../scans/p0345/b001.png" aria-label="在原书图中定位此式">见原式</a> 相对于 <img class="inline-scan" src="../notation/p0345/m001.png" alt="原书行内记号" width="142" height="83" style="width:1.832em;height:auto;vertical-align:-0.367em"> 的量级顺序，对于以下函数 <img class="inline-scan" src="../notation/p0345/m002.png" alt="原书行内记号" width="166" height="82" style="width:2.142em;height:auto;vertical-align:-0.328em">。

[![原书图文，第 320 页](../../scans/p0345/b001.png)](../../scans/p0345/b001.png)

3.8 节，第 263 页 1. 求 <a class="formula-context" data-focus="0.30260,0.86767,0.38798,0.96756" href="../../scans/p0345/b001.png" aria-label="在原书图中定位此式">见原式</a> 时 <a class="formula-context" data-focus="0.43602,0.86767,0.74049,0.96756" href="../../scans/p0345/b001.png" aria-label="在原书图中定位此式">见原式</a> 的极限……<a class="formula-context" data-focus="0.80374,0.86767,0.88125,0.96756" href="../../scans/p0345/b001.png" aria-label="在原书图中定位此式">见原式</a>。

<img class="inline-scan" src="../../scans/p0345/i001.png" alt="原书行内记号" width="91" height="57" style="width:1.174em;height:auto;vertical-align:-0.065em"> 求的极限

[![原书图文，第 320 页](../../scans/p0345/b002.png)](../../scans/p0345/b002.png)

<img class="inline-scan" src="../notation/p0345/m003.png" alt="原书行内记号" width="92" height="60" style="width:1.187em;height:auto;vertical-align:-0.082em">若 <img class="inline-scan" src="../notation/p0345/m004.png" alt="原书行内记号" width="38" height="35" style="width:0.490em;height:auto;vertical-align:-0.017em"> 为任意大于 <img class="inline-scan" src="../notation/p0345/m005.png" alt="原书行内记号" width="118" height="69" style="width:1.523em;height:auto;vertical-align:-0.185em"> 的实数，请查阅第 274 页第 3.11 节 <img class="inline-scan" src="../../scans/p0345/i002.png" alt="原书行内记号" width="54" height="54" style="width:0.697em;height:auto;vertical-align:-0.077em">。证明：对于 <img class="inline-scan" src="../../scans/p0345/i003.png" alt="原书行内记号" width="37" height="38" style="width:0.477em;height:auto;vertical-align:-0.026em"> 的所有奇正数值，积分 <img class="inline-scan" src="../../scans/p0345/i004.png" alt="原书行内记号" width="342" height="85" style="width:4.413em;height:auto;vertical-align:-0.232em"> 均可用初等函数表示。

2. 证明：若 <img class="inline-scan" src="../notation/p0345/expr-ce03259e4df4b1.png" alt="原书行内公式" width="37" height="40" style="width:0.477em;height:auto;vertical-align:-0.070em"> 为偶函数，则积分 <a class="formula-context" data-focus="0.52660,0.01492,0.65787,0.17417" href="../../scans/p0345/b003.png" aria-label="在原书图中定位此式">见原式</a> 可用初等函数表示，而积分 <a class="formula-context" data-focus="0.53128,0.15534,0.63450,0.31458" href="../../scans/p0345/b003.png" aria-label="在原书图中定位此式">见原式</a>（其表值已备）……

[![原书图文，第 320 页](../../scans/p0345/b003.png)](../../scans/p0345/b003.png)

3. 证明 <img class="inline-scan" src="../notation/p0345/m006.png" alt="原书行内记号" width="92" height="59" style="width:1.187em;height:auto;vertical-align:-0.057em"> 题 <img class="inline-scan" src="../notation/p0345/m007.png" alt="原书行内记号" width="33" height="57" style="width:0.426em;height:auto;vertical-align:-0.031em"> 给出了二重积分的公式。证明 <img class="inline-scan" src="../notation/p0345/m008.png" alt="原书行内记号" width="106" height="59" style="width:1.368em;height:auto;vertical-align:-0.044em"> 重积分 <img class="inline-scan" src="../../scans/p0345/i007.png" alt="原书行内记号" width="139" height="79" style="width:1.794em;height:auto;vertical-align:-0.284em"> 由

[![原书图文，第 320 页](../../scans/p0345/b004.png)](../../scans/p0345/b004.png)

5. 证明对于二项式系数 <a class="formula-context" data-focus="0.67060,0.43617,0.73146,0.58171" href="../../scans/p0345/b004.png" aria-label="在原书图中定位此式">见原式</a>，有 <img class="inline-scan" src="../../scans/p0345/i008.png" alt="原书行内记号" width="58" height="56" style="width:0.748em;height:auto;vertical-align:-0.026em">。获得一个递推公式：

[![原书图文，第 320 页](../../scans/p0345/b005.png)](../../scans/p0345/b005.png)

并以此关系进行积分。

[![原书图文，第 320 页](../../scans/p0345/b006.png)](../../scans/p0345/b006.png)

<a id="page-346"></a>

## 第 321 页

[原始扫描页](../../scans/p0346.png)

[![原书图文，第 321 页](../../scans/p0346/b001.png)](../../scans/p0346/b001.png)

<img class="inline-scan" src="../notation/p0346/expr-312fe6b6587502.png" alt="原书行内公式" width="222" height="73" style="width:2.927em;height:auto;vertical-align:-0.111em"> 设 <a class="formula-context" data-focus="0.19438,0.04176,0.54919,0.10100" href="../../scans/p0346/b001.png" aria-label="在原书图中定位此式">见原式</a> 证明若 <img class="inline-scan" src="../notation/p0346/expr-dedb03419f7c81.png" alt="原书行内公式" width="230" height="55" style="width:2.997em;height:auto;vertical-align:0.034em"> <img class="inline-scan" src="../notation/p0346/expr-b4acf987a88e50.png" alt="原书行内公式" width="88" height="71" style="width:1.148em;height:auto;vertical-align:-0.096em"> 证明 <a class="formula-context" data-focus="0.26866,0.32911,0.52354,0.38900" href="../../scans/p0346/b001.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0346/expr-6c251114b1dea0.png" alt="原书行内公式" width="85" height="71" style="width:1.106em;height:auto;vertical-align:-0.199em"> 证明 <a class="formula-context" data-focus="0.22697,0.46443,0.48545,0.52446" href="../../scans/p0346/b001.png" aria-label="在原书图中定位此式">见原式</a> 若 <img class="inline-scan" src="../notation/p0346/expr-8380a19a51d98b.png" alt="原书行内公式" width="232" height="53" style="width:3.020em;height:auto;vertical-align:-0.095em"> 第 3.12 节，第 282 页 <img class="inline-scan" src="../../scans/p0346/i001.png" alt="原书行内记号" width="57" height="55" style="width:0.752em;height:auto;vertical-align:0.013em"> 利用部分分式展开证明牛顿公式

[![原书图文，第 321 页](../../scans/p0346/b002.png)](../../scans/p0346/b002.png)

对于 <img class="inline-scan" src="../notation/p0346/m001.png" alt="原书行内记号" width="373" height="70" style="width:4.919em;height:auto;vertical-align:-0.124em"> 至 <img class="inline-scan" src="../notation/p0346/m002.png" alt="原书行内记号" width="235" height="70" style="width:3.099em;height:auto;vertical-align:-0.124em">，对于 <img class="inline-scan" src="../notation/p0346/m003.png" alt="原书行内记号" width="370" height="69" style="width:4.879em;height:auto;vertical-align:-0.348em">，其中 <img class="inline-scan" src="../notation/p0346/expr-c993d241a99632.png" alt="原书行内公式" width="141" height="81" style="width:1.859em;height:auto;vertical-align:-0.348em"> 是形如 <a class="formula-context" data-focus="0.56992,0.38720,0.75836,0.52807" href="../../scans/p0346/b002.png" aria-label="在原书图中定位此式">见原式</a> 的多项式……，具有互不相同的 <img class="inline-scan" src="../notation/p0346/m004.png" alt="原书行内记号" width="93" height="60" style="width:1.226em;height:auto;vertical-align:-0.032em">。第 3.14 节，第 298 页 <img class="inline-scan" src="../notation/p0346/m005.png" alt="原书行内记号" width="726" height="75" style="width:9.574em;height:auto;vertical-align:-0.230em"> 证明，代换 <img class="inline-scan" src="../notation/p0346/m006.png" alt="原书行内记号" width="450" height="71" style="width:5.934em;height:auto;vertical-align:-0.203em"> 将积分变换为

[![原书图文，第 321 页](../../scans/p0346/b003.png)](../../scans/p0346/b003.png)

化为同类型的积分，并且若双次

[![原书图文，第 321 页](../../scans/p0346/b004.png)](../../scans/p0346/b004.png)

无重因式，且新置入的 <img class="inline-scan" src="../../scans/p0346/i002.png" alt="原书行内记号" width="24" height="47" style="width:0.316em;height:auto;vertical-align:-0.040em"> 中的四次方程亦无重因式。证明此结论同样适用于

[![原书图文，第 321 页](../../scans/p0346/b005.png)](../../scans/p0346/b005.png)

其中 <img class="inline-scan" src="../notation/p0346/m007.png" alt="原书行内记号" width="56" height="56" style="width:0.738em;height:auto;vertical-align:-0.005em"> 为有理函数。

该函数被称为第一类 <img class="inline-scan" src="../notation/p0346/expr-40592e0f5ae91f.png" alt="原书行内公式" width="218" height="81" style="width:2.843em;height:auto;vertical-align:-0.279em"> 积分。

<a class="formula-context" data-focus="0.03626,0.75483,0.07070,0.84484" href="../../scans/p0346/b005.png" aria-label="在原书图中定位此式">见原式</a> 证明 <a class="formula-context" data-focus="0.23007,0.75483,0.24513,0.84484" href="../../scans/p0346/b005.png" aria-label="在原书图中定位此式">见原式</a> 是连续且单调递增的，因此存在连续反函数 <img class="inline-scan" src="../notation/p0346/m008.png" alt="原书行内记号" width="89" height="71" style="width:1.174em;height:auto;vertical-align:-0.163em">。设 <img class="inline-scan" src="../notation/p0346/m009.png" alt="原书行内记号" width="187" height="74" style="width:2.466em;height:auto;vertical-align:-0.163em"> 为 <img class="inline-scan" src="../notation/p0346/m010.png" alt="原书行内记号" width="147" height="74" style="width:1.938em;height:auto;vertical-align:-0.202em"> 的反函数。证明 <img class="inline-scan" src="../notation/p0346/m011.png" alt="原书行内记号" width="635" height="74" style="width:8.374em;height:auto;vertical-align:-0.202em">，其中 <img class="inline-scan" src="../notation/p0346/m012.png" alt="原书行内记号" width="160" height="72" style="width:2.110em;height:auto;vertical-align:-0.189em"> 定义于 [第 299 页](chapter-03.md#page-324)， 页脚 <img class="inline-scan" src="../notation/p0346/m014.png" alt="原书行内记号" width="54" height="58" style="width:0.712em;height:auto;vertical-align:-0.057em">。

<a id="page-347"></a>

## 第 322 页

[原始扫描页](../../scans/p0347.png)

3.15 节，第 301 页 <img class="inline-scan" src="../notation/p0347/expr-1669fbd1d31171.png" alt="原书行内公式" width="93" height="60" style="width:1.163em;height:auto;vertical-align:0.020em"> 证明 <a class="formula-context" data-focus="0.22691,0.13232,0.47420,0.19861" href="../../scans/p0347/b001.png" aria-label="在原书图中定位此式">见原式</a> 对 <a class="formula-context" data-focus="0.50683,0.13232,0.53687,0.19861" href="../../scans/p0347/b001.png" aria-label="在原书图中定位此式">见原式</a> 不存在。

<img class="inline-scan" src="../notation/p0347/expr-c9eb996a48c640.png" alt="原书行内公式" width="94" height="59" style="width:1.174em;height:auto;vertical-align:-0.017em"> 证明 <a class="formula-context" data-focus="0.23613,0.30221,0.52299,0.36858" href="../../scans/p0347/b001.png" aria-label="在原书图中定位此式">见原式</a>

[![原书图文，第 322 页](../../scans/p0347/b001.png)](../../scans/p0347/b001.png)

3. 对于 <img class="inline-scan" src="../notation/p0347/expr-416526c8e8c5db.png" alt="原书行内公式" width="34" height="41" style="width:0.425em;height:auto;vertical-align:-0.018em"> 的哪些值，<a class="formula-context" data-focus="0.37663,0.47624,0.62369,0.54254" href="../../scans/p0347/b001.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0347/expr-120c18d82a2812.png" alt="原书行内公式" width="94" height="59" style="width:1.175em;height:auto;vertical-align:0.008em"> 的 <a class="formula-context" data-focus="0.20944,0.63099,0.31239,0.69729" href="../../scans/p0347/b001.png" aria-label="在原书图中定位此式">见原式</a> 收敛？

<img class="inline-scan" src="../notation/p0347/m001.png" alt="原书行内记号" width="221" height="71" style="width:2.763em;height:auto;vertical-align:-0.167em"> 若 <img class="inline-scan" src="../notation/p0347/m002.png" alt="原书行内记号" width="41" height="41" style="width:0.513em;height:auto;vertical-align:-0.029em"> 为固定的正数，证明 <img class="inline-scan" src="../../scans/p0347/i001.png" alt="原书行内记号" width="328" height="81" style="width:4.100em;height:auto;vertical-align:-0.288em"> 在区间 <img class="inline-scan" src="../../scans/p0347/i002.png" alt="原书行内记号" width="424" height="67" style="width:5.300em;height:auto;vertical-align:-0.175em"> 上连续，并证明

[![原书图文，第 322 页](../../scans/p0347/b002.png)](../../scans/p0347/b002.png)

＊6. 证明下式。

[![x 趋于无穷时，e^(−x²) 乘以从 0 到 x 对 e^(t²) 的积分，其极限为 0](../scans/zh-reviewed/e347-limit-six.png)](../scans/zh-reviewed/e347-limit-six.png)

7. 设 |α| ≠ |β|，证明

[![T 趋于无穷时，(1/T)∫₀ᵀ sin(αx) sin(βx) dx 的极限为 0](../scans/zh-reviewed/e347-limit-seven.png)](../scans/zh-reviewed/e347-limit-seven.png)

＊8. 假设积分 <img class="inline-scan" src="../scans/zh-reviewed/e347-integral-eight-a.png" alt="∫ₐ^∞ [f(x)/x] dx" style="width:4.585em;height:auto;vertical-align:middle"> 对任意正数 <i>a</i> 都收敛，并且函数 <i>f</i>(<i>x</i>) 的极限为 <i>L</i>（当 <i>x</i> → 0 时）。证明积分 <img class="inline-scan" src="../scans/zh-reviewed/e347-integral-eight-b.png" alt="∫₀^∞ [(f(αx) − f(βx))/x] dx" style="width:8.817em;height:auto;vertical-align:middle"> 对任意正数 α、β 都收敛，且其值为 <i>L</i> log(β/α)。

<img class="inline-scan" src="../../scans/p0347/i003.png" alt="原书行内记号" width="59" height="57" style="width:0.738em;height:auto;vertical-align:-0.013em"> 参照问题 <img class="inline-scan" src="../../scans/p0347/i004.png" alt="原书行内记号" width="54" height="67" style="width:0.675em;height:auto;vertical-align:-0.138em"> 证明

[![原书图文，第 322 页](../../scans/p0347/b003.png)](../../scans/p0347/b003.png)

<img class="inline-scan" src="../notation/p0347/expr-a59f9f19762785.png" alt="原书行内公式" width="130" height="59" style="width:1.625em;height:auto;vertical-align:-0.080em">若<a class="formula-context" data-focus="0.14054,0.52317,0.27250,0.61747" href="../../scans/p0347/b003.png" aria-label="在原书图中定位此式">见原式</a>对任何正数值，均收敛于<img class="inline-scan" src="../notation/p0347/expr-0ffdbab2df6f09.png" alt="原书行内公式" width="41" height="41" style="width:0.513em;height:auto;vertical-align:-0.080em">且<img class="inline-scan" src="../notation/p0347/expr-e5e9bc3d44fe01.png" alt="原书行内公式" width="58" height="70" style="width:0.725em;height:auto;vertical-align:-0.218em">并且如果<img class="inline-scan" src="../notation/p0347/expr-4ed91f55d621ff.png" alt="原书行内公式" width="142" height="83" style="width:1.775em;height:auto;vertical-align:-0.343em">趋于一个极限<img class="inline-scan" src="../notation/p0347/m005.png" alt="原书行内记号" width="84" height="57" style="width:1.050em;height:auto;vertical-align:0.007em">当<img class="inline-scan" src="../notation/p0347/m006.png" alt="原书行内记号" width="223" height="38" style="width:2.788em;height:auto;vertical-align:0.045em">并且一个极限<img class="inline-scan" src="../notation/p0347/m007.png" alt="原书行内记号" width="52" height="57" style="width:0.650em;height:auto;vertical-align:0.007em">当<img class="inline-scan" src="../notation/p0347/m008.png" alt="原书行内记号" width="213" height="69" style="width:2.663em;height:auto;vertical-align:-0.143em">证明

<a id="page-348"></a>

## 第 323 页

[原始扫描页](../../scans/p0348.png)

<img class="inline-scan" src="../../scans/p0348/i001.png" alt="原书行内记号" width="92" height="57" style="width:1.174em;height:auto;vertical-align:-0.013em"> 求以下关于伽玛函数的表达式：

[![原书图文，第 323 页](../../scans/p0348/b001.png)](../../scans/p0348/b001.png)

3.16 节，第 312 页 <img class="inline-scan" src="../notation/p0348/m001.png" alt="原书行内记号" width="58" height="57" style="width:0.740em;height:auto;vertical-align:-0.042em"> 推导 <img class="inline-scan" src="../notation/p0348/m002.png" alt="原书行内记号" width="374" height="72" style="width:4.774em;height:auto;vertical-align:-0.196em"> <img class="inline-scan" src="../notation/p0348/m003.png" alt="原书行内记号" width="62" height="57" style="width:0.791em;height:auto;vertical-align:-0.031em"> 的加法公式。在不使用加法公式的前提下，证明 <img class="inline-scan" src="../notation/p0348/m004.png" alt="原书行内记号" width="166" height="44" style="width:2.119em;height:auto;vertical-align:-0.056em"> 是偶函数，<img class="inline-scan" src="../notation/p0348/m005.png" alt="原书行内记号" width="171" height="71" style="width:2.174em;height:auto;vertical-align:-0.169em"> 是奇函数。<img class="inline-scan" src="../notation/p0348/expr-967b149739ab5a.png" alt="原书行内公式" width="225" height="73" style="width:2.872em;height:auto;vertical-align:-0.183em"> 证明对于某个正的 <img class="inline-scan" src="../notation/p0348/expr-5abe330b48a717.png" alt="原书行内公式" width="40" height="58" style="width:0.511em;height:auto;vertical-align:-0.030em">，<img class="inline-scan" src="../notation/p0348/expr-a10f3c543379ba.png" alt="原书行内公式" width="310" height="61" style="width:3.957em;height:auto;vertical-align:-0.068em"> 在 <img class="inline-scan" src="../notation/p0348/expr-aa95f3552e6dc3.png" alt="原书行内公式" width="366" height="62" style="width:4.672em;height:auto;vertical-align:-0.068em"> <img class="inline-scan" src="../notation/p0348/expr-d5d682f9a608a6.png" alt="原书行内公式" width="89" height="72" style="width:1.134em;height:auto;vertical-align:-0.184em"> 时成立。证明若 <img class="inline-scan" src="../notation/p0348/expr-86c9dd3f8436de.png" alt="原书行内公式" width="312" height="60" style="width:3.975em;height:auto;vertical-align:-0.069em"> 在 <img class="inline-scan" src="../notation/p0348/expr-cfd486f23c7759.png" alt="原书行内公式" width="410" height="66" style="width:5.223em;height:auto;vertical-align:-0.145em"> 时成立，则 <img class="inline-scan" src="../notation/p0348/m006.png" alt="原书行内记号" width="84" height="71" style="width:1.072em;height:auto;vertical-align:-0.170em"> 成立。结合结果 <img class="inline-scan" src="../notation/p0348/m007.png" alt="原书行内记号" width="91" height="72" style="width:1.162em;height:auto;vertical-align:-0.196em"> 和 <img class="inline-scan" src="../notation/p0348/m008.png" alt="原书行内记号" width="88" height="72" style="width:1.123em;height:auto;vertical-align:-0.196em">，证明 <img class="inline-scan" src="../notation/p0348/m009.png" alt="原书行内记号" width="165" height="44" style="width:2.106em;height:auto;vertical-align:-0.068em"> 有零点。<img class="inline-scan" src="../notation/p0348/m010.png" alt="原书行内记号" width="61" height="58" style="width:0.779em;height:auto;vertical-align:-0.031em"> 设 <img class="inline-scan" src="../notation/p0348/m011.png" alt="原书行内记号" width="41" height="40" style="width:0.523em;height:auto;vertical-align:-0.031em"> 为 <img class="inline-scan" src="../notation/p0348/m012.png" alt="原书行内记号" width="183" height="44" style="width:2.336em;height:auto;vertical-align:-0.069em"> 的最小正零点。证明 <img class="inline-scan" src="../../scans/p0348/i002.png" alt="原书行内记号" width="59" height="56" style="width:0.753em;height:auto;vertical-align:-0.026em"> 填补以下间接证明 <img class="inline-scan" src="../../scans/p0348/i003.png" alt="原书行内记号" width="165" height="42" style="width:2.106em;height:auto;vertical-align:-0.026em"> 有零的步骤：<img class="inline-scan" src="../notation/p0348/m013.png" alt="原书行内记号" width="92" height="72" style="width:1.174em;height:auto;vertical-align:-0.196em">如果 <img class="inline-scan" src="../notation/p0348/m014.png" alt="原书行内记号" width="167" height="44" style="width:2.132em;height:auto;vertical-align:-0.068em"> 没有零点，那么 <img class="inline-scan" src="../../scans/p0348/i005.png" alt="原书行内记号" width="151" height="58" style="width:1.928em;height:auto;vertical-align:-0.038em"> 在 <img class="inline-scan" src="../../scans/p0348/i006.png" alt="原书行内记号" width="213" height="65" style="width:2.719em;height:auto;vertical-align:-0.128em"> <img class="inline-scan" src="../../scans/p0348/i007.png" alt="原书行内记号" width="86" height="69" style="width:1.098em;height:auto;vertical-align:-0.166em"> 上单调递增。函数 <img class="inline-scan" src="../notation/p0348/m015.png" alt="原书行内记号" width="152" height="61" style="width:1.940em;height:auto;vertical-align:-0.069em"> 和 <img class="inline-scan" src="../notation/p0348/m016.png" alt="原书行内记号" width="166" height="44" style="width:2.119em;height:auto;vertical-align:-0.056em"> 均有上界和下界。<img class="inline-scan" src="../../scans/p0348/i009.png" alt="原书行内记号" width="83" height="69" style="width:1.060em;height:auto;vertical-align:-0.153em">当 <img class="inline-scan" src="../notation/p0348/m018.png" alt="原书行内记号" width="41" height="38" style="width:0.523em;height:auto;vertical-align:0.021em"> 趋于无穷大时，<img class="inline-scan" src="../notation/p0348/m017.png" alt="原书行内记号" width="152" height="60" style="width:1.940em;height:auto;vertical-align:-0.055em"> 的极限存在且为正。

<img class="inline-scan" src="../notation/p0348/expr-54d272d24e7d11.png" alt="原书行内公式" width="97" height="72" style="width:1.238em;height:auto;vertical-align:-0.183em"> 方程

[![原书图文，第 323 页](../../scans/p0348/b002.png)](../../scans/p0348/b002.png)

与 <img class="inline-scan" src="../../scans/p0348/i011.png" alt="原书行内记号" width="105" height="70" style="width:1.340em;height:auto;vertical-align:-0.179em"> 相矛盾。

综合习题

[![原书图文，第 323 页](../../scans/p0348/b003.png)](../../scans/p0348/b003.png)

当 <img class="inline-scan" src="../notation/p0348/m019.png" alt="原书行内记号" width="317" height="80" style="width:4.047em;height:auto;vertical-align:-0.312em"> 时，此处我们采用 <img class="inline-scan" src="../notation/p0348/m020.png" alt="原书行内记号" width="42" height="69" style="width:0.536em;height:auto;vertical-align:-0.171em">，它是 <img class="inline-scan" src="../notation/p0348/m021.png" alt="原书行内记号" width="24" height="47" style="width:0.306em;height:auto;vertical-align:-0.018em"> 的任意函数，而 <img class="inline-scan" src="../notation/p0348/m022.png" alt="原书行内记号" width="44" height="59" style="width:0.562em;height:auto;vertical-align:-0.031em"> 为常数。

<img class="inline-scan" src="../../scans/p0348/i012.png" alt="原书行内记号" width="55" height="53" style="width:0.702em;height:auto;vertical-align:0.013em">一条光滑的闭曲线<img class="inline-scan" src="../../scans/p0348/i013.png" alt="原书行内记号" width="53" height="54" style="width:0.677em;height:auto;vertical-align:0.000em">若曲线位于每条切线的一侧，则称其为凸的。证明：对于内切于三角形且面积最小的三角形，<img class="inline-scan" src="../notation/p0348/m023.png" alt="原书行内记号" width="55" height="57" style="width:0.702em;height:auto;vertical-align:-0.031em">每条边都与……相切<img class="inline-scan" src="../../scans/p0348/i015.png" alt="原书行内记号" width="53" height="54" style="width:0.677em;height:auto;vertical-align:0.000em">在其中心点。
