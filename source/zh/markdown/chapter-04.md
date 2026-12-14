# 第 4 章　在物理学和几何学中的应用

<a id="page-349"></a>

## 第 324 页

[原始扫描页](../../scans/p0349.png)

### 4.1 平面曲线论 {#chapter-04-s1}

***a. 参数表示***

*定义*

用方程 <img class="inline-scan" src="../../scans/openings/349-graph.png" alt="y = f(x)" width="303" height="87" style="width:3.591em;height:auto;vertical-align:-0.270em"> 表示曲线，会给曲线施加很强的几何限制：任何平行于 *y* 轴的直线，与这样的曲线至多相交于一点。通常可以把曲线分成几段，每一段都能写成 <img class="inline-scan" src="../../scans/openings/349-graph2.png" alt="y = f(x)." width="323" height="88" style="width:3.828em;height:auto;vertical-align:-0.295em"> 这样的形式，从而克服这一限制。例如，以原点为圆心、半径为 *a* 的圆可以用 <img class="inline-scan" src="../../scans/openings/349-root.png" alt="y = √(a² − x²)" width="504" height="108" style="width:5.973em;height:auto;vertical-align:-0.204em"> 和 <img class="inline-scan" src="../../scans/openings/349-negative.png" alt="y = −√(a² − x²)" width="584" height="107" style="width:6.921em;height:auto;vertical-align:-0.204em"> 两个函数表示，两者的定义域都是 <img class="inline-scan" src="../../scans/openings/349-range.png" alt="−a ≤ x ≤ a." width="467" height="75" style="width:5.535em;height:auto;vertical-align:-0.181em"> 不过，对于一条平行于 *y* 轴的直线这样简单的曲线，这种办法也不管用。

更灵活的做法是采用*隐式*表示，即用方程 <img class="inline-scan" src="../../scans/openings/349-implicit.png" alt="ϕ(x, y) = 0" width="395" height="86" style="width:4.681em;height:auto;vertical-align:-0.277em"> 表示曲线，其中 <img class="inline-scan" src="../../scans/openings/349-phi.png" alt="ϕ" width="48" height="86" style="width:0.569em;height:auto;vertical-align:-0.266em"> 是两个自变量的函数。例如，以原点为圆心、半径为 *a* 的圆就可由方程 <img class="inline-scan" src="../../scans/openings/349-circle.png" alt="ϕ(x, y) = x² + y² − a² = 0." width="995" height="86" style="width:11.793em;height:auto;vertical-align:-0.254em"> 完整地描述。平面上的任意直线都有形如 <img class="inline-scan" src="../../scans/openings/349-straight.png" alt="ax + by + c = 0," width="641" height="79" style="width:7.597em;height:auto;vertical-align:-0.183em"> 的隐式方程，其中 *a*、*b*、*c* 为常数，且 *a*、*b* 不同时为零。当 <img class="inline-scan" src="../../scans/openings/349-constant.png" alt="b = 0" width="212" height="65" style="width:2.513em;height:auto;vertical-align:-0.005em"> 时，得到一条平行于 *y* 轴的直线。

隐式表示曲线有一个不便之处。例如，在给定 *x* 时，要找出曲线上对应的点 <img class="inline-scan" src="../../scans/openings/349-point.png" alt="(x, y)" width="180" height="80" style="width:2.133em;height:auto;vertical-align:-0.256em">，就必须*求解*方程 <img class="inline-scan" src="../../scans/openings/349-implicit2.png" alt="ϕ(x, y) = 0." width="414" height="85" style="width:4.907em;height:auto;vertical-align:-0.279em"> 这个问题将在第二卷详细讨论。

<a id="page-350"></a>

## 第 325 页

[原始扫描页](../../scans/p0350.png)

曲线最直观且最灵活的描述方式是参数表示。与其将直角坐标 <img class="inline-scan" src="../notation/p0350/m001.png" alt="原书行内记号" width="44" height="59" style="width:0.513em;height:auto;vertical-align:-0.213em"> 或 <img class="inline-scan" src="../notation/p0350/m002.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.004em"> 中的一个视为另一个的函数，不如将这两个坐标 <img class="inline-scan" src="../notation/p0350/m003.png" alt="原书行内记号" width="45" height="41" style="width:0.524em;height:auto;vertical-align:-0.004em"> 和 <img class="inline-scan" src="../notation/p0350/m004.png" alt="原书行内记号" width="44" height="59" style="width:0.513em;height:auto;vertical-align:-0.202em"> 都视为第三个独立变量 <img class="inline-scan" src="../../scans/p0350/i003.png" alt="原书行内记号" width="45" height="63" style="width:0.524em;height:auto;vertical-align:-0.151em"> 的函数，即所谓的 <img class="inline-scan" src="../../scans/p0350/i004.png" alt="原书行内记号" width="419" height="84" style="width:4.882em;height:auto;vertical-align:-0.291em">；此时，具有坐标 <img class="inline-scan" src="../notation/p0350/m005.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.004em"> 和 <img class="inline-scan" src="../notation/p0350/m006.png" alt="原书行内记号" width="43" height="60" style="width:0.501em;height:auto;vertical-align:-0.213em"> 的点便描述了曲线，当 <img class="inline-scan" src="../../scans/p0350/i006.png" alt="原书行内记号" width="25" height="51" style="width:0.291em;height:auto;vertical-align:-0.023em"> 遍历相应的区间时。这样的参数表示法已经遇到过；例如，圆

[![原书图文，第 325 页](../../scans/p0350/b001.png)](../../scans/p0350/b001.png)

<img class="inline-scan" src="../notation/p0350/expr-83ff8e33e41fff.png" alt="原书行内公式" width="459" height="80" style="width:5.348em;height:auto;vertical-align:-0.203em"> 有参数表示 <a class="formula-context" data-focus="0.74904,0.00000,0.98056,0.05322" href="../../scans/p0350/b001.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0350/m007.png" alt="原书行内记号" width="233" height="65" style="width:2.715em;height:auto;vertical-align:-0.063em">。此处 <img class="inline-scan" src="../notation/p0350/m008.png" alt="原书行内记号" width="26" height="51" style="width:0.303em;height:auto;vertical-align:-0.028em"> 表示圆心处的角。

图 4.1。

对于椭圆 <img class="inline-scan" src="../../scans/p0350/i007.png" alt="原书行内记号" width="610" height="84" style="width:7.107em;height:auto;vertical-align:-0.233em">，我们有类似的参数方程

[![原书图文，第 325 页](../../scans/p0350/b002.png)](../../scans/p0350/b002.png)

表示式 <img class="inline-scan" src="../notation/p0350/expr-475847b4d4b603.png" alt="原书行内公式" width="821" height="80" style="width:9.565em;height:auto;vertical-align:-0.203em">，其中 <img class="inline-scan" src="../notation/p0350/expr-ee0c4232668294.png" alt="原书行内公式" width="26" height="52" style="width:0.303em;height:auto;vertical-align:-0.016em"> 称为偏角，即对应于外接圆上位于点 <img class="inline-scan" src="../../scans/p0350/i008.png" alt="原书行内记号" width="147" height="60" style="width:1.713em;height:auto;vertical-align:0.023em"> 正上方或正下方的点的圆心角。

[![原书图文，第 325 页](../../scans/p0350/b003.png)](../../scans/p0350/b003.png)

<img class="inline-scan" src="../notation/p0350/expr-5466064f5c5f37.png" alt="原书行内公式" width="538" height="81" style="width:6.268em;height:auto;vertical-align:-0.214em"> 的椭圆。此处我们假设 <img class="inline-scan" src="../notation/p0350/expr-6a3b0b89b0605b.png" alt="原书行内公式" width="210" height="73" style="width:2.447em;height:auto;vertical-align:-0.110em">（见图。

<img class="inline-scan" src="../../scans/p0350/i009.png" alt="原书行内记号" width="153" height="78" style="width:1.783em;height:auto;vertical-align:-0.221em"> 在这两种情形中，坐标为 <img class="inline-scan" src="../../scans/p0350/i010.png" alt="原书行内记号" width="134" height="57" style="width:1.561em;height:auto;vertical-align:-0.175em"> 的点，当参数 <img class="inline-scan" src="../../scans/p0350/i011.png" alt="原书行内记号" width="25" height="50" style="width:0.291em;height:auto;vertical-align:0.012em"> 遍历区间时，描绘出完整的圆或椭圆。

[![原书图文，第 325 页](../../scans/p0350/b004.png)](../../scans/p0350/b004.png)

一般而言，曲线 <img class="inline-scan" src="../../scans/p0350/i012.png" alt="原书行内记号" width="57" height="60" style="width:0.664em;height:auto;vertical-align:-0.012em"> 可由参数 <img class="inline-scan" src="../notation/p0350/m009.png" alt="原书行内记号" width="44" height="65" style="width:0.513em;height:auto;vertical-align:-0.168em"> 的两个函数参数表示。

[![原书图文，第 325 页](../../scans/p0350/b005.png)](../../scans/p0350/b005.png)

1 这个词表示一个辅助变量，我们不希望强调它。

<a id="page-351"></a>

## 第 326 页

[原始扫描页](../../scans/p0351.png)

当不会引起混淆时，将采用较短的记号 <img class="inline-scan" src="../notation/p0351/m001.png" alt="原书行内记号" width="126" height="81" style="width:1.497em;height:auto;vertical-align:-0.218em"> 和 <img class="inline-scan" src="../notation/p0351/m002.png" alt="原书行内记号" width="124" height="80" style="width:1.473em;height:auto;vertical-align:-0.218em">。1 我们假设 <img class="inline-scan" src="../notation/p0351/m003.png" alt="原书行内记号" width="49" height="87" style="width:0.582em;height:auto;vertical-align:-0.230em"> 和 <img class="inline-scan" src="../notation/p0351/m004.png" alt="原书行内记号" width="50" height="62" style="width:0.594em;height:auto;vertical-align:-0.241em"> 具有连续导数，除非另有说明。

参数区间到 <img class="inline-scan" src="../../scans/p0351/i003.png" alt="原书行内记号" width="474" height="62" style="width:5.632em;height:auto;vertical-align:-0.048em"> 方向上的映射

[![原书图文，第 326 页](../../scans/p0351/b002.png)](../../scans/p0351/b002.png)

对于给定的曲线，这两个函数<img class="inline-scan" src="../notation/p0351/m005.png" alt="原书行内记号" width="135" height="90" style="width:1.604em;height:auto;vertical-align:-0.302em">且<img class="inline-scan" src="../notation/p0351/m006.png" alt="原书行内记号" width="138" height="83" style="width:1.640em;height:auto;vertical-align:-0.266em">必须如此确定，使得函数值对的集合<img class="inline-scan" src="../notation/p0351/m007.png" alt="原书行内记号" width="130" height="80" style="width:1.545em;height:auto;vertical-align:-0.230em">然而，对应于某一数值区间<img class="inline-scan" src="../../scans/p0351/i006.png" alt="原书行内记号" width="24" height="52" style="width:0.285em;height:auto;vertical-align:-0.036em">定义曲线上所有点，且无其他点。于是，曲线上的点与 <img class="inline-scan" src="../../scans/p0351/i007.png" alt="原书行内记号" width="23" height="50" style="width:0.273em;height:auto;vertical-align:-0.036em"> 在 <img class="inline-scan" src="../../scans/p0351/i008.png" alt="原书行内记号" width="204" height="63" style="width:2.424em;height:auto;vertical-align:-0.012em"> 的某个区间内的值之间存在对应关系。参数表示法定义了从 <img class="inline-scan" src="../notation/p0351/m008.png" alt="原书行内记号" width="196" height="61" style="width:2.329em;height:auto;vertical-align:-0.052em"> 到曲线的映射，其中 <img class="inline-scan" src="../../scans/p0351/i010.png" alt="原书行内记号" width="23" height="49" style="width:0.273em;height:auto;vertical-align:-0.012em">（位于 <img class="inline-scan" src="../../scans/p0351/i011.png" alt="原书行内记号" width="186" height="62" style="width:2.210em;height:auto;vertical-align:-0.024em"> 上的原点）被映射到

[![原书图文，第 326 页](../../scans/p0351/b003.png)](../../scans/p0351/b003.png)

点 <img class="inline-scan" src="../notation/p0351/expr-2297c0557a6d04.png" alt="原书行内公式" width="651" height="86" style="width:7.599em;height:auto;vertical-align:-0.227em"> 属于 <img class="inline-scan" src="../notation/p0351/expr-5bb0e6151fe0aa.png" alt="原书行内公式" width="73" height="62" style="width:0.852em;height:auto;vertical-align:-0.016em">。由于 <img class="inline-scan" src="../notation/p0351/m009.png" alt="原书行内记号" width="128" height="80" style="width:1.521em;height:auto;vertical-align:-0.219em"> 和 <img class="inline-scan" src="../notation/p0351/m010.png" alt="原书行内记号" width="127" height="80" style="width:1.509em;height:auto;vertical-align:-0.219em"> 被假定为连续，<img class="inline-scan" src="../../scans/p0351/i013.png" alt="原书行内记号" width="185" height="62" style="width:2.198em;height:auto;vertical-align:-0.012em"> 上的邻近点对应于曲线上的邻近点。由于点轴 <img class="inline-scan" src="../../scans/p0351/i014.png" alt="原书行内记号" width="185" height="63" style="width:2.198em;height:auto;vertical-align:-0.036em"> 上的点具有序，我们可以很自然地给点集 <img class="inline-scan" src="../../scans/p0351/i015.png" alt="原书行内记号" width="55" height="61" style="width:0.653em;height:auto;vertical-align:-0.036em"> 上的点赋予序或“方向”，即：若数 <img class="inline-scan" src="../../scans/p0351/i016.png" alt="原书行内记号" width="49" height="64" style="width:0.582em;height:auto;vertical-align:-0.166em"> 所对应的点先于数 <img class="inline-scan" src="../../scans/p0351/i017.png" alt="原书行内记号" width="51" height="63" style="width:0.606em;height:auto;vertical-align:-0.166em"> 所对应的点，则……

[![原书图文，第 326 页](../../scans/p0351/b004.png)](../../scans/p0351/b004.png)

<img class="inline-scan" src="../notation/p0351/expr-0360869f7e0ecf.png" alt="原书行内公式" width="233" height="71" style="width:2.768em;height:auto;vertical-align:-0.206em">（参见 [第 334 页](chapter-04.md#page-359)）因此，参数表示法赋予了“曲线”这一模糊的直观概念以精确意义：曲线是平面上点集，且这些点的排列顺序与直线上的点相同。

[![原书图文，第 326 页](../../scans/p0351/b005.png)](../../scans/p0351/b005.png)

<img class="inline-scan" src="../notation/p0351/m011.png" alt="原书行内记号" width="61" height="62" style="width:0.725em;height:auto;vertical-align:-0.041em"> 参数的改变 参数 <img class="inline-scan" src="../../scans/p0351/i019.png" alt="原书行内记号" width="24" height="49" style="width:0.285em;height:auto;vertical-align:-0.024em"> 的取值用于区分曲线 <img class="inline-scan" src="../../scans/p0351/i020.png" alt="原书行内记号" width="82" height="72" style="width:0.974em;height:auto;vertical-align:-0.166em"> 上的不同点，它们充当曲线上各点的“名称”。

同一条曲线 <img class="inline-scan" src="../../scans/p0351/i021.png" alt="原书行内记号" width="58" height="59" style="width:0.689em;height:auto;vertical-align:-0.036em"> 允许采用多种不同的参数表示。任何沿曲线连续变化且在曲线不同点取值不同的量均可作为参数。

如果，例如，曲线最初由方程 <img class="inline-scan" src="../notation/p0351/m013.png" alt="原书行内记号" width="344" height="81" style="width:4.087em;height:auto;vertical-align:-0.207em"> 给出，我们可以选择参数 <img class="inline-scan" src="../../scans/p0351/i030.png" alt="原书行内记号" width="24" height="50" style="width:0.285em;height:auto;vertical-align:-0.024em"> 为变量 <img class="inline-scan" src="../../scans/p0351/i031.png" alt="原书行内记号" width="42" height="38" style="width:0.499em;height:auto;vertical-align:0.024em">，并通过函数 <img class="inline-scan" src="../../scans/p0351/i032.png" alt="原书行内记号" width="547" height="78" style="width:6.499em;height:auto;vertical-align:-0.202em"> 来描述该曲线。同样地，对于由将 <img class="inline-scan" src="../notation/p0351/expr-eac557e1da66e3.png" alt="原书行内公式" width="44" height="41" style="width:0.523em;height:auto;vertical-align:0.007em"> 表示为 <img class="inline-scan" src="../notation/p0351/expr-c7964950e4cd02.png" alt="原书行内公式" width="63" height="59" style="width:0.749em;height:auto;vertical-align:-0.195em"> 的函数，例如 <img class="inline-scan" src="../notation/p0351/expr-e474370585efaa.png" alt="原书行内公式" width="328" height="86" style="width:3.897em;height:auto;vertical-align:-0.278em"> 来描述的曲线，我们可以使用 <img class="inline-scan" src="../notation/p0351/expr-c737cceeeec49f.png" alt="原书行内公式" width="43" height="58" style="width:0.511em;height:auto;vertical-align:-0.183em"> 作为参数 <img class="inline-scan" src="../notation/p0351/expr-5ae3d809bc09e0.png" alt="原书行内公式" width="26" height="53" style="width:0.309em;height:auto;vertical-align:0.007em">，并写出

[![原书图文，第 326 页](../../scans/p0351/b006.png)](../../scans/p0351/b006.png)

<img class="inline-scan" src="../notation/p0351/m014.png" alt="原书行内记号" width="25" height="31" style="width:0.349em;height:auto;vertical-align:0.247em">符号 <img class="inline-scan" src="../notation/p0351/m015.png" alt="原书行内记号" width="276" height="69" style="width:3.851em;height:auto;vertical-align:-0.242em"> 等强调了自变量与因变量之间的特定函数联系；符号 <img class="inline-scan" src="../../scans/p0351/i037.png" alt="原书行内记号" width="126" height="64" style="width:1.758em;height:auto;vertical-align:-0.153em"> 等仅表示 <img class="inline-scan" src="../../scans/p0351/i038.png" alt="原书行内记号" width="21" height="41" style="width:0.293em;height:auto;vertical-align:-0.014em"> 应被视为自变量，它按照某种规定的方式决定 <img class="inline-scan" src="../../scans/p0351/i039.png" alt="原书行内记号" width="36" height="32" style="width:0.502em;height:auto;vertical-align:0.014em"> 的函数值。

<a id="page-352"></a>

## 第 327 页

[原始扫描页](../../scans/p0352.png)

[![原书图文，第 327 页](../../scans/p0352/b001.png)](../../scans/p0352/b001.png)

在极坐标 r、θ 中，若曲线由方程 r = h(θ) 给出（见 第 1 章第 101 页），就可以选 θ 作为参数 t，从而得到如下参数表示。

[![原书图文，第 327 页](../../scans/p0352/b002.png)](../../scans/p0352/b002.png)

从给定曲线 <img class="inline-scan" src="../notation/p0352/m004.png" alt="原书行内记号" width="60" height="63" style="width:0.706em;height:auto;vertical-align:-0.028em"> 的参数表示 <img class="inline-scan" src="../notation/p0352/m003.png" alt="原书行内记号" width="668" height="86" style="width:7.859em;height:auto;vertical-align:-0.251em"> 出发，我们总能推导出许多其他的参数表示。为此，我们取一个在区间 <img class="inline-scan" src="../../scans/p0352/i008.png" alt="原书行内记号" width="319" height="62" style="width:3.753em;height:auto;vertical-align:-0.024em"> 上单调且连续的任意函数 <img class="inline-scan" src="../notation/p0352/m005.png" alt="原书行内记号" width="293" height="83" style="width:3.447em;height:auto;vertical-align:-0.240em">；对应于点 <img class="inline-scan" src="../../scans/p0352/i009.png" alt="原书行内记号" width="82" height="71" style="width:0.965em;height:auto;vertical-align:-0.153em">，函数 <img class="inline-scan" src="../../scans/p0352/i010.png" alt="原书行内记号" width="43" height="59" style="width:0.506em;height:auto;vertical-align:-0.235em"> 则具有单调且连续的性质。

[![原书图文，第 327 页](../../scans/p0352/b003.png)](../../scans/p0352/b003.png)

逆<img class="inline-scan" src="../notation/p0352/m006.png" alt="原书行内记号" width="290" height="81" style="width:3.412em;height:auto;vertical-align:-0.239em">在相应的<img class="inline-scan" src="../notation/p0352/m007.png" alt="原书行内记号" width="354" height="65" style="width:4.165em;height:auto;vertical-align:-0.051em">点的坐标<img class="inline-scan" src="../notation/p0352/m008.png" alt="原书行内记号" width="180" height="80" style="width:2.118em;height:auto;vertical-align:-0.216em">为<img class="inline-scan" src="../notation/p0352/m009.png" alt="原书行内记号" width="59" height="61" style="width:0.694em;height:auto;vertical-align:-0.039em">则可以表示为形式

[![原书图文，第 327 页](../../scans/p0352/b004.png)](../../scans/p0352/b004.png)

函数 <img class="inline-scan" src="../notation/p0352/m010.png" alt="原书行内记号" width="139" height="80" style="width:1.635em;height:auto;vertical-align:-0.228em"> 与 <img class="inline-scan" src="../notation/p0352/m011.png" alt="原书行内记号" width="142" height="82" style="width:1.671em;height:auto;vertical-align:-0.240em"> 再次是连续的；此外，<img class="inline-scan" src="../../scans/p0352/i013.png" alt="原书行内记号" width="57" height="60" style="width:0.671em;height:auto;vertical-align:-0.024em"> 的不同点对应于 <img class="inline-scan" src="../../scans/p0352/i014.png" alt="原书行内记号" width="24" height="50" style="width:0.282em;height:auto;vertical-align:-0.024em"> 的不同值，因此，由于函数 <img class="inline-scan" src="../../scans/p0352/i015.png" alt="原书行内记号" width="62" height="54" style="width:0.729em;height:auto;vertical-align:-0.153em"> 的单调性，也对应于 <img class="inline-scan" src="../notation/p0352/m012.png" alt="原书行内记号" width="60" height="39" style="width:0.706em;height:auto;vertical-align:-0.028em"> 的不同值。参数从 <img class="inline-scan" src="../notation/p0352/m013.png" alt="原书行内记号" width="25" height="51" style="width:0.294em;height:auto;vertical-align:-0.039em"> 变到 <img class="inline-scan" src="../notation/p0352/m014.png" alt="原书行内记号" width="41" height="37" style="width:0.482em;height:auto;vertical-align:-0.027em"> 的总效应是“重命名”<img class="inline-scan" src="../notation/p0352/m015.png" alt="原书行内记号" width="74" height="62" style="width:0.871em;height:auto;vertical-align:-0.028em"> 上的点。因此，直线 <img class="inline-scan" src="../../scans/p0352/i019.png" alt="原书行内记号" width="208" height="56" style="width:2.447em;height:auto;vertical-align:-0.165em"> 的参数表示为 <img class="inline-scan" src="../../scans/p0352/i020.png" alt="原书行内记号" width="461" height="70" style="width:5.424em;height:auto;vertical-align:-0.212em">。

[![原书图文，第 327 页](../../scans/p0352/b005.png)](../../scans/p0352/b005.png)

其中 <img class="inline-scan" src="../notation/p0352/expr-e105e1f3943b8f.png" alt="原书行内公式" width="534" height="63" style="width:6.282em;height:auto;vertical-align:-0.121em"> 代入后得到该直线的参数表示 <img class="inline-scan" src="../notation/p0352/expr-23f09bdff2adc8.png" alt="原书行内公式" width="223" height="64" style="width:2.624em;height:auto;vertical-align:-0.027em"> <img class="inline-scan" src="../notation/p0352/m016.png" alt="原书行内记号" width="578" height="86" style="width:6.800em;height:auto;vertical-align:-0.192em">。

同样，椭圆 x²/a² + y²/b² = 1 可用参数方程 x = a cos t，y = b sin t 表示，其中 0 ≤ t < 2π。取实数 c、d（c ≠ 0），令 t = cζ + d，便得到同一椭圆的另一组参数方程 x(ζ) = a cos(cζ + d)，y(ζ) = b sin(cζ + d)。当 c > 0 时，ζ 在区间 −d/c ≤ ζ < (2π − d)/c 中变动；当 c < 0 时，ζ 的范围为 (2π − d)/c < ζ ≤ −d/c。代换 τ = tan(t/2) 给出椭圆的“有理”参数表示（见 第 292 页）。

[![原书图文，第 327 页](../../scans/p0352/b006.png)](../../scans/p0352/b006.png)

对于椭圆；<img class="inline-scan" src="../../scans/p0352/i023.png" alt="原书行内记号" width="145" height="43" style="width:1.706em;height:auto;vertical-align:-0.024em"> 取遍所有实数时，我们得到椭圆上除点 <img class="inline-scan" src="../../scans/p0352/i024.png" alt="原书行内记号" width="454" height="79" style="width:5.341em;height:auto;vertical-align:-0.165em"> 外的所有点。若采用合适的参数，普通表示法中的奇点可能会消失。例如，我们可以用光滑函数 <img class="inline-scan" src="../../scans/p0352/i026.png" alt="原书行内记号" width="521" height="77" style="width:6.129em;height:auto;vertical-align:-0.176em"> 来表示曲线 <img class="inline-scan" src="../../scans/p0352/i025.png" alt="原书行内记号" width="319" height="100" style="width:3.753em;height:auto;vertical-align:-0.165em">。坐标为 <img class="inline-scan" src="../notation/p0352/m017.png" alt="原书行内记号" width="138" height="59" style="width:1.624em;height:auto;vertical-align:-0.193em"> 的点则描述整条曲线（半立方抛物线），当 <img class="inline-scan" src="../notation/p0352/m018.png" alt="原书行内记号" width="25" height="51" style="width:0.294em;height:auto;vertical-align:-0.005em"> 变化时。

[![原书图文，第 327 页](../../scans/p0352/b007.png)](../../scans/p0352/b007.png)

<a id="page-353"></a>

## 第 328 页

[原始扫描页](../../scans/p0353.png)

[![原书图文，第 328 页](../../scans/p0353/b001.png)](../../scans/p0353/b001.png)

参数选择的这种灵活性，往往使我们能够简化几何性质的研究，而这些性质当然不依赖于具体的表示形式。

有时用 y = f(x) 来表示曲线 C 或 C 的一部分较为方便。若在曲线的一段 t₀ ≤ t ≤ t₁ 上，函数 ϕ、ψ 中的一个（例如 x = ϕ(t)）单调，就一定可以这样表示。事实上，在这一段上存在唯一的反函数 t = γ(x)，因而 y = ψ[γ(x)]。¹

**c. 沿曲线的运动。以时间为参数。摆线的例子**

**沿曲线的运动**

[![原书图文，第 328 页](../../scans/p0353/b002.png)](../../scans/p0353/b002.png)

参数 <img class="inline-scan" src="../../scans/p0353/i014.png" alt="原书行内记号" width="23" height="49" style="width:0.279em;height:auto;vertical-align:-0.012em"> 经常具有时间这一自然的物理意义。平面上任一点的任何运动，均可通过将其坐标 <img class="inline-scan" src="../notation/p0353/m011.png" alt="原书行内记号" width="43" height="42" style="width:0.521em;height:auto;vertical-align:0.007em"> 和 <img class="inline-scan" src="../notation/p0353/m012.png" alt="原书行内记号" width="42" height="58" style="width:0.509em;height:auto;vertical-align:-0.199em"> 表示为时间的函数来描述，使得在时刻 <img class="inline-scan" src="../../scans/p0353/i016.png" alt="原书行内记号" width="43" height="61" style="width:0.521em;height:auto;vertical-align:-0.145em"> 时，点 <img class="inline-scan" src="../notation/p0353/m013.png" alt="原书行内记号" width="179" height="81" style="width:2.170em;height:auto;vertical-align:-0.247em"> 位于 <img class="inline-scan" src="../notation/p0353/m014.png" alt="原书行内记号" width="175" height="80" style="width:2.121em;height:auto;vertical-align:-0.235em">。因此，这两个函数以参数形式确定了沿路径或轨迹 <img class="inline-scan" src="../../scans/p0353/i018.png" alt="原书行内记号" width="55" height="62" style="width:0.667em;height:auto;vertical-align:-0.024em"> 的运动；它们构成了从时间尺度到轨迹的映射。²<img class="inline-scan" src="../notation/p0353/m015.png" alt="原书行内记号" width="293" height="88" style="width:3.552em;height:auto;vertical-align:-0.332em"> 摆线与摆线族的一个特例是 <img class="inline-scan" src="../../scans/p0353/i021.png" alt="原书行内记号" width="287" height="85" style="width:3.479em;height:auto;vertical-align:-0.267em">，即圆在直线上或另一个圆上作无滑动滚动时，圆上某点的轨迹。在最简单的情况下，半径为 <img class="inline-scan" src="../../scans/p0353/i022.png" alt="原书行内记号" width="39" height="43" style="width:0.473em;height:auto;vertical-align:-0.012em"> 的圆沿 <i>x</i> 轴滚动；圆周上一点 <img class="inline-scan" src="../../scans/p0353/i024.png" alt="原书行内记号" width="55" height="59" style="width:0.667em;height:auto;vertical-align:-0.012em"> 的轨迹是一条“普通”摆线。我们选取坐标系的原点和初始时间，使得在时刻 <img class="inline-scan" src="../notation/p0353/m016.png" alt="原书行内记号" width="191" height="62" style="width:2.315em;height:auto;vertical-align:-0.028em"> 点 <img class="inline-scan" src="../notation/p0353/m017.png" alt="原书行内记号" width="56" height="61" style="width:0.679em;height:auto;vertical-align:-0.016em"> 位于原点，且在时刻 <img class="inline-scan" src="../notation/p0353/m018.png" alt="原书行内记号" width="25" height="52" style="width:0.303em;height:auto;vertical-align:-0.066em"> 该圆已从其初始方位旋转了角度 <img class="inline-scan" src="../../scans/p0353/i031.png" alt="原书行内记号" width="43" height="52" style="width:0.521em;height:auto;vertical-align:-0.012em">。这意味着圆以“角速度”一顺时针旋转。假设圆沿 <i>x</i> 轴作纯滚动，使得在时刻 <img class="inline-scan" src="../../scans/p0353/i033.png" alt="原书行内记号" width="23" height="49" style="width:0.279em;height:auto;vertical-align:-0.012em">，接触点距原点的距离恰好等于从接触点到 <img class="inline-scan" src="../../scans/p0353/i035.png" alt="原书行内记号" width="71" height="59" style="width:0.861em;height:auto;vertical-align:0.024em"> 的 <img class="inline-scan" src="../../scans/p0353/i034.png" alt="原书行内记号" width="106" height="44" style="width:1.285em;height:auto;vertical-align:-0.024em"> 弧长。因此，在时刻 <img class="inline-scan" src="../notation/p0353/m019.png" alt="原书行内记号" width="24" height="53" style="width:0.291em;height:auto;vertical-align:-0.041em">，滚动圆的圆心 <img class="inline-scan" src="../notation/p0353/m020.png" alt="原书行内记号" width="83" height="62" style="width:1.006em;height:auto;vertical-align:-0.029em"> 必须位于点 <img class="inline-scan" src="../../scans/p0353/i040.png" alt="原书行内记号" width="234" height="76" style="width:2.836em;height:auto;vertical-align:-0.206em">；圆心以恒定速度 <img class="inline-scan" src="../../scans/p0353/i041.png" alt="原书行内记号" width="40" height="43" style="width:0.485em;height:auto;vertical-align:-0.012em"> 向右运动。对于

[![原书图文，第 328 页](../../scans/p0353/b003.png)](../../scans/p0353/b003.png)

<img class="inline-scan" src="../../scans/p0353/i042.png" alt="原书行内记号" width="20" height="31" style="width:0.286em;height:auto;vertical-align:0.229em"> 这当然只是关于曲线“局部”性质的一个陈述，意指仅适用于一段适当小的部分。通常（例如在圆的情况下），变量 <img class="inline-scan" src="../../scans/p0353/i043.png" alt="原书行内记号" width="36" height="33" style="width:0.514em;height:auto;vertical-align:-0.014em"> 不能用作整个曲线的参数，而只能用于一段部分。

<img class="inline-scan" src="../../scans/p0353/i044.png" alt="原书行内记号" width="20" height="31" style="width:0.286em;height:auto;vertical-align:0.243em"> 参数 <img class="inline-scan" src="../../scans/p0353/i045.png" alt="原书行内记号" width="20" height="42" style="width:0.286em;height:auto;vertical-align:-0.029em"> 的变动，随后对应于时间尺度的改变，即曲线 <img class="inline-scan" src="../../scans/p0353/i046.png" alt="原书行内记号" width="48" height="49" style="width:0.686em;height:auto;vertical-align:-0.014em"> 由动点描绘的时间尺度。

<a id="page-354"></a>

## 第 329 页

[原始扫描页](../../scans/p0354.png)

[![原书图文，第 329 页](../../scans/p0354/b001.png)](../../scans/p0354/b001.png)

坐标 <img class="inline-scan" src="../notation/p0354/m001.png" alt="原书行内记号" width="65" height="90" style="width:0.796em;height:auto;vertical-align:-0.371em"> 在时刻 <img class="inline-scan" src="../notation/p0354/m002.png" alt="原书行内记号" width="30" height="81" style="width:0.367em;height:auto;vertical-align:-0.028em">，我们随后发现（见图 <img class="inline-scan" src="../notation/p0354/m003.png" alt="原书行内记号" width="132" height="80" style="width:1.616em;height:auto;vertical-align:-0.224em">），参数方程为：通过消去参数 <img class="inline-scan" src="../notation/p0354/expr-ce2d2a4f8e5825.png" alt="原书行内公式" width="25" height="52" style="width:0.306em;height:auto;vertical-align:-0.042em">，我们可以获得曲线的非参数方程，然而，代价是图 4.2 的简洁性。摆线。

表达式。我们有，因此得到 <img class="inline-scan" src="../notation/p0354/m004.png" alt="原书行内记号" width="143" height="94" style="width:1.751em;height:auto;vertical-align:-0.372em"> 一个关于 <img class="inline-scan" src="../notation/p0354/m005.png" alt="原书行内记号" width="62" height="60" style="width:0.759em;height:auto;vertical-align:-0.201em"> 的函数。我们的下一个例子是外摆线，定义为：一个点 <img class="inline-scan" src="../notation/p0354/expr-5b01936190fc61.png" alt="原书行内公式" width="56" height="59" style="width:0.686em;height:auto;vertical-align:0.007em"> 固定在一个半径为 <img class="inline-scan" src="../notation/p0354/m006.png" alt="原书行内记号" width="67" height="66" style="width:0.820em;height:auto;vertical-align:-0.164em"> 的圆周上，该圆周以恒定速度沿另一个半径为 <img class="inline-scan" src="../notation/p0354/m007.png" alt="原书行内记号" width="57" height="42" style="width:0.698em;height:auto;vertical-align:0.008em"> 的圆周外侧滚动时，该点所经过的轨迹。设这个固定的圆周位于 <i>x,y</i> 平面的原点处。假设动圆沿定圆滚动，使其中心在时刻 <img class="inline-scan" src="../notation/p0354/expr-b71192cbde9574.png" alt="原书行内公式" width="25" height="49" style="width:0.306em;height:auto;vertical-align:-0.029em"> 绕原点旋转至角度 <img class="inline-scan" src="../notation/p0354/expr-094cdc77e46717.png" alt="原书行内公式" width="36" height="57" style="width:0.441em;height:auto;vertical-align:-0.139em">（见图 <img class="inline-scan" src="../notation/p0354/expr-1cd72f8dd933a5.png" alt="原书行内公式" width="142" height="71" style="width:1.739em;height:auto;vertical-align:-0.151em">）。于是，我们求得在时刻 <img class="inline-scan" src="../notation/p0354/expr-ae3e72ef252a8e.png" alt="原书行内公式" width="25" height="48" style="width:0.306em;height:auto;vertical-align:-0.030em"> 点 <img class="inline-scan" src="../notation/p0354/expr-97f0de08f6f972.png" alt="原书行内公式" width="512" height="92" style="width:6.269em;height:auto;vertical-align:-0.287em"> 的位置，该点在时刻 <img class="inline-scan" src="../notation/p0354/expr-08035a1ba2e6ac.png" alt="原书行内公式" width="178" height="81" style="width:2.180em;height:auto;vertical-align:-0.005em"> 是点 <a class="formula-context" data-focus="0.17612,0.38530,0.35109,0.49011" href="../../scans/p0354/b002.png" aria-label="在原书图中定位此式">见原式</a> 的 <a class="formula-context" data-focus="0.55507,0.38530,0.67647,0.49011" href="../../scans/p0354/b002.png" aria-label="在原书图中定位此式">见原式</a> 参数方程。

[![原书图文，第 329 页](../../scans/p0354/b002.png)](../../scans/p0354/b002.png)

<a id="page-355"></a>

## 第 330 页

[原始扫描页](../../scans/p0355.png)

[![原书图文，第 330 页](../../scans/p0355/b001.png)](../../scans/p0355/b001.png)

图 4.3　外摆线。

图 4.4　心形线。

<a id="page-356"></a>

## 第 331 页

[原始扫描页](../../scans/p0356.png)

[![原书图文，第 331 页](../../scans/p0356/b001.png)](../../scans/p0356/b001.png)

当 <a class="formula-context" data-focus="0.09518,0.01328,0.17595,0.03492" href="../../scans/p0356/b001.png" aria-label="在原书图中定位此式">见原式</a> 时，所形成的曲线称为心形线（图 4.4），其参数方程为……第三类摆线是附着在一个圆上并沿另一个固定圆的圆周滚动的点的轨迹，但该动圆位于固定圆内部。为了求出该“内摆线”的参数方程，设 <img class="inline-scan" src="../notation/p0356/expr-6d2254e1b2752f.png" alt="原书行内公式" width="48" height="55" style="width:0.626em;height:auto;vertical-align:-0.200em"> 为固定圆的半径，<img class="inline-scan" src="../notation/p0356/expr-9b65161e9d6f2d.png" alt="原书行内公式" width="39" height="66" style="width:0.509em;height:auto;vertical-align:-0.056em"> 为滚动圆的半径。设点 <img class="inline-scan" src="../notation/p0356/expr-9137ece044f8ca.png" alt="原书行内公式" width="61" height="68" style="width:0.796em;height:auto;vertical-align:-0.084em"> 位于动圆的圆周上，如图 4.5 所示。内摆线。

在点 <a class="formula-context" data-focus="0.04953,0.70410,0.11521,0.72575" href="../../scans/p0356/b001.png" aria-label="在原书图中定位此式">见原式</a>，时刻 <img class="inline-scan" src="../notation/p0356/expr-02873952ff88cb.png" alt="原书行内公式" width="203" height="78" style="width:2.648em;height:auto;vertical-align:-0.005em">，假设滚动圆沿固定圆滚动，使得在时刻 <img class="inline-scan" src="../notation/p0356/expr-39ea67ae31b92b.png" alt="原书行内公式" width="26" height="48" style="width:0.339em;height:auto;vertical-align:-0.018em">，其中心绕原点旋转了角度 <a class="formula-context" data-focus="0.24172,0.74692,0.24943,0.76857" href="../../scans/p0356/b001.png" aria-label="在原书图中定位此式">见原式</a>（见图 <img class="inline-scan" src="../notation/p0356/expr-601213c101bb52.png" alt="原书行内公式" width="151" height="78" style="width:1.970em;height:auto;vertical-align:-0.175em">）。于是我们求得摆线的参数方程为：在固定圆的半径为动圆半径的两倍的特殊情况下，<img class="inline-scan" src="../notation/p0356/expr-3ab8fcb9521ab1.png" alt="原书行内公式" width="248" height="90" style="width:3.235em;height:auto;vertical-align:-0.278em"> 我们求得

<a id="page-357"></a>

## 第 332 页

[原始扫描页](../../scans/p0357.png)

[![原书图文，第 332 页](../../scans/p0357/b001.png)](../../scans/p0357/b001.png)

且摆线退化为定圆的直径，来回运动。此例的有趣之处在于，它提供了一个机械解法，用以仅凭圆周运动来绘制直线（图 4.6）。

图 4.6　一个圆沿半径为其两倍的圆的内侧滚动时，小圆圆周上的点 P 描出一条直线段。

若定圆的半径为动圆半径的三倍，则经初等计算可得，该摆线恰与定圆相交于三点，且曲线形态如图 <img class="inline-scan" src="../notation/p0357/m001.png" alt="原书行内记号" width="297" height="63" style="width:3.713em;height:auto;vertical-align:-0.043em"> 图 <img class="inline-scan" src="../notation/p0357/m002.png" alt="原书行内记号" width="119" height="58" style="width:1.488em;height:auto;vertical-align:-0.018em"> 所示。更一般的曲线称为摆线（外摆线、内摆线）是通过对附着于圆 <img class="inline-scan" src="../notation/p0357/expr-76e094a0ff6c95.png" alt="原书行内公式" width="61" height="56" style="width:0.763em;height:auto;vertical-align:-0.005em"> 上（但不必在圆周上）的一点的运动，当该圆沿直线滚动，或沿另一圆的内侧或外侧滚动时获得（见图 4.7）。另一类曲线产生于：一点在圆周上作匀速运动，而该圆的圆心自身沿直线或圆周作匀速运动。这些曲线...

<a id="page-358"></a>

## 第 333 页

[原始扫描页](../../scans/p0358.png)

[![原书图文，第 333 页](../../scans/p0358/b001.png)](../../scans/p0358/b001.png)

图 4.7　旋轮线。

在托勒密对天体视运动的描述中起着核心作用。本章稍后将讨论摆线的一些显著性质 <img class="inline-scan" src="../notation/p0358/m001.png" alt="原书行内记号" width="282" height="85" style="width:3.418em;height:auto;vertical-align:-0.283em"> <a class="formula-context" data-focus="0.01360,0.71211,0.03568,0.74829" href="../../scans/p0358/b001.png" aria-label="在原书图中定位此式">见原式</a>。曲线的分类。方向。曲线最显著的特征之一是其分段的数量或分支的数量，以及它所具有的环的数量。双曲线是这样一个由两个不连续分支组成的曲线的例子；<a class="formula-context" data-focus="0.63205,0.93795,0.78348,0.96278" href="../../scans/p0358/b001.png" aria-label="在原书图中定位此式">见原式</a> 另一个这样的例子是曲线 <a class="formula-context" data-focus="0.48299,0.93067,0.60695,0.96579" href="../../scans/p0358/b001.png" aria-label="在原书图中定位此式">见原式</a>，它由两个分离的卵形组成。我们将主要关注由单一部分组成的曲线，即连通曲线。连通曲线可以自相交，例如摆线（图 4.7）或图 4.8 中的“双纽线”。

[![原书图文，第 333 页](../../scans/p0358/b002.png)](../../scans/p0358/b002.png)

一条无自交点的连通曲线称为简单曲线。在简单曲线中，我们仍可区分闭合曲线（如圆或椭圆）与非闭合曲线（如抛物线或直线段）。在此，我们既不试图给出曲线的严格分类，也不试图给出完备的分类，而仅指出曲线某些对参数化……具有意义的“拓扑”特征。

[![原书图文，第 333 页](../../scans/p0358/b003.png)](../../scans/p0358/b003.png)

简单弧 由两个连续函数 <img class="inline-scan" src="../notation/p0358/m003.png" alt="原书行内记号" width="652" height="109" style="width:7.903em;height:auto;vertical-align:-0.440em"> 对曲线 <img class="inline-scan" src="../notation/p0358/m002.png" alt="原书行内记号" width="59" height="63" style="width:0.715em;height:auto;vertical-align:-0.016em"> 的参数表示，定义了 <img class="inline-scan" src="../notation/p0358/m004.png" alt="原书行内记号" width="197" height="72" style="width:2.388em;height:auto;vertical-align:-0.004em"> 或其一部分的映射

<a id="page-359"></a>

## 第 334 页

[原始扫描页](../../scans/p0359.png)

[![原书图文，第 334 页](../../scans/p0359/b001.png)](../../scans/p0359/b001.png)

满射到 <img class="inline-scan" src="../notation/p0359/m001.png" alt="原书行内记号" width="76" height="61" style="width:0.885em;height:auto;vertical-align:-0.004em">我们称 <img class="inline-scan" src="../../scans/p0359/i002.png" alt="原书行内记号" width="57" height="61" style="width:0.664em;height:auto;vertical-align:-0.012em"> 为简单 <img class="inline-scan" src="../../scans/p0359/i003.png" alt="原书行内记号" width="109" height="42" style="width:1.270em;height:auto;vertical-align:-0.012em">，如果它能够以如下方式表示：参数 <img class="inline-scan" src="../../scans/p0359/i004.png" alt="原书行内记号" width="23" height="51" style="width:0.268em;height:auto;vertical-align:-0.012em"> 描述 <img class="inline-scan" src="../../scans/p0359/i006.png" alt="原书行内记号" width="208" height="74" style="width:2.423em;height:auto;vertical-align:-0.186em"> 上的闭区间 <img class="inline-scan" src="../../scans/p0359/i005.png" alt="原书行内记号" width="170" height="78" style="width:1.981em;height:auto;vertical-align:-0.210em">，该区间构成函数 <img class="inline-scan" src="../../scans/p0359/i007.png" alt="原书行内记号" width="357" height="85" style="width:4.159em;height:auto;vertical-align:-0.233em"> 的定义域，并且，此外，区间内不同的 <img class="inline-scan" src="../notation/p0359/m002.png" alt="原书行内记号" width="25" height="52" style="width:0.291em;height:auto;vertical-align:-0.004em"> 对应于 <img class="inline-scan" src="../notation/p0359/m004.png" alt="原书行内记号" width="74" height="62" style="width:0.862em;height:auto;vertical-align:-0.050em"> 上不同的点 <img class="inline-scan" src="../notation/p0359/m003.png" alt="原书行内记号" width="57" height="61" style="width:0.664em;height:auto;vertical-align:-0.039em">。

[![原书图文，第 334 页](../../scans/p0359/b002.png)](../../scans/p0359/b002.png)

一个例子是抛物线 <img class="inline-scan" src="../notation/p0359/expr-9a281e41bc1b91.png" alt="原书行内公式" width="606" height="78" style="width:7.060em;height:auto;vertical-align:-0.179em">，其中 <img class="inline-scan" src="../notation/p0359/expr-f86cfa2c54b58e.png" alt="原书行内公式" width="379" height="78" style="width:4.416em;height:auto;vertical-align:-0.202em">。同样的 <img class="inline-scan" src="../../scans/p0359/i010.png" alt="原书行内记号" width="198" height="62" style="width:2.307em;height:auto;vertical-align:-0.012em">（即在平面中的同一点）可以用多种方式参数化表示。任何单调连续

[![原书图文，第 334 页](../../scans/p0359/b003.png)](../../scans/p0359/b003.png)

函数" <img class="inline-scan" src="../notation/p0359/expr-e5ed4cf6aa7209.png" alt="原书行内公式" width="224" height="84" style="width:2.610em;height:auto;vertical-align:-0.225em"> 在 <img class="inline-scan" src="../notation/p0359/expr-a574d4d1b240d2.png" alt="原书行内公式" width="362" height="78" style="width:4.217em;height:auto;vertical-align:-0.167em"> 上定义了一个参数"，使得 <img class="inline-scan" src="../notation/p0359/expr-2f4f68d913fad7.png" alt="原书行内公式" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.008em"> 和 <img class="inline-scan" src="../notation/p0359/expr-265d53a3b17ed3.png" alt="原书行内公式" width="44" height="59" style="width:0.513em;height:auto;vertical-align:-0.202em"> 是" 的连续函数，在合适的闭区间 <img class="inline-scan" src="../../scans/p0359/i012.png" alt="原书行内记号" width="203" height="82" style="width:2.365em;height:auto;vertical-align:-0.245em"> 中；" 的不同取值对应于不同的 <img class="inline-scan" src="../../scans/p0359/i013.png" alt="原书行内记号" width="72" height="62" style="width:0.839em;height:auto;vertical-align:-0.023em">。事实上，

[![原书图文，第 334 页](../../scans/p0359/b004.png)](../../scans/p0359/b004.png)

正如显而易见，连续的单调置换 <img class="inline-scan" src="../notation/p0359/expr-2320b5fafab13e.png" alt="原书行内公式" width="296" height="83" style="width:3.449em;height:auto;vertical-align:-0.273em"> 提供了简单 <img class="inline-scan" src="../notation/p0359/m005.png" alt="原书行内记号" width="109" height="45" style="width:1.270em;height:auto;vertical-align:-0.016em"> 的最一般的连续参数表示，该表示将 <img class="inline-scan" src="../../scans/p0359/i015.png" alt="原书行内记号" width="107" height="44" style="width:1.247em;height:auto;vertical-align:-0.012em"> 的不同点映射到不同的参数值。（参见关于 [第 55 页](chapter-01.md#page-80) 的一一连续……的注记）

[![原书图文，第 334 页](../../scans/p0359/b005.png)](../../scans/p0359/b005.png)

对于简单曲线 <img class="inline-scan" src="../../scans/p0359/i017.png" alt="原书行内记号" width="199" height="61" style="width:2.318em;height:auto;vertical-align:-0.023em"> 的一个特殊参数表示 <img class="inline-scan" src="../notation/p0359/m006.png" alt="原书行内记号" width="629" height="81" style="width:7.328em;height:auto;vertical-align:-0.213em">，在 <img class="inline-scan" src="../../scans/p0359/i018.png" alt="原书行内记号" width="60" height="67" style="width:0.699em;height:auto;vertical-align:-0.023em"> 上对应于参数 <img class="inline-scan" src="../notation/p0359/m007.png" alt="原书行内记号" width="45" height="52" style="width:0.524em;height:auto;vertical-align:-0.016em"> 增大的方向有一个确定的意义。给定任意两个不同的点 <img class="inline-scan" src="../../scans/p0359/i020.png" alt="原书行内记号" width="223" height="76" style="width:2.598em;height:auto;vertical-align:-0.198em">，我们说 <img class="inline-scan" src="../../scans/p0359/i021.png" alt="原书行内记号" width="83" height="75" style="width:0.967em;height:auto;vertical-align:-0.198em"> 在 <img class="inline-scan" src="../notation/p0359/m008.png" alt="原书行内记号" width="85" height="78" style="width:0.990em;height:auto;vertical-align:-0.203em"> 之后，如果 <img class="inline-scan" src="../notation/p0359/m009.png" alt="原书行内记号" width="81" height="76" style="width:0.944em;height:auto;vertical-align:-0.180em"> 属于参数 <img class="inline-scan" src="../notation/p0359/m010.png" alt="原书行内记号" width="46" height="52" style="width:0.536em;height:auto;vertical-align:-0.028em"> 的较大值。如果引入一个新的参数"，通过一个连续增函数" <img class="inline-scan" src="../notation/p0359/m011.png" alt="原书行内记号" width="224" height="83" style="width:2.610em;height:auto;vertical-align:-0.214em">，则关于"的点对的顺序保持不变；参数"在<img class="inline-scan" src="../notation/p0359/m012.png" alt="原书行内记号" width="75" height="63" style="width:0.874em;height:auto;vertical-align:-0.040em">上定义相同的定向。如果 <img class="inline-scan" src="../notation/p0359/m013.png" alt="原书行内记号" width="126" height="84" style="width:1.468em;height:auto;vertical-align:-0.261em"> 递减，则方向相反。

弧的方向或定向 一个定向或定向的简单 <img class="inline-scan" src="../../scans/p0359/i030.png" alt="原书行内记号" width="107" height="44" style="width:1.247em;height:auto;vertical-align:-0.023em"> 是指选定了一个确定的方向（例如，对应于某个参数 <img class="inline-scan" src="../../scans/p0359/i031.png" alt="原书行内记号" width="85" height="78" style="width:0.990em;height:auto;vertical-align:-0.221em"> 增加的那个方向），该方向随后称为该 <img class="inline-scan" src="../../scans/p0359/i032.png" alt="原书行内记号" width="126" height="43" style="width:1.468em;height:auto;vertical-align:-0.023em"> 上的正方向。若已知弧 <img class="inline-scan" src="../../scans/p0359/i033.png" alt="原书行内记号" width="107" height="43" style="width:1.247em;height:auto;vertical-align:-0.012em"> 的两个端点中哪一个先于另一个，则正向便完全确定。我们称紧随其后的终点为最终点，<img class="inline-scan" src="../../scans/p0359/i034.png" alt="原书行内记号" width="126" height="55" style="width:1.468em;height:auto;vertical-align:-0.163em">另一个是初始点。给定任意参数表示

[![原书图文，第 334 页](../../scans/p0359/b006.png)](../../scans/p0359/b006.png)

<img class="inline-scan" src="../notation/p0359/m014.png" alt="原书行内记号" width="663" height="80" style="width:7.724em;height:auto;vertical-align:-0.214em"> 的定向 <img class="inline-scan" src="../notation/p0359/m015.png" alt="原书行内记号" width="128" height="58" style="width:1.491em;height:auto;vertical-align:-0.180em">，其中 <img class="inline-scan" src="../notation/p0359/m016.png" alt="原书行内记号" width="394" height="78" style="width:4.590em;height:auto;vertical-align:-0.191em"> 正方向为参数值增加的方向；若参数值 <img class="inline-scan" src="../notation/p0359/m017.png" alt="原书行内记号" width="136" height="44" style="width:1.584em;height:auto;vertical-align:0.007em"> 对应于起点，而 <img class="inline-scan" src="../../scans/p0359/i037.png" alt="原书行内记号" width="135" height="63" style="width:1.573em;height:auto;vertical-align:-0.012em"> 对应于终点；否则，增加的方向即为 <img class="inline-scan" src="../notation/p0359/m018.png" alt="原书行内记号" width="109" height="45" style="width:1.270em;height:auto;vertical-align:-0.005em"> 上的负方向（图。<img class="inline-scan" src="../notation/p0359/m019.png" alt="原书行内记号" width="153" height="80" style="width:1.783em;height:auto;vertical-align:-0.191em"> 任意两个不同的点 <img class="inline-scan" src="../../scans/p0359/i039.png" alt="原书行内记号" width="340" height="76" style="width:3.961em;height:auto;vertical-align:-0.175em"> 一条简单 <img class="inline-scan" src="../../scans/p0359/i040.png" alt="原书行内记号" width="204" height="61" style="width:2.377em;height:auto;vertical-align:0.000em"> 确定一个端点为 <img class="inline-scan" src="../../scans/p0359/i041.png" alt="原书行内记号" width="237" height="76" style="width:2.761em;height:auto;vertical-align:-0.163em"> 的子弧，该子弧由参数值介于 <img class="inline-scan" src="../notation/p0359/m020.png" alt="原书行内记号" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.191em"> 与 <img class="inline-scan" src="../notation/p0359/m021.png" alt="原书行内记号" width="102" height="78" style="width:1.188em;height:auto;vertical-align:-0.203em"> 之间的点组成。如果 <img class="inline-scan" src="../notation/p0359/m022.png" alt="原书行内记号" width="58" height="62" style="width:0.676em;height:auto;vertical-align:-0.016em"> 是定向的 <img class="inline-scan" src="../notation/p0359/m023.png" alt="原书行内记号" width="109" height="46" style="width:1.270em;height:auto;vertical-align:-0.016em">，且 <img class="inline-scan" src="../notation/p0359/m024.png" alt="原书行内记号" width="83" height="78" style="width:0.967em;height:auto;vertical-align:-0.191em"> 在 <img class="inline-scan" src="../../scans/p0359/i045.png" alt="原书行内记号" width="75" height="73" style="width:0.874em;height:auto;vertical-align:-0.163em"> 上按正向方向位于 <img class="inline-scan" src="../../scans/p0359/i044.png" alt="原书行内记号" width="81" height="75" style="width:0.944em;height:auto;vertical-align:-0.198em"> 之后，则得到一个定向子弧，其起点为 <img class="inline-scan" src="../notation/p0359/m025.png" alt="原书行内记号" width="82" height="77" style="width:0.955em;height:auto;vertical-align:-0.202em">，终点为 <img class="inline-scan" src="../../scans/p0359/i047.png" alt="原书行内记号" width="99" height="75" style="width:1.153em;height:auto;vertical-align:-0.186em">。在定向简单 <img class="inline-scan" src="../../scans/p0359/i048.png" alt="原书行内记号" width="190" height="61" style="width:2.214em;height:auto;vertical-align:-0.012em"> 上取有限个分点，便将 <img class="inline-scan" src="../../scans/p0359/i049.png" alt="原书行内记号" width="107" height="44" style="width:1.247em;height:auto;vertical-align:0.000em"> 分解为一系列定向

<a id="page-360"></a>

## 第 335 页

[原始扫描页](../../scans/p0360.png)

[![原书图文，第 335 页](../../scans/p0360/b001.png)](../../scans/p0360/b001.png)

图 4.8　走向与参数表示。

子弧，其中一条子弧的起点是前一条子弧的终点。

通常，局限于简单弧并坚持不同的参数值 <img class="inline-scan" src="../../scans/p0360/i001.png" alt="原书行内记号" width="24" height="50" style="width:0.280em;height:auto;vertical-align:-0.012em"> 对应于曲线的不同点是行不通的。

[![原书图文，第 335 页](../../scans/p0360/b002.png)](../../scans/p0360/b002.png)

曲线。例如，方程 <img class="inline-scan" src="../notation/p0360/expr-8897146f2d8627.png" alt="原书行内公式" width="630" height="81" style="width:7.340em;height:auto;vertical-align:-0.213em"> 给出了运动粒子 <img class="inline-scan" src="../notation/p0360/m001.png" alt="原书行内记号" width="57" height="61" style="width:0.664em;height:auto;vertical-align:-0.015em"> 在时刻 <img class="inline-scan" src="../notation/p0360/m002.png" alt="原书行内记号" width="46" height="65" style="width:0.536em;height:auto;vertical-align:-0.167em"> 的位置。这里没有任何理由说明粒子不能暂时静止，或者其轨迹不能是

[![原书图文，第 335 页](../../scans/p0360/b003.png)](../../scans/p0360/b003.png)

允许其自相交，使得粒子在较晚时刻返回同一位置。

图 4.9　带环的曲线 x = t² − 1，y = t³ − t。图中所示为 t 增大时的走向。

<a id="page-361"></a>

## 第 336 页

[原始扫描页](../../scans/p0361.png)

[![原书图文，第 336 页](../../scans/p0361/b001.png)](../../scans/p0361/b001.png)

一个例子是曲线 <img class="inline-scan" src="../notation/p0361/m001.png" alt="原书行内记号" width="808" height="80" style="width:9.414em;height:auto;vertical-align:-0.203em">，它也可以完全由三次方程 <img class="inline-scan" src="../notation/p0361/expr-0c0c7061e23913.png" alt="原书行内公式" width="738" height="82" style="width:8.598em;height:auto;vertical-align:-0.226em"> 描述。当 <img class="inline-scan" src="../notation/p0361/expr-33b8290c9e9336.png" alt="原书行内公式" width="26" height="52" style="width:0.303em;height:auto;vertical-align:-0.016em"> 从 <img class="inline-scan" src="../notation/p0361/expr-5819cdec514c57.png" alt="原书行内公式" width="151" height="45" style="width:1.759em;height:auto;vertical-align:0.007em"> 变化到 <img class="inline-scan" src="../notation/p0361/expr-0861da38df72a8.png" alt="原书行内公式" width="151" height="64" style="width:1.759em;height:auto;vertical-align:-0.110em"> 时，该曲线两次穿过原点，分别在 <img class="inline-scan" src="../notation/p0361/expr-70950e8da0074f.png" alt="原书行内公式" width="267" height="64" style="width:3.111em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0361/expr-9424360b5ee44c.png" alt="原书行内公式" width="265" height="70" style="width:3.087em;height:auto;vertical-align:-0.098em">（图 <img class="inline-scan" src="../notation/p0361/expr-19a659e14d2bc3.png" alt="原书行内公式" width="153" height="79" style="width:1.783em;height:auto;vertical-align:-0.203em">）。我们不难验证，曲线的所有其他点都属于 <img class="inline-scan" src="../../scans/p0361/i001.png" alt="原书行内记号" width="42" height="50" style="width:0.489em;height:auto;vertical-align:-0.023em"> 的某个唯一值。几何上，区间

[![原书图文，第 336 页](../../scans/p0361/b002.png)](../../scans/p0361/b002.png)

<img class="inline-scan" src="../notation/p0361/expr-1529a8cb35bb07.png" alt="原书行内公式" width="508" height="71" style="width:5.918em;height:auto;vertical-align:-0.109em"> 对应于曲线的回路。同样地，<img class="inline-scan" src="../../scans/p0361/i002.png" alt="原书行内记号" width="24" height="49" style="width:0.280em;height:auto;vertical-align:-0.012em"> 增加的定向在曲线上点的某些顺序，至少如果我们将对应于 <img class="inline-scan" src="../../scans/p0361/i003.png" alt="原书行内记号" width="264" height="61" style="width:3.076em;height:auto;vertical-align:-0.012em"> 的点以某种方式可视化。

[![原书图文，第 336 页](../../scans/p0361/b003.png)](../../scans/p0361/b003.png)

与 <img class="inline-scan" src="../notation/p0361/expr-18544907c0e9d8.png" alt="原书行内公式" width="266" height="71" style="width:3.099em;height:auto;vertical-align:-0.110em"> 作为互异的，一个位于另一个的“上方”。整个定向三次曲线可以分解为定向简单

[![原书图文，第 336 页](../../scans/p0361/b004.png)](../../scans/p0361/b004.png)

例如，将圆弧分为对应于 <img class="inline-scan" src="../notation/p0361/expr-27bd4d9030b64d.png" alt="原书行内公式" width="548" height="77" style="width:6.384em;height:auto;vertical-align:-0.191em"> 的圆弧，其中 <img class="inline-scan" src="../../scans/p0361/i004.png" alt="原书行内记号" width="41" height="41" style="width:0.478em;height:auto;vertical-align:-0.012em"> 遍历所有整数。

闭曲线 参数表示的标准例子是

[![原书图文，第 336 页](../../scans/p0361/b006.png)](../../scans/p0361/b006.png)

不同 <img class="inline-scan" src="../notation/p0361/m002.png" alt="原书行内记号" width="28" height="52" style="width:0.326em;height:auto;vertical-align:-0.051em"> 对应曲线上同一点，由公式给出

[![原书图文，第 336 页](../../scans/p0361/b007.png)](../../scans/p0361/b007.png)

描述一个半径为 <img class="inline-scan" src="../../scans/p0361/i005.png" alt="原书行内记号" width="24" height="49" style="width:0.280em;height:auto;vertical-align:0.000em"> 的圆周上点的匀速运动，

[![原书图文，第 336 页](../../scans/p0361/b008.png)](../../scans/p0361/b008.png)

时间。当 <img class="inline-scan" src="../notation/p0361/expr-251b1cf8454472.png" alt="原书行内公式" width="25" height="53" style="width:0.291em;height:auto;vertical-align:-0.051em"> 从 <img class="inline-scan" src="../notation/p0361/expr-21022362696661.png" alt="原书行内公式" width="152" height="44" style="width:1.771em;height:auto;vertical-align:-0.016em"> 变化到 <img class="inline-scan" src="../notation/p0361/expr-8a215083423fed.png" alt="原书行内公式" width="151" height="64" style="width:1.759em;height:auto;vertical-align:-0.121em"> 时，点 <img class="inline-scan" src="../notation/p0361/expr-2a1d54dabe8768.png" alt="原书行内公式" width="362" height="80" style="width:4.217em;height:auto;vertical-align:-0.203em"> 逆时针方向无限多次描绘出该圆。我们可以通过将 <img class="inline-scan" src="../notation/p0361/m003.png" alt="原书行内记号" width="26" height="51" style="width:0.303em;height:auto;vertical-align:-0.016em"> 限制为任意长度为 <img class="inline-scan" src="../../scans/p0361/i007.png" alt="原书行内记号" width="117" height="62" style="width:1.363em;height:auto;vertical-align:-0.012em"> 的半开区间，使得圆上的点恰好被描述一次。

[![原书图文，第 336 页](../../scans/p0361/b009.png)](../../scans/p0361/b009.png)

区间的端点 <img class="inline-scan" src="../notation/p0361/m004.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:-0.039em"> 和 <img class="inline-scan" src="../notation/p0361/m005.png" alt="原书行内记号" width="261" height="71" style="width:3.041em;height:auto;vertical-align:-0.132em"> 对应于圆上的同一点。此处，参数区间的端点对曲线具有 <img class="inline-scan" src="../../scans/p0361/i009.png" alt="原书行内记号" width="89" height="67" style="width:1.037em;height:auto;vertical-align:-0.315em"> 特殊的几何意义。

[![原书图文，第 336 页](../../scans/p0361/b010.png)](../../scans/p0361/b010.png)

通常，定义在闭区间 <img class="inline-scan" src="../notation/p0361/m006.png" alt="原书行内记号" width="360" height="78" style="width:4.194em;height:auto;vertical-align:-0.203em"> 上的一对 <img class="inline-scan" src="../notation/p0361/expr-a61930e0cb11dc.png" alt="原书行内公式" width="389" height="82" style="width:4.532em;height:auto;vertical-align:-0.261em"> 函数 <img class="inline-scan" src="../notation/p0361/expr-8705760b6e270f.png" alt="原书行内公式" width="646" height="86" style="width:7.526em;height:auto;vertical-align:-0.226em">，若满足 <img class="inline-scan" src="../notation/p0361/m007.png" alt="原书行内记号" width="240" height="85" style="width:2.796em;height:auto;vertical-align:-0.191em"> <img class="inline-scan" src="../notation/p0361/m008.png" alt="原书行内记号" width="629" height="94" style="width:7.328em;height:auto;vertical-align:-0.389em">，则代表一条闭曲线。若不同的 <img class="inline-scan" src="../notation/p0361/m009.png" alt="原书行内记号" width="270" height="63" style="width:3.146em;height:auto;vertical-align:0.007em">，则闭曲线是简单的。

[![原书图文，第 336 页](../../scans/p0361/b011.png)](../../scans/p0361/b011.png)

当 <img class="inline-scan" src="../notation/p0361/expr-07343d0e0ab018.png" alt="原书行内公式" width="361" height="77" style="width:4.206em;height:auto;vertical-align:-0.203em"> 对应于不同的点 <img class="inline-scan" src="../notation/p0361/expr-931f1f72f142f2.png" alt="原书行内公式" width="200" height="80" style="width:2.330em;height:auto;vertical-align:-0.168em"> 时，对应于 <img class="inline-scan" src="../notation/p0361/m010.png" alt="原书行内记号" width="192" height="50" style="width:2.237em;height:auto;vertical-align:-0.005em"> 和 <img class="inline-scan" src="../notation/p0361/m011.png" alt="原书行内记号" width="191" height="64" style="width:2.225em;height:auto;vertical-align:-0.005em"> 的点可以是曲线上的任意点；它仅仅是我们“切断”曲线以使其点与轴上某区间的那些点相对应的点。

由周期函数表示的闭曲线 正如圆的例子一样，我们可以通过选取 <img class="inline-scan" src="../notation/p0361/m012.png" alt="原书行内记号" width="135" height="86" style="width:1.573em;height:auto;vertical-align:-0.249em"> 和 <img class="inline-scan" src="../notation/p0361/m013.png" alt="原书行内记号" width="136" height="82" style="width:1.584em;height:auto;vertical-align:-0.203em"> 为周期函数来避免区分任何特定的间断点，

[![原书图文，第 336 页](../../scans/p0361/b012.png)](../../scans/p0361/b012.png)

周期 <img class="inline-scan" src="../notation/p0361/expr-0f421387d7c031.png" alt="原书行内公式" width="408" height="88" style="width:4.753em;height:auto;vertical-align:-0.354em"> 在此处值得提出一些一般性的评论

<a id="page-362"></a>

## 第 337 页

[原始扫描页](../../scans/p0362.png)

关于周期函数，我们将在下文更详细地讨论。

[![原书图文，第 337 页](../../scans/p0362/b001.png)](../../scans/p0362/b001.png)

称一个 <img class="inline-scan" src="../notation/p0362/m001.png" alt="原书行内记号" width="446" height="82" style="width:5.299em;height:auto;vertical-align:-0.230em"> 为周期为 <img class="inline-scan" src="../notation/p0362/m002.png" alt="原书行内记号" width="53" height="65" style="width:0.630em;height:auto;vertical-align:-0.277em"> 的周期函数，如果它对所有 <img class="inline-scan" src="../notation/p0362/m003.png" alt="原书行内记号" width="26" height="53" style="width:0.309em;height:auto;vertical-align:-0.016em"> 都有定义，并且满足方程 <img class="inline-scan" src="../notation/p0362/expr-e799f1e44a014a.png" alt="原书行内公式" width="573" height="87" style="width:6.808em;height:auto;vertical-align:-0.277em">。因此，例如，三角函数 <img class="inline-scan" src="../notation/p0362/m004.png" alt="原书行内记号" width="151" height="65" style="width:1.794em;height:auto;vertical-align:-0.051em"> 和 <img class="inline-scan" src="../notation/p0362/m005.png" alt="原书行内记号" width="163" height="53" style="width:1.937em;height:auto;vertical-align:-0.051em"> 是周期为 <img class="inline-scan" src="../../scans/p0362/i002.png" alt="原书行内记号" width="110" height="60" style="width:1.307em;height:auto;vertical-align:-0.012em"> 的周期函数。

[![原书图文，第 337 页](../../scans/p0362/b002.png)](../../scans/p0362/b002.png)

（任何 <img class="inline-scan" src="../notation/p0362/m006.png" alt="原书行内记号" width="135" height="63" style="width:1.604em;height:auto;vertical-align:-0.051em"> 的倍数，当 <img class="inline-scan" src="../notation/p0362/m007.png" alt="原书行内记号" width="41" height="44" style="width:0.487em;height:auto;vertical-align:-0.039em"> 为整数时，也是周期。）几何地解释，<img class="inline-scan" src="../notation/p0362/m008.png" alt="原书行内记号" width="138" height="81" style="width:1.640em;height:auto;vertical-align:-0.218em"> 具有周期 <img class="inline-scan" src="../notation/p0362/m009.png" alt="原书行内记号" width="53" height="65" style="width:0.630em;height:auto;vertical-align:-0.289em">，如果将其图像向右平移 <img class="inline-scan" src="../notation/p0362/m010.png" alt="原书行内记号" width="54" height="66" style="width:0.642em;height:auto;vertical-align:-0.289em"> 个单位，则图像再次重合。

图 4.10　周期函数 f(t) 的图像。

既然 <img class="inline-scan" src="../notation/p0362/m011.png" alt="原书行内记号" width="292" height="82" style="width:3.469em;height:auto;vertical-align:-0.266em">“重复”自身，则存在一个周期为 <img class="inline-scan" src="../../scans/p0362/i006.png" alt="原书行内记号" width="51" height="64" style="width:0.606em;height:auto;vertical-align:-0.273em"> 的 <img class="inline-scan" src="../../scans/p0362/i005.png" alt="原书行内记号" width="430" height="80" style="width:5.109em;height:auto;vertical-align:-0.214em">。

[![原书图文，第 337 页](../../scans/p0362/b003.png)](../../scans/p0362/b003.png)

对于所有的 <a class="formula-context" data-focus="0.11007,0.00000,0.11877,0.20010" href="../../scans/p0362/b003.png" aria-label="在原书图中定位此式">见原式</a>，如果仅在一个长度为 <img class="inline-scan" src="../notation/p0362/m012.png" alt="原书行内记号" width="387" height="86" style="width:5.048em;height:auto;vertical-align:-0.383em"> 的区间 <img class="inline-scan" src="../notation/p0362/expr-38d82d09934c0a.png" alt="原书行内公式" width="362" height="79" style="width:4.301em;height:auto;vertical-align:-0.183em">（图 <img class="inline-scan" src="../notation/p0362/m013.png" alt="原书行内记号" width="194" height="80" style="width:2.530em;height:auto;vertical-align:-0.265em">）内已知，那么对于每一个 <img class="inline-scan" src="../notation/p0362/m014.png" alt="原书行内记号" width="27" height="53" style="width:0.352em;height:auto;vertical-align:-0.043em">，在区间 <img class="inline-scan" src="../notation/p0362/expr-d2c28c55d6dc13.png" alt="原书行内公式" width="383" height="82" style="width:4.551em;height:auto;vertical-align:-0.230em"> 中都存在一个值 <img class="inline-scan" src="../notation/p0362/m015.png" alt="原书行内记号" width="48" height="67" style="width:0.626em;height:auto;vertical-align:-0.017em">，使得 <img class="inline-scan" src="../notation/p0362/expr-55d6d1a58eef4b.png" alt="原书行内公式" width="429" height="90" style="width:5.097em;height:auto;vertical-align:-0.301em"> 成立，其中 <img class="inline-scan" src="../notation/p0362/expr-57debf66d4376d.png" alt="原书行内公式" width="41" height="43" style="width:0.487em;height:auto;vertical-align:-0.028em"> 是一个整数，<a class="formula-context" data-focus="0.92936,0.39623,0.98688,0.60027" href="../../scans/p0362/b003.png" aria-label="在原书图中定位此式">见原式</a> 只需对 <img class="inline-scan" src="../notation/p0362/m016.png" alt="原书行内记号" width="42" height="44" style="width:0.499em;height:auto;vertical-align:-0.040em"> 取不超过 <img class="inline-scan" src="../notation/p0362/m017.png" alt="原书行内记号" width="354" height="88" style="width:4.206em;height:auto;vertical-align:-0.253em"> <img class="inline-scan" src="../notation/p0362/m018.png" alt="原书行内记号" width="605" height="86" style="width:7.253em;height:auto;vertical-align:-0.281em"> 的最大整数即可。

事实上，我们可以从任意连续的 <img class="inline-scan" src="../notation/p0362/m019.png" alt="原书行内记号" width="446" height="87" style="width:5.299em;height:auto;vertical-align:-0.278em"> 开始

[![原书图文，第 337 页](../../scans/p0362/b004.png)](../../scans/p0362/b004.png)

一个半开区间<img class="inline-scan" src="../notation/p0362/expr-ebc4807ce6ee72.png" alt="原书行内公式" width="390" height="79" style="width:4.634em;height:auto;vertical-align:-0.195em">扩展函数显然为图 4.11：一个周期延拓的<a class="formula-context" data-focus="0.48401,0.67027,0.63060,0.74435" href="../../scans/p0362/b004.png" aria-label="在原书图中定位此式">见原式</a>从区间<img class="inline-scan" src="../notation/p0362/expr-4e83052b6bf4be.png" alt="原书行内公式" width="322" height="67" style="width:4.600em;height:auto;vertical-align:-0.120em">对所有 [M] 连续<img class="inline-scan" src="../notation/p0362/expr-cb1bf40896d1c0.png" alt="原书行内公式" width="26" height="53" style="width:0.309em;height:auto;vertical-align:-0.041em">并非具有如下形式的<img class="inline-scan" src="../notation/p0362/expr-bc7303cffd3fe7.png" alt="原书行内公式" width="401" height="87" style="width:4.764em;height:auto;vertical-align:-0.254em">配一个整数<img class="inline-scan" src="../notation/p0362/expr-abf94feab96e58.png" alt="原书行内公式" width="41" height="43" style="width:0.487em;height:auto;vertical-align:-0.076em">（图。<img class="inline-scan" src="../notation/p0362/expr-039608ee989c7f.png" alt="原书行内公式" width="192" height="79" style="width:2.281em;height:auto;vertical-align:-0.243em">例如，扩展函数<img class="inline-scan" src="../../scans/p0362/i008.png" alt="原书行内记号" width="136" height="79" style="width:1.616em;height:auto;vertical-align:-0.178em">由……定义<img class="inline-scan" src="../notation/p0362/m020.png" alt="原书行内记号" width="292" height="82" style="width:3.469em;height:auto;vertical-align:-0.171em">对于

[![原书图文，第 337 页](../../scans/p0362/b005.png)](../../scans/p0362/b005.png)

<img class="inline-scan" src="../notation/p0362/expr-4cb42c554b5678.png" alt="原书行内公式" width="355" height="77" style="width:4.218em;height:auto;vertical-align:-0.243em"> 周期性地，导致一个周期为 <img class="inline-scan" src="../notation/p0362/expr-f386c85d508aee.png" alt="原书行内公式" width="211" height="85" style="width:2.507em;height:auto;vertical-align:-0.243em"> 的函数，我们称之为"<img class="inline-scan" src="../../scans/p0362/i010.png" alt="原书行内记号" width="87" height="74" style="width:1.034em;height:auto;vertical-align:-0.178em"> 的分数部分”，该函数在点处不连续。

[![原书图文，第 337 页](../../scans/p0362/b006.png)](../../scans/p0362/b006.png)

<img class="inline-scan" src="../notation/p0362/expr-08a25efb075e02.png" alt="原书行内公式" width="26" height="52" style="width:0.309em;height:auto;vertical-align:-0.076em">这些是整数（图。<img class="inline-scan" src="../notation/p0362/expr-8cbf363bfd8419.png" alt="原书行内公式" width="234" height="80" style="width:2.780em;height:auto;vertical-align:-0.207em">通常，在<img class="inline-scan" src="../notation/p0362/expr-2f5832ddd835d6.png" alt="原书行内公式" width="399" height="79" style="width:4.741em;height:auto;vertical-align:-0.231em">周期延拓函数 J 将具有<img class="inline-scan" src="../notation/p0362/m021.png" alt="原书行内记号" width="379" height="81" style="width:4.503em;height:auto;vertical-align:-0.182em">这也将是……的极限。<a class="formula-context" data-focus="0.10864,0.66377,0.16763,1.00000" href="../../scans/p0362/b006.png" aria-label="在原书图中定位此式">见原式</a>从右趋近该点，而极限<img class="inline-scan" src="../notation/p0362/expr-25c61cbb3a85f3.png" alt="原书行内公式" width="136" height="81" style="width:1.616em;height:auto;vertical-align:-0.123em">从左方将等同于该点<img class="inline-scan" src="../../scans/p0362/i013.png" alt="原书行内记号" width="59" height="63" style="width:0.701em;height:auto;vertical-align:-0.012em">在最大的情况下

<a id="page-363"></a>

## 第 338 页

[原始扫描页](../../scans/p0363.png)

目前我们感兴趣的是这样一个函数：它在闭区间 <img class="inline-scan" src="../../scans/p0363/i001.png" alt="原书行内记号" width="361" height="75" style="width:4.165em;height:auto;vertical-align:-0.173em"> 上有定义且连续，并且其端点值相同 <img class="inline-scan" src="../../scans/p0363/i002.png" alt="原书行内记号" width="662" height="84" style="width:7.638em;height:auto;vertical-align:-0.231em">。继续这样的函数

[![原书图文，第 338 页](../../scans/p0363/b001.png)](../../scans/p0363/b001.png)

周期性地总是导致一个周期为 <a class="formula-context" data-focus="0.74568,0.00000,0.85319,1.00000" href="../../scans/p0363/b001.png" aria-label="在原书图中定位此式">见原式</a> 的 <img class="inline-scan" src="../notation/p0363/expr-23eaf6d5207364.png" alt="原书行内公式" width="444" height="81" style="width:5.123em;height:auto;vertical-align:-0.201em"> 函数，该函数对所有 <img class="inline-scan" src="../notation/p0363/m001.png" alt="原书行内记号" width="46" height="54" style="width:0.531em;height:auto;vertical-align:-0.050em"> 都是连续的（图 <img class="inline-scan" src="../notation/p0363/m002.png" alt="原书行内记号" width="238" height="81" style="width:2.746em;height:auto;vertical-align:-0.234em">）。连续的周期函数非常适合表示闭曲线 <img class="inline-scan" src="../notation/p0363/m003.png" alt="原书行内记号" width="75" height="64" style="width:0.865em;height:auto;vertical-align:-0.016em">。设 <img class="inline-scan" src="../notation/p0363/m004.png" alt="原书行内记号" width="59" height="63" style="width:0.681em;height:auto;vertical-align:-0.016em"> 由 <img class="inline-scan" src="../notation/p0363/m005.png" alt="原书行内记号" width="669" height="87" style="width:7.719em;height:auto;vertical-align:-0.259em"> 参数化给出，在区间 <img class="inline-scan" src="../notation/p0363/m006.png" alt="原书行内记号" width="147" height="87" style="width:1.696em;height:auto;vertical-align:-0.270em"> 上连续，且在两端具有相同的值 <img class="inline-scan" src="../../scans/p0363/i007.png" alt="原书行内记号" width="360" height="76" style="width:4.154em;height:auto;vertical-align:-0.162em">。

[![原书图文，第 338 页](../../scans/p0363/b002.png)](../../scans/p0363/b002.png)

端点。我们可以将这些函数的定义延拓到图 4.12 所示的所有值：<img class="inline-scan" src="../notation/p0363/expr-569363ce211ac1.png" alt="原书行内公式" width="124" height="75" style="width:1.691em;height:auto;vertical-align:-0.319em"> 在区间 <img class="inline-scan" src="../notation/p0363/expr-2ec686e7cab91f.png" alt="原书行内公式" width="329" height="64" style="width:4.486em;height:auto;vertical-align:-0.183em"> 上的 <img class="inline-scan" src="../notation/p0363/m007.png" alt="原书行内记号" width="26" height="52" style="width:0.300em;height:auto;vertical-align:-0.015em"> 的 <img class="inline-scan" src="../notation/p0363/m008.png" alt="原书行内记号" width="49" height="85" style="width:0.565em;height:auto;vertical-align:-0.223em"> 和 <img class="inline-scan" src="../notation/p0363/m009.png" alt="原书行内记号" width="51" height="61" style="width:0.588em;height:auto;vertical-align:-0.223em"> 具有周期 <img class="inline-scan" src="../notation/p0363/m010.png" alt="原书行内记号" width="375" height="86" style="width:4.327em;height:auto;vertical-align:-0.269em">，并且对所有的 <img class="inline-scan" src="../../scans/p0363/i012.png" alt="原书行内记号" width="45" height="50" style="width:0.519em;height:auto;vertical-align:-0.035em"> 均连续。对于任意 <img class="inline-scan" src="../../scans/p0363/i013.png" alt="原书行内记号" width="24" height="49" style="width:0.277em;height:auto;vertical-align:-0.023em">，延拓后的参数表示仅

[![原书图文，第 338 页](../../scans/p0363/b003.png)](../../scans/p0363/b003.png)

给出 <img class="inline-scan" src="../notation/p0363/expr-905c46a11352e3.png" alt="原书行内公式" width="77" height="75" style="width:0.888em;height:auto;vertical-align:-0.154em"> 的点，因为我们有 <img class="inline-scan" src="../notation/p0363/expr-bf521af3427e0f.png" alt="原书行内公式" width="408" height="90" style="width:4.708em;height:auto;vertical-align:-0.269em">，其中 <img class="inline-scan" src="../notation/p0363/expr-b977fb851d09ad.png" alt="原书行内公式" width="43" height="44" style="width:0.496em;height:auto;vertical-align:-0.004em"> 为整数，且 <img class="inline-scan" src="../../scans/p0363/i014.png" alt="原书行内记号" width="401" height="79" style="width:4.627em;height:auto;vertical-align:-0.150em">。对应于 <img class="inline-scan" src="../../scans/p0363/i015.png" alt="原书行内记号" width="24" height="50" style="width:0.277em;height:auto;vertical-align:0.012em"> 的点则与后者相同

[![原书图文，第 338 页](../../scans/p0363/b004.png)](../../scans/p0363/b004.png)

对应于 <img class="inline-scan" src="../notation/p0363/expr-7028a533642efa.png" alt="原书行内公式" width="69" height="80" style="width:0.796em;height:auto;vertical-align:-0.178em">，该点位于 <img class="inline-scan" src="../notation/p0363/expr-2143c2beccaef5.png" alt="原书行内公式" width="75" height="63" style="width:0.865em;height:auto;vertical-align:-0.039em"> 上；当 <img class="inline-scan" src="../notation/p0363/expr-b0d9e6ac850528.png" alt="原书行内公式" width="26" height="52" style="width:0.300em;height:auto;vertical-align:-0.016em"> 从 <img class="inline-scan" src="../notation/p0363/expr-21cde1c035b43e.png" alt="原书行内公式" width="151" height="45" style="width:1.742em;height:auto;vertical-align:-0.005em"> 变化至 <img class="inline-scan" src="../notation/p0363/expr-87d5cf71b933b4.png" alt="原书行内公式" width="152" height="65" style="width:1.754em;height:auto;vertical-align:-0.109em"> 时，点 <img class="inline-scan" src="../notation/p0363/m011.png" alt="原书行内记号" width="181" height="80" style="width:2.088em;height:auto;vertical-align:-0.201em"> 无限次地遍历曲线 <img class="inline-scan" src="../../scans/p0363/i017.png" alt="原书行内记号" width="57" height="61" style="width:0.658em;height:auto;vertical-align:-0.023em">，正如在圆 <img class="inline-scan" src="../notation/p0363/m012.png" alt="原书行内记号" width="842" height="79" style="width:9.715em;height:auto;vertical-align:-0.189em"> 中那样。此处参数的特殊作用

[![原书图文，第 338 页](../../scans/p0363/b005.png)](../../scans/p0363/b005.png)

<img class="inline-scan" src="../notation/p0363/expr-5d519acc1b5efe.png" alt="原书行内公式" width="194" height="52" style="width:2.238em;height:auto;vertical-align:-0.016em"> 的值被移除。对于任意 <img class="inline-scan" src="../notation/p0363/expr-376802b64fcb35.png" alt="原书行内公式" width="45" height="41" style="width:0.519em;height:auto;vertical-align:-0.016em">，当 <img class="inline-scan" src="../notation/p0363/expr-ed3461cb71416d.png" alt="原书行内公式" width="26" height="53" style="width:0.300em;height:auto;vertical-align:-0.015em"> 从 <img class="inline-scan" src="../notation/p0363/expr-1e7aa7266fd89f.png" alt="原书行内公式" width="44" height="41" style="width:0.508em;height:auto;vertical-align:0.008em"> 变至 <img class="inline-scan" src="../notation/p0363/expr-c957f0b23c866e.png" alt="原书行内公式" width="228" height="79" style="width:2.631em;height:auto;vertical-align:-0.258em"> 时，整个曲线已由 <img class="inline-scan" src="../notation/p0363/expr-707db2b401cf9e.png" alt="原书行内公式" width="647" height="85" style="width:7.465em;height:auto;vertical-align:-0.223em"> 表示。对应于参数值 <img class="inline-scan" src="../notation/p0363/m013.png" alt="原书行内记号" width="26" height="53" style="width:0.300em;height:auto;vertical-align:-0.027em"> 的闭曲线 <img class="inline-scan" src="../../scans/p0363/i023.png" alt="原书行内记号" width="58" height="61" style="width:0.669em;height:auto;vertical-align:-0.023em"> 的一部分，若在区间 <img class="inline-scan" src="../../scans/p0363/i025.png" alt="原书行内记号" width="366" height="81" style="width:4.223em;height:auto;vertical-align:-0.208em"> 内不同的 <img class="inline-scan" src="../../scans/p0363/i027.png" alt="原书行内记号" width="270" height="63" style="width:3.115em;height:auto;vertical-align:0.000em"> 值，则形成一条简单 <img class="inline-scan" src="../../scans/p0363/i026.png" alt="原书行内记号" width="108" height="44" style="width:1.246em;height:auto;vertical-align:-0.012em">。

<a id="page-364"></a>

## 第 339 页

[原始扫描页](../../scans/p0364.png)

在该区间内导致不同的点 <img class="inline-scan" src="../../scans/p0364/i001.png" alt="原书行内记号" width="198" height="79" style="width:2.400em;height:auto;vertical-align:-0.218em">。整个闭曲线 <img class="inline-scan" src="../../scans/p0364/i002.png" alt="原书行内记号" width="59" height="61" style="width:0.715em;height:auto;vertical-align:-0.024em">。

[![原书图文，第 339 页](../../scans/p0364/b001.png)](../../scans/p0364/b001.png)

若不同 <img class="inline-scan" src="../notation/p0364/expr-48a6ddb949d782.png" alt="原书行内公式" width="26" height="52" style="width:0.315em;height:auto;vertical-align:-0.028em"> 在相同区间 <img class="inline-scan" src="../notation/p0364/expr-4364f4d84c4771.png" alt="原书行内公式" width="532" height="81" style="width:6.448em;height:auto;vertical-align:-0.283em"> 内始终对应 <img class="inline-scan" src="../../scans/p0364/i003.png" alt="原书行内记号" width="72" height="60" style="width:0.873em;height:auto;vertical-align:-0.024em"> 上不同的点，则是一条简单曲线。因此，任何长度小于 <img class="inline-scan" src="../../scans/p0364/i004.png" alt="原书行内记号" width="51" height="63" style="width:0.618em;height:auto;vertical-align:-0.303em"> 的闭参数区间给出一个简单的 <img class="inline-scan" src="../../scans/p0364/i005.png" alt="原书行内记号" width="127" height="44" style="width:1.539em;height:auto;vertical-align:-0.024em">。由简单弧组成的闭曲线。点的序。我们将考虑的闭曲线均可分解为简单弧。如果整个闭曲线 <img class="inline-scan" src="../../scans/p0364/i006.png" alt="原书行内记号" width="56" height="61" style="width:0.679em;height:auto;vertical-align:-0.024em"> 是简单的，那么它可以是

[![原书图文，第 339 页](../../scans/p0364/b002.png)](../../scans/p0364/b002.png)

分解为两个简单弧 <img class="inline-scan" src="../notation/p0364/expr-d3d9ed4c9e9856.png" alt="原书行内公式" width="383" height="76" style="width:4.642em;height:auto;vertical-align:-0.175em"> 和 <img class="inline-scan" src="../notation/p0364/expr-93959d40f45f51.png" alt="原书行内公式" width="549" height="84" style="width:6.655em;height:auto;vertical-align:-0.272em">，它们仅以端点 <img class="inline-scan" src="../../scans/p0364/i007.png" alt="原书行内记号" width="219" height="75" style="width:2.655em;height:auto;vertical-align:-0.194em"> 为公共点。递增的涵义<img class="inline-scan" src="../notation/p0364/m001.png" alt="原书行内记号" width="26" height="53" style="width:0.315em;height:auto;vertical-align:-0.053em">确定一个正方向或定向于<img class="inline-scan" src="../../scans/p0364/i009.png" alt="原书行内记号" width="57" height="61" style="width:0.691em;height:auto;vertical-align:-0.024em">通过为每个简单曲线规定一个正方向，<img class="inline-scan" src="../notation/p0364/m002.png" alt="原书行内记号" width="109" height="46" style="width:1.321em;height:auto;vertical-align:-0.041em">为<img class="inline-scan" src="../notation/p0364/m003.png" alt="原书行内记号" width="74" height="62" style="width:0.897em;height:auto;vertical-align:-0.029em">任意两个不同的点<img class="inline-scan" src="../../scans/p0364/i011.png" alt="原书行内记号" width="104" height="75" style="width:1.261em;height:auto;vertical-align:-0.206em">在简单闭曲线<img class="inline-scan" src="../notation/p0364/m004.png" alt="原书行内记号" width="59" height="62" style="width:0.715em;height:auto;vertical-align:-0.029em">分割<img class="inline-scan" src="../notation/p0364/m005.png" alt="原书行内记号" width="59" height="62" style="width:0.715em;height:auto;vertical-align:-0.017em">分成两段简单弧。在增加 <img class="inline-scan" src="../../scans/p0364/i014.png" alt="原书行内记号" width="23" height="50" style="width:0.279em;height:auto;vertical-align:-0.024em"> 的意义下，两段弧中恰有一段以 <img class="inline-scan" src="../../scans/p0364/i015.png" alt="原书行内记号" width="81" height="75" style="width:0.982em;height:auto;vertical-align:-0.206em"> 为起点。

[![原书图文，第 339 页](../../scans/p0364/b003.png)](../../scans/p0364/b003.png)

点与 <img class="inline-scan" src="../notation/p0364/m006.png" alt="原书行内记号" width="81" height="75" style="width:0.982em;height:auto;vertical-align:-0.223em"> 为终点；我们将称其为 <img class="inline-scan" src="../notation/p0364/m007.png" alt="原书行内记号" width="190" height="77" style="width:2.303em;height:auto;vertical-align:-0.223em">；反之亦然。对于其他 <img class="inline-scan" src="../notation/p0364/m008.png" alt="原书行内记号" width="127" height="45" style="width:1.539em;height:auto;vertical-align:-0.041em">，方向与顺序。<img class="inline-scan" src="../../scans/p0364/i016.png" alt="原书行内记号" width="58" height="61" style="width:0.703em;height:auto;vertical-align:-0.036em"> 的正向也可由有序

[![原书图文，第 339 页](../../scans/p0364/b004.png)](../../scans/p0364/b004.png)

点 <img class="inline-scan" src="../notation/p0364/m009.png" alt="原书行内记号" width="241" height="79" style="width:2.921em;height:auto;vertical-align:-0.246em"> 的三重 <img class="inline-scan" src="../notation/p0364/m010.png" alt="原书行内记号" width="60" height="63" style="width:0.727em;height:auto;vertical-align:-0.052em">，若规定 <img class="inline-scan" src="../notation/p0364/m011.png" alt="原书行内记号" width="82" height="76" style="width:0.994em;height:auto;vertical-align:-0.198em"> 不在图 4.13 上。关于随 t 增加而定向的闭曲线的定向。

<a id="page-365"></a>

## 第 340 页

[原始扫描页](../../scans/p0365.png)

具有初始点 <img class="inline-scan" src="../../scans/p0365/i002.png" alt="原书行内记号" width="80" height="75" style="width:0.932em;height:auto;vertical-align:-0.186em"> 和终点 <img class="inline-scan" src="../../scans/p0365/i003.png" alt="原书行内记号" width="100" height="76" style="width:1.165em;height:auto;vertical-align:-0.221em"> 的简单有向 <img class="inline-scan" src="../../scans/p0365/i001.png" alt="原书行内记号" width="108" height="45" style="width:1.258em;height:auto;vertical-align:0.012em">。由 <img class="inline-scan" src="../../scans/p0365/i005.png" alt="原书行内记号" width="237" height="75" style="width:2.761em;height:auto;vertical-align:-0.233em"> 经循环置换所得的三元组 <img class="inline-scan" src="../notation/p0365/m001.png" alt="原书行内记号" width="240" height="79" style="width:2.796em;height:auto;vertical-align:-0.145em"> 和 <img class="inline-scan" src="../notation/p0365/m002.png" alt="原书行内记号" width="237" height="78" style="width:2.761em;height:auto;vertical-align:-0.168em">

[![原书图文，第 340 页](../../scans/p0365/b001.png)](../../scans/p0365/b001.png)

描述相同的定向（图。<img class="inline-scan" src="../notation/p0365/m003.png" alt="原书行内记号" width="237" height="80" style="width:2.761em;height:auto;vertical-align:-0.249em"><img class="inline-scan" src="../notation/p0365/expr-7a0e65f6f71365.png" alt="原书行内公式" width="37" height="40" style="width:0.431em;height:auto;vertical-align:0.345em">通常来说，任何<img class="inline-scan" src="../notation/p0365/expr-fbab418d50a2aa.png" alt="原书行内公式" width="41" height="43" style="width:0.478em;height:auto;vertical-align:-0.005em">定向闭简单曲线上的不同点<img class="inline-scan" src="../notation/p0365/m004.png" alt="原书行内记号" width="59" height="63" style="width:0.687em;height:auto;vertical-align:0.007em">始终按某种顺序依次跟随<img class="inline-scan" src="../notation/p0365/m005.png" alt="原书行内记号" width="404" height="81" style="width:4.707em;height:auto;vertical-align:-0.284em">由循环确定<img class="inline-scan" src="../notation/p0365/m006.png" alt="原书行内记号" width="491" height="87" style="width:5.720em;height:auto;vertical-align:-0.273em">，并除以<img class="inline-scan" src="../notation/p0365/m007.png" alt="原书行内记号" width="61" height="63" style="width:0.711em;height:auto;vertical-align:-0.063em">进入有向简单

[![原书图文，第 340 页](../../scans/p0365/b002.png)](../../scans/p0365/b002.png)

弧，<img class="inline-scan" src="../notation/p0365/m008.png" alt="原书行内记号" width="915" height="82" style="width:10.660em;height:auto;vertical-align:-0.203em">我们总可以选择参数值 <img class="inline-scan" src="../notation/p0365/m009.png" alt="原书行内记号" width="52" height="68" style="width:0.606em;height:auto;vertical-align:-0.145em">、<img class="inline-scan" src="../notation/p0365/m010.png" alt="原书行内记号" width="338" height="70" style="width:3.938em;height:auto;vertical-align:-0.179em">，使得点 <img class="inline-scan" src="../../scans/p0365/i013.png" alt="原书行内记号" width="519" height="78" style="width:6.047em;height:auto;vertical-align:-0.210em"> 对应的 <img class="inline-scan" src="../notation/p0365/m011.png" alt="原书行内记号" width="49" height="71" style="width:0.571em;height:auto;vertical-align:-0.284em"> 构成一个单调递增序列，且全部包含在长度为周期 <img class="inline-scan" src="../notation/p0365/m012.png" alt="原书行内记号" width="54" height="66" style="width:0.629em;height:auto;vertical-align:-0.318em"> 的同一个参数区间内（图 <img class="inline-scan" src="../notation/p0365/m013.png" alt="原书行内记号" width="235" height="81" style="width:2.738em;height:auto;vertical-align:-0.260em">）。曲线的定向与角度：正如第 <img class="inline-scan" src="../../scans/p0365/i016.png" alt="原书行内记号" width="23" height="60" style="width:0.268em;height:auto;vertical-align:-0.035em"> 章中所强调的，我们不得不利用

[![原书图文，第 340 页](../../scans/p0365/b003.png)](../../scans/p0365/b003.png)

用正号或负号来建立恰当的关系，联系着

图 4.14　方向 D 的倾角 t。

几何实体与由数字表达的解析概念。有向直线，如数轴，是最简单的实例。起初，规定直线上哪个方向为正方向是任意的。与增加相对应的正方向<img class="inline-scan" src="../../scans/p0365/i017.png" alt="原书行内记号" width="32" height="50" style="width:0.373em;height:auto;vertical-align:-0.012em">可以与之关联

[![原书图文，第 340 页](../../scans/p0365/b004.png)](../../scans/p0365/b004.png)

直线的任一特定参数表示 <img class="inline-scan" src="../notation/p0365/expr-aae06f4a2b76bb.png" alt="原书行内公式" width="851" height="80" style="width:9.915em;height:auto;vertical-align:-0.190em">。直线以此方式定向，即指向某一特定方向。两条平行的定向直线，其方向要么相同，要么相反。方向也可由从一点 <img class="inline-scan" src="../../scans/p0365/i019.png" alt="原书行内记号" width="104" height="76" style="width:1.212em;height:auto;vertical-align:-0.175em"> 发出的射线确定，即由一条半直线确定，该半直线包含直线上“跟随”给定一点 <img class="inline-scan" src="../../scans/p0365/i020.png" alt="原书行内记号" width="81" height="75" style="width:0.944em;height:auto;vertical-align:-0.210em"> 的点（按正向）。

<img class="inline-scan" src="../notation/p0365/m014.png" alt="原书行内记号" width="21" height="33" style="width:0.290em;height:auto;vertical-align:0.230em"> 即，<img class="inline-scan" src="../notation/p0365/m015.png" alt="原书行内记号" width="141" height="65" style="width:1.945em;height:auto;vertical-align:-0.239em"> … <img class="inline-scan" src="../notation/p0365/m016.png" alt="原书行内记号" width="323" height="62" style="width:4.455em;height:auto;vertical-align:-0.184em"> … <img class="inline-scan" src="../notation/p0365/m017.png" alt="原书行内记号" width="337" height="63" style="width:4.648em;height:auto;vertical-align:-0.184em">，<img class="inline-scan" src="../notation/p0365/m018.png" alt="原书行内记号" width="175" height="62" style="width:2.414em;height:auto;vertical-align:-0.170em"> … <img class="inline-scan" src="../notation/p0365/m019.png" alt="原书行内记号" width="133" height="61" style="width:1.834em;height:auto;vertical-align:-0.142em"> 给出相同的定向—

[![原书图文，第 340 页](../../scans/p0365/b005.png)](../../scans/p0365/b005.png)

<a id="page-366"></a>

## 第 341 页

[原始扫描页](../../scans/p0366.png)

[![原书图文，第 341 页](../../scans/p0366/b001.png)](../../scans/p0366/b001.png)

平面内的任一方向均可由从原点出发的射线表示，也可由该射线上半径为 <img class="inline-scan" src="../../scans/p0366/i002.png" alt="原书行内记号" width="23" height="60" style="width:0.268em;height:auto;vertical-align:0.012em"> 且关于原点的圆上的点 <img class="inline-scan" src="../../scans/p0366/i001.png" alt="原书行内记号" width="56" height="59" style="width:0.652em;height:auto;vertical-align:0.012em"> 表示。如果我们将这个单位圆参数化表示为 <img class="inline-scan" src="../../scans/p0366/i003.png" alt="原书行内记号" width="352" height="63" style="width:4.101em;height:auto;vertical-align:-0.163em"> <img class="inline-scan" src="../../scans/p0366/i004.png" alt="原书行内记号" width="336" height="77" style="width:3.915em;height:auto;vertical-align:-0.186em">，那么与每一个方向相关联的某些值 <img class="inline-scan" src="../../scans/p0366/i005.png" alt="原书行内记号" width="46" height="63" style="width:0.536em;height:auto;vertical-align:-0.175em"> 彼此相差 <img class="inline-scan" src="../../scans/p0366/i006.png" alt="原书行内记号" width="109" height="61" style="width:1.270em;height:auto;vertical-align:-0.012em"> 的倍数。我们称它们为方向（或方向与正 <i>x</i> 轴）的倾斜角。对于每一个 <img class="inline-scan" src="../notation/p0366/m002.png" alt="原书行内记号" width="25" height="52" style="width:0.291em;height:auto;vertical-align:-0.027em">，始终恰好存在一个倾斜角。

[![原书图文，第 341 页](../../scans/p0366/b002.png)](../../scans/p0366/b002.png)

其中 0 ≤ t < 2π（图 4.14）。两个方向所成的角，就是它们的倾角之差。更确切地说，因为取这两个方向的先后次序

[![原书图文，第 341 页](../../scans/p0366/b003.png)](../../scans/p0366/b003.png)

两个方向的先后次序很重要。我们说，倾角为 <img class="inline-scan" src="../notation/p0366/m004.png" alt="原书行内记号" width="53" height="69" style="width:0.617em;height:auto;vertical-align:-0.050em"> 的方向与倾角为 t″ 的方向所成的角为 <img class="inline-scan" src="../notation/p0366/m007.png" alt="原书行内记号" width="405" height="69" style="width:5.063em;height:auto;vertical-align:-0.054em">（图 4.15）。

图 4.15　方向 D′ 与方向 D″ 所成的角 α。

由于 <img class="inline-scan" src="../notation/p0366/m009.png" alt="原书行内记号" width="27" height="52" style="width:0.315em;height:auto;vertical-align:-0.016em"> 与 <img class="inline-scan" src="../notation/p0366/m010.png" alt="原书行内记号" width="48" height="68" style="width:0.559em;height:auto;vertical-align:-0.028em"> 可改变为 <img class="inline-scan" src="../../scans/p0366/i010.png" alt="原书行内记号" width="109" height="73" style="width:1.270em;height:auto;vertical-align:-0.151em"> 的整数倍，因此一个方向与另一个方向所成角度的改变量亦可作同样的改变。

旋转方向 我们也说，倾角为 <img class="inline-scan" src="../../scans/p0366/i011.png" alt="原书行内记号" width="54" height="64" style="width:0.629em;height:auto;vertical-align:0.000em"> 的方向通过 <img class="inline-scan" src="../../scans/p0366/i013.png" alt="原书行内记号" width="59" height="40" style="width:0.687em;height:auto;vertical-align:-0.035em"> 的旋转变为方向为 <img class="inline-scan" src="../../scans/p0366/i012.png" alt="原书行内记号" width="46" height="65" style="width:0.536em;height:auto;vertical-align:-0.023em"> 的方向。此处旋转的直观概念是连续运动，在此运动中，方向与倾斜<img class="inline-scan" src="../../scans/p0366/i014.png" alt="原书行内记号" width="55" height="66" style="width:0.641em;height:auto;vertical-align:-0.012em">带着兴趣进入其中<img class="inline-scan" src="../../scans/p0366/i015.png" alt="原书行内记号" width="45" height="66" style="width:0.524em;height:auto;vertical-align:-0.012em">通过所有可能倾斜度的方向<img class="inline-scan" src="../../scans/p0366/i016.png" alt="原书行内记号" width="24" height="50" style="width:0.280em;height:auto;vertical-align:0.000em">介于……之间

[![原书图文，第 341 页](../../scans/p0366/b004.png)](../../scans/p0366/b004.png)

<a class="formula-context" data-focus="0.00761,0.00000,0.02899,0.50562" href="../../scans/p0366/b004.png" aria-label="在原书图中定位此式">见原式</a>且<img class="inline-scan" src="../notation/p0366/expr-a0bb89e645e120.png" alt="原书行内公式" width="68" height="69" style="width:0.792em;height:auto;vertical-align:-0.028em">我们称旋转为正旋转或逆时针旋转，如果<a class="formula-context" data-focus="0.92766,0.00000,0.97430,0.50562" href="../../scans/p0366/b004.png" aria-label="在原书图中定位此式">见原式</a><img class="inline-scan" src="../notation/p0366/m013.png" alt="原书行内记号" width="233" height="68" style="width:2.913em;height:auto;vertical-align:-0.005em">若为正，则在相反情况下为负或顺时针；当然，除非……，否则存在许多不同的顺时针和逆时针旋转，它们能将给定方向变为另一个给定方向。

[![原书图文，第 341 页](../../scans/p0366/b005.png)](../../scans/p0366/b005.png)

我们规定旋转角 α 满足 −π < α ≤ π。

<a id="page-367"></a>

## 第 342 页

[原始扫描页](../../scans/p0367.png)

因此，旋转的正方向与所选定的圆的参数表示 <img class="inline-scan" src="../../scans/p0367/i001.png" alt="原书行内记号" width="726" height="76" style="width:8.626em;height:auto;vertical-align:-0.190em"> 相关联。如果通常地，<i>x</i> 轴指向右方，<i>y</i> 轴指向上方，那么旋转的正 <img class="inline-scan" src="../../scans/p0367/i004.png" alt="原书行内记号" width="178" height="70" style="width:2.115em;height:auto;vertical-align:-0.345em"> 与钟表指针的常规方向相反。

[![原书图文，第 342 页](../../scans/p0367/b001.png)](../../scans/p0367/b001.png)

<img class="inline-scan" src="../../scans/p0367/i005.png" alt="原书行内记号" width="271" height="60" style="width:3.353em;height:auto;vertical-align:-0.012em"> 与 <img class="inline-scan" src="../notation/p0367/m001.png" alt="原书行内记号" width="41" height="43" style="width:0.507em;height:auto;vertical-align:-0.005em"> 的负侧。曲线：曲线将平面中靠近其某一点 <img class="inline-scan" src="../../scans/p0367/i007.png" alt="原书行内记号" width="58" height="58" style="width:0.689em;height:auto;vertical-align:0.000em"> 的点的区域分为两部分。

[![原书图文，第 342 页](../../scans/p0367/b002.png)](../../scans/p0367/b002.png)

分为两类。至少在局部，我们可以区分曲线的两个“侧面”。曲线 <img class="inline-scan" src="../notation/p0367/m002.png" alt="原书行内记号" width="59" height="63" style="width:0.701em;height:auto;vertical-align:-0.051em"> 一经定向，就可以如下定义正侧（“左侧”）和负侧（“右侧”）²。考虑从 P 出发的一条射线。若曲线上有任意接近 <img class="inline-scan" src="../notation/p0367/m006.png" alt="原书行内记号" width="58" height="60" style="width:0.689em;height:auto;vertical-align:-0.005em"> 的点 <img class="inline-scan" src="../notation/p0367/m005.png" alt="原书行内记号" width="59" height="78" style="width:0.701em;height:auto;vertical-align:-0.231em">，它们沿曲线的指定方向位于 <img class="inline-scan" src="../notation/p0367/m007.png" alt="原书行内记号" width="57" height="60" style="width:0.677em;height:auto;vertical-align:-0.017em"> 之后，且把从 <img class="inline-scan" src="../notation/p0367/m008.png" alt="原书行内记号" width="58" height="60" style="width:0.689em;height:auto;vertical-align:-0.041em"> 指向 <img class="inline-scan" src="../notation/p0367/m009.png" alt="原书行内记号" width="58" height="77" style="width:0.689em;height:auto;vertical-align:-0.231em"> 的直线逆时针转到给定射线所经过的角在 0 与 π 之间（图 4.16），则称该射线指向曲线的正侧。射线上邻近 <img class="inline-scan" src="../notation/p0367/m010.png" alt="原书行内记号" width="57" height="61" style="width:0.677em;height:auto;vertical-align:-0.052em"> 的点就称为位于曲线的正侧。反之，射线指向 C 的负侧，射线上的这些点便位于曲线的负侧。

图 4.16　有向弧的正侧与负侧。

若曲线 C 是一条简单闭曲线，它把平面上的点分成位于 <img class="inline-scan" src="../notation/p0367/m013.png" alt="原书行内记号" width="58" height="62" style="width:0.689em;height:auto;vertical-align:-0.041em"> 内部和位于 C 外部的两类。³ 当 <img class="inline-scan" src="../../scans/p0367/i010.png" alt="原书行内记号" width="57" height="61" style="width:0.677em;height:auto;vertical-align:-0.024em"> 的内部位于曲线的正侧（即左侧）时，我们称它取逆时针方向

[![原书图文，第 342 页](../../scans/p0367/b003.png)](../../scans/p0367/b003.png)

然而，若闭曲线 <img class="inline-scan" src="../../scans/p0367/i011.png" alt="原书行内记号" width="73" height="72" style="width:0.867em;height:auto;vertical-align:-0.166em"> 由若干环组成，则未必总能描述 <img class="inline-scan" src="../../scans/p0367/i012.png" alt="原书行内记号" width="56" height="61" style="width:0.665em;height:auto;vertical-align:-0.036em">，使得所有被围区域均位于 <img class="inline-scan" src="../../scans/p0367/i013.png" alt="原书行内记号" width="56" height="60" style="width:0.665em;height:auto;vertical-align:0.000em"> 的正侧（见图 <img class="inline-scan" src="../../scans/p0367/i014.png" alt="原书行内记号" width="188" height="78" style="width:2.234em;height:auto;vertical-align:-0.178em">）。

[![原书图文，第 342 页](../../scans/p0367/b004.png)](../../scans/p0367/b004.png)

<img class="inline-scan" src="../../scans/p0367/i015.png" alt="原书行内记号" width="20" height="30" style="width:0.273em;height:auto;vertical-align:0.245em"> 这种理解反过来又由北半球日晷上影子的运动所提示。<img class="inline-scan" src="../../scans/p0367/i016.png" alt="原书行内记号" width="22" height="29" style="width:0.300em;height:auto;vertical-align:0.286em"> “左”和“右”两侧对应于河流按流向定向时，对“左岸”和“右岸”一词的通常用法。

这些概念以及简单闭连续曲线对平面的分割，在拓扑学中得到了精确的分析，因此此处必须基于直观加以接受。<img class="inline-scan" src="../../scans/p0367/i017.png" alt="原书行内记号" width="21" height="30" style="width:0.286em;height:auto;vertical-align:0.245em">

<a id="page-368"></a>

## 第 343 页

[原始扫描页](../../scans/p0368.png)

[![原书图文，第 343 页](../../scans/p0368/b001.png)](../../scans/p0368/b001.png)

图 4.17　取逆时针方向的简单闭曲线。

图 4.18。

<img class="inline-scan" src="../../scans/p0368/i001.png" alt="原书行内记号" width="57" height="42" style="width:0.720em;height:auto;vertical-align:0.013em"> 导数、切线与法线、参数表示中的方向与速度 对于由参数方程给出的 <img class="inline-scan" src="../notation/p0368/m001.png" alt="原书行内记号" width="59" height="62" style="width:0.687em;height:auto;vertical-align:-0.027em"> 曲线，时间

[![原书图文，第 343 页](../../scans/p0368/b002.png)](../../scans/p0368/b002.png)

我们采用牛顿的记法，将导数记为 <img class="inline-scan" src="../notation/p0368/m002.png" alt="原书行内记号" width="155" height="86" style="width:1.806em;height:auto;vertical-align:-0.296em"> 点：

导数 <img class="inline-scan" src="../../scans/p0368/i003.png" alt="原书行内记号" width="61" height="72" style="width:0.711em;height:auto;vertical-align:-0.175em"> y 常方便地可视化为点 <img class="inline-scan" src="../notation/p0368/m003.png" alt="原书行内记号" width="58" height="61" style="width:0.676em;height:auto;vertical-align:-0.027em"> 运动的坐标的“速度分量”或“速率”。

[![原书图文，第 343 页](../../scans/p0368/b003.png)](../../scans/p0368/b003.png)

每当<img class="inline-scan" src="../notation/p0368/expr-f94d813d0649a5.png" alt="原书行内公式" width="228" height="75" style="width:2.656em;height:auto;vertical-align:-0.191em">可以表示相应的部分<img class="inline-scan" src="../notation/p0368/m004.png" alt="原书行内记号" width="60" height="62" style="width:0.699em;height:auto;vertical-align:-0.040em">由一个方程<img class="inline-scan" src="../../scans/p0368/i006.png" alt="原书行内记号" width="301" height="85" style="width:3.507em;height:auto;vertical-align:-0.268em">先计算<img class="inline-scan" src="../../scans/p0368/i007.png" alt="原书行内记号" width="24" height="50" style="width:0.280em;height:auto;vertical-align:-0.012em">作为……的函数<img class="inline-scan" src="../../scans/p0368/i008.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:0.035em">由第一个方程，然后将所得表达式代入<img class="inline-scan" src="../notation/p0368/m005.png" alt="原书行内记号" width="26" height="51" style="width:0.303em;height:auto;vertical-align:-0.016em">代入第二个方程。由微分链式法则及反函数导数法则（参见 [第 207 页](chapter-03.md#page-232)），我们进而求得曲线切线的斜率

[![原书图文，第 343 页](../../scans/p0368/b004.png)](../../scans/p0368/b004.png)

等价公式 <img class="inline-scan" src="../notation/p0368/m007.png" alt="原书行内记号" width="432" height="86" style="width:5.033em;height:auto;vertical-align:-0.202em"> 在 <img class="inline-scan" src="../notation/p0368/m008.png" alt="原书行内记号" width="229" height="79" style="width:2.668em;height:auto;vertical-align:-0.179em"> 成立时成立。

<a id="page-369"></a>

## 第 344 页

[原始扫描页](../../scans/p0369.png)

除非另有说明，我们总是假设 <img class="inline-scan" src="../notation/p0369/m001.png" alt="原书行内记号" width="45" height="58" style="width:0.524em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0369/m002.png" alt="原书行内记号" width="44" height="75" style="width:0.513em;height:auto;vertical-align:-0.226em"> 不同时为零；或者简言之，我们假设

[![原书图文，第 344 页](../../scans/p0369/b001.png)](../../scans/p0369/b001.png)

因此，切线总是 <img class="inline-scan" src="../../scans/p0369/i002.png" alt="原书行内记号" width="246" height="76" style="width:2.866em;height:auto;vertical-align:-0.140em"> 存在；若 <img class="inline-scan" src="../../scans/p0369/i003.png" alt="原书行内记号" width="207" height="76" style="width:2.412em;height:auto;vertical-align:-0.210em">，则为水平，否则为垂直。

[![原书图文，第 344 页](../../scans/p0369/b002.png)](../../scans/p0369/b002.png)

如果 <img class="inline-scan" src="../notation/p0369/expr-ccc9267bfda8d3.png" alt="原书行内公式" width="227" height="63" style="width:2.627em;height:auto;vertical-align:-0.015em"> 那么，例如对于摆线，<img class="inline-scan" src="../../scans/p0369/i004.png" alt="原书行内记号" width="694" height="86" style="width:8.085em;height:auto;vertical-align:-0.268em"> 我们有

[![原书图文，第 344 页](../../scans/p0369/b003.png)](../../scans/p0369/b003.png)

这些公式表明，<img class="inline-scan" src="../../scans/p0369/i005.png" alt="原书行内记号" width="427" height="78" style="width:4.975em;height:auto;vertical-align:-0.198em"> 除了 <img class="inline-scan" src="../../scans/p0369/i006.png" alt="原书行内记号" width="468" height="74" style="width:5.452em;height:auto;vertical-align:-0.163em"> <img class="inline-scan" src="../notation/p0369/m003.png" alt="原书行内记号" width="184" height="75" style="width:2.144em;height:auto;vertical-align:-0.190em"> 之外……此外，摆线具有尖点（即方向发生反转的点），在这些特殊点处，曲线与……相切，且该切线为垂直的。<i>x</i>负轴，即当<img class="inline-scan" src="../../scans/p0369/i009.png" alt="原书行内记号" width="237" height="75" style="width:2.761em;height:auto;vertical-align:-0.175em">在趋近这些点时，导数<img class="inline-scan" src="../../scans/p0369/i010.png" alt="原书行内记号" width="705" height="83" style="width:8.214em;height:auto;vertical-align:-0.210em">变为无穷大。

切线、法线与方向余弦 曲线在点 <img class="inline-scan" src="../notation/p0369/m004.png" alt="原书行内记号" width="129" height="58" style="width:1.503em;height:auto;vertical-align:-0.191em"> 处的切线方程为

[![原书图文，第 344 页](../../scans/p0369/b004.png)](../../scans/p0369/b004.png)

其中 <img class="inline-scan" src="../notation/p0369/m005.png" alt="原书行内记号" width="38" height="73" style="width:0.443em;height:auto;vertical-align:-0.132em"> 和 <img class="inline-scan" src="../notation/p0369/m006.png" alt="原书行内记号" width="44" height="60" style="width:0.513em;height:auto;vertical-align:-0.248em"> 是与切线上任意点对应的“变动”坐标，而 <img class="inline-scan" src="../notation/p0369/m007.png" alt="原书行内记号" width="156" height="58" style="width:1.817em;height:auto;vertical-align:-0.203em"> 和 <img class="inline-scan" src="../notation/p0369/m008.png" alt="原书行内记号" width="192" height="86" style="width:2.237em;height:auto;vertical-align:-0.238em"> 则取与接触点相应的固定值。将 <img class="inline-scan" src="../notation/p0369/m009.png" alt="原书行内记号" width="116" height="85" style="width:1.351em;height:auto;vertical-align:-0.226em"> 代入 <img class="inline-scan" src="../notation/p0369/m010.png" alt="原书行内记号" width="193" height="85" style="width:2.249em;height:auto;vertical-align:-0.214em">，我们可以将切线方程写成如下形式

[![原书图文，第 344 页](../../scans/p0369/b005.png)](../../scans/p0369/b005.png)

在假设 <img class="inline-scan" src="../../scans/p0369/i015.png" alt="原书行内记号" width="239" height="77" style="width:2.784em;height:auto;vertical-align:-0.186em"> 下，得到完全相同的方程，我们只需将 <img class="inline-scan" src="../../scans/p0369/i016.png" alt="原书行内记号" width="41" height="38" style="width:0.478em;height:auto;vertical-align:0.012em"> 表示为 <img class="inline-scan" src="../../scans/p0369/i017.png" alt="原书行内记号" width="60" height="57" style="width:0.699em;height:auto;vertical-align:-0.175em"> 的函数。在那些使得 <img class="inline-scan" src="../notation/p0369/m011.png" alt="原书行内记号" width="43" height="57" style="width:0.501em;height:auto;vertical-align:0.008em"> 与 <img class="inline-scan" src="../notation/p0369/m012.png" alt="原书行内记号" width="43" height="75" style="width:0.501em;height:auto;vertical-align:-0.202em"> 同时为零的 <img class="inline-scan" src="../notation/p0369/m013.png" alt="原书行内记号" width="25" height="52" style="width:0.291em;height:auto;vertical-align:-0.004em"> 的例外点处，该方程变得无意义，因为它对所有 <img class="inline-scan" src="../../scans/p0369/i021.png" alt="原书行内记号" width="150" height="81" style="width:1.748em;height:auto;vertical-align:-0.210em"> 均成立。

[![原书图文，第 344 页](../../scans/p0369/b006.png)](../../scans/p0369/b006.png)

我们观察到，条件 <img class="inline-scan" src="../notation/p0369/expr-1eefc044f6c05d.png" alt="原书行内公式" width="383" height="64" style="width:5.283em;height:auto;vertical-align:-0.184em"> 虽然足以保证非参数表示，但并非必要条件。因此，我们可以定义曲线 <img class="inline-scan" src="../notation/p0369/m014.png" alt="原书行内记号" width="203" height="64" style="width:2.800em;height:auto;vertical-align:-0.129em">。

[![原书图文，第 344 页](../../scans/p0369/b007.png)](../../scans/p0369/b007.png)

通过参数方程 <img class="inline-scan" src="../notation/p0369/expr-ee12fb01f6aa06.png" alt="原书行内公式" width="192" height="53" style="width:2.648em;height:auto;vertical-align:-0.018em">、<img class="inline-scan" src="../notation/p0369/expr-cb6dbc3895e0e3.png" alt="原书行内公式" width="208" height="64" style="width:2.869em;height:auto;vertical-align:-0.156em">，在 <img class="inline-scan" src="../notation/p0369/expr-baefb43cfab4d2.png" alt="原书行内公式" width="178" height="64" style="width:2.455em;height:auto;vertical-align:-0.115em"> 的原点处，<img class="inline-scan" src="../notation/p0369/expr-d38c187e344fd6.png" alt="原书行内公式" width="225" height="69" style="width:3.103em;height:auto;vertical-align:-0.211em"> 的正性条件失效，但曲线仍具有确定且明确的非参数表示。

<a id="page-370"></a>

## 第 345 页

[原始扫描页](../../scans/p0370.png)

曲线的法线，即过曲线上某点且垂直于该点切线的直线，其斜率为 <img class="inline-scan" src="../../scans/p0370/i001.png" alt="原书行内记号" width="281" height="82" style="width:3.476em;height:auto;vertical-align:-0.260em">。由此得到方程

[![原书图文，第 345 页](../../scans/p0370/b001.png)](../../scans/p0370/b001.png)

对于正规情况。

如果点 <img class="inline-scan" src="../../scans/p0370/i002.png" alt="原书行内记号" width="56" height="61" style="width:0.693em;height:auto;vertical-align:-0.037em"> 对应多个 <img class="inline-scan" src="../../scans/p0370/i003.png" alt="原书行内记号" width="43" height="62" style="width:0.532em;height:auto;vertical-align:-0.161em"> 的值，那么一般地，对于通过该点的曲线分支中的每一个，或者对于每一个 <img class="inline-scan" src="../notation/p0370/m001.png" alt="原书行内记号" width="44" height="52" style="width:0.544em;height:auto;vertical-align:-0.042em"> 的值，都存在一个不同的切线。例如，曲线 <img class="inline-scan" src="../notation/p0370/m002.png" alt="原书行内记号" width="818" height="82" style="width:10.120em;height:auto;vertical-align:-0.228em">（图 <img class="inline-scan" src="../notation/p0370/m003.png" alt="原书行内记号" width="393" height="84" style="width:4.862em;height:auto;vertical-align:-0.290em">）在 <img class="inline-scan" src="../notation/p0370/expr-bfe3ec18e53252.png" alt="原书行内公式" width="265" height="61" style="width:3.278em;height:auto;vertical-align:-0.042em"> 和 <img class="inline-scan" src="../notation/p0370/expr-e5f3c841e36add.png" alt="原书行内公式" width="291" height="69" style="width:3.600em;height:auto;vertical-align:-0.129em"> 时通过原点。对于 <img class="inline-scan" src="../notation/p0370/expr-420debb3ab88b9.png" alt="原书行内公式" width="265" height="62" style="width:3.278em;height:auto;vertical-align:-0.017em">，我们求得切线方程为 <a class="formula-context" data-focus="0.13588,0.60097,0.28951,0.79536" href="../../scans/p0370/b002.png" aria-label="在原书图中定位此式">见原式</a>，而 <img class="inline-scan" src="../notation/p0370/expr-defee7a32990d8.png" alt="原书行内公式" width="266" height="70" style="width:3.291em;height:auto;vertical-align:-0.116em"> 的切线由下式给出：

[![原书图文，第 345 页](../../scans/p0370/b002.png)](../../scans/p0370/b002.png)

由导数的定义，我们有

[![原书图文，第 345 页](../../scans/p0370/b003.png)](../../scans/p0370/b003.png)

其中 <img class="inline-scan" src="../notation/p0370/m004.png" alt="原书行内记号" width="42" height="40" style="width:0.520em;height:auto;vertical-align:-0.055em"> 是切线与 <i>x</i> 轴所成的角。这意味着将 <i>x</i> 轴旋转 <img class="inline-scan" src="../../scans/p0370/i006.png" alt="原书行内记号" width="40" height="38" style="width:0.495em;height:auto;vertical-align:-0.012em"> 角（若为逆时针方向，则...）

[![原书图文，第 345 页](../../scans/p0370/b004.png)](../../scans/p0370/b004.png)

<img class="inline-scan" src="../notation/p0370/expr-7c756ba413bd99.png" alt="原书行内公式" width="230" height="74" style="width:2.845em;height:auto;vertical-align:-0.203em"> 顺时针旋转时，若 <img class="inline-scan" src="../notation/p0370/expr-12e5d56ad5e6df.png" alt="原书行内公式" width="235" height="79" style="width:2.907em;height:auto;vertical-align:-0.215em">，则它将平行于切线。

关于角度 <img class="inline-scan" src="../notation/p0370/m005.png" alt="原书行内记号" width="558" height="75" style="width:6.903em;height:auto;vertical-align:-0.190em"> ... 的旋转，随后也将使 <i>x</i> 轴平行于切线。因此，角 <img class="inline-scan" src="../../scans/p0370/i010.png" alt="原书行内记号" width="40" height="38" style="width:0.495em;height:auto;vertical-align:0.012em"> 仅能确定到 <img class="inline-scan" src="../notation/p0370/m006.png" alt="原书行内记号" width="70" height="51" style="width:0.866em;height:auto;vertical-align:-0.203em"> 的整数倍范围内，而 <img class="inline-scan" src="../notation/p0370/m007.png" alt="原书行内记号" width="193" height="55" style="width:2.388em;height:auto;vertical-align:-0.055em"> 则被唯一确定。从

[![原书图文，第 345 页](../../scans/p0370/b005.png)](../../scans/p0370/b005.png)

关系式 <img class="inline-scan" src="../notation/p0370/expr-e043d3da733295.png" alt="原书行内公式" width="721" height="85" style="width:8.920em;height:auto;vertical-align:-0.251em"> 与 <a class="formula-context" data-focus="0.65651,0.00244,0.73592,0.24739" href="../../scans/p0370/b005.png" aria-label="在原书图中定位此式">见原式</a> 及 <img class="inline-scan" src="../notation/p0370/expr-8655897d803d21.png" alt="原书行内公式" width="136" height="71" style="width:1.682em;height:auto;vertical-align:-0.103em"> 中，若取相同的符号，则可得：我们称 <img class="inline-scan" src="../../scans/p0370/i012.png" alt="原书行内记号" width="180" height="42" style="width:2.227em;height:auto;vertical-align:0.012em"> 和 <img class="inline-scan" src="../notation/p0370/m008.png" alt="原书行内记号" width="168" height="65" style="width:2.078em;height:auto;vertical-align:-0.066em"> 为切线的方向余弦。<img class="inline-scan" src="../../scans/p0370/i014.png" alt="原书行内记号" width="22" height="35" style="width:0.272em;height:auto;vertical-align:0.346em"> 给切线与法线分配方向：方向余弦的两种可能选择对应于我们可以沿切线穿行的两个方向：相应的角 <img class="inline-scan" src="../notation/p0370/m009.png" alt="原书行内记号" width="44" height="40" style="width:0.544em;height:auto;vertical-align:-0.055em"> 相差 <img class="inline-scan" src="../../scans/p0370/i016.png" alt="原书行内记号" width="67" height="36" style="width:0.829em;height:auto;vertical-align:-0.012em"> 的奇数倍。切线上两个方向中的一个对应于 <img class="inline-scan" src="../../scans/p0370/i017.png" alt="原书行内记号" width="42" height="61" style="width:0.520em;height:auto;vertical-align:-0.148em"> 增加，另一个对应于 <img class="inline-scan" src="../../scans/p0370/i018.png" alt="原书行内记号" width="42" height="49" style="width:0.520em;height:auto;vertical-align:0.037em"> 减少。假设曲线 <img class="inline-scan" src="../../scans/p0370/i019.png" alt="原书行内记号" width="51" height="61" style="width:0.631em;height:auto;vertical-align:-0.025em"> 的方向为 <img class="inline-scan" src="../../scans/p0370/i020.png" alt="原书行内记号" width="49" height="50" style="width:0.606em;height:auto;vertical-align:0.000em"> 增加的方向。因此，按定义，切线上的正方向，即对应于 <img class="inline-scan" src="../../scans/p0370/i021.png" alt="原书行内记号" width="41" height="60" style="width:0.507em;height:auto;vertical-align:-0.161em"> 值增加的方向，是与正方向形成……的方向。

[![原书图文，第 345 页](../../scans/p0370/b006.png)](../../scans/p0370/b006.png)

此处人们将 <img class="inline-scan" src="../notation/p0370/m010.png" alt="原书行内记号" width="143" height="55" style="width:2.067em;height:auto;vertical-align:-0.048em"> 视为 <img class="inline-scan" src="../notation/p0370/m011.png" alt="原书行内记号" width="171" height="69" style="width:2.472em;height:auto;vertical-align:-0.222em">，其中 <img class="inline-scan" src="../notation/p0370/m012.png" alt="原书行内记号" width="387" height="70" style="width:5.595em;height:auto;vertical-align:-0.222em"> 是 <i>y</i> 轴与切线所成的角。

<a id="page-371"></a>

## 第 346 页

[原始扫描页](../../scans/p0371.png)

<i>x</i> 轴的一个角 <img class="inline-scan" src="../../scans/p0371/i002.png" alt="原书行内记号" width="41" height="40" style="width:0.492em;height:auto;vertical-align:-0.012em">，使得 <img class="inline-scan" src="../../scans/p0371/i003.png" alt="原书行内记号" width="187" height="45" style="width:2.244em;height:auto;vertical-align:-0.024em"> 与 <img class="inline-scan" src="../notation/p0371/m001.png" alt="原书行内记号" width="44" height="56" style="width:0.528em;height:auto;vertical-align:-0.028em"> 同号，且 <img class="inline-scan" src="../notation/p0371/m002.png" alt="原书行内记号" width="173" height="65" style="width:2.076em;height:auto;vertical-align:-0.052em"> 与 <img class="inline-scan" src="../../scans/p0371/i005.png" alt="原书行内记号" width="61" height="74" style="width:0.732em;height:auto;vertical-align:-0.216em"> 同号。该方向在切线上的方向余弦随之确定，且无歧义地

[![原书图文，第 346 页](../../scans/p0371/b001.png)](../../scans/p0371/b001.png)

如果，例如，<a class="formula-context" data-focus="0.11226,0.12741,0.32044,0.16751" href="../../scans/p0371/b001.png" aria-label="在原书图中定位此式">见原式</a> 成立，那么沿切线方向增加 <a class="formula-context" data-focus="0.76862,0.12741,0.77778,0.16751" href="../../scans/p0371/b001.png" aria-label="在原书图中定位此式">见原式</a> 的方向即为增加 <img class="inline-scan" src="../notation/p0371/m003.png" alt="原书行内记号" width="72" height="58" style="width:0.864em;height:auto;vertical-align:-0.149em"> 的方向，该方向与正方向（图 4.19）所成的角为……

<i>x</i> 轴随后具有正的余弦。同样地，由旋转正切方向所得的法方向

[![原书图文，第 346 页](../../scans/p0371/b002.png)](../../scans/p0371/b002.png)

使 <img class="inline-scan" src="../notation/p0371/expr-1267bff3a1bee6.png" alt="原书行内公式" width="25" height="51" style="width:0.300em;height:auto;vertical-align:-0.017em"> 沿正（逆时针）方向增加 <img class="inline-scan" src="../notation/p0371/expr-998ba6d8d0b1c5.png" alt="原书行内公式" width="117" height="83" style="width:1.404em;height:auto;vertical-align:-0.209em"> 具有明确的余弦方向量

[![原书图文，第 346 页](../../scans/p0371/b003.png)](../../scans/p0371/b003.png)

它被称为正法向方向，指向“正”

[![原书图文，第 346 页](../../scans/p0371/b004.png)](../../scans/p0371/b004.png)

曲线的“侧”（图 <img class="inline-scan" src="../../scans/p0371/i007.png" alt="原书行内记号" width="195" height="79" style="width:2.340em;height:auto;vertical-align:-0.204em">）。如果我们在曲线上引入新参数 <img class="inline-scan" src="../../scans/p0371/i008.png" alt="原书行内记号" width="289" height="82" style="width:3.468em;height:auto;vertical-align:-0.240em">，那么

[![原书图文，第 346 页](../../scans/p0371/b005.png)](../../scans/p0371/b005.png)

<img class="inline-scan" src="../notation/p0371/expr-c428ce3f112ee6.png" alt="原书行内公式" width="183" height="46" style="width:2.196em;height:auto;vertical-align:-0.040em"> 与 <img class="inline-scan" src="../notation/p0371/expr-b97bb1d4e366be.png" alt="原书行内公式" width="168" height="65" style="width:2.016em;height:auto;vertical-align:-0.040em"> 的值在 <img class="inline-scan" src="../notation/p0371/expr-2fb7973f7abdf7.png" alt="原书行内公式" width="344" height="83" style="width:4.128em;height:auto;vertical-align:-0.220em"> 时保持不变，而在 <img class="inline-scan" src="../notation/p0371/expr-17bd150dc4bbec.png" alt="原书行内公式" width="375" height="85" style="width:4.500em;height:auto;vertical-align:-0.232em"> 时改变符号；也就是说，若改变曲线的方向，则切线与法线的正向也随之改变。

<a id="page-372"></a>

## 第 347 页

[原始扫描页](../../scans/p0372.png)

[![原书图文，第 347 页](../../scans/p0372/b001.png)](../../scans/p0372/b001.png)

若 <img class="inline-scan" src="../notation/p0372/m001.png" alt="原书行内记号" width="43" height="58" style="width:0.501em;height:auto;vertical-align:-0.016em"> 与 y 连续，且 <img class="inline-scan" src="../notation/p0372/m002.png" alt="原书行内记号" width="452" height="79" style="width:5.266em;height:auto;vertical-align:-0.214em"> 成立，则确定切线方向的量 <img class="inline-scan" src="../notation/p0372/m003.png" alt="原书行内记号" width="186" height="45" style="width:2.167em;height:auto;vertical-align:-0.040em"> 与 <img class="inline-scan" src="../../scans/p0372/i004.png" alt="原书行内记号" width="161" height="62" style="width:1.876em;height:auto;vertical-align:-0.035em"> 随 <img class="inline-scan" src="../notation/p0372/m004.png" alt="原书行内记号" width="44" height="52" style="width:0.513em;height:auto;vertical-align:-0.040em"> 连续变化。切线，其方程为

[![原书图文，第 347 页](../../scans/p0372/b002.png)](../../scans/p0372/b002.png)

因此，该量沿曲线连续变化，法向量亦如此。

若两者<img class="inline-scan" src="../notation/p0372/m005.png" alt="原书行内记号" width="43" height="57" style="width:0.501em;height:auto;vertical-align:-0.005em">并且，如果对于某个值，[  ] 变为零，<img class="inline-scan" src="../notation/p0372/m007.png" alt="原书行内记号" width="45" height="64" style="width:0.524em;height:auto;vertical-align:-0.168em">切向量的方向余弦不由我们的公式给出；切线可能根本不存在，也可能不唯一确定。这样的点称为“临界”点或“驻”点。我们通过例子说明在临界点出现的各种可能性。

一个例子由曲线 <img class="inline-scan" src="../notation/p0372/m008.png" alt="原书行内记号" width="249" height="79" style="width:2.901em;height:auto;vertical-align:-0.203em"> 及其参数给出

[![原书图文，第 347 页](../../scans/p0372/b003.png)](../../scans/p0372/b003.png)

表示 <img class="inline-scan" src="../notation/p0372/expr-36b7435da95bd1.png" alt="原书行内公式" width="563" height="80" style="width:6.559em;height:auto;vertical-align:-0.179em">；该曲线在 <img class="inline-scan" src="../notation/p0372/expr-b750813e31ced9.png" alt="原书行内公式" width="194" height="64" style="width:2.260em;height:auto;vertical-align:-0.015em"> 处有一个角，尽管 <img class="inline-scan" src="../notation/p0372/m009.png" alt="原书行内记号" width="44" height="58" style="width:0.513em;height:auto;vertical-align:0.007em"> 和 if 均保持连续。在摆线例子中，

[![原书图文，第 347 页](../../scans/p0372/b004.png)](../../scans/p0372/b004.png)

在第 344 页讨论的摆线例子中，满足 ẋ = ẏ = 0 的“驻点”对应于尖点。另一方面，在某些情形下，ẋ 和 ẏ 同时为零只是特定参数表示的特点，而与

[![原书图文，第 347 页](../../scans/p0372/b005.png)](../../scans/p0372/b005.png)

与曲线的行为有关，例如由 <img class="inline-scan" src="../notation/p0372/m013.png" alt="原书行内记号" width="498" height="79" style="width:5.802em;height:auto;vertical-align:-0.203em"> 表示的直线，在参数值 <img class="inline-scan" src="../notation/p0372/m014.png" alt="原书行内记号" width="211" height="63" style="width:2.458em;height:auto;vertical-align:-0.028em"> 处，由 <img class="inline-scan" src="../../scans/p0372/i023.png" alt="原书行内记号" width="149" height="79" style="width:1.736em;height:auto;vertical-align:-0.198em"> 表示的函数可以方便地表示由若干段光滑弧在角点处相接的角点曲线。

[![原书图文，第 347 页](../../scans/p0372/b006.png)](../../scans/p0372/b006.png)

<img class="inline-scan" src="../notation/p0372/m015.png" alt="原书行内记号" width="130" height="81" style="width:1.515em;height:auto;vertical-align:-0.202em"> 是连续的，但其导数 <img class="inline-scan" src="../notation/p0372/m016.png" alt="原书行内记号" width="145" height="76" style="width:1.689em;height:auto;vertical-align:-0.202em"> 具有跳跃间断点。图 4.20 中 <img class="inline-scan" src="../notation/p0372/expr-b0b22ca1c431e9.png" alt="原书行内公式" width="638" height="82" style="width:8.965em;height:auto;vertical-align:-0.329em"> 的图形给出了一个平凡例子。

<a id="page-373"></a>

## 第 348 页

[原始扫描页](../../scans/p0373.png)

由 <img class="inline-scan" src="../notation/p0373/m001.png" alt="原书行内记号" width="192" height="77" style="width:2.259em;height:auto;vertical-align:-0.181em"> 表示的直线

[![原书图文，第 348 页](../../scans/p0373/b001.png)](../../scans/p0373/b001.png)

并且对于 <img class="inline-scan" src="../notation/p0373/expr-d8fbfc38ac6e91.png" alt="原书行内公式" width="212" height="77" style="width:2.494em;height:auto;vertical-align:-0.169em">此处 <img class="inline-scan" src="../notation/p0373/m002.png" alt="原书行内记号" width="474" height="78" style="width:5.576em;height:auto;vertical-align:-0.158em"> 成立时 <img class="inline-scan" src="../notation/p0373/m003.png" alt="原书行内记号" width="195" height="71" style="width:2.294em;height:auto;vertical-align:-0.075em"> 不成立，且 <img class="inline-scan" src="../notation/p0373/m004.png" alt="原书行内记号" width="465" height="78" style="width:5.471em;height:auto;vertical-align:-0.158em"> 成立时 <img class="inline-scan" src="../notation/p0373/m005.png" alt="原书行内记号" width="211" height="70" style="width:2.482em;height:auto;vertical-align:-0.075em"> 成立；在 <img class="inline-scan" src="../notation/p0373/m006.png" alt="原书行内记号" width="194" height="63" style="width:2.282em;height:auto;vertical-align:-0.005em"> 处切线是不确定的（见图 <img class="inline-scan" src="../../scans/p0373/i001.png" alt="原书行内记号" width="195" height="78" style="width:2.294em;height:auto;vertical-align:-0.200em"> <img class="inline-scan" src="../notation/p0373/m007.png" alt="原书行内记号" width="65" height="80" style="width:0.813em;height:auto;vertical-align:-0.243em">）。曲线的长度 <img class="inline-scan" src="../notation/p0373/m008.png" alt="原书行内记号" width="136" height="80" style="width:1.700em;height:auto;vertical-align:-0.230em"> 曲线的长度作为积分 与曲线相关联的两种不同类型的几何性质或量。第一类仅取决于曲线 <img class="inline-scan" src="../../scans/p0373/i004.png" alt="原书行内记号" width="203" height="62" style="width:2.388em;height:auto;vertical-align:-0.035em"> 在点附近的微小行为，即该点的紧邻邻域；这类性质是可以用该点的导数来表达的。第二类性质或 <img class="inline-scan" src="../../scans/p0373/i005.png" alt="原书行内记号" width="101" height="61" style="width:1.188em;height:auto;vertical-align:-0.024em"> 大性质依赖于曲线的整体配置或曲线的一部分的配置，通常借助积分的概念用解析方法表达。我们将首先考虑一种第二类的量，即曲线的长度。

当然，我们对曲线的长度有一个直观的概念。然而，正如在经典情形下的圆弧那样，必须给这个直观概念赋予精确的数学意义。在直观指导下，我们将任意曲线的长度定义为逼近多边形（特别是内接多边形）的长度的极限。一旦选定长度单位，多边形的长度便立即得以定义。最终的结果将是用积分表达式来表示长度。

设曲线由参数方程 x = x(t)，y = y(t) 表示，参数范围为 α ≤

[![原书图文，第 348 页](../../scans/p0373/b002.png)](../../scans/p0373/b002.png)

t ≤ β。在 α 与 β 之间取若干中间点 t₁、t₂，…、t<sub>n−1</sub>，使 α = t₀ < t₁ < t₂ < ⋯ < tₙ₋₁ < tₙ = β。把曲线上与这些参数值 tᵢ 对应的点 P₀、P₁、…、Pₙ 依次用线段连接，就得到一个内接多边形。它的周长取决于怎样选取分点 tᵢ，也就是怎样选取多边形的顶点 Pᵢ。现在让分点 tᵢ 的数目无限增加，同时使最长的子区间 (tᵢ, t<sub>i+1</sub>) 的长度趋于零。若这些内接多边形的周长有极限，就把这个极限定义为曲线的长度。

<a id="page-374"></a>

## 第 349 页

[原始扫描页](../../scans/p0374.png)

极限存在且独立于多边形选取的具体方式。当满足这一假设（即假设 <img class="inline-scan" src="../../scans/p0374/i001.png" alt="原书行内记号" width="308" height="85" style="width:3.659em;height:auto;vertical-align:-0.297em"> 成立）时，我们可以谈论曲线的长度。

我们假设函数 <img class="inline-scan" src="../notation/p0374/m001.png" alt="原书行内记号" width="125" height="81" style="width:1.485em;height:auto;vertical-align:-0.231em"> 和 yet) 具有连续导数。

[![原书图文，第 349 页](../../scans/p0374/b001.png)](../../scans/p0374/b001.png)

在 α ≤ t ≤ β 上，导数 ẋ(t) 和 ẏ(t) 连续。用点 tᵢ 分割 t 区间，并记 Δtᵢ = t<sub>i+1</sub> − tᵢ。相应的内接多边形的顶点为 Pᵢ = (x(tᵢ), y(tᵢ))，其周长由下式给出。

[![原书图文，第 349 页](../../scans/p0374/b002.png)](../../scans/p0374/b002.png)

根据毕达哥拉斯定理 <img class="inline-scan" src="../notation/p0374/m005.png" alt="原书行内记号" width="110" height="81" style="width:1.307em;height:auto;vertical-align:-0.207em"> 图 <img class="inline-scan" src="../notation/p0374/m006.png" alt="原书行内记号" width="453" height="85" style="width:5.382em;height:auto;vertical-align:-0.278em">，微积分的均值定理

[![原书图文，第 349 页](../../scans/p0374/b003.png)](../../scans/p0374/b003.png)

其中 <img class="inline-scan" src="../notation/p0374/m007.png" alt="原书行内记号" width="66" height="81" style="width:0.784em;height:auto;vertical-align:-0.231em"> 与 <img class="inline-scan" src="../notation/p0374/m008.png" alt="原书行内记号" width="69" height="62" style="width:0.820em;height:auto;vertical-align:-0.231em"> 是区间 <img class="inline-scan" src="../../scans/p0374/i006.png" alt="原书行内记号" width="464" height="75" style="width:5.513em;height:auto;vertical-align:-0.214em"> 中的中间值。由此得出表达式

[![原书图文，第 349 页](../../scans/p0374/b004.png)](../../scans/p0374/b004.png)

对于多边形的长度，我们利用了差值 <img class="inline-scan" src="../../scans/p0374/i007.png" alt="原书行内记号" width="109" height="83" style="width:1.295em;height:auto;vertical-align:-0.226em"> 为正这一事实。如果数<img class="inline-scan" src="../../scans/p0374/i008.png" alt="原书行内记号" width="40" height="43" style="width:0.475em;height:auto;vertical-align:-0.024em">细分点的集合<img class="inline-scan" src="../../scans/p0374/i009.png" alt="原书行内记号" width="50" height="69" style="width:0.594em;height:auto;vertical-align:-0.250em">在同时达到最大值的同时，却无限增大。<img class="inline-scan" src="../../scans/p0374/i010.png" alt="原书行内记号" width="104" height="85" style="width:1.236em;height:auto;vertical-align:-0.261em">趋于零，则和<img class="inline-scan" src="../../scans/p0374/i011.png" alt="原书行内记号" width="83" height="78" style="width:0.986em;height:auto;vertical-align:-0.214em">趋于积分

[![原书图文，第 349 页](../../scans/p0374/b005.png)](../../scans/p0374/b005.png)

这个结论直接来自第 2 章的积分存在定理。¹ 因此，当 ẋ、ẏ 连续时，曲线确实有长度，而且这个长度可由下式给出。

[![原书图文，第 349 页](../../scans/p0374/b007.png)](../../scans/p0374/b007.png)

若 <img class="inline-scan" src="../../scans/p0374/i013.png" alt="原书行内记号" width="41" height="56" style="width:0.487em;height:auto;vertical-align:0.012em"> 与 y 允许在孤立点处不连续，此时曲线可能没有唯一的切线；

[![原书图文，第 349 页](../../scans/p0374/b008.png)](../../scans/p0374/b008.png)

<img class="inline-scan" src="../../scans/p0374/i018.png" alt="原书行内记号" width="20" height="29" style="width:0.282em;height:auto;vertical-align:0.296em"> 由于中间点 <img class="inline-scan" src="../notation/p0374/m009.png" alt="原书行内记号" width="53" height="65" style="width:0.748em;height:auto;vertical-align:-0.146em"> 与 <img class="inline-scan" src="../notation/p0374/m010.png" alt="原书行内记号" width="59" height="51" style="width:0.833em;height:auto;vertical-align:-0.202em"> 未必重合，我们采用更一般的逼近和，这些和已被证明收敛于 [第 195 页](chapter-02.md#page-220)。 中的积分。

<a id="page-375"></a>

## 第 350 页

[原始扫描页](../../scans/p0375.png)

这里的积分自然应当理解为“反常”积分（见[第 3 章第 301 页](chapter-03.md#page-326)）。对于更一般的“可求长”曲线，这个积分也有意义，本卷不再讨论。

#### 长度的另一种定义

任取曲线的一个内接多边形 π，其周长 S 都不超过曲线的长度 L。特别地，曲线两端点间的距离不超过 L，因为连接两点的直线段是这两点间最短的曲线。

可以从周长为 S 的多边形 π 出发，不断添加顶点，得到一列内接多边形，使它们的周长趋于 L。在内接多边形相邻的两个顶点之间添一个顶点，周长绝不会减小，因为三角形的一边不超过另两边之和。因此，L 是一个以 S 为首项的非递减周长数列的极限，故 S ≤ L。这样，除了把 L 定义为参数 t 的区间分割越来越细时内接多边形周长的极限，也可以把 L 定义为**所有内接多边形周长的上确界**。这种定义的有趣之处在于，它无需显式地取极限。

#### 长度在更换参数时的不变性

从定义可知，曲线 C 的长度 L 与所采用的参数表示无关。如果引入新参数 τ = χ(t)，其中 dτ/dt > 0，那么无论采用 t 还是 τ，计算 L 的积分公式必定给出同一结果。这可以由微分的链式法则和积分换元法直接验证。事实上，

[![链式法则给出的速度变换式](../scans/zh-edited/p0375-speed.png)](../scans/zh-edited/p0375-speed.png)

因此，若 χ(α) = a，χ(β) = b，则

[![用参数 t 和 τ 表示的两个弧长积分](../scans/zh-edited/p0375-length.png)](../scans/zh-edited/p0375-length.png)

<a id="page-376"></a>

## 第 351 页

[原始扫描页](../../scans/p0376.png)

因此，基于参数的长度表达式，. 导致相同的值。<img class="inline-scan" src="../notation/p0376/expr-a4267af83f7223.png" alt="原书行内公式" width="74" height="62" style="width:0.888em;height:auto;vertical-align:-0.041em">如果，相反，<img class="inline-scan" src="../notation/p0376/expr-3e300a77a67362.png" alt="原书行内公式" width="346" height="85" style="width:4.152em;height:auto;vertical-align:-0.233em">我们同样发现

[![原书图文，第 351 页](../../scans/p0376/b001.png)](../../scans/p0376/b001.png)

右端再次是曲线 <img class="inline-scan" src="../../scans/p0376/i001.png" alt="原书行内记号" width="59" height="61" style="width:0.708em;height:auto;vertical-align:-0.024em"> 关于参数 <img class="inline-scan" src="../notation/p0376/expr-795808c252d191.png" alt="原书行内公式" width="211" height="73" style="width:2.532em;height:auto;vertical-align:-0.136em"> 的弧长积分，因为此时 <img class="inline-scan" src="../notation/p0376/expr-79591b96041a1f.png" alt="原书行内公式" width="125" height="85" style="width:1.500em;height:auto;vertical-align:-0.256em"> 是减函数。

[![原书图文，第 351 页](../../scans/p0376/b002.png)](../../scans/p0376/b002.png)

对于由函数 <img class="inline-scan" src="../../scans/p0376/i003.png" alt="原书行内记号" width="325" height="79" style="width:3.900em;height:auto;vertical-align:-0.192em"> <img class="inline-scan" src="../notation/p0376/expr-3d1ed9709572c6.png" alt="原书行内公式" width="398" height="79" style="width:4.776em;height:auto;vertical-align:-0.197em"> 非参数化给出的曲线，我们可以引入 <img class="inline-scan" src="../notation/p0376/expr-4a75e137094904.png" alt="原书行内公式" width="43" height="42" style="width:0.516em;height:auto;vertical-align:0.031em"> 作为参数 <img class="inline-scan" src="../notation/p0376/expr-b7109c3553b23f.png" alt="原书行内公式" width="44" height="52" style="width:0.528em;height:auto;vertical-align:-0.005em">。那么 <img class="inline-scan" src="../notation/p0376/expr-c3a30b81e2b317.png" alt="原书行内公式" width="624" height="85" style="width:7.488em;height:auto;vertical-align:-0.197em">此时曲线的长度为

[![原书图文，第 351 页](../../scans/p0376/b003.png)](../../scans/p0376/b003.png)

例。例如，我们计算抛物线 <img class="inline-scan" src="../notation/p0376/expr-c8fb012c0862a2.png" alt="原书行内公式" width="289" height="95" style="width:3.468em;height:auto;vertical-align:-0.221em"> 对应于区间 <img class="inline-scan" src="../notation/p0376/expr-bbcf92b3799917.png" alt="原书行内公式" width="403" height="78" style="width:4.836em;height:auto;vertical-align:-0.197em"> 的弧长。此处代换 <a class="formula-context" data-focus="0.31337,0.57529,0.45286,0.63683" href="../../scans/p0376/b003.png" aria-label="在原书图中定位此式">见原式</a>（参见第 <img class="inline-scan" src="../notation/p0376/expr-21389dcd2b7aa1.png" alt="原书行内公式" width="331" height="87" style="width:3.972em;height:auto;vertical-align:-0.304em"> 章）导致。对于由极坐标方程 <img class="inline-scan" src="../../scans/p0376/i004.png" alt="原书行内记号" width="736" height="83" style="width:8.832em;height:auto;vertical-align:-0.204em"> 给出的曲线，我们有表示式 <img class="inline-scan" src="../notation/p0376/expr-5a809c83f1268e.png" alt="原书行内公式" width="1051" height="83" style="width:12.612em;height:auto;vertical-align:-0.209em">。选取 θ 为参数，则有

[![原书图文，第 351 页](../../scans/p0376/b004.png)](../../scans/p0376/b004.png)

这导致了表达式

[![原书图文，第 351 页](../../scans/p0376/b005.png)](../../scans/p0376/b005.png)

对于极坐标系中曲线的长度。例如，对于半径为 <img class="inline-scan" src="../notation/p0376/expr-05e6db4f08c3d2.png" alt="原书行内公式" width="43" height="43" style="width:0.516em;height:auto;vertical-align:-0.016em"> 且关于原点的圆，方程为 <a class="formula-context" data-focus="0.74620,0.01085,0.79975,0.23506" href="../../scans/p0376/b006.png" aria-label="在原书图中定位此式">见原式</a> 常数 <img class="inline-scan" src="../notation/p0376/expr-e1a4262a17c956.png" alt="原书行内公式" width="139" height="45" style="width:1.668em;height:auto;vertical-align:-0.016em"> <img class="inline-scan" src="../notation/p0376/expr-01cb04a72f3783.png" alt="原书行内公式" width="446" height="81" style="width:5.352em;height:auto;vertical-align:-0.184em">。由此可得圆的总长度为

[![原书图文，第 351 页](../../scans/p0376/b006.png)](../../scans/p0376/b006.png)

<a id="page-377"></a>

## 第 352 页

[原始扫描页](../../scans/p0377.png)

长度的可加性

[![原书图文，第 352 页](../../scans/p0377/b001.png)](../../scans/p0377/b001.png)

设曲线 C 的参数方程为 x = x(t)，y = y(t)，α ≤ t ≤ β，其中 ẋ 和 ẏ 连续。在 α 与 β 之间任取一个值 γ。由积分的一般法则，有

[![原书图文，第 352 页](../../scans/p0377/b002.png)](../../scans/p0377/b002.png)

右侧的积分分别表示由对应于 <img class="inline-scan" src="../notation/p0377/m009.png" alt="原书行内记号" width="218" height="71" style="width:2.590em;height:auto;vertical-align:-0.266em"> 的点所分割的 <img class="inline-scan" src="../notation/p0377/m008.png" alt="原书行内记号" width="60" height="63" style="width:0.713em;height:auto;vertical-align:-0.040em"> 的各段长度。因此，整条曲线的长度等于其各部分长度之和。

<img class="inline-scan" src="../../scans/p0377/i010.png" alt="原书行内记号" width="41" height="56" style="width:0.487em;height:auto;vertical-align:0.000em"> 与 y 不必都是连续的。当 <img class="inline-scan" src="../notation/p0377/m010.png" alt="原书行内记号" width="44" height="57" style="width:0.523em;height:auto;vertical-align:0.019em"> 和 <img class="inline-scan" src="../notation/p0377/m011.png" alt="原书行内记号" width="45" height="75" style="width:0.535em;height:auto;vertical-align:-0.195em"> 具有有限个跳跃间断点时，积分同样存在，这正如在具有折角的曲线中所发生的那样。此时，曲线的总长度等于各光滑段长度之和，这些光滑段位于角点之间。对于 <img class="inline-scan" src="../notation/p0377/m012.png" alt="原书行内记号" width="44" height="57" style="width:0.523em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0377/m013.png" alt="原书行内记号" width="45" height="75" style="width:0.535em;height:auto;vertical-align:-0.230em">，甚至允许更奇特的行为，只要长度的表达式作为反常积分是有意义的即可。

<img class="inline-scan" src="../notation/p0377/m014.png" alt="原书行内记号" width="68" height="60" style="width:0.833em;height:auto;vertical-align:-0.238em"> 弧长 <img class="inline-scan" src="../notation/p0377/m015.png" alt="原书行内记号" width="129" height="62" style="width:1.580em;height:auto;vertical-align:-0.042em"> 参数 <img class="inline-scan" src="../notation/p0377/m016.png" alt="原书行内记号" width="142" height="43" style="width:1.739em;height:auto;vertical-align:-0.042em"> 作为

[![原书图文，第 352 页](../../scans/p0377/b003.png)](../../scans/p0377/b003.png)

我们已看到，同一条曲线允许多种不同的

[![原书图文，第 352 页](../../scans/p0377/b004.png)](../../scans/p0377/b004.png)

参数表示 x = x(t)，y = y(t)。t 的任何单调函数都可以代替 t 作参数。不过，为了研究许多问题，最好能给曲线 C 找一个具有几何特征的“标准参数”。如果要从整体上描述曲线，横坐标 x 和极角 θ 都不适用，而且二者还依赖坐标系的选择。沿曲线量取长度提供了一个天然的几何参数：对于可求长曲线上的一点 P，以从某个固定点 P₀ 到 P 的那段曲线的长度为参数。我们从任意一组参数方程 x = x(t) 开始，

[![原书图文，第 352 页](../../scans/p0377/b005.png)](../../scans/p0377/b005.png)

y = y(t)，α ≤ t ≤ β 是曲线 C 的任意参数表示的一部分。对 t 求导用上方加点表示。现在通过不定积分引入弧长 s。

[![原书图文，第 352 页](../../scans/p0377/b006.png)](../../scans/p0377/b006.png)

或更确切地说，<img class="inline-scan" src="../../scans/p0377/i025.png" alt="原书行内记号" width="33" height="42" style="width:0.392em;height:auto;vertical-align:0.012em"> 作为 <img class="inline-scan" src="../notation/p0377/m027.png" alt="原书行内记号" width="26" height="52" style="width:0.309em;height:auto;vertical-align:-0.005em"> 的函数，由

[![原书图文，第 352 页](../../scans/p0377/b007.png)](../../scans/p0377/b007.png)

<a id="page-378"></a>

## 第 353 页

[原始扫描页](../../scans/p0378.png)

[![原书图文，第 353 页](../../scans/p0378/b001.png)](../../scans/p0378/b001.png)

其中 <img class="inline-scan" src="../notation/p0378/m001.png" alt="原书行内记号" width="37" height="43" style="width:0.440em;height:auto;vertical-align:-0.039em"> 为常数，取值介于 <img class="inline-scan" src="../notation/p0378/m002.png" alt="原书行内记号" width="44" height="41" style="width:0.523em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0378/m003.png" alt="原书行内记号" width="65" height="82" style="width:0.772em;height:auto;vertical-align:-0.230em"> 之间，且我们将 <img class="inline-scan" src="../notation/p0378/m004.png" alt="原书行内记号" width="41" height="38" style="width:0.487em;height:auto;vertical-align:-0.028em"> 记为积分变量，以将其与上限区分开来。

[![原书图文，第 353 页](../../scans/p0378/b002.png)](../../scans/p0378/b002.png)

极限 <img class="inline-scan" src="../notation/p0378/m005.png" alt="原书行内记号" width="44" height="53" style="width:0.523em;height:auto;vertical-align:-0.051em"> 显然，对于参数区间内的任意值 <img class="inline-scan" src="../notation/p0378/m006.png" alt="原书行内记号" width="53" height="68" style="width:0.630em;height:auto;vertical-align:-0.218em"> 和 <img class="inline-scan" src="../notation/p0378/m007.png" alt="原书行内记号" width="53" height="68" style="width:0.630em;height:auto;vertical-align:-0.218em">，差

[![原书图文，第 353 页](../../scans/p0378/b003.png)](../../scans/p0378/b003.png)

当 <img class="inline-scan" src="../notation/p0378/expr-18167f98926da0.png" alt="原书行内公式" width="252" height="71" style="width:2.994em;height:auto;vertical-align:-0.170em"> 时，等于由对应于 <img class="inline-scan" src="../notation/p0378/expr-7269f5a883e4bd.png" alt="原书行内公式" width="207" height="67" style="width:2.459em;height:auto;vertical-align:-0.170em"> 和 <img class="inline-scan" src="../notation/p0378/expr-1d45c9c675b921.png" alt="原书行内公式" width="226" height="67" style="width:2.685em;height:auto;vertical-align:-0.158em"> 的点所界定的曲线段的长度；当 <img class="inline-scan" src="../notation/p0378/expr-14b271aedf0c02.png" alt="原书行内公式" width="234" height="74" style="width:2.780em;height:auto;vertical-align:-0.194em"> 时，<img class="inline-scan" src="../notation/p0378/m008.png" alt="原书行内记号" width="145" height="81" style="width:1.723em;height:auto;vertical-align:-0.219em"> 为该段长度的相反数。

[![原书图文，第 353 页](../../scans/p0378/b004.png)](../../scans/p0378/b004.png)

因此，任何不定积分 <img class="inline-scan" src="../../scans/p0378/i005.png" alt="原书行内记号" width="34" height="43" style="width:0.404em;height:auto;vertical-align:-0.024em"> 的知识使我们能够计算曲线任何部分的长度。

[![原书图文，第 353 页](../../scans/p0378/b005.png)](../../scans/p0378/b005.png)

符号<img class="inline-scan" src="../notation/p0378/m009.png" alt="原书行内记号" width="222" height="86" style="width:2.775em;height:auto;vertical-align:-0.305em">长度 如果常数<img class="inline-scan" src="../../scans/p0378/i006.png" alt="原书行内记号" width="34" height="41" style="width:0.404em;height:auto;vertical-align:-0.012em">具有值<img class="inline-scan" src="../../scans/p0378/i007.png" alt="原书行内记号" width="42" height="60" style="width:0.499em;height:auto;vertical-align:-0.012em">我们可以解释<img class="inline-scan" src="../../scans/p0378/i008.png" alt="原书行内记号" width="116" height="82" style="width:1.378em;height:auto;vertical-align:-0.250em">本身作为长度的<img class="inline-scan" src="../../scans/p0378/i009.png" alt="原书行内记号" width="107" height="43" style="width:1.271em;height:auto;vertical-align:-0.012em">曲线的（或“沿曲线的距离”）两点之间<img class="inline-scan" src="../../scans/p0378/i010.png" alt="原书行内记号" width="80" height="76" style="width:0.950em;height:auto;vertical-align:-0.202em">带参数 to 和点<img class="inline-scan" src="../../scans/p0378/i012.png" alt="原书行内记号" width="55" height="57" style="width:0.653em;height:auto;vertical-align:0.000em">带参数<img class="inline-scan" src="../../scans/p0378/i013.png" alt="原书行内记号" width="53" height="62" style="width:0.630em;height:auto;vertical-align:-0.154em">此处，在……的情况下，长度取正值。<img class="inline-scan" src="../notation/p0378/m010.png" alt="原书行内记号" width="110" height="46" style="width:1.307em;height:auto;vertical-align:-0.052em">以初始点<img class="inline-scan" src="../notation/p0378/m011.png" alt="原书行内记号" width="84" height="78" style="width:0.998em;height:auto;vertical-align:-0.219em">并且终点 <img class="inline-scan" src="../notation/p0378/m012.png" alt="原书行内记号" width="57" height="60" style="width:0.677em;height:auto;vertical-align:-0.005em"> 具有与……相应的方向

[![原书图文，第 353 页](../../scans/p0378/b006.png)](../../scans/p0378/b006.png)

定义 <img class="inline-scan" src="../../scans/p0378/i015.png" alt="原书行内记号" width="34" height="41" style="width:0.404em;height:auto;vertical-align:0.000em"> 的积分形式等价于关系式

[![原书图文，第 353 页](../../scans/p0378/b007.png)](../../scans/p0378/b007.png)

利用微分符号记号 <img class="inline-scan" src="../../scans/p0378/i016.png" alt="原书行内记号" width="844" height="87" style="width:10.028em;height:auto;vertical-align:-0.273em"> 等，我们可以将此关系写成如下启发式形式

[![原书图文，第 353 页](../../scans/p0378/b008.png)](../../scans/p0378/b008.png)

对于“长度元”<img class="inline-scan" src="../../scans/p0378/i017.png" alt="原书行内记号" width="90" height="63" style="width:1.069em;height:auto;vertical-align:-0.024em">

[![原书图文，第 353 页](../../scans/p0378/b009.png)](../../scans/p0378/b009.png)

沿 <img class="inline-scan" src="../notation/p0378/m014.png" alt="原书行内记号" width="41" height="44" style="width:0.513em;height:auto;vertical-align:-0.030em"> 曲线的运动速度。若将 <img class="inline-scan" src="../notation/p0378/m015.png" alt="原书行内记号" width="26" height="51" style="width:0.309em;height:auto;vertical-align:-0.041em"> 解释为时间，将 <img class="inline-scan" src="../../scans/p0378/i019.png" alt="原书行内记号" width="306" height="80" style="width:3.636em;height:auto;vertical-align:-0.226em"> 解释为运动点在时刻 <img class="inline-scan" src="../../scans/p0378/i020.png" alt="原书行内记号" width="43" height="62" style="width:0.511em;height:auto;vertical-align:-0.178em"> 的位置坐标，则我们有

[![原书图文，第 353 页](../../scans/p0378/b010.png)](../../scans/p0378/b010.png)

点沿其轨迹移动的距离随时间的变化率，即粒子的速度。对于粒子

[![原书图文，第 353 页](../../scans/p0378/b011.png)](../../scans/p0378/b011.png)

<img class="inline-scan" src="../../scans/p0378/i021.png" alt="原书行内记号" width="20" height="30" style="width:0.279em;height:auto;vertical-align:0.279em"> 注意，变量 <img class="inline-scan" src="../../scans/p0378/i022.png" alt="原书行内记号" width="27" height="35" style="width:0.377em;height:auto;vertical-align:-0.014em"> 并非完全唯一；它依赖于 <img class="inline-scan" src="../notation/p0378/m016.png" alt="原书行内记号" width="73" height="62" style="width:1.019em;height:auto;vertical-align:-0.130em"> 和 <img class="inline-scan" src="../notation/p0378/m017.png" alt="原书行内记号" width="33" height="37" style="width:0.460em;height:auto;vertical-align:-0.005em"> 的选择，还依赖于由参数 <img class="inline-scan" src="../notation/p0378/m018.png" alt="原书行内记号" width="37" height="43" style="width:0.516em;height:auto;vertical-align:-0.019em"> 诱导的曲线的方向。然而，任何其他 <a class="formula-context" data-focus="0.19774,0.31628,0.23330,0.66166" href="../../scans/p0378/b012.png" aria-label="在原书图中定位此式">见原式</a> 长度均可表示为 <img class="inline-scan" src="../notation/p0378/expr-962c8d5c16fa0f.png" alt="原书行内公式" width="30" height="35" style="width:0.419em;height:auto;vertical-align:-0.019em"> 的函数，形式为 <a class="formula-context" data-focus="0.78570,0.31628,0.84081,0.66166" href="../../scans/p0378/b012.png" aria-label="在原书图中定位此式">见原式</a> 常数）或

[![原书图文，第 353 页](../../scans/p0378/b012.png)](../../scans/p0378/b012.png)

<a id="page-379"></a>

## 第 354 页

[原始扫描页](../../scans/p0379.png)

沿曲线 <img class="inline-scan" src="../../scans/p0379/i001.png" alt="原书行内记号" width="34" height="58" style="width:0.392em;height:auto;vertical-align:-0.035em"> 以匀速运动，其速度为常数，且 <img class="inline-scan" src="../notation/p0379/m001.png" alt="原书行内记号" width="38" height="46" style="width:0.438em;height:auto;vertical-align:-0.073em"> 是时间 <img class="inline-scan" src="../../scans/p0379/i003.png" alt="原书行内记号" width="43" height="52" style="width:0.496em;height:auto;vertical-align:-0.035em"> 的线性函数。如果我们要采用通常的假设，

[![原书图文，第 354 页](../../scans/p0379/b001.png)](../../scans/p0379/b001.png)

满足时，我们有 <img class="inline-scan" src="../notation/p0379/m002.png" alt="原书行内记号" width="336" height="86" style="width:3.877em;height:auto;vertical-align:-0.224em">，并可引入 <img class="inline-scan" src="../notation/p0379/m003.png" alt="原书行内记号" width="37" height="44" style="width:0.427em;height:auto;vertical-align:-0.039em"> 本身作为参数。许多公式和计算随之简化。这些量

[![原书图文，第 354 页](../../scans/p0379/b002.png)](../../scans/p0379/b002.png)

此时，它们仅是指向 <img class="inline-scan" src="../notation/p0379/m004.png" alt="原书行内记号" width="36" height="44" style="width:0.415em;height:auto;vertical-align:-0.027em"> 增加方向的切线的方向余弦（参见 <img class="inline-scan" src="../notation/p0379/m005.png" alt="原书行内记号" width="414" height="87" style="width:4.777em;height:auto;vertical-align:-0.281em"> 关系式）

[![原书图文，第 354 页](../../scans/p0379/b003.png)](../../scans/p0379/b003.png)

刻画参数 <img class="inline-scan" src="../../scans/p0379/i008.png" alt="原书行内记号" width="35" height="44" style="width:0.404em;height:auto;vertical-align:-0.023em"> 为沿曲线的 <img class="inline-scan" src="../../scans/p0379/i009.png" alt="原书行内记号" width="109" height="45" style="width:1.258em;height:auto;vertical-align:-0.035em"> 长度。

[![原书图文，第 354 页](../../scans/p0379/b004.png)](../../scans/p0379/b004.png)

方向变化率的定义 接下来我们将讨论一个基本概念，该概念仅涉及曲线在某点邻域内的局部行为，即方向变化的概念。

[![原书图文，第 354 页](../../scans/p0379/b005.png)](../../scans/p0379/b005.png)

当我们描述曲线时，曲线的倾角 <img class="inline-scan" src="../../scans/p0379/i010.png" alt="原书行内记号" width="41" height="39" style="width:0.473em;height:auto;vertical-align:-0.023em"> 将以每单位 <img class="inline-scan" src="../../scans/p0379/i011.png" alt="原书行内记号" width="109" height="44" style="width:1.258em;height:auto;vertical-align:-0.023em"> 路程为基准以确定的速率变化；这一变化速率

[![原书图文，第 354 页](../../scans/p0379/b006.png)](../../scans/p0379/b006.png)

对于 <img class="inline-scan" src="../notation/p0379/m006.png" alt="原书行内记号" width="44" height="41" style="width:0.508em;height:auto;vertical-align:-0.050em">，我们称之为曲线的曲率。因此，曲率定义为

[![原书图文，第 354 页](../../scans/p0379/b007.png)](../../scans/p0379/b007.png)

参数方程。设曲线由参数方程给出：

[![原书图文，第 354 页](../../scans/p0379/b008.png)](../../scans/p0379/b008.png)

函数<img class="inline-scan" src="../notation/p0379/expr-f8f6c4b67beb47.png" alt="原书行内公式" width="671" height="81" style="width:7.742em;height:auto;vertical-align:-0.224em">关于具有连续的一阶和二阶导数<img class="inline-scan" src="../notation/p0379/expr-9fd827e48adc55.png" alt="原书行内公式" width="46" height="64" style="width:0.531em;height:auto;vertical-align:-0.166em">对于其中<img class="inline-scan" src="../notation/p0379/expr-73645ca85bfce5.png" alt="原书行内公式" width="452" height="82" style="width:5.215em;height:auto;vertical-align:-0.212em">在计算方向角的改变率时<img class="inline-scan" src="../../scans/p0379/i012.png" alt="原书行内记号" width="43" height="39" style="width:0.496em;height:auto;vertical-align:0.012em">在点<img class="inline-scan" src="../../scans/p0379/i013.png" alt="原书行内记号" width="56" height="64" style="width:0.646em;height:auto;vertical-align:-0.035em">我们必须考虑到<img class="inline-scan" src="../../scans/p0379/i014.png" alt="原书行内记号" width="42" height="39" style="width:0.485em;height:auto;vertical-align:-0.023em">它不是唯一确定的。然而，三角函数

[![原书图文，第 354 页](../../scans/p0379/b009.png)](../../scans/p0379/b009.png)

<img class="inline-scan" src="../notation/p0379/expr-1796013c27c233.png" alt="原书行内公式" width="518" height="84" style="width:5.977em;height:auto;vertical-align:-0.212em"> 的函数（或当 <img class="inline-scan" src="../notation/p0379/expr-b138a5391facfb.png" alt="原书行内公式" width="414" height="78" style="width:4.777em;height:auto;vertical-align:-0.201em"> 对应 <img class="inline-scan" src="../notation/p0379/expr-1e7372d50f5309.png" alt="原书行内公式" width="236" height="81" style="width:2.723em;height:auto;vertical-align:-0.178em"> 时）具有确定的值。在构造 <img class="inline-scan" src="../../scans/p0379/i015.png" alt="原书行内记号" width="186" height="82" style="width:2.146em;height:auto;vertical-align:-0.219em"> 时，我们总可以假设属于点 <img class="inline-scan" src="../../scans/p0379/i016.png" alt="原书行内记号" width="56" height="59" style="width:0.646em;height:auto;vertical-align:0.012em"> 邻域的参数值全部落在一个区间内，在此区间中，量 <img class="inline-scan" src="../../scans/p0379/i017.png" alt="原书行内记号" width="134" height="73" style="width:1.546em;height:auto;vertical-align:-0.173em"> 之一恒不等于零。如果，例如，<img class="inline-scan" src="../../scans/p0379/i018.png" alt="原书行内记号" width="208" height="69" style="width:2.400em;height:auto;vertical-align:-0.127em"> 成立，那么我们可以为 <img class="inline-scan" src="../../scans/p0379/i019.png" alt="原书行内记号" width="42" height="40" style="width:0.485em;height:auto;vertical-align:-0.023em"> 赋予一个值，该值随 <img class="inline-scan" src="../../scans/p0379/i020.png" alt="原书行内记号" width="25" height="52" style="width:0.288em;height:auto;vertical-align:0.023em"> 连续变化。

<a id="page-380"></a>

## 第 355 页

[原始扫描页](../../scans/p0380.png)

在整个区间上，通过取

[![原书图文，第 355 页](../../scans/p0380/b001.png)](../../scans/p0380/b001.png)

其中 <img class="inline-scan" src="../notation/p0380/m001.png" alt="原书行内记号" width="42" height="43" style="width:0.489em;height:auto;vertical-align:-0.027em"> 为一个固定的、可能为负的整数，而 <img class="inline-scan" src="../../scans/p0380/i002.png" alt="原书行内记号" width="335" height="62" style="width:3.903em;height:auto;vertical-align:-0.023em"> 表示函数 <img class="inline-scan" src="../../scans/p0380/i003.png" alt="原书行内记号" width="399" height="85" style="width:4.649em;height:auto;vertical-align:-0.280em"> 的主值，该主值介于 <img class="inline-scan" src="../notation/p0380/m002.png" alt="原书行内记号" width="192" height="83" style="width:2.237em;height:auto;vertical-align:-0.237em"> 与 <img class="inline-scan" src="../notation/p0380/m003.png" alt="原书行内记号" width="140" height="84" style="width:1.631em;height:auto;vertical-align:-0.225em"> 之间。同样地，若 <img class="inline-scan" src="../notation/p0380/m004.png" alt="原书行内记号" width="210" height="78" style="width:2.447em;height:auto;vertical-align:-0.213em"> 位于该区间内，则对于 <img class="inline-scan" src="../notation/p0380/m005.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.027em"> 可取表达式

[![原书图文，第 355 页](../../scans/p0380/b002.png)](../../scans/p0380/b002.png)

无论哪种情况，我们均可通过直接求导，对任意参数表示式，由于（参见 <img class="inline-scan" src="../notation/p0380/m006.png" alt="原书行内记号" width="470" height="87" style="width:5.476em;height:auto;vertical-align:-0.295em"> 亦）

[![原书图文，第 355 页](../../scans/p0380/b003.png)](../../scans/p0380/b003.png)

我们得到曲率<img class="inline-scan" src="../notation/p0380/m007.png" alt="原书行内记号" width="417" height="86" style="width:4.858em;height:auto;vertical-align:-0.226em">曲线的表达式。特别地，选取<img class="inline-scan" src="../notation/p0380/m008.png" alt="原书行内记号" width="109" height="46" style="width:1.270em;height:auto;vertical-align:-0.050em">长度<img class="inline-scan" src="../notation/p0380/m009.png" alt="原书行内记号" width="37" height="44" style="width:0.431em;height:auto;vertical-align:-0.050em">作为参数<img class="inline-scan" src="../notation/p0380/m010.png" alt="原书行内记号" width="27" height="52" style="width:0.315em;height:auto;vertical-align:-0.039em">有<img class="inline-scan" src="../../scans/p0380/i009.png" alt="原书行内记号" width="733" height="84" style="width:8.540em;height:auto;vertical-align:-0.256em">因此，我们得到简化后的结果

[![原书图文，第 355 页](../../scans/p0380/b004.png)](../../scans/p0380/b004.png)

曲率的符号与绝对值

[![原书图文，第 355 页](../../scans/p0380/b005.png)](../../scans/p0380/b005.png)

引入新参数 <img class="inline-scan" src="../notation/p0380/m011.png" alt="原书行内记号" width="293" height="80" style="width:3.414em;height:auto;vertical-align:-0.214em"> 代替 <img class="inline-scan" src="../notation/p0380/m012.png" alt="原书行内记号" width="26" height="52" style="width:0.303em;height:auto;vertical-align:-0.015em"> 并不影响切线的方向，因此也不影响 <img class="inline-scan" src="../../scans/p0380/i010.png" alt="原书行内记号" width="61" height="40" style="width:0.711em;height:auto;vertical-align:0.000em"> 的变化。同样，两点间 <img class="inline-scan" src="../../scans/p0380/i011.png" alt="原书行内记号" width="276" height="63" style="width:3.216em;height:auto;vertical-align:-0.035em"> 之差的绝对值具有与参数选择无关的几何意义，即沿曲线测量的距离。然而，差值的符号必须始终取与对应参数值之差相同的符号，因为我们定义 <img class="inline-scan" src="../notation/p0380/m013.png" alt="原书行内记号" width="34" height="44" style="width:0.396em;height:auto;vertical-align:-0.028em"> 为

[![原书图文，第 355 页](../../scans/p0380/b006.png)](../../scans/p0380/b006.png)

<img class="inline-scan" src="../notation/p0380/m014.png" alt="原书行内记号" width="22" height="31" style="width:0.300em;height:auto;vertical-align:0.309em">我们可以将 <img class="inline-scan" src="../notation/p0380/m015.png" alt="原书行内记号" width="110" height="67" style="width:1.500em;height:auto;vertical-align:-0.182em"> 定义为在所有参数值 <img class="inline-scan" src="../notation/p0380/m016.png" alt="原书行内记号" width="22" height="44" style="width:0.300em;height:auto;vertical-align:-0.004em"> 上连续的函数，方法是：将整个参数区间剖分为若干子区间，在每个子区间中，要么 <img class="inline-scan" src="../notation/p0380/m017.png" alt="原书行内记号" width="182" height="59" style="width:2.482em;height:auto;vertical-align:-0.101em"> 成立，要么 <img class="inline-scan" src="../notation/p0380/m018.png" alt="原书行内记号" width="197" height="62" style="width:2.686em;height:auto;vertical-align:-0.142em"> 成立。在每个子区间内，我们可以用上述表达式中的某一个来定义 <img class="inline-scan" src="../../scans/p0380/i015.png" alt="原书行内记号" width="110" height="62" style="width:1.500em;height:auto;vertical-align:-0.150em">。为每个区间选取一个常数整数 <img class="inline-scan" src="../../scans/p0380/i016.png" alt="原书行内记号" width="34" height="35" style="width:0.464em;height:auto;vertical-align:-0.014em">，使得由相邻两个区间的表达式确定的 <img class="inline-scan" src="../../scans/p0380/i017.png" alt="原书行内记号" width="36" height="33" style="width:0.491em;height:auto;vertical-align:0.027em"> 在该两区间的公共端点处的值相一致。

<a id="page-381"></a>

## 第 356 页

[原始扫描页](../../scans/p0381.png)

[![原书图文，第 356 页](../../scans/p0381/b001.png)](../../scans/p0381/b001.png)

图 4.21　曲线弧长的求法。

图 4.21(a)　曲线的曲率 κ = lim Δα/Δs。在图示情形中，κ < 0。

<a id="page-382"></a>

## 第 357 页

[原始扫描页](../../scans/p0382.png)

关于 <img class="inline-scan" src="../../scans/p0382/i001.png" alt="原书行内记号" width="42" height="52" style="width:0.504em;height:auto;vertical-align:-0.036em"> 的增函数。因此，曲率 <img class="inline-scan" src="../../scans/p0382/i002.png" alt="原书行内记号" width="438" height="81" style="width:5.256em;height:auto;vertical-align:-0.216em"> 的绝对值不依赖于参数的选取，而 <img class="inline-scan" src="../notation/p0382/m001.png" alt="原书行内记号" width="43" height="37" style="width:0.516em;height:auto;vertical-align:-0.016em"> 的符号取决于对应于 <img class="inline-scan" src="../../scans/p0382/i004.png" alt="原书行内记号" width="42" height="52" style="width:0.504em;height:auto;vertical-align:0.000em"> 增大的曲线定向。

[![原书图文，第 357 页](../../scans/p0382/b001.png)](../../scans/p0382/b001.png)

显然，<img class="inline-scan" src="../notation/p0382/expr-ae99dcad86b0d2.png" alt="原书行内公式" width="210" height="70" style="width:2.520em;height:auto;vertical-align:-0.100em"> 意味着 <img class="inline-scan" src="../notation/p0382/expr-564daf92159c47.png" alt="原书行内公式" width="44" height="41" style="width:0.528em;height:auto;vertical-align:-0.016em"> 随 <img class="inline-scan" src="../notation/p0382/expr-fc70f4bde05c2d.png" alt="原书行内公式" width="55" height="57" style="width:0.660em;height:auto;vertical-align:-0.172em"> 增加而增加，即当我们沿曲线前进，且 <img class="inline-scan" src="../../scans/p0382/i005.png" alt="原书行内记号" width="34" height="42" style="width:0.408em;height:auto;vertical-align:-0.012em"> 或 <img class="inline-scan" src="../notation/p0382/m002.png" alt="原书行内记号" width="25" height="52" style="width:0.300em;height:auto;vertical-align:-0.040em"> 增加时，切线逆时针旋转（见图 <img class="inline-scan" src="../../scans/p0382/i007.png" alt="原书行内记号" width="230" height="77" style="width:2.760em;height:auto;vertical-align:-0.204em">）。在此情况下，曲线 <img class="inline-scan" src="../../scans/p0382/i008.png" alt="原书行内记号" width="57" height="61" style="width:0.684em;height:auto;vertical-align:-0.024em"> 的定向是……

[![原书图文，第 357 页](../../scans/p0382/b002.png)](../../scans/p0382/b002.png)

即 <img class="inline-scan" src="../notation/p0382/m003.png" alt="原书行内记号" width="59" height="62" style="width:0.708em;height:auto;vertical-align:-0.028em"> 的正侧也是 <img class="inline-scan" src="../notation/p0382/m004.png" alt="原书行内记号" width="75" height="75" style="width:0.900em;height:auto;vertical-align:-0.196em"> 的“内侧”，也就是 <img class="inline-scan" src="../notation/p0382/m005.png" alt="原书行内记号" width="60" height="63" style="width:0.720em;height:auto;vertical-align:-0.041em"> 弯曲的方向。

图 4.22　凸函数 f(x) 的图像（左）与凹函数的图像（右）。

如果曲线由方程 <img class="inline-scan" src="../notation/p0382/m006.png" alt="原书行内记号" width="327" height="80" style="width:3.924em;height:auto;vertical-align:-0.233em"> 给出，那么利用 <img class="inline-scan" src="../notation/p0382/m007.png" alt="原书行内记号" width="41" height="41" style="width:0.492em;height:auto;vertical-align:0.007em"> 作为自变量，<img class="inline-scan" src="../notation/p0382/m008.png" alt="原书行内记号" width="64" height="80" style="width:0.768em;height:auto;vertical-align:-0.221em"> 和 <img class="inline-scan" src="../notation/p0382/m009.png" alt="原书行内记号" width="73" height="81" style="width:0.876em;height:auto;vertical-align:-0.221em"> 分别是 <img class="inline-scan" src="../../scans/p0382/i010.png" alt="原书行内记号" width="40" height="57" style="width:0.480em;height:auto;vertical-align:-0.204em"> 关于变量 <img class="inline-scan" src="../../scans/p0382/i011.png" alt="原书行内记号" width="58" height="42" style="width:0.696em;height:auto;vertical-align:-0.048em"> 的导数，我们有此处曲率的符号对应于 <img class="inline-scan" src="../../scans/p0382/i012.png" alt="原书行内记号" width="60" height="42" style="width:0.720em;height:auto;vertical-align:0.000em"> 增加的情形。显然，当 <img class="inline-scan" src="../../scans/p0382/i014.png" alt="原书行内记号" width="270" height="79" style="width:3.240em;height:auto;vertical-align:-0.204em"> 成立时，<img class="inline-scan" src="../notation/p0382/m010.png" alt="原书行内记号" width="43" height="38" style="width:0.516em;height:auto;vertical-align:-0.029em"> 为正；此时，随着 <img class="inline-scan" src="../../scans/p0382/i015.png" alt="原书行内记号" width="41" height="38" style="width:0.492em;height:auto;vertical-align:0.012em"> 的增加，切线逆时针旋转；我们将函数 <img class="inline-scan" src="../notation/p0382/m011.png" alt="原书行内记号" width="151" height="79" style="width:1.812em;height:auto;vertical-align:-0.221em"> 称为凸函数。连接曲线上任意两点的弧段位于直线之下。

[![原书图文，第 357 页](../../scans/p0382/b003.png)](../../scans/p0382/b003.png)

连接它们的直线。对于 <img class="inline-scan" src="../notation/p0382/expr-34963028e1f181.png" alt="原书行内公式" width="244" height="81" style="width:2.928em;height:auto;vertical-align:-0.197em">，当 <img class="inline-scan" src="../../scans/p0382/i017.png" alt="原书行内记号" width="60" height="55" style="width:0.720em;height:auto;vertical-align:-0.168em"> 增加时，切线顺时针旋转，函数 J 称为凹函数。（图 <img class="inline-scan" src="../../scans/p0382/i019.png" alt="原书行内记号" width="208" height="85" style="width:2.496em;height:auto;vertical-align:-0.288em"> 此处曲线位于连接其两点的弦之上。曲率值为零的中间情形（一般说来）对应于一个

[![原书图文，第 357 页](../../scans/p0382/b004.png)](../../scans/p0382/b004.png)

点 <img class="inline-scan" src="../notation/p0382/expr-ebfea70dea631c.png" alt="原书行内公式" width="85" height="78" style="width:1.020em;height:auto;vertical-align:-0.209em"> 拐点，在此点处 <img class="inline-scan" src="../notation/p0382/expr-9b0be1dd178f48.png" alt="原书行内公式" width="243" height="80" style="width:2.916em;height:auto;vertical-align:-0.185em">（参见 [第 237 页](chapter-03.md#page-262)）。 例）。对于由 <img class="inline-scan" src="../../scans/p0382/i021.png" alt="原书行内记号" width="842" height="75" style="width:10.104em;height:auto;vertical-align:-0.168em"> 给出的半径为 <img class="inline-scan" src="../../scans/p0382/i020.png" alt="原书行内记号" width="40" height="41" style="width:0.480em;height:auto;vertical-align:0.012em"> 的圆的曲率，我们从 <img class="inline-scan" src="../../scans/p0382/i022.png" alt="原书行内记号" width="100" height="82" style="width:1.200em;height:auto;vertical-align:-0.192em"> 处求得常数

<a id="page-383"></a>

## 第 358 页

[原始扫描页](../../scans/p0383.png)

一般公式 <img class="inline-scan" src="../../scans/p0383/i001.png" alt="原书行内记号" width="153" height="77" style="width:1.836em;height:auto;vertical-align:-0.216em"> 因此，逆时针方向描述的圆的曲率等于半径的倒数。这一结果保证我们的曲率定义确实是合适的；因为在圆中，我们自然地认为半径的倒数是其曲率的度量。

另一个例子是由函数 <img class="inline-scan" src="../../scans/p0383/i002.png" alt="原书行内记号" width="258" height="75" style="width:3.096em;height:auto;vertical-align:-0.192em"> 定义的曲线，其曲率为

[![原书图文，第 358 页](../../scans/p0383/b001.png)](../../scans/p0383/b001.png)

对于 <img class="inline-scan" src="../notation/p0383/expr-3ef363cd8bff38.png" alt="原书行内公式" width="232" height="74" style="width:2.784em;height:auto;vertical-align:-0.160em">，函数 <img class="inline-scan" src="../notation/p0383/expr-ab6e073f6c32d6.png" alt="原书行内公式" width="232" height="79" style="width:2.784em;height:auto;vertical-align:-0.196em"> 是凹的，因为 <img class="inline-scan" src="../notation/p0383/expr-68d0604c49b832.png" alt="原书行内公式" width="228" height="75" style="width:2.736em;height:auto;vertical-align:-0.172em"> 且切线呈顺时针旋转，而在 <img class="inline-scan" src="../../scans/p0383/i003.png" alt="原书行内记号" width="227" height="73" style="width:2.724em;height:auto;vertical-align:-0.180em"> 处我们有一个点

[![原书图文，第 358 页](../../scans/p0383/b002.png)](../../scans/p0383/b002.png)

拐点，且当 <img class="inline-scan" src="../notation/p0383/expr-bb214e764f8fc3.png" alt="原书行内公式" width="210" height="71" style="width:2.520em;height:auto;vertical-align:-0.149em"> 时，函数变为凸的。

曲率恒等于零的函数，依我们的定义是一条直线，且直线是唯一具有此性质的曲线。

曲率圆与曲率中心。我们引入 <img class="inline-scan" src="../../scans/p0383/i004.png" alt="原书行内记号" width="298" height="82" style="width:3.576em;height:auto;vertical-align:-0.216em"> 量 <img class="inline-scan" src="../../scans/p0383/i005.png" alt="原书行内记号" width="363" height="82" style="width:4.356em;height:auto;vertical-align:-0.216em"> 称为该点的曲率半径。（在拐点处，<img class="inline-scan" src="../notation/p0383/m001.png" alt="原书行内记号" width="259" height="79" style="width:3.108em;height:auto;vertical-align:-0.221em"> 对于圆而言，任意点的曲率半径即为圆的半径。）

对曲线 <img class="inline-scan" src="../../scans/p0383/i011.png" alt="原书行内记号" width="56" height="59" style="width:0.672em;height:auto;vertical-align:0.000em"> 上任意一点 <img class="inline-scan" src="../../scans/p0383/i010.png" alt="原书行内记号" width="358" height="80" style="width:4.296em;height:auto;vertical-align:-0.216em">，我们赋予一个圆，该圆与 <img class="inline-scan" src="../notation/p0383/m002.png" alt="原书行内记号" width="58" height="62" style="width:0.696em;height:auto;vertical-align:-0.065em"> 和 <img class="inline-scan" src="../notation/p0383/m003.png" alt="原书行内记号" width="58" height="60" style="width:0.696em;height:auto;vertical-align:-0.053em"> 相切，且在点 <img class="inline-scan" src="../../scans/p0383/i014.png" alt="原书行内记号" width="71" height="59" style="width:0.852em;height:auto;vertical-align:-0.012em"> 处沿曲线和圆同向行进时，其曲率与 <img class="inline-scan" src="../../scans/p0383/i013.png" alt="原书行内记号" width="56" height="59" style="width:0.672em;height:auto;vertical-align:-0.024em"> 相同。这个圆称为曲线 <img class="inline-scan" src="../../scans/p0383/i015.png" alt="原书行内记号" width="58" height="60" style="width:0.696em;height:auto;vertical-align:-0.012em"> 在点 <img class="inline-scan" src="../../scans/p0383/i016.png" alt="原书行内记号" width="70" height="60" style="width:0.840em;height:auto;vertical-align:-0.012em"> 处的曲率圆。其圆心是曲线 <img class="inline-scan" src="../../scans/p0383/i017.png" alt="原书行内记号" width="58" height="60" style="width:0.696em;height:auto;vertical-align:-0.024em"> 对应于点 <img class="inline-scan" src="../notation/p0383/m004.png" alt="原书行内记号" width="57" height="61" style="width:0.684em;height:auto;vertical-align:-0.029em"> 的曲率中心（图。<img class="inline-scan" src="../notation/p0383/m005.png" alt="原书行内记号" width="193" height="80" style="width:2.316em;height:auto;vertical-align:-0.197em"> 由于 <img class="inline-scan" src="../notation/p0383/m006.png" alt="原书行内记号" width="58" height="62" style="width:0.696em;height:auto;vertical-align:-0.053em"> 与圆具有相同的曲率半径，因此圆的半径必须等于 <img class="inline-scan" src="../notation/p0383/m007.png" alt="原书行内记号" width="81" height="81" style="width:0.972em;height:auto;vertical-align:-0.257em"> 的曲率半径 <img class="inline-scan" src="../notation/p0383/m008.png" alt="原书行内记号" width="75" height="75" style="width:0.900em;height:auto;vertical-align:-0.185em">，且圆心（.;, <img class="inline-scan" src="../notation/p0383/m009.png" alt="原书行内记号" width="72" height="82" style="width:0.864em;height:auto;vertical-align:-0.233em"> 必须位于 <img class="inline-scan" src="../notation/p0383/m010.png" alt="原书行内记号" width="58" height="62" style="width:0.696em;height:auto;vertical-align:-0.041em"> 在 <img class="inline-scan" src="../notation/p0383/m011.png" alt="原书行内记号" width="74" height="74" style="width:0.888em;height:auto;vertical-align:-0.173em"> 处的法线上，并距离 <img class="inline-scan" src="../notation/p0383/m012.png" alt="原书行内记号" width="80" height="82" style="width:0.960em;height:auto;vertical-align:-0.233em"> <img class="inline-scan" src="../notation/p0383/m013.png" alt="原书行内记号" width="72" height="61" style="width:0.864em;height:auto;vertical-align:-0.053em">。由于 <img class="inline-scan" src="../notation/p0383/m014.png" alt="原书行内记号" width="60" height="61" style="width:0.720em;height:auto;vertical-align:-0.041em"> 与圆向同一侧弯曲，中心位于曲线在 <img class="inline-scan" src="../../scans/p0383/i025.png" alt="原书行内记号" width="70" height="70" style="width:0.840em;height:auto;vertical-align:-0.168em"> 处的法线方向上，其位置在正侧或负侧取决于曲率 <img class="inline-scan" src="../../scans/p0383/i026.png" alt="原书行内记号" width="40" height="35" style="width:0.480em;height:auto;vertical-align:0.024em"> 的正或负。

从 <img class="inline-scan" src="../../scans/p0383/i027.png" alt="原书行内记号" width="56" height="59" style="width:0.672em;height:auto;vertical-align:-0.024em"> 指向曲率中心的向量与正 <i>x</i> 轴所成的角为 <img class="inline-scan" src="../notation/p0383/expr-c3fd5d01c737de.png" alt="原书行内公式" width="288" height="84" style="width:3.456em;height:auto;vertical-align:-0.245em">，当 <img class="inline-scan" src="../notation/p0383/expr-9a584198c470d5.png" alt="原书行内公式" width="227" height="71" style="width:2.724em;height:auto;vertical-align:-0.113em">。因此，若 <img class="inline-scan" src="../notation/p0383/expr-ca17121341386e.png" alt="原书行内公式" width="44" height="61" style="width:0.528em;height:auto;vertical-align:-0.233em"> 是曲率中心的坐标，<img class="inline-scan" src="../notation/p0383/m015.png" alt="原书行内记号" width="142" height="58" style="width:1.704em;height:auto;vertical-align:-0.173em"> 是 <img class="inline-scan" src="../notation/p0383/m016.png" alt="原书行内记号" width="73" height="74" style="width:0.876em;height:auto;vertical-align:-0.161em"> 的坐标，则有 <img class="inline-scan" src="../notation/p0383/m017.png" alt="原书行内记号" width="132" height="78" style="width:1.584em;height:auto;vertical-align:-0.209em">。

[![原书图文，第 358 页](../../scans/p0383/b003.png)](../../scans/p0383/b003.png)

<a id="page-384"></a>

## 第 359 页

[原始扫描页](../../scans/p0384.png)

[![原书图文，第 359 页](../../scans/p0384/b001.png)](../../scans/p0384/b001.png)

图 4.23　曲线 C 上点 P 对应的曲率圆 Γ 与曲率中心 (ξ, η)。

因此，当 κ > 0 时，若用弧长 <img class="inline-scan" src="../notation/p0384/m007.png" alt="原书行内记号" width="36" height="44" style="width:0.419em;height:auto;vertical-align:-0.016em"> 作为参数 t，便得到下列简单的表达式

[![原书图文，第 359 页](../../scans/p0384/b002.png)](../../scans/p0384/b002.png)

对于 <img class="inline-scan" src="../notation/p0384/expr-0b9acf2d7c9f83.png" alt="原书行内公式" width="228" height="75" style="width:2.656em;height:auto;vertical-align:-0.180em">，同样得到关于 <img class="inline-scan" src="../notation/p0384/expr-3201d44f076854.png" alt="原书行内公式" width="134" height="83" style="width:1.561em;height:auto;vertical-align:-0.249em"> 的公式，此时曲率半径为 <img class="inline-scan" src="../notation/p0384/m008.png" alt="原书行内记号" width="117" height="58" style="width:1.363em;height:auto;vertical-align:-0.249em">，此外，从 <img class="inline-scan" src="../notation/p0384/m009.png" alt="原书行内记号" width="59" height="61" style="width:0.687em;height:auto;vertical-align:-0.028em"> 到……的方向为

[![原书图文，第 359 页](../../scans/p0384/b003.png)](../../scans/p0384/b003.png)

中心与正 <i>x</i> 轴形成角度 <img class="inline-scan" src="../notation/p0384/m010.png" alt="原书行内记号" width="286" height="83" style="width:3.332em;height:auto;vertical-align:-0.226em">。曲率圆 <img class="inline-scan" src="../notation/p0384/m013.png" alt="原书行内记号" width="75" height="44" style="width:0.900em;height:auto;vertical-align:-0.041em"> 密切圆公式 <img class="inline-scan" src="../notation/p0384/m014.png" alt="原书行内记号" width="135" height="80" style="width:1.573em;height:auto;vertical-align:-0.214em"> 给出了用点 <img class="inline-scan" src="../../scans/p0384/i011.png" alt="原书行内记号" width="55" height="59" style="width:0.641em;height:auto;vertical-align:0.000em"> 上曲线对应参数 <img class="inline-scan" src="../../scans/p0384/i010.png" alt="原书行内记号" width="25" height="51" style="width:0.291em;height:auto;vertical-align:-0.012em"> 表示曲率中心的表达式。当 <img class="inline-scan" src="../../scans/p0384/i012.png" alt="原书行内记号" width="25" height="50" style="width:0.291em;height:auto;vertical-align:0.000em"> 取遍参数区间内的所有值时，曲率中心描绘出一条曲线，即给定曲线的渐屈线；由于对于 <img class="inline-scan" src="../notation/p0384/m015.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.019em"> 和 <img class="inline-scan" src="../notation/p0384/m016.png" alt="原书行内记号" width="63" height="59" style="width:0.734em;height:auto;vertical-align:-0.191em">，我们必须将 <img class="inline-scan" src="../notation/p0384/m017.png" alt="原书行内记号" width="150" height="76" style="width:1.748em;height:auto;vertical-align:-0.191em"> 和 <img class="inline-scan" src="../notation/p0384/m018.png" alt="原书行内记号" width="42" height="58" style="width:0.489em;height:auto;vertical-align:-0.226em"> 视为 <img class="inline-scan" src="../../scans/p0384/i015.png" alt="原书行内记号" width="43" height="63" style="width:0.501em;height:auto;vertical-align:-0.140em"> 的已知函数，因此上述公式给出了该渐屈线的参数方程。关于渐屈线的几何性质的例子及其讨论，将在附录 <img class="inline-scan" src="../../scans/p0384/i016.png" alt="原书行内记号" width="51" height="74" style="width:0.594em;height:auto;vertical-align:-0.163em"> 中找到。

[![原书图文，第 359 页](../../scans/p0384/b004.png)](../../scans/p0384/b004.png)

任意两条曲线若在一点 <img class="inline-scan" src="../../scans/p0384/i017.png" alt="原书行内记号" width="56" height="60" style="width:0.652em;height:auto;vertical-align:0.012em"> 或在该点 <img class="inline-scan" src="../../scans/p0384/i019.png" alt="原书行内记号" width="73" height="72" style="width:0.850em;height:auto;vertical-align:-0.140em"> 具有 <img class="inline-scan" src="../../scans/p0384/i018.png" alt="原书行内记号" width="189" height="63" style="width:2.202em;height:auto;vertical-align:0.000em"> 阶二切，则称它们在该点“相切”；若它们经过 <img class="inline-scan" src="../../scans/p0384/i020.png" alt="原书行内记号" width="72" height="72" style="width:0.839em;height:auto;vertical-align:-0.140em"> 且拥有相同的切线。

<a id="page-385"></a>

## 第 360 页

[原始扫描页](../../scans/p0385.png)

在 <img class="inline-scan" src="../notation/p0385/m001.png" alt="原书行内记号" width="75" height="73" style="width:0.882em;height:auto;vertical-align:-0.157em"> 处，且曲率相同，方向也相同。显然，两条在 <img class="inline-scan" src="../../scans/p0385/i002.png" alt="原书行内记号" width="71" height="60" style="width:0.835em;height:auto;vertical-align:-0.012em"> 点具有相同曲率圆和曲率中心的密切曲线。若曲线由方程 <img class="inline-scan" src="../notation/p0385/m002.png" alt="原书行内记号" width="307" height="80" style="width:3.612em;height:auto;vertical-align:-0.216em"> 和 <img class="inline-scan" src="../notation/p0385/m003.png" alt="原书行内记号" width="303" height="86" style="width:3.565em;height:auto;vertical-align:-0.274em"> 以非参数形式给出，则它们具有接触点 <img class="inline-scan" src="../../scans/p0385/i007.png" alt="原书行内记号" width="55" height="59" style="width:0.647em;height:auto;vertical-align:-0.012em"> 且在 <img class="inline-scan" src="../notation/p0385/m004.png" alt="原书行内记号" width="72" height="62" style="width:0.847em;height:auto;vertical-align:-0.027em"> 处具有相同的切线与曲率的条件易于表述。如果 <img class="inline-scan" src="../notation/p0385/m005.png" alt="原书行内记号" width="42" height="40" style="width:0.494em;height:auto;vertical-align:0.020em"> 是切点的横坐标，<img class="inline-scan" src="../../scans/p0385/i009.png" alt="原书行内记号" width="71" height="71" style="width:0.835em;height:auto;vertical-align:-0.176em">，则 <a class="formula-context" data-focus="0.00627,0.00000,0.37908,0.20085" href="../../scans/p0385/b001.png" aria-label="在原书图中定位此式">见原式</a>；曲率相等由下式表达：

[![原书图文，第 360 页](../../scans/p0385/b001.png)](../../scans/p0385/b001.png)

因此，<img class="inline-scan" src="../notation/p0385/m006.png" alt="原书行内记号" width="497" height="88" style="width:5.847em;height:auto;vertical-align:-0.275em"> 也成立。故与曲率相等的接触点的条件是：函数 f 和 <img class="inline-scan" src="../notation/p0385/m007.png" alt="原书行内记号" width="49" height="65" style="width:0.576em;height:auto;vertical-align:-0.275em"> 在该点的值，以及它们的一阶导数和二阶导数的值均相等。

[![原书图文，第 360 页](../../scans/p0385/b002.png)](../../scans/p0385/b002.png)

设曲线 <img class="inline-scan" src="../notation/p0385/expr-de12b77718414d.png" alt="原书行内公式" width="449" height="80" style="width:5.282em;height:auto;vertical-align:-0.240em"> 在 <img class="inline-scan" src="../notation/p0385/expr-53a0038c658f37.png" alt="原书行内公式" width="58" height="59" style="width:0.682em;height:auto;vertical-align:-0.040em"> 处的曲率圆为 <img class="inline-scan" src="../notation/p0385/expr-f2f1ae2fe1cb82.png" alt="原书行内公式" width="51" height="64" style="width:0.600em;height:auto;vertical-align:-0.028em">，这个圆在 <img class="inline-scan" src="../notation/p0385/expr-e2669c8a389c40.png" alt="原书行内公式" width="73" height="62" style="width:0.859em;height:auto;vertical-align:-0.052em"> 的一个邻域内可用 <img class="inline-scan" src="../notation/p0385/expr-66752c497a669e.png" alt="原书行内公式" width="304" height="85" style="width:3.576em;height:auto;vertical-align:-0.275em"> 表示。由于圆 <img class="inline-scan" src="../notation/p0385/expr-7d8ba6e3794326.png" alt="原书行内公式" width="52" height="64" style="width:0.612em;height:auto;vertical-align:-0.028em"> 与它自身的曲率圆重合，<img class="inline-scan" src="../notation/p0385/m008.png" alt="原书行内记号" width="59" height="63" style="width:0.694em;height:auto;vertical-align:-0.052em"> 与 <img class="inline-scan" src="../notation/p0385/m009.png" alt="原书行内记号" width="53" height="64" style="width:0.624em;height:auto;vertical-align:-0.028em"> 就有相同的曲率圆，因此二者在 <img class="inline-scan" src="../../scans/p0385/i014.png" alt="原书行内记号" width="71" height="60" style="width:0.835em;height:auto;vertical-align:-0.035em"> 处密切。于是，在

[![原书图文，第 360 页](../../scans/p0385/b003.png)](../../scans/p0385/b003.png)

<img class="inline-scan" src="../notation/p0385/m010.png" alt="原书行内记号" width="1716" height="90" style="width:20.188em;height:auto;vertical-align:-0.311em"> 的接触点我们称该圆为曲线在接触点 <img class="inline-scan" src="../../scans/p0385/i015.png" alt="原书行内记号" width="53" height="58" style="width:0.624em;height:auto;vertical-align:0.000em"> 处的“最佳拟合”圆，因为不存在其他圆，使其在与曲线于该点接触时，在点 <img class="inline-scan" src="../../scans/p0385/i016.png" alt="原书行内记号" width="58" height="61" style="width:0.682em;height:auto;vertical-align:-0.035em"> 处具有“二阶接触”。曲率圆即密切圆。（另见第 <img class="inline-scan" src="../../scans/p0385/i017.png" alt="原书行内记号" width="354" height="83" style="width:4.165em;height:auto;vertical-align:-0.282em"> 章。顺便指出，正如曲线在两点 <img class="inline-scan" src="../../scans/p0385/i018.png" alt="原书行内记号" width="259" height="76" style="width:3.047em;height:auto;vertical-align:-0.188em"> 的切线是过两连续点 <img class="inline-scan" src="../notation/p0385/m011.png" alt="原书行内记号" width="55" height="60" style="width:0.647em;height:auto;vertical-align:-0.027em"> 和 <img class="inline-scan" src="../notation/p0385/m012.png" alt="原书行内记号" width="303" height="76" style="width:3.565em;height:auto;vertical-align:-0.204em"> 的直线的极限，可以证明，在 <img class="inline-scan" src="../../scans/p0385/i020.png" alt="原书行内记号" width="55" height="57" style="width:0.647em;height:auto;vertical-align:0.000em"> 处的曲率圆是过三点的圆的极限）

[![原书图文，第 360 页](../../scans/p0385/b004.png)](../../scans/p0385/b004.png)

点 <img class="inline-scan" src="../notation/p0385/m013.png" alt="原书行内记号" width="298" height="76" style="width:3.506em;height:auto;vertical-align:-0.181em"> 关于 <img class="inline-scan" src="../notation/p0385/m014.png" alt="原书行内记号" width="259" height="77" style="width:3.047em;height:auto;vertical-align:-0.181em"> 和 <img class="inline-scan" src="../notation/p0385/m015.png" alt="原书行内记号" width="465" height="78" style="width:5.471em;height:auto;vertical-align:-0.181em"> 的证明留给读者。（参见问题 <img class="inline-scan" src="../notation/p0385/m016.png" alt="原书行内记号" width="357" height="87" style="width:4.200em;height:auto;vertical-align:-0.311em"> <img class="inline-scan" src="../../scans/p0385/i021.png" alt="原书行内记号" width="43" height="61" style="width:0.506em;height:auto;vertical-align:-0.024em"> 坐标轴的变换。）几何或物理情境中固有的不变性性质，不依赖于表述这些性质时所采用的具体坐标系或“参考系”；距离、长度或角度等性质的内在特征，必须通过表明相应公式在从一个坐标系过渡到另一个坐标系时保持不变或 <img class="inline-scan" src="../../scans/p0385/i022.png" alt="原书行内记号" width="106" height="55" style="width:1.247em;height:auto;vertical-align:-0.118em"> 不变来体现。本节就这一主题作几点简短的评论。

我们使用连接点 <img class="inline-scan" src="../notation/p0385/m017.png" alt="原书行内记号" width="141" height="59" style="width:1.659em;height:auto;vertical-align:-0.170em"> 的坐标 <img class="inline-scan" src="../notation/p0385/m018.png" alt="原书行内记号" width="58" height="60" style="width:0.682em;height:auto;vertical-align:0.007em"> 在任一坐标系中与点 <img class="inline-scan" src="../../scans/p0385/i026.png" alt="原书行内记号" width="176" height="62" style="width:2.071em;height:auto;vertical-align:-0.188em"> 的坐标 <img class="inline-scan" src="../notation/p0385/m019.png" alt="原书行内记号" width="57" height="59" style="width:0.671em;height:auto;vertical-align:-0.004em"> 在另一坐标系中的 <img class="inline-scan" src="../../scans/p0385/i025.png" alt="原书行内记号" width="128" height="82" style="width:1.506em;height:auto;vertical-align:-0.212em"> 的一般方程。第二组坐标轴相对于第一组坐标轴的位置，由第二组原点在第一组中的坐标 <img class="inline-scan" src="../../scans/p0385/i029.png" alt="原书行内记号" width="124" height="74" style="width:1.459em;height:auto;vertical-align:-0.118em"> 以及

<a id="page-386"></a>

## 第 361 页

[原始扫描页](../../scans/p0386.png)

与正 <img class="inline-scan" src="../../scans/p0386/i003.png" alt="原书行内记号" width="254" height="63" style="width:2.988em;height:auto;vertical-align:-0.047em"> 轴成角的正 <img class="inline-scan" src="../../scans/p0386/i002.png" alt="原书行内记号" width="199" height="70" style="width:2.341em;height:auto;vertical-align:-0.118em"> 的 <img class="inline-scan" src="../notation/p0386/m001.png" alt="原书行内记号" width="45" height="59" style="width:0.529em;height:auto;vertical-align:-0.251em">同一平面内两个坐标系中同一点的坐标 <img class="inline-scan" src="../notation/p0386/m002.png" alt="原书行内记号" width="180" height="80" style="width:2.118em;height:auto;vertical-align:-0.204em"> 与 <img class="inline-scan" src="../notation/p0386/m003.png" alt="原书行内记号" width="184" height="84" style="width:2.165em;height:auto;vertical-align:-0.239em"> <img class="inline-scan" src="../notation/p0386/m004.png" alt="原书行内记号" width="110" height="80" style="width:1.294em;height:auto;vertical-align:-0.204em"> 图 <img class="inline-scan" src="../notation/p0386/m005.png" alt="原书行内记号" width="179" height="80" style="width:2.106em;height:auto;vertical-align:-0.216em"> 由变换联系

[![原书图文，第 361 页](../../scans/p0386/b001.png)](../../scans/p0386/b001.png)

对于 <img class="inline-scan" src="../notation/p0386/m006.png" alt="原书行内记号" width="212" height="81" style="width:2.494em;height:auto;vertical-align:-0.240em">，仅涉及坐标轴的平行位移或平移，不涉及坐标轴的旋转，公式取简单形式 <img class="inline-scan" src="../../scans/p0386/i007.png" alt="原书行内记号" width="136" height="39" style="width:1.600em;height:auto;vertical-align:0.024em">。

[![原书图文，第 361 页](../../scans/p0386/b002.png)](../../scans/p0386/b002.png)

图 4.24　坐标轴的变换。

用 <img class="inline-scan" src="../../scans/p0386/i009.png" alt="原书行内记号" width="131" height="56" style="width:1.541em;height:auto;vertical-align:-0.165em"> 表示 <img class="inline-scan" src="../../scans/p0386/i008.png" alt="原书行内记号" width="130" height="80" style="width:1.529em;height:auto;vertical-align:-0.212em">，我们求得

[![原书图文，第 361 页](../../scans/p0386/b003.png)](../../scans/p0386/b003.png)

如果 <img class="inline-scan" src="../notation/p0386/m007.png" alt="原书行内记号" width="45" height="40" style="width:0.529em;height:auto;vertical-align:-0.017em"> 和 y 是参数 <img class="inline-scan" src="../../scans/p0386/i011.png" alt="原书行内记号" width="25" height="48" style="width:0.294em;height:auto;vertical-align:-0.012em"> 的函数，定义了一条曲线，那么我们可以立即从这些公式中得出 <img class="inline-scan" src="../notation/p0386/m008.png" alt="原书行内记号" width="38" height="72" style="width:0.447em;height:auto;vertical-align:-0.111em"> 和 <img class="inline-scan" src="../notation/p0386/m009.png" alt="原书行内记号" width="43" height="59" style="width:0.506em;height:auto;vertical-align:-0.217em"> 作为参数的表达式。

[![原书图文，第 361 页](../../scans/p0386/b004.png)](../../scans/p0386/b004.png)

<img class="inline-scan" src="../notation/p0386/m010.png" alt="原书行内记号" width="44" height="64" style="width:0.518em;height:auto;vertical-align:-0.170em"> 给出该曲线在 <img class="inline-scan" src="../notation/p0386/m011.png" alt="原书行内记号" width="135" height="82" style="width:1.588em;height:auto;vertical-align:-0.217em"> 系统中的参数表示。对 <img class="inline-scan" src="../notation/p0386/m012.png" alt="原书行内记号" width="28" height="51" style="width:0.329em;height:auto;vertical-align:-0.028em"> 求导（其中 <img class="inline-scan" src="../notation/p0386/m013.png" alt="原书行内记号" width="236" height="83" style="width:2.776em;height:auto;vertical-align:-0.240em"> 表示固定两个坐标系相对位置的量，且这些量不依赖于 <img class="inline-scan" src="../notation/p0386/m014.png" alt="原书行内记号" width="52" height="81" style="width:0.612em;height:auto;vertical-align:-0.228em">），便得到“速度分量”的变换，即

[![原书图文，第 361 页](../../scans/p0386/b005.png)](../../scans/p0386/b005.png)

<img class="inline-scan" src="../../scans/p0386/i014.png" alt="原书行内记号" width="20" height="29" style="width:0.279em;height:auto;vertical-align:0.279em"> 我们仅考虑“右手系”坐标系，其中第二个坐标轴的正方向是由第一个坐标轴的正方向逆时针旋转 <img class="inline-scan" src="../../scans/p0386/i015.png" alt="原书行内记号" width="95" height="52" style="width:1.326em;height:auto;vertical-align:0.014em"> 所得。

<a id="page-387"></a>

## 第 362 页

[原始扫描页](../../scans/p0387.png)

关于坐标对 <img class="inline-scan" src="../../scans/p0387/i001.png" alt="原书行内记号" width="43" height="63" style="width:0.506em;height:auto;vertical-align:-0.165em"> 的导数

[![原书图文，第 362 页](../../scans/p0387/b001.png)](../../scans/p0387/b001.png)

我们确认

[![原书图文，第 362 页](../../scans/p0387/b002.png)](../../scans/p0387/b002.png)

因此，表达式 <a class="formula-context" data-focus="0.31109,0.63272,0.44138,0.99442" href="../../scans/p0387/b002.png" aria-label="在原书图中定位此式">见原式</a> 在所有坐标系中具有相同的值；这一不变性性质，当然可以从将其解释为长度变化率 <img class="inline-scan" src="../../scans/p0387/i002.png" alt="原书行内记号" width="166" height="82" style="width:1.953em;height:auto;vertical-align:-0.212em"> 的诠释中显而易见。

[![原书图文，第 362 页](../../scans/p0387/b003.png)](../../scans/p0387/b003.png)

沿曲线对 t 求导。读者不难通过计算验证，曲率的表达式 κ = (ẋÿ − ẍẏ)(ẋ² + ẏ²)<sup>−3/2</sup> 同样是不变的。当然，这一点也直接来自如下事实：切线与 ξ 轴及 x 轴所成的角只相差一个常数 γ，所以 <img class="inline-scan" src="../notation/p0387/m008.png" alt="原书行内记号" width="354" height="85" style="width:4.165em;height:auto;vertical-align:-0.240em"> 不会改变。

图 4.25　点 <img class="inline-scan" src="../notation/p0387/m003.png" alt="原书行内记号" width="49" height="51" style="width:0.676em;height:auto;vertical-align:-0.019em"> 从位置 <img class="inline-scan" src="../notation/p0387/m004.png" alt="原书行内记号" width="155" height="66" style="width:2.138em;height:auto;vertical-align:-0.185em"> 移到位置 (ξ, η)。

方程 <img class="inline-scan" src="../notation/p0387/m009.png" alt="原书行内记号" width="136" height="82" style="width:1.600em;height:auto;vertical-align:-0.240em"> 将坐标 <img class="inline-scan" src="../../scans/p0387/i009.png" alt="原书行内记号" width="136" height="56" style="width:1.600em;height:auto;vertical-align:-0.165em"> 与坐标 <img class="inline-scan" src="../../scans/p0387/i010.png" alt="原书行内记号" width="133" height="81" style="width:1.565em;height:auto;vertical-align:-0.224em"> 联系起来，常被解释为描述一个位移。在此解释中，点 <img class="inline-scan" src="../../scans/p0387/i011.png" alt="原书行内记号" width="54" height="59" style="width:0.635em;height:auto;vertical-align:0.000em"> 被平移，而非坐标轴（图 <img class="inline-scan" src="../../scans/p0387/i012.png" alt="原书行内记号" width="190" height="77" style="width:2.235em;height:auto;vertical-align:-0.176em">）。仅使用一个坐标系。具有该点的

[![原书图文，第 362 页](../../scans/p0387/b004.png)](../../scans/p0387/b004.png)

¹ 在某些物理应用中，t 代表时间，两个坐标系的相对位置也随时间而变。设 x、y 为质点在静止坐标系中的坐标，ξ、η 为同一质点相对于运动坐标系的坐标，例如相对于固定于运动着的地球上的坐标轴。函数 x(t)、y(t) 描述质点的轨迹。

[![原书图文，第 362 页](../../scans/p0387/b005.png)](../../scans/p0387/b005.png)

对于粒子而言，相对于静止观察者的视角，而 <img class="inline-scan" src="../notation/p0387/expr-442badf9c1de4f.png" alt="原书行内公式" width="256" height="68" style="width:3.531em;height:auto;vertical-align:-0.198em"> 则描述了相对于运动观察者的路径。连接 <img class="inline-scan" src="../notation/p0387/expr-634b968cb9e9ff.png" alt="原书行内公式" width="117" height="63" style="width:1.614em;height:auto;vertical-align:-0.171em"> 与 <img class="inline-scan" src="../notation/p0387/expr-7a96a272f0291f.png" alt="原书行内公式" width="115" height="80" style="width:1.586em;height:auto;vertical-align:-0.213em"> 的公式还必须包含由 <img class="inline-scan" src="../notation/p0387/m011.png" alt="原书行内记号" width="130" height="64" style="width:1.793em;height:auto;vertical-align:-0.156em"> 和 <img class="inline-scan" src="../notation/p0387/m012.png" alt="原书行内记号" width="55" height="53" style="width:0.759em;height:auto;vertical-align:-0.211em"> 的微分所产生的显然项。

<a id="page-388"></a>

## 第 363 页

[原始扫描页](../../scans/p0388.png)

该坐标系中坐标为 <img class="inline-scan" src="../notation/p0388/m001.png" alt="原书行内记号" width="182" height="84" style="width:2.277em;height:auto;vertical-align:-0.255em"> 的点被映射到同一坐标系中坐标为 <img class="inline-scan" src="../notation/p0388/m002.png" alt="原书行内记号" width="88" height="79" style="width:1.105em;height:auto;vertical-align:-0.231em"> 的点。长度或曲线曲率的不变性意味着，当整条曲线经历刚体运动时，这些量保持不变。

<img class="inline-scan" src="../../scans/p0388/i003.png" alt="原书行内记号" width="106" height="78" style="width:1.285em;height:auto;vertical-align:-0.206em"> 匀动在狭义相对论中 <img class="inline-scan" src="../notation/p0388/m003.png" alt="原书行内记号" width="86" height="79" style="width:1.042em;height:auto;vertical-align:-0.198em"> 相对论 正如 [第 234 页](chapter-03.md#page-259) 所指出的那样，三角函数与双曲函数之间存在深远类比，其几何对应物在于椭圆与双曲线性质之间的对应关系。当我们能够定义虚数自变量的三角函数，并验证如下时，这种关系将变得清晰：

[![原书图文，第 363 页](../../scans/p0388/b001.png)](../../scans/p0388/b001.png)

<img class="inline-scan" src="../notation/p0388/m004.png" alt="原书行内记号" width="1125" height="75" style="width:14.362em;height:auto;vertical-align:-0.197em"> 在第 <img class="inline-scan" src="../notation/p0388/m005.png" alt="原书行内记号" width="153" height="59" style="width:1.953em;height:auto;vertical-align:-0.031em"> 节中，作为这一类比的应用，我们考虑平面的“双曲旋转”，这些旋转可以等同于爱因斯坦狭义相对论中线段的 <img class="inline-scan" src="../../scans/p0388/i006.png" alt="原书行内记号" width="775" height="79" style="width:9.894em;height:auto;vertical-align:-0.294em">。

我们在 <img class="inline-scan" src="../../scans/p0388/i007.png" alt="原书行内记号" width="431" height="79" style="width:5.502em;height:auto;vertical-align:-0.306em"> 中看到，绕坐标轴旋转一个角度 <img class="inline-scan" src="../../scans/p0388/i008.png" alt="原书行内记号" width="40" height="49" style="width:0.511em;height:auto;vertical-align:-0.153em"> 且保持原点固定的变换，可由方程组描述：

[![原书图文，第 363 页](../../scans/p0388/b002.png)](../../scans/p0388/b002.png)

连接第一系统中点 <img class="inline-scan" src="../../scans/p0388/i010.png" alt="原书行内记号" width="53" height="54" style="width:0.677em;height:auto;vertical-align:-0.026em"> 的坐标 <img class="inline-scan" src="../../scans/p0388/i009.png" alt="原书行内记号" width="118" height="51" style="width:1.506em;height:auto;vertical-align:-0.166em"> 与其在第二系统中的 <img class="inline-scan" src="../../scans/p0388/i011.png" alt="原书行内记号" width="102" height="41" style="width:1.302em;height:auto;vertical-align:-0.038em"> <img class="inline-scan" src="../../scans/p0388/i012.png" alt="原书行内记号" width="437" height="70" style="width:5.579em;height:auto;vertical-align:-0.166em">。<img class="inline-scan" src="../../scans/p0388/i013.png" alt="原书行内记号" width="53" height="53" style="width:0.677em;height:auto;vertical-align:0.000em"> 到原点的距离在两个坐标系中均由同一表达式给出：

[![原书图文，第 363 页](../../scans/p0388/b003.png)](../../scans/p0388/b003.png)

这也立即可从变换方程得出，如果我们作

[![原书图文，第 363 页](../../scans/p0388/b004.png)](../../scans/p0388/b004.png)

利用恒等式 <img class="inline-scan" src="../notation/p0388/expr-aa829855bf3ef4.png" alt="原书行内公式" width="657" height="75" style="width:8.387em;height:auto;vertical-align:-0.158em">。现在考虑系数为双曲函数而非三角函数的类似变换：

[![原书图文，第 363 页](../../scans/p0388/b005.png)](../../scans/p0388/b005.png)

这些公式可以通过取旋转角为 y 且 <img class="inline-scan" src="../notation/p0388/m006.png" alt="原书行内记号" width="665" height="72" style="width:8.489em;height:auto;vertical-align:-0.183em"> 为纯虚数的公式 <img class="inline-scan" src="../../scans/p0388/i014.png" alt="原书行内记号" width="163" height="73" style="width:2.081em;height:auto;vertical-align:-0.191em"> 获得：

[![原书图文，第 363 页](../../scans/p0388/b006.png)](../../scans/p0388/b006.png)

我们注意到，对于实数 <img class="inline-scan" src="../../scans/p0388/i015.png" alt="原书行内记号" width="36" height="33" style="width:0.460em;height:auto;vertical-align:0.051em">（这意味着在原解释中旋转角 <img class="inline-scan" src="../../scans/p0388/i016.png" alt="原书行内记号" width="37" height="48" style="width:0.472em;height:auto;vertical-align:-0.140em"> 为虚数），公式 <img class="inline-scan" src="../notation/p0388/m007.png" alt="原书行内记号" width="126" height="74" style="width:1.609em;height:auto;vertical-align:-0.221em"> 将 <img class="inline-scan" src="../notation/p0388/m008.png" alt="原书行内记号" width="35" height="62" style="width:0.447em;height:auto;vertical-align:-0.106em"> 和 <img class="inline-scan" src="../notation/p0388/m009.png" alt="原书行内记号" width="35" height="32" style="width:0.447em;height:auto;vertical-align:0.047em"> 定义为 <img class="inline-scan" src="../notation/p0388/m010.png" alt="原书行内记号" width="42" height="38" style="width:0.536em;height:auto;vertical-align:0.034em"> 和 <img class="inline-scan" src="../notation/p0388/m011.png" alt="原书行内记号" width="41" height="48" style="width:0.523em;height:auto;vertical-align:-0.030em"> 的实线性函数。这些函数具有如下特殊性质：

[![原书图文，第 363 页](../../scans/p0388/b007.png)](../../scans/p0388/b007.png)

作为恒等式 <img class="inline-scan" src="../notation/p0388/m012.png" alt="原书行内记号" width="740" height="65" style="width:9.447em;height:auto;vertical-align:-0.055em"> 的结果（当然，这也源于观察 <img class="inline-scan" src="../notation/p0388/m013.png" alt="原书行内记号" width="595" height="75" style="width:7.596em;height:auto;vertical-align:-0.170em"> 是 <img class="inline-scan" src="../../scans/p0388/i022.png" alt="原书行内记号" width="342" height="79" style="width:4.366em;height:auto;vertical-align:-0.294em"> 中到原点的距离的平方。我们现在将 <img class="inline-scan" src="../../scans/p0388/i023.png" alt="原书行内记号" width="23" height="46" style="width:0.294em;height:auto;vertical-align:-0.038em"> 解释为时间，

<a id="page-389"></a>

## 第 364 页

[原始扫描页](../../scans/p0389.png)

<img class="inline-scan" src="../../scans/p0389/i001.png" alt="原书行内记号" width="40" height="35" style="width:0.516em;height:auto;vertical-align:0.013em"> 作为描述直线上一点位置的单维空间坐标，即，在一条直线上。任何事件都在某一点、某一时刻发生。这两条信息由两个数 <img class="inline-scan" src="../../scans/p0389/i003.png" alt="原书行内记号" width="108" height="56" style="width:1.394em;height:auto;vertical-align:-0.155em"> 给出，分别表示点相对于原点 <img class="inline-scan" src="../notation/p0389/m001.png" alt="原书行内记号" width="54" height="56" style="width:0.697em;height:auto;vertical-align:-0.017em"> 的（有符号）距离 <img class="inline-scan" src="../../scans/p0389/i004.png" alt="原书行内记号" width="39" height="35" style="width:0.503em;height:auto;vertical-align:0.052em"> 以及从时刻 <img class="inline-scan" src="../notation/p0389/m003.png" alt="原书行内记号" width="57" height="57" style="width:0.735em;height:auto;vertical-align:-0.030em"> 起经过的时间 <img class="inline-scan" src="../notation/p0389/m002.png" alt="原书行内记号" width="24" height="46" style="width:0.310em;height:auto;vertical-align:-0.017em">。在相对论理论中，我们采取如下观点：所测得的该距离和经过时间的值依赖于观察者所使用的参考系，即在时空连续统中的特殊坐标系。由公式 <img class="inline-scan" src="../notation/p0389/m005.png" alt="原书行内记号" width="125" height="73" style="width:1.613em;height:auto;vertical-align:-0.211em"> 得到的量 <img class="inline-scan" src="../notation/p0389/m004.png" alt="原书行内记号" width="114" height="67" style="width:1.471em;height:auto;vertical-align:-0.172em"> 将在另一个参考系中描述同一事件，在该参考系中距离和时间间隔的长度可以具有不同的值。在从一个参考系过渡到另一个参考系（称为“洛伦兹变换”）时保持不变的那个量是

[![原书图文，第 364 页](../../scans/p0389/b001.png)](../../scans/p0389/b001.png)

该事件相对于原点的“时空距离”。对于采用第二套坐标系的观察者，<img class="inline-scan" src="../../scans/p0389/i014.png" alt="原书行内记号" width="32" height="60" style="width:0.413em;height:auto;vertical-align:-0.077em"> 表示从原点起测的空间距离 <img class="inline-scan" src="../notation/p0389/m006.png" alt="原书行内记号" width="205" height="62" style="width:2.645em;height:auto;vertical-align:-0.108em"> 该原点是一个满足下列条件的点：

[![原书图文，第 364 页](../../scans/p0389/b002.png)](../../scans/p0389/b002.png)

在 <img class="inline-scan" src="../notation/p0389/expr-f530d70bbee8a1.png" alt="原书行内公式" width="208" height="59" style="width:3.566em;height:auto;vertical-align:-0.057em"> 处，在 <img class="inline-scan" src="../notation/p0389/expr-a653d25013c19e.png" alt="原书行内公式" width="264" height="58" style="width:4.526em;height:auto;vertical-align:-0.040em"> 处，或 <a class="formula-context" data-focus="0.60225,0.35935,0.64853,1.00000" href="../../scans/p0389/b002.png" aria-label="在原书图中定位此式">见原式</a> 在 <img class="inline-scan" src="../notation/p0389/m007.png" alt="原书行内记号" width="353" height="75" style="width:4.555em;height:auto;vertical-align:-0.212em"> 处。因此，第二系统的原点是一个点，在第一系统中它看起来以相对于第一系统原点的均匀速度 <img class="inline-scan" src="../notation/p0389/m008.png" alt="原书行内记号" width="576" height="75" style="width:7.432em;height:auto;vertical-align:-0.224em"> 运动。因此，洛伦兹变换给出了两个以恒定速度 <img class="inline-scan" src="../../scans/p0389/i021.png" alt="原书行内记号" width="31" height="37" style="width:0.400em;height:auto;vertical-align:-0.013em"> 相对彼此运动的参考系中观测者所测得的距离和时间的值之间的关系。这里

[![原书图文，第 364 页](../../scans/p0389/b003.png)](../../scans/p0389/b003.png)

必然介于 <img class="inline-scan" src="../notation/p0389/m009.png" alt="原书行内记号" width="90" height="55" style="width:1.161em;height:auto;vertical-align:-0.005em"> 与 <img class="inline-scan" src="../notation/p0389/m010.png" alt="原书行内记号" width="90" height="62" style="width:1.161em;height:auto;vertical-align:-0.083em"> 之间，因此我们被限制在两个系统的相对速度数值小于 <img class="inline-scan" src="../../scans/p0389/i023.png" alt="原书行内记号" width="47" height="54" style="width:0.606em;height:auto;vertical-align:-0.026em"> 的情况。此处数值 <img class="inline-scan" src="../../scans/p0389/i024.png" alt="原书行内记号" width="21" height="53" style="width:0.271em;height:auto;vertical-align:-0.013em"> 在单位选取适当时代表光速 <img class="inline-scan" src="../../scans/p0389/i025.png" alt="原书行内记号" width="31" height="37" style="width:0.400em;height:auto;vertical-align:0.000em">，即任何物质或信号的速度 <img class="inline-scan" src="../../scans/p0389/i026.png" alt="原书行内记号" width="48" height="37" style="width:0.619em;height:auto;vertical-align:0.000em"> 均无法超越。对于常数 <img class="inline-scan" src="../../scans/p0389/i027.png" alt="原书行内记号" width="35" height="37" style="width:0.452em;height:auto;vertical-align:-0.013em">，方程 <img class="inline-scan" src="../../scans/p0389/i028.png" alt="原书行内记号" width="218" height="45" style="width:2.813em;height:auto;vertical-align:-0.026em"> 对应于这样一个点：它在第一套坐标系中以速度 <img class="inline-scan" src="../../scans/p0389/i029.png" alt="原书行内记号" width="54" height="48" style="width:0.697em;height:auto;vertical-align:-0.155em"> 运动，起始于 <img class="inline-scan" src="../../scans/p0389/i030.png" alt="原书行内记号" width="194" height="55" style="width:2.503em;height:auto;vertical-align:-0.013em">，时刻为 <img class="inline-scan" src="../notation/p0389/m011.png" alt="原书行内记号" width="194" height="57" style="width:2.503em;height:auto;vertical-align:-0.031em">。在第二套坐标系中，该点的速度为

[![原书图文，第 364 页](../../scans/p0389/b004.png)](../../scans/p0389/b004.png)

这一结果在爱因斯坦的狭义相对论中成立，与我们在经典力学中所获得的结论不同，在经典力学中，点的速度 <img class="inline-scan" src="../../scans/p0389/i032.png" alt="原书行内记号" width="48" height="34" style="width:0.619em;height:auto;vertical-align:0.026em"> 为

[![原书图文，第 364 页](../../scans/p0389/b005.png)](../../scans/p0389/b005.png)

相对于以速度 <img class="inline-scan" src="../notation/p0389/m012.png" alt="原书行内记号" width="33" height="38" style="width:0.426em;height:auto;vertical-align:-0.004em"> 运动的坐标系，其值将简单地由 <img class="inline-scan" src="../notation/p0389/m013.png" alt="原书行内记号" width="139" height="36" style="width:1.794em;height:auto;vertical-align:0.034em"> <img class="inline-scan" src="../notation/p0389/m014.png" alt="原书行内记号" width="211" height="40" style="width:2.877em;height:auto;vertical-align:-0.019em"> 给出。相对论公式表明，当 <img class="inline-scan" src="../notation/p0389/m015.png" alt="原书行内记号" width="205" height="39" style="width:2.795em;height:auto;vertical-align:-0.006em"> 且 <img class="inline-scan" src="../notation/p0389/m016.png" alt="原书行内记号" width="258" height="60" style="width:3.518em;height:auto;vertical-align:-0.060em"> 或 <img class="inline-scan" src="../notation/p0389/m017.png" alt="原书行内记号" width="158" height="68" style="width:2.155em;height:auto;vertical-align:-0.156em"> 时，这对应于著名的 <img class="inline-scan" src="../notation/p0389/m018.png" alt="原书行内记号" width="600" height="79" style="width:7.742em;height:auto;vertical-align:-0.289em"> 实验所提示的事实，即光速对于以不同速度运动的观察者来说是相同的。

<a id="page-390"></a>

## 第 365 页

[原始扫描页](../../scans/p0390.png)

<img class="inline-scan" src="../../scans/p0390/i001.png" alt="原书行内记号" width="66" height="61" style="width:0.808em;height:auto;vertical-align:-0.024em"> 表示封闭曲线内面积的积分 在 <img class="inline-scan" src="../../scans/p0390/i002.png" alt="原书行内记号" width="39" height="59" style="width:0.463em;height:auto;vertical-align:-0.012em"> 章中，积分的概念是通过对“曲线下的面积”这一参照而提出的，即指具有特殊形状的条带的面积。将概念专门化为曲线下的面积尚不完全令人满意，因为实际上最常遇到的面积是封闭曲线 <img class="inline-scan" src="../../scans/p0390/i003.png" alt="原书行内记号" width="73" height="71" style="width:0.867em;height:auto;vertical-align:-0.154em"> 内部的区域面积，且其形状比条带更为一般。

[![原书图文，第 365 页](../../scans/p0390/b001.png)](../../scans/p0390/b001.png)

其面积可由形如 <a class="formula-context" data-focus="0.84091,0.24567,0.98505,0.75067" href="../../scans/p0390/b001.png" aria-label="在原书图中定位此式">见原式</a> 的积分表示。基本公式 我们将推导一个优美的、适用于由参数方程 <img class="inline-scan" src="../../scans/p0390/i004.png" alt="原书行内记号" width="55" height="60" style="width:0.653em;height:auto;vertical-align:-0.012em"> 给出的封闭曲线所围成面积的通式，通过将面积分割为若干狭长条区域，由 <img class="inline-scan" src="../../scans/p0390/i005.png" alt="原书行内记号" width="145" height="61" style="width:1.723em;height:auto;vertical-align:-0.012em"> 完成这一过程。这种表示法将独立于参数表示法，并且同样独立于坐标系。此外，它将依据边界 <img class="inline-scan" src="../../scans/p0390/i006.png" alt="原书行内记号" width="82" height="71" style="width:0.974em;height:auto;vertical-align:-0.166em"> 所赋予的方向，表达曲线内部的有向面积；即，它将赋予简单闭曲线 <img class="inline-scan" src="../../scans/p0390/i007.png" alt="原书行内记号" width="56" height="60" style="width:0.665em;height:auto;vertical-align:-0.024em"> 内部的一个面积以负号或正号，这取决于边界曲线的方向是顺时针还是逆时针。

[![原书图文，第 365 页](../../scans/p0390/b002.png)](../../scans/p0390/b002.png)

设简单有向闭曲线 C 的方程为 x = x(t)、y = y(t)，其中 t 在区间 α ≤ t ≤ β 中变动，t 增大的方向确定了 C 的方向。我们假定 x 和 y

[![原书图文，第 365 页](../../scans/p0390/b003.png)](../../scans/p0390/b003.png)

它们是 <img class="inline-scan" src="../notation/p0390/expr-1f0d30e0044240.png" alt="原书行内公式" width="25" height="51" style="width:0.297em;height:auto;vertical-align:-0.029em"> 的连续函数（在 <img class="inline-scan" src="../notation/p0390/expr-a247c398164960.png" alt="原书行内公式" width="198" height="51" style="width:2.352em;height:auto;vertical-align:-0.017em"> 和 <img class="inline-scan" src="../notation/p0390/expr-39563af2bc7eeb.png" alt="原书行内公式" width="222" height="83" style="width:2.638em;height:auto;vertical-align:-0.219em"> 处取值相同），且其一阶导数 <img class="inline-scan" src="../notation/p0390/m009.png" alt="原书行内记号" width="42" height="57" style="width:0.499em;height:auto;vertical-align:-0.016em"> 若连续，则可能在 <img class="inline-scan" src="../../scans/p0390/i018.png" alt="原书行内记号" width="57" height="61" style="width:0.677em;height:auto;vertical-align:-0.024em"> 有尖点时，仅允许存在有限个跳跃间断点。在这些假设下，我们将证明基本公式

[![原书图文，第 365 页](../../scans/p0390/b004.png)](../../scans/p0390/b004.png)

对于定向面积 <img class="inline-scan" src="../notation/p0390/m011.png" alt="原书行内记号" width="56" height="62" style="width:0.665em;height:auto;vertical-align:-0.016em"> 在 <img class="inline-scan" src="../notation/p0390/m012.png" alt="原书行内记号" width="74" height="61" style="width:0.879em;height:auto;vertical-align:-0.016em"> 内，公式中的三个积分表示是等价的。

[![原书图文，第 365 页](../../scans/p0390/b005.png)](../../scans/p0390/b005.png)

若对第一个式子进行分部积分并利用周期性条件 <img class="inline-scan" src="../notation/p0390/m013.png" alt="原书行内记号" width="896" height="87" style="width:10.646em;height:auto;vertical-align:-0.243em">，则结论直接成立；第三个更对称的表示式即为前两个的算术平均。

表达式 <img class="inline-scan" src="../../scans/p0390/i019.png" alt="原书行内记号" width="133" height="78" style="width:1.580em;height:auto;vertical-align:-0.202em"> 不依赖于平面中坐标系的选取。事实上，对称表达式

[![原书图文，第 365 页](../../scans/p0390/b006.png)](../../scans/p0390/b006.png)

<a id="page-391"></a>

## 第 366 页

[原始扫描页](../../scans/p0391.png)

清楚地表明，<img class="inline-scan" src="../../scans/p0391/i001.png" alt="原书行内记号" width="55" height="60" style="width:0.660em;height:auto;vertical-align:0.000em"> 的值不依赖于坐标系的选取。正如我们在 [第 361 页](chapter-04.md#page-386) 中所见，从一个 <img class="inline-scan" src="../notation/p0391/m001.png" alt="原书行内记号" width="348" height="78" style="width:4.176em;height:auto;vertical-align:-0.281em"> 变换到一个 <img class="inline-scan" src="../notation/p0391/m002.png" alt="原书行内记号" width="346" height="86" style="width:4.152em;height:auto;vertical-align:-0.281em"> 是通过如下形式的代换实现的：

[![原书图文，第 366 页](../../scans/p0391/b001.png)](../../scans/p0391/b001.png)

以常数 <img class="inline-scan" src="../notation/p0391/m003.png" alt="原书行内记号" width="234" height="83" style="width:2.808em;height:auto;vertical-align:-0.244em"> 计，对上述公式关于 <img class="inline-scan" src="../notation/p0391/m004.png" alt="原书行内记号" width="27" height="52" style="width:0.324em;height:auto;vertical-align:-0.028em"> 求导，可得，从而，

[![原书图文，第 366 页](../../scans/p0391/b002.png)](../../scans/p0391/b002.png)

因此，表达式 <img class="inline-scan" src="../notation/p0391/m005.png" alt="原书行内记号" width="298" height="77" style="width:3.576em;height:auto;vertical-align:-0.233em"> 关于绕的旋转是不变的。

[![原书图文，第 366 页](../../scans/p0391/b003.png)](../../scans/p0391/b003.png)

原点（即当 <img class="inline-scan" src="../notation/p0391/expr-ba45b2b658d787.png" alt="原书行内公式" width="422" height="80" style="width:5.064em;height:auto;vertical-align:-0.209em"> 时；即使 <img class="inline-scan" src="../notation/p0391/expr-b8fc53e96d70fc.png" alt="原书行内公式" width="44" height="45" style="width:0.528em;height:auto;vertical-align:-0.017em"> 或 <img class="inline-scan" src="../notation/p0391/expr-646c5c9a97952b.png" alt="原书行内公式" width="43" height="64" style="width:0.516em;height:auto;vertical-align:-0.017em"> 不消失，<img class="inline-scan" src="../../scans/p0391/i006.png" alt="原书行内记号" width="55" height="61" style="width:0.660em;height:auto;vertical-align:-0.024em"> 的积分值也不受影响，因为

[![原书图文，第 366 页](../../scans/p0391/b004.png)](../../scans/p0391/b004.png)

对于闭曲线 <img class="inline-scan" src="../../scans/p0391/i007.png" alt="原书行内记号" width="72" height="61" style="width:0.864em;height:auto;vertical-align:-0.012em">，基本公式 <img class="inline-scan" src="../../scans/p0391/i008.png" alt="原书行内记号" width="155" height="87" style="width:1.824em;height:auto;vertical-align:-0.306em"> 的证明 <img class="inline-scan" src="../../scans/p0391/i009.png" alt="原书行内记号" width="136" height="79" style="width:1.632em;height:auto;vertical-align:-0.216em"> 只需几步即可得出。

首先，设 <img class="inline-scan" src="../../scans/p0391/i010.png" alt="原书行内记号" width="58" height="60" style="width:0.696em;height:auto;vertical-align:-0.024em"> 为一条简单有向 <img class="inline-scan" src="../../scans/p0391/i011.png" alt="原书行内记号" width="108" height="44" style="width:1.296em;height:auto;vertical-align:-0.012em">，其起点为 <img class="inline-scan" src="../../scans/p0391/i012.png" alt="原书行内记号" width="81" height="77" style="width:0.972em;height:auto;vertical-align:-0.204em">，终点为

[![原书图文，第 366 页](../../scans/p0391/b005.png)](../../scans/p0391/b005.png)

点 <img class="inline-scan" src="../notation/p0391/m006.png" alt="原书行内记号" width="103" height="79" style="width:1.236em;height:auto;vertical-align:-0.209em"> 设 <img class="inline-scan" src="../notation/p0391/m007.png" alt="原书行内记号" width="630" height="83" style="width:7.560em;height:auto;vertical-align:-0.209em"> 为 <img class="inline-scan" src="../notation/p0391/m008.png" alt="原书行内记号" width="60" height="63" style="width:0.720em;height:auto;vertical-align:-0.005em"> 的任一参数表示，其中 <img class="inline-scan" src="../notation/p0391/m009.png" alt="原书行内记号" width="204" height="78" style="width:2.448em;height:auto;vertical-align:-0.221em"> 分别对应于 <img class="inline-scan" src="../notation/p0391/m010.png" alt="原书行内记号" width="325" height="71" style="width:3.900em;height:auto;vertical-align:-0.221em">（此处 to 可能大于或小于 <img class="inline-scan" src="../notation/p0391/m012.png" alt="原书行内记号" width="106" height="81" style="width:1.272em;height:auto;vertical-align:-0.221em">）那么，积分

[![原书图文，第 366 页](../../scans/p0391/b006.png)](../../scans/p0391/b006.png)

仅依赖于 <img class="inline-scan" src="../../scans/p0391/i016.png" alt="原书行内记号" width="59" height="61" style="width:0.708em;height:auto;vertical-align:-0.024em">，而不依赖于具体的参数表示。这是代入法则的显然推论；若引入新参数 <img class="inline-scan" src="../notation/p0391/m013.png" alt="原书行内记号" width="41" height="38" style="width:0.492em;height:auto;vertical-align:-0.005em"> 通过单调函数 <img class="inline-scan" src="../notation/p0391/m014.png" alt="原书行内记号" width="294" height="83" style="width:3.528em;height:auto;vertical-align:-0.233em">，其中 'To <img class="inline-scan" src="../notation/p0391/m015.png" alt="原书行内记号" width="66" height="28" style="width:0.792em;height:auto;vertical-align:0.115em"> <img class="inline-scan" src="../../scans/p0391/i021.png" alt="原书行内记号" width="557" height="84" style="width:6.684em;height:auto;vertical-align:-0.228em"> 对应的积分 <img class="inline-scan" src="../../scans/p0391/i022.png" alt="原书行内记号" width="80" height="65" style="width:0.960em;height:auto;vertical-align:0.024em">。

[![原书图文，第 366 页](../../scans/p0391/b007.png)](../../scans/p0391/b007.png)

<img class="inline-scan" src="../../scans/p0391/i023.png" alt="原书行内记号" width="19" height="30" style="width:0.259em;height:auto;vertical-align:0.245em"> 我们不仅假设 <img class="inline-scan" src="../../scans/p0391/i024.png" alt="原书行内记号" width="255" height="65" style="width:3.477em;height:auto;vertical-align:-0.191em">，而且假设 <img class="inline-scan" src="../../scans/p0391/i025.png" alt="原书行内记号" width="105" height="65" style="width:1.432em;height:auto;vertical-align:-0.177em"> 是连续函数，并且它们的导数也是连续的，除了可能有有限个

[![原书图文，第 366 页](../../scans/p0391/b008.png)](../../scans/p0391/b008.png)

<a id="page-392"></a>

## 第 367 页

[原始扫描页](../../scans/p0392.png)

[![原书图文，第 367 页](../../scans/p0392/b001.png)](../../scans/p0392/b001.png)

因此，从积分 <img class="inline-scan" src="../../scans/p0392/i001.png" alt="原书行内记号" width="56" height="59" style="width:0.652em;height:auto;vertical-align:-0.035em"> 的表达式中省略对任意特殊参数 <img class="inline-scan" src="../../scans/p0392/i002.png" alt="原书行内记号" width="25" height="49" style="width:0.291em;height:auto;vertical-align:-0.012em"> 的引用，并直接写作

[![原书图文，第 367 页](../../scans/p0392/b002.png)](../../scans/p0392/b002.png)

对于简单的定向 <img class="inline-scan" src="../../scans/p0392/i004.png" alt="原书行内记号" width="196" height="61" style="width:2.284em;height:auto;vertical-align:-0.023em">，<img class="inline-scan" src="../notation/p0392/m001.png" alt="原书行内记号" width="108" height="82" style="width:1.258em;height:auto;vertical-align:-0.238em"> 的计算需将 <img class="inline-scan" src="../../scans/p0392/i005.png" alt="原书行内记号" width="107" height="43" style="width:1.247em;height:auto;vertical-align:0.012em"> 参化于参数 <img class="inline-scan" src="../notation/p0392/m002.png" alt="原书行内记号" width="45" height="64" style="width:0.524em;height:auto;vertical-align:-0.156em">，利用 <img class="inline-scan" src="../notation/p0392/m003.png" alt="原书行内记号" width="549" height="85" style="width:6.396em;height:auto;vertical-align:-0.238em">，并以 <img class="inline-scan" src="../../scans/p0392/i008.png" alt="原书行内记号" width="57" height="62" style="width:0.664em;height:auto;vertical-align:-0.035em"> 端点对应的参数值为 <img class="inline-scan" src="../../scans/p0392/i007.png" alt="原书行内记号" width="438" height="84" style="width:5.103em;height:auto;vertical-align:-0.245em"> 的上下限，且顺序由 <img class="inline-scan" src="../../scans/p0392/i009.png" alt="原书行内记号" width="102" height="62" style="width:1.188em;height:auto;vertical-align:-0.047em"> 的定向决定。如果 <img class="inline-scan" src="../notation/p0392/m004.png" alt="原书行内记号" width="82" height="66" style="width:0.955em;height:auto;vertical-align:-0.005em"> 是由 <img class="inline-scan" src="../../scans/p0392/i011.png" alt="原书行内记号" width="58" height="60" style="width:0.676em;height:auto;vertical-align:-0.012em"> 改变其方向而得到的 <img class="inline-scan" src="../notation/p0392/m005.png" alt="原书行内记号" width="246" height="74" style="width:2.866em;height:auto;vertical-align:-0.145em">，即具有初始点 <img class="inline-scan" src="../../scans/p0392/i013.png" alt="原书行内记号" width="80" height="76" style="width:0.932em;height:auto;vertical-align:-0.198em"> 和终点 <img class="inline-scan" src="../../scans/p0392/i014.png" alt="原书行内记号" width="80" height="76" style="width:0.932em;height:auto;vertical-align:-0.198em"> 的 <img class="inline-scan" src="../notation/p0392/m006.png" alt="原书行内记号" width="109" height="47" style="width:1.270em;height:auto;vertical-align:-0.016em">，那么对于 <img class="inline-scan" src="../notation/p0392/m007.png" alt="原书行内记号" width="103" height="79" style="width:1.200em;height:auto;vertical-align:-0.191em">，我们使用相同的参数表示，

[![原书图文，第 367 页](../../scans/p0392/b003.png)](../../scans/p0392/b003.png)

因此，改变一个定向的<img class="inline-scan" src="../../scans/p0392/i015.png" alt="原书行内记号" width="205" height="60" style="width:2.388em;height:auto;vertical-align:-0.023em">改变符号的

[![原书图文，第 367 页](../../scans/p0392/b004.png)](../../scans/p0392/b004.png)

如果定向简单曲线 <img class="inline-scan" src="../../scans/p0392/i016.png" alt="原书行内记号" width="212" height="61" style="width:2.470em;height:auto;vertical-align:-0.023em"> 被分解为具有与 <img class="inline-scan" src="../../scans/p0392/i019.png" alt="原书行内记号" width="73" height="72" style="width:0.850em;height:auto;vertical-align:-0.151em"> 相同定向的定向子弧 <img class="inline-scan" src="../notation/p0392/m008.png" alt="原书行内记号" width="83" height="79" style="width:0.967em;height:auto;vertical-align:-0.203em">、<img class="inline-scan" src="../notation/p0392/m009.png" alt="原书行内记号" width="236" height="77" style="width:2.750em;height:auto;vertical-align:-0.191em">、<img class="inline-scan" src="../notation/p0392/m010.png" alt="原书行内记号" width="113" height="79" style="width:1.317em;height:auto;vertical-align:-0.214em">，那么显然有

[![原书图文，第 367 页](../../scans/p0392/b005.png)](../../scans/p0392/b005.png)

对于参数表示 <img class="inline-scan" src="../../scans/p0392/i020.png" alt="原书行内记号" width="56" height="60" style="width:0.652em;height:auto;vertical-align:-0.012em">，其中 <img class="inline-scan" src="../notation/p0392/m011.png" alt="原书行内记号" width="58" height="63" style="width:0.676em;height:auto;vertical-align:-0.039em"> 的定向为 <img class="inline-scan" src="../../scans/p0392/i022.png" alt="原书行内记号" width="43" height="62" style="width:0.501em;height:auto;vertical-align:-0.151em"> 增加的定向，这种分解对应于一个细分。

[![原书图文，第 367 页](../../scans/p0392/b006.png)](../../scans/p0392/b006.png)

参数区间 <img class="inline-scan" src="../notation/p0392/m012.png" alt="原书行内记号" width="392" height="78" style="width:4.567em;height:auto;vertical-align:-0.203em"> 的 <img class="inline-scan" src="../notation/p0392/m013.png" alt="原书行内记号" width="60" height="63" style="width:0.699em;height:auto;vertical-align:-0.016em"> 被分割为子区间 <img class="inline-scan" src="../notation/p0392/m014.png" alt="原书行内记号" width="407" height="77" style="width:4.742em;height:auto;vertical-align:-0.191em"> <img class="inline-scan" src="../notation/p0392/m015.png" alt="原书行内记号" width="540" height="76" style="width:6.291em;height:auto;vertical-align:-0.156em">、<img class="inline-scan" src="../notation/p0392/m016.png" alt="原书行内记号" width="470" height="77" style="width:5.476em;height:auto;vertical-align:-0.191em">，分别对应 <img class="inline-scan" src="../notation/p0392/m017.png" alt="原书行内记号" width="82" height="78" style="width:0.955em;height:auto;vertical-align:-0.180em">、……、<img class="inline-scan" src="../notation/p0392/m018.png" alt="原书行内记号" width="110" height="79" style="width:1.282em;height:auto;vertical-align:-0.191em">。因此，结论由积分的可加性得出。

积分的加法性 <img class="inline-scan" src="../../scans/p0392/i023.png" alt="原书行内记号" width="104" height="78" style="width:1.212em;height:auto;vertical-align:-0.245em"> 使得在 <img class="inline-scan" src="../../scans/p0392/i025.png" alt="原书行内记号" width="58" height="61" style="width:0.676em;height:auto;vertical-align:-0.035em"> 由若干光滑弧 <img class="inline-scan" src="../notation/p0392/m019.png" alt="原书行内记号" width="81" height="79" style="width:0.944em;height:auto;vertical-align:-0.226em">、<img class="inline-scan" src="../notation/p0392/m020.png" alt="原书行内记号" width="238" height="78" style="width:2.773em;height:auto;vertical-align:-0.191em"> 组成的情况下，计算 <img class="inline-scan" src="../../scans/p0392/i024.png" alt="原书行内记号" width="106" height="80" style="width:1.235em;height:auto;vertical-align:-0.233em"> 的值变得容易得多，其中每一弧均有其自身的参数表示。我们不必为整条曲线 <img class="inline-scan" src="../../scans/p0392/i028.png" alt="原书行内记号" width="74" height="72" style="width:0.862em;height:auto;vertical-align:-0.151em"> 人工构造一个公共的参数表示，而是分别计算每个 <img class="inline-scan" src="../../scans/p0392/i029.png" alt="原书行内记号" width="125" height="94" style="width:1.456em;height:auto;vertical-align:-0.408em"> 的参数表示，然后求和。此外，<img class="inline-scan" src="../../scans/p0392/i030.png" alt="原书行内记号" width="124" height="94" style="width:1.445em;height:auto;vertical-align:-0.396em"> 可以按任意顺序相加；我们只需确保所有的 <img class="inline-scan" src="../../scans/p0392/i031.png" alt="原书行内记号" width="79" height="80" style="width:0.920em;height:auto;vertical-align:-0.233em"> 与 <img class="inline-scan" src="../../scans/p0392/i032.png" alt="原书行内记号" width="72" height="62" style="width:0.839em;height:auto;vertical-align:-0.035em"> 具有相同的定向。

[![原书图文，第 367 页](../../scans/p0392/b007.png)](../../scans/p0392/b007.png)

闭曲线的基本线积分。现在我们可以对任意定向的简单闭曲线 <img class="inline-scan" src="../notation/p0392/m021.png" alt="原书行内记号" width="59" height="62" style="width:0.687em;height:auto;vertical-align:-0.016em"> 定义 <img class="inline-scan" src="../../scans/p0392/i033.png" alt="原书行内记号" width="103" height="79" style="width:1.200em;height:auto;vertical-align:-0.221em">：将 <img class="inline-scan" src="../../scans/p0392/i035.png" alt="原书行内记号" width="58" height="61" style="width:0.676em;height:auto;vertical-align:0.000em"> 分割为具有一致定向的简单弧段 <img class="inline-scan" src="../notation/p0392/m022.png" alt="原书行内记号" width="237" height="77" style="width:2.761em;height:auto;vertical-align:-0.203em"> 和 <img class="inline-scan" src="../notation/p0392/m023.png" alt="原书行内记号" width="92" height="79" style="width:1.072em;height:auto;vertical-align:-0.215em">。

[![原书图文，第 367 页](../../scans/p0392/b008.png)](../../scans/p0392/b008.png)

积分 <a class="formula-context" data-focus="0.18806,0.42757,0.24353,0.77859" href="../../scans/p0392/b008.png" aria-label="在原书图中定位此式">见原式</a> <a class="formula-context" data-focus="0.22059,0.42757,0.26774,0.77859" href="../../scans/p0392/b008.png" aria-label="在原书图中定位此式">见原式</a> 是广义线积分 <a class="formula-context" data-focus="0.82103,0.42757,0.98906,0.77859" href="../../scans/p0392/b008.png" aria-label="在原书图中定位此式">见原式</a> 的一个特例，后者将在第 <img class="inline-scan" src="../../scans/p0392/i037.png" alt="原书行内记号" width="71" height="51" style="width:0.991em;height:auto;vertical-align:-0.014em"> 卷中予以讨论。

<a id="page-393"></a>

## 第 368 页

[原始扫描页](../../scans/p0393.png)

具有 <img class="inline-scan" src="../../scans/p0393/i001.png" alt="原书行内记号" width="56" height="60" style="width:0.665em;height:auto;vertical-align:-0.012em"> 上的那个，并构成 <img class="inline-scan" src="../../scans/p0393/i002.png" alt="原书行内记号" width="171" height="96" style="width:2.032em;height:auto;vertical-align:-0.416em"> 的和。如果整个闭的

[![原书图文，第 368 页](../../scans/p0393/b001.png)](../../scans/p0393/b001.png)

曲线 <img class="inline-scan" src="../notation/p0393/expr-d875625267af37.png" alt="原书行内公式" width="59" height="62" style="width:0.701em;height:auto;vertical-align:-0.016em"> 在 <img class="inline-scan" src="../../scans/p0393/i003.png" alt="原书行内记号" width="384" height="81" style="width:4.562em;height:auto;vertical-align:-0.214em"> 时有参数表示 <img class="inline-scan" src="../notation/p0393/expr-ee71c8b268535f.png" alt="原书行内公式" width="668" height="80" style="width:7.937em;height:auto;vertical-align:-0.218em">，其中 <img class="inline-scan" src="../../scans/p0393/i004.png" alt="原书行内记号" width="23" height="50" style="width:0.273em;height:auto;vertical-align:-0.012em"> 增大的方向给出 <img class="inline-scan" src="../notation/p0393/m001.png" alt="原书行内记号" width="58" height="64" style="width:0.689em;height:auto;vertical-align:-0.051em"> 的定向，且

[![原书图文，第 368 页](../../scans/p0393/b002.png)](../../scans/p0393/b002.png)

当 <img class="inline-scan" src="../notation/p0393/m002.png" alt="原书行内记号" width="195" height="52" style="width:2.317em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0393/m003.png" alt="原书行内记号" width="194" height="84" style="width:2.305em;height:auto;vertical-align:-0.253em"> 对应于同一点时，<img class="inline-scan" src="../notation/p0393/m004.png" alt="原书行内记号" width="105" height="81" style="width:1.248em;height:auto;vertical-align:-0.253em"> 再次由

[![原书图文，第 368 页](../../scans/p0393/b003.png)](../../scans/p0393/b003.png)

同样地，我们可以对非简单定向曲线 <img class="inline-scan" src="../../scans/p0393/i006.png" alt="原书行内记号" width="103" height="79" style="width:1.224em;height:auto;vertical-align:-0.226em"> 通过分解为简单定向弧来定义 <img class="inline-scan" src="../notation/p0393/m005.png" alt="原书行内记号" width="59" height="62" style="width:0.701em;height:auto;vertical-align:-0.028em">，即使 <img class="inline-scan" src="../../scans/p0393/i008.png" alt="原书行内记号" width="58" height="60" style="width:0.689em;height:auto;vertical-align:-0.036em"> 由若干互不相交的部分组成，只要 <img class="inline-scan" src="../../scans/p0393/i009.png" alt="原书行内记号" width="58" height="60" style="width:0.689em;height:auto;vertical-align:-0.024em"> 的每一部分都有确定的方向。

基本积分作为面积。现在我们转向主要问题，即，我们识别表达式

[![原书图文，第 368 页](../../scans/p0393/b004.png)](../../scans/p0393/b004.png)

把闭曲线的 <img class="inline-scan" src="../notation/p0393/m006.png" alt="原书行内记号" width="104" height="80" style="width:1.236em;height:auto;vertical-align:-0.219em"> 与一个直观的几何量联系起来，这个量就是 C 所围的有向面积。

图 4.25(a)　一个“单元”的面积。

首先考虑一个由上方的一条 <img class="inline-scan" src="../notation/p0393/m009.png" alt="原书行内记号" width="227" height="77" style="width:2.697em;height:auto;vertical-align:-0.218em">：<img class="inline-scan" src="../notation/p0393/m010.png" alt="原书行内记号" width="310" height="84" style="width:3.683em;height:auto;vertical-align:-0.278em">（在 <img class="inline-scan" src="../notation/p0393/m011.png" alt="原书行内记号" width="403" height="78" style="width:4.788em;height:auto;vertical-align:-0.183em"> 之下），下方由一条 <img class="inline-scan" src="../notation/p0393/m012.png" alt="原书行内记号" width="595" height="85" style="width:7.069em;height:auto;vertical-align:-0.254em">（在 <img class="inline-scan" src="../notation/p0393/m013.png" alt="原书行内记号" width="403" height="77" style="width:4.788em;height:auto;vertical-align:-0.159em"> 之下），以及由 <img class="inline-scan" src="../notation/p0393/m014.png" alt="原书行内记号" width="209" height="44" style="width:2.483em;height:auto;vertical-align:0.019em"> 和 <img class="inline-scan" src="../notation/p0393/m015.png" alt="原书行内记号" width="207" height="63" style="width:2.459em;height:auto;vertical-align:0.019em"> 给出的线段 <img class="inline-scan" src="../../scans/p0393/i010.png" alt="原书行内记号" width="220" height="74" style="width:2.614em;height:auto;vertical-align:-0.154em"> 所围成的区域 <img class="inline-scan" src="../notation/p0393/m008.png" alt="原书行内记号" width="57" height="62" style="width:0.677em;height:auto;vertical-align:-0.051em">（见图 <img class="inline-scan" src="../notation/p0393/m016.png" alt="原书行内记号" width="233" height="78" style="width:2.768em;height:auto;vertical-align:-0.231em">）。此处 <img class="inline-scan" src="../notation/p0393/m017.png" alt="原书行内记号" width="82" height="76" style="width:0.974em;height:auto;vertical-align:-0.219em"> 和 <img class="inline-scan" src="../notation/p0393/m018.png" alt="原书行内记号" width="81" height="77" style="width:0.962em;height:auto;vertical-align:-0.219em"> 允许收缩为点。如果我们给

[![原书图文，第 368 页](../../scans/p0393/b005.png)](../../scans/p0393/b005.png)

<img class="inline-scan" src="../../scans/p0393/i014.png" alt="原书行内记号" width="21" height="31" style="width:0.296em;height:auto;vertical-align:0.282em"> 通过这种方式得到的 <img class="inline-scan" src="../../scans/p0393/i015.png" alt="原书行内记号" width="80" height="65" style="width:1.129em;height:auto;vertical-align:-0.226em"> 的值不依赖于我们将 <img class="inline-scan" src="../notation/p0393/m019.png" alt="原书行内记号" width="50" height="52" style="width:0.706em;height:auto;vertical-align:-0.048em"> 分割成简单弧的具体方式，这一点很容易得出：首先，<img class="inline-scan" src="../../scans/p0393/i020.png" alt="原书行内记号" width="47" height="50" style="width:0.664em;height:auto;vertical-align:0.000em"> 对于简单弧的加法性质表明，通过引入额外的分点来细化给定的分割，并不会改变 <img class="inline-scan" src="../../scans/p0393/i021.png" alt="原书行内记号" width="102" height="65" style="width:1.440em;height:auto;vertical-align:-0.198em"> 的结果；此外，任意两个剖分均可被一个剖分所代替，该剖分是前两者的细化，且 <img class="inline-scan" src="../notation/p0393/m020.png" alt="原书行内记号" width="98" height="66" style="width:1.384em;height:auto;vertical-align:-0.202em"> 的值不发生改变。

<a id="page-394"></a>

## 第 369 页

[原始扫描页](../../scans/p0394.png)

<img class="inline-scan" src="../../scans/p0394/i001.png" alt="原书行内记号" width="56" height="61" style="width:0.665em;height:auto;vertical-align:-0.059em"> 逆时针定向，<img class="inline-scan" src="../../scans/p0394/i002.png" alt="原书行内记号" width="219" height="75" style="width:2.602em;height:auto;vertical-align:-0.214em"> 将按 <img class="inline-scan" src="../../scans/p0394/i003.png" alt="原书行内记号" width="60" height="54" style="width:0.713em;height:auto;vertical-align:-0.178em"> 减小的方向描述，而 <img class="inline-scan" src="../../scans/p0394/i004.png" alt="原书行内记号" width="215" height="76" style="width:2.554em;height:auto;vertical-align:-0.202em"> 则按 <img class="inline-scan" src="../../scans/p0394/i005.png" alt="原书行内记号" width="61" height="41" style="width:0.725em;height:auto;vertical-align:-0.024em"> 增大的方向描述。在构造时

[![原书图文，第 369 页](../../scans/p0394/b001.png)](../../scans/p0394/b001.png)

<img class="inline-scan" src="../notation/p0394/expr-f2fa0c66ba86b4.png" alt="原书行内公式" width="105" height="79" style="width:1.248em;height:auto;vertical-align:-0.242em"> 作为四个 <img class="inline-scan" src="../notation/p0394/expr-da2a4d766044cc.png" alt="原书行内公式" width="124" height="95" style="width:1.473em;height:auto;vertical-align:-0.421em"> 部分之和，其中 <img class="inline-scan" src="../notation/p0394/expr-efecefdb336ecb.png" alt="原书行内公式" width="83" height="76" style="width:0.986em;height:auto;vertical-align:-0.183em"> 和 <img class="inline-scan" src="../notation/p0394/expr-d448660903cba0.png" alt="原书行内公式" width="81" height="76" style="width:0.962em;height:auto;vertical-align:-0.183em"> 沿其 <a class="formula-context" data-focus="0.93676,0.00000,0.95080,0.50277" href="../../scans/p0394/b001.png" aria-label="在原书图中定位此式">见原式</a> 为常数，由于 <img class="inline-scan" src="../notation/p0394/expr-0c6a04a1d0bb46.png" alt="原书行内公式" width="362" height="84" style="width:4.301em;height:auto;vertical-align:-0.230em"> 不产生贡献。使用 <img class="inline-scan" src="../notation/p0394/expr-fc80f8c970c0e6.png" alt="原书行内公式" width="43" height="41" style="width:0.511em;height:auto;vertical-align:0.020em"> 作为参数在弧 <img class="inline-scan" src="../notation/p0394/m001.png" alt="原书行内记号" width="82" height="78" style="width:0.974em;height:auto;vertical-align:-0.230em"> 和 <img class="inline-scan" src="../notation/p0394/m002.png" alt="原书行内记号" width="105" height="81" style="width:1.248em;height:auto;vertical-align:-0.265em"> 上，我们求得

[![原书图文，第 369 页](../../scans/p0394/b002.png)](../../scans/p0394/b002.png)

这显然就是区域 <img class="inline-scan" src="../notation/p0394/m003.png" alt="原书行内记号" width="78" height="75" style="width:0.927em;height:auto;vertical-align:-0.182em"> 的正面积，前提是 <img class="inline-scan" src="../notation/p0394/m004.png" alt="原书行内记号" width="58" height="62" style="width:0.689em;height:auto;vertical-align:-0.039em"> 完全位于 <i>x</i> 轴之上，即 <img class="inline-scan" src="../notation/p0394/m005.png" alt="原书行内记号" width="82" height="78" style="width:0.974em;height:auto;vertical-align:-0.218em"> 下方面积与 <img class="inline-scan" src="../notation/p0394/m006.png" alt="原书行内记号" width="102" height="77" style="width:1.212em;height:auto;vertical-align:-0.206em"> 下方面积之差。我们总能保证 <img class="inline-scan" src="../notation/p0394/m007.png" alt="原书行内记号" width="57" height="62" style="width:0.677em;height:auto;vertical-align:-0.039em"> 位于

[![原书图文，第 369 页](../../scans/p0394/b003.png)](../../scans/p0394/b003.png)

在轴上方，通过将 <img class="inline-scan" src="../notation/p0394/expr-ea051f172f3493.png" alt="原书行内公式" width="43" height="59" style="width:0.511em;height:auto;vertical-align:-0.206em"> 替换为 <img class="inline-scan" src="../notation/p0394/expr-ec84a40ef72b3c.png" alt="原书行内公式" width="206" height="71" style="width:2.448em;height:auto;vertical-align:-0.194em">，其中 <img class="inline-scan" src="../notation/p0394/expr-a87f582aeb71c7.png" alt="原书行内公式" width="56" height="55" style="width:0.665em;height:auto;vertical-align:-0.170em"> 为合适的常数，即在 <img class="inline-scan" src="../../scans/p0394/i011.png" alt="原书行内记号" width="399" height="77" style="width:4.741em;height:auto;vertical-align:-0.178em"> 方向进行平移，这并不改变面积。

[![原书图文，第 369 页](../../scans/p0394/b004.png)](../../scans/p0394/b004.png)

并且，对于如前所述的一个闭曲线 <img class="inline-scan" src="../../scans/p0394/i012.png" alt="原书行内记号" width="57" height="61" style="width:0.677em;height:auto;vertical-align:-0.024em">，它也不会影响 <a class="formula-context" data-focus="0.51771,0.25193,0.69432,0.75946" href="../../scans/p0394/b004.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0394/m008.png" alt="原书行内记号" width="148" height="78" style="width:1.758em;height:auto;vertical-align:-0.182em"> 的值。因此，对于具有上述类型、其边界 <img class="inline-scan" src="../../scans/p0394/i014.png" alt="原书行内记号" width="58" height="60" style="width:0.689em;height:auto;vertical-align:-0.012em"> 与平行于 <i>y</i> 轴的直线相交不超过两点的区域 <img class="inline-scan" src="../../scans/p0394/i013.png" alt="原书行内记号" width="55" height="61" style="width:0.653em;height:auto;vertical-align:-0.024em">，积分 <img class="inline-scan" src="../../scans/p0394/i016.png" alt="原书行内记号" width="104" height="79" style="width:1.236em;height:auto;vertical-align:-0.226em"> 表示面积：当 <img class="inline-scan" src="../notation/p0394/m009.png" alt="原书行内记号" width="59" height="62" style="width:0.701em;height:auto;vertical-align:-0.029em"> 取逆时针方向时为正，取顺时针方向时为负。对于由曲线 <img class="inline-scan" src="../../scans/p0394/i018.png" alt="原书行内记号" width="58" height="61" style="width:0.689em;height:auto;vertical-align:-0.036em"> 与平行于坐标轴的直线所围成的面积，我们得到相同的结果。

[![原书图文，第 369 页](../../scans/p0394/b005.png)](../../scans/p0394/b005.png)

<i>x</i> 轴至多有两个点；我们只需将 <img class="inline-scan" src="../notation/p0394/m011.png" alt="原书行内记号" width="106" height="80" style="width:1.259em;height:auto;vertical-align:-0.266em"> 写成 <a class="formula-context" data-focus="0.01162,0.36696,0.10039,0.62073" href="../../scans/p0394/b005.png" aria-label="在原书图中定位此式">见原式</a> 的形式，并在前述论证中交换 <a class="formula-context" data-focus="0.37330,0.36696,0.40759,0.62073" href="../../scans/p0394/b005.png" aria-label="在原书图中定位此式">见原式</a> 与 <img class="inline-scan" src="../notation/p0394/m012.png" alt="原书行内记号" width="46" height="59" style="width:0.547em;height:auto;vertical-align:-0.195em">。我们将上述两种类型之一的区域 <img class="inline-scan" src="../notation/p0394/m013.png" alt="原书行内记号" width="57" height="62" style="width:0.677em;height:auto;vertical-align:-0.040em"> 称为“胞”。当它们的边界曲线被赋予其中一种定向时，我们将称之为“定向胞”。

我们现在考虑一个区域 <img class="inline-scan" src="../../scans/p0394/i019.png" alt="原书行内记号" width="56" height="61" style="width:0.665em;height:auto;vertical-align:-0.036em">，其定向边界为 <img class="inline-scan" src="../notation/p0394/m014.png" alt="原书行内记号" width="75" height="74" style="width:0.891em;height:auto;vertical-align:-0.194em">，该边界由若干简单胞腔 <img class="inline-scan" src="../notation/p0394/m015.png" alt="原书行内记号" width="216" height="78" style="width:2.566em;height:auto;vertical-align:-0.231em">、<img class="inline-scan" src="../notation/p0394/m016.png" alt="原书行内记号" width="272" height="79" style="width:3.232em;height:auto;vertical-align:-0.242em"> 组成，其边界分别为 <img class="inline-scan" src="../notation/p0394/m017.png" alt="原书行内记号" width="81" height="77" style="width:0.962em;height:auto;vertical-align:-0.207em">、<img class="inline-scan" src="../notation/p0394/m018.png" alt="原书行内记号" width="105" height="16" style="width:1.248em;height:auto;vertical-align:-0.029em">、<img class="inline-scan" src="../notation/p0394/m019.png" alt="原书行内记号" width="90" height="79" style="width:1.069em;height:auto;vertical-align:-0.219em">；假定所有这些胞腔具有相同的定向，例如逆时针方向。因此，如图 <img class="inline-scan" src="../../scans/p0394/i023.png" alt="原书行内记号" width="168" height="74" style="width:1.996em;height:auto;vertical-align:-0.154em"> 所示，相邻两个单元格的边界部分，若被视为其中一个相邻单元格的边界弧，则按一种方式描述；若被视为另一个相邻单元格的边界弧，则按另一种方式描述。因此，若我们将积分 <a class="formula-context" data-focus="0.70383,0.16683,0.93496,0.51036" href="../../scans/p0394/b006.png" aria-label="在原书图中定位此式">见原式</a> 相加，则

[![原书图文，第 369 页](../../scans/p0394/b006.png)](../../scans/p0394/b006.png)

不同的胞，所有内部胞界的贡献相互抵消，我们得到

[![原书图文，第 369 页](../../scans/p0394/b007.png)](../../scans/p0394/b007.png)

其中 <img class="inline-scan" src="../notation/p0394/m020.png" alt="原书行内记号" width="139" height="77" style="width:1.651em;height:auto;vertical-align:-0.016em"> 为总区域 <img class="inline-scan" src="../../scans/p0394/i025.png" alt="原书行内记号" width="74" height="61" style="width:0.879em;height:auto;vertical-align:-0.024em"> 的定向面积。

<a id="page-395"></a>

## 第 370 页

[原始扫描页](../../scans/p0395.png)

因此，对于所有可分解为简单区域的闭域，公式 <img class="inline-scan" src="../../scans/p0395/i001.png" alt="原书行内记号" width="133" height="79" style="width:1.550em;height:auto;vertical-align:-0.210em"> 关于定向区域 <img class="inline-scan" src="../../scans/p0395/i002.png" alt="原书行内记号" width="57" height="60" style="width:0.664em;height:auto;vertical-align:-0.012em"> 的面积 <img class="inline-scan" src="../notation/p0395/m001.png" alt="原书行内记号" width="59" height="64" style="width:0.687em;height:auto;vertical-align:-0.039em"> 的定理得证，例如，通过作平行于坐标轴的平行线。

[![原书图文，第 370 页](../../scans/p0395/b001.png)](../../scans/p0395/b001.png)

对于我们将遇到的所有区域，这一假设显然成立，例如多边形区域。

图 4.26　把有向区域分解为有向单元。

补充说明：最后，可以指出，面积公式的适用性同样适用于多连通区域，例如环形区域，这类区域可分解为有限个简单区域。在此意义上，所有边界曲线必须一致地描述，使得区域 <img class="inline-scan" src="../../scans/p0395/i005.png" alt="原书行内记号" width="56" height="59" style="width:0.652em;height:auto;vertical-align:0.000em"> 的内部始终位于“左侧”或始终位于“右侧”。

公式 <img class="inline-scan" src="../../scans/p0395/i006.png" alt="原书行内记号" width="54" height="60" style="width:0.629em;height:auto;vertical-align:-0.023em"> 即使在 <img class="inline-scan" src="../../scans/p0395/i007.png" alt="原书行内记号" width="58" height="60" style="width:0.676em;height:auto;vertical-align:0.000em"> 不是简单曲线，而是允许自相交并将平面划分为多于两个区域的情况下，依然具有意义。在这种情况下，我们可以将该公式作为指导，将 <img class="inline-scan" src="../../scans/p0395/i008.png" alt="原书行内记号" width="73" height="62" style="width:0.850em;height:auto;vertical-align:0.012em"> 所围成的平面上各连通部分的定向面积，以适当的加法组合形式来解释面积。我们将对此问题在本章附录 <img class="inline-scan" src="../../scans/p0395/i009.png" alt="原书行内记号" width="62" height="61" style="width:0.722em;height:auto;vertical-align:-0.012em"> 中进行讨论。

举例。例如，我们可以求出由曲线所围成的面积。

[![原书图文，第 370 页](../../scans/p0395/b002.png)](../../scans/p0395/b002.png)

椭圆 <img class="inline-scan" src="../notation/p0395/expr-a983b191b5b7eb.png" alt="原书行内公式" width="636" height="85" style="width:7.410em;height:auto;vertical-align:-0.249em"> 采用逆时针方向

<a id="page-396"></a>

## 第 371 页

[原始扫描页](../../scans/p0396.png)

对于椭圆，我们从参数表示式中得出

[![原书图文，第 371 页](../../scans/p0396/b001.png)](../../scans/p0396/b001.png)

对于 <img class="inline-scan" src="../notation/p0396/m001.png" alt="原书行内记号" width="415" height="77" style="width:4.980em;height:auto;vertical-align:-0.160em">，极坐标下的面积。在极坐标中表示面积时，若半径为 r 且 <img class="inline-scan" src="../notation/p0396/m002.png" alt="原书行内记号" width="60" height="78" style="width:0.720em;height:auto;vertical-align:-0.173em">，我们首先考虑由曲线段 <img class="inline-scan" src="../notation/p0396/m003.png" alt="原书行内记号" width="292" height="83" style="width:3.504em;height:auto;vertical-align:-0.221em"> 以及半径 <img class="inline-scan" src="../notation/p0396/m004.png" alt="原书行内记号" width="210" height="66" style="width:2.520em;height:auto;vertical-align:-0.017em"> 和 <img class="inline-scan" src="../notation/p0396/m005.png" alt="原书行内记号" width="228" height="84" style="width:2.736em;height:auto;vertical-align:-0.233em"> 所围成的区域 <img class="inline-scan" src="../../scans/p0396/i002.png" alt="原书行内记号" width="55" height="60" style="width:0.660em;height:auto;vertical-align:0.000em"> 的面积。我们假设

[![原书图文，第 371 页](../../scans/p0396/b002.png)](../../scans/p0396/b002.png)

<img class="inline-scan" src="../notation/p0396/expr-839b73af3dad43.png" alt="原书行内公式" width="215" height="83" style="width:2.580em;height:auto;vertical-align:-0.245em"> 且 0 可作为沿曲线的参数（即不同点具有不同的极角）。我们对于 <img class="inline-scan" src="../notation/p0396/m006.png" alt="原书行内记号" width="55" height="62" style="width:0.660em;height:auto;vertical-align:-0.005em"> 使用表达式

[![原书图文，第 371 页](../../scans/p0396/b003.png)](../../scans/p0396/b003.png)

因此，它必须扩展到边界的弯曲部分以及两条半径上。在半径 <img class="inline-scan" src="../notation/p0396/m007.png" alt="原书行内记号" width="211" height="65" style="width:2.532em;height:auto;vertical-align:-0.029em"> 和 <img class="inline-scan" src="../notation/p0396/m008.png" alt="原书行内记号" width="212" height="83" style="width:2.544em;height:auto;vertical-align:-0.245em"> 上，我们可以使用 <img class="inline-scan" src="../notation/p0396/m009.png" alt="原书行内记号" width="36" height="44" style="width:0.432em;height:auto;vertical-align:-0.005em"> 作为

[![原书图文，第 371 页](../../scans/p0396/b004.png)](../../scans/p0396/b004.png)

由 <img class="inline-scan" src="../notation/p0396/expr-748c9546f5b1af.png" alt="原书行内公式" width="863" height="81" style="width:10.356em;height:auto;vertical-align:-0.209em"> 和 <a class="formula-context" data-focus="0.80718,0.00879,0.85857,0.50879" href="../../scans/p0396/b004.png" aria-label="在原书图中定位此式">见原式</a> 求出常数，从而得到 <img class="inline-scan" src="../notation/p0396/m010.png" alt="原书行内记号" width="762" height="81" style="width:9.144em;height:auto;vertical-align:-0.221em">，进而得到 <img class="inline-scan" src="../notation/p0396/m011.png" alt="原书行内记号" width="481" height="79" style="width:5.772em;height:auto;vertical-align:-0.209em">；在曲线部分，我们采用 <img class="inline-scan" src="../../scans/p0396/i011.png" alt="原书行内记号" width="36" height="63" style="width:0.432em;height:auto;vertical-align:-0.024em"> 作为参数。则

[![原书图文，第 371 页](../../scans/p0396/b005.png)](../../scans/p0396/b005.png)

因此 <a class="formula-context" data-focus="0.14331,0.40664,0.33677,0.55908" href="../../scans/p0396/b005.png" aria-label="在原书图中定位此式">见原式</a> 于是，对于一条简单闭曲线 <img class="inline-scan" src="../../scans/p0396/i012.png" alt="原书行内记号" width="58" height="61" style="width:0.696em;height:auto;vertical-align:-0.024em">，若其内部包含原点，且与从原点发出的每一条射线恰好相交于一点，我们可以采用 <img class="inline-scan" src="../notation/p0396/m012.png" alt="原书行内记号" width="37" height="65" style="width:0.444em;height:auto;vertical-align:-0.017em"> 作为 <img class="inline-scan" src="../../scans/p0396/i014.png" alt="原书行内记号" width="424" height="78" style="width:5.088em;height:auto;vertical-align:-0.180em"> 的参数，并求出所围区域的面积。

[![原书图文，第 371 页](../../scans/p0396/b006.png)](../../scans/p0396/b006.png)

极坐标下的面积公式 <img class="inline-scan" src="../notation/p0396/m013.png" alt="原书行内记号" width="135" height="81" style="width:1.620em;height:auto;vertical-align:-0.245em"> 也可直接从积分的定义导出。为此，我们从原点引半径将区域分割成若干扇形（见图 <img class="inline-scan" src="../../scans/p0396/i016.png" alt="原书行内记号" width="195" height="78" style="width:2.340em;height:auto;vertical-align:-0.168em">）。每一个扇形由不等式描述

[![原书图文，第 371 页](../../scans/p0396/b007.png)](../../scans/p0396/b007.png)

显然，扇形的面积介于内接圆扇形与外切圆扇形的面积之间；定义域中扇形的面积

<a id="page-397"></a>

## 第 372 页

[原始扫描页](../../scans/p0397.png)

[![原书图文，第 372 页](../../scans/p0397/b001.png)](../../scans/p0397/b001.png)

图 4.27　极坐标下的面积。

那么它等于 <img class="inline-scan" src="../notation/p0397/m001.png" alt="原书行内记号" width="493" height="85" style="width:5.857em;height:auto;vertical-align:-0.242em">，其中 <img class="inline-scan" src="../notation/p0397/m002.png" alt="原书行内记号" width="32" height="42" style="width:0.380em;height:auto;vertical-align:0.019em"> 介于 <img class="inline-scan" src="../notation/p0397/expr-db0de446f6ac0d.png" alt="原书行内公式" width="149" height="82" style="width:1.770em;height:auto;vertical-align:-0.230em"> 在区间 <img class="inline-scan" src="../notation/p0397/expr-62d0d0c4e048bd.png" alt="原书行内公式" width="506" height="85" style="width:6.012em;height:auto;vertical-align:-0.253em"> 上的最大值与最小值之间。随着细分的细化，我们定义域中各扇形面积之和显然

[![原书图文，第 372 页](../../scans/p0397/b002.png)](../../scans/p0397/b002.png)

收敛于积分 <a class="formula-context" data-focus="0.35763,0.28995,0.49193,0.76192" href="../../scans/p0397/b002.png" aria-label="在原书图中定位此式">见原式</a> 面积 <img class="inline-scan" src="../notation/p0397/m003.png" alt="原书行内记号" width="129" height="60" style="width:1.564em;height:auto;vertical-align:-0.066em"> 双纽线 作为公式 <img class="inline-scan" src="../../scans/p0397/i002.png" alt="原书行内记号" width="134" height="78" style="width:1.592em;height:auto;vertical-align:-0.214em"> 的一个例子，我们考虑双纽线的一圈所围成的面积。勒曼尼卡曲线的方程 <img class="inline-scan" src="../notation/p0397/m004.png" alt="原书行内记号" width="399" height="84" style="width:4.741em;height:auto;vertical-align:-0.278em"> 为 <img class="inline-scan" src="../../scans/p0397/i004.png" alt="原书行内记号" width="560" height="75" style="width:6.653em;height:auto;vertical-align:-0.166em">；取一个回路，令 <img class="inline-scan" src="../../scans/p0397/i005.png" alt="原书行内记号" width="34" height="61" style="width:0.404em;height:auto;vertical-align:0.000em"> 从 <img class="inline-scan" src="../../scans/p0397/i006.png" alt="原书行内记号" width="191" height="81" style="width:2.269em;height:auto;vertical-align:-0.214em"> 变至 <img class="inline-scan" src="../notation/p0397/m005.png" alt="原书行内记号" width="209" height="82" style="width:2.483em;height:auto;vertical-align:-0.219em">。这给出了表达式

[![原书图文，第 372 页](../../scans/p0397/b003.png)](../../scans/p0397/b003.png)

对于面积。当然，另一个回路具有相同绝对值但负号的面积。

由 <img class="inline-scan" src="../notation/p0397/m006.png" alt="原书行内记号" width="150" height="87" style="width:1.818em;height:auto;vertical-align:-0.307em"> 表示的有界区域：双曲线。现在考虑由双曲线所围成的扇形区域面积。

[![原书图文，第 372 页](../../scans/p0397/b004.png)](../../scans/p0397/b004.png)

<img class="inline-scan" src="../notation/p0397/expr-65d3fe84712ec2.png" alt="原书行内公式" width="452" height="79" style="width:7.672em;height:auto;vertical-align:-0.363em"> 我们已在 [第 234 页](chapter-03.md#page-259) 中相当繁琐地计算过（见图 3.12）。对于双曲线（或者更确切地说，对于其右支），我们有参数表示 <img class="inline-scan" src="../../scans/p0397/i011.png" alt="原书行内记号" width="393" height="72" style="width:4.669em;height:auto;vertical-align:-0.131em"> <img class="inline-scan" src="../notation/p0397/m007.png" alt="原书行内记号" width="375" height="80" style="width:4.455em;height:auto;vertical-align:-0.243em">。我们确实发现，由双曲线及指向参数为 <img class="inline-scan" src="../notation/p0397/m008.png" alt="原书行内记号" width="43" height="62" style="width:0.511em;height:auto;vertical-align:-0.005em"> 和 <img class="inline-scan" src="../notation/p0397/m009.png" alt="原书行内记号" width="25" height="51" style="width:0.297em;height:auto;vertical-align:-0.005em"> 的点的半径所围成的两倍面积，其值为

[![原书图文，第 372 页](../../scans/p0397/b005.png)](../../scans/p0397/b005.png)

（积分中半径部分亦无贡献。）

<a id="page-398"></a>

## 第 373 页

[原始扫描页](../../scans/p0398.png)

<img class="inline-scan" src="../../scans/p0398/i001.png" alt="原书行内记号" width="42" height="61" style="width:0.519em;height:auto;vertical-align:-0.025em"> 质心与 <img class="inline-scan" src="../notation/p0398/m001.png" alt="原书行内记号" width="43" height="42" style="width:0.532em;height:auto;vertical-align:-0.030em"> 曲线的矩。现在我们来探讨力学中产生的一些概念。我们考虑一个平面上的 <img class="inline-scan" src="../../scans/p0398/i003.png" alt="原书行内记号" width="359" height="83" style="width:4.396em;height:auto;vertical-align:-0.257em"> 系统，其质量分别为 <img class="inline-scan" src="../notation/p0398/m002.png" alt="原书行内记号" width="556" height="61" style="width:6.808em;height:auto;vertical-align:-0.224em">，相应的纵坐标为 <img class="inline-scan" src="../notation/p0398/m003.png" alt="原书行内记号" width="204" height="60" style="width:2.498em;height:auto;vertical-align:-0.200em"> ... , <img class="inline-scan" src="../notation/p0398/m004.png" alt="原书行内记号" width="98" height="61" style="width:1.200em;height:auto;vertical-align:-0.212em">。随后，我们称

[![原书图文，第 373 页](../../scans/p0398/b001.png)](../../scans/p0398/b001.png)

关于 <i>x</i> 轴的粒子系统的力矩。The

[![原书图文，第 373 页](../../scans/p0398/b002.png)](../../scans/p0398/b002.png)

表达式 <img class="inline-scan" src="../notation/p0398/expr-5e865b24c2d112.png" alt="原书行内公式" width="354" height="86" style="width:4.335em;height:auto;vertical-align:-0.249em">，其中 <img class="inline-scan" src="../notation/p0398/expr-7ed206a46617f6.png" alt="原书行内公式" width="86" height="61" style="width:1.053em;height:auto;vertical-align:-0.016em"> 表示系统的总质量 <a class="formula-context" data-focus="0.82442,0.00630,0.98515,0.49630" href="../../scans/p0398/b002.png" aria-label="在原书图中定位此式">见原式</a> ... <img class="inline-scan" src="../notation/p0398/expr-a269fa0ed70651.png" alt="原书行内公式" width="195" height="73" style="width:2.388em;height:auto;vertical-align:-0.250em">，定义了系统质心相对于 <i>x</i> 轴的高度，或其纵坐标。它仅是 <img class="inline-scan" src="../notation/p0398/m007.png" alt="原书行内记号" width="203" height="60" style="width:2.486em;height:auto;vertical-align:-0.212em">、…、<img class="inline-scan" src="../notation/p0398/m008.png" alt="原书行内记号" width="78" height="60" style="width:0.955em;height:auto;vertical-align:-0.224em"> 的加权平均，权重因子为 <img class="inline-scan" src="../../scans/p0398/i012.png" alt="原书行内记号" width="114" height="58" style="width:1.396em;height:auto;vertical-align:-0.196em">。

[![原书图文，第 373 页](../../scans/p0398/b003.png)](../../scans/p0398/b003.png)

<img class="inline-scan" src="../notation/p0398/m009.png" alt="原书行内记号" width="112" height="59" style="width:1.371em;height:auto;vertical-align:-0.238em"> …，<img class="inline-scan" src="../notation/p0398/m010.png" alt="原书行内记号" width="100" height="61" style="width:1.224em;height:auto;vertical-align:-0.250em">（参见 [第 142 页](chapter-02.md#page-167)），因此 <img class="inline-scan" src="../notation/p0398/m012.png" alt="原书行内记号" width="43" height="60" style="width:0.527em;height:auto;vertical-align:-0.274em"> 是质量的平均高度。

我们同样定义关于 <i>y</i> 轴的矩以及质心的横坐标。

我们现在可以很容易地将这些关于矩的定义推广到质量沿曲线均匀分布的情形，从而定义此类曲线的质心坐标 <img class="inline-scan" src="../notation/p0398/m013.png" alt="原书行内记号" width="37" height="71" style="width:0.453em;height:auto;vertical-align:-0.127em"> 和 <img class="inline-scan" src="../notation/p0398/m014.png" alt="原书行内记号" width="44" height="61" style="width:0.539em;height:auto;vertical-align:-0.262em">。（假设密度为常数，例如 <img class="inline-scan" src="../../scans/p0398/i015.png" alt="原书行内记号" width="71" height="58" style="width:0.869em;height:auto;vertical-align:-0.245em"> 沿曲线分布，并非必要：任何连续分布均可同样良好地讨论。）

在力学中一种典型的做法，我们从一个由有限个 <img class="inline-scan" src="../../scans/p0398/i016.png" alt="原书行内记号" width="39" height="41" style="width:0.478em;height:auto;vertical-align:-0.024em"> 个粒子组成的系统出发，然后取 <img class="inline-scan" src="../../scans/p0398/i017.png" alt="原书行内记号" width="256" height="45" style="width:3.135em;height:auto;vertical-align:-0.024em"> 的极限。为此，我们将 <img class="inline-scan" src="../../scans/p0398/i018.png" alt="原书行内记号" width="168" height="43" style="width:2.057em;height:auto;vertical-align:-0.024em"> 的弧长作为曲线上的参数引入，

[![原书图文，第 373 页](../../scans/p0398/b004.png)](../../scans/p0398/b004.png)

并通过对 <img class="inline-scan" src="../notation/p0398/m015.png" alt="原书行内记号" width="262" height="81" style="width:3.208em;height:auto;vertical-align:-0.238em"> 个分点将曲线分割成长度为 <img class="inline-scan" src="../notation/p0398/m016.png" alt="原书行内记号" width="651" height="84" style="width:7.971em;height:auto;vertical-align:-0.200em"> 的弧段。我们将每一段弧 <img class="inline-scan" src="../../scans/p0398/i021.png" alt="原书行内记号" width="107" height="44" style="width:1.310em;height:auto;vertical-align:0.037em"> <img class="inline-scan" src="../../scans/p0398/i022.png" alt="原书行内记号" width="111" height="84" style="width:1.354em;height:auto;vertical-align:-0.256em"> 的质量 <img class="inline-scan" src="../../scans/p0398/i020.png" alt="原书行内记号" width="186" height="84" style="width:2.278em;height:auto;vertical-align:-0.208em"> 表示为集中在该弧 <img class="inline-scan" src="../../scans/p0398/i023.png" alt="原书行内记号" width="126" height="54" style="width:1.537em;height:auto;vertical-align:-0.159em"> 上任意一点的质量，称其为……

[![原书图文，第 373 页](../../scans/p0398/b005.png)](../../scans/p0398/b005.png)

纵坐标 <img class="inline-scan" src="../notation/p0398/m017.png" alt="原书行内记号" width="86" height="64" style="width:1.052em;height:auto;vertical-align:-0.213em"> 按定义，该粒子系关于

[![原书图文，第 373 页](../../scans/p0398/b006.png)](../../scans/p0398/b006.png)

的<i>x</i>轴是，如果现在这些量中最大的<img class="inline-scan" src="../../scans/p0398/i024.png" alt="原书行内记号" width="110" height="83" style="width:1.347em;height:auto;vertical-align:-0.257em">趋于零，则该和趋于由积分给出的极限

[![原书图文，第 373 页](../../scans/p0398/b007.png)](../../scans/p0398/b007.png)

因此，这自然地被接受为曲线相对于 <i>x</i> 轴的矩的定义。由于曲线的总质量等于其长度乘以 <img class="inline-scan" src="../../scans/p0398/i026.png" alt="原书行内记号" width="70" height="58" style="width:0.857em;height:auto;vertical-align:-0.233em">。

[![原书图文，第 373 页](../../scans/p0398/b008.png)](../../scans/p0398/b008.png)

<a id="page-399"></a>

## 第 374 页

[原始扫描页](../../scans/p0399.png)

我们立即得到如下曲线质心坐标的表达式：

[![原书图文，第 374 页](../../scans/p0399/b001.png)](../../scans/p0399/b001.png)

这些陈述实际上是曲线的一阶矩和质心的定义；然而，它们是对有限个质点这一简单情形的如此直接的推广，以至于我们自然期望——事实上也确实如此——任何涉及系统质心或质点系一阶矩的力学陈述，对于沿曲线分布的连续质量分布也同样有效。

<img class="inline-scan" src="../../scans/p0399/i001.png" alt="原书行内记号" width="82" height="42" style="width:1.004em;height:auto;vertical-align:-0.024em"> 旋转曲面面积与 <img class="inline-scan" src="../../scans/p0399/i002.png" alt="原书行内记号" width="40" height="42" style="width:0.490em;height:auto;vertical-align:-0.012em"> 体积

[![原书图文，第 374 页](../../scans/p0399/b002.png)](../../scans/p0399/b002.png)

如果旋转一条满足 <img class="inline-scan" src="../notation/p0399/m002.png" alt="原书行内记号" width="340" height="81" style="width:4.080em;height:auto;vertical-align:-0.221em"> 的曲线 <img class="inline-scan" src="../notation/p0399/m001.png" alt="原书行内记号" width="305" height="81" style="width:3.660em;height:auto;vertical-align:-0.221em"> 关于 <i>x</i> 轴，则它生成一个所谓的旋转面。该曲面的面积，其横坐标介于 <img class="inline-scan" src="../notation/p0399/m004.png" alt="原书行内记号" width="72" height="60" style="width:0.864em;height:auto;vertical-align:-0.221em"> 与 <img class="inline-scan" src="../notation/p0399/m005.png" alt="原书行内记号" width="288" height="73" style="width:3.456em;height:auto;vertical-align:-0.221em"> 之间，可通过与上述类似的讨论求得。如果我们将曲线替换为内接多边形，从而将曲面替换为由若干个薄截头锥体组成的图形，那么……直觉表明，我们应当将旋转曲面的面积定义为这些圆锥面面积之和的极限，其中内接多边形的最长边长趋于零。从初等几何可知，每个截头锥的体积等于斜直母线长度乘以中半径圆截面的周长。（图 <img class="inline-scan" src="../notation/p0399/m006.png" alt="原书行内记号" width="194" height="77" style="width:2.328em;height:auto;vertical-align:-0.173em">）若将这些表达式相加，然后取极限，我们得到表达式

[![原书图文，第 374 页](../../scans/p0399/b003.png)](../../scans/p0399/b003.png)

作为面积的表达式。用文字来说，旋转曲面的面积等于母线的长度乘以其质心转过的路程（古尔丁

[![原书图文，第 374 页](../../scans/p0399/b004.png)](../../scans/p0399/b004.png)

同样地，我们求得由旋转曲面所围且两端分别由平面 <img class="inline-scan" src="../notation/p0399/m007.png" alt="原书行内记号" width="237" height="60" style="width:2.844em;height:auto;vertical-align:-0.209em"> 和 <img class="inline-scan" src="../notation/p0399/m008.png" alt="原书行内记号" width="139" height="42" style="width:1.668em;height:auto;vertical-align:0.031em"> <img class="inline-scan" src="../notation/p0399/expr-cb2b45d28a9d5e.png" alt="原书行内公式" width="265" height="74" style="width:3.180em;height:auto;vertical-align:-0.172em"> 截断的体积，由表达式给出：

[![原书图文，第 374 页](../../scans/p0399/b005.png)](../../scans/p0399/b005.png)

<a id="page-400"></a>

## 第 375 页

[原始扫描页](../../scans/p0400.png)

[![原书图文，第 375 页](../../scans/p0400/b001.png)](../../scans/p0400/b001.png)

图 4.28　旋转曲面的面积。

该公式是通过如下直观建议得到的：所求体积是前述由截头圆锥体组成的图形体积的极限。其余部分的证明留给读者。

在研究物体的转动时，某些称为转动惯量的量起着重要作用。这些表达式将在此简要提及。<img class="inline-scan" src="../notation/p0400/expr-6c16e495102f79.png" alt="原书行内公式" width="236" height="109" style="width:2.750em;height:auto;vertical-align:-0.284em">

我们假设一个质量为 m_a 的质点，距离 <img class="inline-scan" src="../notation/p0400/expr-8582e552a4daf3.png" alt="原书行内公式" width="56" height="59" style="width:0.652em;height:auto;vertical-align:-0.203em"> 轴为 <i>x</i> 轴，以角速度 <img class="inline-scan" src="../notation/p0400/expr-605c402665187a.png" alt="原书行内公式" width="71" height="104" style="width:0.827em;height:auto;vertical-align:-0.308em"> 绕该轴作匀速旋转（即，在单位时间内，它 <img class="inline-scan" src="../notation/p0400/expr-a52152367c4112.png" alt="原书行内公式" width="285" height="93" style="width:3.320em;height:auto;vertical-align:-0.343em"> 转过角度 <a class="formula-context" data-focus="0.42276,0.95992,0.46240,1.00000" href="../../scans/p0400/b001.png" aria-label="在原书图中定位此式">见原式</a>）。粒子的动能，由质量与速度平方乘积的一半给出，显然是。我们称系数为<a class="formula-context" data-focus="0.38576,0.22146,0.43920,0.28418" href="../../scans/p0400/b002.png" aria-label="在原书图中定位此式">见原式</a>即，该数量<img class="inline-scan" src="../notation/p0400/expr-3267b7f6362811.png" alt="原书行内公式" width="153" height="95" style="width:1.783em;height:auto;vertical-align:-0.389em">矩<img class="inline-scan" src="../notation/p0400/expr-8cabdc6ac2e300.png" alt="原书行内公式" width="84" height="96" style="width:1.029em;height:auto;vertical-align:-0.250em">惯性 01 粒子关于的<i>x</i>轴。同样地，若我们有 <img class="inline-scan" src="../notation/p0400/expr-72533173f15bda.png" alt="原书行内公式" width="387" height="104" style="width:4.509em;height:auto;vertical-align:-0.284em"> 个粒子，其质量分别为 <img class="inline-scan" src="../notation/p0400/expr-2307f854f7d0b1.png" alt="原书行内公式" width="556" height="90" style="width:6.478em;height:auto;vertical-align:-0.226em">，纵坐标为 <a class="formula-context" data-focus="0.15185,0.40660,0.22920,0.46932" href="../../scans/p0400/b002.png" aria-label="在原书图中定位此式">见原式</a>、<a class="formula-context" data-focus="0.31021,0.40660,0.34818,0.46932" href="../../scans/p0400/b002.png" aria-label="在原书图中定位此式">见原式</a>……，则称该表达式为

[![原书图文，第 375 页](../../scans/p0400/b002.png)](../../scans/p0400/b002.png)

系统关于 <i>x</i> 轴的转动惯量。转动惯量是系统本身的一个量，不依赖于其运动状态。其重要性在于：当系统绕轴作刚体转动，且粒子间距离保持不变时，动能等于将该轴上的转动惯量乘以二分之一所得的结果。

<a id="page-401"></a>

## 第 376 页

[原始扫描页](../../scans/p0401.png)

角速度的平方。因此，绕轴旋转时，转动惯量所起的作用与直线运动中质量所起的作用相同。

现在假设有一条任意曲线 <img class="inline-scan" src="../notation/p0401/m001.png" alt="原书行内记号" width="305" height="81" style="width:3.660em;height:auto;vertical-align:-0.221em">，位于横坐标 <img class="inline-scan" src="../notation/p0401/m002.png" alt="原书行内记号" width="71" height="60" style="width:0.852em;height:auto;vertical-align:-0.209em"> 与 <img class="inline-scan" src="../notation/p0401/m003.png" alt="原书行内记号" width="283" height="73" style="width:3.396em;height:auto;vertical-align:-0.221em"> 之间，且沿该曲线质量均匀分布，密度为单位密度。为了定义该曲线关于 <i>x</i> 轴的转动惯量，我们按前一节所述进行，从而得到转动惯量的表达式。

[![原书图文，第 376 页](../../scans/p0401/b001.png)](../../scans/p0401/b001.png)

关于 <i>y</i> 轴的转动惯量，我们有相应地

[![原书图文，第 376 页](../../scans/p0401/b002.png)](../../scans/p0401/b002.png)

### 4.2 实例 {#chapter-04-s2}

我们从平面曲线的丰富多样性中选取几个典型例子，以阐明所讨论的概念。

<img class="inline-scan" src="../notation/p0401/m004.png" alt="原书行内记号" width="61" height="43" style="width:0.718em;height:auto;vertical-align:-0.016em"> 普通摆线 由方程 <img class="inline-scan" src="../notation/p0401/m005.png" alt="原书行内记号" width="1716" height="87" style="width:20.592em;height:auto;vertical-align:-0.292em"> 可得 <img class="inline-scan" src="../notation/p0401/m006.png" alt="原书行内记号" width="1039" height="83" style="width:12.531em;height:auto;vertical-align:-0.221em">，并求出 <img class="inline-scan" src="../notation/p0401/m007.png" alt="原书行内记号" width="109" height="47" style="width:1.315em;height:auto;vertical-align:-0.028em"> 的弧长。

[![原书图文，第 376 页](../../scans/p0401/b003.png)](../../scans/p0401/b003.png)

由于 <img class="inline-scan" src="../notation/p0401/m008.png" alt="原书行内记号" width="754" height="84" style="width:9.048em;height:auto;vertical-align:-0.221em">，被积函数等于 <img class="inline-scan" src="../notation/p0401/m009.png" alt="原书行内记号" width="343" height="85" style="width:4.116em;height:auto;vertical-align:-0.221em">，因此对于 <img class="inline-scan" src="../notation/p0401/m010.png" alt="原书行内记号" width="431" height="77" style="width:5.172em;height:auto;vertical-align:-0.197em">

[![原书图文，第 376 页](../../scans/p0401/b004.png)](../../scans/p0401/b004.png)

如果，特别地，我们考虑 <img class="inline-scan" src="../../scans/p0401/i012.png" alt="原书行内记号" width="106" height="45" style="width:1.272em;height:auto;vertical-align:-0.012em"> 在两个连续尖点之间的长度，则必须取 <img class="inline-scan" src="../../scans/p0401/i013.png" alt="原书行内记号" width="279" height="73" style="width:3.348em;height:auto;vertical-align:-0.156em">，因为参数值 <img class="inline-scan" src="../../scans/p0401/i014.png" alt="原书行内记号" width="413" height="75" style="width:4.956em;height:auto;vertical-align:-0.180em"> 的区间对应于滚动圆的一周。因此我们得到数值 <img class="inline-scan" src="../../scans/p0401/i015.png" alt="原书行内记号" width="106" height="72" style="width:1.272em;height:auto;vertical-align:-0.168em">，即摆线 <img class="inline-scan" src="../../scans/p0401/i016.png" alt="原书行内记号" width="108" height="43" style="width:1.296em;height:auto;vertical-align:-0.024em"> 在相邻尖点之间的长度等于滚动圆直径的四倍。

<a id="page-402"></a>

## 第 377 页

[原始扫描页](../../scans/p0402.png)

同样，我们计算由摆线的一拱与 <a class="formula-context" data-focus="0.12285,0.00000,0.30587,0.11670" href="../../scans/p0402/b001.png" aria-label="在原书图中定位此式">见原式</a> 所围成的面积。

[![原书图文，第 377 页](../../scans/p0402/b001.png)](../../scans/p0402/b001.png)

因此，该面积等于滚动圆面积的三倍。

对于曲率半径 <img class="inline-scan" src="../../scans/p0402/i001.png" alt="原书行内记号" width="361" height="83" style="width:4.376em;height:auto;vertical-align:-0.230em">，由 <img class="inline-scan" src="../../scans/p0402/i002.png" alt="原书行内记号" width="560" height="83" style="width:6.788em;height:auto;vertical-align:-0.279em"> 可知

[![原书图文，第 377 页](../../scans/p0402/b002.png)](../../scans/p0402/b002.png)

在点 <img class="inline-scan" src="../notation/p0402/expr-56f25f6e252cc2.png" alt="原书行内公式" width="727" height="75" style="width:8.812em;height:auto;vertical-align:-0.163em"> 处，该表达式取值为零。

这些实际上是尖点，其中摆线与 <i>x</i> 轴垂直相交。

[![原书图文，第 377 页](../../scans/p0402/b003.png)](../../scans/p0402/b003.png)

旋转摆线拱关于 <i>x</i> 轴所得旋转曲面的面积，由我们的公式 <img class="inline-scan" src="../../scans/p0402/i005.png" alt="原书行内记号" width="157" height="79" style="width:1.903em;height:auto;vertical-align:-0.230em"> 给出。

[![原书图文，第 377 页](../../scans/p0402/b004.png)](../../scans/p0402/b004.png)

最后一个积分可通过代换法求得

[![原书图文，第 377 页](../../scans/p0402/b005.png)](../../scans/p0402/b005.png)

<img class="inline-scan" src="../notation/p0402/expr-4187f9947a4dda.png" alt="原书行内公式" width="367" height="56" style="width:4.485em;height:auto;vertical-align:-0.152em"> 我们求得：作为练习，读者可自行计算摆线质心高于 <img class="inline-scan" src="../../scans/p0402/i006.png" alt="原书行内记号" width="41" height="58" style="width:0.497em;height:auto;vertical-align:-0.206em"> 的 <i>x</i> 轴的高度以及转动惯量 <img class="inline-scan" src="../../scans/p0402/i008.png" alt="原书行内记号" width="96" height="72" style="width:1.164em;height:auto;vertical-align:-0.158em">。结果是

[![原书图文，第 377 页](../../scans/p0402/b006.png)](../../scans/p0402/b006.png)

且

<a id="page-403"></a>

## 第 378 页

[原始扫描页](../../scans/p0403.png)

[![原书图文，第 378 页](../../scans/p0403/b001.png)](../../scans/p0403/b001.png)

<img class="inline-scan" src="../notation/p0403/m001.png" alt="原书行内记号" width="61" height="64" style="width:0.747em;height:auto;vertical-align:-0.041em"> 悬链线 悬链线是由方程 <img class="inline-scan" src="../notation/p0403/m002.png" alt="原书行内记号" width="408" height="79" style="width:4.896em;height:auto;vertical-align:-0.221em"> 定义的曲线。悬链线在横坐标 <img class="inline-scan" src="../notation/p0403/m003.png" alt="原书行内记号" width="210" height="47" style="width:2.520em;height:auto;vertical-align:-0.041em"> 与 <img class="inline-scan" src="../notation/p0403/m004.png" alt="原书行内记号" width="209" height="64" style="width:2.508em;height:auto;vertical-align:-0.041em"> 之间的弧长为

[![原书图文，第 378 页](../../scans/p0403/b002.png)](../../scans/p0403/b002.png)

对于由悬链线绕 <i>x</i> 轴旋转所得的旋转曲面（即悬链面）的面积，我们求得

[![原书图文，第 378 页](../../scans/p0403/b003.png)](../../scans/p0403/b003.png)

由此，我们进一步得到从 <img class="inline-scan" src="../notation/p0403/m006.png" alt="原书行内记号" width="43" height="43" style="width:0.516em;height:auto;vertical-align:-0.016em"> 到 <img class="inline-scan" src="../notation/p0403/m007.png" alt="原书行内记号" width="72" height="65" style="width:0.864em;height:auto;vertical-align:-0.028em"> 的 <img class="inline-scan" src="../../scans/p0403/i003.png" alt="原书行内记号" width="108" height="44" style="width:1.296em;height:auto;vertical-align:-0.024em"> 质心的高度。

[![原书图文，第 378 页](../../scans/p0403/b004.png)](../../scans/p0403/b004.png)

最后，对于曲率我们有

[![原书图文，第 378 页](../../scans/p0403/b005.png)](../../scans/p0403/b005.png)

<img class="inline-scan" src="../../scans/p0403/i004.png" alt="原书行内记号" width="56" height="42" style="width:0.686em;height:auto;vertical-align:-0.012em"> 椭圆与双纽线这两条曲线的弧长 <img class="inline-scan" src="../../scans/p0403/i005.png" alt="原书行内记号" width="106" height="43" style="width:1.272em;height:auto;vertical-align:-0.024em"> 不能表示为初等函数，而属于“椭圆积分”这一类。

[![原书图文，第 378 页](../../scans/p0403/b006.png)](../../scans/p0403/b006.png)

对于椭圆 <img class="inline-scan" src="../notation/p0403/expr-c601188d2d987a.png" alt="原书行内公式" width="667" height="111" style="width:8.004em;height:auto;vertical-align:-0.233em">，我们得到如下结果，其中已代入 <img class="inline-scan" src="../notation/p0403/m008.png" alt="原书行内记号" width="898" height="87" style="width:10.776em;height:auto;vertical-align:-0.257em">。通过代换 <img class="inline-scan" src="../notation/p0403/m009.png" alt="原书行内记号" width="336" height="85" style="width:4.032em;height:auto;vertical-align:-0.245em">，该积分可表示为 <img class="inline-scan" src="../../scans/p0403/i006.png" alt="原书行内记号" width="21" height="29" style="width:0.290em;height:auto;vertical-align:0.290em"> 的形式。该名称源于这样一个事实：一条两端悬挂的链条将呈现此曲线的形状。有趣的是，同一条曲线出现在一个完全不同的物理应用中。一个由空间中两个圆所围成的肥皂膜，若这两个圆位于平行平面内且圆心位于同一垂直于这些平面的直线上，则该膜的形状与将悬链线绕 <i>x</i> 轴旋转所得的旋转面形状相同。

[![原书图文，第 378 页](../../scans/p0403/b007.png)](../../scans/p0403/b007.png)

<a id="page-404"></a>

## 第 379 页

[原始扫描页](../../scans/p0404.png)

[![原书图文，第 379 页](../../scans/p0404/b001.png)](../../scans/p0404/b001.png)

此处，为求得椭圆的半周长，必须令 <img class="inline-scan" src="../notation/p0404/m001.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.004em"> 遍历从 <img class="inline-scan" src="../notation/p0404/m002.png" alt="原书行内记号" width="116" height="44" style="width:1.351em;height:auto;vertical-align:-0.027em"> 到 <img class="inline-scan" src="../notation/p0404/m003.png" alt="原书行内记号" width="137" height="71" style="width:1.596em;height:auto;vertical-align:-0.179em"> 的区间，该区间对应于区间

[![原书图文，第 379 页](../../scans/p0404/b002.png)](../../scans/p0404/b002.png)

或 <img class="inline-scan" src="../notation/p0404/expr-96b4a80f57490f.png" alt="原书行内公式" width="597" height="157" style="width:6.955em;height:auto;vertical-align:-0.819em">。

对于双纽线，其极坐标方程 <img class="inline-scan" src="../notation/p0404/m004.png" alt="原书行内记号" width="127" height="65" style="width:1.480em;height:auto;vertical-align:-0.168em"> 为 <img class="inline-scan" src="../../scans/p0404/i004.png" alt="原书行内记号" width="547" height="76" style="width:6.373em;height:auto;vertical-align:-0.175em">，我们同样得到

[![原书图文，第 379 页](../../scans/p0404/b003.png)](../../scans/p0404/b003.png)

如果我们在最后一个积分中引入 <img class="inline-scan" src="../notation/p0404/m005.png" alt="原书行内记号" width="330" height="56" style="width:3.845em;height:auto;vertical-align:-0.039em"> 作为独立变量，那么我们有

[![原书图文，第 379 页](../../scans/p0404/b004.png)](../../scans/p0404/b004.png)

因此，

[![原书图文，第 379 页](../../scans/p0404/b005.png)](../../scans/p0404/b005.png)

在双纽线的一个完整回路中，<img class="inline-scan" src="../notation/p0404/m006.png" alt="原书行内记号" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.028em"> 从 <img class="inline-scan" src="../notation/p0404/m007.png" alt="原书行内记号" width="106" height="62" style="width:1.235em;height:auto;vertical-align:-0.005em"> 运行至 <img class="inline-scan" src="../notation/p0404/m008.png" alt="原书行内记号" width="133" height="75" style="width:1.550em;height:auto;vertical-align:-0.156em">，因此 <img class="inline-scan" src="../notation/p0404/expr-fd15bd32c0f892.png" alt="原书行内公式" width="111" height="46" style="width:1.293em;height:auto;vertical-align:-0.016em"> 的长度等于 <a class="formula-context" data-focus="0.43197,0.49546,0.48036,0.63428" href="../../scans/p0404/b005.png" aria-label="在原书图中定位此式">见原式</a>，这是一个特殊的椭圆积分，在高斯的研究所中发挥了重要作用。

### 4.3 平面向量 {#chapter-04-s3}

[![4.3 平面向量](../../scans/p0404/b006.png)](../../scans/p0404/b006.png)

对于平面曲线以及几何、力学和物理学中许多其他主题的讨论，向量记号构成了一种方便且几乎不可或缺的工具。我们将在本章发展和应用二维向量的概念，将向更高维度的推广留待卷 <img class="inline-scan" src="../../scans/p0404/i005.png" alt="原书行内记号" width="81" height="62" style="width:0.944em;height:auto;vertical-align:-0.023em"> 的直观解释部分。

[![原书图文，第 379 页](../../scans/p0404/b008.png)](../../scans/p0404/b008.png)

许多数学和物理对象完全由一个数来刻画，这个数称为“标量”，因为它衡量对象在给定尺度上的大小。例如，角度、长度、面积、时间、质量和温度都是如此。然而，也存在其他对象，其无法如此刻画，例如，一个物体的形状

<a id="page-405"></a>

## 第 380 页

[原始扫描页](../../scans/p0405.png)

三角形、空间中点的位形、质点的加速度或运动方向，以及物体的张力状态。要确定这些对象中的每一个，都需要若干个数。逐渐地，人们发展出了超越实数连续统的数学概念，使我们能够用单个 <img class="inline-scan" src="../../scans/p0405/i001.png" alt="原书行内记号" width="300" height="87" style="width:3.564em;height:auto;vertical-align:-0.285em"> 来表示这类对象。平面中的向量是可由两项信息描述的物体：一个长度和一个方向。例如，这类对象包括两点间的相对位置、质点的速度和加速度，以及作用于质点的力。<img class="inline-scan" src="../../scans/p0405/i002.png" alt="原书行内记号" width="25" height="36" style="width:0.297em;height:auto;vertical-align:0.297em"> 从几何的或直观的角度看，向量本质上就是平面（或空间）中一条有向直线段，由其长度（或大小）和方向来刻画。通常，向量用具有给定长度并指向给定方向的箭头来表示。除非明确施加限制，否则向量是“自由”的，即有向直线（或箭头）起点的方位并非向量定义中的固有要素。

虽然诸如速度、加速度和力等物理概念是应用中向量的主要实例，但我们将通过“平移”或“平行移动”来几何地定义向量。

向量分析始于为这类有向线段或平行位移赋予名称“向量”。然而，其决定性意义不在于引入了一个统摄性的名称，而在于这些实体——即向量（类似于复数）——能够通过一组被称为向量代数或向量分析的规则，彼此之间或与标量（即普通数）相结合，并以具有自然解释的方式应用于各种具体情境中，例如两个速度的叠加或位移对抗力所做的功。在向量这一直观上令人信服的表述语言中，许多数学和物理关系得以简洁而清晰地表达。

<img class="inline-scan" src="../../scans/p0405/i003.png" alt="原书行内记号" width="59" height="42" style="width:0.715em;height:auto;vertical-align:-0.024em"> 向量定义的平移。符号 平面最简单的变换类型是平移或平行移动。平移将任意点 <img class="inline-scan" src="../../scans/p0405/i004.png" alt="原书行内记号" width="355" height="79" style="width:4.218em;height:auto;vertical-align:-0.190em"> 映射到点 <img class="inline-scan" src="../../scans/p0405/i005.png" alt="原书行内记号" width="426" height="81" style="width:5.061em;height:auto;vertical-align:-0.214em">，其坐标为

[![原书图文，第 380 页](../../scans/p0405/b001.png)](../../scans/p0405/b001.png)

当然，复数 <img class="inline-scan" src="../notation/p0405/expr-f8682245dc3196.png" alt="原书行内公式" width="331" height="59" style="width:4.514em;height:auto;vertical-align:-0.087em"> 是表示实数对 <img class="inline-scan" src="../../scans/p0405/i006.png" alt="原书行内记号" width="136" height="62" style="width:1.855em;height:auto;vertical-align:-0.136em"> 的符号；有时使用复数比使用向量更为方便。

<img class="inline-scan" src="../../scans/p0405/i007.png" alt="原书行内记号" width="21" height="31" style="width:0.286em;height:auto;vertical-align:0.300em"> 向量对于某些目的来说是不够的；例如，为了描述空间的张力或曲率，人们使用更一般的实体，称为“张量”。

<a id="page-406"></a>

## 第 381 页

[原始扫描页](../../scans/p0406.png)

其中 <img class="inline-scan" src="../notation/p0406/m001.png" alt="原书行内记号" width="42" height="43" style="width:0.499em;height:auto;vertical-align:-0.004em"> 与 <img class="inline-scan" src="../notation/p0406/m002.png" alt="原书行内记号" width="41" height="64" style="width:0.487em;height:auto;vertical-align:-0.016em"> 为常数。该变换完全由常数 <img class="inline-scan" src="../notation/p0406/m003.png" alt="原书行内记号" width="44" height="44" style="width:0.523em;height:auto;vertical-align:-0.016em"> 与 <img class="inline-scan" src="../notation/p0406/m004.png" alt="原书行内记号" width="41" height="64" style="width:0.487em;height:auto;vertical-align:-0.016em"> 决定，我们将它们称为变换的分量。我们将使用“向量”一词作为“变换”的别称。采用粗体字来表示向量或变换。

[![原书图文，第 381 页](../../scans/p0406/b001.png)](../../scans/p0406/b001.png)

分量为 <img class="inline-scan" src="../notation/p0406/expr-f086fc266e5731.png" alt="原书行内公式" width="140" height="76" style="width:1.663em;height:auto;vertical-align:-0.206em"> 的向量记作 <img class="inline-scan" src="../notation/p0406/expr-1d96d01aaabe30.png" alt="原书行内公式" width="364" height="82" style="width:4.325em;height:auto;vertical-align:-0.206em">（图 4.29）。向量 <img class="inline-scan" src="../../scans/p0406/i004.png" alt="原书行内记号" width="59" height="59" style="width:0.701em;height:auto;vertical-align:-0.012em"> 的分量可由一对对应点 <img class="inline-scan" src="../notation/p0406/m007.png" alt="原书行内记号" width="359" height="81" style="width:4.265em;height:auto;vertical-align:-0.231em">、<img class="inline-scan" src="../notation/p0406/m008.png" alt="原书行内记号" width="452" height="84" style="width:5.370em;height:auto;vertical-align:-0.231em"> 确定，因为这时

图 4.29　与向量 𝐑 = <math><mover accent="true"><mrow><mi>PP′</mi></mrow><mo stretchy="true">→</mo></mover></math> = <math><mover accent="true"><mrow><mi>QQ′</mi></mrow><mo stretchy="true">→</mo></mover></math> = (2, 1) 对应的平移 x′ = x + 2，y′ = y + 1。

[![原书图文，第 381 页](../../scans/p0406/b002.png)](../../scans/p0406/b002.png)

显然，对于任意两点 P 与 P′，总存在一个平移 <b>R</b>，把 P 移到 P′。我们将其记为向量 <img class="inline-scan" src="../../scans/p0406/i008.png" alt="原书行内记号" width="326" height="97" style="width:3.873em;height:auto;vertical-align:-0.036em">；任意有序点对 <img class="inline-scan" src="../notation/p0406/m012.png" alt="原书行内记号" width="850" height="84" style="width:10.099em;height:auto;vertical-align:-0.219em">，即任意定向的

[![原书图文，第 381 页](../../scans/p0406/b003.png)](../../scans/p0406/b003.png)

线段，从而确定向量 <a class="formula-context" data-focus="0.59756,0.25009,0.82220,0.43994" href="../../scans/p0406/b003.png" aria-label="在原书图中定位此式">见原式</a>。我们观察到，第二对点 <a class="formula-context" data-focus="0.64269,0.43806,0.98714,0.62791" href="../../scans/p0406/b003.png" aria-label="在原书图中定位此式">见原式</a> 定义同一个向量，当 <img class="inline-scan" src="../notation/p0406/m013.png" alt="原书行内记号" width="587" height="76" style="width:6.974em;height:auto;vertical-align:-0.100em"> 和 <img class="inline-scan" src="../notation/p0406/m014.png" alt="原书行内记号" width="626" height="86" style="width:7.438em;height:auto;vertical-align:-0.231em"> 表示同一个平移，此时 <img class="inline-scan" src="../notation/p0406/m015.png" alt="原书行内记号" width="60" height="61" style="width:0.713em;height:auto;vertical-align:-0.017em"> 将点 <img class="inline-scan" src="../notation/p0406/m016.png" alt="原书行内记号" width="78" height="67" style="width:0.927em;height:auto;vertical-align:-0.017em"> 映射到 <img class="inline-scan" src="../notation/p0406/m017.png" alt="原书行内记号" width="59" height="77" style="width:0.701em;height:auto;vertical-align:-0.207em">，进而将 <img class="inline-scan" src="../notation/p0406/m018.png" alt="原书行内记号" width="103" height="83" style="width:1.224em;height:auto;vertical-align:-0.219em">。向量 <img class="inline-scan" src="../notation/p0406/m019.png" alt="原书行内记号" width="61" height="61" style="width:0.725em;height:auto;vertical-align:-0.029em"> 由两个数确定，即分量，正如平面上的点由两个坐标确定；基本区别在于，向量在几何上由一对点表示。在表示法中

[![原书图文，第 381 页](../../scans/p0406/b004.png)](../../scans/p0406/b004.png)

<img class="inline-scan" src="../notation/p0406/m020.png" alt="原书行内记号" width="315" height="98" style="width:3.743em;height:auto;vertical-align:-0.005em"> 我们称 <img class="inline-scan" src="../notation/p0406/m021.png" alt="原书行内记号" width="58" height="60" style="width:0.689em;height:auto;vertical-align:0.007em"> 为起点，<img class="inline-scan" src="../notation/p0406/m022.png" alt="原书行内记号" width="79" height="66" style="width:0.939em;height:auto;vertical-align:-0.005em"> 为终点。对于给定的 <img class="inline-scan" src="../notation/p0406/m023.png" alt="原书行内记号" width="61" height="60" style="width:0.725em;height:auto;vertical-align:-0.017em">，其中一个点，例如初始点 <img class="inline-scan" src="../notation/p0406/m024.png" alt="原书行内记号" width="382" height="81" style="width:4.539em;height:auto;vertical-align:-0.207em">，可以任意选取；此时终点 <img class="inline-scan" src="../../scans/p0406/i013.png" alt="原书行内记号" width="428" height="83" style="width:5.085em;height:auto;vertical-align:-0.214em"> 便被唯一确定。

<a id="page-407"></a>

## 第 382 页

[原始扫描页](../../scans/p0407.png)

[![原书图文，第 382 页](../../scans/p0407/b001.png)](../../scans/p0407/b001.png)

**图 4.30**　向量 <b>R</b> = <math><mover><mrow><mi>P</mi><mi>P′</mi></mrow><mo>→</mo></mover></math> 的分量 a、b 和长度 r。

平移由关系式 x′ = x + a，y′ = y + b 确定。交换起点与终点，便得到相反向量 <math><mover><mrow><mi>P′</mi><mi>P</mi></mrow><mo>→</mo></mover></math> = (−a, −b)。如果选取原点 O = (0, 0) 作为固定的起点，那么每个点 Q = (x, y) 都唯一地对应于从原点指向它的向量 <b>R</b>。

[![原书图文，第 382 页](../../scans/p0407/b002.png)](../../scans/p0407/b002.png)

写成向量等式就是 <b>R</b> = <math><mover><mrow><mi>O</mi><mi>Q</mi></mrow><mo>→</mo></mover></math>。把这个以 O 为固定起点的向量 <b>R</b> 称为点 Q 的位置向量。点 Q 的位置向量的分量就是 Q 的坐标 x、y。分量为 a = 0，b = 0 的向量 <b>R</b> 称为零向量，记为 <b>O</b>。它对应的平移使每一点保持不动，即

[![原书图文，第 382 页](../../scans/p0407/b003.png)](../../scans/p0407/b003.png)

距离<img class="inline-scan" src="../notation/p0407/m010.png" alt="原书行内记号" width="34" height="43" style="width:0.412em;height:auto;vertical-align:-0.029em">两点的<img class="inline-scan" src="../notation/p0407/m011.png" alt="原书行内记号" width="843" height="84" style="width:10.218em;height:auto;vertical-align:-0.235em">仅依赖于向量<a class="formula-context" data-focus="0.20726,0.49760,0.45615,0.61937" href="../../scans/p0407/b003.png" aria-label="在原书图中定位此式">见原式</a>既然我们称其为长度<a class="formula-context" data-focus="0.29708,0.88372,0.37376,1.00000" href="../../scans/p0407/b003.png" aria-label="在原书图中定位此式">见原式</a>向量<a class="formula-context" data-focus="0.47323,0.88372,0.49474,1.00000" href="../../scans/p0407/b003.png" aria-label="在原书图中定位此式">见原式</a>并写出<img class="inline-scan" src="../notation/p0407/expr-0a486fa0bbeb2a.png" alt="原书行内公式" width="283" height="79" style="width:3.430em;height:auto;vertical-align:-0.199em">测度 <img class="inline-scan" src="../notation/p0407/expr-e65e0c2f203500.png" alt="原书行内公式" width="156" height="65" style="width:1.891em;height:auto;vertical-align:-0.005em"> 恒为正数，除非 <img class="inline-scan" src="../notation/p0407/m012.png" alt="原书行内记号" width="251" height="65" style="width:3.042em;height:auto;vertical-align:-0.040em">（见图 <img class="inline-scan" src="../notation/p0407/m013.png" alt="原书行内记号" width="195" height="80" style="width:2.364em;height:auto;vertical-align:-0.222em">）。我们定义向量 <img class="inline-scan" src="../../scans/p0407/i018.png" alt="原书行内记号" width="363" height="80" style="width:4.400em;height:auto;vertical-align:-0.206em"> 与一个数或“标量” <img class="inline-scan" src="../notation/p0407/m014.png" alt="原书行内记号" width="40" height="65" style="width:0.485em;height:auto;vertical-align:-0.029em"> 的积为向量

[![原书图文，第 382 页](../../scans/p0407/b004.png)](../../scans/p0407/b004.png)

对于 <img class="inline-scan" src="../notation/p0407/m015.png" alt="原书行内记号" width="280" height="66" style="width:3.394em;height:auto;vertical-align:-0.040em">，在 <img class="inline-scan" src="../notation/p0407/m016.png" alt="原书行内记号" width="576" height="82" style="width:6.982em;height:auto;vertical-align:-0.234em"> 中我们有与 <img class="inline-scan" src="../notation/p0407/m017.png" alt="原书行内记号" width="62" height="62" style="width:0.752em;height:auto;vertical-align:-0.004em"> 相反的向量，如图 4.31 所示。向量 R 的标量倍数。

<a id="page-408"></a>

## 第 383 页

[原始扫描页](../../scans/p0408.png)

如果 <a class="formula-context" data-focus="0.07745,0.08904,0.31973,0.30226" href="../../scans/p0408/b001.png" aria-label="在原书图中定位此式">见原式</a> 且 <img class="inline-scan" src="../notation/p0408/expr-c2ced24092aa30.png" alt="原书行内公式" width="865" height="86" style="width:10.380em;height:auto;vertical-align:-0.221em">，我们可以表示

[![原书图文，第 383 页](../../scans/p0408/b001.png)](../../scans/p0408/b001.png)

<img class="inline-scan" src="../notation/p0408/expr-ef96d70eb00479.png" alt="原书行内公式" width="334" height="66" style="width:4.008em;height:auto;vertical-align:0.007em"> 为 <img class="inline-scan" src="../notation/p0408/expr-1f555395228408.png" alt="原书行内公式" width="160" height="113" style="width:1.920em;height:auto;vertical-align:-0.161em">，其中 <img class="inline-scan" src="../notation/p0408/expr-08a3d4ec2a004b.png" alt="原书行内公式" width="1180" height="85" style="width:14.160em;height:auto;vertical-align:-0.233em">（见图 <img class="inline-scan" src="../notation/p0408/m001.png" alt="原书行内记号" width="198" height="80" style="width:2.374em;height:auto;vertical-align:-0.197em">）。对于 <img class="inline-scan" src="../notation/p0408/m002.png" alt="原书行内记号" width="378" height="65" style="width:4.531em;height:auto;vertical-align:-0.017em">，我们有，当然，<img class="inline-scan" src="../notation/p0408/m003.png" alt="原书行内记号" width="485" height="69" style="width:5.814em;height:auto;vertical-align:-0.041em">。对于 <img class="inline-scan" src="../notation/p0408/m004.png" alt="原书行内记号" width="43" height="45" style="width:0.515em;height:auto;vertical-align:-0.053em"> 和 <img class="inline-scan" src="../notation/p0408/m005.png" alt="原书行内记号" width="42" height="64" style="width:0.503em;height:auto;vertical-align:-0.053em"> 不同时为零，点 <img class="inline-scan" src="../notation/p0408/expr-5c5c33957fc25d.png" alt="原书行内公式" width="1181" height="86" style="width:14.172em;height:auto;vertical-align:-0.233em"> 随变动的) 而遍历整条直线。

[![原书图文，第 383 页](../../scans/p0408/b002.png)](../../scans/p0408/b002.png)

该值 <img class="inline-scan" src="../notation/p0408/expr-fdc44160b5ba5a.png" alt="原书行内公式" width="137" height="63" style="width:1.644em;height:auto;vertical-align:-0.040em"> 给出 <img class="inline-scan" src="../notation/p0408/expr-4580eea91581fc.png" alt="原书行内公式" width="287" height="81" style="width:3.444em;height:auto;vertical-align:-0.208em">，而 ')' <img class="inline-scan" src="../notation/p0408/expr-1f7be58bc0e068.png" alt="原书行内公式" width="127" height="62" style="width:1.524em;height:auto;vertical-align:-0.052em"> 给出 <img class="inline-scan" src="../notation/p0408/expr-1479a42ac25db6.png" alt="原书行内公式" width="323" height="70" style="width:3.876em;height:auto;vertical-align:-0.088em">。因此<img class="inline-scan" src="../notation/p0408/expr-8113fcac1e727f.png" alt="原书行内公式" width="90" height="67" style="width:1.080em;height:auto;vertical-align:-0.064em">位于通过<img class="inline-scan" src="../notation/p0408/expr-a8229e1d20d24c.png" alt="原书行内公式" width="62" height="61" style="width:0.744em;height:auto;vertical-align:-0.005em">且<img class="inline-scan" src="../notation/p0408/expr-ab4daa0c3f5d68.png" alt="原书行内公式" width="112" height="80" style="width:1.344em;height:auto;vertical-align:-0.173em">对于<img class="inline-scan" src="../notation/p0408/expr-528cf110362a68.png" alt="原书行内公式" width="211" height="73" style="width:2.532em;height:auto;vertical-align:-0.113em">这些点<img class="inline-scan" src="../notation/p0408/expr-81edc0b4196d3e.png" alt="原书行内公式" width="89" height="67" style="width:1.068em;height:auto;vertical-align:-0.029em">且<img class="inline-scan" src="../notation/p0408/expr-32e48d40969507.png" alt="原书行内公式" width="182" height="69" style="width:2.184em;height:auto;vertical-align:-0.053em">在同侧<img class="inline-scan" src="../notation/p0408/expr-838bf17b87e4c2.png" alt="原书行内公式" width="77" height="76" style="width:0.924em;height:auto;vertical-align:-0.173em">对于<img class="inline-scan" src="../notation/p0408/expr-81c155eca73f57.png" alt="原书行内公式" width="211" height="75" style="width:2.532em;height:auto;vertical-align:-0.125em">它们位于两侧。

图 4.32　在 λ = 8/3 的情形下，向量间的关系为 𝐑<sup>∗</sup> = <math><mover accent="true"><mrow><mi>PP″</mi></mrow><mo stretchy="true">→</mo></mover></math> = λ<math><mover accent="true"><mrow><mi>PP′</mi></mrow><mo stretchy="true">→</mo></mover></math>。

若 <img class="inline-scan" src="../notation/p0408/m009.png" alt="原书行内记号" width="45" height="66" style="width:0.540em;height:auto;vertical-align:-0.017em"> 为正且 <img class="inline-scan" src="../notation/p0408/m008.png" alt="原书行内记号" width="333" height="66" style="width:3.996em;height:auto;vertical-align:-0.029em">，则称向量 <img class="inline-scan" src="../notation/p0408/m006.png" alt="原书行内记号" width="364" height="83" style="width:4.368em;height:auto;vertical-align:-0.233em"> 与 <img class="inline-scan" src="../notation/p0408/m007.png" alt="原书行内记号" width="501" height="85" style="width:6.012em;height:auto;vertical-align:-0.233em"> 同向；若

[![原书图文，第 383 页](../../scans/p0408/b003.png)](../../scans/p0408/b003.png)

). <img class="inline-scan" src="../notation/p0408/expr-11aed69315e1af.png" alt="原书行内公式" width="157" height="70" style="width:1.884em;height:auto;vertical-align:-0.089em">如果 <img class="inline-scan" src="../notation/p0408/expr-fd3f24a37f8511.png" alt="原书行内公式" width="274" height="74" style="width:3.288em;height:auto;vertical-align:-0.149em">，这意味着 <img class="inline-scan" src="../notation/p0408/expr-e84f554ee17266.png" alt="原书行内公式" width="317" height="63" style="width:3.804em;height:auto;vertical-align:-0.017em"> 也成立。若 <img class="inline-scan" src="../notation/p0408/expr-150b663357b64f.png" alt="原书行内公式" width="273" height="76" style="width:3.276em;height:auto;vertical-align:-0.173em">，则 <img class="inline-scan" src="../../scans/p0408/i004.png" alt="原书行内记号" width="101" height="61" style="width:1.212em;height:auto;vertical-align:-0.012em"> 与 <img class="inline-scan" src="../notation/p0408/m010.png" alt="原书行内记号" width="61" height="62" style="width:0.728em;height:auto;vertical-align:-0.029em"> 同向的充分必要条件是

[![原书图文，第 383 页](../../scans/p0408/b004.png)](../../scans/p0408/b004.png)

我们称这些量

[![原书图文，第 383 页](../../scans/p0408/b005.png)](../../scans/p0408/b005.png)

它们确定了向量 <img class="inline-scan" src="../notation/p0408/m011.png" alt="原书行内记号" width="60" height="61" style="width:0.720em;height:auto;vertical-align:-0.005em"> 的方向，<img class="inline-scan" src="../notation/p0408/m012.png" alt="原书行内记号" width="90" height="74" style="width:1.080em;height:auto;vertical-align:-0.149em"> 的方向余弦。它们当然在 <img class="inline-scan" src="../notation/p0408/m013.png" alt="原书行内记号" width="272" height="90" style="width:3.264em;height:auto;vertical-align:-0.125em"> 处未定义。由于 <img class="inline-scan" src="../notation/p0408/m014.png" alt="原书行内记号" width="449" height="84" style="width:5.388em;height:auto;vertical-align:-0.233em">，我们总能找到一个角 <img class="inline-scan" src="../notation/p0408/m015.png" alt="原书行内记号" width="40" height="42" style="width:0.480em;height:auto;vertical-align:-0.016em"> 和一个相应的角 <img class="inline-scan" src="../notation/p0408/m016.png" alt="原书行内记号" width="463" height="86" style="width:5.556em;height:auto;vertical-align:-0.220em">，使得

[![原书图文，第 383 页](../../scans/p0408/b006.png)](../../scans/p0408/b006.png)

<a id="page-409"></a>

## 第 384 页

[原始扫描页](../../scans/p0409.png)

角 <img class="inline-scan" src="../../scans/p0409/i001.png" alt="原书行内记号" width="42" height="39" style="width:0.494em;height:auto;vertical-align:-0.024em"> 称为 <img class="inline-scan" src="../notation/p0409/m001.png" alt="原书行内记号" width="61" height="61" style="width:0.718em;height:auto;vertical-align:-0.017em"> 的方向角（图 <img class="inline-scan" src="../notation/p0409/m002.png" alt="原书行内记号" width="195" height="79" style="width:2.294em;height:auto;vertical-align:-0.217em">）。它由下

[![原书图文，第 384 页](../../scans/p0409/b001.png)](../../scans/p0409/b001.png)

唯一地，仅相差 <img class="inline-scan" src="../notation/p0409/expr-545bc40a3a16d9.png" alt="原书行内公式" width="69" height="39" style="width:0.812em;height:auto;vertical-align:-0.039em"> 的偶数倍。对于 <img class="inline-scan" src="../notation/p0409/expr-7e384c5d70c1e7.png" alt="原书行内公式" width="315" height="98" style="width:3.706em;height:auto;vertical-align:-0.016em">，我们有。显然，<img class="inline-scan" src="../notation/p0409/m003.png" alt="原书行内记号" width="42" height="41" style="width:0.494em;height:auto;vertical-align:-0.028em"> 是正 <i>x</i> 轴与从 <img class="inline-scan" src="../notation/p0409/m004.png" alt="原书行内记号" width="59" height="60" style="width:0.694em;height:auto;vertical-align:-0.040em"> 到 <img class="inline-scan" src="../notation/p0409/m005.png" alt="原书行内记号" width="98" height="68" style="width:1.153em;height:auto;vertical-align:-0.064em"> 的线之间的夹角。更精确地说，是将正 <i>x</i> 轴绕原点旋转 <img class="inline-scan" src="../../scans/p0409/i007.png" alt="原书行内记号" width="40" height="38" style="width:0.471em;height:auto;vertical-align:-0.012em"> 角（若逆时针旋转则计为正），

[![原书图文，第 384 页](../../scans/p0409/b002.png)](../../scans/p0409/b002.png)

若沿顺时针方向转动，角度则取负号。这样，坐标轴就取得从 <img class="inline-scan" src="../notation/p0409/m007.png" alt="原书行内记号" width="58" height="60" style="width:0.682em;height:auto;vertical-align:-0.004em"> 指向 P′ 的方向。

图 4.33　向量 <math><mover accent="true"><mrow><mi>PP′</mi></mrow><mo stretchy="true">→</mo></mover></math> 的方向余弦 ξ、η 及其方向角。

相反向量 <img class="inline-scan" src="../notation/p0409/m009.png" alt="原书行内记号" width="605" height="82" style="width:7.118em;height:auto;vertical-align:-0.227em"> 的方向余弦为 <img class="inline-scan" src="../notation/p0409/m010.png" alt="原书行内记号" width="116" height="72" style="width:1.365em;height:auto;vertical-align:-0.110em"> 和 <img class="inline-scan" src="../../scans/p0409/i008.png" alt="原书行内记号" width="115" height="59" style="width:1.353em;height:auto;vertical-align:-0.235em">，其方向角与 <img class="inline-scan" src="../../scans/p0409/i009.png" alt="原书行内记号" width="42" height="39" style="width:0.494em;height:auto;vertical-align:-0.012em"> 相差 π 的奇数倍。

[![原书图文，第 384 页](../../scans/p0409/b003.png)](../../scans/p0409/b003.png)

如果向量 <b>R</b> = <math><mover><mrow><mi>P</mi><mi>P′</mi></mrow><mo>→</mo></mover></math> 的起点 P 就是原点，那么 <b>R</b> 的方向角 α 就是 P′ 的极角 θ。

**b. 向量的加法与乘法**

**向量的和**　我们用平移来定义向量，也就是把向量看作平面上点的某种映射。任意两个映射都可以依次施行，从而复合为一个映射。若第一个映射将 P 映为 P′，第二个映射将 P′ 映为 P″，则复合映射将 P 映为 P″。

[![原书图文，第 384 页](../../scans/p0409/b004.png)](../../scans/p0409/b004.png)

在二维向量 <img class="inline-scan" src="../notation/p0409/expr-ded6ecf202dfd1.png" alt="原书行内公式" width="366" height="80" style="width:4.306em;height:auto;vertical-align:-0.227em"> 和 <img class="inline-scan" src="../notation/p0409/expr-5cb0850a24cdc4.png" alt="原书行内公式" width="501" height="80" style="width:5.894em;height:auto;vertical-align:-0.216em"> 的情况下，向量 <img class="inline-scan" src="../notation/p0409/expr-4c8e3c0e5119e3.png" alt="原书行内公式" width="62" height="61" style="width:0.729em;height:auto;vertical-align:-0.016em"> 将点 <img class="inline-scan" src="../notation/p0409/expr-ee815e78d444c3.png" alt="原书行内公式" width="359" height="81" style="width:4.224em;height:auto;vertical-align:-0.192em"> 映为点 <a class="formula-context" data-focus="0.70758,0.31630,0.98913,0.64747" href="../../scans/p0409/b004.png" aria-label="在原书图中定位此式">见原式</a>，而 <img class="inline-scan" src="../notation/p0409/expr-a27a8e00c1b288.png" alt="原书行内公式" width="103" height="62" style="width:1.212em;height:auto;vertical-align:-0.004em"> 将 <img class="inline-scan" src="../notation/p0409/expr-3bd82d2a42d4c0.png" alt="原书行内公式" width="77" height="66" style="width:0.906em;height:auto;vertical-align:0.008em"> 映为 <img class="inline-scan" src="../notation/p0409/expr-59c77a80e23821.png" alt="原书行内公式" width="1175" height="83" style="width:13.824em;height:auto;vertical-align:-0.192em">。是

<a id="page-410"></a>

## 第 385 页

[原始扫描页](../../scans/p0410.png)

由此从 P 到 <img class="inline-scan" src="../../scans/p0410/i001.png" alt="原书行内记号" width="87" height="63" style="width:1.024em;height:auto;vertical-align:-0.012em"> 的映射再次是一个仿射变换；我们称其为

[![原书图文，第 385 页](../../scans/p0410/b001.png)](../../scans/p0410/b001.png)

向量 <img class="inline-scan" src="../notation/p0410/expr-32a3a0adbdd6b2.png" alt="原书行内公式" width="305" height="68" style="width:3.588em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0410/expr-29b793451c3b1e.png" alt="原书行内公式" width="410" height="81" style="width:4.824em;height:auto;vertical-align:-0.181em"> 的和或合向量，记为 <img class="inline-scan" src="../notation/p0410/m001.png" alt="原书行内记号" width="276" height="73" style="width:3.247em;height:auto;vertical-align:-0.122em">（图 <img class="inline-scan" src="../notation/p0410/m002.png" alt="原书行内记号" width="228" height="82" style="width:2.682em;height:auto;vertical-align:-0.217em">）。和的分量是 <img class="inline-scan" src="../notation/p0410/m003.png" alt="原书行内记号" width="241" height="73" style="width:2.835em;height:auto;vertical-align:-0.111em"> 与

[![原书图文，第 385 页](../../scans/p0410/b002.png)](../../scans/p0410/b002.png)

<img class="inline-scan" src="../notation/p0410/expr-a73ce69b8ea915.png" alt="原书行内公式" width="274" height="73" style="width:3.224em;height:auto;vertical-align:-0.134em"> 因此，我们关于两个向量之和的定义是：或者，如果我们用向量的分量来描述它们，

[![原书图文，第 385 页](../../scans/p0410/b003.png)](../../scans/p0410/b003.png)

若令 𝐑<sup>∗</sup> 与 𝐑 有相同的起点，例如令 𝐑<sup>∗</sup> = <math><mover accent="true"><mrow><mi>PP‴</mi></mrow><mo stretchy="true">→</mo></mover></math>，则 <img class="inline-scan" src="../notation/p0410/m004.png" alt="原书行内记号" width="375" height="79" style="width:4.412em;height:auto;vertical-align:-0.193em"> 和 <img class="inline-scan" src="../notation/p0410/m005.png" alt="原书行内记号" width="80" height="66" style="width:0.941em;height:auto;vertical-align:-0.028em"> 这四个点构成平行四边形的顶点。从 <img class="inline-scan" src="../../scans/p0410/i004.png" alt="原书行内记号" width="54" height="59" style="width:0.635em;height:auto;vertical-align:-0.024em"> 出发的两条边表示向量 𝐑 和 𝐑<sup>∗</sup>；从 <img class="inline-scan" src="../../scans/p0410/i007.png" alt="原书行内记号" width="56" height="59" style="width:0.659em;height:auto;vertical-align:-0.012em"> 出发的对角线表示和 <img class="inline-scan" src="../notation/p0410/m006.png" alt="原书行内记号" width="285" height="71" style="width:3.353em;height:auto;vertical-align:-0.146em">。这就是向量求和的“平行四边形作图法”。

图 4.34　向量 <math><mover accent="true"><mrow><mi>PP′</mi></mrow><mo stretchy="true">→</mo></mover></math> = (a, b) 与 <math><mover accent="true"><mrow><mi>P′P″</mi></mrow><mo stretchy="true">→</mo></mover></math> = (a<sup>∗</sup>, b<sup>∗</sup>) 的相加。

向量的和满足算术的交换律与结合律，因为向量的加法仅相当于对应分量的加法（图 <img class="inline-scan" src="../../scans/p0410/i013.png" alt="原书行内记号" width="191" height="78" style="width:2.247em;height:auto;vertical-align:-0.200em">）。此外，它们还满足乘法对 <img class="inline-scan" src="../notation/p0410/m008.png" alt="原书行内记号" width="42" height="43" style="width:0.509em;height:auto;vertical-align:-0.041em"> 两个向量的和以及 <img class="inline-scan" src="../../scans/p0410/i015.png" alt="原书行内记号" width="41" height="41" style="width:0.497em;height:auto;vertical-align:-0.036em"> 数 A 和 <img class="inline-scan" src="../notation/p0410/m010.png" alt="原书行内记号" width="136" height="79" style="width:1.648em;height:auto;vertical-align:-0.211em"> 向量与两个数 A、<img class="inline-scan" src="../../scans/p0410/i018.png" alt="原书行内记号" width="79" height="59" style="width:0.958em;height:auto;vertical-align:-0.230em"> 的分配律。

[![原书图文，第 385 页](../../scans/p0410/b004.png)](../../scans/p0410/b004.png)

<img class="inline-scan" src="../../scans/p0410/i019.png" alt="原书行内记号" width="20" height="29" style="width:0.286em;height:auto;vertical-align:0.300em">这个“和”实际上是定义在 [第 52 页](chapter-01.md#page-77)。 上的两个映射的“符号积”。求和符号在此更为自然，因为它对应于分量的加法。<img class="inline-scan" src="../../scans/p0410/i021.png" alt="原书行内记号" width="21" height="30" style="width:0.300em;height:auto;vertical-align:0.314em"> 为了在方程中区分向量与数，我们总是让数写在向量的前面来表示乘积；组合 <img class="inline-scan" src="../../scans/p0410/i022.png" alt="原书行内记号" width="83" height="53" style="width:1.186em;height:auto;vertical-align:0.014em"> 将不会被使用，尽管它可以由 <img class="inline-scan" src="../../scans/p0410/i023.png" alt="原书行内记号" width="290" height="55" style="width:4.143em;height:auto;vertical-align:-0.014em"> 定义。

<a id="page-411"></a>

## 第 386 页

[原始扫描页](../../scans/p0411.png)

[![原书图文，第 386 页](../../scans/p0411/b001.png)](../../scans/p0411/b001.png)

图 4.35　向量加法的交换律和结合律。

图 4.36　<math><mover accent="true"><mrow><mi>PP′</mi></mrow><mo stretchy="true">→</mo></mover></math> = <math><mover accent="true"><mrow><mi>OP′</mi></mrow><mo stretchy="true">→</mo></mover></math> − <math><mover accent="true"><mrow><mi>OP</mi></mrow><mo stretchy="true">→</mo></mover></math>。

图 4.37　<math><mover accent="true"><mrow><mi>PQ</mi></mrow><mo stretchy="true">→</mo></mover></math> = <math><mover accent="true"><mrow><mi>PA</mi></mrow><mo stretchy="true">→</mo></mover></math> + <math><mover accent="true"><mrow><mi>AB</mi></mrow><mo stretchy="true">→</mo></mover></math> + <math><mover accent="true"><mrow><mi>BC</mi></mrow><mo stretchy="true">→</mo></mover></math> + ⋯ + <math><mover accent="true"><mrow><mi>FQ</mi></mrow><mo stretchy="true">→</mo></mover></math>。

<a id="page-412"></a>

## 第 387 页

[原始扫描页](../../scans/p0412.png)

这些规则使我们能够用位置 <img class="inline-scan" src="../notation/p0412/expr-141cee499749fb.png" alt="原书行内公式" width="144" height="99" style="width:1.678em;height:auto;vertical-align:-0.051em"> 来表示一个向量。

[![原书图文，第 387 页](../../scans/p0412/b001.png)](../../scans/p0412/b001.png)

点 <img class="inline-scan" src="../notation/p0412/m003.png" alt="原书行内记号" width="59" height="62" style="width:0.687em;height:auto;vertical-align:-0.027em"> 与点 <img class="inline-scan" src="../notation/p0412/m004.png" alt="原书行内记号" width="80" height="68" style="width:0.932em;height:auto;vertical-align:-0.039em"> 的向量 <img class="inline-scan" src="../notation/p0412/m001.png" alt="原书行内记号" width="115" height="63" style="width:1.340em;height:auto;vertical-align:-0.039em"> 与 <img class="inline-scan" src="../notation/p0412/m002.png" alt="原书行内记号" width="136" height="68" style="width:1.584em;height:auto;vertical-align:-0.027em">（图 <img class="inline-scan" src="../notation/p0412/m005.png" alt="原书行内记号" width="206" height="79" style="width:2.400em;height:auto;vertical-align:-0.225em">）重要的是要认识到，一般地，如果从点 <img class="inline-scan" src="../notation/p0412/m006.png" alt="原书行内记号" width="60" height="61" style="width:0.699em;height:auto;vertical-align:-0.039em"> 经由点 <img class="inline-scan" src="../notation/p0412/m008.png" alt="原书行内记号" width="290" height="75" style="width:3.379em;height:auto;vertical-align:-0.168em">、…、<img class="inline-scan" src="../notation/p0412/m009.png" alt="原书行内记号" width="174" height="74" style="width:2.027em;height:auto;vertical-align:-0.168em"> 到达点 <img class="inline-scan" src="../notation/p0412/m007.png" alt="原书行内记号" width="59" height="80" style="width:0.687em;height:auto;vertical-align:-0.203em">，那么向量 PQ 是

[![原书图文，第 387 页](../../scans/p0412/b002.png)](../../scans/p0412/b002.png)

向量 <img class="inline-scan" src="../notation/p0412/m010.png" alt="原书行内记号" width="458" height="76" style="width:5.336em;height:auto;vertical-align:-0.179em"> 的……与向量 <img class="inline-scan" src="../notation/p0412/m011.png" alt="原书行内记号" width="271" height="78" style="width:3.157em;height:auto;vertical-align:-0.213em"> 的……（图 <img class="inline-scan" src="../notation/p0412/m012.png" alt="原书行内记号" width="197" height="80" style="width:2.295em;height:auto;vertical-align:-0.225em">）。向量间的夹角：由向量 <img class="inline-scan" src="../notation/p0412/m013.png" alt="原书行内记号" width="38" height="65" style="width:0.443em;height:auto;vertical-align:-0.016em"> 与向量 <img class="inline-scan" src="../notation/p0412/m014.png" alt="原书行内记号" width="501" height="81" style="width:5.837em;height:auto;vertical-align:-0.226em"> 所形成的夹角。

[![原书图文，第 387 页](../../scans/p0412/b003.png)](../../scans/p0412/b003.png)

图 4.38　向量 𝐑<sup>∗</sup> 与 𝐑 所成的角 θ。

与 <img class="inline-scan" src="../notation/p0412/expr-dca4459c330dfa.png" alt="原书行内公式" width="365" height="81" style="width:4.252em;height:auto;vertical-align:-0.214em"> 所成的角定义为它们的方向角之差：θ = α<sup>∗</sup> − α。（这里假设 <img class="inline-scan" src="../notation/p0412/expr-6cb1e3df7450a2.png" alt="原书行内公式" width="62" height="62" style="width:0.543em;height:auto;vertical-align:-0.030em"> 和 <a class="formula-context" data-focus="0.79936,0.06159,0.84309,0.17789" href="../../scans/p0412/b003.png" aria-label="在原书图中定位此式">见原式</a> 都不是零向量。）角 θ 同样只能确定到相差一个整数倍的

<img class="inline-scan" src="../notation/p0412/m015.png" alt="原书行内记号" width="93" height="62" style="width:1.083em;height:auto;vertical-align:-0.015em">（图 <img class="inline-scan" src="../notation/p0412/m016.png" alt="原书行内记号" width="174" height="82" style="width:2.027em;height:auto;vertical-align:-0.248em">）绕角度 <img class="inline-scan" src="../../scans/p0412/i006.png" alt="原书行内记号" width="37" height="62" style="width:0.431em;height:auto;vertical-align:0.012em"> 旋转（其中 <img class="inline-scan" src="../notation/p0412/m017.png" alt="原书行内记号" width="39" height="66" style="width:0.454em;height:auto;vertical-align:-0.015em"> 的符号表示……）

[![原书图文，第 387 页](../../scans/p0412/b004.png)](../../scans/p0412/b004.png)

（旋转方向）将 <img class="inline-scan" src="../notation/p0412/expr-441f8b0bbc83a5.png" alt="原书行内公式" width="60" height="61" style="width:0.699em;height:auto;vertical-align:-0.015em"> 的方向变为 <img class="inline-scan" src="../notation/p0412/expr-08d2894eace1a9.png" alt="原书行内公式" width="123" height="65" style="width:1.433em;height:auto;vertical-align:-0.027em"> 的方向。由 <img class="inline-scan" src="../notation/p0412/m018.png" alt="原书行内记号" width="176" height="66" style="width:2.050em;height:auto;vertical-align:-0.027em"> 和 <img class="inline-scan" src="../notation/p0412/m019.png" alt="原书行内记号" width="182" height="76" style="width:2.120em;height:auto;vertical-align:-0.167em"> 唯一确定的量，可立即用 R 与 <img class="inline-scan" src="../notation/p0412/m020.png" alt="原书行内记号" width="100" height="65" style="width:1.165em;height:auto;vertical-align:-0.015em"> 的方向余弦表示：

[![原书图文，第 387 页](../../scans/p0412/b005.png)](../../scans/p0412/b005.png)

每个表达式 <img class="inline-scan" src="../../scans/p0412/i012.png" alt="原书行内记号" width="53" height="55" style="width:0.617em;height:auto;vertical-align:-0.012em"> 中的分母仅是向量长度的乘积 <img class="inline-scan" src="../../scans/p0412/i013.png" alt="原书行内记号" width="104" height="62" style="width:1.212em;height:auto;vertical-align:0.012em">。我们将分子中出现的表达式称为这两个向量的“积”。

<a id="page-413"></a>

## 第 388 页

[原始扫描页](../../scans/p0413.png)

两个向量的内积与外积 我们定义向量 <img class="inline-scan" src="../notation/p0413/m001.png" alt="原书行内记号" width="364" height="79" style="width:4.325em;height:auto;vertical-align:-0.194em"> 与 <img class="inline-scan" src="../notation/p0413/m002.png" alt="原书行内记号" width="501" height="79" style="width:5.952em;height:auto;vertical-align:-0.206em"> 的“标量”或“内”或“点”积为

[![原书图文，第 388 页](../../scans/p0413/b001.png)](../../scans/p0413/b001.png)

而“外”或“外”或“叉”积由

[![原书图文，第 388 页](../../scans/p0413/b002.png)](../../scans/p0413/b002.png)

正如立即证实的那样，内积与外积均满足分配律与结合律：

图 4.39　向量积 <img class="inline-scan" src="../notation/p0413/m004.png" alt="原书行内记号" width="734" height="71" style="width:10.242em;height:auto;vertical-align:-0.229em"> 是三角形 PQQ<sup>∗</sup> 面积的两倍。

乘法的交换律对内积也成立。

[![原书图文，第 388 页](../../scans/p0413/b003.png)](../../scans/p0413/b003.png)

然而，对于外积，若因子为

[![原书图文，第 388 页](../../scans/p0413/b004.png)](../../scans/p0413/b004.png)

赋予 R 和 <img class="inline-scan" src="../notation/p0413/m005.png" alt="原书行内记号" width="101" height="63" style="width:1.200em;height:auto;vertical-align:-0.017em"> 相同的初始点，<img class="inline-scan" src="../notation/p0413/m006.png" alt="原书行内记号" width="750" height="79" style="width:8.911em;height:auto;vertical-align:-0.219em"> 我们可以将 <img class="inline-scan" src="../../scans/p0413/i001.png" alt="原书行内记号" width="227" height="61" style="width:2.697em;height:auto;vertical-align:-0.024em"> 解释为投影 <img class="inline-scan" src="../../scans/p0413/i002.png" alt="原书行内记号" width="271" height="64" style="width:3.220em;height:auto;vertical-align:-0.036em"> 的段 <img class="inline-scan" src="../notation/p0413/m007.png" alt="原书行内记号" width="162" height="78" style="width:1.925em;height:auto;vertical-align:-0.195em"> 到段 <img class="inline-scan" src="../../scans/p0413/i004.png" alt="原书行内记号" width="141" height="75" style="width:1.675em;height:auto;vertical-align:-0.190em"> 的乘积，乘以该段的长度 <img class="inline-scan" src="../../scans/p0413/i005.png" alt="原书行内记号" width="31" height="40" style="width:0.368em;height:auto;vertical-align:0.012em">。外积 <img class="inline-scan" src="../../scans/p0413/i006.png" alt="原书行内记号" width="271" height="61" style="width:3.220em;height:auto;vertical-align:0.000em"> 等于有向三角形 <img class="inline-scan" src="../notation/p0413/m008.png" alt="原书行内记号" width="255" height="79" style="width:3.030em;height:auto;vertical-align:-0.219em"> 面积的两倍；若顶点 <img class="inline-scan" src="../notation/p0413/m009.png" alt="原书行内记号" width="230" height="79" style="width:2.733em;height:auto;vertical-align:-0.219em"> 按逆时针方向排列，则取正号；若按顺时针方向排列，则取负号。

[![原书图文，第 388 页](../../scans/p0413/b005.png)](../../scans/p0413/b005.png)

<img class="inline-scan" src="../../scans/p0413/i009.png" alt="原书行内记号" width="20" height="29" style="width:0.279em;height:auto;vertical-align:0.307em"> 按照我们的定义，内积与外积实际上都是“标量”。术语“标量积”专指内积，因为在三维空间中，外积的对应物是一个向量。

<a id="page-414"></a>

## 第 389 页

[原始扫描页](../../scans/p0414.png)

对任意向量 <img class="inline-scan" src="../notation/p0414/m001.png" alt="原书行内记号" width="366" height="81" style="width:4.349em;height:auto;vertical-align:-0.218em">

[![原书图文，第 389 页](../../scans/p0414/b001.png)](../../scans/p0414/b001.png)

是向量的长度的平方。因此，<img class="inline-scan" src="../../scans/p0414/i002.png" alt="原书行内记号" width="184" height="59" style="width:2.186em;height:auto;vertical-align:-0.024em"> 为正，除非 <img class="inline-scan" src="../../scans/p0414/i003.png" alt="原书行内记号" width="273" height="62" style="width:3.244em;height:auto;vertical-align:-0.024em">；另一方面，<img class="inline-scan" src="../../scans/p0414/i004.png" alt="原书行内记号" width="231" height="59" style="width:2.745em;height:auto;vertical-align:0.000em"> 恒为零。两个非零向量相互正交的条件是 <img class="inline-scan" src="../../scans/p0414/i005.png" alt="原书行内记号" width="398" height="60" style="width:4.729em;height:auto;vertical-align:0.012em">，而当它们平行（即具有相同或相反的方向）时，如果

[![原书图文，第 389 页](../../scans/p0414/b002.png)](../../scans/p0414/b002.png)

直线的方程 我们可以很容易地写出通过两点的直线方程，并

[![原书图文，第 389 页](../../scans/p0414/b003.png)](../../scans/p0414/b003.png)

过定点且具给定方向的直线的方程，如图 4.40 所示。直线的向量表示法。

记法。若 <img class="inline-scan" src="../notation/p0414/m002.png" alt="原书行内记号" width="867" height="80" style="width:10.301em;height:auto;vertical-align:-0.195em"> 与 <img class="inline-scan" src="../notation/p0414/m003.png" alt="原书行内记号" width="439" height="79" style="width:5.216em;height:auto;vertical-align:-0.171em"> 为三点且满足 <img class="inline-scan" src="../notation/p0414/m004.png" alt="原书行内记号" width="285" height="76" style="width:3.386em;height:auto;vertical-align:-0.207em">，则 <img class="inline-scan" src="../notation/p0414/m005.png" alt="原书行内记号" width="57" height="60" style="width:0.677em;height:auto;vertical-align:-0.017em"> 位于过 <img class="inline-scan" src="../notation/p0414/m006.png" alt="原书行内记号" width="83" height="77" style="width:0.986em;height:auto;vertical-align:-0.195em"> 与 <img class="inline-scan" src="../notation/p0414/m007.png" alt="原书行内记号" width="81" height="77" style="width:0.962em;height:auto;vertical-align:-0.195em"> 的直线上，当向量 <img class="inline-scan" src="../notation/p0414/m008.png" alt="原书行内记号" width="139" height="78" style="width:1.651em;height:auto;vertical-align:-0.230em"> 与 <img class="inline-scan" src="../notation/p0414/m009.png" alt="原书行内记号" width="162" height="78" style="width:1.925em;height:auto;vertical-align:-0.230em"> 平行；即，若 <img class="inline-scan" src="../notation/p0414/expr-c9a485e364f0f6.png" alt="原书行内公式" width="725" height="117" style="width:8.614em;height:auto;vertical-align:-0.207em"> 与 <img class="inline-scan" src="../notation/p0414/expr-adbf8f69192542.png" alt="原书行内公式" width="353" height="119" style="width:4.194em;height:auto;vertical-align:-0.219em"> 为这三点的位矢，则该条件取如下形式：

[![原书图文，第 389 页](../../scans/p0414/b004.png)](../../scans/p0414/b004.png)

或将点的坐标代入位置向量，即可得到直线的通常形式方程（图 <img class="inline-scan" src="../../scans/p0414/i006.png" alt="原书行内记号" width="204" height="77" style="width:2.424em;height:auto;vertical-align:-0.178em">）。

[![原书图文，第 389 页](../../scans/p0414/b005.png)](../../scans/p0414/b005.png)

<a id="page-415"></a>

## 第 390 页

[原始扫描页](../../scans/p0415.png)

与其规定直线上的两个点，不如规定一个点 <img class="inline-scan" src="../notation/p0415/m001.png" alt="原书行内记号" width="83" height="77" style="width:0.996em;height:auto;vertical-align:-0.209em">，并要求该直线平行于一个向量 <img class="inline-scan" src="../notation/p0415/m002.png" alt="原书行内记号" width="376" height="82" style="width:4.512em;height:auto;vertical-align:-0.257em">。显然，此时直线的方程为

[![原书图文，第 390 页](../../scans/p0415/b001.png)](../../scans/p0415/b001.png)

或者，对于 <img class="inline-scan" src="../notation/p0415/expr-669775412385e3.png" alt="原书行内公式" width="340" height="117" style="width:4.080em;height:auto;vertical-align:-0.197em">，我们得到前述方程。

直线的距离 <img class="inline-scan" src="../../scans/p0415/i005.png" alt="原书行内记号" width="46" height="64" style="width:0.552em;height:auto;vertical-align:0.000em"> 也可以用向量记号表示。显然，<img class="inline-scan" src="../../scans/p0415/i006.png" alt="原书行内记号" width="47" height="63" style="width:0.564em;height:auto;vertical-align:-0.012em"> 乘以向量的长度

[![原书图文，第 390 页](../../scans/p0415/b002.png)](../../scans/p0415/b002.png)

<img class="inline-scan" src="../notation/p0415/m003.png" alt="原书行内记号" width="160" height="79" style="width:1.920em;height:auto;vertical-align:-0.209em"> 是三角形 <img class="inline-scan" src="../notation/p0415/m004.png" alt="原书行内记号" width="239" height="79" style="width:2.868em;height:auto;vertical-align:-0.233em"> 面积的两倍。因此，此处 <img class="inline-scan" src="../notation/p0415/m005.png" alt="原书行内记号" width="48" height="63" style="width:0.576em;height:auto;vertical-align:0.008em"> 在点 <img class="inline-scan" src="../notation/p0415/m006.png" alt="原书行内记号" width="306" height="78" style="width:3.672em;height:auto;vertical-align:-0.220em"> 按逆时针顺序排列时取正号。

坐标向量。一个向量 <img class="inline-scan" src="../../scans/p0415/i007.png" alt="原书行内记号" width="365" height="78" style="width:4.380em;height:auto;vertical-align:-0.204em"> 显然可以表示为形式

[![原书图文，第 390 页](../../scans/p0415/b003.png)](../../scans/p0415/b003.png)

其中，我们用 <img class="inline-scan" src="../notation/p0415/m007.png" alt="原书行内记号" width="24" height="63" style="width:0.288em;height:auto;vertical-align:-0.029em"> 和 <img class="inline-scan" src="../notation/p0415/m008.png" alt="原书行内记号" width="29" height="79" style="width:0.348em;height:auto;vertical-align:-0.221em"> 表示“坐标向量”。如此，<img class="inline-scan" src="../../scans/p0415/i008.png" alt="原书行内记号" width="59" height="60" style="width:0.708em;height:auto;vertical-align:0.012em"> 被分解为两个向量 <img class="inline-scan" src="../notation/p0415/m009.png" alt="原书行内记号" width="66" height="63" style="width:0.792em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0415/m010.png" alt="原书行内记号" width="64" height="79" style="width:0.768em;height:auto;vertical-align:-0.196em">，它们分别指向 <i>x</i> 轴和 <i>y</i> 轴的方向。<img class="inline-scan" src="../notation/p0415/m015.png" alt="原书行内记号" width="61" height="62" style="width:0.731em;height:auto;vertical-align:-0.041em"> 的分量 <img class="inline-scan" src="../notation/p0415/m013.png" alt="原书行内记号" width="43" height="44" style="width:0.515em;height:auto;vertical-align:-0.041em"> 和 <img class="inline-scan" src="../notation/p0415/m014.png" alt="原书行内记号" width="43" height="65" style="width:0.515em;height:auto;vertical-align:-0.041em"> 仅仅是这两个向量的（带符号）长度。

在应用中，人们经常需要将一个向量 <img class="inline-scan" src="../notation/p0415/m016.png" alt="原书行内记号" width="61" height="62" style="width:0.732em;height:auto;vertical-align:-0.029em"> 表示为两个给定正交（即相互垂直）方向上向量的和。为此，最好引入两个单位向量（即长度为 <img class="inline-scan" src="../notation/p0415/m017.png" alt="原书行内记号" width="112" height="81" style="width:1.344em;height:auto;vertical-align:-0.245em"> 和 <img class="inline-scan" src="../notation/p0415/m018.png" alt="原书行内记号" width="47" height="64" style="width:0.564em;height:auto;vertical-align:-0.053em"> 且方向给定的向量）。所需的对 <img class="inline-scan" src="../../scans/p0415/i014.png" alt="原书行内记号" width="60" height="60" style="width:0.720em;height:auto;vertical-align:0.000em"> 的分解，若能将 <img class="inline-scan" src="../../scans/p0415/i015.png" alt="原书行内记号" width="60" height="60" style="width:0.720em;height:auto;vertical-align:0.024em"> 表示为如下形式，即可实现：

[![原书图文，第 390 页](../../scans/p0415/b004.png)](../../scans/p0415/b004.png)

用适当的标量 <img class="inline-scan" src="../notation/p0415/m019.png" alt="原书行内记号" width="300" height="79" style="width:3.600em;height:auto;vertical-align:-0.209em"> 图 <img class="inline-scan" src="../notation/p0415/m020.png" alt="原书行内记号" width="193" height="79" style="width:2.316em;height:auto;vertical-align:-0.209em">。很容易求出这些值。

[![原书图文，第 390 页](../../scans/p0415/b005.png)](../../scans/p0415/b005.png)

若存在 <img class="inline-scan" src="../notation/p0415/m023.png" alt="原书行内记号" width="61" height="61" style="width:0.732em;height:auto;vertical-align:-0.005em"> 的表示，则 <img class="inline-scan" src="../notation/p0415/m021.png" alt="原书行内记号" width="57" height="61" style="width:0.684em;height:auto;vertical-align:0.007em"> 与 <img class="inline-scan" src="../notation/p0415/m022.png" alt="原书行内记号" width="58" height="61" style="width:0.696em;height:auto;vertical-align:-0.005em">。因为，根据假设，向量 <img class="inline-scan" src="../notation/p0415/m024.png" alt="原书行内记号" width="34" height="62" style="width:0.408em;height:auto;vertical-align:-0.040em"> 和 <img class="inline-scan" src="../notation/p0415/m025.png" alt="原书行内记号" width="42" height="62" style="width:0.504em;height:auto;vertical-align:-0.040em"> 是正交的单位向量，其长度为 <img class="inline-scan" src="../notation/p0415/m026.png" alt="原书行内记号" width="54" height="77" style="width:0.648em;height:auto;vertical-align:-0.184em">，因此

[![原书图文，第 390 页](../../scans/p0415/b006.png)](../../scans/p0415/b006.png)

<a id="page-416"></a>

## 第 391 页

[原始扫描页](../../scans/p0416.png)

对 <img class="inline-scan" src="../notation/p0416/m001.png" alt="原书行内记号" width="287" height="86" style="width:3.410em;height:auto;vertical-align:-0.289em"> 分别与 <img class="inline-scan" src="../notation/p0416/m002.png" alt="原书行内记号" width="132" height="75" style="width:1.568em;height:auto;vertical-align:-0.194em"> 作标量积，我们立即得出 <img class="inline-scan" src="../notation/p0416/m003.png" alt="原书行内记号" width="56" height="62" style="width:0.665em;height:auto;vertical-align:-0.039em"> 和 <img class="inline-scan" src="../notation/p0416/m004.png" alt="原书行内记号" width="58" height="61" style="width:0.689em;height:auto;vertical-align:-0.028em"> 必须取值

[![原书图文，第 391 页](../../scans/p0416/b001.png)](../../scans/p0416/b001.png)

用文字来说，<img class="inline-scan" src="../notation/p0416/m005.png" alt="原书行内记号" width="56" height="60" style="width:0.665em;height:auto;vertical-align:-0.004em"> 和 <img class="inline-scan" src="../notation/p0416/m006.png" alt="原书行内记号" width="58" height="62" style="width:0.689em;height:auto;vertical-align:-0.016em"> 是在给定方向下表示 <img class="inline-scan" src="../../scans/p0416/i004.png" alt="原书行内记号" width="58" height="59" style="width:0.689em;height:auto;vertical-align:0.000em"> 的线段的（有向）长度。

将 <img class="inline-scan" src="../../scans/p0416/i005.png" alt="原书行内记号" width="58" height="59" style="width:0.689em;height:auto;vertical-align:0.000em"> 写成 <img class="inline-scan" src="../notation/p0416/m008.png" alt="原书行内记号" width="35" height="63" style="width:0.416em;height:auto;vertical-align:-0.039em"> 与 <img class="inline-scan" src="../notation/p0416/m009.png" alt="原书行内记号" width="47" height="63" style="width:0.558em;height:auto;vertical-align:-0.039em"> 的线性组合 <img class="inline-scan" src="../notation/p0416/m007.png" alt="原书行内记号" width="135" height="81" style="width:1.604em;height:auto;vertical-align:-0.230em"> 的可能性

[![原书图文，第 391 页](../../scans/p0416/b002.png)](../../scans/p0416/b002.png)

由 <img class="inline-scan" src="../notation/p0416/m011.png" alt="原书行内记号" width="59" height="61" style="width:0.701em;height:auto;vertical-align:-0.017em"> 的 <img class="inline-scan" src="../notation/p0416/m010.png" alt="原书行内记号" width="137" height="81" style="width:1.628em;height:auto;vertical-align:-0.207em"> 表示式，其中 <img class="inline-scan" src="../notation/p0416/m012.png" alt="原书行内记号" width="24" height="62" style="width:0.285em;height:auto;vertical-align:-0.029em"> 和 <img class="inline-scan" src="../notation/p0416/m013.png" alt="原书行内记号" width="50" height="79" style="width:0.594em;height:auto;vertical-align:-0.219em"> 给出，若我们能如图 4.40 所示。

证明 <img class="inline-scan" src="../notation/p0416/m014.png" alt="原书行内记号" width="24" height="61" style="width:0.285em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0416/m015.png" alt="原书行内记号" width="27" height="78" style="width:0.321em;height:auto;vertical-align:-0.218em"> 本身可以用 <img class="inline-scan" src="../notation/p0416/m016.png" alt="原书行内记号" width="36" height="61" style="width:0.428em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0416/m017.png" alt="原书行内记号" width="65" height="62" style="width:0.772em;height:auto;vertical-align:-0.016em"> 表示。然而，<a class="formula-context" data-focus="0.15400,0.00000,0.45651,0.24061" href="../../scans/p0416/b003.png" aria-label="在原书图中定位此式">见原式</a> 可以写成：

[![原书图文，第 391 页](../../scans/p0416/b003.png)](../../scans/p0416/b003.png)

由于 <img class="inline-scan" src="../notation/p0416/m018.png" alt="原书行内记号" width="137" height="81" style="width:1.628em;height:auto;vertical-align:-0.230em">，数量 <img class="inline-scan" src="../notation/p0416/m019.png" alt="原书行内记号" width="359" height="84" style="width:4.265em;height:auto;vertical-align:-0.253em"> 必须满足所谓的正交关系。

[![原书图文，第 391 页](../../scans/p0416/b004.png)](../../scans/p0416/b004.png)

若将方程 <img class="inline-scan" src="../notation/p0416/m020.png" alt="原书行内记号" width="138" height="80" style="width:1.640em;height:auto;vertical-align:-0.219em"> 中的第一项乘以 <img class="inline-scan" src="../notation/p0416/m021.png" alt="原书行内记号" width="57" height="78" style="width:0.677em;height:auto;vertical-align:-0.159em">，将第二项乘以 <img class="inline-scan" src="../../scans/p0416/i010.png" alt="原书行内记号" width="64" height="81" style="width:0.760em;height:auto;vertical-align:-0.214em">，然后相减，可得

[![原书图文，第 391 页](../../scans/p0416/b005.png)](../../scans/p0416/b005.png)

<a id="page-417"></a>

## 第 392 页

[原始扫描页](../../scans/p0417.png)

同样地，

[![原书图文，第 392 页](../../scans/p0417/b001.png)](../../scans/p0417/b001.png)

此处，对于相互垂直的单位向量 <img class="inline-scan" src="../notation/p0417/m001.png" alt="原书行内记号" width="34" height="62" style="width:0.408em;height:auto;vertical-align:-0.053em"> 和 <img class="inline-scan" src="../notation/p0417/m002.png" alt="原书行内记号" width="47" height="61" style="width:0.564em;height:auto;vertical-align:-0.065em">

[![原书图文，第 392 页](../../scans/p0417/b002.png)](../../scans/p0417/b002.png)

其中，上标或下标符号的选取取决于将 <img class="inline-scan" src="../notation/p0417/m003.png" alt="原书行内记号" width="34" height="61" style="width:0.408em;height:auto;vertical-align:-0.041em"> 旋转至 <img class="inline-scan" src="../notation/p0417/m004.png" alt="原书行内记号" width="64" height="62" style="width:0.768em;height:auto;vertical-align:-0.053em"> 的 <img class="inline-scan" src="../../scans/p0417/i002.png" alt="原书行内记号" width="110" height="66" style="width:1.320em;height:auto;vertical-align:-0.012em"> 旋转是逆时针还是顺时针方向；无论哪种情况

[![原书图文，第 392 页](../../scans/p0417/b003.png)](../../scans/p0417/b003.png)

公式 <img class="inline-scan" src="../notation/p0417/m005.png" alt="原书行内记号" width="138" height="81" style="width:1.656em;height:auto;vertical-align:-0.209em"> 和 <img class="inline-scan" src="../notation/p0417/m006.png" alt="原书行内记号" width="136" height="81" style="width:1.632em;height:auto;vertical-align:-0.209em"> 表达了 <img class="inline-scan" src="../notation/p0417/m007.png" alt="原书行内记号" width="23" height="62" style="width:0.276em;height:auto;vertical-align:-0.017em"> 和 <img class="inline-scan" src="../notation/p0417/m008.png" alt="原书行内记号" width="26" height="78" style="width:0.312em;height:auto;vertical-align:-0.221em"> 关于 <img class="inline-scan" src="../notation/p0417/m009.png" alt="原书行内记号" width="34" height="65" style="width:0.408em;height:auto;vertical-align:-0.089em"> 和 <img class="inline-scan" src="../notation/p0417/m010.png" alt="原书行内记号" width="75" height="74" style="width:0.900em;height:auto;vertical-align:-0.197em"> 的表达式，将这些表达式代入 <img class="inline-scan" src="../../scans/p0417/i004.png" alt="原书行内记号" width="135" height="79" style="width:1.620em;height:auto;vertical-align:-0.192em"> 即可证明任意向量 <img class="inline-scan" src="../notation/p0417/m012.png" alt="原书行内记号" width="78" height="61" style="width:0.936em;height:auto;vertical-align:-0.028em"> 的表示公式 <img class="inline-scan" src="../notation/p0417/m011.png" alt="原书行内记号" width="135" height="84" style="width:1.620em;height:auto;vertical-align:-0.269em">。公式 <img class="inline-scan" src="../notation/p0417/m013.png" alt="原书行内记号" width="135" height="82" style="width:1.620em;height:auto;vertical-align:-0.209em"> 也可以解释为向量 <img class="inline-scan" src="../notation/p0417/m014.png" alt="原书行内记号" width="62" height="62" style="width:0.744em;height:auto;vertical-align:-0.017em"> 在一个新坐标系中的表示，该坐标系的坐标轴分别指向 <img class="inline-scan" src="../notation/p0417/m015.png" alt="原书行内记号" width="35" height="62" style="width:0.420em;height:auto;vertical-align:-0.005em"> 和 <img class="inline-scan" src="../notation/p0417/m016.png" alt="原书行内记号" width="64" height="62" style="width:0.768em;height:auto;vertical-align:-0.017em"> 的方向。单位向量的分量同时是向量方向角的余弦。

设 <img class="inline-scan" src="../notation/p0417/expr-bc5a1645009087.png" alt="原书行内公式" width="34" height="61" style="width:0.408em;height:auto;vertical-align:-0.029em"> 与 <a class="formula-context" data-focus="0.15091,0.00000,0.16398,0.24814" href="../../scans/p0417/b004.png" aria-label="在原书图中定位此式">见原式</a> 的方向角分别为 <a class="formula-context" data-focus="0.48339,0.00000,0.50164,0.24814" href="../../scans/p0417/b004.png" aria-label="在原书图中定位此式">见原式</a> 与 <a class="formula-context" data-focus="0.57500,0.00000,0.59417,0.24814" href="../../scans/p0417/b004.png" aria-label="在原书图中定位此式">见原式</a>。则

[![原书图文，第 392 页](../../scans/p0417/b004.png)](../../scans/p0417/b004.png)

这里要么 <a class="formula-context" data-focus="0.19487,0.75567,0.36861,1.00000" href="../../scans/p0417/b004.png" aria-label="在原书图中定位此式">见原式</a>，要么 <a class="formula-context" data-focus="0.43728,0.75567,0.61734,1.00000" href="../../scans/p0417/b004.png" aria-label="在原书图中定位此式">见原式</a>。在第一种情形（对应于右手坐标系 <img class="inline-scan" src="../notation/p0417/m017.png" alt="原书行内记号" width="170" height="78" style="width:2.040em;height:auto;vertical-align:-0.244em">），我们有 <a class="formula-context" data-focus="0.10041,0.01108,0.65753,0.41268" href="../../scans/p0417/b005.png" aria-label="在原书图中定位此式">见原式</a>，因此

[![原书图文，第 392 页](../../scans/p0417/b005.png)](../../scans/p0417/b005.png)

公式 <img class="inline-scan" src="../../scans/p0417/i012.png" alt="原书行内记号" width="135" height="79" style="width:1.620em;height:auto;vertical-align:-0.192em"> 给出了 <img class="inline-scan" src="../../scans/p0417/i013.png" alt="原书行内记号" width="57" height="60" style="width:0.684em;height:auto;vertical-align:-0.036em"> 的分量，这些分量相对于坐标向量 <img class="inline-scan" src="../notation/p0417/m018.png" alt="原书行内记号" width="129" height="75" style="width:1.548em;height:auto;vertical-align:-0.185em"> 时，其形式为

[![原书图文，第 392 页](../../scans/p0417/b006.png)](../../scans/p0417/b006.png)

这些公式表达了同一个向量 <img class="inline-scan" src="../../scans/p0417/i015.png" alt="原书行内记号" width="55" height="59" style="width:0.660em;height:auto;vertical-align:0.024em"> 在两个右手法则坐标系之间的分量关系，这两个坐标系是由另一个坐标系绕轴旋转角度 <img class="inline-scan" src="../../scans/p0417/i016.png" alt="原书行内记号" width="66" height="84" style="width:0.792em;height:auto;vertical-align:-0.240em"> 得到的。如果假设这两个坐标系具有相同的原点 <img class="inline-scan" src="../notation/p0417/m019.png" alt="原书行内记号" width="59" height="62" style="width:0.708em;height:auto;vertical-align:-0.040em">，并且 <img class="inline-scan" src="../notation/p0417/m020.png" alt="原书行内记号" width="60" height="61" style="width:0.720em;height:auto;vertical-align:-0.016em"> 是

[![原书图文，第 392 页](../../scans/p0417/b007.png)](../../scans/p0417/b007.png)

任意点 <img class="inline-scan" src="../notation/p0417/m022.png" alt="原书行内记号" width="56" height="60" style="width:0.672em;height:auto;vertical-align:-0.029em"> 的位置向量 <img class="inline-scan" src="../notation/p0417/m021.png" alt="原书行内记号" width="124" height="99" style="width:1.488em;height:auto;vertical-align:-0.065em">，我们在 <img class="inline-scan" src="../notation/p0417/m023.png" alt="原书行内记号" width="134" height="82" style="width:1.608em;height:auto;vertical-align:-0.221em"> 中已有 [第 361 页](chapter-04.md#page-386)， 方程 <img class="inline-scan" src="../../scans/p0417/i022.png" alt="原书行内记号" width="153" height="77" style="width:1.836em;height:auto;vertical-align:-0.192em"> 所推导出的坐标变换公式。此时，<img class="inline-scan" src="../notation/p0417/m025.png" alt="原书行内记号" width="147" height="76" style="width:1.764em;height:auto;vertical-align:-0.173em"> 和 <img class="inline-scan" src="../notation/p0417/m026.png" alt="原书行内记号" width="163" height="74" style="width:1.956em;height:auto;vertical-align:-0.173em"> 的分量分别是 <img class="inline-scan" src="../../scans/p0417/i024.png" alt="原书行内记号" width="53" height="58" style="width:0.636em;height:auto;vertical-align:0.000em"> 在两个坐标系中的坐标。

[![原书图文，第 392 页](../../scans/p0417/b008.png)](../../scans/p0417/b008.png)

<img class="inline-scan" src="../../scans/p0417/i025.png" alt="原书行内记号" width="55" height="42" style="width:0.653em;height:auto;vertical-align:-0.012em"> 变量向量、它们的导数与积分。考虑分量 <img class="inline-scan" src="../../scans/p0417/i027.png" alt="原书行内记号" width="135" height="74" style="width:1.620em;height:auto;vertical-align:-0.108em"> 为变量 <img class="inline-scan" src="../notation/p0417/m027.png" alt="原书行内记号" width="45" height="64" style="width:0.540em;height:auto;vertical-align:-0.161em"> 的函数 <img class="inline-scan" src="../notation/p0417/m028.png" alt="原书行内记号" width="648" height="81" style="width:7.776em;height:auto;vertical-align:-0.185em"> 的向量 <img class="inline-scan" src="../../scans/p0417/i026.png" alt="原书行内记号" width="364" height="79" style="width:4.368em;height:auto;vertical-align:-0.180em"> 是自然的。对任意 <img class="inline-scan" src="../../scans/p0417/i029.png" alt="原书行内记号" width="23" height="49" style="width:0.276em;height:auto;vertical-align:0.036em">，我们便得到一个向量。

[![原书图文，第 392 页](../../scans/p0417/b009.png)](../../scans/p0417/b009.png)

<a id="page-418"></a>

## 第 393 页

[原始扫描页](../../scans/p0418.png)

并且我们称 <img class="inline-scan" src="../../scans/p0418/i001.png" alt="原书行内记号" width="140" height="79" style="width:1.631em;height:auto;vertical-align:-0.198em"> 为 <img class="inline-scan" src="../../scans/p0418/i002.png" alt="原书行内记号" width="42" height="50" style="width:0.489em;height:auto;vertical-align:-0.012em"> 的向量函数。一个例子是随时间 <img class="inline-scan" src="../../scans/p0418/i003.png" alt="原书行内记号" width="43" height="51" style="width:0.501em;height:auto;vertical-align:-0.035em"> 运动的点的位矢。我们说，当 <img class="inline-scan" src="../notation/p0418/m003.png" alt="原书行内记号" width="207" height="69" style="width:2.412em;height:auto;vertical-align:-0.237em"> 时，<img class="inline-scan" src="../notation/p0418/m001.png" alt="原书行内记号" width="142" height="84" style="width:1.654em;height:auto;vertical-align:-0.225em"> 的极限为 <img class="inline-scan" src="../notation/p0418/m002.png" alt="原书行内记号" width="500" height="81" style="width:5.825em;height:auto;vertical-align:-0.225em">，如果 <img class="inline-scan" src="../notation/p0418/m004.png" alt="原书行内记号" width="124" height="82" style="width:1.445em;height:auto;vertical-align:-0.237em"> 的极限为 <img class="inline-scan" src="../notation/p0418/m005.png" alt="原书行内记号" width="83" height="65" style="width:0.967em;height:auto;vertical-align:-0.050em"> 且 <img class="inline-scan" src="../notation/p0418/m006.png" alt="原书行内记号" width="124" height="81" style="width:1.445em;height:auto;vertical-align:-0.225em"> 的极限为 <img class="inline-scan" src="../notation/p0418/m007.png" alt="原书行内记号" width="83" height="64" style="width:0.967em;height:auto;vertical-align:-0.039em"> 对于 <img class="inline-scan" src="../notation/p0418/m008.png" alt="原书行内记号" width="226" height="68" style="width:2.633em;height:auto;vertical-align:-0.225em">。在这种情况下，<img class="inline-scan" src="../notation/p0418/m009.png" alt="原书行内记号" width="143" height="81" style="width:1.666em;height:auto;vertical-align:-0.237em"> 的长度趋于 <img class="inline-scan" src="../notation/p0418/m010.png" alt="原书行内记号" width="126" height="75" style="width:1.468em;height:auto;vertical-align:-0.155em"> 的长度，而在情况 <img class="inline-scan" src="../notation/p0418/m011.png" alt="原书行内记号" width="297" height="72" style="width:3.460em;height:auto;vertical-align:-0.120em"> 下，<img class="inline-scan" src="../../scans/p0418/i013.png" alt="原书行内记号" width="141" height="79" style="width:1.643em;height:auto;vertical-align:-0.221em"> 的方向趋于 <img class="inline-scan" src="../../scans/p0418/i014.png" alt="原书行内记号" width="191" height="62" style="width:2.225em;height:auto;vertical-align:0.000em"> 的方向（这意味着方向余弦 <img class="inline-scan" src="../../scans/p0418/i015.png" alt="原书行内记号" width="152" height="62" style="width:1.771em;height:auto;vertical-align:-0.023em"> 趋于 <img class="inline-scan" src="../../scans/p0418/i016.png" alt="原书行内记号" width="149" height="79" style="width:1.736em;height:auto;vertical-align:-0.198em"> 的方向余弦）。向量 <img class="inline-scan" src="../../scans/p0418/i017.png" alt="原书行内记号" width="140" height="79" style="width:1.631em;height:auto;vertical-align:-0.198em"> 被称为连续依赖于 <img class="inline-scan" src="../notation/p0418/m012.png" alt="原书行内记号" width="46" height="64" style="width:0.536em;height:auto;vertical-align:-0.167em">，如果

[![原书图文，第 393 页](../../scans/p0418/b001.png)](../../scans/p0418/b001.png)

即，若 <img class="inline-scan" src="../../scans/p0418/i019.png" alt="原书行内记号" width="59" height="58" style="width:0.687em;height:auto;vertical-align:-0.012em"> 的分量是 <img class="inline-scan" src="../notation/p0418/m013.png" alt="原书行内记号" width="44" height="50" style="width:0.513em;height:auto;vertical-align:-0.050em"> 的连续函数。向量的长度，若 <img class="inline-scan" src="../../scans/p0418/i021.png" alt="原书行内记号" width="383" height="83" style="width:4.462em;height:auto;vertical-align:-0.256em"> 也成立，则其方向均随 <img class="inline-scan" src="../notation/p0418/m014.png" alt="原书行内记号" width="43" height="52" style="width:0.501em;height:auto;vertical-align:-0.027em"> 连续变化。为引入向量的导数，我们针对参数取值 <img class="inline-scan" src="../notation/p0418/m015.png" alt="原书行内记号" width="26" height="51" style="width:0.303em;height:auto;vertical-align:-0.027em"> 与 <img class="inline-scan" src="../../scans/p0418/i025.png" alt="原书行内记号" width="193" height="72" style="width:2.249em;height:auto;vertical-align:-0.117em"> 构造差商。

[![原书图文，第 393 页](../../scans/p0418/b002.png)](../../scans/p0418/b002.png)

并定义 <img class="inline-scan" src="../../scans/p0418/i026.png" alt="原书行内记号" width="60" height="60" style="width:0.699em;height:auto;vertical-align:0.000em"> 的导数为 <img class="inline-scan" src="../notation/p0418/m016.png" alt="原书行内记号" width="237" height="65" style="width:2.761em;height:auto;vertical-align:-0.051em"> 的差商的极限。

[![原书图文，第 393 页](../../scans/p0418/b003.png)](../../scans/p0418/b003.png)

向量的导数是通过对其分量求导而构成的。

向量乘积的导数显然满足通常的

[![原书图文，第 393 页](../../scans/p0418/b004.png)](../../scans/p0418/b004.png)

对于外积，因子必须按原始顺序排列。

我们同样定义向量 <img class="inline-scan" src="../../scans/p0418/i027.png" alt="原书行内记号" width="139" height="78" style="width:1.619em;height:auto;vertical-align:-0.186em"> 的积分，其定义基于其各分量的积分：

[![原书图文，第 393 页](../../scans/p0418/b005.png)](../../scans/p0418/b005.png)

微积分基本定理意味着

[![原书图文，第 393 页](../../scans/p0418/b006.png)](../../scans/p0418/b006.png)

<a id="page-419"></a>

## 第 394 页

[原始扫描页](../../scans/p0419.png)

<img class="inline-scan" src="../../scans/p0419/i001.png" alt="原书行内记号" width="61" height="61" style="width:0.739em;height:auto;vertical-align:-0.024em"> 平面曲线的应用。方向、速度、加速度、速度向量

[![原书图文，第 394 页](../../scans/p0419/b001.png)](../../scans/p0419/b001.png)

在第 <img class="inline-scan" src="../notation/p0419/m001.png" alt="原书行内记号" width="100" height="63" style="width:1.165em;height:auto;vertical-align:-0.016em"> 节中，我们用两个函数 <img class="inline-scan" src="../notation/p0419/m003.png" alt="原书行内记号" width="300" height="87" style="width:3.495em;height:auto;vertical-align:-0.249em"> 和 <img class="inline-scan" src="../notation/p0419/m004.png" alt="原书行内记号" width="322" height="84" style="width:3.751em;height:auto;vertical-align:-0.238em"> 来表示曲线 <img class="inline-scan" src="../notation/p0419/m002.png" alt="原书行内记号" width="59" height="62" style="width:0.687em;height:auto;vertical-align:-0.040em">。这些函数定义域中的每一个 <img class="inline-scan" src="../notation/p0419/m005.png" alt="原书行内记号" width="27" height="53" style="width:0.315em;height:auto;vertical-align:-0.016em"> 都对应曲线 <img class="inline-scan" src="../notation/p0419/m007.png" alt="原书行内记号" width="84" height="74" style="width:0.979em;height:auto;vertical-align:-0.156em"> 上的一个点 <img class="inline-scan" src="../notation/p0419/m006.png" alt="原书行内记号" width="360" height="81" style="width:4.194em;height:auto;vertical-align:-0.203em">。在此，<img class="inline-scan" src="../notation/p0419/m008.png" alt="原书行内记号" width="25" height="51" style="width:0.291em;height:auto;vertical-align:-0.016em"> 可被视为时间，<img class="inline-scan" src="../notation/p0419/m009.png" alt="原书行内记号" width="59" height="61" style="width:0.687em;height:auto;vertical-align:-0.028em"> 被视为一个运动的

[![原书图文，第 394 页](../../scans/p0419/b002.png)](../../scans/p0419/b002.png)

在时刻 <img class="inline-scan" src="../notation/p0419/m010.png" alt="原书行内记号" width="26" height="52" style="width:0.303em;height:auto;vertical-align:-0.028em"> 位置由 <img class="inline-scan" src="../notation/p0419/m011.png" alt="原书行内记号" width="125" height="82" style="width:1.456em;height:auto;vertical-align:-0.214em"> 和 <img class="inline-scan" src="../notation/p0419/m012.png" alt="原书行内记号" width="145" height="82" style="width:1.689em;height:auto;vertical-align:-0.226em"> 给出的点。若将 <img class="inline-scan" src="../notation/p0419/expr-cf3d4fc8f7f779.png" alt="原书行内公式" width="46" height="41" style="width:0.536em;height:auto;vertical-align:0.019em"> 和 <img class="inline-scan" src="../notation/p0419/expr-e05da53849a5d1.png" alt="原书行内公式" width="44" height="60" style="width:0.513em;height:auto;vertical-align:-0.191em"> 识别为点 <img class="inline-scan" src="../notation/p0419/expr-58e39898098e78.png" alt="原书行内公式" width="76" height="75" style="width:0.885em;height:auto;vertical-align:-0.203em"> 的位置向量 <img class="inline-scan" src="../notation/p0419/expr-fbdc53726ac347.png" alt="原书行内公式" width="317" height="100" style="width:3.693em;height:auto;vertical-align:-0.040em"> 的分量，则图 4.41。曲线位置向量的导数。

此时，<img class="inline-scan" src="../notation/p0419/m013.png" alt="原书行内记号" width="61" height="62" style="width:0.711em;height:auto;vertical-align:-0.039em"> 由位置向量的终点描述。

[![原书图文，第 394 页](../../scans/p0419/b003.png)](../../scans/p0419/b003.png)

（图 <img class="inline-scan" src="../notation/p0419/m014.png" alt="原书行内记号" width="193" height="80" style="width:2.249em;height:auto;vertical-align:-0.214em"> 对于曲线 <img class="inline-scan" src="../notation/p0419/m017.png" alt="原书行内记号" width="60" height="63" style="width:0.699em;height:auto;vertical-align:-0.051em"> 上的两点 <img class="inline-scan" src="../notation/p0419/m015.png" alt="原书行内记号" width="58" height="61" style="width:0.676em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0419/m016.png" alt="原书行内记号" width="78" height="66" style="width:0.909em;height:auto;vertical-align:-0.028em">，其对应的参数值为 <img class="inline-scan" src="../notation/p0419/expr-0e948143574b27.png" alt="原书行内公式" width="26" height="51" style="width:0.303em;height:auto;vertical-align:-0.016em"> 和 <a class="formula-context" data-focus="0.22664,0.00000,0.34025,0.36362" href="../../scans/p0419/b004.png" aria-label="在原书图中定位此式">见原式</a>，我们有如下关系：

[![原书图文，第 394 页](../../scans/p0419/b004.png)](../../scans/p0419/b004.png)

由 <img class="inline-scan" src="../../scans/p0419/i012.png" alt="原书行内记号" width="58" height="61" style="width:0.676em;height:auto;vertical-align:-0.035em"> 指向端点为 <img class="inline-scan" src="../../scans/p0419/i013.png" alt="原书行内记号" width="74" height="71" style="width:0.862em;height:auto;vertical-align:-0.163em"> <img class="inline-scan" src="../../scans/p0419/i014.png" alt="原书行内记号" width="97" height="66" style="width:1.130em;height:auto;vertical-align:-0.023em"> 的有向割线所表示的向量。如果此处 <img class="inline-scan" src="../../scans/p0419/i015.png" alt="原书行内记号" width="84" height="65" style="width:0.979em;height:auto;vertical-align:-0.023em"> 为正，即点 <img class="inline-scan" src="../notation/p0419/m018.png" alt="原书行内记号" width="78" height="67" style="width:0.909em;height:auto;vertical-align:-0.051em"> 在 <img class="inline-scan" src="../notation/p0419/m019.png" alt="原书行内记号" width="59" height="61" style="width:0.687em;height:auto;vertical-align:-0.063em"> 之后沿 <img class="inline-scan" src="../notation/p0419/m020.png" alt="原书行内记号" width="59" height="63" style="width:0.687em;height:auto;vertical-align:-0.075em"> 的 <img class="inline-scan" src="../../scans/p0419/i017.png" alt="原书行内记号" width="45" height="62" style="width:0.524em;height:auto;vertical-align:-0.151em"> 增加方向运动，则向量

[![原书图文，第 394 页](../../scans/p0419/b005.png)](../../scans/p0419/b005.png)

与向量 <img class="inline-scan" src="../notation/p0419/expr-b42b06548c2ada.png" alt="原书行内公式" width="900" height="114" style="width:10.485em;height:auto;vertical-align:-0.214em"> 同向，其长度等于点 <img class="inline-scan" src="../notation/p0419/m021.png" alt="原书行内记号" width="58" height="60" style="width:0.676em;height:auto;vertical-align:-0.015em"> 与 <img class="inline-scan" src="../notation/p0419/m022.png" alt="原书行内记号" width="77" height="68" style="width:0.897em;height:auto;vertical-align:-0.027em"> 之间的距离除以 <img class="inline-scan" src="../notation/p0419/m023.png" alt="原书行内记号" width="103" height="67" style="width:1.200em;height:auto;vertical-align:-0.039em">；当 <img class="inline-scan" src="../notation/p0419/m024.png" alt="原书行内记号" width="86" height="67" style="width:1.002em;height:auto;vertical-align:-0.027em"> 趋于零时，我们得到极限向量

[![原书图文，第 394 页](../../scans/p0419/b006.png)](../../scans/p0419/b006.png)

<a id="page-420"></a>

## 第 395 页

[原始扫描页](../../scans/p0420.png)

其中，点号再次用于表示对参数 <img class="inline-scan" src="../../scans/p0420/i001.png" alt="原书行内记号" width="41" height="49" style="width:0.487em;height:auto;vertical-align:-0.036em"> 的导数；<img class="inline-scan" src="../../scans/p0420/i002.png" alt="原书行内记号" width="61" height="71" style="width:0.725em;height:auto;vertical-align:0.012em"> 的方向是割线 <img class="inline-scan" src="../notation/p0420/m001.png" alt="原书行内记号" width="128" height="67" style="width:1.521em;height:auto;vertical-align:-0.051em"> 方向的极限，因此也是点 <img class="inline-scan" src="../../scans/p0420/i004.png" alt="原书行内记号" width="70" height="59" style="width:0.832em;height:auto;vertical-align:-0.036em"> 处切线的方向。

[![原书图文，第 395 页](../../scans/p0420/b001.png)](../../scans/p0420/b001.png)

更确切地说，<img class="inline-scan" src="../notation/p0420/m002.png" alt="原书行内记号" width="62" height="71" style="width:0.737em;height:auto;vertical-align:0.008em"> 是沿切线方向（该切线对应于 <img class="inline-scan" src="../notation/p0420/expr-7079a1c3518186.png" alt="原书行内公式" width="75" height="74" style="width:0.891em;height:auto;vertical-align:-0.194em"> 上 <img class="inline-scan" src="../notation/p0420/expr-da07b7a972efb9.png" alt="原书行内公式" width="25" height="51" style="width:0.297em;height:auto;vertical-align:-0.039em"> 增加）的点，前提是 <img class="inline-scan" src="../notation/p0420/expr-baf24403a03a1d.png" alt="原书行内公式" width="274" height="83" style="width:3.255em;height:auto;vertical-align:-0.123em">。<img class="inline-scan" src="../notation/p0420/m003.png" alt="原书行内记号" width="62" height="72" style="width:0.737em;height:auto;vertical-align:0.008em"> 的方向余弦是那些量

[![原书图文，第 395 页](../../scans/p0420/b002.png)](../../scans/p0420/b002.png)

在 [第 346 页](chapter-04.md#page-371) 中引入，作为切线的方向余弦。长度 <img class="inline-scan" src="../../scans/p0420/i008.png" alt="原书行内记号" width="148" height="75" style="width:1.758em;height:auto;vertical-align:-0.024em">

[![原书图文，第 395 页](../../scans/p0420/b003.png)](../../scans/p0420/b003.png)

可以解释为 <img class="inline-scan" src="../../scans/p0420/i009.png" alt="原书行内记号" width="185" height="83" style="width:2.198em;height:auto;vertical-align:-0.226em"> 曲线长度 <img class="inline-scan" src="../../scans/p0420/i010.png" alt="原书行内记号" width="33" height="41" style="width:0.392em;height:auto;vertical-align:0.000em"> 关于参数 <img class="inline-scan" src="../notation/p0420/m004.png" alt="原书行内记号" width="43" height="52" style="width:0.511em;height:auto;vertical-align:-0.029em"> 的变化率。如果 <img class="inline-scan" src="../notation/p0420/m005.png" alt="原书行内记号" width="25" height="52" style="width:0.297em;height:auto;vertical-align:-0.029em"> 表示时间，那么在 <img class="inline-scan" src="../notation/p0420/m006.png" alt="原书行内记号" width="98" height="90" style="width:1.164em;height:auto;vertical-align:-0.207em"> 中就是点沿曲线运动的速率。

在力学中，必须考虑粒子的速度不仅具有某一大小（即“速率”），而且具有某一方向。此时，速度由向量 <img class="inline-scan" src="../../scans/p0420/i013.png" alt="原书行内记号" width="385" height="89" style="width:4.574em;height:auto;vertical-align:-0.202em"> 表示，其长度等于速率，其方向等于运动的瞬时方向，即沿 <img class="inline-scan" src="../../scans/p0420/i014.png" alt="原书行内记号" width="42" height="51" style="width:0.499em;height:auto;vertical-align:-0.024em"> 增加方向上切线的方向。加速度

[![原书图文，第 395 页](../../scans/p0420/b004.png)](../../scans/p0420/b004.png)

同样，质点的加速度定义为向量 R̈ <a class="formula-context" data-focus="0.04532,0.61087,0.15932,0.99637" href="../../scans/p0420/b004.png" aria-label="在原书图中定位此式">见原式</a>。加速度为零意味着 <img class="inline-scan" src="../notation/p0420/expr-a08d16107bb28e.png" alt="原书行内公式" width="401" height="78" style="width:4.764em;height:auto;vertical-align:-0.195em">；若在整个 <img class="inline-scan" src="../../scans/p0420/i015.png" alt="原书行内记号" width="336" height="75" style="width:3.992em;height:auto;vertical-align:-0.178em"> 内均有 R̈ <img class="inline-scan" src="../notation/p0420/expr-d724f29d1dbdbc.png" alt="原书行内公式" width="161" height="63" style="width:1.913em;height:auto;vertical-align:-0.017em">，则速度分量取常值 <img class="inline-scan" src="../notation/p0420/m007.png" alt="原书行内记号" width="504" height="79" style="width:5.988em;height:auto;vertical-align:-0.206em">，这时位置向量本身的分量就是

[![原书图文，第 395 页](../../scans/p0420/b005.png)](../../scans/p0420/b005.png)

<img class="inline-scan" src="../notation/p0420/expr-aa6827872aab38.png" alt="原书行内公式" width="953" height="81" style="width:11.323em;height:auto;vertical-align:-0.194em"> 的线性函数：在此情形下，粒子沿直线以恒定速率运动。

我们关于曲线的全部先前结果，若曲线由位置向量 <a class="formula-context" data-focus="0.00807,0.00000,0.33504,0.27486" href="../../scans/p0420/b006.png" aria-label="在原书图中定位此式">见原式</a> 描述，则均可用向量记号简洁表达；此时 <a class="formula-context" data-focus="0.42545,0.00000,0.57448,0.27486" href="../../scans/p0420/b006.png" aria-label="在原书图中定位此式">见原式</a>。我们求得长度为 <img class="inline-scan" src="../notation/p0420/expr-1ca69fa37a522c.png" alt="原书行内公式" width="103" height="79" style="width:1.224em;height:auto;vertical-align:-0.195em">。

[![原书图文，第 395 页](../../scans/p0420/b006.png)](../../scans/p0420/b006.png)

而对于曲线 <img class="inline-scan" src="../../scans/p0420/i021.png" alt="原书行内记号" width="690" height="83" style="width:8.198em;height:auto;vertical-align:-0.250em"> 所围的有向面积

[![原书图文，第 395 页](../../scans/p0420/b007.png)](../../scans/p0420/b007.png)

（该量的符号再次依赖于曲线的定向）。最后，曲率 <img class="inline-scan" src="../../scans/p0420/i022.png" alt="原书行内记号" width="40" height="35" style="width:0.475em;height:auto;vertical-align:0.012em"> 的公式为 <img class="inline-scan" src="../../scans/p0420/i023.png" alt="原书行内记号" width="439" height="84" style="width:5.216em;height:auto;vertical-align:-0.273em">。

[![原书图文，第 395 页](../../scans/p0420/b008.png)](../../scans/p0420/b008.png)

<a id="page-421"></a>

## 第 396 页

[原始扫描页](../../scans/p0421.png)

加速度的切向分量与法向分量

[![原书图文，第 396 页](../../scans/p0421/b001.png)](../../scans/p0421/b001.png)

如果将 <img class="inline-scan" src="../notation/p0421/expr-1eee2650d131b3.png" alt="原书行内公式" width="25" height="53" style="width:0.300em;height:auto;vertical-align:-0.052em"> 再次解释为时间，这些公式便具有有趣的推论。设 <img class="inline-scan" src="../notation/p0421/expr-f1b4619fa0a053.png" alt="原书行内公式" width="47" height="61" style="width:0.564em;height:auto;vertical-align:-0.244em"> 为加速度向量 R̈ 与速度向量 <img class="inline-scan" src="../notation/p0421/expr-aa47f1929a019c.png" alt="原书行内公式" width="84" height="90" style="width:1.008em;height:auto;vertical-align:-0.208em"> 所成的角，也就是与运动的瞬时方向所成的角。量 |R̈| <img class="inline-scan" src="../notation/p0421/expr-a1964726ab5b46.png" alt="原书行内公式" width="182" height="63" style="width:2.184em;height:auto;vertical-align:-0.232em"> 是加速度 R̈ 在 <img class="inline-scan" src="../notation/p0421/expr-fb73f17593f2e0.png" alt="原书行内公式" width="93" height="90" style="width:1.116em;height:auto;vertical-align:-0.184em"> 方向上的投影，称为加速度的切向分量。同样，|R̈| <img class="inline-scan" src="../notation/p0421/expr-263bc792ee4305.png" alt="原书行内公式" width="167" height="83" style="width:2.004em;height:auto;vertical-align:-0.256em"> 是加速度 R̈ 在法线方向上的投影（更确切地说，是在这样一个法线方向上切向加速度与法向加速度。

由 <img class="inline-scan" src="../../scans/p0421/i002.png" alt="原书行内记号" width="118" height="92" style="width:1.416em;height:auto;vertical-align:-0.204em"> 逆时针旋转 <img class="inline-scan" src="../../scans/p0421/i001.png" alt="原书行内记号" width="111" height="66" style="width:1.332em;height:auto;vertical-align:-0.012em"> 所得，这是加速度的法向分量（见图 <img class="inline-scan" src="../../scans/p0421/i003.png" alt="原书行内记号" width="193" height="79" style="width:2.316em;height:auto;vertical-align:-0.204em">）。由内积与外积的定义，

[![原书图文，第 396 页](../../scans/p0421/b002.png)](../../scans/p0421/b002.png)

其中 <a class="formula-context" data-focus="0.11027,0.63649,0.48480,0.74590" href="../../scans/p0421/b002.png" aria-label="在原书图中定位此式">见原式</a> 表示该点的速率。因此，切向加速度分量等于速率对时间的变化率。对于法向加速度，曲率的公式给出

[![原书图文，第 396 页](../../scans/p0421/b003.png)](../../scans/p0421/b003.png)

即，速度的平方与曲率的乘积。

<a id="page-422"></a>

## 第 397 页

[原始扫描页](../../scans/p0422.png)

[![原书图文，第 397 页](../../scans/p0422/b001.png)](../../scans/p0422/b001.png)

对于以恒定速率 <img class="inline-scan" src="../notation/p0422/m001.png" alt="原书行内记号" width="35" height="44" style="width:0.408em;height:auto;vertical-align:-0.027em"> 沿曲线运动的质点，切向加速度 <img class="inline-scan" src="../notation/p0422/expr-7e358602c73c9b.png" alt="原书行内公式" width="36" height="60" style="width:0.419em;height:auto;vertical-align:-0.039em"> 为零。因此，加速度向量垂直于曲线。更确切地说，它指向曲线的“内侧”，即曲线转向的一侧（这一点可从如下事实看出：当 <img class="inline-scan" src="../notation/p0422/m003.png" alt="原书行内记号" width="230" height="75" style="width:2.680em;height:auto;vertical-align:-0.156em"> 时，即当切线逆时针旋转时，<img class="inline-scan" src="../notation/p0422/m002.png" alt="原书行内记号" width="335" height="83" style="width:3.903em;height:auto;vertical-align:-0.226em"> 成立）。因此，沿曲线以恒定速率运动时，质点受到指向曲线内部的加速度，该加速度与曲率成正比，也与速率的平方成正比。这一事实显然具有重要意义，因为根据牛顿定律（稍后将讨论），为了将点 <img class="inline-scan" src="../../scans/p0422/i003.png" alt="原书行内记号" width="55" height="58" style="width:0.641em;height:auto;vertical-align:0.000em"> 保持在曲线上，需要一个与加速度成正比的力。

### 4.4 质点在给定力作用下的运动 {#chapter-04-s4}

微积分的早期发展不仅受到几何学的决定性推动，同样也受到了力学概念的极大促进。力学建立在某些基本原理之上，这些原理最早由牛顿提出；表述这些原理涉及导数的概念，而应用它们则需要积分理论。在不详细分析牛顿原理的情况下，我们将通过一些简单例子说明微积分在力学中的应用。

<img class="inline-scan" src="../../scans/p0422/i004.png" alt="原书行内记号" width="62" height="43" style="width:0.729em;height:auto;vertical-align:-0.024em"> 牛顿运动定律。我们将只考虑单个质点的运动，即设想质量 <img class="inline-scan" src="../../scans/p0422/i005.png" alt="原书行内记号" width="61" height="41" style="width:0.711em;height:auto;vertical-align:-0.012em"> 集中于一点的质点。我们将进一步假设运动发生在 <i>x,y</i> 平面内，其中粒子在时刻 <img class="inline-scan" src="../../scans/p0422/i007.png" alt="原书行内记号" width="24" height="50" style="width:0.280em;height:auto;vertical-align:0.000em"> 的位置由其坐标 <img class="inline-scan" src="../notation/p0422/m004.png" alt="原书行内记号" width="645" height="81" style="width:7.515em;height:auto;vertical-align:-0.214em"> 指定，或者等价地，由其“位置向量”指定。

[![原书图文，第 397 页](../../scans/p0422/b002.png)](../../scans/p0422/b002.png)

<img class="inline-scan" src="../notation/p0422/expr-5d4d826f26a426.png" alt="原书行内公式" width="820" height="81" style="width:9.553em;height:auto;vertical-align:-0.214em"> 量上方加点表示对时间求导 <img class="inline-scan" src="../../scans/p0422/i011.png" alt="原书行内记号" width="42" height="50" style="width:0.489em;height:auto;vertical-align:-0.035em"> 此时粒子的速度和加速度由向量表示

[![原书图文，第 397 页](../../scans/p0422/b003.png)](../../scans/p0422/b003.png)

并且它 <img class="inline-scan" src="../notation/p0422/m005.png" alt="原书行内记号" width="293" height="81" style="width:3.265em;height:auto;vertical-align:-0.193em"> 在力学中，将点的运动与具有确定方向和大小作用于该点的力的概念联系起来。力随后也被描述为一个向量 <img class="inline-scan" src="../../scans/p0422/i012.png" alt="原书行内记号" width="384" height="83" style="width:4.474em;height:auto;vertical-align:-0.221em"> 几个力 <img class="inline-scan" src="../notation/p0422/m006.png" alt="原书行内记号" width="356" height="78" style="width:4.148em;height:auto;vertical-align:-0.215em"> 作用于同一粒子时，其效果等同于一个单一力 <img class="inline-scan" src="../../scans/p0422/i014.png" alt="原书行内记号" width="70" height="72" style="width:0.816em;height:auto;vertical-align:-0.175em"> 即合力，它仅仅是向量和。

[![原书图文，第 397 页](../../scans/p0422/b004.png)](../../scans/p0422/b004.png)

<a class="formula-context" data-focus="0.01060,0.00000,0.22959,1.00000" href="../../scans/p0422/b004.png" aria-label="在原书图中定位此式">见原式</a> … 各个力的和。

牛顿的基本定律指出：质量 <img class="inline-scan" src="../../scans/p0422/i015.png" alt="原书行内记号" width="62" height="42" style="width:0.729em;height:auto;vertical-align:0.000em"> 乘以加速度等于作用在粒子上的力，用符号表示为

[![原书图文，第 397 页](../../scans/p0422/b005.png)](../../scans/p0422/b005.png)

<a id="page-423"></a>

## 第 398 页

[原始扫描页](../../scans/p0423.png)

若我们将表达基本定律的该向量方程写成这些向量的分量形式，我们就得到一对等价方程 。

[![原书图文，第 398 页](../../scans/p0423/b001.png)](../../scans/p0423/b001.png)

由于加速度与力仅相差正因子 <img class="inline-scan" src="../../scans/p0423/i001.png" alt="原书行内记号" width="85" height="54" style="width:1.010em;height:auto;vertical-align:-0.190em">，故加速度的方向与力的方向相同。若无外力作用，即 <img class="inline-scan" src="../../scans/p0423/i002.png" alt="原书行内记号" width="260" height="72" style="width:3.089em;height:auto;vertical-align:-0.143em"> 为零，则加速度为零，速度为常数，且 <img class="inline-scan" src="../notation/p0423/m001.png" alt="原书行内记号" width="43" height="40" style="width:0.511em;height:auto;vertical-align:0.007em"> 与 <img class="inline-scan" src="../notation/p0423/m002.png" alt="原书行内记号" width="42" height="58" style="width:0.499em;height:auto;vertical-align:-0.207em"> 成为 <img class="inline-scan" src="../../scans/p0423/i004.png" alt="原书行内记号" width="42" height="50" style="width:0.499em;height:auto;vertical-align:-0.036em"> 的线性函数。这就是牛顿第一定律：一个不受力作用的粒子沿直线以恒定速度运动。

牛顿定律 <img class="inline-scan" src="../../scans/p0423/i005.png" alt="原书行内记号" width="301" height="73" style="width:3.576em;height:auto;vertical-align:-0.012em"> 在本质上不过是对“力”这一概念的一个定量定义。该关系左边的量可以通过观测运动来确定，从而由此得到力。

然而，牛顿定律具有更为深远的意义，这是因为在许多情况下，我们可以仅凭其他物理因素确定作用力，而无需了解相应的运动。这一基本定律就不再是力的定义，而是我们期望从中确定运动的某种关系。牛顿定律的这种决定性应用方式，在物理条件允许我们将力 <img class="inline-scan" src="../../scans/p0423/i007.png" alt="原书行内记号" width="51" height="58" style="width:0.606em;height:auto;vertical-align:0.000em"> 或其分量 <img class="inline-scan" src="../../scans/p0423/i008.png" alt="原书行内记号" width="133" height="62" style="width:1.580em;height:auto;vertical-align:-0.250em"> 显式地表示为粒子位置和速度的函数以及时间 <img class="inline-scan" src="../../scans/p0423/i009.png" alt="原书行内记号" width="43" height="50" style="width:0.511em;height:auto;vertical-align:-0.024em"> 的函数的所有众多情形中均起作用。因此，运动定律并非同义反复，而是提供了两个方程，用以表达 <img class="inline-scan" src="../../scans/p0423/i010.png" alt="原书行内记号" width="263" height="70" style="width:3.125em;height:auto;vertical-align:-0.190em"> 关于 <img class="inline-scan" src="../notation/p0423/m003.png" alt="原书行内记号" width="338" height="75" style="width:4.016em;height:auto;vertical-align:-0.219em"> 和 <img class="inline-scan" src="../notation/p0423/m004.png" alt="原书行内记号" width="44" height="65" style="width:0.523em;height:auto;vertical-align:-0.195em">，即所谓的运动方程。这些方程是微分方程，即函数与其导数之间的关系。求解这些微分方程，即找出所有满足运动方程的函数对 <img class="inline-scan" src="../notation/p0423/m005.png" alt="原书行内记号" width="146" height="80" style="width:1.735em;height:auto;vertical-align:-0.207em">，从而得到粒子在给定力作用下的所有可能运动。

[![原书图文，第 398 页](../../scans/p0423/b002.png)](../../scans/p0423/b002.png)

<img class="inline-scan" src="../../scans/p0423/i013.png" alt="原书行内记号" width="60" height="59" style="width:0.727em;height:auto;vertical-align:-0.024em"> 下落物体的运动。已知力最简单的例子是地球表面附近作用于质点的重力。直接观察表明（除空气阻力效应外），每一个下落物体都有一个加速度，该加速度方向竖直向下，且其大小 <img class="inline-scan" src="../../scans/p0423/i014.png" alt="原书行内记号" width="46" height="62" style="width:0.547em;height:auto;vertical-align:-0.250em"> 对所有物体均相同。以英尺每秒每秒为单位测量，

[![原书图文，第 398 页](../../scans/p0423/b003.png)](../../scans/p0423/b003.png)

其次，<img class="inline-scan" src="../notation/p0423/m006.png" alt="原书行内记号" width="46" height="65" style="width:0.547em;height:auto;vertical-align:-0.290em"> 的近似值为 <img class="inline-scan" src="../notation/p0423/m007.png" alt="原书行内记号" width="232" height="64" style="width:2.756em;height:auto;vertical-align:-0.029em">。若选取一个 <img class="inline-scan" src="../../scans/p0423/i015.png" alt="原书行内记号" width="20" height="29" style="width:0.282em;height:auto;vertical-align:0.268em">，则 <img class="inline-scan" src="../../scans/p0423/i016.png" alt="原书行内记号" width="61" height="54" style="width:0.861em;height:auto;vertical-align:-0.296em"> 的精确值不仅包含引力，还包含地球自转效应，该值取决于地球上的位置。

<a id="page-424"></a>

## 第 399 页

[原始扫描页](../../scans/p0424.png)

<a class="formula-context" data-focus="0.00979,0.01820,0.20602,0.28416" href="../../scans/p0424/b001.png" aria-label="在原书图中定位此式">见原式</a> 坐标系中，<i>y</i> 轴竖直向上，<i>x</i> 轴水平，其加速度 <a class="formula-context" data-focus="0.59604,0.28416,0.70093,0.55012" href="../../scans/p0424/b001.png" aria-label="在原书图中定位此式">见原式</a> 的分量为

[![原书图文，第 399 页](../../scans/p0424/b001.png)](../../scans/p0424/b001.png)

根据牛顿基本定律，作用在质量为 <img class="inline-scan" src="../../scans/p0424/i002.png" alt="原书行内记号" width="61" height="42" style="width:0.732em;height:auto;vertical-align:-0.012em"> 的粒子上的重力 <img class="inline-scan" src="../../scans/p0424/i001.png" alt="原书行内记号" width="49" height="59" style="width:0.588em;height:auto;vertical-align:0.000em"> 所代表的矢量应为

[![原书图文，第 399 页](../../scans/p0424/b002.png)](../../scans/p0424/b002.png)

该力矢量同样竖直向下；其大小，即物体在地球表面附近的重力，为 <img class="inline-scan" src="../../scans/p0424/i003.png" alt="原书行内记号" width="123" height="64" style="width:1.476em;height:auto;vertical-align:-0.300em">。当我们消去因子 <img class="inline-scan" src="../../scans/p0424/i004.png" alt="原书行内记号" width="84" height="54" style="width:1.008em;height:auto;vertical-align:-0.168em"> 时，受重力作用的质点的运动方程取如下形式：

[![原书图文，第 399 页](../../scans/p0424/b003.png)](../../scans/p0424/b003.png)

从这些方程中，我们可以很容易地获得下落物体可能运动的最一般描述。对 <img class="inline-scan" src="../notation/p0424/m001.png" alt="原书行内记号" width="25" height="51" style="width:0.299em;height:auto;vertical-align:-0.004em"> 进行积分可得

[![原书图文，第 399 页](../../scans/p0424/b004.png)](../../scans/p0424/b004.png)

其中 <img class="inline-scan" src="../notation/p0424/m002.png" alt="原书行内记号" width="43" height="44" style="width:0.516em;height:auto;vertical-align:-0.017em"> 和 <img class="inline-scan" src="../notation/p0424/m003.png" alt="原书行内记号" width="42" height="62" style="width:0.504em;height:auto;vertical-align:-0.017em"> 为常数。进一步的积分表明，

[![原书图文，第 399 页](../../scans/p0424/b005.png)](../../scans/p0424/b005.png)

其中 <img class="inline-scan" src="../notation/p0424/m004.png" alt="原书行内记号" width="35" height="43" style="width:0.420em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0424/m005.png" alt="原书行内记号" width="48" height="64" style="width:0.576em;height:auto;vertical-align:-0.028em"> 为常数。因此，我们运动方程的通解依赖于四个未指定的常数 <img class="inline-scan" src="../../scans/p0424/i007.png" alt="原书行内记号" width="334" height="74" style="width:4.008em;height:auto;vertical-align:-0.168em">。我们可以立即将这些常数对于单个运动的值与该运动的初始条件联系起来。如果粒子在初始时刻 <img class="inline-scan" src="../notation/p0424/m006.png" alt="原书行内记号" width="191" height="62" style="width:2.292em;height:auto;vertical-align:-0.016em"> 位于点 <img class="inline-scan" src="../notation/p0424/m007.png" alt="原书行内记号" width="255" height="81" style="width:3.060em;height:auto;vertical-align:-0.220em">，那么设定 <img class="inline-scan" src="../notation/p0424/m008.png" alt="原书行内记号" width="191" height="64" style="width:2.292em;height:auto;vertical-align:-0.040em"> 后，我们得到

[![原书图文，第 399 页](../../scans/p0424/b006.png)](../../scans/p0424/b006.png)

速度 <a class="formula-context" data-focus="0.19699,0.60842,0.56431,0.99905" href="../../scans/p0424/b006.png" aria-label="在原书图中定位此式">见原式</a> 在 <img class="inline-scan" src="../notation/p0424/expr-7edbef90fb1a8d.png" alt="原书行内公式" width="194" height="63" style="width:2.328em;height:auto;vertical-align:-0.029em"> 时简化为 <img class="inline-scan" src="../notation/p0424/expr-aff099037eb34e.png" alt="原书行内公式" width="199" height="82" style="width:2.388em;height:auto;vertical-align:-0.233em">。因此，<img class="inline-scan" src="../notation/p0424/m009.png" alt="原书行内记号" width="179" height="81" style="width:2.148em;height:auto;vertical-align:-0.233em"> 和 <img class="inline-scan" src="../notation/p0424/m010.png" alt="原书行内记号" width="180" height="80" style="width:2.160em;height:auto;vertical-align:-0.221em"> 分别表示粒子的初始位置和初始速度。任意选取这些初始条件，均唯一地确定一个运动。

若 <img class="inline-scan" src="../../scans/p0424/i012.png" alt="原书行内记号" width="226" height="72" style="width:2.712em;height:auto;vertical-align:-0.156em">，即当初速度不垂直时，我们可以消去 <img class="inline-scan" src="../notation/p0424/m011.png" alt="原书行内记号" width="25" height="51" style="width:0.300em;height:auto;vertical-align:-0.017em"> 从而获得粒子轨道的非参数表示。对第一个方程解出 <img class="inline-scan" src="../../scans/p0424/i014.png" alt="原书行内记号" width="23" height="49" style="width:0.276em;height:auto;vertical-align:0.000em"> 并代入第二个方程，可得

[![原书图文，第 399 页](../../scans/p0424/b007.png)](../../scans/p0424/b007.png)

因此，轨迹是一条抛物线。对于 <img class="inline-scan" src="../../scans/p0424/i015.png" alt="原书行内记号" width="204" height="61" style="width:2.448em;height:auto;vertical-align:0.000em">，我们有 <img class="inline-scan" src="../notation/p0424/m012.png" alt="原书行内记号" width="300" height="43" style="width:3.600em;height:auto;vertical-align:-0.016em"> 为常数，整个运动沿一条垂直直线进行。

<a id="page-425"></a>

## 第 400 页

[原始扫描页](../../scans/p0425.png)

<img class="inline-scan" src="../../scans/p0425/i001.png" alt="原书行内记号" width="56" height="42" style="width:0.693em;height:auto;vertical-align:-0.062em"> 受约束于 <img class="inline-scan" src="../../scans/p0425/i003.png" alt="原书行内记号" width="41" height="42" style="width:0.507em;height:auto;vertical-align:-0.012em"> 给定曲线的 <img class="inline-scan" src="../../scans/p0425/i002.png" alt="原书行内记号" width="40" height="42" style="width:0.495em;height:auto;vertical-align:-0.037em"> 质点的运动。在力学中的大多数问题里，作用于质点的力依赖于质点的位置和速度。通常，运动方程过于复杂，使我们无法确定所有可能的运动。如果我们可以将粒子所描绘的曲线 <img class="inline-scan" src="../../scans/p0425/i004.png" alt="原书行内记号" width="58" height="61" style="width:0.696em;height:auto;vertical-align:-0.060em"> 视为已知，而只需确定粒子沿该曲线的运动，那么将产生相当大的简化。在一大类力学问题中，粒子受某种机械装置的约束，沿给定曲线 <img class="inline-scan" src="../../scans/p0425/i005.png" alt="原书行内记号" width="72" height="61" style="width:0.864em;height:auto;vertical-align:-0.024em"> 运动。最简单的例子是平面摆，其中质量为 <img class="inline-scan" src="../../scans/p0425/i006.png" alt="原书行内记号" width="62" height="42" style="width:0.744em;height:auto;vertical-align:-0.024em"> 的物体通过一根长度为 <img class="inline-scan" src="../../scans/p0425/i007.png" alt="原书行内记号" width="53" height="57" style="width:0.636em;height:auto;vertical-align:0.024em"> 的不可伸长细线连接至一点 <img class="inline-scan" src="../../scans/p0425/i008.png" alt="原书行内记号" width="80" height="75" style="width:0.960em;height:auto;vertical-align:-0.216em">，并在重力作用下沿圆周运动。

[![原书图文，第 400 页](../../scans/p0425/b001.png)](../../scans/p0425/b001.png)

半径 <img class="inline-scan" src="../notation/p0425/m001.png" alt="原书行内记号" width="55" height="61" style="width:0.660em;height:auto;vertical-align:-0.053em"> 关于 <img class="inline-scan" src="../notation/p0425/m002.png" alt="原书行内记号" width="101" height="76" style="width:1.212em;height:auto;vertical-align:-0.221em">；沿曲线 <img class="inline-scan" src="../../scans/p0425/i009.png" alt="原书行内记号" width="55" height="60" style="width:0.660em;height:auto;vertical-align:-0.036em">，我们采用弧长 <img class="inline-scan" src="../notation/p0425/m003.png" alt="原书行内记号" width="110" height="45" style="width:1.320em;height:auto;vertical-align:-0.052em"> <img class="inline-scan" src="../notation/p0425/m004.png" alt="原书行内记号" width="36" height="44" style="width:0.432em;height:auto;vertical-align:-0.028em"> 作为参数。此时，曲线由 <img class="inline-scan" src="../../scans/p0425/i011.png" alt="原书行内记号" width="667" height="81" style="width:8.004em;height:auto;vertical-align:-0.228em"> 给出。沿 <img class="inline-scan" src="../notation/p0425/m005.png" alt="原书行内记号" width="61" height="63" style="width:0.732em;height:auto;vertical-align:-0.064em"> 求粒子的运动，即相当于求 <img class="inline-scan" src="../../scans/p0425/i013.png" alt="原书行内记号" width="34" height="41" style="width:0.408em;height:auto;vertical-align:-0.012em"> 作为 <img class="inline-scan" src="../../scans/p0425/i014.png" alt="原书行内记号" width="43" height="49" style="width:0.516em;height:auto;vertical-align:-0.012em"> 的函数。沿曲线的运动方程如下求得。

我们取牛顿公式 <img class="inline-scan" src="../notation/p0425/m006.png" alt="原书行内记号" width="304" height="76" style="width:3.648em;height:auto;vertical-align:-0.065em"> 两边的内积，其中向量记为 ;:

[![原书图文，第 400 页](../../scans/p0425/b002.png)](../../scans/p0425/b002.png)

取单位向量 **ξ**，使其与曲线 C 的切线同向，并指向 s 增大的方向，即 **ξ** = d<b>R</b>/ds。那么 <b>F</b> · **ξ** = f 就是力的切向分量，也就是沿运动方向的力。由第 396 页式 (41)，加速度的切向分量 <b>R̈</b> · **ξ** 就是 dv/dt = d²s/dt²，即质点沿曲线运动的加速度。于是牛顿定律给出下列公式。

[![原书图文，第 400 页](../../scans/p0425/b003.png)](../../scans/p0425/b003.png)

即，粒子质量与其沿轨迹的加速度之积等于作用在该粒子上的力在

[![原书图文，第 400 页](../../scans/p0425/b004.png)](../../scans/p0425/b004.png)

运动方向。

在将此方程应用于沿 <img class="inline-scan" src="../../scans/p0425/i031.png" alt="原书行内记号" width="56" height="60" style="width:0.672em;height:auto;vertical-align:0.000em"> 运动的质点时，我们假设约束对 <img class="inline-scan" src="../../scans/p0425/i032.png" alt="原书行内记号" width="89" height="80" style="width:1.068em;height:auto;vertical-align:-0.192em"> 无贡献。对于力 <img class="inline-scan" src="../notation/p0425/m015.png" alt="原书行内记号" width="369" height="83" style="width:4.428em;height:auto;vertical-align:-0.233em">，此时由方程 <img class="inline-scan" src="../notation/p0425/m016.png" alt="原书行内记号" width="442" height="86" style="width:5.304em;height:auto;vertical-align:-0.257em"> 可得

[![原书图文，第 400 页](../../scans/p0425/b005.png)](../../scans/p0425/b005.png)

<img class="inline-scan" src="../../scans/p0425/i033.png" alt="原书行内记号" width="20" height="31" style="width:0.286em;height:auto;vertical-align:0.257em"> 实际上，约束机制必须提供一个将粒子保持在 <img class="inline-scan" src="../notation/p0425/m017.png" alt="原书行内记号" width="50" height="51" style="width:0.714em;height:auto;vertical-align:-0.020em"> 上的力（在单摆中，这由弦的张力提供）。我们假设这个“反作用”力垂直于曲线，因此没有切向分量；这就是粒子沿曲线无摩擦滑动的情况。

<a id="page-426"></a>

## 第 401 页

[原始扫描页](../../scans/p0426.png)

[![原书图文，第 401 页](../../scans/p0426/b001.png)](../../scans/p0426/b001.png)

由于向量 <a class="formula-context" data-focus="0.23092,0.11692,0.24421,0.30395" href="../../scans/p0426/b001.png" aria-label="在原书图中定位此式">见原式</a> 的分量为 <a class="formula-context" data-focus="0.53036,0.11692,0.59658,0.30395" href="../../scans/p0426/b001.png" aria-label="在原书图中定位此式">见原式</a>（参见 [第 394 页](chapter-04.md#page-419)）。 第 394 页），对于已知曲线 <img class="inline-scan" src="../notation/p0426/expr-3e46e7cbfb9edc.png" alt="原书行内公式" width="58" height="62" style="width:0.689em;height:auto;vertical-align:0.007em">，切线的方向余弦 <a class="formula-context" data-focus="0.41766,0.52787,0.44455,0.71491" href="../../scans/p0426/b001.png" aria-label="在原书图中定位此式">见原式</a> 和 <a class="formula-context" data-focus="0.51543,0.52787,0.54307,0.71491" href="../../scans/p0426/b001.png" aria-label="在原书图中定位此式">见原式</a> 可视为 <img class="inline-scan" src="../notation/p0426/m001.png" alt="原书行内记号" width="54" height="44" style="width:0.642em;height:auto;vertical-align:-0.052em"> 的已知函数。如果同样地，力 <img class="inline-scan" src="../notation/p0426/m002.png" alt="原书行内记号" width="367" height="84" style="width:4.360em;height:auto;vertical-align:-0.242em"> 仅依赖于质点的位置，那么在 <img class="inline-scan" src="../notation/p0426/m003.png" alt="原书行内记号" width="57" height="78" style="width:0.677em;height:auto;vertical-align:-0.194em"> 中，<img class="inline-scan" src="../notation/p0426/m004.png" alt="原书行内记号" width="53" height="44" style="width:0.630em;height:auto;vertical-align:-0.016em"> 有一个已知函数。

[![原书图文，第 401 页](../../scans/p0426/b002.png)](../../scans/p0426/b002.png)

粒子沿 <img class="inline-scan" src="../notation/p0426/m005.png" alt="原书行内记号" width="60" height="63" style="width:0.713em;height:auto;vertical-align:-0.052em"> 的运动随后需由相对简单的微分方程 <img class="inline-scan" src="../notation/p0426/m006.png" alt="原书行内记号" width="368" height="80" style="width:4.372em;height:auto;vertical-align:-0.195em"> 确定（见图 4.43）。给定曲线上的重力运动。具体而言，对于重力 <a class="formula-context" data-focus="0.58586,0.85157,0.78195,0.89530" href="../../scans/p0426/b002.png" aria-label="在原书图中定位此式">见原式</a>，我们由此得到约束在曲线上运动的粒子在重力影响下的运动方程 <img class="inline-scan" src="../notation/p0426/m007.png" alt="原书行内记号" width="59" height="62" style="width:0.701em;height:auto;vertical-align:-0.041em">。

[![原书图文，第 401 页](../../scans/p0426/b003.png)](../../scans/p0426/b003.png)

如果 <img class="inline-scan" src="../notation/p0426/m008.png" alt="原书行内记号" width="43" height="41" style="width:0.511em;height:auto;vertical-align:-0.028em"> 表示曲线的倾斜角，则我们有 <img class="inline-scan" src="../notation/p0426/m009.png" alt="原书行内记号" width="474" height="84" style="width:5.632em;height:auto;vertical-align:-0.230em">（见图 <img class="inline-scan" src="../../scans/p0426/i006.png" alt="原书行内记号" width="197" height="78" style="width:2.341em;height:auto;vertical-align:-0.214em">），此时运动方程变为

[![原书图文，第 401 页](../../scans/p0426/b004.png)](../../scans/p0426/b004.png)

对于被约束在半径为 <img class="inline-scan" src="../../scans/p0426/i007.png" alt="原书行内记号" width="47" height="58" style="width:0.558em;height:auto;vertical-align:0.000em"> 且关于原点（“单摆”）的圆周上运动的粒子

[![原书图文，第 401 页](../../scans/p0426/b005.png)](../../scans/p0426/b005.png)

<a id="page-427"></a>

## 第 402 页

[原始扫描页](../../scans/p0427.png)

[![原书图文，第 402 页](../../scans/p0427/b001.png)](../../scans/p0427/b001.png)

图 4.44　单摆。

其中 <img class="inline-scan" src="../notation/p0427/m001.png" alt="原书行内记号" width="280" height="84" style="width:3.327em;height:auto;vertical-align:-0.206em"> 表示从向下方向计量的极角。

在这里（见图 4.44）有 α = θ，故得

[![原书图文，第 402 页](../../scans/p0427/b002.png)](../../scans/p0427/b002.png)

或

### 4.5 受空气阻力的自由落体 {#chapter-04-s5}

我们首先举两个沿直线运动的质点的例子。我们只考虑力沿该直线方向作用的情形，因此无需引入约束机制。

[![原书图文，第 402 页](../../scans/p0427/b003.png)](../../scans/p0427/b003.png)

自由下落物体的轨迹可以用参数方程 <img class="inline-scan" src="../notation/p0427/m002.png" alt="原书行内记号" width="137" height="41" style="width:1.628em;height:auto;vertical-align:0.008em"> 常数，<img class="inline-scan" src="../notation/p0427/m003.png" alt="原书行内记号" width="219" height="58" style="width:2.602em;height:auto;vertical-align:-0.206em"> 来描述。若重力是唯一的作用力，则运动方程为

[![原书图文，第 402 页](../../scans/p0427/b004.png)](../../scans/p0427/b004.png)

对于在时刻 <img class="inline-scan" src="../../scans/p0427/i002.png" alt="原书行内记号" width="191" height="61" style="width:2.269em;height:auto;vertical-align:-0.012em"> 从高度 <img class="inline-scan" src="../../scans/p0427/i003.png" alt="原书行内记号" width="253" height="58" style="width:3.006em;height:auto;vertical-align:-0.202em"> 释放、初速度为 <img class="inline-scan" src="../../scans/p0427/i004.png" alt="原书行内记号" width="61" height="57" style="width:0.725em;height:auto;vertical-align:-0.202em">（若向上则计为正）的粒子，我们通过积分可得

[![原书图文，第 402 页](../../scans/p0427/b005.png)](../../scans/p0427/b005.png)

<img class="inline-scan" src="../../scans/p0427/i005.png" alt="原书行内记号" width="172" height="62" style="width:2.044em;height:auto;vertical-align:-0.036em">希望考虑该效应<img class="inline-scan" src="../../scans/p0427/i006.png" alt="原书行内记号" width="469" height="77" style="width:5.572em;height:auto;vertical-align:-0.214em">若不计空气阻力作用于该粒子，则须将其视为一个方向与运动方向相反且需作出明确物理规定的力。<img class="inline-scan" src="../../scans/p0427/i007.png" alt="原书行内记号" width="478" height="86" style="width:5.679em;height:auto;vertical-align:-0.273em">我们将计算下述结果：

[![原书图文，第 402 页](../../scans/p0427/b006.png)](../../scans/p0427/b006.png)

<img class="inline-scan" src="../../scans/p0427/i008.png" alt="原书行内记号" width="20" height="30" style="width:0.282em;height:auto;vertical-align:0.254em"> 这些假设必须根据所考虑的具体物理系统来选择；例如，低速时的阻力定律与高速时（如子弹速度）的阻力定律并不相同。

[![原书图文，第 402 页](../../scans/p0427/b007.png)](../../scans/p0427/b007.png)

<a id="page-428"></a>

## 第 403 页

[原始扫描页](../../scans/p0428.png)

不同的物理假设：<img class="inline-scan" src="../../scans/p0428/i001.png" alt="原书行内记号" width="93" height="79" style="width:1.105em;height:auto;vertical-align:-0.190em">阻力与速度成正比，其表达式为 <img class="inline-scan" src="../notation/p0428/m001.png" alt="原书行内记号" width="167" height="70" style="width:1.984em;height:auto;vertical-align:-0.182em">，其中 <img class="inline-scan" src="../notation/p0428/m002.png" alt="原书行内记号" width="34" height="42" style="width:0.404em;height:auto;vertical-align:-0.051em"> 为正数；<img class="inline-scan" src="../../scans/p0428/i006.png" alt="原书行内记号" width="93" height="78" style="width:1.105em;height:auto;vertical-align:-0.190em"> 阻力与速度的平方成正比，其形式为 <img class="inline-scan" src="../notation/p0428/m003.png" alt="原书行内记号" width="164" height="63" style="width:1.949em;height:auto;vertical-align:-0.028em">，当 <img class="inline-scan" src="../notation/p0428/m004.png" alt="原书行内记号" width="92" height="63" style="width:1.093em;height:auto;vertical-align:-0.039em"> 为正时，当 <img class="inline-scan" src="../notation/p0428/m005.png" alt="原书行内记号" width="53" height="60" style="width:0.630em;height:auto;vertical-align:-0.063em"> 为负时。根据牛顿定律，我们得到运动方程。

[![原书图文，第 403 页](../../scans/p0428/b001.png)](../../scans/p0428/b001.png)

其中，我们在 <img class="inline-scan" src="../../scans/p0428/i011.png" alt="原书行内记号" width="96" height="79" style="width:1.141em;height:auto;vertical-align:-0.190em"> 中假设物体正在下落 <img class="inline-scan" src="../notation/p0428/m006.png" alt="原书行内记号" width="273" height="82" style="width:3.244em;height:auto;vertical-align:-0.242em">；如果我们首先将 <img class="inline-scan" src="../../scans/p0428/i013.png" alt="原书行内记号" width="280" height="79" style="width:3.327em;height:auto;vertical-align:-0.214em"> 视为所求的函数，那么我们有

[![原书图文，第 403 页](../../scans/p0428/b002.png)](../../scans/p0428/b002.png)

与其通过上述方程将 <img class="inline-scan" src="../../scans/p0428/i014.png" alt="原书行内记号" width="34" height="40" style="width:0.404em;height:auto;vertical-align:0.012em"> 确定为 <img class="inline-scan" src="../../scans/p0428/i015.png" alt="原书行内记号" width="22" height="49" style="width:0.261em;height:auto;vertical-align:0.000em"> 的函数，不如将我们的微分方程写成如下形式，从而将 <img class="inline-scan" src="../notation/p0428/m007.png" alt="原书行内记号" width="26" height="51" style="width:0.309em;height:auto;vertical-align:-0.029em"> 确定为 <img class="inline-scan" src="../notation/p0428/m008.png" alt="原书行内记号" width="54" height="55" style="width:0.642em;height:auto;vertical-align:-0.159em"> 的函数：

[![原书图文，第 403 页](../../scans/p0428/b003.png)](../../scans/p0428/b003.png)

其中，我们已设 <img class="inline-scan" src="../../scans/p0428/i016.png" alt="原书行内记号" width="418" height="112" style="width:4.966em;height:auto;vertical-align:-0.273em">；借助于第 <img class="inline-scan" src="../notation/p0428/m009.png" alt="原书行内记号" width="35" height="62" style="width:0.416em;height:auto;vertical-align:-0.041em"> 章中所给的方法，我们可以立即完成积分并得到

[![原书图文，第 403 页](../../scans/p0428/b004.png)](../../scans/p0428/b004.png)

解这些方程以求 <img class="inline-scan" src="../../scans/p0428/i018.png" alt="原书行内记号" width="52" height="53" style="width:0.618em;height:auto;vertical-align:-0.154em">，我们得到

[![原书图文，第 403 页](../../scans/p0428/b005.png)](../../scans/p0428/b005.png)

这些方程立刻揭示了运动的一个重要性质：速度不会随时间无限增加，而是趋于一个确定的极限，该极限取决于质量 <img class="inline-scan" src="../../scans/p0428/i019.png" alt="原书行内记号" width="60" height="40" style="width:0.713em;height:auto;vertical-align:0.000em"> 和常数 <img class="inline-scan" src="../notation/p0428/m010.png" alt="原书行内记号" width="33" height="42" style="width:0.392em;height:auto;vertical-align:-0.005em">（后者又取决于下落物体的形状和空气密度）。

<a id="page-429"></a>

## 第 404 页

[原始扫描页](../../scans/p0429.png)

对于

[![原书图文，第 404 页](../../scans/p0429/b001.png)](../../scans/p0429/b001.png)

对于极限速度，摩擦阻力恰好平衡重力吸引。利用第 <img class="inline-scan" src="../notation/p0429/m002.png" alt="原书行内记号" width="60" height="75" style="width:0.735em;height:auto;vertical-align:-0.175em"> 章的方法，对 <img class="inline-scan" src="../notation/p0429/m001.png" alt="原书行内记号" width="298" height="81" style="width:3.649em;height:auto;vertical-align:-0.237em"> 的表达式进行第二次积分，可得下述结果（可通过求导予以验证）。

[![原书图文，第 404 页](../../scans/p0429/b002.png)](../../scans/p0429/b002.png)

其中 <img class="inline-scan" src="../notation/p0429/m003.png" alt="原书行内记号" width="36" height="43" style="width:0.441em;height:auto;vertical-align:-0.053em"> 为积分常数。此处，<img class="inline-scan" src="../../scans/p0429/i007.png" alt="原书行内记号" width="70" height="65" style="width:0.857em;height:auto;vertical-align:-0.196em"> 时刻是粒子本应具有的速率为 <img class="inline-scan" src="../notation/p0429/m004.png" alt="原书行内记号" width="42" height="61" style="width:0.514em;height:auto;vertical-align:-0.028em"> 且高度为 <img class="inline-scan" src="../notation/p0429/m005.png" alt="原书行内记号" width="36" height="42" style="width:0.441em;height:auto;vertical-align:-0.041em"> 的时刻。若将上述量视为初值，则常数 <img class="inline-scan" src="../../scans/p0429/i008.png" alt="原书行内记号" width="35" height="41" style="width:0.429em;height:auto;vertical-align:-0.024em"> 与 <img class="inline-scan" src="../../scans/p0429/i009.png" alt="原书行内记号" width="72" height="65" style="width:0.882em;height:auto;vertical-align:-0.220em"> 亦可简便地与其他时刻的速度及位置建立联系。

[![原书图文，第 404 页](../../scans/p0429/b003.png)](../../scans/p0429/b003.png)

### 4.6 最简单的弹性振动 {#chapter-04-s6}

作为第二个例子——一个具有重大意义的例子——我们考虑一个沿 <i>x</i> 轴运动的粒子，该粒子受到一个弹性力的作用而被拉回原点。关于弹性力，我们假设它总是指向原点，且其大小与到原点的距离成正比。换句话说，我们取力等于 <img class="inline-scan" src="../notation/p0429/m006.png" alt="原书行内记号" width="179" height="76" style="width:2.192em;height:auto;vertical-align:-0.188em">，其中系数 <img class="inline-scan" src="../notation/p0429/m007.png" alt="原书行内记号" width="45" height="63" style="width:0.551em;height:auto;vertical-align:-0.016em"> 是弹性连接刚度的度量。由于 <img class="inline-scan" src="../../scans/p0429/i015.png" alt="原书行内记号" width="44" height="61" style="width:0.539em;height:auto;vertical-align:-0.012em"> 被假定为正数，当 <img class="inline-scan" src="../../scans/p0429/i016.png" alt="原书行内记号" width="42" height="38" style="width:0.514em;height:auto;vertical-align:0.012em"> 为正时，力为负；当 <img class="inline-scan" src="../../scans/p0429/i017.png" alt="原书行内记号" width="42" height="38" style="width:0.514em;height:auto;vertical-align:0.049em"> 为负时，力为正。牛顿定律现在告诉我们

[![原书图文，第 404 页](../../scans/p0429/b004.png)](../../scans/p0429/b004.png)

该微分方程本身并不能完全确定运动，但对于给定的某一时刻，例如 <img class="inline-scan" src="../../scans/p0429/i018.png" alt="原书行内记号" width="211" height="72" style="width:2.584em;height:auto;vertical-align:-0.135em">，我们可以任意指定初始位置 <img class="inline-scan" src="../../scans/p0429/i019.png" alt="原书行内记号" width="331" height="79" style="width:4.053em;height:auto;vertical-align:-0.196em"> 和初始速度 <img class="inline-scan" src="../../scans/p0429/i020.png" alt="原书行内记号" width="354" height="78" style="width:4.335em;height:auto;vertical-align:-0.159em">；换言之，用物理语言来说，我们可以让粒子从任意位置出发，以任意速度开始运动；此后，运动由微分方程确定。在数学上，这表达为：我们微分方程的通解包含两个积分常数，最初它们是未确定的，

<a id="page-430"></a>

## 第 405 页

[原始扫描页](../../scans/p0430.png)

我们通过初始条件求出这些值。我们将立即证明这一事实。

[![原书图文，第 405 页](../../scans/p0430/b001.png)](../../scans/p0430/b001.png)

我们可以直接陈述这样一个解。如果我们代入 <img class="inline-scan" src="../notation/p0430/expr-2e1f83d2b8c19d.png" alt="原书行内公式" width="408" height="109" style="width:4.848em;height:auto;vertical-align:-0.218em">，则微分方程变为 <img class="inline-scan" src="../../scans/p0430/i001.png" alt="原书行内记号" width="587" height="83" style="width:6.974em;height:auto;vertical-align:-0.226em">。将 <img class="inline-scan" src="../notation/p0430/m001.png" alt="原书行内记号" width="253" height="51" style="width:3.006em;height:auto;vertical-align:-0.028em"> 代入自变量，该方程便化为 <img class="inline-scan" src="../../scans/p0430/i008.png" alt="原书行内记号" width="342" height="83" style="width:4.063em;height:auto;vertical-align:-0.273em"> 章中讨论的 <img class="inline-scan" src="../../scans/p0430/i007.png" alt="原书行内记号" width="515" height="82" style="width:6.119em;height:auto;vertical-align:-0.226em"> 形式。因此，我们的微分方程由所有下述函数满足：

[![原书图文，第 405 页](../../scans/p0430/b002.png)](../../scans/p0430/b002.png)

这也可以通过求导立即验证（其中 <img class="inline-scan" src="../notation/p0430/m002.png" alt="原书行内记号" width="63" height="59" style="width:0.749em;height:auto;vertical-align:-0.219em"> 和 <img class="inline-scan" src="../notation/p0430/m003.png" alt="原书行内记号" width="66" height="58" style="width:0.784em;height:auto;vertical-align:-0.207em"> 表示任意选取的常数）。在第 <img class="inline-scan" src="../../scans/p0430/i010.png" alt="原书行内记号" width="352" height="83" style="width:4.182em;height:auto;vertical-align:-0.273em"> 章中，我们曾看到微分方程没有其他解，因此，在弹性力作用下的一切此类运动均由此表达式给出。这可以很容易地写成如下形式

[![原书图文，第 405 页](../../scans/p0430/b003.png)](../../scans/p0430/b003.png)

我们只需写出 <img class="inline-scan" src="../notation/p0430/m004.png" alt="原书行内记号" width="570" height="81" style="width:6.772em;height:auto;vertical-align:-0.219em"> 和 <img class="inline-scan" src="../notation/p0430/m005.png" alt="原书行内记号" width="532" height="80" style="width:6.321em;height:auto;vertical-align:-0.195em">，即引入新的常数 <img class="inline-scan" src="../notation/p0430/m008.png" alt="原书行内记号" width="43" height="43" style="width:0.511em;height:auto;vertical-align:-0.040em"> 和 <img class="inline-scan" src="../notation/p0430/m009.png" alt="原书行内记号" width="57" height="67" style="width:0.677em;height:auto;vertical-align:-0.051em"> 来代替 <img class="inline-scan" src="../notation/p0430/m006.png" alt="原书行内记号" width="62" height="59" style="width:0.737em;height:auto;vertical-align:-0.241em"> 和 <img class="inline-scan" src="../notation/p0430/m007.png" alt="原书行内记号" width="63" height="57" style="width:0.749em;height:auto;vertical-align:-0.218em">。这类运动称为正弦运动或简谐运动。它们是周期性的；任何状态（即位置 <img class="inline-scan" src="../../scans/p0430/i014.png" alt="原书行内记号" width="122" height="79" style="width:1.450em;height:auto;vertical-align:-0.214em"> 和速度 <img class="inline-scan" src="../../scans/p0430/i015.png" alt="原书行内记号" width="149" height="78" style="width:1.770em;height:auto;vertical-align:-0.202em">）在时间 <img class="inline-scan" src="../notation/p0430/m010.png" alt="原书行内记号" width="373" height="84" style="width:4.432em;height:auto;vertical-align:-0.241em"> 后重复，该时间称为周期，因为函数 <img class="inline-scan" src="../../scans/p0430/i017.png" alt="原书行内记号" width="205" height="63" style="width:2.436em;height:auto;vertical-align:-0.024em"> 和 <img class="inline-scan" src="../notation/p0430/m011.png" alt="原书行内记号" width="225" height="52" style="width:2.673em;height:auto;vertical-align:-0.051em"> 的周期为 <img class="inline-scan" src="../../scans/p0430/i019.png" alt="原书行内记号" width="64" height="59" style="width:0.760em;height:auto;vertical-align:-0.024em">。数 <img class="inline-scan" src="../../scans/p0430/i020.png" alt="原书行内记号" width="41" height="41" style="width:0.487em;height:auto;vertical-align:-0.012em"> 称为振荡的最大位移或振幅。数 <img class="inline-scan" src="../../scans/p0430/i021.png" alt="原书行内记号" width="417" height="83" style="width:4.954em;height:auto;vertical-align:-0.214em"> 称为振荡的频率；它度量单位时间内的振荡次数。我们将在第八章回到振荡理论。

### 4.7 沿给定曲线的运动 {#chapter-04-s7}

[![4.7 沿给定曲线的运动](../../scans/p0430/b005.png)](../../scans/p0430/b005.png)

<img class="inline-scan" src="../../scans/p0430/i022.png" alt="原书行内记号" width="60" height="41" style="width:0.758em;height:auto;vertical-align:-0.038em"> 微分方程及其解 现在我们来讨论沿给定曲线在任意给定的力作用下的运动的一般形式问题 <img class="inline-scan" src="../../scans/p0430/i023.png" alt="原书行内记号" width="199" height="78" style="width:2.364em;height:auto;vertical-align:-0.214em"> 我们将通过微分方程确定函数 <img class="inline-scan" src="../../scans/p0430/i024.png" alt="原书行内记号" width="116" height="78" style="width:1.378em;height:auto;vertical-align:-0.214em"> 作为 <img class="inline-scan" src="../../scans/p0430/i025.png" alt="原书行内记号" width="23" height="49" style="width:0.273em;height:auto;vertical-align:-0.012em"> 的函数

[![原书图文，第 405 页](../../scans/p0430/b006.png)](../../scans/p0430/b006.png)

其中 <img class="inline-scan" src="../notation/p0430/m012.png" alt="原书行内记号" width="133" height="79" style="width:1.580em;height:auto;vertical-align:-0.231em"> 为给定函数。<img class="inline-scan" src="../notation/p0430/m013.png" alt="原书行内记号" width="24" height="38" style="width:0.285em;height:auto;vertical-align:0.280em"> 关于 <img class="inline-scan" src="../notation/p0430/m014.png" alt="原书行内记号" width="34" height="43" style="width:0.404em;height:auto;vertical-align:-0.017em"> 的微分方程可通过下述方法完全求解。

[![原书图文，第 405 页](../../scans/p0430/b007.png)](../../scans/p0430/b007.png)

我们沿曲线的原始运动方程为 <img class="inline-scan" src="../notation/p0430/expr-bda066160335e1.png" alt="原书行内公式" width="313" height="74" style="width:4.419em;height:auto;vertical-align:-0.273em">，然而，我们总可以将函数 <img class="inline-scan" src="../../scans/p0430/i026.png" alt="原书行内记号" width="122" height="71" style="width:1.722em;height:auto;vertical-align:-0.311em"> 写成 <img class="inline-scan" src="../../scans/p0430/i027.png" alt="原书行内记号" width="179" height="71" style="width:2.527em;height:auto;vertical-align:-0.282em"> 的形式，从而得到此处所用的更简形式。

<a id="page-431"></a>

## 第 406 页

[原始扫描页](../../scans/p0431.png)

我们考虑 <img class="inline-scan" src="../notation/p0431/m002.png" alt="原书行内记号" width="134" height="83" style="width:1.641em;height:auto;vertical-align:-0.237em"> 的任一原函数 <img class="inline-scan" src="../notation/p0431/m001.png" alt="原书行内记号" width="136" height="80" style="width:1.665em;height:auto;vertical-align:-0.224em">，使得 <img class="inline-scan" src="../../scans/p0431/i002.png" alt="原书行内记号" width="427" height="82" style="width:5.229em;height:auto;vertical-align:-0.233em">。

[![原书图文，第 406 页](../../scans/p0431/b001.png)](../../scans/p0431/b001.png)

并将方程 <img class="inline-scan" src="../notation/p0431/expr-5d106be3fa36e0.png" alt="原书行内公式" width="570" height="83" style="width:6.980em;height:auto;vertical-align:-0.237em"> 的两边同时乘以 <img class="inline-scan" src="../notation/p0431/expr-7e7c7a94691ed5.png" alt="原书行内公式" width="52" height="58" style="width:0.637em;height:auto;vertical-align:-0.041em">。于是，我们可以将左端写成 <img class="inline-scan" src="../../scans/p0431/i003.png" alt="原书行内记号" width="339" height="82" style="width:4.151em;height:auto;vertical-align:-0.233em"> 的形式，这可以通过对右端 <img class="inline-scan" src="../../scans/p0431/i004.png" alt="原书行内记号" width="86" height="72" style="width:1.053em;height:auto;vertical-align:-0.159em"> 求导而立即看出；右端 <img class="inline-scan" src="../notation/p0431/m003.png" alt="原书行内记号" width="213" height="83" style="width:2.608em;height:auto;vertical-align:-0.237em"> 是 <img class="inline-scan" src="../../scans/p0431/i006.png" alt="原书行内记号" width="139" height="78" style="width:1.702em;height:auto;vertical-align:-0.220em"> 对时间 <img class="inline-scan" src="../notation/p0431/m004.png" alt="原书行内记号" width="46" height="64" style="width:0.563em;height:auto;vertical-align:-0.188em"> 的导数，这里 <img class="inline-scan" src="../notation/p0431/m005.png" alt="原书行内记号" width="139" height="80" style="width:1.702em;height:auto;vertical-align:-0.224em"> 中的 <img class="inline-scan" src="../../scans/p0431/i008.png" alt="原书行内记号" width="32" height="41" style="width:0.392em;height:auto;vertical-align:-0.012em"> 被视为 <img class="inline-scan" src="../../scans/p0431/i009.png" alt="原书行内记号" width="42" height="49" style="width:0.514em;height:auto;vertical-align:-0.024em"> 的函数。因此，我们立即得到

[![原书图文，第 406 页](../../scans/p0431/b002.png)](../../scans/p0431/b002.png)

或通过积分

[![原书图文，第 406 页](../../scans/p0431/b003.png)](../../scans/p0431/b003.png)

其中 <img class="inline-scan" src="../notation/p0431/m006.png" alt="原书行内记号" width="35" height="42" style="width:0.429em;height:auto;vertical-align:-0.029em"> 表示一个待定常数。

我们现在已经得到一个仅涉及函数集}及其一阶导数的方程。（稍后我们将把这个方程解释为运动过程中能量守恒的表达式。）让我们写下

[![原书图文，第 406 页](../../scans/p0431/b004.png)](../../scans/p0431/b004.png)

该方程的形式为 <img class="inline-scan" src="../notation/p0431/expr-bbe097c945fae3.png" alt="原书行内公式" width="778" height="108" style="width:9.527em;height:auto;vertical-align:-0.224em">。我们看到，由此我们无法立即通过积分求出 <img class="inline-scan" src="../../scans/p0431/i012.png" alt="原书行内记号" width="33" height="42" style="width:0.404em;height:auto;vertical-align:-0.037em"> 作为 <img class="inline-scan" src="../../scans/p0431/i013.png" alt="原书行内记号" width="22" height="50" style="width:0.269em;height:auto;vertical-align:-0.024em"> 的函数。然而，如果我们首先满足于求出逆函数 <img class="inline-scan" src="../../scans/p0431/i014.png" alt="原书行内记号" width="132" height="78" style="width:1.616em;height:auto;vertical-align:-0.208em">，即粒子到达某一确定位置 <img class="inline-scan" src="../notation/p0431/m007.png" alt="原书行内记号" width="52" height="44" style="width:0.637em;height:auto;vertical-align:-0.042em"> 所需的时间，那么对于 <img class="inline-scan" src="../notation/p0431/m008.png" alt="原书行内记号" width="111" height="81" style="width:1.359em;height:auto;vertical-align:-0.274em">，我们就得到方程

[![原书图文，第 406 页](../../scans/p0431/b005.png)](../../scans/p0431/b005.png)

因此，函数 <img class="inline-scan" src="../../scans/p0431/i016.png" alt="原书行内记号" width="110" height="77" style="width:1.347em;height:auto;vertical-align:-0.208em"> 的导数是已知的，并且我们有

[![原书图文，第 406 页](../../scans/p0431/b006.png)](../../scans/p0431/b006.png)

其中 <img class="inline-scan" src="../notation/p0431/m009.png" alt="原书行内记号" width="63" height="58" style="width:0.771em;height:auto;vertical-align:-0.238em"> 是另一个积分常数。一旦我们完成了这一最后的积分，问题便已解决；虽然我们没有确定位置 <img class="inline-scan" src="../../scans/p0431/i018.png" alt="原书行内记号" width="32" height="41" style="width:0.392em;height:auto;vertical-align:0.000em"> 作为 <img class="inline-scan" src="../../scans/p0431/i019.png" alt="原书行内记号" width="43" height="61" style="width:0.527em;height:auto;vertical-align:-0.159em"> 的函数，但我们却反解出时间 <img class="inline-scan" src="../../scans/p0431/i020.png" alt="原书行内记号" width="22" height="48" style="width:0.269em;height:auto;vertical-align:-0.012em"> 作为位置 <img class="inline-scan" src="../../scans/p0431/i021.png" alt="原书行内记号" width="49" height="42" style="width:0.600em;height:auto;vertical-align:-0.012em"> 的函数。两个积分常数 <img class="inline-scan" src="../notation/p0431/m010.png" alt="原书行内记号" width="35" height="43" style="width:0.429em;height:auto;vertical-align:-0.030em"> 和 <img class="inline-scan" src="../notation/p0431/m011.png" alt="原书行内记号" width="63" height="59" style="width:0.771em;height:auto;vertical-align:-0.213em"> 依然存在，这使我们能够将通解适配于特殊的初始条件。

一般性的讨论可以通过我们之前的例子来说明：

[![原书图文，第 406 页](../../scans/p0431/b007.png)](../../scans/p0431/b007.png)

若将 <img class="inline-scan" src="../notation/p0431/m012.png" alt="原书行内记号" width="43" height="39" style="width:0.527em;height:auto;vertical-align:0.019em"> 与 <img class="inline-scan" src="../notation/p0431/m013.png" alt="原书行内记号" width="731" height="80" style="width:8.951em;height:auto;vertical-align:-0.201em"> 对应，并将 <img class="inline-scan" src="../notation/p0431/m014.png" alt="原书行内记号" width="545" height="80" style="width:6.673em;height:auto;vertical-align:-0.225em"> 相应地理解为弹性振动，则我们由此得到

<a id="page-432"></a>

## 第 407 页

[原始扫描页](../../scans/p0432.png)

此外，

[![原书图文，第 407 页](../../scans/p0432/b001.png)](../../scans/p0432/b001.png)

然而，这个积分可以通过引入 <img class="inline-scan" src="../../scans/p0432/i001.png" alt="原书行内记号" width="261" height="107" style="width:3.132em;height:auto;vertical-align:-0.228em"> 作为新变量来轻松求解：由此我们得到

[![原书图文，第 407 页](../../scans/p0432/b002.png)](../../scans/p0432/b002.png)

或者，构造反函数，

[![原书图文，第 407 页](../../scans/p0432/b003.png)](../../scans/p0432/b003.png)

因此，我们得到的解的公式与之前完全相同。

从这一例子中，我们也能看到积分常数意味着什么以及它们应如何确定。例如，如果我们要求在时刻 <img class="inline-scan" src="../../scans/p0432/i002.png" alt="原书行内记号" width="192" height="62" style="width:2.304em;height:auto;vertical-align:-0.012em"> 粒子位于点 <img class="inline-scan" src="../../scans/p0432/i003.png" alt="原书行内记号" width="200" height="61" style="width:2.400em;height:auto;vertical-align:-0.036em">，且在该瞬时具有速度 <img class="inline-scan" src="../../scans/p0432/i004.png" alt="原书行内记号" width="317" height="79" style="width:3.804em;height:auto;vertical-align:-0.216em">，我们就得到两个方程

[![原书图文，第 407 页](../../scans/p0432/b004.png)](../../scans/p0432/b004.png)

由此可知，常数的值为 <img class="inline-scan" src="../notation/p0432/m001.png" alt="原书行内记号" width="507" height="81" style="width:6.084em;height:auto;vertical-align:-0.232em">。积分常数 <img class="inline-scan" src="../notation/p0432/m002.png" alt="原书行内记号" width="37" height="42" style="width:0.444em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0432/m003.png" alt="原书行内记号" width="64" height="59" style="width:0.768em;height:auto;vertical-align:-0.220em"> 可以在初始位置 <img class="inline-scan" src="../../scans/p0432/i006.png" alt="原书行内记号" width="63" height="59" style="width:0.756em;height:auto;vertical-align:-0.204em"> 和初始速度 <img class="inline-scan" src="../notation/p0432/m004.png" alt="原书行内记号" width="61" height="75" style="width:0.732em;height:auto;vertical-align:-0.220em">（在时刻 <img class="inline-scan" src="../notation/p0432/m005.png" alt="原书行内记号" width="221" height="79" style="width:2.652em;height:auto;vertical-align:-0.196em">）被任意给定的情况下，以完全相同的方式确定。

<img class="inline-scan" src="../../scans/p0432/i009.png" alt="原书行内记号" width="60" height="61" style="width:0.735em;height:auto;vertical-align:-0.024em"> 质点沿 <img class="inline-scan" src="../notation/p0432/m006.png" alt="原书行内记号" width="45" height="44" style="width:0.551em;height:auto;vertical-align:-0.028em"> 曲线下滑。上述方法可非常简单地处理重力作用下质点沿无摩擦曲线下滑的情形。我们已在 [第 401 页](chapter-04.md#page-426) 处求得该情形对应的运动方程：

[![原书图文，第 407 页](../../scans/p0432/b005.png)](../../scans/p0432/b005.png)

其中，字母上方的点表示对时间 <img class="inline-scan" src="../notation/p0432/m008.png" alt="原书行内记号" width="44" height="52" style="width:0.528em;height:auto;vertical-align:-0.041em"> 求导。方程右端是 <img class="inline-scan" src="../../scans/p0432/i017.png" alt="原书行内记号" width="52" height="54" style="width:0.624em;height:auto;vertical-align:-0.156em"> 的已知函数：给定了曲线，<img class="inline-scan" src="../notation/p0432/m009.png" alt="原书行内记号" width="43" height="40" style="width:0.516em;height:auto;vertical-align:0.019em"> 和 <img class="inline-scan" src="../notation/p0432/m010.png" alt="原书行内记号" width="42" height="58" style="width:0.504em;height:auto;vertical-align:-0.197em"> 便都是已知的。

[![原书图文，第 407 页](../../scans/p0432/b006.png)](../../scans/p0432/b006.png)

<img class="inline-scan" src="../notation/p0432/m011.png" alt="原书行内记号" width="53" height="43" style="width:0.623em;height:auto;vertical-align:-0.027em"> 的函数。如同上一节，我们将此方程两边同时乘以 <img class="inline-scan" src="../../scans/p0432/i019.png" alt="原书行内记号" width="51" height="58" style="width:0.612em;height:auto;vertical-align:-0.012em">。此时，左端变为关于 <img class="inline-scan" src="../../scans/p0432/i021.png" alt="原书行内记号" width="42" height="50" style="width:0.504em;height:auto;vertical-align:-0.012em"> 的 <img class="inline-scan" src="../../scans/p0432/i020.png" alt="原书行内记号" width="96" height="78" style="width:1.152em;height:auto;vertical-align:-0.216em"> 的导数。如果将 <img class="inline-scan" src="../../scans/p0432/i023.png" alt="原书行内记号" width="35" height="41" style="width:0.420em;height:auto;vertical-align:-0.012em"> 视为 <img class="inline-scan" src="../../scans/p0432/i024.png" alt="原书行内记号" width="43" height="61" style="width:0.516em;height:auto;vertical-align:-0.144em"> 的函数，则右端

<a id="page-433"></a>

## 第 408 页

[原始扫描页](../../scans/p0433.png)

我们方程的解是 <img class="inline-scan" src="../../scans/p0433/i001.png" alt="原书行内记号" width="154" height="65" style="width:1.794em;height:auto;vertical-align:-0.268em"> 对 <img class="inline-scan" src="../../scans/p0433/i002.png" alt="原书行内记号" width="40" height="50" style="width:0.466em;height:auto;vertical-align:0.000em"> 的导数；因此，在积分后，我们有

[![原书图文，第 408 页](../../scans/p0433/b001.png)](../../scans/p0433/b001.png)

其中 <img class="inline-scan" src="../notation/p0433/m001.png" alt="原书行内记号" width="39" height="42" style="width:0.454em;height:auto;vertical-align:-0.027em"> 为积分常数。为了解释这个常数的意义，我们假设在时刻 <img class="inline-scan" src="../../scans/p0433/i004.png" alt="原书行内记号" width="191" height="61" style="width:2.225em;height:auto;vertical-align:0.000em">，我们的粒子位于曲线上坐标为 <img class="inline-scan" src="../notation/p0433/m002.png" alt="原书行内记号" width="73" height="60" style="width:0.850em;height:auto;vertical-align:-0.225em"> 和 <img class="inline-scan" src="../notation/p0433/m003.png" alt="原书行内记号" width="72" height="61" style="width:0.839em;height:auto;vertical-align:-0.225em"> 的点，并且在这一瞬间其速度为零，即 <img class="inline-scan" src="../../scans/p0433/i006.png" alt="原书行内记号" width="316" height="79" style="width:3.682em;height:auto;vertical-align:-0.210em">。于是，代入 <img class="inline-scan" src="../notation/p0433/m004.png" alt="原书行内记号" width="192" height="64" style="width:2.237em;height:auto;vertical-align:-0.028em"> 得

[![原书图文，第 408 页](../../scans/p0433/b002.png)](../../scans/p0433/b002.png)

立即得到 <img class="inline-scan" src="../notation/p0433/expr-28b64ae14da7ec.png" alt="原书行内公式" width="533" height="85" style="width:6.210em;height:auto;vertical-align:-0.260em">，因此由于 <img class="inline-scan" src="../notation/p0433/m005.png" alt="原书行内记号" width="63" height="65" style="width:0.734em;height:auto;vertical-align:-0.051em"> 永远不可能为负，我们看到粒子的高度 <img class="inline-scan" src="../../scans/p0433/i009.png" alt="原书行内记号" width="41" height="57" style="width:0.478em;height:auto;vertical-align:-0.186em"> 永远不会超过数值 <img class="inline-scan" src="../../scans/p0433/i010.png" alt="原书行内记号" width="89" height="59" style="width:1.037em;height:auto;vertical-align:-0.210em">，并且仅在粒子速度为零的那些时刻达到该值。粒子位置越低，速度越大。现在，我们不把 <img class="inline-scan" src="../../scans/p0433/i011.png" alt="原书行内记号" width="35" height="42" style="width:0.408em;height:auto;vertical-align:-0.012em"> 视为 <img class="inline-scan" src="../../scans/p0433/i012.png" alt="原书行内记号" width="25" height="50" style="width:0.291em;height:auto;vertical-align:-0.012em"> 的函数，而是考虑其逆函数 <img class="inline-scan" src="../../scans/p0433/i013.png" alt="原书行内记号" width="132" height="80" style="width:1.538em;height:auto;vertical-align:-0.198em">。为此，我们立即得到

[![原书图文，第 408 页](../../scans/p0433/b003.png)](../../scans/p0433/b003.png)

这等价于

[![原书图文，第 408 页](../../scans/p0433/b004.png)](../../scans/p0433/b004.png)

其中 <img class="inline-scan" src="../notation/p0433/m006.png" alt="原书行内记号" width="65" height="59" style="width:0.757em;height:auto;vertical-align:-0.226em"> 是一个新的积分常数。关于平方根的符号，它与 <img class="inline-scan" src="../../scans/p0433/i015.png" alt="原书行内记号" width="52" height="69" style="width:0.606em;height:auto;vertical-align:-0.140em"> 的符号相同，我们注意到，如果粒子沿着一条处处低于 <img class="inline-scan" src="../../scans/p0433/i017.png" alt="原书行内记号" width="69" height="57" style="width:0.804em;height:auto;vertical-align:-0.186em">（除端点外）的 <img class="inline-scan" src="../../scans/p0433/i016.png" alt="原书行内记号" width="107" height="44" style="width:1.247em;height:auto;vertical-align:-0.012em"> 运动，则符号不会改变。对于 <img class="inline-scan" src="../../scans/p0433/i018.png" alt="原书行内记号" width="35" height="57" style="width:0.408em;height:auto;vertical-align:-0.023em"> 的符号，只能改变

[![原书图文，第 408 页](../../scans/p0433/b005.png)](../../scans/p0433/b005.png)

也就是在 ṡ = 0、即 y − y₀ = 0 处。因此质点只有在曲线上达到最大高度 y₀ 的点才能“折回”。除了弧长 s，还可以用任意参数 θ 表示这条曲线，使 x = ϕ(θ)，y = ψ(θ)。把 θ 引作自变量，便有

[![原书图文，第 408 页](../../scans/p0433/b006.png)](../../scans/p0433/b006.png)

其中函数 <img class="inline-scan" src="../notation/p0433/m009.png" alt="原书行内记号" width="800" height="87" style="width:9.320em;height:auto;vertical-align:-0.249em"> 和 <img class="inline-scan" src="../notation/p0433/m010.png" alt="原书行内记号" width="314" height="84" style="width:3.658em;height:auto;vertical-align:-0.238em"> 是已知的。

为了确定积分常数 <img class="inline-scan" src="../notation/p0433/m011.png" alt="原书行内记号" width="63" height="60" style="width:0.734em;height:auto;vertical-align:-0.215em">，注意当 <img class="inline-scan" src="../../scans/p0433/i026.png" alt="原书行内记号" width="193" height="61" style="width:2.249em;height:auto;vertical-align:-0.023em"> 时，参数 <img class="inline-scan" src="../../scans/p0433/i027.png" alt="原书行内记号" width="35" height="62" style="width:0.408em;height:auto;vertical-align:0.000em"> 取值 <img class="inline-scan" src="../notation/p0433/m012.png" alt="原书行内记号" width="67" height="83" style="width:0.781em;height:auto;vertical-align:-0.215em">。于是立刻得到下列形式的解：

[![原书图文，第 408 页](../../scans/p0433/b007.png)](../../scans/p0433/b007.png)

<a id="page-434"></a>

## 第 409 页

[原始扫描页](../../scans/p0434.png)

我们看到，该方程表示粒子从参数值 <img class="inline-scan" src="../../scans/p0434/i001.png" alt="原书行内记号" width="66" height="80" style="width:0.769em;height:auto;vertical-align:-0.198em"> 运动到参数值 <img class="inline-scan" src="../notation/p0434/m001.png" alt="原书行内记号" width="57" height="67" style="width:0.664em;height:auto;vertical-align:-0.062em"> 所经历的时间。反函数<img class="inline-scan" src="../notation/p0434/m002.png" alt="原书行内记号" width="123" height="83" style="width:1.433em;height:auto;vertical-align:-0.237em">此函数的<img class="inline-scan" src="../notation/p0434/m003.png" alt="原书行内记号" width="123" height="84" style="width:1.433em;height:auto;vertical-align:-0.237em">使我们能够完全描述运动；因为在每一时刻<img class="inline-scan" src="../../scans/p0434/i006.png" alt="原书行内记号" width="24" height="51" style="width:0.280em;height:auto;vertical-align:-0.012em">我们可以确定该点<img class="inline-scan" src="../../scans/p0434/i007.png" alt="原书行内记号" width="837" height="84" style="width:9.751em;height:auto;vertical-align:-0.221em">此时粒子正经过之处。

<img class="inline-scan" src="../../scans/p0434/i008.png" alt="原书行内记号" width="56" height="42" style="width:0.693em;height:auto;vertical-align:-0.025em"> 从上述方程出发，即使在没有显式给出积分结果表达式的情况下，我们也能推导出运动的普遍性质。

[![原书图文，第 409 页](../../scans/p0434/b001.png)](../../scans/p0434/b001.png)

通过简单的直观推理。我们假设我们的曲线如图 4.45 所示。

图 <img class="inline-scan" src="../../scans/p0434/i009.png" alt="原书行内记号" width="168" height="74" style="width:1.957em;height:auto;vertical-align:-0.163em"> 所示的类型，即由一个 <img class="inline-scan" src="../notation/p0434/m004.png" alt="原书行内记号" width="110" height="46" style="width:1.282em;height:auto;vertical-align:-0.015em"> 向下凸；我们取 <img class="inline-scan" src="../../scans/p0434/i011.png" alt="原书行内记号" width="34" height="42" style="width:0.396em;height:auto;vertical-align:-0.012em"> 从左向右增加。如果我们最初在点 <img class="inline-scan" src="../notation/p0434/m005.png" alt="原书行内记号" width="56" height="63" style="width:0.652em;height:auto;vertical-align:-0.027em"> 释放该粒子，其坐标为 <img class="inline-scan" src="../notation/p0434/m006.png" alt="原书行内记号" width="766" height="88" style="width:8.924em;height:auto;vertical-align:-0.248em">。

[![原书图文，第 409 页](../../scans/p0434/b002.png)](../../scans/p0434/b002.png)

对应于 <img class="inline-scan" src="../notation/p0434/expr-9f79b4a9a085fb.png" alt="原书行内公式" width="255" height="83" style="width:2.971em;height:auto;vertical-align:-0.238em">，速度增加，因为加速度 <img class="inline-scan" src="../notation/p0434/expr-103dfdfcd28e5e.png" alt="原书行内公式" width="39" height="59" style="width:0.454em;height:auto;vertical-align:-0.040em"> 为正。粒子从 <img class="inline-scan" src="../notation/p0434/expr-19488b676fc6a6.png" alt="原书行内公式" width="58" height="62" style="width:0.676em;height:auto;vertical-align:-0.040em"> 运动至最低点，速度持续增大。然而，越过最低点后，加速度为负，因为运动方程的右端 <img class="inline-scan" src="../../scans/p0434/i015.png" alt="原书行内记号" width="317" height="87" style="width:3.693em;height:auto;vertical-align:-0.268em"> 为负。因此，速度减小。从

[![原书图文，第 409 页](../../scans/p0434/b003.png)](../../scans/p0434/b003.png)

由方程 <img class="inline-scan" src="../notation/p0434/m007.png" alt="原书行内记号" width="560" height="88" style="width:6.524em;height:auto;vertical-align:-0.296em"> 可知，当粒子到达高度与初始位置 <img class="inline-scan" src="../../scans/p0434/i017.png" alt="原书行内记号" width="75" height="60" style="width:0.874em;height:auto;vertical-align:-0.023em"> 相同的点 <img class="inline-scan" src="../../scans/p0434/i016.png" alt="原书行内记号" width="56" height="60" style="width:0.652em;height:auto;vertical-align:-0.012em"> 时，速度立即变为零。由于加速度仍为负值，粒子在此点必须改变运动方向，从而摆回点 <img class="inline-scan" src="../../scans/p0434/i018.png" alt="原书行内记号" width="87" height="73" style="width:1.014em;height:auto;vertical-align:-0.151em">。这一过程将无限重复。（读者将记得，摩擦已被忽略。）在此振荡运动中，点从 <img class="inline-scan" src="../notation/p0434/m008.png" alt="原书行内记号" width="57" height="61" style="width:0.664em;height:auto;vertical-align:-0.027em"> 返回至 <img class="inline-scan" src="../notation/p0434/m009.png" alt="原书行内记号" width="56" height="62" style="width:0.652em;height:auto;vertical-align:-0.015em"> 所用的时间，显然应与从 <img class="inline-scan" src="../notation/p0434/m010.png" alt="原书行内记号" width="56" height="62" style="width:0.652em;height:auto;vertical-align:-0.015em"> 移至 <img class="inline-scan" src="../notation/p0434/m011.png" alt="原书行内记号" width="75" height="74" style="width:0.874em;height:auto;vertical-align:-0.167em"> 所用的时间相同，因为在相等高度处，<img class="inline-scan" src="../notation/p0434/m012.png" alt="原书行内记号" width="96" height="79" style="width:1.118em;height:auto;vertical-align:-0.179em"> 具有相等的值。若

<a id="page-435"></a>

## 第 410 页

[原始扫描页](../../scans/p0435.png)

我们将从 <img class="inline-scan" src="../../scans/p0435/i001.png" alt="原书行内记号" width="56" height="60" style="width:0.672em;height:auto;vertical-align:-0.036em"> 到 B 再返回所需的时间记为 <img class="inline-scan" src="../../scans/p0435/i002.png" alt="原书行内记号" width="66" height="71" style="width:0.792em;height:auto;vertical-align:-0.144em">，那么运动显然具有周期 <img class="inline-scan" src="../../scans/p0435/i003.png" alt="原书行内记号" width="67" height="60" style="width:0.804em;height:auto;vertical-align:-0.048em">。如果 <img class="inline-scan" src="../notation/p0435/m001.png" alt="原书行内记号" width="68" height="83" style="width:0.816em;height:auto;vertical-align:-0.208em"> 和 <img class="inline-scan" src="../notation/p0435/m002.png" alt="原书行内记号" width="66" height="82" style="width:0.792em;height:auto;vertical-align:-0.208em"> 分别是参数对应于点 <img class="inline-scan" src="../notation/p0435/m003.png" alt="原书行内记号" width="57" height="63" style="width:0.684em;height:auto;vertical-align:-0.016em"> 和 <img class="inline-scan" src="../notation/p0435/m004.png" alt="原书行内记号" width="75" height="73" style="width:0.900em;height:auto;vertical-align:-0.160em"> 的值，则半周期由表达式给出

[![原书图文，第 410 页](../../scans/p0435/b001.png)](../../scans/p0435/b001.png)

如果 <img class="inline-scan" src="../notation/p0435/m005.png" alt="原书行内记号" width="68" height="81" style="width:0.816em;height:auto;vertical-align:-0.209em"> 是参数对应于曲线最低点的值，那么粒子从 <img class="inline-scan" src="../../scans/p0435/i006.png" alt="原书行内记号" width="53" height="60" style="width:0.636em;height:auto;vertical-align:-0.024em"> 落到该最低点所需的时间是

[![原书图文，第 410 页](../../scans/p0435/b002.png)](../../scans/p0435/b002.png)

<img class="inline-scan" src="../notation/p0435/m006.png" alt="原书行内记号" width="62" height="63" style="width:0.729em;height:auto;vertical-align:-0.028em"> 普通摆 最简单的例子是所谓的单摆。此处所考虑的曲线是一个固定半径 <img class="inline-scan" src="../../scans/p0435/i008.png" alt="原书行内记号" width="80" height="58" style="width:0.960em;height:auto;vertical-align:-0.024em"> 的圆。

[![原书图文，第 410 页](../../scans/p0435/b003.png)](../../scans/p0435/b003.png)

其中角度 <img class="inline-scan" src="../../scans/p0435/i009.png" alt="原书行内记号" width="36" height="63" style="width:0.432em;height:auto;vertical-align:0.000em"> 按正方向从静止位置度量。利用余弦的和公式，我们立即从一般表达式 <img class="inline-scan" src="../../scans/p0435/i010.png" alt="原书行内记号" width="135" height="78" style="width:1.620em;height:auto;vertical-align:-0.204em"> 得到

[![原书图文，第 410 页](../../scans/p0435/b004.png)](../../scans/p0435/b004.png)

其中 <img class="inline-scan" src="../notation/p0435/m007.png" alt="原书行内记号" width="555" height="82" style="width:6.660em;height:auto;vertical-align:-0.233em"> 表示摆的振幅，即粒子在时间 <a class="formula-context" data-focus="0.23994,0.00000,0.31523,0.27179" href="../../scans/p0435/b005.png" aria-label="在原书图中定位此式">见原式</a> 以速度 <a class="formula-context" data-focus="0.51152,0.00000,0.58859,0.27179" href="../../scans/p0435/b005.png" aria-label="在原书图中定位此式">见原式</a> 释放时的角位置。通过代入

[![原书图文，第 410 页](../../scans/p0435/b005.png)](../../scans/p0435/b005.png)

我们关于摆的振荡周期的表达式变为

[![原书图文，第 410 页](../../scans/p0435/b006.png)](../../scans/p0435/b006.png)

¹ 这里我们已假设，在运动过程中的某一时刻，速度确实等于零。这一假设排除了摆连续翻转的运动，此时 θ 对一切 t 都单调变化，并不具有周期性。

<a id="page-436"></a>

## 第 411 页

[原始扫描页](../../scans/p0436.png)

因此，我们已将摆的振荡周期表示为椭圆积分（参见 [第 299 页](chapter-03.md#page-324)）。若假设振荡的振幅很小，以至于我们可以以足够的精度将根号下的第二个因子替换为 <img class="inline-scan" src="../../scans/p0436/i002.png" alt="原书行内记号" width="51" height="73" style="width:0.600em;height:auto;vertical-align:-0.153em">，则我们得到表达式

[![原书图文，第 411 页](../../scans/p0436/b001.png)](../../scans/p0436/b001.png)

作为振荡周期的近似值。我们可以利用积分表 <img class="inline-scan" src="../notation/p0436/m001.png" alt="原书行内记号" width="287" height="89" style="width:3.376em;height:auto;vertical-align:-0.311em"> 中的公式 <img class="inline-scan" src="../../scans/p0436/i003.png" alt="原书行内记号" width="70" height="61" style="width:0.824em;height:auto;vertical-align:-0.024em"> 来计算这个最后的积分，并得到 <img class="inline-scan" src="../../scans/p0436/i005.png" alt="原书行内记号" width="288" height="111" style="width:3.388em;height:auto;vertical-align:-0.247em"> 作为 <img class="inline-scan" src="../../scans/p0436/i006.png" alt="原书行内记号" width="65" height="60" style="width:0.765em;height:auto;vertical-align:-0.024em"> 的近似值。在此近似阶上，周期与 <img class="inline-scan" src="../../scans/p0436/i007.png" alt="原书行内记号" width="85" height="80" style="width:1.000em;height:auto;vertical-align:-0.212em"> 无关，即与摆的振荡振幅无关。显然，精确周期更大，且随 <img class="inline-scan" src="../../scans/p0436/i008.png" alt="原书行内记号" width="85" height="79" style="width:1.000em;height:auto;vertical-align:-0.188em"> 增加而增大。由于在积分区间内

[![原书图文，第 411 页](../../scans/p0436/b002.png)](../../scans/p0436/b002.png)

我们求得该周期的估计值

[![原书图文，第 411 页](../../scans/p0436/b003.png)](../../scans/p0436/b003.png)

对于角度 <a class="formula-context" data-focus="0.16789,0.75216,0.28684,1.00000" href="../../scans/p0436/b003.png" aria-label="在原书图中定位此式">见原式</a>，我们有 <a class="formula-context" data-focus="0.42225,0.75216,0.83283,1.00000" href="../../scans/p0436/b003.png" aria-label="在原书图中定位此式">见原式</a>，因此周期由公式 <img class="inline-scan" src="../../scans/p0436/i009.png" alt="原书行内记号" width="291" height="112" style="width:3.424em;height:auto;vertical-align:-0.259em"> 给出，其相对误差小于 <a class="formula-context" data-focus="0.08837,0.00000,0.14126,0.53168" href="../../scans/p0436/b004.png" aria-label="在原书图中定位此式">见原式</a>。为了对 <img class="inline-scan" src="../notation/p0436/expr-78829f96676c27.png" alt="原书行内公式" width="57" height="62" style="width:0.671em;height:auto;vertical-align:-0.027em"> 中的椭圆积分进行更精细的近似，请参见

[![原书图文，第 411 页](../../scans/p0436/b004.png)](../../scans/p0436/b004.png)

<img class="inline-scan" src="../notation/p0436/m002.png" alt="原书行内记号" width="58" height="43" style="width:0.689em;height:auto;vertical-align:-0.029em"> 摆钟 普通摆的振动周期并不严格独立于振幅，这一事实促使克里斯蒂安·惠更斯在他长期致力于制造精确时钟的过程中，去寻找一条曲线 <img class="inline-scan" src="../notation/p0436/m003.png" alt="原书行内记号" width="60" height="62" style="width:0.706em;height:auto;vertical-align:-0.028em">，使得其振动周期与振动物体开始运动的起始位置 <img class="inline-scan" src="../notation/p0436/m004.png" alt="原书行内记号" width="59" height="62" style="width:0.694em;height:auto;vertical-align:-0.040em"> 无关。<img class="inline-scan" src="../notation/p0436/m005.png" alt="原书行内记号" width="25" height="39" style="width:0.294em;height:auto;vertical-align:0.301em"> 惠更斯认识到，摆线就是这样的曲线。

为了使质点能够实际在摆线上作往复振动，摆线的尖点必须指向与重力方向相反的方向；也就是说，我们必须将所考虑的摆线旋转

[![原书图文，第 411 页](../../scans/p0436/b005.png)](../../scans/p0436/b005.png)

此前 <img class="inline-scan" src="../notation/p0436/m006.png" alt="原书行内记号" width="268" height="88" style="width:3.153em;height:auto;vertical-align:-0.298em"> 关于 <img class="inline-scan" src="../notation/p0436/m007.png" alt="原书行内记号" width="337" height="81" style="width:3.965em;height:auto;vertical-align:-0.192em"> 图 <img class="inline-scan" src="../notation/p0436/m008.png" alt="原书行内记号" width="420" height="86" style="width:4.941em;height:auto;vertical-align:-0.274em">。因此我们 <img class="inline-scan" src="../../scans/p0436/i014.png" alt="原书行内记号" width="20" height="30" style="width:0.279em;height:auto;vertical-align:0.251em">。振荡则称为等时。

<a id="page-437"></a>

## 第 412 页

[原始扫描页](../../scans/p0437.png)

写出摆线的方程，形式为

[![原书图文，第 412 页](../../scans/p0437/b001.png)](../../scans/p0437/b001.png)

这也涉及将参数 <img class="inline-scan" src="../notation/p0437/expr-939021290f3ac2.png" alt="原书行内公式" width="27" height="52" style="width:0.327em;height:auto;vertical-align:-0.029em"> 变为 <img class="inline-scan" src="../notation/p0437/expr-ab511d6bb0abd1.png" alt="原书行内公式" width="217" height="74" style="width:2.630em;height:auto;vertical-align:-0.126em">（图 <img class="inline-scan" src="../notation/p0437/expr-383b37f4adfd99.png" alt="原书行内公式" width="198" height="80" style="width:2.400em;height:auto;vertical-align:-0.223em"> 图 4.46。摆线摆所描述的路径。）

粒子从高度为某点出发到达某点所需的时间

[![原书图文，第 412 页](../../scans/p0437/b002.png)](../../scans/p0437/b002.png)

降至最低点，再由公式 <img class="inline-scan" src="../notation/p0437/m001.png" alt="原书行内记号" width="137" height="81" style="width:1.623em;height:auto;vertical-align:-0.241em"> 的 [第 410 页](chapter-04.md#page-435)， 升至高度 <img class="inline-scan" src="../../scans/p0437/i001.png" alt="原书行内记号" width="89" height="58" style="width:1.079em;height:auto;vertical-align:-0.194em">，是

[![原书图文，第 412 页](../../scans/p0437/b003.png)](../../scans/p0437/b003.png)

采用与单摆周期完全相同的代换，我们得到积分

[![原书图文，第 412 页](../../scans/p0437/b004.png)](../../scans/p0437/b004.png)

因此我们得到

[![原书图文，第 412 页](../../scans/p0437/b005.png)](../../scans/p0437/b005.png)

因此，振荡的周期 <img class="inline-scan" src="../../scans/p0437/i002.png" alt="原书行内记号" width="67" height="71" style="width:0.812em;height:auto;vertical-align:-0.145em"> 确实与振幅 <img class="inline-scan" src="../notation/p0437/m003.png" alt="原书行内记号" width="85" height="81" style="width:1.030em;height:auto;vertical-align:-0.210em"> 无关。将在 [第 428 页](chapter-04.md#page-453)。 中描述一种实际约束粒子沿摆线运动的简单方法。

<a id="page-438"></a>

## 第 413 页

[原始扫描页](../../scans/p0438.png)

### 4.8 引力场中的运动 {#chapter-04-s8}

[![4.8 引力场中的运动](../../scans/p0438/b001.png)](../../scans/p0438/b001.png)

作为无约束运动的例子，我们考虑一个粒子在吸引质量的引力场中运动。

<img class="inline-scan" src="../../scans/p0438/i001.png" alt="原书行内记号" width="61" height="42" style="width:0.755em;height:auto;vertical-align:-0.037em"> 牛顿万有引力定律。开普勒对行星运动的描述，该描述基于第谷·布拉赫的精确观测，促使牛顿提出了任意两个粒子之间引力作用的普遍定律。

设<img class="inline-scan" src="../notation/p0438/expr-7048dcc24219c5.png" alt="原书行内公式" width="444" height="81" style="width:5.437em;height:auto;vertical-align:-0.212em">且<a class="formula-context" data-focus="0.31383,0.00027,0.45351,0.10235" href="../../scans/p0438/b002.png" aria-label="在原书图中定位此式">见原式</a>为两个质量为<img class="inline-scan" src="../notation/p0438/expr-fdfee964e68830.png" alt="原书行内公式" width="92" height="59" style="width:1.127em;height:auto;vertical-align:-0.200em">且<img class="inline-scan" src="../notation/p0438/expr-7131ac4b0ee356.png" alt="原书行内公式" width="86" height="56" style="width:1.053em;height:auto;vertical-align:-0.151em"><a class="formula-context" data-focus="0.42336,0.11902,0.64273,0.22110" href="../../scans/p0438/b002.png" aria-label="在原书图中定位此式">见原式</a>是……之间的距离。设 <a class="formula-context" data-focus="0.25924,0.11902,0.39723,0.22110" href="../../scans/p0438/b002.png" aria-label="在原书图中定位此式">见原式</a> 为粒子。因此，<img class="inline-scan" src="../notation/p0438/m001.png" alt="原书行内记号" width="82" height="76" style="width:1.004em;height:auto;vertical-align:-0.224em"> 对 <img class="inline-scan" src="../notation/p0438/m002.png" alt="原书行内记号" width="57" height="60" style="width:0.698em;height:auto;vertical-align:-0.028em"> 施加一个力 <img class="inline-scan" src="../notation/p0438/m003.png" alt="原书行内记号" width="52" height="60" style="width:0.637em;height:auto;vertical-align:-0.028em">，其方向为

[![原书图文，第 413 页](../../scans/p0438/b002.png)](../../scans/p0438/b002.png)

<img class="inline-scan" src="../notation/p0438/expr-5fc2e120826f7a.png" alt="原书行内公式" width="147" height="113" style="width:1.800em;height:auto;vertical-align:-0.238em">并且其模长<a class="formula-context" data-focus="0.38142,0.35435,0.58732,0.45643" href="../../scans/p0438/b002.png" aria-label="在原书图中定位此式">见原式</a>其中<img class="inline-scan" src="../notation/p0438/expr-f0343a3e1edd71.png" alt="原书行内公式" width="44" height="61" style="width:0.539em;height:auto;vertical-align:-0.250em">是“万有引力常数”。由于<img class="inline-scan" src="../notation/p0438/m004.png" alt="原书行内记号" width="52" height="60" style="width:0.637em;height:auto;vertical-align:-0.029em">则仅能相差一个正因子与向量<img class="inline-scan" src="../notation/p0438/m005.png" alt="原书行内记号" width="151" height="77" style="width:1.849em;height:auto;vertical-align:-0.224em">其本身具有大小<img class="inline-scan" src="../notation/p0438/m006.png" alt="原书行内记号" width="51" height="54" style="width:0.624em;height:auto;vertical-align:-0.163em">我们必须有：这引力定律适用于粒子，即那些可以被视为集中于一点、忽略其实际尺寸的物体（图。<img class="inline-scan" src="../../scans/p0438/i003.png" alt="原书行内记号" width="194" height="77" style="width:2.376em;height:auto;vertical-align:-0.233em">对于其相互距离与直径相比巨大的天体，这种假设的合理性是足够的。牛顿通过证明，同一吸引定律同样适用于一个质量为 <img class="inline-scan" src="../../scans/p0438/i004.png" alt="原书行内记号" width="91" height="58" style="width:1.114em;height:auto;vertical-align:-0.208em"> 且具有一定范围的物体对一个质量为 <img class="inline-scan" src="../../scans/p0438/i005.png" alt="原书行内记号" width="84" height="52" style="width:1.029em;height:auto;vertical-align:-0.171em"> 的质点，条件是：该物体为密度均匀的球体，或者更一般地，该物体由密度均匀的同心球壳构成。在这种情况下，物体对位于其外部的粒子 <img class="inline-scan" src="../../scans/p0438/i006.png" alt="原书行内记号" width="53" height="57" style="width:0.649em;height:auto;vertical-align:-0.012em"> 的引力，等同于物体的总质量 <img class="inline-scan" src="../../scans/p0438/i007.png" alt="原书行内记号" width="91" height="57" style="width:1.114em;height:auto;vertical-align:-0.220em"> 集中于其中心 <img class="inline-scan" src="../notation/p0438/m007.png" alt="原书行内记号" width="81" height="76" style="width:0.992em;height:auto;vertical-align:-0.213em"> 时所产生的引力（见图 <img class="inline-scan" src="../notation/p0438/m008.png" alt="原书行内记号" width="195" height="77" style="width:2.388em;height:auto;vertical-align:-0.189em">）。地球可相当精确地被视为由密度恒定的同心层构成，因此地球对位于其表面、质量为 <img class="inline-scan" src="../../scans/p0438/i009.png" alt="原书行内记号" width="61" height="40" style="width:0.747em;height:auto;vertical-align:0.000em"> 的质点的引力指向地球中心 <img class="inline-scan" src="../../scans/p0438/i010.png" alt="原书行内记号" width="77" height="75" style="width:0.943em;height:auto;vertical-align:-0.171em">（即对观察者而言竖直向下），其大小为 <img class="inline-scan" src="../notation/p0438/m009.png" alt="原书行内记号" width="334" height="86" style="width:4.090em;height:auto;vertical-align:-0.261em">，其中 <img class="inline-scan" src="../notation/p0438/m010.png" alt="原书行内记号" width="58" height="61" style="width:0.710em;height:auto;vertical-align:-0.029em"> 为地球半径，<img class="inline-scan" src="../../scans/p0438/i012.png" alt="原书行内记号" width="91" height="57" style="width:1.114em;height:auto;vertical-align:-0.171em"> 为其质量。因此，我们可以将 <img class="inline-scan" src="../notation/p0438/m011.png" alt="原书行内记号" width="312" height="85" style="width:3.820em;height:auto;vertical-align:-0.262em"> 与 <img class="inline-scan" src="../notation/p0438/m012.png" alt="原书行内记号" width="124" height="65" style="width:1.518em;height:auto;vertical-align:-0.311em"> 等同起来，其中 <img class="inline-scan" src="../notation/p0438/m013.png" alt="原书行内记号" width="48" height="65" style="width:0.588em;height:auto;vertical-align:-0.299em"> 为重力加速度（参见 [第 398 页](chapter-04.md#page-423)）。换言之，我们有 <img class="inline-scan" src="../../scans/p0438/i015.png" alt="原书行内记号" width="440" height="88" style="width:5.388em;height:auto;vertical-align:-0.282em">。

从牛顿的基本定律，我们求得一个质量为 <img class="inline-scan" src="../../scans/p0438/i017.png" alt="原书行内记号" width="61" height="41" style="width:0.747em;height:auto;vertical-align:0.024em"> 的粒子 <img class="inline-scan" src="../../scans/p0438/i016.png" alt="原书行内记号" width="54" height="58" style="width:0.661em;height:auto;vertical-align:0.012em">，在受到位于 <img class="inline-scan" src="../../scans/p0438/i019.png" alt="原书行内记号" width="81" height="75" style="width:0.992em;height:auto;vertical-align:-0.184em"> 的质量 <img class="inline-scan" src="../../scans/p0438/i018.png" alt="原书行内记号" width="92" height="57" style="width:1.127em;height:auto;vertical-align:-0.196em"> 的引力作用下的运动情况。

<a id="page-439"></a>

## 第 414 页

[原始扫描页](../../scans/p0439.png)

运动方程

[![原书图文，第 414 页](../../scans/p0439/b001.png)](../../scans/p0439/b001.png)

我们现在作进一步的简化假设，即 <img class="inline-scan" src="../../scans/p0439/i001.png" alt="原书行内记号" width="92" height="58" style="width:1.127em;height:auto;vertical-align:-0.220em"> 是如此之多

[![原书图文，第 414 页](../../scans/p0439/b002.png)](../../scans/p0439/b002.png)

大于 <img class="inline-scan" src="../notation/p0439/m001.png" alt="原书行内记号" width="63" height="43" style="width:0.771em;height:auto;vertical-align:-0.029em"> 的数值，使得 <img class="inline-scan" src="../notation/p0439/m002.png" alt="原书行内记号" width="58" height="60" style="width:0.710em;height:auto;vertical-align:-0.017em"> 对 <img class="inline-scan" src="../notation/p0439/m003.png" alt="原书行内记号" width="83" height="77" style="width:1.016em;height:auto;vertical-align:-0.225em"> 的引力效应可以忽略不计。图 4.47。(a) 牛顿两粒子间的引力。(b) 地球引力。

并且 <img class="inline-scan" src="../notation/p0439/m004.png" alt="原书行内记号" width="82" height="77" style="width:1.004em;height:auto;vertical-align:-0.213em"> 可被视为静止。例如，这适用于像太阳和行星，或者地球和地表上的物体这样的一对物体。将坐标原点取在 <img class="inline-scan" src="../../scans/p0439/i003.png" alt="原书行内记号" width="80" height="75" style="width:0.980em;height:auto;vertical-align:-0.196em">，则对于 <img class="inline-scan" src="../notation/p0439/m005.png" alt="原书行内记号" width="360" height="81" style="width:4.408em;height:auto;vertical-align:-0.224em"> 我们有运动方程

[![原书图文，第 414 页](../../scans/p0439/b003.png)](../../scans/p0439/b003.png)

在 <img class="inline-scan" src="../notation/p0439/expr-bc4c21f316fa55.png" alt="原书行内公式" width="506" height="108" style="width:6.196em;height:auto;vertical-align:-0.200em"> 条件下

<a id="page-440"></a>

## 第 415 页

[原始扫描页](../../scans/p0440.png)

[![原书图文，第 415 页](../../scans/p0440/b001.png)](../../scans/p0440/b001.png)

<img class="inline-scan" src="../../scans/p0440/i001.png" alt="原书行内记号" width="61" height="62" style="width:0.739em;height:auto;vertical-align:-0.024em"> 绕吸引中心的圆周运动。我们将不试图求解这些微分方程的最一般解（众所周知，这将对应于沿圆锥曲线路径的运动，其中一个焦点位于吸引中心）。相反，我们将仅考虑与这些方程相容的最简单类型的运动，即绕原点的匀速圆周运动和沿从原点出发的半径的运动。对于 <img class="inline-scan" src="../../scans/p0440/i002.png" alt="原书行内记号" width="56" height="59" style="width:0.652em;height:auto;vertical-align:0.000em"> 绕半径为 <img class="inline-scan" src="../../scans/p0440/i003.png" alt="原书行内记号" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.023em"> 的圆绕原点的匀速圆周运动，我们有 <img class="inline-scan" src="../notation/p0440/m001.png" alt="原书行内记号" width="200" height="43" style="width:2.330em;height:auto;vertical-align:-0.028em"> 和

[![原书图文，第 415 页](../../scans/p0440/b002.png)](../../scans/p0440/b002.png)

其中 <img class="inline-scan" src="../notation/p0440/m002.png" alt="原书行内记号" width="57" height="41" style="width:0.664em;height:auto;vertical-align:-0.027em"> 为常数。运动的周期 <img class="inline-scan" src="../notation/p0440/m003.png" alt="原书行内记号" width="59" height="61" style="width:0.687em;height:auto;vertical-align:-0.015em">，即 <img class="inline-scan" src="../notation/p0440/m004.png" alt="原书行内记号" width="58" height="60" style="width:0.676em;height:auto;vertical-align:-0.015em"> 返回同一位置所需的时间，为 <img class="inline-scan" src="../notation/p0440/m005.png" alt="原书行内记号" width="370" height="85" style="width:4.311em;height:auto;vertical-align:-0.225em">。我们求得速度分量如下：

[![原书图文，第 415 页](../../scans/p0440/b003.png)](../../scans/p0440/b003.png)

因此，<img class="inline-scan" src="../../scans/p0440/i013.png" alt="原书行内记号" width="57" height="58" style="width:0.664em;height:auto;vertical-align:0.012em"> 在其轨道上的速度为

[![原书图文，第 415 页](../../scans/p0440/b004.png)](../../scans/p0440/b004.png)

<img class="inline-scan" src="../../scans/p0440/i014.png" alt="原书行内记号" width="56" height="59" style="width:0.652em;height:auto;vertical-align:-0.012em"> 的加速度具有分量

[![原书图文，第 415 页](../../scans/p0440/b005.png)](../../scans/p0440/b005.png)

显然，若或，则运动方程 (51) 成立。这正是开普勒第三定律在圆周运动情形下的特例：行星距太阳的距离的立方与其公转周期的平方成正比。

我们可以给出开普勒定律的一些简单例证，其中吸引体是地球，其质量为 <img class="inline-scan" src="../../scans/p0440/i016.png" alt="原书行内记号" width="90" height="58" style="width:1.049em;height:auto;vertical-align:-0.175em">，半径为 <img class="inline-scan" src="../../scans/p0440/i017.png" alt="原书行内记号" width="77" height="59" style="width:0.897em;height:auto;vertical-align:0.023em">。注意到此处 <img class="inline-scan" src="../../scans/p0440/i018.png" alt="原书行内记号" width="386" height="84" style="width:4.497em;height:auto;vertical-align:-0.256em">，我们有

[![原书图文，第 415 页](../../scans/p0440/b006.png)](../../scans/p0440/b006.png)

对于一颗在树冠高度绕地球运行的卫星（当然忽略空气阻力），我们有 <img class="inline-scan" src="../notation/p0440/m006.png" alt="原书行内记号" width="513" height="64" style="width:5.977em;height:auto;vertical-align:-0.027em"> 英里。因此，我们从我们的

<a id="page-441"></a>

## 第 416 页

[原始扫描页](../../scans/p0441.png)

卫星周期的公式，其数值

[![原书图文，第 416 页](../../scans/p0441/b001.png)](../../scans/p0441/b001.png)

并且其轨道的速度

[![原书图文，第 416 页](../../scans/p0441/b002.png)](../../scans/p0441/b002.png)

<a class="formula-context" data-focus="0.24629,0.14211,0.71141,0.79925" href="../../scans/p0441/b002.png" aria-label="在原书图中定位此式">见原式</a> 英尺每秒。

我们可以比较卫星绕地球运行的轨道中 <img class="inline-scan" src="../notation/p0441/m001.png" alt="原书行内记号" width="61" height="60" style="width:0.732em;height:auto;vertical-align:-0.017em"> 的值与月球周期为 <img class="inline-scan" src="../../scans/p0441/i005.png" alt="原书行内记号" width="184" height="61" style="width:2.208em;height:auto;vertical-align:-0.024em"> 天的时间，即月球返回恒星背景中相同位置的时间（“恒星月”）。根据开普勒定律，月球距离 <img class="inline-scan" src="../../scans/p0441/i007.png" alt="原书行内记号" width="42" height="42" style="width:0.504em;height:auto;vertical-align:-0.024em"> 与地球半径 <img class="inline-scan" src="../notation/p0441/m002.png" alt="原书行内记号" width="61" height="62" style="width:0.732em;height:auto;vertical-align:-0.053em"> 之比应等于周期之比的 <img class="inline-scan" src="../../scans/p0441/i009.png" alt="原书行内记号" width="284" height="85" style="width:3.408em;height:auto;vertical-align:-0.288em">。这导致月球到地心的距离取值

[![原书图文，第 416 页](../../scans/p0441/b003.png)](../../scans/p0441/b003.png)

这与实际距离的平均值吻合良好。

[![原书图文，第 416 页](../../scans/p0441/b004.png)](../../scans/p0441/b004.png)

<img class="inline-scan" src="../notation/p0441/m003.png" alt="原书行内记号" width="58" height="45" style="width:0.682em;height:auto;vertical-align:-0.051em"> 径向 <img class="inline-scan" src="../notation/p0441/m004.png" alt="原书行内记号" width="578" height="79" style="width:6.800em;height:auto;vertical-align:-0.227em"> 速度 我们将考虑的第二类运动是质点沿射线从吸引中心运动的情形，例如 <i>x</i> 轴。此处 <img class="inline-scan" src="../notation/p0441/expr-9bace41645d87e.png" alt="原书行内公式" width="485" height="78" style="width:5.820em;height:auto;vertical-align:-0.196em">，因此运动方程简化为

[![原书图文，第 416 页](../../scans/p0441/b005.png)](../../scans/p0441/b005.png)

按照我们处理形如 <img class="inline-scan" src="../../scans/p0441/i011.png" alt="原书行内记号" width="299" height="79" style="width:3.588em;height:auto;vertical-align:-0.216em"> 方程的一般程序，我们将该方程两边同时乘以 <img class="inline-scan" src="../../scans/p0441/i012.png" alt="原书行内记号" width="42" height="55" style="width:0.504em;height:auto;vertical-align:0.012em">，从而得到

[![原书图文，第 416 页](../../scans/p0441/b006.png)](../../scans/p0441/b006.png)

或因此表达式

[![原书图文，第 416 页](../../scans/p0441/b007.png)](../../scans/p0441/b007.png)

<a id="page-442"></a>

## 第 417 页

[原始扫描页](../../scans/p0442.png)

在运动过程中具有常数 <img class="inline-scan" src="../../scans/p0442/i001.png" alt="原书行内记号" width="40" height="62" style="width:0.466em;height:auto;vertical-align:-0.012em">。稍后我们将认识到，这是一个能量守恒定律的实例。如果引入 <img class="inline-scan" src="../notation/p0442/m001.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.020em"> 作为独立变量代替 <img class="inline-scan" src="../../scans/p0442/i003.png" alt="原书行内记号" width="24" height="50" style="width:0.280em;height:auto;vertical-align:0.000em">，那么我们就得到

[![原书图文，第 417 页](../../scans/p0442/b001.png)](../../scans/p0442/b001.png)

通过积分可得

[![原书图文，第 417 页](../../scans/p0442/b002.png)](../../scans/p0442/b002.png)

我们将不费周折地执行积分，因为该积分可利用第 <img class="inline-scan" src="../../scans/p0442/i005.png" alt="原书行内记号" width="56" height="62" style="width:0.652em;height:auto;vertical-align:-0.035em"> 章中发展的方法轻松完成。对于一个在时刻 <img class="inline-scan" src="../../scans/p0442/i006.png" alt="原书行内记号" width="218" height="77" style="width:2.540em;height:auto;vertical-align:-0.186em"> 从距离 <img class="inline-scan" src="../../scans/p0442/i007.png" alt="原书行内记号" width="69" height="58" style="width:0.804em;height:auto;vertical-align:-0.186em"> 处释放、初速度为零的粒子，我们有 <img class="inline-scan" src="../notation/p0442/m002.png" alt="原书行内记号" width="499" height="85" style="width:5.814em;height:auto;vertical-align:-0.225em">。因此，该粒子落入吸引粒子 <img class="inline-scan" src="../../scans/p0442/i009.png" alt="原书行内记号" width="260" height="79" style="width:3.029em;height:auto;vertical-align:-0.198em"> 所需的时间为

[![原书图文，第 417 页](../../scans/p0442/b003.png)](../../scans/p0442/b003.png)

根据开普勒定律，这等于粒子在距离 <img class="inline-scan" src="../../scans/p0442/i011.png" alt="原书行内记号" width="616" height="84" style="width:7.177em;height:auto;vertical-align:-0.268em"> 处绕吸引中心做圆周运动所需时间的 <img class="inline-scan" src="../../scans/p0442/i010.png" alt="原书行内记号" width="152" height="105" style="width:1.771em;height:auto;vertical-align:-0.175em"> 倍。

[![原书图文，第 417 页](../../scans/p0442/b004.png)](../../scans/p0442/b004.png)

关系

[![原书图文，第 417 页](../../scans/p0442/b005.png)](../../scans/p0442/b005.png)

在研究粒子逃逸至无穷远的条件时，我们会发现一个有趣的结论。由于 <img class="inline-scan" src="../../scans/p0442/i012.png" alt="原书行内记号" width="273" height="78" style="width:3.181em;height:auto;vertical-align:-0.210em">，我们得出

[![原书图文，第 417 页](../../scans/p0442/b006.png)](../../scans/p0442/b006.png)

<img class="inline-scan" src="../notation/p0442/m003.png" alt="原书行内记号" width="249" height="44" style="width:2.901em;height:auto;vertical-align:0.019em"> 常数 <img class="inline-scan" src="../notation/p0442/m004.png" alt="原书行内记号" width="42" height="64" style="width:0.489em;height:auto;vertical-align:-0.016em"> 必须为非负，因此 <img class="inline-scan" src="../notation/p0442/m005.png" alt="原书行内记号" width="607" height="86" style="width:7.065em;height:auto;vertical-align:-0.226em"> 在整个运动过程中。特别地，一个从距离 <img class="inline-scan" src="../notation/p0442/m006.png" alt="原书行内记号" width="215" height="45" style="width:2.505em;height:auto;vertical-align:-0.051em"> 处出发、具有速度 <img class="inline-scan" src="../notation/p0442/m007.png" alt="原书行内记号" width="36" height="44" style="width:0.419em;height:auto;vertical-align:-0.040em"> 的粒子，若要逃逸至无穷远，则必须满足 <img class="inline-scan" src="../notation/p0442/m008.png" alt="原书行内记号" width="620" height="86" style="width:7.133em;height:auto;vertical-align:-0.223em">。因此，使粒子能够逃逸至无穷远的速度 <img class="inline-scan" src="../notation/p0442/m009.png" alt="原书行内记号" width="37" height="45" style="width:0.426em;height:auto;vertical-align:-0.016em"> 的最小可能值为 <img class="inline-scan" src="../notation/p0442/m010.png" alt="原书行内记号" width="496" height="111" style="width:5.779em;height:auto;vertical-align:-0.238em">。这就是逃逸速度 <img class="inline-scan" src="../../scans/p0442/i013.png" alt="原书行内记号" width="81" height="59" style="width:0.944em;height:auto;vertical-align:-0.210em"> 对于一个从地球表面出发并逃逸至无穷远的粒子而言，即摆脱其引力束缚，

[![原书图文，第 417 页](../../scans/p0442/b007.png)](../../scans/p0442/b007.png)

我们有 <img class="inline-scan" src="../notation/p0442/expr-84685de5d8547b.png" alt="原书行内公式" width="684" height="87" style="width:7.969em;height:auto;vertical-align:-0.273em">，因此 <img class="inline-scan" src="../notation/p0442/expr-199a87d8688833.png" alt="原书行内公式" width="751" height="116" style="width:8.750em;height:auto;vertical-align:-0.261em"> 英尺每秒。

因此 <img class="inline-scan" src="../notation/p0442/m011.png" alt="原书行内记号" width="555" height="85" style="width:6.466em;height:auto;vertical-align:-0.272em">，逃逸速度仅是维持近地卫星在圆形轨道上运行所需速度的 <img class="inline-scan" src="../../scans/p0442/i016.png" alt="原书行内记号" width="119" height="99" style="width:1.386em;height:auto;vertical-align:-0.105em"> 倍。A

<a id="page-443"></a>

## 第 418 页

[原始扫描页](../../scans/p0443.png)

从无穷远处落向地球的流星也将具有速度<img class="inline-scan" src="../notation/p0443/m001.png" alt="原书行内记号" width="61" height="62" style="width:0.704em;height:auto;vertical-align:-0.234em">在撞击时，若忽略空气阻力和地球在其……

[![原书图文，第 418 页](../../scans/p0443/b001.png)](../../scans/p0443/b001.png)

### 4.9 功与能 {#chapter-04-s9}

[![原书图文，第 418 页](../../scans/p0443/b002.png)](../../scans/p0443/b002.png)

<img class="inline-scan" src="../notation/p0443/m002.png" alt="原书行内记号" width="63" height="43" style="width:0.719em;height:auto;vertical-align:-0.038em"> 力在 <img class="inline-scan" src="../notation/p0443/m004.png" alt="原书行内记号" width="43" height="44" style="width:0.490em;height:auto;vertical-align:-0.038em"> 运动中所做的功 功的概念为上一节的讨论以及力学和物理学中的许多其他问题提供了新的见解。

让我们再次设想一个质点在沿曲线运动，并受到一个沿该曲线作用的力，假设其位置由从任意固定初始点起算的 <img class="inline-scan" src="../../scans/p0443/i001.png" alt="原书行内记号" width="107" height="45" style="width:1.235em;height:auto;vertical-align:-0.023em"> 的长度来指定。那么，沿运动方向作用的力将通常成为 <img class="inline-scan" src="../../scans/p0443/i002.png" alt="原书行内记号" width="52" height="43" style="width:0.600em;height:auto;vertical-align:-0.012em"> 的函数。该函数在力的方向与 <img class="inline-scan" src="../../scans/p0443/i003.png" alt="原书行内记号" width="34" height="43" style="width:0.392em;height:auto;vertical-align:-0.023em"> 增加的方向相同时取正值，在力的方向与 <img class="inline-scan" src="../../scans/p0443/i004.png" alt="原书行内记号" width="52" height="42" style="width:0.600em;height:auto;vertical-align:-0.012em"> 增加的方向相反时取负值。如果力的大小沿路径为常数，那么力所做的功定义为力与距离的乘积。

[![原书图文，第 418 页](../../scans/p0443/b003.png)](../../scans/p0443/b003.png)

<img class="inline-scan" src="../notation/p0443/expr-b1913531923e8a.png" alt="原书行内公式" width="300" height="83" style="width:5.143em;height:auto;vertical-align:-0.298em"> 经过，其中 <img class="inline-scan" src="../notation/p0443/expr-b00bd36e37e56e.png" alt="原书行内公式" width="62" height="61" style="width:1.063em;height:auto;vertical-align:-0.298em"> 表示运动的终点，So 表示运动的起点。若力不恒定，我们通过极限过程定义功。我们将区间从 So 到<img class="inline-scan" src="../notation/p0443/m005.png" alt="原书行内记号" width="63" height="60" style="width:0.727em;height:auto;vertical-align:-0.211em">进入<img class="inline-scan" src="../notation/p0443/m006.png" alt="原书行内记号" width="42" height="44" style="width:0.485em;height:auto;vertical-align:-0.015em">相等或不相等的子区间，并注意到，如果子区间很小，则每个子区间内的力近似为常数；如果<img class="inline-scan" src="../../scans/p0443/i007.png" alt="原书行内记号" width="69" height="59" style="width:0.796em;height:auto;vertical-align:-0.185em">是任意选取在的<img class="inline-scan" src="../../scans/p0443/i008.png" alt="原书行内记号" width="106" height="62" style="width:1.223em;height:auto;vertical-align:-0.023em">若为子区间，则在此子区间内，力将近似地<img class="inline-scan" src="../../scans/p0443/i009.png" alt="原书行内记号" width="203" height="80" style="width:2.342em;height:auto;vertical-align:-0.196em">如果整个 <img class="inline-scan" src="../notation/p0443/m007.png" alt="原书行内记号" width="109" height="64" style="width:1.258em;height:auto;vertical-align:-0.015em"> 子区间内的力恰好等于 <img class="inline-scan" src="../../scans/p0443/i011.png" alt="原书行内记号" width="204" height="79" style="width:2.354em;height:auto;vertical-align:-0.208em">，那么我们力所做的功也将恰好是

[![原书图文，第 418 页](../../scans/p0443/b004.png)](../../scans/p0443/b004.png)

其中 <img class="inline-scan" src="../notation/p0443/m008.png" alt="原书行内记号" width="118" height="84" style="width:1.362em;height:auto;vertical-align:-0.224em"> 通常表示 <img class="inline-scan" src="../../scans/p0443/i013.png" alt="原书行内记号" width="109" height="62" style="width:1.258em;height:auto;vertical-align:0.000em"> 子区间的长度。若现在取极限，使 <img class="inline-scan" src="../../scans/p0443/i014.png" alt="原书行内记号" width="40" height="42" style="width:0.462em;height:auto;vertical-align:0.000em"> 趋于无穷大，同时最长子区间的长度趋于零，则由积分的定义可知，我们的和将趋于 <a class="formula-context" data-focus="0.45484,0.00000,0.48202,0.31032" href="../../scans/p0443/b005.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书图文，第 418 页](../../scans/p0443/b005.png)](../../scans/p0443/b005.png)

我们自然称之为力所做的功。

如果力的方向与运动方向相同，则力所做的功为正；此时我们说该力做功。另一方面，如果力的方向与运动的

<a id="page-444"></a>

## 第 419 页

[原始扫描页](../../scans/p0444.png)

若运动方向与力相反，则该力所做的功为负；此时我们说力克服该力做功。¹如果我们把位置坐标 <img class="inline-scan" src="../../scans/p0444/i002.png" alt="原书行内记号" width="34" height="42" style="width:0.400em;height:auto;vertical-align:-0.024em"> 视为时间 <img class="inline-scan" src="../../scans/p0444/i003.png" alt="原书行内记号" width="46" height="63" style="width:0.541em;height:auto;vertical-align:-0.176em"> 的函数，使得力 <img class="inline-scan" src="../notation/p0444/m001.png" alt="原书行内记号" width="310" height="85" style="width:3.647em;height:auto;vertical-align:-0.263em"> 也是 <img class="inline-scan" src="../notation/p0444/m002.png" alt="原书行内记号" width="46" height="65" style="width:0.541em;height:auto;vertical-align:-0.169em"> 的函数，那么在具有直角坐标 <img class="inline-scan" src="../../scans/p0444/i007.png" alt="原书行内记号" width="50" height="62" style="width:0.588em;height:auto;vertical-align:-0.271em"> 和 <img class="inline-scan" src="../notation/p0444/m003.png" alt="原书行内记号" width="131" height="44" style="width:1.541em;height:auto;vertical-align:-0.004em"> 的平面中，我们可以绘制出坐标为 <img class="inline-scan" src="../notation/p0444/m004.png" alt="原书行内记号" width="303" height="86" style="width:3.565em;height:auto;vertical-align:-0.274em"> 的点，该点作为时间的函数。该点将描绘出一条曲线，可称之为运动的功图。如果处理的是周期运动，如任何机器中的那样，那么在某个时间 <img class="inline-scan" src="../notation/p0444/m005.png" alt="原书行内记号" width="59" height="60" style="width:0.694em;height:auto;vertical-align:-0.028em">（一个周期）之后，动点 <img class="inline-scan" src="../notation/p0444/m006.png" alt="原书行内记号" width="344" height="87" style="width:4.047em;height:auto;vertical-align:-0.299em"> 必须回到同一点；也就是说，功图将是一条闭合曲线。在这种情况下，曲线可能仅仅由同一条弧组成，先沿一个方向经过，然后沿相反方向经过；例如，这在弹性振荡中就会发生。然而，曲线也可以是更一般的闭合曲线，它围成一个区域；例如，在活塞前进行程中的压力与后退行程中的压力不相等的机器中，便是这种情况。一个周期内所做的功，即在时间 <img class="inline-scan" src="../../scans/p0444/i014.png" alt="原书行内记号" width="68" height="72" style="width:0.800em;height:auto;vertical-align:-0.153em"> 内，将由功图形的面积的负值给出，或者说，由积分

[![原书图文，第 419 页](../../scans/p0444/b001.png)](../../scans/p0444/b001.png)

从 到 <img class="inline-scan" src="../notation/p0444/m008.png" alt="原书行内记号" width="602" height="82" style="width:7.082em;height:auto;vertical-align:-0.286em"> 的时间区间恰好为运动的一个周期。若边界正向遍历，则所做的功为负；若负向遍历，则所做的功为正。若曲线由若干环组成，其中某些环正向遍历，某些环负向遍历，则所做的功等于各环面积之和，其中每个环的符号需取反。

这些考虑在实践中由老式蒸汽机的示功图得到说明。通过适当设计的机械装置，铅笔被驱动在纸上移动；铅笔相对于纸的水平运动与活塞从其极限位置的距离成正比，而垂直运动与蒸汽压力成正比，因而与蒸汽作用于活塞的总力 <img class="inline-scan" src="../../scans/p0444/i016.png" alt="原书行内记号" width="52" height="62" style="width:0.612em;height:auto;vertical-align:-0.259em"> 成正比。因此，活塞在已知比例尺下描绘出发动机的示功图。该图的面积经测量（通常使用积分仪），从而求得蒸汽作用于活塞所做的功。

[![原书图文，第 419 页](../../scans/p0444/b002.png)](../../scans/p0444/b002.png)

<img class="inline-scan" src="../../scans/p0444/i018.png" alt="原书行内记号" width="20" height="29" style="width:0.279em;height:auto;vertical-align:0.293em"> 请注意，此处我们必须仔细界定我们所讨论的力。例如，在举起重物时，重力所做的功为负：功是克服重力而做的。但从举重者的角度来看，所做的功为正，因为举重者必须施加一个与重力相反的力。

<a id="page-445"></a>

## 第 420 页

[原始扫描页](../../scans/p0445.png)

此处我们也看到，关于面积符号的约定，正如所讨论的

[![原书图文，第 420 页](../../scans/p0445/b001.png)](../../scans/p0445/b001.png)

在 [第 365 页](chapter-04.md#page-390) 页上，这确实是具有实际意义的。因为有时当发动机处于空转状态时，冲程末端的蒸汽高度膨胀，其压力低于将其在回程中排出所需的压力；在图中，这表现为一个正向穿越的回路；此时发动机本身从飞轮吸取能量，而不是提供能量。

<img class="inline-scan" src="../../scans/p0445/i001.png" alt="原书行内记号" width="61" height="62" style="width:0.718em;height:auto;vertical-align:-0.012em"> 功与动能。守恒 <img class="inline-scan" src="../notation/p0445/m002.png" alt="原书行内记号" width="86" height="80" style="width:1.012em;height:auto;vertical-align:-0.217em"> 能量 运动定律

[![原书图文，第 420 页](../../scans/p0445/b002.png)](../../scans/p0445/b002.png)

导致粒子沿曲线运动时速度变化与力 <img class="inline-scan" src="../notation/p0445/m003.png" alt="原书行内记号" width="60" height="80" style="width:0.706em;height:auto;vertical-align:-0.228em"> 在运动方向上所做的功之间存在一个基本关系。我们应用前面几个例子中已多次使用过的同一方法，将运动方程的两边同时乘以 <img class="inline-scan" src="../../scans/p0445/i007.png" alt="原书行内记号" width="60" height="58" style="width:0.706em;height:auto;vertical-align:-0.024em">。

[![原书图文，第 420 页](../../scans/p0445/b003.png)](../../scans/p0445/b003.png)

现在<img class="inline-scan" src="../notation/p0445/m004.png" alt="原书行内记号" width="1114" height="85" style="width:13.106em;height:auto;vertical-align:-0.217em">其中<img class="inline-scan" src="../notation/p0445/m005.png" alt="原书行内记号" width="278" height="82" style="width:3.271em;height:auto;vertical-align:-0.217em">是粒子的速度。对方程两边关于<img class="inline-scan" src="../../scans/p0445/i008.png" alt="原书行内记号" width="25" height="50" style="width:0.294em;height:auto;vertical-align:-0.012em">在极限与之间<img class="inline-scan" src="../notation/p0445/m007.png" alt="原书行内记号" width="74" height="69" style="width:0.871em;height:auto;vertical-align:-0.217em">可得

[![原书图文，第 420 页](../../scans/p0445/b004.png)](../../scans/p0445/b004.png)

量 <img class="inline-scan" src="../../scans/p0445/i010.png" alt="原书行内记号" width="166" height="79" style="width:1.953em;height:auto;vertical-align:-0.200em"> 称为粒子 <img class="inline-scan" src="../../scans/p0445/i011.png" alt="原书行内记号" width="66" height="60" style="width:0.776em;height:auto;vertical-align:0.012em"> 的动能。因此：粒子 <img class="inline-scan" src="../../scans/p0445/i012.png" alt="原书行内记号" width="42" height="42" style="width:0.499em;height:auto;vertical-align:0.000em"> 在运动过程中动能的改变量等于作用在该粒子上、沿运动方向力的功。

数量 <img class="inline-scan" src="../notation/p0445/m008.png" alt="原书行内记号" width="58" height="79" style="width:0.682em;height:auto;vertical-align:-0.227em"> 表示沿运动方向作用的力，或力的切向分量。对于力 <img class="inline-scan" src="../../scans/p0445/i017.png" alt="原书行内记号" width="365" height="83" style="width:4.294em;height:auto;vertical-align:-0.224em">，沿运动方向的力为

[![原书图文，第 420 页](../../scans/p0445/b005.png)](../../scans/p0445/b005.png)

如果 <img class="inline-scan" src="../notation/p0445/m009.png" alt="原书行内记号" width="41" height="58" style="width:0.482em;height:auto;vertical-align:-0.252em"> 和 <img class="inline-scan" src="../notation/p0445/m010.png" alt="原书行内记号" width="45" height="44" style="width:0.529em;height:auto;vertical-align:-0.040em"> 是 <img class="inline-scan" src="../notation/p0445/m011.png" alt="原书行内记号" width="43" height="41" style="width:0.506em;height:auto;vertical-align:0.007em"> 和 <img class="inline-scan" src="../notation/p0445/m012.png" alt="原书行内记号" width="44" height="59" style="width:0.518em;height:auto;vertical-align:-0.205em"> 的已知函数，并且已知粒子

[![原书图文，第 420 页](../../scans/p0445/b006.png)](../../scans/p0445/b006.png)

沿曲线 <img class="inline-scan" src="../notation/p0445/m013.png" alt="原书行内记号" width="667" height="81" style="width:7.847em;height:auto;vertical-align:-0.192em"> 移动时，则 <img class="inline-scan" src="../notation/p0445/m014.png" alt="原书行内记号" width="59" height="80" style="width:0.694em;height:auto;vertical-align:-0.192em"> 也成为 <img class="inline-scan" src="../../scans/p0445/i020.png" alt="原书行内记号" width="52" height="43" style="width:0.612em;height:auto;vertical-align:-0.024em"> 的已知函数。因此，为了计算功

[![原书图文，第 420 页](../../scans/p0445/b007.png)](../../scans/p0445/b007.png)

<a id="page-446"></a>

## 第 421 页

[原始扫描页](../../scans/p0446.png)

当粒子从一个位置 <img class="inline-scan" src="../../scans/p0446/i001.png" alt="原书行内记号" width="235" height="80" style="width:2.738em;height:auto;vertical-align:-0.186em"> 运动到另一个位置 <img class="inline-scan" src="../../scans/p0446/i002.png" alt="原书行内记号" width="259" height="80" style="width:3.017em;height:auto;vertical-align:-0.198em"> 时，我们通常必须知道粒子运动的轨迹。

在某一类重要的情形中，功 <img class="inline-scan" src="../../scans/p0446/i003.png" alt="原书行内记号" width="77" height="59" style="width:0.897em;height:auto;vertical-align:0.000em"> 仅取决于初始位置和最终位置，并可表示为如下形式：

[![原书图文，第 421 页](../../scans/p0446/b001.png)](../../scans/p0446/b001.png)

用适切的函数 <img class="inline-scan" src="../../scans/p0446/i004.png" alt="原书行内记号" width="227" height="78" style="width:2.645em;height:auto;vertical-align:-0.198em"> 表示势能。表达动能增量等于力所做功的公式，亦可写成如下形式

[![原书图文，第 421 页](../../scans/p0446/b002.png)](../../scans/p0446/b002.png)

因此，量 <img class="inline-scan" src="../notation/p0446/expr-a5137084db7e95.png" alt="原书行内公式" width="265" height="74" style="width:3.087em;height:auto;vertical-align:-0.167em">——动能与势能之和，即总能量——在运动过程中保持不变。这是能量守恒一般物理定律的一个特例。

[![原书图文，第 421 页](../../scans/p0446/b003.png)](../../scans/p0446/b003.png)

某些先前讨论过的运动中，可以很容易地构造出一个势能函数 <img class="inline-scan" src="../../scans/p0446/i005.png" alt="原书行内记号" width="56" height="60" style="width:0.652em;height:auto;vertical-align:-0.012em">。因此，对于一个受重力作用的粒子，我们有

[![原书图文，第 421 页](../../scans/p0446/b004.png)](../../scans/p0446/b004.png)

<img class="inline-scan" src="../notation/p0446/expr-1a8f62b21b2cae.png" alt="原书行内公式" width="503" height="86" style="width:5.860em;height:auto;vertical-align:-0.284em"> 与 <img class="inline-scan" src="../notation/p0446/expr-a7d050c0539e10.png" alt="原书行内公式" width="611" height="88" style="width:7.118em;height:auto;vertical-align:-0.273em"> 重力对粒子从位置 <img class="inline-scan" src="../../scans/p0446/i006.png" alt="原书行内记号" width="233" height="79" style="width:2.715em;height:auto;vertical-align:-0.186em"> 运动到位置 <img class="inline-scan" src="../notation/p0446/m001.png" alt="原书行内记号" width="238" height="81" style="width:2.784em;height:auto;vertical-align:-0.145em"> 所做的功为

[![原书图文，第 421 页](../../scans/p0446/b005.png)](../../scans/p0446/b005.png)

我们看到，<img class="inline-scan" src="../../scans/p0446/i007.png" alt="原书行内记号" width="79" height="59" style="width:0.920em;height:auto;vertical-align:-0.023em"> 与初始位置到末位置之间的高度变化量成正比。对于势能函数 <img class="inline-scan" src="../../scans/p0446/i008.png" alt="原书行内记号" width="54" height="60" style="width:0.629em;height:auto;vertical-align:0.000em">，我们可以选择

[![原书图文，第 421 页](../../scans/p0446/b006.png)](../../scans/p0446/b006.png)

<img class="inline-scan" src="../notation/p0446/expr-6dd06ee0081f29.png" alt="原书行内公式" width="323" height="84" style="width:3.763em;height:auto;vertical-align:-0.296em">（或更一般地，<img class="inline-scan" src="../notation/p0446/expr-d2bf9d86de0af5.png" alt="原书行内公式" width="504" height="84" style="width:5.872em;height:auto;vertical-align:-0.284em">，其中 <img class="inline-scan" src="../notation/p0446/expr-81c6d93495208b.png" alt="原书行内公式" width="38" height="43" style="width:0.443em;height:auto;vertical-align:-0.016em"> 为任意常数）。

因此，能量守恒定律指出，该量

[![原书图文，第 421 页](../../scans/p0446/b007.png)](../../scans/p0446/b007.png)

在运动过程中保持不变。我们在研究沿曲线滑动的质点运动时，已经注意到这一事实 <img class="inline-scan" src="../../scans/p0446/i009.png" alt="原书行内记号" width="292" height="85" style="width:3.402em;height:auto;vertical-align:-0.256em"> <img class="inline-scan" src="../../scans/p0446/i010.png" alt="原书行内记号" width="56" height="42" style="width:0.693em;height:auto;vertical-align:-0.025em">。两质量间的相互吸引 另一个能与势能函数 <img class="inline-scan" src="../../scans/p0446/i011.png" alt="原书行内记号" width="55" height="59" style="width:0.641em;height:auto;vertical-align:-0.023em"> 相联系的力是粒子 <img class="inline-scan" src="../notation/p0446/m003.png" alt="原书行内记号" width="441" height="82" style="width:5.138em;height:auto;vertical-align:-0.214em"> 的质量 <img class="inline-scan" src="../notation/p0446/m004.png" alt="原书行内记号" width="94" height="61" style="width:1.095em;height:auto;vertical-align:-0.202em"> 对粒子 <img class="inline-scan" src="../notation/p0446/m005.png" alt="原书行内记号" width="363" height="81" style="width:4.229em;height:auto;vertical-align:-0.167em"> 的质量 <img class="inline-scan" src="../notation/p0446/m006.png" alt="原书行内记号" width="86" height="44" style="width:1.002em;height:auto;vertical-align:0.008em"> 所产生的引力 <img class="inline-scan" src="../notation/p0446/m002.png" alt="原书行内记号" width="51" height="60" style="width:0.594em;height:auto;vertical-align:0.008em">。

[![原书图文，第 421 页](../../scans/p0446/b008.png)](../../scans/p0446/b008.png)

<a id="page-447"></a>

## 第 422 页

[原始扫描页](../../scans/p0447.png)

[![原书图文，第 422 页](../../scans/p0447/b001.png)](../../scans/p0447/b001.png)

其中 <img class="inline-scan" src="../notation/p0447/m001.png" alt="原书行内记号" width="377" height="62" style="width:4.392em;height:auto;vertical-align:-0.214em"> 和 <img class="inline-scan" src="../notation/p0447/m002.png" alt="原书行内记号" width="1007" height="110" style="width:11.732em;height:auto;vertical-align:-0.203em">（根据库仑定律，同一类型的公式给出了两个电荷之间的相互作用。）

因此，沿运动方向的分力为

[![原书图文，第 422 页](../../scans/p0447/b002.png)](../../scans/p0447/b002.png)

由于当粒子 <img class="inline-scan" src="../notation/p0447/m003.png" alt="原书行内记号" width="57" height="61" style="width:0.664em;height:auto;vertical-align:-0.040em"> 从位置 <img class="inline-scan" src="../../scans/p0447/i002.png" alt="原书行内记号" width="234" height="80" style="width:2.726em;height:auto;vertical-align:-0.163em"> 移动到位置 <img class="inline-scan" src="../../scans/p0447/i003.png" alt="原书行内记号" width="233" height="79" style="width:2.715em;height:auto;vertical-align:-0.151em"> 时，引力所做的功为 <a class="formula-context" data-focus="0.53560,0.61957,0.75572,0.80803" href="../../scans/p0447/b003.png" aria-label="在原书图中定位此式">见原式</a>，此时 <a class="formula-context" data-focus="0.10538,0.61276,0.50868,0.81083" href="../../scans/p0447/b003.png" aria-label="在原书图中定位此式">见原式</a> 即为势能。

[![原书图文，第 422 页](../../scans/p0447/b003.png)](../../scans/p0447/b003.png)

如果我们把粒子从位置 <img class="inline-scan" src="../../scans/p0447/i004.png" alt="原书行内记号" width="234" height="80" style="width:2.726em;height:auto;vertical-align:-0.210em"> 移至无穷远（对应于 <img class="inline-scan" src="../notation/p0447/m004.png" alt="原书行内记号" width="313" height="80" style="width:3.647em;height:auto;vertical-align:-0.203em">），则引力所做的功为 <img class="inline-scan" src="../../scans/p0447/i010.png" alt="原书行内记号" width="227" height="84" style="width:2.645em;height:auto;vertical-align:-0.210em">。作用于粒子使其运动至无穷远时的反作用力所做的功，具有相同的数值但符号相反。因此，<img class="inline-scan" src="../notation/p0447/m005.png" alt="原书行内记号" width="639" height="85" style="width:7.445em;height:auto;vertical-align:-0.203em"> 是将粒子从位置 <img class="inline-scan" src="../../scans/p0447/i015.png" alt="原书行内记号" width="254" height="79" style="width:2.959em;height:auto;vertical-align:-0.186em"> 移至无穷远时，必须克服引力所做的功。这个重要的表达式称为两粒子的互势。因此，此处将势能定义为将两个相互吸引的质点完全分离所需做的功，例如，将电子从原子中完全剥离（即电离）所需的功（电离势）。

[![原书图文，第 422 页](../../scans/p0447/b004.png)](../../scans/p0447/b004.png)

如果吸引质量 <img class="inline-scan" src="../notation/p0447/m006.png" alt="原书行内记号" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.203em"> 被视为固定，则能量守恒定律意味着被吸引粒子 <img class="inline-scan" src="../notation/p0447/m007.png" alt="原书行内记号" width="58" height="61" style="width:0.676em;height:auto;vertical-align:-0.016em"> 的运动方式使得表达式

[![原书图文，第 422 页](../../scans/p0447/b005.png)](../../scans/p0447/b005.png)

（单位质量的总能量 <img class="inline-scan" src="../../scans/p0447/i017.png" alt="原书行内记号" width="91" height="78" style="width:1.060em;height:auto;vertical-align:-0.175em"> 在运动过程中保持为常数。我们此前已在纯径向运动的特殊情形下推导过这一事实；现在我们看到，它对任何类型的运动均成立。）

<a id="page-448"></a>

## 第 423 页

[原始扫描页](../../scans/p0448.png)

引力影响。我们再次得出结论：<img class="inline-scan" src="../../scans/p0448/i001.png" alt="原书行内记号" width="210" height="78" style="width:2.495em;height:auto;vertical-align:-0.178em"> 对于逃逸至无穷远的粒子；其轨道是无界的（抛物线或双曲线），而非有界的（椭圆）。逃逸

[![原书图文，第 423 页](../../scans/p0448/b001.png)](../../scans/p0448/b001.png)

对应于 <img class="inline-scan" src="../../scans/p0448/i002.png" alt="原书行内记号" width="228" height="76" style="width:2.709em;height:auto;vertical-align:-0.166em"> 的是使粒子从给定距离 <img class="inline-scan" src="../../scans/p0448/i003.png" alt="原书行内记号" width="49" height="43" style="width:0.582em;height:auto;vertical-align:-0.024em"> 逃逸至无穷远所需的最小速度；它不取决于粒子释放的方向，而仅取决于距吸引中心的距离 <img class="inline-scan" src="../../scans/p0448/i004.png" alt="原书行内记号" width="32" height="42" style="width:0.380em;height:auto;vertical-align:-0.012em">。

<img class="inline-scan" src="../../scans/p0448/i005.png" alt="原书行内记号" width="60" height="61" style="width:0.706em;height:auto;vertical-align:-0.024em"><img class="inline-scan" src="../notation/p0448/m001.png" alt="原书行内记号" width="42" height="44" style="width:0.494em;height:auto;vertical-align:-0.028em"> 弹簧的拉伸。作为第三个例子，我们考虑拉伸弹簧所做的功。在关于弹簧弹性性质的假设下（见 [第 404 页](chapter-04.md#page-429)），作用力为 <img class="inline-scan" src="../notation/p0448/m002.png" alt="原书行内记号" width="418" height="81" style="width:4.966em;height:auto;vertical-align:-0.219em">，其中 <img class="inline-scan" src="../notation/p0448/m003.png" alt="原书行内记号" width="48" height="64" style="width:0.570em;height:auto;vertical-align:-0.017em"> 为常数。因此，为将弹簧从未伸长位置 <img class="inline-scan" src="../../scans/p0448/i009.png" alt="原书行内记号" width="209" height="61" style="width:2.483em;height:auto;vertical-align:-0.012em"> 拉伸至最终位置 <img class="inline-scan" src="../../scans/p0448/i010.png" alt="原书行内记号" width="235" height="59" style="width:2.792em;height:auto;vertical-align:-0.202em"> 而必须克服该力所做的功为

[![原书图文，第 423 页](../../scans/p0448/b002.png)](../../scans/p0448/b002.png)

由积分 <img class="inline-scan" src="../notation/p0448/m004.png" alt="原书行内记号" width="96" height="66" style="width:1.129em;height:auto;vertical-align:-0.064em"> 给出。充电 <img class="inline-scan" src="../notation/p0448/m005.png" alt="原书行内记号" width="136" height="79" style="width:1.600em;height:auto;vertical-align:-0.228em"> 电容器：物理学其他分支中的功的概念也可用类似方式处理。例如，让我们考虑电容器充电的问题。若用电荷量 <img class="inline-scan" src="../notation/p0448/m006.png" alt="原书行内记号" width="81" height="79" style="width:0.962em;height:auto;vertical-align:-0.230em">、电容 <img class="inline-scan" src="../../scans/p0448/i014.png" alt="原书行内记号" width="74" height="73" style="width:0.879em;height:auto;vertical-align:-0.178em"> 以及电容器两端的电势差（电压）<img class="inline-scan" src="../notation/p0448/m007.png" alt="原书行内记号" width="71" height="74" style="width:0.844em;height:auto;vertical-align:-0.182em"> 来记号表示，则从物理学可知 <img class="inline-scan" src="../notation/p0448/m008.png" alt="原书行内记号" width="325" height="78" style="width:3.861em;height:auto;vertical-align:-0.206em">。此外，将电荷 <img class="inline-scan" src="../../scans/p0448/i018.png" alt="原书行内记号" width="57" height="76" style="width:0.677em;height:auto;vertical-align:-0.190em"> 移动通过电势差 <img class="inline-scan" src="../../scans/p0448/i019.png" alt="原书行内记号" width="57" height="60" style="width:0.677em;height:auto;vertical-align:-0.012em"> 所做的功等于 <img class="inline-scan" src="../../scans/p0448/i020.png" alt="原书行内记号" width="137" height="76" style="width:1.628em;height:auto;vertical-align:-0.202em">。由于在电容器充电过程中，电势差 <img class="inline-scan" src="../../scans/p0448/i021.png" alt="原书行内记号" width="56" height="61" style="width:0.665em;height:auto;vertical-align:-0.012em"> 并非恒定。但随 <img class="inline-scan" src="../../scans/p0448/i022.png" alt="原书行内记号" width="79" height="77" style="width:0.939em;height:auto;vertical-align:-0.190em"> 增加，我们对 [第 418 页](chapter-04.md#page-443)， 进行一个完全类似的极限过渡，从而得到如下充电做功的表达式：

[![原书图文，第 423 页](../../scans/p0448/b003.png)](../../scans/p0448/b003.png)

其中 <img class="inline-scan" src="../notation/p0448/m009.png" alt="原书行内记号" width="88" height="78" style="width:1.046em;height:auto;vertical-align:-0.206em"> 为充入电容器的总电量，<img class="inline-scan" src="../notation/p0448/m010.png" alt="原书行内记号" width="76" height="79" style="width:0.903em;height:auto;vertical-align:-0.206em"> 为充电过程结束时电容器两端的电势差。

<a id="page-449"></a>

## 第 424 页

[原始扫描页](../../scans/p0449.png)

### 附录 {#chapter-04-s10}

[![附录](../../scans/p0449/b001.png)](../../scans/p0449/b001.png)

### A.1 渐屈线的性质 {#chapter-04-s11}

[![A.1 渐屈线的性质](../../scans/p0449/b002.png)](../../scans/p0449/b002.png)

在 [第 359 页](chapter-04.md#page-384) 中，我们将曲线 <img class="inline-scan" src="../../scans/p0449/i003.png" alt="原书行内记号" width="58" height="61" style="width:0.689em;height:auto;vertical-align:-0.024em"> 的渐屈线 <img class="inline-scan" src="../../scans/p0449/i002.png" alt="原书行内记号" width="59" height="59" style="width:0.701em;height:auto;vertical-align:-0.012em"> 定义为切点的

[![原书图文，第 424 页](../../scans/p0449/b003.png)](../../scans/p0449/b003.png)

<img class="inline-scan" src="../notation/p0449/expr-007e53778baad8.png" alt="原书行内公式" width="74" height="63" style="width:0.879em;height:auto;vertical-align:-0.040em"> 的曲率中心若 <img class="inline-scan" src="../notation/p0449/expr-b74ce71e5c19bc.png" alt="原书行内公式" width="60" height="64" style="width:0.713em;height:auto;vertical-align:-0.040em"> 由 <img class="inline-scan" src="../notation/p0449/expr-58aa063ba766cf.png" alt="原书行内公式" width="662" height="80" style="width:7.865em;height:auto;vertical-align:-0.219em"> 表示，其中 <img class="inline-scan" src="../notation/p0449/m002.png" alt="原书行内记号" width="109" height="46" style="width:1.295em;height:auto;vertical-align:-0.028em"> 长度 <img class="inline-scan" src="../notation/p0449/m003.png" alt="原书行内记号" width="36" height="44" style="width:0.428em;height:auto;vertical-align:-0.016em"> 作为参数，则点 <img class="inline-scan" src="../../scans/p0449/i008.png" alt="原书行内记号" width="57" height="61" style="width:0.677em;height:auto;vertical-align:0.000em"> 对应参数 <img class="inline-scan" src="../../scans/p0449/i009.png" alt="原书行内记号" width="34" height="42" style="width:0.404em;height:auto;vertical-align:0.000em"> 处的曲率中心 <img class="inline-scan" src="../notation/p0449/m004.png" alt="原书行内记号" width="188" height="85" style="width:2.234em;height:auto;vertical-align:-0.253em"> 由 <img class="inline-scan" src="../../scans/p0449/i010.png" alt="原书行内记号" width="603" height="85" style="width:7.164em;height:auto;vertical-align:-0.273em"> 给出。

[![原书图文，第 424 页](../../scans/p0449/b004.png)](../../scans/p0449/b004.png)

与曲率 <img class="inline-scan" src="../notation/p0449/m005.png" alt="原书行内记号" width="44" height="38" style="width:0.523em;height:auto;vertical-align:-0.005em"> 及曲率半径 <img class="inline-scan" src="../notation/p0449/m006.png" alt="原书行内记号" width="80" height="83" style="width:0.950em;height:auto;vertical-align:-0.242em"> 分别为 <img class="inline-scan" src="../notation/p0449/m007.png" alt="原书行内记号" width="75" height="63" style="width:0.875em;height:auto;vertical-align:-0.039em"> 的曲率及曲率半径。由这些公式，我们可以推导出渐屈线的一些有趣的几何性质。

对关系式 <img class="inline-scan" src="../notation/p0449/expr-5d76bc1f82e382.png" alt="原书行内公式" width="422" height="80" style="width:5.014em;height:auto;vertical-align:-0.206em"> 求导可得 <img class="inline-scan" src="../notation/p0449/expr-d1ccc6e6dc2265.png" alt="原书行内公式" width="479" height="79" style="width:5.691em;height:auto;vertical-align:-0.194em">；又因 <img class="inline-scan" src="../notation/p0449/m008.png" alt="原书行内记号" width="551" height="86" style="width:6.547em;height:auto;vertical-align:-0.253em"> 成立，故有

[![原书图文，第 424 页](../../scans/p0449/b005.png)](../../scans/p0449/b005.png)

对公式 <img class="inline-scan" src="../notation/p0449/m009.png" alt="原书行内记号" width="134" height="81" style="width:1.592em;height:auto;vertical-align:-0.230em"> 关于 <img class="inline-scan" src="../notation/p0449/m010.png" alt="原书行内记号" width="37" height="44" style="width:0.440em;height:auto;vertical-align:-0.028em"> 求导，因此

[![原书图文，第 424 页](../../scans/p0449/b006.png)](../../scans/p0449/b006.png)

由于曲线法线的方向余弦由 <img class="inline-scan" src="../notation/p0449/m011.png" alt="原书行内记号" width="117" height="75" style="width:1.463em;height:auto;vertical-align:-0.255em"> 和 <img class="inline-scan" src="../notation/p0449/m012.png" alt="原书行内记号" width="64" height="72" style="width:0.800em;height:auto;vertical-align:-0.205em"> 给出，故曲线 <img class="inline-scan" src="../../scans/p0449/i012.png" alt="原书行内记号" width="58" height="60" style="width:0.725em;height:auto;vertical-align:-0.025em"> 的法线切于其渐伸线 <img class="inline-scan" src="../notation/p0449/m013.png" alt="原书行内记号" width="155" height="61" style="width:1.938em;height:auto;vertical-align:-0.018em">，即曲率中心；或者说，渐伸线的切线是给定曲线的法线；或者说，渐伸线是法线的“包络” <img class="inline-scan" src="../../scans/p0449/i014.png" alt="原书行内记号" width="109" height="79" style="width:1.363em;height:auto;vertical-align:-0.200em">。

[![原书图文，第 424 页](../../scans/p0449/b007.png)](../../scans/p0449/b007.png)

再把渐屈线上从任一固定点起量的弧长记为 σ，并取 <img class="inline-scan" src="../../scans/p0449/i017.png" alt="原书行内记号" width="35" height="42" style="width:0.416em;height:auto;vertical-align:0.012em"> 为参数，就有

[![原书图文，第 424 页](../../scans/p0449/b008.png)](../../scans/p0449/b008.png)

由于 <img class="inline-scan" src="../notation/p0449/expr-4b4000dc279d07.png" alt="原书行内公式" width="450" height="80" style="width:5.347em;height:auto;vertical-align:-0.218em">，我们从公式 <img class="inline-scan" src="../notation/p0449/expr-b1dd61decd9701.png" alt="原书行内公式" width="157" height="77" style="width:1.865em;height:auto;vertical-align:-0.146em"> 得到

<a id="page-450"></a>

## 第 425 页

[原始扫描页](../../scans/p0450.png)

如果我们以适当的方式选择 <img class="inline-scan" src="../../scans/p0450/i001.png" alt="原书行内记号" width="43" height="43" style="width:0.501em;height:auto;vertical-align:0.000em"> 的测量方向，那么可以得出

[![原书图文，第 425 页](../../scans/p0450/b001.png)](../../scans/p0450/b001.png)

只要 <img class="inline-scan" src="../../scans/p0450/i002.png" alt="原书行内记号" width="228" height="79" style="width:2.656em;height:auto;vertical-align:-0.233em"> 积分给出

[![原书图文，第 425 页](../../scans/p0450/b002.png)](../../scans/p0450/b002.png)

也就是说，<img class="inline-scan" src="../../scans/p0450/i003.png" alt="原书行内记号" width="215" height="78" style="width:2.580em;height:auto;vertical-align:-0.204em"> 弧的长等于两点间的

[![原书图文，第 425 页](../../scans/p0450/b003.png)](../../scans/p0450/b003.png)

对应曲率半径之差，前提是 <img class="inline-scan" src="../notation/p0450/m003.png" alt="原书行内记号" width="44" height="74" style="width:0.528em;height:auto;vertical-align:-0.269em"> 在考虑的 <img class="inline-scan" src="../notation/p0450/m004.png" alt="原书行内记号" width="112" height="44" style="width:1.344em;height:auto;vertical-align:-0.041em"> 下保持不为零。

图 A.1　渐屈线 (E)。

最后一个条件并非多余。因为如果 <img class="inline-scan" src="../../scans/p0450/i005.png" alt="原书行内记号" width="41" height="72" style="width:0.478em;height:auto;vertical-align:-0.233em"> 改变符号，那么

[![原书图文，第 425 页](../../scans/p0450/b004.png)](../../scans/p0450/b004.png)

公式 <img class="inline-scan" src="../notation/p0450/expr-d69a100b1716a9.png" alt="原书行内公式" width="215" height="78" style="width:2.505em;height:auto;vertical-align:-0.226em"> 表明，当越过对应点时，弧长 <img class="inline-scan" src="../../scans/p0450/i006.png" alt="原书行内记号" width="184" height="44" style="width:2.144em;height:auto;vertical-align:-0.023em"> 达到极大值或极小值；也就是说，越过该点后，我们并非仅仅继续计算 <img class="inline-scan" src="../notation/p0450/m005.png" alt="原书行内记号" width="44" height="43" style="width:0.513em;height:auto;vertical-align:-0.005em">，而是必须反转测量 <img class="inline-scan" src="../notation/p0450/m006.png" alt="原书行内记号" width="45" height="44" style="width:0.524em;height:auto;vertical-align:-0.005em"> 的方向。如果我们希望避免这种反转，那么在经过这样的点时，必须在前面的公式中改变符号，即令 <img class="inline-scan" src="../notation/p0450/m007.png" alt="原书行内记号" width="316" height="77" style="width:3.682em;height:auto;vertical-align:-0.238em">。还可指出，对应于曲率半径极大值或极小值的曲率中心是渐屈线的尖点。<img class="inline-scan" src="../../scans/p0450/i016.png" alt="原书行内记号" width="158" height="77" style="width:1.841em;height:auto;vertical-align:-0.175em"> 证明从略。]（见图 <img class="inline-scan" src="../../scans/p0450/i018.png" alt="原书行内记号" width="351" height="77" style="width:4.089em;height:auto;vertical-align:-0.198em">）刚才找到的几何关系可以用另一种方式表述：我们设想一根柔顺且不可伸缩的线绳沿着一段

<a id="page-451"></a>

## 第 426 页

[原始扫描页](../../scans/p0451.png)

[![原书图文，第 426 页](../../scans/p0451/b001.png)](../../scans/p0451/b001.png)

图 A.2　用绳作曲线 E 的渐开线 C，有 ρ₁ = ρ₀ + σ₁ − σ₀。

把绳子沿渐屈线 <img class="inline-scan" src="../../scans/p0451/i002.png" alt="原书行内记号" width="58" height="59" style="width:0.676em;height:auto;vertical-align:0.000em"> 的一段弧绕紧，使绳子的一部分沿切线方向从曲线伸出。如果绳子的端点 <img class="inline-scan" src="../../scans/p0451/i003.png" alt="原书行内记号" width="57" height="76" style="width:0.664em;height:auto;vertical-align:-0.198em"> 起初在原曲线 C 上，那么把绳子展开时，<img class="inline-scan" src="../../scans/p0451/i005.png" alt="原书行内记号" width="58" height="76" style="width:0.676em;height:auto;vertical-align:-0.186em"> 就描出曲线 C。“渐屈线”（evolute）这个名称也由此而来；evolvere 在拉丁语中有“展开”的意思。曲线 <img class="inline-scan" src="../../scans/p0451/i008.png" alt="原书行内记号" width="59" height="60" style="width:0.687em;height:auto;vertical-align:-0.012em"> 称为渐屈线 E 的一条渐开线。反过来，可以从任意曲线 <img class="inline-scan" src="../../scans/p0451/i010.png" alt="原书行内记号" width="60" height="58" style="width:0.699em;height:auto;vertical-align:-0.012em"> 出发，用上述展开法作出它的渐开线 <img class="inline-scan" src="../notation/p0451/m001.png" alt="原书行内记号" width="58" height="62" style="width:0.676em;height:auto;vertical-align:-0.040em">；于是 <img class="inline-scan" src="../../scans/p0451/i012.png" alt="原书行内记号" width="59" height="59" style="width:0.687em;height:auto;vertical-align:-0.012em"> 就是 <img class="inline-scan" src="../notation/p0451/m002.png" alt="原书行内记号" width="59" height="62" style="width:0.687em;height:auto;vertical-align:-0.040em"> 的渐屈线（图 A.2）。为了证明这一点，设现在给定的曲线 E 有参数表示 <img class="inline-scan" src="../../scans/p0451/i015.png" alt="原书行内记号" width="689" height="83" style="width:8.027em;height:auto;vertical-align:-0.221em">，其中 <img class="inline-scan" src="../notation/p0451/m004.png" alt="原书行内记号" width="40" height="73" style="width:0.466em;height:auto;vertical-align:-0.144em"> 和 <img class="inline-scan" src="../notation/p0451/m005.png" alt="原书行内记号" width="45" height="61" style="width:0.524em;height:auto;vertical-align:-0.248em"> 表示动点的直角坐标，而参数 <img class="inline-scan" src="../../scans/p0451/i017.png" alt="原书行内记号" width="42" height="42" style="width:0.489em;height:auto;vertical-align:0.012em"> 为弧长

[![原书图文，第 426 页](../../scans/p0451/b002.png)](../../scans/p0451/b002.png)

<img class="inline-scan" src="../notation/p0451/m006.png" alt="原书行内记号" width="109" height="46" style="width:1.270em;height:auto;vertical-align:-0.062em">在<img class="inline-scan" src="../notation/p0451/m007.png" alt="原书行内记号" width="74" height="62" style="width:0.862em;height:auto;vertical-align:-0.050em">缠绕按图  所示进行。<img class="inline-scan" src="../notation/p0451/m008.png" alt="原书行内记号" width="156" height="75" style="width:1.817em;height:auto;vertical-align:-0.155em">当图 A.3

<a id="page-452"></a>

## 第 427 页

[原始扫描页](../../scans/p0452.png)

丝线完全缠绕在渐屈线 <img class="inline-scan" src="../../scans/p0452/i001.png" alt="原书行内记号" width="73" height="70" style="width:0.894em;height:auto;vertical-align:-0.147em"> 上，其末端 <img class="inline-scan" src="../../scans/p0452/i002.png" alt="原书行内记号" width="57" height="76" style="width:0.698em;height:auto;vertical-align:-0.196em"> 与对应于某弧长 <img class="inline-scan" src="../../scans/p0452/i004.png" alt="原书行内记号" width="58" height="41" style="width:0.710em;height:auto;vertical-align:-0.012em"> 的 <img class="inline-scan" src="../notation/p0452/m002.png" alt="原书行内记号" width="60" height="61" style="width:0.735em;height:auto;vertical-align:-0.028em"> 上的点 <img class="inline-scan" src="../notation/p0452/m001.png" alt="原书行内记号" width="56" height="61" style="width:0.686em;height:auto;vertical-align:-0.028em"> 重合。如果丝线是

[![原书图文，第 427 页](../../scans/p0452/b001.png)](../../scans/p0452/b001.png)

现在将其展开直至它与在点 <img class="inline-scan" src="../notation/p0452/m003.png" alt="原书行内记号" width="75" height="73" style="width:0.918em;height:auto;vertical-align:-0.175em"> 处的渐屈线相切，该点对应于长度 <img class="inline-scan" src="../notation/p0452/expr-af1acff905c266.png" alt="原书行内公式" width="360" height="67" style="width:4.408em;height:auto;vertical-align:-0.175em">；此时线段 <img class="inline-scan" src="../notation/p0452/expr-a9f78a6268c03c.png" alt="原书行内公式" width="121" height="77" style="width:1.482em;height:auto;vertical-align:-0.212em"> 的长度为 <img class="inline-scan" src="../notation/p0452/m004.png" alt="原书行内记号" width="268" height="81" style="width:3.526em;height:auto;vertical-align:-0.241em">，其方向余弦为 <img class="inline-scan" src="../notation/p0452/m005.png" alt="原书行内记号" width="116" height="85" style="width:1.526em;height:auto;vertical-align:-0.136em"> 和 <img class="inline-scan" src="../notation/p0452/m006.png" alt="原书行内记号" width="139" height="78" style="width:1.829em;height:auto;vertical-align:-0.267em">，其中点号表示对 <img class="inline-scan" src="../../scans/p0452/i006.png" alt="原书行内记号" width="60" height="43" style="width:0.735em;height:auto;vertical-align:-0.037em"> 的导数。因此，对于点 <img class="inline-scan" src="../../scans/p0452/i008.png" alt="原书行内记号" width="56" height="75" style="width:0.686em;height:auto;vertical-align:-0.208em"> 的坐标 <img class="inline-scan" src="../../scans/p0452/i007.png" alt="原书行内记号" width="128" height="56" style="width:1.567em;height:auto;vertical-align:-0.184em">，我们得到如下表达式：

[![原书图文，第 427 页](../../scans/p0452/b002.png)](../../scans/p0452/b002.png)

它们给出了以参数 <img class="inline-scan" src="../../scans/p0452/i010.png" alt="原书行内记号" width="60" height="43" style="width:0.735em;height:auto;vertical-align:-0.024em"> 表示由点 <img class="inline-scan" src="../notation/p0452/m007.png" alt="原书行内记号" width="57" height="78" style="width:0.698em;height:auto;vertical-align:-0.238em"> 描绘的渐开线的方程。对 <img class="inline-scan" src="../../scans/p0452/i011.png" alt="原书行内记号" width="43" height="42" style="width:0.527em;height:auto;vertical-align:-0.012em"> 求导，我们得到

[![原书图文，第 427 页](../../scans/p0452/b003.png)](../../scans/p0452/b003.png)

由于 <img class="inline-scan" src="../notation/p0452/expr-4e334a869c3a00.png" alt="原书行内公式" width="485" height="96" style="width:5.939em;height:auto;vertical-align:-0.238em">，我们当即发现，这表明直线 <img class="inline-scan" src="../../scans/p0452/i012.png" alt="原书行内记号" width="119" height="76" style="width:1.457em;height:auto;vertical-align:-0.233em"> 与渐开线 <img class="inline-scan" src="../../scans/p0452/i013.png" alt="原书行内记号" width="72" height="60" style="width:0.882em;height:auto;vertical-align:-0.037em"> 正交。因此，我们可以断言：曲线 C 在点处的法线 <img class="inline-scan" src="../../scans/p0452/i014.png" alt="原书行内记号" width="264" height="75" style="width:3.233em;height:auto;vertical-align:-0.282em"> 于曲线 <img class="inline-scan" src="../../scans/p0452/i015.png" alt="原书行内记号" width="72" height="60" style="width:0.882em;height:auto;vertical-align:-0.024em">。由于 <img class="inline-scan" src="../../scans/p0452/i016.png" alt="原书行内记号" width="59" height="58" style="width:0.722em;height:auto;vertical-align:-0.012em"> 处的切线具有方向余弦 <img class="inline-scan" src="../../scans/p0452/i017.png" alt="原书行内记号" width="122" height="93" style="width:1.494em;height:auto;vertical-align:-0.245em">，我们求得 <img class="inline-scan" src="../../scans/p0452/i018.png" alt="原书行内记号" width="57" height="60" style="width:0.698em;height:auto;vertical-align:-0.024em"> 处切线的方向余弦为表达式

[![原书图文，第 427 页](../../scans/p0452/b004.png)](../../scans/p0452/b004.png)

对关系式 <img class="inline-scan" src="../notation/p0452/expr-bf8b7aa164ac64.png" alt="原书行内公式" width="459" height="95" style="width:5.620em;height:auto;vertical-align:-0.262em"> 关于 <img class="inline-scan" src="../notation/p0452/expr-9ce661c5188989.png" alt="原书行内公式" width="44" height="44" style="width:0.539em;height:auto;vertical-align:-0.005em"> 求导，并将 <img class="inline-scan" src="../notation/p0452/m008.png" alt="原书行内记号" width="357" height="96" style="width:4.371em;height:auto;vertical-align:-0.250em"> 替换为前式 (61)、(62) 中的表达式，可得：因此，曲线 <img class="inline-scan" src="../../scans/p0452/i020.png" alt="原书行内记号" width="56" height="62" style="width:0.686em;height:auto;vertical-align:-0.037em"> 对应于点 <img class="inline-scan" src="../notation/p0452/expr-269053079e0f26.png" alt="原书行内公式" width="369" height="81" style="width:4.518em;height:auto;vertical-align:-0.225em"> 的曲率半径为（参见 [第 355 页](chapter-04.md#page-380)） 中的公式 (15)）。

[![原书图文，第 427 页](../../scans/p0452/b005.png)](../../scans/p0452/b005.png)

这也是点 <a class="formula-context" data-focus="0.55464,0.81164,0.57947,0.99655" href="../../scans/p0452/b005.png" aria-label="在原书图中定位此式">见原式</a> 到点 <img class="inline-scan" src="../notation/p0452/expr-613fc5c52f09d6.png" alt="原书行内公式" width="385" height="83" style="width:4.714em;height:auto;vertical-align:-0.238em"> 的距离。因为点 <img class="inline-scan" src="../notation/p0452/expr-41bbe06ca9872b.png" alt="原书行内公式" width="59" height="61" style="width:0.722em;height:auto;vertical-align:0.007em"> 也位于法线 <img class="inline-scan" src="../../scans/p0452/i021.png" alt="原书行内记号" width="258" height="75" style="width:3.159em;height:auto;vertical-align:-0.184em"> 上，所以在 <img class="inline-scan" src="../../scans/p0452/i022.png" alt="原书行内记号" width="56" height="57" style="width:0.686em;height:auto;vertical-align:0.024em"> 中，对应于点 <img class="inline-scan" src="../../scans/p0452/i024.png" alt="原书行内记号" width="78" height="76" style="width:0.928em;height:auto;vertical-align:-0.214em"> 的曲率中心为 <img class="inline-scan" src="../notation/p0452/m009.png" alt="原书行内记号" width="60" height="62" style="width:0.714em;height:auto;vertical-align:-0.028em">。因此，每一条曲线 E 都是它的所有渐开线的渐屈线。

<a id="page-453"></a>

## 第 428 页

[原始扫描页](../../scans/p0453.png)

举例。我们考虑摆线的渐屈线。

[![原书图文，第 428 页](../../scans/p0453/b001.png)](../../scans/p0453/b001.png)

由 <img class="inline-scan" src="../notation/p0453/m001.png" alt="原书行内记号" width="586" height="87" style="width:6.962em;height:auto;vertical-align:-0.302em"> 可知，曲线相对于任意参数 <img class="inline-scan" src="../notation/p0453/m002.png" alt="原书行内记号" width="25" height="53" style="width:0.297em;height:auto;vertical-align:-0.040em"> 的曲率中心 <img class="inline-scan" src="../../scans/p0453/i002.png" alt="原书行内记号" width="189" height="82" style="width:2.246em;height:auto;vertical-align:-0.226em"> 为

[![原书图文，第 428 页](../../scans/p0453/b002.png)](../../scans/p0453/b002.png)

随后，一个简短的计算给出了摆线的渐屈线

[![原书图文，第 428 页](../../scans/p0453/b003.png)](../../scans/p0453/b003.png)

若将 <a class="formula-context" data-focus="0.14709,0.36465,0.29930,0.63430" href="../../scans/p0453/b003.png" aria-label="在原书图中定位此式">见原式</a> 代入，则这些方程表明，其渐屈线本身也是一个摆线，且该摆线与原摆线相似。

[![原书图文，第 428 页](../../scans/p0453/b004.png)](../../scans/p0453/b004.png)

与原曲线相似，可按图 A.4 所示从原曲线平移得到。

图 A.4　摆线摆。

这为我们提供了一种构造摆 <img class="inline-scan" src="../notation/p0453/m004.png" alt="原书行内记号" width="307" height="86" style="width:3.648em;height:auto;vertical-align:-0.278em"> 的简单方法（参见 [第 412 页](chapter-04.md#page-437)）。若质量为 <img class="inline-scan" src="../../scans/p0453/i005.png" alt="原书行内记号" width="55" height="58" style="width:0.653em;height:auto;vertical-align:0.000em"> 的物体通过长度为 <img class="inline-scan" src="../../scans/p0453/i006.png" alt="原书行内记号" width="40" height="60" style="width:0.475em;height:auto;vertical-align:0.000em"> 的细线系于渐屈线的一尖点上，则在张力作用下，该细线将部分与渐屈线重合，其余部分则沿渐屈线的切线方向延伸。此时，质量 <img class="inline-scan" src="../../scans/p0453/i007.png" alt="原书行内记号" width="55" height="58" style="width:0.653em;height:auto;vertical-align:0.012em"> 被强制位于渐屈线上，即位于原始摆线。在重力作用下，<img class="inline-scan" src="../../scans/p0453/i008.png" alt="原书行内记号" width="55" height="59" style="width:0.653em;height:auto;vertical-align:0.012em"> 必须描述摆线上某一段的等时运动，其周期与 <img class="inline-scan" src="../../scans/p0453/i009.png" alt="原书行内记号" width="54" height="58" style="width:0.642em;height:auto;vertical-align:0.000em"> 开始运动时的位置无关。（摆线所对应的参数 <img class="inline-scan" src="../../scans/p0453/i010.png" alt="原书行内记号" width="23" height="48" style="width:0.273em;height:auto;vertical-align:0.000em"> 并不对应于等时运动中的时间。）

<a id="page-454"></a>

## 第 429 页

[原始扫描页](../../scans/p0454.png)

此类摆的自由直线部分在运动过程中长度发生变化（见图 <img class="inline-scan" src="../../scans/p0454/i001.png" alt="原书行内记号" width="176" height="77" style="width:2.050em;height:auto;vertical-align:-0.198em">）。作为另一个例子，我们推导渐开线的方程。

[![原书图文，第 429 页](../../scans/p0454/b001.png)](../../scans/p0454/b001.png)

圆。取圆 <img class="inline-scan" src="../notation/p0454/m001.png" alt="原书行内记号" width="814" height="84" style="width:9.484em;height:auto;vertical-align:-0.260em">，如图 A.5 所示展开与圆相切的细线。于是得到圆的渐开线，其表达式如下（令 a = 0，代入427的式 (60)）。

图 A.5　圆的渐开线。

最后，我们确定椭圆的渐屈线。<img class="inline-scan" src="../../scans/p0454/i002.png" alt="原书行内记号" width="588" height="66" style="width:6.851em;height:auto;vertical-align:-0.163em"><img class="inline-scan" src="../notation/p0454/m003.png" alt="原书行内记号" width="236" height="64" style="width:2.750em;height:auto;vertical-align:-0.027em">我们当即就有，并且

[![原书图文，第 429 页](../../scans/p0454/b002.png)](../../scans/p0454/b002.png)

作为该曲线的渐屈线的参数表示。如果按照通常的方法从这些方程中消去 <img class="inline-scan" src="../notation/p0454/m004.png" alt="原书行内记号" width="26" height="52" style="width:0.303em;height:auto;vertical-align:-0.027em">，我们就得到渐屈线的非参数形式方程：

[![原书图文，第 429 页](../../scans/p0454/b003.png)](../../scans/p0454/b003.png)

<a id="page-455"></a>

## 第 430 页

[原始扫描页](../../scans/p0455.png)

这条曲线称为星形线。其图形如图 <img class="inline-scan" src="../notation/p0455/m001.png" alt="原书行内记号" width="147" height="65" style="width:1.713em;height:auto;vertical-align:-0.074em"> 所示。借助参数方程，我们可以很容易地确信

[![原书图文，第 430 页](../../scans/p0455/b001.png)](../../scans/p0455/b001.png)

曲率中心对应于椭圆的顶点，实际上即为星线的尖点。

图 A.6　椭圆的渐屈线。

### A.2 闭曲线围成的面积与环绕数 {#chapter-04-s12}

[![A.2 闭曲线围成的面积与环绕数](../../scans/p0455/b002.png)](../../scans/p0455/b002.png)

[![原书图文，第 430 页](../../scans/p0455/b003.png)](../../scans/p0455/b003.png)

在第 4.2 节中，我们用下列积分表示了闭曲线 x = x(t)、y = y(t)（α ≤ t ≤ β）所围的有向面积。这里曲线没有自交点，称为简单闭曲线。

[![原书图文，第 430 页](../../scans/p0455/b004.png)](../../scans/p0455/b004.png)

所得值的正负取决于边界描述的方向是逆时针还是顺时针。若允许曲线自相交，该公式仍可作为一个关于 <img class="inline-scan" src="../../scans/p0455/i005.png" alt="原书行内记号" width="55" height="60" style="width:0.641em;height:auto;vertical-align:0.012em"> 的定义。接下来需考察 <img class="inline-scan" src="../../scans/p0455/i006.png" alt="原书行内记号" width="54" height="60" style="width:0.629em;height:auto;vertical-align:-0.012em"> 与面积之间的关系。

<a id="page-456"></a>

## 第 431 页

[原始扫描页](../../scans/p0456.png)

在这些情况下。设由方程 <img class="inline-scan" src="../../scans/p0456/i002.png" alt="原书行内记号" width="312" height="78" style="width:3.707em;height:auto;vertical-align:-0.202em"> <img class="inline-scan" src="../../scans/p0456/i003.png" alt="原书行内记号" width="312" height="78" style="width:3.707em;height:auto;vertical-align:-0.178em"> 给出的曲线 <img class="inline-scan" src="../../scans/p0456/i001.png" alt="原书行内记号" width="73" height="72" style="width:0.867em;height:auto;vertical-align:-0.154em"> 在有限个点上自交，从而将平面划分为有限个区域 <img class="inline-scan" src="../../scans/p0456/i004.png" alt="原书行内记号" width="413" height="76" style="width:4.907em;height:auto;vertical-align:-0.202em">。进一步假设

[![原书图文，第 431 页](../../scans/p0456/b001.png)](../../scans/p0456/b001.png)

导数连续，且 <img class="inline-scan" src="../notation/p0456/expr-ece6991ccb2bcc.png" alt="原书行内公式" width="451" height="79" style="width:5.358em;height:auto;vertical-align:-0.194em">，可能的例外只有有限个跳跃间断点（它们可能是，也可能不是角点）。最后，再假设这条曲线具有

图 A.7　有向闭曲线所划分的各区域 Rᵢ 的指标 μᵢ。图 A.8。

有限条支撑线 <img class="inline-scan" src="../../scans/p0456/i005.png" alt="原书行内记号" width="136" height="40" style="width:1.616em;height:auto;vertical-align:0.024em"> 为常数，即垂直于曲线或与曲线自交点重合的直线。

对每一个区域 <img class="inline-scan" src="../../scans/p0456/i006.png" alt="原书行内记号" width="84" height="76" style="width:0.998em;height:auto;vertical-align:-0.202em">，我们随后赋予一个整数，即下定义的方式给出的指标 <img class="inline-scan" src="../../scans/p0456/i007.png" alt="原书行内记号" width="98" height="59" style="width:1.164em;height:auto;vertical-align:-0.238em">：我们在 <img class="inline-scan" src="../notation/p0456/m002.png" alt="原书行内记号" width="104" height="80" style="width:1.236em;height:auto;vertical-align:-0.243em"> 中任意选取一个点 <img class="inline-scan" src="../notation/p0456/m001.png" alt="原书行内记号" width="59" height="78" style="width:0.701em;height:auto;vertical-align:-0.195em">，使其不位于任何支撑线上，并建立一条从 <img class="inline-scan" src="../notation/p0456/m003.png" alt="原书行内记号" width="59" height="78" style="width:0.701em;height:auto;vertical-align:-0.230em"> 向上延伸的射线，方向指向正的 <i>y</i> 轴。我们计算曲线 <img class="inline-scan" src="../../scans/p0456/i011.png" alt="原书行内记号" width="59" height="61" style="width:0.701em;height:auto;vertical-align:-0.012em"> 随 <img class="inline-scan" src="../../scans/p0456/i012.png" alt="原书行内记号" width="22" height="50" style="width:0.261em;height:auto;vertical-align:0.000em"> 增加时，从右向左穿过半直线的次数，并减去曲线 <img class="inline-scan" src="../../scans/p0456/i013.png" alt="原书行内记号" width="58" height="60" style="width:0.689em;height:auto;vertical-align:0.000em"> 从左向右穿过的次数；其差即为指标 <img class="inline-scan" src="../../scans/p0456/i014.png" alt="原书行内记号" width="95" height="58" style="width:1.129em;height:auto;vertical-align:-0.226em">。例如，曲线的内点

[![原书图文，第 431 页](../../scans/p0456/b002.png)](../../scans/p0456/b002.png)

如图 <img class="inline-scan" src="../notation/p0456/expr-f7a7115be61736.png" alt="原书行内公式" width="70" height="85" style="width:0.832em;height:auto;vertical-align:-0.253em"> 图 <img class="inline-scan" src="../notation/p0456/expr-1489b5c275dd1b.png" alt="原书行内公式" width="437" height="85" style="width:5.192em;height:auto;vertical-align:-0.265em"> 所示，其索引为 <img class="inline-scan" src="../notation/p0456/expr-186ce1eea7f78f.png" alt="原书行内公式" width="328" height="82" style="width:3.897em;height:auto;vertical-align:-0.242em">，且在图A. 7 区域 <img class="inline-scan" src="../notation/p0456/m004.png" alt="原书行内记号" width="240" height="76" style="width:2.851em;height:auto;vertical-align:-0.194em">、<img class="inline-scan" src="../notation/p0456/m005.png" alt="原书行内记号" width="246" height="77" style="width:2.923em;height:auto;vertical-align:-0.194em"> 的指标为 <img class="inline-scan" src="../notation/p0456/m006.png" alt="原书行内记号" width="748" height="85" style="width:8.887em;height:auto;vertical-align:-0.253em">。

<a id="page-457"></a>

## 第 432 页

[原始扫描页](../../scans/p0457.png)

[![原书图文，第 432 页](../../scans/p0457/b001.png)](../../scans/p0457/b001.png)

<img class="inline-scan" src="../notation/p0457/m001.png" alt="原书行内记号" width="963" height="83" style="width:11.396em;height:auto;vertical-align:-0.206em"> 且 <img class="inline-scan" src="../notation/p0457/m002.png" alt="原书行内记号" width="266" height="83" style="width:3.148em;height:auto;vertical-align:-0.206em">这个数 <img class="inline-scan" src="../notation/p0457/m003.png" alt="原书行内记号" width="78" height="60" style="width:0.923em;height:auto;vertical-align:-0.182em"> 实际上仅依赖于区域 <img class="inline-scan" src="../../scans/p0457/i001.png" alt="原书行内记号" width="85" height="75" style="width:1.010em;height:auto;vertical-align:-0.202em">，而不依赖于在 <img class="inline-scan" src="../notation/p0457/m005.png" alt="原书行内记号" width="85" height="78" style="width:1.010em;height:auto;vertical-align:-0.219em"> 中选取的特定点 <img class="inline-scan" src="../notation/p0457/m004.png" alt="原书行内记号" width="59" height="78" style="width:0.701em;height:auto;vertical-align:-0.195em">，这一点如下所示显而易见。我们任选另一点<img class="inline-scan" src="../notation/p0457/m006.png" alt="原书行内记号" width="80" height="84" style="width:0.950em;height:auto;vertical-align:-0.219em">在<img class="inline-scan" src="../notation/p0457/m007.png" alt="原书行内记号" width="86" height="78" style="width:1.022em;height:auto;vertical-align:-0.242em">，不在支撑线上，并连接<img class="inline-scan" src="../notation/p0457/m008.png" alt="原书行内记号" width="59" height="77" style="width:0.701em;height:auto;vertical-align:-0.207em">到<img class="inline-scan" src="../notation/p0457/m009.png" alt="原书行内记号" width="81" height="83" style="width:0.962em;height:auto;vertical-align:-0.207em">由一条完全位于该区域内的折线<img class="inline-scan" src="../notation/p0457/m010.png" alt="原书行内记号" width="87" height="77" style="width:1.034em;height:auto;vertical-align:-0.231em">（图。<img class="inline-scan" src="../notation/p0457/m011.png" alt="原书行内记号" width="175" height="80" style="width:2.079em;height:auto;vertical-align:-0.231em">随着我们沿着这条断裂的线前行，从<img class="inline-scan" src="../notation/p0457/m012.png" alt="原书行内记号" width="58" height="79" style="width:0.689em;height:auto;vertical-align:-0.242em">到<img class="inline-scan" src="../notation/p0457/m013.png" alt="原书行内记号" width="80" height="82" style="width:0.950em;height:auto;vertical-align:-0.219em">数的个数<img class="inline-scan" src="../../scans/p0457/i008.png" alt="原书行内记号" width="411" height="83" style="width:4.883em;height:auto;vertical-align:-0.273em">交点数减去从左到右的交点数是常数；在支撑线之间，两种类型的交点数均保持不变，而

[![原书图文，第 432 页](../../scans/p0457/b002.png)](../../scans/p0457/b002.png)

图 A.8

穿过一条支撑线时，两类交点的数目或者均保持不变，或者同时增一，或者同时减一。因此两者之差始终不变。一条支撑线若与曲线相交于好几个不同的点，例如 A，B，…，H，我们就把它看成若干条不同的支撑线 FA，FB，…，FH，其中 <img class="inline-scan" src="../notation/p0457/m018.png" alt="原书行内记号" width="61" height="61" style="width:0.725em;height:auto;vertical-align:-0.041em"> 是位于 A，B，…，H 所有这些点正下方的一点。上面的论证对这些直线中的每一条都适用。因此，无论用 <img class="inline-scan" src="../notation/p0457/m022.png" alt="原书行内记号" width="58" height="78" style="width:0.689em;height:auto;vertical-align:-0.219em"> 还是用 <img class="inline-scan" src="../notation/p0457/m023.png" alt="原书行内记号" width="79" height="83" style="width:0.939em;height:auto;vertical-align:-0.219em"> 来确定 μᵢ，所得的值都相同。

特别是，如果我们的曲线不自交，则其内部的

[![原书图文，第 432 页](../../scans/p0457/b003.png)](../../scans/p0457/b003.png)

曲线由一个区域 <img class="inline-scan" src="../notation/p0457/expr-b43a85b41f000d.png" alt="原书行内公式" width="58" height="61" style="width:0.689em;height:auto;vertical-align:-0.029em"> 组成，其索引为 <img class="inline-scan" src="../notation/p0457/expr-2492c7738ab54e.png" alt="原书行内公式" width="106" height="70" style="width:1.259em;height:auto;vertical-align:-0.112em"> 或 <img class="inline-scan" src="../notation/p0457/expr-82fa61e7cfd8ed.png" alt="原书行内公式" width="105" height="62" style="width:1.248em;height:auto;vertical-align:-0.005em">，这取决于描述边界的方向是逆时针还是顺时针。为了看清这一点，我们画一条任意垂直线（非支撑线），使其与曲线相交；在这条线上，我们找到与曲线相交的最高点 <img class="inline-scan" src="../../scans/p0457/i017.png" alt="原书行内记号" width="54" height="58" style="width:0.642em;height:auto;vertical-align:0.000em">，并在 <img class="inline-scan" src="../../scans/p0457/i018.png" alt="原书行内记号" width="57" height="59" style="width:0.677em;height:auto;vertical-align:-0.024em"> 中选择一个点 <img class="inline-scan" src="../../scans/p0457/i019.png" alt="原书行内记号" width="57" height="76" style="width:0.677em;height:auto;vertical-align:-0.190em">。

<a id="page-458"></a>

## 第 433 页

[原始扫描页](../../scans/p0458.png)

在 <img class="inline-scan" src="../notation/p0458/m001.png" alt="原书行内记号" width="58" height="61" style="width:0.676em;height:auto;vertical-align:-0.004em"> 之下，且靠近它，使得在 <img class="inline-scan" src="../../scans/p0458/i002.png" alt="原书行内记号" width="56" height="59" style="width:0.652em;height:auto;vertical-align:-0.023em"> 和 <img class="inline-scan" src="../notation/p0458/m002.png" alt="原书行内记号" width="81" height="78" style="width:0.944em;height:auto;vertical-align:-0.202em"> 之间没有交点。在 <img class="inline-scan" src="../../scans/p0458/i004.png" alt="原书行内记号" width="58" height="76" style="width:0.676em;height:auto;vertical-align:-0.198em"> 之上，曲线上有一个交点，如果曲线按逆时针方向遍历，则该交点是从右向左的。

[![原书图文，第 433 页](../../scans/p0458/b001.png)](../../scans/p0458/b001.png)

穿越，因此 <img class="inline-scan" src="../notation/p0458/expr-4b98e628f3cb8e.png" alt="原书行内公式" width="330" height="82" style="width:3.845em;height:auto;vertical-align:-0.238em"> 否则 <img class="inline-scan" src="../notation/p0458/expr-1bd765c7160f2d.png" alt="原书行内公式" width="320" height="82" style="width:3.728em;height:auto;vertical-align:-0.261em">。正如我们刚才所见，<img class="inline-scan" src="../../scans/p0458/i005.png" alt="原书行内记号" width="50" height="59" style="width:0.583em;height:auto;vertical-align:-0.221em"> 的同一值适用于 <img class="inline-scan" src="../../scans/p0458/i006.png" alt="原书行内记号" width="78" height="59" style="width:0.909em;height:auto;vertical-align:-0.023em"> 的每一个其他点。对于这样的曲线，事实上对于所有闭曲线，其中一个区域——曲线的“外部”——在所有方向上无界延伸；我们立即看到该区域的指标为 <img class="inline-scan" src="../../scans/p0458/i007.png" alt="原书行内记号" width="60" height="73" style="width:0.699em;height:auto;vertical-align:-0.163em">，并在下文忽略它。此时，积分 <img class="inline-scan" src="../../scans/p0458/i008.png" alt="原书行内记号" width="56" height="59" style="width:0.652em;height:auto;vertical-align:-0.012em"> 与区域 <img class="inline-scan" src="../../scans/p0458/i009.png" alt="原书行内记号" width="85" height="76" style="width:0.990em;height:auto;vertical-align:-0.221em"> 的面积之间的关系由下述定理给出：

[![原书图文，第 433 页](../../scans/p0458/b002.png)](../../scans/p0458/b002.png)

定理。积分 −∫<sub>α</sub><sup>β</sup> yẋ dt 的值等于各区域 Rᵢ 的绝对面积之和，其中每个区域 Rᵢ 的面积要计入 μᵢ

[![原书图文，第 433 页](../../scans/p0458/b003.png)](../../scans/p0458/b003.png)

倍；符号 <a class="formula-context" data-focus="0.30777,0.00000,0.47945,0.22096" href="../../scans/p0458/b003.png" aria-label="在原书图中定位此式">见原式</a>“若面积 <a class="formula-context" data-focus="0.64292,0.00000,0.69005,0.22096" href="../../scans/p0458/b003.png" aria-label="在原书图中定位此式">见原式</a>"证明。证明很简单。我们有权假设整条曲线位于 <i>x</i> 轴之上。（给 <img class="inline-scan" src="../notation/p0458/m003.png" alt="原书行内记号" width="43" height="59" style="width:0.501em;height:auto;vertical-align:-0.203em"> 加上常数不改变闭曲线 <img class="inline-scan" src="../../scans/p0458/i016.png" alt="原书行内记号" width="56" height="60" style="width:0.652em;height:auto;vertical-align:-0.012em"> 的积分值。）支撑线将 <img class="inline-scan" src="../../scans/p0458/i017.png" alt="原书行内记号" width="86" height="76" style="width:1.002em;height:auto;vertical-align:-0.210em"> 分割成有限个部分；设 <img class="inline-scan" src="../notation/p0458/m004.png" alt="原书行内记号" width="34" height="43" style="width:0.396em;height:auto;vertical-align:-0.016em"> 为

[![原书图文，第 433 页](../../scans/p0458/b004.png)](../../scans/p0458/b004.png)

这些部分之一。然后，对函数 <img class="inline-scan" src="../../scans/p0458/i019.png" alt="原书行内记号" width="302" height="79" style="width:3.518em;height:auto;vertical-align:-0.198em"> 的每一个单值分支取积分 <img class="inline-scan" src="../notation/p0458/expr-4db405627e18d3.png" alt="原书行内公式" width="724" height="93" style="width:8.435em;height:auto;vertical-align:-0.284em">，并将其解释为曲线与 <i>x</i> 轴之间的面积，我们发现绝对值

[![原书图文，第 433 页](../../scans/p0458/b005.png)](../../scans/p0458/b005.png)

区域 <img class="inline-scan" src="../notation/p0458/expr-6391ea5869a0f4.png" alt="原书行内公式" width="32" height="44" style="width:0.373em;height:auto;vertical-align:-0.016em"> 的计数：对于每个位于 r 上方的右至左分支，计 <img class="inline-scan" src="../notation/p0458/expr-e63cbe592c6b83.png" alt="原书行内公式" width="106" height="71" style="width:1.235em;height:auto;vertical-align:-0.110em"> 次；对于每个位于 <img class="inline-scan" src="../../scans/p0458/i022.png" alt="原书行内记号" width="60" height="55" style="width:0.699em;height:auto;vertical-align:-0.128em"> 上方的左至右分支，计 <img class="inline-scan" src="../../scans/p0458/i021.png" alt="原书行内记号" width="104" height="60" style="width:1.212em;height:auto;vertical-align:0.000em"> 次；总计计 <img class="inline-scan" src="../../scans/p0458/i023.png" alt="原书行内记号" width="77" height="60" style="width:0.897em;height:auto;vertical-align:-0.233em"> 次。对于 <img class="inline-scan" src="../notation/p0458/m005.png" alt="原书行内记号" width="86" height="78" style="width:1.002em;height:auto;vertical-align:-0.214em"> 的每一部分，上述结论同样成立；因此 <img class="inline-scan" src="../notation/p0458/m006.png" alt="原书行内记号" width="86" height="78" style="width:1.002em;height:auto;vertical-align:-0.214em"> 被计算 <img class="inline-scan" src="../../scans/p0458/i025.png" alt="原书行内记号" width="77" height="58" style="width:0.897em;height:auto;vertical-align:-0.210em"> 次。所以沿整条曲线的积分等于 <img class="inline-scan" src="../notation/p0458/m007.png" alt="原书行内记号" width="157" height="87" style="width:1.829em;height:auto;vertical-align:-0.249em"> |面积 Rᵢ|，正是上面所说的结果（参见图 A.7）。该公式与我们对简单闭曲线所得到的结果一致，这一点从 <img class="inline-scan" src="../../scans/p0458/i028.png" alt="原书行内记号" width="50" height="59" style="width:0.583em;height:auto;vertical-align:-0.233em"> 对这类曲线的值的讨论中即可看出。

[![原书图文，第 433 页](../../scans/p0458/b006.png)](../../scans/p0458/b006.png)

为指标 <img class="inline-scan" src="../notation/p0458/m011.png" alt="原书行内记号" width="79" height="60" style="width:0.920em;height:auto;vertical-align:-0.248em"> 给出的定义有一个缺点，即它是相对于某个特定的坐标系来表述的。事实上，然而，可以证明，赋给区域 <img class="inline-scan" src="../../scans/p0458/i030.png" alt="原书行内记号" width="85" height="76" style="width:0.990em;height:auto;vertical-align:-0.221em"> 的 <img class="inline-scan" src="../../scans/p0458/i029.png" alt="原书行内记号" width="78" height="58" style="width:0.909em;height:auto;vertical-align:-0.210em"> 的值与坐标系无关，而仅依赖于曲线。这一点可以很容易地通过将 <img class="inline-scan" src="../../scans/p0458/i031.png" alt="原书行内记号" width="76" height="59" style="width:0.885em;height:auto;vertical-align:-0.233em"> 等同于曲线上一点在 <img class="inline-scan" src="../../scans/p0458/i033.png" alt="原书行内记号" width="24" height="49" style="width:0.280em;height:auto;vertical-align:0.012em"> 从 <img class="inline-scan" src="../notation/p0458/m012.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.015em"> 增加到 <img class="inline-scan" src="../notation/p0458/m013.png" alt="原书行内记号" width="46" height="84" style="width:0.536em;height:auto;vertical-align:-0.237em"> 期间绕定点 <img class="inline-scan" src="../notation/p0458/m014.png" alt="原书行内记号" width="86" height="77" style="width:1.002em;height:auto;vertical-align:-0.202em">（属于 <img class="inline-scan" src="../notation/p0458/m015.png" alt="原书行内记号" width="86" height="77" style="width:1.002em;height:auto;vertical-align:-0.214em">）旋转的总次数 <img class="inline-scan" src="../../scans/p0458/i032.png" alt="原书行内记号" width="60" height="56" style="width:0.699em;height:auto;vertical-align:-0.210em"> 来理解，即 <img class="inline-scan" src="../../scans/p0458/i036.png" alt="原书行内记号" width="56" height="61" style="width:0.652em;height:auto;vertical-align:0.000em"> 绕 <img class="inline-scan" src="../../scans/p0458/i037.png" alt="原书行内记号" width="100" height="77" style="width:1.165em;height:auto;vertical-align:-0.186em"> 旋转的圈数。我们将证明恒等式

[![原书图文，第 433 页](../../scans/p0458/b007.png)](../../scans/p0458/b007.png)

设 <img class="inline-scan" src="../notation/p0458/m016.png" alt="原书行内记号" width="75" height="60" style="width:0.862em;height:auto;vertical-align:-0.176em"> 与 <img class="inline-scan" src="../notation/p0458/m017.png" alt="原书行内记号" width="82" height="56" style="width:0.943em;height:auto;vertical-align:-0.153em">。给定 <img class="inline-scan" src="../notation/p0458/m018.png" alt="原书行内记号" width="59" height="62" style="width:0.687em;height:auto;vertical-align:-0.015em"> 由 <img class="inline-scan" src="../notation/p0458/m019.png" alt="原书行内记号" width="627" height="89" style="width:7.305em;height:auto;vertical-align:-0.179em"> 参数化，其中 <img class="inline-scan" src="../notation/p0458/m020.png" alt="原书行内记号" width="389" height="82" style="width:4.532em;height:auto;vertical-align:-0.179em">。设 <img class="inline-scan" src="../notation/p0458/m021.png" alt="原书行内记号" width="157" height="78" style="width:1.829em;height:auto;vertical-align:-0.214em">、<img class="inline-scan" src="../notation/p0458/m022.png" alt="原书行内记号" width="71" height="81" style="width:0.827em;height:auto;vertical-align:-0.237em"> 为一点，该点不在 <img class="inline-scan" src="../../scans/p0458/i039.png" alt="原书行内记号" width="72" height="60" style="width:0.839em;height:auto;vertical-align:0.012em"> 的支撑线上。

<a id="page-459"></a>

## 第 434 页

[原始扫描页](../../scans/p0459.png)

我们取 <img class="inline-scan" src="../../scans/p0459/i001.png" alt="原书行内记号" width="57" height="76" style="width:0.677em;height:auto;vertical-align:-0.202em"> 为极坐标系 <img class="inline-scan" src="../../scans/p0459/i002.png" alt="原书行内记号" width="123" height="78" style="width:1.461em;height:auto;vertical-align:-0.166em"> 的原点，其中

[![原书图文，第 434 页](../../scans/p0459/b001.png)](../../scans/p0459/b001.png)

极角 <img class="inline-scan" src="../../scans/p0459/i003.png" alt="原书行内记号" width="37" height="63" style="width:0.440em;height:auto;vertical-align:0.012em"> 仅在 <img class="inline-scan" src="../../scans/p0459/i004.png" alt="原书行内记号" width="121" height="74" style="width:1.438em;height:auto;vertical-align:-0.154em"> 的整数倍范围内确定；然而，<img class="inline-scan" src="../notation/p0459/m001.png" alt="原书行内记号" width="38" height="65" style="width:0.451em;height:auto;vertical-align:-0.005em"> 作为 <img class="inline-scan" src="../../scans/p0459/i006.png" alt="原书行内记号" width="25" height="51" style="width:0.297em;height:auto;vertical-align:0.000em"> 的函数，由其值 <img class="inline-scan" src="../../scans/p0459/i007.png" alt="原书行内记号" width="67" height="81" style="width:0.796em;height:auto;vertical-align:-0.190em"> 唯一确定。

[![原书图文，第 434 页](../../scans/p0459/b002.png)](../../scans/p0459/b002.png)

对于 <img class="inline-scan" src="../notation/p0459/expr-7db70702be0bd0.png" alt="原书行内公式" width="199" height="52" style="width:2.364em;height:auto;vertical-align:-0.017em">，若要求 <img class="inline-scan" src="../notation/p0459/expr-e31c18f45c69ac.png" alt="原书行内公式" width="288" height="82" style="width:3.422em;height:auto;vertical-align:-0.195em"> 沿曲线 <img class="inline-scan" src="../notation/p0459/expr-af16ebfa5b8326.png" alt="原书行内公式" width="77" height="63" style="width:0.915em;height:auto;vertical-align:-0.029em"> 随 <img class="inline-scan" src="../notation/p0459/expr-ca353af54b80be.png" alt="原书行内公式" width="27" height="54" style="width:0.321em;height:auto;vertical-align:-0.017em"> 连续变化，则在点 <img class="inline-scan" src="../notation/p0459/expr-2d19f15df0b630.png" alt="原书行内公式" width="196" height="84" style="width:2.329em;height:auto;vertical-align:-0.219em"> 处，角度 0 将具有一个值 <img class="inline-scan" src="../notation/p0459/expr-ad3afd6658280b.png" alt="原书行内公式" width="611" height="84" style="width:7.259em;height:auto;vertical-align:-0.207em">，其中 <img class="inline-scan" src="../notation/p0459/m002.png" alt="原书行内记号" width="38" height="42" style="width:0.451em;height:auto;vertical-align:-0.052em"> 为整数。数

[![原书图文，第 434 页](../../scans/p0459/b003.png)](../../scans/p0459/b003.png)

表示有向曲线 <img class="inline-scan" src="../notation/p0459/m003.png" alt="原书行内记号" width="61" height="63" style="width:0.725em;height:auto;vertical-align:-0.052em"> 绕转的次数

[![原书图文，第 434 页](../../scans/p0459/b004.png)](../../scans/p0459/b004.png)

曲线 <img class="inline-scan" src="../../scans/p0459/i010.png" alt="原书行内记号" width="57" height="61" style="width:0.677em;height:auto;vertical-align:-0.024em"> 穿过通过 <img class="inline-scan" src="../../scans/p0459/i011.png" alt="原书行内记号" width="57" height="77" style="width:0.677em;height:auto;vertical-align:-0.214em"> 的垂直半线的那些值

[![原书图文，第 434 页](../../scans/p0459/b005.png)](../../scans/p0459/b005.png)

对于 <img class="inline-scan" src="../notation/p0459/m004.png" alt="原书行内记号" width="25" height="51" style="width:0.297em;height:auto;vertical-align:-0.029em">，使得表达式 <img class="inline-scan" src="../notation/p0459/m005.png" alt="原书行内记号" width="634" height="85" style="width:7.533em;height:auto;vertical-align:-0.242em"> 取整数值 <img class="inline-scan" src="../notation/p0459/m006.png" alt="原书行内记号" width="62" height="45" style="width:0.737em;height:auto;vertical-align:-0.029em"> 的。固定 <img class="inline-scan" src="../notation/p0459/m007.png" alt="原书行内记号" width="42" height="43" style="width:0.499em;height:auto;vertical-align:-0.017em">，考虑参数区间内满足 <img class="inline-scan" src="../notation/p0459/m009.png" alt="原书行内记号" width="739" height="85" style="width:8.850em;height:auto;vertical-align:-0.220em"> 的 <img class="inline-scan" src="../notation/p0459/m008.png" alt="原书行内记号" width="268" height="65" style="width:3.184em;height:auto;vertical-align:-0.029em">。设 <img class="inline-scan" src="../notation/p0459/m010.png" alt="原书行内记号" width="79" height="63" style="width:0.946em;height:auto;vertical-align:-0.220em"> 和 <img class="inline-scan" src="../notation/p0459/m011.png" alt="原书行内记号" width="77" height="56" style="width:0.922em;height:auto;vertical-align:-0.220em"> 分别为满足 <img class="inline-scan" src="../notation/p0459/expr-d9712b488d358f.png" alt="原书行内公式" width="367" height="85" style="width:4.360em;height:auto;vertical-align:-0.219em"> 和 <img class="inline-scan" src="../notation/p0459/expr-5929593de27360.png" alt="原书行内公式" width="365" height="87" style="width:4.337em;height:auto;vertical-align:-0.231em"> 的 <img class="inline-scan" src="../notation/p0459/m012.png" alt="原书行内记号" width="271" height="66" style="width:3.246em;height:auto;vertical-align:-0.029em"> 的个数。显然，在点 <img class="inline-scan" src="../notation/p0459/m013.png" alt="原书行内记号" width="60" height="79" style="width:0.713em;height:auto;vertical-align:-0.207em"> 处的指标为

[![原书图文，第 434 页](../../scans/p0459/b006.png)](../../scans/p0459/b006.png)

另一方面，<img class="inline-scan" src="../notation/p0459/m014.png" alt="原书行内记号" width="282" height="62" style="width:3.351em;height:auto;vertical-align:-0.219em"> 只能取 <img class="inline-scan" src="../notation/p0459/m015.png" alt="原书行内记号" width="161" height="76" style="width:1.913em;height:auto;vertical-align:-0.159em"> <img class="inline-scan" src="../../scans/p0459/i013.png" alt="原书行内记号" width="132" height="73" style="width:1.568em;height:auto;vertical-align:-0.154em"> 中的某一个值；对于 <img class="inline-scan" src="../../scans/p0459/i014.png" alt="原书行内记号" width="119" height="80" style="width:1.414em;height:auto;vertical-align:-0.190em"> 的图像，其在 <img class="inline-scan" src="../../scans/p0459/i015.png" alt="原书行内记号" width="340" height="86" style="width:4.040em;height:auto;vertical-align:-0.261em"> 中必须穿过直线 <img class="inline-scan" src="../../scans/p0459/i016.png" alt="原书行内记号" width="134" height="63" style="width:1.592em;height:auto;vertical-align:0.024em">。

[![原书图文，第 434 页](../../scans/p0459/b007.png)](../../scans/p0459/b007.png)

<a class="formula-context" data-focus="0.00751,0.00000,0.15616,0.24824" href="../../scans/p0459/b007.png" aria-label="在原书图中定位此式">见原式</a> 交替地从上方或下方。实际上，若 <img class="inline-scan" src="../notation/p0459/expr-c261252959f17c.png" alt="原书行内公式" width="387" height="85" style="width:5.218em;height:auto;vertical-align:-0.248em"> 介于 <img class="inline-scan" src="../notation/p0459/expr-3efb0d97031489.png" alt="原书行内公式" width="138" height="82" style="width:1.861em;height:auto;vertical-align:-0.221em"> 与 <img class="inline-scan" src="../notation/p0459/expr-147cbd421d7256.png" alt="原书行内公式" width="139" height="84" style="width:1.874em;height:auto;vertical-align:-0.235em"> 之间，则 <a class="formula-context" data-focus="0.00937,0.27205,0.15713,0.49511" href="../../scans/p0459/b007.png" aria-label="在原书图中定位此式">见原式</a> 成立；若 <img class="inline-scan" src="../notation/p0459/m016.png" alt="原书行内记号" width="452" height="79" style="width:5.709em;height:auto;vertical-align:-0.220em"> 成立，则 <a class="formula-context" data-focus="0.23558,0.27205,0.41362,0.49511" href="../../scans/p0459/b007.png" aria-label="在原书图中定位此式">见原式</a> 成立。

因此，<a class="formula-context" data-focus="0.24529,0.74699,0.26517,1.00000" href="../../scans/p0459/b007.png" aria-label="在原书图中定位此式">见原式</a> 等于形式为 <img class="inline-scan" src="../notation/p0459/expr-4825c713c0fdae.png" alt="原书行内公式" width="380" height="86" style="width:4.515em;height:auto;vertical-align:-0.219em"> 且介于 <img class="inline-scan" src="../notation/p0459/m017.png" alt="原书行内记号" width="139" height="81" style="width:1.651em;height:auto;vertical-align:-0.219em"> 与 <img class="inline-scan" src="../notation/p0459/m018.png" alt="原书行内记号" width="138" height="84" style="width:1.640em;height:auto;vertical-align:-0.243em"> 之间（取 <img class="inline-scan" src="../notation/p0459/m019.png" alt="原书行内记号" width="439" height="83" style="width:5.516em;height:auto;vertical-align:-0.244em"> 的符号）的整数 <img class="inline-scan" src="../../scans/p0459/i017.png" alt="原书行内记号" width="40" height="42" style="width:0.475em;height:auto;vertical-align:-0.036em"> 的个数，即 <img class="inline-scan" src="../notation/p0459/m020.png" alt="原书行内记号" width="51" height="61" style="width:0.641em;height:auto;vertical-align:-0.269em"> 等于 <img class="inline-scan" src="../notation/p0459/m021.png" alt="原书行内记号" width="55" height="42" style="width:0.691em;height:auto;vertical-align:-0.005em">。由于 <img class="inline-scan" src="../notation/p0459/expr-f5c6fdb6d2900d.png" alt="原书行内公式" width="1064" height="87" style="width:12.642em;height:auto;vertical-align:-0.254em">，我们有

[![原书图文，第 434 页](../../scans/p0459/b008.png)](../../scans/p0459/b008.png)

由此得到关于点 <img class="inline-scan" src="../../scans/p0459/i021.png" alt="原书行内记号" width="183" height="81" style="width:2.174em;height:auto;vertical-align:-0.214em"> 的有向闭曲线 <img class="inline-scan" src="../../scans/p0459/i020.png" alt="原书行内记号" width="57" height="61" style="width:0.677em;height:auto;vertical-align:0.012em"> 的指标 <img class="inline-scan" src="../../scans/p0459/i019.png" alt="原书行内记号" width="50" height="58" style="width:0.594em;height:auto;vertical-align:-0.214em"> 的积分表示式

[![原书图文，第 434 页](../../scans/p0459/b009.png)](../../scans/p0459/b009.png)

<a id="page-460"></a>

## 第 435 页

[原始扫描页](../../scans/p0460.png)

可以简单地写成（参见 [第 367 页](chapter-04.md#page-392)），无需显式地引用参数 <img class="inline-scan" src="../notation/p0460/m002.png" alt="原书行内记号" width="26" height="52" style="width:0.325em;height:auto;vertical-align:-0.018em">：

[![原书图文，第 435 页](../../scans/p0460/b001.png)](../../scans/p0460/b001.png)

这些结果的一个显著特征是：描述点 <img class="inline-scan" src="../../scans/p0460/i003.png" alt="原书行内记号" width="56" height="75" style="width:0.700em;height:auto;vertical-align:-0.200em"> 与曲线 <img class="inline-scan" src="../../scans/p0460/i004.png" alt="原书行内记号" width="57" height="60" style="width:0.713em;height:auto;vertical-align:0.013em"> 之间拓扑关系的整数 <img class="inline-scan" src="../notation/p0460/m003.png" alt="原书行内记号" width="52" height="60" style="width:0.650em;height:auto;vertical-align:-0.254em"> 或 <img class="inline-scan" src="../notation/p0460/m004.png" alt="原书行内记号" width="36" height="43" style="width:0.450em;height:auto;vertical-align:-0.029em">，可以通过对 <img class="inline-scan" src="../notation/p0460/m005.png" alt="原书行内记号" width="76" height="76" style="width:0.948em;height:auto;vertical-align:-0.191em"> 的参数表示式求积分而解析地确定。

### 习题 {#chapter-04-s13}

[![习题](../../scans/p0460/b002.png)](../../scans/p0460/b002.png)

[![原书图文，第 435 页](../../scans/p0460/b003.png)](../../scans/p0460/b003.png)

第 <img class="inline-scan" src="../notation/p0460/m006.png" alt="原书行内记号" width="150" height="70" style="width:1.875em;height:auto;vertical-align:-0.167em"> 节，第 <img class="inline-scan" src="../notation/p0460/m007.png" alt="原书行内记号" width="110" height="59" style="width:1.375em;height:auto;vertical-align:-0.042em"> <img class="inline-scan" src="../../scans/p0460/i007.png" alt="原书行内记号" width="55" height="56" style="width:0.688em;height:auto;vertical-align:-0.013em"> 页，绘制 <img class="inline-scan" src="../../scans/p0460/i008.png" alt="原书行内记号" width="225" height="55" style="width:2.813em;height:auto;vertical-align:-0.013em">（星形线）的隐式曲线，并求其非参数方程。

[![原书图文，第 435 页](../../scans/p0460/b004.png)](../../scans/p0460/b004.png)

2. 证明：若 <img class="inline-scan" src="../notation/p0460/expr-5a2cda11081690.png" alt="原书行内公式" width="98" height="75" style="width:1.225em;height:auto;vertical-align:-0.205em"> 为有理数，则当动圆旋转整数圈时，一般内摆线是封闭的；而当 <img class="inline-scan" src="../notation/p0460/expr-13db3b82b06f2c.png" alt="原书行内公式" width="97" height="76" style="width:1.213em;height:auto;vertical-align:-0.205em"> 为无理数时，该曲线与固定圆的圆周有无穷多个交点，且不会封闭。

<img class="inline-scan" src="../../scans/p0460/i009.png" alt="原书行内记号" width="58" height="56" style="width:0.725em;height:auto;vertical-align:-0.013em"> 推导参数表示式

[![原书图文，第 435 页](../../scans/p0460/b005.png)](../../scans/p0460/b005.png)

对于普通摆线，即半径为 <img class="inline-scan" src="../notation/p0460/expr-3de53f1ee463af.png" alt="原书行内公式" width="41" height="40" style="width:0.513em;height:auto;vertical-align:-0.018em"> 的圆盘沿直线滚动时，其上附有点 <img class="inline-scan" src="../notation/p0460/expr-eda5bede02e06a.png" alt="原书行内公式" width="54" height="56" style="width:0.675em;height:auto;vertical-align:-0.043em"> 的轨迹，该点 <img class="inline-scan" src="../notation/p0460/expr-c112bac3c557d0.png" alt="原书行内公式" width="55" height="56" style="width:0.688em;height:auto;vertical-align:-0.030em"> 距圆盘中心的距离为 <img class="inline-scan" src="../notation/p0460/expr-ee554a19b33a7d.png" alt="原书行内公式" width="39" height="59" style="width:0.488em;height:auto;vertical-align:-0.043em">（见图。<img class="inline-scan" src="../../scans/p0460/i010.png" alt="原书行内记号" width="139" height="69" style="width:1.738em;height:auto;vertical-align:-0.188em"> <img class="inline-scan" src="../../scans/p0460/i011.png" alt="原书行内记号" width="59" height="55" style="width:0.738em;height:auto;vertical-align:0.000em"> 求曲线 <img class="inline-scan" src="../../scans/p0460/i012.png" alt="原书行内记号" width="513" height="73" style="width:6.413em;height:auto;vertical-align:-0.163em">（笛卡尔叶形线）的参数方程，取参数 <img class="inline-scan" src="../../scans/p0460/i014.png" alt="原书行内记号" width="25" height="47" style="width:0.313em;height:auto;vertical-align:-0.038em"> 为从原点指向点 <img class="inline-scan" src="../../scans/p0460/i016.png" alt="原书行内记号" width="185" height="70" style="width:2.313em;height:auto;vertical-align:-0.188em"> 的射线与 <i>x</i> 轴之间夹角的正切值。

[![原书图文，第 435 页](../../scans/p0460/b006.png)](../../scans/p0460/b006.png)

第 <img class="inline-scan" src="../notation/p0460/m008.png" alt="原书行内记号" width="149" height="69" style="width:1.863em;height:auto;vertical-align:-0.168em"> 节，第 <img class="inline-scan" src="../notation/p0460/m009.png" alt="原书行内记号" width="108" height="58" style="width:1.350em;height:auto;vertical-align:-0.043em"> <img class="inline-scan" src="../../scans/p0460/i017.png" alt="原书行内记号" width="55" height="55" style="width:0.688em;height:auto;vertical-align:0.000em"> 页：两条曲线在交点处的夹角 <img class="inline-scan" src="../../scans/p0460/i018.png" alt="原书行内记号" width="36" height="34" style="width:0.450em;height:auto;vertical-align:0.025em"> 定义为

[![原书图文，第 435 页](../../scans/p0460/b007.png)](../../scans/p0460/b007.png)

即为它们在相应点处切线之间的夹角。求一个公式，用曲线的参数表示法来表示 <img class="inline-scan" src="../notation/p0460/expr-aa1ea17d97c5db.png" alt="原书行内公式" width="171" height="44" style="width:2.138em;height:auto;vertical-align:-0.005em">。

<img class="inline-scan" src="../notation/p0460/m010.png" alt="原书行内记号" width="60" height="58" style="width:0.750em;height:auto;vertical-align:-0.018em"> 设 <img class="inline-scan" src="../notation/p0460/m011.png" alt="原书行内记号" width="271" height="81" style="width:3.388em;height:auto;vertical-align:-0.280em"> 与 <img class="inline-scan" src="../notation/p0460/m012.png" alt="原书行内记号" width="129" height="53" style="width:1.613em;height:auto;vertical-align:-0.168em"> 成立。推导关于参数 <img class="inline-scan" src="../../scans/p0460/i022.png" alt="原书行内记号" width="39" height="47" style="width:0.488em;height:auto;vertical-align:-0.025em"> <img class="inline-scan" src="../../scans/p0460/i023.png" alt="原书行内记号" width="57" height="55" style="width:0.713em;height:auto;vertical-align:0.013em"> 的导数表示 <img class="inline-scan" src="../notation/p0460/m013.png" alt="原书行内记号" width="239" height="78" style="width:2.988em;height:auto;vertical-align:-0.218em"> 和 <img class="inline-scan" src="../notation/p0460/m014.png" alt="原书行内记号" width="237" height="77" style="width:2.963em;height:auto;vertical-align:-0.205em"> 的公式。求两条曲线 <img class="inline-scan" src="../notation/p0460/m015.png" alt="原书行内记号" width="272" height="82" style="width:3.400em;height:auto;vertical-align:-0.318em"> 和 <img class="inline-scan" src="../../scans/p0460/i026.png" alt="原书行内记号" width="273" height="78" style="width:3.413em;height:auto;vertical-align:-0.250em"> 在极坐标系中夹角 <img class="inline-scan" src="../../scans/p0460/i024.png" alt="原书行内记号" width="36" height="33" style="width:0.450em;height:auto;vertical-align:0.025em"> 的公式。

<img class="inline-scan" src="../../scans/p0460/i027.png" alt="原书行内记号" width="58" height="55" style="width:0.725em;height:auto;vertical-align:0.013em"> 求那些处处与过原点的直线成相同角度的曲线方程 <img class="inline-scan" src="../../scans/p0460/i028.png" alt="原书行内记号" width="55" height="38" style="width:0.688em;height:auto;vertical-align:-0.038em">

[![原书图文，第 435 页](../../scans/p0460/b008.png)](../../scans/p0460/b008.png)

5.证明：若 <img class="inline-scan" src="../notation/p0460/expr-33aa584cc2f56e.png" alt="原书行内公式" width="270" height="82" style="width:3.375em;height:auto;vertical-align:-0.304em"> 与 <a class="formula-context" data-focus="0.38641,0.02408,0.43576,0.51892" href="../../scans/p0460/b008.png" aria-label="在原书图中定位此式">见原式</a> 在闭区间 <img class="inline-scan" src="../notation/p0460/expr-dbbf83484806e0.png" alt="原书行内公式" width="162" height="71" style="width:2.025em;height:auto;vertical-align:-0.167em"> 上连续，且在开区间 <img class="inline-scan" src="../notation/p0460/expr-9571f7fd012eaa.png" alt="原书行内公式" width="167" height="71" style="width:2.088em;height:auto;vertical-align:-0.192em"> 上可导，且满足 <img class="inline-scan" src="../notation/p0460/expr-4d1aeee465ce2c.png" alt="原书行内公式" width="462" height="76" style="width:5.775em;height:auto;vertical-align:-0.192em">，则

<a id="page-461"></a>

## 第 436 页

[原始扫描页](../../scans/p0461.png)

在开区间 <img class="inline-scan" src="../notation/p0461/m001.png" alt="原书行内记号" width="101" height="42" style="width:1.332em;height:auto;vertical-align:-0.017em"> 中至少存在一个点。

[![原书图文，第 436 页](../../scans/p0461/b001.png)](../../scans/p0461/b001.png)

其中切线与连接端点的弦平行。

<img class="inline-scan" src="../notation/p0461/m002.png" alt="原书行内记号" width="57" height="57" style="width:0.752em;height:auto;vertical-align:-0.070em"> 设 <img class="inline-scan" src="../notation/p0461/m003.png" alt="原书行内记号" width="54" height="56" style="width:0.712em;height:auto;vertical-align:-0.057em"> 为圆上的一点，该圆沿给定直线滚动时，此点描绘出一条摆线。设 <img class="inline-scan" src="../../scans/p0461/i002.png" alt="原书行内记号" width="54" height="65" style="width:0.712em;height:auto;vertical-align:-0.171em"> 为圆与直线的切点。证明：在任意时刻，摆线在 <img class="inline-scan" src="../../scans/p0461/i003.png" alt="原书行内记号" width="53" height="53" style="width:0.699em;height:auto;vertical-align:0.000em"> 处的法线通过 <img class="inline-scan" src="../../scans/p0461/i004.png" alt="原书行内记号" width="72" height="66" style="width:0.949em;height:auto;vertical-align:-0.145em">。类似地，在 <img class="inline-scan" src="../../scans/p0461/i005.png" alt="原书行内记号" width="89" height="55" style="width:1.174em;height:auto;vertical-align:-0.013em"> <img class="inline-scan" src="../../scans/p0461/i006.png" alt="原书行内记号" width="56" height="55" style="width:0.738em;height:auto;vertical-align:-0.040em"> 处的切线具有何种性质？证明：切线到星形线的线段长度为 。

[![原书图文，第 436 页](../../scans/p0461/b002.png)](../../scans/p0461/b002.png)

被坐标轴截断的部分面积是常数。

<img class="inline-scan" src="../../scans/p0461/i007.png" alt="原书行内记号" width="89" height="56" style="width:1.174em;height:auto;vertical-align:-0.040em"> 证明椭圆族和双曲线族，<img class="inline-scan" src="../../scans/p0461/i008.png" alt="原书行内记号" width="394" height="69" style="width:5.196em;height:auto;vertical-align:-0.171em">

[![原书图文，第 436 页](../../scans/p0461/b003.png)](../../scans/p0461/b003.png)

它们是共焦的（即具有相同的焦点），并且相互正交相交。

<img class="inline-scan" src="../../scans/p0461/i010.png" alt="原书行内记号" width="183" height="68" style="width:2.413em;height:auto;vertical-align:-0.198em"> 证明：对于椭圆，从两个焦点到曲线上某点的两条射线，其夹角被该点处的法线平分。

[![原书图文，第 436 页](../../scans/p0461/b004.png)](../../scans/p0461/b004.png)

<a class="formula-context" data-focus="0.03707,0.00000,0.07070,0.36145" href="../../scans/p0461/b004.png" aria-label="在原书图中定位此式">见原式</a> 证明对于双曲线，切线平分该角。第 <img class="inline-scan" src="../notation/p0461/m004.png" alt="原书行内记号" width="142" height="69" style="width:1.873em;height:auto;vertical-align:-0.176em"> 节第 <img class="inline-scan" src="../notation/p0461/m005.png" alt="原书行内记号" width="109" height="58" style="width:1.437em;height:auto;vertical-align:-0.044em"> <img class="inline-scan" src="../../scans/p0461/i011.png" alt="原书行内记号" width="51" height="55" style="width:0.673em;height:auto;vertical-align:-0.040em"> 页。证明由方程定义的曲线

[![原书图文，第 436 页](../../scans/p0461/b005.png)](../../scans/p0461/b005.png)

具有有限长度，但由……定义的连续曲线

[![原书图文，第 436 页](../../scans/p0461/b006.png)](../../scans/p0461/b006.png)

不可求长。

<img class="inline-scan" src="../notation/p0461/m006.png" alt="原书行内记号" width="57" height="57" style="width:0.752em;height:auto;vertical-align:-0.032em"> 证明：若函数 <img class="inline-scan" src="../notation/p0461/m007.png" alt="原书行内记号" width="54" height="80" style="width:0.712em;height:auto;vertical-align:-0.322em"> 在闭区间 <img class="inline-scan" src="../notation/p0461/m008.png" alt="原书行内记号" width="181" height="69" style="width:2.387em;height:auto;vertical-align:-0.164em"> 上有定义且单调，则由 <img class="inline-scan" src="../../scans/p0461/i018.png" alt="原书行内记号" width="98" height="39" style="width:1.292em;height:auto;vertical-align:0.000em"> 定义的

[![原书图文，第 436 页](../../scans/p0461/b007.png)](../../scans/p0461/b007.png)

是可求长的。

[![原书图文，第 436 页](../../scans/p0461/b008.png)](../../scans/p0461/b008.png)

第 <img class="inline-scan" src="../notation/p0461/m009.png" alt="原书行内记号" width="154" height="80" style="width:2.031em;height:auto;vertical-align:-0.294em"> 节，第 <img class="inline-scan" src="../notation/p0461/m010.png" alt="原书行内记号" width="111" height="58" style="width:1.464em;height:auto;vertical-align:-0.004em"> <img class="inline-scan" src="../../scans/p0461/i019.png" alt="原书行内记号" width="51" height="55" style="width:0.675em;height:auto;vertical-align:-0.013em"> 页：第二类椭圆积分的形式为

[![原书图文，第 436 页](../../scans/p0461/b009.png)](../../scans/p0461/b009.png)

<a id="page-462"></a>

## 第 437 页

[原始扫描页](../../scans/p0462.png)

<img class="inline-scan" src="../../scans/p0462/i001.png" alt="原书行内记号" width="88" height="69" style="width:1.135em;height:auto;vertical-align:-0.181em"> 证明椭圆 <img class="inline-scan" src="../../scans/p0462/i002.png" alt="原书行内记号" width="100" height="40" style="width:1.290em;height:auto;vertical-align:-0.026em"> 的弧长 <img class="inline-scan" src="../notation/p0462/m001.png" alt="原书行内记号" width="796" height="70" style="width:10.271em;height:auto;vertical-align:-0.186em"> 可以用第二类椭圆积分表示。

<img class="inline-scan" src="../../scans/p0462/i004.png" alt="原书行内记号" width="86" height="68" style="width:1.110em;height:auto;vertical-align:-0.181em"> 对摆线也作同样的处理。

[![原书图文，第 437 页](../../scans/p0462/b001.png)](../../scans/p0462/b001.png)

<img class="inline-scan" src="../../scans/p0462/i005.png" alt="原书行内记号" width="116" height="69" style="width:1.497em;height:auto;vertical-align:-0.168em"> 证明双曲线的 <img class="inline-scan" src="../../scans/p0462/i006.png" alt="原书行内记号" width="100" height="40" style="width:1.290em;height:auto;vertical-align:-0.013em"> 弧长可以用第一类和第二类椭圆积分表示。

[![原书图文，第 437 页](../../scans/p0462/b002.png)](../../scans/p0462/b002.png)

第 <img class="inline-scan" src="../notation/p0462/m002.png" alt="原书行内记号" width="158" height="68" style="width:2.039em;height:auto;vertical-align:-0.159em"> 节，第 <img class="inline-scan" src="../notation/p0462/m003.png" alt="原书行内记号" width="114" height="58" style="width:1.471em;height:auto;vertical-align:-0.030em"> <img class="inline-scan" src="../notation/p0462/m004.png" alt="原书行内记号" width="55" height="56" style="width:0.710em;height:auto;vertical-align:-0.044em"> 页。设 <img class="inline-scan" src="../notation/p0462/m005.png" alt="原书行内记号" width="54" height="56" style="width:0.697em;height:auto;vertical-align:-0.031em"> 为生成摆线的滚动圆上的一点，设 <img class="inline-scan" src="../../scans/p0462/i008.png" alt="原书行内记号" width="53" height="67" style="width:0.684em;height:auto;vertical-align:-0.155em"> 为该圆在任一时刻的最低点。证明 <img class="inline-scan" src="../../scans/p0462/i009.png" alt="原书行内记号" width="54" height="67" style="width:0.697em;height:auto;vertical-align:-0.168em"> 平分连接 <img class="inline-scan" src="../../scans/p0462/i010.png" alt="原书行内记号" width="52" height="53" style="width:0.671em;height:auto;vertical-align:0.000em"> 与密切圆圆心的线段。

[![原书图文，第 437 页](../../scans/p0462/b003.png)](../../scans/p0462/b003.png)

摆线在 <img class="inline-scan" src="../notation/p0462/expr-97de47b9a15fa0.png" alt="原书行内公式" width="67" height="55" style="width:0.860em;height:auto;vertical-align:-0.018em"> <img class="inline-scan" src="../notation/p0462/m006.png" alt="原书行内记号" width="58" height="56" style="width:0.748em;height:auto;vertical-align:-0.031em"> 处，求 <img class="inline-scan" src="../notation/p0462/m007.png" alt="原书行内记号" width="220" height="75" style="width:2.839em;height:auto;vertical-align:-0.186em"> 的曲率中心；当 <img class="inline-scan" src="../notation/p0462/m008.png" alt="原书行内记号" width="213" height="58" style="width:2.748em;height:auto;vertical-align:-0.031em"> 时，确定法线交点；当 <img class="inline-scan" src="../../scans/p0462/i011.png" alt="原书行内记号" width="193" height="54" style="width:2.490em;height:auto;vertical-align:-0.013em"> 和 <img class="inline-scan" src="../notation/p0462/m009.png" alt="原书行内记号" width="130" height="36" style="width:1.677em;height:auto;vertical-align:0.021em"> 时。计算交点到曲率中心的距离。建议曲率中心的另一种定义。证明这一定义与文中给出的定义是等价的。

<img class="inline-scan" src="../../scans/p0462/i013.png" alt="原书行内记号" width="57" height="55" style="width:0.735em;height:auto;vertical-align:-0.013em"> 考虑这样一个问题：密切圆是否在接触点处穿过曲线。

[![原书图文，第 437 页](../../scans/p0462/b004.png)](../../scans/p0462/b004.png)

<img class="inline-scan" src="../../scans/p0462/i014.png" alt="原书行内记号" width="89" height="57" style="width:1.148em;height:auto;vertical-align:-0.052em"> 证明曲线 <img class="inline-scan" src="../../scans/p0462/i016.png" alt="原书行内记号" width="54" height="55" style="width:0.697em;height:auto;vertical-align:-0.026em"> 上一点 <img class="inline-scan" src="../../scans/p0462/i015.png" alt="原书行内记号" width="52" height="53" style="width:0.671em;height:auto;vertical-align:-0.013em"> 的曲率圆是当 <img class="inline-scan" src="../notation/p0462/m011.png" alt="原书行内记号" width="77" height="72" style="width:0.994em;height:auto;vertical-align:-0.212em"> 和 <img class="inline-scan" src="../notation/p0462/m012.png" alt="原书行内记号" width="77" height="72" style="width:0.994em;height:auto;vertical-align:-0.212em"> 趋于 <img class="inline-scan" src="../../scans/p0462/i018.png" alt="原书行内记号" width="67" height="55" style="width:0.865em;height:auto;vertical-align:0.000em"> <img class="inline-scan" src="../notation/p0462/m013.png" alt="原书行内记号" width="58" height="57" style="width:0.748em;height:auto;vertical-align:-0.044em"> 时，通过三点 <img class="inline-scan" src="../notation/p0462/m010.png" alt="原书行内记号" width="285" height="73" style="width:3.677em;height:auto;vertical-align:-0.225em"> 的圆的极限。设 <img class="inline-scan" src="../notation/p0462/m014.png" alt="原书行内记号" width="271" height="81" style="width:3.497em;height:auto;vertical-align:-0.315em"> 为曲线在极坐标系下的方程。证明曲率由公式给出

[![原书图文，第 437 页](../../scans/p0462/b005.png)](../../scans/p0462/b005.png)

其中 6. 截线长等于 <img class="inline-scan" src="../notation/p0462/expr-e0dd90c5ea0261.png" alt="原书行内公式" width="22" height="57" style="width:0.284em;height:auto;vertical-align:-0.043em"> 的曲线称为曳物线，该截线长是指从切点（或接触点）到 <i>y</i> 轴之间的切线段长度。

求其方程。证明曲线上每一点的曲率半径与该点截至 <i>y</i> 轴之间的法线长度成反比。计算 <img class="inline-scan" src="../../scans/p0462/i024.png" alt="原书行内记号" width="99" height="40" style="width:1.277em;height:auto;vertical-align:0.000em"> 的弧长，并求出以 <img class="inline-scan" src="../../scans/p0462/i025.png" alt="原书行内记号" width="117" height="41" style="width:1.510em;height:auto;vertical-align:0.000em"> 的弧长为参数的参数方程。

[![原书图文，第 437 页](../../scans/p0462/b006.png)](../../scans/p0462/b006.png)

7. 设 <img class="inline-scan" src="../notation/p0462/expr-0528a58342f23b.png" alt="原书行内公式" width="576" height="71" style="width:7.432em;height:auto;vertical-align:-0.199em"> 为一条闭曲线。在曲线法线上截取一段长度恒为 <img class="inline-scan" src="../notation/p0462/expr-6fc2b7fb2d6f1b.png" alt="原书行内公式" width="49" height="61" style="width:0.632em;height:auto;vertical-align:-0.302em"> 的线段。该线段的端点描绘出一条曲线，称为原曲线的平行曲线。求该平行曲线的面积、弧长 <img class="inline-scan" src="../../scans/p0462/i026.png" alt="原书行内记号" width="118" height="51" style="width:1.523em;height:auto;vertical-align:-0.155em"> 及曲率半径。

<img class="inline-scan" src="../../scans/p0462/i027.png" alt="原书行内记号" width="55" height="55" style="width:0.710em;height:auto;vertical-align:-0.039em"> 证明：曲率为固定常数 <img class="inline-scan" src="../notation/p0462/m015.png" alt="原书行内记号" width="43" height="59" style="width:0.555em;height:auto;vertical-align:-0.031em"> 的曲线仅半径为 <img class="inline-scan" src="../notation/p0462/m016.png" alt="原书行内记号" width="115" height="74" style="width:1.484em;height:auto;vertical-align:-0.186em"> <img class="inline-scan" src="../../scans/p0462/i030.png" alt="原书行内记号" width="92" height="57" style="width:1.187em;height:auto;vertical-align:-0.039em"> 的圆。如果一条曲线的曲率在<img class="inline-scan" src="../../scans/p0462/i031.png" alt="原书行内记号" width="277" height="78" style="width:3.574em;height:auto;vertical-align:-0.271em">是单调函数

[![原书图文，第 437 页](../../scans/p0462/b007.png)](../../scans/p0462/b007.png)

弧长 <img class="inline-scan" src="../notation/p0462/expr-eabc4a636773b9.png" alt="原书行内公式" width="120" height="52" style="width:1.548em;height:auto;vertical-align:-0.185em"> 证明该曲线不是闭合的且没有自交点。

<a id="page-463"></a>

## 第 438 页

[原始扫描页](../../scans/p0463.png)

[![原书图文，第 438 页](../../scans/p0463/b001.png)](../../scans/p0463/b001.png)

第 <img class="inline-scan" src="../notation/p0463/m001.png" alt="原书行内记号" width="140" height="70" style="width:1.806em;height:auto;vertical-align:-0.172em"> 节，第 <img class="inline-scan" src="../notation/p0463/m002.png" alt="原书行内记号" width="113" height="57" style="width:1.458em;height:auto;vertical-align:-0.017em"> <img class="inline-scan" src="../notation/p0463/m003.png" alt="原书行内记号" width="57" height="58" style="width:0.735em;height:auto;vertical-align:-0.057em"> 页。证明曲线曲率的表达式 <img class="inline-scan" src="../notation/p0463/m004.png" alt="原书行内记号" width="440" height="71" style="width:5.677em;height:auto;vertical-align:-0.199em"> 在坐标旋转下保持不变，且在由参数变换给出时亦保持不变。

[![原书图文，第 438 页](../../scans/p0463/b002.png)](../../scans/p0463/b002.png)

第 <img class="inline-scan" src="../notation/p0463/m005.png" alt="原书行内记号" width="160" height="69" style="width:2.065em;height:auto;vertical-align:-0.160em"> 节，第 <img class="inline-scan" src="../notation/p0463/m006.png" alt="原书行内记号" width="113" height="58" style="width:1.458em;height:auto;vertical-align:-0.018em"> <img class="inline-scan" src="../../scans/p0463/i005.png" alt="原书行内记号" width="54" height="56" style="width:0.697em;height:auto;vertical-align:-0.039em"> 页。证明：若加速度始终垂直于速度，则速率恒定。

<img class="inline-scan" src="../../scans/p0463/i006.png" alt="原书行内记号" width="57" height="54" style="width:0.735em;height:auto;vertical-align:-0.013em"> 若将速度向量视为位置向量，则其轨迹形成一条称为示功图的曲线。试判断：一个沿闭合曲线运动的粒子，是否可能具有直线作为其示功图。

<img class="inline-scan" src="../../scans/p0463/i007.png" alt="原书行内记号" width="56" height="55" style="width:0.723em;height:auto;vertical-align:-0.039em"> 假设滚动的圆以恒定速度运动，求产生摆线的点 <img class="inline-scan" src="../../scans/p0463/i008.png" alt="原书行内记号" width="52" height="54" style="width:0.671em;height:auto;vertical-align:0.000em"> 的速度和加速度。

<img class="inline-scan" src="../notation/p0463/m007.png" alt="原书行内记号" width="60" height="57" style="width:0.774em;height:auto;vertical-align:-0.056em"> 设 <img class="inline-scan" src="../notation/p0463/m008.png" alt="原书行内记号" width="53" height="56" style="width:0.684em;height:auto;vertical-align:-0.043em"> 为平面的一个定点，并假设加速度

[![原书图文，第 438 页](../../scans/p0463/b004.png)](../../scans/p0463/b004.png)

动点 <img class="inline-scan" src="../notation/p0463/expr-0620a4c1369f19.png" alt="原书行内公式" width="54" height="55" style="width:0.697em;height:auto;vertical-align:-0.018em"> 的矢量始终指向 <img class="inline-scan" src="../notation/p0463/expr-bc1fcc46b78875.png" alt="原书行内公式" width="52" height="55" style="width:0.671em;height:auto;vertical-align:-0.031em">，且与 <img class="inline-scan" src="../notation/p0463/expr-1adc30c4719d3f.png" alt="原书行内公式" width="250" height="78" style="width:3.226em;height:auto;vertical-align:-0.224em"> 成正比。证明：速度曲线 <img class="inline-scan" src="../notation/p0463/expr-6a4b736ad10906.png" alt="原书行内公式" width="101" height="71" style="width:1.303em;height:auto;vertical-align:-0.172em">（习题 2）是一个圆。

<img class="inline-scan" src="../notation/p0463/m009.png" alt="原书行内记号" width="60" height="57" style="width:0.774em;height:auto;vertical-align:-0.044em"> 设 <img class="inline-scan" src="../notation/p0463/m010.png" alt="原书行内记号" width="53" height="55" style="width:0.684em;height:auto;vertical-align:-0.018em"> 为圆上的一个定点。设 <img class="inline-scan" src="../../scans/p0463/i011.png" alt="原书行内记号" width="52" height="53" style="width:0.671em;height:auto;vertical-align:0.000em"> 为圆上运动的点

[![原书图文，第 438 页](../../scans/p0463/b005.png)](../../scans/p0463/b005.png)

因此，加速度向量指向 <img class="inline-scan" src="../notation/p0463/expr-6cbfa42feff032.png" alt="原书行内公式" width="72" height="56" style="width:0.929em;height:auto;vertical-align:-0.044em">。证明加速度与 <img class="inline-scan" src="../notation/p0463/m011.png" alt="原书行内记号" width="232" height="78" style="width:2.994em;height:auto;vertical-align:-0.238em"> 成正比。4.5 节，第 402 页 1.一个质点沿直线运动，受到一个阻力作用，该阻力产生的减速度为 <img class="inline-scan" src="../notation/p0463/expr-aba720fe6ec66c.png" alt="原书行内公式" width="125" height="74" style="width:1.613em;height:auto;vertical-align:-0.199em">，其中 <img class="inline-scan" src="../notation/p0463/expr-83efba9839acc5.png" alt="原书行内公式" width="38" height="39" style="width:0.490em;height:auto;vertical-align:-0.031em"> 为速度，<img class="inline-scan" src="../notation/p0463/expr-cda35c6b831928.png" alt="原书行内公式" width="43" height="59" style="width:0.555em;height:auto;vertical-align:-0.057em"> 为常数。求速度 <img class="inline-scan" src="../../scans/p0463/i012.png" alt="原书行内记号" width="86" height="69" style="width:1.110em;height:auto;vertical-align:-0.168em"> 和时间 <img class="inline-scan" src="../../scans/p0463/i013.png" alt="原书行内记号" width="74" height="69" style="width:0.955em;height:auto;vertical-align:-0.168em"> 的表达式，以 <img class="inline-scan" src="../../scans/p0463/i014.png" alt="原书行内记号" width="47" height="49" style="width:0.606em;height:auto;vertical-align:-0.168em"> 距初始位置的距离和 <img class="inline-scan" src="../../scans/p0463/i015.png" alt="原书行内记号" width="76" height="54" style="width:0.981em;height:auto;vertical-align:-0.232em"> 初速度表示。

<img class="inline-scan" src="../../scans/p0463/i016.png" alt="原书行内记号" width="56" height="55" style="width:0.723em;height:auto;vertical-align:-0.013em"> 一个质量为单位的质点沿 <i>x</i> 轴运动，并受到一个

[![原书图文，第 438 页](../../scans/p0463/b006.png)](../../scans/p0463/b006.png)

<img class="inline-scan" src="../../scans/p0463/i018.png" alt="原书行内记号" width="88" height="69" style="width:1.135em;height:auto;vertical-align:-0.168em"> 若在某时刻 <img class="inline-scan" src="../../scans/p0463/i019.png" alt="原书行内记号" width="177" height="55" style="width:2.284em;height:auto;vertical-align:-0.026em"> 该点位于点 <img class="inline-scan" src="../../scans/p0463/i020.png" alt="原书行内记号" width="192" height="54" style="width:2.477em;height:auto;vertical-align:0.013em"> 且速度为 <img class="inline-scan" src="../../scans/p0463/i021.png" alt="原书行内记号" width="228" height="71" style="width:2.942em;height:auto;vertical-align:-0.206em">，试确定该点的运动。证明当 <img class="inline-scan" src="../../scans/p0463/i022.png" alt="原书行内记号" width="204" height="45" style="width:2.632em;height:auto;vertical-align:0.000em"> 时粒子趋于一个极限位置，并求出该极限位置。

<img class="inline-scan" src="../../scans/p0463/i023.png" alt="原书行内记号" width="86" height="68" style="width:1.110em;height:auto;vertical-align:-0.168em"> 如果条件相同，只是 <img class="inline-scan" src="../../scans/p0463/i024.png" alt="原书行内记号" width="57" height="54" style="width:0.735em;height:auto;vertical-align:-0.232em"> 可以取任意值，

[![原书图文，第 438 页](../../scans/p0463/b007.png)](../../scans/p0463/b007.png)

证明：若 <img class="inline-scan" src="../notation/p0463/expr-9066d2bdc7c5ca.png" alt="原书行内公式" width="211" height="73" style="width:2.723em;height:auto;vertical-align:-0.238em"> 成立，则当 <img class="inline-scan" src="../notation/p0463/expr-e733de6d672e41.png" alt="原书行内公式" width="234" height="60" style="width:3.019em;height:auto;vertical-align:-0.186em"> 时该点趋于无穷远；若 <img class="inline-scan" src="../notation/p0463/expr-340c4cc2b5cd7b.png" alt="原书行内公式" width="212" height="73" style="width:2.735em;height:auto;vertical-align:-0.250em"> 成立，则该点关于原点振荡。

<img class="inline-scan" src="../../scans/p0463/i025.png" alt="原书行内记号" width="56" height="54" style="width:0.723em;height:auto;vertical-align:0.000em"> 选择坐标轴，使其原点位于地球中心，其半径

[![原书图文，第 438 页](../../scans/p0463/b008.png)](../../scans/p0463/b008.png)

我们将用 <img class="inline-scan" src="../notation/p0463/expr-548059382e4859.png" alt="原书行内公式" width="72" height="56" style="width:0.929em;height:auto;vertical-align:-0.044em"> 表示 R。根据牛顿万有引力定律，位于 <i>y</i> 轴上的一个单位质量的粒子受到地球的引力为 <a class="formula-context" data-focus="0.87428,0.44140,0.98756,0.99829" href="../../scans/p0463/b008.png" aria-label="在原书图中定位此式">见原式</a>，其中 <img class="inline-scan" src="../notation/p0463/m012.png" alt="原书行内记号" width="44" height="46" style="width:0.568em;height:auto;vertical-align:-0.133em"> 为“引力常数”，<img class="inline-scan" src="../notation/p0463/m013.png" alt="原书行内记号" width="82" height="55" style="width:1.058em;height:auto;vertical-align:-0.030em"> 为地球的质量。

<img class="inline-scan" src="../../scans/p0463/i030.png" alt="原书行内记号" width="86" height="68" style="width:1.110em;height:auto;vertical-align:-0.168em"> 计算粒子在 <img class="inline-scan" src="../notation/p0463/m014.png" alt="原书行内记号" width="310" height="74" style="width:4.000em;height:auto;vertical-align:-0.212em"> 点释放后的运动，即：若在 <img class="inline-scan" src="../notation/p0463/m015.png" alt="原书行内记号" width="178" height="56" style="width:2.297em;height:auto;vertical-align:-0.005em"> 时刻粒子位于 <img class="inline-scan" src="../notation/p0463/m016.png" alt="原书行内记号" width="223" height="57" style="width:2.877em;height:auto;vertical-align:-0.238em"> 点并具有速度

[![原书图文，第 438 页](../../scans/p0463/b009.png)](../../scans/p0463/b009.png)

<a class="formula-context" data-focus="0.03707,0.63339,0.07074,1.00000" href="../../scans/p0463/b009.png" aria-label="在原书图中定位此式">见原式</a> 求粒子 <img class="inline-scan" src="../notation/p0463/expr-2bf271a47cb3e2.png" alt="原书行内公式" width="90" height="71" style="width:1.161em;height:auto;vertical-align:-0.199em"> 撞击地球时的速度。

<img class="inline-scan" src="../../scans/p0463/i031.png" alt="原书行内记号" width="82" height="68" style="width:1.058em;height:auto;vertical-align:-0.142em"> 利用 <img class="inline-scan" src="../../scans/p0463/i032.png" alt="原书行内记号" width="104" height="68" style="width:1.342em;height:auto;vertical-align:-0.155em"> 的结果，计算一个落向地面的粒子的速度。

[![原书图文，第 438 页](../../scans/p0463/b010.png)](../../scans/p0463/b010.png)

从 <img class="inline-scan" src="../notation/p0463/expr-b98ddd5616324f.png" alt="原书行内公式" width="279" height="81" style="width:3.600em;height:auto;vertical-align:-0.341em"> <img class="inline-scan" src="../../scans/p0463/i033.png" alt="原书行内记号" width="89" height="56" style="width:1.148em;height:auto;vertical-align:0.000em"> 处，一个在圆周顶点处受微扰而静止的粒子，在重力作用下沿圆周下滑。它何时 <img class="inline-scan" src="../../scans/p0463/i034.png" alt="原书行内记号" width="79" height="79" style="width:1.019em;height:auto;vertical-align:-0.297em"> 脱离圆周？

[![原书图文，第 438 页](../../scans/p0463/b011.png)](../../scans/p0463/b011.png)

<img class="inline-scan" src="../../scans/p0463/i035.png" alt="原书行内记号" width="20" height="29" style="width:0.286em;height:auto;vertical-align:0.286em"> 这与使弹丸射出地球且永不返回所需的最小速度相同。

<a id="page-464"></a>

## 第 439 页

[原始扫描页](../../scans/p0464.png)

[![原书图文，第 439 页](../../scans/p0464/b001.png)](../../scans/p0464/b001.png)

<img class="inline-scan" src="../notation/p0464/expr-33e873222543a5.png" alt="原书行内公式" width="91" height="60" style="width:1.187em;height:auto;vertical-align:-0.056em"> 质量为 <img class="inline-scan" src="../notation/p0464/expr-4c58aa045cbd87.png" alt="原书行内公式" width="60" height="40" style="width:0.783em;height:auto;vertical-align:-0.030em"> 的粒子沿椭圆 <a class="formula-context" data-focus="0.73287,0.23573,0.98646,0.64102" href="../../scans/p0464/b001.png" aria-label="在原书图中定位此式">见原式</a> 运动。作用在该粒子上的力 <img class="inline-scan" src="../notation/p0464/expr-1dfa3daf033351.png" alt="原书行内公式" width="174" height="78" style="width:2.270em;height:auto;vertical-align:-0.214em"> 指向原点。描述该粒子的运动，求出其周期，并证明指向该粒子的矢径在相等时间内扫过相等的面积。

[![原书图文，第 439 页](../../scans/p0464/b002.png)](../../scans/p0464/b002.png)

<img class="inline-scan" src="../notation/p0464/m001.png" alt="原书行内记号" width="176" height="70" style="width:2.296em;height:auto;vertical-align:-0.188em"> 节 <img class="inline-scan" src="../notation/p0464/m002.png" alt="原书行内记号" width="118" height="60" style="width:1.539em;height:auto;vertical-align:-0.057em"> <img class="inline-scan" src="../../scans/p0464/i001.png" alt="原书行内记号" width="54" height="55" style="width:0.704em;height:auto;vertical-align:0.000em"> 页 证明：外摆线的导曲线（参见 [第 329 页](chapter-04.md#page-354)）是另一条外摆线，它与原外摆线相似，且可由原外摆线经旋转与收缩得到。

<img class="inline-scan" src="../../scans/p0464/i003.png" alt="原书行内记号" width="57" height="55" style="width:0.743em;height:auto;vertical-align:-0.013em"> 证明渐屈线（参见 [第 331 页](chapter-04.md#page-356)）为另一个渐屈线，它可由前者经旋转与扩张得到。
