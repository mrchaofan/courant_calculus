# 第 1 章　引论

<a id="page-26"></a>

## 第 1 页

[原始扫描页](../../scans/p0026.png)

自古以来，连续变化、生长和运动这些直观概念，就一直吸引着富于探索精神的人们。然而，直到十七世纪，人们才找到了理解连续变化的途径。当时，现代科学兴起并迅速发展，而这一发展始终同积分学和微分学（合称微积分学）以及数学分析密切相关。

微积分学的两个基本概念是导数和积分。导数度量变化率，积分度量连续变化过程的总效应。要确切理解这两个概念以及它们为何能得到如此丰富的成果，就要先理解极限和函数，而极限和函数又以对数的连续统的认识为基础。只有逐步深入微积分学的实质，才能体会到它的力量和美。本章将介绍数、函数和极限的基本概念。我们先从简单直观的说明入手，再给出严密的论证。

### 1.1 数的连续统 {#chapter-01-s1}

正整数，也叫作*自然数*，即 1，2，3，……，是用来表示由离散元素组成的一群对象或一个*集合*中有“多少个”对象的抽象符号。

这些符号舍去了被计数对象的一切具体性质，无论我们数的是人、原子、房屋，还是别的什么。

自然数完全足以用来数清一个群体或“集合”中的元素。然而，我们还有一个同样重要的目的，即*度量*曲线的长度、物体的体积或重量之类的量，自然数便不够用了。这里要回答的是这样一个问题：

<a id="page-27"></a>

## 第 2 页

[原始扫描页](../../scans/p0027.png)

“有多少量？”这个问题不能直接用自然数来回答。我们迫切需要用数来度量各种量，这就要求扩充数的概念，使它能够描述量值的连续变化。这样扩充得到的数系叫作*数的连续统*，也叫作“实数”系（这个名称本身不说明它的性质，却已约定俗成）。把数的概念扩充到连续统，是那样自然、那样令人信服，以至于从前的大数学家和科学家在使用它时都未加深究。直到十九世纪，数学家才感到必须为实数系寻求更牢固的逻辑基础。由此产生的精确概念，又反过来推动了数学的发展。我们将先用简明直观的方法介绍实数系，以后再作更深入的分析。¹

***a. 自然数系及其扩充：计数与度量***

*自然数与有理数。* 我们把“自然数”1，2，3，……组成的数列看作已知。至于数这些抽象的对象在哲学上应当归为哪一类，这里不必讨论。对于数学家以及一切用数的人，重要的只是了解怎样按一定的法则把若干自然数组合起来，得到别的自然数。这些法则构成了我们熟悉的十进制加法和乘法的基础，其中有*交换律* *a* + *b* = *b* + *a*、*ab* = *ba*，*结合律* *a* + (*b* + *c*) = (*a* + *b*) + *c*、*a*(*bc*) = (*ab*)*c*，*分配律* *a*(*b* + *c*) = *ab* + *ac*，以及消去律，即由 *a* + *c* = *b* + *c* 可推出 *a* = *b*，等等。

反过来的运算，即减法和除法，在自然数集合内并非总能进行。例如，从 1 减去 2，或用 1 除以 2，结果就不再属于这个集合。为了不受限制地进行这些运算，我们必须扩充数的概念，引入数 0、“负”整数和分数。所有这些数的总体叫作*有理数*的类或集合。它们都可以从 1 出发，通过加、减、乘、除这四种“有理运算”得到。²

有理数总可以写成 *p*/*q* 的形式，其中 *p*

¹ 更完整的阐述见柯朗与罗宾斯的《什么是数学？》（牛津大学出版社，1962 年）。

² “有理”（*rational*）在这里不是“合乎理性或逻辑”的意思，而是源自 *ratio* 一词，表示两个量的比。

<a id="page-28"></a>

## 第 3 页

[原始扫描页](../../scans/p0028.png)

和 q 都是整数，而且 q ≠ 0。如果规定 q 为正，且 p 和 q 没有大于 1 的公因数，这种表示就是唯一的。

在有理数范围内，可以进行加、乘、减、除（除以零除外）这四种*有理运算*，结果仍是有理数。我们从初等算术中知道，有理数的运算遵循与自然数运算相同的规律。因此，有理数以非常直接的方式扩充了正整数系。

*有理数的图示。* 通常用一条直线 L 上的点表示有理数，这条直线叫作*数轴*。在 L 上任取一点作为原点，即点 0，再任选另一点作为点 1。以这两点间的距离作为尺度或度量单位，把从 0 到 1 的方向规定为“正”方向。这样规定了方向的直线叫作有向直线。我们通常把 L 画成点 1 在点 0 的右侧（图 1.1）。

[![图 1.1 数轴](../scans/zh-reviewed/28-number-axis.png)](../scans/zh-reviewed/28-number-axis.png)

**图 1.1**　数轴。

要完全确定 L 上任一点 P 的位置，只须知道两件事：P 到原点 0 的距离，以及从 0 到 P 的方向（在 0 的右方还是左方）。表示正有理数 x 的点 P 在 0 的右方，与 0 相距 x 个单位。表示负有理数 x 的点在 0 的左方，相距 −x 个单位。无论哪种情形，从 0 到表示 x 的点的距离都叫作 x 的*绝对值*，记为 |x|。于是，

- 当 x 为正或为零时，|x| = x；
- 当 x 为负时，|x| = −x。

由此可见，|x| 总是非负的，而且只有在 x = 0 时才等于零。

<a id="page-29"></a>

## 第 4 页

[原始扫描页](../../scans/p0029.png)

初等几何告诉我们，用直尺和圆规可以把单位长度分成任意数目的等份。因此，任一有理数长度都可以用尺规作出，表示有理数 x 的点也就可以用纯几何方法找到。

这样，我们就用 L 上的点给出了有理数的几何表示，这些点称为*有理点*。沿用点 0 和点 1 的记法，我们不妨用同一个符号 x 表示有理数及其在 L 上的对应点。对于两个有理数，x < y 的几何意义是点 x 位于点 y 左方，这时两点之间的距离为 y − x 个单位。如果 x > y，距离就是 x − y 个单位。无论哪种情形，L 上两个有理点 x、y 的距离总是 |y − x| 个单位，其数值也是有理数。

[![图 1.2 数轴上有理点的划分](../scans/zh-reviewed/29-rational-points.png)](../scans/zh-reviewed/29-rational-points.png)

**图 1.2**

L 上以 a、b 为端点（a < b）的线段叫作*区间*。特别地，以 0 和 1 为端点的线段叫作*单位区间*。包含两个端点的区间叫作*闭区间*，不包含这两个端点的区间叫作*开区间*。开区间记作 (a, b)，由满足 a < x < b 的点 x 组成，也就是由 a 与 b “之间”的点构成。闭区间记作 [a, b]，由满足 a ≤ x ≤ b 的点 x 组成。¹ 两种情形下，*区间的长度*都是 b − a。

整数 0，±1，±2，……所对应的点把数轴分成许多单位长度的区间。L 上的每一点，或者是其中一个区间的端点，或者是它的内点。如果进一步把每个区间分成 q 等份，就得到用形如 p/q 的有理点把 L 划分成的长度为 1/q 的区间。L 上的点 P 本身或者是形如 p/q 的有理点，或者位于相邻的两个有理点 p/q 与 (p + 1)/q 之间（见图 1.2）。由于相邻分点的距离为 1/q 个单位，总能找到一个有理点 p/q，到 P 的距离不超过 1/q 个单位。取足够大的正整数 q，就能使 1/q 任意小。例如，取 q = 10ⁿ（n 是任意自然数），就能

¹ 关系 a ≤ x（读作“a 小于或等于 x”）的含义是“a < x，或者 a = x”。复合符号 ≥ 和 ± 也作类似的解释。

<a id="page-30"></a>

## 第 5 页

[原始扫描页](../../scans/p0030.png)

找到一个“小数” x = p/10ⁿ，它到 P 的距离小于 1/10ⁿ。我们并没有断言 L 上的每一点都是有理点，但至少可以看出，在 L 的任一点 P 附近，总能找到与它任意接近的有理点。

*稠密性*

有理点能任意接近 L 上的任一给定点 P，这一性质可以表述为：*有理点在数轴上稠密。* 显然，比有理数集更小的某些集合也是稠密的，例如由 x = p/10ⁿ（n 遍取自然数，p 遍取整数）所给出的一切点的集合。

由稠密性可知，任意两个不同的有理点 a、b 之间都有无穷多个其他有理点。特别地，a 与 b 的中点 c = ½(a + b) 对应于 a 和 b 的算术平均数，它仍是有理点。再取 a 与 c、b 与 c 的中点，如此继续下去，便可在 a 与 b 之间得到任意多个有理点。

用有理点可以把 L 上任意一点 P 的位置确定到任意指定的精度。乍看起来，似乎引入有理数便已完成了用数确定 P 位置的任务。毕竟，在物理现实中，一个量不可能以绝对精度给出，也不可能被绝对精确地测知，它总带有一定的不确定性，因此尽可以把它看作用有理数度量的量。

*不可公度量。* 有理数虽然稠密，却不足以充当用数进行度量的理论基础。两个量的比值若为有理数，这两个量就称为*可公度*的，因为它们可以表示为同一单位的整数倍。早在公元前五、六世纪，希腊数学家和哲学家就作出了一个令人惊异而又极为振奋的发现：有的量与给定单位不可公度。特别地，确有一些线段，其长度不是给定单位线段长度的有理数倍。

容易举出一个与单位长度不可公度的长度：边长为一单位的正方形的对角线长 ℓ。由勾股定理，ℓ 的平方等于 2。因此，假如 ℓ 是有理数，可以写为 p/q（其中 p、q 是正整数），便应有 p² = 2q²。我们可以假定 p、q 没有公因数，因为一开始就可以把公因数约去。由上式可知，p² 为偶数，因此 p 本身也必是偶数，设 p = 2p′。将 2p′ 代入，便得 4p′² = 2q²，即 q² = 2p′²，因此 q²

<a id="page-31"></a>

## 第 6 页

[原始扫描页](../../scans/p0031.png)

是偶数，于是 q 也是偶数。这说明 p 和 q 都有因数 2，与我们关于 p 和 q 没有公因数的假定矛盾。既然“对角线长可以用分数 p/q 表示”这一假定会导致矛盾，它就是错误的。

这段推理是*反证法*的一个典型例子，它表明符号 √2 不对应于任何有理数。另一个例子是圆的周长与直径之比 π。π 不是有理数的证明要复杂得多，直到近代才由兰伯特（1761 年）给出。不可公度量的例子很容易找到许多（见第 106 页习题 1）。事实上，从某种意义上说，不可公度的量比可公度的量常见得多（见第 99 页）。

*无理数*

有理数系不足以满足几何学的需要，因此有必要引入一些新数来度量不可公度量，这些新数称为“无理数”。古希腊人并不强调抽象的数的概念，而把线段等几何对象视为基本元素。他们用纯几何的方法建立了一套逻辑体系，既可以处理可公度的量（即有理量）并进行运算，也可以处理不可公度的量。这一重要成就由毕达哥拉斯学派开创，经欧多克索斯大为发展，在欧几里得的名著《几何原本》中得到详尽的论述。进入近代后，数学以数的概念代替几何概念作为基础，在这一基础上重新建立并大为扩充。随着解析几何的引入，在数与几何量的古老关系中，两者的主次发生了逆转；古典的不可公度量理论几乎被遗忘或弃置一旁。人们想当然地认为，数轴上的每一个点都对应于一个有理数或无理数，而且这些“实数”的总体遵循与有理数相同的算术法则。直到十九世纪，人们才感到有必要论证这一假定。戴德金的一本非凡的小册子终于彻底满足了这一需要，时至今日，读来仍然引人入胜。¹

¹ R. 戴德金：《数的本质与意义》，见 *Essays on Number*，伦敦和芝加哥，1901 年。其中第一篇《连续性与无理数》详细说明了实数的定义及其运算法则。1964 年，纽约 Dover 出版社以 *Essays on the Theory of Numbers* 为名重印。上述译文的德文原著于 1887 年出版，题为 *Was sind und was sollen die Zahlen?*（《数是什么，数应当是什么？》）。

<a id="page-32"></a>

## 第 7 页

[原始扫描页](../../scans/p0032.png)

实际上，戴德金证明了从费马、牛顿到高斯、黎曼等大数学家所采用的“朴素”方法确实走对了路。无论把实数当作表示线段长度的符号，还是用别的方法定义实数，实数系都是一种自洽而完备的科学度量工具；在这个体系中，有理数的计算法则仍然成立。

了解了这一点，不妨就此转向微积分学的实质内容。不过，要更深入地理解实数的概念——这是今后的工作所需要的——就应当研读下面的论述以及本章的补充材料。

***b. 实数与区间套***

我们暂且把直线 L 上的点看作连续统的基本元素。我们约定，L 上的每一点对应于一个“实数” x，称为它的*坐标*，而且对于这样的数 x 和 y，刚才对有理数所说的种种关系都保留原有意义。特别地，关系 x < y 表示 L 上的先后次序，|y − x| 表示点 x 与点 y 的距离。根本问题在于，怎样把这些数（即对几何上给定的点的连续统所作的度量）同最初考察的有理数联系起来，进而最终同整数联系起来。此外，还要说明怎样像对有理数那样，对这个“数的连续统”中的元素进行运算。我们最终会给出不依赖几何直观的数的连续统概念；目前先把一些较为抽象的讨论留到补充材料。

怎样描述一个无理实数呢？有些数，如 √2 或 π，可以用简单的几何性质刻画，但并非总能如此。有一种足以适用于每一个实数点的方法，就是用一串精度不断提高的有理近似值来描述 x。具体地说，我们将同时从左右两侧逼近 x，使精度逐步提高，误差限趋于零。换句话说，我们使用一“列”含有 x 的有理端点区间，列中的每个区间都包含下一个区间，并且只要沿着这列区间取得足够靠后，区间的长度以及由它所限定的近似误差就会小于任意指定的正数。

<a id="page-33"></a>

## 第 8 页

[原始扫描页](../../scans/p0033.png)

首先，让 x 落在闭区间 I₁ = [a₁, b₁] 中，即

a₁ ≤ x ≤ b₁，

其中 a₁、b₁ 为有理数（见图 1.3）。在 I₁ 内考虑一个也含有 x 的“子区间” I₂ = [a₂, b₂]，即

a₁ ≤ a₂ ≤ x ≤ b₂ ≤ b₁，

其中 a₂、b₂ 为有理数。例如，可把 I₁ 等分为两个区间，取其中之一为 I₂，因为 x 必属于这两个半区间中的一个或两个。在 I₂ 内再取一个也含有 x 的子区间 I₃ = [a₃, b₃]，即

a₁ ≤ a₂ ≤ a₃ ≤ x ≤ b₃ ≤ b₂ ≤ b₁，

其中 a₃、b₃ 为有理数，如此继续下去。我们要求 Iₙ 的长度随 n 增大*趋于零*，就是说，对于任意预先指定的正数，只要 n 足够大，Iₙ 的长度就会小于它。一串闭区间 I₁，I₂，I₃，……，若每个区间都包含下一个区间，且这些区间的长度趋于零，就称为一个“区间套”。

[![图 1.3 区间套](../scans/zh-reviewed/33-nested-intervals.png)](../scans/zh-reviewed/33-nested-intervals.png)

**图 1.3**　区间套。

点 x 由这个区间套唯一确定。换言之，不可能有另一个点 y 也属于所有的 Iₙ，因为只要 n 足够大，x 与 y 之间的距离就会大于 Iₙ 的长度。这里 Iₙ 的端点始终选作有理点，而每个有理端点区间都由两个有理数描述。因此，L 上的每一点 x，即每个实数，都可以借助无穷多个有理数加以精确描述。逆命题却并不明显，我们把它作为一个基本公理来接受。

**区间套公理。** *如果 I₁，I₂，I₃，…… 构成一个端点为有理数的区间套，那么存在一个点 x，属于所有的 Iₙ。* ¹

我们将看到，这是一条*连续性公理*：它保证实轴上没有空隙。我们将用这条公理刻画实数连续统，并为一切极限运算提供依据，这些运算

¹ 对于区间套，重要的是区间 Iₙ 必须是*闭*区间。例如，如果 Iₙ 表示开区间 0 < x < 1/n，那么每个 Iₙ 都包含下一个区间，长度也趋于零，但没有任何一个 x 同时属于所有的 Iₙ。

<a id="page-34"></a>

## 第 9 页

[原始扫描页](../../scans/p0034.png)

正是微积分学与分析学的基础。（以后会看到，这条公理还有多种其他表述方式。）

***c. 小数与十进制以外的记数法***

*无限小数。* 定义实数的方法有许多，其中一种就是我们熟悉的无限小数表示。完全可以把无限小数本身作为基本对象，而不从数轴上的点出发。不过，我们更愿意采用较富启发性的几何方法，用区间套来定义实数的无限小数表示。

用对应于整数的点把数轴分成单位区间。点 x 或者位于相邻两分点之间，或者本身就是分点。不论哪一种情形，至少存在一个整数 c₀ 满足

c₀ ≤ x ≤ c₀ + 1，

也就是说，x 属于闭区间 I₀ = [c₀, c₀ + 1]。用分点 c₀ + 1/10，c₀ + 2/10，……，c₀ + 9/10，把 I₀ 等分为十段。x 至少属于 I₀ 的一个闭子区间（如果 x 本身是分点，就可能属于相邻的两个闭子区间）。换句话说，存在一个数字 c₁，即 0，1，2，……，9 中的一个整数，使 x 落在由下式确定的闭区间 I₁ 内：

[![小数第一位所确定的闭区间](../scans/zh-reviewed/34-decimal-first.png)](../scans/zh-reviewed/34-decimal-first.png)

再把 I₁ 等分为十段，就得到一个数字 c₂，使 x 落在由下式确定的区间 I₂ 内：

[![小数前两位所确定的闭区间](../scans/zh-reviewed/34-decimal-second.png)](../scans/zh-reviewed/34-decimal-second.png)

如此重复。经过 n 步，x 落在区间 Iₙ 内，即

[![小数前 n 位所确定的闭区间](../scans/zh-reviewed/34-decimal-nth.png)](../scans/zh-reviewed/34-decimal-nth.png)

其中 c₁，c₂，……都是数字。区间 Iₙ 的长度为 1/10ⁿ，随 n 增大趋于零。显然，这些 Iₙ 构成一个区间套，因此由它们唯一确定 x。一旦给定 c₀，c₁，c₂，……，各 Iₙ 便已确定。这表明，任意实数都可由一个无穷整数序列 c₀，c₁，c₂，…… 完全描述，其中除了第一项外，每一项都是一个数字，

<a id="page-35"></a>

## 第 10 页

[原始扫描页](../../scans/p0035.png)

取值只限于 0 到 9。在通常的十进记数法中，x 与 c₀，c₁，c₂，…… 之间的关系写作

x = c₀ + 0.c₁c₂c₃⋯。

（通常，若整数 c₀ 为正，c₀ 本身也用十进制表示。）反过来，根据连续性公理，每一个这样的无限小数表达式都代表一个实数。

同一个数可能有两种不同的小数表示，例如

1 = 0.99999⋯ = 1.00000⋯。

按照我们的构造，只要 x 本身不是整数，c₀ 就由 x 唯一确定。如果 x 是整数，那么既可以取 c₀ = x，也可以取 c₀ = x − 1。作出选择以后，除非 x 恰是把 I₀ 十等分的新分点之一，数字 c₁ 也是唯一的。这样继续下去，只要 x 在各步中始终不是分点，c₀ 和所有的 cₖ 便都由 x 唯一确定。若 x 在第 n 步首次成为分点，就有

[![有限小数的展开式](../scans/zh-reviewed/35-decimal-terminating.png)](../scans/zh-reviewed/35-decimal-terminating.png)

其中 c₁，c₂，……，cₙ 都是数字，并且 cₙ > 0，否则 x 在更早的步骤就已是分点。由此可见，I<sub>n+1</sub> 可以是区间 [x, x + 1/10<sup>n+1</sup>]，也可以是区间 [x − 1/10<sup>n+1</sup>, x]。在第一种情形下，x 将是以后各区间 I<sub>n+2</sub>，I<sub>n+3</sub>，……的左端点；在第二种情形下，x 是这些区间的右端点。于是，我们或者得到小数表示

x = c₀ + 0.c₁c₂⋯cₙ000⋯，

或者得到另一种表示

x = c₀ + 0.c₁c₂⋯(cₙ − 1)99999⋯。

因此，只有当有理数 x 能写成分母为 10 的幂的分数时，它的小数表示才可能不唯一。规定不采用从某一位起全是 9 的小数表示，即可消除这种歧义。

在实数的小数表示中，10 所起的特殊作用纯属偶然。十进制广为使用，显然只是因为我们用手指（digits）很容易按十来计数。任意大于 1 的整数 p 都同样可以作底。每一阶段都可以把区间分成 p 等份。照此做法，

<a id="page-36"></a>

## 第 11 页

[原始扫描页](../../scans/p0036.png)

实数 x 就会有以下表示：

x = c₀ + 0.c₁c₂c₃⋯，

其中 c₀ 是整数，而此时 c₁，c₂，……都取 0，1，2，……，p − 1 中的一个值。这种表示也是用区间套来刻画 x，即

[![p 进制表示所确定的区间套](../scans/zh-reviewed/36-base-nth.png)](../scans/zh-reviewed/36-base-nth.png)

如果 x 为正或为零，整数 c₀ 也为正或为零，c₀ 本身有如下有限展开式：

[![整数部分在 p 进制下的有限展开](../scans/zh-reviewed/36-base-int.png)](../scans/zh-reviewed/36-base-int.png)

其中 d₀，d₁，……，dₖ 各取 0，1，……，p − 1 中的一个值。这样，x 的完整 p 进制表示为

[![p 进制表示的完整形式](../scans/zh-reviewed/36-base-p.png)](../scans/zh-reviewed/36-base-p.png)

如果 x 为负，可以用这种表示法来表示 −x。

[![图 1.4 分数 21/4 的二进制表示](../scans/zh-reviewed/36-binary-axis.png)](../scans/zh-reviewed/36-binary-axis.png)

**图 1.4**　分数 21/4 的二进制表示。

十进制以外的记数法实际上也曾被广泛采用。沿袭古巴比伦人的做法，天文学家在许多世纪里一直把数写成以 p = 60 为底的“六十进制”小数。

*二进制表示。* 以 p = 2 为底的“二进制”有特殊的理论意义，也用于计算机的逻辑设计。二进制只有两个数字：0 和 1。例如，数 21/4 写作 101.01，对应的等式是

[![21/4 的二进制展开式（见图 1.4）](../scans/zh-reviewed/36-binary-example.png)](../scans/zh-reviewed/36-binary-example.png)

*实数的运算。* 实数以及它们的无限十进制表示、二进制表示等，其定义都很直接。不过，下述事实也许并不显然：对

<a id="page-37"></a>

## 第 12 页

[原始扫描页](../../scans/p0037.png)

数的连续统，可以像对有理数一样进行四则运算，而且结合律、交换律、分配律等算术法则仍然成立。证明很简单，只是有些烦琐。为免在通往分析学实质内容的路上耽搁，我们暂且承认：通常的算术运算对实数也能进行。等到掌握了极限概念及其意义，我们就会更深入地理解数的概念赖以建立的逻辑结构。（见本章第 89 页的补充材料。）

***d. 邻域的定义***

对实数来说，不仅四则运算，而且次序关系即不等式，也遵循与有理数相同的法则。

给定两个实数 a、b，若 a < b，就可以定义闭区间 [a, b]（即 a ≤ x ≤ b）和开区间 (a, b)（即 a < x < b）。我们常常要把点 x₀ 同含这个点的各种开区间、特别是以它为中心的开区间联系起来。这些区间称为该点的*邻域*。更确切地说，对于任意给定的正数 ε，点 x₀ 的 *ε 邻域*由满足 x₀ − ε < x < x₀ + ε 的所有 x 组成，即区间 (x₀ − ε, x₀ + ε)。任何包含 x₀ 的开区间 (a, b) 中，总包含 x₀ 的某个完整邻域。

定义了以实数为端点的区间以后，便可沿用有理端点情形的定义来构造*区间套*。对于任一以实数为端点的区间套，总有一个实数属于其中所有的区间。这一事实对于微积分学在逻辑上的自洽极其重要。（见第 95 页补充材料。）

***e. 不等式***

*基本法则*

在高等数学里，不等式的作用远比在初等数学里大。一个量 x 的确切值常常很难确定，而要对它作出估计却可能很容易。估计就是说明 x 大于某一已知量 a，又小于另一已知量 b。在很多场合，有意义的正是这样的估计所提供的信息。因此，我们简要回顾不等式的几条初等法则。

最基本的事实是，两个正实数的和与积仍然为正。也就是说，如果 a > 0 且 b > 0，则 a + b > 0，

<a id="page-38"></a>

## 第 13 页

[原始扫描页](../../scans/p0038.png)

并且 ab > 0。我们还要用到这个事实：不等式 a > b 等价于 a − b > 0。由此可以把两个不等式 a > b 和 c > d 相加，得到 a + c > b + d，因为

(a + c) − (b + d) = (a − b) + (c − d)，

右边是两个正数的和，因而是正数。（把两个不等式相减来推出 a − c > b − d，是不允许的。为什么？）不等式两边可以*同乘一个正数*：如果 a > b 且 c > 0，就有 ac > bc。证明很直接，因为

ac − bc = (a − b)c

是两个正数的乘积，因此为正。如果 c 为*负*，则由 a > b 可推出 ac < bc。更一般地，由 a > b > 0 和 c > d > 0 可以推出 ac > bd。

从几何上看，不等关系显然具有*传递性*：若 a > b 且 b > c，则 a > c。这个传递性¹ 也可直接由下列和为正得出：

(a − b) + (b − c) = a − c。

在上述法则中，将符号 > 处处换作 ≥，这些法则仍然成立。

设 a 与 b 均为*正数*。注意到

a² − b² = (a + b)(a − b)，

而 a + b 为正，所以由 a > b 可以推出 a² > b²。因此，正数之间的不等式可以“两边平方”。类似地，只要 a ≥ b ≥ 0，就有 a² ≥ b²。对于一切正数 a 和 b，恒有

a − b = (a² − b²)/(a + b)，

因此逆命题也成立：对于正数 a 和 b，由 a² > b² 可推出 a > b。对任意正实数 x、y，取 a = √x、b = √y，应用这个结果便知²，当 x > y 时有 √x > √y。更一般地，只要 x ≥ y ≥ 0，就有 √x ≥ √y。因此，可以对

¹ 传递性使我们可以用连不等式“a < b < c ⋯”表示“a < b 并且 b < c，等等”。应避免使用 x < y > z 这类没有传递关系的排列，因为它容易造成混淆和误解。

² 从这里起，z ≥ 0 时，√z 始终表示平方为 z 的**非负数**。采用这个约定，对于任一实数 c，都有 |c| = √(c²)，因为 |c| ≥ 0 且 |c|² = c²。由此得到重要的恒等式 |xy| = |x|·|y|，因为

|xy|² = (xy)² = x²y² = (|x|·|y|)²。

<a id="page-39"></a>

## 第 14 页

[原始扫描页](../../scans/p0039.png)

不等式两边开平方根（非负实数）

[![原书图文，第 14 页](../../scans/p0039/b001.png)](../../scans/p0039/b001.png)

假设 <img class="inline-scan" src="../notation/p0039/m001.png" alt="原书行内记号" width="43" height="44" style="width:0.511em;height:auto;vertical-align:-0.039em"> 与 <img class="inline-scan" src="../notation/p0039/m002.png" alt="原书行内记号" width="40" height="64" style="width:0.475em;height:auto;vertical-align:-0.039em"> 为正数，<img class="inline-scan" src="../../scans/p0039/i002.png" alt="原书行内记号" width="39" height="42" style="width:0.463em;height:auto;vertical-align:-0.012em"> 为正整数。在分解中

[![原书图文，第 14 页](../../scans/p0039/b002.png)](../../scans/p0039/b002.png)

第二个因子为正。因此，<img class="inline-scan" src="../notation/p0039/m003.png" alt="原书行内记号" width="278" height="65" style="width:3.303em;height:auto;vertical-align:-0.040em"> 与 <img class="inline-scan" src="../notation/p0039/m004.png" alt="原书行内记号" width="238" height="75" style="width:2.828em;height:auto;vertical-align:-0.159em"> 同号：若 <img class="inline-scan" src="../notation/p0039/expr-a3119d7b6ef133.png" alt="原书行内公式" width="300" height="77" style="width:3.564em;height:auto;vertical-align:-0.183em">，则 <img class="inline-scan" src="../notation/p0039/expr-8e4d2fd865251d.png" alt="原书行内公式" width="207" height="71" style="width:2.459em;height:auto;vertical-align:-0.112em">；若 <img class="inline-scan" src="../notation/p0039/expr-92035c5b3a73aa.png" alt="原书行内公式" width="281" height="71" style="width:3.339em;height:auto;vertical-align:-0.112em">，则 <a class="formula-context" data-focus="0.62021,0.71735,0.70846,1.00000" href="../../scans/p0039/b002.png" aria-label="在原书图中定位此式">见原式</a>。我们即将遇到的大多数不等式均以数的绝对值的估计形式出现。我们回顾一下，<img class="inline-scan" src="../../scans/p0039/i003.png" alt="原书行内记号" width="72" height="77" style="width:0.855em;height:auto;vertical-align:-0.178em"> 被定义为

[![原书图文，第 14 页](../../scans/p0039/b003.png)](../../scans/p0039/b003.png)

<img class="inline-scan" src="../notation/p0039/expr-1e68c3e87fe480.png" alt="原书行内公式" width="44" height="41" style="width:0.523em;height:auto;vertical-align:-0.016em"> 对于 <img class="inline-scan" src="../notation/p0039/expr-eebe996eed12ab.png" alt="原书行内公式" width="209" height="77" style="width:2.483em;height:auto;vertical-align:-0.218em">，且 <img class="inline-scan" src="../notation/p0039/expr-5d7cdaf1c4f51b.png" alt="原书行内公式" width="114" height="41" style="width:1.354em;height:auto;vertical-align:-0.004em"> 对于 <img class="inline-scan" src="../notation/p0039/expr-fec96724d166be.png" alt="原书行内公式" width="227" height="70" style="width:2.697em;height:auto;vertical-align:-0.135em">。也可以这样说：当 <img class="inline-scan" src="../notation/p0039/m007.png" alt="原书行内记号" width="42" height="41" style="width:0.499em;height:auto;vertical-align:0.008em"> 不为零时，<img class="inline-scan" src="../notation/p0039/expr-ade95ef3be14f7.png" alt="原书行内公式" width="75" height="79" style="width:0.891em;height:auto;vertical-align:-0.206em"> 是 <img class="inline-scan" src="../notation/p0039/m005.png" alt="原书行内记号" width="43" height="41" style="width:0.511em;height:auto;vertical-align:0.008em"> 与 <img class="inline-scan" src="../notation/p0039/m006.png" alt="原书行内记号" width="115" height="41" style="width:1.366em;height:auto;vertical-align:0.008em"> 两数中较大的一个；当 <img class="inline-scan" src="../../scans/p0039/i005.png" alt="原书行内记号" width="42" height="39" style="width:0.499em;height:auto;vertical-align:0.024em"> 为零时，它与这两个数都相等。不等式 <img class="inline-scan" src="../../scans/p0039/i006.png" alt="原书行内记号" width="246" height="77" style="width:2.923em;height:auto;vertical-align:-0.178em"> 随后指出，既非……

[![原书图文，第 14 页](../../scans/p0039/b004.png)](../../scans/p0039/b004.png)

<img class="inline-scan" src="../notation/p0039/m008.png" alt="原书行内记号" width="44" height="40" style="width:0.523em;height:auto;vertical-align:-0.017em">或<img class="inline-scan" src="../notation/p0039/m009.png" alt="原书行内记号" width="116" height="41" style="width:1.378em;height:auto;vertical-align:-0.005em">超过<img class="inline-scan" src="../notation/p0039/m010.png" alt="原书行内记号" width="60" height="56" style="width:0.713em;height:auto;vertical-align:-0.195em">也就是说，即<img class="inline-scan" src="../notation/p0039/m011.png" alt="原书行内记号" width="209" height="74" style="width:2.483em;height:auto;vertical-align:-0.195em">且<img class="inline-scan" src="../notation/p0039/m012.png" alt="原书行内记号" width="298" height="73" style="width:3.541em;height:auto;vertical-align:-0.183em">因为<img class="inline-scan" src="../notation/p0039/m013.png" alt="原书行内记号" width="291" height="77" style="width:3.457em;height:auto;vertical-align:-0.183em">当且仅当<img class="inline-scan" src="../notation/p0039/m014.png" alt="原书行内记号" width="309" height="74" style="width:3.671em;height:auto;vertical-align:-0.195em">我们看到，不等式<img class="inline-scan" src="../notation/p0039/m015.png" alt="原书行内记号" width="248" height="79" style="width:2.947em;height:auto;vertical-align:-0.195em">意味着<img class="inline-scan" src="../notation/p0039/m016.png" alt="原书行内记号" width="45" height="42" style="width:0.535em;height:auto;vertical-align:0.031em">图 1.5 区间<a class="formula-context" data-focus="0.56881,0.37511,0.72137,0.44333" href="../../scans/p0039/b004.png" aria-label="在原书图中定位此式">见原式</a>位于闭区间内<img class="inline-scan" src="../notation/p0039/m017.png" alt="原书行内记号" width="445" height="73" style="width:5.287em;height:auto;vertical-align:-0.194em">以中心为<img class="inline-scan" src="../notation/p0039/m018.png" alt="原书行内记号" width="43" height="63" style="width:0.511em;height:auto;vertical-align:-0.051em">且长度<img class="inline-scan" src="../notation/p0039/m019.png" alt="原书行内记号" width="103" height="63" style="width:1.224em;height:auto;vertical-align:-0.075em">不等式 <img class="inline-scan" src="../notation/p0039/m020.png" alt="原书行内记号" width="442" height="80" style="width:5.251em;height:auto;vertical-align:-0.183em"> 进而表明 <img class="inline-scan" src="../notation/p0039/m021.png" alt="原书行内记号" width="640" height="77" style="width:7.604em;height:auto;vertical-align:-0.219em">，或即 <img class="inline-scan" src="../notation/p0039/expr-9168e5a4401313.png" alt="原书行内公式" width="745" height="77" style="width:8.852em;height:auto;vertical-align:-0.182em">；因此，<img class="inline-scan" src="../notation/p0039/expr-1d952169cf0ffb.png" alt="原书行内公式" width="45" height="41" style="width:0.535em;height:auto;vertical-align:0.008em"> 位于以 <a class="formula-context" data-focus="0.95957,0.67266,0.98483,0.75372" href="../../scans/p0039/b004.png" aria-label="在原书图中定位此式">见原式</a> 为中心、长度为 <img class="inline-scan" src="../notation/p0039/m022.png" alt="原书行内记号" width="84" height="63" style="width:0.998em;height:auto;vertical-align:-0.004em"> 的闭区间内（见图。<img class="inline-scan" src="../notation/p0039/m023.png" alt="原书行内记号" width="142" height="80" style="width:1.687em;height:auto;vertical-align:-0.218em"> 同样地，点 <img class="inline-scan" src="../notation/p0039/expr-e6601ab5f53efc.png" alt="原书行内公式" width="90" height="59" style="width:1.069em;height:auto;vertical-align:-0.170em"> 的 <img class="inline-scan" src="../notation/p0039/m024.png" alt="原书行内记号" width="889" height="87" style="width:10.562em;height:auto;vertical-align:-0.325em"> <img class="inline-scan" src="../notation/p0039/expr-3b1cd8f54f0f68.png" alt="原书行内公式" width="258" height="79" style="width:3.065em;height:auto;vertical-align:-0.146em">，即开区间 <a class="formula-context" data-focus="0.68428,0.83317,0.98434,0.91423" href="../../scans/p0039/b004.png" aria-label="在原书图中定位此式">见原式</a>，可由不等式 <img class="inline-scan" src="../notation/p0039/expr-d4a80b15cd77e0.png" alt="原书行内公式" width="454" height="80" style="width:5.394em;height:auto;vertical-align:-0.218em"> 描述。三角不等式涉及绝对值的最重要的不等式之一是所谓的三角不等式。

[![原书图文，第 14 页](../../scans/p0039/b005.png)](../../scans/p0039/b005.png)

对任意实数 <img class="inline-scan" src="../../scans/p0039/i007.png" alt="原书行内记号" width="150" height="74" style="width:1.782em;height:auto;vertical-align:-0.131em">，“三角形不等式”这一名称更适用于其等价陈述。

[![原书图文，第 14 页](../../scans/p0039/b006.png)](../../scans/p0039/b006.png)

对于其中，我们设定 <img class="inline-scan" src="../notation/p0039/m025.png" alt="原书行内记号" width="136" height="43" style="width:1.616em;height:auto;vertical-align:0.007em"> 为 <img class="inline-scan" src="../notation/p0039/m026.png" alt="原书行内记号" width="591" height="83" style="width:7.022em;height:auto;vertical-align:-0.231em">。该命题的几何意义是：从 <img class="inline-scan" src="../notation/p0039/m027.png" alt="原书行内记号" width="45" height="41" style="width:0.535em;height:auto;vertical-align:-0.041em"> 到 <img class="inline-scan" src="../notation/p0039/m028.png" alt="原书行内记号" width="45" height="83" style="width:0.535em;height:auto;vertical-align:-0.266em"> 的直线距离小于或等于经由第三点 <img class="inline-scan" src="../notation/p0039/m029.png" alt="原书行内记号" width="74" height="62" style="width:0.879em;height:auto;vertical-align:-0.243em"> 的距离之和（这也对应于这样一个事实：在任意三角形中，两条边的长度之和大于或等于第三条边的长度）。

[![原书图文，第 14 页](../../scans/p0039/b007.png)](../../scans/p0039/b007.png)

边长之和大于第三边）。

三角形不等式的形式证明很容易给出。我们区分情况 <img class="inline-scan" src="../notation/p0039/expr-91e20d42ff89ab.png" alt="原书行内公式" width="373" height="78" style="width:4.432em;height:auto;vertical-align:-0.170em"> 和 <img class="inline-scan" src="../notation/p0039/expr-34359efb9d20d6.png" alt="原书行内公式" width="391" height="71" style="width:4.646em;height:auto;vertical-align:-0.111em">。在第一种情况下，

<a id="page-40"></a>

## 第 15 页

[原始扫描页](../../scans/p0040.png)

不等式表明 <img class="inline-scan" src="../../scans/p0040/i001.png" alt="原书行内记号" width="652" height="78" style="width:7.596em;height:auto;vertical-align:-0.175em">，但这可由不等式 <img class="inline-scan" src="../notation/p0040/m001.png" alt="原书行内记号" width="248" height="79" style="width:2.889em;height:auto;vertical-align:-0.179em"> 与 <img class="inline-scan" src="../notation/p0040/m002.png" alt="原书行内记号" width="273" height="80" style="width:3.181em;height:auto;vertical-align:-0.190em"> 相加而得；在第二种情形下

[![原书图文，第 15 页](../../scans/p0040/b001.png)](../../scans/p0040/b001.png)

三角形不等式简化为 <img class="inline-scan" src="../notation/p0040/expr-2e58dc01f08535.png" alt="原书行内公式" width="776" height="81" style="width:9.041em;height:auto;vertical-align:-0.202em">，这再次可由 <img class="inline-scan" src="../../scans/p0040/i003.png" alt="原书行内记号" width="723" height="78" style="width:8.423em;height:auto;vertical-align:-0.163em"> 通过加法得出。我们立即推导出三个量的一个类似不等式：

[![原书图文，第 15 页](../../scans/p0040/b002.png)](../../scans/p0040/b002.png)

因为，通过两次应用三角不等式，

[![原书图文，第 15 页](../../scans/p0040/b003.png)](../../scans/p0040/b003.png)

同样地，更一般的不等式

[![原书图文，第 15 页](../../scans/p0040/b004.png)](../../scans/p0040/b004.png)

由此导出。

偶尔我们需要对 <img class="inline-scan" src="../../scans/p0040/i004.png" alt="原书行内记号" width="237" height="77" style="width:2.761em;height:auto;vertical-align:-0.186em"> 进行下界估计。我们观察到

[![原书图文，第 15 页](../../scans/p0040/b005.png)](../../scans/p0040/b005.png)

因此，该不等式

[![原书图文，第 15 页](../../scans/p0040/b006.png)](../../scans/p0040/b006.png)

是<img class="inline-scan" src="../notation/p0040/m003.png" alt="原书行内记号" width="571" height="86" style="width:7.064em;height:auto;vertical-align:-0.277em">不等式。一些最重要的不等式利用了这样一个显而易见的事实：实数的平方从不为负，因此平方和也不可能为负。通过这种方式获得的最常用的结果之一是<img class="inline-scan" src="../../scans/p0040/i005.png" alt="原书行内记号" width="582" height="82" style="width:6.781em;height:auto;vertical-align:-0.245em">

[![原书图文，第 15 页](../../scans/p0040/b007.png)](../../scans/p0040/b007.png)

不等式变为 <img class="inline-scan" src="../../scans/p0040/i006.png" alt="原书行内记号" width="343" height="77" style="width:3.996em;height:auto;vertical-align:-0.163em">。为了证明它，我们观察到对于任意

[![原书图文，第 15 页](../../scans/p0040/b008.png)](../../scans/p0040/b008.png)

由于右端是平方和。展开每一个平方

<a id="page-41"></a>

## 第 16 页

[原始扫描页](../../scans/p0041.png)

并按 <img class="inline-scan" src="../../scans/p0041/i001.png" alt="原书行内记号" width="42" height="63" style="width:0.499em;height:auto;vertical-align:-0.166em"> 的幂次排列，我们发现

[![原书图文，第 16 页](../../scans/p0041/b001.png)](../../scans/p0041/b001.png)

对于所有 <img class="inline-scan" src="../notation/p0041/m001.png" alt="原书行内记号" width="43" height="65" style="width:0.511em;height:auto;vertical-align:-0.171em">，其中 <img class="inline-scan" src="../notation/p0041/m002.png" alt="原书行内记号" width="266" height="75" style="width:3.160em;height:auto;vertical-align:-0.183em"> 具有前述相同含义。这里 <img class="inline-scan" src="../../scans/p0041/i003.png" alt="原书行内记号" width="238" height="76" style="width:2.828em;height:auto;vertical-align:-0.178em">我们可以假设 <img class="inline-scan" src="../notation/p0041/m003.png" alt="原书行内记号" width="239" height="75" style="width:2.840em;height:auto;vertical-align:-0.183em">，因为显然，当 <img class="inline-scan" src="../notation/p0041/m004.png" alt="原书行内记号" width="502" height="64" style="width:5.964em;height:auto;vertical-align:-0.040em"> 时，

[![原书图文，第 16 页](../../scans/p0041/b002.png)](../../scans/p0041/b002.png)

<img class="inline-scan" src="../notation/p0041/m005.png" alt="原书行内记号" width="240" height="64" style="width:2.851em;height:auto;vertical-align:-0.040em"> 将 <img class="inline-scan" src="../notation/p0041/m006.png" alt="原书行内记号" width="26" height="53" style="width:0.309em;height:auto;vertical-align:-0.029em"> 代入，得到特殊值 <img class="inline-scan" src="../notation/p0041/m007.png" alt="原书行内记号" width="376" height="83" style="width:4.467em;height:auto;vertical-align:-0.231em">（对应于我们找到的二次表达式的极小值），从而 <img class="inline-scan" src="../notation/p0041/m008.png" alt="原书行内记号" width="511" height="78" style="width:6.071em;height:auto;vertical-align:-0.207em"> 图 1.6。x 和 y 的几何平均与算术平均。

在特殊情形 <img class="inline-scan" src="../notation/p0041/m009.png" alt="原书行内记号" width="207" height="63" style="width:2.459em;height:auto;vertical-align:-0.040em"> 下，我们可以选取 <img class="inline-scan" src="../notation/p0041/m010.png" alt="原书行内记号" width="43" height="40" style="width:0.511em;height:auto;vertical-align:0.007em"> 与 y 为正数。此时不等式取如下形式 <img class="inline-scan" src="../notation/p0041/expr-c9f84cedbc4f9c.png" alt="原书行内公式" width="683" height="104" style="width:8.075em;height:auto;vertical-align:-0.252em"> 或

[![原书图文，第 16 页](../../scans/p0041/b003.png)](../../scans/p0041/b003.png)

该不等式表明，两个正数的几何平均 <img class="inline-scan" src="../../scans/p0041/i010.png" alt="原书行内记号" width="148" height="100" style="width:1.758em;height:auto;vertical-align:-0.166em"> 为

[![原书图文，第 16 页](../../scans/p0041/b004.png)](../../scans/p0041/b004.png)

数 <img class="inline-scan" src="../notation/p0041/expr-5bd4b658d51aa6.png" alt="原书行内公式" width="160" height="58" style="width:1.901em;height:auto;vertical-align:-0.207em"> 从不大于其算术平均数 <img class="inline-scan" src="../notation/p0041/expr-f5f4a2d3d0a2ef.png" alt="原书行内公式" width="346" height="83" style="width:4.111em;height:auto;vertical-align:-0.219em">。两个数 <img class="inline-scan" src="../../scans/p0041/i011.png" alt="原书行内记号" width="132" height="56" style="width:1.568em;height:auto;vertical-align:-0.178em"> 的几何平均数可以解释为：在直角三角形中，从直角顶点向斜边所作的高，该高将斜边分成的两段长度分别为 <img class="inline-scan" src="../notation/p0041/m011.png" alt="原书行内记号" width="44" height="41" style="width:0.523em;height:auto;vertical-align:-0.005em"> 和 <img class="inline-scan" src="../notation/p0041/m012.png" alt="原书行内记号" width="41" height="59" style="width:0.487em;height:auto;vertical-align:-0.207em">。此时不等式断言：

<a id="page-42"></a>

## 第 17 页

[原始扫描页](../../scans/p0042.png)

[![原书图文，第 17 页](../../scans/p0042/b001.png)](../../scans/p0042/b001.png)

在直角三角形中，高不超过斜边的一半（参见

[![原书图文，第 17 页](../../scans/p0042/b002.png)](../../scans/p0042/b002.png)

### 1.2 函数的概念 {#chapter-01-s2}

[![原书图文，第 17 页](../../scans/p0042/b003.png)](../../scans/p0042/b003.png)

自现代数学始于 <img class="inline-scan" src="../../scans/p0042/i001.png" alt="原书行内记号" width="145" height="62" style="width:1.689em;height:auto;vertical-align:-0.023em"> 世纪之初，函数概念便始终处于数学思维的核心地位。（莱布尼茨似乎是第一个使用“函数”一词的人。）虽然函数关系的概念在数学领域之外同样具有重要意义，但我们自然会专注于数学意义上的函数，即通过数学关系、规定或“运算”来联系数学量。数学的很大一部分以及自然科学都受函数关系的支配，因为它们在分析、几何、力学以及其他领域中无处不在。例如，理想气体的压强是密度和温度的函数；运动分子的位置是时间的函数；圆柱体的体积和表面积是其半径和高的函数。每当某些量 <img class="inline-scan" src="../notation/p0042/m001.png" alt="原书行内记号" width="227" height="77" style="width:2.645em;height:auto;vertical-align:-0.180em"> ... 的值由另一些量 <img class="inline-scan" src="../notation/p0042/m002.png" alt="原书行内记号" width="225" height="59" style="width:2.621em;height:auto;vertical-align:-0.191em"> ... 的值确定时，我们就说 <img class="inline-scan" src="../notation/p0042/m003.png" alt="原书行内记号" width="229" height="77" style="width:2.668em;height:auto;vertical-align:-0.168em"> ... 依赖于 <img class="inline-scan" src="../notation/p0042/m004.png" alt="原书行内记号" width="226" height="59" style="width:2.633em;height:auto;vertical-align:-0.191em"> ...。

[![原书图文，第 17 页](../../scans/p0042/b004.png)](../../scans/p0042/b004.png)

或为 <img class="inline-scan" src="../notation/p0042/m005.png" alt="原书行内记号" width="234" height="59" style="width:2.708em;height:auto;vertical-align:-0.201em"> 的交点。函数关系的实例由如下形式的形式表达式给出。

<img class="inline-scan" src="../../scans/p0042/i011.png" alt="原书行内记号" width="93" height="77" style="width:1.083em;height:auto;vertical-align:-0.186em">公式 <img class="inline-scan" src="../notation/p0042/m006.png" alt="原书行内记号" width="251" height="64" style="width:2.924em;height:auto;vertical-align:-0.016em"> 定义了 <img class="inline-scan" src="../notation/p0042/m007.png" alt="原书行内记号" width="57" height="61" style="width:0.664em;height:auto;vertical-align:-0.016em"> 为 <img class="inline-scan" src="../notation/p0042/m008.png" alt="原书行内记号" width="62" height="44" style="width:0.722em;height:auto;vertical-align:-0.016em"> 的函数。当 <img class="inline-scan" src="../notation/p0042/m009.png" alt="原书行内记号" width="208" height="71" style="width:2.423em;height:auto;vertical-align:-0.121em"> 时，我们可以将 <img class="inline-scan" src="../../scans/p0042/i014.png" alt="原书行内记号" width="53" height="59" style="width:0.617em;height:auto;vertical-align:-0.012em"> 解释为边长为 <img class="inline-scan" src="../../scans/p0042/i015.png" alt="原书行内记号" width="59" height="42" style="width:0.687em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../notation/p0042/m010.png" alt="原书行内记号" width="95" height="80" style="width:1.107em;height:auto;vertical-align:-0.214em"> 的正方形面积。公式

[![原书图文，第 17 页](../../scans/p0042/b005.png)](../../scans/p0042/b005.png)

对于满足 −1 ≤ x ≤ 1 的一切 x，上式把 y 定义为 x 的函数。当 x > 0 时，这个函数用直角三角形的一条直角边 x 表示另一条直角边 y，斜边长为 1。

(c) 这两个方程给每个 t 指定 x 和 y 的值，因而把 x 和 y 定义为 t 的函数。如果把 x 和 y 看作平面上一点 P 的直角坐标，把 t 看作时间，这两个方程就给出了点 P 在时刻 t 的位置，也就是说，它们描述了点 P 的运动。

[![原书图文，第 17 页](../../scans/p0042/b006.png)](../../scans/p0042/b006.png)

<img class="inline-scan" src="../notation/p0042/m029.png" alt="原书行内记号" width="99" height="79" style="width:1.153em;height:auto;vertical-align:-0.203em"> 方程 <img class="inline-scan" src="../../scans/p0042/i025.png" alt="原书行内记号" width="21" height="30" style="width:0.293em;height:auto;vertical-align:0.279em"> 感兴趣的 <img class="inline-scan" src="../../scans/p0042/i026.png" alt="原书行内记号" width="186" height="52" style="width:2.595em;height:auto;vertical-align:-0.014em"> 可在《不等式引论》中找到更多材料。

[![原书图文，第 17 页](../../scans/p0042/b007.png)](../../scans/p0042/b007.png)

由 <img class="inline-scan" src="../notation/p0042/m030.png" alt="原书行内记号" width="169" height="52" style="width:2.358em;height:auto;vertical-align:-0.032em"> Beckenbach 和 <img class="inline-scan" src="../notation/p0042/m031.png" alt="原书行内记号" width="70" height="53" style="width:0.977em;height:auto;vertical-align:-0.032em"> Bellman 著，Random House 出版，<img class="inline-scan" src="../notation/p0042/m032.png" alt="原书行内记号" width="148" height="62" style="width:2.065em;height:auto;vertical-align:-0.172em">；以及由 <img class="inline-scan" src="../notation/p0042/m033.png" alt="原书行内记号" width="75" height="52" style="width:1.047em;height:auto;vertical-align:-0.019em"> Kazarinoff 著，Random House 出版，<img class="inline-scan" src="../../scans/p0042/i028.png" alt="原书行内记号" width="146" height="52" style="width:2.037em;height:auto;vertical-align:-0.014em">。

<a id="page-43"></a>

## 第 18 页

[原始扫描页](../../scans/p0043.png)

定义 <img class="inline-scan" src="../notation/p0043/m001.png" alt="原书行内记号" width="42" height="45" style="width:0.489em;height:auto;vertical-align:-0.027em"> 和 <img class="inline-scan" src="../notation/p0043/m002.png" alt="原书行内记号" width="41" height="66" style="width:0.478em;height:auto;vertical-align:-0.027em"> 为 <img class="inline-scan" src="../notation/p0043/m003.png" alt="原书行内记号" width="45" height="42" style="width:0.524em;height:auto;vertical-align:0.008em"> 和 <img class="inline-scan" src="../notation/p0043/m004.png" alt="原书行内记号" width="42" height="60" style="width:0.489em;height:auto;vertical-align:-0.190em"> 的函数，其中 <img class="inline-scan" src="../notation/p0043/m005.png" alt="原书行内记号" width="445" height="80" style="width:5.184em;height:auto;vertical-align:-0.202em"> 成立。将 <img class="inline-scan" src="../notation/p0043/m006.png" alt="原书行内记号" width="134" height="59" style="width:1.561em;height:auto;vertical-align:-0.179em"> 和 <img class="inline-scan" src="../notation/p0043/m007.png" alt="原书行内记号" width="132" height="75" style="width:1.538em;height:auto;vertical-align:-0.144em"> 这两组数值对解释为两个点的直角坐标，我们看到方程为每个点 <img class="inline-scan" src="../notation/p0043/m008.png" alt="原书行内记号" width="180" height="81" style="width:2.097em;height:auto;vertical-align:-0.225em">（原点 <img class="inline-scan" src="../../scans/p0043/i005.png" alt="原书行内记号" width="201" height="78" style="width:2.342em;height:auto;vertical-align:-0.175em"> 除外）分配一个“像” <img class="inline-scan" src="../../scans/p0043/i006.png" alt="原书行内记号" width="197" height="78" style="width:2.295em;height:auto;vertical-align:-0.186em">。读者可以轻易验证，图像 <img class="inline-scan" src="../../scans/p0043/i007.png" alt="原书行内记号" width="177" height="78" style="width:2.062em;height:auto;vertical-align:-0.198em"> 始终位于从原点出发的同一条射线上，且其到原点的距离为“原始”或“前驱” <img class="inline-scan" src="../../scans/p0043/i008.png" alt="原书行内记号" width="177" height="78" style="width:2.062em;height:auto;vertical-align:-0.186em"> 到原点距离的倒数。我们称由用 <img class="inline-scan" src="../../scans/p0043/i011.png" alt="原书行内记号" width="148" height="57" style="width:1.724em;height:auto;vertical-align:-0.175em"> 表示 <img class="inline-scan" src="../../scans/p0043/i010.png" alt="原书行内记号" width="129" height="75" style="width:1.503em;height:auto;vertical-align:-0.151em"> 的方程将 <img class="inline-scan" src="../notation/p0043/m009.png" alt="原书行内记号" width="182" height="81" style="width:2.120em;height:auto;vertical-align:-0.226em"> 映到 <img class="inline-scan" src="../notation/p0043/m010.png" alt="原书行内记号" width="179" height="81" style="width:2.085em;height:auto;vertical-align:-0.238em"> 为“映射”。在前面的例子中，函数法则由简单的公式表示，这些公式用某些 <img class="inline-scan" src="../../scans/p0043/i012.png" alt="原书行内记号" width="265" height="63" style="width:3.087em;height:auto;vertical-align:-0.058em"> 确定某些量。出现在等式左边的量，即所谓“因变量”，是用等式右边的“自变量”来表示的。将自变量的给定值赋给因变量唯一值的数学规律称为函数。它不受这些变量 <img class="inline-scan" src="../../scans/p0043/i013.png" alt="原书行内记号" width="158" height="57" style="width:1.841em;height:auto;vertical-align:-0.198em"> 等名称的影响。在例 <img class="inline-scan" src="../../scans/p0043/i014.png" alt="原书行内记号" width="34" height="40" style="width:0.396em;height:auto;vertical-align:0.000em"> 中，我们有一个独立变量 <img class="inline-scan" src="../../scans/p0043/i015.png" alt="原书行内记号" width="24" height="50" style="width:0.280em;height:auto;vertical-align:-0.023em"> 和两个因变量 <img class="inline-scan" src="../../scans/p0043/i016.png" alt="原书行内记号" width="144" height="56" style="width:1.678em;height:auto;vertical-align:-0.163em">，而在例 <img class="inline-scan" src="../../scans/p0043/i017.png" alt="原书行内记号" width="48" height="62" style="width:0.559em;height:auto;vertical-align:0.000em"> 中，有两个独立变量 <img class="inline-scan" src="../../scans/p0043/i018.png" alt="原书行内记号" width="131" height="57" style="width:1.526em;height:auto;vertical-align:-0.186em"> 和两个因变量 <img class="inline-scan" src="../../scans/p0043/i019.png" alt="原书行内记号" width="146" height="74" style="width:1.701em;height:auto;vertical-align:-0.163em">。

<img class="inline-scan" src="../notation/p0043/m011.png" alt="原书行内记号" width="45" height="58" style="width:0.524em;height:auto;vertical-align:-0.202em"> 对 <img class="inline-scan" src="../notation/p0043/m012.png" alt="原书行内记号" width="44" height="40" style="width:0.513em;height:auto;vertical-align:0.008em"> 的函数依赖关系，常简表为 <img class="inline-scan" src="../../scans/p0043/i021.png" alt="原书行内记号" width="84" height="75" style="width:0.979em;height:auto;vertical-align:-0.198em"> 是 <img class="inline-scan" src="../../scans/p0043/i022.png" alt="原书行内记号" width="136" height="62" style="width:1.584em;height:auto;vertical-align:-0.035em"> 的函数。

[![原书图文，第 18 页](../../scans/p0043/b001.png)](../../scans/p0043/b001.png)

定义域与值域 <img class="inline-scan" src="../notation/p0043/m013.png" alt="原书行内记号" width="135" height="79" style="width:1.723em;height:auto;vertical-align:-0.235em"> 函数 我们通常将自变量几何地解释为低维或高维空间中点的坐标。在例 <img class="inline-scan" src="../notation/p0043/m014.png" alt="原书行内记号" width="40" height="64" style="width:0.466em;height:auto;vertical-align:-0.027em"> 中，这将是 <i>x</i> 轴上的一点，在例 <img class="inline-scan" src="../../scans/p0043/i025.png" alt="原书行内记号" width="47" height="61" style="width:0.548em;height:auto;vertical-align:-0.012em"> 中则是 <i>x,y</i> 平面内的一点。有时，自变量可以自由地取所有值，如例子 <img class="inline-scan" src="../notation/p0043/m015.png" alt="原书行内记号" width="43" height="43" style="width:0.501em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0043/m016.png" alt="原书行内记号" width="53" height="43" style="width:0.617em;height:auto;vertical-align:-0.028em"> 所示。然而，通常情况是存在一些限制，无论是内在的还是外加的，因此我们的函数并非对所有值都有定义。函数的值域或函数有定义的点集构成该函数的“定义域”。在例 <img class="inline-scan" src="../../scans/p0043/i028.png" alt="原书行内记号" width="42" height="42" style="width:0.489em;height:auto;vertical-align:-0.012em"> 中，定义域是整个 <img class="inline-scan" src="../notation/p0043/m017.png" alt="原书行内记号" width="229" height="76" style="width:2.668em;height:auto;vertical-align:-0.156em">；在 <img class="inline-scan" src="../notation/p0043/m018.png" alt="原书行内记号" width="41" height="64" style="width:0.478em;height:auto;vertical-align:-0.016em"> 中，区间为 <img class="inline-scan" src="../notation/p0043/m019.png" alt="原书行内记号" width="464" height="78" style="width:5.406em;height:auto;vertical-align:-0.203em">；在 <img class="inline-scan" src="../notation/p0043/m020.png" alt="原书行内记号" width="35" height="44" style="width:0.408em;height:auto;vertical-align:-0.028em"> 中，定义域是整个 <img class="inline-scan" src="../../scans/p0043/i031.png" alt="原书行内记号" width="205" height="73" style="width:2.388em;height:auto;vertical-align:-0.140em">；而在 <img class="inline-scan" src="../../scans/p0043/i032.png" alt="原书行内记号" width="49" height="64" style="width:0.571em;height:auto;vertical-align:-0.012em"> 中，为 <i>x,y</i> 平面上除原点外的点。

对于定义域中的每一点 <img class="inline-scan" src="../../scans/p0043/i034.png" alt="原书行内记号" width="55" height="58" style="width:0.641em;height:auto;vertical-align:-0.012em">，我们的函数赋予确定的值。

[![原书图文，第 18 页](../../scans/p0043/b002.png)](../../scans/p0043/b002.png)

<img class="inline-scan" src="../../scans/p0043/i035.png" alt="原书行内记号" width="21" height="30" style="width:0.293em;height:auto;vertical-align:0.279em"> 稍后我们将逐渐认识到，有必要考虑那些不能通过简单公式表示的函数。[第 25 页](chapter-01.md#page-50) <img class="inline-scan" src="../../scans/p0043/i037.png" alt="原书行内记号" width="22" height="30" style="width:0.307em;height:auto;vertical-align:0.265em"> 这种说法在科学中运用自如，但一些更为拘泥于形式的著作则避免使用。当它不与实质相关时，因过分关注琐碎的“精确”而自找麻烦是没有意义的。

<a id="page-44"></a>

## 第 19 页

[原始扫描页](../../scans/p0044.png)

对于因变量。这些值也可以解释为点 <img class="inline-scan" src="../../scans/p0044/i001.png" alt="原书行内记号" width="77" height="75" style="width:0.915em;height:auto;vertical-align:-0.190em">（即 <img class="inline-scan" src="../../scans/p0044/i002.png" alt="原书行内记号" width="71" height="58" style="width:0.844em;height:auto;vertical-align:0.000em"> 的像）的坐标。我们说，<img class="inline-scan" src="../../scans/p0044/i003.png" alt="原书行内记号" width="56" height="57" style="width:0.665em;height:auto;vertical-align:0.000em"> 经由我们的函数“映”到点 <img class="inline-scan" src="../../scans/p0044/i004.png" alt="原书行内记号" width="76" height="76" style="width:0.903em;height:auto;vertical-align:-0.214em">。因此，在例 <img class="inline-scan" src="../../scans/p0044/i005.png" alt="原书行内记号" width="47" height="62" style="width:0.558em;height:auto;vertical-align:-0.024em"> 中，<i>x,y</i> 平面中的点 <img class="inline-scan" src="../../scans/p0044/i006.png" alt="原书行内记号" width="337" height="77" style="width:4.004em;height:auto;vertical-align:-0.202em"> 被映到 <i>a,b</i> 平面中的点 <img class="inline-scan" src="../../scans/p0044/i008.png" alt="原书行内记号" width="360" height="81" style="width:4.277em;height:auto;vertical-align:-0.202em">。像点 <img class="inline-scan" src="../../scans/p0044/i010.png" alt="原书行内记号" width="58" height="75" style="width:0.689em;height:auto;vertical-align:-0.190em"> 构成函数的值域。<img class="inline-scan" src="../notation/p0044/m001.png" alt="原书行内记号" width="24" height="38" style="width:0.285em;height:auto;vertical-align:0.269em"> 每一个

[![原书图文，第 19 页](../../scans/p0044/b001.png)](../../scans/p0044/b001.png)

<img class="inline-scan" src="../notation/p0044/m002.png" alt="原书行内记号" width="60" height="78" style="width:0.713em;height:auto;vertical-align:-0.241em"> 在取值范围内是函数定义域中一个（或多个）点的像。

在例 <img class="inline-scan" src="../../scans/p0044/i012.png" alt="原书行内记号" width="35" height="42" style="width:0.416em;height:auto;vertical-align:-0.012em"> 中，<img class="inline-scan" src="../../scans/p0044/i013.png" alt="原书行内记号" width="184" height="62" style="width:2.186em;height:auto;vertical-align:0.000em"> 上的点映为 <i>x,y</i> 平面上的点。<img class="inline-scan" src="../notation/p0044/m004.png" alt="原书行内记号" width="185" height="64" style="width:2.198em;height:auto;vertical-align:-0.039em"> 被映射到 <i>x,y</i> 平面。但并非 <i>x,y</i> 平面上的每一点都作为像出现，只有满足 <img class="inline-scan" src="../notation/p0044/m006.png" alt="原书行内记号" width="336" height="78" style="width:3.992em;height:auto;vertical-align:-0.219em"> 的那些点。因此，该映射的值域为抛物线 <img class="inline-scan" src="../../scans/p0044/i019.png" alt="原书行内记号" width="334" height="76" style="width:3.968em;height:auto;vertical-align:-0.190em">。我们说，<img class="inline-scan" src="../notation/p0044/m007.png" alt="原书行内记号" width="185" height="64" style="width:2.198em;height:auto;vertical-align:-0.040em"> 映到抛物线 <img class="inline-scan" src="../../scans/p0044/i021.png" alt="原书行内记号" width="332" height="76" style="width:3.945em;height:auto;vertical-align:-0.178em">，其意义在于像点填满该抛物线。

在例 <img class="inline-scan" src="../../scans/p0044/i022.png" alt="原书行内记号" width="46" height="62" style="width:0.547em;height:auto;vertical-align:-0.024em"> 中，值域由 <img class="inline-scan" src="../../scans/p0044/i023.png" alt="原书行内记号" width="176" height="78" style="width:2.091em;height:auto;vertical-align:-0.202em"> 中的点组成，这些点位于 <i>a,b</i> 平面。

[![原书图文，第 19 页](../../scans/p0044/b002.png)](../../scans/p0044/b002.png)

其坐标可写成 <a class="formula-context" data-focus="0.68751,0.00000,0.98290,0.50025" href="../../scans/p0044/b002.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0044/expr-db9742715949f3.png" alt="原书行内公式" width="388" height="84" style="width:4.610em;height:auto;vertical-align:-0.266em"> 的形式，其中 <img class="inline-scan" src="../notation/p0044/expr-e1cf69274a4f7d.png" alt="原书行内公式" width="132" height="59" style="width:1.568em;height:auto;vertical-align:-0.219em"> 满足 <img class="inline-scan" src="../notation/p0044/expr-cc71d2ae52150e.png" alt="原书行内公式" width="445" height="79" style="width:5.287em;height:auto;vertical-align:-0.207em">。换言之，值域由那些点 <img class="inline-scan" src="../../scans/p0044/i025.png" alt="原书行内记号" width="177" height="79" style="width:2.103em;height:auto;vertical-align:-0.214em"> 组成，使得前述方程有解 <img class="inline-scan" src="../../scans/p0044/i026.png" alt="原书行内记号" width="196" height="79" style="width:2.329em;height:auto;vertical-align:-0.214em">。正如立即可见，值域由那些点 <img class="inline-scan" src="../notation/p0044/m008.png" alt="原书行内记号" width="178" height="80" style="width:2.115em;height:auto;vertical-align:-0.230em"> 组成，使得 <img class="inline-scan" src="../notation/p0044/m009.png" alt="原书行内记号" width="43" height="44" style="width:0.511em;height:auto;vertical-align:-0.040em"> 和 <img class="inline-scan" src="../notation/p0044/m010.png" alt="原书行内记号" width="41" height="64" style="width:0.487em;height:auto;vertical-align:-0.040em"> 不同时为零；每一个这样的点

[![原书图文，第 19 页](../../scans/p0044/b003.png)](../../scans/p0044/b003.png)

<img class="inline-scan" src="../notation/p0044/expr-d138809b364d19.png" alt="原书行内公式" width="181" height="80" style="width:2.150em;height:auto;vertical-align:-0.207em"> 是点 <img class="inline-scan" src="../notation/p0044/expr-1826791ca38785.png" alt="原书行内公式" width="1176" height="84" style="width:13.972em;height:auto;vertical-align:-0.207em"> 的像；于是，<i>x,y</i> 平面中的每一个几何图形都被映射到相应的

[![原书图文，第 19 页](../../scans/p0044/b004.png)](../../scans/p0044/b004.png)

图 <img class="inline-scan" src="../notation/p0044/m011.png" alt="原书行内记号" width="319" height="85" style="width:3.790em;height:auto;vertical-align:-0.290em">，由第一幅图中各点的像组成。例如，以原点为圆心的圆 <img class="inline-scan" src="../notation/p0044/expr-fdfd946bea77bf.png" alt="原书行内公式" width="443" height="79" style="width:5.263em;height:auto;vertical-align:-0.219em"> 被映到 <img class="inline-scan" src="../../scans/p0044/i031.png" alt="原书行内记号" width="336" height="84" style="width:3.992em;height:auto;vertical-align:-0.250em"> 平面上的圆 <img class="inline-scan" src="../../scans/p0044/i030.png" alt="原书行内记号" width="509" height="80" style="width:6.048em;height:auto;vertical-align:-0.202em">。如例 b 所示，本章以及后面的各章几乎总是只讨论一个自变量（记作 <img class="inline-scan" src="../../scans/p0044/i032.png" alt="原书行内记号" width="60" height="54" style="width:0.713em;height:auto;vertical-align:-0.154em">）和一个因变量（记作 <img class="inline-scan" src="../../scans/p0044/i033.png" alt="原书行内记号" width="60" height="57" style="width:0.713em;height:auto;vertical-align:-0.202em">）。² 通常，我们用其在 <img class="inline-scan" src="../../scans/p0044/i035.png" alt="原书行内记号" width="338" height="83" style="width:4.016em;height:auto;vertical-align:-0.261em"> 中的图来表示这类函数，即由那些纵坐标与横坐标 <img class="inline-scan" src="../../scans/p0044/i037.png" alt="原书行内记号" width="41" height="38" style="width:0.487em;height:auto;vertical-align:0.036em"> 之间存在指定函数关系的那些点 <img class="inline-scan" src="../../scans/p0044/i036.png" alt="原书行内记号" width="178" height="77" style="width:2.115em;height:auto;vertical-align:-0.202em"> 组成的曲线（见图 <img class="inline-scan" src="../notation/p0044/m012.png" alt="原书行内记号" width="141" height="79" style="width:1.675em;height:auto;vertical-align:-0.207em">）。例如 <img class="inline-scan" src="../notation/p0044/m013.png" alt="原书行内记号" width="41" height="64" style="width:0.487em;height:auto;vertical-align:-0.041em">，该图是半径为一、圆心位于原点的圆的上半部分。

[![原书图文，第 19 页](../../scans/p0044/b005.png)](../../scans/p0044/b005.png)

将函数解释为从定义域到 <i>x</i> 轴上的值映射到 <i>y</i> 轴上的值域，从而对函数产生不同的直观理解。我们将 <img class="inline-scan" src="../notation/p0044/m014.png" alt="原书行内记号" width="43" height="41" style="width:0.511em;height:auto;vertical-align:0.007em"> 和 <img class="inline-scan" src="../notation/p0044/m015.png" alt="原书行内记号" width="43" height="58" style="width:0.511em;height:auto;vertical-align:-0.195em"> 解释为 <i>x,y</i> 平面中同一点的坐标，而是作为两个不同、独立的数轴上的点。

[![原书图文，第 19 页](../../scans/p0044/b006.png)](../../scans/p0044/b006.png)

<img class="inline-scan" src="../../scans/p0044/i043.png" alt="原书行内记号" width="19" height="30" style="width:0.265em;height:auto;vertical-align:0.279em"> 通常为了方便，将点 <img class="inline-scan" src="../../scans/p0044/i044.png" alt="原书行内记号" width="47" height="62" style="width:0.656em;height:auto;vertical-align:-0.181em"> 称为 <img class="inline-scan" src="../../scans/p0044/i045.png" alt="原书行内记号" width="62" height="60" style="width:0.865em;height:auto;vertical-align:-0.153em"> 的“函数”，尽管在解析表示中，表达 <img class="inline-scan" src="../../scans/p0044/i046.png" alt="原书行内记号" width="50" height="61" style="width:0.698em;height:auto;vertical-align:-0.140em"> 不同坐标的多个函数是必要的。

[![原书图文，第 19 页](../../scans/p0044/b007.png)](../../scans/p0044/b007.png)

<img class="inline-scan" src="../notation/p0044/m016.png" alt="原书行内记号" width="23" height="31" style="width:0.321em;height:auto;vertical-align:0.261em"> 然而，应当从一开始就强调，多元函数在许多情况下同样自然地出现。它们将在第 <img class="inline-scan" src="../notation/p0044/m017.png" alt="原书行内记号" width="73" height="53" style="width:1.019em;height:auto;vertical-align:-0.034em"> 卷中系统地讨论。

<a id="page-45"></a>

## 第 20 页

[原始扫描页](../../scans/p0045.png)

[![原书图文，第 20 页](../../scans/p0045/b001.png)](../../scans/p0045/b001.png)

图 1.7。函数图像。

坐标轴。于是，该函数将坐标轴 <i>x</i> 上的一点 <img class="inline-scan" src="../../scans/p0045/i001.png" alt="原书行内记号" width="41" height="38" style="width:0.487em;height:auto;vertical-align:0.012em"> 映射到坐标轴 <i>y</i> 上的一点 <img class="inline-scan" src="../../scans/p0045/i003.png" alt="原书行内记号" width="41" height="57" style="width:0.487em;height:auto;vertical-align:-0.202em">。这类映射在几何中经常出现，例如“仿射”映射，它源于将一个点投影到……<img class="inline-scan" src="../../scans/p0045/i005.png" alt="原书行内记号" width="40" height="38" style="width:0.475em;height:auto;vertical-align:0.024em">在……上<i>x</i>将 - 轴映射到一个点<img class="inline-scan" src="../../scans/p0045/i007.png" alt="原书行内记号" width="41" height="57" style="width:0.487em;height:auto;vertical-align:-0.202em">在平行的<i>y</i>从中心的一条轴<img class="inline-scan" src="../../scans/p0045/i009.png" alt="原书行内记号" width="41" height="60" style="width:0.487em;height:auto;vertical-align:-0.024em">位于平面

[![原书图文，第 20 页](../../scans/p0045/b002.png)](../../scans/p0045/b002.png)

两坐标轴（见图 1.8）。此映射可如易于验证的那样，由线性函数 <img class="inline-scan" src="../notation/p0045/expr-25339b9d5ce01f.png" alt="原书行内公式" width="414" height="79" style="width:4.919em;height:auto;vertical-align:-0.194em"> 表示。图 1.8。映射。

<a id="page-46"></a>

## 第 21 页

[原始扫描页](../../scans/p0046.png)

常数 <img class="inline-scan" src="../notation/p0046/m001.png" alt="原书行内记号" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.015em"> 和 <img class="inline-scan" src="../notation/p0046/m002.png" alt="原书行内记号" width="61" height="64" style="width:0.711em;height:auto;vertical-align:-0.015em">。显然，这是一个“一对一”的映射，其中对于像 <img class="inline-scan" src="../../scans/p0046/i002.png" alt="原书行内记号" width="60" height="57" style="width:0.699em;height:auto;vertical-align:-0.175em">，存在唯一的原像 <img class="inline-scan" src="../notation/p0046/m003.png" alt="原书行内记号" width="62" height="45" style="width:0.722em;height:auto;vertical-align:-0.051em">。另一个更一般的例子是“透视映射”，它由同类型的投影定义，只是两个轴不必平行。此处，解析表达式由一个有理线性函数给出。

[![原书图文，第 21 页](../../scans/p0046/b001.png)](../../scans/p0046/b001.png)

形式 <img class="inline-scan" src="../notation/p0046/expr-7b2ff3378cd6a4.png" alt="原书行内公式" width="817" height="84" style="width:9.518em;height:auto;vertical-align:-0.226em">，其中常数为 <img class="inline-scan" src="../notation/p0046/expr-6f37e05384d72a.png" alt="原书行内公式" width="323" height="77" style="width:3.763em;height:auto;vertical-align:-0.179em">。空间中的曲面 <img class="inline-scan" src="../../scans/p0046/i004.png" alt="原书行内记号" width="51" height="60" style="width:0.594em;height:auto;vertical-align:0.000em"> 到另一曲面 <img class="inline-scan" src="../notation/p0046/m004.png" alt="原书行内记号" width="74" height="67" style="width:0.862em;height:auto;vertical-align:-0.028em"> 的投影，其中心为 <img class="inline-scan" src="../notation/p0046/m005.png" alt="原书行内记号" width="69" height="61" style="width:0.804em;height:auto;vertical-align:-0.028em">，可视为一个映射，其定义域为 S，值域落在 <img class="inline-scan" src="../../scans/p0046/i010.png" alt="原书行内记号" width="91" height="66" style="width:1.060em;height:auto;vertical-align:-0.012em"> 上。例如，我们可以将球面映射到赤道平面，通过将球面上的每一点 <img class="inline-scan" src="../../scans/p0046/i011.png" alt="原书行内记号" width="55" height="58" style="width:0.641em;height:auto;vertical-align:0.012em"> 投影到该平面上的对应点。

[![原书图文，第 21 页](../../scans/p0046/b002.png)](../../scans/p0046/b002.png)

<img class="inline-scan" src="../notation/p0046/m006.png" alt="原书行内记号" width="78" height="65" style="width:0.909em;height:auto;vertical-align:-0.004em"> 平面的北极点发出的射线（见图 <img class="inline-scan" src="../notation/p0046/m007.png" alt="原书行内记号" width="143" height="79" style="width:1.666em;height:auto;vertical-align:-0.213em">）。此映射如图 1.9 所示。球面投影。

“立体投影”是否常用于绘制地球地图。

函数作为“映射”的解释是由此类例子暗示的。

当涉及更多自变量或因变量时，通过映射来定义函数比通过图像定义更为灵活且恰当。这一事实将在第二卷中得到充分阐明。

<img class="inline-scan" src="../../scans/p0046/i013.png" alt="原书行内记号" width="62" height="61" style="width:0.752em;height:auto;vertical-align:-0.024em">函数概念的界定<img class="inline-scan" src="../notation/p0046/m008.png" alt="原书行内记号" width="42" height="43" style="width:0.509em;height:auto;vertical-align:-0.041em">连续变量。定义域与值域<img class="inline-scan" src="../notation/p0046/m009.png" alt="原书行内记号" width="42" height="43" style="width:0.509em;height:auto;vertical-align:-0.041em">函数

[![原书图文，第 21 页](../../scans/p0046/b004.png)](../../scans/p0046/b004.png)

单变量函数<img class="inline-scan" src="../../scans/p0046/i016.png" alt="原书行内记号" width="40" height="39" style="width:0.466em;height:auto;vertical-align:0.023em">分配数值<img class="inline-scan" src="../notation/p0046/m010.png" alt="原书行内记号" width="44" height="60" style="width:0.513em;height:auto;vertical-align:-0.191em">到值<img class="inline-scan" src="../notation/p0046/m011.png" alt="原书行内记号" width="62" height="44" style="width:0.722em;height:auto;vertical-align:-0.016em">函数的定义域是函数有定义的所有 <img class="inline-scan" src="../notation/p0046/m012.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:0.030em"> 值的全体。在我们最关心的情形中，函数的定义域由一个或几个区间组成（见图 <img class="inline-scan" src="../../scans/p0046/i020.png" alt="原书行内记号" width="182" height="77" style="width:2.120em;height:auto;vertical-align:-0.186em">）。因此，我们说 <img class="inline-scan" src="../../scans/p0046/i021.png" alt="原书行内记号" width="41" height="57" style="width:0.478em;height:auto;vertical-align:-0.198em"> 是连续变量的函数（与其他情况形成对比，例如，该函数可能仅在有理数或 <img class="inline-scan" src="../../scans/p0046/i022.png" alt="原书行内记号" width="86" height="78" style="width:1.002em;height:auto;vertical-align:-0.186em"> 的整数值上定义）。此处“区间”

<a id="page-47"></a>

## 第 22 页

[原始扫描页](../../scans/p0047.png)

构成定义域时，该域可能不包含其端点，并且可能在单一方向或两个方向上延伸至无穷远。¹ 因此，该函数

[![原书图文，第 22 页](../../scans/p0047/b001.png)](../../scans/p0047/b001.png)

<img class="inline-scan" src="../notation/p0047/expr-5d22f7cb3011ad.png" alt="原书行内公式" width="470" height="107" style="width:5.937em;height:auto;vertical-align:-0.195em"> 在闭区间 <img class="inline-scan" src="../notation/p0047/expr-4788b3e7de470b.png" alt="原书行内公式" width="548" height="77" style="width:6.922em;height:auto;vertical-align:-0.220em"> 上有定义，函数 <img class="inline-scan" src="../notation/p0047/expr-122a8f0374711c.png" alt="原书行内公式" width="285" height="88" style="width:3.353em;height:auto;vertical-align:-0.286em"> 在两个半无限开区间 <img class="inline-scan" src="../notation/p0047/expr-7712c4af2e65a7.png" alt="原书行内公式" width="211" height="71" style="width:2.482em;height:auto;vertical-align:-0.145em"> 和 <img class="inline-scan" src="../notation/p0047/expr-5eef0ed98aa497.png" alt="原书行内公式" width="229" height="75" style="width:2.694em;height:auto;vertical-align:-0.146em"> 上有定义，函数 <img class="inline-scan" src="../notation/p0047/expr-8a74af79b91e0d.png" alt="原书行内公式" width="235" height="78" style="width:2.765em;height:auto;vertical-align:-0.169em"> 在无限“区间” <img class="inline-scan" src="../notation/p0047/expr-49f988195e3c25.png" alt="原书行内公式" width="608" height="65" style="width:7.153em;height:auto;vertical-align:-0.122em"> 上有定义。图 1.10。函数在图形表示中的定义域与值域。

由所有 <img class="inline-scan" src="../notation/p0047/expr-1ea83ea0cc9ce5.png" alt="原书行内公式" width="62" height="57" style="width:0.729em;height:auto;vertical-align:-0.180em"> 的函数 <img class="inline-scan" src="../notation/p0047/expr-6aa38e0fc28e66.png" alt="原书行内公式" width="812" height="105" style="width:9.553em;height:auto;vertical-align:-0.239em"> 在两个分离区间 <img class="inline-scan" src="../notation/p0047/m001.png" alt="原书行内记号" width="367" height="76" style="width:4.318em;height:auto;vertical-align:-0.192em"> 和 <img class="inline-scan" src="../notation/p0047/m002.png" alt="原书行内记号" width="547" height="76" style="width:6.435em;height:auto;vertical-align:-0.192em"> 上构成。函数用符号如 <img class="inline-scan" src="../../scans/p0047/i002.png" alt="原书行内记号" width="268" height="85" style="width:3.153em;height:auto;vertical-align:-0.271em"> 等表示。与 <img class="inline-scan" src="../../scans/p0047/i003.png" alt="原书行内记号" width="42" height="38" style="width:0.494em;height:auto;vertical-align:0.012em"> 相应的、与关联的 <i>y</i> 值之间的关系，写成 <img class="inline-scan" src="../notation/p0047/expr-eb83d9f8c808c9.png" alt="原书行内公式" width="303" height="86" style="width:3.565em;height:auto;vertical-align:-0.299em"> 或 <img class="inline-scan" src="../notation/p0047/expr-f1aeaf329c4753.png" alt="原书行内公式" width="313" height="80" style="width:3.682em;height:auto;vertical-align:-0.228em"> 或 <img class="inline-scan" src="../notation/p0047/expr-05e3aed854cde8.png" alt="原书行内公式" width="326" height="86" style="width:3.835em;height:auto;vertical-align:-0.299em"> 等形式，有时也写成 <img class="inline-scan" src="../notation/p0047/m003.png" alt="原书行内记号" width="303" height="80" style="width:3.565em;height:auto;vertical-align:-0.217em"> 到 <img class="inline-scan" src="../notation/p0047/m004.png" alt="原书行内记号" width="307" height="67" style="width:3.612em;height:auto;vertical-align:-0.040em">，即 <img class="inline-scan" src="../notation/p0047/m005.png" alt="原书行内记号" width="43" height="59" style="width:0.506em;height:auto;vertical-align:-0.205em"> 依赖于 <img class="inline-scan" src="../notation/p0047/m006.png" alt="原书行内记号" width="61" height="45" style="width:0.718em;height:auto;vertical-align:-0.040em">。例如，如果 <img class="inline-scan" src="../notation/p0047/m007.png" alt="原书行内记号" width="153" height="87" style="width:1.800em;height:auto;vertical-align:-0.275em"> 由表达式 <img class="inline-scan" src="../notation/p0047/expr-88fe5b4cacfd52.png" alt="原书行内公式" width="228" height="72" style="width:2.682em;height:auto;vertical-align:-0.098em"> 定义，那么 <a class="formula-context" data-focus="0.49995,0.39292,0.97997,0.59490" href="../../scans/p0047/b002.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书图文，第 22 页](../../scans/p0047/b002.png)](../../scans/p0047/b002.png)

<img class="inline-scan" src="../../scans/p0047/i005.png" alt="原书行内记号" width="21" height="31" style="width:0.286em;height:auto;vertical-align:0.273em"> 通常，我们将“区间”一词保留用于指“有界”的，即具有确定有限端点的“有限”区间；此时，可以用“凸集”一词来表示文中使用的更为广泛的概念，后者指这样的集合：若集合中包含两个点，则必须包含其间的所有点。

<img class="inline-scan" src="../../scans/p0047/i006.png" alt="原书行内记号" width="21" height="31" style="width:0.286em;height:auto;vertical-align:0.259em"> 在此记法中，我们试图强调变量，而不像用符号 <a class="formula-context" data-focus="0.67855,0.00000,0.69160,0.24422" href="../../scans/p0047/b003.png" aria-label="在原书图中定位此式">见原式</a> 那样显式地表示函数运算。记法

[![原书图文，第 22 页](../../scans/p0047/b003.png)](../../scans/p0047/b003.png)

对于将 <img class="inline-scan" src="../notation/p0047/expr-4eb5b116d635b3.png" alt="原书行内公式" width="39" height="35" style="width:0.532em;height:auto;vertical-align:0.009em"> 映到 <a class="formula-context" data-focus="0.51004,0.70823,0.52424,0.96330" href="../../scans/p0047/b003.png" aria-label="在原书图中定位此式">见原式</a> 的函数 <img class="inline-scan" src="../notation/p0047/expr-2f826326758243.png" alt="原书行内公式" width="51" height="77" style="width:0.695em;height:auto;vertical-align:-0.318em">，有时也会遇到。

<a id="page-48"></a>

## 第 23 页

[原始扫描页](../../scans/p0048.png)

函数关系的性质 在函数的一般定义 <img class="inline-scan" src="../../scans/p0048/i001.png" alt="原书行内记号" width="151" height="85" style="width:1.759em;height:auto;vertical-align:-0.280em"> 中，并未说明当自变量给定时，因变量是如何通过何种关系被确定的。如前所述，通常

[![原书图文，第 23 页](../../scans/p0048/b001.png)](../../scans/p0048/b001.png)

函数由形如 <a class="formula-context" data-focus="0.88904,0.00000,0.98838,0.46166" href="../../scans/p0048/b001.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0048/expr-2a7c3b73fc66ca.png" alt="原书行内公式" width="230" height="73" style="width:2.680em;height:auto;vertical-align:-0.075em"> 或 <img class="inline-scan" src="../notation/p0048/expr-7ef24ee74a4934.png" alt="原书行内公式" width="721" height="114" style="width:8.400em;height:auto;vertical-align:-0.249em"> 的简单表达式以“闭式”给出，在微积分的早期，数学家们通常将此类显式表达式理解为

[![原书图文，第 23 页](../../scans/p0048/b002.png)](../../scans/p0048/b002.png)

函数。机械装置经常产生几何曲线或图 1.11。

随后定义函数的图。一个显著的例子是摆线，即一个固定于圆上的点沿 <i>x</i> 轴滚动时所描绘出的曲线（见图 <img class="inline-scan" src="../../scans/p0048/i003.png" alt="原书行内记号" width="182" height="77" style="width:2.120em;height:auto;vertical-align:-0.198em">）。其函数解析表达式将稍后给出（见 [第 328 页](chapter-04.md#page-353)）。从逻辑上讲，我们并不局限于几何或机械生成的函数。任何将 <img class="inline-scan" src="../../scans/p0048/i006.png" alt="原书行内记号" width="41" height="38" style="width:0.478em;height:auto;vertical-align:0.000em"> 的值赋予 <img class="inline-scan" src="../../scans/p0048/i005.png" alt="原书行内记号" width="41" height="57" style="width:0.478em;height:auto;vertical-align:-0.163em"> 值的法则，即构成一个函数。在某些理论研究中，函数概念的广泛性或模糊性，实际上是一种优势。然而，对于应用，特别是在微积分中，函数的广义概念是不必要的宽泛。为了使有意义的数学发展成为可能，通过给 <img class="inline-scan" src="../../scans/p0048/i008.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.035em"> 分配 <img class="inline-scan" src="../../scans/p0048/i007.png" alt="原书行内记号" width="42" height="56" style="width:0.489em;height:auto;vertical-align:-0.175em"> 的值的“任意”对应法则必须受到根本性的限制。在过去的一个半世纪里，数学家们已经认识到并精确地表述了必须施加于过于一般的概念之上的基本限制，以便获得那些确实具有人们直觉上期望的有用性质的函数。

<a id="page-49"></a>

## 第 24 页

[原始扫描页](../../scans/p0049.png)

[![原书图文，第 24 页](../../scans/p0049/b001.png)](../../scans/p0049/b001.png)

<a class="formula-context" data-focus="0.01426,0.05313,0.03163,0.96222" href="../../scans/p0049/b001.png" aria-label="在原书图中定位此式">见原式</a> 函数的扩展定义域或限制定义域 即使对于由显式公式给出的函数，也必须认识到，对函数的任何完整描述都必须包括对函数定义域的说明。对于我们要讨论的由 <img class="inline-scan" src="../notation/p0049/m002.png" alt="原书行内记号" width="344" height="87" style="width:4.170em;height:auto;vertical-align:-0.319em"> 描述的函数 <img class="inline-scan" src="../notation/p0049/m001.png" alt="原书行内记号" width="55" height="80" style="width:0.667em;height:auto;vertical-align:-0.295em">，

[![原书图文，第 24 页](../../scans/p0049/b002.png)](../../scans/p0049/b002.png)

<img class="inline-scan" src="../notation/p0049/expr-a7609709b8bf1f.png" alt="原书行内公式" width="387" height="63" style="width:4.691em;height:auto;vertical-align:-0.077em"> 并非严格等同于由 <img class="inline-scan" src="../notation/p0049/expr-4540fcec59a4cc.png" alt="原书行内公式" width="348" height="87" style="width:4.218em;height:auto;vertical-align:-0.320em"> 定义的、定义域为 <img class="inline-scan" src="../notation/p0049/expr-90bebf7939b157.png" alt="原书行内公式" width="931" height="83" style="width:11.285em;height:auto;vertical-align:-0.296em"> 的函数 <img class="inline-scan" src="../notation/p0049/expr-7eead77538038c.png" alt="原书行内公式" width="51" height="63" style="width:0.618em;height:auto;vertical-align:-0.295em">，且 <img class="inline-scan" src="../notation/p0049/expr-ae9316c25e96ab.png" alt="原书行内公式" width="139" height="79" style="width:1.685em;height:auto;vertical-align:-0.284em"> 与 <img class="inline-scan" src="../../scans/p0049/i005.png" alt="原书行内记号" width="344" height="58" style="width:4.170em;height:auto;vertical-align:-0.048em"> 在两者均有定义的区间内取值相同。一般地，如果在 <img class="inline-scan" src="../notation/p0049/m006.png" alt="原书行内记号" width="56" height="81" style="width:0.679em;height:auto;vertical-align:-0.308em"> 有定义的每一点上，<img class="inline-scan" src="../notation/p0049/m007.png" alt="原书行内记号" width="52" height="62" style="width:0.630em;height:auto;vertical-align:-0.296em"> 也有定义并取相同的值，那么就称函数 <img class="inline-scan" src="../notation/p0049/m003.png" alt="原书行内记号" width="55" height="80" style="width:0.667em;height:auto;vertical-align:-0.307em"> 是函数 <img class="inline-scan" src="../notation/p0049/m004.png" alt="原书行内记号" width="51" height="62" style="width:0.618em;height:auto;vertical-align:-0.307em"> 的一个“限制”（或称 <img class="inline-scan" src="../notation/p0049/m005.png" alt="原书行内记号" width="52" height="62" style="width:0.630em;height:auto;vertical-align:-0.307em"> 是 f 的一个“延拓”）。当然，同一个函数 <img class="inline-scan" src="../notation/p0049/m008.png" alt="原书行内记号" width="55" height="81" style="width:0.667em;height:auto;vertical-align:-0.284em"> 可以由许多不同的函数限制而来。在上述例子中，<img class="inline-scan" src="../notation/p0049/m009.png" alt="原书行内记号" width="56" height="82" style="width:0.679em;height:auto;vertical-align:-0.296em"> 也是函数 <img class="inline-scan" src="../notation/p0049/m010.png" alt="原书行内记号" width="39" height="59" style="width:0.473em;height:auto;vertical-align:-0.017em"> 的一个限制。

[![原书图文，第 24 页](../../scans/p0049/b003.png)](../../scans/p0049/b003.png)

由 <img class="inline-scan" src="../notation/p0049/expr-be8ddc97f0f099.png" alt="原书行内公式" width="308" height="77" style="width:3.733em;height:auto;vertical-align:-0.210em"> 定义，在 <img class="inline-scan" src="../notation/p0049/expr-6374b45a697a11.png" alt="原书行内公式" width="787" height="77" style="width:9.539em;height:auto;vertical-align:-0.198em"> 上，在 <img class="inline-scan" src="../notation/p0049/expr-7671daffdef7be.png" alt="原书行内公式" width="422" height="66" style="width:5.115em;height:auto;vertical-align:-0.137em"> 上。事实上，此例说明了与限制函数形成过程相反的过程，该过程可称为“拼接”；我们可以通过在不同的定义域部分简单地用不同的显式表达式来定义它们，从而生成新的函数。

[![原书图文，第 24 页](../../scans/p0049/b004.png)](../../scans/p0049/b004.png)

<img class="inline-scan" src="../../scans/p0049/i021.png" alt="原书行内记号" width="55" height="42" style="width:0.660em;height:auto;vertical-align:-0.036em"> 图表示法。单调函数

[![原书图文，第 24 页](../../scans/p0049/b005.png)](../../scans/p0049/b005.png)

解析几何的基本思想是，将一个由某些几何性质定义的曲线，给予解析表示。这通常通过将其中一个直角坐标，例如 <img class="inline-scan" src="../../scans/p0049/i022.png" alt="原书行内记号" width="60" height="58" style="width:0.727em;height:auto;vertical-align:-0.182em">，视为另一个坐标 <img class="inline-scan" src="../../scans/p0049/i024.png" alt="原书行内记号" width="70" height="56" style="width:0.848em;height:auto;vertical-align:-0.158em"> 的函数 <img class="inline-scan" src="../../scans/p0049/i023.png" alt="原书行内记号" width="304" height="84" style="width:3.685em;height:auto;vertical-align:-0.267em"> 来实现；例如，抛物线由函数 <img class="inline-scan" src="../notation/p0049/expr-d1a3659d597617.png" alt="原书行内公式" width="254" height="79" style="width:3.079em;height:auto;vertical-align:-0.211em"> 表示，即

[![原书图文，第 24 页](../../scans/p0049/b006.png)](../../scans/p0049/b006.png)

以原点为圆心、半径为 1 的圆则由 y = √(1 − x²) 和 y = −√(1 − x²) 两个函数表示。在第一个例子中，函数可以定义在无限区间 −∞ < x < ∞ 上。在第二个例子中，必须限于区间 −1 ≤ x ≤ 1，因为函数在这个区间之外没有意义。¹

反之，如果从几何定义的曲线出发，

[![原书图文，第 24 页](../../scans/p0049/b007.png)](../../scans/p0049/b007.png)

我们考虑一个解析给出的函数 <img class="inline-scan" src="../notation/p0049/m016.png" alt="原书行内记号" width="303" height="80" style="width:3.673em;height:auto;vertical-align:-0.235em">，我们可以用通常的直角坐标系统 <img class="inline-scan" src="../notation/p0049/m019.png" alt="原书行内记号" width="110" height="79" style="width:1.333em;height:auto;vertical-align:-0.235em"> 图形地表示 <img class="inline-scan" src="../notation/p0049/m017.png" alt="原书行内记号" width="43" height="58" style="width:0.521em;height:auto;vertical-align:-0.211em"> 对 <img class="inline-scan" src="../notation/p0049/m018.png" alt="原书行内记号" width="45" height="41" style="width:0.545em;height:auto;vertical-align:-0.005em"> 的函数依赖关系 <img class="inline-scan" src="../notation/p0049/m020.png" alt="原书行内记号" width="142" height="79" style="width:1.721em;height:auto;vertical-align:-0.223em">。如果对于每一个横坐标 <img class="inline-scan" src="../../scans/p0049/i028.png" alt="原书行内记号" width="42" height="38" style="width:0.509em;height:auto;vertical-align:0.000em">，我们取相应的纵坐标 <img class="inline-scan" src="../../scans/p0049/i029.png" alt="原书行内记号" width="323" height="78" style="width:3.915em;height:auto;vertical-align:-0.206em">，我们就得到函数的几何表示。对函数概念所施加的限制，应确保其几何表示具有“合理”几何曲线的形状。诚然，这表达的是一种直觉感受，而非严格的数学条件。然而，我们将很快提出诸如连续性、可微性等条件，这些条件保证函数的图像是一条具有……的曲线。

[![原书图文，第 24 页](../../scans/p0049/b008.png)](../../scans/p0049/b008.png)

<img class="inline-scan" src="../../scans/p0049/i030.png" alt="原书行内记号" width="20" height="30" style="width:0.289em;height:auto;vertical-align:0.304em"> 我们通常不考虑 <img class="inline-scan" src="../notation/p0049/m021.png" alt="原书行内记号" width="39" height="35" style="width:0.564em;height:auto;vertical-align:0.024em"> 和 <img class="inline-scan" src="../notation/p0049/m022.png" alt="原书行内记号" width="55" height="49" style="width:0.795em;height:auto;vertical-align:-0.164em"> 的虚数或复数值。

<a id="page-50"></a>

## 第 25 页

[原始扫描页](../../scans/p0050.png)

被几何直观化。如果允许诸如以下这样的“病态”函数，情况便不会如此：对于每一个有理数 <img class="inline-scan" src="../../scans/p0050/i001.png" alt="原书行内记号" width="61" height="54" style="width:0.747em;height:auto;vertical-align:-0.196em">，函数 <img class="inline-scan" src="../../scans/p0050/i002.png" alt="原书行内记号" width="41" height="57" style="width:0.502em;height:auto;vertical-align:-0.196em"> 的值为 <img class="inline-scan" src="../../scans/p0050/i003.png" alt="原书行内记号" width="61" height="72" style="width:0.747em;height:auto;vertical-align:-0.147em">；对于每一个无理数 <img class="inline-scan" src="../../scans/p0050/i004.png" alt="原书行内记号" width="60" height="53" style="width:0.735em;height:auto;vertical-align:-0.171em">，<img class="inline-scan" src="../notation/p0050/m001.png" alt="原书行内记号" width="43" height="58" style="width:0.527em;height:auto;vertical-align:-0.212em"> 的值为 <img class="inline-scan" src="../notation/p0050/m002.png" alt="原书行内记号" width="61" height="62" style="width:0.747em;height:auto;vertical-align:-0.028em">。该函数规定为每个 <img class="inline-scan" src="../../scans/p0050/i007.png" alt="原书行内记号" width="70" height="55" style="width:0.857em;height:auto;vertical-align:-0.171em"> 赋予 <img class="inline-scan" src="../../scans/p0050/i006.png" alt="原书行内记号" width="41" height="57" style="width:0.502em;height:auto;vertical-align:-0.220em"> 的一个确定值，但在每一个 <img class="inline-scan" src="../../scans/p0050/i008.png" alt="原书行内记号" width="61" height="54" style="width:0.747em;height:auto;vertical-align:-0.159em"> 的区间内，无论该区间多么小，<img class="inline-scan" src="../../scans/p0050/i009.png" alt="原书行内记号" width="42" height="56" style="width:0.514em;height:auto;vertical-align:-0.208em"> 的值都会从 <img class="inline-scan" src="../notation/p0050/m003.png" alt="原书行内记号" width="43" height="62" style="width:0.527em;height:auto;vertical-align:-0.028em"> 跳到 <img class="inline-scan" src="../notation/p0050/m004.png" alt="原书行内记号" width="26" height="63" style="width:0.318em;height:auto;vertical-align:-0.016em"> 并返回，且这种跳跃发生无限多次。本例说明，一般的无限制函数概念可能导致我们不会将其视为曲线的图形。

多值函数

[![原书图文，第 25 页](../../scans/p0050/b001.png)](../../scans/p0050/b001.png)

我们仅考虑如下函数 <img class="inline-scan" src="../notation/p0050/m005.png" alt="原书行内记号" width="302" height="81" style="width:3.698em;height:auto;vertical-align:-0.238em">：对定义域中的每一个 <img class="inline-scan" src="../notation/p0050/m007.png" alt="原书行内记号" width="43" height="40" style="width:0.527em;height:auto;vertical-align:-0.017em"> 值，它都唯一地确定一个 <img class="inline-scan" src="../notation/p0050/m006.png" alt="原书行内记号" width="44" height="59" style="width:0.539em;height:auto;vertical-align:-0.201em"> 值，例如 <img class="inline-scan" src="../notation/p0050/m008.png" alt="原书行内记号" width="237" height="77" style="width:2.902em;height:auto;vertical-align:-0.189em"> 或 <img class="inline-scan" src="../notation/p0050/m009.png" alt="原书行内记号" width="350" height="77" style="width:4.286em;height:auto;vertical-align:-0.189em"> 所示的函数。然而，对于几何上描述的曲线，可能会出现如下情况，例如

[![原书图文，第 25 页](../../scans/p0050/b002.png)](../../scans/p0050/b002.png)

圆 <img class="inline-scan" src="../notation/p0050/expr-19dd6e8cd4d82c.png" alt="原书行内公式" width="448" height="78" style="width:5.486em;height:auto;vertical-align:-0.225em">，整条曲线不能由单一（单值）函数给出，而需要多个函数——在

[![原书图文，第 25 页](../../scans/p0050/b003.png)](../../scans/p0050/b003.png)

圆的情况，两个函数 <img class="inline-scan" src="../notation/p0050/expr-f7d14fba19c84c.png" alt="原书行内公式" width="473" height="105" style="width:5.792em;height:auto;vertical-align:-0.188em"> 和 <a class="formula-context" data-focus="0.76044,0.06327,0.92082,0.35494" href="../../scans/p0050/b003.png" aria-label="在原书图中定位此式">见原式</a>对于双曲线 <img class="inline-scan" src="../notation/p0050/m010.png" alt="原书行内记号" width="448" height="78" style="width:5.486em;height:auto;vertical-align:-0.213em"> 同样成立，它由两个函数 <img class="inline-scan" src="../notation/p0050/m011.png" alt="原书行内记号" width="467" height="105" style="width:5.718em;height:auto;vertical-align:-0.189em"> 和 <img class="inline-scan" src="../notation/p0050/m012.png" alt="原书行内记号" width="568" height="105" style="width:6.955em;height:auto;vertical-align:-0.176em"> 表示。因此，这样的曲线并不能唯一地确定相应的函数。有时人们说，该曲线由一个多值函数表示。

[![原书图文，第 25 页](../../scans/p0050/b004.png)](../../scans/p0050/b004.png)

函数；表示该函数的各个单独函数随后称为属于该曲线的多值函数的单值分支。为了清晰起见，我们将始终用“函数”一词指代单值函数。例如，符号 <img class="inline-scan" src="../notation/p0050/m013.png" alt="原书行内记号" width="113" height="100" style="width:1.384em;height:auto;vertical-align:-0.163em">（表示

[![原书图文，第 25 页](../../scans/p0050/b005.png)](../../scans/p0050/b005.png)

x ≥ 0）时，它总表示平方等于 x 的那个非负数。如果一条曲线是一个函数的图像，那么每条平行于 y 轴 的直线与它至多有一个交点，因为定义域中的每一点 x 只对应一个 y 值。单位圆由两个函数 y = √(1 − x²) 和 y = −√(1 − x²) 表示，

[![原书图文，第 25 页](../../scans/p0050/b006.png)](../../scans/p0050/b006.png)

被这样的平行于 <i>y</i> 轴的直线在多于一点处相交。曲线中对应于不同单值分支的部分，有时彼此相连，使得整条曲线成为一个单一的图形，可以用一笔画出，例如圆 <img class="inline-scan" src="../notation/p0050/m018.png" alt="原书行内记号" width="110" height="81" style="width:1.347em;height:auto;vertical-align:-0.225em"> 图 <img class="inline-scan" src="../notation/p0050/m019.png" alt="原书行内记号" width="193" height="79" style="width:2.363em;height:auto;vertical-align:-0.213em">；另一方面，这些部分也可能完全分离，如双曲线 <img class="inline-scan" src="../notation/p0050/m020.png" alt="原书行内记号" width="109" height="80" style="width:1.335em;height:auto;vertical-align:-0.189em"> 图 <img class="inline-scan" src="../notation/p0050/m021.png" alt="原书行内记号" width="182" height="79" style="width:2.229em;height:auto;vertical-align:-0.201em"> 所示。让我们考虑函数图形表示的进一步例子。

<a id="page-51"></a>

## 第 26 页

[原始扫描页](../../scans/p0051.png)

[![原书图文，第 26 页](../../scans/p0051/b001.png)](../../scans/p0051/b001.png)

图 1.12（左）和图 1.13（右）。

<img class="inline-scan" src="../../scans/p0051/i001.png" alt="原书行内记号" width="161" height="78" style="width:1.876em;height:auto;vertical-align:-0.198em"> 与 <img class="inline-scan" src="../../scans/p0051/i002.png" alt="原书行内记号" width="62" height="55" style="width:0.722em;height:auto;vertical-align:-0.151em"> 成正比。

[![原书图文，第 26 页](../../scans/p0051/b002.png)](../../scans/p0051/b002.png)

图（见图 1.14）是一条通过坐标原点的直线。

<img class="inline-scan" src="../notation/p0051/m001.png" alt="原书行内记号" width="162" height="81" style="width:1.887em;height:auto;vertical-align:-0.260em"> 是 <img class="inline-scan" src="../notation/p0051/m002.png" alt="原书行内记号" width="64" height="57" style="width:0.746em;height:auto;vertical-align:-0.190em"> 的“线性函数”。图 1.14。线性函数。

<a id="page-52"></a>

## 第 27 页

[原始扫描页](../../scans/p0052.png)

该图是一条通过点 <img class="inline-scan" src="../notation/p0052/m001.png" alt="原书行内记号" width="494" height="79" style="width:5.755em;height:auto;vertical-align:-0.156em"> 的直线，其

[![原书图文，第 27 页](../../scans/p0052/b001.png)](../../scans/p0052/b001.png)

如果 <a class="formula-context" data-focus="0.03593,0.00000,0.12568,0.98688" href="../../scans/p0052/b001.png" aria-label="在原书图中定位此式">见原式</a> 也经过点 <img class="inline-scan" src="../notation/p0052/expr-4300f91947d1bb.png" alt="原书行内公式" width="651" height="84" style="width:7.584em;height:auto;vertical-align:-0.168em">，且 <a class="formula-context" data-focus="0.90260,0.00000,1.00000,0.98688" href="../../scans/p0052/b001.png" aria-label="在原书图中定位此式">见原式</a> 是水平的。

<img class="inline-scan" src="../notation/p0052/m002.png" alt="原书行内记号" width="162" height="80" style="width:1.887em;height:auto;vertical-align:-0.261em"> 与 <img class="inline-scan" src="../notation/p0052/m003.png" alt="原书行内记号" width="63" height="57" style="width:0.734em;height:auto;vertical-align:-0.156em"> 成反比。

[![原书图文，第 27 页](../../scans/p0052/b002.png)](../../scans/p0052/b002.png)

特别是，对于 <img class="inline-scan" src="../../scans/p0052/i004.png" alt="原书行内记号" width="198" height="60" style="width:2.307em;height:auto;vertical-align:0.000em">

[![原书图文，第 27 页](../../scans/p0052/b003.png)](../../scans/p0052/b003.png)

从而

[![原书图文，第 27 页](../../scans/p0052/b004.png)](../../scans/p0052/b004.png)

图 <img class="inline-scan" src="../notation/p0052/m004.png" alt="原书行内记号" width="111" height="80" style="width:1.293em;height:auto;vertical-align:-0.214em"> <img class="inline-scan" src="../notation/p0052/m005.png" alt="原书行内记号" width="162" height="80" style="width:1.887em;height:auto;vertical-align:-0.214em"> 的图像是一条双曲线，该曲线关于坐标轴夹角平分线对称。

[![原书图文，第 27 页](../../scans/p0052/b005.png)](../../scans/p0052/b005.png)

显然，该函数在值 <a class="formula-context" data-focus="0.81790,0.05216,0.91163,1.00000" href="../../scans/p0052/b005.png" aria-label="在原书图中定位此式">见原式</a> 处无定义，因为除以零没有意义。在异常点 <img class="inline-scan" src="../notation/p0052/m006.png" alt="原书行内记号" width="229" height="75" style="width:2.668em;height:auto;vertical-align:-0.168em"> 的邻域内，该函数具有任意大的值，无论是正

[![原书图文，第 27 页](../../scans/p0052/b006.png)](../../scans/p0052/b006.png)

且为负。这是无穷间断最简单的例子，我们将在后面讨论这一概念（见第 35 页）。

图 1.15　无穷间断。

<a id="page-53"></a>

## 第 28 页

[原始扫描页](../../scans/p0053.png)

[![原书图文，第 28 页](../../scans/p0053/b001.png)](../../scans/p0053/b001.png)

图 1.16　抛物线。

<img class="inline-scan" src="../notation/p0053/m001.png" alt="原书行内记号" width="165" height="81" style="width:1.960em;height:auto;vertical-align:-0.231em"> 是 <img class="inline-scan" src="../notation/p0053/m002.png" alt="原书行内记号" width="64" height="58" style="width:0.760em;height:auto;vertical-align:-0.195em"> 的平方。

[![原书图文，第 28 页](../../scans/p0053/b002.png)](../../scans/p0053/b002.png)

众所周知，该函数由抛物线表示（参见

[![原书图文，第 28 页](../../scans/p0053/b003.png)](../../scans/p0053/b003.png)

同样，函数 <img class="inline-scan" src="../notation/p0053/m003.png" alt="原书行内记号" width="238" height="79" style="width:2.828em;height:auto;vertical-align:-0.207em"> 由所谓的立方抛物线表示（见图 1.17）。

图 1.17　三次抛物线。

<a id="page-54"></a>

## 第 29 页

[原始扫描页](../../scans/p0054.png)

单调函数 若函数在某个区间内对所有的 <img class="inline-scan" src="../../scans/p0054/i001.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em"> 取值均具有相同的值 <img class="inline-scan" src="../../scans/p0054/i002.png" alt="原书行内记号" width="209" height="58" style="width:2.435em;height:auto;vertical-align:-0.210em">，则称该函数为常数函数；它在图形上由一条水平直线表示。一个函数 <img class="inline-scan" src="../../scans/p0054/i003.png" alt="原书行内记号" width="300" height="85" style="width:3.495em;height:auto;vertical-align:-0.256em">，其中 <img class="inline-scan" src="../../scans/p0054/i004.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:-0.012em"> 值的增加总是导致 <img class="inline-scan" src="../../scans/p0054/i005.png" alt="原书行内记号" width="40" height="56" style="width:0.466em;height:auto;vertical-align:-0.186em"> 值的增加，即对于

[![原书图文，第 29 页](../../scans/p0054/b001.png)](../../scans/p0054/b001.png)

（即只要 x &lt; x′ 就有 f(x) &lt; f(x′)），称为单调递增函数；

另一方面，如果 <img class="inline-scan" src="../../scans/p0054/i006.png" alt="原书行内记号" width="41" height="40" style="width:0.478em;height:auto;vertical-align:0.035em"> 值的增加总是导致 <img class="inline-scan" src="../../scans/p0054/i007.png" alt="原书行内记号" width="61" height="56" style="width:0.711em;height:auto;vertical-align:-0.186em"> 值的减少，则称该函数为单调递减函数。这类函数由曲线表示，其

[![原书图文，第 29 页](../../scans/p0054/b002.png)](../../scans/p0054/b002.png)

当 <img class="inline-scan" src="../notation/p0054/m001.png" alt="原书行内记号" width="45" height="42" style="width:0.524em;height:auto;vertical-align:0.008em"> 遍历定义区间趋向图 1.18 时，函数始终上升或始终下降。单调函数。

递增的值（见图 <img class="inline-scan" src="../notation/p0054/m002.png" alt="原书行内记号" width="184" height="80" style="width:2.144em;height:auto;vertical-align:-0.214em">）。单调函数总是将 <img class="inline-scan" src="../../scans/p0054/i011.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.023em"> 的不同值映射为不同的 <img class="inline-scan" src="../../scans/p0054/i012.png" alt="原书行内记号" width="70" height="58" style="width:0.816em;height:auto;vertical-align:-0.175em">，即该映射是一一的。

偶函数与奇函数：若由 <img class="inline-scan" src="../../scans/p0054/i013.png" alt="原书行内记号" width="301" height="85" style="width:3.507em;height:auto;vertical-align:-0.280em"> 表示的曲线关于 <i>y</i> 轴对称，即当 <img class="inline-scan" src="../notation/p0054/m004.png" alt="原书行内记号" width="291" height="45" style="width:3.390em;height:auto;vertical-align:-0.040em"> 与 <img class="inline-scan" src="../notation/p0054/m005.png" alt="原书行内记号" width="211" height="43" style="width:2.458em;height:auto;vertical-align:-0.028em"> 时所得函数值相同

[![原书图文，第 29 页](../../scans/p0054/b003.png)](../../scans/p0054/b003.png)

我们称该函数为偶函数。例如，函数 <img class="inline-scan" src="../../scans/p0054/i016.png" alt="原书行内记号" width="235" height="77" style="width:2.738em;height:auto;vertical-align:-0.175em"> 是偶函数（见图 <img class="inline-scan" src="../../scans/p0054/i017.png" alt="原书行内记号" width="181" height="78" style="width:2.109em;height:auto;vertical-align:-0.198em">）。如果另一方面，曲线关于原点对称；也就是说，如果

[![原书图文，第 29 页](../../scans/p0054/b004.png)](../../scans/p0054/b004.png)

我们称该函数为奇函数；因此，函数 <img class="inline-scan" src="../notation/p0054/m006.png" alt="原书行内记号" width="232" height="59" style="width:2.703em;height:auto;vertical-align:-0.202em"> <img class="inline-scan" src="../../scans/p0054/i021.png" alt="原书行内记号" width="237" height="78" style="width:2.761em;height:auto;vertical-align:-0.175em">（见图 <img class="inline-scan" src="../notation/p0054/m007.png" alt="原书行内记号" width="164" height="80" style="width:1.911em;height:auto;vertical-align:-0.202em">）和 <img class="inline-scan" src="../notation/p0054/m008.png" alt="原书行内记号" width="277" height="84" style="width:3.227em;height:auto;vertical-align:-0.214em">（见图 <img class="inline-scan" src="../../scans/p0054/i023.png" alt="原书行内记号" width="161" height="78" style="width:1.876em;height:auto;vertical-align:-0.186em">）均为奇函数。

<a id="page-55"></a>

## 第 30 页

[原始扫描页](../../scans/p0055.png)

[![原书图文，第 30 页](../../scans/p0055/b001.png)](../../scans/p0055/b001.png)

图 1.19　不等式 y > x² 所表示的区域。

经常有助于考虑以下几何表示：

[![原书图文，第 30 页](../../scans/p0055/b002.png)](../../scans/p0055/b002.png)

一个不等式。例如，不等式 <img class="inline-scan" src="../notation/p0055/expr-6e093881665479.png" alt="原书行内公式" width="238" height="79" style="width:2.885em;height:auto;vertical-align:-0.199em"> 由抛物线 <img class="inline-scan" src="../notation/p0055/m001.png" alt="原书行内记号" width="238" height="78" style="width:2.885em;height:auto;vertical-align:-0.210em"> 上方的区域表示（图 <img class="inline-scan" src="../notation/p0055/m002.png" alt="原书行内记号" width="185" height="80" style="width:2.242em;height:auto;vertical-align:-0.222em">）。以原点为圆心的单位圆内部（图 <img class="inline-scan" src="../../scans/p0055/i002.png" alt="原书行内记号" width="162" height="77" style="width:1.964em;height:auto;vertical-align:-0.206em">）由不等式描述。

[![原书图文，第 30 页](../../scans/p0055/b003.png)](../../scans/p0055/b003.png)

通常，多个不等式可以描述更复杂的区域，其边界由不同的部分组成。因此，“第一”象限

[![原书图文，第 30 页](../../scans/p0055/b004.png)](../../scans/p0055/b004.png)

单位圆由如下联立不等式组描述：

（见图 1.21。）

图 1.20　不等式 x² + y² < 1 所表示的区域。

<a id="page-56"></a>

## 第 31 页

[原始扫描页](../../scans/p0056.png)

[![原书图文，第 31 页](../../scans/p0056/b001.png)](../../scans/p0056/b001.png)

图 1.21　满足 x² + y² < 1，x > 0，y > 0 的区域。

直观解释与精确解释。刚才考察的函数及其图像具有微积分中一个极为重要的性质，即连续性。直观地说，连续意味着自变量 <img class="inline-scan" src="../../scans/p0056/i001.png" alt="原书行内记号" width="43" height="53" style="width:0.521em;height:auto;vertical-align:-0.133em"> 的微小改变只会引起因变量 <img class="inline-scan" src="../notation/p0056/m001.png" alt="原书行内记号" width="302" height="81" style="width:3.661em;height:auto;vertical-align:-0.234em"> 的微小改变，y 的值不会发生跳跃。因此，函数图像连成一

[![原书图文，第 31 页](../../scans/p0056/b002.png)](../../scans/p0056/b002.png)

片段。与之相反，一个由在横坐标 <img class="inline-scan" src="../../scans/p0056/i005.png" alt="原书行内记号" width="70" height="57" style="width:0.846em;height:auto;vertical-align:-0.218em"> 处被 <img class="inline-scan" src="../../scans/p0056/i004.png" alt="原书行内记号" width="127" height="66" style="width:1.535em;height:auto;vertical-align:-0.302em"> 隔开的 <img class="inline-scan" src="../notation/p0056/m002.png" alt="原书行内记号" width="295" height="81" style="width:3.576em;height:auto;vertical-align:-0.222em"> 组成的图形，在该处表现出跳跃间断。例如，

[![原书图文，第 31 页](../../scans/p0056/b003.png)](../../scans/p0056/b003.png)

的<img class="inline-scan" src="../notation/p0056/expr-8370846297402b.png" alt="原书行内公式" width="791" height="87" style="width:9.588em;height:auto;vertical-align:-0.296em">由……定义<img class="inline-scan" src="../notation/p0056/expr-7b2f0248c09730.png" alt="原书行内公式" width="390" height="79" style="width:4.727em;height:auto;vertical-align:-0.223em">对于<img class="inline-scan" src="../notation/p0056/expr-d5fbc68556ba80.png" alt="原书行内公式" width="227" height="75" style="width:2.752em;height:auto;vertical-align:-0.175em">由<a class="formula-context" data-focus="0.87079,0.00000,0.95906,0.32706" href="../../scans/p0056/b003.png" aria-label="在原书图中定位此式">见原式</a><img class="inline-scan" src="../notation/p0056/expr-e3918a60b73fa0.png" alt="原书行内公式" width="107" height="62" style="width:1.293em;height:auto;vertical-align:-0.017em">对于<img class="inline-scan" src="../notation/p0056/expr-fe620cdfc85858.png" alt="原书行内公式" width="231" height="75" style="width:2.792em;height:auto;vertical-align:-0.174em">且<img class="inline-scan" src="../notation/p0056/expr-8466f232107baa.png" alt="原书行内公式" width="319" height="81" style="width:3.855em;height:auto;vertical-align:-0.222em">具有“跳跃”<img class="inline-scan" src="../notation/p0056/expr-ce76f78ac8fa94.png" alt="原书行内公式" width="528" height="87" style="width:6.381em;height:auto;vertical-align:-0.295em">在<img class="inline-scan" src="../notation/p0056/expr-524f84a93a3cf4.png" alt="原书行内公式" width="237" height="80" style="width:2.864em;height:auto;vertical-align:-0.222em">（见图 1.22）。

连续性这一概念隐含在日常初等数学的使用之中。每当一个函数 <img class="inline-scan" src="../../scans/p0056/i006.png" alt="原书行内记号" width="299" height="78" style="width:3.624em;height:auto;vertical-align:-0.218em"> 由表格给出时，例如对数表或三角函数表，<img class="inline-scan" src="../../scans/p0056/i007.png" alt="原书行内记号" width="42" height="56" style="width:0.509em;height:auto;vertical-align:-0.182em"> 的值只能列出独立变量 <img class="inline-scan" src="../../scans/p0056/i008.png" alt="原书行内记号" width="59" height="54" style="width:0.715em;height:auto;vertical-align:-0.145em"> 的“离散”值，比如说间隔为 <img class="inline-scan" src="../notation/p0056/m003.png" alt="原书行内记号" width="222" height="82" style="width:2.691em;height:auto;vertical-align:-0.223em"> 或 <img class="inline-scan" src="../notation/p0056/m004.png" alt="原书行内记号" width="343" height="83" style="width:4.158em;height:auto;vertical-align:-0.235em">。然而，中间 <img class="inline-scan" src="../../scans/p0056/i010.png" alt="原书行内记号" width="58" height="43" style="width:0.703em;height:auto;vertical-align:-0.024em"> 的函数值有时也是需要的。因此，我们默认为未列出的值 <img class="inline-scan" src="../../scans/p0056/i011.png" alt="原书行内记号" width="177" height="83" style="width:2.145em;height:auto;vertical-align:-0.267em"> 近似等于 <img class="inline-scan" src="../../scans/p0056/i012.png" alt="原书行内记号" width="151" height="84" style="width:1.830em;height:auto;vertical-align:-0.255em"> 的值。

[![原书图文，第 31 页](../../scans/p0056/b004.png)](../../scans/p0056/b004.png)

<img class="inline-scan" src="../../scans/p0056/i013.png" alt="原书行内记号" width="19" height="32" style="width:0.264em;height:auto;vertical-align:0.278em"> 称为“符号”或“符号函数”的 <img class="inline-scan" src="../../scans/p0056/i014.png" alt="原书行内记号" width="54" height="37" style="width:0.752em;height:auto;vertical-align:-0.014em"> <img class="inline-scan" src="../../scans/p0056/i015.png" alt="原书行内记号" width="21" height="31" style="width:0.293em;height:auto;vertical-align:0.279em">。技术上讲，“跳跃”一词仅指函数从左右两侧趋近于值，且这两个值均不与 <img class="inline-scan" src="../notation/p0056/expr-c587a26b160d8f.png" alt="原书行内公式" width="168" height="73" style="width:2.344em;height:auto;vertical-align:-0.298em"> 相符的那种间断。函数 <img class="inline-scan" src="../notation/p0056/expr-d735f94656c37d.png" alt="原书行内公式" width="236" height="67" style="width:3.293em;height:auto;vertical-align:-0.158em"> 在 <img class="inline-scan" src="../notation/p0056/m005.png" alt="原书行内记号" width="180" height="58" style="width:2.512em;height:auto;vertical-align:-0.089em"> 处表现出“无穷”间断，在 <img class="inline-scan" src="../notation/p0056/m007.png" alt="原书行内记号" width="197" height="55" style="width:2.749em;height:auto;vertical-align:-0.048em"> 处表现出 <img class="inline-scan" src="../notation/p0056/m006.png" alt="原书行内记号" width="180" height="63" style="width:2.512em;height:auto;vertical-align:-0.159em"> 类型的间断。还将讨论其他类型的间断。

[![原书图文，第 31 页](../../scans/p0056/b005.png)](../../scans/p0056/b005.png)

<a id="page-57"></a>

## 第 32 页

[原始扫描页](../../scans/p0057.png)

[![原书图文，第 32 页](../../scans/p0057/b001.png)](../../scans/p0057/b001.png)

图 1.22　函数 f(x) = sgn x。

用表中邻近的 <img class="inline-scan" src="../../scans/p0057/i001.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.035em"> 值来计算。只要表中的各个 x 值 足够密，就可以使 <img class="inline-scan" src="../../scans/p0057/i002.png" alt="原书行内记号" width="176" height="85" style="width:2.050em;height:auto;vertical-align:-0.291em"> 的近似值达到任意要求的精度。

函数 <img class="inline-scan" src="../../scans/p0057/i004.png" alt="原书行内记号" width="151" height="84" style="width:1.759em;height:auto;vertical-align:-0.268em"> 在点 <img class="inline-scan" src="../../scans/p0057/i005.png" alt="原书行内记号" width="69" height="58" style="width:0.804em;height:auto;vertical-align:-0.210em"> 处的连续性仅指：一旦 <img class="inline-scan" src="../notation/p0057/m004.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:-0.005em"> 足够接近 <img class="inline-scan" src="../notation/p0057/m005.png" alt="原书行内记号" width="87" height="59" style="width:1.014em;height:auto;vertical-align:-0.214em">，则 <img class="inline-scan" src="../../scans/p0057/i006.png" alt="原书行内记号" width="153" height="83" style="width:1.783em;height:auto;vertical-align:-0.268em"> 与数值 <img class="inline-scan" src="../notation/p0057/m003.png" alt="原书行内记号" width="181" height="87" style="width:2.109em;height:auto;vertical-align:-0.308em"> 的差任意小。“任意小地不同”和“足够接近”这两个词有些模糊，必须在定量意义上加以精确说明。

规定任意“精度范围”或“容差”，即任意正实数 <img class="inline-scan" src="../../scans/p0057/i009.png" alt="原书行内记号" width="31" height="36" style="width:0.361em;height:auto;vertical-align:0.023em">（无论多么小）。要使 f 在 <img class="inline-scan" src="../notation/p0057/m006.png" alt="原书行内记号" width="70" height="61" style="width:0.816em;height:auto;vertical-align:-0.214em"> 处连续，我们要求 <img class="inline-scan" src="../notation/p0057/m007.png" alt="原书行内记号" width="154" height="86" style="width:1.794em;height:auto;vertical-align:-0.295em"> 与 <img class="inline-scan" src="../notation/p0057/m008.png" alt="原书行内记号" width="179" height="86" style="width:2.085em;height:auto;vertical-align:-0.295em"> 之差的绝对值小于上述容许误差，即对一切充分接近 <img class="inline-scan" src="../../scans/p0057/i015.png" alt="原书行内记号" width="68" height="58" style="width:0.792em;height:auto;vertical-align:-0.186em"> 的 <img class="inline-scan" src="../notation/p0057/m010.png" alt="原书行内记号" width="45" height="41" style="width:0.524em;height:auto;vertical-align:0.008em"> 都有 <img class="inline-scan" src="../notation/p0057/m009.png" alt="原书行内记号" width="660" height="87" style="width:7.689em;height:auto;vertical-align:-0.283em">（换句话说，对所有与该点距离小于某个 <img class="inline-scan" src="../../scans/p0057/i017.png" alt="原书行内记号" width="39" height="63" style="width:0.454em;height:auto;vertical-align:0.000em"> 的 <img class="inline-scan" src="../../scans/p0057/i016.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.035em">

[![原书图文，第 32 页](../../scans/p0057/b002.png)](../../scans/p0057/b002.png)

如果我们把连续性理解为，那么我们可以最直观地理解它的含义。<a class="formula-context" data-focus="0.96638,0.47771,0.97824,1.00000" href="../../scans/p0057/b002.png" aria-label="在原书图中定位此式">见原式</a>作为将点映射到……的映射<img class="inline-scan" src="../../scans/p0057/i018.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em">在……上<i>x</i>-x 轴图像在<i>y</i>轴。

[![原书图文，第 32 页](../../scans/p0057/b003.png)](../../scans/p0057/b003.png)

任取一点<img class="inline-scan" src="../notation/p0057/expr-d91cbf338cf1db.png" alt="原书行内公式" width="71" height="61" style="width:0.827em;height:auto;vertical-align:-0.214em">在……上<i>x</i>-x 轴及其像<img class="inline-scan" src="../notation/p0057/expr-7eb9493d7e0ef0.png" alt="原书行内公式" width="357" height="81" style="width:4.159em;height:auto;vertical-align:-0.214em">（见图。<img class="inline-scan" src="../notation/p0057/expr-c26bf40cb1cadd.png" alt="原书行内公式" width="186" height="81" style="width:2.167em;height:auto;vertical-align:-0.214em">图<img class="inline-scan" src="../notation/p0057/m011.png" alt="原书行内记号" width="122" height="54" style="width:1.702em;height:auto;vertical-align:-0.032em">映射的连续性<img class="inline-scan" src="../notation/p0057/m012.png" alt="原书行内记号" width="259" height="75" style="width:3.614em;height:auto;vertical-align:-0.298em">在点<img class="inline-scan" src="../notation/p0057/m013.png" alt="原书行内记号" width="78" height="50" style="width:1.088em;height:auto;vertical-align:-0.158em">

<a id="page-58"></a>

## 第 33 页

[原始扫描页](../../scans/p0058.png)

我们取定一个任意的开区间<img class="inline-scan" src="../../scans/p0058/i001.png" alt="原书行内记号" width="48" height="59" style="width:0.559em;height:auto;vertical-align:-0.012em">在……上<i>y</i>具有该点的轴

[![原书图文，第 33 页](../../scans/p0058/b001.png)](../../scans/p0058/b001.png)

<img class="inline-scan" src="../notation/p0058/m001.png" alt="原书行内记号" width="72" height="60" style="width:0.839em;height:auto;vertical-align:-0.190em"> 为中心。如果 <img class="inline-scan" src="../notation/p0058/m002.png" alt="原书行内记号" width="78" height="63" style="width:0.909em;height:auto;vertical-align:-0.004em"> 是 <img class="inline-scan" src="../notation/p0058/m003.png" alt="原书行内记号" width="63" height="74" style="width:0.734em;height:auto;vertical-align:-0.167em"> 的长度，那么 <img class="inline-scan" src="../notation/p0058/m005.png" alt="原书行内记号" width="51" height="63" style="width:0.594em;height:auto;vertical-align:-0.039em"> 中的点 <img class="inline-scan" src="../notation/p0058/m004.png" alt="原书行内记号" width="45" height="59" style="width:0.524em;height:auto;vertical-align:-0.202em"> 是那些到 <img class="inline-scan" src="../notation/p0058/expr-28a4ba0733b6da.png" alt="原书行内公式" width="73" height="61" style="width:0.850em;height:auto;vertical-align:-0.191em"> 的距离小于 <img class="inline-scan" src="../notation/p0058/expr-5c8a8983bd6df6.png" alt="原书行内公式" width="34" height="39" style="width:0.396em;height:auto;vertical-align:0.007em"> 的点，或者是满足 <img class="inline-scan" src="../notation/p0058/expr-94ca5f7aaf6d5e.png" alt="原书行内公式" width="454" height="80" style="width:5.289em;height:auto;vertical-align:-0.203em"> 的点。函数 <img class="inline-scan" src="../notation/p0058/m006.png" alt="原书行内记号" width="151" height="82" style="width:1.759em;height:auto;vertical-align:-0.237em"> 在点 <img class="inline-scan" src="../notation/p0058/m007.png" alt="原书行内记号" width="71" height="61" style="width:0.827em;height:auto;vertical-align:-0.237em"> 处连续的条件是：所有足够接近 <img class="inline-scan" src="../notation/p0058/m008.png" alt="原书行内记号" width="71" height="60" style="width:0.827em;height:auto;vertical-align:-0.202em"> 的点 <img class="inline-scan" src="../../scans/p0058/i004.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.000em"> 的像都落在 <img class="inline-scan" src="../notation/p0058/m009.png" alt="原书行内记号" width="71" height="74" style="width:0.827em;height:auto;vertical-align:-0.167em"> 中；或者：可以划出区间 <img class="inline-scan" src="../notation/p0058/m010.png" alt="原书行内记号" width="42" height="61" style="width:0.489em;height:auto;vertical-align:-0.039em">。

[![原书图文，第 33 页](../../scans/p0058/b002.png)](../../scans/p0058/b002.png)

在……上<i>x</i>以轴为心的<img class="inline-scan" src="../notation/p0058/expr-5a361c9e36aa9d.png" alt="原书行内公式" width="90" height="60" style="width:1.049em;height:auto;vertical-align:-0.213em">说区间<img class="inline-scan" src="../notation/p0058/expr-45cf0b5bfef1e9.png" alt="原书行内公式" width="758" height="82" style="width:8.831em;height:auto;vertical-align:-0.225em">使得每一点<img class="inline-scan" src="../notation/p0058/m011.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.004em">的<img class="inline-scan" src="../notation/p0058/m012.png" alt="原书行内记号" width="42" height="61" style="width:0.489em;height:auto;vertical-align:-0.027em">有像<img class="inline-scan" src="../notation/p0058/m013.png" alt="原书行内记号" width="151" height="80" style="width:1.759em;height:auto;vertical-align:-0.225em">它位于<img class="inline-scan" src="../notation/p0058/m014.png" alt="原书行内记号" width="50" height="62" style="width:0.583em;height:auto;vertical-align:-0.050em">因此

[![原书图文，第 33 页](../../scans/p0058/b003.png)](../../scans/p0058/b003.png)

|f(x) − f(x₀)| &lt; ε。函数 f(x) 在点 x₀ 处连续，意思是：任给 y 轴 上点 y₀ = f(x₀) 的一个 ε 邻域 J，都可找到 x 轴 上点 x₀ 的一个 δ 邻域 I，使其中所有的点都映入 J<sup>1</sup>。当然，这一要求只对 x 轴 上该映射有定义的点才有意义，即属于该定义域，由此我们得到如下连续性的精确定义。

若函数 <img class="inline-scan" src="../notation/p0058/m021.png" alt="原书行内记号" width="236" height="86" style="width:2.861em;height:auto;vertical-align:-0.284em"> 在其定义域上 <img class="inline-scan" src="../notation/p0058/m022.png" alt="原书行内记号" width="136" height="53" style="width:1.648em;height:auto;vertical-align:-0.029em"> 每一点 <img class="inline-scan" src="../notation/p0058/m023.png" alt="原书行内记号" width="182" height="86" style="width:2.206em;height:auto;vertical-align:-0.296em"> 连续，则对于任意正 <img class="inline-scan" src="../notation/p0058/m025.png" alt="原书行内记号" width="151" height="44" style="width:1.830em;height:auto;vertical-align:-0.040em">，总存在正数 <img class="inline-scan" src="../notation/p0058/m026.png" alt="原书行内记号" width="43" height="44" style="width:0.521em;height:auto;vertical-align:-0.040em">，使得 <img class="inline-scan" src="../notation/p0058/m027.png" alt="原书行内记号" width="37" height="64" style="width:0.448em;height:auto;vertical-align:-0.028em">

[![原书图文，第 33 页](../../scans/p0058/b004.png)](../../scans/p0058/b004.png)

对所有值<img class="inline-scan" src="../notation/p0058/expr-6192a750fd8cbd.png" alt="原书行内公式" width="130" height="60" style="width:1.576em;height:auto;vertical-align:-0.029em">f 的定义域为<img class="inline-scan" src="../notation/p0058/expr-8ed874b750cc3e.png" alt="原书行内公式" width="457" height="82" style="width:5.539em;height:auto;vertical-align:-0.223em">最有用的是连续性在表示函数时的几何解释<img class="inline-scan" src="../notation/p0058/m028.png" alt="原书行内记号" width="60" height="86" style="width:0.699em;height:auto;vertical-align:-0.296em">通过其在中的图像<img class="inline-scan" src="../notation/p0058/m029.png" alt="原书行内记号" width="300" height="87" style="width:3.495em;height:auto;vertical-align:-0.296em">（见图。<img class="inline-scan" src="../notation/p0058/m030.png" alt="原书行内记号" width="186" height="79" style="width:2.167em;height:auto;vertical-align:-0.214em">设<img class="inline-scan" src="../notation/p0058/m031.png" alt="原书行内记号" width="439" height="81" style="width:5.115em;height:auto;vertical-align:-0.214em">是图像上的一点。满足 <img class="inline-scan" src="../notation/p0058/expr-fd842d79bb54a7.png" alt="原书行内公式" width="755" height="72" style="width:9.659em;height:auto;vertical-align:-0.196em"> 条件的点 <img class="inline-scan" src="../notation/p0058/m032.png" alt="原书行内记号" width="178" height="81" style="width:2.074em;height:auto;vertical-align:-0.214em"> 现在构成一个包含 <img class="inline-scan" src="../notation/p0058/expr-f30838ee8b211a.png" alt="原书行内公式" width="101" height="77" style="width:1.292em;height:auto;vertical-align:-0.196em"> 的水平“条带” <img class="inline-scan" src="../notation/p0058/expr-2602c5fe456c62.png" alt="原书行内公式" width="50" height="61" style="width:0.640em;height:auto;vertical-align:0.009em">。<a class="formula-context" data-focus="0.21234,0.27861,0.22446,0.42681" href="../../scans/p0058/b005.png" aria-label="在原书图中定位此式">见原式</a> 在 <img class="inline-scan" src="../notation/p0058/expr-88e06f2baed2fa.png" alt="原书行内公式" width="71" height="60" style="width:0.827em;height:auto;vertical-align:-0.226em"> 处的连续性意味着：对于任意这样的水平条带 <a class="formula-context" data-focus="0.96117,0.27861,0.98463,0.42681" href="../../scans/p0058/b005.png" aria-label="在原书图中定位此式">见原式</a>，无论它多么薄，我们总能找到一个由 <a class="formula-context" data-focus="0.79062,0.42249,0.99027,0.57069" href="../../scans/p0058/b005.png" aria-label="在原书图中定位此式">见原式</a> <a class="formula-context" data-focus="0.01240,0.56638,0.10323,0.71458" href="../../scans/p0058/b005.png" aria-label="在原书图中定位此式">见原式</a> 给出的垂直条带 <img class="inline-scan" src="../notation/p0058/expr-f5c24ba4290716.png" alt="原书行内公式" width="42" height="61" style="width:0.489em;height:auto;vertical-align:-0.016em">，使得该条带足够薄，以至于图中位于 <img class="inline-scan" src="../notation/p0058/expr-3fbc94d29defa6.png" alt="原书行内公式" width="39" height="61" style="width:0.454em;height:auto;vertical-align:-0.005em"> 内的每一点也都落在……

[![原书图文，第 33 页](../../scans/p0058/b005.png)](../../scans/p0058/b005.png)

作为例证，我们考虑线性函数 <img class="inline-scan" src="../notation/p0058/m033.png" alt="原书行内记号" width="554" height="88" style="width:6.454em;height:auto;vertical-align:-0.273em">，我们有

[![原书图文，第 33 页](../../scans/p0058/b006.png)](../../scans/p0058/b006.png)

这表达了映射 <img class="inline-scan" src="../../scans/p0058/i028.png" alt="原书行内记号" width="411" height="75" style="width:4.788em;height:auto;vertical-align:-0.175em"> 将距离放大至

[![原书图文，第 33 页](../../scans/p0058/b007.png)](../../scans/p0058/b007.png)

因子 5。这里显然，对于所有满足 <img class="inline-scan" src="../notation/p0058/m034.png" alt="原书行内记号" width="22" height="33" style="width:0.300em;height:auto;vertical-align:0.281em"> 的 <img class="inline-scan" src="../notation/p0058/expr-55a9c4d279a445.png" alt="原书行内公式" width="43" height="41" style="width:0.501em;height:auto;vertical-align:0.019em">，<img class="inline-scan" src="../notation/p0058/expr-d1f0e761c02c4f.png" alt="原书行内公式" width="641" height="87" style="width:7.468em;height:auto;vertical-align:-0.284em"> 成立。在此连续性定义中，<img class="inline-scan" src="../notation/p0058/m035.png" alt="原书行内记号" width="34" height="53" style="width:0.464em;height:auto;vertical-align:-0.033em"> 和 <img class="inline-scan" src="../notation/p0058/m036.png" alt="原书行内记号" width="42" height="53" style="width:0.573em;height:auto;vertical-align:-0.033em"> 是以点 <img class="inline-scan" src="../notation/p0058/m037.png" alt="原书行内记号" width="63" height="48" style="width:0.859em;height:auto;vertical-align:-0.168em"> 和 <img class="inline-scan" src="../notation/p0058/m038.png" alt="原书行内记号" width="78" height="49" style="width:1.064em;height:auto;vertical-align:-0.154em"> 分别为中心的区间。这有利于连续性分析定义

[![原书图文，第 33 页](../../scans/p0058/b008.png)](../../scans/p0058/b008.png)

在 <img class="inline-scan" src="../notation/p0058/m039.png" alt="原书行内记号" width="62" height="48" style="width:0.845em;height:auto;vertical-align:-0.142em"> 处，该处指代距离 <img class="inline-scan" src="../notation/p0058/m040.png" alt="原书行内记号" width="232" height="71" style="width:3.164em;height:auto;vertical-align:-0.183em"> 和 <img class="inline-scan" src="../notation/p0058/m041.png" alt="原书行内记号" width="254" height="71" style="width:3.464em;height:auto;vertical-align:-0.183em">，但若将其几何地解释为映射，则略显人为。我们可以转而定义

[![原书图文，第 33 页](../../scans/p0058/b009.png)](../../scans/p0058/b009.png)

也可以用下述要求来表述 y = f(x) 在点 x₀ 处的连续性：对 y 轴 上包含点 y₀ = f(x₀) 的每个开区间 J，都能找到 x 轴 上包含点 x₀ 的一个开区间 I，使 I 中映射有定义的每一点 x 的像都落在 J 内。两个定义等价性的证明留给读者作为一个简单的练习。

<a id="page-59"></a>

## 第 34 页

[原始扫描页](../../scans/p0059.png)

[![原书图文，第 34 页](../../scans/p0059/b001.png)](../../scans/p0059/b001.png)

<a class="formula-context" data-focus="0.01022,0.11635,0.21472,1.00000" href="../../scans/p0059/b001.png" aria-label="在原书图中定位此式">见原式</a> 因此，函数 <a class="formula-context" data-focus="0.92424,0.11635,0.98052,1.00000" href="../../scans/p0059/b001.png" aria-label="在原书图中定位此式">见原式</a> 在点 <img class="inline-scan" src="../../scans/p0059/i001.png" alt="原书行内记号" width="69" height="58" style="width:0.796em;height:auto;vertical-align:-0.150em"> 处连续的条件得以满足，只要选取 <img class="inline-scan" src="../../scans/p0059/i002.png" alt="原书行内记号" width="264" height="82" style="width:3.046em;height:auto;vertical-align:-0.219em">（当然，任何

[![原书图文，第 34 页](../../scans/p0059/b002.png)](../../scans/p0059/b002.png)

正数 <img class="inline-scan" src="../notation/p0059/expr-b7de48afe546c2.png" alt="原书行内公式" width="268" height="84" style="width:3.092em;height:auto;vertical-align:-0.224em"> 也是一个可能的选择；此时，区间 <img class="inline-scan" src="../notation/p0059/expr-99ff13e74a42d0.png" alt="原书行内公式" width="761" height="84" style="width:8.781em;height:auto;vertical-align:-0.212em"> 中任意一点的像都将落在区间 <a class="formula-context" data-focus="0.00647,0.08197,0.30926,0.11927" href="../../scans/p0059/b002.png" aria-label="在原书图中定位此式">见原式</a> 内。在此例中，断言距离 <img class="inline-scan" src="../notation/p0059/m001.png" alt="原书行内记号" width="270" height="81" style="width:3.283em;height:auto;vertical-align:-0.187em"> 对于“充分小”的 <img class="inline-scan" src="../notation/p0059/m002.png" alt="原书行内记号" width="270" height="80" style="width:3.283em;height:auto;vertical-align:-0.248em"> 是“任意小”，这一陈述如果赋予一个相当具体的含义，则可以是 <img class="inline-scan" src="../notation/p0059/m003.png" alt="原书行内记号" width="87" height="79" style="width:0.993em;height:auto;vertical-align:-0.222em"> 充分小。事实上，<a class="formula-context" data-focus="0.55226,0.15782,0.59801,0.19918" href="../../scans/p0059/b002.png" aria-label="在原书图中定位此式">见原式</a> 不超过 <img class="inline-scan" src="../notation/p0059/m004.png" alt="原书行内记号" width="293" height="81" style="width:3.381em;height:auto;vertical-align:-0.246em"> 值的五分之一。图 1.24 展示了函数 <img class="inline-scan" src="../notation/p0059/expr-2751198e05c703.png" alt="原书行内公式" width="259" height="75" style="width:3.532em;height:auto;vertical-align:-0.306em"> 在点 <a class="formula-context" data-focus="0.77055,0.95994,0.79962,0.99493" href="../../scans/p0059/b002.png" aria-label="在原书图中定位此式">见原式</a> 处的连续性。另一个例子由函数 <img class="inline-scan" src="../../scans/p0059/i003.png" alt="原书行内记号" width="365" height="85" style="width:4.212em;height:auto;vertical-align:-0.277em"> 给出。此处我们有 <img class="inline-scan" src="../notation/p0059/expr-6a93583fdd8dea.png" alt="原书行内公式" width="440" height="82" style="width:5.077em;height:auto;vertical-align:-0.178em">

[![原书图文，第 34 页](../../scans/p0059/b003.png)](../../scans/p0059/b003.png)

我们立即验证，若选取 <img class="inline-scan" src="../notation/p0059/m006.png" alt="原书行内记号" width="896" height="107" style="width:10.358em;height:auto;vertical-align:-0.166em">，则条件 <img class="inline-scan" src="../notation/p0059/m005.png" alt="原书行内记号" width="642" height="88" style="width:7.408em;height:auto;vertical-align:-0.270em"> 成立。直观上，连续的概念似乎不言自明，无需解释，但精确的表述起初可能难以理解，这是因为诸如“可以找到”或“任意选取”等词语的随意性。然而，读者若起初对某些关于连续的直观概念感到满意，将逐渐领悟分析定义的逻辑严密性与普遍性，这是长期而不懈地寻求调和的结果。

<a id="page-60"></a>

## 第 35 页

[原始扫描页](../../scans/p0060.png)

对直观理解与逻辑清晰性的需求。从长远来看，对“连续性”一词赋予精确意义是不可或缺的；此处给出的分析定义是对函数这一重要属性的有力表述。

对于初学者，应再次强调，“小”并非对数字的绝对称谓；相反，“任意小”一词指代一个在开始时未固定、随后可任选任意正值的数字，且该数字需服从进一步的更小选择，以进行更精细的逼近 <img class="inline-scan" src="../notation/p0060/m001.png" alt="原书行内记号" width="283" height="87" style="width:3.297em;height:auto;vertical-align:-0.296em">。“足够小”则指一个 <img class="inline-scan" src="../../scans/p0060/i002.png" alt="原书行内记号" width="37" height="63" style="width:0.431em;height:auto;vertical-align:0.000em">，该数字必须调整以适应由另一个数字 <img class="inline-scan" src="../../scans/p0060/i003.png" alt="原书行内记号" width="50" height="39" style="width:0.583em;height:auto;vertical-align:-0.023em"> 预先设定的容差范围。连续与间断通过实例阐明。我们可以通过与间断的实例形成对比来阐明连续的定义，这些实例不符合上述定义。回想一下

[![原书图文，第 35 页](../../scans/p0060/b001.png)](../../scans/p0060/b001.png)

<img class="inline-scan" src="../notation/p0060/m002.png" alt="原书行内记号" width="775" height="88" style="width:9.029em;height:auto;vertical-align:-0.296em"> 在 [第 31 页](chapter-01.md#page-56)。 上的一个简单例子。显然，对于任意 <img class="inline-scan" src="../notation/p0060/m004.png" alt="原书行内记号" width="237" height="80" style="width:2.761em;height:auto;vertical-align:-0.226em">，该函数根据上述的 <img class="inline-scan" src="../../scans/p0060/i009.png" alt="原书行内记号" width="487" height="76" style="width:5.674em;height:auto;vertical-align:-0.163em"> 是连续的，事实上，无论 <img class="inline-scan" src="../notation/p0060/m006.png" alt="原书行内记号" width="33" height="39" style="width:0.384em;height:auto;vertical-align:-0.005em"> 选为多么小的常数 <img class="inline-scan" src="../notation/p0060/m005.png" alt="原书行内记号" width="134" height="66" style="width:1.561em;height:auto;vertical-align:-0.016em">，该函数均连续。但当 <img class="inline-scan" src="../notation/p0060/m007.png" alt="原书行内记号" width="236" height="80" style="width:2.750em;height:auto;vertical-align:-0.226em"> 时，若 <img class="inline-scan" src="../../scans/p0060/i013.png" alt="原书行内记号" width="32" height="37" style="width:0.373em;height:auto;vertical-align:-0.012em"> 小于 <img class="inline-scan" src="../notation/p0060/m009.png" alt="原书行内记号" width="27" height="62" style="width:0.315em;height:auto;vertical-align:-0.040em">，则根本找不到 <img class="inline-scan" src="../notation/p0060/m008.png" alt="原书行内记号" width="39" height="64" style="width:0.454em;height:auto;vertical-align:-0.016em">，因为对于每一个不等于零的 <img class="inline-scan" src="../notation/p0060/m011.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:0.030em">，无论 <img class="inline-scan" src="../notation/p0060/m012.png" alt="原书行内记号" width="44" height="40" style="width:0.513em;height:auto;vertical-align:-0.005em"> 多么接近零，<img class="inline-scan" src="../notation/p0060/m010.png" alt="原书行内记号" width="1103" height="87" style="width:12.851em;height:auto;vertical-align:-0.261em"> 都成立。

函数 <img class="inline-scan" src="../../scans/p0060/i019.png" alt="原书行内记号" width="191" height="65" style="width:2.225em;height:auto;vertical-align:-0.268em"> 说明了在一点 <img class="inline-scan" src="../notation/p0060/m013.png" alt="原书行内记号" width="38" height="73" style="width:0.443em;height:auto;vertical-align:-0.133em"> 处的一种简单类型的间断，即跳跃间断，在 <img class="inline-scan" src="../../scans/p0060/i021.png" alt="原书行内记号" width="366" height="84" style="width:4.264em;height:auto;vertical-align:-0.268em"> 趋近于极限。

[![原书图文，第 35 页](../../scans/p0060/b002.png)](../../scans/p0060/b002.png)

从右侧和左侧趋近于 <img class="inline-scan" src="../notation/p0060/m014.png" alt="原书行内记号" width="45" height="41" style="width:0.524em;height:auto;vertical-align:0.019em"> 的 <img class="inline-scan" src="../notation/p0060/m015.png" alt="原书行内记号" width="391" height="87" style="width:4.555em;height:auto;vertical-align:-0.284em"> 值时的值，然而它们彼此不同，或与点 <img class="inline-scan" src="../../scans/p0060/i023.png" alt="原书行内记号" width="85" height="71" style="width:0.990em;height:auto;vertical-align:-0.117em"> 处的值不同。<img class="inline-scan" src="../../scans/p0060/i024.png" alt="原书行内记号" width="206" height="71" style="width:2.400em;height:auto;vertical-align:-0.128em"> 处的图形随后有一个 <img class="inline-scan" src="../../scans/p0060/i025.png" alt="原书行内记号" width="143" height="66" style="width:1.666em;height:auto;vertical-align:-0.280em">。具有跳跃间断点的其他曲线绘制于图 <img class="inline-scan" src="../notation/p0060/m016.png" alt="原书行内记号" width="178" height="63" style="width:2.074em;height:auto;vertical-align:-0.039em"> 和 <img class="inline-scan" src="../notation/p0060/m017.png" alt="原书行内记号" width="70" height="76" style="width:0.816em;height:auto;vertical-align:-0.179em"> 中，这些函数的定义可从图中看出。<img class="inline-scan" src="../../scans/p0060/i027.png" alt="原书行内记号" width="25" height="37" style="width:0.291em;height:auto;vertical-align:0.291em"> 对于此类间断点，右极限和左极限均存在。我们转而讨论那些不满足上述情况的不连续点。其中最重要的是无穷间断点或无穷。

[![原书图文，第 35 页](../../scans/p0060/b003.png)](../../scans/p0060/b003.png)

<sup>1</sup> 极限的精确定义见第 1.7 节，这里的描述只需借助直观概念。

<img class="inline-scan" src="../../scans/p0060/i034.png" alt="原书行内记号" width="22" height="30" style="width:0.300em;height:auto;vertical-align:0.300em"> 在所有这些跳跃间断点的例子中，函数在间断点处的右极限和左极限具有不同的值。平凡例子

[![原书图文，第 35 页](../../scans/p0060/b005.png)](../../scans/p0060/b005.png)

该函数的<img class="inline-scan" src="../notation/p0060/m018.png" alt="原书行内记号" width="131" height="75" style="width:1.786em;height:auto;vertical-align:-0.292em">由……定义<img class="inline-scan" src="../notation/p0060/expr-2d8cf822a15583.png" alt="原书行内公式" width="273" height="76" style="width:3.854em;height:auto;vertical-align:-0.316em">对于<img class="inline-scan" src="../notation/p0060/expr-137e6c27bf64ad.png" alt="原书行内公式" width="590" height="76" style="width:8.329em;height:auto;vertical-align:-0.316em">对于<img class="inline-scan" src="../notation/p0060/expr-3f24f5f4eadc42.png" alt="原书行内公式" width="181" height="54" style="width:2.555em;height:auto;vertical-align:-0.006em">说明一个跳跃间断点，其中左右极限相等，但与值<img class="inline-scan" src="../../scans/p0060/i035.png" alt="原书行内记号" width="119" height="73" style="width:1.623em;height:auto;vertical-align:-0.286em">间断点<img class="inline-scan" src="../../scans/p0060/i036.png" alt="原书行内记号" width="33" height="61" style="width:0.450em;height:auto;vertical-align:-0.095em">本身。于是，我们得到一个可去奇点。<img class="inline-scan" src="../../scans/p0060/i037.png" alt="原书行内记号" width="215" height="72" style="width:2.932em;height:auto;vertical-align:-0.245em"> 只需通过改变 <img class="inline-scan" src="../../scans/p0060/i038.png" alt="原书行内记号" width="173" height="74" style="width:2.359em;height:auto;vertical-align:-0.273em"> 的值，使其与左右两边的极限一致，即可使其连续。

<a id="page-61"></a>

## 第 36 页

[原始扫描页](../../scans/p0061.png)

[![原书图文，第 36 页](../../scans/p0061/b001.png)](../../scans/p0061/b001.png)

图 1.25。

图 1.26　有无穷间断点的函数图像。

<a id="page-62"></a>

## 第 37 页

[原始扫描页](../../scans/p0062.png)

这些是不连续点，类似于函数 <img class="inline-scan" src="../notation/p0062/m001.png" alt="原书行内记号" width="103" height="84" style="width:1.200em;height:auto;vertical-align:-0.248em"> 或 <img class="inline-scan" src="../../scans/p0062/i002.png" alt="原书行内记号" width="128" height="81" style="width:1.491em;height:auto;vertical-align:-0.198em"> 在点 <img class="inline-scan" src="../notation/p0062/m002.png" alt="原书行内记号" width="238" height="75" style="width:2.773em;height:auto;vertical-align:-0.155em"> 处所表现出的不连续，当 <img class="inline-scan" src="../notation/p0062/m003.png" alt="原书行内记号" width="209" height="62" style="width:2.435em;height:auto;vertical-align:-0.004em"> 函数 <img class="inline-scan" src="../../scans/p0062/i004.png" alt="原书行内记号" width="184" height="84" style="width:2.144em;height:auto;vertical-align:-0.256em"> 的绝对值趋于无穷大时。函数 <img class="inline-scan" src="../notation/p0062/m004.png" alt="原书行内记号" width="103" height="85" style="width:1.200em;height:auto;vertical-align:-0.237em"> 在 <img class="inline-scan" src="../../scans/p0062/i006.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.023em"> 从右向左趋近原点时，数值上分别通过正值和负值趋向于无穷大。另一方面，函数 <img class="inline-scan" src="../notation/p0062/m005.png" alt="原书行内记号" width="130" height="85" style="width:1.515em;height:auto;vertical-align:-0.237em"> 在 <img class="inline-scan" src="../notation/p0062/m006.png" alt="原书行内记号" width="209" height="62" style="width:2.435em;height:auto;vertical-align:-0.027em"> 处有一个无穷间断点，在该点函数值增加至任意

[![原书图文，第 37 页](../../scans/p0062/b001.png)](../../scans/p0062/b001.png)

当 <img class="inline-scan" src="../notation/p0062/m007.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:0.019em"> 从两侧趋近原点时，存在正上界 <img class="inline-scan" src="../notation/p0062/m008.png" alt="原书行内记号" width="110" height="79" style="width:1.282em;height:auto;vertical-align:-0.191em"> 图 <img class="inline-scan" src="../notation/p0062/m009.png" alt="原书行内记号" width="139" height="64" style="width:1.619em;height:auto;vertical-align:-0.016em"> 图 1.27。具有无穷间断点的函数。

图 <img class="inline-scan" src="../notation/p0062/expr-90039c67fe6b99.png" alt="原书行内公式" width="186" height="79" style="width:2.167em;height:auto;vertical-align:-0.214em"> 和函数 <img class="inline-scan" src="../notation/p0062/expr-923901294cd1bc.png" alt="原书行内公式" width="348" height="85" style="width:4.054em;height:auto;vertical-align:-0.238em"> 如图 1.27 所示，在 <img class="inline-scan" src="../../scans/p0062/i011.png" alt="原书行内记号" width="199" height="60" style="width:2.318em;height:auto;vertical-align:0.000em"> 和 <img class="inline-scan" src="../../scans/p0062/i012.png" alt="原书行内记号" width="307" height="62" style="width:3.577em;height:auto;vertical-align:-0.012em"> 处均具有无穷间断点。另一种类型的间断点的例子是右极限或左极限均不存在的“分段线性”偶函数 <img class="inline-scan" src="../../scans/p0062/i013.png" alt="原书行内记号" width="283" height="84" style="width:3.297em;height:auto;vertical-align:-0.245em">，如图 <img class="inline-scan" src="../../scans/p0062/i014.png" alt="原书行内记号" width="155" height="73" style="width:1.806em;height:auto;vertical-align:-0.140em"> 所示，其定义如下：对所有非零

[![原书图文，第 37 页](../../scans/p0062/b002.png)](../../scans/p0062/b002.png)

<img class="inline-scan" src="../notation/p0062/expr-880434bf36960e.png" alt="原书行内公式" width="61" height="46" style="width:0.711em;height:auto;vertical-align:-0.050em"> 的值该函数交替地取值为 <img class="inline-scan" src="../notation/p0062/expr-d84073b724793e.png" alt="原书行内公式" width="106" height="69" style="width:1.235em;height:auto;vertical-align:-0.109em"> 和 <img class="inline-scan" src="../notation/p0062/expr-e81211c9056834.png" alt="原书行内公式" width="107" height="62" style="width:1.247em;height:auto;vertical-align:-0.015em">，对应于形如 <img class="inline-scan" src="../notation/p0062/m010.png" alt="原书行内记号" width="218" height="86" style="width:2.540em;height:auto;vertical-align:-0.237em"> 的 <i>x</i> 值，其中 <img class="inline-scan" src="../notation/p0062/m011.png" alt="原书行内记号" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.027em"> 为任意整数：<img class="inline-scan" src="../../scans/p0062/i017.png" alt="原书行内记号" width="695" height="87" style="width:8.097em;height:auto;vertical-align:-0.256em">。

[![原书图文，第 37 页](../../scans/p0062/b003.png)](../../scans/p0062/b003.png)

在每一个区间 <img class="inline-scan" src="../notation/p0062/expr-94e60f47596e7b.png" alt="原书行内公式" width="643" height="83" style="width:7.491em;height:auto;vertical-align:-0.214em"> 或 <img class="inline-scan" src="../notation/p0062/expr-1225ad0eb5ed93.png" alt="原书行内公式" width="798" height="82" style="width:9.297em;height:auto;vertical-align:-0.202em"> 内，函数 <img class="inline-scan" src="../notation/p0062/expr-303fda6738657c.png" alt="原书行内公式" width="161" height="85" style="width:1.876em;height:auto;vertical-align:-0.237em"> 是线性的，且取值介于 <img class="inline-scan" src="../notation/p0062/expr-dd4c3e26bccc43.png" alt="原书行内公式" width="105" height="61" style="width:1.223em;height:auto;vertical-align:0.008em"> 与 <img class="inline-scan" src="../notation/p0062/expr-61b5fc9a55a90f.png" alt="原书行内公式" width="132" height="70" style="width:1.538em;height:auto;vertical-align:-0.074em"> 之间。因此，该函数越来越频繁地来回摆动。

[![原书图文，第 37 页](../../scans/p0062/b004.png)](../../scans/p0062/b004.png)

在 <img class="inline-scan" src="../notation/p0062/expr-4792e5d459b805.png" alt="原书行内公式" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.031em"> 趋近于点 <img class="inline-scan" src="../notation/p0062/m012.png" alt="原书行内记号" width="228" height="76" style="width:2.656em;height:auto;vertical-align:-0.167em"> 时，在 <img class="inline-scan" src="../notation/p0062/expr-ddc61a6fdcd4b7.png" alt="原书行内公式" width="106" height="62" style="width:1.235em;height:auto;vertical-align:-0.004em"> 与 <img class="inline-scan" src="../notation/p0062/expr-ada9842601e7f4.png" alt="原书行内公式" width="106" height="68" style="width:1.235em;height:auto;vertical-align:-0.085em"> 之间迅速变化，且在该点的紧邻邻域内

<a id="page-63"></a>

## 第 38 页

[原始扫描页](../../scans/p0063.png)

[![原书图文，第 38 页](../../scans/p0063/b001.png)](../../scans/p0063/b001.png)

图 1.28　有间断点的分段线性振荡函数。

图 1.29　有间断点的振荡函数。

<a id="page-64"></a>

## 第 39 页

[原始扫描页](../../scans/p0064.png)

指出发生无限多次此类振荡。类似的性质也适用于光滑曲线（图 <img class="inline-scan" src="../notation/p0064/m001.png" alt="原书行内记号" width="183" height="85" style="width:2.112em;height:auto;vertical-align:-0.281em">；此处 <img class="inline-scan" src="../notation/p0064/m002.png" alt="原书行内记号" width="147" height="88" style="width:1.696em;height:auto;vertical-align:-0.304em"> 实际上给出的是

[![原书图文，第 39 页](../../scans/p0064/b001.png)](../../scans/p0064/b001.png)

以闭式表达式表示，即 <img class="inline-scan" src="../notation/p0064/m003.png" alt="原书行内记号" width="590" height="89" style="width:6.808em;height:auto;vertical-align:-0.292em">，其中正弦函数按 <img class="inline-scan" src="../notation/p0064/m004.png" alt="原书行内记号" width="215" height="86" style="width:2.481em;height:auto;vertical-align:-0.270em"> 图 1.30 中定义的方式定义。连续振荡函数。

与此例形成对照的是分段线性函数 <img class="inline-scan" src="../notation/p0064/expr-e90025be05222b.png" alt="原书行内公式" width="303" height="88" style="width:3.496em;height:auto;vertical-align:-0.259em">，它在所有整数 <img class="inline-scan" src="../../scans/p0064/i003.png" alt="原书行内记号" width="41" height="43" style="width:0.473em;height:auto;vertical-align:0.000em"> 处取值为 <img class="inline-scan" src="../../scans/p0064/i002.png" alt="原书行内记号" width="892" height="89" style="width:10.292em;height:auto;vertical-align:-0.277em">（见图 <img class="inline-scan" src="../../scans/p0064/i004.png" alt="原书行内记号" width="163" height="80" style="width:1.881em;height:auto;vertical-align:-0.185em">），且在中间值 <img class="inline-scan" src="../../scans/p0064/i005.png" alt="原书行内记号" width="436" height="86" style="width:5.031em;height:auto;vertical-align:-0.254em"> 处保持线性；若将该点赋值为 <img class="inline-scan" src="../../scans/p0064/i007.png" alt="原书行内记号" width="42" height="62" style="width:0.485em;height:auto;vertical-align:-0.012em">，则函数在该点 <img class="inline-scan" src="../../scans/p0064/i006.png" alt="原书行内记号" width="209" height="63" style="width:2.412em;height:auto;vertical-align:-0.035em"> 处保持连续。在原点附近，该函数向后 <img class="inline-scan" src="../../scans/p0064/i008.png" alt="原书行内记号" width="130" height="88" style="width:1.500em;height:auto;vertical-align:-0.265em"> 向前无限次振荡，但随着原点被逼近，这些振荡的幅度变得任意小。对于函数 <img class="inline-scan" src="../notation/p0064/m005.png" alt="原书行内记号" width="511" height="87" style="width:5.896em;height:auto;vertical-align:-0.223em"> 的情况也是如此（见图 <img class="inline-scan" src="../notation/p0064/m006.png" alt="原书行内记号" width="185" height="81" style="width:2.135em;height:auto;vertical-align:-0.177em">）。

<a id="page-65"></a>

## 第 40 页

[原始扫描页](../../scans/p0065.png)

这些例子表明，连续性允许各种非凡的可能性，这些可能性超出了我们朴素直觉的范围。

[![原书图文，第 40 页](../../scans/p0065/b001.png)](../../scans/p0065/b001.png)

<img class="inline-scan" src="../notation/p0065/expr-9a736fd1883882.png" alt="原书行内公式" width="34" height="39" style="width:0.425em;height:auto;vertical-align:0.296em"> 可去间断点 正如所指出的，在某个点，例如 <img class="inline-scan" src="../../scans/p0065/i001.png" alt="原书行内记号" width="224" height="73" style="width:2.661em;height:auto;vertical-align:-0.166em">，函数可能未按原法则定义，就像在最后的例子中那样。

[![原书图文，第 40 页](../../scans/p0065/b002.png)](../../scans/p0065/b002.png)

已讨论。此时，我们可以利用图 1.31 来扩展函数的定义。连续振荡函数。

赋予该点任意给定的值。在上一个例子中，若在 <img class="inline-scan" src="../notation/p0065/m002.png" alt="原书行内记号" width="226" height="62" style="width:2.685em;height:auto;vertical-align:-0.029em"> 处规定 <img class="inline-scan" src="../notation/p0065/m001.png" alt="原书行内记号" width="208" height="76" style="width:2.471em;height:auto;vertical-align:-0.207em">，就能使函数在该点也连续。只要左极限和右极限都存在且相等，就能同样作连续延拓：只须令该点的函数值等于这个共同极限，函数在该点就连续。无论定义在 <img class="inline-scan" src="../notation/p0065/m003.png" alt="原书行内记号" width="226" height="75" style="width:2.685em;height:auto;vertical-align:-0.159em"> 处强加了何种间断，只要赋予一个合适的值 <img class="inline-scan" src="../notation/p0065/m004.png" alt="原书行内记号" width="172" height="87" style="width:2.044em;height:auto;vertical-align:-0.302em">，这种间断就是“可去”的。但对于函数 <img class="inline-scan" src="../../scans/p0065/i008.png" alt="原书行内记号" width="383" height="83" style="width:4.551em;height:auto;vertical-align:-0.238em"> 或图 <img class="inline-scan" src="../../scans/p0065/i009.png" alt="原书行内记号" width="152" height="72" style="width:1.806em;height:auto;vertical-align:-0.154em"> 中的函数，则不可能如此：无论赋予该函数在 <img class="inline-scan" src="../notation/p0065/m005.png" alt="原书行内记号" width="227" height="74" style="width:2.697em;height:auto;vertical-align:-0.146em"> 处的何值，其延拓后的函数仍是间断的。

<a id="page-66"></a>

## 第 41 页

[原始扫描页](../../scans/p0066.png)

模 <img class="inline-scan" src="../notation/p0066/m001.png" alt="原书行内记号" width="84" height="85" style="width:1.072em;height:auto;vertical-align:-0.299em"> 连续性。一致连续性。我们对函数 <img class="inline-scan" src="../notation/p0066/m002.png" alt="原书行内记号" width="154" height="86" style="width:1.794em;height:auto;vertical-align:-0.261em"> 在 <img class="inline-scan" src="../notation/p0066/m003.png" alt="原书行内记号" width="70" height="61" style="width:0.816em;height:auto;vertical-align:-0.203em"> 处的连续性定义要求：对于每一个程度，

[![原书图文，第 41 页](../../scans/p0066/b001.png)](../../scans/p0066/b001.png)

精度 <img class="inline-scan" src="../notation/p0066/expr-ffc72c9eabcaab.png" alt="原书行内公式" width="201" height="71" style="width:2.342em;height:auto;vertical-align:-0.110em"> 存在数量 <img class="inline-scan" src="../notation/p0066/expr-3bae64625a08c7.png" alt="原书行内公式" width="205" height="73" style="width:2.388em;height:auto;vertical-align:-0.098em">（所谓连续性模），使得 <img class="inline-scan" src="../notation/p0066/expr-99d43ab2f5ffb3.png" alt="原书行内公式" width="641" height="87" style="width:7.468em;height:auto;vertical-align:-0.261em"> 对于定义域内所有 <img class="inline-scan" src="../notation/p0066/expr-09f1323c05e884.png" alt="原书行内公式" width="43" height="41" style="width:0.501em;height:auto;vertical-align:0.030em">，<img class="inline-scan" src="../notation/p0066/expr-dae03c0322227b.png" alt="原书行内公式" width="270" height="86" style="width:3.146em;height:auto;vertical-align:-0.261em"> <img class="inline-scan" src="../notation/p0066/m004.png" alt="原书行内记号" width="458" height="81" style="width:5.336em;height:auto;vertical-align:-0.214em"> 一个连续性模表达了关于 <img class="inline-scan" src="../../scans/p0066/i007.png" alt="原书行内记号" width="58" height="43" style="width:0.676em;height:auto;vertical-align:-0.023em"> 变化敏感性的信息 <img class="inline-scan" src="../../scans/p0066/i006.png" alt="原书行内记号" width="228" height="84" style="width:2.656em;height:auto;vertical-align:-0.268em">。一个连续性模 <img class="inline-scan" src="../../scans/p0066/i008.png" alt="原书行内记号" width="37" height="63" style="width:0.431em;height:auto;vertical-align:-0.023em"> 从不唯一；它总可以被替换（对于相同的 <img class="inline-scan" src="../notation/p0066/m005.png" alt="原书行内记号" width="71" height="60" style="width:0.827em;height:auto;vertical-align:-0.214em"> 和 <img class="inline-scan" src="../notation/p0066/m006.png" alt="原书行内记号" width="60" height="82" style="width:0.699em;height:auto;vertical-align:-0.226em"> 由

[![原书图文，第 41 页](../../scans/p0066/b002.png)](../../scans/p0066/b002.png)

任何更小的正数 <img class="inline-scan" src="../notation/p0066/expr-b4e53faf40f54b.png" alt="原书行内公式" width="57" height="67" style="width:0.664em;height:auto;vertical-align:0.007em">，因为 <img class="inline-scan" src="../notation/p0066/expr-19fdaf2c2b6af8.png" alt="原书行内公式" width="459" height="82" style="width:5.348em;height:auto;vertical-align:-0.191em"> 蕴含 <img class="inline-scan" src="../notation/p0066/expr-b5771cde048c9b.png" alt="原书行内公式" width="438" height="81" style="width:5.103em;height:auto;vertical-align:-0.191em">，进而蕴含 <img class="inline-scan" src="../notation/p0066/m007.png" alt="原书行内记号" width="662" height="87" style="width:7.713em;height:auto;vertical-align:-0.272em">。就实际目的而言，如在数值计算中，我们可能对 15 的特定选择感兴趣；

例如，对于 <img class="inline-scan" src="../../scans/p0066/i011.png" alt="原书行内记号" width="55" height="65" style="width:0.641em;height:auto;vertical-align:-0.035em"> 的最大值，另一方面，如果我们仅仅想要确立事实 <img class="inline-scan" src="../../scans/p0066/i012.png" alt="原书行内记号" width="260" height="85" style="width:3.029em;height:auto;vertical-align:-0.280em"> 在 <img class="inline-scan" src="../../scans/p0066/i013.png" alt="原书行内记号" width="86" height="58" style="width:1.002em;height:auto;vertical-align:-0.210em"> 处连续，那么我们只需要为每一个正 <img class="inline-scan" src="../../scans/p0066/i014.png" alt="原书行内记号" width="51" height="38" style="width:0.594em;height:auto;vertical-align:-0.012em"> 给出一个模。一般来说，正如我们的例子所示，这 <img class="inline-scan" src="../notation/p0066/m008.png" alt="原书行内记号" width="292" height="83" style="width:3.402em;height:auto;vertical-align:-0.237em"> 不仅依赖于 <img class="inline-scan" src="../notation/p0066/m009.png" alt="原书行内记号" width="33" height="39" style="width:0.384em;height:auto;vertical-align:-0.015em">，而且依赖于 <img class="inline-scan" src="../../scans/p0066/i019.png" alt="原书行内记号" width="86" height="58" style="width:1.002em;height:auto;vertical-align:-0.198em"> 的值。当然，我们不需要考虑所有的正 <img class="inline-scan" src="../notation/p0066/m010.png" alt="原书行内记号" width="52" height="41" style="width:0.606em;height:auto;vertical-align:-0.051em">。我们总是可以将讨论限制在足够小的 <img class="inline-scan" src="../../scans/p0066/i021.png" alt="原书行内记号" width="52" height="51" style="width:0.606em;height:auto;vertical-align:-0.163em"> 上。

[![原书图文，第 41 页](../../scans/p0066/b003.png)](../../scans/p0066/b003.png)

例如，任意选定一个 ε₀，只需考虑 ε ≤ ε₀ 的情形，因为当 ε > ε₀ 时，可以取与 ε = ε₀ 时相同的连续性模量。同样，我们只须考虑 f 的定义域中的点 x，只要考虑它们落在下述任意给定的邻域内的情形：

[![原书图文，第 41 页](../../scans/p0066/b004.png)](../../scans/p0066/b004.png)

<img class="inline-scan" src="../notation/p0066/expr-0b729d6f8efded.png" alt="原书行内公式" width="90" height="61" style="width:1.049em;height:auto;vertical-align:-0.203em"> 的邻域是指那些满足 <img class="inline-scan" src="../notation/p0066/expr-94673b5626d156.png" alt="原书行内公式" width="485" height="82" style="width:5.650em;height:auto;vertical-align:-0.203em"> 的函数，因为我们可以总是用一个更小的模连续性 <img class="inline-scan" src="../../scans/p0066/i025.png" alt="原书行内记号" width="36" height="62" style="width:0.419em;height:auto;vertical-align:0.000em"> 来替代它，而这个更小的模连续性并不……

[![原书图文，第 41 页](../../scans/p0066/b005.png)](../../scans/p0066/b005.png)

超过 <img class="inline-scan" src="../notation/p0066/m011.png" alt="原书行内记号" width="84" height="81" style="width:0.979em;height:auto;vertical-align:-0.214em"> 连续性 <img class="inline-scan" src="../notation/p0066/m012.png" alt="原书行内记号" width="317" height="86" style="width:3.693em;height:auto;vertical-align:-0.283em"> 是一个局部性质，意指仅依赖于 <img class="inline-scan" src="../notation/p0066/m013.png" alt="原书行内记号" width="61" height="86" style="width:0.711em;height:auto;vertical-align:-0.272em"> 在 <img class="inline-scan" src="../notation/p0066/m014.png" alt="原书行内记号" width="74" height="60" style="width:0.862em;height:auto;vertical-align:-0.214em"> 某个邻域（无论多么小）内的值。

正如我们所见，<img class="inline-scan" src="../../scans/p0066/i026.png" alt="原书行内记号" width="522" height="83" style="width:6.082em;height:auto;vertical-align:-0.268em"> 对某些 <img class="inline-scan" src="../notation/p0066/m015.png" alt="原书行内记号" width="70" height="61" style="width:0.816em;height:auto;vertical-align:-0.238em"> 是连续的，而对另一些则是不连续的。称一个函数在区间上连续，是指该函数在该区间的每一点都连续。对于区间内每一个 <img class="inline-scan" src="../../scans/p0066/i028.png" alt="原书行内记号" width="70" height="58" style="width:0.816em;height:auto;vertical-align:-0.210em">，我们都有一个连续模 <img class="inline-scan" src="../notation/p0066/m016.png" alt="原书行内记号" width="294" height="82" style="width:3.425em;height:auto;vertical-align:-0.238em">，它随 <img class="inline-scan" src="../../scans/p0066/i033.png" alt="原书行内记号" width="68" height="58" style="width:0.792em;height:auto;vertical-align:-0.198em"> 变化，反映了 <img class="inline-scan" src="../notation/p0066/m017.png" alt="原书行内记号" width="44" height="59" style="width:0.513em;height:auto;vertical-align:-0.203em"> 在不同点 <img class="inline-scan" src="../../scans/p0066/i036.png" alt="原书行内记号" width="88" height="58" style="width:1.025em;height:auto;vertical-align:-0.186em"> 附近随 <img class="inline-scan" src="../../scans/p0066/i035.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.035em"> 变化而变化的不同速率。我们称函数在区间上 <img class="inline-scan" src="../notation/p0066/m018.png" alt="原书行内记号" width="61" height="86" style="width:0.711em;height:auto;vertical-align:-0.273em"> 一致连续，如果存在一个不依赖于该区间上特定点 <img class="inline-scan" src="../../scans/p0066/i044.png" alt="原书行内记号" width="67" height="58" style="width:0.781em;height:auto;vertical-align:-0.186em"> 的 <img class="inline-scan" src="../notation/p0066/m019.png" alt="原书行内记号" width="84" height="86" style="width:0.979em;height:auto;vertical-align:-0.273em"> 一致模 <img class="inline-scan" src="../notation/p0066/m020.png" alt="原书行内记号" width="293" height="82" style="width:3.414em;height:auto;vertical-align:-0.226em">。因此，<img class="inline-scan" src="../../scans/p0066/i045.png" alt="原书行内记号" width="150" height="84" style="width:1.748em;height:auto;vertical-align:-0.245em"> 在区间 <img class="inline-scan" src="../../scans/p0066/i047.png" alt="原书行内记号" width="31" height="36" style="width:0.361em;height:auto;vertical-align:-0.012em"> 上若对每个正数，都存在一个正数

[![原书图文，第 41 页](../../scans/p0066/b006.png)](../../scans/p0066/b006.png)

编号 15 使得对于区间内任意两点 <img class="inline-scan" src="../notation/p0066/expr-f7bbc285e74f21.png" alt="原书行内公式" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.042em"> 和 <img class="inline-scan" src="../notation/p0066/expr-6612f4cfbfb045.png" alt="原书行内公式" width="69" height="61" style="width:0.804em;height:auto;vertical-align:-0.191em">，若 <img class="inline-scan" src="../notation/p0066/expr-fe2c0ff29d1d41.png" alt="原书行内公式" width="459" height="82" style="width:5.348em;height:auto;vertical-align:-0.190em"> 成立，则 <a class="formula-context" data-focus="0.29769,0.00212,0.54668,0.34775" href="../../scans/p0066/b006.png" aria-label="在原书图中定位此式">见原式</a> 成立。对于一致连续函数 <img class="inline-scan" src="../notation/p0066/m021.png" alt="原书行内记号" width="301" height="86" style="width:3.507em;height:auto;vertical-align:-0.284em">，<img class="inline-scan" src="../notation/p0066/m022.png" alt="原书行内记号" width="43" height="58" style="width:0.501em;height:auto;vertical-align:-0.203em"> 的值在 <img class="inline-scan" src="../../scans/p0066/i048.png" alt="原书行内记号" width="43" height="39" style="width:0.501em;height:auto;vertical-align:0.035em"> 取值“任意接近”时，彼此相差“任意小”，无论 <img class="inline-scan" src="../../scans/p0066/i051.png" alt="原书行内记号" width="82" height="83" style="width:1.047em;height:auto;vertical-align:-0.294em"> 在区间内的位置如何。在某些方面，1 在此定义中，区间一词既可以指闭区间，也可以指开区间，也可以指无穷区间。

[![原书图文，第 41 页](../../scans/p0066/b007.png)](../../scans/p0066/b007.png)

<a id="page-67"></a>

## 第 42 页

[原始扫描页](../../scans/p0067.png)

一致连续性比单纯的连续性局部性质更接近于直观概念。

[![原书图文，第 42 页](../../scans/p0067/b001.png)](../../scans/p0067/b001.png)

例如，函数 <img class="inline-scan" src="../notation/p0067/expr-f6fe54ad56cac4.png" alt="原书行内公式" width="523" height="88" style="width:6.404em;height:auto;vertical-align:-0.286em"> 对于自变量的所有取值都是均匀连续的，因为在此处 <img class="inline-scan" src="../notation/p0067/m001.png" alt="原书行内记号" width="574" height="87" style="width:7.029em;height:auto;vertical-align:-0.298em"> <img class="inline-scan" src="../notation/p0067/expr-673cd08dc2e535.png" alt="原书行内公式" width="501" height="80" style="width:6.135em;height:auto;vertical-align:-0.200em"> 成立，且因此 <img class="inline-scan" src="../notation/p0067/expr-dd30728907ae83.png" alt="原书行内公式" width="522" height="87" style="width:6.392em;height:auto;vertical-align:-0.224em">，从而 <img class="inline-scan" src="../notation/p0067/expr-1bdac48f4a090d.png" alt="原书行内公式" width="355" height="87" style="width:4.347em;height:auto;vertical-align:-0.224em"> 代表一个均匀连续模。

函数 <img class="inline-scan" src="../../scans/p0067/i001.png" alt="原书行内记号" width="343" height="86" style="width:4.200em;height:auto;vertical-align:-0.294em"> 在无限 <i>x</i> 区间上显然不是

[![原书图文，第 42 页](../../scans/p0067/b002.png)](../../scans/p0067/b002.png)

一致连续。显然，<a class="formula-context" data-focus="0.78847,0.00000,0.81598,0.98100" href="../../scans/p0067/b002.png" aria-label="在原书图中定位此式">见原式</a> 的微小变化，若 <img class="inline-scan" src="../../scans/p0067/i004.png" alt="原书行内记号" width="42" height="39" style="width:0.514em;height:auto;vertical-align:0.037em"> 足够大，就能产生任意大的 <img class="inline-scan" src="../../scans/p0067/i003.png" alt="原书行内记号" width="68" height="59" style="width:0.833em;height:auto;vertical-align:0.037em"> 的变化。整数平方表 <img class="inline-scan" src="../../scans/p0067/i005.png" alt="原书行内记号" width="41" height="39" style="width:0.502em;height:auto;vertical-align:0.024em"> 的一瞥表明，随着 <img class="inline-scan" src="../../scans/p0067/i006.png" alt="原书行内记号" width="42" height="38" style="width:0.514em;height:auto;vertical-align:0.037em"> 的增加，连续平方数之间的间隔越来越大。然而，如果我们只考虑

[![原书图文，第 42 页](../../scans/p0067/b003.png)](../../scans/p0067/b003.png)

属于某个固定的有限闭区间 <img class="inline-scan" src="../notation/p0067/m004.png" alt="原书行内记号" width="197" height="79" style="width:2.412em;height:auto;vertical-align:-0.212em"> 的 <img class="inline-scan" src="../notation/p0067/m002.png" alt="原书行内记号" width="44" height="40" style="width:0.539em;height:auto;vertical-align:0.021em"> 与 <img class="inline-scan" src="../notation/p0067/m003.png" alt="原书行内记号" width="71" height="60" style="width:0.869em;height:auto;vertical-align:-0.212em"> 值对，我们可以找到一个一致连续性模。事实上，当 <img class="inline-scan" src="../notation/p0067/expr-2a712965250ba5.png" alt="原书行内公式" width="440" height="82" style="width:5.388em;height:auto;vertical-align:-0.224em"> 时，有 |f(x) − f(x₀)| = |x² − x₀²| = |x − x₀| |x+ x₀| ≤ 2 |x − x₀| (|b| + |a|)。

[![原书图文，第 42 页](../../scans/p0067/b004.png)](../../scans/p0067/b004.png)

如果我们取 <a class="formula-context" data-focus="0.16704,0.79377,0.41772,1.00000" href="../../scans/p0067/b004.png" aria-label="在原书图中定位此式">见原式</a>，类似的情况也适用于函数 <img class="inline-scan" src="../notation/p0067/m005.png" alt="原书行内记号" width="390" height="88" style="width:4.776em;height:auto;vertical-align:-0.299em">，在 <img class="inline-scan" src="../notation/p0067/m006.png" alt="原书行内记号" width="229" height="76" style="width:2.804em;height:auto;vertical-align:-0.201em"> <img class="inline-scan" src="../../scans/p0067/i008.png" alt="原书行内记号" width="340" height="86" style="width:4.163em;height:auto;vertical-align:-0.306em"> 条件下。考虑一个闭有界区间 <img class="inline-scan" src="../notation/p0067/m007.png" alt="原书行内记号" width="373" height="78" style="width:4.567em;height:auto;vertical-align:-0.201em">，在该区间上函数是连续的。这样的区间不能包含原点，因为原点是间断点，因此 <img class="inline-scan" src="../notation/p0067/m008.png" alt="原书行内记号" width="43" height="45" style="width:0.527em;height:auto;vertical-align:-0.041em"> 与 <img class="inline-scan" src="../notation/p0067/m009.png" alt="原书行内记号" width="43" height="65" style="width:0.527em;height:auto;vertical-align:-0.053em"> 必须同号。假设 <img class="inline-scan" src="../notation/p0067/m010.png" alt="原书行内记号" width="43" height="44" style="width:0.527em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0067/m011.png" alt="原书行内记号" width="42" height="64" style="width:0.514em;height:auto;vertical-align:-0.041em"> 均为正数。因此，对于 <img class="inline-scan" src="../notation/p0067/m012.png" alt="原书行内记号" width="45" height="42" style="width:0.551em;height:auto;vertical-align:-0.004em"> 和 <img class="inline-scan" src="../notation/p0067/m013.png" alt="原书行内记号" width="72" height="61" style="width:0.882em;height:auto;vertical-align:-0.249em">

[![原书图文，第 42 页](../../scans/p0067/b005.png)](../../scans/p0067/b005.png)

属于该区间，且对于 <img class="inline-scan" src="../notation/p0067/expr-0b84406c9bf173.png" alt="原书行内公式" width="439" height="83" style="width:5.370em;height:auto;vertical-align:-0.224em"> 我们有对于 <img class="inline-scan" src="../notation/p0067/m014.png" alt="原书行内记号" width="287" height="66" style="width:3.514em;height:auto;vertical-align:-0.030em"> 因此该函数在该区间上一致连续

[![原书图文，第 42 页](../../scans/p0067/b006.png)](../../scans/p0067/b006.png)

<img class="inline-scan" src="../notation/p0067/expr-b22476716b45f4.png" alt="原书行内公式" width="197" height="79" style="width:2.412em;height:auto;vertical-align:-0.201em">当然，这也证明了<img class="inline-scan" src="../notation/p0067/expr-d02f1094cf8dbc.png" alt="原书行内公式" width="692" height="89" style="width:8.473em;height:auto;vertical-align:-0.287em">在每一点处连续<img class="inline-scan" src="../notation/p0067/expr-64c4b606d351e5.png" alt="原书行内公式" width="253" height="79" style="width:3.098em;height:auto;vertical-align:-0.238em">对于每一个这样的值<a class="formula-context" data-focus="0.73538,0.33391,0.76207,0.66058" href="../../scans/p0067/b006.png" aria-label="在原书图中定位此式">见原式</a>可以被包含在某些区间内<img class="inline-scan" src="../notation/p0067/expr-e94c1fe4cb855a.png" alt="原书行内公式" width="397" height="80" style="width:4.861em;height:auto;vertical-align:-0.225em">具有正<img class="inline-scan" src="../notation/p0067/expr-ef998959292e17.png" alt="原书行内公式" width="130" height="76" style="width:1.592em;height:auto;vertical-align:-0.176em">此时，表达式 <img class="inline-scan" src="../notation/p0067/expr-7ae7fadcf21ffa.png" alt="原书行内公式" width="267" height="67" style="width:3.269em;height:auto;vertical-align:-0.042em"> 是函数在 <img class="inline-scan" src="../../scans/p0067/i020.png" alt="原书行内记号" width="89" height="60" style="width:1.090em;height:auto;vertical-align:-0.208em"> 处的连续模，前提是我们将 <img class="inline-scan" src="../../scans/p0067/i021.png" alt="原书行内记号" width="44" height="39" style="width:0.539em;height:auto;vertical-align:0.024em"> 限制在完全位于区间内的 <img class="inline-scan" src="../../scans/p0067/i022.png" alt="原书行内记号" width="68" height="58" style="width:0.833em;height:auto;vertical-align:-0.196em"> 的邻域内。

前例中的连续函数在其定义域内的任何闭有界区间上都是一致连续的。它们说明了一个一般性的事实，该事实将在下文中得到证明。

[![原书图文，第 42 页](../../scans/p0067/b007.png)](../../scans/p0067/b007.png)

补充部分，[第 100 页](chapter-01.md#page-125)。 任何在 <img class="inline-scan" src="../../scans/p0067/i023.png" alt="原书行内记号" width="40" height="43" style="width:0.475em;height:auto;vertical-align:-0.012em"> 闭区间上连续的函数，自动在该区间上一致连续。

<a id="page-68"></a>

## 第 43 页

[原始扫描页](../../scans/p0068.png)

对有界区间的限制是必要的，正如函数 <img class="inline-scan" src="../notation/p0068/m001.png" alt="原书行内记号" width="69" height="62" style="width:0.820em;height:auto;vertical-align:-0.016em"> 的例子所示。同样，我们必须规定区间是闭的；例如，函数 <img class="inline-scan" src="../../scans/p0068/i002.png" alt="原书行内记号" width="278" height="82" style="width:3.303em;height:auto;vertical-align:-0.214em"> 在开区间上是连续的。

[![原书图文，第 43 页](../../scans/p0068/b001.png)](../../scans/p0068/b001.png)

区间 <img class="inline-scan" src="../notation/p0068/expr-f76e6f1167ba37.png" alt="原书行内公式" width="366" height="71" style="width:4.349em;height:auto;vertical-align:-0.135em">，但在此区间上并非一致连续；若 <img class="inline-scan" src="../../scans/p0068/i005.png" alt="原书行内记号" width="42" height="39" style="width:0.499em;height:auto;vertical-align:0.000em"> 足够接近原点，则 <img class="inline-scan" src="../../scans/p0068/i004.png" alt="原书行内记号" width="44" height="40" style="width:0.523em;height:auto;vertical-align:0.012em"> 的任意微小变化均可引起 <img class="inline-scan" src="../../scans/p0068/i003.png" alt="原书行内记号" width="42" height="57" style="width:0.499em;height:auto;vertical-align:-0.178em"> 的任意巨大变化。如果存在区间 <img class="inline-scan" src="../notation/p0068/m003.png" alt="原书行内记号" width="199" height="80" style="width:2.364em;height:auto;vertical-align:-0.230em"> 上的一个一致模连续 <img class="inline-scan" src="../notation/p0068/m002.png" alt="原书行内记号" width="129" height="82" style="width:1.533em;height:auto;vertical-align:-0.230em">，那么我们可以取，对于

[![原书图文，第 43 页](../../scans/p0068/b002.png)](../../scans/p0068/b002.png)

例如，<img class="inline-scan" src="../notation/p0068/expr-e72227b5f2252b.png" alt="原书行内公式" width="579" height="82" style="width:6.879em;height:auto;vertical-align:-0.206em"> 显然，此时 <img class="inline-scan" src="../notation/p0068/expr-b06878a4b5d030.png" alt="原书行内公式" width="670" height="86" style="width:7.960em;height:auto;vertical-align:-0.218em"> 大于任何预先给定的 <img class="inline-scan" src="../notation/p0068/m004.png" alt="原书行内记号" width="34" height="38" style="width:0.404em;height:auto;vertical-align:-0.005em">，只要 <img class="inline-scan" src="../notation/p0068/m005.png" alt="原书行内记号" width="71" height="60" style="width:0.844em;height:auto;vertical-align:-0.207em"> 充分小，使得

[![原书图文，第 43 页](../../scans/p0068/b003.png)](../../scans/p0068/b003.png)

均匀 <img class="inline-scan" src="../notation/p0068/m006.png" alt="原书行内记号" width="129" height="83" style="width:1.533em;height:auto;vertical-align:-0.242em"> 的假设导致矛盾。

<img class="inline-scan" src="../notation/p0068/m007.png" alt="原书行内记号" width="1424" height="88" style="width:16.919em;height:auto;vertical-align:-0.313em"> 在前面的例子中，我们在一个区间 <img class="inline-scan" src="../../scans/p0068/i010.png" alt="原书行内记号" width="170" height="77" style="width:2.020em;height:auto;vertical-align:-0.190em"> 上研究了函数的一致连续性，并发现了一个

[![原书图文，第 43 页](../../scans/p0068/b004.png)](../../scans/p0068/b004.png)

特别是简单的模连续，即 <img class="inline-scan" src="../notation/p0068/m008.png" alt="原书行内记号" width="129" height="81" style="width:1.533em;height:auto;vertical-align:-0.206em"> 与 <img class="inline-scan" src="../notation/p0068/m009.png" alt="原书行内记号" width="69" height="45" style="width:0.820em;height:auto;vertical-align:-0.100em"> 成正比。这种最常见的情况由所谓的利普希茨连续函数给出，即满足如下形式不等式的函数 <img class="inline-scan" src="../notation/p0068/m010.png" alt="原书行内记号" width="152" height="87" style="width:1.806em;height:auto;vertical-align:-0.290em">：

[![原书图文，第 43 页](../../scans/p0068/b005.png)](../../scans/p0068/b005.png)

（所谓利普希茨条件）对于所有 <img class="inline-scan" src="../../scans/p0068/i013.png" alt="原书行内记号" width="181" height="58" style="width:2.150em;height:auto;vertical-align:-0.214em"> 在区间内，取固定值 <img class="inline-scan" src="../notation/p0068/m011.png" alt="原书行内记号" width="74" height="62" style="width:0.879em;height:auto;vertical-align:-0.052em">，利普希茨连续性意味着“差商”

[![原书图文，第 43 页](../../scans/p0068/b006.png)](../../scans/p0068/b006.png)

对于区间内任意两个不同点，其距离的放大倍数不超过某个固定的有限值 <img class="inline-scan" src="../../scans/p0068/i015.png" alt="原书行内记号" width="55" height="59" style="width:0.653em;height:auto;vertical-align:0.000em">，或者映射 <img class="inline-scan" src="../notation/p0068/m012.png" alt="原书行内记号" width="302" height="87" style="width:3.588em;height:auto;vertical-align:-0.278em"> 将区间 <i>x</i> 轴上点的距离至多放大 <img class="inline-scan" src="../../scans/p0068/i018.png" alt="原书行内记号" width="72" height="59" style="width:0.855em;height:auto;vertical-align:-0.012em"> 倍。显然，对于

[![原书图文，第 43 页](../../scans/p0068/b007.png)](../../scans/p0068/b007.png)

Lipschitz 连续函数，表达式 <a class="formula-context" data-focus="0.62643,0.00000,0.76266,0.24602" href="../../scans/p0068/b007.png" aria-label="在原书图中定位此式">见原式</a> 是一个连续模，因为 <img class="inline-scan" src="../notation/p0068/expr-4a0d5b848c994f.png" alt="原书行内公式" width="666" height="87" style="width:7.913em;height:auto;vertical-align:-0.253em"> 当 <img class="inline-scan" src="../notation/p0068/expr-4ce197cd3d61f6.png" alt="原书行内公式" width="562" height="91" style="width:6.677em;height:auto;vertical-align:-0.277em"> 时成立。反之，任何具有与 <img class="inline-scan" src="../notation/p0068/m013.png" alt="原书行内记号" width="52" height="54" style="width:0.618em;height:auto;vertical-align:-0.183em"> 成比例的连续模的函数，例如 <img class="inline-scan" src="../notation/p0068/m014.png" alt="原书行内记号" width="351" height="81" style="width:4.170em;height:auto;vertical-align:-0.219em">，都是 Lipschitz 连续的，其 <img class="inline-scan" src="../notation/p0068/m015.png" alt="原书行内记号" width="302" height="84" style="width:3.588em;height:auto;vertical-align:-0.231em"> 如我们将在第 <img class="inline-scan" src="../../scans/p0068/i019.png" alt="原书行内记号" width="38" height="55" style="width:0.451em;height:auto;vertical-align:0.000em"> 章中所见，遇到的大多数函数都是 Lipschitz 连续的，除了孤立点外。因此，由于它们的导数在任何不包含这些点的闭区间上都是有界的。然而，利普希茨连续性仅是一致连续性的充分条件而非必要条件。一个最简单的例子是：一个连续但非利普希茨连续的函数由 <img class="inline-scan" src="../notation/p0068/m016.png" alt="原书行内记号" width="378" height="103" style="width:4.491em;height:auto;vertical-align:-0.278em"> 给出，其中 <img class="inline-scan" src="../notation/p0068/m017.png" alt="原书行内记号" width="198" height="66" style="width:2.352em;height:auto;vertical-align:-0.112em"> 且 <img class="inline-scan" src="../notation/p0068/m018.png" alt="原书行内记号" width="240" height="75" style="width:2.851em;height:auto;vertical-align:-0.219em">。此处差商

[![原书图文，第 43 页](../../scans/p0068/b008.png)](../../scans/p0068/b008.png)

<a id="page-69"></a>

## 第 44 页

[原始扫描页](../../scans/p0069.png)

当 <i>x</i> 足够小时，这个量可以任意大，因而不可能由某个固定常数 <i>L</i> 控制。所以，不能把 δ(ε) 取成与 ε 成正比的量。不过，这个函数还有其他非线性的连续模，例如 δ(ε) = ε²。

函数 √<i>x</i> 属于一类称为**赫尔德连续**的函数。它们满足所谓的赫尔德条件

[![赫尔德条件](../scans/zh-edited/69-holder.png)](../scans/zh-edited/69-holder.png)

这个不等式对区间内任意两点 <i>x</i>₁、<i>x</i>₂ 都成立。这里 <i>L</i> 和 α 是固定常数，赫尔德指数 α 的取值范围是 0 < α ≤ 1。α = 1 时，就得到利普希茨连续函数。

显然，对赫尔德连续函数 <i>f</i>，可以取 δ = <i>L</i><sup>−1/α</sup> ε<sup>1/α</sup> 为连续模。此时 δ 与 ε<sup>1/α</sup> 成正比。函数 <i>f</i>(<i>x</i>) = √<i>x</i> 是赫尔德连续的，其指数为 α = ½。这可由下列不等式看出。

[![平方根函数的赫尔德估计](../scans/zh-edited/69-root-bound.png)](../scans/zh-edited/69-root-bound.png)

只需注意到

[![平方根之差与平方根之和的比较](../scans/zh-edited/69-root-sums.png)](../scans/zh-edited/69-root-sums.png)

再把两边同时乘以 |√<i>x</i>₂ − √<i>x</i>₁|，就得到上一个不等式。这也给出了前面所说的 √<i>x</i> 的连续模 δ(ε) = ε²。

更一般地，分数幂函数 <i>f</i>(<i>x</i>) = <i>x</i><sup>α</sup> 在 0 < α ≤ 1 时是赫尔德连续的，赫尔德指数就是 α。

赫尔德连续函数仍未穷尽所有一致连续函数。不难构造这样的连续函数，无论取 ε 的怎样一个幂，都不足以作为它的连续模。（见[第 118 页习题 13](chapter-01.md#page-143)。）

#### e. 介值定理与反函数

从直观上看，连续函数没有“跳跃”，所以从一个值变化到另一个值时，必然经过其间的一切值。所谓介值定理表述的就是这个事实。严密证明见[第 100 页的补充材料](chapter-01.md#page-125)。

**介值定理。** 设函数 <i>f</i>(<i>x</i>) 在某区间的每一点都连续。任取区间内两点 <i>a</i>、<i>b</i>，再任取介于 <i>f</i>(<i>a</i>) 与 <i>f</i>(<i>b</i>) 之间的数 η，就存在介于 <i>a</i> 与 <i>b</i> 之间的 ξ，使得 <i>f</i>(ξ) = η。

从几何上看，若连续函数 <i>f</i> 图像上的两点 (<i>a</i>, <i>f</i>(<i>a</i>)) 和 (<i>b</i>, <i>f</i>(<i>b</i>)) 位于

<a id="page-70"></a>

## 第 45 页

[原始扫描页](../../scans/p0070.png)

一条平行于 <i>x</i> 轴的直线 <i>y</i> = η 的两侧，那么这条直线就会在某个中间点与图像相交（见图 1.32）。交点当然可以不止一个。有一种重要情形：如果 <i>f</i>(<i>x</i>) 在整个区间上单调递增或单调递减，就只能有一个交点，因为这时 <i>f</i> 不可能在两个不同的 ξ 处取同一个值 η。

以 <i>f</i>(<i>x</i>) = <i>x</i>² 为例。它在区间 1 ≤ <i>x</i> ≤ 2 上单调递增且连续，而且 <i>f</i>(1) = 1，<i>f</i>(2) = 4。在 1 和 4 之间取 η = 2，便知在 1 和 2 之间恰有一个 ξ 使 ξ² = 2。这当然就是记作 √2 的数。

[![图 1.32　介值定理。水平线与连续函数的图像相交。](../scans/zh-edited/70-intermediate-value.png)](../scans/zh-edited/70-intermediate-value.png)

图 1.32　介值定理。

#### 反函数的连续性

设 <i>f</i>(<i>x</i>) 是定义在区间 <i>a</i> ≤ <i>x</i> ≤ <i>b</i> 上的单调递增连续函数。我们已经看到，对满足 <i>f</i>(<i>a</i>) ≤ η ≤ <i>f</i>(<i>b</i>) 的每个 η，都恰有一个满足 <i>a</i> ≤ ξ ≤ <i>b</i> 的 ξ，使 <i>f</i>(ξ) = η。¹ 令 α = <i>f</i>(<i>a</i>)，β = <i>f</i>(<i>b</i>)。由于 η 唯一确定 ξ，这就给出了一个函数 ξ = <i>g</i>(η)，其自变量 η 取遍闭区间 [α, β]。我们称 <i>g</i> 为 <i>f</i> 的**反函数**。较大的 ξ 对应于较大的 η = <i>f</i>(ξ)，因此 <i>g</i> 也单调递增。不难证明，反函数 <i>g</i> 同样连续。

¹ 前面表述的介值定理给出的是开区间 <i>f</i>(<i>x</i>) < η < <i>f</i>(<i>b</i>) 内各个 η 所对应的 ξ。在 η = <i>f</i>(<i>a</i>) 或 η = <i>f</i>(<i>b</i>) 时，只需分别取 ξ = <i>a</i> 或 ξ = <i>b</i>。

<a id="page-71"></a>

## 第 46 页

[原始扫描页](../../scans/p0071.png)

[![原书图文，第 46 页](../../scans/p0071/b001.png)](../../scans/p0071/b001.png)

图 1.33　单调连续函数的反函数的连续性。

图 1.34。反函数。

<a id="page-72"></a>

## 第 47 页

[原始扫描页](../../scans/p0072.png)

[![原书图文，第 47 页](../../scans/p0072/b001.png)](../../scans/p0072/b001.png)

事实上，任取 α 与 β 之间的 η（见图 1.33），则 ξ = g(η) 必在 a = g(α) 与 b = g(β) 之间。给定正数 ε，可以假定它小到使 a < ξ − ε < ξ + ε < b。我们须证明对于一切充分接近 η 的 y，都有 |g(y) − g(η)| < ε。由于 f 递增，η = f(ξ) 在 f(ξ − ε) = A 与 f(ξ + ε) = B 之间，因此可以找到一个充分小的 δ，使得

[![原书图文，第 47 页](../../scans/p0072/b002.png)](../../scans/p0072/b002.png)

若 y 满足 η − δ < y < η + δ，且 x = g(y)，则 A < y < B。因此 g(A) < g(y) < g(B)，也就是 ξ − ε < g(y) < ξ + ε，即 |g(y) − g(η)| < ε。当 η 是定义域的一个端点时，略加修改便可使用同一证明。

[![原书图文，第 47 页](../../scans/p0072/b003.png)](../../scans/p0072/b003.png)

定义区间 <img class="inline-scan" src="../notation/p0072/m021.png" alt="原书行内记号" width="68" height="63" style="width:0.833em;height:auto;vertical-align:-0.287em"> 的端点 <img class="inline-scan" src="../notation/p0072/m019.png" alt="原书行内记号" width="38" height="36" style="width:0.465em;height:auto;vertical-align:0.020em"> 或 <img class="inline-scan" src="../notation/p0072/m020.png" alt="原书行内记号" width="41" height="71" style="width:0.502em;height:auto;vertical-align:-0.164em">。关系<a class="formula-context" data-focus="0.24258,0.40674,0.35720,0.69928" href="../../scans/p0072/b003.png" aria-label="在原书图中定位此式">见原式</a>且<img class="inline-scan" src="../notation/p0072/expr-745d090ffcecbe.png" alt="原书行内公式" width="302" height="86" style="width:3.698em;height:auto;vertical-align:-0.298em">它们是等价的，并由同一张图表示在<i>x,y</i>平面；点<img class="inline-scan" src="../notation/p0072/m023.png" alt="原书行内记号" width="179" height="82" style="width:2.192em;height:auto;vertical-align:-0.261em">在平面上，使得<img class="inline-scan" src="../../scans/p0072/i011.png" alt="原书行内记号" width="301" height="85" style="width:3.686em;height:auto;vertical-align:-0.306em">与那些点的相同<img class="inline-scan" src="../../scans/p0072/i012.png" alt="原书行内记号" width="323" height="85" style="width:3.955em;height:auto;vertical-align:-0.282em">如果我们以通常的方式将函数 <img class="inline-scan" src="../notation/p0072/m024.png" alt="原书行内记号" width="50" height="65" style="width:0.612em;height:auto;vertical-align:-0.298em"> 表示为 <img class="inline-scan" src="../notation/p0072/m025.png" alt="原书行内记号" width="324" height="85" style="width:3.967em;height:auto;vertical-align:-0.273em">，那么必须交换 <img class="inline-scan" src="../notation/p0072/m026.png" alt="原书行内记号" width="44" height="41" style="width:0.538em;height:auto;vertical-align:-0.005em"> 与 <img class="inline-scan" src="../notation/p0072/m027.png" alt="原书行内记号" width="72" height="60" style="width:0.881em;height:auto;vertical-align:-0.225em">，此时 <img class="inline-scan" src="../../scans/p0072/i018.png" alt="原书行内记号" width="303" height="84" style="width:3.707em;height:auto;vertical-align:-0.281em"> 的图像便从……获得。

[![原书图文，第 47 页](../../scans/p0072/b004.png)](../../scans/p0072/b004.png)

函数 <img class="inline-scan" src="../notation/p0072/expr-b734b9a98b05e0.png" alt="原书行内公式" width="305" height="86" style="width:3.735em;height:auto;vertical-align:-0.299em"> 的图像是通过对直线 <img class="inline-scan" src="../notation/p0072/m028.png" alt="原书行内记号" width="230" height="59" style="width:2.816em;height:auto;vertical-align:-0.201em"> 作镜像得到的。例如，当 <a class="formula-context" data-focus="0.06539,0.08243,0.14644,0.44675" href="../../scans/p0072/b005.png" aria-label="在原书图中定位此式">见原式</a> 时，函数 <img class="inline-scan" src="../../scans/p0072/i020.png" alt="原书行内记号" width="636" height="86" style="width:7.788em;height:auto;vertical-align:-0.269em"> 的图像，以及当 <img class="inline-scan" src="../notation/p0072/expr-a6093bad7a14d4.png" alt="原书行内公式" width="208" height="76" style="width:2.547em;height:auto;vertical-align:-0.176em"> 时，反函数 <img class="inline-scan" src="../notation/p0072/expr-01aff427162602.png" alt="原书行内公式" width="377" height="114" style="width:4.616em;height:auto;vertical-align:-0.287em"> 的图像（见图。

[![原书图文，第 47 页](../../scans/p0072/b005.png)](../../scans/p0072/b005.png)

### 1.3 初等函数 {#chapter-01-s3}

[![原书图文，第 47 页](../../scans/p0072/b006.png)](../../scans/p0072/b006.png)

<img class="inline-scan" src="../notation/p0072/m029.png" alt="原书行内记号" width="64" height="44" style="width:0.792em;height:auto;vertical-align:-0.042em"> 有理函数。我们转向对熟知的初等函数进行简要回顾。最简单的函数类型是通过反复应用初等运算——加法与乘法——构造而成的。如果将这些运算应用于自变量 <img class="inline-scan" src="../../scans/p0072/i021.png" alt="原书行内记号" width="43" height="39" style="width:0.527em;height:auto;vertical-align:0.024em"> 以及一个实数集，

[![原书图文，第 47 页](../../scans/p0072/b007.png)](../../scans/p0072/b007.png)

数列 <img class="inline-scan" src="../notation/p0072/m030.png" alt="原书行内记号" width="90" height="58" style="width:1.102em;height:auto;vertical-align:-0.188em"> ... , <img class="inline-scan" src="../notation/p0072/m031.png" alt="原书行内记号" width="78" height="61" style="width:0.955em;height:auto;vertical-align:-0.212em"> 我们得到多项式。多项式是分析中最简单的函数，并且在某种意义上是基本的。

此类多项式的商，形式为

[![原书图文，第 47 页](../../scans/p0072/b008.png)](../../scans/p0072/b008.png)

它们是广义有理函数；这些函数在分母不为零的所有点处均有定义。

<a id="page-73"></a>

## 第 48 页

[原始扫描页](../../scans/p0073.png)

最简单的多项式，线性函数

[![原书图文，第 48 页](../../scans/p0073/b001.png)](../../scans/p0073/b001.png)

由一条直线表示。每一个二次函数

[![原书图文，第 48 页](../../scans/p0073/b002.png)](../../scans/p0073/b002.png)

由抛物线表示。三次多项式的图像有时被称为三次抛物线，等等。

图 1.35　x 的幂函数。

函数 <img class="inline-scan" src="../notation/p0073/m001.png" alt="原书行内记号" width="244" height="75" style="width:2.843em;height:auto;vertical-align:-0.203em"> 的图像，当指数为 <img class="inline-scan" src="../notation/p0073/m002.png" alt="原书行内记号" width="492" height="75" style="width:5.732em;height:auto;vertical-align:-0.145em"> 时，如图 <img class="inline-scan" src="../../scans/p0073/i004.png" alt="原书行内记号" width="155" height="62" style="width:1.806em;height:auto;vertical-align:-0.035em"> 所示。对于 <img class="inline-scan" src="../../scans/p0073/i005.png" alt="原书行内记号" width="40" height="42" style="width:0.466em;height:auto;vertical-align:-0.023em"> 的偶数值，函数 <img class="inline-scan" src="../notation/p0073/m003.png" alt="原书行内记号" width="245" height="74" style="width:2.854em;height:auto;vertical-align:-0.203em"> 满足方程 <img class="inline-scan" src="../notation/p0073/m004.png" alt="原书行内记号" width="422" height="86" style="width:4.917em;height:auto;vertical-align:-0.284em">，因此是偶函数；而对于 <img class="inline-scan" src="../notation/p0073/m005.png" alt="原书行内记号" width="42" height="43" style="width:0.489em;height:auto;vertical-align:-0.016em"> 的奇数值，函数满足条件 <img class="inline-scan" src="../notation/p0073/m006.png" alt="原书行内记号" width="574" height="88" style="width:6.687em;height:auto;vertical-align:-0.273em">，因此是奇函数。

有理函数中，最简单的非多项式例子是 [第 27 页](chapter-01.md#page-52)； 页中提到的函数 <img class="inline-scan" src="../../scans/p0073/i013.png" alt="原书行内记号" width="275" height="82" style="width:3.204em;height:auto;vertical-align:-0.210em">，其图像为双曲线。另一个例子是函数 <img class="inline-scan" src="../notation/p0073/m007.png" alt="原书行内记号" width="454" height="82" style="width:5.289em;height:auto;vertical-align:-0.225em">，见图 <img class="inline-scan" src="../notation/p0073/m008.png" alt="原书行内记号" width="156" height="75" style="width:1.817em;height:auto;vertical-align:-0.144em">。

[![原书图文，第 48 页](../../scans/p0073/b003.png)](../../scans/p0073/b003.png)

<a id="page-74"></a>

## 第 49 页

[原始扫描页](../../scans/p0074.png)

[![原书图文，第 49 页](../../scans/p0074/b001.png)](../../scans/p0074/b001.png)

我们立刻被有理函数集合的问题所排除，即求它们的逆。这类函数的典型例子是函数 <img class="inline-scan" src="../notation/p0074/m001.png" alt="原书行内记号" width="135" height="99" style="width:1.573em;height:auto;vertical-align:-0.203em">，它是函数 <img class="inline-scan" src="../../scans/p0074/i002.png" alt="原书行内记号" width="94" height="59" style="width:1.095em;height:auto;vertical-align:-0.047em"> 的反函数。函数 <img class="inline-scan" src="../notation/p0074/m002.png" alt="原书行内记号" width="247" height="74" style="width:2.878em;height:auto;vertical-align:-0.226em"> 在 <img class="inline-scan" src="../notation/p0074/m003.png" alt="原书行内记号" width="207" height="77" style="width:2.412em;height:auto;vertical-align:-0.238em"> 处显然单调递增且连续。因此，它有一个单值逆，我们用符号 <img class="inline-scan" src="../../scans/p0074/i004.png" alt="原书行内记号" width="306" height="98" style="width:3.565em;height:auto;vertical-align:-0.210em"> 表示，或者，交换用于因变量和自变量的字母

[![原书图文，第 49 页](../../scans/p0074/b002.png)](../../scans/p0074/b002.png)

按定义，该根总是非负的。对于奇数，函数 <img class="inline-scan" src="../notation/p0074/m004.png" alt="原书行内记号" width="78" height="56" style="width:0.909em;height:auto;vertical-align:-0.015em"> 对所有 <img class="inline-scan" src="../../scans/p0074/i006.png" alt="原书行内记号" width="59" height="54" style="width:0.687em;height:auto;vertical-align:-0.163em"> 值（包括负值）都是单调的。因此，对于奇数 <img class="inline-scan" src="../../scans/p0074/i007.png" alt="原书行内记号" width="39" height="42" style="width:0.454em;height:auto;vertical-align:-0.012em">，我们可以扩展 <img class="inline-scan" src="../../scans/p0074/i008.png" alt="原书行内记号" width="114" height="83" style="width:1.328em;height:auto;vertical-align:-0.012em"> 的定义。

[![原书图文，第 49 页](../../scans/p0074/b003.png)](../../scans/p0074/b003.png)

在此情况下，<img class="inline-scan" src="../notation/p0074/m005.png" alt="原书行内记号" width="70" height="58" style="width:0.816em;height:auto;vertical-align:-0.168em"> 的所有值，<img class="inline-scan" src="../notation/p0074/m006.png" alt="原书行内记号" width="120" height="85" style="width:1.398em;height:auto;vertical-align:-0.016em"> 为负；当 <img class="inline-scan" src="../notation/p0074/m007.png" alt="原书行内记号" width="61" height="45" style="width:0.706em;height:auto;vertical-align:-0.051em"> 为负时。更一般地，我们可以考虑

[![原书图文，第 49 页](../../scans/p0074/b004.png)](../../scans/p0074/b004.png)

其中 <img class="inline-scan" src="../notation/p0074/m008.png" alt="原书行内记号" width="153" height="80" style="width:1.783em;height:auto;vertical-align:-0.226em"> 为有理函数。此外，通过对这些特殊函数中的一个或多个施行有理运算，可构造出同类函数。例如，我们可以构造函数

[![原书图文，第 49 页](../../scans/p0074/b005.png)](../../scans/p0074/b005.png)

这些函数是代数函数的特例。（代数函数的一般概念将在卷 <img class="inline-scan" src="../../scans/p0074/i010.png" alt="原书行内记号" width="110" height="77" style="width:1.282em;height:auto;vertical-align:-0.175em"> 中定义。）

[![原书图文，第 49 页](../../scans/p0074/b006.png)](../../scans/p0074/b006.png)

<img class="inline-scan" src="../notation/p0074/m009.png" alt="原书行内记号" width="57" height="44" style="width:0.698em;height:auto;vertical-align:-0.054em"> 三角函数有理函数和代数函数是直接由基本运算定义的，而几何是我们首先获得其他函数（即所谓

[![原书图文，第 49 页](../../scans/p0074/b007.png)](../../scans/p0074/b007.png)

超越函数。<img class="inline-scan" src="../notation/p0074/m010.png" alt="原书行内记号" width="28" height="38" style="width:0.343em;height:auto;vertical-align:0.289em"> 其中，我们在此考虑初等超越函数，即三角函数、指数函数和对数函数。

在分析研究中，角度不以度、分和秒来度量，而是以弧度度量。我们将待测的角度

[![原书图文，第 49 页](../../scans/p0074/b008.png)](../../scans/p0074/b008.png)

<sup>1</sup> “超越”一词并没有什么特别深奥或神秘的意思，它只表示这些函数的定义超出了初等运算的范围，即“quod algebrae vires transcendit”。

<a id="page-75"></a>

## 第 50 页

[原始扫描页](../../scans/p0075.png)

[![原书图文，第 50 页](../../scans/p0075/b001.png)](../../scans/p0075/b001.png)

图 1.36。三角函数。

顶点位于半径为 <img class="inline-scan" src="../../scans/p0075/i001.png" alt="原书行内记号" width="50" height="72" style="width:0.594em;height:auto;vertical-align:-0.154em"> 的圆的中心，并通过该角所截出的圆周上 <img class="inline-scan" src="../../scans/p0075/i002.png" alt="原书行内记号" width="106" height="44" style="width:1.259em;height:auto;vertical-align:-0.012em"> 的长度来度量该角的大小。¹因此，一个 <img class="inline-scan" src="../../scans/p0075/i004.png" alt="原书行内记号" width="142" height="66" style="width:1.687em;height:auto;vertical-align:-0.024em"> 的角等同于一个 <img class="inline-scan" src="../notation/p0075/m001.png" alt="原书行内记号" width="53" height="38" style="width:0.630em;height:auto;vertical-align:-0.017em"> 弧度的角（具有 <img class="inline-scan" src="../../scans/p0075/i006.png" alt="原书行内记号" width="94" height="76" style="width:1.117em;height:auto;vertical-align:-0.214em"> 弧度的度量）；一个 <img class="inline-scan" src="../../scans/p0075/i007.png" alt="原书行内记号" width="108" height="66" style="width:1.283em;height:auto;vertical-align:-0.048em"> 的角具有 <img class="inline-scan" src="../notation/p0075/m002.png" alt="原书行内记号" width="139" height="83" style="width:1.651em;height:auto;vertical-align:-0.241em"> 弧度的度量；一个 <img class="inline-scan" src="../../scans/p0075/i009.png" alt="原书行内记号" width="110" height="64" style="width:1.307em;height:auto;vertical-align:-0.024em"> 的角具有 <img class="inline-scan" src="../../scans/p0075/i010.png" alt="原书行内记号" width="135" height="81" style="width:1.604em;height:auto;vertical-align:-0.238em"> 弧度的度量；一个 <img class="inline-scan" src="../../scans/p0075/i011.png" alt="原书行内记号" width="148" height="66" style="width:1.758em;height:auto;vertical-align:-0.024em"> 的角具有 <img class="inline-scan" src="../../scans/p0075/i012.png" alt="原书行内记号" width="107" height="61" style="width:1.271em;height:auto;vertical-align:-0.024em"> 弧度的度量。反之，一个 <img class="inline-scan" src="../../scans/p0075/i013.png" alt="原书行内记号" width="22" height="60" style="width:0.261em;height:auto;vertical-align:-0.024em"> 弧度的角用角度表示为

[![原书图文，第 50 页](../../scans/p0075/b002.png)](../../scans/p0075/b002.png)

或约为 <img class="inline-scan" src="../notation/p0075/m003.png" alt="原书行内记号" width="390" height="64" style="width:4.611em;height:auto;vertical-align:-0.039em">。今后，当我们提及一个角 <img class="inline-scan" src="../notation/p0075/m004.png" alt="原书行内记号" width="63" height="56" style="width:0.749em;height:auto;vertical-align:-0.183em"> 时，意指其弧度数为 <img class="inline-scan" src="../notation/p0075/m005.png" alt="原书行内记号" width="62" height="45" style="width:0.737em;height:auto;vertical-align:-0.041em"> 的角。图 1.37。

<img class="inline-scan" src="../../scans/p0075/i014.png" alt="原书行内记号" width="22" height="30" style="width:0.303em;height:auto;vertical-align:0.166em"> 角的弧度制也可以定义为对应于半径为一的圆的扇形面积的两倍。

<a id="page-76"></a>

## 第 51 页

[原始扫描页](../../scans/p0076.png)

我们简要回顾一下三角函数 <img class="inline-scan" src="../../scans/p0076/i001.png" alt="原书行内记号" width="182" height="75" style="width:2.184em;height:auto;vertical-align:-0.168em"> <img class="inline-scan" src="../../scans/p0076/i002.png" alt="原书行内记号" width="670" height="79" style="width:8.040em;height:auto;vertical-align:-0.192em"> 的含义。它们如图 <img class="inline-scan" src="../../scans/p0076/i003.png" alt="原书行内记号" width="156" height="75" style="width:1.872em;height:auto;vertical-align:-0.192em"> 所示，其中角 <img class="inline-scan" src="../../scans/p0076/i004.png" alt="原书行内记号" width="45" height="40" style="width:0.540em;height:auto;vertical-align:0.000em"> 从线段 <img class="inline-scan" src="../../scans/p0076/i005.png" alt="原书行内记号" width="120" height="62" style="width:1.440em;height:auto;vertical-align:-0.012em">（长度为 <img class="inline-scan" src="../../scans/p0076/i006.png" alt="原书行内记号" width="80" height="78" style="width:0.960em;height:auto;vertical-align:-0.180em">）开始度量，角度按逆时针方向计算。函数 <img class="inline-scan" src="../notation/p0076/m001.png" alt="原书行内记号" width="180" height="47" style="width:2.160em;height:auto;vertical-align:-0.052em"> 与 <img class="inline-scan" src="../../scans/p0076/i008.png" alt="原书行内记号" width="162" height="64" style="width:1.944em;height:auto;vertical-align:-0.036em"> 是点 <img class="inline-scan" src="../../scans/p0076/i009.png" alt="原书行内记号" width="77" height="61" style="width:0.924em;height:auto;vertical-align:-0.024em"> 的直角坐标。函数 <img class="inline-scan" src="../../scans/p0076/i010.png" alt="原书行内记号" width="833" height="75" style="width:9.996em;height:auto;vertical-align:-0.168em"> 的图像分别给出于图 <img class="inline-scan" src="../notation/p0076/m002.png" alt="原书行内记号" width="138" height="64" style="width:1.656em;height:auto;vertical-align:-0.040em"> 和图 <img class="inline-scan" src="../notation/p0076/m003.png" alt="原书行内记号" width="159" height="65" style="width:1.908em;height:auto;vertical-align:-0.040em">。

[![原书图文，第 51 页](../../scans/p0076/b001.png)](../../scans/p0076/b001.png)

后来（参见 [第 215 页](chapter-03.md#page-240)），我们将能够用分析定义代替几何定义。

图 1.38。

<img class="inline-scan" src="../../scans/p0076/i012.png" alt="原书行内记号" width="63" height="62" style="width:0.756em;height:auto;vertical-align:-0.048em"> 指数函数与对数 除了三角函数外，还有以正数 <img class="inline-scan" src="../../scans/p0076/i013.png" alt="原书行内记号" width="61" height="54" style="width:0.732em;height:auto;vertical-align:-0.144em"> 为底的指数函数。

[![原书图文，第 51 页](../../scans/p0076/b002.png)](../../scans/p0076/b002.png)

以及其逆函数，即以底数 <img class="inline-scan" src="../../scans/p0076/i014.png" alt="原书行内记号" width="60" height="56" style="width:0.720em;height:auto;vertical-align:-0.144em"> 为底的对数。

[![原书图文，第 51 页](../../scans/p0076/b003.png)](../../scans/p0076/b003.png)

<img class="inline-scan" src="../../scans/p0076/i015.png" alt="原书行内记号" width="22" height="32" style="width:0.300em;height:auto;vertical-align:0.232em"> 有时也方便引入函数 <img class="inline-scan" src="../../scans/p0076/i016.png" alt="原书行内记号" width="472" height="67" style="width:6.436em;height:auto;vertical-align:-0.123em">。

[![原书图文，第 51 页](../../scans/p0076/b004.png)](../../scans/p0076/b004.png)

<a id="page-77"></a>

## 第 52 页

[原始扫描页](../../scans/p0077.png)

也属于初等超越函数。在初等数学中，人们通常略去定义时某些固有的困难，我们也将推迟对这些困难的详细讨论，直到我们掌握更好的方法 <img class="inline-scan" src="../notation/p0077/m001.png" alt="原书行内记号" width="110" height="79" style="width:1.307em;height:auto;vertical-align:-0.194em"> 第 <img class="inline-scan" src="../notation/p0077/m002.png" alt="原书行内记号" width="423" height="84" style="width:5.026em;height:auto;vertical-align:-0.277em"> 节。然而，我们至少可以在此指出一种定义这些函数的“初等”方法。如果 <img class="inline-scan" src="../../scans/p0077/i002.png" alt="原书行内记号" width="273" height="87" style="width:3.244em;height:auto;vertical-align:-0.285em"> 是有理数（其中 <img class="inline-scan" src="../notation/p0077/m003.png" alt="原书行内记号" width="54" height="65" style="width:0.642em;height:auto;vertical-align:-0.289em"> 和 <img class="inline-scan" src="../notation/p0077/m004.png" alt="原书行内记号" width="42" height="65" style="width:0.499em;height:auto;vertical-align:-0.301em"> 为正整数），那么——假设 <img class="inline-scan" src="../notation/p0077/m005.png" alt="原书行内记号" width="44" height="44" style="width:0.523em;height:auto;vertical-align:-0.063em"> 为正——我们定义 <img class="inline-scan" src="../notation/p0077/m006.png" alt="原书行内记号" width="72" height="59" style="width:0.855em;height:auto;vertical-align:-0.039em"> 为 <img class="inline-scan" src="../notation/p0077/m007.png" alt="原书行内记号" width="419" height="102" style="width:4.978em;height:auto;vertical-align:-0.194em">，其中根按惯例取正值。由于 <img class="inline-scan" src="../notation/p0077/m008.png" alt="原书行内记号" width="43" height="41" style="width:0.511em;height:auto;vertical-align:0.007em"> 的有理值处处稠密，因此很自然地将此函数 <img class="inline-scan" src="../notation/p0077/m009.png" alt="原书行内记号" width="73" height="58" style="width:0.867em;height:auto;vertical-align:-0.052em"> 延拓为在 <img class="inline-scan" src="../../scans/p0077/i008.png" alt="原书行内记号" width="40" height="38" style="width:0.475em;height:auto;vertical-align:0.000em"> 的无理值处也有定义的连续函数，从而使得当 <img class="inline-scan" src="../notation/p0077/m011.png" alt="原书行内记号" width="44" height="40" style="width:0.523em;height:auto;vertical-align:0.031em"> 为无理时，<img class="inline-scan" src="../notation/p0077/m010.png" alt="原书行内记号" width="72" height="60" style="width:0.855em;height:auto;vertical-align:-0.017em"> 的值与当 <img class="inline-scan" src="../../scans/p0077/i010.png" alt="原书行内记号" width="42" height="38" style="width:0.499em;height:auto;vertical-align:0.012em"> 为有理时已定义的值连续。这定义了一个连续函数 <img class="inline-scan" src="../../scans/p0077/i011.png" alt="原书行内记号" width="257" height="74" style="width:3.053em;height:auto;vertical-align:-0.214em">，即“指数函数”，该函数对所有有理数 <img class="inline-scan" src="../../scans/p0077/i012.png" alt="原书行内记号" width="41" height="39" style="width:0.487em;height:auto;vertical-align:0.024em"> 取值时，给出上述 <img class="inline-scan" src="../../scans/p0077/i013.png" alt="原书行内记号" width="70" height="58" style="width:0.832em;height:auto;vertical-align:-0.012em"> 的值。我们暂时假定这种扩展实际上是可能的，并且只能以一种方式进行；但必须牢记，我们仍然有待证明

[![原书图文，第 52 页](../../scans/p0077/b001.png)](../../scans/p0077/b001.png)

因此，这就是 <img class="inline-scan" src="../notation/p0077/m012.png" alt="原书行内记号" width="126" height="64" style="width:1.497em;height:auto;vertical-align:-0.040em"> 函数

[![原书图文，第 52 页](../../scans/p0077/b002.png)](../../scans/p0077/b002.png)

可在 <img class="inline-scan" src="../../scans/p0077/i014.png" alt="原书行内记号" width="207" height="76" style="width:2.459em;height:auto;vertical-align:-0.190em"> 时定义为指数函数的反函数：<img class="inline-scan" src="../notation/p0077/m013.png" alt="原书行内记号" width="136" height="40" style="width:1.616em;height:auto;vertical-align:-0.029em">log<sub>a</sub> <img class="inline-scan" src="../notation/p0077/m014.png" alt="原书行内记号" width="42" height="58" style="width:0.499em;height:auto;vertical-align:-0.219em"> 是使 <img class="inline-scan" src="../notation/p0077/m015.png" alt="原书行内记号" width="256" height="74" style="width:3.042em;height:auto;vertical-align:-0.219em"> 成立的那个数。

[![原书图文，第 52 页](../../scans/p0077/b003.png)](../../scans/p0077/b003.png)

<img class="inline-scan" src="../../scans/p0077/i018.png" alt="原书行内记号" width="55" height="42" style="width:0.667em;height:auto;vertical-align:-0.048em"> 复合函数、符号乘积、反函数：新函数不仅经常通过有理运算组合已知函数而形成，而且更普遍、更基本地……

[![原书图文，第 52 页](../../scans/p0077/b004.png)](../../scans/p0077/b004.png)

<img class="inline-scan" src="../notation/p0077/m016.png" alt="原书行内记号" width="1048" height="85" style="width:12.452em;height:auto;vertical-align:-0.302em"> 过程或复合函数。

设 <img class="inline-scan" src="../notation/p0077/m017.png" alt="原书行内记号" width="309" height="85" style="width:3.671em;height:auto;vertical-align:-0.278em"> 为定义在区间 <img class="inline-scan" src="../../scans/p0077/i020.png" alt="原书行内记号" width="370" height="76" style="width:4.396em;height:auto;vertical-align:-0.154em"> 上且值域落在区间 <img class="inline-scan" src="../../scans/p0077/i021.png" alt="原书行内记号" width="394" height="79" style="width:4.681em;height:auto;vertical-align:-0.226em"> 内的函数。此外，设 <img class="inline-scan" src="../../scans/p0077/i022.png" alt="原书行内记号" width="300" height="83" style="width:3.564em;height:auto;vertical-align:-0.226em">

[![原书图文，第 52 页](../../scans/p0077/b005.png)](../../scans/p0077/b005.png)

设其定义域为 <img class="inline-scan" src="../notation/p0077/m018.png" alt="原书行内记号" width="399" height="82" style="width:4.741em;height:auto;vertical-align:-0.231em">。此时 <img class="inline-scan" src="../notation/p0077/m019.png" alt="原书行内记号" width="508" height="88" style="width:6.036em;height:auto;vertical-align:-0.266em"> 定义了一个 <img class="inline-scan" src="../../scans/p0077/i023.png" alt="原书行内记号" width="858" height="83" style="width:10.194em;height:auto;vertical-align:-0.285em">，该函数是“复合”或“合成”而成的。

[![原书图文，第 52 页](../../scans/p0077/b006.png)](../../scans/p0077/b006.png)

<img class="inline-scan" src="../notation/p0077/expr-86dee4f22a2f09.png" alt="原书行内公式" width="47" height="65" style="width:0.558em;height:auto;vertical-align:-0.314em"> 与 <img class="inline-scan" src="../notation/p0077/expr-2c29111a148a44.png" alt="原书行内公式" width="68" height="86" style="width:0.808em;height:auto;vertical-align:-0.278em"> 对于 <img class="inline-scan" src="../notation/p0077/expr-64afd8e810483e.png" alt="原书行内公式" width="984" height="88" style="width:11.691em;height:auto;vertical-align:-0.302em"> 由函数 <img class="inline-scan" src="../notation/p0077/expr-5578724b497aac.png" alt="原书行内公式" width="536" height="85" style="width:6.368em;height:auto;vertical-align:-0.266em"> 与 <img class="inline-scan" src="../notation/p0077/expr-0b0e9328ae83f4.png" alt="原书行内公式" width="394" height="87" style="width:4.681em;height:auto;vertical-align:-0.290em"> 构成；同样地，函数 <img class="inline-scan" src="../notation/p0077/expr-34e83fa401e11c.png" alt="原书行内公式" width="536" height="90" style="width:6.368em;height:auto;vertical-align:-0.254em"> 由 <img class="inline-scan" src="../notation/p0077/m020.png" alt="原书行内记号" width="382" height="86" style="width:4.539em;height:auto;vertical-align:-0.254em"> 与 <img class="inline-scan" src="../notation/p0077/m021.png" alt="原书行内记号" width="448" height="86" style="width:5.323em;height:auto;vertical-align:-0.278em"> 构成。用映射来解释复合函数是有益的。映射 <img class="inline-scan" src="../notation/p0077/m022.png" alt="原书行内记号" width="49" height="86" style="width:0.582em;height:auto;vertical-align:-0.254em"> 将区间 <img class="inline-scan" src="../notation/p0077/m024.png" alt="原书行内记号" width="173" height="79" style="width:2.055em;height:auto;vertical-align:-0.183em"> 的每一点 <img class="inline-scan" src="../notation/p0077/m023.png" alt="原书行内记号" width="43" height="40" style="width:0.511em;height:auto;vertical-align:0.019em"> 映为区间 <img class="inline-scan" src="../../scans/p0077/i029.png" alt="原书行内记号" width="210" height="81" style="width:2.495em;height:auto;vertical-align:-0.238em"> 内的一点 <img class="inline-scan" src="../notation/p0077/m025.png" alt="原书行内记号" width="41" height="43" style="width:0.487em;height:auto;vertical-align:0.055em">；映射 <img class="inline-scan" src="../../scans/p0077/i030.png" alt="原书行内记号" width="46" height="63" style="width:0.547em;height:auto;vertical-align:-0.273em"> 将 <img class="inline-scan" src="../notation/p0077/m027.png" alt="原书行内记号" width="182" height="84" style="width:2.162em;height:auto;vertical-align:-0.207em"> 中任意值 <img class="inline-scan" src="../notation/p0077/m026.png" alt="原书行内记号" width="41" height="42" style="width:0.487em;height:auto;vertical-align:0.007em"> 映为一点 <img class="inline-scan" src="../notation/p0077/m028.png" alt="原书行内记号" width="61" height="57" style="width:0.725em;height:auto;vertical-align:-0.219em">。设 <img class="inline-scan" src="../notation/p0077/m029.png" alt="原书行内记号" width="436" height="85" style="width:5.180em;height:auto;vertical-align:-0.302em"> 为“符号积”<img class="inline-scan" src="../../scans/p0077/i033.png" alt="原书行内记号" width="94" height="87" style="width:1.117em;height:auto;vertical-align:-0.238em"> 的映射。

[![原书图文，第 52 页](../../scans/p0077/b007.png)](../../scans/p0077/b007.png)

<img class="inline-scan" src="../notation/p0077/m030.png" alt="原书行内记号" width="21" height="32" style="width:0.300em;height:auto;vertical-align:0.267em"> 这在[第 152 页](chapter-02.md#page-177)。完成。

<a id="page-78"></a>

## 第 53 页

[原始扫描页](../../scans/p0078.png)

<img class="inline-scan" src="../notation/p0078/m001.png" alt="原书行内记号" width="50" height="66" style="width:0.594em;height:auto;vertical-align:-0.325em"> 与 <img class="inline-scan" src="../notation/p0078/m002.png" alt="原书行内记号" width="67" height="86" style="width:0.796em;height:auto;vertical-align:-0.265em">，即依次执行 <img class="inline-scan" src="../notation/p0078/m003.png" alt="原书行内记号" width="48" height="86" style="width:0.570em;height:auto;vertical-align:-0.253em"> 与 <img class="inline-scan" src="../notation/p0078/m004.png" alt="原书行内记号" width="48" height="66" style="width:0.570em;height:auto;vertical-align:-0.289em"> 的映射；对于 <img class="inline-scan" src="../notation/p0078/m006.png" alt="原书行内记号" width="172" height="78" style="width:2.044em;height:auto;vertical-align:-0.206em"> 中的每一个 <img class="inline-scan" src="../notation/p0078/m005.png" alt="原书行内记号" width="42" height="41" style="width:0.499em;height:auto;vertical-align:0.008em">，我们构造其在映射 <img class="inline-scan" src="../notation/p0078/m007.png" alt="原书行内记号" width="70" height="86" style="width:0.832em;height:auto;vertical-align:-0.253em"> 下的像 <img class="inline-scan" src="../../scans/p0078/i004.png" alt="原书行内记号" width="39" height="41" style="width:0.463em;height:auto;vertical-align:0.000em">，并

[![原书图文，第 53 页](../../scans/p0078/b001.png)](../../scans/p0078/b001.png)

然后，将 <img class="inline-scan" src="../notation/p0078/m008.png" alt="原书行内记号" width="49" height="65" style="width:0.582em;height:auto;vertical-align:-0.277em"> 应用于图像 <img class="inline-scan" src="../notation/p0078/m009.png" alt="原书行内记号" width="329" height="86" style="width:3.909em;height:auto;vertical-align:-0.241em">，得到 <img class="inline-scan" src="../notation/p0078/m010.png" alt="原书行内记号" width="675" height="89" style="width:8.020em;height:auto;vertical-align:-0.277em">（见图 <img class="inline-scan" src="../notation/p0078/m011.png" alt="原书行内记号" width="181" height="78" style="width:2.150em;height:auto;vertical-align:-0.218em">）。这样的符号乘积 <img class="inline-scan" src="../notation/p0078/m012.png" alt="原书行内记号" width="94" height="86" style="width:1.117em;height:auto;vertical-align:-0.253em"> 对任何类型的运算都是自然且合理的；它表示我们首先执行 <img class="inline-scan" src="../notation/p0078/m013.png" alt="原书行内记号" width="70" height="85" style="width:0.832em;height:auto;vertical-align:-0.230em">，然后对结果执行 g。¹我们必须不要把两个函数的符号乘积 <img class="inline-scan" src="../notation/p0078/m014.png" alt="原书行内记号" width="653" height="90" style="width:7.758em;height:auto;vertical-align:-0.277em"> 与函数的普通代数乘积 <img class="inline-scan" src="../../scans/p0078/i012.png" alt="原书行内记号" width="351" height="87" style="width:4.170em;height:auto;vertical-align:-0.297em"> 混淆，在后者中，<img class="inline-scan" src="../notation/p0078/m015.png" alt="原书行内记号" width="142" height="86" style="width:1.687em;height:auto;vertical-align:-0.290em"> 和 <img class="inline-scan" src="../notation/p0078/m016.png" alt="原书行内记号" width="141" height="84" style="width:1.675em;height:auto;vertical-align:-0.254em"> 针对同一个参数 <img class="inline-scan" src="../../scans/p0078/i014.png" alt="原书行内记号" width="42" height="38" style="width:0.499em;height:auto;vertical-align:0.012em"> 分别形成（即对同一点应用映射），并由此形成函数值的乘积。

自然，符号乘积不能期望是可交换的。

[![原书图文，第 53 页](../../scans/p0078/b002.png)](../../scans/p0078/b002.png)

一般而言，<img class="inline-scan" src="../notation/p0078/m017.png" alt="原书行内记号" width="150" height="89" style="width:1.782em;height:auto;vertical-align:-0.302em"> 与 <img class="inline-scan" src="../notation/p0078/m018.png" alt="原书行内记号" width="146" height="93" style="width:1.735em;height:auto;vertical-align:-0.361em"> 并不相同，即使两者均有定义；

图 1.39　两个映射的符号乘积 gφ = f。

运算的先后顺序至关重要。例如，如果 <img class="inline-scan" src="../notation/p0078/m019.png" alt="原书行内记号" width="50" height="86" style="width:0.594em;height:auto;vertical-align:-0.254em"> 表示“将一个数加上 <img class="inline-scan" src="../notation/p0078/m020.png" alt="原书行内记号" width="25" height="61" style="width:0.297em;height:auto;vertical-align:-0.005em">"这一运算，而 <img class="inline-scan" src="../notation/p0078/m021.png" alt="原书行内记号" width="49" height="65" style="width:0.582em;height:auto;vertical-align:-0.301em"> 表示“将一个数乘以 <img class="inline-scan" src="../notation/p0078/m022.png" alt="原书行内记号" width="106" height="74" style="width:1.259em;height:auto;vertical-align:-0.170em">"这一运算，那么

[![原书图文，第 53 页](../../scans/p0078/b003.png)](../../scans/p0078/b003.png)

（见图 1.40。）

为了能够构成两个映射 <img class="inline-scan" src="../../scans/p0078/i020.png" alt="原书行内记号" width="93" height="94" style="width:1.105em;height:auto;vertical-align:-0.356em"> 的符号乘积，"因子" <img class="inline-scan" src="../notation/p0078/m023.png" alt="原书行内记号" width="49" height="64" style="width:0.582em;height:auto;vertical-align:-0.302em"> 和 <img class="inline-scan" src="../notation/p0078/m024.png" alt="原书行内记号" width="50" height="86" style="width:0.594em;height:auto;vertical-align:-0.266em"> 必须能够衔接，即 <img class="inline-scan" src="../../scans/p0078/i022.png" alt="原书行内记号" width="47" height="64" style="width:0.558em;height:auto;vertical-align:-0.250em"> 的定义域必须包含 <img class="inline-scan" src="../../scans/p0078/i023.png" alt="原书行内记号" width="74" height="82" style="width:0.879em;height:auto;vertical-align:-0.202em"> 的值域；因此，当 <img class="inline-scan" src="../notation/p0078/m025.png" alt="原书行内记号" width="96" height="90" style="width:1.141em;height:auto;vertical-align:-0.254em"> 无法构成时，

[![原书图文，第 53 页](../../scans/p0078/b004.png)](../../scans/p0078/b004.png)

并且 <img class="inline-scan" src="../notation/p0078/m026.png" alt="原书行内记号" width="601" height="86" style="width:7.141em;height:auto;vertical-align:-0.219em"> <img class="inline-scan" src="../notation/p0078/m027.png" alt="原书行内记号" width="22" height="33" style="width:0.307em;height:auto;vertical-align:0.245em"> 乘积 <img class="inline-scan" src="../notation/p0078/m028.png" alt="原书行内记号" width="87" height="74" style="width:1.214em;height:auto;vertical-align:-0.327em"> 对应于先执行 <img class="inline-scan" src="../notation/p0078/m029.png" alt="原书行内记号" width="40" height="69" style="width:0.558em;height:auto;vertical-align:-0.215em"> 然后 <img class="inline-scan" src="../notation/p0078/m030.png" alt="原书行内记号" width="47" height="57" style="width:0.656em;height:auto;vertical-align:-0.285em">（按此顺序）乍看似乎不自然，但实际上对应于数学中一贯采用的惯例：将函数的参数 <img class="inline-scan" src="../../scans/p0078/i025.png" alt="原书行内记号" width="35" height="32" style="width:0.488em;height:auto;vertical-align:0.056em"> 写在该函数 <img class="inline-scan" src="../../scans/p0078/i026.png" alt="原书行内记号" width="208" height="73" style="width:2.902em;height:auto;vertical-align:-0.265em"> 的 <img class="inline-scan" src="../notation/p0078/m031.png" alt="原书行内记号" width="377" height="74" style="width:5.260em;height:auto;vertical-align:-0.312em"> 右侧。例如，<img class="inline-scan" src="../notation/p0078/m032.png" alt="原书行内记号" width="82" height="55" style="width:1.144em;height:auto;vertical-align:-0.019em">(log x) 总是表示先取 <img class="inline-scan" src="../../scans/p0078/i029.png" alt="原书行内记号" width="35" height="32" style="width:0.488em;height:auto;vertical-align:0.042em"> 的对数，再求所得结果的正弦，不能把这个顺序颠倒。

<a id="page-79"></a>

## 第 54 页

[原始扫描页](../../scans/p0079.png)

[![原书图文，第 54 页](../../scans/p0079/b001.png)](../../scans/p0079/b001.png)

考虑复合多次的函数是有益的。这样的函数是可以通过连续复合构造出来的。我们将符号性地写作 <img class="inline-scan" src="../notation/p0079/expr-b5844d344cd9e4.png" alt="原书行内公式" width="327" height="89" style="width:3.810em;height:auto;vertical-align:-0.261em"> 图 1.40。映射的非交换性。

逆函数 在映射的积的语境下，“逆函数”这一概念变得更为清晰。考虑映射 <img class="inline-scan" src="../../scans/p0079/i001.png" alt="原书行内记号" width="47" height="83" style="width:0.548em;height:auto;vertical-align:-0.221em">，它将定义域 <img class="inline-scan" src="../../scans/p0079/i003.png" alt="原书行内记号" width="48" height="83" style="width:0.559em;height:auto;vertical-align:-0.233em"> 中的点 <img class="inline-scan" src="../notation/p0079/m001.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:0.007em"> 映为像 <img class="inline-scan" src="../../scans/p0079/i004.png" alt="原书行内记号" width="327" height="83" style="width:3.810em;height:auto;vertical-align:-0.233em">。假设我们的映射 <img class="inline-scan" src="../notation/p0079/m002.png" alt="原书行内记号" width="49" height="85" style="width:0.571em;height:auto;vertical-align:-0.238em"> 满足：不同的 <img class="inline-scan" src="../../scans/p0079/i006.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.035em"> 总是映为不同的 <img class="inline-scan" src="../../scans/p0079/i007.png" alt="原书行内记号" width="59" height="42" style="width:0.687em;height:auto;vertical-align:-0.012em">。该映射随后称为“一对一”。此时，一个值 <img class="inline-scan" src="../../scans/p0079/i008.png" alt="原书行内记号" width="40" height="42" style="width:0.466em;height:auto;vertical-align:-0.035em"> 至多是一个值 <img class="inline-scan" src="../../scans/p0079/i009.png" alt="原书行内记号" width="59" height="42" style="width:0.687em;height:auto;vertical-align:-0.012em"> 的像。对于 <img class="inline-scan" src="../../scans/p0079/i010.png" alt="原书行内记号" width="39" height="42" style="width:0.454em;height:auto;vertical-align:-0.023em"> 的每一个值，只要它属于 <img class="inline-scan" src="../../scans/p0079/i011.png" alt="原书行内记号" width="50" height="85" style="width:0.583em;height:auto;vertical-align:-0.233em"> 的值域，我们就赋予它一个值 <img class="inline-scan" src="../../scans/p0079/i012.png" alt="原书行内记号" width="305" height="83" style="width:3.553em;height:auto;vertical-align:-0.245em">，使得 <img class="inline-scan" src="../../scans/p0079/i013.png" alt="原书行内记号" width="40" height="42" style="width:0.466em;height:auto;vertical-align:0.000em"> 是 <img class="inline-scan" src="../../scans/p0079/i014.png" alt="原书行内记号" width="68" height="84" style="width:0.792em;height:auto;vertical-align:-0.210em"> 的像。通过这种方式，我们定义了一个映射 <img class="inline-scan" src="../../scans/p0079/i015.png" alt="原书行内记号" width="47" height="63" style="width:0.548em;height:auto;vertical-align:-0.268em">，它的定义域是 <img class="inline-scan" src="../../scans/p0079/i016.png" alt="原书行内记号" width="48" height="84" style="width:0.559em;height:auto;vertical-align:-0.221em"> 的值域，并且当它作用于 <img class="inline-scan" src="../../scans/p0079/i018.png" alt="原书行内记号" width="381" height="86" style="width:4.439em;height:auto;vertical-align:-0.245em"> 的像 <img class="inline-scan" src="../../scans/p0079/i017.png" alt="原书行内记号" width="307" height="84" style="width:3.577em;height:auto;vertical-align:-0.221em"> 时，会还原出原来的值 <img class="inline-scan" src="../../scans/p0079/i019.png" alt="原书行内记号" width="61" height="54" style="width:0.711em;height:auto;vertical-align:-0.151em">，即 <img class="inline-scan" src="../../scans/p0079/i020.png" alt="原书行内记号" width="430" height="86" style="width:5.010em;height:auto;vertical-align:-0.256em">。我们称 <img class="inline-scan" src="../notation/p0079/m003.png" alt="原书行内记号" width="50" height="65" style="width:0.583em;height:auto;vertical-align:-0.273em"> 为 <img class="inline-scan" src="../../scans/p0079/i022.png" alt="原书行内记号" width="66" height="83" style="width:0.769em;height:auto;vertical-align:-0.233em"> 的逆。它由符号方程 <img class="inline-scan" src="../../scans/p0079/i023.png" alt="原书行内记号" width="323" height="87" style="width:3.763em;height:auto;vertical-align:-0.268em"> 刻画。恒等映射

[![原书图文，第 54 页](../../scans/p0079/b003.png)](../../scans/p0079/b003.png)

我们定义恒等映射 <img class="inline-scan" src="../../scans/p0079/i024.png" alt="原书行内记号" width="39" height="59" style="width:0.454em;height:auto;vertical-align:-0.012em"> 为将每一个 <img class="inline-scan" src="../notation/p0079/m004.png" alt="原书行内记号" width="44" height="40" style="width:0.513em;height:auto;vertical-align:0.019em"> 映到其自身的映射；对于 <img class="inline-scan" src="../notation/p0079/m006.png" alt="原书行内记号" width="49" height="85" style="width:0.571em;height:auto;vertical-align:-0.214em"> 的逆 <img class="inline-scan" src="../notation/p0079/m005.png" alt="原书行内记号" width="48" height="64" style="width:0.559em;height:auto;vertical-align:-0.249em">，则 <img class="inline-scan" src="../notation/p0079/m007.png" alt="原书行内记号" width="292" height="90" style="width:3.402em;height:auto;vertical-align:-0.261em">。映射 <img class="inline-scan" src="../../scans/p0079/i027.png" alt="原书行内记号" width="39" height="59" style="width:0.454em;height:auto;vertical-align:0.023em"> 在符号乘法中扮演的角色，如同普通乘法中的数 <img class="inline-scan" src="../../scans/p0079/i028.png" alt="原书行内记号" width="23" height="60" style="width:0.268em;height:auto;vertical-align:0.000em">；乘以 <img class="inline-scan" src="../notation/p0079/m008.png" alt="原书行内记号" width="41" height="61" style="width:0.478em;height:auto;vertical-align:-0.028em"> 不改变一个映射。因此，方程 <img class="inline-scan" src="../../scans/p0079/i032.png" alt="原书行内记号" width="259" height="87" style="width:3.017em;height:auto;vertical-align:-0.233em"> 暗示了逆 <img class="inline-scan" src="../../scans/p0079/i034.png" alt="原书行内记号" width="67" height="84" style="width:0.781em;height:auto;vertical-align:-0.175em"> 的记号 <img class="inline-scan" src="../../scans/p0079/i033.png" alt="原书行内记号" width="286" height="87" style="width:3.332em;height:auto;vertical-align:-0.233em">。例如，函数 <img class="inline-scan" src="../notation/p0079/m009.png" alt="原书行内记号" width="328" height="64" style="width:3.821em;height:auto;vertical-align:-0.005em"> 的逆 <img class="inline-scan" src="../../scans/p0079/i035.png" alt="原书行内记号" width="458" height="61" style="width:5.336em;height:auto;vertical-align:0.000em"> 通常记为 <img class="inline-scan" src="../../scans/p0079/i037.png" alt="原书行内记号" width="441" height="62" style="width:5.138em;height:auto;vertical-align:-0.012em">。

[![原书图文，第 54 页](../../scans/p0079/b004.png)](../../scans/p0079/b004.png)

更确切地说，<img class="inline-scan" src="../notation/p0079/expr-a851a6dad6cabd.png" alt="原书行内公式" width="87" height="73" style="width:1.200em;height:auto;vertical-align:-0.294em"> 与 <img class="inline-scan" src="../notation/p0079/expr-6c032f83649e03.png" alt="原书行内公式" width="45" height="62" style="width:0.621em;height:auto;vertical-align:-0.170em"> 在 <img class="inline-scan" src="../notation/p0079/expr-af65a77ca28c1f.png" alt="原书行内公式" width="59" height="68" style="width:0.814em;height:auto;vertical-align:-0.225em"> <img class="inline-scan" src="../../scans/p0079/i038.png" alt="原书行内记号" width="20" height="30" style="width:0.276em;height:auto;vertical-align:0.290em"> 的域上一致。这不应与代数 <img class="inline-scan" src="../../scans/p0079/i039.png" alt="原书行内记号" width="567" height="74" style="width:7.821em;height:auto;vertical-align:-0.262em"> 相混淆。

<a id="page-80"></a>

## 第 55 页

[原始扫描页](../../scans/p0080.png)

由逆 <img class="inline-scan" src="../notation/p0080/m001.png" alt="原书行内记号" width="49" height="65" style="width:0.594em;height:auto;vertical-align:-0.295em"> 的 <img class="inline-scan" src="../notation/p0080/m002.png" alt="原书行内记号" width="49" height="86" style="width:0.594em;height:auto;vertical-align:-0.258em"> 的定义可知，<img class="inline-scan" src="../notation/p0080/m003.png" alt="原书行内记号" width="208" height="86" style="width:2.521em;height:auto;vertical-align:-0.222em"> 是 <img class="inline-scan" src="../notation/p0080/m004.png" alt="原书行内记号" width="49" height="65" style="width:0.594em;height:auto;vertical-align:-0.283em"> 的逆，因此不仅 <img class="inline-scan" src="../notation/p0080/m005.png" alt="原书行内记号" width="319" height="89" style="width:3.867em;height:auto;vertical-align:-0.295em"> 成立，而且 <img class="inline-scan" src="../notation/p0080/m006.png" alt="原书行内记号" width="428" height="89" style="width:5.188em;height:auto;vertical-align:-0.307em"> <img class="inline-scan" src="../../scans/p0080/i006.png" alt="原书行内记号" width="30" height="33" style="width:0.364em;height:auto;vertical-align:0.315em"> 也成立。一个单调函数 <img class="inline-scan" src="../../scans/p0080/i007.png" alt="原书行内记号" width="283" height="70" style="width:3.430em;height:auto;vertical-align:-0.145em">，定义在区间 <img class="inline-scan" src="../notation/p0080/m007.png" alt="原书行内记号" width="345" height="68" style="width:4.182em;height:auto;vertical-align:-0.137em"> 上，显然确定了一个 <img class="inline-scan" src="../../scans/p0080/i009.png" alt="原书行内记号" width="85" height="55" style="width:1.030em;height:auto;vertical-align:0.012em"> 映射。如果此外 <img class="inline-scan" src="../../scans/p0080/i010.png" alt="原书行内记号" width="40" height="67" style="width:0.485em;height:auto;vertical-align:-0.182em"> 是连续的，那么正如我们之前所见，由介值定理 <img class="inline-scan" src="../../scans/p0080/i011.png" alt="原书行内记号" width="225" height="80" style="width:2.727em;height:auto;vertical-align:-0.303em"> 可知，<img class="inline-scan" src="../../scans/p0080/i012.png" alt="原书行内记号" width="39" height="67" style="width:0.473em;height:auto;vertical-align:-0.158em"> 的值域是以 <img class="inline-scan" src="../notation/p0080/m008.png" alt="原书行内记号" width="128" height="73" style="width:1.552em;height:auto;vertical-align:-0.199em"> 和 <img class="inline-scan" src="../notation/p0080/m009.png" alt="原书行内记号" width="147" height="72" style="width:1.782em;height:auto;vertical-align:-0.199em"> 为端点的区间。在这种情况下，<img class="inline-scan" src="../notation/p0080/m011.png" alt="原书行内记号" width="42" height="69" style="width:0.509em;height:auto;vertical-align:-0.186em"> 的逆 <img class="inline-scan" src="../notation/p0080/m010.png" alt="原书行内记号" width="53" height="63" style="width:0.642em;height:auto;vertical-align:-0.295em"> 存在，并且在该后一区间上再次是单调且连续的。事实上，单调连续函数是那些具有反函数或定义一一映射的连续函数中的唯一一类。确实，设 <img class="inline-scan" src="../notation/p0080/m012.png" alt="原书行内记号" width="286" height="72" style="width:3.467em;height:auto;vertical-align:-0.175em"> 为闭区间 <img class="inline-scan" src="../notation/p0080/m013.png" alt="原书行内记号" width="160" height="70" style="width:1.939em;height:auto;vertical-align:-0.175em"> 上的连续函数，它将区间内不同的 <img class="inline-scan" src="../notation/p0080/m014.png" alt="原书行内记号" width="41" height="37" style="width:0.497em;height:auto;vertical-align:0.020em"> 映为不同的 <img class="inline-scan" src="../../scans/p0080/i018.png" alt="原书行内记号" width="55" height="38" style="width:0.667em;height:auto;vertical-align:-0.036em">。因此，特别地，值 <img class="inline-scan" src="../notation/p0080/m015.png" alt="原书行内记号" width="288" height="71" style="width:3.491em;height:auto;vertical-align:-0.150em"> 和 <img class="inline-scan" src="../notation/p0080/m016.png" alt="原书行内记号" width="287" height="71" style="width:3.479em;height:auto;vertical-align:-0.175em"> 是不同的。我们假设，例如，<img class="inline-scan" src="../../scans/p0080/i020.png" alt="原书行内记号" width="211" height="68" style="width:2.558em;height:auto;vertical-align:-0.158em"> 成立。于是我们

[![原书图文，第 55 页](../../scans/p0080/b001.png)](../../scans/p0080/b001.png)

可以证明 ϕ(x) 在整个区间上单调递增。否则，便能找到满足 a ≤ c < d ≤ b 的两个值 c 和 d，使 ϕ(d) < ϕ(c)。若还有 ϕ(d) ≥ ϕ(a)，则由介值定理可知，区间 [a, c] 中存在一点 ξ，使得 ϕ(ξ) = ϕ(d)。这个 ξ 与 d 不同，因此映射不可能是 一一映射。反之，若 ϕ(d) < ϕ(a) = α，则 ϕ(a) 介于 ϕ(d) 与 ϕ(b) 之间，从而存在一点 ξ，位于

[![原书图文，第 55 页](../../scans/p0080/b002.png)](../../scans/p0080/b002.png)

在 <img class="inline-scan" src="../notation/p0080/m027.png" alt="原书行内记号" width="48" height="59" style="width:0.582em;height:auto;vertical-align:-0.016em"> 与 <img class="inline-scan" src="../notation/p0080/m028.png" alt="原书行内记号" width="41" height="60" style="width:0.497em;height:auto;vertical-align:-0.040em"> 之间，且满足 <img class="inline-scan" src="../notation/p0080/m029.png" alt="原书行内记号" width="394" height="72" style="width:4.776em;height:auto;vertical-align:-0.198em">，这也与 <img class="inline-scan" src="../notation/p0080/m030.png" alt="原书行内记号" width="87" height="58" style="width:1.055em;height:auto;vertical-align:-0.016em"> 的 <img class="inline-scan" src="../notation/p0080/m031.png" alt="原书行内记号" width="59" height="70" style="width:0.715em;height:auto;vertical-align:-0.187em"> 性质相矛盾。复合函数的重要且几乎是显然的性质是：若 <img class="inline-scan" src="../notation/p0080/m033.png" alt="原书行内记号" width="265" height="89" style="width:3.212em;height:auto;vertical-align:-0.308em"> 连续（在其定义域内），则 <img class="inline-scan" src="../notation/p0080/m032.png" alt="原书行内记号" width="661" height="89" style="width:8.012em;height:auto;vertical-align:-0.308em"> 也连续。确实，对于给定的正数 <img class="inline-scan" src="../../scans/p0080/i039.png" alt="原书行内记号" width="31" height="36" style="width:0.376em;height:auto;vertical-align:0.000em">，我们有

[![原书图文，第 55 页](../../scans/p0080/b003.png)](../../scans/p0080/b003.png)

作为函数 <img class="inline-scan" src="../../scans/p0080/i040.png" alt="原书行内记号" width="64" height="63" style="width:0.776em;height:auto;vertical-align:-0.291em"> 连续性的结果，由于 <a class="formula-context" data-focus="0.00963,0.00143,0.02847,0.25992" href="../../scans/p0080/b004.png" aria-label="在原书图中定位此式">见原式</a> 也是连续的，因此对于所有满足 <img class="inline-scan" src="../notation/p0080/m034.png" alt="原书行内记号" width="461" height="83" style="width:5.588em;height:auto;vertical-align:-0.235em"> 的 <img class="inline-scan" src="../notation/p0080/expr-9cb4cd6e97f75b.png" alt="原书行内公式" width="46" height="41" style="width:0.558em;height:auto;vertical-align:0.045em">，当存在某个合适的正数 <img class="inline-scan" src="../notation/p0080/m035.png" alt="原书行内记号" width="80" height="68" style="width:0.970em;height:auto;vertical-align:-0.041em"> 时，必有 <img class="inline-scan" src="../notation/p0080/expr-f771a2415e8194.png" alt="原书行内公式" width="646" height="86" style="width:7.830em;height:auto;vertical-align:-0.259em">。因此，对于 <img class="inline-scan" src="../notation/p0080/expr-2bcf21763d3493.png" alt="原书行内公式" width="459" height="83" style="width:5.564em;height:auto;vertical-align:-0.187em">

[![原书图文，第 55 页](../../scans/p0080/b004.png)](../../scans/p0080/b004.png)

这显示了函数在点处的连续性。

[![原书图文，第 55 页](../../scans/p0080/b005.png)](../../scans/p0080/b005.png)

在证明像 <img class="inline-scan" src="../notation/p0080/m036.png" alt="原书行内记号" width="309" height="101" style="width:3.745em;height:auto;vertical-align:-0.138em"> 这样的复合函数的连续性时，引用这个一般定理要容易得多，而直接为这个函数构造一个连续模则困难得多。

### 1.4 数列 {#chapter-01-s4}

迄今为止，我们只考虑自变量连续或定义域由一个或多个区间构成的函数。然而，数学中还有许多情况，其中量 <img class="inline-scan" src="../../scans/p0080/i042.png" alt="原书行内记号" width="41" height="42" style="width:0.497em;height:auto;vertical-align:0.036em">

<a id="page-81"></a>

## 第 56 页

[原始扫描页](../../scans/p0081.png)

依赖于一个正整数 <img class="inline-scan" src="../../scans/p0081/i001.png" alt="原书行内记号" width="60" height="42" style="width:0.720em;height:auto;vertical-align:0.000em">。这样的函数 <img class="inline-scan" src="../../scans/p0081/i002.png" alt="原书行内记号" width="136" height="79" style="width:1.632em;height:auto;vertical-align:-0.204em"> 将每一个自然数 <img class="inline-scan" src="../../scans/p0081/i003.png" alt="原书行内记号" width="58" height="41" style="width:0.696em;height:auto;vertical-align:-0.024em"> 对应一个值。函数 <img class="inline-scan" src="../../scans/p0081/i004.png" alt="原书行内记号" width="136" height="79" style="width:1.632em;height:auto;vertical-align:-0.228em"> 称为数列，具体地，若 <img class="inline-scan" src="../../scans/p0081/i005.png" alt="原书行内记号" width="40" height="40" style="width:0.480em;height:auto;vertical-align:0.000em"> 遍历所有正整数，则称为无穷数列。通常，我们将 <img class="inline-scan" src="../../scans/p0081/i007.png" alt="原书行内记号" width="102" height="79" style="width:1.224em;height:auto;vertical-align:-0.204em"> 写为 <img class="inline-scan" src="../../scans/p0081/i008.png" alt="原书行内记号" width="135" height="80" style="width:1.620em;height:auto;vertical-align:-0.204em"> 的 <img class="inline-scan" src="../../scans/p0081/i009.png" alt="原书行内记号" width="155" height="63" style="width:1.860em;height:auto;vertical-align:-0.024em"> 项，并认为这些元素是按下标 <img class="inline-scan" src="../../scans/p0081/i010.png" alt="原书行内记号" width="69" height="43" style="width:0.828em;height:auto;vertical-align:-0.012em"> 递增的顺序排列成序列的。

[![原书图文，第 56 页](../../scans/p0081/b001.png)](../../scans/p0081/b001.png)

此处，数值 <img class="inline-scan" src="../notation/p0081/m001.png" alt="原书行内记号" width="78" height="61" style="width:0.936em;height:auto;vertical-align:-0.233em"> 对 <img class="inline-scan" src="../notation/p0081/m002.png" alt="原书行内记号" width="42" height="44" style="width:0.504em;height:auto;vertical-align:-0.029em"> 的依赖关系可由任意法则定义，特别是，数值 <img class="inline-scan" src="../../scans/p0081/i012.png" alt="原书行内记号" width="77" height="60" style="width:0.924em;height:auto;vertical-align:-0.240em"> 不必互不相同。序列的概念最易通过实例来把握。

[![原书图文，第 56 页](../../scans/p0081/b002.png)](../../scans/p0081/b002.png)

<img class="inline-scan" src="../../scans/p0081/i013.png" alt="原书行内记号" width="50" height="62" style="width:0.600em;height:auto;vertical-align:-0.024em"> 前 <img class="inline-scan" src="../notation/p0081/m003.png" alt="原书行内记号" width="41" height="43" style="width:0.492em;height:auto;vertical-align:-0.029em"> 个整数之和

[![原书图文，第 56 页](../../scans/p0081/b003.png)](../../scans/p0081/b003.png)

是 <img class="inline-scan" src="../../scans/p0081/i015.png" alt="原书行内记号" width="61" height="54" style="width:0.732em;height:auto;vertical-align:-0.168em"> 的函数，由此产生序列

[![原书图文，第 56 页](../../scans/p0081/b004.png)](../../scans/p0081/b004.png)

<img class="inline-scan" src="../../scans/p0081/i016.png" alt="原书行内记号" width="57" height="60" style="width:0.684em;height:auto;vertical-align:0.000em"> 另一个关于 <img class="inline-scan" src="../../scans/p0081/i017.png" alt="原书行内记号" width="39" height="40" style="width:0.468em;height:auto;vertical-align:0.000em"> 的简单函数是表达式 <img class="inline-scan" src="../../scans/p0081/i018.png" alt="原书行内记号" width="466" height="76" style="width:5.592em;height:auto;vertical-align:-0.168em">，即前 <img class="inline-scan" src="../notation/p0081/m004.png" alt="原书行内记号" width="41" height="43" style="width:0.492em;height:auto;vertical-align:-0.017em"> 个整数的乘积。

[![原书图文，第 56 页](../../scans/p0081/b005.png)](../../scans/p0081/b005.png)

<img class="inline-scan" src="../../scans/p0081/i020.png" alt="原书行内记号" width="55" height="61" style="width:0.660em;height:auto;vertical-align:-0.024em"> 每一个合数 <img class="inline-scan" src="../../scans/p0081/i021.png" alt="原书行内记号" width="198" height="69" style="width:2.376em;height:auto;vertical-align:-0.108em"> 都能被多于两个正整数整除，而素数仅能被其自身和 <img class="inline-scan" src="../../scans/p0081/i022.png" alt="原书行内记号" width="50" height="61" style="width:0.600em;height:auto;vertical-align:-0.024em"> 整除。我们显然可以将 <img class="inline-scan" src="../notation/p0081/m005.png" alt="原书行内记号" width="144" height="81" style="width:1.728em;height:auto;vertical-align:-0.233em"> 表示为 <img class="inline-scan" src="../../scans/p0081/i024.png" alt="原书行内记号" width="39" height="41" style="width:0.468em;height:auto;vertical-align:-0.012em"> 的约数个数，将其视为关于 <img class="inline-scan" src="../../scans/p0081/i025.png" alt="原书行内记号" width="40" height="42" style="width:0.480em;height:auto;vertical-align:-0.024em"> 本身的函数。对于最初几个数，由下表给出：

[![原书图文，第 56 页](../../scans/p0081/b006.png)](../../scans/p0081/b006.png)

<img class="inline-scan" src="../../scans/p0081/i026.png" alt="原书行内记号" width="61" height="63" style="width:0.732em;height:auto;vertical-align:-0.036em"> 在数论中极为重要的一个序列是 <img class="inline-scan" src="../../scans/p0081/i027.png" alt="原书行内记号" width="162" height="80" style="width:1.944em;height:auto;vertical-align:-0.216em"> 小于数 <img class="inline-scan" src="../../scans/p0081/i028.png" alt="原书行内记号" width="59" height="42" style="width:0.708em;height:auto;vertical-align:0.000em"> 的素数个数。对其进行的详细研究是其中最迷人的问题之一。主要结果是：数<img class="inline-scan" src="../../scans/p0081/i029.png" alt="原书行内记号" width="142" height="80" style="width:1.704em;height:auto;vertical-align:-0.216em">给出<img class="inline-scan" src="../../scans/p0081/i030.png" alt="原书行内记号" width="546" height="86" style="width:6.552em;height:auto;vertical-align:-0.276em">对于大数值，<img class="inline-scan" src="../../scans/p0081/i031.png" alt="原书行内记号" width="61" height="54" style="width:0.732em;height:auto;vertical-align:-0.156em">由该函数<img class="inline-scan" src="../../scans/p0081/i032.png" alt="原书行内记号" width="264" height="87" style="width:3.168em;height:auto;vertical-align:-0.276em">其中，由<img class="inline-scan" src="../../scans/p0081/i033.png" alt="原书行内记号" width="177" height="82" style="width:2.124em;height:auto;vertical-align:-0.264em">我们指的是以“自然底”为底的对数。<img class="inline-scan" src="../../scans/p0081/i034.png" alt="原书行内记号" width="54" height="53" style="width:0.648em;height:auto;vertical-align:-0.156em">待后定义<img class="inline-scan" src="../../scans/p0081/i035.png" alt="原书行内记号" width="260" height="84" style="width:3.120em;height:auto;vertical-align:-0.264em">

[![原书图文，第 56 页](../../scans/p0081/b007.png)](../../scans/p0081/b007.png)

<img class="inline-scan" src="../../scans/p0081/i036.png" alt="原书行内记号" width="21" height="31" style="width:0.293em;height:auto;vertical-align:0.251em"> 即，数 <img class="inline-scan" src="../../scans/p0081/i037.png" alt="原书行内记号" width="118" height="62" style="width:1.647em;height:auto;vertical-align:-0.167em"> 与数 <img class="inline-scan" src="../../scans/p0081/i038.png" alt="原书行内记号" width="205" height="73" style="width:2.860em;height:auto;vertical-align:-0.279em"> 的商，只要 <img class="inline-scan" src="../../scans/p0081/i039.png" alt="原书行内记号" width="34" height="35" style="width:0.474em;height:auto;vertical-align:0.000em"> 足够大，就与 1 相差任意小。

<a id="page-82"></a>

## 第 57 页

[原始扫描页](../../scans/p0082.png)

[![原书图文，第 57 页](../../scans/p0082/b001.png)](../../scans/p0082/b001.png)

### 1.5 数学归纳法 {#chapter-01-s5}

此处插入一段关于一种非常重要的推理类型的讨论，这种推理贯穿了数学思维的大部分。

整个自然数序列是由

[![原书图文，第 57 页](../../scans/p0082/b002.png)](../../scans/p0082/b002.png)

从数字 1 开始，由 <img class="inline-scan" src="../notation/p0082/expr-89170327da69ee.png" alt="原书行内公式" width="41" height="43" style="width:0.482em;height:auto;vertical-align:-0.039em"> 过渡到 <img class="inline-scan" src="../notation/p0082/expr-6df9787753a29e.png" alt="原书行内公式" width="200" height="70" style="width:2.353em;height:auto;vertical-align:-0.133em">，便导出了基本的“数学归纳原理”。在自然科学中，我们通过“经验归纳”，从大量样本中推导出一个预期普遍成立的定律。该定律的确切程度，取决于样本或“事件”被观测和定律被证实的次数。这种类型的归纳虽然具有压倒性的说服力，但它并不具备数学证明那样的逻辑确定性。

[![原书图文，第 57 页](../../scans/p0082/b003.png)](../../scans/p0082/b003.png)

数学归纳法用于以逻辑的确定性确立定理对无穷多个情况的正确性。设 <img class="inline-scan" src="../../scans/p0082/i003.png" alt="原书行内记号" width="55" height="60" style="width:0.647em;height:auto;vertical-align:-0.012em"> 表示关于任意自然数 <img class="inline-scan" src="../notation/p0082/m001.png" alt="原书行内记号" width="62" height="44" style="width:0.729em;height:auto;vertical-align:-0.028em"> 的陈述。例如，<img class="inline-scan" src="../notation/p0082/m002.png" alt="原书行内记号" width="57" height="61" style="width:0.671em;height:auto;vertical-align:-0.028em"> 可能是陈述“多边形内角之和为……"。

[![原书图文，第 57 页](../../scans/p0082/b004.png)](../../scans/p0082/b004.png)

边数为 <img class="inline-scan" src="../notation/p0082/expr-b65e9ab77626ed.png" alt="原书行内公式" width="207" height="69" style="width:2.435em;height:auto;vertical-align:-0.122em"> 的简单多边形，其内角和为 <img class="inline-scan" src="../notation/p0082/expr-674a66b0ef4c08.png" alt="原书行内公式" width="41" height="42" style="width:0.482em;height:auto;vertical-align:-0.017em"> 倍的 <img class="inline-scan" src="../notation/p0082/expr-4d69b461cd7792.png" alt="原书行内公式" width="190" height="67" style="width:2.235em;height:auto;vertical-align:-0.028em">，或等于 <img class="inline-scan" src="../notation/p0082/expr-965d54080c9a45.png" alt="原书行内公式" width="112" height="43" style="width:1.318em;height:auto;vertical-align:-0.028em">。要证明此类命题，仅证明它在 <img class="inline-scan" src="../../scans/p0082/i009.png" alt="原书行内记号" width="59" height="41" style="width:0.694em;height:auto;vertical-align:-0.024em"> 的前 <img class="inline-scan" src="../notation/p0082/m003.png" alt="原书行内记号" width="75" height="62" style="width:0.882em;height:auto;vertical-align:-0.027em"> 个、前 <img class="inline-scan" src="../../scans/p0082/i007.png" alt="原书行内记号" width="114" height="61" style="width:1.341em;height:auto;vertical-align:-0.024em"> 个，甚至前 <img class="inline-scan" src="../../scans/p0082/i008.png" alt="原书行内记号" width="154" height="60" style="width:1.812em;height:auto;vertical-align:-0.012em"> 个值上成立是不够的。相反，我们必须应用一种数学方法，并首先对此例加以说明。对于 <img class="inline-scan" src="../notation/p0082/m004.png" alt="原书行内记号" width="200" height="63" style="width:2.353em;height:auto;vertical-align:-0.027em">，多边形退化为三角形，其内角和已知为 <img class="inline-scan" src="../../scans/p0082/i011.png" alt="原书行内记号" width="163" height="66" style="width:1.918em;height:auto;vertical-align:-0.035em">。对于对应于 <img class="inline-scan" src="../../scans/p0082/i012.png" alt="原书行内记号" width="208" height="61" style="width:2.447em;height:auto;vertical-align:-0.024em"> 的四边形，我们画一条对角线，将其分为两个三角形。

[![原书图文，第 57 页](../../scans/p0082/b005.png)](../../scans/p0082/b005.png)

这表明四边形的内角和等于两个三角形内角和之和，即 <a class="formula-context" data-focus="0.77654,0.47327,0.97997,1.00000" href="../../scans/p0082/b005.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0082/m005.png" alt="原书行内记号" width="41" height="61" style="width:0.482em;height:auto;vertical-align:-0.017em">。<img class="inline-scan" src="../notation/p0082/m006.png" alt="原书行内记号" width="166" height="67" style="width:1.953em;height:auto;vertical-align:-0.040em"> 进而以五边形为例，我们可以通过作一条适当的对角线将其分割为一个四边形和一个三角形。这

[![原书图文，第 57 页](../../scans/p0082/b006.png)](../../scans/p0082/b006.png)

对于五边形内角和，其值为 <a class="formula-context" data-focus="0.84078,0.00000,0.98238,1.00000" href="../../scans/p0082/b006.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0082/m007.png" alt="原书行内记号" width="26" height="60" style="width:0.306em;height:auto;vertical-align:-0.016em">。<img class="inline-scan" src="../notation/p0082/m008.png" alt="原书行内记号" width="553" height="67" style="width:6.506em;height:auto;vertical-align:-0.039em">我们可以照此继续，依次证明一般定理适用于 <img class="inline-scan" src="../../scans/p0082/i018.png" alt="原书行内记号" width="311" height="73" style="width:3.659em;height:auto;vertical-align:-0.153em"> 等情形。命题 <img class="inline-scan" src="../notation/p0082/m009.png" alt="原书行内记号" width="54" height="61" style="width:0.635em;height:auto;vertical-align:-0.040em"> 对任意 <img class="inline-scan" src="../../scans/p0082/i020.png" alt="原书行内记号" width="40" height="41" style="width:0.471em;height:auto;vertical-align:-0.035em"> 的正确性，可由其对前一个 <img class="inline-scan" src="../../scans/p0082/i021.png" alt="原书行内记号" width="69" height="55" style="width:0.812em;height:auto;vertical-align:-0.153em"> 的正确性推出，从而由此确立其在所有 <img class="inline-scan" src="../../scans/p0082/i022.png" alt="原书行内记号" width="59" height="41" style="width:0.694em;height:auto;vertical-align:-0.024em"> 上的普遍有效性。一般表述。

[![原书图文，第 57 页](../../scans/p0082/b007.png)](../../scans/p0082/b007.png)

在我们所举的例子中，证明命题 <img class="inline-scan" src="../../scans/p0082/i023.png" alt="原书行内记号" width="53" height="58" style="width:0.624em;height:auto;vertical-align:0.000em"> 的关键在于依次证明 <img class="inline-scan" src="../../scans/p0082/i024.png" alt="原书行内记号" width="54" height="59" style="width:0.635em;height:auto;vertical-align:0.024em"> 对特殊情形 <img class="inline-scan" src="../notation/p0082/m010.png" alt="原书行内记号" width="513" height="78" style="width:6.035em;height:auto;vertical-align:-0.205em"> 成立。这种可能性取决于两个因素：<img class="inline-scan" src="../../scans/p0082/i026.png" alt="原书行内记号" width="92" height="78" style="width:1.082em;height:auto;vertical-align:-0.200em"> 必须给出一个一般性证明，表明只要 <img class="inline-scan" src="../../scans/p0082/i028.png" alt="原书行内记号" width="83" height="78" style="width:0.976em;height:auto;vertical-align:-0.176em"> 成立，则命题 <img class="inline-scan" src="../../scans/p0082/i027.png" alt="原书行内记号" width="148" height="79" style="width:1.741em;height:auto;vertical-align:-0.224em"> 也成立，以及 <img class="inline-scan" src="../../scans/p0082/i029.png" alt="原书行内记号" width="92" height="80" style="width:1.082em;height:auto;vertical-align:-0.224em"> 命题 <img class="inline-scan" src="../../scans/p0082/i030.png" alt="原书行内记号" width="82" height="76" style="width:0.965em;height:auto;vertical-align:-0.188em"> 必须被证明。这两个条件足以证明所有 <img class="inline-scan" src="../notation/p0082/m011.png" alt="原书行内记号" width="381" height="78" style="width:4.482em;height:auto;vertical-align:-0.180em"> ... 的正确性。

<a id="page-83"></a>

## 第 58 页

[原始扫描页](../../scans/p0083.png)

构成了数学归纳法的原理。在随后我们将接受这一原理作为逻辑的基本事实。

这一原理也可表述为更一般的抽象形式：“设 S 为由自然数组成的集合，且具有以下两个性质。(1) 每当 S 包含数 r 时，也包含数 r + 1。(2) S 包含数 1。因此，<img class="inline-scan" src="../../scans/p0083/i013.png" alt="原书行内记号" width="49" height="57" style="width:0.588em;height:auto;vertical-align:-0.036em"> 确实是全体自然数的集合。如果我们取 <img class="inline-scan" src="../../scans/p0083/i014.png" alt="原书行内记号" width="48" height="55" style="width:0.576em;height:auto;vertical-align:-0.024em"> 为使得命题 <img class="inline-scan" src="../../scans/p0083/i015.png" alt="原书行内记号" width="50" height="56" style="width:0.600em;height:auto;vertical-align:-0.012em"> 成立的所有自然数的集合，那么数学归纳原理的上述表述即成立。

通常，该原理被应用时并未明确提及，或者其使用仅通过"等"一词予以暗示。这在初等数学中尤为常见。然而，在更复杂的情况下，显式地援引该原理更为可取。

举例。以下两个应用作为说明。首先，我们证明前 <img class="inline-scan" src="../../scans/p0083/i016.png" alt="原书行内记号" width="39" height="42" style="width:0.468em;height:auto;vertical-align:-0.012em"> 个平方和的公式。通过某些

[![原书图文，第 58 页](../../scans/p0083/b002.png)](../../scans/p0083/b002.png)

试算发现，当 <img class="inline-scan" src="../notation/p0083/expr-fe28b18dbdd7f2.png" alt="原书行内公式" width="64" height="56" style="width:0.768em;height:auto;vertical-align:-0.208em"> 很小（例如 <img class="inline-scan" src="../notation/p0083/expr-607d63f261acc8.png" alt="原书行内公式" width="257" height="80" style="width:3.084em;height:auto;vertical-align:-0.232em">）时，下述 <img class="inline-scan" src="../notation/p0083/expr-2de0ec403238fd.png" alt="原书行内公式" width="332" height="77" style="width:3.984em;height:auto;vertical-align:-0.184em">，记为 <img class="inline-scan" src="../notation/p0083/m006.png" alt="原书行内记号" width="117" height="79" style="width:1.404em;height:auto;vertical-align:-0.221em">，成立：

[![原书图文，第 58 页](../../scans/p0083/b003.png)](../../scans/p0083/b003.png)

我们猜想，此公式对所有 <img class="inline-scan" src="../../scans/p0083/i018.png" alt="原书行内记号" width="60" height="43" style="width:0.720em;height:auto;vertical-align:-0.036em"> 均成立。为了证明，我们假设 <img class="inline-scan" src="../../scans/p0083/i019.png" alt="原书行内记号" width="33" height="42" style="width:0.396em;height:auto;vertical-align:-0.024em"> 是使公式 <img class="inline-scan" src="../../scans/p0083/i020.png" alt="原书行内记号" width="84" height="78" style="width:1.008em;height:auto;vertical-align:-0.228em"> 成立的一个数，即

[![原书图文，第 58 页](../../scans/p0083/b004.png)](../../scans/p0083/b004.png)

在两边加上 <img class="inline-scan" src="../notation/p0083/m007.png" alt="原书行内记号" width="280" height="81" style="width:3.360em;height:auto;vertical-align:-0.233em">，我们得到

[![原书图文，第 58 页](../../scans/p0083/b005.png)](../../scans/p0083/b005.png)

然而，这仅仅是通过代入所得到的命题 <img class="inline-scan" src="../../scans/p0083/i022.png" alt="原书行内记号" width="150" height="81" style="width:1.800em;height:auto;vertical-align:-0.264em">。

[![原书图文，第 58 页](../../scans/p0083/b006.png)](../../scans/p0083/b006.png)

<img class="inline-scan" src="../notation/p0083/expr-f02f9b32f57c33.png" alt="原书行内公式" width="190" height="70" style="width:2.280em;height:auto;vertical-align:-0.101em"> 对于 <img class="inline-scan" src="../notation/p0083/expr-bd34ebf36ff96f.png" alt="原书行内公式" width="41" height="42" style="width:0.492em;height:auto;vertical-align:-0.005em"> 在 <img class="inline-scan" src="../notation/p0083/expr-a40713301440f1.png" alt="原书行内公式" width="114" height="79" style="width:1.368em;height:auto;vertical-align:-0.209em"> 中因此，真理 <img class="inline-scan" src="../notation/p0083/expr-a36a6e0abfc41f.png" alt="原书行内公式" width="195" height="82" style="width:2.340em;height:auto;vertical-align:-0.209em"> 意味着 <img class="inline-scan" src="../notation/p0083/expr-31cb77b266f4a5.png" alt="原书行内公式" width="174" height="83" style="width:2.088em;height:auto;vertical-align:-0.233em"> 中的 of。为了完成对一般 <img class="inline-scan" src="../notation/p0083/m009.png" alt="原书行内记号" width="41" height="43" style="width:0.492em;height:auto;vertical-align:-0.005em"> 的 <img class="inline-scan" src="../notation/p0083/m008.png" alt="原书行内记号" width="96" height="79" style="width:1.152em;height:auto;vertical-align:-0.233em"> 的证明，我们只需验证 <img class="inline-scan" src="../../scans/p0083/i028.png" alt="原书行内记号" width="106" height="76" style="width:1.259em;height:auto;vertical-align:-0.190em"> 的正确性，即，of

[![原书图文，第 58 页](../../scans/p0083/b007.png)](../../scans/p0083/b007.png)

<img class="inline-scan" src="../../scans/p0083/i029.png" alt="原书行内记号" width="21" height="30" style="width:0.290em;height:auto;vertical-align:0.276em"> 顺便一提，这一结果被古希腊数学家阿基米德在其关于螺旋线的著作中使用。

<a id="page-84"></a>

## 第 59 页

[原始扫描页](../../scans/p0084.png)

既然这显然是正确的，公式 <img class="inline-scan" src="../../scans/p0084/i001.png" alt="原书行内记号" width="94" height="79" style="width:1.085em;height:auto;vertical-align:-0.219em"> 对所有

[![原书图文，第 59 页](../../scans/p0084/b001.png)](../../scans/p0084/b001.png)

读者应通过类似的论证证明

[![原书图文，第 59 页](../../scans/p0084/b002.png)](../../scans/p0084/b002.png)

作为归纳原理的进一步例证，我们证明二项式定理。陈述 <img class="inline-scan" src="../../scans/p0084/i003.png" alt="原书行内记号" width="208" height="81" style="width:2.447em;height:auto;vertical-align:-0.224em"> 该定理由公式表示

[![原书图文，第 59 页](../../scans/p0084/b003.png)](../../scans/p0084/b003.png)

通常将公式写成如下形式

[![原书图文，第 59 页](../../scans/p0084/b004.png)](../../scans/p0084/b004.png)

其中二项式系数 <a class="formula-context" data-focus="0.43115,0.13705,0.47730,0.18064" href="../../scans/p0084/b004.png" aria-label="在原书图中定位此式">见原式</a> 由下式定义：对于 <img class="inline-scan" src="../notation/p0084/m002.png" alt="原书行内记号" width="320" height="79" style="width:3.692em;height:auto;vertical-align:-0.178em"> ...、<img class="inline-scan" src="../notation/p0084/m003.png" alt="原书行内记号" width="201" height="63" style="width:2.319em;height:auto;vertical-align:-0.028em">，且（若定义 <img class="inline-scan" src="../notation/p0084/expr-86cb9479b36709.png" alt="原书行内公式" width="260" height="76" style="width:3.000em;height:auto;vertical-align:-0.142em">，则 <a class="formula-context" data-focus="0.65638,0.51844,0.70100,0.56203" href="../../scans/p0084/b004.png" aria-label="在原书图中定位此式">见原式</a> 的一般公式同样适用于情况 <img class="inline-scan" src="../notation/p0084/m004.png" alt="原书行内记号" width="214" height="65" style="width:2.469em;height:auto;vertical-align:-0.015em"> 和 <img class="inline-scan" src="../notation/p0084/m005.png" alt="原书行内记号" width="262" height="81" style="width:3.023em;height:auto;vertical-align:-0.200em">）。如果 <img class="inline-scan" src="../notation/p0084/m006.png" alt="原书行内记号" width="97" height="80" style="width:1.119em;height:auto;vertical-align:-0.200em"> 对某个 <img class="inline-scan" src="../notation/p0084/m007.png" alt="原书行内记号" width="64" height="57" style="width:0.738em;height:auto;vertical-align:-0.165em"> 成立，我们通过将两边乘以

<a id="page-85"></a>

## 第 60 页

[原始扫描页](../../scans/p0085.png)

[![原书图文，第 60 页](../../scans/p0085/b001.png)](../../scans/p0085/b001.png)

因为 <math><mo>(</mo><mfrac linethickness="0"><mi>n</mi><mn>0</mn></mfrac><mo>)</mo><mo>=</mo><mo>(</mo><mfrac linethickness="0"><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow><mn>0</mn></mfrac><mo>)</mo><mo>=</mo><mn>1</mn></math>，且 <math><mo>(</mo><mfrac linethickness="0"><mi>n</mi><mi>n</mi></mfrac><mo>)</mo></math> = <math><mo>(</mo><mfrac linethickness="0"><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></mfrac><mo>)</mo><mo>=</mo><mn>1</mn></math>，所以得到了上面的展开式，也就是公式 A<sub>n+1</sub>。由 n = 1 时的展开式 (a + b)¹ = a + b，二项式定理对所有自然数 n 都成立。

### 1.6 数列的极限 {#chapter-01-s6}

整个数学分析最终赖以建立的基本概念是无限序列 <img class="inline-scan" src="../../scans/p0085/i002.png" alt="原书行内记号" width="95" height="58" style="width:1.129em;height:auto;vertical-align:-0.190em"> 的极限。一个数 <img class="inline-scan" src="../../scans/p0085/i003.png" alt="原书行内记号" width="40" height="40" style="width:0.475em;height:auto;vertical-align:-0.012em"> 常常由一个无限序列 <img class="inline-scan" src="../../scans/p0085/i004.png" alt="原书行内记号" width="77" height="58" style="width:0.915em;height:auto;vertical-align:-0.202em"> 的近似值来描述；也就是说，如果选取足够大的下标 <img class="inline-scan" src="../../scans/p0085/i007.png" alt="原书行内记号" width="38" height="41" style="width:0.451em;height:auto;vertical-align:-0.012em">，那么值 <img class="inline-scan" src="../../scans/p0085/i005.png" alt="原书行内记号" width="41" height="41" style="width:0.487em;height:auto;vertical-align:-0.024em"> 可由值 <img class="inline-scan" src="../../scans/p0085/i006.png" alt="原书行内记号" width="80" height="58" style="width:0.950em;height:auto;vertical-align:-0.214em"> 给出任意所需的精度。我们此前已经遇到过将数字 <img class="inline-scan" src="../../scans/p0085/i008.png" alt="原书行内记号" width="41" height="41" style="width:0.487em;height:auto;vertical-align:-0.024em"> 表示为无穷小数展开的“极限”；此时，实数便作为普通十进制小数序列的递增 <img class="inline-scan" src="../../scans/p0085/i009.png" alt="原书行内记号" width="39" height="41" style="width:0.463em;height:auto;vertical-align:0.000em"> 的极限而出现，该序列具有 <img class="inline-scan" src="../../scans/p0085/i010.png" alt="原书行内记号" width="39" height="41" style="width:0.463em;height:auto;vertical-align:0.000em"> 位小数。在第 <img class="inline-scan" src="../../scans/p0085/i011.png" alt="原书行内记号" width="93" height="60" style="width:1.105em;height:auto;vertical-align:0.012em"> 节中，我们将对极限概念进行精确的一般性讨论；在此，我们通过几个重要的例子来说明极限的思想。

序列 <img class="inline-scan" src="../notation/p0085/m003.png" alt="原书行内记号" width="336" height="57" style="width:3.992em;height:auto;vertical-align:-0.218em"> 可借助一系列“块”方便地描绘，其中元素 <img class="inline-scan" src="../../scans/p0085/i013.png" alt="原书行内记号" width="75" height="57" style="width:0.891em;height:auto;vertical-align:-0.202em"> 对应于 <img class="inline-scan" src="../../scans/p0085/i014.png" alt="原书行内记号" width="297" height="82" style="width:3.529em;height:auto;vertical-align:-0.238em"> 中的矩形。

[![原书图文，第 60 页](../../scans/p0085/b002.png)](../../scans/p0085/b002.png)

被直线 <a class="formula-context" data-focus="0.33218,0.01036,0.43506,0.93697" href="../../scans/p0085/b002.png" aria-label="在原书图中定位此式">见原式</a> 所界

<a id="page-86"></a>

## 第 61 页

[原始扫描页](../../scans/p0086.png)

作为 <img class="inline-scan" src="../notation/p0086/m001.png" alt="原书行内记号" width="198" height="77" style="width:2.376em;height:auto;vertical-align:-0.196em"> 或等价地，通过分段常数函数 <img class="inline-scan" src="../notation/p0086/m002.png" alt="原书行内记号" width="138" height="79" style="width:1.656em;height:auto;vertical-align:-0.232em"> 的图形，该函数具有连续变量 <img class="inline-scan" src="../notation/p0086/m003.png" alt="原书行内记号" width="44" height="40" style="width:0.528em;height:auto;vertical-align:-0.004em">，并在以下点处具有跳跃间断点：

[![原书图文，第 61 页](../../scans/p0086/b001.png)](../../scans/p0086/b001.png)

我们考虑数列

[![原书图文，第 61 页](../../scans/p0086/b002.png)](../../scans/p0086/b002.png)

（见图 <img class="inline-scan" src="../../scans/p0086/i002.png" alt="原书行内记号" width="185" height="80" style="width:2.220em;height:auto;vertical-align:-0.228em">。该数列中没有任何一项为零；但随着项数……）

[![原书图文，第 61 页](../../scans/p0086/b003.png)](../../scans/p0086/b003.png)

<img class="inline-scan" src="../notation/p0086/m004.png" alt="原书行内记号" width="42" height="44" style="width:0.504em;height:auto;vertical-align:-0.041em"> 增大，<img class="inline-scan" src="../notation/p0086/m005.png" alt="原书行内记号" width="79" height="61" style="width:0.948em;height:auto;vertical-align:-0.245em"> 趋于零。此外，若取任意图 1.41 中的序列 <a class="formula-context" data-focus="0.61085,0.88260,0.68689,0.96204" href="../../scans/p0086/b003.png" aria-label="在原书图中定位此式">见原式</a>。

若区间以原点为中心，无论多么小，则从某个确定的指标起，所有的数 <img class="inline-scan" src="../../scans/p0086/i003.png" alt="原书行内记号" width="76" height="59" style="width:0.912em;height:auto;vertical-align:-0.228em"> 都将落在此区间内。这种情况表述为：随着 <img class="inline-scan" src="../../scans/p0086/i004.png" alt="原书行内记号" width="40" height="42" style="width:0.480em;height:auto;vertical-align:-0.024em"> 的增加，数 <img class="inline-scan" src="../../scans/p0086/i005.png" alt="原书行内记号" width="76" height="59" style="width:0.912em;height:auto;vertical-align:-0.216em"> 趋于零，或者说它们具有零极限，或者说数列 <img class="inline-scan" src="../../scans/p0086/i006.png" alt="原书行内记号" width="446" height="58" style="width:5.352em;height:auto;vertical-align:-0.192em"> 收敛于零。

如果数字表示为数轴上的点，这意味着当 <img class="inline-scan" src="../notation/p0086/m006.png" alt="原书行内记号" width="41" height="43" style="width:0.492em;height:auto;vertical-align:-0.029em"> 增大时，点 <img class="inline-scan" src="../../scans/p0086/i007.png" alt="原书行内记号" width="98" height="82" style="width:1.176em;height:auto;vertical-align:-0.228em"> 越来越靠近零点。

对于数列而言，情形亦是如此。

[![原书图文，第 61 页](../../scans/p0086/b004.png)](../../scans/p0086/b004.png)

（见图 <img class="inline-scan" src="../../scans/p0086/i009.png" alt="原书行内记号" width="187" height="76" style="width:2.244em;height:auto;vertical-align:-0.180em">。同样地，数列 <img class="inline-scan" src="../../scans/p0086/i010.png" alt="原书行内记号" width="76" height="58" style="width:0.912em;height:auto;vertical-align:-0.204em"> 随 <img class="inline-scan" src="../notation/p0086/m007.png" alt="原书行内记号" width="41" height="42" style="width:0.492em;height:auto;vertical-align:0.007em"> 增大而趋于零；唯一的区别在于，数列 <img class="inline-scan" src="../../scans/p0086/i012.png" alt="原书行内记号" width="75" height="58" style="width:0.900em;height:auto;vertical-align:-0.216em"> 有时大于零，有时小于零；正如我们所说，该数列在零附近振荡。）

[![原书图文，第 61 页](../../scans/p0086/b005.png)](../../scans/p0086/b005.png)

<img class="inline-scan" src="../notation/p0086/m008.png" alt="原书行内记号" width="22" height="33" style="width:0.311em;height:auto;vertical-align:0.264em"> 我们不妨选择由直线 <img class="inline-scan" src="../notation/p0086/m009.png" alt="原书行内记号" width="197" height="48" style="width:2.781em;height:auto;vertical-align:-0.174em"> 所围成的矩形。

[![原书图文，第 61 页](../../scans/p0086/b006.png)](../../scans/p0086/b006.png)

<img class="inline-scan" src="../notation/p0086/expr-342596d4879a6c.png" alt="原书行内公式" width="782" height="62" style="width:11.238em;height:auto;vertical-align:-0.134em"> 表示 <img class="inline-scan" src="../notation/p0086/expr-e22af284aa131a.png" alt="原书行内公式" width="84" height="45" style="width:1.207em;height:auto;vertical-align:-0.120em">。

<a id="page-87"></a>

## 第 62 页

[原始扫描页](../../scans/p0087.png)

[![原书图文，第 62 页](../../scans/p0087/b001.png)](../../scans/p0087/b001.png)

图 1.42　数列 <a class="formula-context" data-focus="0.60490,0.88885,0.79916,0.96247" href="../../scans/p0087/b001.png" aria-label="在原书图中定位此式">见原式</a>。

数列趋于零的收敛性通常用方程符号表示

[![原书图文，第 62 页](../../scans/p0087/b002.png)](../../scans/p0087/b002.png)

或偶尔用缩写表示。在前面的例子中，<img class="inline-scan" src="../notation/p0087/m001.png" alt="原书行内记号" width="80" height="61" style="width:0.960em;height:auto;vertical-align:-0.232em"> 与极限之差的绝对值随着 <img class="inline-scan" src="../../scans/p0087/i002.png" alt="原书行内记号" width="39" height="41" style="width:0.468em;height:auto;vertical-align:-0.012em"> 的增加而逐渐变小。但这并非总是如此，如下列数列所示：

[![原书图文，第 62 页](../../scans/p0087/b003.png)](../../scans/p0087/b003.png)

（见图 <img class="inline-scan" src="../notation/p0087/m002.png" alt="原书行内记号" width="164" height="80" style="width:1.968em;height:auto;vertical-align:-0.185em">，偶数情形由 <img class="inline-scan" src="../notation/p0087/m003.png" alt="原书行内记号" width="271" height="63" style="width:3.252em;height:auto;vertical-align:0.007em"> 给出，奇数情形由 <img class="inline-scan" src="../notation/p0087/m005.png" alt="原书行内记号" width="430" height="64" style="width:5.160em;height:auto;vertical-align:-0.017em"> 给出，其中 <img class="inline-scan" src="../notation/p0087/m004.png" alt="原书行内记号" width="608" height="85" style="width:7.296em;height:auto;vertical-align:-0.197em"> 和 <img class="inline-scan" src="../notation/p0087/m006.png" alt="原书行内记号" width="703" height="85" style="width:8.436em;height:auto;vertical-align:-0.221em"> 分别表示相应的通项公式）该序列如图 1.43 所示：序列 <a class="formula-context" data-focus="0.53463,0.91714,0.61727,0.97255" href="../../scans/p0087/b003.png" aria-label="在原书图中定位此式">见原式</a>、<a class="formula-context" data-focus="0.64801,0.91714,0.75412,0.97255" href="../../scans/p0087/b003.png" aria-label="在原书图中定位此式">见原式</a>。

<a id="page-88"></a>

## 第 63 页

[原始扫描页](../../scans/p0088.png)

[![原书图文，第 63 页](../../scans/p0088/b001.png)](../../scans/p0088/b001.png)

也具有零的极限；对于原点周围的任何区间，无论多么小，都包含从某个 <img class="inline-scan" src="../../scans/p0088/i002.png" alt="原书行内记号" width="41" height="43" style="width:0.478em;height:auto;vertical-align:-0.058em"> 值起的所有 <img class="inline-scan" src="../../scans/p0088/i001.png" alt="原书行内记号" width="78" height="60" style="width:0.909em;height:auto;vertical-align:-0.221em"> 数；但并非每一个数都比前一个数更接近极限零。

[![原书图文，第 63 页](../../scans/p0088/b002.png)](../../scans/p0088/b002.png)

我们考虑数列

[![原书图文，第 63 页](../../scans/p0088/b003.png)](../../scans/p0088/b003.png)

写出 <a class="formula-context" data-focus="0.15951,0.77003,0.44171,1.00000" href="../../scans/p0088/b003.png" aria-label="在原书图中定位此式">见原式</a> 时，我们看到随着 <a class="formula-context" data-focus="0.66316,0.77003,0.68109,1.00000" href="../../scans/p0088/b003.png" aria-label="在原书图中定位此式">见原式</a> 的增加，数 <img class="inline-scan" src="../../scans/p0088/i003.png" alt="原书行内记号" width="78" height="59" style="width:0.909em;height:auto;vertical-align:-0.210em"> 将以如下方式趋近于数 <img class="inline-scan" src="../../scans/p0088/i004.png" alt="原书行内记号" width="51" height="74" style="width:0.594em;height:auto;vertical-align:-0.163em">：若我们在点 <img class="inline-scan" src="../../scans/p0088/i005.png" alt="原书行内记号" width="24" height="59" style="width:0.280em;height:auto;vertical-align:0.000em"> 附近标记出任意区间，则所有的数 <img class="inline-scan" src="../../scans/p0088/i006.png" alt="原书行内记号" width="77" height="59" style="width:0.897em;height:auto;vertical-align:-0.210em"> 在某个 <img class="inline-scan" src="../../scans/p0088/i007.png" alt="原书行内记号" width="94" height="61" style="width:1.095em;height:auto;vertical-align:-0.233em"> 之后都将落入该区间。我们记作

[![原书图文，第 63 页](../../scans/p0088/b004.png)](../../scans/p0088/b004.png)

数列

[![原书图文，第 63 页](../../scans/p0088/b005.png)](../../scans/p0088/b005.png)

表现方式类似。当 <img class="inline-scan" src="../../scans/p0088/i008.png" alt="原书行内记号" width="39" height="41" style="width:0.454em;height:auto;vertical-align:-0.023em"> 增大时，该数列也趋于一个极限，事实上趋于极限一；<a class="formula-context" data-focus="0.54734,0.00000,0.70331,0.23610" href="../../scans/p0088/b006.png" aria-label="在原书图中定位此式">见原式</a> 若写成

[![原书图文，第 63 页](../../scans/p0088/b006.png)](../../scans/p0088/b006.png)

我们只需证明：当 <img class="inline-scan" src="../../scans/p0088/i010.png" alt="原书行内记号" width="40" height="42" style="width:0.466em;height:auto;vertical-align:-0.023em"> 增大时，数 <img class="inline-scan" src="../../scans/p0088/i009.png" alt="原书行内记号" width="67" height="59" style="width:0.781em;height:auto;vertical-align:-0.210em"> 趋于零。对于

[![原书图文，第 63 页](../../scans/p0088/b007.png)](../../scans/p0088/b007.png)

所有大于 2 的 <img class="inline-scan" src="../notation/p0088/expr-edc8f50b3841e6.png" alt="原书行内公式" width="132" height="63" style="width:1.538em;height:auto;vertical-align:-0.028em"> 值，都有 <img class="inline-scan" src="../notation/p0088/expr-ea952ca8c24b35.png" alt="原书行内公式" width="414" height="70" style="width:4.823em;height:auto;vertical-align:-0.110em"> 和 <img class="inline-scan" src="../notation/p0088/expr-4cbadb2006f14a.png" alt="原书行内公式" width="616" height="72" style="width:7.177em;height:auto;vertical-align:-0.121em">。因此，对于余项 <img class="inline-scan" src="../../scans/p0088/i011.png" alt="原书行内记号" width="86" height="59" style="width:1.002em;height:auto;vertical-align:-0.221em">，我们有

[![原书图文，第 63 页](../../scans/p0088/b008.png)](../../scans/p0088/b008.png)

由此我们看到，<img class="inline-scan" src="../../scans/p0088/i012.png" alt="原书行内记号" width="67" height="58" style="width:0.781em;height:auto;vertical-align:-0.186em"> 随 <img class="inline-scan" src="../../scans/p0088/i013.png" alt="原书行内记号" width="39" height="41" style="width:0.454em;height:auto;vertical-align:0.012em"> 增大而趋于零。我们的讨论同时给出了 <img class="inline-scan" src="../notation/p0088/m001.png" alt="原书行内记号" width="79" height="60" style="width:0.920em;height:auto;vertical-align:-0.214em">（在 <img class="inline-scan" src="../notation/p0088/m002.png" alt="原书行内记号" width="234" height="79" style="width:2.726em;height:auto;vertical-align:-0.190em"> 下）与极限一之间的最大偏差量；这一偏差

[![原书图文，第 63 页](../../scans/p0088/b009.png)](../../scans/p0088/b009.png)

不能超过 <img class="inline-scan" src="../notation/p0088/m003.png" alt="原书行内记号" width="129" height="85" style="width:1.503em;height:auto;vertical-align:-0.214em">。本例说明了这样一个事实：当 <img class="inline-scan" src="../../scans/p0088/i016.png" alt="原书行内记号" width="39" height="42" style="width:0.454em;height:auto;vertical-align:-0.012em"> 的值很大时，<img class="inline-scan" src="../../scans/p0088/i017.png" alt="原书行内记号" width="77" height="59" style="width:0.897em;height:auto;vertical-align:-0.198em"> 的分数中分子和分母中指数最高的项占主导地位，并决定了极限。

<a id="page-89"></a>

## 第 64 页

[原始扫描页](../../scans/p0089.png)

[![原书图文，第 64 页](../../scans/p0089/b001.png)](../../scans/p0089/b001.png)

设 <img class="inline-scan" src="../notation/p0089/m001.png" alt="原书行内记号" width="54" height="66" style="width:0.629em;height:auto;vertical-align:-0.273em"> 为任意固定的正数。我们考虑数列。我们要断言……我们将通过利用一个引理来证明这一点，该引理也将对我们其他目的有用。

引理。若 <img class="inline-scan" src="../notation/p0089/m002.png" alt="原书行内记号" width="277" height="81" style="width:3.601em;height:auto;vertical-align:-0.239em"> 为正数且 <img class="inline-scan" src="../notation/p0089/m003.png" alt="原书行内记号" width="111" height="44" style="width:1.443em;height:auto;vertical-align:-0.018em"> 为正整数，则

[![原书图文，第 64 页](../../scans/p0089/b002.png)](../../scans/p0089/b002.png)

此不等式是二项式定理的平凡推论（参见 [第 59 页](chapter-01.md#page-84)），根据该定理

[![原书图文，第 64 页](../../scans/p0089/b003.png)](../../scans/p0089/b003.png)

如果我们注意到展开式 <img class="inline-scan" src="../../scans/p0089/i002.png" alt="原书行内记号" width="294" height="79" style="width:3.425em;height:auto;vertical-align:-0.210em"> 中的所有项均为非负，那么同样的论证将给出更强的不等式。

[![原书图文，第 64 页](../../scans/p0089/b004.png)](../../scans/p0089/b004.png)

回到我们的数列，我们区分如下情形：<img class="inline-scan" src="../../scans/p0089/i003.png" alt="原书行内记号" width="211" height="83" style="width:2.458em;height:auto;vertical-align:-0.268em">

[![原书图文，第 64 页](../../scans/p0089/b005.png)](../../scans/p0089/b005.png)

并且 <img class="inline-scan" src="../notation/p0089/expr-31587c50edacc7.png" alt="原书行内公式" width="213" height="84" style="width:2.482em;height:auto;vertical-align:-0.283em">（若 <img class="inline-scan" src="../notation/p0089/expr-4ecf0ef1da2f37.png" alt="原书行内公式" width="236" height="84" style="width:2.750em;height:auto;vertical-align:-0.272em">，则 <img class="inline-scan" src="../notation/p0089/expr-cbc75b6d137b7e.png" alt="原书行内公式" width="121" height="107" style="width:1.410em;height:auto;vertical-align:-0.272em"> 对每一个 <img class="inline-scan" src="../notation/p0089/expr-4e2178e8f39bb0.png" alt="原书行内公式" width="62" height="56" style="width:0.722em;height:auto;vertical-align:-0.167em"> 都等于 1，此时我们的断言当然成立）。

[![原书图文，第 64 页](../../scans/p0089/b006.png)](../../scans/p0089/b006.png)

若 <img class="inline-scan" src="../notation/p0089/expr-2d5b8357c7d829.png" alt="原书行内公式" width="239" height="96" style="width:2.784em;height:auto;vertical-align:-0.261em"> 成立，则 <img class="inline-scan" src="../notation/p0089/expr-c59e99078e0fc8.png" alt="原书行内公式" width="119" height="109" style="width:1.386em;height:auto;vertical-align:-0.261em"> 亦大于 1；我们设定 <img class="inline-scan" src="../notation/p0089/expr-c567e538975dab.png" alt="原书行内公式" width="486" height="109" style="width:5.662em;height:auto;vertical-align:-0.261em">，其中 <img class="inline-scan" src="../notation/p0089/m005.png" alt="原书行内记号" width="79" height="80" style="width:0.920em;height:auto;vertical-align:-0.226em"> 为依赖于 <img class="inline-scan" src="../notation/p0089/m006.png" alt="原书行内记号" width="72" height="57" style="width:0.839em;height:auto;vertical-align:-0.168em"> 的正数，由不等式 <img class="inline-scan" src="../notation/p0089/m007.png" alt="原书行内记号" width="96" height="81" style="width:1.118em;height:auto;vertical-align:-0.203em"> 可知

[![原书图文，第 64 页](../../scans/p0089/b007.png)](../../scans/p0089/b007.png)

随着 <img class="inline-scan" src="../notation/p0089/m008.png" alt="原书行内记号" width="40" height="44" style="width:0.466em;height:auto;vertical-align:-0.051em"> 增大，数列 <img class="inline-scan" src="../../scans/p0089/i005.png" alt="原书行内记号" width="78" height="78" style="width:0.909em;height:auto;vertical-align:-0.221em"> 必须趋于 <img class="inline-scan" src="../../scans/p0089/i006.png" alt="原书行内记号" width="59" height="73" style="width:0.687em;height:auto;vertical-align:-0.163em">，这证明了 <img class="inline-scan" src="../../scans/p0089/i007.png" alt="原书行内记号" width="77" height="58" style="width:0.897em;height:auto;vertical-align:-0.210em"> 收敛于单位一，正如所述。同时，我们有一种方法可以估计任意一个 <img class="inline-scan" src="../notation/p0089/expr-72df05fe52d95d.png" alt="原书行内公式" width="79" height="60" style="width:0.920em;height:auto;vertical-align:-0.226em"> 与极限一的接近程度，因为 <img class="inline-scan" src="../notation/p0089/m010.png" alt="原书行内记号" width="79" height="60" style="width:0.920em;height:auto;vertical-align:-0.215em"> 加一与 <img class="inline-scan" src="../notation/p0089/m009.png" alt="原书行内记号" width="81" height="80" style="width:0.944em;height:auto;vertical-align:-0.215em"> 之差不超过 <img class="inline-scan" src="../notation/p0089/m011.png" alt="原书行内记号" width="352" height="89" style="width:4.101em;height:auto;vertical-align:-0.273em">。

[![原书图文，第 64 页](../../scans/p0089/b008.png)](../../scans/p0089/b008.png)

正如<img class="inline-scan" src="../../scans/p0089/i008.png" alt="原书行内记号" width="345" height="85" style="width:4.019em;height:auto;vertical-align:-0.245em">趋向于 1 的量<img class="inline-scan" src="../../scans/p0089/i009.png" alt="原书行内记号" width="113" height="108" style="width:1.317em;height:auto;vertical-align:-0.245em">它趋于 1。

<a id="page-90"></a>

## 第 65 页

[原始扫描页](../../scans/p0090.png)

[![原书图文，第 65 页](../../scans/p0090/b001.png)](../../scans/p0090/b001.png)

我们考虑序列 <img class="inline-scan" src="../notation/p0090/m001.png" alt="原书行内记号" width="305" height="76" style="width:3.660em;height:auto;vertical-align:-0.232em">，其中 <img class="inline-scan" src="../notation/p0090/m002.png" alt="原书行内记号" width="44" height="41" style="width:0.528em;height:auto;vertical-align:-0.028em"> 固定，<img class="inline-scan" src="../../scans/p0090/i002.png" alt="原书行内记号" width="39" height="42" style="width:0.468em;height:auto;vertical-align:-0.024em"> 遍历正整数序列。

首先，设 <img class="inline-scan" src="../../scans/p0090/i003.png" alt="原书行内记号" width="41" height="39" style="width:0.492em;height:auto;vertical-align:0.012em"> 为一个小于 1 的正数。随后，我们在 <img class="inline-scan" src="../notation/p0090/expr-fbd488e1648804.png" alt="原书行内公式" width="41" height="64" style="width:0.492em;height:auto;vertical-align:-0.004em"> 为正时，令 <img class="inline-scan" src="../notation/p0090/expr-64caa74b0c6a5d.png" alt="原书行内公式" width="520" height="85" style="width:6.240em;height:auto;vertical-align:-0.220em"> 成立，此时不等式 (1) 给出

[![原书图文，第 65 页](../../scans/p0090/b002.png)](../../scans/p0090/b002.png)

由于 <img class="inline-scan" src="../notation/p0090/m003.png" alt="原书行内记号" width="63" height="77" style="width:0.756em;height:auto;vertical-align:-0.184em"> 且因此 <img class="inline-scan" src="../../scans/p0090/i005.png" alt="原书行内记号" width="118" height="84" style="width:1.416em;height:auto;vertical-align:-0.240em"> 仅依赖于 <img class="inline-scan" src="../../scans/p0090/i006.png" alt="原书行内记号" width="42" height="38" style="width:0.504em;height:auto;vertical-align:-0.012em">，并随着 <img class="inline-scan" src="../notation/p0090/m004.png" alt="原书行内记号" width="43" height="43" style="width:0.516em;height:auto;vertical-align:-0.016em"> 的增加而保持不变，我们看到 <img class="inline-scan" src="../../scans/p0090/i008.png" alt="原书行内记号" width="77" height="56" style="width:0.924em;height:auto;vertical-align:0.000em"> 随着 <img class="inline-scan" src="../notation/p0090/m005.png" alt="原书行内记号" width="42" height="44" style="width:0.504em;height:auto;vertical-align:-0.028em"> 的增加而趋于零：

[![原书图文，第 65 页](../../scans/p0090/b003.png)](../../scans/p0090/b003.png)

当 <img class="inline-scan" src="../../scans/p0090/i010.png" alt="原书行内记号" width="41" height="39" style="width:0.492em;height:auto;vertical-align:0.000em"> 为零，或为负但大于 <img class="inline-scan" src="../notation/p0090/expr-e0fb2e701801e9.png" alt="原书行内公式" width="132" height="62" style="width:1.584em;height:auto;vertical-align:-0.016em"> 时，同样的关系依然成立。这是显而易见的，因为在任何情况下 <a class="formula-context" data-focus="0.80711,0.00000,0.85072,0.39856" href="../../scans/p0090/b004.png" aria-label="在原书图中定位此式">见原式</a> 都 <img class="inline-scan" src="../notation/p0090/expr-7d986e0c23d310.png" alt="原书行内公式" width="156" height="69" style="width:1.872em;height:auto;vertical-align:-0.112em">。

[![原书图文，第 65 页](../../scans/p0090/b004.png)](../../scans/p0090/b004.png)

若 <img class="inline-scan" src="../notation/p0090/expr-ba11c0fdf16c1d.png" alt="原书行内公式" width="227" height="74" style="width:2.724em;height:auto;vertical-align:-0.161em"> 成立，则 <img class="inline-scan" src="../notation/p0090/expr-b2a55a188c3279.png" alt="原书行内公式" width="79" height="57" style="width:0.948em;height:auto;vertical-align:-0.005em"> 恒等于一，此时我们必须将数一视为 <img class="inline-scan" src="../../scans/p0090/i011.png" alt="原书行内记号" width="95" height="57" style="width:1.140em;height:auto;vertical-align:-0.024em"> 的极限。

[![原书图文，第 65 页](../../scans/p0090/b005.png)](../../scans/p0090/b005.png)

如果 <img class="inline-scan" src="../notation/p0090/expr-dca98173b91e6a.png" alt="原书行内公式" width="228" height="78" style="width:2.736em;height:auto;vertical-align:-0.185em"> 成立，则令 <img class="inline-scan" src="../notation/p0090/expr-e40719460d1473.png" alt="原书行内公式" width="394" height="79" style="width:4.728em;height:auto;vertical-align:-0.161em">，其中 <img class="inline-scan" src="../notation/p0090/expr-444a2eece42c60.png" alt="原书行内公式" width="41" height="67" style="width:0.492em;height:auto;vertical-align:-0.017em"> 为正，并立即从我们的不等式看出，随着 <img class="inline-scan" src="../notation/p0090/m006.png" alt="原书行内记号" width="41" height="42" style="width:0.492em;height:auto;vertical-align:-0.017em"> 的增加，<img class="inline-scan" src="../notation/p0090/m007.png" alt="原书行内记号" width="79" height="58" style="width:0.948em;height:auto;vertical-align:-0.017em"> 不趋于任何确定的极限，而是趋于无穷大。我们说，当 <img class="inline-scan" src="../notation/p0090/m008.png" alt="原书行内记号" width="41" height="43" style="width:0.492em;height:auto;vertical-align:-0.029em"> 增大时，<img class="inline-scan" src="../../scans/p0090/i013.png" alt="原书行内记号" width="76" height="56" style="width:0.912em;height:auto;vertical-align:-0.024em"> 趋于无穷，或者说 <img class="inline-scan" src="../../scans/p0090/i015.png" alt="原书行内记号" width="76" height="56" style="width:0.912em;height:auto;vertical-align:0.000em"> 变为无穷；用符号表示为，

[![原书图文，第 65 页](../../scans/p0090/b006.png)](../../scans/p0090/b006.png)

我们特别强调，符号 <img class="inline-scan" src="../../scans/p0090/i016.png" alt="原书行内记号" width="66" height="42" style="width:0.800em;height:auto;vertical-align:0.000em"> 不表示 <img class="inline-scan" src="../notation/p0090/m009.png" alt="原书行内记号" width="44" height="45" style="width:0.533em;height:auto;vertical-align:-0.040em"> 数。

[![原书图文，第 65 页](../../scans/p0090/b007.png)](../../scans/p0090/b007.png)

并且 <img class="inline-scan" src="../notation/p0090/m010.png" alt="原书行内记号" width="88" height="44" style="width:1.067em;height:auto;vertical-align:-0.028em"> 不能按照通常的规则对 <img class="inline-scan" src="../notation/p0090/m011.png" alt="原书行内记号" width="50" height="59" style="width:0.606em;height:auto;vertical-align:-0.028em"> 进行计算；断言一个量是 <img class="inline-scan" src="../../scans/p0090/i018.png" alt="原书行内记号" width="94" height="43" style="width:1.128em;height:auto;vertical-align:-0.024em"> 趋于无穷的说法，与涉及确定量的断言，其意义并不相同。尽管如此，这种表达方式以及对符号 <img class="inline-scan" src="../notation/p0090/m013.png" alt="原书行内记号" width="68" height="44" style="width:0.816em;height:auto;vertical-align:-0.016em"> 的使用极为便利，正如我们将在随后的章节中经常看到的那样。

如果 <img class="inline-scan" src="../notation/p0090/m014.png" alt="原书行内记号" width="309" height="80" style="width:3.708em;height:auto;vertical-align:-0.232em">，则 <img class="inline-scan" src="../../scans/p0090/i021.png" alt="原书行内记号" width="76" height="56" style="width:0.912em;height:auto;vertical-align:0.000em"> 的值不趋于任何极限，但随着 <img class="inline-scan" src="../notation/p0090/m015.png" alt="原书行内记号" width="41" height="43" style="width:0.492em;height:auto;vertical-align:-0.016em"> 的取值

[![原书图文，第 65 页](../../scans/p0090/b008.png)](../../scans/p0090/b008.png)

通过正整数序列 <img class="inline-scan" src="../notation/p0090/expr-46b0f4eafabc85.png" alt="原书行内公式" width="78" height="58" style="width:0.936em;height:auto;vertical-align:-0.029em">，依次取 <img class="inline-scan" src="../notation/p0090/expr-f31aacc2292b08.png" alt="原书行内公式" width="106" height="69" style="width:1.272em;height:auto;vertical-align:-0.113em"> 和 <img class="inline-scan" src="../notation/p0090/m016.png" alt="原书行内记号" width="107" height="61" style="width:1.284em;height:auto;vertical-align:-0.005em"> 的值。同样地，若 <img class="inline-scan" src="../notation/p0090/m017.png" alt="原书行内记号" width="281" height="69" style="width:3.372em;height:auto;vertical-align:-0.113em"> 成立，则 <img class="inline-scan" src="../notation/p0090/m018.png" alt="原书行内记号" width="78" height="59" style="width:0.936em;height:auto;vertical-align:-0.017em"> 的数值无限增大，但其符号交替为正与负。

[![原书图文，第 65 页](../../scans/p0090/b009.png)](../../scans/p0090/b009.png)

<img class="inline-scan" src="../../scans/p0090/i023.png" alt="原书行内记号" width="62" height="87" style="width:0.752em;height:auto;vertical-align:-0.327em"> 极限的几何说明 <img class="inline-scan" src="../notation/p0090/m019.png" alt="原书行内记号" width="171" height="79" style="width:2.073em;height:auto;vertical-align:-0.223em"> 和 <img class="inline-scan" src="../notation/p0090/m020.png" alt="原书行内记号" width="121" height="109" style="width:1.467em;height:auto;vertical-align:-0.296em">

[![原书图文，第 65 页](../../scans/p0090/b010.png)](../../scans/p0090/b010.png)

如果我们考虑函数 <img class="inline-scan" src="../notation/p0090/m021.png" alt="原书行内记号" width="245" height="74" style="width:2.940em;height:auto;vertical-align:-0.209em"> 和 <img class="inline-scan" src="../notation/p0090/m022.png" alt="原书行内记号" width="551" height="102" style="width:6.612em;height:auto;vertical-align:-0.197em"> 的图像，并且为了方便起见，仅考虑非负值

[![原书图文，第 65 页](../../scans/p0090/b011.png)](../../scans/p0090/b011.png)

对于 <img class="inline-scan" src="../notation/p0090/m023.png" alt="原书行内记号" width="61" height="55" style="width:0.732em;height:auto;vertical-align:-0.160em">，前文所述的极限分别由图 <img class="inline-scan" src="../notation/p0090/m024.png" alt="原书行内记号" width="137" height="63" style="width:1.644em;height:auto;vertical-align:-0.004em"> 和图 <img class="inline-scan" src="../notation/p0090/m025.png" alt="原书行内记号" width="137" height="64" style="width:1.644em;height:auto;vertical-align:-0.004em"> 加以说明。我们看到，在从 0 到 1 的区间内，曲线 <img class="inline-scan" src="../notation/p0090/expr-748e8b1860a602.png" alt="原书行内公式" width="245" height="74" style="width:2.940em;height:auto;vertical-align:-0.196em"> 趋近于

<a id="page-91"></a>

## 第 66 页

[原始扫描页](../../scans/p0091.png)

[![原书图文，第 66 页](../../scans/p0091/b001.png)](../../scans/p0091/b001.png)

图 1.44　n 逐渐增大时的 xⁿ。

随着 <img class="inline-scan" src="../notation/p0091/m002.png" alt="原书行内记号" width="41" height="44" style="width:0.487em;height:auto;vertical-align:-0.052em"> 的增加，曲线越来越接近 <i>x</i> 轴，而在该区间之外，它们则越来越陡峭地上升，并趋向于一条平行于 <i>y</i> 轴的直线。所有曲线均通过坐标为 <img class="inline-scan" src="../notation/p0091/m003.png" alt="原书行内记号" width="458" height="78" style="width:5.442em;height:auto;vertical-align:-0.195em"> 的点以及原点。

函数 <img class="inline-scan" src="../../scans/p0091/i005.png" alt="原书行内记号" width="643" height="100" style="width:7.640em;height:auto;vertical-align:-0.214em"> 的图像越来越接近于平行于 <i>x</i> 轴且位于其上方 <img class="inline-scan" src="../../scans/p0091/i007.png" alt="原书行内记号" width="26" height="61" style="width:0.309em;height:auto;vertical-align:-0.024em"> 单位处的直线；同样，所有曲线都必须经过原点及点 <img class="inline-scan" src="../../scans/p0091/i008.png" alt="原书行内记号" width="199" height="81" style="width:2.364em;height:auto;vertical-align:-0.214em">。因此，在极限情况下，曲线趋近于由 <i>y</i> 轴上介于点 <img class="inline-scan" src="../notation/p0091/m005.png" alt="原书行内记号" width="209" height="80" style="width:2.483em;height:auto;vertical-align:-0.219em"> 与 <img class="inline-scan" src="../notation/p0091/m006.png" alt="原书行内记号" width="202" height="77" style="width:2.400em;height:auto;vertical-align:-0.207em"> 之间的部分以及平行于 <img class="inline-scan" src="../../scans/p0091/i012.png" alt="原书行内记号" width="457" height="77" style="width:5.430em;height:auto;vertical-align:-0.178em"> 的直线所组成的折线。此外，可以清楚地看到，这两幅图形密切相关，这正如人们从函数 <img class="inline-scan" src="../../scans/p0091/i013.png" alt="原书行内记号" width="293" height="98" style="width:3.481em;height:auto;vertical-align:-0.190em"> 是 <img class="inline-scan" src="../../scans/p0091/i014.png" alt="原书行内记号" width="113" height="64" style="width:1.343em;height:auto;vertical-align:-0.036em"> 幂的逆函数这一事实所预期的那样。由此我们推断，对于每一个 <img class="inline-scan" src="../notation/p0091/m007.png" alt="原书行内记号" width="43" height="44" style="width:0.511em;height:auto;vertical-align:-0.041em">，<img class="inline-scan" src="../notation/p0091/m008.png" alt="原书行内记号" width="246" height="75" style="width:2.923em;height:auto;vertical-align:-0.219em"> 的图像经关于直线 <img class="inline-scan" src="../../scans/p0091/i021.png" alt="原书行内记号" width="227" height="58" style="width:2.697em;height:auto;vertical-align:-0.178em"> 的反射变换为 <img class="inline-scan" src="../../scans/p0091/i020.png" alt="原书行内记号" width="296" height="94" style="width:3.517em;height:auto;vertical-align:-0.178em"> 的图像。

<a id="page-92"></a>

## 第 67 页

[原始扫描页](../../scans/p0092.png)

[![原书图文，第 67 页](../../scans/p0092/b001.png)](../../scans/p0092/b001.png)

图 1.45　n 逐渐增大时的 x<sup>1/n</sup>。

<img class="inline-scan" src="../notation/p0092/m001.png" alt="原书行内记号" width="68" height="60" style="width:0.841em;height:auto;vertical-align:-0.215em"> 几何级数：一个在初等数学中熟悉的极限例子 <img class="inline-scan" src="../../scans/p0092/i002.png" alt="原书行内记号" width="53" height="64" style="width:0.617em;height:auto;vertical-align:-0.023em"> 由几何级数提供

[![原书图文，第 67 页](../../scans/p0092/b002.png)](../../scans/p0092/b002.png)

数 <img class="inline-scan" src="../../scans/p0092/i003.png" alt="原书行内记号" width="40" height="64" style="width:0.466em;height:auto;vertical-align:-0.280em"> 称为数列的公比或商。众所周知，该和的值可表示为

[![原书图文，第 67 页](../../scans/p0092/b003.png)](../../scans/p0092/b003.png)

只要 <img class="inline-scan" src="../../scans/p0092/i004.png" alt="原书行内记号" width="235" height="82" style="width:2.738em;height:auto;vertical-align:-0.245em"> 成立，我们可以通过将和 <img class="inline-scan" src="../notation/p0092/m002.png" alt="原书行内记号" width="85" height="80" style="width:0.990em;height:auto;vertical-align:-0.226em"> 乘以 <img class="inline-scan" src="../notation/p0092/m003.png" alt="原书行内记号" width="42" height="66" style="width:0.489em;height:auto;vertical-align:-0.284em">，然后从原方程中减去所得到的方程来推导出该表达式；或者，我们可以通过除法来验证该公式。

当 <img class="inline-scan" src="../notation/p0092/m005.png" alt="原书行内记号" width="42" height="43" style="width:0.489em;height:auto;vertical-align:-0.027em"> 无限增大时，<img class="inline-scan" src="../notation/p0092/m004.png" alt="原书行内记号" width="85" height="79" style="width:0.990em;height:auto;vertical-align:-0.237em"> 的和会变成什么？答案是：部分和序列 <img class="inline-scan" src="../notation/p0092/m006.png" alt="原书行内记号" width="86" height="79" style="width:1.002em;height:auto;vertical-align:-0.225em"> 有确定的极限 <img class="inline-scan" src="../notation/p0092/m007.png" alt="原书行内记号" width="52" height="63" style="width:0.606em;height:auto;vertical-align:-0.015em">，当 <img class="inline-scan" src="../notation/p0092/m008.png" alt="原书行内记号" width="44" height="66" style="width:0.513em;height:auto;vertical-align:-0.260em"> 位于

<a id="page-93"></a>

## 第 68 页

[原始扫描页](../../scans/p0093.png)

在 <img class="inline-scan" src="../notation/p0093/m001.png" alt="原书行内记号" width="106" height="63" style="width:1.259em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0093/m002.png" alt="原书行内记号" width="132" height="75" style="width:1.568em;height:auto;vertical-align:-0.182em"> 之间，且不包括这两个端点值，并且

[![原书图文，第 68 页](../../scans/p0093/b001.png)](../../scans/p0093/b001.png)

为了验证这一陈述，我们将 <img class="inline-scan" src="../notation/p0093/m003.png" alt="原书行内记号" width="85" height="78" style="width:1.010em;height:auto;vertical-align:-0.218em"> 写成 <img class="inline-scan" src="../notation/p0093/m004.png" alt="原书行内记号" width="576" height="90" style="width:6.844em;height:auto;vertical-align:-0.301em"> <img class="inline-scan" src="../notation/p0093/m005.png" alt="原书行内记号" width="918" height="89" style="width:10.907em;height:auto;vertical-align:-0.289em">。我们已经证明，只要

[![原书图文，第 68 页](../../scans/p0093/b002.png)](../../scans/p0093/b002.png)

<img class="inline-scan" src="../notation/p0093/expr-ebdae3ec134b09.png" alt="原书行内公式" width="239" height="86" style="width:2.840em;height:auto;vertical-align:-0.289em"> 数量 <img class="inline-scan" src="../notation/p0093/expr-f09fe4a6c972be.png" alt="原书行内公式" width="77" height="80" style="width:0.915em;height:auto;vertical-align:-0.277em"> 随 <img class="inline-scan" src="../notation/p0093/expr-be97e89cbb94a3.png" alt="原书行内公式" width="41" height="43" style="width:0.487em;height:auto;vertical-align:-0.028em"> 增加而趋于零；因此在此假设下，<img class="inline-scan" src="../notation/p0093/m006.png" alt="原书行内记号" width="360" height="89" style="width:4.277em;height:auto;vertical-align:-0.277em"> 也趋于零，且 <img class="inline-scan" src="../notation/p0093/m007.png" alt="原书行内记号" width="84" height="78" style="width:0.998em;height:auto;vertical-align:-0.230em"> 随 <img class="inline-scan" src="../notation/p0093/m009.png" alt="原书行内记号" width="42" height="42" style="width:0.499em;height:auto;vertical-align:-0.004em"> 增加而趋于极限 <img class="inline-scan" src="../notation/p0093/m008.png" alt="原书行内记号" width="320" height="88" style="width:3.802em;height:auto;vertical-align:-0.277em">。

极限过渡 <a class="formula-context" data-focus="0.38781,0.27888,0.64468,0.56911" href="../../scans/p0093/b003.png" aria-label="在原书图中定位此式">见原式</a> ... <img class="inline-scan" src="../notation/p0093/expr-6a02bcfbb2abe4.png" alt="原书行内公式" width="712" height="88" style="width:8.459em;height:auto;vertical-align:-0.302em">

[![原书图文，第 68 页](../../scans/p0093/b003.png)](../../scans/p0093/b003.png)

通常表述为：当 <img class="inline-scan" src="../notation/p0093/expr-066497f31f06a4.png" alt="原书行内公式" width="241" height="85" style="width:2.863em;height:auto;vertical-align:-0.278em"> 时，无穷等比级数的和为 <img class="inline-scan" src="../notation/p0093/m011.png" alt="原书行内记号" width="334" height="90" style="width:4.175em;height:auto;vertical-align:-0.318em">；有限等比级数的和 <img class="inline-scan" src="../../scans/p0093/i011.png" alt="原书行内记号" width="83" height="76" style="width:0.986em;height:auto;vertical-align:-0.214em"> 也称为部分和。

[![原书图文，第 68 页](../../scans/p0093/b004.png)](../../scans/p0093/b004.png)

无穷等比级数 <a class="formula-context" data-focus="0.55750,0.00000,0.74871,0.99041" href="../../scans/p0093/b004.png" aria-label="在原书图中定位此式">见原式</a> 的和。……（我们必须区分数列 <img class="inline-scan" src="../../scans/p0093/i012.png" alt="原书行内记号" width="75" height="80" style="width:0.891em;height:auto;vertical-align:-0.309em"> 与等比级数的部分和。）

几何级数的部分和 <img class="inline-scan" src="../../scans/p0093/i013.png" alt="原书行内记号" width="82" height="76" style="width:0.974em;height:auto;vertical-align:-0.202em"> 随 <img class="inline-scan" src="../notation/p0093/m013.png" alt="原书行内记号" width="42" height="43" style="width:0.499em;height:auto;vertical-align:-0.016em"> 增大而趋于极限 <img class="inline-scan" src="../notation/p0093/m012.png" alt="原书行内记号" width="498" height="88" style="width:5.917em;height:auto;vertical-align:-0.265em">。我们也把这一事实表述为：无穷几何级数 <a class="formula-context" data-focus="0.42529,0.32677,0.61652,0.66683" href="../../scans/p0093/b005.png" aria-label="在原书图中定位此式">见原式</a> ⋯ 收敛，其和为

[![原书图文，第 68 页](../../scans/p0093/b005.png)](../../scans/p0093/b005.png)

顺便指出，如果 <img class="inline-scan" src="../notation/p0093/m014.png" alt="原书行内记号" width="41" height="65" style="width:0.487em;height:auto;vertical-align:-0.278em"> 是有理数，例如 <img class="inline-scan" src="../notation/p0093/m015.png" alt="原书行内记号" width="206" height="87" style="width:2.448em;height:auto;vertical-align:-0.290em"> 或 <img class="inline-scan" src="../../scans/p0093/i018.png" alt="原书行内记号" width="228" height="83" style="width:2.709em;height:auto;vertical-align:-0.285em">，那么无穷等比级数的和具有有理数值（在上述情形中，相应的值为 <img class="inline-scan" src="../notation/p0093/m016.png" alt="原书行内记号" width="42" height="62" style="width:0.499em;height:auto;vertical-align:-0.029em"> 和 <img class="inline-scan" src="../notation/p0093/m017.png" alt="原书行内记号" width="63" height="79" style="width:0.749em;height:auto;vertical-align:-0.183em">）。这一观察解释了众所周知的事实：周期小数恒表示有理数 <img class="inline-scan" src="../../scans/p0093/i020.png" alt="原书行内记号" width="334" height="63" style="width:3.968em;height:auto;vertical-align:-0.048em">。这一事实的一般证明将从数字的例子中变得清晰

[![原书图文，第 68 页](../../scans/p0093/b006.png)](../../scans/p0093/b006.png)

可以写成

[![原书图文，第 68 页](../../scans/p0093/b007.png)](../../scans/p0093/b007.png)

<img class="inline-scan" src="../../scans/p0093/i021.png" alt="原书行内记号" width="22" height="30" style="width:0.310em;height:auto;vertical-align:0.296em"> 参见康托尔和罗宾斯，《什么是数学？》，[第 66 页](chapter-01.md#page-91)。

<a id="page-94"></a>

## 第 69 页

[原始扫描页](../../scans/p0094.png)

[![原书图文，第 69 页](../../scans/p0094/b001.png)](../../scans/p0094/b001.png)

我们证明数列

[![原书图文，第 69 页](../../scans/p0094/b002.png)](../../scans/p0094/b002.png)

当 <img class="inline-scan" src="../notation/p0094/m002.png" alt="原书行内记号" width="40" height="42" style="width:0.475em;height:auto;vertical-align:-0.017em"> 增大时趋于 <img class="inline-scan" src="../notation/p0094/m001.png" alt="原书行内记号" width="26" height="62" style="width:0.309em;height:auto;vertical-align:-0.029em">：

[![原书图文，第 69 页](../../scans/p0094/b003.png)](../../scans/p0094/b003.png)

由于 <img class="inline-scan" src="../notation/p0094/expr-340a7de08b93e7.png" alt="原书行内公式" width="79" height="60" style="width:0.939em;height:auto;vertical-align:-0.194em"> 大于数值 1，我们设定 <img class="inline-scan" src="../notation/p0094/expr-631534c95cc55b.png" alt="原书行内公式" width="467" height="81" style="width:5.549em;height:auto;vertical-align:-0.194em"> 中 <img class="inline-scan" src="../notation/p0094/expr-ed49a3765c21dd.png" alt="原书行内公式" width="79" height="82" style="width:0.939em;height:auto;vertical-align:-0.206em"> 为正。因此（参见 [第 64 页](chapter-01.md#page-89)）由此可知，当 <a class="formula-context" data-focus="0.20256,0.46841,0.28613,0.52918" href="../../scans/p0094/b003.png" aria-label="在原书图中定位此式">见原式</a> 成立时，我们有：现在，该不等式右边的极限显然为 1，因此 <img class="inline-scan" src="../notation/p0094/m004.png" alt="原书行内记号" width="97" height="61" style="width:1.152em;height:auto;vertical-align:-0.231em"> 的极限也为 1。

[![原书图文，第 69 页](../../scans/p0094/b004.png)](../../scans/p0094/b004.png)

在此例中，<img class="inline-scan" src="../../scans/p0094/i004.png" alt="原书行内记号" width="76" height="58" style="width:0.903em;height:auto;vertical-align:-0.226em"> 是两个项之差，而这两个项均趋于无穷大。若分别对这两个项取极限，我们将得到无意义的符号

[![原书图文，第 69 页](../../scans/p0094/b005.png)](../../scans/p0094/b005.png)

表达式 <img class="inline-scan" src="../notation/p0094/m005.png" alt="原书行内记号" width="298" height="48" style="width:3.541em;height:auto;vertical-align:-0.041em"> 在这种情况下，极限的存在及其可能取值完全取决于特殊情况。我们断言，在我们的例子中

[![原书图文，第 69 页](../../scans/p0094/b006.png)](../../scans/p0094/b006.png)

对于证明，我们只需将表达式写成如下形式

[![原书图文，第 69 页](../../scans/p0094/b007.png)](../../scans/p0094/b007.png)

并立即看出，当 <img class="inline-scan" src="../notation/p0094/m006.png" alt="原书行内记号" width="42" height="43" style="width:0.499em;height:auto;vertical-align:-0.004em"> 增大时，它趋于零。

<a id="page-95"></a>

## 第 70 页

[原始扫描页](../../scans/p0095.png)

[![原书图文，第 70 页](../../scans/p0095/b001.png)](../../scans/p0095/b001.png)

形式上，数列 <img class="inline-scan" src="../notation/p0095/m001.png" alt="原书行内记号" width="77" height="60" style="width:0.933em;height:auto;vertical-align:-0.234em"> 的极限属于 <img class="inline-scan" src="../notation/p0095/m002.png" alt="原书行内记号" width="178" height="85" style="width:2.158em;height:auto;vertical-align:-0.258em"> 型不定式，该类型已在示例 <img class="inline-scan" src="../../scans/p0095/i001.png" alt="原书行内记号" width="52" height="41" style="width:0.630em;height:auto;vertical-align:-0.012em"> 中遇到过。我们断言，在此例中，该数列

[![原书图文，第 70 页](../../scans/p0095/b002.png)](../../scans/p0095/b002.png)

数列 <img class="inline-scan" src="../notation/p0095/expr-1db53edf76a355.png" alt="原书行内公式" width="353" height="85" style="width:4.279em;height:auto;vertical-align:-0.234em"> 趋于零的极限。

对于证明，我们设 <img class="inline-scan" src="../notation/p0095/m003.png" alt="原书行内记号" width="397" height="76" style="width:4.812em;height:auto;vertical-align:-0.150em">，其中 <img class="inline-scan" src="../notation/p0095/m004.png" alt="原书行内记号" width="229" height="78" style="width:2.776em;height:auto;vertical-align:-0.163em">，并再次利用不等式

[![原书图文，第 70 页](../../scans/p0095/b003.png)](../../scans/p0095/b003.png)

因此，对于 <img class="inline-scan" src="../notation/p0095/expr-7e6969bf9e1df6.png" alt="原书行内公式" width="201" height="71" style="width:2.436em;height:auto;vertical-align:-0.126em">，由于 <img class="inline-scan" src="../notation/p0095/m005.png" alt="原书行内记号" width="162" height="61" style="width:1.964em;height:auto;vertical-align:-0.235em"> 为正且该不等式右端趋于零，<img class="inline-scan" src="../notation/p0095/m006.png" alt="原书行内记号" width="81" height="60" style="width:0.982em;height:auto;vertical-align:-0.223em"> 也必须趋于零。

### 1.7 极限概念的进一步讨论 {#chapter-01-s7}

[![1.7 极限概念的进一步讨论](../../scans/p0095/b004.png)](../../scans/p0095/b004.png)

<img class="inline-scan" src="../../scans/p0095/i005.png" alt="原书行内记号" width="63" height="41" style="width:0.779em;height:auto;vertical-align:-0.012em"> 收敛与发散的定义

[![原书图文，第 70 页](../../scans/p0095/b005.png)](../../scans/p0095/b005.png)

从第 <img class="inline-scan" src="../../scans/p0095/i006.png" alt="原书行内记号" width="94" height="62" style="width:1.139em;height:auto;vertical-align:-0.024em"> 节所讨论的实例中，我们抽象出以下极限的一般概念：

假设对于 <img class="inline-scan" src="../../scans/p0095/i007.png" alt="原书行内记号" width="42" height="43" style="width:0.520em;height:auto;vertical-align:-0.025em"> 给定的无穷点列 <img class="inline-scan" src="../notation/p0095/m007.png" alt="原书行内记号" width="321" height="61" style="width:3.971em;height:auto;vertical-align:-0.203em"> ...，存在 <img class="inline-scan" src="../notation/p0095/m008.png" alt="原书行内记号" width="118" height="60" style="width:1.460em;height:auto;vertical-align:-0.055em"> 数 <img class="inline-scan" src="../notation/p0095/m009.png" alt="原书行内记号" width="27" height="64" style="width:0.334em;height:auto;vertical-align:-0.055em">，使得每一个开区间，无论多么小，只要标记在点 <img class="inline-scan" src="../notation/p0095/m010.png" alt="原书行内记号" width="56" height="78" style="width:0.693em;height:auto;vertical-align:-0.203em"> 附近，就包含所有的点 <img class="inline-scan" src="../notation/p0095/m011.png" alt="原书行内记号" width="80" height="61" style="width:0.990em;height:auto;vertical-align:-0.240em">，至多除去 <img class="inline-scan" src="../notation/p0095/m013.png" alt="原书行内记号" width="45" height="45" style="width:0.557em;height:auto;vertical-align:0.020em"> 个有限个。数 <img class="inline-scan" src="../../scans/p0095/i015.png" alt="原书行内记号" width="25" height="62" style="width:0.309em;height:auto;vertical-align:-0.037em"> 随后称为数列 <img class="inline-scan" src="../notation/p0095/m014.png" alt="原书行内记号" width="204" height="59" style="width:2.524em;height:auto;vertical-align:-0.202em"> 的极限……，<img class="inline-scan" src="../notation/p0095/m015.png" alt="原书行内记号" width="207" height="45" style="width:2.561em;height:auto;vertical-align:-0.016em"> 说数列 <img class="inline-scan" src="../notation/p0095/m016.png" alt="原书行内记号" width="205" height="60" style="width:2.536em;height:auto;vertical-align:-0.177em"> 是收敛的，并收敛 <img class="inline-scan" src="../notation/p0095/expr-fd3f4535e4b618.png" alt="原书行内公式" width="258" height="72" style="width:3.192em;height:auto;vertical-align:-0.129em"> 符号，<a class="formula-context" data-focus="0.39097,0.00600,0.53970,0.66586" href="../../scans/p0095/b006.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书图文，第 70 页](../../scans/p0095/b006.png)](../../scans/p0095/b006.png)

以下极限定义是等价的：

对任意正数 <img class="inline-scan" src="../../scans/p0095/i019.png" alt="原书行内记号" width="51" height="50" style="width:0.631em;height:auto;vertical-align:-0.161em">，无论它多么小，我们都能指定一个足够大的整数 <img class="inline-scan" src="../../scans/p0095/i020.png" alt="原书行内记号" width="43" height="45" style="width:0.532em;height:auto;vertical-align:0.062em"> <img class="inline-scan" src="../notation/p0095/m017.png" alt="原书行内记号" width="344" height="81" style="width:4.256em;height:auto;vertical-align:-0.240em">，使得从下标 <img class="inline-scan" src="../notation/p0095/m018.png" alt="原书行内记号" width="72" height="62" style="width:0.891em;height:auto;vertical-align:0.007em"> 开始

[![原书图文，第 70 页](../../scans/p0095/b007.png)](../../scans/p0095/b007.png)

<img class="inline-scan" src="../notation/p0095/expr-82da9efb5c84ec.png" alt="原书行内公式" width="878" height="84" style="width:10.862em;height:auto;vertical-align:-0.240em"> 总是有 <img class="inline-scan" src="../notation/p0095/expr-f46b98aba71856.png" alt="原书行内公式" width="61" height="80" style="width:0.755em;height:auto;vertical-align:-0.166em">……<img class="inline-scan" src="../notation/p0095/expr-3671a399ee36e3.png" alt="原书行内公式" width="326" height="79" style="width:4.033em;height:auto;vertical-align:-0.154em">。当然，作为一般规则，<img class="inline-scan" src="../../scans/p0095/i025.png" alt="原书行内记号" width="154" height="79" style="width:1.867em;height:auto;vertical-align:-0.194em"> 必须选得越来越大，<img class="inline-scan" src="../../scans/p0095/i026.png" alt="原书行内记号" width="385" height="75" style="width:4.667em;height:auto;vertical-align:-0.170em"> 和更小的 <img class="inline-scan" src="../../scans/p0095/i027.png" alt="原书行内记号" width="62" height="56" style="width:0.752em;height:auto;vertical-align:-0.121em"> 值；换句话说，<img class="inline-scan" src="../notation/p0095/m019.png" alt="原书行内记号" width="153" height="80" style="width:1.855em;height:auto;vertical-align:-0.222em"> 通常随着 <img class="inline-scan" src="../../scans/p0095/i029.png" alt="原书行内记号" width="33" height="37" style="width:0.400em;height:auto;vertical-align:0.048em"> 趋于零而无限增大。模糊的直观极限概念暗示了一幅图像：<img class="inline-scan" src="../../scans/p0095/i030.png" alt="原书行内记号" width="350" height="78" style="width:4.242em;height:auto;vertical-align:-0.170em"> 越来越接近 <img class="inline-scan" src="../../scans/p0095/i031.png" alt="原书行内记号" width="39" height="64" style="width:0.473em;height:auto;vertical-align:-0.036em">。此处用精确的“静态”予以替换。

<a id="page-96"></a>

## 第 71 页

[原始扫描页](../../scans/p0096.png)

定义：<img class="inline-scan" src="../../scans/p0096/i001.png" alt="原书行内记号" width="24" height="62" style="width:0.300em;height:auto;vertical-align:-0.013em"> 的任意邻域都包含数列中除至多有限项以外的全部 <img class="inline-scan" src="../../scans/p0096/i002.png" alt="原书行内记号" width="76" height="60" style="width:0.950em;height:auto;vertical-align:-0.250em">。<sup>1</sup> 显然，一个数列 <img class="inline-scan" src="../notation/p0096/m002.png" alt="原书行内记号" width="191" height="57" style="width:2.388em;height:auto;vertical-align:-0.218em">，……至多只能有一个极限 <img class="inline-scan" src="../notation/p0096/m003.png" alt="原书行内记号" width="38" height="59" style="width:0.475em;height:auto;vertical-align:-0.055em">。如果相反，两个不同的数 <img class="inline-scan" src="../notation/p0096/m004.png" alt="原书行内记号" width="26" height="59" style="width:0.325em;height:auto;vertical-align:-0.042em"> 和 <img class="inline-scan" src="../notation/p0096/m005.png" alt="原书行内记号" width="47" height="66" style="width:0.588em;height:auto;vertical-align:-0.054em"> 是同一个序列 <img class="inline-scan" src="../notation/p0096/m006.png" alt="原书行内记号" width="312" height="56" style="width:3.900em;height:auto;vertical-align:-0.205em"> 的极限，那么我们可以为每个点 <img class="inline-scan" src="../notation/p0096/m007.png" alt="原书行内记号" width="25" height="58" style="width:0.313em;height:auto;vertical-align:-0.068em"> 和 <img class="inline-scan" src="../notation/p0096/m008.png" alt="原书行内记号" width="47" height="65" style="width:0.588em;height:auto;vertical-align:-0.080em"> 分别划出开区间，使得这些区间互不重叠。由于每个区间仅包含序列中有限项以外的项，因此该序列不能是无限的。因此，收敛数列的极限是唯一的。

还有一条显而易见却很有用的结论：从一个收敛数列中删去任意一些项，只要剩余各项仍组成数列，它就仍收敛于原数列的极限。

<img class="inline-scan" src="../../scans/p0096/i010.png" alt="原书行内记号" width="52" height="59" style="width:0.657em;height:auto;vertical-align:0.000em"> 不收敛的数列称为发散的。如果如<img class="inline-scan" src="../../scans/p0096/i011.png" alt="原书行内记号" width="39" height="42" style="width:0.493em;height:auto;vertical-align:-0.051em">增加数<img class="inline-scan" src="../../scans/p0096/i012.png" alt="原书行内记号" width="75" height="57" style="width:0.938em;height:auto;vertical-align:-0.200em">超出所有正界，我们说该序列发散至<img class="inline-scan" src="../notation/p0096/expr-ffac87adf3b3bf.png" alt="原书行内公式" width="183" height="68" style="width:2.288em;height:auto;vertical-align:-0.180em">正如我们偶尔所做的那样，我们随后写道<img class="inline-scan" src="../notation/p0096/m009.png" alt="原书行内记号" width="437" height="81" style="width:5.463em;height:auto;vertical-align:-0.243em">同样，我们写<img class="inline-scan" src="../notation/p0096/m010.png" alt="原书行内记号" width="496" height="81" style="width:6.200em;height:auto;vertical-align:-0.255em">如果，正如<img class="inline-scan" src="../notation/p0096/m011.png" alt="原书行内记号" width="42" height="44" style="width:0.525em;height:auto;vertical-align:-0.055em">

[![原书图文，第 71 页](../../scans/p0096/b001.png)](../../scans/p0096/b001.png)

递增，则数列 <img class="inline-scan" src="../../scans/p0096/i013.png" alt="原书行内记号" width="148" height="58" style="width:1.850em;height:auto;vertical-align:-0.225em"> 在正方向上趋于无穷大。但发散可能以其他方式表现出来，例如如下情况：

[![原书图文，第 71 页](../../scans/p0096/b002.png)](../../scans/p0096/b002.png)

序列 <img class="inline-scan" src="../notation/p0096/m012.png" alt="原书行内记号" width="1465" height="78" style="width:18.313em;height:auto;vertical-align:-0.205em"> ...，其项在两个不同的值之间来回摆动。

显然，数列的收敛或发散均不因删去有限项而受影响。

序列 <img class="inline-scan" src="../../scans/p0096/i014.png" alt="原书行内记号" width="332" height="57" style="width:4.150em;height:auto;vertical-align:-0.213em"> 有界，是指存在一个有限区间包含该序列的所有点。任何有限区间都包含于某个以原点为中心的有限区间之中。因此，要求

[![原书图文，第 71 页](../../scans/p0096/b003.png)](../../scans/p0096/b003.png)

序列有界意味着存在一个数 <img class="inline-scan" src="../notation/p0096/m013.png" alt="原书行内记号" width="86" height="61" style="width:1.075em;height:auto;vertical-align:-0.043em">，使得 <img class="inline-scan" src="../notation/p0096/m014.png" alt="原书行内记号" width="331" height="82" style="width:4.138em;height:auto;vertical-align:-0.217em"> 对所有 <img class="inline-scan" src="../notation/p0096/m015.png" alt="原书行内记号" width="61" height="45" style="width:0.763em;height:auto;vertical-align:-0.017em"> <img class="inline-scan" src="../../scans/p0096/i018.png" alt="原书行内记号" width="55" height="60" style="width:0.695em;height:auto;vertical-align:0.000em"> 收敛序列 <img class="inline-scan" src="../../scans/p0096/i019.png" alt="原书行内记号" width="330" height="58" style="width:4.168em;height:auto;vertical-align:-0.202em"> 必然也是有界的。设 <img class="inline-scan" src="../notation/p0096/m016.png" alt="原书行内记号" width="27" height="65" style="width:0.336em;height:auto;vertical-align:-0.042em"> 为数列的极限。取 <img class="inline-scan" src="../../scans/p0096/i021.png" alt="原书行内记号" width="187" height="60" style="width:2.331em;height:auto;vertical-align:0.000em">，我们从

[![原书图文，第 71 页](../../scans/p0096/b004.png)](../../scans/p0096/b004.png)

收敛的定义：从某个 <img class="inline-scan" src="../notation/p0096/m018.png" alt="原书行内记号" width="72" height="61" style="width:0.899em;height:auto;vertical-align:-0.018em"> 项起，所有的 <img class="inline-scan" src="../notation/p0096/m017.png" alt="原书行内记号" width="78" height="60" style="width:0.974em;height:auto;vertical-align:-0.242em"> 都落在以 <img class="inline-scan" src="../../scans/p0096/i023.png" alt="原书行内记号" width="40" height="62" style="width:0.499em;height:auto;vertical-align:0.000em"> 为中心、长度为 <img class="inline-scan" src="../../scans/p0096/i022.png" alt="原书行内记号" width="38" height="61" style="width:0.474em;height:auto;vertical-align:0.000em"> 的区间内。序列中可能落在该区间之外的项仅有 <img class="inline-scan" src="../../scans/p0096/i024.png" alt="原书行内记号" width="76" height="59" style="width:0.947em;height:auto;vertical-align:-0.212em">，即 a <img class="inline-scan" src="../../scans/p0096/i025.png" alt="原书行内记号" width="425" height="60" style="width:5.313em;height:auto;vertical-align:-0.238em">。然而，我们可以找到一个更大的有限区间，它也包含一个 <img class="inline-scan" src="../notation/p0096/m019.png" alt="原书行内记号" width="178" height="40" style="width:2.225em;height:auto;vertical-align:-0.205em">、<img class="inline-scan" src="../notation/p0096/m020.png" alt="原书行内记号" width="180" height="63" style="width:2.250em;height:auto;vertical-align:-0.243em"> <img class="inline-scan" src="../../scans/p0096/i027.png" alt="原书行内记号" width="61" height="60" style="width:0.769em;height:auto;vertical-align:0.000em">。极限的有理运算 由极限的定义可直接推出，我们可以按照以下法则对极限进行加法、乘法、减法和除法的基本运算。

[![原书图文，第 71 页](../../scans/p0096/b005.png)](../../scans/p0096/b005.png)

<img class="inline-scan" src="../../scans/p0096/i028.png" alt="原书行内记号" width="20" height="30" style="width:0.276em;height:auto;vertical-align:0.276em">读者将注意到这与函数 <img class="inline-scan" src="../../scans/p0096/i029.png" alt="原书行内记号" width="127" height="74" style="width:1.752em;height:auto;vertical-align:-0.248em"> 在点 <img class="inline-scan" src="../../scans/p0096/i030.png" alt="原书行内记号" width="77" height="46" style="width:1.062em;height:auto;vertical-align:-0.152em"> 处连续的定义是类似的。那里起作用的足够小的量 <img class="inline-scan" src="../../scans/p0096/i031.png" alt="原书行内记号" width="108" height="66" style="width:1.490em;height:auto;vertical-align:-0.124em">，在这里由足够大的整数 <img class="inline-scan" src="../../scans/p0096/i032.png" alt="原书行内记号" width="144" height="66" style="width:1.986em;height:auto;vertical-align:-0.207em"> 所代替。我们确实将在 [第 82 页](chapter-01.md#page-107) 中看到，函数在某点的连续性可以用数列的极限来表述。

<a id="page-97"></a>

## 第 72 页

[原始扫描页](../../scans/p0097.png)

如果序列 <img class="inline-scan" src="../notation/p0097/m001.png" alt="原书行内记号" width="336" height="59" style="width:3.992em;height:auto;vertical-align:-0.219em"> 收敛于 <img class="inline-scan" src="../notation/p0097/m002.png" alt="原书行内记号" width="44" height="44" style="width:0.523em;height:auto;vertical-align:-0.040em"> 和 <img class="inline-scan" src="../notation/p0097/m003.png" alt="原书行内记号" width="69" height="80" style="width:0.820em;height:auto;vertical-align:-0.219em">，序列 <img class="inline-scan" src="../notation/p0097/m004.png" alt="原书行内记号" width="223" height="79" style="width:2.650em;height:auto;vertical-align:-0.219em"> 收敛于 <img class="inline-scan" src="../notation/p0097/expr-a6a97bf02690fb.png" alt="原书行内公式" width="62" height="77" style="width:0.737em;height:auto;vertical-align:-0.183em">，那么数列 <img class="inline-scan" src="../notation/p0097/expr-bba9ab8e926f49.png" alt="原书行内公式" width="478" height="82" style="width:5.679em;height:auto;vertical-align:-0.254em"> 也收敛于 <img class="inline-scan" src="../notation/p0097/m005.png" alt="原书行内记号" width="54" height="56" style="width:0.642em;height:auto;vertical-align:-0.219em">，且

[![原书图文，第 72 页](../../scans/p0097/b001.png)](../../scans/p0097/b001.png)

数列<a class="formula-context" data-focus="0.37555,0.25268,0.51634,0.31446" href="../../scans/p0097/b001.png" aria-label="在原书图中定位此式">见原式</a>同样收敛，并且类似地，数列<a class="formula-context" data-focus="0.34117,0.49116,0.53117,0.55294" href="../../scans/p0097/b001.png" aria-label="在原书图中定位此式">见原式</a>收敛，且给定极限<img class="inline-scan" src="../notation/p0097/m006.png" alt="原书行内记号" width="42" height="65" style="width:0.499em;height:auto;vertical-align:-0.029em">与零不同，这些数<img class="inline-scan" src="../notation/p0097/m007.png" alt="原书行内记号" width="378" height="87" style="width:4.491em;height:auto;vertical-align:-0.231em">同样收敛，且极限为 。用文字表述：我们可以交换计算的有理运算与取极限的过程；无论是先进行极限过渡再进行有理运算，还是反之，我们都能得到相同的结果。

所有这些法则的证明，只要对其中一个进行推导，便会变得清晰。我们考虑极限的乘积。如果关系式 <img class="inline-scan" src="../notation/p0097/m008.png" alt="原书行内记号" width="245" height="62" style="width:2.911em;height:auto;vertical-align:-0.194em"> 和 <img class="inline-scan" src="../../scans/p0097/i004.png" alt="原书行内记号" width="245" height="80" style="width:2.911em;height:auto;vertical-align:-0.250em"> 成立，那么对于任意正数 <img class="inline-scan" src="../../scans/p0097/i005.png" alt="原书行内记号" width="52" height="51" style="width:0.618em;height:auto;vertical-align:-0.166em">，我们都能保证 <img class="inline-scan" src="../notation/p0097/expr-f67f51084dc1b0.png" alt="原书行内公式" width="446" height="82" style="width:5.299em;height:auto;vertical-align:-0.159em"> 以及另一个条件同时成立。

[![原书图文，第 72 页](../../scans/p0097/b002.png)](../../scans/p0097/b002.png)

通过选取 <img class="inline-scan" src="../../scans/p0097/i006.png" alt="原书行内记号" width="40" height="42" style="width:0.475em;height:auto;vertical-align:-0.024em"> 足够大，例如 <img class="inline-scan" src="../../scans/p0097/i007.png" alt="原书行内记号" width="339" height="79" style="width:4.028em;height:auto;vertical-align:-0.190em">，如果我们写成

[![原书图文，第 72 页](../../scans/p0097/b003.png)](../../scans/p0097/b003.png)

并回忆一下，存在一个与 <img class="inline-scan" src="../../scans/p0097/i009.png" alt="原书行内记号" width="61" height="55" style="width:0.725em;height:auto;vertical-align:-0.131em"> 无关的正数界 <img class="inline-scan" src="../../scans/p0097/i008.png" alt="原书行内记号" width="99" height="72" style="width:1.176em;height:auto;vertical-align:-0.166em">，使得 <img class="inline-scan" src="../notation/p0097/expr-0286cbbf724427.png" alt="原书行内公式" width="348" height="82" style="width:4.164em;height:auto;vertical-align:-0.196em"> 我们得到

[![原书图文，第 72 页](../../scans/p0097/b004.png)](../../scans/p0097/b004.png)

由于量 <img class="inline-scan" src="../notation/p0097/m009.png" alt="原书行内记号" width="390" height="82" style="width:4.634em;height:auto;vertical-align:-0.230em"> 可以通过选取足够小的 <img class="inline-scan" src="../../scans/p0097/i013.png" alt="原书行内记号" width="33" height="37" style="width:0.392em;height:auto;vertical-align:0.012em"> 而变得任意小，因此对于 <img class="inline-scan" src="../../scans/p0097/i015.png" alt="原书行内记号" width="69" height="55" style="width:0.820em;height:auto;vertical-align:-0.107em"> 的所有充分大的值，<img class="inline-scan" src="../notation/p0097/m010.png" alt="原书行内记号" width="82" height="64" style="width:0.974em;height:auto;vertical-align:-0.029em"> 与 <img class="inline-scan" src="../notation/p0097/m011.png" alt="原书行内记号" width="155" height="80" style="width:1.842em;height:auto;vertical-align:-0.207em"> 之间的差实际上可以变得任意小；这正是方程中所陈述的命题。

[![原书图文，第 72 页](../../scans/p0097/b005.png)](../../scans/p0097/b005.png)

<a id="page-98"></a>

## 第 73 页

[原始扫描页](../../scans/p0098.png)

以本例为范例，读者可以证明其余有理运算的规则。

利用这些规则，许多极限可以轻易求出；因此，我们有

[![原书图文，第 73 页](../../scans/p0098/b001.png)](../../scans/p0098/b001.png)

因为，在第二个表达式中，我们可以在分子和分母中直接取极限。

以下简单规则经常有用：<img class="inline-scan" src="../notation/p0098/m001.png" alt="原书行内记号" width="481" height="85" style="width:5.604em;height:auto;vertical-align:-0.295em"> 若 lim an = a，且

[![原书图文，第 73 页](../../scans/p0098/b002.png)](../../scans/p0098/b002.png)

<img class="inline-scan" src="../notation/p0098/expr-c78a3ee1b45f82.png" alt="原书行内公式" width="402" height="82" style="width:4.922em;height:auto;vertical-align:-0.212em"> 与 <img class="inline-scan" src="../notation/p0098/expr-003841680be221.png" alt="原书行内公式" width="137" height="84" style="width:1.678em;height:auto;vertical-align:-0.261em"> 相加，<img class="inline-scan" src="../notation/p0098/expr-9d83b090787c45.png" alt="原书行内公式" width="407" height="86" style="width:4.984em;height:auto;vertical-align:-0.286em"> 每一个 <img class="inline-scan" src="../notation/p0098/expr-51cca1829b26a6.png" alt="原书行内公式" width="61" height="56" style="width:0.747em;height:auto;vertical-align:-0.175em">，则 <img class="inline-scan" src="../notation/p0098/expr-cd0378456b8535.png" alt="原书行内公式" width="226" height="77" style="width:2.767em;height:auto;vertical-align:-0.188em">。然而，我们 <img class="inline-scan" src="../notation/p0098/m002.png" alt="原书行内记号" width="87" height="86" style="width:1.014em;height:auto;vertical-align:-0.261em"> 并不意味着 <img class="inline-scan" src="../../scans/p0098/i003.png" alt="原书行内记号" width="42" height="42" style="width:0.489em;height:auto;vertical-align:-0.023em"> 总是大于 <a class="formula-context" data-focus="0.08517,0.00000,0.10854,0.54104" href="../../scans/p0098/b003.png" aria-label="在原书图中定位此式">见原式</a>，正如序列 <img class="inline-scan" src="../notation/p0098/expr-1f784ba8a9ad75.png" alt="原书行内公式" width="738" height="87" style="width:8.598em;height:auto;vertical-align:-0.249em"> 所示，对于

[![原书图文，第 73 页](../../scans/p0098/b003.png)](../../scans/p0098/b003.png)

<img class="inline-scan" src="../../scans/p0098/i004.png" alt="原书行内记号" width="56" height="42" style="width:0.659em;height:auto;vertical-align:0.000em"> 内在收敛判别法。单调数列。在所有给出的例子中，所考虑的数列的极限都是一个已知数。事实上，要应用上述数列极限的定义，我们必须事先知道该数列的极限，才能验证其收敛性。如果数列极限的概念除了表明某些已知数可以被某些由其他已知数组成的数列逼近之外，再没有别的含义，那么我们将从中获益甚少。极限概念在分析学中的优势，本质上在于这样一个事实：在许多重要问题中，数值解往往不能直接已知或表示，但可以描述为极限。整个高等分析学就是这一事实的连续例证，这一点将在以下章节中越来越清晰。无理数作为有理数极限的表示，可视为第一个也是典型的例子。

任何已知数列的收敛序列 <img class="inline-scan" src="../notation/p0098/m003.png" alt="原书行内记号" width="202" height="59" style="width:2.353em;height:auto;vertical-align:-0.180em"> … 定义了一个数 <img class="inline-scan" src="../notation/p0098/m004.png" alt="原书行内记号" width="43" height="77" style="width:0.501em;height:auto;vertical-align:-0.156em"> 其极限。然而，从收敛定义中产生的唯一收敛性判别法在于估计差值。

[![原书图文，第 73 页](../../scans/p0098/b004.png)](../../scans/p0098/b004.png)

<img class="inline-scan" src="../notation/p0098/expr-86003f5fd30936.png" alt="原书行内公式" width="298" height="82" style="width:3.683em;height:auto;vertical-align:-0.228em">，且这仅适用于已知数值 <img class="inline-scan" src="../notation/p0098/expr-a5d4fffa162a92.png" alt="原书行内公式" width="28" height="65" style="width:0.346em;height:auto;vertical-align:-0.017em"> 的情况。

建立收敛的“内在”判别法是至关重要的，这类判别法不需要预先 <img class="inline-scan" src="../../scans/p0098/i009.png" alt="原书行内记号" width="258" height="78" style="width:3.006em;height:auto;vertical-align:-0.245em"> 知道极限的值，而仅需涉及数列本身的项。最简单的此类判别法适用于单调数列这一特殊类，并涵盖大多数重要的例子。

<a id="page-99"></a>

## 第 74 页

[原始扫描页](../../scans/p0099.png)

单调数列的极限

[![原书图文，第 74 页](../../scans/p0099/b001.png)](../../scans/p0099/b001.png)

序列 <img class="inline-scan" src="../notation/p0099/m001.png" alt="原书行内记号" width="201" height="61" style="width:2.342em;height:auto;vertical-align:-0.226em"> ... 称为单调递增，如果每一项 <img class="inline-scan" src="../../scans/p0099/i001.png" alt="原书行内记号" width="78" height="62" style="width:0.909em;height:auto;vertical-align:-0.233em"> 都大于或至少不小于前一项；即，

[![原书图文，第 74 页](../../scans/p0099/b002.png)](../../scans/p0099/b002.png)

同样地，若对于所有的 <img class="inline-scan" src="../notation/p0099/m003.png" alt="原书行内记号" width="62" height="43" style="width:0.722em;height:auto;vertical-align:-0.051em"> 都有 <img class="inline-scan" src="../notation/p0099/m002.png" alt="原书行内记号" width="346" height="77" style="width:4.031em;height:auto;vertical-align:-0.213em">，则称该序列为单调递减。单调序列是指单调递增或单调递减的序列。有了这一定义，我们有如下基本定理：

<img class="inline-scan" src="../../scans/p0099/i004.png" alt="原书行内记号" width="55" height="60" style="width:0.673em;height:auto;vertical-align:-0.037em"> 单调且有界的数列收敛。¹ 这一原理虽由直觉有力地提示，但尚未被证明；它与实数的性质密切相关，事实上等价于实数的连续性公理。

公理（参见第 <img class="inline-scan" src="../../scans/p0099/i006.png" alt="原书行内记号" width="98" height="79" style="width:1.142em;height:auto;vertical-align:-0.210em"> 节：每一个嵌套区间序列都包含一个点）很容易看出是单调有界数列收敛性的推论。设 <img class="inline-scan" src="../notation/p0099/m004.png" alt="原书行内记号" width="546" height="79" style="width:6.361em;height:auto;vertical-align:-0.190em"> ... 为一个嵌套区间序列。由嵌套序列的定义，

[![原书图文，第 74 页](../../scans/p0099/b003.png)](../../scans/p0099/b003.png)

显然，无穷序列 <img class="inline-scan" src="../notation/p0099/m005.png" alt="原书行内记号" width="204" height="60" style="width:2.377em;height:auto;vertical-align:-0.226em"> ... 是单调递增的。

它也是有界的，因为对于所有的 <img class="inline-scan" src="../notation/p0099/m007.png" alt="原书行内记号" width="61" height="44" style="width:0.711em;height:auto;vertical-align:-0.015em">，<img class="inline-scan" src="../notation/p0099/m006.png" alt="原书行内记号" width="465" height="82" style="width:5.417em;height:auto;vertical-align:-0.202em"> 成立。因此 <img class="inline-scan" src="../notation/p0099/m008.png" alt="原书行内记号" width="360" height="81" style="width:4.194em;height:auto;vertical-align:-0.190em">。

[![原书图文，第 74 页](../../scans/p0099/b004.png)](../../scans/p0099/b004.png)

存在。此外，对于任意 <img class="inline-scan" src="../notation/p0099/expr-bd80e18277241b.png" alt="原书行内公式" width="65" height="44" style="width:0.757em;height:auto;vertical-align:-0.028em"> 和任意数 <img class="inline-scan" src="../notation/p0099/expr-191df6586816f5.png" alt="原书行内公式" width="231" height="64" style="width:2.691em;height:auto;vertical-align:-0.098em">，我们有；因此也有。

[![原书图文，第 74 页](../../scans/p0099/b005.png)](../../scans/p0099/b005.png)

因此，该嵌套序列的所有区间都包含同一个点 <img class="inline-scan" src="../notation/p0099/m009.png" alt="原书行内记号" width="42" height="64" style="width:0.489em;height:auto;vertical-align:-0.040em">（它们没有其他公共点这一事实可从下

[![原书图文，第 74 页](../../scans/p0099/b006.png)](../../scans/p0099/b006.png)

<a class="formula-context" data-focus="0.39654,0.00000,0.50386,0.89665" href="../../scans/p0099/b006.png" aria-label="在原书图中定位此式">见原式</a> 嵌套区间序列。）进一步性质 <a class="formula-context" data-focus="0.25331,0.00000,0.36750,0.89665" href="../../scans/p0099/b006.png" aria-label="在原书图中定位此式">见原式</a> 柯收敛准则 收敛序列自动有界，但不必单调（参见例 <img class="inline-scan" src="../../scans/p0099/i010.png" alt="原书行内记号" width="344" height="84" style="width:4.008em;height:auto;vertical-align:-0.280em"> 因此，在处理一般序列时，有必要拥有一个同样……

[![原书图文，第 74 页](../../scans/p0099/b007.png)](../../scans/p0099/b007.png)

<img class="inline-scan" src="../../scans/p0099/i011.png" alt="原书行内记号" width="22" height="31" style="width:0.300em;height:auto;vertical-align:0.300em"> 有界性的假设是必要的，因为没有任何无界数列可以收敛。注意，一个单调递增的数列 <img class="inline-scan" src="../notation/p0099/m010.png" alt="原书行内记号" width="174" height="47" style="width:2.373em;height:auto;vertical-align:-0.142em"> ... 总是“有下界”：<img class="inline-scan" src="../../scans/p0099/i014.png" alt="原书行内记号" width="229" height="61" style="width:3.123em;height:auto;vertical-align:-0.164em"> 对于所有的 <img class="inline-scan" src="../../scans/p0099/i015.png" alt="原书行内记号" width="49" height="36" style="width:0.668em;height:auto;vertical-align:-0.027em"> 为了证明一个单调递增

[![原书图文，第 74 页](../../scans/p0099/b008.png)](../../scans/p0099/b008.png)

因此，要证明一个递增数列收敛，只须找到一个数 M，使得对所有 n 都有 aₙ ≤ M。

<a id="page-100"></a>

## 第 75 页

[原始扫描页](../../scans/p0100.png)

适用于非单调数列。这一需求可由一个简单的条件满足，即收敛的柯西判别法；该判据刻画了具有极限的实数数列；最重要的是，它不需要<img class="inline-scan" src="../../scans/p0100/i001.png" alt="原书行内记号" width="261" height="79" style="width:3.041em;height:auto;vertical-align:-0.268em">极限值的知识：收敛的充分必要条件是<img class="inline-scan" src="../notation/p0100/m001.png" alt="原书行内记号" width="43" height="43" style="width:0.527em;height:auto;vertical-align:-0.017em">数列<img class="inline-scan" src="../notation/p0100/m002.png" alt="原书行内记号" width="208" height="59" style="width:2.547em;height:auto;vertical-align:-0.213em">……是序列中索引足够大的元素 an<img class="inline-scan" src="../../scans/p0100/i004.png" alt="原书行内记号" width="42" height="42" style="width:0.514em;height:auto;vertical-align:-0.024em">彼此任意小地不同。精确表述如下：一个

[![原书图文，第 75 页](../../scans/p0100/b001.png)](../../scans/p0100/b001.png)

序列 <img class="inline-scan" src="../notation/p0100/expr-7004b2f14707ee.png" alt="原书行内公式" width="78" height="61" style="width:0.909em;height:auto;vertical-align:-0.237em"> 收敛，是指对于每一个 <img class="inline-scan" src="../notation/p0100/expr-5cddd80f9d65f1.png" alt="原书行内公式" width="201" height="70" style="width:2.342em;height:auto;vertical-align:-0.097em">，都存在一个自然数 <img class="inline-scan" src="../notation/p0100/expr-4a50d9ee4e6983.png" alt="原书行内公式" width="344" height="82" style="width:4.008em;height:auto;vertical-align:-0.202em">，使得 <img class="inline-scan" src="../notation/p0100/expr-ff5d79c72e6a09.png" alt="原书行内公式" width="496" height="83" style="width:5.779em;height:auto;vertical-align:-0.213em"> 只要 <a class="formula-context" data-focus="0.73053,0.49095,0.78358,1.00000" href="../../scans/p0100/b001.png" aria-label="在原书图中定位此式">见原式</a> 且 <img class="inline-scan" src="../notation/p0100/expr-6e5826dfbf953e.png" alt="原书行内公式" width="264" height="68" style="width:3.076em;height:auto;vertical-align:-0.085em">。几何地，柯西条件指出：序列收敛，当且仅当存在任意小的区间，在该区间之外仅包含序列的有限个点。柯西收敛判别法的正确性将在下文中得到证明，并讨论其意义。

[![原书图文，第 75 页](../../scans/p0100/b002.png)](../../scans/p0100/b002.png)

<img class="inline-scan" src="../../scans/p0100/i005.png" alt="原书行内记号" width="61" height="61" style="width:0.747em;height:auto;vertical-align:-0.037em"> 无穷级数与求和符号。数列仅仅是按顺序排列的无限数字数组 <img class="inline-scan" src="../notation/p0100/m003.png" alt="原书行内记号" width="203" height="60" style="width:2.365em;height:auto;vertical-align:-0.203em"> ....

无穷级数

[![原书图文，第 75 页](../../scans/p0100/b003.png)](../../scans/p0100/b003.png)

求和时，各项必须按照它们在级数中出现的顺序相加。为了给出无穷级数和的精确含义，我们考虑第 <img class="inline-scan" src="../notation/p0100/m004.png" alt="原书行内记号" width="116" height="64" style="width:1.351em;height:auto;vertical-align:-0.040em"> 个部分和，即级数前 <img class="inline-scan" src="../../scans/p0100/i009.png" alt="原书行内记号" width="39" height="41" style="width:0.454em;height:auto;vertical-align:-0.023em"> 项的和。

[![原书图文，第 75 页](../../scans/p0100/b004.png)](../../scans/p0100/b004.png)

不同 <img class="inline-scan" src="../../scans/p0100/i011.png" alt="原书行内记号" width="40" height="41" style="width:0.466em;height:auto;vertical-align:0.000em"> 的 <img class="inline-scan" src="../../scans/p0100/i010.png" alt="原书行内记号" width="69" height="59" style="width:0.804em;height:auto;vertical-align:-0.198em"> 的部分和构成一个数列

[![原书图文，第 75 页](../../scans/p0100/b005.png)](../../scans/p0100/b005.png)

因此，无穷级数 <img class="inline-scan" src="../../scans/p0100/i012.png" alt="原书行内记号" width="33" height="41" style="width:0.384em;height:auto;vertical-align:0.000em"> 的和定义为

[![原书图文，第 75 页](../../scans/p0100/b006.png)](../../scans/p0100/b006.png)

只要该极限存在。在这种情况下，我们称该无穷级数为收敛。如果序列 <img class="inline-scan" src="../../scans/p0100/i014.png" alt="原书行内记号" width="69" height="59" style="width:0.804em;height:auto;vertical-align:-0.198em"> 发散，则称该无穷级数为 <img class="inline-scan" src="../../scans/p0100/i015.png" alt="原书行内记号" width="343" height="84" style="width:3.996em;height:auto;vertical-align:-0.256em">。例如，序列 <img class="inline-scan" src="../notation/p0100/m005.png" alt="原书行内记号" width="405" height="86" style="width:4.718em;height:auto;vertical-align:-0.284em"> ... 给出了无穷

[![原书图文，第 75 页](../../scans/p0100/b007.png)](../../scans/p0100/b007.png)

其部分和为的几何级数

[![原书图文，第 75 页](../../scans/p0100/b008.png)](../../scans/p0100/b008.png)

<a id="page-101"></a>

## 第 76 页

[原始扫描页](../../scans/p0101.png)

当 |*q*| < 1 时，数列 *s*ₙ 收敛，其极限为

[![s = 1/(1 − q)](../../scans/p0101/b001.png)](../../scans/p0101/b001.png)

这个极限就是无穷级数的和。若 |*q*| ≥ 1，则部分和 *s*ₙ 没有极限，级数发散（见第 67 页）。

通常把 *a*₁ + *a*₂ + ⋯ + *a*ₙ 写成

[![从 k = 1 到 n 对 aₖ 求和](../scans/zh-reviewed/101-finite-sum.png)](../scans/zh-reviewed/101-finite-sum.png)

它表示让 *k* 从 1 到 *n* 依次取整数值，把相应的 *a*ₖ 相加。例如，<img class="inline-scan" src="../scans/zh-reviewed/101-factorial-sum.png" alt="从 k = 1 到 4 对 1/k! 求和" width="212" height="210" style="width:2.544em;height:auto;vertical-align:-0.70em"> 表示 <img class="inline-scan" src="../scans/zh-reviewed/101-factorial-terms.png" alt="1/1! + 1/2! + 1/3! + 1/4!" width="729" height="199" style="width:8.748em;height:auto;vertical-align:-0.70em"> 而 <img class="inline-scan" src="../scans/zh-reviewed/101-power-sum.png" alt="从 k = 1 到 n 对 aᵏb²ᵏ 求和" width="297" height="196" style="width:3.564em;height:auto;vertical-align:-0.70em"> 表示 <img class="inline-scan" src="../scans/zh-reviewed/101-power-terms.png" alt="a¹b² + a²b⁴ + a³b⁶ + ⋯ + aⁿb²ⁿ" width="1239" height="90" style="width:14.869em;height:auto;vertical-align:-0.70em">

一般地，<math><munderover><mo>∑</mo><mrow><mi>k</mi><mo>=</mo><mi>m</mi></mrow><mi>n</mi></munderover><msub><mi>a</mi><mi>k</mi></msub></math> 表示将 *k* 依次取为 *m*，*m* + 1，*m* + 2，……，*n* 而得到的所有 *a*ₖ 相加。例如，

[![从 k = 3 到 5 对 1/k! 求和，等于 1/3! + 1/4! + 1/5!](../scans/zh-reviewed/101-factorials-3-5.png)](../scans/zh-reviewed/101-factorials-3-5.png)

在这些例子中，我们用字母 *k* 作为求和指标。当然，和与选用哪个字母表示这个指标无关。因此

[![sₙ 可用 k 或 i 作为求和指标](../../scans/p0101/b005.png)](../../scans/p0101/b005.png)

我们用记号

[![从 k = 1 到无穷大对 aₖ 求和](../scans/zh-reviewed/101-infinite-sum.png)](../scans/zh-reviewed/101-infinite-sum.png)

表示整个无穷级数的和。同样，<math><munderover><mo>∑</mo><mrow><mi>k</mi><mo>=</mo><mn>0</mn></mrow><mo>∞</mo></munderover><msub><mi>a</mi><mi>k</mi></msub></math> 表示无穷级数 *a*₀ + *a*₁ + *a*₂ + ⋯ 的和，它的第 *n* 个部分和为 *s*ₙ = *a*₀ + *a*₁ + *a*₂ + ⋯ + *a*<sub>n−1</sub>。

借助这种求和记号，前面的许多结果都可以写得更加简洁。第 58 页给出的前 *n* 个正整数的平方和公式就成为

[![前 n 个正整数的平方和等于 n(n + 1)(2n + 1)/6](../scans/zh-reviewed/101-square-sum.png)](../scans/zh-reviewed/101-square-sum.png)

<a id="page-102"></a>

## 第 77 页

[原始扫描页](../../scans/p0102.png)

几何级数之和的公式为

[![原书图文，第 77 页](../../scans/p0102/b001.png)](../../scans/p0102/b001.png)

对于 <img class="inline-scan" src="../notation/p0102/expr-0dc679f9619bb9.png" alt="原书行内公式" width="271" height="79" style="width:3.220em;height:auto;vertical-align:-0.159em">，最后，二项式定理表述为

[![原书图文，第 77 页](../../scans/p0102/b002.png)](../../scans/p0102/b002.png)

由于无穷级数仅仅是序列 <img class="inline-scan" src="../notation/p0102/m001.png" alt="原书行内记号" width="93" height="61" style="width:1.105em;height:auto;vertical-align:-0.241em"> 的极限，因此可以基于序列收敛的判别法来判断其收敛性。例如，级数的收敛性

[![原书图文，第 77 页](../../scans/p0102/b003.png)](../../scans/p0102/b003.png)

直接由部分和这一事实得出

[![原书图文，第 77 页](../../scans/p0102/b004.png)](../../scans/p0102/b004.png)

随 <img class="inline-scan" src="../../scans/p0102/i002.png" alt="原书行内记号" width="38" height="41" style="width:0.451em;height:auto;vertical-align:-0.012em"> 单调递增且有界，因为

[![原书图文，第 77 页](../../scans/p0102/b005.png)](../../scans/p0102/b005.png)

后来，在第七章我们将更系统地研究无穷级数 <img class="inline-scan" src="../notation/p0102/m002.png" alt="原书行内记号" width="59" height="44" style="width:0.739em;height:auto;vertical-align:-0.030em"> 数 <img class="inline-scan" src="../notation/p0102/m003.png" alt="原书行内记号" width="38" height="44" style="width:0.476em;height:auto;vertical-align:-0.043em"> 作为由数列的极限生成的数的第一个例子，我们考虑

[![原书图文，第 77 页](../../scans/p0102/b006.png)](../../scans/p0102/b006.png)

因此，<img class="inline-scan" src="../notation/p0102/m004.png" alt="原书行内记号" width="38" height="44" style="width:0.451em;height:auto;vertical-align:0.007em"> 表示 <img class="inline-scan" src="../notation/p0102/m005.png" alt="原书行内记号" width="243" height="81" style="width:2.887em;height:auto;vertical-align:-0.195em">，其中 <img class="inline-scan" src="../../scans/p0102/i004.png" alt="原书行内记号" width="20" height="31" style="width:0.273em;height:auto;vertical-align:0.273em">。回忆一下定义 <img class="inline-scan" src="../notation/p0102/m006.png" alt="原书行内记号" width="60" height="56" style="width:0.818em;height:auto;vertical-align:-0.045em"> 为 <img class="inline-scan" src="../notation/p0102/m007.png" alt="原书行内记号" width="47" height="64" style="width:0.641em;height:auto;vertical-align:-0.182em"> 的约定，我们可以将级数的第一项写为 <img class="inline-scan" src="../../scans/p0102/i006.png" alt="原书行内记号" width="110" height="65" style="width:1.500em;height:auto;vertical-align:-0.177em">，这与后续项的生成法则一致。注意

[![原书图文，第 77 页](../../scans/p0102/b007.png)](../../scans/p0102/b007.png)

在我们记法中，<img class="inline-scan" src="../notation/p0102/expr-619227a1f5efea.png" alt="原书行内公式" width="69" height="61" style="width:0.941em;height:auto;vertical-align:-0.141em"> 实际上是无限级数的 <img class="inline-scan" src="../notation/p0102/expr-12e18170b617e6.png" alt="原书行内公式" width="271" height="64" style="width:3.695em;height:auto;vertical-align:-0.168em"> 部分和，而不是 <img class="inline-scan" src="../../scans/p0102/i007.png" alt="原书行内记号" width="111" height="51" style="width:1.514em;height:auto;vertical-align:0.000em">。不过，这并无意义。

<a id="page-103"></a>

## 第 78 页

[原始扫描页](../../scans/p0103.png)

数 <img class="inline-scan" src="../notation/p0103/m001.png" alt="原书行内记号" width="36" height="43" style="width:0.419em;height:auto;vertical-align:-0.016em"> 与 <img class="inline-scan" src="../notation/p0103/m002.png" alt="原书行内记号" width="51" height="38" style="width:0.594em;height:auto;vertical-align:-0.005em"> 是数学分析中最广泛使用的超越数常数。为了证明极限 <img class="inline-scan" src="../../scans/p0103/i002.png" alt="原书行内记号" width="36" height="42" style="width:0.419em;height:auto;vertical-align:0.000em"> 的存在，我们只需证明数列 <img class="inline-scan" src="../../scans/p0103/i003.png" alt="原书行内记号" width="84" height="78" style="width:0.979em;height:auto;vertical-align:-0.210em"> 有界，因为数 <img class="inline-scan" src="../../scans/p0103/i004.png" alt="原书行内记号" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.198em"> 单调递增。对于 <img class="inline-scan" src="../../scans/p0103/i005.png" alt="原书行内记号" width="40" height="43" style="width:0.466em;height:auto;vertical-align:-0.035em"> 的所有取值，我们有

[![原书图文，第 78 页](../../scans/p0103/b001.png)](../../scans/p0103/b001.png)

因此，数列 <img class="inline-scan" src="../notation/p0103/m003.png" alt="原书行内记号" width="85" height="79" style="width:0.990em;height:auto;vertical-align:-0.226em"> 有上界 <img class="inline-scan" src="../notation/p0103/m004.png" alt="原书行内记号" width="59" height="75" style="width:0.687em;height:auto;vertical-align:-0.168em">，并且由于它是一个单调递增数列，它存在一个极限，我们

[![原书图文，第 78 页](../../scans/p0103/b002.png)](../../scans/p0103/b002.png)

作为 <img class="inline-scan" src="../../scans/p0103/i006.png" alt="原书行内记号" width="35" height="41" style="width:0.408em;height:auto;vertical-align:-0.023em"> 的级数表达式使我们能够迅速且高度精确地计算 <img class="inline-scan" src="../notation/p0103/m005.png" alt="原书行内记号" width="36" height="42" style="width:0.419em;height:auto;vertical-align:-0.027em">。用部分和 <img class="inline-scan" src="../../scans/p0103/i009.png" alt="原书行内记号" width="96" height="77" style="width:1.118em;height:auto;vertical-align:-0.221em"> 近似 <img class="inline-scan" src="../notation/p0103/m006.png" alt="原书行内记号" width="37" height="43" style="width:0.431em;height:auto;vertical-align:-0.015em"> 时产生的误差，可用与几何级数比较的同一方法来估计，该方法曾给出 <img class="inline-scan" src="../notation/p0103/m008.png" alt="原书行内记号" width="58" height="44" style="width:0.676em;height:auto;vertical-align:-0.028em"> 的上界 <img class="inline-scan" src="../notation/p0103/m007.png" alt="原书行内记号" width="37" height="63" style="width:0.431em;height:auto;vertical-align:-0.040em">。对于任意 <a class="formula-context" data-focus="0.19631,0.00000,0.28557,0.04988" href="../../scans/p0103/b003.png" aria-label="在原书图中定位此式">见原式</a>，我们有

[![原书图文，第 78 页](../../scans/p0103/b003.png)](../../scans/p0103/b003.png)

因此，当 <a class="formula-context" data-focus="0.16033,0.58661,0.24881,0.63813" href="../../scans/p0103/b003.png" aria-label="在原书图中定位此式">见原式</a> 时，令 <img class="inline-scan" src="../notation/p0103/m009.png" alt="原书行内记号" width="40" height="44" style="width:0.466em;height:auto;vertical-align:-0.050em"> 趋于无穷大而保持 <img class="inline-scan" src="../notation/p0103/m010.png" alt="原书行内记号" width="64" height="43" style="width:0.746em;height:auto;vertical-align:-0.004em"> 不变，我们同样发现：故 <img class="inline-scan" src="../notation/p0103/m011.png" alt="原书行内记号" width="39" height="44" style="width:0.454em;height:auto;vertical-align:-0.051em"> 与 <img class="inline-scan" src="../notation/p0103/m012.png" alt="原书行内记号" width="98" height="78" style="width:1.142em;height:auto;vertical-align:-0.226em"> 之差不超过 <img class="inline-scan" src="../notation/p0103/m013.png" alt="原书行内记号" width="426" height="84" style="width:4.963em;height:auto;vertical-align:-0.226em">。由于 <img class="inline-scan" src="../notation/p0103/m014.png" alt="原书行内记号" width="92" height="62" style="width:1.072em;height:auto;vertical-align:0.007em"> 随 <img class="inline-scan" src="../../scans/p0103/i011.png" alt="原书行内记号" width="82" height="53" style="width:0.955em;height:auto;vertical-align:-0.140em"> 增大而急剧增长，故数 <img class="inline-scan" src="../../scans/p0103/i012.png" alt="原书行内记号" width="95" height="76" style="width:1.107em;height:auto;vertical-align:-0.186em"> 对 <img class="inline-scan" src="../notation/p0103/m015.png" alt="原书行内记号" width="37" height="44" style="width:0.431em;height:auto;vertical-align:-0.039em"> 已是良好的近似，甚至在 <img class="inline-scan" src="../notation/p0103/m016.png" alt="原书行内记号" width="94" height="57" style="width:1.095em;height:auto;vertical-align:-0.155em"> 尚属适中的情况下即成立；例如，<img class="inline-scan" src="../notation/p0103/m017.png" alt="原书行内记号" width="104" height="78" style="width:1.212em;height:auto;vertical-align:-0.190em"> 与 <img class="inline-scan" src="../notation/p0103/m018.png" alt="原书行内记号" width="37" height="43" style="width:0.431em;height:auto;vertical-align:0.019em"> 之差不小于 <img class="inline-scan" src="../notation/p0103/m019.png" alt="原书行内记号" width="162" height="65" style="width:1.887em;height:auto;vertical-align:-0.062em">。由此我们得出 <img class="inline-scan" src="../notation/p0103/m020.png" alt="原书行内记号" width="460" height="65" style="width:5.359em;height:auto;vertical-align:-0.039em">……

<a id="page-104"></a>

## 第 79 页

[原始扫描页](../../scans/p0104.png)

e 是无理数。利用 Sₘ 对 e 的估计也能证明这一点。如果 e 是有理数，就可以把 e 写成 p/m，其中 p、m 是正整数。此处 m ≥ 2，因为 e 在 2 与 3 之间，不可能是整数。将 e 与部分和 Sₘ 比较，便有

[![原书图文，第 79 页](../../scans/p0104/b001.png)](../../scans/p0104/b001.png)

如果在此处将等式两边同时乘以 <img class="inline-scan" src="../../scans/p0104/i012.png" alt="原书行内记号" width="114" height="73" style="width:1.368em;height:auto;vertical-align:-0.168em">，我们会发现

[![原书图文，第 79 页](../../scans/p0104/b002.png)](../../scans/p0104/b002.png)

是整数，因为求和中的每一项都是。因此，如果 <img class="inline-scan" src="../../scans/p0104/i013.png" alt="原书行内记号" width="35" height="41" style="width:0.420em;height:auto;vertical-align:-0.012em"> 是有理数，那么整数 <img class="inline-scan" src="../notation/p0104/m007.png" alt="原书行内记号" width="362" height="85" style="width:4.344em;height:auto;vertical-align:-0.293em"> 将位于两个连续整数之间，这是

[![原书图文，第 79 页](../../scans/p0104/b003.png)](../../scans/p0104/b003.png)

<a class="formula-context" data-focus="0.04056,0.66201,0.10411,0.99938" href="../../scans/p0104/b003.png" aria-label="在原书图中定位此式">见原式</a> 极限 <img class="inline-scan" src="../notation/p0104/expr-72d311c23b66ae.png" alt="原书行内公式" width="483" height="89" style="width:5.784em;height:auto;vertical-align:-0.292em"> 此处定义为无穷级数之和的数 <img class="inline-scan" src="../notation/p0104/expr-60f966e76677ac.png" alt="原书行内公式" width="36" height="43" style="width:0.431em;height:auto;vertical-align:-0.029em"> 亦可作为数列的极限获得

[![原书图文，第 79 页](../../scans/p0104/b004.png)](../../scans/p0104/b004.png)

证明很简单，同时也是说明如何进行极限运算的一个好例子。根据二项式定理，

[![原书图文，第 79 页](../../scans/p0104/b005.png)](../../scans/p0104/b005.png)

无理数 <img class="inline-scan" src="../notation/p0104/expr-748c05eb5d2483.png" alt="原书行内公式" width="33" height="37" style="width:0.455em;height:auto;vertical-align:-0.033em"> 的含义是：不存在具有有理数系数 <img class="inline-scan" src="../notation/p0104/m008.png" alt="原书行内记号" width="116" height="65" style="width:1.600em;height:auto;vertical-align:-0.171em"> 且 <img class="inline-scan" src="../notation/p0104/m009.png" alt="原书行内记号" width="179" height="58" style="width:2.469em;height:auto;vertical-align:-0.102em"> 不为零的线性方程 <img class="inline-scan" src="../notation/p0104/expr-197cbde62a488a.png" alt="原书行内公式" width="355" height="60" style="width:4.897em;height:auto;vertical-align:-0.102em">，使得 <img class="inline-scan" src="../notation/p0104/m010.png" alt="原书行内记号" width="32" height="37" style="width:0.441em;height:auto;vertical-align:-0.033em"> 为其解。已经证明了一个更强的命题（由埃尔米特），即不存在多项式方程

[![原书图文，第 79 页](../../scans/p0104/b006.png)](../../scans/p0104/b006.png)

<a class="formula-context" data-focus="0.00859,0.00000,0.19989,0.49375" href="../../scans/p0104/b006.png" aria-label="在原书图中定位此式">见原式</a> 至 <img class="inline-scan" src="../notation/p0104/expr-8a0dd5c6990b2c.png" alt="原书行内公式" width="541" height="62" style="width:7.462em;height:auto;vertical-align:-0.185em"> 的任意 <img class="inline-scan" src="../notation/p0104/expr-443593507b2189.png" alt="原书行内公式" width="35" height="37" style="width:0.483em;height:auto;vertical-align:-0.047em"> 次且系数为有理数的 <img class="inline-scan" src="../notation/p0104/expr-971d2fdef7e678.png" alt="原书行内公式" width="181" height="48" style="width:2.497em;height:auto;vertical-align:-0.156em"> ...，<img class="inline-scan" src="../notation/p0104/expr-85516de62c3e10.png" alt="原书行内公式" width="65" height="46" style="width:0.897em;height:auto;vertical-align:-0.129em">（其中 <img class="inline-scan" src="../notation/p0104/expr-d36a3af472da80.png" alt="原书行内公式" width="224" height="66" style="width:3.090em;height:auto;vertical-align:-0.170em"> 以 <img class="inline-scan" src="../notation/p0104/expr-c70eddb3124e08.png" alt="原书行内公式" width="175" height="37" style="width:2.414em;height:auto;vertical-align:-0.005em"> 为根）。人们称 <img class="inline-scan" src="../notation/p0104/expr-ce9ff10da7e375.png" alt="原书行内公式" width="33" height="37" style="width:0.455em;height:auto;vertical-align:0.009em"> 为超越数，以区别于诸如 <img class="inline-scan" src="../notation/p0104/m011.png" alt="原书行内记号" width="103" height="74" style="width:1.421em;height:auto;vertical-align:-0.018em"> 或 <img class="inline-scan" src="../notation/p0104/m012.png" alt="原书行内记号" width="136" height="75" style="width:1.876em;height:auto;vertical-align:-0.018em"> 这样的“代数”数，后者是某些有理系数多项式的根。

<a id="page-105"></a>

## 第 80 页

[原始扫描页](../../scans/p0105.png)

由此我们立刻看到 <img class="inline-scan" src="../../scans/p0105/i001.png" alt="原书行内记号" width="465" height="80" style="width:5.417em;height:auto;vertical-align:-0.233em"> 此外，由于我们

[![原书图文，第 80 页](../../scans/p0105/b001.png)](../../scans/p0105/b001.png)

通过用较大的因子 <img class="inline-scan" src="../notation/p0105/expr-a06b8073af25f3.png" alt="原书行内公式" width="1050" height="88" style="width:12.233em;height:auto;vertical-align:-0.249em"> ... 替换因子 <img class="inline-scan" src="../notation/p0105/m003.png" alt="原书行内记号" width="614" height="87" style="width:7.153em;height:auto;vertical-align:-0.249em"> ...，并在最后加上一个正项，从而从 <img class="inline-scan" src="../notation/p0105/m002.png" alt="原书行内记号" width="85" height="79" style="width:0.990em;height:auto;vertical-align:-0.203em"> 得到 <img class="inline-scan" src="../notation/p0105/m001.png" alt="原书行内记号" width="153" height="84" style="width:1.783em;height:auto;vertical-align:-0.261em">，我们看到 <img class="inline-scan" src="../../scans/p0105/i002.png" alt="原书行内记号" width="135" height="78" style="width:1.573em;height:auto;vertical-align:-0.221em"> 也构成一个单调递增序列，由此得出极限 <a class="formula-context" data-focus="0.69992,0.00000,0.85808,0.19014" href="../../scans/p0105/b002.png" aria-label="在原书图中定位此式">见原式</a> 的存在性。为证明 <img class="inline-scan" src="../notation/p0105/expr-63d7a298d783d9.png" alt="原书行内公式" width="231" height="74" style="width:2.691em;height:auto;vertical-align:-0.168em">，我们观察到，当 <a class="formula-context" data-focus="0.59446,0.27984,0.68461,0.47640" href="../../scans/p0105/b002.png" aria-label="在原书图中定位此式">见原式</a> 时，

[![原书图文，第 80 页](../../scans/p0105/b002.png)](../../scans/p0105/b002.png)

如果我们现在固定 <img class="inline-scan" src="../../scans/p0105/i003.png" alt="原书行内记号" width="39" height="41" style="width:0.454em;height:auto;vertical-align:0.000em">，并让 <img class="inline-scan" src="../../scans/p0105/i004.png" alt="原书行内记号" width="62" height="41" style="width:0.722em;height:auto;vertical-align:0.000em"> 增加到无界，则在左侧得到数 <img class="inline-scan" src="../../scans/p0105/i005.png" alt="原书行内记号" width="57" height="60" style="width:0.664em;height:auto;vertical-align:0.000em">，在右侧得到表达式 <img class="inline-scan" src="../../scans/p0105/i006.png" alt="原书行内记号" width="104" height="77" style="width:1.212em;height:auto;vertical-align:-0.198em">，从而 <img class="inline-scan" src="../notation/p0105/m004.png" alt="原书行内记号" width="279" height="87" style="width:3.250em;height:auto;vertical-align:-0.284em">。因此，对于 <img class="inline-scan" src="../notation/p0105/m005.png" alt="原书行内记号" width="476" height="87" style="width:5.546em;height:auto;vertical-align:-0.296em"> 中的每一个 <img class="inline-scan" src="../notation/p0105/m006.png" alt="原书行内记号" width="255" height="77" style="width:2.971em;height:auto;vertical-align:-0.016em"> 值，现在令 <img class="inline-scan" src="../notation/p0105/m007.png" alt="原书行内记号" width="44" height="44" style="width:0.513em;height:auto;vertical-align:-0.016em"> 增加，使得 <img class="inline-scan" src="../../scans/p0105/i010.png" alt="原书行内记号" width="82" height="77" style="width:0.955em;height:auto;vertical-align:-0.210em"> 趋于 <img class="inline-scan" src="../../scans/p0105/i011.png" alt="原书行内记号" width="74" height="72" style="width:0.862em;height:auto;vertical-align:-0.151em">；由双重不等式可知，<a class="formula-context" data-focus="0.07569,0.00000,0.30144,0.67376" href="../../scans/p0105/b003.png" aria-label="在原书图中定位此式">见原式</a>这就是待证明的命题。

[![原书图文，第 80 页](../../scans/p0105/b003.png)](../../scans/p0105/b003.png)

我们将稍后（在第 <img class="inline-scan" src="../../scans/p0105/i012.png" alt="原书行内记号" width="385" height="84" style="width:4.485em;height:auto;vertical-align:-0.256em"> 节）从另一个观点再次推导出这个数 <img class="inline-scan" src="../../scans/p0105/i013.png" alt="原书行内记号" width="36" height="42" style="width:0.419em;height:auto;vertical-align:-0.012em">。

[![原书图文，第 80 页](../../scans/p0105/b004.png)](../../scans/p0105/b004.png)

<img class="inline-scan" src="../notation/p0105/m008.png" alt="原书行内记号" width="64" height="79" style="width:0.784em;height:auto;vertical-align:-0.213em">数字 <img class="inline-scan" src="../notation/p0105/m009.png" alt="原书行内记号" width="217" height="44" style="width:2.657em;height:auto;vertical-align:-0.042em"> 的极限：一个本质上可追溯至古典古代（阿基米德）的极限过程，正是通过它来定义数字 <img class="inline-scan" src="../../scans/p0105/i014.png" alt="原书行内记号" width="50" height="36" style="width:0.583em;height:auto;vertical-align:0.000em">。几何上，<img class="inline-scan" src="../../scans/p0105/i015.png" alt="原书行内记号" width="50" height="36" style="width:0.583em;height:auto;vertical-align:0.000em"> 表示半径为一的圆的面积。我们认为，该区域可以用一个（有理或无理）数来表示，记为 <img class="inline-scan" src="../notation/p0105/m010.png" alt="原书行内记号" width="181" height="86" style="width:2.109em;height:auto;vertical-align:-0.284em">。然而，如果我们希望精确地计算该数值，这一定义对我们帮助不大。于是，我们别无选择，只能借助极限过程来表示该数，即将其表示为已知且易于计算的数列的极限。阿基米德早已在其穷竭法中使用了这一过程，该方法通过用边数不断增加的圆内接正多边形来逼近圆，使其拟合得越来越精确。如果我们用 <img class="inline-scan" src="../../scans/p0105/i017.png" alt="原书行内记号" width="181" height="79" style="width:2.109em;height:auto;vertical-align:-0.198em"> 表示内接于圆的正 <img class="inline-scan" src="../notation/p0105/m011.png" alt="原书行内记号" width="223" height="67" style="width:2.598em;height:auto;vertical-align:-0.273em">（<img class="inline-scan" src="../notation/p0105/m012.png" alt="原书行内记号" width="64" height="44" style="width:0.746em;height:auto;vertical-align:-0.028em"> 边的多边形）的面积，那么内接 <img class="inline-scan" src="../notation/p0105/m013.png" alt="原书行内记号" width="264" height="85" style="width:3.076em;height:auto;vertical-align:-0.284em"> 的面积由公式给出：<img class="inline-scan" src="../notation/p0105/expr-2ff71e8fb9aa7b.png" alt="原书行内公式" width="1112" height="90" style="width:12.955em;height:auto;vertical-align:-0.261em">（见图 <img class="inline-scan" src="../notation/p0105/expr-d5f01ac4c18b98.png" alt="原书行内公式" width="190" height="79" style="width:2.214em;height:auto;vertical-align:-0.156em">）。

[![原书图文，第 80 页](../../scans/p0105/b005.png)](../../scans/p0105/b005.png)

我们现在让 <img class="inline-scan" src="../../scans/p0105/i022.png" alt="原书行内记号" width="61" height="40" style="width:0.711em;height:auto;vertical-align:-0.012em"> 取值，不是取遍所有正整数的序列，而是取遍 <img class="inline-scan" src="../../scans/p0105/i023.png" alt="原书行内记号" width="60" height="74" style="width:0.699em;height:auto;vertical-align:-0.163em"> 的幂的序列，即 <img class="inline-scan" src="../../scans/p0105/i024.png" alt="原书行内记号" width="295" height="73" style="width:3.437em;height:auto;vertical-align:-0.140em">；换句话说，我们构造那些顶点由重复

<a id="page-106"></a>

## 第 81 页

[原始扫描页](../../scans/p0106.png)

圆周的二等分。从几何意义可以清楚地看出，<img class="inline-scan" src="../../scans/p0106/i001.png" alt="原书行内记号" width="100" height="84" style="width:1.165em;height:auto;vertical-align:-0.245em"> 构成一个递增且有界的数列，因此它们有一个极限，该极限即为圆的面积：

[![原书图文，第 81 页](../../scans/p0106/b001.png)](../../scans/p0106/b001.png)

<img class="inline-scan" src="../../scans/p0106/i002.png" alt="原书行内记号" width="50" height="37" style="width:0.583em;height:auto;vertical-align:0.000em"> 的这种作为极限的表示实际上构成了数值计算的基础；因为，从数值 <img class="inline-scan" src="../../scans/p0106/i003.png" alt="原书行内记号" width="256" height="79" style="width:2.983em;height:auto;vertical-align:-0.233em"> 出发，我们可以

[![原书图文，第 81 页](../../scans/p0106/b002.png)](../../scans/p0106/b002.png)

按顺序计算我们趋于 17 的项。任何一项 <img class="inline-scan" src="../notation/p0106/m001.png" alt="原书行内记号" width="101" height="81" style="width:1.177em;height:auto;vertical-align:-0.202em"> 对 <img class="inline-scan" src="../notation/p0106/m002.png" alt="原书行内记号" width="52" height="38" style="width:0.606em;height:auto;vertical-align:-0.004em"> 的近似精度，可通过作切于圆且平行于内接 <img class="inline-scan" src="../notation/p0106/m003.png" alt="原书行内记号" width="254" height="84" style="width:2.959em;height:auto;vertical-align:-0.273em"> 各边的直线来获得。这些直线构成一个外切多边形，该多边形与内接 <img class="inline-scan" src="../notation/p0106/m004.png" alt="原书行内记号" width="235" height="85" style="width:2.738em;height:auto;vertical-align:-0.284em"> 相似，且其尺寸比例为 <img class="inline-scan" src="../notation/p0106/m005.png" alt="原书行内记号" width="436" height="86" style="width:5.080em;height:auto;vertical-align:-0.249em">。因此，外接多边形的面积 <img class="inline-scan" src="../notation/p0106/m006.png" alt="原书行内记号" width="106" height="78" style="width:1.235em;height:auto;vertical-align:-0.214em"> 可由图 1.46 给出的比例求得。

由于外接多边形的面积大于圆的面积，我们有

[![原书图文，第 81 页](../../scans/p0106/b003.png)](../../scans/p0106/b003.png)

对于 <img class="inline-scan" src="../notation/p0106/m007.png" alt="原书行内记号" width="689" height="114" style="width:8.027em;height:auto;vertical-align:-0.273em">，因此我们得到估计

[![原书图文，第 81 页](../../scans/p0106/b004.png)](../../scans/p0106/b004.png)

这些是读者或多或少都已熟悉的课题。然而，我们要指出的是：通过用面积易于计算的直线形进行穷竭来计算面积，构成了积分概念的基础，该概念将在第 <img class="inline-scan" src="../../scans/p0106/i005.png" alt="原书行内记号" width="58" height="60" style="width:0.676em;height:auto;vertical-align:-0.012em"> 章中引入。对于 17 的实际数值计算，我们有更多更高效的方法，正如我们将在

[![原书图文，第 81 页](../../scans/p0106/b005.png)](../../scans/p0106/b005.png)

<a id="page-107"></a>

## 第 82 页

[原始扫描页](../../scans/p0107.png)

### 1.8 连续变量函数的极限概念 {#chapter-01-s8}

迄今为止，我们只考虑数列的极限，即自变量为 <img class="inline-scan" src="../../scans/p0107/i001.png" alt="原书行内记号" width="59" height="41" style="width:0.715em;height:auto;vertical-align:-0.024em"> 的函数的极限。然而，极限的概念也常常与一个函数 <img class="inline-scan" src="../../scans/p0107/i002.png" alt="原书行内记号" width="151" height="85" style="width:1.830em;height:auto;vertical-align:-0.279em"> 相联系，该函数在某个区间内对所有的 <img class="inline-scan" src="../notation/p0107/m001.png" alt="原书行内记号" width="43" height="40" style="width:0.521em;height:auto;vertical-align:0.008em"> 都有定义。

我们说，当 <img class="inline-scan" src="../notation/p0107/m003.png" alt="原书行内记号" width="43" height="41" style="width:0.521em;height:auto;vertical-align:0.020em"> 趋于 <img class="inline-scan" src="../../scans/p0107/i006.png" alt="原书行内记号" width="57" height="74" style="width:0.691em;height:auto;vertical-align:-0.170em"> 时，函数 <img class="inline-scan" src="../../scans/p0107/i004.png" alt="原书行内记号" width="149" height="77" style="width:1.806em;height:auto;vertical-align:-0.182em"> 的值趋于极限 <img class="inline-scan" src="../notation/p0107/m002.png" alt="原书行内记号" width="42" height="60" style="width:0.509em;height:auto;vertical-align:-0.246em">；或者用符号表示，

[![原书图文，第 82 页](../../scans/p0107/b001.png)](../../scans/p0107/b001.png)

如果 <img class="inline-scan" src="../notation/p0107/m004.png" alt="原书行内记号" width="152" height="81" style="width:1.842em;height:auto;vertical-align:-0.234em"> 与 <img class="inline-scan" src="../../scans/p0107/i008.png" alt="原书行内记号" width="41" height="58" style="width:0.497em;height:auto;vertical-align:-0.230em"> 的差任意小，且对于所有 <img class="inline-scan" src="../notation/p0107/m005.png" alt="原书行内记号" width="43" height="40" style="width:0.521em;height:auto;vertical-align:0.008em">，<img class="inline-scan" src="../notation/p0107/m006.png" alt="原书行内记号" width="367" height="79" style="width:4.448em;height:auto;vertical-align:-0.210em"> 有定义。

[![原书图文，第 82 页](../../scans/p0107/b002.png)](../../scans/p0107/b002.png)

并且它们足够接近 <img class="inline-scan" src="../notation/p0107/expr-5abed5e90675fd.png" alt="原书行内公式" width="85" height="75" style="width:1.030em;height:auto;vertical-align:-0.150em">。更精确地表述 <img class="inline-scan" src="../../scans/p0107/i010.png" alt="原书行内记号" width="276" height="84" style="width:3.345em;height:auto;vertical-align:-0.279em"> 的定义如下。

每当给定任意正数 <img class="inline-scan" src="../notation/p0107/m007.png" alt="原书行内记号" width="32" height="38" style="width:0.388em;height:auto;vertical-align:-0.017em">，我们总可以划出一个区间 <img class="inline-scan" src="../notation/p0107/expr-87623cdddb0bb1.png" alt="原书行内公式" width="412" height="80" style="width:4.994em;height:auto;vertical-align:-0.223em">，使得对于任何既属于 <img class="inline-scan" src="../notation/p0107/expr-f08165702c5f65.png" alt="原书行内公式" width="59" height="86" style="width:0.715em;height:auto;vertical-align:-0.259em"> 的定义域又属于该区间的所有 <img class="inline-scan" src="../notation/p0107/expr-1ef89cb1e12203.png" alt="原书行内公式" width="43" height="41" style="width:0.521em;height:auto;vertical-align:0.019em">，不等式 <img class="inline-scan" src="../notation/p0107/expr-434f8471cb43c4.png" alt="原书行内公式" width="536" height="85" style="width:6.497em;height:auto;vertical-align:-0.247em"> 均成立，此时 <img class="inline-scan" src="../notation/p0107/m008.png" alt="原书行内记号" width="459" height="86" style="width:5.564em;height:auto;vertical-align:-0.259em">。

[![原书图文，第 82 页](../../scans/p0107/b003.png)](../../scans/p0107/b003.png)

函数极限的概念与连续性概念之间存在着密切的联系。如果 <img class="inline-scan" src="../../scans/p0107/i012.png" alt="原书行内记号" width="35" height="71" style="width:0.422em;height:auto;vertical-align:-0.133em"> 属于 <img class="inline-scan" src="../../scans/p0107/i013.png" alt="原书行内记号" width="61" height="77" style="width:0.736em;height:auto;vertical-align:-0.205em"> 的定义域，即如果 <img class="inline-scan" src="../notation/p0107/m009.png" alt="原书行内记号" width="151" height="80" style="width:1.823em;height:auto;vertical-align:-0.222em"> 有定义，那么 <img class="inline-scan" src="../notation/p0107/m010.png" alt="原书行内记号" width="271" height="79" style="width:3.285em;height:auto;vertical-align:-0.235em">，如果它存在的话，其值必须是 <img class="inline-scan" src="../notation/p0107/m011.png" alt="原书行内记号" width="171" height="81" style="width:2.073em;height:auto;vertical-align:-0.235em">。

[![原书图文，第 82 页](../../scans/p0107/b004.png)](../../scans/p0107/b004.png)

确实，定义 <a class="formula-context" data-focus="0.30812,0.14344,0.50454,0.23845" href="../../scans/p0107/b004.png" aria-label="在原书图中定位此式">见原式</a> 特别蕴含：对每一个正数 <img class="inline-scan" src="../notation/p0107/expr-1bb2bff228c06a.png" alt="原书行内公式" width="31" height="35" style="width:0.376em;height:auto;vertical-align:0.007em">，都有 <a class="formula-context" data-focus="0.78469,0.14344,0.98704,0.23845" href="../../scans/p0107/b004.png" aria-label="在原书图中定位此式">见原式</a> 成立，从而推出 <a class="formula-context" data-focus="0.41655,0.28548,0.54300,0.38049" href="../../scans/p0107/b004.png" aria-label="在原书图中定位此式">见原式</a>。现在，比较极限与连续的定义，我们看到关系式 <img class="inline-scan" src="../notation/p0107/m012.png" alt="原书行内记号" width="548" height="81" style="width:6.642em;height:auto;vertical-align:-0.222em"> 仅表达了函数在点 <img class="inline-scan" src="../notation/p0107/m013.png" alt="原书行内记号" width="263" height="85" style="width:3.188em;height:auto;vertical-align:-0.283em"> 处的连续性。因此，在<img class="inline-scan" src="../notation/p0107/m015.png" alt="原书行内记号" width="278" height="80" style="width:3.370em;height:auto;vertical-align:-0.235em">存在的定义域内，<img class="inline-scan" src="../notation/p0107/m014.png" alt="原书行内记号" width="39" height="71" style="width:0.473em;height:auto;vertical-align:-0.113em">仅仅意味着<img class="inline-scan" src="../notation/p0107/m016.png" alt="原书行内记号" width="57" height="79" style="width:0.691em;height:auto;vertical-align:-0.211em">在<img class="inline-scan" src="../notation/p0107/m017.png" alt="原书行内记号" width="159" height="72" style="width:1.921em;height:auto;vertical-align:-0.138em">处连续。更一般地，如果<img class="inline-scan" src="../notation/p0107/m018.png" alt="原书行内记号" width="151" height="79" style="width:1.825em;height:auto;vertical-align:-0.222em">在<img class="inline-scan" src="../notation/p0107/m019.png" alt="原书行内记号" width="38" height="72" style="width:0.459em;height:auto;vertical-align:-0.126em">处未定义，但<img class="inline-scan" src="../notation/p0107/m020.png" alt="原书行内记号" width="281" height="80" style="width:3.396em;height:auto;vertical-align:-0.198em">存在且其值为<img class="inline-scan" src="../notation/p0107/m021.png" alt="原书行内记号" width="63" height="59" style="width:0.764em;height:auto;vertical-align:-0.234em">，那么我们可以将<img class="inline-scan" src="../notation/p0107/m022.png" alt="原书行内记号" width="218" height="84" style="width:2.642em;height:auto;vertical-align:-0.271em">赋值为<img class="inline-scan" src="../notation/p0107/m023.png" alt="原书行内记号" width="38" height="72" style="width:0.461em;height:auto;vertical-align:-0.101em">，<img class="inline-scan" src="../notation/p0107/m024.png" alt="原书行内记号" width="44" height="60" style="width:0.533em;height:auto;vertical-align:-0.210em">，从而完成的函数<img class="inline-scan" src="../notation/p0107/m025.png" alt="原书行内记号" width="144" height="71" style="width:1.745em;height:auto;vertical-align:-0.102em">将是连续的（可去间断点）。

[![原书图文，第 82 页](../../scans/p0107/b005.png)](../../scans/p0107/b005.png)

奇点。参见 [第 35 页](chapter-01.md#page-60)。<img class="inline-scan" src="../../scans/p0107/i017.png" alt="原书行内记号" width="38" height="37" style="width:0.461em;height:auto;vertical-align:-0.012em"> 函数的极限也可以用序列的极限来完全描述。该陈述

[![原书图文，第 82 页](../../scans/p0107/b006.png)](../../scans/p0107/b006.png)

这意味着对于每一个趋于 <img class="inline-scan" src="../notation/p0107/m029.png" alt="原书行内记号" width="34" height="62" style="width:0.412em;height:auto;vertical-align:-0.102em"> 的序列 <img class="inline-scan" src="../notation/p0107/m028.png" alt="原书行内记号" width="74" height="54" style="width:0.897em;height:auto;vertical-align:-0.211em">（当然，假设 <img class="inline-scan" src="../notation/p0107/m030.png" alt="原书行内记号" width="74" height="54" style="width:0.897em;height:auto;vertical-align:-0.175em"> 属于 <a class="formula-context" data-focus="0.33429,0.44651,0.36591,0.61487" href="../../scans/p0107/b007.png" aria-label="在原书图中定位此式">见原式</a> 的定义域），如果 <a class="formula-context" data-focus="0.47313,0.44651,0.63357,0.61487" href="../../scans/p0107/b007.png" aria-label="在原书图中定位此式">见原式</a> 且如果 <a class="formula-context" data-focus="0.72573,0.44651,0.86685,0.61487" href="../../scans/p0107/b007.png" aria-label="在原书图中定位此式">见原式</a>，那么 <img class="inline-scan" src="../notation/p0107/expr-cd47fcca828903.png" alt="原书行内公式" width="143" height="81" style="width:1.733em;height:auto;vertical-align:-0.271em">。

[![原书图文，第 82 页](../../scans/p0107/b007.png)](../../scans/p0107/b007.png)

这里假设在任意接近 <img class="inline-scan" src="../notation/p0107/expr-1d66a134e1c20c.png" alt="原书行内公式" width="33" height="62" style="width:0.414em;height:auto;vertical-align:-0.104em"> 的点处，<img class="inline-scan" src="../notation/p0107/expr-95b07a94bd4de9.png" alt="原书行内公式" width="49" height="75" style="width:0.614em;height:auto;vertical-align:-0.267em"> 均有定义。

<a id="page-108"></a>

## 第 83 页

[原始扫描页](../../scans/p0108.png)

只要 x 充分接近 ξ，函数值就任意接近 η。只要 n 足够大，xₙ 就充分接近 ξ，所以 lim<sub>n→∞</sub> f(xₙ) = η。反过来，若

[![原书图文，第 83 页](../../scans/p0108/b001.png)](../../scans/p0108/b001.png)

每当 xₙ → ξ 就有 lim<sub>n→∞</sub> f(xₙ) = η，那么必有 lim<sub>x→ξ</sub> f(x) = η。否则存在一个正数 ε，使得对某些任意接近 ξ 的 x 都有 |f(x) − η| ≥ ε。于是就存在一个收敛于 ξ 的数列 xₙ，使 |f(xₙ) − η| ≥ ε 成立，从而 lim<sub>n→∞</sub> f(xₙ) 不可能等于 η。因此，函数 f(x) 在点 ξ 处连续可推出 lim<sub>n→∞</sub> f(xₙ) = f(ξ)，

[![原书图文，第 83 页](../../scans/p0108/b002.png)](../../scans/p0108/b002.png)

对于定义域中每一个收敛于 <img class="inline-scan" src="../../scans/p0108/i006.png" alt="原书行内记号" width="71" height="51" style="width:0.869em;height:auto;vertical-align:-0.159em"> 的序列。更一般地，对于在区间上连续的函数，关系

[![原书图文，第 83 页](../../scans/p0108/b003.png)](../../scans/p0108/b003.png)

对定义域中任何收敛于区间内某点的序列均有效。我们看到，对于连续函数，极限符号可以与函数符号互换（或者说，可以“交换”）。

函数和、积、商的极限可按与数列相同的法则求得（参见 [第 71 页](chapter-01.md#page-96)）。若 <a class="formula-context" data-focus="0.73985,0.00022,0.91890,0.12365" href="../../scans/p0108/b004.png" aria-label="在原书图中定位此式">见原式</a> 与 <img class="inline-scan" src="../notation/p0108/m015.png" alt="原书行内记号" width="372" height="86" style="width:4.555em;height:auto;vertical-align:-0.249em"> 存在，则

[![原书图文，第 83 页](../../scans/p0108/b004.png)](../../scans/p0108/b004.png)

并且对于'<img class="inline-scan" src="../notation/p0108/m016.png" alt="原书行内记号" width="138" height="71" style="width:1.671em;height:auto;vertical-align:-0.102em">同样，证明与数列的证明相同。（这些规则也可通过将函数极限写为数列极限，从数列的规则中得出。）因此，当 x 属于函数 <img class="inline-scan" src="../notation/p0108/m017.png" alt="原书行内记号" width="57" height="82" style="width:0.720em;height:auto;vertical-align:-0.270em"> 和 <img class="inline-scan" src="../notation/p0108/m018.png" alt="原书行内记号" width="67" height="65" style="width:0.846em;height:auto;vertical-align:-0.308em"> 的定义域时，<img class="inline-scan" src="../notation/p0108/m019.png" alt="原书行内记号" width="83" height="80" style="width:1.048em;height:auto;vertical-align:-0.245em"> 两个在点 <img class="inline-scan" src="../../scans/p0108/i012.png" alt="原书行内记号" width="39" height="41" style="width:0.490em;height:auto;vertical-align:-0.013em"> 连续的函数 <img class="inline-scan" src="../notation/p0108/m020.png" alt="原书行内记号" width="153" height="81" style="width:1.933em;height:auto;vertical-align:-0.258em"> 和 <img class="inline-scan" src="../notation/p0108/m021.png" alt="原书行内记号" width="143" height="86" style="width:1.806em;height:auto;vertical-align:-0.321em"> 的和、积与商（对于商，需假设 <img class="inline-scan" src="../../scans/p0108/i013.png" alt="原书行内记号" width="353" height="83" style="width:4.322em;height:auto;vertical-align:-0.294em">）也是连续的。对于微分学，ξ 不属于 f 的定义域这种情形将特别重要。作为第一个例子，我们考虑关系

[![原书图文，第 83 页](../../scans/p0108/b005.png)](../../scans/p0108/b005.png)

其中 n 是正整数。当然，函数 f(x) = (xⁿ − ξⁿ)/(x − ξ) 只在 x ≠ ξ 时有定义。但对于 x ≠ ξ，下述代数恒等式成立。

[![原书图文，第 83 页](../../scans/p0108/b006.png)](../../scans/p0108/b006.png)

<a id="page-109"></a>

## 第 84 页

[原始扫描页](../../scans/p0109.png)

它是作为几何级数求和公式的推论而成立的。为了求出极限，我们只需令 <img class="inline-scan" src="../../scans/p0109/i001.png" alt="原书行内记号" width="41" height="40" style="width:0.478em;height:auto;vertical-align:0.000em"> 趋于 <img class="inline-scan" src="../../scans/p0109/i002.png" alt="原书行内记号" width="37" height="70" style="width:0.431em;height:auto;vertical-align:-0.117em">，并利用和的极限规则来求右边项的极限，以及

[![原书图文，第 84 页](../../scans/p0109/b001.png)](../../scans/p0109/b001.png)

不那么显而易见的是公式

[![原书图文，第 84 页](../../scans/p0109/b002.png)](../../scans/p0109/b002.png)

（当然，角度 <img class="inline-scan" src="../../scans/p0109/i003.png" alt="原书行内记号" width="43" height="39" style="width:0.501em;height:auto;vertical-align:0.012em"> 以“弧度”为单位度量，如下所述）

[![原书图文，第 84 页](../../scans/p0109/b003.png)](../../scans/p0109/b003.png)

在 [第 50 页](chapter-01.md#page-75) 页，商 <img class="inline-scan" src="../notation/p0109/m002.png" alt="原书行内记号" width="285" height="86" style="width:3.320em;height:auto;vertical-align:-0.248em"> 仅在 <img class="inline-scan" src="../notation/p0109/m003.png" alt="原书行内记号" width="228" height="71" style="width:2.656em;height:auto;vertical-align:-0.132em"> 时有定义，见图 1.47。

但是，如果我们为 <img class="inline-scan" src="../notation/p0109/m005.png" alt="原书行内记号" width="209" height="63" style="width:2.435em;height:auto;vertical-align:-0.040em"> 定义 <img class="inline-scan" src="../notation/p0109/m004.png" alt="原书行内记号" width="441" height="86" style="width:5.138em;height:auto;vertical-align:-0.249em">，则完成该商为一个在 <img class="inline-scan" src="../../scans/p0109/i005.png" alt="原书行内记号" width="226" height="62" style="width:2.633em;height:auto;vertical-align:-0.023em"> 处也连续的函数。关于极限公式的证明，此处诉诸于几何论证。

由图 <img class="inline-scan" src="../notation/p0109/m006.png" alt="原书行内记号" width="136" height="65" style="width:1.584em;height:auto;vertical-align:-0.039em"> 可知，通过比较三角形 <img class="inline-scan" src="../notation/p0109/m007.png" alt="原书行内记号" width="179" height="64" style="width:2.085em;height:auto;vertical-align:-0.039em">、三角形 <img class="inline-scan" src="../notation/p0109/expr-cdc0b4cb513cff.png" alt="原书行内公式" width="184" height="62" style="width:2.144em;height:auto;vertical-align:-0.028em"> 以及单位圆的扇形 <img class="inline-scan" src="../notation/p0109/expr-f534d6d8a5458b.png" alt="原书行内公式" width="203" height="65" style="width:2.365em;height:auto;vertical-align:-0.028em"> 的面积，可以得出：若 <img class="inline-scan" src="../notation/p0109/expr-e8a86efce2fe3c.png" alt="原书行内公式" width="451" height="85" style="width:5.254em;height:auto;vertical-align:-0.238em">，则

[![原书图文，第 84 页](../../scans/p0109/b004.png)](../../scans/p0109/b004.png)

由此可知，若 <a class="formula-context" data-focus="0.39322,0.44523,0.59391,0.60035" href="../../scans/p0109/b004.png" aria-label="在原书图中定位此式">见原式</a>因此，商 <img class="inline-scan" src="../../scans/p0109/i010.png" alt="原书行内记号" width="286" height="82" style="width:3.332em;height:auto;vertical-align:-0.210em"> 介于数 <img class="inline-scan" src="../notation/p0109/m008.png" alt="原书行内记号" width="25" height="62" style="width:0.291em;height:auto;vertical-align:-0.028em"> 与 <img class="inline-scan" src="../notation/p0109/m009.png" alt="原书行内记号" width="196" height="45" style="width:2.284em;height:auto;vertical-align:-0.040em"> 之间。我们知道，当 <img class="inline-scan" src="../notation/p0109/m011.png" alt="原书行内记号" width="229" height="75" style="width:2.668em;height:auto;vertical-align:-0.168em"> 趋于零时，<img class="inline-scan" src="../../scans/p0109/i012.png" alt="原书行内记号" width="176" height="45" style="width:2.050em;height:auto;vertical-align:-0.012em"> 趋于 <img class="inline-scan" src="../notation/p0109/m010.png" alt="原书行内记号" width="26" height="62" style="width:0.303em;height:auto;vertical-align:-0.005em">；由此可知，只要 <img class="inline-scan" src="../notation/p0109/m013.png" alt="原书行内记号" width="23" height="33" style="width:0.321em;height:auto;vertical-align:0.288em"> 充分小，商 <img class="inline-scan" src="../notation/p0109/m012.png" alt="原书行内记号" width="288" height="84" style="width:3.355em;height:auto;vertical-align:-0.203em"> 与 <img class="inline-scan" src="../../scans/p0109/i015.png" alt="原书行内记号" width="51" height="74" style="width:0.594em;height:auto;vertical-align:-0.151em"> 的差可以任意小。当然，我们也可以一开始就将角 <img class="inline-scan" src="../notation/p0109/m014.png" alt="原书行内记号" width="39" height="34" style="width:0.544em;height:auto;vertical-align:0.023em"> 定义为两倍面积。

[![原书图文，第 84 页](../../scans/p0109/b005.png)](../../scans/p0109/b005.png)

<a id="page-110"></a>

## 第 85 页

[原始扫描页](../../scans/p0110.png)

<img class="inline-scan" src="../../scans/p0110/i001.png" alt="原书行内记号" width="43" height="39" style="width:0.521em;height:auto;vertical-align:0.036em"> 接近 <img class="inline-scan" src="../../scans/p0110/i002.png" alt="原书行内记号" width="59" height="61" style="width:0.715em;height:auto;vertical-align:-0.012em">。这正是所要证明的方程的含义。

由刚刚证明的结果可知，

[![原书图文，第 85 页](../../scans/p0110/b001.png)](../../scans/p0110/b001.png)

并且

[![原书图文，第 85 页](../../scans/p0110/b002.png)](../../scans/p0110/b002.png)

这一结论由适用于 <img class="inline-scan" src="../../scans/p0110/i003.png" alt="原书行内记号" width="517" height="83" style="width:6.267em;height:auto;vertical-align:-0.206em"> 的公式得出。

[![原书图文，第 85 页](../../scans/p0110/b003.png)](../../scans/p0110/b003.png)

对于 <img class="inline-scan" src="../notation/p0110/m001.png" alt="原书行内记号" width="208" height="63" style="width:2.521em;height:auto;vertical-align:-0.028em">，右端的第一因子趋于 <img class="inline-scan" src="../../scans/p0110/i005.png" alt="原书行内记号" width="54" height="74" style="width:0.655em;height:auto;vertical-align:-0.170em">，第二个趋于 <img class="inline-scan" src="../../scans/p0110/i006.png" alt="原书行内记号" width="58" height="79" style="width:0.703em;height:auto;vertical-align:-0.255em">，第三个趋于 <img class="inline-scan" src="../../scans/p0110/i007.png" alt="原书行内记号" width="69" height="72" style="width:0.836em;height:auto;vertical-align:-0.133em">，因此乘积趋于 <img class="inline-scan" src="../../scans/p0110/i008.png" alt="原书行内记号" width="60" height="73" style="width:0.727em;height:auto;vertical-align:-0.158em">，正如所述。

将同一公式除以 <img class="inline-scan" src="../../scans/p0110/i009.png" alt="原书行内记号" width="61" height="53" style="width:0.739em;height:auto;vertical-align:-0.158em">，我们得到

[![原书图文，第 85 页](../../scans/p0110/b004.png)](../../scans/p0110/b004.png)

由此

[![原书图文，第 85 页](../../scans/p0110/b005.png)](../../scans/p0110/b005.png)

<img class="inline-scan" src="../notation/p0110/m002.png" alt="原书行内记号" width="279" height="47" style="width:3.441em;height:auto;vertical-align:-0.042em"> 的极限。最后我们要指出，同样可以考察连续变量 <img class="inline-scan" src="../../scans/p0110/i010.png" alt="原书行内记号" width="42" height="39" style="width:0.509em;height:auto;vertical-align:0.012em"> 趋于无穷大的极限过程。例如，方程的意义为

[![原书图文，第 85 页](../../scans/p0110/b006.png)](../../scans/p0110/b006.png)

这是显然的。它表明，只要 <img class="inline-scan" src="../../scans/p0110/i011.png" alt="原书行内记号" width="41" height="39" style="width:0.497em;height:auto;vertical-align:0.024em"> 足够大，左边的函数就与 1 任意接近。这类求和、积与商的极限形成的法则与之前相同。<img class="inline-scan" src="../../scans/p0110/i012.png" alt="原书行内记号" width="33" height="37" style="width:0.400em;height:auto;vertical-align:0.400em"> 还有一个在计算极限时常有用的结果，即复合函数求极限的法则。复合 <img class="inline-scan" src="../notation/p0110/m003.png" alt="原书行内记号" width="538" height="87" style="width:6.521em;height:auto;vertical-align:-0.296em"> 定义于那些 <img class="inline-scan" src="../notation/p0110/m004.png" alt="原书行内记号" width="33" height="41" style="width:0.400em;height:auto;vertical-align:0.007em"> 的

[![原书图文，第 85 页](../../scans/p0110/b007.png)](../../scans/p0110/b007.png)

<img class="inline-scan" src="../notation/p0110/m005.png" alt="原书行内记号" width="295" height="85" style="width:3.576em;height:auto;vertical-align:-0.259em"> 属于 <img class="inline-scan" src="../notation/p0110/m006.png" alt="原书行内记号" width="249" height="81" style="width:3.018em;height:auto;vertical-align:-0.222em"> 的域。<img class="inline-scan" src="../notation/p0110/m007.png" alt="原书行内记号" width="439" height="88" style="width:5.321em;height:auto;vertical-align:-0.283em"> 可以是连续变量的函数或整数变量的函数，但 <img class="inline-scan" src="../../scans/p0110/i016.png" alt="原书行内记号" width="152" height="85" style="width:1.842em;height:auto;vertical-align:-0.279em"> 必须是连续变量的函数。

<a id="page-111"></a>

## 第 86 页

[原始扫描页](../../scans/p0111.png)

如果 <img class="inline-scan" src="../notation/p0111/m001.png" alt="原书行内记号" width="435" height="86" style="width:5.220em;height:auto;vertical-align:-0.293em">，且 <img class="inline-scan" src="../notation/p0111/m002.png" alt="原书行内记号" width="38" height="73" style="width:0.456em;height:auto;vertical-align:-0.137em"> 位于定义域的一个开区间内，

[![原书图文，第 86 页](../../scans/p0111/b001.png)](../../scans/p0111/b001.png)

若 <img class="inline-scan" src="../notation/p0111/m003.png" alt="原书行内记号" width="471" height="84" style="width:5.652em;height:auto;vertical-align:-0.245em"> 成立，则 <img class="inline-scan" src="../notation/p0111/m004.png" alt="原书行内记号" width="557" height="86" style="width:6.684em;height:auto;vertical-align:-0.281em"> 亦成立。由此推论可知，连续函数的复合函数仍为连续函数（如 [第 55 页](chapter-01.md#page-80)）。 页所述）。从事实可知，该结果是显然的：通过取 <img class="inline-scan" src="../notation/p0111/m007.png" alt="原书行内记号" width="43" height="40" style="width:0.516em;height:auto;vertical-align:0.032em"> 充分接近 <img class="inline-scan" src="../notation/p0111/m008.png" alt="原书行内记号" width="39" height="72" style="width:0.468em;height:auto;vertical-align:-0.124em">，我们可以使 <img class="inline-scan" src="../notation/p0111/m005.png" alt="原书行内记号" width="152" height="81" style="width:1.824em;height:auto;vertical-align:-0.232em"> 任意接近 <img class="inline-scan" src="../notation/p0111/m006.png" alt="原书行内记号" width="43" height="60" style="width:0.516em;height:auto;vertical-align:-0.232em">；而为了使 <img class="inline-scan" src="../notation/p0111/m009.png" alt="原书行内记号" width="293" height="85" style="width:3.516em;height:auto;vertical-align:-0.280em"> 足够接近 <img class="inline-scan" src="../../scans/p0111/i007.png" alt="原书行内记号" width="38" height="70" style="width:0.456em;height:auto;vertical-align:-0.108em">，我们只需取 <img class="inline-scan" src="../../scans/p0111/i008.png" alt="原书行内记号" width="33" height="40" style="width:0.396em;height:auto;vertical-align:0.012em"> 充分接近 <img class="inline-scan" src="../../scans/p0111/i009.png" alt="原书行内记号" width="54" height="78" style="width:0.648em;height:auto;vertical-align:-0.180em">。稍作修改后，同样的陈述在任一变量允许趋于无穷大时依然适用。

a. 关于初等函数的几点说明

到目前为止，我们一直默认初等函数是连续的。这一事实很容易证明。首先，函数 f(x) = x 是连续的，因而 x² = x · x 作为两个连续函数的乘积也是连续的。同理，x 的各次正整幂也都是连续的。于是，每个多项式作为连续函数之和都是连续的。每个有理函数是两个连续函数的商，因此在分母不为零的每个区间上也是连续的。

函数 <img class="inline-scan" src="../../scans/p0111/i018.png" alt="原书行内记号" width="76" height="54" style="width:0.912em;height:auto;vertical-align:0.012em"> 在 <img class="inline-scan" src="../../scans/p0111/i019.png" alt="原书行内记号" width="225" height="74" style="width:2.700em;height:auto;vertical-align:-0.180em"> 处连续且单调因此，<img class="inline-scan" src="../../scans/p0111/i020.png" alt="原书行内记号" width="113" height="63" style="width:1.356em;height:auto;vertical-align:-0.024em">次根作为<img class="inline-scan" src="../../scans/p0111/i021.png" alt="原书行内记号" width="112" height="63" style="width:1.344em;height:auto;vertical-align:-0.012em">次幂的逆函数，是连续的。由此事实，不难得出结论：有理函数的 <img class="inline-scan" src="../../scans/p0111/i022.png" alt="原书行内记号" width="112" height="63" style="width:1.344em;height:auto;vertical-align:-0.024em"> 次根是连续的（分母为零处除外）。

利用上述概念，现在即可证明三角函数的连续性。然而，此处略去讨论，因为在第 <img class="inline-scan" src="../../scans/p0111/i023.png" alt="原书行内记号" width="362" height="86" style="width:4.344em;height:auto;vertical-align:-0.288em"> 章中，将看到所有这些函数的连续性仅仅是由于它们的

[![原书图文，第 86 页](../../scans/p0111/b002.png)](../../scans/p0111/b002.png)

这里只就指数函数 <img class="inline-scan" src="../../scans/p0111/i024.png" alt="原书行内记号" width="86" height="64" style="width:1.032em;height:auto;vertical-align:-0.156em">、一般幂函数 <img class="inline-scan" src="../../scans/p0111/i025.png" alt="原书行内记号" width="88" height="60" style="width:1.056em;height:auto;vertical-align:-0.144em"> 和对数函数的定义及连续性说几点。和第 <img class="inline-scan" src="../notation/p0111/m010.png" alt="原书行内记号" width="345" height="83" style="width:4.140em;height:auto;vertical-align:-0.317em"> 节一样，假设 <img class="inline-scan" src="../notation/p0111/m011.png" alt="原书行内记号" width="40" height="40" style="width:0.480em;height:auto;vertical-align:-0.041em"> 为正数，例如大于

[![原书图文，第 86 页](../../scans/p0111/b003.png)](../../scans/p0111/b003.png)

大于一个，且 <img class="inline-scan" src="../notation/p0111/expr-42c1d0e77da114.png" alt="原书行内公式" width="243" height="84" style="width:2.916em;height:auto;vertical-align:-0.316em"> 为正有理数 <img class="inline-scan" src="../notation/p0111/expr-fbc5f6eb156b09.png" alt="原书行内公式" width="69" height="81" style="width:0.828em;height:auto;vertical-align:-0.280em"> 与 <img class="inline-scan" src="../notation/p0111/expr-9b25af40159d9c.png" alt="原书行内公式" width="41" height="62" style="width:0.492em;height:auto;vertical-align:-0.292em"> 为整数）；

那么 <img class="inline-scan" src="../notation/p0111/m012.png" alt="原书行内记号" width="303" height="68" style="width:3.636em;height:auto;vertical-align:-0.041em"> 是正数，其 <img class="inline-scan" src="../../scans/p0111/i028.png" alt="原书行内记号" width="105" height="81" style="width:1.260em;height:auto;vertical-align:-0.288em"> 次幂为 <img class="inline-scan" src="../notation/p0111/m013.png" alt="原书行内记号" width="91" height="57" style="width:1.092em;height:auto;vertical-align:-0.017em">。若 <img class="inline-scan" src="../notation/p0111/m014.png" alt="原书行内记号" width="38" height="37" style="width:0.456em;height:auto;vertical-align:0.043em"> 为任意无理数，且 <img class="inline-scan" src="../notation/p0111/m015.png" alt="原书行内记号" width="206" height="56" style="width:2.472em;height:auto;vertical-align:-0.233em"> 满足 <img class="inline-scan" src="../notation/p0111/m016.png" alt="原书行内记号" width="81" height="53" style="width:0.972em;height:auto;vertical-align:-0.197em">，则 <img class="inline-scan" src="../notation/p0111/m017.png" alt="原书行内记号" width="97" height="15" style="width:1.164em;height:auto;vertical-align:-0.029em"> 为趋于 <img class="inline-scan" src="../notation/p0111/m018.png" alt="原书行内记号" width="57" height="51" style="width:0.684em;height:auto;vertical-align:-0.173em"> 的有理数数列；我们断言 <img class="inline-scan" src="../notation/p0111/m019.png" alt="原书行内记号" width="228" height="59" style="width:2.736em;height:auto;vertical-align:-0.017em"> 存在；随后称此极限为 <img class="inline-scan" src="../notation/p0111/m020.png" alt="原书行内记号" width="86" height="52" style="width:1.032em;height:auto;vertical-align:-0.005em">。

[![原书图文，第 86 页](../../scans/p0111/b004.png)](../../scans/p0111/b004.png)

为了用柯西判别法证明该极限的存在，我们只需证明：当 n 和 <img class="inline-scan" src="../notation/p0111/m023.png" alt="原书行内记号" width="60" height="40" style="width:0.720em;height:auto;vertical-align:-0.005em"> 充分大时，<img class="inline-scan" src="../notation/p0111/m021.png" alt="原书行内记号" width="195" height="70" style="width:2.340em;height:auto;vertical-align:-0.173em"> 与 <img class="inline-scan" src="../notation/p0111/m022.png" alt="原书行内记号" width="9" height="71" style="width:0.108em;height:auto;vertical-align:-0.173em"> 的乘积任意小。我们假设，例如，<img class="inline-scan" src="../notation/p0111/m024.png" alt="原书行内记号" width="276" height="64" style="width:3.312em;height:auto;vertical-align:-0.184em"> 成立，或者 <img class="inline-scan" src="../notation/p0111/m025.png" alt="原书行内记号" width="431" height="73" style="width:5.172em;height:auto;vertical-align:-0.172em"> 成立，其中

[![原书图文，第 86 页](../../scans/p0111/b005.png)](../../scans/p0111/b005.png)

<a id="page-112"></a>

## 第 87 页

[原始扫描页](../../scans/p0112.png)

由于 <img class="inline-scan" src="../notation/p0112/m001.png" alt="原书行内记号" width="80" height="54" style="width:0.980em;height:auto;vertical-align:-0.200em"> 收敛于 <img class="inline-scan" src="../notation/p0112/m002.png" alt="原书行内记号" width="58" height="52" style="width:0.710em;height:auto;vertical-align:-0.188em">，故它们有界，因而臂也有界；因此只需证明

[![原书图文，第 87 页](../../scans/p0112/b001.png)](../../scans/p0112/b001.png)

当 n 和 <img class="inline-scan" src="../notation/p0112/m003.png" alt="原书行内记号" width="60" height="40" style="width:0.735em;height:auto;vertical-align:-0.017em"> 的值足够大时，它任意小。然而，有理数 <img class="inline-scan" src="../notation/p0112/m004.png" alt="原书行内记号" width="35" height="55" style="width:0.429em;height:auto;vertical-align:0.020em"> 确实可以变得任意小，只要 n 和 <img class="inline-scan" src="../notation/p0112/m005.png" alt="原书行内记号" width="66" height="40" style="width:0.808em;height:auto;vertical-align:-0.028em"> 的值足够大。因此，如果 <img class="inline-scan" src="../../scans/p0112/i011.png" alt="原书行内记号" width="23" height="56" style="width:0.282em;height:auto;vertical-align:-0.012em"> 是任意大的正整数，那么 <img class="inline-scan" src="../notation/p0112/m006.png" alt="原书行内记号" width="239" height="76" style="width:2.927em;height:auto;vertical-align:-0.201em">、<img class="inline-scan" src="../notation/p0112/m007.png" alt="原书行内记号" width="59" height="40" style="width:0.722em;height:auto;vertical-align:-0.017em"> 就足够大。现在这些关系

[![原书图文，第 87 页](../../scans/p0112/b002.png)](../../scans/p0112/b002.png)

由于 <img class="inline-scan" src="../notation/p0112/m008.png" alt="原书行内记号" width="108" height="66" style="width:1.322em;height:auto;vertical-align:-0.028em"> 当 <img class="inline-scan" src="../notation/p0112/m009.png" alt="原书行内记号" width="24" height="59" style="width:0.294em;height:auto;vertical-align:-0.041em"> 趋于无穷大时趋于 1 <img class="inline-scan" src="../notation/p0112/m010.png" alt="原书行内记号" width="338" height="83" style="width:4.139em;height:auto;vertical-align:-0.298em">，我们的断言便立即成立。

可以证明，如此延拓的函数 <img class="inline-scan" src="../../scans/p0112/i013.png" alt="原书行内记号" width="69" height="54" style="width:0.845em;height:auto;vertical-align:-0.024em"> 在整个实轴上处处连续，并且它是单调的。

对于 <img class="inline-scan" src="../notation/p0112/m011.png" alt="原书行内记号" width="50" height="37" style="width:0.612em;height:auto;vertical-align:0.032em"> 的负值，该函数自然由方程定义

[![原书图文，第 87 页](../../scans/p0112/b003.png)](../../scans/p0112/b003.png)

当 <img class="inline-scan" src="../notation/p0112/m012.png" alt="原书行内记号" width="42" height="37" style="width:0.514em;height:auto;vertical-align:0.021em"> 从 <img class="inline-scan" src="../notation/p0112/m013.png" alt="原书行内记号" width="130" height="36" style="width:1.592em;height:auto;vertical-align:0.045em"> 变化到 <img class="inline-scan" src="../notation/p0112/m014.png" alt="原书行内记号" width="260" height="64" style="width:3.184em;height:auto;vertical-align:-0.188em"> 时，它取零与 <img class="inline-scan" src="../notation/p0112/m015.png" alt="原书行内记号" width="155" height="55" style="width:1.898em;height:auto;vertical-align:-0.090em"> 之间的所有值。因此，它拥有一个连续且单调的逆函数，我们称之为以 <img class="inline-scan" src="../../scans/p0112/i014.png" alt="原书行内记号" width="56" height="37" style="width:0.686em;height:auto;vertical-align:-0.012em"> 为底的对数。同样地，我们可以证明一般幂 <img class="inline-scan" src="../../scans/p0112/i015.png" alt="原书行内记号" width="67" height="44" style="width:0.820em;height:auto;vertical-align:0.024em"> 是 <img class="inline-scan" src="../notation/p0112/m016.png" alt="原书行内记号" width="59" height="52" style="width:0.722em;height:auto;vertical-align:-0.176em"> 的连续函数，其中 <img class="inline-scan" src="../notation/p0112/m017.png" alt="原书行内记号" width="38" height="36" style="width:0.465em;height:auto;vertical-align:-0.005em"> 是任意固定的有理数或无理数，而 <img class="inline-scan" src="../../scans/p0112/i017.png" alt="原书行内记号" width="40" height="35" style="width:0.490em;height:auto;vertical-align:0.037em"> 在区间 <img class="inline-scan" src="../../scans/p0112/i018.png" alt="原书行内记号" width="397" height="68" style="width:4.861em;height:auto;vertical-align:-0.171em"> 上变化，并且是

[![原书图文，第 87 页](../../scans/p0112/b004.png)](../../scans/p0112/b004.png)

若 <img class="inline-scan" src="../notation/p0112/expr-fd20746d8635d0.png" alt="原书行内公式" width="202" height="61" style="width:2.473em;height:auto;vertical-align:-0.091em">，则称其为单调的。此处对指数函数、对数及幂函数 <img class="inline-scan" src="../../scans/p0112/i023.png" alt="原书行内记号" width="69" height="44" style="width:0.845em;height:auto;vertical-align:0.037em"> 的“初等”讨论，稍后将 <img class="inline-scan" src="../../scans/p0112/i024.png" alt="原书行内记号" width="254" height="77" style="width:3.110em;height:auto;vertical-align:-0.282em"> 被另一项原则上更为简单的讨论所取代。

### 补充材料 {#chapter-01-s9}

[![补充材料](../../scans/p0112/b005.png)](../../scans/p0112/b005.png)

希腊数学的一项伟大成就便是

[![原书图文，第 87 页](../../scans/p0112/b006.png)](../../scans/p0112/b006.png)

将数学陈述和定理以逻辑连贯的方式归结为少量非常简单的公理或公设，即众所周知的几何公理，或控制少数基本对象（如整数或几何点）之间关系的算术规则。基本对象源于对物理现实的抽象或理想化。公理，无论是从哲学观点看来是“显然”的，还是仅仅被视为压倒性的合理，都被不加证明地接受；数学的结晶结构建立在这些公理之上。在数世纪里，公理化欧几里得

[![原书图文，第 87 页](../../scans/p0112/b007.png)](../../scans/p0112/b007.png)

这一结论基于如下事实：当 <img class="inline-scan" src="../notation/p0112/expr-0a5970df6d204a.png" alt="原书行内公式" width="169" height="57" style="width:2.358em;height:auto;vertical-align:-0.102em"> 成立时，若 <img class="inline-scan" src="../notation/p0112/m018.png" alt="原书行内记号" width="110" height="67" style="width:1.535em;height:auto;vertical-align:-0.172em"> 为正，则幂 <img class="inline-scan" src="../notation/p0112/expr-8f097f23799604.png" alt="原书行内公式" width="125" height="55" style="width:1.744em;height:auto;vertical-align:-0.046em"> 大于一。对于<img class="inline-scan" src="../notation/p0112/m019.png" alt="原书行内记号" width="334" height="65" style="width:4.660em;height:auto;vertical-align:-0.172em">是……的乘积<img class="inline-scan" src="../notation/p0112/m020.png" alt="原书行内记号" width="56" height="37" style="width:0.781em;height:auto;vertical-align:-0.032em">因子均大于 1，因此其值亦大于 1。

<a id="page-113"></a>

## 第 88 页

[原始扫描页](../../scans/p0113.png)

数学被接受为数学风格的典范，甚至被模仿用于其他智力活动。（例如，哲学家如笛卡尔和斯宾诺莎试图通过公理化地呈现他们的推测，或如他们所说，"更……"）

[![原书图文，第 88 页](../../scans/p0113/b001.png)](../../scans/p0113/b001.png)

公理化方法在中世纪停滞之后，随着数学与自然科学的紧密结合而开始基于新微积分的爆炸式蓬勃发展时被摒弃了。那些极大地扩展数学范围的巧妙先驱们，无法受到必须将新发现置于一致逻辑分析之下的阻碍，因此，在十七世纪，诉诸直观证据便成为一种广泛使用的、用以替代演绎证明的替代方案。一流的数学家们运用新概念进行操作，并凭借对结果正确性的敏锐直觉进行指导，有时甚至伴随着神秘联想，例如在提及“无穷小量”或“无限小量”时。对微积分操作强大功能的信念，使调查者得以深入那些若受到完全严格性限制则无法涉足的领域。唯有伟大大师的确切直觉，方能抵御粗大错误。

早期那种不加批判却极为丰硕的热情，逐渐遇到了逆流；这股逆流在十九世纪达到鼎盛，但并未阻碍此前已开启的构造分析的发展。十九世纪许多伟大的数学家，特别是柯西和魏尔斯特拉斯，在重新批判性审视这一努力中发挥了作用。其结果不仅为分析学奠定了新的、坚实的根基，而且提高了其清晰度和简洁性，从而为后续卓越的进展奠定了基础。

一个重要目标是：用基于数字运算的精确推理，取代对不精确“直觉”的盲目依赖；正如我们将在后续章节中一再看到的那样，朴素几何思维会留下令人不快的模糊余地。例如，连续曲线的普遍概念难以被几何直觉所把握。所谓连续曲线，即前文定义的连续函数，其图像未必在每一点都有确定的方向；甚至我们可以构造出这样的连续函数：其图像处处没有方向，或者无法赋予其长度。

然而，必须切记，抽象演绎推理仅是数学的一个方面，而分析学的驱动力及其宏大的普遍性，则源于物理现实与直观几何。

本附录将对本章早些时候以直观方式处理的基本概念提供严格的论证（其中包含一些重复）。

<a id="page-114"></a>

## 第 89 页

[原始扫描页](../../scans/p0114.png)

### S.1 极限与数的概念 {#chapter-01-s10}

[![S.1 极限与数的概念](../../scans/p0114/b001.png)](../../scans/p0114/b001.png)

我们从第 <img class="inline-scan" src="../../scans/p0114/i001.png" alt="原书行内记号" width="114" height="73" style="width:1.328em;height:auto;vertical-align:-0.163em"> 节的思想出发，全面分析实数的概念及其与极限概念的联系。我们通过基于自然数的构造方法定义数系。随后，我们证明扩展数概念满足算术规则及其他要求，使其成为测量的恰当工具。

由于完整的阐述需要另见 <img class="inline-scan" src="../notation/p0114/m001.png" alt="原书行内记号" width="231" height="78" style="width:2.691em;height:auto;vertical-align:-0.155em">，我们仅指出主要步骤。在研读这段略显枯燥的材料时，读者会惊叹：人类竟能只从自然数出发，建立起这样一个逻辑自洽、又极适于科学测量的数系。<img class="inline-scan" src="../../scans/p0114/i005.png" alt="原书行内记号" width="26" height="37" style="width:0.303em;height:auto;vertical-align:0.280em">

<img class="inline-scan" src="../notation/p0114/m002.png" alt="原书行内记号" width="64" height="44" style="width:0.776em;height:auto;vertical-align:-0.041em">由有理区间定义有理数极限。我们首先接受有理数系统，连同其所有通常性质，这些性质是从自然数的基本性质推导出来的。因此，有理数按大小排序，这使我们能够定义“有理”区间，即介于两个给定有理数之间的有理数集合（包含端点的区间称为闭区间）。端点为 <img class="inline-scan" src="../notation/p0114/m003.png" alt="原书行内记号" width="131" height="76" style="width:1.526em;height:auto;vertical-align:-0.180em"> 的区间的长度为 <img class="inline-scan" src="../notation/p0114/m004.png" alt="原书行内记号" width="269" height="80" style="width:3.134em;height:auto;vertical-align:-0.203em">。正如第 <img class="inline-scan" src="../notation/p0114/m005.png" alt="原书行内记号" width="77" height="63" style="width:0.897em;height:auto;vertical-align:-0.016em"> 节中所观察到的，有理数是稠密的，每一个有理区间都包含无限多个有理数。就现在而言，所有出现的量都被假定为有理数。

在有理数域内，我们定义序列与极限（参见 [第 70 页](chapter-01.md#page-95)）。给定一个有理数无穷序列 <img class="inline-scan" src="../notation/p0114/m006.png" alt="原书行内记号" width="336" height="60" style="width:3.915em;height:auto;vertical-align:-0.203em"> 及一个有理数 <img class="inline-scan" src="../notation/p0114/m007.png" alt="原书行内记号" width="33" height="43" style="width:0.384em;height:auto;vertical-align:-0.005em">，我们称

[![原书图文，第 89 页](../../scans/p0114/b003.png)](../../scans/p0114/b003.png)

<sup>1</sup> 可参阅 E. 朗道：《分析基础》，第 2 版，纽约 Chelsea 出版社，1960 年。

<sup>2</sup> 也可以用纯公理化的方法引入实数，把它们的全部基本性质作为公理接受。在我们这里的做法中，原则上只接受自然数的公理（包括数学归纳原理），然后在此基础上构造有理数和实数。因此，实数的所谓“公理”原则上只是关于自然数的定理，需要给出证明。实际上，我们将从已经熟悉的有理数出发，因为由自然数构造有理数以及导出有理数的基本性质都没有什么困难。

<a id="page-115"></a>

## 第 90 页

[原始扫描页](../../scans/p0115.png)

如果每个以有理数为端点且内部含有 <img class="inline-scan" src="../notation/p0115/m001.png" alt="原书行内记号" width="47" height="43" style="width:0.558em;height:auto;vertical-align:-0.017em"> 的区间都包含“几乎所有的 aₙ”，即除至多有限项以外的所有 aₙ。由此可知，一个有理数数列至多有一个有理极限，关于和的极限等通常的运算法则

[![原书图文，第 90 页](../../scans/p0115/b001.png)](../../scans/p0115/b001.png)

差、积和商（参见 [第 71 页](chapter-01.md#page-96)）对有理数序列且其极限为有理数的情形均有效。

由此定义的一个完全显然的推论是，当过渡到

[![原书图文，第 90 页](../../scans/p0115/b002.png)](../../scans/p0115/b002.png)

取极限保持大小次序。如果 lim aₙ = a，lim bₙ = b，而且对每个 n 都有 aₙ ≤ bₙ，那么 a ≤ b。即使假定严格不等式 aₙ < bₙ 成立，也只能得出 a ≤ b，两个极限仍可能相等。

[![原书图文，第 90 页](../../scans/p0115/b003.png)](../../scans/p0115/b003.png)

（例如，数列 <img class="inline-scan" src="../notation/p0115/expr-844a60f171558b.png" alt="原书行内公式" width="475" height="86" style="width:5.644em;height:auto;vertical-align:-0.242em"> 和 <img class="inline-scan" src="../notation/p0115/expr-a3868600fe7945.png" alt="原书行内公式" width="679" height="86" style="width:8.067em;height:auto;vertical-align:-0.242em"> 的极限均为 1）。

关于极限的陈述可以用有理 <img class="inline-scan" src="../../scans/p0115/i011.png" alt="原书行内记号" width="152" height="62" style="width:1.806em;height:auto;vertical-align:-0.036em"> 序列来表达，即满足 <img class="inline-scan" src="../../scans/p0115/i012.png" alt="原书行内记号" width="329" height="58" style="width:3.909em;height:auto;vertical-align:-0.202em"> 的有理数序列，其

[![原书图文，第 90 页](../../scans/p0115/b004.png)](../../scans/p0115/b004.png)

有人说<img class="inline-scan" src="../../scans/p0115/i013.png" alt="原书行内记号" width="76" height="59" style="width:0.903em;height:auto;vertical-align:-0.214em">变得任意小，当<img class="inline-scan" src="../../scans/p0115/i014.png" alt="原书行内记号" width="40" height="41" style="width:0.475em;height:auto;vertical-align:-0.012em">趋于无穷，意指对于任意正有理数<img class="inline-scan" src="../../scans/p0115/i015.png" alt="原书行内记号" width="51" height="50" style="width:0.606em;height:auto;vertical-align:-0.178em">无论多么小，不等式<a class="formula-context" data-focus="0.01390,0.00067,0.12275,0.50821" href="../../scans/p0115/b005.png" aria-label="在原书图中定位此式">见原式</a>对几乎所有的 [M] 成立<img class="inline-scan" src="../notation/p0115/expr-103157ff54f1a0.png" alt="原书行内公式" width="62" height="43" style="width:0.737em;height:auto;vertical-align:-0.016em">显然，该序列<img class="inline-scan" src="../notation/p0115/expr-5c38b7cb1e387e.png" alt="原书行内公式" width="310" height="85" style="width:3.683em;height:auto;vertical-align:-0.218em">为

[![原书图文，第 90 页](../../scans/p0115/b005.png)](../../scans/p0115/b005.png)

因此，一个有理数序列 <img class="inline-scan" src="../notation/p0115/m008.png" alt="原书行内记号" width="78" height="60" style="width:0.927em;height:auto;vertical-align:-0.231em"> 具有有理极限 <img class="inline-scan" src="../notation/p0115/m009.png" alt="原书行内记号" width="33" height="43" style="width:0.392em;height:auto;vertical-align:-0.029em"> 当

[![原书图文，第 90 页](../../scans/p0115/b006.png)](../../scans/p0115/b006.png)

当且仅当数字 <img class="inline-scan" src="../notation/p0115/m010.png" alt="原书行内记号" width="235" height="75" style="width:2.792em;height:auto;vertical-align:-0.231em"> 构成一个趋于零的数列。

<img class="inline-scan" src="../../scans/p0115/i020.png" alt="原书行内记号" width="60" height="60" style="width:0.755em;height:auto;vertical-align:-0.013em"> 实数由嵌套有理区间序列确定。我们在 [第 5 页](chapter-01.md#page-30) 页指出，直观上，有理点在实轴上是稠密的，且任意两个实数之间总存在有理数。这提示我们，完全有可能仅基于有理数上的序关系来严格定义实数，我们将遵循这一程序。

一个嵌套的有理区间序列（参见 [第 8 页](chapter-01.md#page-33)）是指一个端点为有理数的闭区间序列 <img class="inline-scan" src="../notation/p0115/m012.png" alt="原书行内记号" width="80" height="78" style="width:0.950em;height:auto;vertical-align:-0.253em">，其中每个区间都包含在前一个区间内，且其长度构成一个趋于零的序列 <img class="inline-scan" src="../notation/p0115/m013.png" alt="原书行内记号" width="255" height="80" style="width:3.030em;height:auto;vertical-align:-0.242em">。

[![原书图文，第 90 页](../../scans/p0115/b007.png)](../../scans/p0115/b007.png)

并且，由于嵌套序列中的每一个区间 <img class="inline-scan" src="../notation/p0115/m014.png" alt="原书行内记号" width="454" height="81" style="width:5.394em;height:auto;vertical-align:-0.218em"> 都包含所有后续的区间，因此一个位于任何 <img class="inline-scan" src="../../scans/p0115/i036.png" alt="原书行内记号" width="78" height="76" style="width:0.927em;height:auto;vertical-align:-0.214em"> 之外的有理数 <img class="inline-scan" src="../../scans/p0115/i035.png" alt="原书行内记号" width="31" height="40" style="width:0.368em;height:auto;vertical-align:0.000em">，也位于所有后续区间之外，且位于同一侧。因此，一个嵌套

<a id="page-116"></a>

## 第 91 页

[原始扫描页](../../scans/p0116.png)

有理数区间序列将所有有理数分为三类。¹ 第一类是那些位于区间 <img class="inline-scan" src="../notation/p0116/m002.png" alt="原书行内记号" width="80" height="78" style="width:0.932em;height:auto;vertical-align:-0.217em"> 左侧的有理数 <img class="inline-scan" src="../notation/p0116/m001.png" alt="原书行内记号" width="34" height="42" style="width:0.396em;height:auto;vertical-align:0.004em">，当 <img class="inline-scan" src="../notation/p0116/m003.png" alt="原书行内记号" width="62" height="56" style="width:0.722em;height:auto;vertical-align:-0.194em"> 充分大时；或

[![原书图文，第 91 页](../../scans/p0116/b001.png)](../../scans/p0116/b001.png)

对于满足 <img class="inline-scan" src="../notation/p0116/expr-7e2d4eb7c0226a.png" alt="原书行内公式" width="237" height="72" style="width:2.761em;height:auto;vertical-align:-0.217em"> 且对几乎所有 <img class="inline-scan" src="../notation/p0116/expr-894a4e617e44fe.png" alt="原书行内公式" width="62" height="44" style="width:0.722em;height:auto;vertical-align:-0.043em"> 成立的情况。第二类由所有包含在每一个区间 <img class="inline-scan" src="../notation/p0116/m005.png" alt="原书行内记号" width="99" height="78" style="width:1.153em;height:auto;vertical-align:-0.229em"> 中的有理数 <img class="inline-scan" src="../notation/p0116/m004.png" alt="原书行内记号" width="35" height="43" style="width:0.408em;height:auto;vertical-align:-0.008em"> 组成。这个类至多包含一个数，因为随着 <img class="inline-scan" src="../../scans/p0116/i013.png" alt="原书行内记号" width="60" height="43" style="width:0.699em;height:auto;vertical-align:-0.035em"> 的增加，区间 <img class="inline-scan" src="../notation/p0116/m006.png" alt="原书行内记号" width="79" height="79" style="width:0.920em;height:auto;vertical-align:-0.252em"> 的长度趋于零。第三类由有理数 <img class="inline-scan" src="../../scans/p0116/i014.png" alt="原书行内记号" width="33" height="42" style="width:0.384em;height:auto;vertical-align:-0.047em"> 组成。

[![原书图文，第 91 页](../../scans/p0116/b002.png)](../../scans/p0116/b002.png)

对于其中 <img class="inline-scan" src="../notation/p0116/expr-fdfcaa4d65f0e1.png" alt="原书行内公式" width="237" height="81" style="width:2.761em;height:auto;vertical-align:-0.218em"> 对几乎全部 <img class="inline-scan" src="../notation/p0116/expr-da7971048daf7b.png" alt="原书行内公式" width="63" height="45" style="width:0.734em;height:auto;vertical-align:-0.032em"> 成立的情况，显然，第一类中的任何数都小于第二类中的任何数，第二类中的任何数都小于第三类中的任何数。点 <img class="inline-scan" src="../notation/p0116/m007.png" alt="原书行内记号" width="79" height="61" style="width:0.920em;height:auto;vertical-align:-0.242em"> 本身要么属于第一类，要么属于第二类，而数 <img class="inline-scan" src="../../scans/p0116/i016.png" alt="原书行内记号" width="76" height="79" style="width:0.885em;height:auto;vertical-align:-0.245em"> 要么属于第二类，要么属于第三类。

如果第二类非空，则它仅包含一个有理数 <img class="inline-scan" src="../notation/p0116/m008.png" alt="原书行内记号" width="51" height="44" style="width:0.594em;height:auto;vertical-align:-0.044em">。在此情形下，第一类由小于 <img class="inline-scan" src="../notation/p0116/m009.png" alt="原书行内记号" width="53" height="57" style="width:0.617em;height:auto;vertical-align:-0.172em"> 的有理数组成，第三类由大于 <img class="inline-scan" src="../../scans/p0116/i020.png" alt="原书行内记号" width="50" height="43" style="width:0.583em;height:auto;vertical-align:-0.035em"> 的有理数组成。于是我们说，嵌套区间序列 <img class="inline-scan" src="../../scans/p0116/i021.png" alt="原书行内记号" width="79" height="76" style="width:0.920em;height:auto;vertical-align:-0.198em"> 表示有理数。

[![原书图文，第 91 页](../../scans/p0116/b003.png)](../../scans/p0116/b003.png)

数 <img class="inline-scan" src="../notation/p0116/m010.png" alt="原书行内记号" width="50" height="44" style="width:0.583em;height:auto;vertical-align:-0.009em">。例如，区间套 <img class="inline-scan" src="../notation/p0116/m011.png" alt="原书行内记号" width="307" height="86" style="width:3.577em;height:auto;vertical-align:-0.242em"> <img class="inline-scan" src="../notation/p0116/expr-d92e4af5ab38b5.png" alt="原书行内公式" width="296" height="85" style="width:3.449em;height:auto;vertical-align:-0.230em"> 表示数 <img class="inline-scan" src="../notation/p0116/expr-ca5881398a050f.png" alt="原书行内公式" width="52" height="46" style="width:0.606em;height:auto;vertical-align:-0.032em">。如果第二类为空，则嵌套序列不代表有理数；这些嵌套序列进而用来表示无理数。该序列中的各个区间 <img class="inline-scan" src="../../scans/p0116/i026.png" alt="原书行内记号" width="244" height="79" style="width:2.843em;height:auto;vertical-align:-0.210em"> 在此目的上并不重要；重要的是由该序列产生的有理数分为三类，这告诉我们无理数在有理数中处于何种位置。

因此，我们将两个嵌套的有理区间序列 <img class="inline-scan" src="../notation/p0116/m012.png" alt="原书行内记号" width="246" height="81" style="width:2.866em;height:auto;vertical-align:-0.218em"> 和 <img class="inline-scan" src="../../scans/p0116/i028.png" alt="原书行内记号" width="291" height="82" style="width:3.390em;height:auto;vertical-align:-0.221em"> 称为等价的，如果它们将有理数划分为三个类。读者应当证明如下：

[![原书图文，第 91 页](../../scans/p0116/b004.png)](../../scans/p0116/b004.png)

习题：充要条件为等价的是：<a class="formula-context" data-focus="0.80871,0.00000,0.86991,1.00000" href="../../scans/p0116/b004.png" aria-label="在原书图中定位此式">见原式</a> 零序列，或者：不等式

[![原书图文，第 91 页](../../scans/p0116/b005.png)](../../scans/p0116/b005.png)

对所有 <img class="inline-scan" src="../notation/p0116/m013.png" alt="原书行内记号" width="61" height="44" style="width:0.711em;height:auto;vertical-align:-0.031em"> 均成立我们给 <img class="inline-scan" src="../../scans/p0116/i030.png" alt="原书行内记号" width="40" height="42" style="width:0.495em;height:auto;vertical-align:0.000em"> 分配一个实数，该实数对应于嵌套有理区间序列 <img class="inline-scan" src="../../scans/p0116/i031.png" alt="原书行内记号" width="267" height="79" style="width:3.303em;height:auto;vertical-align:-0.235em">。由两个不同的嵌套序列所确定的实数，若这两个序列等价，则视为相等。此时，一个实数由有理数集划分为三个类来表示，这三个类由等价嵌套有理区间序列生成。如果第二类由有理数 <img class="inline-scan" src="../../scans/p0116/i033.png" alt="原书行内记号" width="50" height="54" style="width:0.583em;height:auto;vertical-align:-0.163em"> 组成，我们将由该类划分所表示的实数视为与有理数 <img class="inline-scan" src="../../scans/p0116/i034.png" alt="原书行内记号" width="49" height="43" style="width:0.571em;height:auto;vertical-align:-0.012em"> 相同。

[![原书图文，第 91 页](../../scans/p0116/b006.png)](../../scans/p0116/b006.png)

<img class="inline-scan" src="../../scans/p0116/i035.png" alt="原书行内记号" width="20" height="31" style="width:0.285em;height:auto;vertical-align:0.271em"> 所谓“戴德金分割”。

<a id="page-117"></a>

## 第 92 页

[原始扫描页](../../scans/p0117.png)

<img class="inline-scan" src="../../scans/p0117/i001.png" alt="原书行内记号" width="92" height="61" style="width:1.127em;height:auto;vertical-align:-0.012em"> 序、极限与实数的算术运算。定义了实数之后，我们可以为它们定义序、和、差、积、极限等概念，并证明它们具有通常的性质。为了保持一致性，任何关于实数的定义必须：<img class="inline-scan" src="../../scans/p0117/i002.png" alt="原书行内记号" width="91" height="79" style="width:1.060em;height:auto;vertical-align:-0.210em"> 在实数为有理数的情况下具有通常的意义，并且 <img class="inline-scan" src="../../scans/p0117/i003.png" alt="原书行内记号" width="92" height="78" style="width:1.072em;height:auto;vertical-align:-0.198em"> 独立于用于表示实数的各个嵌套序列区间。

<img class="inline-scan" src="../../scans/p0117/i004.png" alt="原书行内记号" width="34" height="38" style="width:0.412em;height:auto;vertical-align:0.303em"> 端点为实数的区间 虽然迄今为止，即使在无理数的定义中，嵌套区间的端点也被假定为有理数，但我们现在必须取消这种限制，并表明我们可以像处理有理数那样处理实数。在执行这一计划时，我们必须小心，在每一步都要避免依赖那些尚未通过逻辑推导从我们的出发点——即有理数——中证明的事实。

我们将用字母 <img class="inline-scan" src="../notation/p0117/m001.png" alt="原书行内记号" width="148" height="59" style="width:1.724em;height:auto;vertical-align:-0.191em"> 表示实数……如果实数 <img class="inline-scan" src="../../scans/p0117/i006.png" alt="原书行内记号" width="43" height="39" style="width:0.501em;height:auto;vertical-align:0.023em"> 由有理区间序列 <img class="inline-scan" src="../../scans/p0117/i007.png" alt="原书行内记号" width="266" height="79" style="width:3.099em;height:auto;vertical-align:-0.210em"> 给出，则记为 <img class="inline-scan" src="../../scans/p0117/i008.png" alt="原书行内记号" width="501" height="90" style="width:5.837em;height:auto;vertical-align:-0.245em">。根据实数的定义，我们可以对实数 <img class="inline-scan" src="../../scans/p0117/i009.png" alt="原书行内记号" width="481" height="90" style="width:5.604em;height:auto;vertical-align:-0.256em"> 相对于一个有理数给出一个自然的序定义。

[![原书图文，第 92 页](../../scans/p0117/b001.png)](../../scans/p0117/b001.png)

数 <img class="inline-scan" src="../notation/p0117/expr-4854f2aac7c3ac.png" alt="原书行内公式" width="52" height="45" style="width:0.606em;height:auto;vertical-align:-0.028em">我们说，<img class="inline-scan" src="../notation/p0117/expr-cc13d45f0971ba.png" alt="原书行内公式" width="695" height="70" style="width:8.097em;height:auto;vertical-align:-0.168em"> 根据 <img class="inline-scan" src="../notation/p0117/expr-8b79714ed69c7a.png" alt="原书行内公式" width="33" height="43" style="width:0.384em;height:auto;vertical-align:-0.005em"> 属于由嵌套区间序列生成的有理数分离的第一类、第二类或第三类。这一定义显然独立于定义 <img class="inline-scan" src="../notation/p0117/m003.png" alt="原书行内记号" width="45" height="41" style="width:0.524em;height:auto;vertical-align:0.008em"> 的特殊嵌套序列 <img class="inline-scan" src="../notation/p0117/m002.png" alt="原书行内记号" width="315" height="92" style="width:3.670em;height:auto;vertical-align:-0.283em">，且当 <img class="inline-scan" src="../../scans/p0117/i011.png" alt="原书行内记号" width="42" height="38" style="width:0.489em;height:auto;vertical-align:0.023em"> 为有理数时具有通常的意义。等价地，我们

[![原书图文，第 92 页](../../scans/p0117/b002.png)](../../scans/p0117/b002.png)

说<img class="inline-scan" src="../notation/p0117/expr-3eed009bebc4cf.png" alt="原书行内公式" width="363" height="72" style="width:4.229em;height:auto;vertical-align:-0.109em">若<img class="inline-scan" src="../notation/p0117/expr-5b607e61e5cb3c.png" alt="原书行内公式" width="235" height="73" style="width:2.738em;height:auto;vertical-align:-0.214em">对于几乎所有的<img class="inline-scan" src="../notation/p0117/expr-ec6f72d83c56bb.png" alt="原书行内公式" width="286" height="56" style="width:3.332em;height:auto;vertical-align:-0.155em">若<img class="inline-scan" src="../notation/p0117/expr-5418c3bc350e0b.png" alt="原书行内公式" width="438" height="81" style="width:5.103em;height:auto;vertical-align:-0.214em">对所有<img class="inline-scan" src="../notation/p0117/expr-0ecd2d2822c041.png" alt="原书行内公式" width="65" height="56" style="width:0.757em;height:auto;vertical-align:-0.144em">且<img class="inline-scan" src="../notation/p0117/expr-a7ace0cf3e1567.png" alt="原书行内公式" width="200" height="65" style="width:2.330em;height:auto;vertical-align:-0.085em">若<img class="inline-scan" src="../notation/p0117/expr-07244e41e576da.png" alt="原书行内公式" width="235" height="81" style="width:2.738em;height:auto;vertical-align:-0.202em">对于几乎所有的<img class="inline-scan" src="../notation/p0117/expr-1cd012610da22e.png" alt="原书行内公式" width="61" height="43" style="width:0.711em;height:auto;vertical-align:-0.015em">通过与有理数比较实数，我们可以进行比较。

[![原书图文，第 92 页](../../scans/p0117/b003.png)](../../scans/p0117/b003.png)

实数彼此。设 <img class="inline-scan" src="../notation/p0117/m004.png" alt="原书行内记号" width="1036" height="93" style="width:12.070em;height:auto;vertical-align:-0.261em">我们说 <img class="inline-scan" src="../notation/p0117/expr-3e2fc5f7592f7b.png" alt="原书行内公式" width="208" height="70" style="width:2.423em;height:auto;vertical-align:-0.191em">，如果存在一个有理数 <img class="inline-scan" src="../notation/p0117/expr-2cbe60294f658b.png" alt="原书行内公式" width="32" height="43" style="width:0.373em;height:auto;vertical-align:-0.016em">，使得 <img class="inline-scan" src="../notation/p0117/expr-19c422d9631bb4.png" alt="原书行内公式" width="383" height="71" style="width:4.462em;height:auto;vertical-align:-0.191em"> 显然，这一定义不依赖于 <img class="inline-scan" src="../notation/p0117/m005.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.007em"> 和 <img class="inline-scan" src="../notation/p0117/m006.png" alt="原书行内记号" width="43" height="58" style="width:0.501em;height:auto;vertical-align:-0.191em"> 的嵌套序列表示，因为与有理数的比较……

[![原书图文，第 92 页](../../scans/p0117/b004.png)](../../scans/p0117/b004.png)

独立于此类表示。因此，我们说：当存在一个有理数 <img class="inline-scan" src="../notation/p0117/expr-d8b52634713ab3.png" alt="原书行内公式" width="34" height="43" style="width:0.396em;height:auto;vertical-align:-0.005em">，使得 <img class="inline-scan" src="../notation/p0117/expr-1d07567a486c26.png" alt="原书行内公式" width="441" height="80" style="width:5.138em;height:auto;vertical-align:-0.215em"> 对几乎所有的 <img class="inline-scan" src="../notation/p0117/expr-a174ca58a40ade.png" alt="原书行内公式" width="62" height="56" style="width:0.722em;height:auto;vertical-align:-0.145em"> 成立，或者说，当 <img class="inline-scan" src="../notation/p0117/expr-c6e2a2df3eb93c.png" alt="原书行内公式" width="305" height="81" style="width:3.553em;height:auto;vertical-align:-0.203em"> 对几乎所有的 <img class="inline-scan" src="../notation/p0117/expr-30a574e7ee9f41.png" alt="原书行内公式" width="61" height="72" style="width:0.711em;height:auto;vertical-align:-0.343em"> 成立时，<img class="inline-scan" src="../notation/p0117/expr-1510cfe8dc5a1e.png" alt="原书行内公式" width="211" height="70" style="width:2.458em;height:auto;vertical-align:-0.180em">。关系 <img class="inline-scan" src="../notation/p0117/expr-3f06f389f8c091.png" alt="原书行内公式" width="208" height="70" style="width:2.423em;height:auto;vertical-align:-0.168em"> 排除了 <img class="inline-scan" src="../notation/p0117/expr-fdf25a707f1696.png" alt="原书行内公式" width="211" height="71" style="width:2.458em;height:auto;vertical-align:-0.190em"> 或 <img class="inline-scan" src="../notation/p0117/expr-3c44d67fa0c18c.png" alt="原书行内公式" width="226" height="58" style="width:2.633em;height:auto;vertical-align:-0.179em"> 的可能性。显然，<img class="inline-scan" src="../notation/p0117/expr-af4e2f4d36d57b.png" alt="原书行内公式" width="209" height="71" style="width:2.435em;height:auto;vertical-align:-0.190em"> 和 <img class="inline-scan" src="../notation/p0117/expr-fe9d2d7903e755.png" alt="原书行内公式" width="200" height="71" style="width:2.330em;height:auto;vertical-align:-0.179em"> 蕴含 <img class="inline-scan" src="../notation/p0117/expr-58f3ad98c2ddb3.png" alt="原书行内公式" width="218" height="64" style="width:2.540em;height:auto;vertical-align:-0.097em">。对于任意两个实数 <img class="inline-scan" src="../notation/p0117/expr-20e9ff758847d0.png" alt="原书行内公式" width="44" height="40" style="width:0.513em;height:auto;vertical-align:0.007em"> 和 <img class="inline-scan" src="../notation/p0117/expr-9a0898e9323944.png" alt="原书行内公式" width="62" height="59" style="width:0.722em;height:auto;vertical-align:-0.203em">，关系 <img class="inline-scan" src="../notation/p0117/expr-a2fa004b258280.png" alt="原书行内公式" width="229" height="71" style="width:2.668em;height:auto;vertical-align:-0.180em"> <img class="inline-scan" src="../notation/p0117/expr-7a46e6771bec8a.png" alt="原书行内公式" width="475" height="70" style="width:5.534em;height:auto;vertical-align:-0.190em"> 中必有一个成立。若 <img class="inline-scan" src="../notation/p0117/expr-9db1597999f5e4.png" alt="原书行内公式" width="208" height="71" style="width:2.423em;height:auto;vertical-align:-0.190em"> 成立且任一数，例如 <img class="inline-scan" src="../notation/p0117/expr-69f624ef50d6ae.png" alt="原书行内公式" width="62" height="59" style="width:0.722em;height:auto;vertical-align:-0.167em">，为有理数，则 <img class="inline-scan" src="../../scans/p0117/i013.png" alt="原书行内记号" width="41" height="57" style="width:0.478em;height:auto;vertical-align:-0.198em"> 必属于分割的第一类或第三类。

[![原书图文，第 92 页](../../scans/p0117/b005.png)](../../scans/p0117/b005.png)

由 <img class="inline-scan" src="../notation/p0117/expr-c4ffdc17999730.png" alt="原书行内公式" width="62" height="55" style="width:0.722em;height:auto;vertical-align:-0.167em"> 生成的，即 <img class="inline-scan" src="../notation/p0117/expr-28524a6a31fb5e.png" alt="原书行内公式" width="209" height="69" style="width:2.435em;height:auto;vertical-align:-0.190em"> 或 <img class="inline-scan" src="../notation/p0117/expr-79c18e32ef2d50.png" alt="原书行内公式" width="226" height="71" style="width:2.633em;height:auto;vertical-align:-0.190em">。如果既不是 <img class="inline-scan" src="../notation/p0117/expr-7adb443465022f.png" alt="原书行内公式" width="44" height="42" style="width:0.513em;height:auto;vertical-align:0.019em"> 也不是 <img class="inline-scan" src="../notation/p0117/expr-2eba9670784b12.png" alt="原书行内公式" width="42" height="60" style="width:0.489em;height:auto;vertical-align:-0.179em">

<a id="page-118"></a>

## 第 93 页

[原始扫描页](../../scans/p0118.png)

有理数，相应细分的第二类为空，且必须存在一个有理数 <img class="inline-scan" src="../../scans/p0118/i001.png" alt="原书行内记号" width="32" height="41" style="width:0.380em;height:auto;vertical-align:0.000em">，它相对于某个数属于第一类，相对于另一个数属于第三类。

[![原书图文，第 93 页](../../scans/p0118/b001.png)](../../scans/p0118/b001.png)

其他。因此，要么 <img class="inline-scan" src="../notation/p0118/expr-27a54974cb2f49.png" alt="原书行内公式" width="210" height="71" style="width:2.495em;height:auto;vertical-align:-0.183em">，要么 <img class="inline-scan" src="../notation/p0118/expr-2869361dc5d8be.png" alt="原书行内公式" width="228" height="70" style="width:2.709em;height:auto;vertical-align:-0.183em">。密度。这些定义的一个直接推论是：有理数在实数中的稠密性，即对于任意两个实数 <img class="inline-scan" src="../notation/p0118/m001.png" alt="原书行内记号" width="129" height="58" style="width:1.533em;height:auto;vertical-align:-0.206em">，总存在一个有理数 <img class="inline-scan" src="../../scans/p0118/i003.png" alt="原书行内记号" width="50" height="43" style="width:0.594em;height:auto;vertical-align:-0.024em"> 介于它们之间。我们还观察到，若实数 <img class="inline-scan" src="../../scans/p0118/i004.png" alt="原书行内记号" width="41" height="39" style="width:0.487em;height:auto;vertical-align:0.024em"> 由有理数的嵌套序列表示，

[![原书图文，第 93 页](../../scans/p0118/b002.png)](../../scans/p0118/b002.png)

若区间满足 <img class="inline-scan" src="../notation/p0118/expr-07d49573f69d7f.png" alt="原书行内公式" width="267" height="81" style="width:3.172em;height:auto;vertical-align:-0.219em">，则对所有的 <img class="inline-scan" src="../notation/p0118/expr-2d20bc122c7ec9.png" alt="原书行内公式" width="61" height="43" style="width:0.725em;height:auto;vertical-align:-0.017em"> 均有 <img class="inline-scan" src="../notation/p0118/expr-781da1ad28a4f6.png" alt="原书行内公式" width="447" height="79" style="width:5.311em;height:auto;vertical-align:-0.207em">。若对于某些 <img class="inline-scan" src="../notation/p0118/expr-02c6c22e0202a3.png" alt="原书行内公式" width="86" height="56" style="width:1.022em;height:auto;vertical-align:-0.183em"> 有 <img class="inline-scan" src="../notation/p0118/expr-3448dd7d3bcb7a.png" alt="原书行内公式" width="258" height="73" style="width:3.065em;height:auto;vertical-align:-0.219em">，则对于几乎所有的 <img class="inline-scan" src="../notation/p0118/expr-d6a2ec37c8dc59.png" alt="原书行内公式" width="61" height="55" style="width:0.725em;height:auto;vertical-align:-0.159em"> 都有 <img class="inline-scan" src="../notation/p0118/expr-2995fbd466c9ee.png" alt="原书行内公式" width="292" height="80" style="width:3.469em;height:auto;vertical-align:-0.242em">，这与对所有 <img class="inline-scan" src="../../scans/p0118/i005.png" alt="原书行内记号" width="59" height="42" style="width:0.701em;height:auto;vertical-align:-0.036em"> 均成立的 <img class="inline-scan" src="../notation/p0118/expr-a0095693fb39de.png" alt="原书行内公式" width="294" height="81" style="width:3.493em;height:auto;vertical-align:-0.231em"> 矛盾。因此，每一个实数都可以被限制在一个长度任意小的有理区间 <img class="inline-scan" src="../../scans/p0118/i006.png" alt="原书行内记号" width="245" height="79" style="width:2.911em;height:auto;vertical-align:-0.214em"> 内。

一旦实数集被序化，我们就可以谈论具有实端点的区间。有理数的稠密性保证了每一个这样的区间都包含有理数。

极限。一个实数 <img class="inline-scan" src="../../scans/p0118/i007.png" alt="原书行内记号" width="41" height="38" style="width:0.487em;height:auto;vertical-align:0.012em"> 称为实数序列 <img class="inline-scan" src="../notation/p0118/m002.png" alt="原书行内记号" width="182" height="59" style="width:2.162em;height:auto;vertical-align:-0.219em">、<img class="inline-scan" src="../notation/p0118/m003.png" alt="原书行内记号" width="104" height="17" style="width:1.236em;height:auto;vertical-align:-0.052em"> 的极限，如果每一个包含 <img class="inline-scan" src="../../scans/p0118/i009.png" alt="原书行内记号" width="42" height="38" style="width:0.499em;height:auto;vertical-align:0.036em"> 的端点为实数的开区间，对于几乎所有的 <img class="inline-scan" src="../../scans/p0118/i011.png" alt="原书行内记号" width="59" height="42" style="width:0.701em;height:auto;vertical-align:-0.024em"> 都包含 <img class="inline-scan" src="../../scans/p0118/i010.png" alt="原书行内记号" width="76" height="59" style="width:0.903em;height:auto;vertical-align:-0.214em">。这一定义与前述关于有理区间的定义是一致的：有理序列的有理极限，就是该数列在更一般的实数意义下的极限。作为极限定义的一个推论，对于由嵌套有理区间表示的实数 <img class="inline-scan" src="../notation/p0118/m004.png" alt="原书行内记号" width="44" height="41" style="width:0.523em;height:auto;vertical-align:0.020em">，有 <img class="inline-scan" src="../../scans/p0118/i013.png" alt="原书行内记号" width="237" height="80" style="width:2.816em;height:auto;vertical-align:-0.214em">。

[![原书图文，第 93 页](../../scans/p0118/b004.png)](../../scans/p0118/b004.png)

<img class="inline-scan" src="../../scans/p0118/i014.png" alt="原书行内记号" width="33" height="36" style="width:0.392em;height:auto;vertical-align:0.309em"> 算术。接下来，我们定义实数的算术运算。

[![原书图文，第 93 页](../../scans/p0118/b005.png)](../../scans/p0118/b005.png)

数 <img class="inline-scan" src="../notation/p0118/m005.png" alt="原书行内记号" width="43" height="40" style="width:0.511em;height:auto;vertical-align:0.043em"> 属于 <img class="inline-scan" src="../notation/p0118/m006.png" alt="原书行内记号" width="314" height="91" style="width:3.731em;height:auto;vertical-align:-0.242em"> 且 <img class="inline-scan" src="../notation/p0118/m007.png" alt="原书行内记号" width="44" height="58" style="width:0.523em;height:auto;vertical-align:-0.171em"> 属于 <img class="inline-scan" src="../notation/p0118/m008.png" alt="原书行内记号" width="349" height="92" style="width:4.147em;height:auto;vertical-align:-0.242em">。对于加法与减法运算，这最容易实现。我们定义

[![原书图文，第 93 页](../../scans/p0118/b006.png)](../../scans/p0118/b006.png)

为证明这些定义是合理的，只需进行一个简单的练习，其细节留给读者（参见问题 <img class="inline-scan" src="../notation/p0118/m009.png" alt="原书行内记号" width="342" height="85" style="width:4.063em;height:auto;vertical-align:-0.290em">）。例如，对于 <img class="inline-scan" src="../notation/p0118/m010.png" alt="原书行内记号" width="210" height="58" style="width:2.495em;height:auto;vertical-align:-0.195em">，只需验证区间 <a class="formula-context" data-focus="0.54532,0.49773,0.60597,1.00000" href="../../scans/p0118/b007.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0118/m011.png" alt="原书行内记号" width="62" height="78" style="width:0.737em;height:auto;vertical-align:-0.183em"> 构成一个嵌套序列即可。

[![原书图文，第 93 页](../../scans/p0118/b007.png)](../../scans/p0118/b007.png)

长度趋于零的数列，因此它们表示一个实数 <img class="inline-scan" src="../../scans/p0118/i015.png" alt="原书行内记号" width="49" height="42" style="width:0.582em;height:auto;vertical-align:0.000em">。事实是 <img class="inline-scan" src="../../scans/p0118/i016.png" alt="原书行内记号" width="32" height="38" style="width:0.380em;height:auto;vertical-align:0.048em"> 不依赖于 <img class="inline-scan" src="../notation/p0118/m012.png" alt="原书行内记号" width="45" height="41" style="width:0.535em;height:auto;vertical-align:0.019em"> 和 <img class="inline-scan" src="../notation/p0118/m013.png" alt="原书行内记号" width="43" height="59" style="width:0.511em;height:auto;vertical-align:-0.195em"> 的特殊表示，这通过直接根据 <img class="inline-scan" src="../notation/p0118/m014.png" alt="原书行内记号" width="45" height="42" style="width:0.535em;height:auto;vertical-align:0.007em"> 和 <img class="inline-scan" src="../notation/p0118/m015.png" alt="原书行内记号" width="71" height="61" style="width:0.844em;height:auto;vertical-align:-0.207em"> 来刻画由 <img class="inline-scan" src="../../scans/p0118/i018.png" alt="原书行内记号" width="32" height="39" style="width:0.380em;height:auto;vertical-align:0.036em"> 生成的有理数分为三类的分离性来证明；例如，第一类由有理数组成。

[![原书图文，第 93 页](../../scans/p0118/b008.png)](../../scans/p0118/b008.png)

<img class="inline-scan" src="../notation/p0118/expr-5dc5b0189b1520.png" alt="原书行内公式" width="212" height="70" style="width:2.519em;height:auto;vertical-align:-0.146em"> 或那些被 <img class="inline-scan" src="../notation/p0118/expr-5fb443268c90bb.png" alt="原书行内公式" width="285" height="83" style="width:3.386em;height:auto;vertical-align:-0.206em"> 超过的 <img class="inline-scan" src="../notation/p0118/expr-523d68f62b2479.png" alt="原书行内公式" width="32" height="42" style="width:0.380em;height:auto;vertical-align:0.020em"> 中，对于某些 <a class="formula-context" data-focus="0.84475,0.01359,0.87187,0.34582" href="../../scans/p0118/b008.png" aria-label="在原书图中定位此式">见原式</a>，这些 <a class="formula-context" data-focus="0.97300,0.01359,0.98554,0.34582" href="../../scans/p0118/b008.png" aria-label="在原书图中定位此式">见原式</a> 很容易看出是形如 <img class="inline-scan" src="../notation/p0118/m016.png" alt="原书行内记号" width="207" height="65" style="width:2.459em;height:auto;vertical-align:-0.194em"> 的有理数，其中 <img class="inline-scan" src="../notation/p0118/m017.png" alt="原书行内记号" width="36" height="43" style="width:0.428em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0118/expr-d953d2ea6db214.png" alt="原书行内公式" width="27" height="52" style="width:0.321em;height:auto;vertical-align:0.008em"> 是有理数，且满足 <img class="inline-scan" src="../notation/p0118/expr-a0151186a20d80.png" alt="原书行内公式" width="203" height="64" style="width:2.412em;height:auto;vertical-align:-0.099em"> 和 <img class="inline-scan" src="../notation/p0118/expr-aaf55387ff901e.png" alt="原书行内公式" width="210" height="72" style="width:2.495em;height:auto;vertical-align:-0.182em">。

<a id="page-119"></a>

## 第 94 页

[原始扫描页](../../scans/p0119.png)

两个实数 <img class="inline-scan" src="../../scans/p0119/i001.png" alt="原书行内记号" width="132" height="57" style="width:1.538em;height:auto;vertical-align:-0.163em"> 的积，当 <img class="inline-scan" src="../../scans/p0119/i002.png" alt="原书行内记号" width="209" height="76" style="width:2.435em;height:auto;vertical-align:-0.175em"> 时，定义为

[![原书图文，第 94 页](../../scans/p0119/b001.png)](../../scans/p0119/b001.png)

其中，我们假设所有 <img class="inline-scan" src="../../scans/p0119/i003.png" alt="原书行内记号" width="267" height="80" style="width:3.111em;height:auto;vertical-align:-0.198em"> 时，显然嵌套

[![原书图文，第 94 页](../../scans/p0119/b002.png)](../../scans/p0119/b002.png)

数列适用于 <img class="inline-scan" src="../notation/p0119/expr-8c4c558d5654a3.png" alt="原书行内公式" width="84" height="59" style="width:0.979em;height:auto;vertical-align:-0.203em"> 的情况，当 <img class="inline-scan" src="../notation/p0119/expr-41b30b4c142883.png" alt="原书行内公式" width="209" height="78" style="width:2.435em;height:auto;vertical-align:-0.203em"> 且 <img class="inline-scan" src="../notation/p0119/expr-ba1af900643600.png" alt="原书行内公式" width="229" height="78" style="width:2.668em;height:auto;vertical-align:-0.203em"> 时；每当 <img class="inline-scan" src="../notation/p0119/m001.png" alt="原书行内记号" width="44" height="60" style="width:0.513em;height:auto;vertical-align:-0.203em"> 为正有理数时，积 <img class="inline-scan" src="../notation/p0119/m002.png" alt="原书行内记号" width="133" height="60" style="width:1.550em;height:auto;vertical-align:-0.203em"> 也可表示为

[![原书图文，第 94 页](../../scans/p0119/b003.png)](../../scans/p0119/b003.png)

对于自然数 <img class="inline-scan" src="../../scans/p0119/i004.png" alt="原书行内记号" width="249" height="56" style="width:2.901em;height:auto;vertical-align:-0.163em">，积 <img class="inline-scan" src="../../scans/p0119/i005.png" alt="原书行内记号" width="377" height="57" style="width:4.392em;height:auto;vertical-align:-0.175em"> 也可以通过将 <img class="inline-scan" src="../notation/p0119/expr-ee26bb59e3bfe4.png" alt="原书行内公式" width="63" height="58" style="width:0.734em;height:auto;vertical-align:-0.168em"> 重复相加而得到，即 <a class="formula-context" data-focus="0.66248,0.00000,0.98460,0.50606" href="../../scans/p0119/b004.png" aria-label="在原书图中定位此式">见原式</a>。

[![原书图文，第 94 页](../../scans/p0119/b004.png)](../../scans/p0119/b004.png)

算术运算遵守通常的法则。特别是，

[![原书图文，第 94 页](../../scans/p0119/b005.png)](../../scans/p0119/b005.png)

关系 <img class="inline-scan" src="../notation/p0119/expr-620207b41e15e5.png" alt="原书行内公式" width="209" height="72" style="width:2.435em;height:auto;vertical-align:-0.191em"> 等价于 <img class="inline-scan" src="../notation/p0119/expr-d0949d9988c68b.png" alt="原书行内公式" width="394" height="77" style="width:4.590em;height:auto;vertical-align:-0.180em">。我们可以引入实数的绝对值并证明三角不等式。

[![原书图文，第 94 页](../../scans/p0119/b006.png)](../../scans/p0119/b006.png)

<img class="inline-scan" src="../notation/p0119/expr-20c633b30ff331.png" alt="原书行内公式" width="688" height="80" style="width:8.016em;height:auto;vertical-align:-0.191em"> 上述关于实数序列极限的概念，若用序关系来定义，则可给出如下等价表述：<a class="formula-context" data-focus="0.21641,0.00000,0.36320,0.40776" href="../../scans/p0119/b007.png" aria-label="在原书图中定位此式">见原式</a> 若对于每一个实数正数 <img class="inline-scan" src="../notation/p0119/expr-46bf80df40c8a1.png" alt="原书行内公式" width="34" height="38" style="width:0.396em;height:auto;vertical-align:0.008em">，关系

[![原书图文，第 94 页](../../scans/p0119/b007.png)](../../scans/p0119/b007.png)

<img class="inline-scan" src="../notation/p0119/expr-989e16137c691f.png" alt="原书行内公式" width="448" height="81" style="width:5.219em;height:auto;vertical-align:-0.214em"> 对几乎全部 <img class="inline-scan" src="../notation/p0119/expr-cf2d8b05f5b730.png" alt="原书行内公式" width="61" height="44" style="width:0.711em;height:auto;vertical-align:-0.015em"> 成立。我们现在验证所谓的阿基米德公理。<img class="inline-scan" src="../notation/p0119/m004.png" alt="原书行内记号" width="134" height="80" style="width:1.658em;height:auto;vertical-align:-0.252em"> 和 y 是实数，且 <img class="inline-scan" src="../notation/p0119/m005.png" alt="原书行内记号" width="126" height="60" style="width:1.559em;height:auto;vertical-align:-0.042em"> 为正，

[![原书图文，第 94 页](../../scans/p0119/b008.png)](../../scans/p0119/b008.png)

因此存在 <img class="inline-scan" src="../notation/p0119/expr-2209a2e27f1db9.png" alt="原书行内公式" width="42" height="44" style="width:0.520em;height:auto;vertical-align:-0.042em"> 个自然数 <img class="inline-scan" src="../notation/p0119/expr-fde10ef4dfe58e.png" alt="原书行内公式" width="65" height="44" style="width:0.804em;height:auto;vertical-align:-0.030em">，使得 <img class="inline-scan" src="../notation/p0119/expr-1d0c0bbbd0c241.png" alt="原书行内公式" width="289" height="72" style="width:3.575em;height:auto;vertical-align:-0.215em">。本质上，这意味着一个实数相对于另一个实数（除非其中一个为零）既不能“无限小”，也不能“无限大”。为了证明阿基米德公理（在我们这个语境下，它实际上是一个定理），我们观察到，对于有理数而言，这是整数公有的性质的一个推论。如果现在 <img class="inline-scan" src="../notation/p0119/m006.png" alt="原书行内记号" width="389" height="92" style="width:4.532em;height:auto;vertical-align:-0.260em"> 属于 <img class="inline-scan" src="../notation/p0119/m007.png" alt="原书行内记号" width="56" height="91" style="width:0.652em;height:auto;vertical-align:-0.260em"> 且 <img class="inline-scan" src="../notation/p0119/m008.png" alt="原书行内记号" width="149" height="59" style="width:1.736em;height:auto;vertical-align:-0.190em">

[![原书图文，第 94 页](../../scans/p0119/b009.png)](../../scans/p0119/b009.png)

若 <img class="inline-scan" src="../notation/p0119/expr-53c05101cf0b5e.png" alt="原书行内公式" width="102" height="91" style="width:1.188em;height:auto;vertical-align:-0.273em"> … <img class="inline-scan" src="../notation/p0119/expr-91e5c8bd67d7fb.png" alt="原书行内公式" width="141" height="91" style="width:1.643em;height:auto;vertical-align:-0.273em"> 为实数且 <img class="inline-scan" src="../notation/p0119/expr-ec51bdb20b7d7a.png" alt="原书行内公式" width="43" height="41" style="width:0.501em;height:auto;vertical-align:0.030em"> 为正，则 <img class="inline-scan" src="../notation/p0119/expr-919cba50cbb0ab.png" alt="原书行内公式" width="245" height="81" style="width:2.854em;height:auto;vertical-align:-0.226em"> 对几乎全部 <img class="inline-scan" src="../notation/p0119/m009.png" alt="原书行内记号" width="61" height="45" style="width:0.711em;height:auto;vertical-align:-0.062em"> 成立。由于 <img class="inline-scan" src="../notation/p0119/m010.png" alt="原书行内记号" width="78" height="60" style="width:0.909em;height:auto;vertical-align:-0.237em"> 和 <img class="inline-scan" src="../notation/p0119/m011.png" alt="原书行内记号" width="82" height="84" style="width:0.955em;height:auto;vertical-align:-0.248em"> 为有理数，我们可以找到一个足够大的 <img class="inline-scan" src="../../scans/p0119/i011.png" alt="原书行内记号" width="63" height="42" style="width:0.734em;height:auto;vertical-align:-0.012em">，使得

[![原书图文，第 94 页](../../scans/p0119/b010.png)](../../scans/p0119/b010.png)

由 <img class="inline-scan" src="../notation/p0119/expr-d634cb302942e1.png" alt="原书行内公式" width="370" height="83" style="width:4.311em;height:auto;vertical-align:-0.191em"> 推得 <img class="inline-scan" src="../notation/p0119/expr-06978dc75cd88b.png" alt="原书行内公式" width="498" height="84" style="width:5.802em;height:auto;vertical-align:-0.191em"> <img class="inline-scan" src="../../scans/p0119/i012.png" alt="原书行内记号" width="61" height="60" style="width:0.725em;height:auto;vertical-align:-0.024em">。实数连续统的完备性。闭区间的紧性。收敛准则。实数使得有理数上的极限运算成为可能，但若执行相应的极限运算需要引入某种“非实”数，且这些数必须介于实数之间，如此等等 <img class="inline-scan" src="../notation/p0119/m012.png" alt="原书行内记号" width="86" height="64" style="width:1.002em;height:auto;vertical-align:-0.039em"> 无穷大。幸运的是，实数的定义如此全面，以至于无需进一步扩展。

<a id="page-120"></a>

## 第 95 页

[原始扫描页](../../scans/p0120.png)

要建立一个数系，就必须舍弃其某些基本性质（例如，对于复数就必须舍弃“序”）。

连续性原理。实数连续统的完备性由基本连续性原理 <img class="inline-scan" src="../../scans/p0120/i001.png" alt="原书行内记号" width="355" height="85" style="width:4.218em;height:auto;vertical-align:-0.297em"> 表达：每一个端点为实数的嵌套区间序列包含一个实数。为证明此命题，考虑闭区间 <img class="inline-scan" src="../../scans/p0120/i002.png" alt="原书行内记号" width="256" height="78" style="width:3.042em;height:auto;vertical-align:-0.202em">，其中每个区间都包含在前一个区间内。

[![原书图文，第 95 页](../../scans/p0120/b001.png)](../../scans/p0120/b001.png)

一个，其长度 <img class="inline-scan" src="../notation/p0120/expr-d178c9f160201c.png" alt="原书行内公式" width="43" height="59" style="width:0.511em;height:auto;vertical-align:-0.182em"> … <img class="inline-scan" src="../notation/p0120/expr-9aa4c63d25c75e.png" alt="原书行内公式" width="137" height="41" style="width:1.628em;height:auto;vertical-align:0.008em"> … 构成一个趋于零的数列。我们断言存在一个实数 <img class="inline-scan" src="../notation/p0120/m001.png" alt="原书行内记号" width="43" height="40" style="width:0.511em;height:auto;vertical-align:0.020em">，它包含于所有的 <img class="inline-scan" src="../../scans/p0120/i004.png" alt="原书行内记号" width="274" height="80" style="width:3.255em;height:auto;vertical-align:-0.202em">。序列 <img class="inline-scan" src="../../scans/p0120/i005.png" alt="原书行内记号" width="332" height="79" style="width:3.945em;height:auto;vertical-align:-0.202em"> 将随后以 <img class="inline-scan" src="../../scans/p0120/i006.png" alt="原书行内记号" width="42" height="38" style="width:0.499em;height:auto;vertical-align:0.024em"> 为极限。为证明这一点，我们将嵌套序列 <img class="inline-scan" src="../../scans/p0120/i007.png" alt="原书行内记号" width="428" height="84" style="width:5.085em;height:auto;vertical-align:-0.285em"> 中的嵌套有理区间序列 <img class="inline-scan" src="../notation/p0120/m002.png" alt="原书行内记号" width="63" height="78" style="width:0.749em;height:auto;vertical-align:-0.207em"> ...、<img class="inline-scan" src="../notation/p0120/m003.png" alt="原书行内记号" width="41" height="64" style="width:0.487em;height:auto;vertical-align:-0.029em"> ... 替换为包含 <img class="inline-scan" src="../notation/p0120/m004.png" alt="原书行内记号" width="183" height="80" style="width:2.174em;height:auto;vertical-align:-0.231em"> ... 的序列。该有理数列将定义所需的实数 <img class="inline-scan" src="../notation/p0120/m005.png" alt="原书行内记号" width="62" height="45" style="width:0.737em;height:auto;vertical-align:-0.064em">。对每一个 <img class="inline-scan" src="../notation/p0120/m006.png" alt="原书行内记号" width="40" height="42" style="width:0.475em;height:auto;vertical-align:-0.029em">，令 <img class="inline-scan" src="../notation/p0120/m007.png" alt="原书行内记号" width="43" height="43" style="width:0.511em;height:auto;vertical-align:-0.029em"> .. 为小于 <img class="inline-scan" src="../notation/p0120/m008.png" alt="原书行内记号" width="99" height="61" style="width:1.176em;height:auto;vertical-align:-0.231em"> 且形式为 <img class="inline-scan" src="../../scans/p0120/i012.png" alt="原书行内记号" width="154" height="86" style="width:1.830em;height:auto;vertical-align:-0.273em"> 的最大有理数，令 <img class="inline-scan" src="../notation/p0120/m009.png" alt="原书行内记号" width="77" height="80" style="width:0.915em;height:auto;vertical-align:-0.219em"> 为大于 <img class="inline-scan" src="../notation/p0120/m010.png" alt="原书行内记号" width="42" height="58" style="width:0.499em;height:auto;vertical-align:-0.183em"> .. 且形式为 <img class="inline-scan" src="../../scans/p0120/i014.png" alt="原书行内记号" width="142" height="87" style="width:1.687em;height:auto;vertical-align:-0.273em"> 的最小有理数，其中 <img class="inline-scan" src="../notation/p0120/m011.png" alt="原书行内记号" width="52" height="65" style="width:0.618em;height:auto;vertical-align:-0.266em"> 和 <img class="inline-scan" src="../notation/p0120/m012.png" alt="原书行内记号" width="42" height="65" style="width:0.499em;height:auto;vertical-align:-0.266em"> 为整数。显然，区间 <img class="inline-scan" src="../notation/p0120/m013.png" alt="原书行内记号" width="63" height="79" style="width:0.749em;height:auto;vertical-align:-0.207em"> …、<img class="inline-scan" src="../notation/p0120/m014.png" alt="原书行内记号" width="42" height="64" style="width:0.499em;height:auto;vertical-align:-0.029em"> … ] 构成一个嵌套序列，表示一个实数 <img class="inline-scan" src="../notation/p0120/m015.png" alt="原书行内记号" width="61" height="44" style="width:0.725em;height:auto;vertical-align:-0.051em">。如果 <img class="inline-scan" src="../notation/p0120/m016.png" alt="原书行内记号" width="43" height="41" style="width:0.511em;height:auto;vertical-align:-0.016em"> 位于区间 <img class="inline-scan" src="../notation/p0120/expr-c8903be6f48b6c.png" alt="原书行内公式" width="295" height="80" style="width:3.505em;height:auto;vertical-align:-0.218em"> 之一之外，比如说 <img class="inline-scan" src="../notation/p0120/expr-bc7ca9da4b0bf0.png" alt="原书行内公式" width="257" height="73" style="width:3.053em;height:auto;vertical-align:-0.218em">，那么必然存在一个有理数 <img class="inline-scan" src="../notation/p0120/expr-791746fc24fe82.png" alt="原书行内公式" width="34" height="43" style="width:0.404em;height:auto;vertical-align:-0.016em"> 满足 <img class="inline-scan" src="../notation/p0120/expr-2aac95430d51c0.png" alt="原书行内公式" width="418" height="73" style="width:4.966em;height:auto;vertical-align:-0.218em">，因此对于所有足够大的 <img class="inline-scan" src="../notation/p0120/expr-cd80f30b425d82.png" alt="原书行内公式" width="41" height="42" style="width:0.487em;height:auto;vertical-align:-0.004em">，我们将有

[![原书图文，第 95 页](../../scans/p0120/b002.png)](../../scans/p0120/b002.png)

这是不可能的。因此，所有区间 <img class="inline-scan" src="../../scans/p0120/i018.png" alt="原书行内记号" width="267" height="79" style="width:3.172em;height:auto;vertical-align:-0.214em"> 都包含点 <img class="inline-scan" src="../../scans/p0120/i019.png" alt="原书行内记号" width="59" height="43" style="width:0.701em;height:auto;vertical-align:-0.024em">。

[![原书图文，第 95 页](../../scans/p0120/b003.png)](../../scans/p0120/b003.png)

该连续性原理的其他几种版本同样具有重要意义。第一个是魏尔斯特拉斯关于有界序列的极限点或聚点存在性的原理。点 <img class="inline-scan" src="../../scans/p0120/i020.png" alt="原书行内记号" width="41" height="39" style="width:0.497em;height:auto;vertical-align:0.024em"> 称为数列 <img class="inline-scan" src="../../scans/p0120/i021.png" alt="原书行内记号" width="338" height="56" style="width:4.016em;height:auto;vertical-align:-0.190em"> 的聚点，如果对每个包含 <img class="inline-scan" src="../../scans/p0120/i022.png" alt="原书行内记号" width="40" height="39" style="width:0.475em;height:auto;vertical-align:0.024em"> 的开区间，都有无穷多个 n 使得点 xₙ 落在其中。注意这与极限定义的区别：在极限的定义中，几乎所有 n 对应的 xₙ 都必须落在该开区间中，也就是说，除至多有限个 n 以外都如此，或说对一切充分大的 n 都如此。如果一数列有极限，则该极限也是该数列的一个聚点，并且事实上是唯一的。可能没有极限点（如序列 <img class="inline-scan" src="../../scans/p0120/i029.png" alt="原书行内记号" width="227" height="73" style="width:2.697em;height:auto;vertical-align:-0.154em"> <img class="inline-scan" src="../notation/p0120/m020.png" alt="原书行内记号" width="66" height="75" style="width:0.784em;height:auto;vertical-align:-0.171em"> ... 所示），或只有一个极限点（如收敛序列所示），或存在多个极限点（例如，序列 <img class="inline-scan" src="../notation/p0120/m021.png" alt="原书行内记号" width="489" height="76" style="width:5.810em;height:auto;vertical-align:-0.171em"> ... 有两个极限点）。

[![原书图文，第 95 页](../../scans/p0120/b004.png)](../../scans/p0120/b004.png)

极限点 <img class="inline-scan" src="../notation/p0120/expr-be4f2cf0313b6f.png" alt="原书行内公式" width="105" height="69" style="width:1.248em;height:auto;vertical-align:-0.112em"> 和 <img class="inline-scan" src="../notation/p0120/expr-7f974806e3fc10.png" alt="原书行内公式" width="159" height="79" style="width:1.889em;height:auto;vertical-align:-0.219em"> 魏尔斯特拉斯原理断言：每一个有界数列至少有一个极限点。

为证此，我们观察到：由于序列 <img class="inline-scan" src="../../scans/p0120/i032.png" alt="原书行内记号" width="327" height="56" style="width:3.885em;height:auto;vertical-align:-0.178em"> 有界，故存在区间 <img class="inline-scan" src="../../scans/p0120/i033.png" alt="原书行内记号" width="215" height="78" style="width:2.554em;height:auto;vertical-align:-0.178em"> 包含所有 <img class="inline-scan" src="../../scans/p0120/i034.png" alt="原书行内记号" width="95" height="59" style="width:1.129em;height:auto;vertical-align:-0.190em">。从 <img class="inline-scan" src="../../scans/p0120/i035.png" alt="原书行内记号" width="215" height="78" style="width:2.554em;height:auto;vertical-align:-0.166em"> 开始，我们对 <img class="inline-scan" src="../../scans/p0120/i036.png" alt="原书行内记号" width="39" height="40" style="width:0.463em;height:auto;vertical-align:0.000em"> 进行归纳构造一个嵌套区间序列 <img class="inline-scan" src="../notation/p0120/m022.png" alt="原书行内记号" width="63" height="79" style="width:0.749em;height:auto;vertical-align:-0.194em">, ..., <img class="inline-scan" src="../notation/p0120/m023.png" alt="原书行内记号" width="34" height="41" style="width:0.404em;height:auto;vertical-align:0.020em">, ...，每个区间均包含点 <img class="inline-scan" src="../../scans/p0120/i038.png" alt="原书行内记号" width="92" height="59" style="width:1.093em;height:auto;vertical-align:-0.214em">，且该点对于无穷多个 <img class="inline-scan" src="../notation/p0120/m024.png" alt="原书行内记号" width="84" height="44" style="width:0.998em;height:auto;vertical-align:-0.028em"> 成立。如果 <img class="inline-scan" src="../notation/p0120/m025.png" alt="原书行内记号" width="63" height="78" style="width:0.749em;height:auto;vertical-align:-0.194em"> …，<img class="inline-scan" src="../notation/p0120/m026.png" alt="原书行内记号" width="33" height="41" style="width:0.392em;height:auto;vertical-align:0.008em"> …] 包含

<a id="page-121"></a>

## 第 96 页

[原始扫描页](../../scans/p0121.png)

无穷多个 <img class="inline-scan" src="../notation/p0121/m001.png" alt="原书行内记号" width="93" height="62" style="width:1.083em;height:auto;vertical-align:-0.225em">，我们通过其中点将 <img class="inline-scan" src="../../scans/p0121/i002.png" alt="原书行内记号" width="234" height="80" style="width:2.726em;height:auto;vertical-align:-0.210em"> 分为两个相等的部分。至少其中一个所得的闭区间仍包含无限多个 <img class="inline-scan" src="../../scans/p0121/i004.png" alt="原书行内记号" width="90" height="59" style="width:1.049em;height:auto;vertical-align:-0.175em">，并可取作区间 <img class="inline-scan" src="../../scans/p0121/i005.png" alt="原书行内记号" width="392" height="84" style="width:4.567em;height:auto;vertical-align:-0.245em">。显然，<img class="inline-scan" src="../../scans/p0121/i006.png" alt="原书行内记号" width="233" height="81" style="width:2.715em;height:auto;vertical-align:-0.198em"> 构成一个表示实数 <img class="inline-scan" src="../notation/p0121/m002.png" alt="原书行内记号" width="61" height="45" style="width:0.711em;height:auto;vertical-align:-0.028em"> 的嵌套序列。每一个包含 <img class="inline-scan" src="../../scans/p0121/i008.png" alt="原书行内记号" width="42" height="38" style="width:0.489em;height:auto;vertical-align:0.012em"> 的开区间，对于足够大的 <img class="inline-scan" src="../../scans/p0121/i010.png" alt="原书行内记号" width="40" height="41" style="width:0.466em;height:auto;vertical-align:0.000em"> 都将包含区间 <img class="inline-scan" src="../../scans/p0121/i009.png" alt="原书行内记号" width="225" height="79" style="width:2.621em;height:auto;vertical-align:-0.186em">，因而必须包含无穷多个 <img class="inline-scan" src="../../scans/p0121/i011.png" alt="原书行内记号" width="109" height="60" style="width:1.270em;height:auto;vertical-align:-0.233em">。极限点也可以定义为给定无穷序列 <img class="inline-scan" src="../../scans/p0121/i012.png" alt="原书行内记号" width="391" height="59" style="width:4.555em;height:auto;vertical-align:-0.186em"> 的子列的极限。子列是指从给定序列中提取的任意无穷序列。或形式为 <img class="inline-scan" src="../notation/p0121/m003.png" alt="原书行内记号" width="560" height="76" style="width:6.524em;height:auto;vertical-align:-0.400em"> 的，

[![原书图文，第 96 页](../../scans/p0121/b001.png)](../../scans/p0121/b001.png)

其中 <a class="formula-context" data-focus="0.09867,0.00000,0.31542,0.98562" href="../../scans/p0121/b001.png" aria-label="在原书图中定位此式">见原式</a>。显然，点 <img class="inline-scan" src="../notation/p0121/expr-2e94dca13338c6.png" alt="原书行内公式" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.005em"> 是序列 <img class="inline-scan" src="../notation/p0121/m004.png" alt="原书行内记号" width="340" height="60" style="width:3.961em;height:auto;vertical-align:-0.203em"> 的聚点，当它是某个子列的极限。反之，对于任意聚点 <img class="inline-scan" src="../../scans/p0121/i015.png" alt="原书行内记号" width="42" height="40" style="width:0.489em;height:auto;vertical-align:0.023em">，我们可以通过归纳法构造一个子序列 <img class="inline-scan" src="../../scans/p0121/i016.png" alt="原书行内记号" width="409" height="74" style="width:4.765em;height:auto;vertical-align:-0.361em"> 收敛于 <img class="inline-scan" src="../notation/p0121/m005.png" alt="原书行内记号" width="63" height="45" style="width:0.734em;height:auto;vertical-align:-0.028em">。如果 <img class="inline-scan" src="../notation/p0121/m006.png" alt="原书行内记号" width="256" height="76" style="width:2.983em;height:auto;vertical-align:-0.389em">、<img class="inline-scan" src="../notation/p0121/m007.png" alt="原书行内记号" width="163" height="76" style="width:1.899em;height:auto;vertical-align:-0.401em"> 已经定义，则

[![原书图文，第 96 页](../../scans/p0121/b002.png)](../../scans/p0121/b002.png)

取 <img class="inline-scan" src="../notation/p0121/expr-009d1dcbb2626e.png" alt="原书行内公式" width="73" height="61" style="width:0.850em;height:auto;vertical-align:-0.203em"> 为满足 <img class="inline-scan" src="../notation/p0121/expr-04a5ed411100a4.png" alt="原书行内公式" width="307" height="74" style="width:3.577em;height:auto;vertical-align:-0.226em"> 和 <a class="formula-context" data-focus="0.07171,0.49803,0.28375,1.00000" href="../../scans/p0121/b002.png" aria-label="在原书图中定位此式">见原式</a> 的无穷多个整数 <img class="inline-scan" src="../notation/p0121/expr-a86252ebb0c6c8.png" alt="原书行内公式" width="42" height="43" style="width:0.489em;height:auto;vertical-align:-0.016em"> 中的一个。我们将魏尔斯特拉斯原理重述如下：

[![原书图文，第 96 页](../../scans/p0121/b003.png)](../../scans/p0121/b003.png)

定理。每一个有界无穷实数序列都有 <img class="inline-scan" src="../notation/p0121/expr-39bea08aaa11d1.png" alt="原书行内公式" width="44" height="44" style="width:0.729em;height:auto;vertical-align:-0.055em"> 收敛子列。

称一个集合为紧集，如果它的每一个元素序列都包含一个收敛于该集合中元素的子序列。重述我们的定理，我们说实数的闭区间是紧集。

[![原书图文，第 96 页](../../scans/p0121/b004.png)](../../scans/p0121/b004.png)

该定理的一个特殊推论是：每一个有界单调数列都收敛。确实，设序列 <img class="inline-scan" src="../notation/p0121/m008.png" alt="原书行内记号" width="348" height="60" style="width:4.054em;height:auto;vertical-align:-0.214em"> 为单调的，例如单调递增。如果该序列也是有界的，那么它必有一个聚点 <img class="inline-scan" src="../../scans/p0121/i019.png" alt="原书行内记号" width="61" height="43" style="width:0.711em;height:auto;vertical-align:-0.035em">；在任意接近 <img class="inline-scan" src="../../scans/p0121/i020.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.023em"> 的地方，必然存在序列的项 <img class="inline-scan" src="../notation/p0121/m009.png" alt="原书行内记号" width="80" height="61" style="width:0.932em;height:auto;vertical-align:-0.203em">，这些项均不超过 <img class="inline-scan" src="../../scans/p0121/i022.png" alt="原书行内记号" width="61" height="55" style="width:0.711em;height:auto;vertical-align:-0.175em">，因为随后的项是递增的。

[![原书图文，第 96 页](../../scans/p0121/b005.png)](../../scans/p0121/b005.png)

并且，若 <img class="inline-scan" src="../notation/p0121/expr-06dc092bc223d8.png" alt="原书行内公式" width="244" height="75" style="width:2.843em;height:auto;vertical-align:-0.238em"> 成立，则对 <img class="inline-scan" src="../notation/p0121/expr-04e08bb108ba33.png" alt="原书行内公式" width="249" height="65" style="width:2.901em;height:auto;vertical-align:-0.098em"> 有 <img class="inline-scan" src="../notation/p0121/expr-0271ae1773683f.png" alt="原书行内公式" width="461" height="78" style="width:5.371em;height:auto;vertical-align:-0.214em">。因此，每一个包含 <img class="inline-scan" src="../../scans/p0121/i023.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.000em"> 的区间都包含几乎所有的 <img class="inline-scan" src="../notation/p0121/m010.png" alt="原书行内记号" width="99" height="61" style="width:1.153em;height:auto;vertical-align:-0.225em">，或者 <img class="inline-scan" src="../notation/p0121/m011.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.004em"> 是序列的极限。

[![原书图文，第 96 页](../../scans/p0121/b006.png)](../../scans/p0121/b006.png)

柯西收敛准则

[![原书图文，第 96 页](../../scans/p0121/b007.png)](../../scans/p0121/b007.png)

数列有界且单调是收敛的充分条件。这一陈述的意义在于，它经常使我们能够在无需预先知道极限值的情况下证明数列极限的存在性；此外，数列的有界性和单调性是在具体应用中通常易于检验的性质。然而，并非每一个收敛的数列都是单调的（尽管它必须有界），因此拥有一个更普遍适用的收敛判别准则是重要的。

<a id="page-122"></a>

## 第 97 页

[原始扫描页](../../scans/p0122.png)

这就是柯西的内在收敛判别法，它是数列极限存在的充分必要条件。

[![原书图文，第 97 页](../../scans/p0122/b001.png)](../../scans/p0122/b001.png)

数列 <img class="inline-scan" src="../notation/p0122/expr-b69d69800a2209.png" alt="原书行内公式" width="447" height="86" style="width:5.473em;height:auto;vertical-align:-0.225em"> 收敛的充要条件是：对每一个正数 <img class="inline-scan" src="../notation/p0122/expr-da6411f8bcca05.png" alt="原书行内公式" width="33" height="37" style="width:0.404em;height:auto;vertical-align:-0.017em">，都存在 <img class="inline-scan" src="../notation/p0122/expr-ee04faaf77f363.png" alt="原书行内公式" width="176" height="62" style="width:2.155em;height:auto;vertical-align:-0.029em">，使得 <img class="inline-scan" src="../notation/p0122/expr-5a91b4366a8eff.png" alt="原书行内公式" width="616" height="82" style="width:7.543em;height:auto;vertical-align:-0.238em"> 中所有大于 <img class="inline-scan" src="../notation/p0122/expr-ae007bb4105d47.png" alt="原书行内公式" width="86" height="62" style="width:1.053em;height:auto;vertical-align:-0.029em"> 的 <img class="inline-scan" src="../notation/p0122/expr-efd9b5bacf817c.png" alt="原书行内公式" width="275" height="65" style="width:3.367em;height:auto;vertical-align:-0.017em"> 均满足该条件。换言之，数列收敛意味着其任意两个下标足够大的元素之间的差值小于 <img class="inline-scan" src="../../scans/p0122/i001.png" alt="原书行内记号" width="32" height="37" style="width:0.373em;height:auto;vertical-align:0.012em">。

我们断言该条件是收敛的必要条件。若 <img class="inline-scan" src="../notation/p0122/m001.png" alt="原书行内记号" width="382" height="81" style="width:4.450em;height:auto;vertical-align:-0.237em"> 成立，则每一个 <img class="inline-scan" src="../notation/p0122/m002.png" alt="原书行内记号" width="79" height="61" style="width:0.920em;height:auto;vertical-align:-0.237em">，当 <img class="inline-scan" src="../notation/p0122/m003.png" alt="原书行内记号" width="42" height="43" style="width:0.489em;height:auto;vertical-align:-0.027em"> 足够大时，与 <img class="inline-scan" src="../notation/p0122/m004.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.004em"> 的差小于 <img class="inline-scan" src="../notation/p0122/m005.png" alt="原书行内记号" width="123" height="84" style="width:1.433em;height:auto;vertical-align:-0.225em">；因此，由三角不等式可知，任意两个这样的值 <img class="inline-scan" src="../../scans/p0122/i007.png" alt="原书行内记号" width="77" height="59" style="width:0.897em;height:auto;vertical-align:-0.210em"> 和 <img class="inline-scan" src="../notation/p0122/m006.png" alt="原书行内记号" width="94" height="61" style="width:1.095em;height:auto;vertical-align:-0.225em"> 彼此之间的差小于 <img class="inline-scan" src="../../scans/p0122/i009.png" alt="原书行内记号" width="49" height="38" style="width:0.571em;height:auto;vertical-align:-0.012em">。反之，考虑

[![原书图文，第 97 页](../../scans/p0122/b002.png)](../../scans/p0122/b002.png)

一个数列，使得对于任意 <img class="inline-scan" src="../notation/p0122/expr-a052b4e7eec7d5.png" alt="原书行内公式" width="218" height="77" style="width:2.540em;height:auto;vertical-align:-0.179em">，当 <img class="inline-scan" src="../notation/p0122/expr-2d9031e8eeed62.png" alt="原书行内公式" width="496" height="91" style="width:5.779em;height:auto;vertical-align:-0.342em"> 对所有充分大的 n 成立时，<img class="inline-scan" src="../notation/p0122/m007.png" alt="原书行内记号" width="85" height="44" style="width:0.990em;height:auto;vertical-align:-0.051em">。此时存在一个值 <img class="inline-scan" src="../notation/p0122/m008.png" alt="原书行内记号" width="72" height="61" style="width:0.839em;height:auto;vertical-align:-0.028em">，使得几乎所有的 <img class="inline-scan" src="../notation/p0122/m009.png" alt="原书行内记号" width="78" height="60" style="width:0.909em;height:auto;vertical-align:-0.238em"> 与 <img class="inline-scan" src="../notation/p0122/m010.png" alt="原书行内记号" width="94" height="61" style="width:1.095em;height:auto;vertical-align:-0.238em"> 的差小于 <img class="inline-scan" src="../../scans/p0122/i014.png" alt="原书行内记号" width="51" height="62" style="width:0.594em;height:auto;vertical-align:-0.023em">。这意味着几乎所有的 <img class="inline-scan" src="../../scans/p0122/i015.png" alt="原书行内记号" width="77" height="59" style="width:0.897em;height:auto;vertical-align:-0.210em"> 都可以被一个长度为 <img class="inline-scan" src="../../scans/p0122/i016.png" alt="原书行内记号" width="59" height="62" style="width:0.687em;height:auto;vertical-align:-0.023em"> 的区间所覆盖。于是，我们可以找到一个足够大的区间，它不仅包含 <img class="inline-scan" src="../notation/p0122/m011.png" alt="原书行内记号" width="111" height="64" style="width:1.293em;height:auto;vertical-align:-0.249em"> 附近的区间，而且包含所有可能位于该区间之外的有限个 <img class="inline-scan" src="../../scans/p0122/i017.png" alt="原书行内记号" width="76" height="59" style="width:0.885em;height:auto;vertical-align:-0.198em">。因此，该序列有界，因而存在聚点 <img class="inline-scan" src="../../scans/p0122/i019.png" alt="原书行内记号" width="60" height="42" style="width:0.699em;height:auto;vertical-align:0.000em">；每一个包含 <img class="inline-scan" src="../../scans/p0122/i020.png" alt="原书行内记号" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.023em"> 的开区间也包含某些 <img class="inline-scan" src="../notation/p0122/m012.png" alt="原书行内记号" width="92" height="61" style="width:1.072em;height:auto;vertical-align:-0.226em">，其 <img class="inline-scan" src="../../scans/p0122/i022.png" alt="原书行内记号" width="82" height="41" style="width:0.955em;height:auto;vertical-align:-0.012em"> 任意大。由于当 <img class="inline-scan" src="../../scans/p0122/i024.png" alt="原书行内记号" width="62" height="54" style="width:0.722em;height:auto;vertical-align:-0.151em"> 充分大时，点 <img class="inline-scan" src="../../scans/p0122/i023.png" alt="原书行内记号" width="76" height="58" style="width:0.885em;height:auto;vertical-align:-0.198em"> 彼此相差任意小，因此关于 <img class="inline-scan" src="../notation/p0122/m013.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.004em"> 的开区间必须包含几乎所有的 <img class="inline-scan" src="../../scans/p0122/i026.png" alt="原书行内记号" width="96" height="59" style="width:1.118em;height:auto;vertical-align:-0.221em">，从而 <img class="inline-scan" src="../../scans/p0122/i027.png" alt="原书行内记号" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.012em"> 是序列的极限。

<img class="inline-scan" src="../../scans/p0122/i028.png" alt="原书行内记号" width="56" height="62" style="width:0.686em;height:auto;vertical-align:-0.269em"> 上确界与下确界。实数有界集具有“最佳可能”的上界和下界，这一点极为重要。一个集合<img class="inline-scan" src="../../scans/p0122/i029.png" alt="原书行内记号" width="50" height="60" style="width:0.583em;height:auto;vertical-align:-0.023em">实数<img class="inline-scan" src="../notation/p0122/m014.png" alt="原书行内记号" width="45" height="41" style="width:0.524em;height:auto;vertical-align:-0.016em">是有界的，如果所有的数都<img class="inline-scan" src="../../scans/p0122/i031.png" alt="原书行内记号" width="51" height="59" style="width:0.594em;height:auto;vertical-align:-0.012em">可以被包含在同一个有限区间内。因此，存在上界，该上界为 <img class="inline-scan" src="../notation/p0122/m015.png" alt="原书行内记号" width="69" height="75" style="width:0.804em;height:auto;vertical-align:-0.180em"> 中的数 <img class="inline-scan" src="../notation/p0122/m016.png" alt="原书行内记号" width="59" height="61" style="width:0.687em;height:auto;vertical-align:-0.028em">，且不被任何 <img class="inline-scan" src="../notation/p0122/m018.png" alt="原书行内记号" width="76" height="62" style="width:0.885em;height:auto;vertical-align:-0.028em"> 中的数 <img class="inline-scan" src="../notation/p0122/m017.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.007em"> 超越。

[![原书图文，第 97 页](../../scans/p0122/b003.png)](../../scans/p0122/b003.png)

对于所有 <img class="inline-scan" src="../notation/p0122/m019.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.005em"> 属于 <img class="inline-scan" src="../notation/p0122/m020.png" alt="原书行内记号" width="66" height="62" style="width:0.769em;height:auto;vertical-align:-0.028em">，同样地，存在 <img class="inline-scan" src="../notation/p0122/m022.png" alt="原书行内记号" width="76" height="62" style="width:0.885em;height:auto;vertical-align:-0.016em"> 的下界 <img class="inline-scan" src="../notation/p0122/m021.png" alt="原书行内记号" width="57" height="62" style="width:0.664em;height:auto;vertical-align:-0.016em">，对于所有 <img class="inline-scan" src="../notation/p0122/m023.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.007em"> 属于 <img class="inline-scan" src="../notation/p0122/m024.png" alt="原书行内记号" width="67" height="63" style="width:0.781em;height:auto;vertical-align:-0.028em">。因此，对于自然数倒数之集 <img class="inline-scan" src="../notation/p0122/m025.png" alt="原书行内记号" width="330" height="80" style="width:3.845em;height:auto;vertical-align:-0.191em"> ...，任何数 <img class="inline-scan" src="../notation/p0122/m026.png" alt="原书行内记号" width="214" height="76" style="width:2.493em;height:auto;vertical-align:-0.168em"> 为上界，任何数 <img class="inline-scan" src="../../scans/p0122/i036.png" alt="原书行内记号" width="243" height="75" style="width:2.831em;height:auto;vertical-align:-0.151em"> 为下界；在此，数 <img class="inline-scan" src="../../scans/p0122/i037.png" alt="原书行内记号" width="51" height="73" style="width:0.594em;height:auto;vertical-align:-0.151em"> 为该集的一个元素，为最小上界，而数 <img class="inline-scan" src="../../scans/p0122/i038.png" alt="原书行内记号" width="59" height="73" style="width:0.687em;height:auto;vertical-align:-0.151em"> 为该集元素的一个聚点，虽非该集成员，却为最大下界。实数集的上确界常称为其上确界，下确界称为其下确界。一般而言，集合的上确界和下确界要么是集合的成员，要么是集合成员序列的极限中的至少一个。

<a id="page-123"></a>

## 第 98 页

[原始扫描页](../../scans/p0123.png)

集合。因为，如果集合 <img class="inline-scan" src="../notation/p0123/m002.png" alt="原书行内记号" width="53" height="62" style="width:0.617em;height:auto;vertical-align:-0.040em"> 的上确界 <img class="inline-scan" src="../notation/p0123/m001.png" alt="原书行内记号" width="41" height="65" style="width:0.478em;height:auto;vertical-align:-0.040em"> 不属于 <img class="inline-scan" src="../notation/p0123/m003.png" alt="原书行内记号" width="68" height="76" style="width:0.792em;height:auto;vertical-align:-0.203em">，那么必然存在 <img class="inline-scan" src="../../scans/p0123/i003.png" alt="原书行内记号" width="50" height="59" style="width:0.583em;height:auto;vertical-align:0.012em"> 的某些元素任意接近 <img class="inline-scan" src="../../scans/p0123/i004.png" alt="原书行内记号" width="61" height="75" style="width:0.711em;height:auto;vertical-align:-0.163em">；否则，我们可以找到比 <img class="inline-scan" src="../../scans/p0123/i006.png" alt="原书行内记号" width="69" height="75" style="width:0.804em;height:auto;vertical-align:-0.163em"> 更小的 <img class="inline-scan" src="../../scans/p0123/i005.png" alt="原书行内记号" width="51" height="60" style="width:0.594em;height:auto;vertical-align:0.000em"> 的上界。因此，我们可以依次从 <img class="inline-scan" src="../notation/p0123/m005.png" alt="原书行内记号" width="54" height="63" style="width:0.629em;height:auto;vertical-align:-0.028em"> 中选取一个数列 <img class="inline-scan" src="../notation/p0123/m004.png" alt="原书行内记号" width="342" height="60" style="width:3.984em;height:auto;vertical-align:-0.203em">，使其越来越接近 <img class="inline-scan" src="../../scans/p0123/i008.png" alt="原书行内记号" width="39" height="62" style="width:0.454em;height:auto;vertical-align:-0.012em">，并收敛于 <img class="inline-scan" src="../../scans/p0123/i009.png" alt="原书行内记号" width="60" height="63" style="width:0.699em;height:auto;vertical-align:-0.023em">。有界集 <img class="inline-scan" src="../notation/p0123/m006.png" alt="原书行内记号" width="53" height="63" style="width:0.617em;height:auto;vertical-align:-0.040em"> 的上确界 <img class="inline-scan" src="../../scans/p0123/i010.png" alt="原书行内记号" width="41" height="42" style="width:0.478em;height:auto;vertical-align:0.000em"> 的存在性，可直接由单调有界数列的收敛性得出。对任意 <img class="inline-scan" src="../../scans/p0123/i012.png" alt="原书行内记号" width="40" height="42" style="width:0.466em;height:auto;vertical-align:0.000em">，定义 <img class="inline-scan" src="../../scans/p0123/i013.png" alt="原书行内记号" width="90" height="75" style="width:1.049em;height:auto;vertical-align:-0.198em"> 为分母为 <img class="inline-scan" src="../notation/p0123/m008.png" alt="原书行内记号" width="96" height="63" style="width:1.118em;height:auto;vertical-align:-0.040em"> 的 <img class="inline-scan" src="../notation/p0123/m007.png" alt="原书行内记号" width="53" height="63" style="width:0.617em;height:auto;vertical-align:-0.050em"> 的最小有理上界。显然，对任意 <img class="inline-scan" src="../notation/p0123/m009.png" alt="原书行内记号" width="43" height="40" style="width:0.501em;height:auto;vertical-align:-0.005em"> 属于 <img class="inline-scan" src="../notation/p0123/m010.png" alt="原书行内记号" width="54" height="62" style="width:0.629em;height:auto;vertical-align:-0.040em"> 且对任意 <img class="inline-scan" src="../../scans/p0123/i017.png" alt="原书行内记号" width="41" height="41" style="width:0.478em;height:auto;vertical-align:-0.035em">，

[![原书图文，第 98 页](../../scans/p0123/b001.png)](../../scans/p0123/b001.png)

因此，<img class="inline-scan" src="../../scans/p0123/i018.png" alt="原书行内记号" width="90" height="76" style="width:1.049em;height:auto;vertical-align:-0.198em"> 构成一个单调递减且有界的数列，它必有一个极限 <img class="inline-scan" src="../../scans/p0123/i019.png" alt="原书行内记号" width="59" height="63" style="width:0.687em;height:auto;vertical-align:-0.023em">。不难看出，<img class="inline-scan" src="../../scans/p0123/i020.png" alt="原书行内记号" width="40" height="62" style="width:0.466em;height:auto;vertical-align:-0.023em"> 是 <img class="inline-scan" src="../../scans/p0123/i021.png" alt="原书行内记号" width="50" height="60" style="width:0.583em;height:auto;vertical-align:0.000em"> 的一个上界，且不存在更小的上界。最大下界的存在性可同样证明。

[![原书图文，第 98 页](../../scans/p0123/b002.png)](../../scans/p0123/b002.png)

f. 有理数的可数性

十九世纪末，人们对有理数有了一个出人意料的发现。这个发现促使格奥尔格·康托尔在 1872 年以后创立集合论。有理数是稠密的，虽然不能按大小次序逐个列出，却可以排列成一个无穷数列 r₁, r₂, …，rₙ, …，使每个有理数恰好出现一次。这样，就能逐一列举或数出所有有理数：第一个、第二个、……、第 n 个、……。当然，这个次序与按数值大小排列的次序全然不同。这一结论同样适用于任意一个区间内的有理数。我们说，有理数是可数的，或者说，它们构成一个可数集。

要证明这一结果，我们只需给出一种将正有理数排成序列的方法。每一个这样的数都可以写成 <img class="inline-scan" src="../notation/p0123/m014.png" alt="原书行内记号" width="139" height="88" style="width:1.619em;height:auto;vertical-align:-0.273em"> 的形式，其中 <img class="inline-scan" src="../notation/p0123/m015.png" alt="原书行内记号" width="52" height="65" style="width:0.606em;height:auto;vertical-align:-0.273em"> 和 <img class="inline-scan" src="../notation/p0123/m016.png" alt="原书行内记号" width="42" height="65" style="width:0.489em;height:auto;vertical-align:-0.273em"> 是自然数。对

[![原书图文，第 98 页](../../scans/p0123/b003.png)](../../scans/p0123/b003.png)

对每一个正整数 <img class="inline-scan" src="../notation/p0123/m017.png" alt="原书行内记号" width="47" height="64" style="width:0.548em;height:auto;vertical-align:-0.005em">，恰有 <img class="inline-scan" src="../notation/p0123/m018.png" alt="原书行内记号" width="204" height="64" style="width:2.377em;height:auto;vertical-align:-0.005em"> 个分数 <img class="inline-scan" src="../notation/p0123/m019.png" alt="原书行内记号" width="119" height="88" style="width:1.386em;height:auto;vertical-align:-0.261em"> 满足 <img class="inline-scan" src="../notation/p0123/expr-0fcf51b40f3c83.png" alt="原书行内公式" width="403" height="86" style="width:4.695em;height:auto;vertical-align:-0.249em">。将这些分数按 <img class="inline-scan" src="../notation/p0123/expr-f693c3b8be5576.png" alt="原书行内公式" width="73" height="65" style="width:0.850em;height:auto;vertical-align:-0.249em"> 递增的顺序排列。依次写出 <img class="inline-scan" src="../notation/p0123/m020.png" alt="原书行内记号" width="413" height="78" style="width:4.812em;height:auto;vertical-align:-0.168em"> 对应的不同数字排列……（见图 <img class="inline-scan" src="../../scans/p0123/i030.png" alt="原书行内记号" width="188" height="79" style="width:2.190em;height:auto;vertical-align:-0.186em">），我们得到一个包含所有正有理数的序列。省略分子和分母有大于 <img class="inline-scan" src="../../scans/p0123/i031.png" alt="原书行内记号" width="53" height="73" style="width:0.617em;height:auto;vertical-align:-0.140em"> 的公因子的分数（因此该分数表示的有理数与之前的某个分数相同），我们得到序列

[![原书图文，第 98 页](../../scans/p0123/b004.png)](../../scans/p0123/b004.png)

<a id="page-124"></a>

## 第 99 页

[原始扫描页](../../scans/p0124.png)

其中每个正有理数恰好出现一次。类似地，包含 <img class="inline-scan" src="../../scans/p0124/i001.png" alt="原书行内记号" width="378" height="62" style="width:4.404em;height:auto;vertical-align:0.000em"> 数或某个特定区间内所有有理数的序列易于构造。

只有借助另一结果，方能恰当地理解这一结果。

[![原书图文，第 99 页](../../scans/p0124/b001.png)](../../scans/p0124/b001.png)

一个基本事实是：所有实数构成的集合并非可数集。¹ 这

图 1.S.1　正有理数的可数性。

这是一个指示，表明实数集比有理数集包含“多得多”的元素，尽管这两个集合都是无限的；因此，可数性确实是集合的一个高度受限的性质。

集合论在数学中起着重要的阐明作用，尽管其在无限制的一般性下使用导致了悖论性结果和争议。然而，这些悖论并不影响构造数学的实质，也不出现在实数集合论中。

### S.2 连续函数的定理 {#chapter-01-s11}

连续函数的若干重要性质是建立在实数的完备性基础之上的。我们回顾一下连续的定义：<img class="inline-scan" src="../../scans/p0124/i003.png" alt="原书行内记号" width="454" height="79" style="width:5.289em;height:auto;vertical-align:-0.198em">在该点处是连续的；

[![原书图文，第 99 页](../../scans/p0124/b002.png)](../../scans/p0124/b002.png)

若对于任意给定的正数 <img class="inline-scan" src="../notation/p0124/expr-8c92c3913c642f.png" alt="原书行内公式" width="34" height="39" style="width:0.396em;height:auto;vertical-align:0.007em">，不等式 <img class="inline-scan" src="../notation/p0124/expr-a52da74a7aaf26.png" alt="原书行内公式" width="613" height="88" style="width:7.142em;height:auto;vertical-align:-0.261em"> 对 <img class="inline-scan" src="../../scans/p0124/i004.png" alt="原书行内记号" width="22" height="31" style="width:0.307em;height:auto;vertical-align:0.251em"> 成立，则对于证明以及关于集合论基本事实的简要一般性讨论，请参阅柯朗和罗宾斯所著的《什么是数学？》，[第 81 页](chapter-01.md#page-106)。

<a id="page-125"></a>

## 第 100 页

[原始扫描页](../../scans/p0125.png)

所有 <img class="inline-scan" src="../notation/p0125/m001.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:0.007em"> 足够接近 <img class="inline-scan" src="../notation/p0125/m002.png" alt="原书行内记号" width="59" height="76" style="width:0.687em;height:auto;vertical-align:-0.156em">，或者，对于所有 <img class="inline-scan" src="../notation/p0125/m003.png" alt="原书行内记号" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.016em"> 与 <img class="inline-scan" src="../notation/p0125/m004.png" alt="原书行内记号" width="39" height="73" style="width:0.454em;height:auto;vertical-align:-0.133em"> 之差小于某个合适的数量 <img class="inline-scan" src="../../scans/p0125/i006.png" alt="原书行内记号" width="57" height="77" style="width:0.664em;height:auto;vertical-align:-0.151em">（该数量通常依赖于 <img class="inline-scan" src="../notation/p0125/m005.png" alt="原书行内记号" width="34" height="39" style="width:0.396em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0125/m006.png" alt="原书行内记号" width="58" height="73" style="width:0.676em;height:auto;vertical-align:-0.145em"> 的选择），在此定义中，仅考虑 <img class="inline-scan" src="../notation/p0125/m007.png" alt="原书行内记号" width="45" height="41" style="width:0.524em;height:auto;vertical-align:-0.005em"> 和 <img class="inline-scan" src="../notation/p0125/m008.png" alt="原书行内记号" width="39" height="72" style="width:0.454em;height:auto;vertical-align:-0.133em"> 的那些值，使得 <img class="inline-scan" src="../notation/p0125/m009.png" alt="原书行内记号" width="59" height="79" style="width:0.687em;height:auto;vertical-align:-0.203em"> 有定义。

关于连续性更简洁的定义，以数列收敛为术语表述如下：<img class="inline-scan" src="../notation/p0125/m010.png" alt="原书行内记号" width="244" height="81" style="width:2.958em;height:auto;vertical-align:-0.223em"> 在点 <img class="inline-scan" src="../notation/p0125/m012.png" alt="原书行内记号" width="406" height="80" style="width:4.921em;height:auto;vertical-align:-0.235em"> 处连续，当且仅当 <img class="inline-scan" src="../notation/p0125/m013.png" alt="原书行内记号" width="229" height="81" style="width:2.776em;height:auto;vertical-align:-0.247em"> 对于

[![原书图文，第 100 页](../../scans/p0125/b001.png)](../../scans/p0125/b001.png)

每一个序列 <img class="inline-scan" src="../../scans/p0125/i010.png" alt="原书行内记号" width="338" height="57" style="width:3.938em;height:auto;vertical-align:-0.175em"> 以 <img class="inline-scan" src="../../scans/p0125/i011.png" alt="原书行内记号" width="38" height="71" style="width:0.443em;height:auto;vertical-align:-0.105em"> 为极限（其中再次取值 <img class="inline-scan" src="../notation/p0125/m014.png" alt="原书行内记号" width="44" height="41" style="width:0.513em;height:auto;vertical-align:-0.005em">……和 <img class="inline-scan" src="../notation/p0125/m015.png" alt="原书行内记号" width="40" height="74" style="width:0.466em;height:auto;vertical-align:-0.145em"> 属于 <img class="inline-scan" src="../../scans/p0125/i013.png" alt="原书行内记号" width="99" height="79" style="width:1.153em;height:auto;vertical-align:-0.198em"> 的域）这两个定义之间的等价性已在第 <img class="inline-scan" src="../../scans/p0125/i014.png" alt="原书行内记号" width="327" height="83" style="width:3.810em;height:auto;vertical-align:-0.280em"> 节中予以证明。我们在一个区间内称其为连续的<img class="inline-scan" src="../../scans/p0125/i016.png" alt="原书行内记号" width="118" height="79" style="width:1.375em;height:auto;vertical-align:-0.210em">在每一点处是连续的

[![原书图文，第 100 页](../../scans/p0125/b002.png)](../../scans/p0125/b002.png)

的区间内。所谓 f(x) 一致连续，是说给定 ε &gt; 0 后，只要 x 与 ξ 足够接近，就有 |f(x) − f(ξ)| &lt; ε，无论这两点位于区间何处。因此，<img class="inline-scan" src="../notation/p0125/m016.png" alt="原书行内记号" width="59" height="86" style="width:0.687em;height:auto;vertical-align:-0.272em"> 是均匀连续的，如果定义连续性时出现的数量 <img class="inline-scan" src="../notation/p0125/m017.png" alt="原书行内记号" width="40" height="64" style="width:0.466em;height:auto;vertical-align:-0.004em"> 能够独立于 <img class="inline-scan" src="../notation/p0125/expr-8678b5981bbe80.png" alt="原书行内公式" width="175" height="85" style="width:2.039em;height:auto;vertical-align:-0.260em"> 被选取：对于每一个 <img class="inline-scan" src="../notation/p0125/expr-1efab694ec4bbf.png" alt="原书行内公式" width="200" height="69" style="width:2.330em;height:auto;vertical-align:-0.085em">，都存在一个 <img class="inline-scan" src="../notation/p0125/expr-a62fe3f9587891.png" alt="原书行内公式" width="462" height="80" style="width:5.383em;height:auto;vertical-align:-0.190em">，使得只要 <img class="inline-scan" src="../notation/p0125/expr-87ff0fdb1377dd.png" alt="原书行内公式" width="433" height="81" style="width:5.045em;height:auto;vertical-align:-0.190em"> 成立，就有 <img class="inline-scan" src="../notation/p0125/expr-d7537f886aa553.png" alt="原书行内公式" width="614" height="88" style="width:7.153em;height:auto;vertical-align:-0.272em"> 成立。从实际应用的角度来看，这意味着如果我们将 <a class="formula-context" data-focus="0.73436,0.85048,0.74647,0.99804" href="../../scans/p0125/b002.png" aria-label="在原书图中定位此式">见原式</a> 定义的区间分割成足够多的相等子区间，那么 f 在每个子区间内的变化量都小于预先指定的 <img class="inline-scan" src="../notation/p0125/m018.png" alt="原书行内记号" width="34" height="39" style="width:0.396em;height:auto;vertical-align:-0.005em">。在任一点上，<img class="inline-scan" src="../notation/p0125/m019.png" alt="原书行内记号" width="60" height="87" style="width:0.699em;height:auto;vertical-align:-0.273em"> 的值与同一子区间内其他任一点的函数值之差的绝对值都小于 <img class="inline-scan" src="../../scans/p0125/i023.png" alt="原书行内记号" width="31" height="35" style="width:0.361em;height:auto;vertical-align:0.023em">。

[![原书图文，第 100 页](../../scans/p0125/b003.png)](../../scans/p0125/b003.png)

我们现在证明：每一个在闭区间 <img class="inline-scan" src="../notation/p0125/m020.png" alt="原书行内记号" width="135" height="59" style="width:1.636em;height:auto;vertical-align:-0.041em"> 上连续的函数 <img class="inline-scan" src="../notation/p0125/m021.png" alt="原书行内记号" width="174" height="80" style="width:2.109em;height:auto;vertical-align:-0.223em"> 在该区间上一致连续。

若函数在 <img class="inline-scan" src="../../scans/p0125/i025.png" alt="原书行内记号" width="194" height="77" style="width:2.260em;height:auto;vertical-align:-0.186em"> 上不一致连续，则必存在一个固定的

[![原书图文，第 100 页](../../scans/p0125/b004.png)](../../scans/p0125/b004.png)

<a class="formula-context" data-focus="0.01157,0.00000,0.09041,0.33126" href="../../scans/p0125/b004.png" aria-label="在原书图中定位此式">见原式</a> 且点 <img class="inline-scan" src="../notation/p0125/expr-3c3fca05b5b355.png" alt="原书行内公式" width="133" height="77" style="width:1.550em;height:auto;vertical-align:-0.179em"> 在 <img class="inline-scan" src="../notation/p0125/expr-3bcb6aac775a3a.png" alt="原书行内公式" width="173" height="79" style="width:2.016em;height:auto;vertical-align:-0.202em"> 中任意接近彼此，对于其中 <img class="inline-scan" src="../notation/p0125/m022.png" alt="原书行内记号" width="635" height="88" style="width:7.612em;height:auto;vertical-align:-0.316em">。那么，对于每一个 <img class="inline-scan" src="../notation/p0125/m023.png" alt="原书行内记号" width="42" height="44" style="width:0.503em;height:auto;vertical-align:-0.016em">，总可以在 <img class="inline-scan" src="../notation/p0125/expr-7195069cd9e9f8.png" alt="原书行内公式" width="174" height="79" style="width:2.027em;height:auto;vertical-align:-0.168em"> 中选取点 <a class="formula-context" data-focus="0.10249,0.66319,0.11678,1.00000" href="../../scans/p0125/b004.png" aria-label="在原书图中定位此式">见原式</a>、<img class="inline-scan" src="../notation/p0125/expr-529dad8e714a61.png" alt="原书行内公式" width="40" height="72" style="width:0.466em;height:auto;vertical-align:-0.098em">……，使得 <a class="formula-context" data-focus="0.43218,0.66319,0.49852,1.00000" href="../../scans/p0125/b004.png" aria-label="在原书图中定位此式">见原式</a>、<img class="inline-scan" src="../notation/p0125/expr-008f27a715b5ac.png" alt="原书行内公式" width="205" height="81" style="width:2.388em;height:auto;vertical-align:-0.180em">……<a class="formula-context" data-focus="0.61655,0.66319,0.79054,1.00000" href="../../scans/p0125/b004.png" aria-label="在原书图中定位此式">见原式</a>……<img class="inline-scan" src="../notation/p0125/expr-dd528ec02e656b.png" alt="原书行内公式" width="132" height="74" style="width:1.538em;height:auto;vertical-align:-0.086em">……<img class="inline-scan" src="../notation/p0125/expr-611dd448b8417e.png" alt="原书行内公式" width="262" height="85" style="width:3.052em;height:auto;vertical-align:-0.180em">。由于 <img class="inline-scan" src="../notation/p0125/m024.png" alt="原书行内记号" width="45" height="41" style="width:0.524em;height:auto;vertical-align:-0.028em">……构成一个有界数列，因此可以找到其一个子列收敛于区间内的某一点 <img class="inline-scan" src="../../scans/p0125/i027.png" alt="原书行内记号" width="42" height="59" style="width:0.489em;height:auto;vertical-align:-0.221em">（利用闭区间的紧性）。相应的值 <img class="inline-scan" src="../notation/p0125/m025.png" alt="原书行内记号" width="40" height="72" style="width:0.466em;height:auto;vertical-align:-0.121em"> 也会收敛于 <img class="inline-scan" src="../notation/p0125/m026.png" alt="原书行内记号" width="74" height="64" style="width:0.862em;height:auto;vertical-align:-0.238em">，因为 <img class="inline-scan" src="../notation/p0125/m027.png" alt="原书行内记号" width="58" height="78" style="width:0.676em;height:auto;vertical-align:-0.191em"> 在 <img class="inline-scan" src="../notation/p0125/m028.png" alt="原书行内记号" width="65" height="62" style="width:0.757em;height:auto;vertical-align:-0.238em"> 处连续，我们会发现 <img class="inline-scan" src="../notation/p0125/m029.png" alt="原书行内记号" width="140" height="61" style="width:1.631em;height:auto;vertical-align:-0.203em"> <img class="inline-scan" src="../notation/p0125/m030.png" alt="原书行内记号" width="248" height="81" style="width:2.889em;height:auto;vertical-align:-0.203em"> 对于趋于无穷大的子序列 <img class="inline-scan" src="../notation/p0125/m032.png" alt="原书行内记号" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.016em"> 成立 <img class="inline-scan" src="../notation/p0125/m031.png" alt="原书行内记号" width="401" height="82" style="width:4.672em;height:auto;vertical-align:-0.214em">，其

[![原书图文，第 100 页](../../scans/p0125/b005.png)](../../scans/p0125/b005.png)

若 <img class="inline-scan" src="../notation/p0125/expr-e2dbf32ae69aaf.png" alt="原书行内公式" width="439" height="87" style="width:5.115em;height:auto;vertical-align:-0.273em"> 且 <a class="formula-context" data-focus="0.41336,0.00000,0.49337,1.00000" href="../../scans/p0125/b005.png" aria-label="在原书图中定位此式">见原式</a> 对所有 <img class="inline-scan" src="../notation/p0125/expr-c78be43bdb9a29.png" alt="原书行内公式" width="60" height="44" style="width:0.699em;height:auto;vertical-align:-0.005em"> 成立，则不可能。介值定理断言：若函数 <img class="inline-scan" src="../notation/p0125/m033.png" alt="原书行内记号" width="152" height="80" style="width:1.771em;height:auto;vertical-align:-0.180em"> 在区间 <img class="inline-scan" src="../../scans/p0125/i036.png" alt="原书行内记号" width="462" height="80" style="width:5.383em;height:auto;vertical-align:-0.210em"> 上连续，<img class="inline-scan" src="../notation/p0125/m034.png" alt="原书行内记号" width="444" height="81" style="width:5.173em;height:auto;vertical-align:-0.191em"> 为任意值，<img class="inline-scan" src="../notation/p0125/m035.png" alt="原书行内记号" width="173" height="82" style="width:2.016em;height:auto;vertical-align:-0.180em"> <img class="inline-scan" src="../../scans/p0125/i038.png" alt="原书行内记号" width="482" height="80" style="width:5.616em;height:auto;vertical-align:-0.210em"> 为某个合适的 <img class="inline-scan" src="../notation/p0125/m036.png" alt="原书行内记号" width="39" height="73" style="width:0.454em;height:auto;vertical-align:-0.121em">，介于 <img class="inline-scan" src="../notation/p0125/m037.png" alt="原书行内记号" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.016em"> 与 <img class="inline-scan" src="../notation/p0125/m038.png" alt="原书行内记号" width="60" height="66" style="width:0.699em;height:auto;vertical-align:-0.016em"> 之间，因此，若存在 <img class="inline-scan" src="../notation/p0125/m039.png" alt="原书行内记号" width="142" height="82" style="width:1.654em;height:auto;vertical-align:-0.215em"> 解 <img class="inline-scan" src="../notation/p0125/m040.png" alt="原书行内记号" width="39" height="73" style="width:0.454em;height:auto;vertical-align:-0.121em"> 方程 <img class="inline-scan" src="../../scans/p0125/i041.png" alt="原书行内记号" width="320" height="81" style="width:3.728em;height:auto;vertical-align:-0.198em">，则当能够给出两个

[![原书图文，第 100 页](../../scans/p0125/b006.png)](../../scans/p0125/b006.png)

满足 <img class="inline-scan" src="../notation/p0125/expr-11af6acbb5c882.png" alt="原书行内公式" width="321" height="82" style="width:3.740em;height:auto;vertical-align:-0.238em"> 和 <img class="inline-scan" src="../notation/p0125/expr-a2dbf38b01cd55.png" alt="原书行内公式" width="322" height="82" style="width:3.751em;height:auto;vertical-align:-0.226em"> 分别成立的 <img class="inline-scan" src="../notation/p0125/expr-f60ad522d86582.png" alt="原书行内公式" width="42" height="44" style="width:0.489em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0125/expr-7247e72c787a83.png" alt="原书行内公式" width="42" height="64" style="width:0.489em;height:auto;vertical-align:-0.028em"> 的值。这立即意味着：若 <img class="inline-scan" src="../notation/p0125/m041.png" alt="原书行内记号" width="60" height="81" style="width:0.699em;height:auto;vertical-align:-0.225em"> 连续且单调，则存在唯一确定的反函数，正如我们此前所见 <img class="inline-scan" src="../notation/p0125/m042.png" alt="原书行内记号" width="264" height="87" style="width:3.076em;height:auto;vertical-align:-0.260em">。

<a id="page-126"></a>

## 第 101 页

[原始扫描页](../../scans/p0126.png)

为证明介值定理，设 a < b，f(a) = α，f(b) = β，且 α < γ < β。记区间 [a, b] 中满足 f(x) < γ 的所有点 x 构成的集合为 S。S 有界，其上确界 ξ 也属于闭区间 [a, b]。当 ξ < x ≤ b 时，有 f(x) ≥ γ。点 ξ 或属于 S，或是 S 中一列点 xₙ 的极限。

在第一种情形下，f(ξ) < γ。由于 f(b) > γ，必有 ξ < b。于是，在 ξ 与 b 之间存在任意接近 ξ 的点 x，使 f(x) ≥ γ。这与 f 在 ξ 处连续且 f(ξ) < γ 相矛盾。在第二种情形下，f(ξ) ≥ γ，又由 f(xₙ) < γ 和 lim<sub>n→∞</sub> xₙ = ξ 得到 f(ξ) ≤ γ。既然已排除了 f(ξ) < γ 的可能，必有 f(ξ) = γ。

连续函数 f(x) 在闭区间 [a, b] 上的第三个基本性质是**存在最大值**，也就是说，区间中存在一点 ξ，使得对所有 x ∈ [a, b] 都有 f(x) ≤ f(ξ)。同理，f 也在区间中的某一点 η 取得**最小值**，即所有 x ∈ [a, b] 都满足 f(x) ≥ f(η)。这里要求区间是闭的很重要。例如，函数 f(x) = x 和 f(x) = 1/x 在开区间 0 < x < 1 上连续，却都没有最大值。最大值可能恰好在端点取得；若 f 在端点不连续，它也可能根本不存在。

为证明这一性质，先注意到在 [a, b] 上连续的函数 f 必然**有界**，即组成值域 S 的所有 f(x) 都落在某个有限区间内。事实上，由 f 的一致连续性，可在区间内选出有限个点 x₁, x₂, …, xₙ，使区间中任一点 x 的函数值 f(x) 与 f(x₁), f(x₂), …, f(xₙ) 中的某一个相差小于 1。这有限个函数值可以全部放在一个有限区间内。因此函数值的集合 S 有界，有上确界 M。M 就是使区间 [a, b] 中所有 x 都满足 f(x) ≤ M 的最小数。

M 或者属于 S，或者是 S 中某个数列的极限。在第一种情形下，[a, b] 中存在 ξ 使 f(ξ) = M。在第二种情形下，[a, b] 中存在一个数列 xₙ，使 lim<sub>n→∞</sub> f(xₙ) = M。于是我们可以找到 xₙ 的一个子列，它收敛于 [a, b] 中的一点 ξ。由 f 在 ξ 处的连续性，仍有 f(ξ) = M。显然，f(ξ) 就是 f 的最大值。

### S.3 极坐标 {#chapter-01-s12}

在第 1 章中，我们用曲线来几何地表示函数。解析几何的步骤与此相反：从曲线出发，用函数来表示它，例如用一个函数

<a id="page-127"></a>

## 第 102 页

[原始扫描页](../../scans/p0127.png)

将曲线上一点的某个坐标表示为另一个坐标的函数。这种观点自然地使我们除了之前所限制的直角坐标外，去考虑其他坐标系统，这些系统可能更适合于表示几何给定的曲线。最重要的例子是

[![原书图文，第 102 页](../../scans/p0127/b001.png)](../../scans/p0127/b001.png)

点 <img class="inline-scan" src="../notation/p0127/m003.png" alt="原书行内记号" width="57" height="61" style="width:0.664em;height:auto;vertical-align:-0.004em"> 的极坐标 <img class="inline-scan" src="../notation/p0127/m001.png" alt="原书行内记号" width="125" height="80" style="width:1.456em;height:auto;vertical-align:-0.179em"> 与直角坐标 <img class="inline-scan" src="../notation/p0127/m002.png" alt="原书行内记号" width="140" height="60" style="width:1.631em;height:auto;vertical-align:-0.213em"> 由这些等式联系起来，其几何意义见图 1.S.2。¹

图 1.S.2　极坐标。

例如，我们考虑双纽线。这在几何上被定义为满足如下条件的点的轨迹：点 <img class="inline-scan" src="../../scans/p0127/i001.png" alt="原书行内记号" width="54" height="59" style="width:0.629em;height:auto;vertical-align:-0.035em"> 到两个定点 <img class="inline-scan" src="../notation/p0127/m007.png" alt="原书行内记号" width="81" height="77" style="width:0.944em;height:auto;vertical-align:-0.214em"> 和 <img class="inline-scan" src="../notation/p0127/m008.png" alt="原书行内记号" width="79" height="77" style="width:0.920em;height:auto;vertical-align:-0.214em"> 的距离 <img class="inline-scan" src="../notation/p0127/m005.png" alt="原书行内记号" width="61" height="60" style="width:0.711em;height:auto;vertical-align:-0.214em"> 与 <img class="inline-scan" src="../notation/p0127/m006.png" alt="原书行内记号" width="60" height="60" style="width:0.699em;height:auto;vertical-align:-0.214em"> 的乘积，在采用直角坐标 <img class="inline-scan" src="../notation/p0127/expr-56776b9feeccb4.png" alt="原书行内公式" width="469" height="77" style="width:5.464em;height:auto;vertical-align:-0.191em"> 和 <img class="inline-scan" src="../notation/p0127/expr-d50c05c59d2f95.png" alt="原书行内公式" width="547" height="77" style="width:6.373em;height:auto;vertical-align:-0.191em"> 时，等于常数 <img class="inline-scan" src="../notation/p0127/m009.png" alt="原书行内记号" width="205" height="81" style="width:2.388em;height:auto;vertical-align:-0.214em">。图 <img class="inline-scan" src="../notation/p0127/m010.png" alt="原书行内记号" width="212" height="79" style="width:2.470em;height:auto;vertical-align:-0.214em"> 所示。由于

[![原书图文，第 102 页](../../scans/p0127/b002.png)](../../scans/p0127/b002.png)

一个简单计算给出了摆线方程的形式

[![原书图文，第 102 页](../../scans/p0127/b003.png)](../../scans/p0127/b003.png)

引入极坐标系，我们得到

[![原书图文，第 102 页](../../scans/p0127/b004.png)](../../scans/p0127/b004.png)

<img class="inline-scan" src="../../scans/p0127/i004.png" alt="原书行内记号" width="20" height="30" style="width:0.276em;height:auto;vertical-align:0.262em">极坐标并不完全由点 <img class="inline-scan" src="../../scans/p0127/i005.png" alt="原书行内记号" width="60" height="51" style="width:0.828em;height:auto;vertical-align:-0.014em"> 确定。除了 <img class="inline-scan" src="../notation/p0127/m011.png" alt="原书行内记号" width="51" height="67" style="width:0.703em;height:auto;vertical-align:-0.156em"> 之外，任何角度 <img class="inline-scan" src="../notation/p0127/m012.png" alt="原书行内记号" width="497" height="69" style="width:6.855em;height:auto;vertical-align:-0.184em">……都可以被视为点 <img class="inline-scan" src="../../scans/p0127/i008.png" alt="原书行内记号" width="64" height="51" style="width:0.883em;height:auto;vertical-align:0.028em"> 的极角。

<a id="page-128"></a>

## 第 103 页

[原始扫描页](../../scans/p0128.png)

[![原书图文，第 103 页](../../scans/p0128/b001.png)](../../scans/p0128/b001.png)

图 1.S.3　双纽线。

除以 <img class="inline-scan" src="../../scans/p0128/i001.png" alt="原书行内记号" width="59" height="60" style="width:0.687em;height:auto;vertical-align:0.000em"> 并利用一个简单的三角公式，它变为

[![原书图文，第 103 页](../../scans/p0128/b002.png)](../../scans/p0128/b002.png)

因此，双纽线方程在极坐标系中比在直角坐标系中更为简单。

### S.4 关于复数的说明 {#chapter-01-s13}

[![S.4 关于复数的说明](../../scans/p0128/b003.png)](../../scans/p0128/b003.png)

我们的研究将主要建立在实数系之上。然而，为了便于在<img class="inline-scan" src="../notation/p0128/m001.png" alt="原书行内记号" width="168" height="74" style="width:1.957em;height:auto;vertical-align:-0.167em">和<img class="inline-scan" src="../notation/p0128/m002.png" alt="原书行内记号" width="61" height="77" style="width:0.711em;height:auto;vertical-align:-0.179em">章中讨论，我们提醒读者，代数问题促使数的概念得到了更广泛的扩展，即复数。从自然数到实数的进展，源于消除特殊现象的愿望，并使得某些运算——如减法、除法以及点与数之间的对应——始终成为可能。同样，由于要求每一个二次方程，事实上每一个代数方程都有解，我们不得不引入复数。例如，如果我们希望方程

[![原书图文，第 103 页](../../scans/p0128/b004.png)](../../scans/p0128/b004.png)

要使其有根，我们不得不引入新符号 <img class="inline-scan" src="../notation/p0128/m003.png" alt="原书行内记号" width="25" height="60" style="width:0.291em;height:auto;vertical-align:-0.028em"> 和 <img class="inline-scan" src="../notation/p0128/m004.png" alt="原书行内记号" width="99" height="60" style="width:1.153em;height:auto;vertical-align:-0.028em"> 作为根。（正如复变函数理论中所展示的，这足以保证每一个代数方程都有根）

[![原书图文，第 103 页](../../scans/p0128/b005.png)](../../scans/p0128/b005.png)

解。<img class="inline-scan" src="../notation/p0128/m005.png" alt="原书行内记号" width="52" height="81" style="width:0.606em;height:auto;vertical-align:-0.249em"> 1 代数方程的形式为 <img class="inline-scan" src="../notation/p0128/expr-2669df21ec992a.png" alt="原书行内公式" width="287" height="66" style="width:3.914em;height:auto;vertical-align:-0.182em">，其中 <img class="inline-scan" src="../notation/p0128/expr-98c9ad9395f5e3.png" alt="原书行内公式" width="50" height="53" style="width:0.682em;height:auto;vertical-align:-0.018em"> 是复系数多项式。

<a id="page-129"></a>

## 第 104 页

[原始扫描页](../../scans/p0129.png)

设 <i>a</i> 和 <i>b</i> 是普通实数，**复数** <i>c</i> = <i>a</i> + <i>ib</i> 表示一对数 (<i>a</i>, <i>b</i>)。对这样的数作运算时遵循以下规则：把符号 <i>i</i> 当作未定量，对复数作加、乘、除运算；再利用等式 <i>i</i>² = −1 化简，把高于一次的 <i>i</i> 的幂全部消去，只留下 <i>a</i> + <i>ib</i> 形式的表达式。实数包含在复数之中，对应于 <i>b</i> = 0 的特例。

我们假定读者已经对复数有所了解。这里仍要强调一个特别重要的关系，它可以借助复数的几何表示或三角表示来说明。

[![图 1.S.4　复数及其共轭复数的几何表示](../scans/zh-edited/129-complex-conjugate.png)](../scans/zh-edited/129-complex-conjugate.png)

图 1.S.4　复数 <i>x</i> + <i>yi</i> 及其共轭复数的几何表示。

设 <i>c</i> = <i>x</i> + <i>iy</i> 是一个复数。我们用直角坐标系中坐标为 (<i>x</i>, <i>y</i>) 的点 <i>P</i> 来表示它。利用 <i>x</i> = <i>r</i> cos θ、<i>y</i> = <i>r</i> sin θ，可以引入极坐标 <i>r</i>、θ（参见[第 101 页](chapter-01.md#page-126)）来代替直角坐标 <i>x</i>、<i>y</i>。其中 <i>r</i> = √(<i>x</i>² + <i>y</i>²) 是点 <i>P</i> 到原点的距离，θ 是 <i>x</i> 轴正半轴与线段 <i>OP</i> 的夹角。复数 <i>c</i> 于是可以写成

[![复数的三角表示](../scans/zh-edited/129-polar-form.png)](../scans/zh-edited/129-polar-form.png)

角 θ 称为复数 <i>c</i> 的**辐角**，量 <i>r</i> 称为它的绝对值或**模**，也记作 |<i>c</i>|。共轭复数 <i>c̄</i> = <i>x</i> − <i>iy</i> 显然具有相同的模，而其辐角为 −θ（图 1.S.4）。

<a id="page-130"></a>

## 第 105 页

[原始扫描页](../../scans/p0130.png)

[![原书图文，第 105 页](../../scans/p0130/b001.png)](../../scans/p0130/b001.png)

若采用这种三角表示法，复数的乘法便具有特别简单的形式，因为此时

[![原书图文，第 105 页](../../scans/p0130/b002.png)](../../scans/p0130/b002.png)

利用三角函数的加法定理，上式变为

图 1.S.5　n 次单位根（图中 n = 16）。

因此，两复数相乘时，其模相乘，辐角相加。由此得到一个引人注目的公式

[![原书图文，第 105 页](../../scans/p0130/b003.png)](../../scans/p0130/b003.png)

通常称为 <img class="inline-scan" src="../notation/p0130/m001.png" alt="原书行内记号" width="433" height="63" style="width:5.045em;height:auto;vertical-align:-0.051em"> 定理。它使我们得到如下关系：例如，对于正整数 <img class="inline-scan" src="../notation/p0130/m003.png" alt="原书行内记号" width="70" height="58" style="width:0.816em;height:auto;vertical-align:-0.168em">，方程 <img class="inline-scan" src="../notation/p0130/m002.png" alt="原书行内记号" width="235" height="64" style="width:2.738em;height:auto;vertical-align:-0.005em"> 的根（即所谓的单位根）是

[![原书图文，第 105 页](../../scans/p0130/b004.png)](../../scans/p0130/b004.png)

<a id="page-131"></a>

## 第 106 页

[原始扫描页](../../scans/p0131.png)

几何上，对应于单位根的点构成一个内接于原点半径为 <img class="inline-scan" src="../notation/p0131/m001.png" alt="原书行内记号" width="26" height="64" style="width:0.315em;height:auto;vertical-align:-0.005em"> 的正 <img class="inline-scan" src="../../scans/p0131/i001.png" alt="原书行内记号" width="202" height="66" style="width:2.448em;height:auto;vertical-align:-0.279em"> 的顶点。

最后，如果我们想象等式左边的表达式，

[![原书图文，第 106 页](../../scans/p0131/b001.png)](../../scans/p0131/b001.png)

如果用二项式定理展开等式 (cos θ + i sin θ)ⁿ = cos nθ + i sin nθ 的左端，再将实部和虚部分开，就可把 cos nθ 和 sin nθ 表为 sin θ 与 cos θ 的幂及其乘积的和。

[![原书图文，第 106 页](../../scans/p0131/b002.png)](../../scans/p0131/b002.png)

### 习题 {#chapter-01-s14}

[![习题](../../scans/p0131/b003.png)](../../scans/p0131/b003.png)

[![原书图文，第 106 页](../../scans/p0131/b004.png)](../../scans/p0131/b004.png)

第 1.1 节 a，第 2 页 <img class="inline-scan" src="../notation/p0131/expr-ab048ac6f0ec13.png" alt="原书行内公式" width="184" height="72" style="width:2.230em;height:auto;vertical-align:-0.163em">如果 <img class="inline-scan" src="../notation/p0131/expr-4804b5f6307ed7.png" alt="原书行内公式" width="41" height="41" style="width:0.497em;height:auto;vertical-align:-0.005em"> 是有理数，且 <img class="inline-scan" src="../notation/p0131/expr-947f2f0b796fcc.png" alt="原书行内公式" width="41" height="38" style="width:0.497em;height:auto;vertical-align:0.031em"> 是无理数，证明 <img class="inline-scan" src="../notation/p0131/expr-1f3d80b96823b9.png" alt="原书行内公式" width="193" height="54" style="width:2.339em;height:auto;vertical-align:-0.102em"> 是无理数；如果 <img class="inline-scan" src="../notation/p0131/m006.png" alt="原书行内记号" width="213" height="70" style="width:2.582em;height:auto;vertical-align:-0.175em"> 成立，则 <img class="inline-scan" src="../notation/p0131/m007.png" alt="原书行内记号" width="88" height="45" style="width:1.067em;height:auto;vertical-align:-0.029em"> 是无理数。

<img class="inline-scan" src="../../scans/p0131/i005.png" alt="原书行内记号" width="86" height="70" style="width:1.042em;height:auto;vertical-align:-0.158em"> 证明：在任意两个有理数之间至少存在一个无理数，从而存在无穷多个。

<img class="inline-scan" src="../../scans/p0131/i009.png" alt="原书行内记号" width="59" height="56" style="width:0.715em;height:auto;vertical-align:-0.024em"> 证明下列数不是有理数：<img class="inline-scan" src="../../scans/p0131/i010.png" alt="原书行内记号" width="560" height="89" style="width:6.788em;height:auto;vertical-align:-0.194em">

[![原书图文，第 106 页](../../scans/p0131/b005.png)](../../scans/p0131/b005.png)

其中整数 <img class="inline-scan" src="../notation/p0131/expr-ee9c26de634dd9.png" alt="原书行内公式" width="40" height="41" style="width:0.485em;height:auto;vertical-align:-0.029em"> 不是完全平方数，即不是某个整数的平方。<img class="inline-scan" src="../notation/p0131/m008.png" alt="原书行内记号" width="531" height="90" style="width:6.436em;height:auto;vertical-align:-0.175em"> 其中 <img class="inline-scan" src="../notation/p0131/m009.png" alt="原书行内记号" width="40" height="48" style="width:0.485em;height:auto;vertical-align:-0.102em"> 不是 <img class="inline-scan" src="../notation/p0131/m010.png" alt="原书行内记号" width="120" height="80" style="width:1.455em;height:auto;vertical-align:-0.296em"> 次完全幂。

<img class="inline-scan" src="../../scans/p0131/i011.png" alt="原书行内记号" width="220" height="72" style="width:2.667em;height:auto;vertical-align:-0.133em"> 证明：对于任何具有整数系数的多项式的有理根，

[![原书图文，第 106 页](../../scans/p0131/b006.png)](../../scans/p0131/b006.png)

若写成最简分数为 <img class="inline-scan" src="../notation/p0131/expr-598308c383529b.png" alt="原书行内公式" width="129" height="83" style="width:1.564em;height:auto;vertical-align:-0.260em">，则分子 <img class="inline-scan" src="../notation/p0131/expr-12eeba81a24da6.png" alt="原书行内公式" width="51" height="62" style="width:0.618em;height:auto;vertical-align:-0.296em"> 是 <img class="inline-scan" src="../notation/p0131/expr-3b020a2f4cc864.png" alt="原书行内公式" width="67" height="59" style="width:0.812em;height:auto;vertical-align:-0.272em"> 的因子，分母 <img class="inline-scan" src="../notation/p0131/expr-5c1def3e34d1ba.png" alt="原书行内公式" width="41" height="63" style="width:0.497em;height:auto;vertical-align:-0.247em"> 是 <img class="inline-scan" src="../notation/p0131/expr-88e5d074fa4371.png" alt="原书行内公式" width="91" height="55" style="width:1.103em;height:auto;vertical-align:-0.175em"> 的因子（这一准则使我们能够求出所有的有理实根，从而证明其他实根为无理数。）

<img class="inline-scan" src="../notation/p0131/m011.png" alt="原书行内记号" width="89" height="74" style="width:1.079em;height:auto;vertical-align:-0.174em"> 证明 <img class="inline-scan" src="../notation/p0131/m012.png" alt="原书行内记号" width="339" height="82" style="width:4.109em;height:auto;vertical-align:-0.101em"> 和 <img class="inline-scan" src="../notation/p0131/m013.png" alt="原书行内记号" width="348" height="84" style="width:4.218em;height:auto;vertical-align:-0.137em"> 的无理数性

<a id="page-132"></a>

## 第 107 页

[原始扫描页](../../scans/p0132.png)

第 <img class="inline-scan" src="../notation/p0132/m001.png" alt="原书行内记号" width="144" height="69" style="width:1.878em;height:auto;vertical-align:-0.161em"> 节，第 <img class="inline-scan" src="../notation/p0132/m002.png" alt="原书行内记号" width="38" height="57" style="width:0.496em;height:auto;vertical-align:-0.004em"> <img class="inline-scan" src="../notation/p0132/m003.png" alt="原书行内记号" width="58" height="58" style="width:0.757em;height:auto;vertical-align:-0.056em"> 页。设 <img class="inline-scan" src="../notation/p0132/m004.png" alt="原书行内记号" width="84" height="70" style="width:1.096em;height:auto;vertical-align:-0.187em"> 表示整数部分，即 <img class="inline-scan" src="../notation/p0132/m005.png" alt="原书行内记号" width="153" height="73" style="width:1.996em;height:auto;vertical-align:-0.200em">，亦即 <img class="inline-scan" src="../notation/p0132/m006.png" alt="原书行内记号" width="85" height="71" style="width:1.109em;height:auto;vertical-align:-0.161em"> 是满足……的整数。

[![原书图文，第 107 页](../../scans/p0132/b001.png)](../../scans/p0132/b001.png)

设 <img class="inline-scan" src="../notation/p0132/m007.png" alt="原书行内记号" width="274" height="78" style="width:3.543em;height:auto;vertical-align:-0.302em"> 与 <img class="inline-scan" src="../notation/p0132/m008.png" alt="原书行内记号" width="1357" height="81" style="width:17.547em;height:auto;vertical-align:-0.289em">、…、<img class="inline-scan" src="../notation/p0132/m009.png" alt="原书行内记号" width="313" height="75" style="width:4.047em;height:auto;vertical-align:-0.250em"> 适用于 <img class="inline-scan" src="../notation/p0132/m010.png" alt="原书行内记号" width="380" height="69" style="width:4.957em;height:auto;vertical-align:-0.187em">。验证 <img class="inline-scan" src="../notation/p0132/m011.png" alt="原书行内记号" width="42" height="38" style="width:0.548em;height:auto;vertical-align:0.035em"> 的小数表示为

[![原书图文，第 107 页](../../scans/p0132/b002.png)](../../scans/p0132/b002.png)

并且这种构造排除了无限串 <img class="inline-scan" src="../../scans/p0132/i003.png" alt="原书行内记号" width="106" height="56" style="width:1.383em;height:auto;vertical-align:0.000em"> <img class="inline-scan" src="../../scans/p0132/i004.png" alt="原书行内记号" width="59" height="56" style="width:0.770em;height:auto;vertical-align:-0.013em"> 的可能性。定义两个实数之间的不等式 <img class="inline-scan" src="../../scans/p0132/i005.png" alt="原书行内记号" width="194" height="59" style="width:2.530em;height:auto;vertical-align:-0.143em">（参见补充材料 [第 92 页](chapter-01.md#page-117)）。 <img class="inline-scan" src="../../scans/p0132/i007.png" alt="原书行内记号" width="93" height="58" style="width:1.213em;height:auto;vertical-align:-0.013em">）。证明：若 <img class="inline-scan" src="../notation/p0132/m012.png" alt="原书行内记号" width="51" height="63" style="width:0.665em;height:auto;vertical-align:-0.304em"> 和 <img class="inline-scan" src="../notation/p0132/m013.png" alt="原书行内记号" width="40" height="62" style="width:0.522em;height:auto;vertical-align:-0.304em"> 为整数，且 <img class="inline-scan" src="../../scans/p0132/i009.png" alt="原书行内记号" width="209" height="78" style="width:2.726em;height:auto;vertical-align:-0.300em">，则 <img class="inline-scan" src="../notation/p0132/m014.png" alt="原书行内记号" width="112" height="84" style="width:1.461em;height:auto;vertical-align:-0.304em"> 的十进制展开要么终止（即最后一位之后的所有数字均为零），要么为无限循环。

[![原书图文，第 107 页](../../scans/p0132/b003.png)](../../scans/p0132/b003.png)

或者为周期性；即，从某一点起，小数展开由给定数字串的连续重复构成。例如，<img class="inline-scan" src="../notation/p0132/expr-b48c505812ec28.png" alt="原书行内公式" width="213" height="60" style="width:2.772em;height:auto;vertical-align:-0.044em"> 为终止，它 <img class="inline-scan" src="../notation/p0132/expr-709658169a9022.png" alt="原书行内公式" width="364" height="59" style="width:4.748em;height:auto;vertical-align:-0.057em">……为周期性。重复串的长度称为小数的周期；对于 <img class="inline-scan" src="../notation/p0132/expr-9b42addec57fb2.png" alt="原书行内公式" width="82" height="82" style="width:1.070em;height:auto;vertical-align:-0.226em">，周期为 2。一般而言，<img class="inline-scan" src="../notation/p0132/m015.png" alt="原书行内记号" width="112" height="84" style="width:1.461em;height:auto;vertical-align:-0.318em"> 的周期最大可能有多大？

第 <img class="inline-scan" src="../notation/p0132/m016.png" alt="原书行内记号" width="145" height="70" style="width:1.891em;height:auto;vertical-align:-0.188em"> 节，第 <img class="inline-scan" src="../notation/p0132/m017.png" alt="原书行内记号" width="70" height="57" style="width:0.913em;height:auto;vertical-align:-0.018em"> <img class="inline-scan" src="../../scans/p0132/i011.png" alt="原书行内记号" width="54" height="55" style="width:0.704em;height:auto;vertical-align:0.000em"> 页。仅使用不等式符号（不使用绝对值符号），指出满足下列关系的 <img class="inline-scan" src="../notation/p0132/expr-eba9737c72a309.png" alt="原书行内公式" width="42" height="37" style="width:0.548em;height:auto;vertical-align:0.034em"> 的值。讨论所有情况。

[![原书图文，第 107 页](../../scans/p0132/b004.png)](../../scans/p0132/b004.png)

2.区间（参见正文中的定义）可定义为实连续体中的任何连通部分。实连续体 <img class="inline-scan" src="../../scans/p0132/i012.png" alt="原书行内记号" width="48" height="55" style="width:0.626em;height:auto;vertical-align:-0.026em"> 的子集称为连通的，如果对于 <img class="inline-scan" src="../notation/p0132/expr-c4cbc041b8a2a4.png" alt="原书行内公式" width="66" height="69" style="width:0.861em;height:auto;vertical-align:-0.174em"> 中任意一对点 <img class="inline-scan" src="../notation/p0132/expr-2d701c76a10da0.png" alt="原书行内公式" width="124" height="71" style="width:1.617em;height:auto;vertical-align:-0.174em">，集合 <img class="inline-scan" src="../notation/p0132/expr-281ac813977dbf.png" alt="原书行内公式" width="50" height="57" style="width:0.652em;height:auto;vertical-align:-0.030em"> 都包含整个闭区间 <img class="inline-scan" src="../notation/p0132/expr-f92186a8be8c46.png" alt="原书行内公式" width="183" height="71" style="width:2.387em;height:auto;vertical-align:-0.162em">。除了前面提到的开区间和闭区间外，还有“半开”区间 <img class="inline-scan" src="../notation/p0132/expr-b913910c9e2d30.png" alt="原书行内公式" width="346" height="68" style="width:4.513em;height:auto;vertical-align:-0.136em"> 和 <img class="inline-scan" src="../notation/p0132/expr-3390724be4ab4f.png" alt="原书行内公式" width="348" height="67" style="width:4.539em;height:auto;vertical-align:-0.136em">（有时分别记为 <img class="inline-scan" src="../notation/p0132/expr-d8d6d81f574009.png" alt="原书行内公式" width="166" height="71" style="width:2.163em;height:auto;vertical-align:-0.188em"> 和 <img class="inline-scan" src="../notation/p0132/expr-7ead3eb5a838e3.png" alt="原书行内公式" width="185" height="71" style="width:2.410em;height:auto;vertical-align:-0.201em">）。并且无界区间可以是整个实数轴或一个射线，即“半直线”<img class="inline-scan" src="../notation/p0132/expr-b798aa2d5b2d3d.png" alt="原书行内公式" width="903" height="68" style="width:11.778em;height:auto;vertical-align:-0.175em">（有时分别记为<img class="inline-scan" src="../notation/p0132/expr-fd05aed3ddab0a.png" alt="原书行内公式" width="343" height="72" style="width:4.474em;height:auto;vertical-align:-0.201em">和<img class="inline-scan" src="../notation/p0132/expr-1d8ab1553c9ad2.png" alt="原书行内公式" width="299" height="72" style="width:3.900em;height:auto;vertical-align:-0.201em"> <img class="inline-scan" src="../notation/p0132/expr-b434ac0e994e4d.png" alt="原书行内公式" width="801" height="72" style="width:10.448em;height:auto;vertical-align:-0.201em">）（另见注脚[第 22 页](chapter-01.md#page-47)）。 <img class="inline-scan" src="../notation/p0132/expr-78fb9921b2416d.png" alt="原书行内公式" width="127" height="72" style="width:1.657em;height:auto;vertical-align:-0.188em">）。证明上述所列的区间情形涵盖了数轴上连通子集的所有可能情况。

<img class="inline-scan" src="../notation/p0132/expr-81d2166eae0fd1.png" alt="原书行内公式" width="90" height="72" style="width:1.174em;height:auto;vertical-align:-0.175em"> 确定下列不等式成立的区间。

[![原书图文，第 107 页](../../scans/p0132/b005.png)](../../scans/p0132/b005.png)

<img class="inline-scan" src="../notation/p0132/m018.png" alt="原书行内记号" width="468" height="74" style="width:6.104em;height:auto;vertical-align:-0.201em"> 参见本页问题 <img class="inline-scan" src="../notation/p0132/m019.png" alt="原书行内记号" width="24" height="57" style="width:0.313em;height:auto;vertical-align:-0.018em">。

<img class="inline-scan" src="../notation/p0132/m020.png" alt="原书行内记号" width="85" height="71" style="width:1.109em;height:auto;vertical-align:-0.135em"> 证明若 <img class="inline-scan" src="../notation/p0132/m021.png" alt="原书行内记号" width="365" height="71" style="width:4.761em;height:auto;vertical-align:-0.135em"> 则 <img class="inline-scan" src="../notation/p0132/m022.png" alt="原书行内记号" width="485" height="72" style="width:6.326em;height:auto;vertical-align:-0.148em">

<a id="page-133"></a>

## 第 108 页

[原始扫描页](../../scans/p0133.png)

3. 推导不等式

[![原书图文，第 108 页](../../scans/p0133/b001.png)](../../scans/p0133/b001.png)

4. 两个正数 a、b 的调和平均数 ξ 由下式定义。

[![原书图文，第 108 页](../../scans/p0133/b002.png)](../../scans/p0133/b002.png)

证明调和平均数不大于几何平均数，即 ξ ≤ √(ab)。这两个平均数在什么条件下相等？

5. 推导以下不等式：

[![原书图文，第 108 页](../../scans/p0133/b003.png)](../../scans/p0133/b003.png)

等式何时成立？

<img class="inline-scan" src="../notation/p0133/m003.png" alt="原书行内记号" width="94" height="59" style="width:1.240em;height:auto;vertical-align:-0.085em"> 柯西不等式的几何意义是什么？

[![原书图文，第 108 页](../../scans/p0133/b004.png)](../../scans/p0133/b004.png)

7.证明柯西不等式中等号成立当且仅当 <img class="inline-scan" src="../notation/p0133/expr-83724bcc2587d4.png" alt="原书行内公式" width="67" height="57" style="width:0.884em;height:auto;vertical-align:-0.308em"> 与 <img class="inline-scan" src="../notation/p0133/expr-4bf3325c7c37b3.png" alt="原书行内公式" width="66" height="74" style="width:0.870em;height:auto;vertical-align:-0.242em"> 成比例；即 <img class="inline-scan" src="../notation/p0133/expr-a3277a37241171.png" alt="原书行内公式" width="481" height="75" style="width:6.343em;height:auto;vertical-align:-0.228em"> 对所有 <img class="inline-scan" src="../notation/p0133/expr-15c79c787999dc.png" alt="原书行内公式" width="33" height="37" style="width:0.435em;height:auto;vertical-align:0.022em"> 成立，其中 <img class="inline-scan" src="../notation/p0133/expr-aff2b06f8e5827.png" alt="原书行内公式" width="36" height="42" style="width:0.475em;height:auto;vertical-align:-0.031em"> 与 <img class="inline-scan" src="../notation/p0133/m004.png" alt="原书行内记号" width="46" height="59" style="width:0.601em;height:auto;vertical-align:-0.097em"> 不依赖于 <img class="inline-scan" src="../../scans/p0133/i006.png" alt="原书行内记号" width="31" height="35" style="width:0.405em;height:auto;vertical-align:-0.013em"> 且不恒为零。

[![原书图文，第 108 页](../../scans/p0133/b005.png)](../../scans/p0133/b005.png)

<img class="inline-scan" src="../notation/p0133/m005.png" alt="原书行内记号" width="369" height="73" style="width:5.090em;height:auto;vertical-align:-0.185em"> 全部 <img class="inline-scan" src="../notation/p0133/m006.png" alt="原书行内记号" width="1093" height="77" style="width:15.076em;height:auto;vertical-align:-0.199em"> 对于 <img class="inline-scan" src="../notation/p0133/m007.png" alt="原书行内记号" width="444" height="70" style="width:6.124em;height:auto;vertical-align:-0.185em"> 对于 <img class="inline-scan" src="../../scans/p0133/i007.png" alt="原书行内记号" width="39" height="35" style="width:0.514em;height:auto;vertical-align:0.000em"> 的何值等式成立？<img class="inline-scan" src="../../scans/p0133/i008.png" alt="原书行内记号" width="121" height="70" style="width:1.596em;height:auto;vertical-align:-0.251em"> 找出 <img class="inline-scan" src="../../scans/p0133/i009.png" alt="原书行内记号" width="39" height="51" style="width:0.514em;height:auto;vertical-align:-0.185em"> 的最大值，使得对于全部 <img class="inline-scan" src="../../scans/p0133/i010.png" alt="原书行内记号" width="39" height="35" style="width:0.514em;height:auto;vertical-align:0.026em">

[![原书图文，第 108 页](../../scans/p0133/b006.png)](../../scans/p0133/b006.png)

其中 <img class="inline-scan" src="../notation/p0133/m008.png" alt="原书行内记号" width="333" height="68" style="width:4.391em;height:auto;vertical-align:-0.296em"> ... <img class="inline-scan" src="../notation/p0133/m009.png" alt="原书行内记号" width="169" height="65" style="width:2.229em;height:auto;vertical-align:-0.230em"> 等式在什么条件下成立？

<img class="inline-scan" src="../../scans/p0133/i011.png" alt="原书行内记号" width="57" height="56" style="width:0.752em;height:auto;vertical-align:-0.079em"> 证明下列不等式对正数 <img class="inline-scan" src="../../scans/p0133/i012.png" alt="原书行内记号" width="217" height="69" style="width:2.862em;height:auto;vertical-align:-0.132em"> 成立。

[![原书图文，第 108 页](../../scans/p0133/b007.png)](../../scans/p0133/b007.png)

10. 设 x₁、x₂、x₃ 和 aᵢₖ（i, k = 1, 2, 3） 都是正数，且 aᵢₖ ≤ M、x₁² + x₂² + x₃² ≤ 1。证明 a₁₁x₁² + a₁₂x₁x₂ + ⋯ + a₃₃x₃² ≤ 3M。

*11. 证明下列不等式，并在 n ≤ 3 时给出几何解释。

12. 证明下式，并在 n ≤ 3 时给出几何解释。

<a id="page-134"></a>

## 第 109 页

[原始扫描页](../../scans/p0134.png)

13. 证明几何平均值为<img class="inline-scan" src="../notation/p0134/expr-f4dd982a985797.png" alt="原书行内公式" width="40" height="40" style="width:0.500em;height:auto;vertical-align:-0.018em">正数不大于算术平均数；即，如果<img class="inline-scan" src="../notation/p0134/expr-24fa210870d848.png" alt="原书行内公式" width="463" height="73" style="width:5.788em;height:auto;vertical-align:-0.218em">... ,<img class="inline-scan" src="../notation/p0134/expr-277065f5568cbd.png" alt="原书行内公式" width="82" height="72" style="width:1.025em;height:auto;vertical-align:-0.193em">则

[![原书图文，第 109 页](../../scans/p0134/b001.png)](../../scans/p0134/b001.png)

（提示：假设 <img class="inline-scan" src="../notation/p0134/expr-d75a6d17551c42.png" alt="原书行内公式" width="335" height="71" style="width:4.188em;height:auto;vertical-align:-0.217em"> ... <a class="formula-context" data-focus="0.45152,0.56560,0.51722,0.69498" href="../../scans/p0134/b001.png" aria-label="在原书图中定位此式">见原式</a>。对于第一步，将 <img class="inline-scan" src="../notation/p0134/expr-53d7cb0ffb804c.png" alt="原书行内公式" width="75" height="53" style="width:0.938em;height:auto;vertical-align:-0.204em"> 替换为几何平均数，并调整 <img class="inline-scan" src="../notation/p0134/expr-b67e98f70e9368.png" alt="原书行内公式" width="68" height="56" style="width:0.850em;height:auto;vertical-align:-0.230em">，使得几何平均数保持不变。）第 <img class="inline-scan" src="../notation/p0134/m001.png" alt="原书行内记号" width="153" height="70" style="width:1.913em;height:auto;vertical-align:-0.179em"> 节，第 <img class="inline-scan" src="../notation/p0134/m002.png" alt="原书行内记号" width="67" height="58" style="width:0.838em;height:auto;vertical-align:-0.029em"> <img class="inline-scan" src="../notation/p0134/m003.png" alt="原书行内记号" width="56" height="58" style="width:0.700em;height:auto;vertical-align:-0.043em"> 页。若<img class="inline-scan" src="../notation/p0134/m004.png" alt="原书行内记号" width="142" height="82" style="width:1.775em;height:auto;vertical-align:-0.305em">在处连续<img class="inline-scan" src="../notation/p0134/m005.png" alt="原书行内记号" width="196" height="42" style="width:2.450em;height:auto;vertical-align:-0.043em">且<img class="inline-scan" src="../notation/p0134/m006.png" alt="原书行内记号" width="313" height="82" style="width:3.913em;height:auto;vertical-align:-0.318em">证明该定义域为

[![原书图文，第 109 页](../../scans/p0134/b002.png)](../../scans/p0134/b002.png)

<a class="formula-context" data-focus="0.00715,0.00000,0.01501,0.90201" href="../../scans/p0134/b002.png" aria-label="在原书图中定位此式">见原式</a> 包含以 <img class="inline-scan" src="../notation/p0134/expr-fd5044158ae8e2.png" alt="原书行内公式" width="40" height="41" style="width:0.500em;height:auto;vertical-align:-0.030em"> 为中心的开区间，其中 <img class="inline-scan" src="../notation/p0134/expr-e506f70a9fa3b2.png" alt="原书行内公式" width="313" height="83" style="width:3.913em;height:auto;vertical-align:-0.318em"> <img class="inline-scan" src="../../scans/p0134/i004.png" alt="原书行内记号" width="59" height="56" style="width:0.738em;height:auto;vertical-align:-0.025em">。在连续性的定义中，证明以该区间为中心的区间。

[![原书图文，第 109 页](../../scans/p0134/b003.png)](../../scans/p0134/b003.png)

<img class="inline-scan" src="../notation/p0134/m007.png" alt="原书行内记号" width="596" height="82" style="width:7.450em;height:auto;vertical-align:-0.268em"> 与 <img class="inline-scan" src="../notation/p0134/m008.png" alt="原书行内记号" width="410" height="76" style="width:5.125em;height:auto;vertical-align:-0.205em"> 可由包含 <img class="inline-scan" src="../../scans/p0134/i005.png" alt="原书行内记号" width="165" height="80" style="width:2.063em;height:auto;vertical-align:-0.300em"> 的任意开区间及包含 <img class="inline-scan" src="../../scans/p0134/i006.png" alt="原书行内记号" width="84" height="56" style="width:1.050em;height:auto;vertical-align:-0.213em"> 的充分小的开区间代替，如 [第 33 页](chapter-01.md#page-58)。 第 3 节所示。设 <img class="inline-scan" src="../notation/p0134/expr-f43b5c322081d0.png" alt="原书行内公式" width="142" height="81" style="width:1.775em;height:auto;vertical-align:-0.305em"> 在 <img class="inline-scan" src="../notation/p0134/expr-e2b4e337c3522f.png" alt="原书行内公式" width="365" height="65" style="width:4.563em;height:auto;vertical-align:-0.130em"> 上连续。进一步假设 <img class="inline-scan" src="../notation/p0134/expr-4ded05c0d76610.png" alt="原书行内公式" width="142" height="82" style="width:1.775em;height:auto;vertical-align:-0.318em"> 仅取有理数值，且当 <img class="inline-scan" src="../notation/p0134/expr-e261c30f4b348d.png" alt="原书行内公式" width="212" height="81" style="width:2.650em;height:auto;vertical-align:-0.243em"> 时 <img class="inline-scan" src="../notation/p0134/expr-956771eeb753f6.png" alt="原书行内公式" width="293" height="84" style="width:3.663em;height:auto;vertical-align:-0.293em"> 成立。证明：

[![原书图文，第 109 页](../../scans/p0134/b004.png)](../../scans/p0134/b004.png)

<img class="inline-scan" src="../notation/p0134/m009.png" alt="原书行内记号" width="187" height="72" style="width:2.338em;height:auto;vertical-align:-0.192em"> 设 <img class="inline-scan" src="../notation/p0134/m010.png" alt="原书行内记号" width="142" height="81" style="width:1.775em;height:auto;vertical-align:-0.317em"> 按如下方式对所有 <img class="inline-scan" src="../notation/p0134/m011.png" alt="原书行内记号" width="42" height="37" style="width:0.525em;height:auto;vertical-align:0.008em"> 的值定义：

证明 <img class="inline-scan" src="../../scans/p0134/i008.png" alt="原书行内记号" width="140" height="79" style="width:1.750em;height:auto;vertical-align:-0.288em"> 处处不连续。

<img class="inline-scan" src="../../scans/p0134/i009.png" alt="原书行内记号" width="86" height="71" style="width:1.075em;height:auto;vertical-align:-0.163em">另一方面，考虑

[![原书图文，第 109 页](../../scans/p0134/b005.png)](../../scans/p0134/b005.png)

<img class="inline-scan" src="../notation/p0134/m012.png" alt="原书行内记号" width="203" height="87" style="width:2.538em;height:auto;vertical-align:0.021em"> 为既约分数。

（有理数 <img class="inline-scan" src="../notation/p0134/m013.png" alt="原书行内记号" width="111" height="84" style="width:1.388em;height:auto;vertical-align:-0.305em"> 称为既约分数，如果整数 <img class="inline-scan" src="../notation/p0134/m014.png" alt="原书行内记号" width="51" height="62" style="width:0.638em;height:auto;vertical-align:-0.305em"> 和 <img class="inline-scan" src="../notation/p0134/expr-b698398418c354.png" alt="原书行内公式" width="41" height="62" style="width:0.513em;height:auto;vertical-align:-0.268em"> 没有大于 1 的公因子，且 <img class="inline-scan" src="../notation/p0134/expr-0de6e2085ad85b.png" alt="原书行内公式" width="211" height="79" style="width:2.638em;height:auto;vertical-align:-0.293em">）因此 <img class="inline-scan" src="../notation/p0134/expr-84a8316c6f609f.png" alt="原书行内公式" width="579" height="83" style="width:7.238em;height:auto;vertical-align:-0.293em"> 证明 <img class="inline-scan" src="../../scans/p0134/i010.png" alt="原书行内记号" width="137" height="80" style="width:1.713em;height:auto;vertical-align:-0.275em"> 对所有无理值连续，对所有有理值不连续。

<img class="inline-scan" src="../notation/p0134/m015.png" alt="原书行内记号" width="94" height="60" style="width:1.175em;height:auto;vertical-align:-0.030em"> 若 <img class="inline-scan" src="../notation/p0134/m016.png" alt="原书行内记号" width="140" height="82" style="width:1.750em;height:auto;vertical-align:-0.293em"> 满足函数方程

[![原书图文，第 109 页](../../scans/p0134/b006.png)](../../scans/p0134/b006.png)

对于 <img class="inline-scan" src="../notation/p0134/m017.png" alt="原书行内记号" width="41" height="37" style="width:0.513em;height:auto;vertical-align:0.008em"> 和 <img class="inline-scan" src="../notation/p0134/m018.png" alt="原书行内记号" width="60" height="52" style="width:0.750em;height:auto;vertical-align:-0.192em"> 的所有值，求出 <img class="inline-scan" src="../notation/p0134/m019.png" alt="原书行内记号" width="217" height="81" style="width:2.713em;height:auto;vertical-align:-0.317em"> 在有理数 <img class="inline-scan" src="../notation/p0134/m020.png" alt="原书行内记号" width="42" height="38" style="width:0.525em;height:auto;vertical-align:-0.017em"> 上的值，并证明若 <img class="inline-scan" src="../notation/p0134/m021.png" alt="原书行内记号" width="141" height="82" style="width:1.763em;height:auto;vertical-align:-0.305em"> 连续，则 <img class="inline-scan" src="../notation/p0134/m022.png" alt="原书行内记号" width="330" height="82" style="width:4.125em;height:auto;vertical-align:-0.318em">，其中 <img class="inline-scan" src="../notation/p0134/m023.png" alt="原书行内记号" width="33" height="40" style="width:0.413em;height:auto;vertical-align:-0.030em"> 为常数。

<img class="inline-scan" src="../notation/p0134/m024.png" alt="原书行内记号" width="635" height="82" style="width:7.938em;height:auto;vertical-align:-0.293em"> 找一个 <img class="inline-scan" src="../notation/p0134/m025.png" alt="原书行内记号" width="35" height="55" style="width:0.438em;height:auto;vertical-align:0.007em">，它可能依赖于 <img class="inline-scan" src="../notation/p0134/m026.png" alt="原书行内记号" width="35" height="64" style="width:0.438em;height:auto;vertical-align:-0.093em">，使得每当

[![原书图文，第 109 页](../../scans/p0134/b007.png)](../../scans/p0134/b007.png)

<img class="inline-scan" src="../notation/p0134/m027.png" alt="原书行内记号" width="124" height="71" style="width:1.550em;height:auto;vertical-align:-0.179em"> 对同样的 <img class="inline-scan" src="../notation/p0134/m028.png" alt="原书行内记号" width="197" height="81" style="width:2.463em;height:auto;vertical-align:-0.304em"> 是否任何多项式，其中 <img class="inline-scan" src="../notation/p0134/m029.png" alt="原书行内记号" width="248" height="69" style="width:3.252em;height:auto;vertical-align:-0.175em">。

<a id="page-135"></a>

## 第 110 页

[原始扫描页](../../scans/p0135.png)

[![原书图文，第 110 页](../../scans/p0135/b001.png)](../../scans/p0135/b001.png)

第 <img class="inline-scan" src="../notation/p0135/m001.png" alt="原书行内记号" width="144" height="69" style="width:1.800em;height:auto;vertical-align:-0.167em"> 节，第 <img class="inline-scan" src="../notation/p0135/m002.png" alt="原书行内记号" width="79" height="58" style="width:0.988em;height:auto;vertical-align:-0.017em"> <img class="inline-scan" src="../../scans/p0135/i001.png" alt="原书行内记号" width="55" height="56" style="width:0.688em;height:auto;vertical-align:-0.038em"> 页。证明：若 <img class="inline-scan" src="../../scans/p0135/i002.png" alt="原书行内记号" width="138" height="80" style="width:1.725em;height:auto;vertical-align:-0.300em"> 在 <img class="inline-scan" src="../../scans/p0135/i003.png" alt="原书行内记号" width="162" height="69" style="width:2.025em;height:auto;vertical-align:-0.163em"> 上单调且满足介值性质，则 <img class="inline-scan" src="../../scans/p0135/i004.png" alt="原书行内记号" width="292" height="79" style="width:3.650em;height:auto;vertical-align:-0.275em"> 连续。你能得出同样的结论吗？

[![原书图文，第 110 页](../../scans/p0135/b002.png)](../../scans/p0135/b002.png)

如果 <a class="formula-context" data-focus="0.03221,0.00000,0.04092,0.29422" href="../../scans/p0135/b002.png" aria-label="在原书图中定位此式">见原式</a> 不是单调的吗？

<a class="formula-context" data-focus="0.03916,0.35462,0.11033,0.67677" href="../../scans/p0135/b002.png" aria-label="在原书图中定位此式">见原式</a> 证明 <img class="inline-scan" src="../notation/p0135/expr-c8eb38893ef296.png" alt="原书行内公式" width="75" height="51" style="width:0.938em;height:auto;vertical-align:0.021em"> 在 <img class="inline-scan" src="../notation/p0135/expr-b6ca879f6688cd.png" alt="原书行内公式" width="212" height="61" style="width:2.650em;height:auto;vertical-align:-0.067em"> 下是单调的。由此可知，对于 <img class="inline-scan" src="../notation/p0135/expr-961f6f9cb38b05.png" alt="原书行内公式" width="195" height="60" style="width:2.438em;height:auto;vertical-align:-0.067em">，<img class="inline-scan" src="../notation/p0135/expr-6da398f688f8af.png" alt="原书行内公式" width="229" height="55" style="width:2.863em;height:auto;vertical-align:-0.029em"> 有唯一的正解 <a class="formula-context" data-focus="0.64863,0.69019,0.69399,1.00000" href="../../scans/p0135/b002.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0135/m003.png" alt="原书行内记号" width="385" height="83" style="width:4.813em;height:auto;vertical-align:-0.318em"> 是一个多项式。

[![原书图文，第 110 页](../../scans/p0135/b003.png)](../../scans/p0135/b003.png)

若 <img class="inline-scan" src="../notation/p0135/m004.png" alt="原书行内记号" width="71" height="71" style="width:0.888em;height:auto;vertical-align:-0.193em"> 成立，当 <img class="inline-scan" src="../notation/p0135/m005.png" alt="原书行内记号" width="40" height="41" style="width:0.500em;height:auto;vertical-align:-0.043em"> 为奇数时，<img class="inline-scan" src="../notation/p0135/m006.png" alt="原书行内记号" width="293" height="82" style="width:3.663em;height:auto;vertical-align:-0.305em"> 至少有一个实根，<img class="inline-scan" src="../notation/p0135/m007.png" alt="原书行内记号" width="93" height="72" style="width:1.163em;height:auto;vertical-align:-0.180em"> 成立，且 <img class="inline-scan" src="../notation/p0135/m008.png" alt="原书行内记号" width="68" height="59" style="width:0.850em;height:auto;vertical-align:-0.243em"> 的符号相反，则 <img class="inline-scan" src="../notation/p0135/expr-a8995b240eed04.png" alt="原书行内公式" width="142" height="82" style="width:1.775em;height:auto;vertical-align:-0.292em"> 至少有一个正根；此外，若 <img class="inline-scan" src="../notation/p0135/expr-678ce7edb1016f.png" alt="原书行内公式" width="40" height="41" style="width:0.500em;height:auto;vertical-align:-0.018em"> 为偶数，则 <img class="inline-scan" src="../notation/p0135/expr-bf165ebe220992.png" alt="原书行内公式" width="39" height="40" style="width:0.488em;height:auto;vertical-align:-0.018em"> 与 <img class="inline-scan" src="../notation/p0135/expr-631ba5475e7503.png" alt="原书行内公式" width="376" height="81" style="width:4.700em;height:auto;vertical-align:-0.268em"> 至少有一个负根。

<img class="inline-scan" src="../../scans/p0135/i006.png" alt="原书行内记号" width="221" height="70" style="width:2.763em;height:auto;vertical-align:-0.175em"> 证明：对于每一个方向，都存在一条直线平分任意

[![原书图文，第 110 页](../../scans/p0135/b004.png)](../../scans/p0135/b004.png)

给定三角形，即该直线将三角形分为两个面积相等的部分。

<img class="inline-scan" src="../notation/p0135/expr-f3e822dbbd58aa.png" alt="原书行内公式" width="88" height="72" style="width:1.100em;height:auto;vertical-align:-0.193em"> 对于任意一对三角形，证明存在一条直线同时平分它们。

[![原书图文，第 110 页](../../scans/p0135/b005.png)](../../scans/p0135/b005.png)

第 <img class="inline-scan" src="../notation/p0135/m009.png" alt="原书行内记号" width="152" height="69" style="width:1.900em;height:auto;vertical-align:-0.143em"> 节，第 <img class="inline-scan" src="../notation/p0135/m010.png" alt="原书行内记号" width="78" height="59" style="width:0.975em;height:auto;vertical-align:-0.005em"> <img class="inline-scan" src="../notation/p0135/m011.png" alt="原书行内记号" width="185" height="73" style="width:2.313em;height:auto;vertical-align:-0.230em"> 页。证明 <img class="inline-scan" src="../notation/p0135/m012.png" alt="原书行内记号" width="104" height="74" style="width:1.300em;height:auto;vertical-align:-0.005em"> 不是有理函数。（提示：考察将 <img class="inline-scan" src="../notation/p0135/expr-9d0ba8996b970b.png" alt="原书行内公式" width="105" height="72" style="width:1.313em;height:auto;vertical-align:0.020em"> 表示为关于 <img class="inline-scan" src="../notation/p0135/expr-9aed46f797364b.png" alt="原书行内公式" width="239" height="73" style="width:2.988em;height:auto;vertical-align:-0.168em"> 的有理函数的可能性。利用非零多项式至多有有限个根这一事实。）

<img class="inline-scan" src="../notation/p0135/m013.png" alt="原书行内记号" width="88" height="72" style="width:1.100em;height:auto;vertical-align:-0.218em"> 证明 <img class="inline-scan" src="../notation/p0135/m014.png" alt="原书行内记号" width="103" height="73" style="width:1.288em;height:auto;vertical-align:0.007em"> 不是有理函数。第 <img class="inline-scan" src="../notation/p0135/m015.png" alt="原书行内记号" width="143" height="70" style="width:1.788em;height:auto;vertical-align:-0.167em"> 节，第 <img class="inline-scan" src="../notation/p0135/m016.png" alt="原书行内记号" width="77" height="58" style="width:0.963em;height:auto;vertical-align:-0.004em"> <img class="inline-scan" src="../../scans/p0135/i007.png" alt="原书行内记号" width="182" height="70" style="width:2.275em;height:auto;vertical-align:-0.200em"> 页。证明一条直线可以与多项式的图像相交。

[![原书图文，第 110 页](../../scans/p0135/b006.png)](../../scans/p0135/b006.png)

在至多有限个点处高于一次。

<img class="inline-scan" src="../notation/p0135/expr-c90733c272fd73.png" alt="原书行内公式" width="88" height="73" style="width:1.100em;height:auto;vertical-align:-0.230em"> 对一般的有理函数也得到同样的结果。

<img class="inline-scan" src="../../scans/p0135/i008.png" alt="原书行内记号" width="83" height="70" style="width:1.038em;height:auto;vertical-align:-0.188em"> 验证三角函数不是有理函数。

1.5 节，第 57 页 <img class="inline-scan" src="../../scans/p0135/i009.png" alt="原书行内记号" width="55" height="55" style="width:0.688em;height:auto;vertical-align:-0.038em"> 证明二项式系数的下列性质。

[![原书图文，第 110 页](../../scans/p0135/b008.png)](../../scans/p0135/b008.png)

<a class="formula-context" data-focus="0.04336,0.77559,0.41179,0.92947" href="../../scans/p0135/b008.png" aria-label="在原书图中定位此式">见原式</a> … <img class="inline-scan" src="../notation/p0135/expr-052db1da87fd5a.png" alt="原书行内公式" width="120" height="54" style="width:1.296em;height:auto;vertical-align:0.061em"> (:) <img class="inline-scan" src="../notation/p0135/expr-2fc92dd9c54509.png" alt="原书行内公式" width="324" height="133" style="width:3.500em;height:auto;vertical-align:-0.641em"> （提示：用阶乘表示二项式系数。）

[![原书图文，第 110 页](../../scans/p0135/b009.png)](../../scans/p0135/b009.png)

<a id="page-136"></a>

## 第 111 页

[原始扫描页](../../scans/p0136.png)

<a class="formula-context" data-focus="0.04017,0.06719,0.29877,0.14570" href="../../scans/p0136/b001.png" aria-label="在原书图中定位此式">见原式</a> … <a class="formula-context" data-focus="0.36082,0.06719,0.57181,0.14570" href="../../scans/p0136/b001.png" aria-label="在原书图中定位此式">见原式</a>（提示：考虑 <img class="inline-scan" src="../notation/p0136/m002.png" alt="原书行内记号" width="348" height="77" style="width:4.274em;height:auto;vertical-align:-0.262em"> 中 <img class="inline-scan" src="../notation/p0136/m001.png" alt="原书行内记号" width="75" height="52" style="width:0.921em;height:auto;vertical-align:-0.053em"> 的系数）

[![原书图文，第 111 页](../../scans/p0136/b001.png)](../../scans/p0136/b001.png)

（提示：证明 <a class="formula-context" data-focus="0.20201,0.69500,0.23248,0.77392" href="../../scans/p0136/b001.png" aria-label="在原书图中定位此式">见原式</a>：<a class="formula-context" data-focus="0.27863,0.69500,0.45990,0.77392" href="../../scans/p0136/b001.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0136/m003.png" alt="原书行内记号" width="62" height="57" style="width:0.775em;height:auto;vertical-align:-0.018em"> 证明 <img class="inline-scan" src="../notation/p0136/m004.png" alt="原书行内记号" width="641" height="73" style="width:8.013em;height:auto;vertical-align:-0.180em"> 在 <img class="inline-scan" src="../notation/p0136/m005.png" alt="原书行内记号" width="287" height="62" style="width:3.588em;height:auto;vertical-align:-0.055em"> <img class="inline-scan" src="../notation/p0136/m006.png" alt="原书行内记号" width="62" height="58" style="width:0.775em;height:auto;vertical-align:-0.043em"> 条件下；通过归纳法证明 <img class="inline-scan" src="../notation/p0136/m007.png" alt="原书行内记号" width="277" height="63" style="width:3.463em;height:auto;vertical-align:-0.093em">……<img class="inline-scan" src="../notation/p0136/m008.png" alt="原书行内记号" width="571" height="81" style="width:7.138em;height:auto;vertical-align:-0.243em"> <img class="inline-scan" src="../../scans/p0136/i001.png" alt="原书行内记号" width="93" height="59" style="width:1.163em;height:auto;vertical-align:-0.025em"> 通过归纳法证明如下：）

[![原书图文，第 111 页](../../scans/p0136/b002.png)](../../scans/p0136/b002.png)

<img class="inline-scan" src="../../scans/p0136/i002.png" alt="原书行内记号" width="59" height="56" style="width:0.738em;height:auto;vertical-align:0.000em"> 证明对于所有大于 <img class="inline-scan" src="../notation/p0136/m009.png" alt="原书行内记号" width="25" height="58" style="width:0.313em;height:auto;vertical-align:-0.018em"> 的自然数 <img class="inline-scan" src="../../scans/p0136/i003.png" alt="原书行内记号" width="39" height="39" style="width:0.488em;height:auto;vertical-align:0.013em">，<img class="inline-scan" src="../notation/p0136/m010.png" alt="原书行内记号" width="41" height="40" style="width:0.513em;height:auto;vertical-align:-0.018em"> 要么是素数

[![原书图文，第 111 页](../../scans/p0136/b003.png)](../../scans/p0136/b003.png)

或者可以表示为素数的乘积。（提示：设 <img class="inline-scan" src="../notation/p0136/expr-0f18208b1697b5.png" alt="原书行内公式" width="158" height="73" style="width:1.975em;height:auto;vertical-align:-0.243em"> 为对所有满足 <img class="inline-scan" src="../notation/p0136/expr-340bc2aa6349ab.png" alt="原书行内公式" width="199" height="67" style="width:2.488em;height:auto;vertical-align:-0.143em"> 的 <img class="inline-scan" src="../notation/p0136/expr-cfac709ede4eae.png" alt="原书行内公式" width="45" height="60" style="width:0.563em;height:auto;vertical-align:-0.055em"> 整数，<img class="inline-scan" src="../notation/p0136/expr-66bd4c25c6dce1.png" alt="原书行内公式" width="44" height="60" style="width:0.550em;height:auto;vertical-align:-0.043em"> 要么是素数，要么是素数的乘积这一断言。）

<img class="inline-scan" src="../../scans/p0136/i005.png" alt="原书行内记号" width="96" height="59" style="width:1.200em;height:auto;vertical-align:-0.025em"> 考虑分数序列

[![原书图文，第 111 页](../../scans/p0136/b004.png)](../../scans/p0136/b004.png)

其中 <img class="inline-scan" src="../notation/p0136/m011.png" alt="原书行内记号" width="563" height="81" style="width:7.038em;height:auto;vertical-align:-0.192em"> 与 <img class="inline-scan" src="../notation/p0136/m012.png" alt="原书行内记号" width="522" height="74" style="width:6.525em;height:auto;vertical-align:-0.192em"> <img class="inline-scan" src="../notation/p0136/m013.png" alt="原书行内记号" width="91" height="72" style="width:1.138em;height:auto;vertical-align:-0.142em"> 成立。证明对所有 <img class="inline-scan" src="../notation/p0136/m014.png" alt="原书行内记号" width="40" height="41" style="width:0.500em;height:auto;vertical-align:-0.004em">，<img class="inline-scan" src="../notation/p0136/m015.png" alt="原书行内记号" width="177" height="83" style="width:2.213em;height:auto;vertical-align:-0.279em"> 为既约分数。<img class="inline-scan" src="../notation/p0136/expr-34ea89a1ac1ac5.png" alt="原书行内公式" width="90" height="72" style="width:1.125em;height:auto;vertical-align:-0.168em"> 证明 <img class="inline-scan" src="../notation/p0136/expr-f91683c076a2ff.png" alt="原书行内公式" width="178" height="84" style="width:2.225em;height:auto;vertical-align:-0.293em"> 与 <img class="inline-scan" src="../notation/p0136/expr-ead5dfb958043a.png" alt="原书行内公式" width="104" height="78" style="width:1.300em;height:auto;vertical-align:-0.005em"> 之绝对差可以任意小。同时证明，对 <img class="inline-scan" src="../notation/p0136/m016.png" alt="原书行内记号" width="102" height="77" style="width:1.275em;height:auto;vertical-align:-0.030em"> 的逼近误差交替变号。

<img class="inline-scan" src="../notation/p0136/m017.png" alt="原书行内记号" width="61" height="60" style="width:0.763em;height:auto;vertical-align:-0.018em"> 设 <img class="inline-scan" src="../notation/p0136/m018.png" alt="原书行内记号" width="236" height="74" style="width:2.950em;height:auto;vertical-align:-0.180em"> 与 <img class="inline-scan" src="../notation/p0136/m019.png" alt="原书行内记号" width="73" height="73" style="width:0.913em;height:auto;vertical-align:-0.180em"> 为整数，使得

[![原书图文，第 111 页](../../scans/p0136/b005.png)](../../scans/p0136/b005.png)

其中 <a class="formula-context" data-focus="0.09384,0.41161,0.10932,0.53564" href="../../scans/p0136/b005.png" aria-label="在原书图中定位此式">见原式</a> 是离 <img class="inline-scan" src="../notation/p0136/expr-9b61f071bdc146.png" alt="原书行内公式" width="171" height="80" style="width:2.138em;height:auto;vertical-align:-0.030em"> 最近的整数。证明 <img class="inline-scan" src="../notation/p0136/expr-8ae78dbbf548de.png" alt="原书行内公式" width="73" height="55" style="width:0.913em;height:auto;vertical-align:-0.193em"> 是离 <img class="inline-scan" src="../notation/p0136/m020.png" alt="原书行内记号" width="96" height="61" style="width:1.200em;height:auto;vertical-align:-0.030em"> 最近的整数。设 <img class="inline-scan" src="../notation/p0136/m021.png" alt="原书行内记号" width="72" height="56" style="width:0.900em;height:auto;vertical-align:-0.193em"> 和 <img class="inline-scan" src="../notation/p0136/m022.png" alt="原书行内记号" width="73" height="73" style="width:0.913em;height:auto;vertical-align:-0.180em"> 由下式定义：<img class="inline-scan" src="../notation/p0136/m023.png" alt="原书行内记号" width="238" height="77" style="width:2.975em;height:auto;vertical-align:-0.242em">。对于 <img class="inline-scan" src="../../scans/p0136/i007.png" alt="原书行内记号" width="57" height="50" style="width:0.713em;height:auto;vertical-align:-0.150em"> 的每一个值，确定使得 <img class="inline-scan" src="../../scans/p0136/i009.png" alt="原书行内记号" width="293" height="72" style="width:3.663em;height:auto;vertical-align:-0.175em"> <img class="inline-scan" src="../notation/p0136/m024.png" alt="原书行内记号" width="60" height="59" style="width:0.750em;height:auto;vertical-align:-0.029em"> 成立的最小 <img class="inline-scan" src="../../scans/p0136/i008.png" alt="原书行内记号" width="59" height="39" style="width:0.738em;height:auto;vertical-align:-0.013em">。如果 <img class="inline-scan" src="../notation/p0136/m025.png" alt="原书行内记号" width="40" height="41" style="width:0.500em;height:auto;vertical-align:-0.029em"> 是自然数，则证明

[![原书图文，第 111 页](../../scans/p0136/b006.png)](../../scans/p0136/b006.png)

是一个自然数。

<a id="page-137"></a>

## 第 112 页

[原始扫描页](../../scans/p0137.png)

<img class="inline-scan" src="../../scans/p0137/i001.png" alt="原书行内记号" width="92" height="54" style="width:1.187em;height:auto;vertical-align:0.000em"> 确定一个平面可以被 <img class="inline-scan" src="../../scans/p0137/i002.png" alt="原书行内记号" width="37" height="38" style="width:0.477em;height:auto;vertical-align:-0.013em"> 条直线分割成的最大块数。证明当且仅当没有两条直线平行且没有三条直线交于同一点时，块数达到最大，并确定允许共点和平行时块数。

[![原书图文，第 112 页](../../scans/p0137/b001.png)](../../scans/p0137/b001.png)

<img class="inline-scan" src="../notation/p0137/m001.png" alt="原书行内记号" width="94" height="57" style="width:1.213em;height:auto;vertical-align:-0.030em"> 证明对每个自然数 <img class="inline-scan" src="../notation/p0137/m002.png" alt="原书行内记号" width="40" height="40" style="width:0.516em;height:auto;vertical-align:-0.030em">，都存在一个自然数 <img class="inline-scan" src="../notation/p0137/m003.png" alt="原书行内记号" width="45" height="60" style="width:0.581em;height:auto;vertical-align:-0.030em">，使得

[![原书图文，第 112 页](../../scans/p0137/b002.png)](../../scans/p0137/b002.png)

12.用归纳法证明柯西不等式。第 1.6 节，第 60 页 1.证明 <a class="formula-context" data-focus="0.22049,0.48722,0.57253,0.59687" href="../../scans/p0137/b002.png" aria-label="在原书图中定位此式">见原式</a> 蕴含 <img class="inline-scan" src="../notation/p0137/expr-8de9f15261bdf4.png" alt="原书行内公式" width="140" height="81" style="width:1.805em;height:auto;vertical-align:-0.327em"> <img class="inline-scan" src="../notation/p0137/m004.png" alt="原书行内记号" width="60" height="57" style="width:0.773em;height:auto;vertical-align:-0.018em">。证明 <img class="inline-scan" src="../notation/p0137/m005.png" alt="原书行内记号" width="841" height="92" style="width:10.840em;height:auto;vertical-align:-0.211em"> <a class="formula-context" data-focus="0.03883,0.89484,0.33478,1.00000" href="../../scans/p0137/b002.png" aria-label="在原书图中定位此式">见原式</a>。<img class="inline-scan" src="../notation/p0137/expr-5260a3107794e5.png" alt="原书行内公式" width="73" height="55" style="width:0.942em;height:auto;vertical-align:-0.199em"> 收敛于何极限？<img class="inline-scan" src="../notation/p0137/expr-575c613f2fdea3.png" alt="原书行内公式" width="89" height="72" style="width:1.148em;height:auto;vertical-align:-0.186em"> 该数列是否单调？<img class="inline-scan" src="../notation/p0137/m006.png" alt="原书行内记号" width="84" height="73" style="width:1.084em;height:auto;vertical-align:-0.186em"> 它是否从某个 <img class="inline-scan" src="../notation/p0137/m007.png" alt="原书行内记号" width="40" height="40" style="width:0.516em;height:auto;vertical-align:-0.044em"> 项起单调？<img class="inline-scan" src="../notation/p0137/m008.png" alt="原书行内记号" width="95" height="72" style="width:1.226em;height:auto;vertical-align:-0.186em"> 给出一个

[![原书图文，第 112 页](../../scans/p0137/b003.png)](../../scans/p0137/b003.png)

估计 <img class="inline-scan" src="../notation/p0137/m009.png" alt="原书行内记号" width="72" height="53" style="width:0.929em;height:auto;vertical-align:-0.225em"> 与极限之差。<img class="inline-scan" src="../notation/p0137/m010.png" alt="原书行内记号" width="84" height="70" style="width:1.084em;height:auto;vertical-align:-0.199em"> 从 <img class="inline-scan" src="../../scans/p0137/i005.png" alt="原书行内记号" width="37" height="38" style="width:0.477em;height:auto;vertical-align:0.013em"> 的何值起，此差小于 <img class="inline-scan" src="../../scans/p0137/i006.png" alt="原书行内记号" width="213" height="72" style="width:2.748em;height:auto;vertical-align:-0.194em"> 4。证明 <a class="formula-context" data-focus="0.22049,0.08020,0.36962,0.22476" href="../../scans/p0137/b004.png" aria-label="在原书图中定位此式">见原式</a>

[![原书图文，第 112 页](../../scans/p0137/b004.png)](../../scans/p0137/b004.png)

<img class="inline-scan" src="../notation/p0137/expr-c45211806b8656.png" alt="原书行内公式" width="188" height="72" style="width:2.423em;height:auto;vertical-align:-0.146em"> 证明 <a class="formula-context" data-focus="0.27055,0.38467,0.47632,0.52924" href="../../scans/p0137/b004.png" aria-label="在原书图中定位此式">见原式</a> … <a class="formula-context" data-focus="0.54075,0.38467,0.68865,0.52924" href="../../scans/p0137/b004.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0137/expr-e0d3f2c0b07eef.png" alt="原书行内公式" width="88" height="71" style="width:1.135em;height:auto;vertical-align:0.021em"> 证明 <a class="formula-context" data-focus="0.17463,0.77596,0.51934,0.92037" href="../../scans/p0137/b004.png" aria-label="在原书图中定位此式">见原式</a> … <a class="formula-context" data-focus="0.58143,0.77596,0.76074,0.92037" href="../../scans/p0137/b004.png" aria-label="在原书图中定位此式">见原式</a>（提示：将和与其最大项进行比较。）

<img class="inline-scan" src="../notation/p0137/expr-358096d3ba1bde.png" alt="原书行内公式" width="83" height="73" style="width:1.070em;height:auto;vertical-align:-0.147em"> 证明 <a class="formula-context" data-focus="0.22987,0.04981,0.27107,0.11939" href="../../scans/p0137/b005.png" aria-label="在原书图中定位此式">见原式</a> (. <a class="formula-context" data-focus="0.31699,0.04981,0.44917,0.11939" href="../../scans/p0137/b005.png" aria-label="在原书图中定位此式">见原式</a>

[![原书图文，第 112 页](../../scans/p0137/b005.png)](../../scans/p0137/b005.png)

<img class="inline-scan" src="../notation/p0137/expr-94da3ed24f96da.png" alt="原书行内公式" width="131" height="71" style="width:1.689em;height:auto;vertical-align:-0.057em"> 证明 <a class="formula-context" data-focus="0.24865,0.23367,0.34391,0.30325" href="../../scans/p0137/b005.png" aria-label="在原书图中定位此式">见原式</a>。

6. 证明每一个循环小数表示一个有理数。（比较第 <a class="formula-context" data-focus="0.25174,0.42505,0.30711,0.49455" href="../../scans/p0137/b005.png" aria-label="在原书图中定位此式">见原式</a> 节问题 <a class="formula-context" data-focus="0.43624,0.42505,0.46788,0.49455" href="../../scans/p0137/b005.png" aria-label="在原书图中定位此式">见原式</a> 7. 证明 <img class="inline-scan" src="../notation/p0137/expr-459ec4b3bfd942.png" alt="原书行内公式" width="142" height="122" style="width:1.832em;height:auto;vertical-align:-0.843em"> 存在并确定其值。）

<img class="inline-scan" src="../notation/p0137/m011.png" alt="原书行内记号" width="58" height="57" style="width:0.748em;height:auto;vertical-align:-0.005em"> 证明若 <img class="inline-scan" src="../notation/p0137/m012.png" alt="原书行内记号" width="38" height="40" style="width:0.490em;height:auto;vertical-align:-0.018em"> 与 <img class="inline-scan" src="../notation/p0137/m013.png" alt="原书行内记号" width="193" height="66" style="width:2.490em;height:auto;vertical-align:-0.121em"> 为正，则数列 <img class="inline-scan" src="../notation/p0137/m014.png" alt="原书行内记号" width="321" height="82" style="width:4.142em;height:auto;vertical-align:-0.070em"> 收敛于 <img class="inline-scan" src="../notation/p0137/expr-1f6ab547edeaf4.png" alt="原书行内公式" width="59" height="41" style="width:0.761em;height:auto;vertical-align:0.009em">。类似地，对任意固定的正数 <img class="inline-scan" src="../notation/p0137/expr-044d10053b19b5.png" alt="原书行内公式" width="44" height="58" style="width:0.568em;height:auto;vertical-align:-0.004em"> <img class="inline-scan" src="../notation/p0137/expr-769c82ed242c43.png" alt="原书行内公式" width="200" height="57" style="width:2.581em;height:auto;vertical-align:-0.211em"> ... <img class="inline-scan" src="../notation/p0137/expr-217fc63ccf8445.png" alt="原书行内公式" width="70" height="56" style="width:0.903em;height:auto;vertical-align:-0.198em">，证明数列 <a class="formula-context" data-focus="0.09026,0.80771,0.19735,0.87721" href="../../scans/p0137/b005.png" aria-label="在原书图中定位此式">见原式</a> ... <a class="formula-context" data-focus="0.25914,0.80771,0.32950,0.87721" href="../../scans/p0137/b005.png" aria-label="在原书图中定位此式">见原式</a> 收敛并求其极限。

9. 证明序列 <a class="formula-context" data-focus="0.39664,0.93177,0.68989,1.00000" href="../../scans/p0137/b005.png" aria-label="在原书图中定位此式">见原式</a> ... 收敛，并求其极限。

<img class="inline-scan" src="../notation/p0137/m015.png" alt="原书行内记号" width="93" height="57" style="width:1.200em;height:auto;vertical-align:-0.031em"> 若 <img class="inline-scan" src="../notation/p0137/m016.png" alt="原书行内记号" width="119" height="72" style="width:1.535em;height:auto;vertical-align:-0.186em"> 是 <img class="inline-scan" src="../notation/p0137/m017.png" alt="原书行内记号" width="56" height="51" style="width:0.723em;height:auto;vertical-align:-0.173em"> 的素因子个数，则证明

[![原书图文，第 112 页](../../scans/p0137/b006.png)](../../scans/p0137/b006.png)

<a id="page-138"></a>

## 第 113 页

[原始扫描页](../../scans/p0138.png)

<img class="inline-scan" src="../notation/p0138/m001.png" alt="原书行内记号" width="95" height="58" style="width:1.200em;height:auto;vertical-align:-0.004em"> 证明若 <img class="inline-scan" src="../notation/p0138/m002.png" alt="原书行内记号" width="370" height="74" style="width:4.674em;height:auto;vertical-align:-0.181em"> 成立，则 <img class="inline-scan" src="../notation/p0138/m003.png" alt="原书行内记号" width="373" height="74" style="width:4.712em;height:auto;vertical-align:-0.206em"> 成立，其中 <img class="inline-scan" src="../notation/p0138/m004.png" alt="原书行内记号" width="71" height="56" style="width:0.897em;height:auto;vertical-align:-0.206em"> 为算术

[![原书图文，第 113 页](../../scans/p0138/b001.png)](../../scans/p0138/b001.png)

<img class="inline-scan" src="../notation/p0138/m005.png" alt="原书行内记号" width="95" height="58" style="width:1.200em;height:auto;vertical-align:-0.042em"> 若 <img class="inline-scan" src="../notation/p0138/m006.png" alt="原书行内记号" width="334" height="68" style="width:4.219em;height:auto;vertical-align:-0.244em">……<img class="inline-scan" src="../notation/p0138/m007.png" alt="原书行内记号" width="326" height="76" style="width:4.118em;height:auto;vertical-align:-0.269em">，则证明（提示：将 <img class="inline-scan" src="../notation/p0138/m008.png" alt="原书行内记号" width="104" height="78" style="width:1.314em;height:auto;vertical-align:-0.055em"> 作为因子提出。）

14.证明<a class="formula-context" data-focus="0.23379,0.90883,0.54958,0.96558" href="../../scans/p0138/b001.png" aria-label="在原书图中定位此式">见原式</a><img class="inline-scan" src="../notation/p0138/m009.png" alt="原书行内记号" width="129" height="60" style="width:1.629em;height:auto;vertical-align:0.007em">设<img class="inline-scan" src="../notation/p0138/m010.png" alt="原书行内记号" width="73" height="55" style="width:0.922em;height:auto;vertical-align:-0.157em">设给定一数列，该数列<img class="inline-scan" src="../../scans/p0138/i002.png" alt="原书行内记号" width="600" height="79" style="width:7.579em;height:auto;vertical-align:-0.240em">其中<img class="inline-scan" src="../notation/p0138/expr-ff06a094957889.png" alt="原书行内公式" width="248" height="82" style="width:3.133em;height:auto;vertical-align:-0.283em">是收敛的。证明 <img class="inline-scan" src="../notation/p0138/expr-73d040b2a6b721.png" alt="原书行内公式" width="73" height="54" style="width:0.922em;height:auto;vertical-align:-0.169em"> 收敛。若 <img class="inline-scan" src="../notation/p0138/expr-4363f430409531.png" alt="原书行内公式" width="402" height="82" style="width:5.078em;height:auto;vertical-align:-0.270em"> 成立，则 <img class="inline-scan" src="../notation/p0138/m011.png" alt="原书行内记号" width="73" height="53" style="width:0.922em;height:auto;vertical-align:-0.182em"> 未必收敛。

16. 证明该关系式

[![原书图文，第 113 页](../../scans/p0138/b002.png)](../../scans/p0138/b002.png)

对任意非负整数 <img class="inline-scan" src="../../scans/p0138/i003.png" alt="原书行内记号" width="60" height="57" style="width:0.758em;height:auto;vertical-align:-0.013em">（提示：关于 <img class="inline-scan" src="../notation/p0138/m012.png" alt="原书行内记号" width="44" height="60" style="width:0.556em;height:auto;vertical-align:-0.018em"> 使用归纳法，并利用关系式）

[![原书图文，第 113 页](../../scans/p0138/b003.png)](../../scans/p0138/b003.png)

将 <a class="formula-context" data-focus="0.15035,0.49448,0.27475,0.69490" href="../../scans/p0138/b003.png" aria-label="在原书图中定位此式">见原式</a> 按 <img class="inline-scan" src="../notation/p0138/expr-af176c854b3dd7.png" alt="原书行内公式" width="67" height="72" style="width:0.846em;height:auto;vertical-align:-0.194em"> 的幂展开。第 1.7 节，第 70 页 <img class="inline-scan" src="../notation/p0138/m013.png" alt="原书行内记号" width="94" height="60" style="width:1.187em;height:auto;vertical-align:-0.018em"> 设 <img class="inline-scan" src="../notation/p0138/m014.png" alt="原书行内记号" width="67" height="56" style="width:0.846em;height:auto;vertical-align:-0.220em"> 和 <img class="inline-scan" src="../notation/p0138/m015.png" alt="原书行内记号" width="65" height="75" style="width:0.821em;height:auto;vertical-align:-0.220em"> 为任意两个正数，并设 <img class="inline-scan" src="../notation/p0138/m016.png" alt="原书行内记号" width="265" height="77" style="width:3.347em;height:auto;vertical-align:-0.233em"> 设 <img class="inline-scan" src="../notation/p0138/m017.png" alt="原书行内记号" width="68" height="58" style="width:0.859em;height:auto;vertical-align:-0.220em"> 和 <img class="inline-scan" src="../notation/p0138/m018.png" alt="原书行内记号" width="65" height="76" style="width:0.821em;height:auto;vertical-align:-0.233em"> 由方程定义。

[![原书图文，第 113 页](../../scans/p0138/b004.png)](../../scans/p0138/b004.png)

同样地，设

[![原书图文，第 113 页](../../scans/p0138/b005.png)](../../scans/p0138/b005.png)

并且，一般而言，

[![原书图文，第 113 页](../../scans/p0138/b006.png)](../../scans/p0138/b006.png)

证明 <img class="inline-scan" src="../notation/p0138/m019.png" alt="原书行内记号" width="91" height="73" style="width:1.149em;height:auto;vertical-align:-0.156em"> 数列 <img class="inline-scan" src="../notation/p0138/m020.png" alt="原书行内记号" width="248" height="57" style="width:3.133em;height:auto;vertical-align:-0.206em">、<img class="inline-scan" src="../notation/p0138/m021.png" alt="原书行内记号" width="56" height="27" style="width:0.707em;height:auto;vertical-align:-0.156em"> 收敛，<img class="inline-scan" src="../notation/p0138/m022.png" alt="原书行内记号" width="88" height="73" style="width:1.112em;height:auto;vertical-align:-0.156em"> 数列 <img class="inline-scan" src="../../scans/p0138/i010.png" alt="原书行内记号" width="367" height="75" style="width:4.636em;height:auto;vertical-align:-0.215em"> 收敛，且 <img class="inline-scan" src="../../scans/p0138/i011.png" alt="原书行内记号" width="82" height="71" style="width:1.036em;height:auto;vertical-align:-0.164em"> 这两个数列具有相同的极限。（此极限称为 <img class="inline-scan" src="../notation/p0138/m023.png" alt="原书行内记号" width="66" height="59" style="width:0.834em;height:auto;vertical-align:-0.257em"> 与 <img class="inline-scan" src="../notation/p0138/m024.png" alt="原书行内记号" width="111" height="79" style="width:1.402em;height:auto;vertical-align:-0.269em"> 的算术 - 几何平均数）

<a id="page-139"></a>

## 第 114 页

[原始扫描页](../../scans/p0139.png)

<img class="inline-scan" src="../../scans/p0139/i001.png" alt="原书行内记号" width="92" height="58" style="width:1.150em;height:auto;vertical-align:-0.013em"> 证明数列的极限

[![原书图文，第 114 页](../../scans/p0139/b001.png)](../../scans/p0139/b001.png)

<img class="inline-scan" src="../notation/p0139/m001.png" alt="原书行内记号" width="91" height="74" style="width:1.138em;height:auto;vertical-align:-0.193em"> 存在且 <img class="inline-scan" src="../notation/p0139/m002.png" alt="原书行内记号" width="90" height="72" style="width:1.125em;height:auto;vertical-align:-0.193em"> 它等于 <img class="inline-scan" src="../notation/p0139/m003.png" alt="原书行内记号" width="57" height="59" style="width:0.713em;height:auto;vertical-align:-0.055em"> <img class="inline-scan" src="../notation/p0139/m004.png" alt="原书行内记号" width="93" height="60" style="width:1.163em;height:auto;vertical-align:-0.005em">。证明该数列的极限存在。证明该极限小于 <img class="inline-scan" src="../../scans/p0139/i002.png" alt="原书行内记号" width="23" height="56" style="width:0.288em;height:auto;vertical-align:-0.013em"> 但不小于 <img class="inline-scan" src="../../scans/p0139/i003.png" alt="原书行内记号" width="57" height="79" style="width:0.713em;height:auto;vertical-align:-0.225em"> <img class="inline-scan" src="../../scans/p0139/i004.png" alt="原书行内记号" width="59" height="57" style="width:0.738em;height:auto;vertical-align:0.000em">。证明数列的极限

[![原书图文，第 114 页](../../scans/p0139/b002.png)](../../scans/p0139/b002.png)

存在，等于前述例子的极限。

<img class="inline-scan" src="../../scans/p0139/i005.png" alt="原书行内记号" width="58" height="56" style="width:0.725em;height:auto;vertical-align:-0.013em"> 求出前两句中极限 <img class="inline-scan" src="../../scans/p0139/i006.png" alt="原书行内记号" width="51" height="55" style="width:0.638em;height:auto;vertical-align:-0.013em"> 的如下界限。

[![原书图文，第 114 页](../../scans/p0139/b003.png)](../../scans/p0139/b003.png)

<img class="inline-scan" src="../notation/p0139/m005.png" alt="原书行内记号" width="94" height="60" style="width:1.175em;height:auto;vertical-align:-0.018em"> 设 <img class="inline-scan" src="../notation/p0139/m006.png" alt="原书行内记号" width="175" height="78" style="width:2.188em;height:auto;vertical-align:-0.255em"> 为任意两个正数，并设 <img class="inline-scan" src="../notation/p0139/m007.png" alt="原书行内记号" width="240" height="79" style="width:3.000em;height:auto;vertical-align:-0.255em">。设且一般

[![原书图文，第 114 页](../../scans/p0139/b004.png)](../../scans/p0139/b004.png)

证明序列 <a class="formula-context" data-focus="0.34883,0.70981,0.47629,1.00000" href="../../scans/p0139/b004.png" aria-label="在原书图中定位此式">见原式</a> 和 <img class="inline-scan" src="../notation/p0139/expr-6565a6db03b4f6.png" alt="原书行内公式" width="325" height="77" style="width:4.063em;height:auto;vertical-align:-0.230em"> 收敛且具有相同的极限。

[![原书图文，第 114 页](../../scans/p0139/b005.png)](../../scans/p0139/b005.png)

<img class="inline-scan" src="../notation/p0139/expr-b2f3998a382366.png" alt="原书行内公式" width="94" height="60" style="width:1.170em;height:auto;vertical-align:-0.005em">证明李群<a class="formula-context" data-focus="0.31520,0.29041,0.60505,0.80592" href="../../scans/p0139/b005.png" aria-label="在原书图中定位此式">见原式</a>. "<a class="formula-context" data-focus="0.67343,0.29041,0.81546,0.80592" href="../../scans/p0139/b005.png" aria-label="在原书图中定位此式">见原式</a>....<img class="inline-scan" src="../notation/p0139/expr-dfee02ec30fc3a.png" alt="原书行内公式" width="201" height="72" style="width:2.502em;height:auto;vertical-align:-0.117em">考虑乘积的<img class="inline-scan" src="../../scans/p0139/i007.png" alt="原书行内记号" width="106" height="57" style="width:1.325em;height:auto;vertical-align:-0.025em">展开式的部分和<img class="inline-scan" src="../notation/p0139/m008.png" alt="原书行内记号" width="36" height="40" style="width:0.450em;height:auto;vertical-align:-0.018em">并且说谎。）

<img class="inline-scan" src="../../scans/p0139/i009.png" alt="原书行内记号" width="184" height="71" style="width:2.300em;height:auto;vertical-align:-0.163em"> 在不引用二项式定理的情况下，证明 <img class="inline-scan" src="../../scans/p0139/i011.png" alt="原书行内记号" width="508" height="75" style="width:6.350em;height:auto;vertical-align:-0.150em"> 是单调递增的，<img class="inline-scan" src="../notation/p0139/expr-e4a40668b8849a.png" alt="原书行内公式" width="595" height="80" style="width:7.438em;height:auto;vertical-align:-0.193em"> 是单调递减的。（提示：考虑 <img class="inline-scan" src="../notation/p0139/expr-d66a8f039ecb90.png" alt="原书行内公式" width="237" height="83" style="width:2.963em;height:auto;vertical-align:-0.267em"> 和 <img class="inline-scan" src="../notation/p0139/expr-647182eef4236a.png" alt="原书行内公式" width="255" height="84" style="width:3.188em;height:auto;vertical-align:-0.267em">；利用第 1.5 节习题的结果。）

[![原书图文，第 114 页](../../scans/p0139/b006.png)](../../scans/p0139/b006.png)

<img class="inline-scan" src="../notation/p0139/m009.png" alt="原书行内记号" width="90" height="74" style="width:1.125em;height:auto;vertical-align:-0.268em"> 哪个数更大：<img class="inline-scan" src="../notation/p0139/m010.png" alt="原书行内记号" width="582" height="74" style="width:7.275em;height:auto;vertical-align:-0.255em"> 还是 <img class="inline-scan" src="../notation/p0139/m011.png" alt="原书行内记号" width="581" height="76" style="width:7.263em;height:auto;vertical-align:-0.243em"> <img class="inline-scan" src="../../scans/p0139/i012.png" alt="原书行内记号" width="185" height="70" style="width:2.313em;height:auto;vertical-align:-0.175em">？由问题 <img class="inline-scan" src="../../scans/p0139/i013.png" alt="原书行内记号" width="74" height="55" style="width:0.925em;height:auto;vertical-align:-0.013em"> 的结果可知

[![原书图文，第 114 页](../../scans/p0139/b007.png)](../../scans/p0139/b007.png)

<img class="inline-scan" src="../notation/p0139/m012.png" alt="原书行内记号" width="88" height="72" style="width:1.100em;height:auto;vertical-align:-0.168em"> 对于 <img class="inline-scan" src="../notation/p0139/m013.png" alt="原书行内记号" width="193" height="61" style="width:2.413em;height:auto;vertical-align:-0.043em">，推导更精细的不等式

[![原书图文，第 114 页](../../scans/p0139/b008.png)](../../scans/p0139/b008.png)

<img class="inline-scan" src="../notation/p0139/expr-b98af5e4196a1c.png" alt="原书行内公式" width="131" height="60" style="width:1.638em;height:auto;vertical-align:-0.042em">若<img class="inline-scan" src="../notation/p0139/expr-e24fc86ea259e2.png" alt="原书行内公式" width="247" height="71" style="width:3.088em;height:auto;vertical-align:-0.204em">且<img class="inline-scan" src="../notation/p0139/expr-3d5ee9723ec32a.png" alt="原书行内公式" width="473" height="155" style="width:5.913em;height:auto;vertical-align:-0.854em">则<a class="formula-context" data-focus="0.55526,0.64725,0.73183,0.87103" href="../../scans/p0139/b008.png" aria-label="在原书图中定位此式">见原式</a>

<a id="page-140"></a>

## 第 115 页

[原始扫描页](../../scans/p0140.png)

<img class="inline-scan" src="../../scans/p0140/i001.png" alt="原书行内记号" width="92" height="58" style="width:1.150em;height:auto;vertical-align:-0.025em"> 利用问题 <img class="inline-scan" src="../../scans/p0140/i002.png" alt="原书行内记号" width="70" height="56" style="width:0.875em;height:auto;vertical-align:-0.013em"> 计算下列数列的极限：

[![原书图文，第 115 页](../../scans/p0140/b001.png)](../../scans/p0140/b001.png)

<img class="inline-scan" src="../../scans/p0140/i003.png" alt="原书行内记号" width="93" height="57" style="width:1.163em;height:auto;vertical-align:-0.025em"> 利用问题 <img class="inline-scan" src="../../scans/p0140/i004.png" alt="原书行内记号" width="103" height="56" style="width:1.288em;height:auto;vertical-align:-0.025em"> 证明

[![原书图文，第 115 页](../../scans/p0140/b002.png)](../../scans/p0140/b002.png)

其中 <a class="formula-context" data-focus="0.09384,0.06096,0.10962,0.11336" href="../../scans/p0140/b002.png" aria-label="在原书图中定位此式">见原式</a> 是这样一个数：其 <a class="formula-context" data-focus="0.37555,0.06096,0.41714,0.11336" href="../../scans/p0140/b002.png" aria-label="在原书图中定位此式">见原式</a> 次根趋于 1；（参见附录，第 <img class="inline-scan" src="../notation/p0140/expr-4c2bf5a0fb10d7.png" alt="原书行内公式" width="86" height="73" style="width:1.075em;height:auto;vertical-align:-0.154em"> 章（提示：比较第 <img class="inline-scan" src="../notation/p0140/m001.png" alt="原书行内记号" width="111" height="70" style="width:1.388em;height:auto;vertical-align:-0.180em"> 节第 <img class="inline-scan" src="../notation/p0140/m002.png" alt="原书行内记号" width="154" height="72" style="width:1.925em;height:auto;vertical-align:-0.180em"> <a class="formula-context" data-focus="0.03938,0.35026,0.07305,0.40266" href="../../scans/p0140/b002.png" aria-label="在原书图中定位此式">见原式</a> 题。由上述结果证明：<a class="formula-context" data-focus="0.57175,0.35026,0.59968,0.40266" href="../../scans/p0140/b002.png" aria-label="在原书图中定位此式">见原式</a> 收敛。）

<img class="inline-scan" src="../notation/p0140/m003.png" alt="原书行内记号" width="95" height="59" style="width:1.188em;height:auto;vertical-align:-0.017em"> 设 <img class="inline-scan" src="../notation/p0140/m004.png" alt="原书行内记号" width="50" height="62" style="width:0.625em;height:auto;vertical-align:-0.279em"> 与 <img class="inline-scan" src="../notation/p0140/m005.png" alt="原书行内记号" width="41" height="63" style="width:0.513em;height:auto;vertical-align:-0.304em"> 为任意自然数。计算 <img class="inline-scan" src="../../scans/p0140/i005.png" alt="原书行内记号" width="83" height="71" style="width:1.038em;height:auto;vertical-align:-0.225em"> 中每个上述表达式在 <img class="inline-scan" src="../../scans/p0140/i006.png" alt="原书行内记号" width="225" height="43" style="width:2.813em;height:auto;vertical-align:-0.025em"> <img class="inline-scan" src="../notation/p0140/m006.png" alt="原书行内记号" width="132" height="74" style="width:1.650em;height:auto;vertical-align:-0.218em"> 时的极限。设 <img class="inline-scan" src="../notation/p0140/m007.png" alt="原书行内记号" width="327" height="61" style="width:4.088em;height:auto;vertical-align:-0.293em">、<img class="inline-scan" src="../notation/p0140/m008.png" alt="原书行内记号" width="90" height="54" style="width:1.125em;height:auto;vertical-align:-0.193em"> 为非负整数，且满足 <img class="inline-scan" src="../notation/p0140/m009.png" alt="原书行内记号" width="334" height="70" style="width:4.175em;height:auto;vertical-align:-0.205em"> ... <img class="inline-scan" src="../notation/p0140/m010.png" alt="原书行内记号" width="191" height="67" style="width:2.388em;height:auto;vertical-align:-0.143em">。说明如何求得公式。

[![原书图文，第 115 页](../../scans/p0140/b003.png)](../../scans/p0140/b003.png)

如何求 <a class="formula-context" data-focus="0.22671,0.18045,0.29092,0.26272" href="../../scans/p0140/b003.png" aria-label="在原书图中定位此式">见原式</a>……

16.如果 <img class="inline-scan" src="../notation/p0140/expr-899b229c9e410f.png" alt="原书行内公式" width="71" height="55" style="width:0.888em;height:auto;vertical-align:-0.193em"> 是单调的且 <a class="formula-context" data-focus="0.41675,0.35869,0.44389,0.44095" href="../../scans/p0140/b003.png" aria-label="在原书图中定位此式">见原式</a> 收敛，证明 <a class="formula-context" data-focus="0.72968,0.35869,0.88820,0.44095" href="../../scans/p0140/b003.png" aria-label="在原书图中定位此式">见原式</a> <img class="inline-scan" src="../notation/p0140/m011.png" alt="原书行内记号" width="93" height="58" style="width:1.163em;height:auto;vertical-align:-0.018em">。若 <img class="inline-scan" src="../notation/p0140/m012.png" alt="原书行内记号" width="137" height="73" style="width:1.713em;height:auto;vertical-align:-0.193em"> 单调递减且极限为 <img class="inline-scan" src="../notation/p0140/m013.png" alt="原书行内记号" width="41" height="58" style="width:0.513em;height:auto;vertical-align:0.020em">，并对所有 <img class="inline-scan" src="../notation/p0140/expr-f86101a2950ef7.png" alt="原书行内公式" width="62" height="71" style="width:0.773em;height:auto;vertical-align:-0.155em"> 有 <img class="inline-scan" src="../notation/p0140/m014.png" alt="原书行内记号" width="866" height="82" style="width:10.825em;height:auto;vertical-align:-0.230em">，则证明 <a class="formula-context" data-focus="0.30649,0.60872,0.42890,0.69124" href="../../scans/p0140/b003.png" aria-label="在原书图中定位此式">见原式</a>。第 1.8 节，第 82 页 <img class="inline-scan" src="../notation/p0140/m015.png" alt="原书行内记号" width="57" height="59" style="width:0.713em;height:auto;vertical-align:-0.068em"> 证明：对每个 <img class="inline-scan" src="../notation/p0140/m017.png" alt="原书行内记号" width="41" height="38" style="width:0.513em;height:auto;vertical-align:0.057em"> 的值，<img class="inline-scan" src="../notation/p0140/m016.png" alt="原书行内记号" width="460" height="76" style="width:5.750em;height:auto;vertical-align:-0.180em"> 均存在，且等于 <img class="inline-scan" src="../notation/p0140/m018.png" alt="原书行内记号" width="27" height="58" style="width:0.338em;height:auto;vertical-align:0.057em"> 或 <img class="inline-scan" src="../notation/p0140/m019.png" alt="原书行内记号" width="41" height="57" style="width:0.513em;height:auto;vertical-align:-0.029em">，视 <img class="inline-scan" src="../../scans/p0140/i010.png" alt="原书行内记号" width="40" height="35" style="width:0.500em;height:auto;vertical-align:0.063em"> 是否为整数而定。

<img class="inline-scan" src="../notation/p0140/m020.png" alt="原书行内记号" width="192" height="72" style="width:2.400em;height:auto;vertical-align:-0.229em"> 证明对于 <img class="inline-scan" src="../notation/p0140/m022.png" alt="原书行内记号" width="41" height="38" style="width:0.513em;height:auto;vertical-align:0.071em"> 的每一个值，<img class="inline-scan" src="../notation/p0140/m021.png" alt="原书行内记号" width="773" height="77" style="width:9.663em;height:auto;vertical-align:-0.204em"> 都存在，且

[![原书图文，第 115 页](../../scans/p0140/b004.png)](../../scans/p0140/b004.png)

等于 1 或 0，取决于 <img class="inline-scan" src="../notation/p0140/expr-e3e75050f32d6a.png" alt="原书行内公式" width="43" height="38" style="width:0.538em;height:auto;vertical-align:0.033em"> 是有理数还是无理数。

<img class="inline-scan" src="../notation/p0140/expr-fd7f2dc5794713.png" alt="原书行内公式" width="89" height="73" style="width:1.113em;height:auto;vertical-align:-0.192em"> 讨论这些极限函数的连续性。

<a id="page-141"></a>

## 第 116 页

[原始扫描页](../../scans/p0141.png)

3. 设 f(x) 在 0 ≤ x ≤ 1 上连续。又设 f(x) 只取有理值，且当 x = ½ 时 f(x) = ½。证明该函数在各点的值都为 ½。

[![原书图文，第 116 页](../../scans/p0141/b001.png)](../../scans/p0141/b001.png)

第 <img class="inline-scan" src="../notation/p0141/m001.png" alt="原书行内记号" width="173" height="70" style="width:2.163em;height:auto;vertical-align:-0.168em"> 节，第 <img class="inline-scan" src="../notation/p0141/m002.png" alt="原书行内记号" width="75" height="58" style="width:0.938em;height:auto;vertical-align:-0.030em"> <img class="inline-scan" src="../notation/p0141/m003.png" alt="原书行内记号" width="56" height="58" style="width:0.700em;height:auto;vertical-align:-0.029em"> 页。设 <img class="inline-scan" src="../notation/p0141/m004.png" alt="原书行内记号" width="564" height="82" style="width:7.050em;height:auto;vertical-align:-0.279em"> 为任意有理数，其中 <img class="inline-scan" src="../../scans/p0141/i002.png" alt="原书行内记号" width="341" height="60" style="width:4.263em;height:auto;vertical-align:-0.288em"> 为整数，<img class="inline-scan" src="../../scans/p0141/i003.png" alt="原书行内记号" width="123" height="61" style="width:1.538em;height:auto;vertical-align:-0.275em"> 为正数。关于整数 <img class="inline-scan" src="../notation/p0141/m005.png" alt="原书行内记号" width="341" height="62" style="width:4.263em;height:auto;vertical-align:-0.293em">，定义

[![原书图文，第 116 页](../../scans/p0141/b002.png)](../../scans/p0141/b002.png)

<img class="inline-scan" src="../../scans/p0141/i005.png" alt="原书行内记号" width="61" height="54" style="width:0.763em;height:auto;vertical-align:-0.013em"> 证明对于有理数数列的嵌套序列 <img class="inline-scan" src="../notation/p0141/m006.png" alt="原书行内记号" width="231" height="72" style="width:2.888em;height:auto;vertical-align:-0.204em"> 和 <img class="inline-scan" src="../notation/p0141/m007.png" alt="原书行内记号" width="272" height="72" style="width:3.400em;height:auto;vertical-align:-0.192em">，以下每个条件都是等价于……的必要且充分条件：

[![原书图文，第 116 页](../../scans/p0141/b003.png)](../../scans/p0141/b003.png)

<img class="inline-scan" src="../notation/p0141/m008.png" alt="原书行内记号" width="406" height="73" style="width:5.075em;height:auto;vertical-align:-0.179em"> 是一个趋于零的数列。3. 给定 <img class="inline-scan" src="../notation/p0141/expr-ea83bc57a9e20f.png" alt="原书行内公式" width="1120" height="86" style="width:14.000em;height:auto;vertical-align:-0.293em">，验证加法与减法的定义，

[![原书图文，第 116 页](../../scans/p0141/b004.png)](../../scans/p0141/b004.png)

是有意义的。具体而言，验证如下：

[![原书图文，第 116 页](../../scans/p0141/b005.png)](../../scans/p0141/b005.png)

<img class="inline-scan" src="../notation/p0141/expr-7343a34d15214e.png" alt="原书行内公式" width="71" height="72" style="width:0.888em;height:auto;vertical-align:-0.167em"> 事实上，当 <img class="inline-scan" src="../notation/p0141/m009.png" alt="原书行内记号" width="41" height="37" style="width:0.513em;height:auto;vertical-align:0.033em"> 与 y 为有理数时，<img class="inline-scan" src="../notation/p0141/expr-9348e56b4fd26d.png" alt="原书行内公式" width="195" height="62" style="width:2.438em;height:auto;vertical-align:-0.154em"> 和 <img class="inline-scan" src="../notation/p0141/expr-fa3c9def7a59d6.png" alt="原书行内公式" width="197" height="52" style="width:2.463em;height:auto;vertical-align:-0.142em"> 的给定表示是嵌套集；

[![原书图文，第 116 页](../../scans/p0141/b006.png)](../../scans/p0141/b006.png)

<img class="inline-scan" src="../notation/p0141/expr-5985e6698c78ca.png" alt="原书行内公式" width="91" height="73" style="width:1.138em;height:auto;vertical-align:-0.205em"> 若 <img class="inline-scan" src="../notation/p0141/expr-f1faca2e5fe152.png" alt="原书行内公式" width="213" height="63" style="width:2.663em;height:auto;vertical-align:-0.193em">，则 <img class="inline-scan" src="../notation/p0141/expr-2e75076cd11097.png" alt="原书行内公式" width="504" height="63" style="width:6.300em;height:auto;vertical-align:-0.205em">，其中 <img class="inline-scan" src="../notation/p0141/expr-e5f2712a059a55.png" alt="原书行内公式" width="30" height="38" style="width:0.375em;height:auto;vertical-align:0.007em"> 为任意实数。

<img class="inline-scan" src="../../scans/p0141/i008.png" alt="原书行内记号" width="86" height="69" style="width:1.075em;height:auto;vertical-align:-0.150em"> 定义乘积 <img class="inline-scan" src="../../scans/p0141/i009.png" alt="原书行内记号" width="77" height="51" style="width:0.963em;height:auto;vertical-align:-0.163em">，并具体验证你的定义

[![原书图文，第 116 页](../../scans/p0141/b007.png)](../../scans/p0141/b007.png)

积是有意义的。

<a class="formula-context" data-focus="0.07256,0.21034,0.09977,0.49605" href="../../scans/p0141/b007.png" aria-label="在原书图中定位此式">见原式</a> 即当 <img class="inline-scan" src="../notation/p0141/expr-339524f7d21045.png" alt="原书行内公式" width="41" height="37" style="width:0.513em;height:auto;vertical-align:0.046em"> 与 <img class="inline-scan" src="../notation/p0141/expr-16dc876bff7a4d.png" alt="原书行内公式" width="41" height="53" style="width:0.513em;height:auto;vertical-align:-0.142em"> 为有理数时，给定的嵌套集确实是 <img class="inline-scan" src="../notation/p0141/expr-e8103d6935e3d7.png" alt="原书行内公式" width="80" height="54" style="width:1.000em;height:auto;vertical-align:-0.179em"> 的嵌套集。

<img class="inline-scan" src="../notation/p0141/m010.png" alt="原书行内记号" width="92" height="73" style="width:1.149em;height:auto;vertical-align:-0.180em"> 若 <img class="inline-scan" src="../notation/p0141/m011.png" alt="原书行内记号" width="194" height="62" style="width:2.422em;height:auto;vertical-align:-0.167em"> 且 <img class="inline-scan" src="../notation/p0141/m012.png" alt="原书行内记号" width="205" height="69" style="width:2.560em;height:auto;vertical-align:-0.167em">，则 <img class="inline-scan" src="../notation/p0141/m013.png" alt="原书行内记号" width="273" height="62" style="width:3.409em;height:auto;vertical-align:-0.155em"> <img class="inline-scan" src="../../scans/p0141/i010.png" alt="原书行内记号" width="59" height="56" style="width:0.738em;height:auto;vertical-align:-0.025em">。证明以下原理是等价的，即任何

[![原书图文，第 116 页](../../scans/p0141/b008.png)](../../scans/p0141/b008.png)

可以推导出任何其他的。<img class="inline-scan" src="../notation/p0141/expr-2107a6c24e6047.png" alt="原书行内公式" width="91" height="72" style="width:1.138em;height:auto;vertical-align:-0.180em"> 每一个端点为实数的嵌套区间序列包含一个实数。

[![原书图文，第 116 页](../../scans/p0141/b009.png)](../../scans/p0141/b009.png)

<img class="inline-scan" src="../notation/p0141/m014.png" alt="原书行内记号" width="88" height="72" style="width:1.100em;height:auto;vertical-align:-0.180em"> 每一个有界单调数列都收敛。<img class="inline-scan" src="../notation/p0141/expr-65edbe77f1ca82.png" alt="原书行内公式" width="84" height="72" style="width:1.050em;height:auto;vertical-align:-0.193em"> 每一个有界无穷数列至少有一个聚点或极限点。

[![原书图文，第 116 页](../../scans/p0141/b010.png)](../../scans/p0141/b010.png)

<img class="inline-scan" src="../notation/p0141/expr-c292a5f7b45354.png" alt="原书行内公式" width="97" height="72" style="width:1.213em;height:auto;vertical-align:-0.180em"> 每一个柯西序列都收敛。<img class="inline-scan" src="../notation/p0141/expr-bfb6edc96999df.png" alt="原书行内公式" width="84" height="72" style="width:1.050em;height:auto;vertical-align:-0.204em"> 每一个有界实数集都有下确界和上确界。

杂题 <img class="inline-scan" src="../notation/p0141/m015.png" alt="原书行内记号" width="58" height="58" style="width:0.725em;height:auto;vertical-align:-0.029em"> 若 <img class="inline-scan" src="../notation/p0141/m016.png" alt="原书行内记号" width="337" height="57" style="width:4.213em;height:auto;vertical-align:-0.229em">，<img class="inline-scan" src="../notation/p0141/m017.png" alt="原书行内记号" width="254" height="70" style="width:3.175em;height:auto;vertical-align:-0.179em">，证明加权平均

[![原书图文，第 116 页](../../scans/p0141/b011.png)](../../scans/p0141/b011.png)

介于 <img class="inline-scan" src="../notation/p0141/m018.png" alt="原书行内记号" width="110" height="58" style="width:1.375em;height:auto;vertical-align:-0.004em"> 的最大值与最小值之间。

<a id="page-142"></a>

## 第 117 页

[原始扫描页](../../scans/p0142.png)

3. 证明在 <a class="formula-context" data-focus="0.20543,0.04157,0.32712,0.34549" href="../../scans/p0142/b001.png" aria-label="在原书图中定位此式">见原式</a> 下

[![原书图文，第 117 页](../../scans/p0142/b001.png)](../../scans/p0142/b001.png)

用 <img class="inline-scan" src="../../scans/p0142/i001.png" alt="原书行内记号" width="94" height="54" style="width:1.213em;height:auto;vertical-align:-0.013em"> <img class="inline-scan" src="../notation/p0142/m001.png" alt="原书行内记号" width="58" height="58" style="width:0.744em;height:auto;vertical-align:-0.044em"> 的图像几何地解释这一结果若 <img class="inline-scan" src="../notation/p0142/m002.png" alt="原书行内记号" width="337" height="71" style="width:4.325em;height:auto;vertical-align:-0.249em"> ... <img class="inline-scan" src="../notation/p0142/m003.png" alt="原书行内记号" width="153" height="68" style="width:1.964em;height:auto;vertical-align:-0.211em"> 且 <img class="inline-scan" src="../notation/p0142/m004.png" alt="原书行内记号" width="331" height="77" style="width:4.248em;height:auto;vertical-align:-0.262em"> ... <img class="inline-scan" src="../notation/p0142/m005.png" alt="原书行内记号" width="173" height="73" style="width:2.220em;height:auto;vertical-align:-0.223em"> 证明了 <img class="inline-scan" src="../notation/p0142/expr-82edadc13d9c7a.png" alt="原书行内公式" width="186" height="71" style="width:2.400em;height:auto;vertical-align:-0.147em">，请证明序列 <img class="inline-scan" src="../notation/p0142/expr-c6a232ba4a00be.png" alt="原书行内公式" width="416" height="58" style="width:5.368em;height:auto;vertical-align:-0.238em"> 可写为序列 <img class="inline-scan" src="../notation/p0142/expr-d9062885582109.png" alt="原书行内公式" width="436" height="56" style="width:5.626em;height:auto;vertical-align:-0.212em"> 的部分和序列，其中 <img class="inline-scan" src="../notation/p0142/expr-022e61911c77f0.png" alt="原书行内公式" width="514" height="55" style="width:6.632em;height:auto;vertical-align:-0.199em"> 适用于 <img class="inline-scan" src="../notation/p0142/expr-1b34983c9494ca.png" alt="原书行内公式" width="185" height="65" style="width:2.387em;height:auto;vertical-align:-0.096em"> 且 <img class="inline-scan" src="../notation/p0142/m006.png" alt="原书行内记号" width="267" height="56" style="width:3.445em;height:auto;vertical-align:-0.147em"> <a class="formula-context" data-focus="0.03704,0.46217,0.06992,0.52957" href="../../scans/p0142/b002.png" aria-label="在原书图中定位此式">见原式</a>。请将序列 <img class="inline-scan" src="../notation/p0142/expr-9d03e0cd060245.png" alt="原书行内公式" width="256" height="78" style="width:3.303em;height:auto;vertical-align:-0.198em"> 写为某个序列的部分和。<img class="inline-scan" src="../notation/p0142/expr-0cc9746ac1adcd.png" alt="原书行内公式" width="84" height="71" style="width:1.084em;height:auto;vertical-align:-0.172em"> 从上述结果推导该序列 <img class="inline-scan" src="../notation/p0142/expr-75f4301cb39920.png" alt="原书行内公式" width="107" height="59" style="width:1.381em;height:auto;vertical-align:-0.056em"> 的部分和公式。

[![原书图文，第 117 页](../../scans/p0142/b002.png)](../../scans/p0142/b002.png)

<img class="inline-scan" src="../notation/p0142/expr-d9194b8d7432ed.png" alt="原书行内公式" width="97" height="73" style="width:1.252em;height:auto;vertical-align:-0.212em">从公式 [[M 数字]] 的<a class="formula-context" data-focus="0.37793,0.70559,0.50683,0.77298" href="../../scans/p0142/b002.png" aria-label="在原书图中定位此式">见原式</a>...<a class="formula-context" data-focus="0.56888,0.70559,0.63171,0.77298" href="../../scans/p0142/b002.png" aria-label="在原书图中定位此式">见原式</a>求 6 的公式。若连续项之差为常数，则称该序列为一阶等差数列；若连续项之差构成一阶等差数列，则称该序列为二阶等差数列；一般地，若连续项之差构成一阶等差数列，则称该序列为 n 阶等差数列。<img class="inline-scan" src="../../scans/p0142/i002.png" alt="原书行内记号" width="41" height="57" style="width:0.529em;height:auto;vertical-align:-0.039em">如果连续项之差构成

[![原书图文，第 117 页](../../scans/p0142/b003.png)](../../scans/p0142/b003.png)

一个 <img class="inline-scan" src="../notation/p0142/expr-fd3d7194b2299c.png" alt="原书行内公式" width="264" height="71" style="width:3.406em;height:auto;vertical-align:-0.185em"> 阶的等差数列。数字 4, 6, 13, 27, 50, 84 是该等差数列的前六项。其阶的最小可能值是多少？具有这些初始项的阶最小的等差数列的第八项是多少？

7. 证明二阶等差数列的第 <img class="inline-scan" src="../notation/p0142/expr-f96c8dfee4e9d0.png" alt="原书行内公式" width="106" height="60" style="width:1.368em;height:auto;vertical-align:-0.043em"> 项可以写成 <img class="inline-scan" src="../notation/p0142/expr-4c1b692600768b.png" alt="原书行内公式" width="461" height="75" style="width:5.948em;height:auto;vertical-align:-0.211em"> 的形式，其中 <img class="inline-scan" src="../notation/p0142/expr-46c2129a417f0c.png" alt="原书行内公式" width="197" height="70" style="width:2.542em;height:auto;vertical-align:-0.198em"> 为独立量。

[![原书图文，第 117 页](../../scans/p0142/b004.png)](../../scans/p0142/b004.png)

<a class="formula-context" data-focus="0.03942,0.26438,0.07670,0.35228" href="../../scans/p0142/b004.png" aria-label="在原书图中定位此式">见原式</a> 证明一个 <img class="inline-scan" src="../notation/p0142/expr-bfc266f8f32a52.png" alt="原书行内公式" width="108" height="59" style="width:1.394em;height:auto;vertical-align:-0.031em"> 项的 <img class="inline-scan" src="../notation/p0142/expr-f5004e741c4b83.png" alt="原书行内公式" width="43" height="58" style="width:0.555em;height:auto;vertical-align:-0.018em"> 阶等差数列可以写成 <a class="formula-context" data-focus="0.31598,0.34196,0.50526,0.42987" href="../../scans/p0142/b004.png" aria-label="在原书图中定位此式">见原式</a> ... <img class="inline-scan" src="../notation/p0142/expr-425afc5e83affa.png" alt="原书行内公式" width="325" height="72" style="width:4.194em;height:auto;vertical-align:-0.340em"> 的形式，其中 <img class="inline-scan" src="../notation/p0142/expr-8a07e2090b98a6.png" alt="原书行内公式" width="149" height="70" style="width:1.923em;height:auto;vertical-align:-0.185em"> ...、<img class="inline-scan" src="../notation/p0142/expr-ca7428bbe2de08.png" alt="原书行内公式" width="138" height="63" style="width:1.781em;height:auto;vertical-align:-0.314em"> 均与 <img class="inline-scan" src="../notation/p0142/m007.png" alt="原书行内记号" width="57" height="40" style="width:0.735em;height:auto;vertical-align:-0.057em"> 无关。求出问题 <img class="inline-scan" src="../notation/p0142/m009.png" alt="原书行内记号" width="54" height="58" style="width:0.697em;height:auto;vertical-align:-0.018em"> 9 中该数列的 <img class="inline-scan" src="../notation/p0142/m008.png" alt="原书行内记号" width="105" height="58" style="width:1.355em;height:auto;vertical-align:-0.031em"> 项。求满足下列条件的最小阶等差数列的 <img class="inline-scan" src="../notation/p0142/expr-c71b95571ba8d5.png" alt="原书行内公式" width="106" height="59" style="width:1.368em;height:auto;vertical-align:-0.057em"> 项的公式：

<a class="formula-context" data-focus="0.04020,0.91466,0.09078,1.00000" href="../../scans/p0142/b004.png" aria-label="在原书图中定位此式">见原式</a> 证明一个公差为 <img class="inline-scan" src="../notation/p0142/m010.png" alt="原书行内记号" width="43" height="58" style="width:0.555em;height:auto;vertical-align:-0.031em"> 的等差数列的前 <img class="inline-scan" src="../notation/p0142/expr-61382dcc74f919.png" alt="原书行内公式" width="39" height="40" style="width:0.503em;height:auto;vertical-align:-0.044em"> 项之和为

[![原书图文，第 117 页](../../scans/p0142/b005.png)](../../scans/p0142/b005.png)

其中 <img class="inline-scan" src="../notation/p0142/expr-a328b192f14a0b.png" alt="原书行内公式" width="74" height="70" style="width:0.955em;height:auto;vertical-align:-0.186em"> 表示前 <img class="inline-scan" src="../notation/p0142/expr-4ced535e92609d.png" alt="原书行内公式" width="138" height="59" style="width:1.781em;height:auto;vertical-align:-0.031em"> 项幂之和，且 <img class="inline-scan" src="../notation/p0142/expr-16383964780d22.png" alt="原书行内公式" width="64" height="54" style="width:0.826em;height:auto;vertical-align:-0.199em"> 与 <a class="formula-context" data-focus="0.04382,0.32716,0.06542,0.48586" href="../../scans/p0142/b005.png" aria-label="在原书图中定位此式">见原式</a> 无关。利用此结果计算公差为 11 的等差数列的和。通过求和

<a id="page-143"></a>

## 第 118 页

[原始扫描页](../../scans/p0143.png)

从"。<img class="inline-scan" src="../notation/p0143/m001.png" alt="原书行内记号" width="113" height="58" style="width:1.413em;height:auto;vertical-align:-0.030em"> 到"。<img class="inline-scan" src="../notation/p0143/m002.png" alt="原书行内记号" width="138" height="53" style="width:1.725em;height:auto;vertical-align:-0.180em"> 表明

[![原书图文，第 118 页](../../scans/p0143/b001.png)](../../scans/p0143/b001.png)

12. 利用关系式 <img class="inline-scan" src="../../scans/p0143/i002.png" alt="原书行内记号" width="89" height="55" style="width:1.113em;height:auto;vertical-align:-0.013em"> 计算 <a class="formula-context" data-focus="0.21107,0.50360,0.34257,0.70961" href="../../scans/p0143/b001.png" aria-label="在原书图中定位此式">见原式</a> + <a class="formula-context" data-focus="0.40462,0.50360,0.46091,0.70961" href="../../scans/p0143/b001.png" aria-label="在原书图中定位此式">见原式</a>。证明函数

[![原书图文，第 118 页](../../scans/p0143/b002.png)](../../scans/p0143/b002.png)

是连续的，却不是赫尔德连续的。（提示：取 <img class="inline-scan" src="../notation/p0143/m004.png" alt="原书行内记号" width="393" height="79" style="width:4.913em;height:auto;vertical-align:-0.217em">，说明它在原点不满足指数为 <img class="inline-scan" src="../notation/p0143/m003.png" alt="原书行内记号" width="39" height="36" style="width:0.488em;height:auto;vertical-align:-0.004em"> 的赫尔德连续条件。）

<img class="inline-scan" src="../notation/p0143/m005.png" alt="原书行内记号" width="94" height="59" style="width:1.175em;height:auto;vertical-align:-0.043em"> 设 <img class="inline-scan" src="../notation/p0143/m006.png" alt="原书行内记号" width="73" height="52" style="width:0.913em;height:auto;vertical-align:-0.193em"> 为非负数的单调递减数列。

证明：<a class="formula-context" data-focus="0.18050,0.63517,0.20768,0.71673" href="../../scans/p0143/b002.png" aria-label="在原书图中定位此式">见原式</a> 收敛当且仅当 <a class="formula-context" data-focus="0.56132,0.63517,0.62177,0.71673" href="../../scans/p0143/b002.png" aria-label="在原书图中定位此式">见原式</a> 收敛。

15. 考察收敛性，并在可能时确定极限，其中 <img class="inline-scan" src="../notation/p0143/m007.png" alt="原书行内记号" width="375" height="84" style="width:4.688em;height:auto;vertical-align:-0.230em">，<img class="inline-scan" src="../notation/p0143/m008.png" alt="原书行内记号" width="502" height="76" style="width:6.275em;height:auto;vertical-align:-0.180em"> 和 <img class="inline-scan" src="../notation/p0143/m009.png" alt="原书行内记号" width="584" height="74" style="width:7.300em;height:auto;vertical-align:-0.230em">。
