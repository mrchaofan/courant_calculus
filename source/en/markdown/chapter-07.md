# Chapter 7. Infinite Sums and Products

<a id="page-535"></a>

## Page 510

[Original page](../../scans/p0535.png)

The geometric series, Taylor’s series, and a number of examples previously discussed in this book, suggest that we may well study those limiting processes of analysis which involve the summation of *infinite series* from a more general point of view. In principle, any limiting value

[![S equals the limit of sₙ as n approaches infinity.](../../scans/openings/535-limit.png)](../../scans/openings/535-limit.png)

can be written as an infinite series; we need only put <img class="inline-scan" src="../../scans/openings/535-difference.png" alt="aₙ = sₙ − sₙ₋₁" width="534" height="63" style="width:6.329em;height:auto;vertical-align:-0.226em"> for <img class="inline-scan" src="../../scans/openings/535-range.png" alt="n &gt; 1" width="201" height="70" style="width:2.382em;height:auto;vertical-align:-0.084em"> and <img class="inline-scan" src="../../scans/openings/535-initial.png" alt="a₁ = s₁" width="256" height="60" style="width:3.034em;height:auto;vertical-align:-0.167em"> to obtain

[![sₙ = a₁ + a₂ + ⋯ + aₙ,](../../scans/openings/535-sum.png)](../../scans/openings/535-sum.png)

and the value *S* thus appears as the limit of <img class="inline-scan" src="../../scans/openings/535-partial.png" alt="sₙ," width="90" height="61" style="width:1.067em;height:auto;vertical-align:-0.204em"> the sum of *n* terms, as *n* increases. We express this fact by saying that *S* is the “sum of the infinite series”

[![a₁ + a₂ + a₃ + ⋯.](../../scans/openings/535-series.png)](../../scans/openings/535-series.png)

Such an “infinite sum” is simply a way of representing a limit where each successive approximation is found from the preceding by adding one more term. Thus the expression of a number as a decimal is in principle merely the representation of a number *a* in the form of an infinite series <img class="inline-scan" src="../../scans/openings/535-decimal.png" alt="a = a₁ + a₂ + a₃ + ⋯," width="902" height="72" style="width:10.690em;height:auto;vertical-align:-0.197em"> where, if <img class="inline-scan" src="../../scans/openings/535-bounds.png" alt="0 ≤ a ≤ 1," width="395" height="78" style="width:4.681em;height:auto;vertical-align:-0.197em"> the term <img class="inline-scan" src="../../scans/openings/535-term.png" alt="aₙ" width="79" height="60" style="width:0.936em;height:auto;vertical-align:-0.232em"> is replaced by <img class="inline-scan" src="../../scans/openings/535-digit.png" alt="αₙ × 10⁻ⁿ" width="364" height="80" style="width:4.314em;height:auto;vertical-align:-0.208em"> and <img class="inline-scan" src="../../scans/openings/535-alpha.png" alt="αₙ" width="77" height="62" style="width:0.913em;height:auto;vertical-align:-0.244em"> is an integer between 0 and 9 inclusive.

Since every limiting value can be written in the form of an infinite series, a special study of series may seem superfluous. However, very often it happens that limiting values occur naturally in the form of such infinite series which exhibit particularly simple laws of formation.

<a id="page-536"></a>

## Page 511

[Original page](../../scans/p0536.png)

[![Original typesetting on page 511, passage 1](../../scans/p0536/b001.png)](../../scans/p0536/b001.png)

Not *every* series has an easily recognizable law of formation. For example, the number <img class="inline-scan" src="../../scans/p0536/i001.png" alt="Original inline notation, page 511" width="49" height="36" style="width:0.571em;height:auto;vertical-align:0.012em"> can certainly be represented as a decimal (which is a series <img class="inline-scan" src="../../scans/p0536/i002.png" alt="Original inline notation, page 511" width="344" height="80" style="width:4.008em;height:auto;vertical-align:-0.198em"> yet we know no simple law enabling us to state the value of an arbitrary digit, say the <img class="inline-scan" src="../../scans/p0536/i003.png" alt="Original inline notation, page 511" width="253" height="76" style="width:2.948em;height:auto;vertical-align:-0.175em"> of this decimal. If, however,

[![Original typesetting on page 511, passage 2](../../scans/p0536/b002.png)](../../scans/p0536/b002.png)

we consider the <img class="inline-scan" src="../../scans/p0536/i004.png" alt="Original inline notation, page 511" width="609" height="84" style="width:7.095em;height:auto;vertical-align:-0.256em"> series for <img class="inline-scan" src="../../scans/p0536/i005.png" alt="Original inline notation, page 511" width="118" height="85" style="width:1.375em;height:auto;vertical-align:-0.221em"> instead, we have an expression with a perfectly clear general law of formation <img class="inline-scan" src="../../scans/p0536/i006.png" alt="Original inline notation, page 511" width="284" height="82" style="width:3.309em;height:auto;vertical-align:-0.210em">

[![Original typesetting on page 511, passage 3](../../scans/p0536/b003.png)](../../scans/p0536/b003.png)

Analogous to infinite series, in which the approximations to the limit are formed by repeated addition of new terms, are *infinite products,* in which the approximations to the limit arise from repeated multiplication by new factors. We shall not go deeply into the general theory of infinite products, however; the principal subject of this chapter and of Chapter <img class="inline-scan" src="../../scans/p0536/i007.png" alt="Original inline notation, page 511" width="35" height="60" style="width:0.408em;height:auto;vertical-align:0.000em"> will be infinite series.

### 7.1 The Concepts of Convergence and Divergence {#chapter-07-s1}

<img class="inline-scan" src="../scans/reflow-bands/p0536/b004-0.png" alt="Printed notation, page 511" width="63" height="43" style="width:0.734em;height:auto;vertical-align:-0.040em"> <em>Basic Concepts</em>

*Cauchy's Convergence Criterion.* We consider an infinite series with the "general term" <img class="inline-scan" src="../scans/reflow-inline/p0536/i008-1.png" alt="Original inline notation, page 511" width="108" height="80" style="width:1.258em;height:auto;vertical-align:-0.210em"> the <img class="inline-scan" src="../scans/reflow-inline/p0536/i008-3.png" alt="Original inline notation, page 511" width="215" height="80" style="width:2.505em;height:auto;vertical-align:-0.210em"> is then of the form

[![Original typesetting on page 511, passage 5](../../scans/p0536/b005.png)](../../scans/p0536/b005.png)

The symbol on the right with the summation sign is merely an abbreviated way of writing the expression on the left.

If <img class="inline-scan" src="../scans/reflow-inline/p0536/i009-2.png" alt="Original inline notation, page 511" width="143" height="63" style="width:1.666em;height:auto;vertical-align:-0.035em"> increases, the <img class="inline-scan" src="../../scans/p0536/i010.png" alt="Original inline notation, page 511" width="109" height="65" style="width:1.270em;height:auto;vertical-align:-0.023em"> *partial sum*

[![Original typesetting on page 511, passage 6](../../scans/p0536/b006.png)](../../scans/p0536/b006.png)

approaches a limit

[![Original typesetting on page 511, passage 7](../../scans/p0536/b007.png)](../../scans/p0536/b007.png)

we say that the series is *convergent;* otherwise we say that it is *divergent.* In the first case we call <i>S</i> the <i>sum of</i> *the series.*

We have already encountered many examples of convergent series; for instance, the geometric series <img class="inline-scan" src="../scans/reflow-bands/p0536/b008-0.png" alt="Printed notation, page 511" width="666" height="85" style="width:7.759em;height:auto;vertical-align:-0.284em"> which converges to the sum <img class="inline-scan" src="../scans/reflow-bands/p0536/b008-1.png" alt="Printed notation, page 511" width="318" height="88" style="width:3.705em;height:auto;vertical-align:-0.284em"> when <img class="inline-scan" src="../scans/reflow-bands/p0536/b008-2.png" alt="Printed notation, page 511" width="267" height="85" style="width:3.111em;height:auto;vertical-align:-0.273em"> the series for <img class="inline-scan" src="../scans/reflow-bands/p0536/b008-3.png" alt="Printed notation, page 511" width="196" height="85" style="width:2.283em;height:auto;vertical-align:-0.261em"> the series for <img class="inline-scan" src="../scans/reflow-bands/p0536/b008-4.png" alt="Printed notation, page 511" width="56" height="57" style="width:0.652em;height:auto;vertical-align:-0.133em"> and others.

In the language of infinite series, Cauchy's convergence test <img class="inline-scan" src="../../scans/p0536/i012.png" alt="Original inline notation, page 511" width="109" height="78" style="width:1.270em;height:auto;vertical-align:-0.151em"> Chapter <img class="inline-scan" src="../scans/reflow-inline/p0536/i013-2.png" alt="Original inline notation, page 511" width="284" height="86" style="width:3.309em;height:auto;vertical-align:-0.268em"> is expressed as follows:

[![Original typesetting on page 511, passage 9](../../scans/p0536/b009.png)](../../scans/p0536/b009.png)

<img class="inline-scan" src="../../scans/p0536/i014.png" alt="Original inline notation, page 511" width="20" height="29" style="width:0.282em;height:auto;vertical-align:0.296em"> For formal reasons we include the possibility that certain of the numbers <img class="inline-scan" src="../../scans/p0536/i015.png" alt="Original inline notation, page 511" width="66" height="44" style="width:0.932em;height:auto;vertical-align:-0.099em"> may be zero. If <img class="inline-scan" src="../scans/reflow-bands/p0536/b010-0.png" alt="Printed notation, page 511" width="81" height="55" style="width:1.144em;height:auto;vertical-align:-0.075em"> terms from an index <img class="inline-scan" src="../scans/reflow-bands/p0536/b010-1.png" alt="Printed notation, page 511" width="59" height="52" style="width:0.833em;height:auto;vertical-align:-0.033em"> onward (that is, when <img class="inline-scan" src="../scans/reflow-bands/p0536/b010-2.png" alt="Printed notation, page 511" width="228" height="66" style="width:3.219em;height:auto;vertical-align:-0.160em"> vanish, we speak

[![Original typesetting, page 511](../scans/reflow-bands/p0536/b010-3.png)](../scans/reflow-bands/p0536/b010-3.png)

<a id="page-537"></a>

## Page 512

[Original page](../../scans/p0537.png)

<img class="inline-scan" src="../../scans/p0537/i001.png" alt="Original inline notation, page 512" width="56" height="61" style="width:0.686em;height:auto;vertical-align:-0.012em"> *necessary and sufficient condition for the convergence of* <img class="inline-scan" src="../../scans/p0537/i002.png" alt="Original inline notation, page 512" width="41" height="43" style="width:0.502em;height:auto;vertical-align:-0.012em"> *series is* *that the number*

[![Original typesetting, page 512](../scans/reflow-bands/p0537/b001-0.png)](../scans/reflow-bands/p0537/b001-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0537/b001-1.png" alt="Printed notation, page 512" width="303" height="81" style="width:3.710em;height:auto;vertical-align:-0.225em"> <em>becomes arbitrarily small</em> <img class="inline-scan" src="../scans/reflow-bands/p0537/b001-2.png" alt="Printed notation, page 512" width="464" height="88" style="width:5.682em;height:auto;vertical-align:-0.287em"> <em>chosen sufficiently large.</em> In other words: <img class="inline-scan" src="../../scans/p0537/i003.png" alt="Original inline notation, page 512" width="54" height="61" style="width:0.661em;height:auto;vertical-align:-0.012em"> *series converges if, and only if, the following condition is fulfilled: for* <img class="inline-scan" src="../../scans/p0537/i004.png" alt="Original inline notation, page 512" width="41" height="42" style="width:0.502em;height:auto;vertical-align:-0.012em"> *given positive number* <img class="inline-scan" src="../../scans/p0537/i005.png" alt="Original inline notation, page 512" width="133" height="69" style="width:1.629em;height:auto;vertical-align:-0.147em"> *is possible to choose* <i>an index</i> <img class="inline-scan" src="../scans/reflow-inline/p0537/i006-2.png" alt="Original printed text, page 512" width="362" height="82" style="width:4.433em;height:auto;vertical-align:-0.220em"> <i>in</i> <i>such</i> <i>a</i> <i>way that</i> <i>the above expression</i> <img class="inline-scan" src="../scans/reflow-inline/p0537/i008-2.png" alt="Original printed text, page 512" width="309" height="84" style="width:3.784em;height:auto;vertical-align:-0.257em"> <img class="inline-scan" src="../scans/reflow-bands/p0537/b002-0.png" alt="Printed notation, page 512" width="56" height="61" style="width:0.686em;height:auto;vertical-align:-0.004em"> <em>less than</em> <img class="inline-scan" src="../scans/reflow-bands/p0537/b002-1.png" alt="Printed notation, page 512" width="54" height="53" style="width:0.661em;height:auto;vertical-align:-0.175em"> <em>provided only that</em> <img class="inline-scan" src="../scans/reflow-bands/p0537/b002-2.png" alt="Printed notation, page 512" width="682" height="74" style="width:8.351em;height:auto;vertical-align:-0.114em">

We can illustrate the convergence test by the geometric series for

[![Original typesetting on page 512, passage 3](../../scans/p0537/b003.png)](../../scans/p0537/b003.png)

If we choose <img class="inline-scan" src="../../scans/p0537/i009.png" alt="Original inline notation, page 512" width="27" height="31" style="width:0.338em;height:auto;vertical-align:0.025em"> equal to <img class="inline-scan" src="../../scans/p0537/i010.png" alt="Original inline notation, page 512" width="139" height="79" style="width:1.738em;height:auto;vertical-align:-0.250em"> it is sufficient to take <img class="inline-scan" src="../../scans/p0537/i011.png" alt="Original inline notation, page 512" width="38" height="56" style="width:0.475em;height:auto;vertical-align:-0.013em"> as the corresponding value of <img class="inline-scan" src="../../scans/p0537/i012.png" alt="Original inline notation, page 512" width="76" height="68" style="width:0.950em;height:auto;vertical-align:-0.175em"> as may easily be verified.

Obviously, it is a *necessary* condition for the convergence of a series that

[![Original typesetting on page 512, passage 4](../../scans/p0537/b004.png)](../../scans/p0537/b004.png)

Otherwise, the convergence criterion certainly cannot be fulfilled for <img class="inline-scan" src="../scans/reflow-bands/p0537/b005-0.png" alt="Printed notation, page 512" width="419" height="70" style="width:5.218em;height:auto;vertical-align:-0.117em"> But this necessary condition is by no means <em>sufficient</em> for convergence; on the contrary, it is easy to find infinite series whose general term <img class="inline-scan" src="../scans/reflow-inline/p0537/i013-1.png" alt="Original inline notation, page 512" width="76" height="83" style="width:0.946em;height:auto;vertical-align:-0.299em"> approaches 0 as <i>n</i> increases, but whose sum does not exist, since the partial sum <img class="inline-scan" src="../../scans/p0537/i014.png" alt="Original inline notation, page 512" width="69" height="59" style="width:0.863em;height:auto;vertical-align:-0.225em"> increases without limit as <i>n</i> increases.

*Examples.* An example is the series

[![Original typesetting on page 512, passage 6](../../scans/p0537/b006.png)](../../scans/p0537/b006.png)

The <img class="inline-scan" src="../scans/reflow-inline/p0537/i016-2.png" alt="Original inline notation, page 512" width="114" height="62" style="width:1.416em;height:auto;vertical-align:-0.012em"> partial sum increases beyond all bounds as <img class="inline-scan" src="../../scans/p0537/i017.png" alt="Original inline notation, page 512" width="38" height="41" style="width:0.472em;height:auto;vertical-align:-0.012em"> increases, and therefore the series diverges.

<a id="page-538"></a>

## Page 513

[Original page](../../scans/p0538.png)

The same is true for the classic example of the *harmonic series*

[![Original typesetting on page 513, passage 1](../../scans/p0538/b001.png)](../../scans/p0538/b001.png)

Since <img class="inline-scan" src="../scans/reflow-inline/p0538/i001-2.png" alt="Original inline notation, page 513" width="516" height="63" style="width:6.011em;height:auto;vertical-align:-0.023em"> can be chosen to <img class="inline-scan" src="../../scans/p0538/i002.png" alt="Original inline notation, page 513" width="80" height="79" style="width:0.932em;height:auto;vertical-align:-0.221em"> as large as we please, the series diverges, for Cauchy's test is not fulfilled; in fact, the <img class="inline-scan" src="../scans/reflow-inline/p0538/i003-1.png" alt="Original inline notation, page 513" width="113" height="84" style="width:1.316em;height:auto;vertical-align:-0.256em"> partial sum obviously tends to infinity, since all the terms are positive. On the other hand, the series formed from the same numbers with alternating signs,

[![Original typesetting, page 513](../scans/reflow-bands/p0538/b002-0.png)](../scans/reflow-bands/p0538/b002-0.png)

It is by no means true that in every divergent series <img class="inline-scan" src="../scans/reflow-bands/p0538/b002-1.png" alt="Printed notation, page 513" width="70" height="62" style="width:0.816em;height:auto;vertical-align:-0.213em"> tends to <img class="inline-scan" src="../scans/reflow-bands/p0538/b002-2.png" alt="Printed notation, page 513" width="152" height="65" style="width:1.771em;height:auto;vertical-align:-0.097em">

[![Original typesetting, page 513](../scans/reflow-bands/p0538/b002-3.png)](../scans/reflow-bands/p0538/b002-3.png)

we see that the partial sum <img class="inline-scan" src="../../scans/p0538/i004.png" alt="Original inline notation, page 513" width="66" height="60" style="width:0.769em;height:auto;vertical-align:-0.233em"> has the values 1 and 0 alternately, and on account of this oscillation backward and forward, neither approaches a definite limit nor increases numerically beyond all bounds.

The following fact, although it is self-evident, is very important and should be noted. *The convergence or divergence of* <img class="inline-scan" src="../../scans/p0538/i006.png" alt="Original inline notation, page 513" width="42" height="42" style="width:0.509em;height:auto;vertical-align:-0.012em"> *series is not changed* *by inserting* <img class="inline-scan" src="../../scans/p0538/i007.png" alt="Original inline notation, page 513" width="40" height="42" style="width:0.485em;height:auto;vertical-align:-0.024em"> *finite number of terms or by removing* <img class="inline-scan" src="../../scans/p0538/i008.png" alt="Original inline notation, page 513" width="40" height="41" style="width:0.485em;height:auto;vertical-align:0.000em"> *finite number of* *terms.* As far as convergence or divergence is concerned, it does not matter in the least whether we begin the series at the term <img class="inline-scan" src="../scans/reflow-inline/p0538/i009-1.png" alt="Original inline notation, page 513" width="90" height="63" style="width:1.048em;height:auto;vertical-align:-0.210em"> or <img class="inline-scan" src="../scans/reflow-inline/p0538/i009-3.png" alt="Original inline notation, page 513" width="87" height="63" style="width:1.014em;height:auto;vertical-align:-0.210em"> or <img class="inline-scan" src="../../scans/p0538/i010.png" alt="Original inline notation, page 513" width="88" height="59" style="width:1.025em;height:auto;vertical-align:-0.210em"> or any other term-chosen arbitrarily.

[![Original typesetting on page 513, passage 3](../../scans/p0538/b003.png)](../../scans/p0538/b003.png)

<img class="inline-scan" src="../../scans/p0538/i011.png" alt="Original inline notation, page 513" width="60" height="61" style="width:0.727em;height:auto;vertical-align:-0.024em"> *Absolute Convergence and Conditional Convergence*

[![Original typesetting on page 513, passage 4](../../scans/p0538/b004.png)](../../scans/p0538/b004.png)

The harmonic series <img class="inline-scan" src="../scans/p0538/i012.png" alt="Original inline notation, page 513" width="665" height="80" style="width:7.748em;height:auto;vertical-align:-0.221em"> diverges, but if we change the sign of every other term the resulting series for <img class="inline-scan" src="../scans/reflow-inline/p0538/i013-1.png" alt="Original inline notation, page 513" width="179" height="82" style="width:2.085em;height:auto;vertical-align:-0.233em"> converges. On the other hand, the geometric series <img class="inline-scan" src="../scans/reflow-bands/p0538/b005-0.png" alt="Printed notation, page 513" width="910" height="87" style="width:10.602em;height:auto;vertical-align:-0.297em"> converges and has the sum <img class="inline-scan" src="../scans/reflow-bands/p0538/b005-1.png" alt="Printed notation, page 513" width="339" height="88" style="width:3.950em;height:auto;vertical-align:-0.272em"> provided that <img class="inline-scan" src="../scans/reflow-bands/p0538/b005-2.png" alt="Printed notation, page 513" width="390" height="84" style="width:4.544em;height:auto;vertical-align:-0.248em"> and on making all the signs plus we obtain the series

[![Original typesetting on page 513, passage 6](../../scans/p0538/b006.png)](../../scans/p0538/b006.png)

which is also convergent, having the sum <img class="inline-scan" src="../scans/reflow-inline/p0538/i016-2.png" alt="Original printed text, page 513" width="335" height="86" style="width:3.903em;height:auto;vertical-align:-0.233em">

<a id="page-539"></a>

## Page 514

[Original page](../../scans/p0539.png)

Here there appears a distinction which we must examine. With a series whose terms are all positive there are only two possible cases; either it converges or the partial sum increases beyond all bounds as <img class="inline-scan" src="../../scans/p0539/i001.png" alt="Original inline notation, page 514" width="39" height="42" style="width:0.454em;height:auto;vertical-align:-0.035em"> increases. For the partial sums, being a monotonic increasing sequence, must converge if they remain <img class="inline-scan" src="../../scans/p0539/i002.png" alt="Original inline notation, page 514" width="323" height="78" style="width:3.763em;height:auto;vertical-align:-0.198em"> Convergence occurs if the individual terms approach zero rapidly enough as <img class="inline-scan" src="../../scans/p0539/i003.png" alt="Original inline notation, page 514" width="40" height="41" style="width:0.466em;height:auto;vertical-align:0.000em"> increases; on the other hand, divergence occurs if the terms do not approach zero at all or if they approach zero too slowly. However, in series some terms of which are positive and some negative, it may be that the changes of sign bring about convergence, when too great an increase in the partial sums, due to the positive terms, is compensated by the negative terms, so that

[![Original typesetting on page 514, passage 1](../../scans/p0539/b001.png)](../../scans/p0539/b001.png)

positive and negative terms and form for comparison the series which has the same terms all with positive signs, that is,

[![Original typesetting on page 514, passage 2](../../scans/p0539/b002.png)](../../scans/p0539/b002.png)

If this series converges, then for sufficiently large values of <img class="inline-scan" src="../scans/p0539/i004.png" alt="Original inline notation, page 514" width="460" height="74" style="width:5.359em;height:auto;vertical-align:-0.175em"> the expression

[![Original typesetting on page 514, passage 3](../../scans/p0539/b003.png)](../../scans/p0539/b003.png)

will certainly be as small as we please; because of the relation

[![Original typesetting on page 514, passage 4](../../scans/p0539/b004.png)](../../scans/p0539/b004.png)

the expression on the left is also arbitrarily small, and so by the Cauchy

[![Original typesetting on page 514, passage 5](../../scans/p0539/b005.png)](../../scans/p0539/b005.png)

said to be *absolutely convergent.* Its convergence is due to the absolute smallness of its terms and does not depend on the changes in sign.

If, on the other hand, the series with the terms <img class="inline-scan" src="../scans/p0539/i005.png" alt="Original inline notation, page 514" width="110" height="79" style="width:1.282em;height:auto;vertical-align:-0.221em"> diverges and the original series still converges, we say that the original series is <i>con-</i> *ditionally convergent.* Conditional convergence results from the terms of opposite signs compensating one another.

[![Original typesetting on page 514, passage 6](../scans/p0539/b006.png)](../scans/p0539/b006.png)

*test* is frequently useful:

<img class="inline-scan" src="../scans/p0539/i007.png" alt="Original inline notation, page 514" width="76" height="84" style="width:0.921em;height:auto;vertical-align:-0.242em"> *the terms of* <img class="inline-scan" src="../../scans/p0539/i008.png" alt="Original inline notation, page 514" width="40" height="43" style="width:0.485em;height:auto;vertical-align:0.000em"> *series are of alternating sign and in addition their*

[![Original typesetting on page 514, passage 7](../../scans/p0539/b007.png)](../../scans/p0539/b007.png)

<a id="page-540"></a>

## Page 515

[Original page](../../scans/p0540.png)

[![Original typesetting on page 515, passage 1](../../scans/p0540/b001.png)](../../scans/p0540/b001.png)

generality of the argument, and write our series in the form

[![Original typesetting on page 515, passage 2](../../scans/p0540/b002.png)](../../scans/p0540/b002.png)

where all the terms <img class="inline-scan" src="../../scans/p0540/i001.png" alt="Original inline notation, page 515" width="75" height="79" style="width:0.918em;height:auto;vertical-align:-0.245em"> are now positive, <img class="inline-scan" src="../../scans/p0540/i002.png" alt="Original inline notation, page 515" width="77" height="79" style="width:0.943em;height:auto;vertical-align:-0.220em"> tends to zero, and the condition <img class="inline-scan" src="../scans/reflow-inline/p0540/i003-2.png" alt="Original inline notation, page 515" width="347" height="83" style="width:4.249em;height:auto;vertical-align:-0.294em"> is satisfied. If we bracket the terms together in the two different ways

[![Original equation](../scans/reflow-figures/0540-003-01.png)](../scans/reflow-figures/0540-003-01.png)

and

[![Original equation](../scans/reflow-figures/0540-003-04.png)](../scans/reflow-figures/0540-003-04.png)

we see at once that the partial sums *s*<sub>*n*</sub> = <math><munderover><mo>∑</mo><mn>1</mn><mi>n</mi></munderover><msub><mi>a</mi><mi>ν</mi></msub></math> satisfy the following two relations

[![Original equation](../scans/reflow-figures/0540-003-02.png)](../scans/reflow-figures/0540-003-02.png)

On the other hand, *s*<sub>2*n*</sub> ≤ *s*<sub>2*n*+1</sub> ≤ *s*₁ and *s*<sub>2*n*+1</sub> ≥ *s*<sub>2*n*</sub> ≥ *s*₂. The odd partial sums *s*₁, *s*₃, . . . therefore form a monotonic decreasing sequence, which in no case falls below the value <img class="inline-scan" src="../../scans/p0540/i004.png" alt="Original inline notation, page 515" width="88" height="58" style="width:1.078em;height:auto;vertical-align:-0.220em"> hence this sequence possesses a limit <img class="inline-scan" src="../scans/reflow-inline/p0540/i005-2.png" alt="Original printed text, page 515" width="356" height="84" style="width:4.359em;height:auto;vertical-align:-0.282em"> The even partial sums <img class="inline-scan" src="../scans/reflow-inline/p0540/i007-2.png" alt="Original printed text, page 515" width="318" height="80" style="width:3.894em;height:auto;vertical-align:-0.184em"> likewise form a monotonic increasing sequence whose terms in no case exceed the fixed number <img class="inline-scan" src="../scans/reflow-inline/p0540/i009-2.png" alt="Original inline notation, page 515" width="78" height="77" style="width:0.955em;height:auto;vertical-align:-0.220em"> and therefore this sequence must have a limiting value <img class="inline-scan" src="../../scans/p0540/i010.png" alt="Original inline notation, page 515" width="95" height="65" style="width:1.163em;height:auto;vertical-align:0.061em"> Since the numbers <img class="inline-scan" src="../scans/reflow-inline/p0540/i011-1.png" alt="Original inline notation, page 515" width="95" height="81" style="width:1.163em;height:auto;vertical-align:-0.257em"> and <img class="inline-scan" src="../scans/reflow-inline/p0540/i011-3.png" alt="Original inline notation, page 515" width="162" height="81" style="width:1.984em;height:auto;vertical-align:-0.257em"> differ from one another only by the

[![Figure 7.1](../scans/reflow-figures/0540-003-03.png)](../scans/reflow-figures/0540-003-03.png)

**Figure 7.1** Convergence of an alternating series.

[![Original typesetting on page 515, passage 4](../../scans/p0540/b004.png)](../../scans/p0540/b004.png)

<img class="inline-scan" src="../../scans/p0540/i012.png" alt="Original inline notation, page 515" width="74" height="65" style="width:0.906em;height:auto;vertical-align:-0.049em"> are equal to one another. That is, the even and the odd partial sums approach the same limit, which we now denote by <img class="inline-scan" src="../scans/reflow-inline/p0540/i013-1.png" alt="Original inline notation, page 515" width="175" height="86" style="width:2.143em;height:auto;vertical-align:-0.257em"> Fig. <img class="inline-scan" src="../scans/reflow-inline/p0540/i013-3.png" alt="Original inline notation, page 515" width="149" height="86" style="width:1.825em;height:auto;vertical-align:-0.257em"> This, however, implies that our series is convergent, as was asserted; its

[![Original typesetting on page 515, passage 5](../../scans/p0540/b005.png)](../../scans/p0540/b005.png)

A test for conditional convergence that includes the Leibnitz test as a special case is <i>Abel's convergence</i> <i>test.</i> Let <img class="inline-scan" src="../scans/reflow-inline/p0540/i016-2.png" alt="Original printed text, page 515" width="460" height="73" style="width:5.633em;height:auto;vertical-align:-0.220em"> be an infinite series whose partial sums <img class="inline-scan" src="../scans/reflow-inline/p0540/i019-2.png" alt="Original printed text, page 515" width="650" height="66" style="width:7.959em;height:auto;vertical-align:-0.233em"> are bounded independently of <i>n</i>. Let <img class="inline-scan" src="../scans/reflow-inline/p0540/i023-2.png" alt="Original inline notation, page 515" width="322" height="78" style="width:3.943em;height:auto;vertical-align:-0.269em"> be a sequence of positive numbers decreasing monotonically to the value zero. Then the infinite series

[![Original typesetting on page 515, passage 6](../../scans/p0540/b006.png)](../../scans/p0540/b006.png)

<a id="page-541"></a>

## Page 516

[Original page](../../scans/p0541.png)

[![Original typesetting, page 516](../scans/reflow-bands/p0541/b001-0.png)](../scans/reflow-bands/p0541/b001-0.png)

we find that <img class="inline-scan" src="../scans/reflow-bands/p0541/b001-1.png" alt="Printed notation, page 516" width="654" height="77" style="width:7.647em;height:auto;vertical-align:-0.274em"> converges, which is Leibnitz' test.) The proof follows if we apply Cauchy's test using "summation by parts" to estimate

[![Original typesetting on page 516, passage 2](../../scans/p0541/b002.png)](../../scans/p0541/b002.png)

series (2) follows by Cauchy's test.

<img class="inline-scan" src="../scans/reflow-bands/p0541/b003-0.png" alt="Printed notation, page 516" width="117" height="64" style="width:1.363em;height:auto;vertical-align:-0.039em"> conclusion, we make another general remark about the funda-

[![Original typesetting, page 516](../scans/reflow-bands/p0541/b003-1.png)](../scans/reflow-bands/p0541/b003-1.png)

series, a certain number, say <img class="inline-scan" src="../../scans/p0541/i004.png" alt="Original inline notation, page 516" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.175em"> of positive terms and a certain number, say <img class="inline-scan" src="../scans/reflow-bands/p0541/b004-0.png" alt="Printed notation, page 516" width="93" height="81" style="width:1.083em;height:auto;vertical-align:-0.190em"> of negative terms must appear, where <img class="inline-scan" src="../scans/reflow-bands/p0541/b004-1.png" alt="Printed notation, page 516" width="478" height="76" style="width:5.569em;height:auto;vertical-align:-0.120em"> Furthermore, if the number of positive terms as well as the number of negative terms in the series is infinite, then the two numbers <img class="inline-scan" src="../scans/reflow-inline/p0541/i005-1.png" alt="Original inline notation, page 516" width="62" height="66" style="width:0.722em;height:auto;vertical-align:-0.023em"> and <img class="inline-scan" src="../../scans/p0541/i006.png" alt="Original inline notation, page 516" width="73" height="65" style="width:0.850em;height:auto;vertical-align:-0.047em"> will increase beyond all bounds as <img class="inline-scan" src="../../scans/p0541/i007.png" alt="Original inline notation, page 516" width="40" height="42" style="width:0.466em;height:auto;vertical-align:-0.023em"> does. We see immediately

[![Original typesetting on page 516, passage 5](../../scans/p0541/b005.png)](../../scans/p0541/b005.png)

<i>The sum of</i> *an absolutely convergent series is then simply equal to* <i>the</i> <i>sum of</i> *the series consisting of the positive terms only. plus the* <i>sum of the</i> *series consisting of the negative terms only,* or, in other words, *is equal* <img class="inline-scan" src="../scans/p0541/i014.png" alt="Original inline notation, page 516" width="65" height="50" style="width:0.788em;height:auto;vertical-align:0.000em"> *the difference of* <i>the</i> *two series with positive terms.*

<a id="page-542"></a>

## Page 517

[Original page](../../scans/p0542.png)

[![Original typesetting on page 517, passage 1](../../scans/p0542/b001.png)](../../scans/p0542/b001.png)

beyond all bounds, and the limit of the left-hand side must therefore be equal to the difference of the two sums on the right. If the series contains only a finite number of terms of one particular sign, the facts are correspondingly simplified. If, on the other hand, the series does not converge absolutely, but does converge conditionally, then the series

[![Original typesetting on page 517, passage 2](../../scans/p0542/b002.png)](../../scans/p0542/b002.png)

series would converge absolutely, contrary to our hypothesis. If only

[![Original typesetting on page 517, passage 3](../../scans/p0542/b003.png)](../../scans/p0542/b003.png)

that the partial sum <img class="inline-scan" src="../../scans/p0542/i001.png" alt="Original inline notation, page 517" width="70" height="59" style="width:0.816em;height:auto;vertical-align:-0.198em"> would increase beyond all bounds.

We see, therefore, that <img class="inline-scan" src="../../scans/p0542/i002.png" alt="Original inline notation, page 517" width="41" height="43" style="width:0.497em;height:auto;vertical-align:-0.024em"> *conditionally convergent series cannot be*

[![Original typesetting on page 517, passage 4](../../scans/p0542/b004.png)](../../scans/p0542/b004.png)

*thought of* <i>as the</i> <img class="inline-scan" src="../scans/reflow-inline/p0542/i003-2.png" alt="Original inline notation, page 517" width="331" height="87" style="width:4.012em;height:auto;vertical-align:-0.291em"> <i>of</i> *two convergent series, the one consisting* <img class="inline-scan" src="../scans/p0542/i004.png" alt="Original inline notation, page 517" width="84" height="85" style="width:1.018em;height:auto;vertical-align:-0.267em"> *its positive terms and the other consisting of the absolute values of* <i>its</i> *negative terms.*

Closely connected with this fact is another difference between absolutely and conditionally convergent series which we shall now briefly mention.

<img class="inline-scan" src="../scans/reflow-inline/p0542/i006-1.png" alt="Original printed text, page 517" width="97" height="78" style="width:1.130em;height:auto;vertical-align:-0.210em"> <i>Rearrangement</i> <i>of Terms</i>

It is a property of finite sums that we can change the order of the terms or, as we say, rearrange the terms at will without changing the value of the sum. The question arises: what is the exact meaning of a change of the order of terms in an infinite series, and does such a rearrangement leave the value of the sum unchanged? Although in finite sums there is no difficulty, for example, in adding the terms in reverse order, in infinite series such a possibility does not exist; there is no last term with which to begin. Now a change of order in an infinite series can only mean this: we say that a series <img class="inline-scan" src="../scans/reflow-inline/p0542/i008-1.png" alt="Original printed text, page 517" width="646" height="73" style="width:8.075em;height:auto;vertical-align:-0.200em"> is transformed by rearrangement into a series <img class="inline-scan" src="../scans/reflow-inline/p0542/i011-2.png" alt="Original printed text, page 517" width="333" height="74" style="width:4.163em;height:auto;vertical-align:-0.200em"> <img class="inline-scan" src="../scans/reflow-inline/p0542/i012-1.png" alt="Original printed text, page 517" width="325" height="78" style="width:4.063em;height:auto;vertical-align:-0.275em"> provided that every term <img class="inline-scan" src="../scans/reflow-inline/p0542/i014-1.png" alt="Original printed text, page 517" width="69" height="71" style="width:0.863em;height:auto;vertical-align:-0.188em"> of the first series occurs exactly once in the second and conversely. For example, the amount by which <img class="inline-scan" src="../scans/reflow-inline/p0542/i017-1.png" alt="Original inline notation, page 517" width="69" height="72" style="width:0.863em;height:auto;vertical-align:-0.150em"> is displaced may increase beyond all bounds as <img class="inline-scan" src="../../scans/p0542/i018.png" alt="Original inline notation, page 517" width="38" height="38" style="width:0.475em;height:auto;vertical-align:0.000em"> does; the only point is that <img class="inline-scan" src="../../scans/p0542/i019.png" alt="Original inline notation, page 517" width="73" height="57" style="width:0.913em;height:auto;vertical-align:-0.225em"> must appear *somewhere* in the new series. If some of the terms are moved to later positions in the series, other terms must, of course, be moved to

<a id="page-543"></a>

## Page 518

[Original page](../../scans/p0543.png)

earlier positions. For example, the series

[![Original typesetting, page 518](../scans/reflow-bands/p0543/b001-0.png)](../scans/reflow-bands/p0543/b001-0.png)

is a <img class="inline-scan" src="../scans/reflow-bands/p0543/b001-1.png" alt="Printed notation, page 518" width="500" height="86" style="width:6.250em;height:auto;vertical-align:-0.317em"> of the geometric series <img class="inline-scan" src="../scans/reflow-bands/p0543/b001-2.png" alt="Printed notation, page 518" width="617" height="86" style="width:7.713em;height:auto;vertical-align:-0.329em">

With regard to change of order there is a fundamental distinction between absolutely convergent series and conditionally convergent series.

*In absolutely convergent series rearrangement of the terms does not affect* *the convergence, and the value of* <i>the sum of</i> *the series is unchanged, exactly* <i>as in finite sums.</i>

*In conditionally convergent series, on the other hand, the value of* <i>the sum</i> <img class="inline-scan" src="../scans/p0543/i004.png" alt="Original inline notation, page 518" width="77" height="79" style="width:0.983em;height:auto;vertical-align:-0.268em"> *the series can be changed at will by suitable rearrangement of the series,* <img class="inline-scan" src="../scans/reflow-bands/p0543/b002-0.png" alt="Printed notation, page 518" width="235" height="59" style="width:3.000em;height:auto;vertical-align:-0.030em"> <em>series</em> <img class="inline-scan" src="../scans/reflow-bands/p0543/b002-1.png" alt="Printed notation, page 518" width="111" height="41" style="width:1.417em;height:auto;vertical-align:-0.042em"> <em>even</em> <img class="inline-scan" src="../scans/reflow-bands/p0543/b002-2.png" alt="Printed notation, page 518" width="74" height="60" style="width:0.945em;height:auto;vertical-align:-0.042em"> <em>made</em> <img class="inline-scan" src="../scans/reflow-bands/p0543/b002-3.png" alt="Printed notation, page 518" width="60" height="49" style="width:0.766em;height:auto;vertical-align:-0.042em"> <em>diverge</em> <img class="inline-scan" src="../scans/reflow-bands/p0543/b002-4.png" alt="Printed notation, page 518" width="62" height="81" style="width:0.791em;height:auto;vertical-align:-0.311em"> <em>desired.</em>

The first of these facts, referring to absolutely convergent series, is easily established. Let us assume initially, that our series has positive terms only,

[![Original typesetting on page 518, passage 3](../../scans/p0543/b003.png)](../../scans/p0543/b003.png)

only that <img class="inline-scan" src="../../scans/p0543/i005.png" alt="Original inline notation, page 518" width="58" height="38" style="width:0.725em;height:auto;vertical-align:-0.013em"> is chosen large enough. Hence <img class="inline-scan" src="../../scans/p0543/i006.png" alt="Original inline notation, page 518" width="265" height="65" style="width:3.313em;height:auto;vertical-align:-0.175em"> On the other hand, we

[![Original typesetting on page 518, passage 4](../../scans/p0543/b004.png)](../../scans/p0543/b004.png)

where <i>A</i> is the sum of the first series. Thus for all sufficiently large values of <i>m</i> we have <img class="inline-scan" src="../../scans/p0543/i009.png" alt="Original inline notation, page 518" width="444" height="68" style="width:5.550em;height:auto;vertical-align:-0.163em"> and since <img class="inline-scan" src="../../scans/p0543/i010.png" alt="Original inline notation, page 518" width="62" height="52" style="width:0.775em;height:auto;vertical-align:-0.163em"> can be made to differ from <i>A</i> by <img class="inline-scan" src="../scans/reflow-inline/p0543/i011-3.png" alt="Original inline notation, page 518" width="79" height="78" style="width:0.987em;height:auto;vertical-align:-0.250em"> arbitrarily small amount, it follows that the rearranged series also converges and, in fact, to the same limit <img class="inline-scan" src="../../scans/p0543/i012.png" alt="Original inline notation, page 518" width="51" height="55" style="width:0.638em;height:auto;vertical-align:-0.013em"> as the original series.

If the absolutely convergent series has both positive and negative terms, we may. in fact, regard it as the difference of two series each of which has positive terms only. Since in the rearrangement of the original series each of these two series merely undergoes rearrangement and therefore converges to the same value as before, the same is true of the original series when rearranged. For by the case just <img class="inline-scan" src="../scans/reflow-inline/p0543/i015-1.png" alt="Original printed text, page 518" width="365" height="64" style="width:4.562em;height:auto;vertical-align:-0.013em"> the new series is absolutely convergent and is therefore the difference of the two rearranged series of positive terms.

To the beginner the fact just proved may seem a triviality. That it really does require proof, and that in this proof the absolute convergence is essential, can be shown by an example of the opposite behavior of conditionally convergent series. We take the familiar series for <img class="inline-scan" src="../../scans/p0543/i017.png" alt="Original inline notation, page 518" width="194" height="79" style="width:2.425em;height:auto;vertical-align:-0.275em"> below which we write the result of multiplication by the factor <img class="inline-scan" src="../../scans/p0543/i018.png" alt="Original inline notation, page 518" width="55" height="79" style="width:0.688em;height:auto;vertical-align:-0.188em">

[![Original typesetting on page 518, passage 5](../../scans/p0543/b005.png)](../../scans/p0543/b005.png)

<a id="page-544"></a>

## Page 519

[Original page](../../scans/p0544.png)

and add, combining the terms placed in vertical <img class="inline-scan" src="../../scans/p0544/i001.png" alt="Original inline notation, page 519" width="320" height="62" style="width:4.085em;height:auto;vertical-align:-0.026em"> We thus obtain

[![Original typesetting, page 519](../scans/reflow-bands/p0544/b001-0.png)](../scans/reflow-bands/p0544/b001-0.png)

This last series can obviously be obtained by rearranging the original series, and yet the value of the sum of the series has been multiplied by the factor <img class="inline-scan" src="../scans/reflow-bands/p0544/b001-1.png" alt="Printed notation, page 519" width="59" height="79" style="width:0.753em;height:auto;vertical-align:-0.133em"> It is easy to imagine the effect that the discovery of this apparent paradox must have had on the mathematicians of the eighteenth century, who were accustomed to operate with infinite series without regard to their convergence.

<img class="inline-scan" src="../../scans/p0544/i002.png" alt="Original inline notation, page 519" width="144" height="56" style="width:1.838em;height:auto;vertical-align:-0.013em"> shall give the proof of the above theorem concerning the change in the sum of a conditionally convergent series <img class="inline-scan" src="../../scans/p0544/i003.png" alt="Original inline notation, page 519" width="141" height="72" style="width:1.800em;height:auto;vertical-align:-0.204em"> which arises from change of order of the terms, although we shall have no occasion to make use of the result. Let <img class="inline-scan" src="../scans/p0544/i004.png" alt="Original inline notation, page 519" width="333" height="60" style="width:4.251em;height:auto;vertical-align:-0.243em"> be the positive terms and <img class="inline-scan" src="../scans/p0544/i005.png" alt="Original inline notation, page 519" width="452" height="60" style="width:5.770em;height:auto;vertical-align:-0.243em"> the negative terms of the series. Since the absolute value <img class="inline-scan" src="../../scans/p0544/i006.png" alt="Original inline notation, page 519" width="101" height="71" style="width:1.289em;height:auto;vertical-align:-0.166em"> tends to 0 as <i>n</i> increases, the numbers <img class="inline-scan" src="../scans/reflow-inline/p0544/i008-1.png" alt="Original inline notation, page 519" width="81" height="78" style="width:1.034em;height:auto;vertical-align:-0.306em"> and <img class="inline-scan" src="../scans/reflow-inline/p0544/i008-3.png" alt="Original inline notation, page 519" width="70" height="78" style="width:0.894em;height:auto;vertical-align:-0.306em"> must also tend to <img class="inline-scan" src="../scans/p0544/i009.png" alt="Original inline notation, page 519" width="182" height="55" style="width:2.323em;height:auto;vertical-align:-0.013em"> increases. As we have already

[![Original typesetting on page 519, passage 2](../../scans/p0544/b002.png)](../../scans/p0544/b002.png)

Now we can easily find a rearrangement of the original series which has an arbitrary number <img class="inline-scan" src="../../scans/p0544/i010.png" alt="Original inline notation, page 519" width="38" height="38" style="width:0.485em;height:auto;vertical-align:-0.013em"> as sum. Suppose, to be specific, that <img class="inline-scan" src="../../scans/p0544/i011.png" alt="Original inline notation, page 519" width="36" height="38" style="width:0.460em;height:auto;vertical-align:-0.013em"> is positive. We then add together the first <img class="inline-scan" src="../../scans/p0544/i012.png" alt="Original inline notation, page 519" width="63" height="54" style="width:0.804em;height:auto;vertical-align:-0.217em"> positive terms, just enough to bring about that

[![Original typesetting on page 519, passage 3](../../scans/p0544/b003.png)](../../scans/p0544/b003.png)

all bounds, it is always possible by using enough terms to make the partial sum greater than <img class="inline-scan" src="../../scans/p0544/i013.png" alt="Original inline notation, page 519" width="57" height="39" style="width:0.728em;height:auto;vertical-align:0.000em"> The sum will then differ from the exact value <i>a</i> by <img class="inline-scan" src="../scans/reflow-inline/p0544/i014-3.png" alt="Original inline notation, page 519" width="128" height="85" style="width:1.634em;height:auto;vertical-align:-0.345em">

[![Original typesetting on page 519, passage 4](../../scans/p0544/b004.png)](../../scans/p0544/b004.png)

divergence of the series! <img class="inline-scan" src="../../scans/p0544/i015.png" alt="Original inline notation, page 519" width="83" height="61" style="width:1.060em;height:auto;vertical-align:-0.281em"> The difference between this sum and <img class="inline-scan" src="../../scans/p0544/i016.png" alt="Original inline notation, page 519" width="38" height="38" style="width:0.485em;height:auto;vertical-align:0.013em"> is now

[![Original typesetting on page 519, passage 5](../../scans/p0544/b005.png)](../../scans/p0544/b005.png)

the partial sum again greater than <img class="inline-scan" src="../../scans/p0544/i017.png" alt="Original inline notation, page 519" width="57" height="51" style="width:0.728em;height:auto;vertical-align:-0.179em"> as is again possible, since the series of positive terms diverges. The difference between the partial sum and <img class="inline-scan" src="../../scans/p0544/i018.png" alt="Original inline notation, page 519" width="38" height="38" style="width:0.485em;height:auto;vertical-align:0.000em"> is now

[![Original typesetting on page 519, passage 6](../../scans/p0544/b006.png)](../../scans/p0544/b006.png)

next after the last one previously used, to make the sum once more less than <img class="inline-scan" src="../../scans/p0544/i019.png" alt="Original inline notation, page 519" width="57" height="51" style="width:0.728em;height:auto;vertical-align:-0.153em"> and continue in the same way. The values of the sums thus obtained will oscillate about the number <img class="inline-scan" src="../../scans/p0544/i020.png" alt="Original inline notation, page 519" width="56" height="49" style="width:0.715em;height:auto;vertical-align:-0.153em"> and when the process is carried far enough the oscillation will only take place between arbitrarily narrow bounds; for, since the terms <img class="inline-scan" src="../scans/reflow-inline/p0544/i021-1.png" alt="Original inline notation, page 519" width="73" height="78" style="width:0.932em;height:auto;vertical-align:-0.255em"> and <img class="inline-scan" src="../scans/reflow-inline/p0544/i021-3.png" alt="Original inline notation, page 519" width="65" height="78" style="width:0.830em;height:auto;vertical-align:-0.255em"> themselves tend to 0 when <i>v</i> is sufficiently large, the length of the interval in which the oscillation takes place will also tend to <img class="inline-scan" src="../../scans/p0544/i023.png" alt="Original inline notation, page 519" width="57" height="56" style="width:0.728em;height:auto;vertical-align:0.000em"> The theorem is thus proved.

[![Original typesetting on page 519, passage 7](../../scans/p0544/b007.png)](../../scans/p0544/b007.png)

<img class="inline-scan" src="../../scans/p0544/i024.png" alt="Original inline notation, page 519" width="20" height="29" style="width:0.279em;height:auto;vertical-align:0.335em"> For the addition of series see Section <img class="inline-scan" src="../../scans/p0544/i025.png" alt="Original inline notation, page 519" width="136" height="57" style="width:1.898em;height:auto;vertical-align:-0.070em">

<a id="page-545"></a>

## Page 520

[Original page](../../scans/p0545.png)

In the same way we can rearrange the series in such a way as to make it diverge: we have only to choose such large numbers of the positive terms as compared with the negative that compensation no longer takes place.

<img class="inline-scan" src="../../scans/p0545/i001.png" alt="Original inline notation, page 520" width="62" height="61" style="width:0.744em;height:auto;vertical-align:-0.048em"> *Operations with Infinite Series*

It is clear that two convergent infinite series <img class="inline-scan" src="../scans/p0545/i002.png" alt="Original inline notation, page 520" width="682" height="75" style="width:7.946em;height:auto;vertical-align:-0.186em"> and <img class="inline-scan" src="../scans/reflow-bands/p0545/b001-0.png" alt="Printed notation, page 520" width="694" height="80" style="width:8.085em;height:auto;vertical-align:-0.225em"> can be <em>added term</em> <img class="inline-scan" src="../scans/reflow-bands/p0545/b001-1.png" alt="Printed notation, page 520" width="84" height="88" style="width:0.979em;height:auto;vertical-align:-0.318em"> <em>term,</em> that is, that the series <img class="inline-scan" src="../scans/reflow-bands/p0545/b001-2.png" alt="Printed notation, page 520" width="272" height="64" style="width:3.169em;height:auto;vertical-align:-0.017em"> from the terms <img class="inline-scan" src="../scans/reflow-bands/p0545/b001-3.png" alt="Printed notation, page 520" width="478" height="81" style="width:5.569em;height:auto;vertical-align:-0.215em"> converges and has the

[![Original typesetting, page 520](../scans/reflow-bands/p0545/b001-4.png)](../scans/reflow-bands/p0545/b001-4.png)

It is also clear that if we multiply each term of a convergent infinite series by the same factor, the series remains convergent, its sum being multiplied by the same factor.

For these operations it is immaterial whether the convergence is absolute or conditional. On the other hand, further study shows that multiplication of two infinite series by the method used in multiplying finite sums does not necessarily lead to a convergent series for the value of the product, unless at least one of the two series is absolutely <img class="inline-scan" src="../scans/reflow-bands/p0545/b002-0.png" alt="Printed notation, page 520" width="155" height="46" style="width:1.806em;height:auto;vertical-align:-0.028em"> vergent <img class="inline-scan" src="../scans/reflow-bands/p0545/b002-1.png" alt="Printed notation, page 520" width="111" height="81" style="width:1.293em;height:auto;vertical-align:-0.215em"> Appendix, <img class="inline-scan" src="../scans/reflow-bands/p0545/b002-2.png" alt="Printed notation, page 520" width="257" height="86" style="width:2.994em;height:auto;vertical-align:-0.284em">

### 7.2 Tests for Absolute Convergence and Divergence {#chapter-07-s2}

In Section <img class="inline-scan" src="../../scans/p0545/i003.png" alt="Original inline notation, page 520" width="148" height="62" style="width:1.724em;height:auto;vertical-align:-0.023em"> we have already encountered Leibnitz' useful test for the conditional convergence of series. In the following pages we shall

[![Original typesetting on page 520, passage 3](../scans/p0545/b003.png)](../scans/p0545/b003.png)

<img class="inline-scan" src="../../scans/p0545/i004.png" alt="Original inline notation, page 520" width="60" height="42" style="width:0.720em;height:auto;vertical-align:-0.036em"> *The Comparison Test. Majorants*

All such considerations of convergence depend on the comparison of the series in question with a second series; this second series is chosen in such a way that its convergence can readily be tested. The general *comparison test* may be stated as follows:

[![Original typesetting on page 520, passage 4](../../scans/p0545/b004.png)](../../scans/p0545/b004.png)

<img class="inline-scan" src="../../scans/p0545/i005.png" alt="Original inline notation, page 520" width="22" height="31" style="width:0.307em;height:auto;vertical-align:0.307em"> This theorem is really nothing more than another statement of the fact <img class="inline-scan" src="../scans/reflow-inline/p0545/i006-1.png" alt="Original inline notation, page 520" width="91" height="73" style="width:1.270em;height:auto;vertical-align:-0.307em"> Chapter <img class="inline-scan" src="../../scans/p0545/i007.png" alt="Original inline notation, page 520" width="245" height="72" style="width:3.419em;height:auto;vertical-align:-0.265em"> that the limit of the sum of two terms is the sum of their limits.

<a id="page-546"></a>

## Page 521

[Original page](../../scans/p0546.png)

By Cauchy's test the proof becomes almost trivial. For if <img class="inline-scan" src="../../scans/p0546/i001.png" alt="Original inline notation, page 521" width="254" height="72" style="width:2.988em;height:auto;vertical-align:-0.176em"> we have

[![Original typesetting on page 521, passage 1](../../scans/p0546/b001.png)](../../scans/p0546/b001.png)

values of <img class="inline-scan" src="../scans/p0546/i002.png" alt="Original inline notation, page 521" width="285" height="62" style="width:3.353em;height:auto;vertical-align:-0.035em"> the left-hand side is also arbitrarily small, so that by Cauchy's test the given series converges. The convergence is absolute, since our argument applies equally well to the convergence of the series of absolute values <img class="inline-scan" src="../scans/reflow-inline/p0546/i003-2.png" alt="Original printed text, page 521" width="136" height="79" style="width:1.600em;height:auto;vertical-align:-0.176em">

The analogous proof for the following fact can be left to the reader.

[![Original typesetting on page 521, passage 2](../../scans/p0546/b002.png)](../../scans/p0546/b002.png)

Sometimes the above series with the positive terms <img class="inline-scan" src="../../scans/p0546/i004.png" alt="Original inline notation, page 521" width="77" height="79" style="width:0.906em;height:auto;vertical-align:-0.212em"> are called *majorant* and <img class="inline-scan" src="../../scans/p0546/i005.png" alt="Original inline notation, page 521" width="310" height="58" style="width:3.647em;height:auto;vertical-align:-0.012em"> series, respectively, for the one with terms <img class="inline-scan" src="../../scans/p0546/i006.png" alt="Original inline notation, page 521" width="95" height="59" style="width:1.118em;height:auto;vertical-align:-0.200em">

[![Original typesetting on page 521, passage 3](../../scans/p0546/b003.png)](../../scans/p0546/b003.png)

<img class="inline-scan" src="../../scans/p0546/i007.png" alt="Original inline notation, page 521" width="60" height="60" style="width:0.720em;height:auto;vertical-align:-0.024em"> *Convergence Tested by Comparison with the Geometric Series*

In applications of the test the comparison series most frequently used as a majorant is the geometric series. We at once obtain the

[![Original typesetting on page 521, passage 4](../../scans/p0546/b004.png)](../../scans/p0546/b004.png)

*term onward* <img class="inline-scan" src="../../scans/p0546/i008.png" alt="Original inline notation, page 521" width="42" height="42" style="width:0.504em;height:auto;vertical-align:0.000em"> *relation of the form*

[![Original typesetting on page 521, passage 5](../../scans/p0546/b005.png)](../../scans/p0546/b005.png)

*holds, where* <img class="inline-scan" src="../../scans/p0546/i009.png" alt="Original inline notation, page 521" width="191" height="57" style="width:2.292em;height:auto;vertical-align:-0.012em"> *positive number independent of* <img class="inline-scan" src="../../scans/p0546/i010.png" alt="Original inline notation, page 521" width="351" height="85" style="width:4.212em;height:auto;vertical-align:-0.276em"> *any fixed* *positive number less than* <img class="inline-scan" src="../../scans/p0546/i011.png" alt="Original inline notation, page 521" width="52" height="60" style="width:0.624em;height:auto;vertical-align:-0.024em">

*Ratio and Root Tests.* This test is usually expressed in one of the

[![Original typesetting on page 521, passage 6](../../scans/p0546/b006.png)](../../scans/p0546/b006.png)

from a certain term onward a relation of the form

[![Original typesetting on page 521, passage 7](../../scans/p0546/b007.png)](../../scans/p0546/b007.png)

holds, where <img class="inline-scan" src="../../scans/p0546/i012.png" alt="Original inline notation, page 521" width="40" height="63" style="width:0.471em;height:auto;vertical-align:-0.247em"> is again a positive number less than <img class="inline-scan" src="../../scans/p0546/i013.png" alt="Original inline notation, page 521" width="24" height="59" style="width:0.282em;height:auto;vertical-align:0.012em"> and independent of <img class="inline-scan" src="../scans/reflow-bands/p0546/b008-0.png" alt="Printed notation, page 521" width="62" height="56" style="width:0.729em;height:auto;vertical-align:-0.169em"> or: if from a certain term onward a relation of the form

[![Original typesetting, page 521](../scans/reflow-bands/p0546/b008-1.png)](../scans/reflow-bands/p0546/b008-1.png)

<a id="page-547"></a>

## Page 522

[Original page](../../scans/p0547.png)

holds, where <img class="inline-scan" src="../../scans/p0547/i001.png" alt="Original inline notation, page 522" width="41" height="63" style="width:0.478em;height:auto;vertical-align:-0.268em"> is a positive number less than <img class="inline-scan" src="../../scans/p0547/i002.png" alt="Original inline notation, page 522" width="53" height="61" style="width:0.617em;height:auto;vertical-align:-0.023em"> In particular, the conditions of these tests are satisfied if a relation of the form

[![Original typesetting on page 522, passage 1](../../scans/p0547/b001.png)](../../scans/p0547/b001.png)

is true.

These statements are easily established in the following way. Let us suppose that the criterion <img class="inline-scan" src="../../scans/p0547/i003.png" alt="Original inline notation, page 522" width="156" height="79" style="width:1.817em;height:auto;vertical-align:-0.210em"> the *ratio test,* is satisfied from the suffix no onward, that is, when <img class="inline-scan" src="../scans/reflow-bands/p0547/b002-0.png" alt="Printed notation, page 522" width="255" height="72" style="width:2.971em;height:auto;vertical-align:-0.214em"> For brevity we put <img class="inline-scan" src="../scans/reflow-inline/p0547/i004-1.png" alt="Original printed text, page 522" width="483" height="94" style="width:5.627em;height:auto;vertical-align:-0.326em"> and find that

[![Original typesetting on page 522, passage 3](../../scans/p0547/b003.png)](../../scans/p0547/b003.png)

and so on; hence

[![Original typesetting on page 522, passage 4](../../scans/p0547/b004.png)](../../scans/p0547/b004.png)

which establishes our statement. For the criterion <img class="inline-scan" src="../../scans/p0547/i006.png" alt="Original inline notation, page 522" width="156" height="80" style="width:1.817em;height:auto;vertical-align:-0.210em"> the *root test,* we at once have <img class="inline-scan" src="../scans/reflow-bands/p0547/b005-0.png" alt="Printed notation, page 522" width="333" height="87" style="width:3.880em;height:auto;vertical-align:-0.284em"> and our statement follows immediately.

Finally, in order to prove the criteria <img class="inline-scan" src="../../scans/p0547/i007.png" alt="Original inline notation, page 522" width="113" height="81" style="width:1.317em;height:auto;vertical-align:-0.221em"> we consider an arbitrary number <img class="inline-scan" src="../scans/reflow-bands/p0547/b006-0.png" alt="Printed notation, page 522" width="42" height="66" style="width:0.489em;height:auto;vertical-align:-0.249em"> such that <img class="inline-scan" src="../scans/reflow-bands/p0547/b006-1.png" alt="Printed notation, page 522" width="394" height="87" style="width:4.590em;height:auto;vertical-align:-0.273em"> Then from a certain no onward, that is,

[![Original typesetting, page 522](../scans/reflow-bands/p0547/b006-2.png)](../scans/reflow-bands/p0547/b006-2.png)

on the basis of the results already proved.

[![Original typesetting on page 522, passage 7](../../scans/p0547/b007.png)](../../scans/p0547/b007.png)

the original criterion <img class="inline-scan" src="../scans/reflow-inline/p0547/i008-1.png" alt="Original inline notation, page 522" width="350" height="83" style="width:4.078em;height:auto;vertical-align:-0.245em"> are <i>not</i> equivalent to one another or to the original, that is, that they cannot be derived from one another in both directions. We shall soon see from examples that if a series satisfies one of the conditions, it need not satisfy all the others.

<a id="page-548"></a>

## Page 523

[Original page](../../scans/p0548.png)

For completeness it may be pointed out that a series certainly diverges if from a certain term onward

[![Original typesetting on page 523, passage 1](../../scans/p0548/b001.png)](../../scans/p0548/b001.png)

for some positive number <img class="inline-scan" src="../../scans/p0548/i001.png" alt="Original inline notation, page 523" width="55" height="55" style="width:0.672em;height:auto;vertical-align:-0.183em"> or if from a certain term onward

[![Original typesetting on page 523, passage 2](../../scans/p0548/b002.png)](../../scans/p0548/b002.png)

where <i>k</i> is a number greater than <img class="inline-scan" src="../../scans/p0548/i003.png" alt="Original inline notation, page 523" width="51" height="60" style="width:0.624em;height:auto;vertical-align:-0.012em"> For, as we immediately recognize, in such a series the terms cannot tend to zero as <img class="inline-scan" src="../../scans/p0548/i004.png" alt="Original inline notation, page 523" width="39" height="41" style="width:0.478em;height:auto;vertical-align:-0.012em"> increases; the series must therefore diverge. (In these circumstances the series cannot even be conditionally convergent.)

Our tests furnish *sufficient* conditions for the absolute convergence of a series; that is, when they are satisfied we can conclude that the series converges absolutely. They are definitely not *necessary* conditions, however; that is, absolutely convergent series can be formed which do not satisfy the conditions.

Thus the knowledge that

[![Original typesetting on page 523, passage 3](../../scans/p0548/b003.png)](../../scans/p0548/b003.png)

does not imply anything about the convergence of the series. Such a series may converge or diverge. For example, the series

[![Original typesetting on page 523, passage 4](../../scans/p0548/b004.png)](../../scans/p0548/b004.png)

As an example of the application of our tests we first consider the series

[![Original typesetting on page 523, passage 5](../../scans/p0548/b005.png)](../../scans/p0548/b005.png)

For this series

[![Original typesetting, page 523](../scans/reflow-bands/p0548/b006-0.png)](../scans/reflow-bands/p0548/b006-0.png)

That the series converges if <img class="inline-scan" src="../scans/reflow-bands/p0548/b006-1.png" alt="Printed notation, page 523" width="221" height="82" style="width:2.706em;height:auto;vertical-align:-0.286em"> follows from the ratio test and from the root test also, even in the weaker form <img class="inline-scan" src="../../scans/p0548/i005.png" alt="Original inline notation, page 523" width="105" height="70" style="width:1.286em;height:auto;vertical-align:-0.171em">

<a id="page-549"></a>

## Page 524

[Original page](../../scans/p0549.png)

If, on the other hand, we consider the series

[![Original typesetting on page 524, passage 1](../../scans/p0549/b001.png)](../../scans/p0549/b001.png)

which, of course, we could also have observed directly.

<img class="inline-scan" src="../../scans/p0549/i001.png" alt="Original inline notation, page 524" width="55" height="43" style="width:0.660em;height:auto;vertical-align:-0.036em"> *Comparison with* ***an*** <img class="inline-scan" src="../../scans/p0549/i002.png" alt="Original inline notation, page 524" width="304" height="80" style="width:3.648em;height:auto;vertical-align:-0.216em">

[![Original typesetting on page 524, passage 2](../../scans/p0549/b002.png)](../../scans/p0549/b002.png)

We now proceed to discuss quite a different method of studying convergence. We shall explain it for the typical, particularly simple and important case of the series

[![Original typesetting on page 524, passage 3](../../scans/p0549/b003.png)](../../scans/p0549/b003.png)

where the general term <img class="inline-scan" src="../scans/reflow-inline/p0549/i003-1.png" alt="Original inline notation, page 524" width="77" height="81" style="width:0.897em;height:auto;vertical-align:-0.210em"> is <img class="inline-scan" src="../scans/reflow-inline/p0549/i003-3.png" alt="Original inline notation, page 524" width="224" height="81" style="width:2.610em;height:auto;vertical-align:-0.210em"> being a positive number. In order to investigate the convergence or divergence of this series, we consider the graph of the function <img class="inline-scan" src="../scans/reflow-inline/p0549/i005-2.png" alt="Original printed text, page 524" width="306" height="82" style="width:3.565em;height:auto;vertical-align:-0.221em"> and mark off on the <img class="inline-scan" src="../scans/reflow-inline/p0549/i007-2.png" alt="Original printed text, page 524" width="204" height="65" style="width:2.377em;height:auto;vertical-align:-0.047em"> the in- tegral abscissae <img class="inline-scan" src="../scans/p0549/i008.png" alt="Original inline notation, page 524" width="659" height="74" style="width:7.678em;height:auto;vertical-align:-0.140em"> We first construct the rectangle of

[![Original typesetting on page 524, passage 4](../../scans/p0549/b004.png)](../../scans/p0549/b004.png)

compare it with the area of the region bounded by the same interval of the <img class="inline-scan" src="../scans/reflow-inline/p0549/i009-2.png" alt="Original printed text, page 524" width="226" height="76" style="width:2.633em;height:auto;vertical-align:-0.163em"> the ordinates at the ends, and the curve <img class="inline-scan" src="../scans/reflow-inline/p0549/i012-2.png" alt="Original printed text, page 524" width="304" height="82" style="width:3.542em;height:auto;vertical-align:-0.233em"> (this region is shown shaded in Fig. 7.2). Secondly, we construct the <img class="inline-scan" src="../../scans/p0549/i013.png" alt="Original inline notation, page 524" width="22" height="31" style="width:0.303em;height:auto;vertical-align:0.290em"> In this connection see also the Appendix to Chapter <img class="inline-scan" src="../../scans/p0549/i014.png" alt="Original inline notation, page 524" width="279" height="72" style="width:3.848em;height:auto;vertical-align:-0.331em">

[![Figure 7.2](../scans/reflow-figures/0549-005-01.png)](../scans/reflow-figures/0549-005-01.png)

**Figure 7.2** Comparison of series with an integral.

<a id="page-550"></a>

## Page 525

[Original page](../../scans/p0550.png)

rectangle of height <img class="inline-scan" src="../scans/reflow-bands/p0550/b001-0.png" alt="Printed notation, page 525" width="326" height="87" style="width:3.912em;height:auto;vertical-align:-0.269em"> above the interval <img class="inline-scan" src="../scans/reflow-bands/p0550/b001-1.png" alt="Printed notation, page 525" width="673" height="77" style="width:8.076em;height:auto;vertical-align:-0.209em"> and similarly compare it with the area of the region lying above the same interval and below the curve (this region is cross-hatched in Fig. <img class="inline-scan" src="../../scans/p0550/i001.png" alt="Original inline notation, page 525" width="154" height="84" style="width:1.848em;height:auto;vertical-align:-0.264em"> In the first case the area under the curve is obviously greater than the area of the rectangle; in the second case it is less than the area of the rectangle. In other words,

[![Original typesetting, page 525](../scans/reflow-bands/p0550/b002-0.png)](../scans/reflow-bands/p0550/b002-0.png)

Writing down these inequalities for <img class="inline-scan" src="../scans/reflow-bands/p0550/b002-1.png" alt="Printed notation, page 525" width="743" height="76" style="width:8.916em;height:auto;vertical-align:-0.185em"> respectively <img class="inline-scan" src="../scans/p0550/i002.png" alt="Original inline notation, page 525" width="630" height="75" style="width:7.560em;height:auto;vertical-align:-0.168em"> and summing, we obtain the following estimate for

[![Original typesetting on page 525, passage 3](../../scans/p0550/b003.png)](../../scans/p0550/b003.png)

Consequently, the monotonic sequence of numbers <img class="inline-scan" src="../../scans/p0550/i003.png" alt="Original inline notation, page 525" width="83" height="61" style="width:0.996em;height:auto;vertical-align:-0.216em"> is bounded or increases beyond all bounds depending on whether <img class="inline-scan" src="../scans/reflow-bands/p0550/b004-0.png" alt="Printed notation, page 525" width="584" height="77" style="width:7.008em;height:auto;vertical-align:-0.172em">

[![Original typesetting, page 525](../scans/reflow-bands/p0550/b004-1.png)](../scans/reflow-bands/p0550/b004-1.png)

<img class="inline-scan" src="../scans/p0550/i004.png" alt="Original inline notation, page 525" width="343" height="61" style="width:3.920em;height:auto;vertical-align:-0.046em"> *The series of reciprocal powers*

[![Original typesetting, page 525](../scans/reflow-bands/p0550/b005-0.png)](../scans/reflow-bands/p0550/b005-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0550/b005-1.png" alt="Printed notation, page 525" width="56" height="60" style="width:0.640em;height:auto;vertical-align:0.007em"> <em>convergent</em> <img class="inline-scan" src="../scans/reflow-bands/p0550/b005-2.png" alt="Printed notation, page 525" width="207" height="85" style="width:2.366em;height:auto;vertical-align:-0.233em"> <em>only</em> <img class="inline-scan" src="../scans/reflow-bands/p0550/b005-3.png" alt="Printed notation, page 525" width="307" height="86" style="width:3.509em;height:auto;vertical-align:-0.245em">

For <img class="inline-scan" src="../scans/reflow-bands/p0550/b005-4.png" alt="Printed notation, page 525" width="201" height="61" style="width:2.412em;height:auto;vertical-align:-0.017em"> the divergence of the harmonic series, which we previously proved in a different way, is an immediate consequence; likewise the series

[![Original typesetting, page 525](../scans/reflow-bands/p0550/b006-0.png)](../scans/reflow-bands/p0550/b006-0.png)

series in investigations of convergence. For example, we see at once that

<a id="page-551"></a>

## Page 526

[Original page](../../scans/p0551.png)

[![Original typesetting on page 526, passage 1](../scans/p0551/b001.png)](../scans/p0551/b001.png)

of the coefficients remain less than a fixed bound independent of <img class="inline-scan" src="../scans/p0551/i001.png" alt="Original inline notation, page 526" width="52" height="40" style="width:0.606em;height:auto;vertical-align:-0.023em">

<em>Euler's Constant.</em> From the estimate <img class="inline-scan" src="../scans/reflow-bands/p0551/b002-0.png" alt="Printed notation, page 526" width="452" height="81" style="width:5.266em;height:auto;vertical-align:-0.226em"> it follows at once

[![Original typesetting, page 526](../scans/reflow-bands/p0551/b002-1.png)](../scans/reflow-bands/p0551/b002-1.png)

<img class="inline-scan" src="../scans/reflow-bands/p0551/b002-2.png" alt="Printed notation, page 526" width="1354" height="87" style="width:15.775em;height:auto;vertical-align:-0.248em"> is bounded below. Since from

[![Original typesetting, page 526](../scans/reflow-bands/p0551/b002-3.png)](../scans/reflow-bands/p0551/b002-3.png)

approach a limit

[![Original typesetting on page 526, passage 3](../scans/p0551/b003.png)](../scans/p0551/b003.png)

The number <img class="inline-scan" src="../scans/p0551/i002.png" alt="Original inline notation, page 526" width="56" height="60" style="width:0.652em;height:auto;vertical-align:-0.023em"> whose value is <img class="inline-scan" src="../scans/p0551/i003.png" alt="Original inline notation, page 526" width="402" height="72" style="width:4.684em;height:auto;vertical-align:-0.175em"> is called *Euler's constant.* In contrast to the other important special numbers of analysis, such as <img class="inline-scan" src="../scans/p0551/i004.png" alt="Original inline notation, page 526" width="50" height="36" style="width:0.583em;height:auto;vertical-align:0.000em"> and <i>e</i>, no other expression with a simple law of formation has been found for Euler's constant. Whether <img class="inline-scan" src="../scans/p0551/i006.png" alt="Original inline notation, page 526" width="57" height="61" style="width:0.664em;height:auto;vertical-align:-0.035em"> is rational or irrational is not known to this day.

### 7.3 Sequences of Functions {#chapter-07-s3}

As emphasized frequently before, the limit process serves not only to represent known numbers approximately by other, simpler ones, but it also serves to extend the set of known numbers into a wider one. It is of decisive importance in analysis to study limits not only for sequences-or infinite series-of constant numbers, but similarly for sequences of functions, or series whose terms are functions of a variable <img class="inline-scan" src="../scans/p0551/i007.png" alt="Original inline notation, page 526" width="59" height="55" style="width:0.687em;height:auto;vertical-align:-0.163em"> as, for example the Taylor series or power series in general. Not only the approximation of given functions by simpler ones requires such limiting processes but also the definition and analytic description of new functions must frequently be based on the concept of limit of sequences of functions: <img class="inline-scan" src="../scans/reflow-bands/p0551/b004-0.png" alt="Printed notation, page 526" width="1036" height="86" style="width:12.070em;height:auto;vertical-align:-0.273em"> Equivalently, we may consider <img class="inline-scan" src="../scans/p0551/i008.png" alt="Original inline notation, page 526" width="149" height="85" style="width:1.736em;height:auto;vertical-align:-0.256em"> as the sum and the <img class="inline-scan" src="../scans/p0551/i009.png" alt="Original inline notation, page 526" width="174" height="85" style="width:2.027em;height:auto;vertical-align:-0.245em"> as the partial sums of

[![Original typesetting, page 526](../scans/reflow-bands/p0551/b005-0.png)](../scans/reflow-bands/p0551/b005-0.png)

We shall now discuss precise definitions and geometrical interpretations.

<a id="page-552"></a>

## Page 527

[Original page](../../scans/p0552.png)

<img class="inline-scan" src="../scans/p0552/i001.png" alt="Original inline notation, page 527" width="61" height="40" style="width:0.739em;height:auto;vertical-align:-0.024em"> *Limiting Processes with Functions* ***and*** *Curves*

*Definition.* The sequence <img class="inline-scan" src="../scans/p0552/i002.png" alt="Original inline notation, page 527" width="532" height="85" style="width:6.198em;height:auto;vertical-align:-0.256em"> converges in the interval <img class="inline-scan" src="../scans/p0552/i003.png" alt="Original inline notation, page 527" width="374" height="76" style="width:4.357em;height:auto;vertical-align:-0.198em"> to the limit function <img class="inline-scan" src="../scans/p0552/i004.png" alt="Original inline notation, page 527" width="171" height="85" style="width:1.992em;height:auto;vertical-align:-0.280em"> if at each point <img class="inline-scan" src="../scans/p0552/i005.png" alt="Original inline notation, page 527" width="43" height="39" style="width:0.501em;height:auto;vertical-align:0.023em"> of the interval the values <img class="inline-scan" src="../scans/p0552/i006.png" alt="Original inline notation, page 527" width="173" height="84" style="width:2.016em;height:auto;vertical-align:-0.268em"> converge in the usual sense to the value <img class="inline-scan" src="../scans/p0552/i007.png" alt="Original inline notation, page 527" width="171" height="84" style="width:1.992em;height:auto;vertical-align:-0.256em"> In this case

[![Original typesetting on page 527, passage 1](../scans/p0552/b001.png)](../scans/p0552/b001.png)

we can express the convergence of the sequence without referring to the limit function <img class="inline-scan" src="../scans/p0552/i008.png" alt="Original inline notation, page 527" width="180" height="83" style="width:2.097em;height:auto;vertical-align:-0.268em"> The sequence of functions converges to a limit function if and only if at each point <img class="inline-scan" src="../scans/p0552/i009.png" alt="Original inline notation, page 527" width="42" height="38" style="width:0.489em;height:auto;vertical-align:0.035em"> in our interval and for every positive number <img class="inline-scan" src="../scans/reflow-bands/p0552/b002-0.png" alt="Printed notation, page 527" width="52" height="52" style="width:0.606em;height:auto;vertical-align:-0.168em"> the quantity <img class="inline-scan" src="../scans/reflow-bands/p0552/b002-1.png" alt="Printed notation, page 527" width="508" height="86" style="width:5.918em;height:auto;vertical-align:-0.261em"> is less than <img class="inline-scan" src="../scans/reflow-bands/p0552/b002-2.png" alt="Printed notation, page 527" width="52" height="53" style="width:0.606em;height:auto;vertical-align:-0.156em"> provided that <img class="inline-scan" src="../scans/reflow-bands/p0552/b002-3.png" alt="Printed notation, page 527" width="316" height="65" style="width:3.682em;height:auto;vertical-align:-0.051em"> are chosen large enough, that is, larger than a certain number. This number <img class="inline-scan" src="../scans/reflow-inline/p0552/i014-2.png" alt="Original printed text, page 527" width="427" height="86" style="width:4.975em;height:auto;vertical-align:-0.245em"> usually depends on <img class="inline-scan" src="../scans/reflow-inline/p0552/i015-2.png" alt="Original printed text, page 527" width="31" height="84" style="width:0.361em;height:auto;vertical-align:-0.256em"> and <i>x</i> and increases beyond all bounds as <img class="inline-scan" src="../scans/p0552/i016.png" alt="Original inline notation, page 527" width="31" height="36" style="width:0.361em;height:auto;vertical-align:0.000em"> tends to zero.

We have frequently met with cases of limits of sequences of functions. We mention only the definition of the power <img class="inline-scan" src="../scans/p0552/i017.png" alt="Original inline notation, page 527" width="74" height="56" style="width:0.862em;height:auto;vertical-align:0.012em"> for irrational values of <img class="inline-scan" src="../scans/reflow-inline/p0552/i018-1.png" alt="Original printed text, page 527" width="41" height="85" style="width:0.478em;height:auto;vertical-align:-0.280em"> by the equation

[![Original typesetting on page 527, passage 3](../scans/p0552/b003.png)](../scans/p0552/b003.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0552/i019-2.png" alt="Original inline notation, page 527" width="619" height="82" style="width:7.212em;height:auto;vertical-align:-0.245em"> is a sequence of rational numbers tending to <img class="inline-scan" src="../scans/reflow-inline/p0552/i020-1.png" alt="Original printed text, page 527" width="71" height="83" style="width:0.827em;height:auto;vertical-align:-0.256em"> or the equation

[![Original typesetting on page 527, passage 4](../scans/p0552/b004.png)](../scans/p0552/b004.png)

where the approximating functions <img class="inline-scan" src="../scans/p0552/i021.png" alt="Original inline notation, page 527" width="173" height="86" style="width:2.016em;height:auto;vertical-align:-0.256em"> on the right are <img class="inline-scan" src="../scans/p0552/i022.png" alt="Original inline notation, page 527" width="450" height="85" style="width:5.243em;height:auto;vertical-align:-0.256em"> of degree <img class="inline-scan" src="../scans/reflow-bands/p0552/b005-0.png" alt="Printed notation, page 527" width="62" height="44" style="width:0.713em;height:auto;vertical-align:-0.015em">

The graphical representation of functions by means of curves suggests that we can also speak of limits of sequences of curves, saying, for example, that the graphs of the preceding limit functions <img class="inline-scan" src="../scans/reflow-inline/p0552/i023-1.png" alt="Original inline notation, page 527" width="74" height="62" style="width:0.862em;height:auto;vertical-align:-0.012em"> and <img class="inline-scan" src="../scans/reflow-inline/p0552/i023-3.png" alt="Original inline notation, page 527" width="67" height="62" style="width:0.780em;height:auto;vertical-align:-0.012em"> are to be regarded as the limit curves of the graphs of the functions

[![Original typesetting on page 527, passage 6](../scans/p0552/b006.png)](../scans/p0552/b006.png)

There is, however, a fine distinction between passages to the limit with functions and with curves, not clearly observed until the middle of the nineteenth century. We shall illustrate this point by an example and then discuss it systematically in the next section.

We consider the functions

[![Original typesetting, page 527](../scans/reflow-bands/p0552/b007-0.png)](../scans/reflow-bands/p0552/b007-0.png)

in the interval <img class="inline-scan" src="../scans/reflow-bands/p0552/b007-1.png" alt="Printed notation, page 527" width="396" height="76" style="width:4.614em;height:auto;vertical-align:-0.203em"> All these functions are continuous, and the

[![Original typesetting, page 527](../scans/reflow-bands/p0552/b007-2.png)](../scans/reflow-bands/p0552/b007-2.png)

<a id="page-553"></a>

## Page 528

[Original page](../../scans/p0553.png)

continuous. On the contrary, since for all values of <img class="inline-scan" src="../scans/p0553/i001.png" alt="Original inline notation, page 528" width="41" height="41" style="width:0.478em;height:auto;vertical-align:-0.023em"> the value of the <img class="inline-scan" src="../scans/reflow-bands/p0553/b001-0.png" alt="Printed notation, page 528" width="669" height="89" style="width:7.794em;height:auto;vertical-align:-0.273em"> the limit

[![Original typesetting, page 528](../scans/reflow-bands/p0553/b001-1.png)](../scans/reflow-bands/p0553/b001-1.png)

as we saw in Chapter <img class="inline-scan" src="../scans/p0553/i002.png" alt="Original inline notation, page 528" width="293" height="84" style="width:3.414em;height:auto;vertical-align:-0.291em"> The function <img class="inline-scan" src="../scans/p0553/i003.png" alt="Original inline notation, page 528" width="152" height="84" style="width:1.771em;height:auto;vertical-align:-0.280em"> is therefore a discontinuous function which at <img class="inline-scan" src="../scans/reflow-inline/p0553/i005-2.png" alt="Original printed text, page 528" width="198" height="63" style="width:2.307em;height:auto;vertical-align:-0.023em"> has the value 1 while for all other values of *x* in the interval has the value 0.

[![Figure 7.3](../scans/reflow-figures/0553-002-01.png)](../scans/reflow-figures/0553-002-01.png)

**Figure 7.3** Limit curve and limit function.

This discontinuity is geometrically illustrated by the graphs <img class="inline-scan" src="../scans/p0553/i008.png" alt="Original inline notation, page 528" width="90" height="77" style="width:1.049em;height:auto;vertical-align:-0.210em"> of the functions <img class="inline-scan" src="../scans/reflow-bands/p0553/b003-0.png" alt="Printed notation, page 528" width="345" height="85" style="width:4.019em;height:auto;vertical-align:-0.260em"> These <img class="inline-scan" src="../scans/reflow-bands/p0553/b003-1.png" alt="Printed notation, page 528" width="701" height="87" style="width:8.167em;height:auto;vertical-align:-0.260em"> are continuous curves, all of which pass through the origin and the point <img class="inline-scan" src="../scans/reflow-inline/p0553/i009-1.png" alt="Original inline notation, page 528" width="488" height="78" style="width:5.685em;height:auto;vertical-align:-0.186em"> and which draw in closer and closer to the <img class="inline-scan" src="../scans/p0553/i010.png" alt="Original inline notation, page 528" width="362" height="62" style="width:4.217em;height:auto;vertical-align:-0.035em"> increases. The *curves* do possess a *limit curve* <img class="inline-scan" src="../scans/p0553/i011.png" alt="Original inline notation, page 528" width="57" height="60" style="width:0.664em;height:auto;vertical-align:-0.012em"> which is not discontinuous at all, but consists <img class="inline-scan" src="../scans/reflow-bands/p0553/b004-0.png" alt="Printed notation, page 528" width="431" height="85" style="width:5.021em;height:auto;vertical-align:-0.261em"> of the portion of the <img class="inline-scan" src="../scans/reflow-bands/p0553/b004-1.png" alt="Printed notation, page 528" width="205" height="64" style="width:2.388em;height:auto;vertical-align:-0.028em"> between <img class="inline-scan" src="../scans/reflow-bands/p0553/b004-2.png" alt="Printed notation, page 528" width="615" height="75" style="width:7.165em;height:auto;vertical-align:-0.168em"> and the portion of the line <img class="inline-scan" src="../scans/reflow-bands/p0553/b004-3.png" alt="Printed notation, page 528" width="200" height="61" style="width:2.330em;height:auto;vertical-align:-0.005em"> between <img class="inline-scan" src="../scans/reflow-bands/p0553/b004-4.png" alt="Printed notation, page 528" width="637" height="79" style="width:7.421em;height:auto;vertical-align:-0.191em"> The <em>curves</em> therefore converge to a *continuous* limit curve with a vertical portion, whereas the *functions* converge to a *discontinuous* limit function. We thus recognize that this discontinuity of the limit function expresses itself by the occurrence in the limit curve of a portion perpendicular to the <img class="inline-scan" src="../scans/reflow-inline/p0553/i012-2.png" alt="Original inline notation, page 528" width="223" height="78" style="width:2.598em;height:auto;vertical-align:-0.198em"> This limit curve is <i>not</i> the graph of the limit function; for corresponding to the value of <img class="inline-scan" src="../scans/p0553/i014.png" alt="Original inline notation, page 528" width="39" height="39" style="width:0.454em;height:auto;vertical-align:0.023em"> at which the vertical portion occurs the curve gives an infinite number of values of <img class="inline-scan" src="../scans/p0553/i015.png" alt="Original inline notation, page 528" width="42" height="57" style="width:0.489em;height:auto;vertical-align:-0.175em"> and the function only one.

<a id="page-554"></a>

## Page 529

[Original page](../../scans/p0554.png)

Hence the limit of the graphs of the functions <img class="inline-scan" src="../../scans/p0554/i001.png" alt="Original inline notation, page 529" width="175" height="87" style="width:2.039em;height:auto;vertical-align:-0.245em"> is not the same as the graph of the limit <img class="inline-scan" src="../../scans/p0554/i002.png" alt="Original inline notation, page 529" width="152" height="85" style="width:1.771em;height:auto;vertical-align:-0.268em"> of these function.

Corresponding statements, of course, hold for infinite series as well.

### 7.4 Uniform and Nonuniform Convergence {#chapter-07-s4}

<img class="inline-scan" src="../../scans/p0554/i003.png" alt="Original inline notation, page 529" width="59" height="41" style="width:0.715em;height:auto;vertical-align:-0.061em"> *General Remarks and Definitions*

The distinction between the concept of the convergence of functions and that of the convergence of curves is a phenomenon which the student should clearly grasp. This involves the so-called *nonuniform* *convergence* of sequences or infinite series of functions which we shall discuss in some detail.

[![Figure 7.4](../scans/reflow-figures/0554-001-01.png)](../scans/reflow-figures/0554-001-01.png)

**Figure 7.4** To illustrate uniform convergence.

That a function <img class="inline-scan" src="../../scans/p0554/i004.png" alt="Original inline notation, page 529" width="152" height="84" style="width:1.771em;height:auto;vertical-align:-0.245em"> is the limit of a sequence <i>f</i><sub>1</sub>(<i>x</i>), <i>f</i><sub>2</sub>(<i>x</i>), … in an interval <img class="inline-scan" src="../scans/reflow-inline/p0554/i006-2.png" alt="Original inline notation, page 529" width="373" height="89" style="width:4.346em;height:auto;vertical-align:-0.326em"> means by definition merely that the usual limit

[![Original typesetting on page 529, passage 2](../../scans/p0554/b002.png)](../../scans/p0554/b002.png)

Such convergence is a local property of the sequence at the point <img class="inline-scan" src="../../scans/p0554/i007.png" alt="Original inline notation, page 529" width="60" height="42" style="width:0.699em;height:auto;vertical-align:-0.023em"> It is, however, natural to require somewhat more than the mere local convergence of our approximations: that if we assign an arbitrary measure of accuracy <img class="inline-scan" src="../scans/reflow-bands/p0554/b003-0.png" alt="Printed notation, page 529" width="53" height="51" style="width:0.617em;height:auto;vertical-align:-0.168em"> then from a certain index <img class="inline-scan" src="../scans/reflow-bands/p0554/b003-1.png" alt="Printed notation, page 529" width="70" height="61" style="width:0.816em;height:auto;vertical-align:-0.040em"> onward <img class="inline-scan" src="../scans/reflow-bands/p0554/b003-2.png" alt="Printed notation, page 529" width="417" height="66" style="width:4.858em;height:auto;vertical-align:-0.040em">

[![Original typesetting, page 529](../scans/reflow-bands/p0554/b003-3.png)](../scans/reflow-bands/p0554/b003-3.png)

<i>x</i>, so that their graphs <img class="inline-scan" src="../scans/reflow-inline/p0554/i013-2.png" alt="Original printed text, page 529" width="324" height="87" style="width:3.775em;height:auto;vertical-align:-0.256em"> lie entirely in the strip shown in Fig. <img class="inline-scan" src="../scans/reflow-inline/p0554/i016-2.png" alt="Original printed text, page 529" width="120" height="84" style="width:1.398em;height:auto;vertical-align:-0.256em"> If the accuracy of the approximation can be made at least equal to a preassigned positive number <img class="inline-scan" src="../../scans/p0554/i017.png" alt="Original inline notation, page 529" width="51" height="50" style="width:0.594em;height:auto;vertical-align:-0.151em"> everywhere in the interval at the same

<a id="page-555"></a>

## Page 530

[Original page](../../scans/p0555.png)

time, that is, by everywhere choosing the same number <img class="inline-scan" src="../scans/reflow-inline/p0555/i001-1.png" alt="Original inline notation, page 530" width="153" height="85" style="width:1.935em;height:auto;vertical-align:-0.303em"> independent

[![Original typesetting, page 530](../scans/reflow-bands/p0555/b001-0.png)](../scans/reflow-bands/p0555/b001-0.png)

number <img class="inline-scan" src="../scans/reflow-bands/p0555/b001-1.png" alt="Printed notation, page 530" width="344" height="82" style="width:4.321em;height:auto;vertical-align:-0.219em"> such that <img class="inline-scan" src="../scans/reflow-bands/p0555/b001-2.png" alt="Printed notation, page 530" width="638" height="88" style="width:8.013em;height:auto;vertical-align:-0.269em"> for all <img class="inline-scan" src="../scans/reflow-bands/p0555/b001-3.png" alt="Printed notation, page 530" width="414" height="71" style="width:5.200em;height:auto;vertical-align:-0.080em"> all <i>x</i> in the interval. Many people were quite surprised when in the

[![Original typesetting on page 530, passage 2](../scans/p0555/b002.png)](../scans/p0555/b002.png)

middle of the nineteenth century it was noticed by Seidel and others that convergence of functions need not at all be uniform as had been naively assumed.

<i>Examples</i> <img class="inline-scan" src="../scans/reflow-inline/p0555/i003-2.png" alt="Original inline notation, page 530" width="75" height="80" style="width:0.958em;height:auto;vertical-align:-0.306em"> *Nonuniform Convergence.* The concept of uniform convergence is illuminated by examples of nonuniform convergence.

[![Original typesetting on page 530, passage 3](../scans/p0555/b003.png)](../scans/p0555/b003.png)

<img class="inline-scan" src="../scans/p0555/i004.png" alt="Original inline notation, page 530" width="88" height="70" style="width:1.123em;height:auto;vertical-align:-0.179em"> The first example occurs for the sequence of functions just considered, <img class="inline-scan" src="../scans/p0555/i005.png" alt="Original inline notation, page 530" width="378" height="80" style="width:4.826em;height:auto;vertical-align:-0.319em"> in the interval <img class="inline-scan" src="../scans/p0555/i006.png" alt="Original inline notation, page 530" width="339" height="63" style="width:4.328em;height:auto;vertical-align:-0.115em"> this sequence converges to the limit function <img class="inline-scan" src="../scans/reflow-bands/p0555/b004-0.png" alt="Printed notation, page 530" width="1170" height="83" style="width:14.936em;height:auto;vertical-align:-0.323em"> Convergence occurs at every point in the interval; that is, if <img class="inline-scan" src="../scans/p0555/i007.png" alt="Original inline notation, page 530" width="26" height="30" style="width:0.332em;height:auto;vertical-align:0.013em"> is any positive number, and if we select any definite fixed value <img class="inline-scan" src="../scans/reflow-bands/p0555/b005-0.png" alt="Printed notation, page 530" width="213" height="69" style="width:2.719em;height:auto;vertical-align:-0.170em"> the inequality <img class="inline-scan" src="../scans/reflow-bands/p0555/b005-1.png" alt="Printed notation, page 530" width="499" height="82" style="width:6.370em;height:auto;vertical-align:-0.298em"> certainly holds if <i>n</i> is sufficiently large. Yet this approximation is not uniform. For, if we choose <img class="inline-scan" src="../scans/reflow-inline/p0555/i009-2.png" alt="Original printed text, page 530" width="199" height="78" style="width:2.540em;height:auto;vertical-align:-0.217em"> then no matter how large the number <i>n</i> is chosen, we can find a point <img class="inline-scan" src="../scans/reflow-inline/p0555/i013-2.png" alt="Original printed text, page 530" width="345" height="79" style="width:4.404em;height:auto;vertical-align:-0.294em"> at which <img class="inline-scan" src="../scans/reflow-inline/p0555/i014-2.png" alt="Original printed text, page 530" width="732" height="84" style="width:9.345em;height:auto;vertical-align:-0.281em"> this is, in fact, true for all points <img class="inline-scan" src="../scans/reflow-inline/p0555/i016-1.png" alt="Original inline notation, page 530" width="197" height="90" style="width:2.515em;height:auto;vertical-align:-0.230em"> where <img class="inline-scan" src="../scans/reflow-inline/p0555/i016-3.png" alt="Original inline notation, page 530" width="440" height="90" style="width:5.617em;height:auto;vertical-align:-0.230em"> It is therefore impossible to choose the number <img class="inline-scan" src="../scans/reflow-bands/p0555/b006-0.png" alt="Printed notation, page 530" width="39" height="40" style="width:0.498em;height:auto;vertical-align:-0.044em"> so large that the difference <img class="inline-scan" src="../scans/reflow-bands/p0555/b006-1.png" alt="Printed notation, page 530" width="723" height="82" style="width:9.230em;height:auto;vertical-align:-0.312em"> is less than <img class="inline-scan" src="../scans/reflow-bands/p0555/b006-2.png" alt="Printed notation, page 530" width="40" height="81" style="width:0.511em;height:auto;vertical-align:-0.209em">

*throughout the whole interval.*

This behavior becomes intelligible if we refer to the graphs of these functions (Fig. <img class="inline-scan" src="../scans/p0555/i017.png" alt="Original inline notation, page 530" width="140" height="70" style="width:1.787em;height:auto;vertical-align:-0.191em"> We see that no matter how large a value of <img class="inline-scan" src="../scans/p0555/i018.png" alt="Original inline notation, page 530" width="36" height="38" style="width:0.460em;height:auto;vertical-align:-0.026em"> we choose, for values of <img class="inline-scan" src="../scans/p0555/i019.png" alt="Original inline notation, page 530" width="34" height="61" style="width:0.434em;height:auto;vertical-align:-0.089em"> only a little less than <img class="inline-scan" src="../scans/p0555/i020.png" alt="Original inline notation, page 530" width="23" height="55" style="width:0.294em;height:auto;vertical-align:0.000em"> the value of the function <img class="inline-scan" src="../scans/p0555/i021.png" alt="Original inline notation, page 530" width="159" height="79" style="width:2.030em;height:auto;vertical-align:-0.281em"> will be very near <img class="inline-scan" src="../scans/p0555/i022.png" alt="Original inline notation, page 530" width="47" height="67" style="width:0.600em;height:auto;vertical-align:-0.191em"> and therefore cannot be a good approximation to <img class="inline-scan" src="../scans/p0555/i023.png" alt="Original inline notation, page 530" width="159" height="79" style="width:2.030em;height:auto;vertical-align:-0.306em"> which is <img class="inline-scan" src="../scans/p0555/i024.png" alt="Original inline notation, page 530" width="58" height="55" style="width:0.740em;height:auto;vertical-align:0.000em">

Similar behavior is exhibited by the functions

[![Original typesetting on page 530, passage 7](../scans/p0555/b007.png)](../scans/p0555/b007.png)

in the neighborhood of the points <img class="inline-scan" src="../scans/reflow-inline/p0555/i025-1.png" alt="Original inline notation, page 530" width="185" height="67" style="width:2.362em;height:auto;vertical-align:-0.140em"> and <img class="inline-scan" src="../scans/reflow-inline/p0555/i025-3.png" alt="Original inline notation, page 530" width="295" height="67" style="width:3.766em;height:auto;vertical-align:-0.140em"> this can easily be

[![Original typesetting on page 530, passage 8](../scans/p0555/b008.png)](../scans/p0555/b008.png)

easy to construct a sequence of continuous functions which do converge to a continuous limit function, but not uniformly. We restrict our attention to

[![Original typesetting on page 530, passage 9](../scans/p0555/b009.png)](../scans/p0555/b009.png)

<img class="inline-scan" src="../scans/p0555/i026.png" alt="Original inline notation, page 530" width="19" height="30" style="width:0.262em;height:auto;vertical-align:0.290em"> Compare with the analogous definition at *uniform continuity.* <img class="inline-scan" src="../scans/p0555/i027.png" alt="Original inline notation, page 530" width="166" height="70" style="width:2.290em;height:auto;vertical-align:-0.262em"> where we can choose the same number <img class="inline-scan" src="../scans/p0555/i028.png" alt="Original inline notation, page 530" width="103" height="64" style="width:1.421em;height:auto;vertical-align:-0.152em"> independent of <img class="inline-scan" src="../scans/p0555/i029.png" alt="Original inline notation, page 530" width="54" height="37" style="width:0.745em;height:auto;vertical-align:-0.028em">

<a id="page-556"></a>

## Page 531

[Original page](../../scans/p0556.png)

the interval <img class="inline-scan" src="../scans/p0556/i001.png" alt="Original inline notation, page 531" width="340" height="64" style="width:4.387em;height:auto;vertical-align:-0.116em"> and make the following definitions for <img class="inline-scan" src="../scans/p0556/i002.png" alt="Original inline notation, page 531" width="217" height="64" style="width:2.800em;height:auto;vertical-align:-0.129em">

[![Original typesetting on page 531, passage 1](../scans/p0556/b001.png)](../scans/p0556/b001.png)

where to begin with we can choose any value for <img class="inline-scan" src="../scans/p0556/i003.png" alt="Original inline notation, page 531" width="55" height="47" style="width:0.710em;height:auto;vertical-align:-0.168em"> but must then keep this value of α fixed for all terms of the sequence. Graphically, our functions are represented by a roof-shaped figure made of two line segments lying over the interval 0 ≤ <i>x</i> ≤ 2/<i>n</i> of the <img class="inline-scan" src="../scans/reflow-inline/p0556/i005-2.png" alt="Original printed text, page 531" width="206" height="69" style="width:2.658em;height:auto;vertical-align:-0.181em"> whereas from <img class="inline-scan" src="../scans/reflow-inline/p0556/i006-2.png" alt="Original printed text, page 531" width="255" height="72" style="width:3.290em;height:auto;vertical-align:-0.194em"> onward the

[![Figure 7.5](../scans/reflow-figures/0556-002-01.png)](../scans/reflow-figures/0556-002-01.png)

**Figure 7.5** To illustrate nonuniform convergence.

graph is the <img class="inline-scan" src="../scans/reflow-bands/p0556/b003-0.png" alt="Printed notation, page 531" width="191" height="58" style="width:2.465em;height:auto;vertical-align:-0.043em"> itself <img class="inline-scan" src="../scans/reflow-bands/p0556/b003-1.png" alt="Printed notation, page 531" width="422" height="81" style="width:5.445em;height:auto;vertical-align:-0.327em">

If <img class="inline-scan" src="../scans/reflow-inline/p0556/i007-2.png" alt="Original inline notation, page 531" width="207" height="69" style="width:2.671em;height:auto;vertical-align:-0.168em"> the altitude of the highest point of the graph, which has in general the value <img class="inline-scan" src="../scans/reflow-inline/p0556/i008-1.png" alt="Original inline notation, page 531" width="149" height="72" style="width:1.923em;height:auto;vertical-align:-0.168em"> will <img class="inline-scan" src="../scans/reflow-inline/p0556/i008-3.png" alt="Original inline notation, page 531" width="141" height="72" style="width:1.819em;height:auto;vertical-align:-0.168em"> to zero as <img class="inline-scan" src="../scans/p0556/i009.png" alt="Original inline notation, page 531" width="36" height="38" style="width:0.465em;height:auto;vertical-align:-0.039em"> increases; the curves <img class="inline-scan" src="../scans/reflow-inline/p0556/i010-1.png" alt="Original inline notation, page 531" width="116" height="56" style="width:1.497em;height:auto;vertical-align:-0.026em"> then tend toward the <img class="inline-scan" src="../scans/p0556/i011.png" alt="Original inline notation, page 531" width="207" height="68" style="width:2.671em;height:auto;vertical-align:-0.168em"> and the functions <img class="inline-scan" src="../scans/p0556/i012.png" alt="Original inline notation, page 531" width="161" height="79" style="width:2.077em;height:auto;vertical-align:-0.310em"> will converge uniformly to the limit <img class="inline-scan" src="../scans/reflow-bands/p0556/b004-0.png" alt="Printed notation, page 531" width="595" height="82" style="width:7.677em;height:auto;vertical-align:-0.341em">

If <img class="inline-scan" src="../scans/reflow-inline/p0556/i013-2.png" alt="Original printed text, page 531" width="207" height="68" style="width:2.671em;height:auto;vertical-align:-0.168em"> the peak of the graph will have the height 1 for every value of <i>n</i>. If <img class="inline-scan" src="../scans/reflow-inline/p0556/i018-2.png" alt="Original inline notation, page 531" width="207" height="70" style="width:2.671em;height:auto;vertical-align:-0.142em"> the height of the peak will increase beyond all bounds as <i>n</i> increases.

However, no matter how <img class="inline-scan" src="../scans/p0556/i020.png" alt="Original inline notation, page 531" width="36" height="33" style="width:0.465em;height:auto;vertical-align:0.039em"> is chosen, the sequence <img class="inline-scan" src="../scans/reflow-inline/p0556/i021-1.png" alt="Original inline notation, page 531" width="488" height="80" style="width:6.297em;height:auto;vertical-align:-0.297em"> always tends to the limit function <img class="inline-scan" src="../scans/reflow-inline/p0556/i023-2.png" alt="Original printed text, page 531" width="312" height="79" style="width:4.026em;height:auto;vertical-align:-0.271em"> For, if <i>x</i> is positive, we have <img class="inline-scan" src="../scans/reflow-inline/p0556/i025-2.png" alt="Original printed text, page 531" width="270" height="72" style="width:3.484em;height:auto;vertical-align:-0.168em"> for all sufficiently large values of <img class="inline-scan" src="../scans/p0556/i026.png" alt="Original inline notation, page 531" width="36" height="38" style="width:0.465em;height:auto;vertical-align:-0.013em"> so that <img class="inline-scan" src="../scans/p0556/i027.png" alt="Original inline notation, page 531" width="39" height="34" style="width:0.503em;height:auto;vertical-align:0.052em"> is not under the roof-shaped part of the graph and <img class="inline-scan" src="../scans/reflow-inline/p0556/i028-1.png" alt="Original inline notation, page 531" width="341" height="79" style="width:4.400em;height:auto;vertical-align:-0.284em"> for <img class="inline-scan" src="../scans/reflow-inline/p0556/i028-3.png" alt="Original inline notation, page 531" width="195" height="79" style="width:2.516em;height:auto;vertical-align:-0.284em"> all the functional values <img class="inline-scan" src="../scans/reflow-inline/p0556/i029-1.png" alt="Original inline notation, page 531" width="160" height="80" style="width:2.064em;height:auto;vertical-align:-0.297em"> are

[![Original typesetting on page 531, passage 5](../scans/p0556/b005.png)](../scans/p0556/b005.png)

<img class="inline-scan" src="../scans/p0556/i030.png" alt="Original inline notation, page 531" width="162" height="79" style="width:2.090em;height:auto;vertical-align:-0.271em"> is less than <img class="inline-scan" src="../scans/p0556/i031.png" alt="Original inline notation, page 531" width="35" height="77" style="width:0.452em;height:auto;vertical-align:-0.206em"> *everywhere* in the interval.

<a id="page-557"></a>

## Page 532

[Original page](../../scans/p0557.png)

<img class="inline-scan" src="../../scans/p0557/i001.png" alt="Original inline notation, page 532" width="83" height="71" style="width:1.083em;height:auto;vertical-align:-0.209em"> Exactly similar behavior is exhibited by the sequence of functions

[![Original typesetting on page 532, passage 1](../../scans/p0557/b001.png)](../../scans/p0557/b001.png)

where, in contrast with the preceding case, each function of the sequence is represented by a single analytical expression. Here again the equation <math><munder><mi>lim</mi><mrow><mi>n</mi><mo>→</mo><mi>∞</mi></mrow></munder></math> *f*<sub>*n*</sub>(*x*) = 0 holds for every positive value of *x*, since as *n* increases the function <img class="inline-scan" src="../scans/reflow-inline/p0557/i002-2.png" alt="Original inline notation, page 532" width="136" height="58" style="width:1.774em;height:auto;vertical-align:-0.026em"> tends to zero to a higher order than any power of <img class="inline-scan" src="../../scans/p0557/i003.png" alt="Original inline notation, page 532" width="231" height="74" style="width:3.013em;height:auto;vertical-align:-0.170em">

[![Figure 7.6](../scans/reflow-figures/0557-002-01.png)](../scans/reflow-figures/0557-002-01.png)

**Figure 7.6** Nonuniform convergence of the sequence *f*<sub>*n*</sub>(*x*) = *n*²*x e*<sup>−*nx*</sup>.

Section <img class="inline-scan" src="../scans/reflow-bands/p0557/b003-0.png" alt="Printed notation, page 532" width="844" height="81" style="width:11.009em;height:auto;vertical-align:-0.318em"> we have <img class="inline-scan" src="../scans/reflow-bands/p0557/b003-1.png" alt="Printed notation, page 532" width="570" height="83" style="width:7.435em;height:auto;vertical-align:-0.305em"> and thus

[![Original typesetting, page 532](../scans/reflow-bands/p0557/b003-2.png)](../scans/reflow-bands/p0557/b003-2.png)

number. But here again the convergence to the limit function is not uniform. For at the point <img class="inline-scan" src="../scans/reflow-bands/p0557/b004-0.png" alt="Printed notation, page 532" width="669" height="82" style="width:8.726em;height:auto;vertical-align:-0.331em"> has its <img class="inline-scan" src="../scans/reflow-bands/p0557/b004-1.png" alt="Printed notation, page 532" width="350" height="69" style="width:4.565em;height:auto;vertical-align:-0.162em"> we have

[![Original typesetting, page 532](../scans/reflow-bands/p0557/b004-2.png)](../scans/reflow-bands/p0557/b004-2.png)

and we thus recognize that if <img class="inline-scan" src="../scans/reflow-bands/p0557/b004-3.png" alt="Printed notation, page 532" width="209" height="68" style="width:2.726em;height:auto;vertical-align:-0.200em"> the convergence is nonuniform, for every curve <img class="inline-scan" src="../../scans/p0557/i004.png" alt="Original inline notation, page 532" width="320" height="80" style="width:4.174em;height:auto;vertical-align:-0.300em"> no matter how large <img class="inline-scan" src="../../scans/p0557/i005.png" alt="Original inline notation, page 532" width="38" height="37" style="width:0.496em;height:auto;vertical-align:0.000em"> is chosen, will contain points (namely, the point <img class="inline-scan" src="../scans/reflow-bands/p0557/b005-0.png" alt="Printed notation, page 532" width="273" height="75" style="width:3.561em;height:auto;vertical-align:-0.227em"> which varies with <img class="inline-scan" src="../scans/reflow-bands/p0557/b005-1.png" alt="Printed notation, page 532" width="63" height="70" style="width:0.822em;height:auto;vertical-align:-0.175em"> at which <img class="inline-scan" src="../scans/reflow-bands/p0557/b005-2.png" alt="Printed notation, page 532" width="495" height="83" style="width:6.457em;height:auto;vertical-align:-0.292em">

[![Original typesetting, page 532](../scans/reflow-bands/p0557/b005-3.png)](../scans/reflow-bands/p0557/b005-3.png)

<img class="inline-scan" src="../scans/reflow-bands/p0557/b005-4.png" alt="Printed notation, page 532" width="97" height="72" style="width:1.265em;height:auto;vertical-align:-0.187em"> The concepts of uniform and nonuniform convergence may, of course, be extended to an infinite series. We say that a series

[![Original typesetting on page 532, passage 6](../../scans/p0557/b006.png)](../../scans/p0557/b006.png)

<a id="page-558"></a>

## Page 533

[Original page](../../scans/p0558.png)

is uniformly convergent, or not, according to the <img class="inline-scan" src="../scans/p0558/i001.png" alt="Original inline notation, page 533" width="284" height="58" style="width:3.704em;height:auto;vertical-align:0.000em"> of its partial sums <img class="inline-scan" src="../../scans/p0558/i002.png" alt="Original inline notation, page 533" width="180" height="81" style="width:2.348em;height:auto;vertical-align:-0.352em"> A very simple example of a nonuniformly convergent series is given by

[![Original equation](../scans/reflow-figures/0558-001-01.png)](../scans/reflow-figures/0558-001-01.png)

For *x* = 0 every partial sum *f*<sub>*n*</sub>(*x*) = *x*² + · · · + *x*²/(1 + *x*²)<sup>*n*−1</sup> has the value 0; therefore *f*(0) = 0. For *x* ≠ 0 the series is simply a geometric series with the positive ratio <img class="inline-scan" src="../../scans/p0558/i003.png" alt="Original inline notation, page 533" width="502" height="75" style="width:6.548em;height:auto;vertical-align:-0.222em"> we can therefore sum it by the elementary rules and thus obtain for every <img class="inline-scan" src="../scans/reflow-inline/p0558/i004-1.png" alt="Original inline notation, page 533" width="318" height="60" style="width:4.148em;height:auto;vertical-align:-0.052em"> sum

[![Figure 7.7](../scans/reflow-figures/0558-001-02.png)](../scans/reflow-figures/0558-001-02.png)

**Figure 7.7** Convergence to function with removable jump discontinuity.

[![Original typesetting on page 533, passage 2](../../scans/p0558/b002.png)](../../scans/p0558/b002.png)

The limit function <img class="inline-scan" src="../../scans/p0558/i005.png" alt="Original inline notation, page 533" width="139" height="79" style="width:1.813em;height:auto;vertical-align:-0.300em"> is thus given everywhere except at <img class="inline-scan" src="../../scans/p0558/i006.png" alt="Original inline notation, page 533" width="193" height="55" style="width:2.517em;height:auto;vertical-align:0.000em"> by the expression <img class="inline-scan" src="../scans/reflow-bands/p0558/b003-0.png" alt="Printed notation, page 533" width="495" height="85" style="width:6.457em;height:auto;vertical-align:-0.330em"> whereas <img class="inline-scan" src="../scans/reflow-bands/p0558/b003-1.png" alt="Printed notation, page 533" width="322" height="81" style="width:4.200em;height:auto;vertical-align:-0.330em"> it therefore has a removable

[![Original typesetting, page 533](../scans/reflow-bands/p0558/b003-2.png)](../scans/reflow-bands/p0558/b003-2.png)

Here again we have nonuniform convergence in every interval containing the origin. For the difference <img class="inline-scan" src="../scans/reflow-bands/p0558/b004-0.png" alt="Printed notation, page 533" width="666" height="81" style="width:8.687em;height:auto;vertical-align:-0.305em"> is always <img class="inline-scan" src="../scans/reflow-bands/p0558/b004-1.png" alt="Printed notation, page 533" width="418" height="71" style="width:5.452em;height:auto;vertical-align:-0.175em"> whereas it is given by the expression <img class="inline-scan" src="../scans/reflow-bands/p0558/b004-2.png" alt="Printed notation, page 533" width="696" height="77" style="width:9.078em;height:auto;vertical-align:-0.214em"> for all other values of <img class="inline-scan" src="../../scans/p0558/i007.png" alt="Original inline notation, page 533" width="56" height="51" style="width:0.730em;height:auto;vertical-align:-0.170em"> as the reader may verify for himself. If we require this expression to be less than, say <img class="inline-scan" src="../../scans/p0558/i009.png" alt="Original inline notation, page 533" width="54" height="78" style="width:0.704em;height:auto;vertical-align:-0.222em"> then for each fixed value of <img class="inline-scan" src="../../scans/p0558/i010.png" alt="Original inline notation, page 533" width="38" height="36" style="width:0.496em;height:auto;vertical-align:0.052em"> this can be attained by choosing <img class="inline-scan" src="../scans/reflow-inline/p0558/i011-2.png" alt="Original inline notation, page 533" width="36" height="77" style="width:0.470em;height:auto;vertical-align:-0.287em"> large enough. But we can find no value of <img class="inline-scan" src="../../scans/p0558/i012.png" alt="Original inline notation, page 533" width="45" height="37" style="width:0.587em;height:auto;vertical-align:0.000em"> sufficiently large to ensure that <img class="inline-scan" src="../../scans/p0558/i013.png" alt="Original inline notation, page 533" width="149" height="70" style="width:1.943em;height:auto;vertical-align:-0.183em"> is everywhere less than <img class="inline-scan" src="../../scans/p0558/i014.png" alt="Original inline notation, page 533" width="62" height="76" style="width:0.809em;height:auto;vertical-align:-0.209em"> for if we choose any value of <img class="inline-scan" src="../../scans/p0558/i015.png" alt="Original inline notation, page 533" width="53" height="50" style="width:0.691em;height:auto;vertical-align:-0.143em"> no matter how large, we can make <img class="inline-scan" src="../../scans/p0558/i016.png" alt="Original inline notation, page 533" width="148" height="70" style="width:1.930em;height:auto;vertical-align:-0.183em"> greater than <img class="inline-scan" src="../../scans/p0558/i017.png" alt="Original inline notation, page 533" width="28" height="78" style="width:0.365em;height:auto;vertical-align:-0.209em"> by taking <i>x</i> near enough to <img class="inline-scan" src="../../scans/p0558/i019.png" alt="Original inline notation, page 533" width="55" height="55" style="width:0.717em;height:auto;vertical-align:0.000em"> A uniform approximation to within <img class="inline-scan" src="../../scans/p0558/i020.png" alt="Original inline notation, page 533" width="32" height="78" style="width:0.417em;height:auto;vertical-align:-0.196em"> is therefore impossible. The matter becomes clear if we consider the <img class="inline-scan" src="../scans/reflow-bands/p0558/b005-0.png" alt="Printed notation, page 533" width="475" height="82" style="width:6.196em;height:auto;vertical-align:-0.318em"> curves <img class="inline-scan" src="../scans/reflow-bands/p0558/b005-1.png" alt="Printed notation, page 533" width="101" height="70" style="width:1.317em;height:auto;vertical-align:-0.162em"> Fig.

<img class="inline-scan" src="../scans/reflow-inline/p0558/i021-1.png" alt="Original printed text, page 533" width="139" height="68" style="width:1.813em;height:auto;vertical-align:-0.183em"> These curves, except near <img class="inline-scan" src="../scans/reflow-inline/p0558/i022-2.png" alt="Original printed text, page 533" width="211" height="78" style="width:2.752em;height:auto;vertical-align:-0.313em"> lie nearer and nearer to the parabola

<a id="page-559"></a>

## Page 534

[Original page](../../scans/p0559.png)

<img class="inline-scan" src="../scans/reflow-bands/p0559/b001-0.png" alt="Printed notation, page 534" width="554" height="76" style="width:6.648em;height:auto;vertical-align:-0.196em"> increases; near <img class="inline-scan" src="../scans/reflow-bands/p0559/b001-1.png" alt="Printed notation, page 534" width="213" height="69" style="width:2.556em;height:auto;vertical-align:-0.172em"> however, the curves send down a narrower and narrower extension to the origin, and as <img class="inline-scan" src="../../scans/p0559/i001.png" alt="Original inline notation, page 534" width="37" height="38" style="width:0.444em;height:auto;vertical-align:0.000em"> increases this extension draws in closer and closer to a certain straight line, a portion of the <img class="inline-scan" src="../scans/p0559/i002.png" alt="Original inline notation, page 534" width="209" height="67" style="width:2.508em;height:auto;vertical-align:-0.168em"> so that for the limiting curve we have the parabola plus a linear extension reaching vertically down to the origin.

As a further example of nonuniform convergence we mention the series

[![Original typesetting on page 534, passage 2](../../scans/p0559/b002.png)](../../scans/p0559/b002.png)

already considered in Example <img class="inline-scan" src="../scans/p0559/i003.png" alt="Original inline notation, page 534" width="364" height="79" style="width:4.368em;height:auto;vertical-align:-0.264em">

<img class="inline-scan" src="../scans/p0559/i004.png" alt="Original inline notation, page 534" width="157" height="61" style="width:1.847em;height:auto;vertical-align:-0.035em"> *Test of Uniform Convergence*

The preceding considerations show us that the uniform convergence of a sequence or series is a special property not possessed by all sequences and series. We now repeat the definition of uniform convergence as it applies to infinite series: the series

[![Original typesetting on page 534, passage 3](../../scans/p0559/b003.png)](../../scans/p0559/b003.png)

is uniformly convergent to a <img class="inline-scan" src="../../scans/p0559/i005.png" alt="Original inline notation, page 534" width="456" height="85" style="width:5.472em;height:auto;vertical-align:-0.276em"> in an interval <img class="inline-scan" src="../../scans/p0559/i006.png" alt="Original inline notation, page 534" width="209" height="87" style="width:2.508em;height:auto;vertical-align:-0.288em"> can be approximated to within a margin of approximation <img class="inline-scan" src="../scans/reflow-inline/p0559/i007-1.png" alt="Original inline notation, page 534" width="31" height="76" style="width:0.372em;height:auto;vertical-align:-0.192em"> (where <img class="inline-scan" src="../scans/reflow-inline/p0559/i007-3.png" alt="Original inline notation, page 534" width="31" height="76" style="width:0.372em;height:auto;vertical-align:-0.192em"> is an arbitrarily small positive number) by the sum of a fixed and sufficiently large number of terms <img class="inline-scan" src="../scans/reflow-bands/p0559/b004-0.png" alt="Printed notation, page 534" width="1041" height="87" style="width:12.492em;height:auto;vertical-align:-0.292em"> independent of <img class="inline-scan" src="../scans/reflow-bands/p0559/b004-1.png" alt="Printed notation, page 534" width="43" height="41" style="width:0.516em;height:auto;vertical-align:-0.004em"> in the interval.

We again have a test (Cauchy's test) for uniform convergence that does not require knowledge of the limit function <img class="inline-scan" src="../../scans/p0559/i008.png" alt="Original inline notation, page 534" width="179" height="86" style="width:2.148em;height:auto;vertical-align:-0.276em"> the series converges uniformly (or equivalently, the sequence of functions <img class="inline-scan" src="../../scans/p0559/i009.png" alt="Original inline notation, page 534" width="174" height="85" style="width:2.088em;height:auto;vertical-align:-0.264em"> converges uniformly) if and only if the difference <img class="inline-scan" src="../scans/reflow-bands/p0559/b005-0.png" alt="Printed notation, page 534" width="506" height="88" style="width:6.072em;height:auto;vertical-align:-0.304em"> can be made less than an arbitrary quantity <img class="inline-scan" src="../../scans/p0559/i010.png" alt="Original inline notation, page 534" width="32" height="35" style="width:0.384em;height:auto;vertical-align:0.000em"> everywhere in the interval by choosing <img class="inline-scan" src="../scans/reflow-inline/p0559/i011-2.png" alt="Original printed text, page 534" width="280" height="84" style="width:3.360em;height:auto;vertical-align:-0.288em"> larger than a number <i>N</i> independent of <i>x</i>. For, first, if the convergence is uniform, we can make <img class="inline-scan" src="../scans/reflow-inline/p0559/i016-2.png" alt="Original printed text, page 534" width="468" height="85" style="width:5.616em;height:auto;vertical-align:-0.288em"> and <img class="inline-scan" src="../scans/reflow-inline/p0559/i017-1.png" alt="Original printed text, page 534" width="484" height="87" style="width:5.808em;height:auto;vertical-align:-0.276em"> both less than <img class="inline-scan" src="../scans/reflow-inline/p0559/i018-2.png" alt="Original printed text, page 534" width="98" height="86" style="width:1.176em;height:auto;vertical-align:-0.264em"> by choosing <img class="inline-scan" src="../scans/reflow-inline/p0559/i019-2.png" alt="Original printed text, page 534" width="298" height="83" style="width:3.576em;height:auto;vertical-align:-0.264em"> greater than a number <img class="inline-scan" src="../scans/reflow-bands/p0559/b006-0.png" alt="Printed notation, page 534" width="678" height="87" style="width:8.136em;height:auto;vertical-align:-0.281em"> from which it follows that <img class="inline-scan" src="../scans/reflow-bands/p0559/b006-1.png" alt="Printed notation, page 534" width="589" height="86" style="width:7.068em;height:auto;vertical-align:-0.281em"> <img class="inline-scan" src="../scans/reflow-bands/p0559/b006-2.png" alt="Printed notation, page 534" width="63" height="57" style="width:0.756em;height:auto;vertical-align:-0.173em"> and secondly, if <img class="inline-scan" src="../scans/reflow-bands/p0559/b006-3.png" alt="Printed notation, page 534" width="675" height="86" style="width:8.100em;height:auto;vertical-align:-0.281em"> for all values of <img class="inline-scan" src="../scans/reflow-bands/p0559/b006-4.png" alt="Printed notation, page 534" width="41" height="40" style="width:0.492em;height:auto;vertical-align:0.019em"> whenever <img class="inline-scan" src="../scans/reflow-bands/p0559/b006-5.png" alt="Printed notation, page 534" width="42" height="42" style="width:0.504em;height:auto;vertical-align:-0.029em"> and <img class="inline-scan" src="../scans/reflow-bands/p0559/b006-6.png" alt="Printed notation, page 534" width="63" height="42" style="width:0.756em;height:auto;vertical-align:-0.005em"> are greater than <img class="inline-scan" src="../scans/reflow-bands/p0559/b006-7.png" alt="Printed notation, page 534" width="83" height="73" style="width:0.996em;height:auto;vertical-align:-0.173em"> then on choosing any fixed value of <img class="inline-scan" src="../scans/reflow-bands/p0559/b006-8.png" alt="Printed notation, page 534" width="241" height="68" style="width:2.892em;height:auto;vertical-align:-0.113em">

[![Original typesetting, page 534](../scans/reflow-bands/p0559/b006-9.png)](../scans/reflow-bands/p0559/b006-9.png)

for every value of <img class="inline-scan" src="../../scans/p0559/i021.png" alt="Original inline notation, page 534" width="60" height="61" style="width:0.720em;height:auto;vertical-align:-0.144em"> so that the convergence is uniform.

As we shall see it is just this condition of uniform convergence that makes infinite series and other limiting processes with functions into convenient and useful tools of analysis. Fortunately, in the limiting

<a id="page-560"></a>

## Page 535

[Original page](../../scans/p0560.png)

processes usually encountered <img class="inline-scan" src="../scans/reflow-inline/p0560/i003-1.png" alt="Original printed text, page 535" width="85" height="86" style="width:1.010em;height:auto;vertical-align:-0.273em"> analysis and its applications, <img class="inline-scan" src="../scans/reflow-inline/p0560/i004-2.png" alt="Original printed text, page 535" width="161" height="86" style="width:1.913em;height:auto;vertical-align:-0.285em"> uniform convergence occurs only at isolated exceptional points and will scarcely trouble us for the present.

Usually, the uniformity of convergence of a series is established by means of the following criterion (comparing the series with a majorant of constant terms):

[![Original typesetting on page 535, passage 1](../../scans/p0560/b001.png)](../../scans/p0560/b001.png)

*where the numbers* a <img class="inline-scan" src="../../scans/p0560/i005.png" alt="Original inline notation, page 535" width="24" height="28" style="width:0.280em;height:auto;vertical-align:-0.221em"> *are positive constants which form* <i>a</i> <i>convergent</i>

[![Original typesetting on page 535, passage 2](../../scans/p0560/b002.png)](../../scans/p0560/b002.png)

For we then have

[![Original typesetting on page 535, passage 3](../../scans/p0560/b003.png)](../../scans/p0560/b003.png)

necessary and sufficient condition for uniform convergence.

A first example is offered by the geometric series <img class="inline-scan" src="../scans/reflow-bands/p0560/b004-0.png" alt="Printed notation, page 535" width="628" height="77" style="width:7.473em;height:auto;vertical-align:-0.195em"> where <i>x</i> is restricted to the interval <img class="inline-scan" src="../../scans/p0560/i008.png" alt="Original inline notation, page 535" width="305" height="79" style="width:3.624em;height:auto;vertical-align:-0.285em"> being any positive number less than 1. The terms of the series are then numerically less than or equal to the terms of the convergent geometric series <img class="inline-scan" src="../../scans/p0560/i010.png" alt="Original inline notation, page 535" width="128" height="79" style="width:1.521em;height:auto;vertical-align:-0.285em">

A further example is given by the "trigonometric series"

[![Original typesetting on page 535, passage 5](../../scans/p0560/b005.png)](../../scans/p0560/b005.png)

provided that <img class="inline-scan" src="../scans/reflow-inline/p0560/i011-1.png" alt="Original inline notation, page 535" width="273" height="70" style="width:3.243em;height:auto;vertical-align:-0.166em"> where <img class="inline-scan" src="../scans/reflow-inline/p0560/i011-3.png" alt="Original inline notation, page 535" width="34" height="70" style="width:0.404em;height:auto;vertical-align:-0.166em"> is a positive constant independent of <i>n</i>. For then we have

[![Original typesetting on page 535, passage 6](../../scans/p0560/b006.png)](../../scans/p0560/b006.png)

Hence the uniform and absolute convergence of the trigonometric series

[![Original typesetting on page 535, passage 7](../../scans/p0560/b007.png)](../../scans/p0560/b007.png)

<img class="inline-scan" src="../../scans/p0560/i013.png" alt="Original inline notation, page 535" width="54" height="41" style="width:0.635em;height:auto;vertical-align:0.000em"> *Continuity of* <i>the Sum of</i> <i>a</i> *Uniformly Con-*

*vergent Series of Continuous Functions*

The significance of uniform convergence lies in the fact that a uniformly convergent series in many respects behaves exactly like the sum of a finite number of functions. Thus, for example, the sum of a

<a id="page-561"></a>

## Page 536

[Original page](../../scans/p0561.png)

finite number of continuous functions is itself continuous, and correspondingly we have the following theorem.

<img class="inline-scan" src="../scans/reflow-bands/p0561/b001-0.png" alt="Printed notation, page 536" width="562" height="86" style="width:7.025em;height:auto;vertical-align:-0.292em"> <em>series</em> <img class="inline-scan" src="../scans/reflow-bands/p0561/b001-1.png" alt="Printed notation, page 536" width="83" height="86" style="width:1.038em;height:auto;vertical-align:-0.279em"> <em>continuous terms converges uniformly</em> <img class="inline-scan" src="../scans/reflow-bands/p0561/b001-2.png" alt="Printed notation, page 536" width="176" height="60" style="width:2.200em;height:auto;vertical-align:-0.029em">

[![Original typesetting, page 536](../scans/reflow-bands/p0561/b001-3.png)](../scans/reflow-bands/p0561/b001-3.png)

<img class="inline-scan" src="../scans/reflow-inline/p0561/i001-1.png" alt="Original inline notation, page 536" width="234" height="85" style="width:2.726em;height:auto;vertical-align:-0.291em"> The <img class="inline-scan" src="../scans/reflow-inline/p0561/i001-3.png" alt="Original inline notation, page 536" width="268" height="85" style="width:3.122em;height:auto;vertical-align:-0.291em"> quite simple. We subdivide the series

[![Original typesetting, page 536](../scans/reflow-bands/p0561/b002-0.png)](../scans/reflow-bands/p0561/b002-0.png)

into the <img class="inline-scan" src="../scans/reflow-bands/p0561/b002-1.png" alt="Printed notation, page 536" width="118" height="65" style="width:1.375em;height:auto;vertical-align:-0.050em"> partial sum <img class="inline-scan" src="../scans/reflow-bands/p0561/b002-2.png" alt="Printed notation, page 536" width="177" height="87" style="width:2.062em;height:auto;vertical-align:-0.283em"> plus the remainder <img class="inline-scan" src="../scans/reflow-bands/p0561/b002-3.png" alt="Printed notation, page 536" width="210" height="83" style="width:2.447em;height:auto;vertical-align:-0.237em"> As usual, <img class="inline-scan" src="../scans/reflow-bands/p0561/b002-4.png" alt="Printed notation, page 536" width="1027" height="89" style="width:11.965em;height:auto;vertical-align:-0.295em"> If now any positive number <img class="inline-scan" src="../scans/reflow-bands/p0561/b002-5.png" alt="Printed notation, page 536" width="34" height="38" style="width:0.396em;height:auto;vertical-align:-0.015em"> is assigned, we can in virtue of the uniform convergence choose the number <i>n</i> so large that the remainder is less than <img class="inline-scan" src="../../scans/p0561/i003.png" alt="Original inline notation, page 536" width="101" height="82" style="width:1.177em;height:auto;vertical-align:-0.221em"> throughout the whole interval, and hence

[![Original typesetting on page 536, passage 3](../../scans/p0561/b003.png)](../../scans/p0561/b003.png)

for every pair of numbers <i>x</i> and <img class="inline-scan" src="../scans/reflow-inline/p0561/i004-3.png" alt="Original inline notation, page 536" width="207" height="70" style="width:2.412em;height:auto;vertical-align:-0.105em"> in the interval. The partial sum <img class="inline-scan" src="../../scans/p0561/i005.png" alt="Original inline notation, page 536" width="177" height="85" style="width:2.062em;height:auto;vertical-align:-0.280em"> consists of the sum of a finite number of continuous functions and is therefore continuous; for each point <img class="inline-scan" src="../../scans/p0561/i006.png" alt="Original inline notation, page 536" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em"> in the interval, therefore, we can choose a positive <img class="inline-scan" src="../../scans/p0561/i007.png" alt="Original inline notation, page 536" width="37" height="62" style="width:0.431em;height:auto;vertical-align:0.000em"> so small that

[![Original typesetting, page 536](../scans/reflow-bands/p0561/b004-0.png)](../scans/reflow-bands/p0561/b004-0.png)

provided <img class="inline-scan" src="../scans/reflow-bands/p0561/b004-1.png" alt="Printed notation, page 536" width="249" height="80" style="width:2.901em;height:auto;vertical-align:-0.190em"> and the points <img class="inline-scan" src="../scans/reflow-bands/p0561/b004-2.png" alt="Printed notation, page 536" width="427" height="71" style="width:4.975em;height:auto;vertical-align:-0.085em"> lie in the interval. It then follows that

[![Original typesetting on page 536, passage 5](../../scans/p0561/b005.png)](../../scans/p0561/b005.png)

which expresses the continuity of our function.

The importance of this theorem becomes clear when we recall that the sums of nonuniformly convergent series of continuous functions are not necessarily continuous from our previous examples. From the preceding theorem we may conclude: if the sum of a convergent series of continuous functions has a point of discontinuity, then in every neighborhood of this point the convergence is nonuniform. Hence every representation of discontinuous functions by series of continuous functions must be based on the use of <img class="inline-scan" src="../scans/reflow-bands/p0561/b006-0.png" alt="Printed notation, page 536" width="486" height="88" style="width:5.662em;height:auto;vertical-align:-0.296em"> convergent limiting processes.

<img class="inline-scan" src="../../scans/p0561/i008.png" alt="Original inline notation, page 536" width="60" height="62" style="width:0.706em;height:auto;vertical-align:-0.035em"> *Integration of Uniformly Convergent Series*

A sum of a finite number of continuous functions can be integrated "term by term"; that is, the integral of the sum obtained by integrating

<a id="page-562"></a>

## Page 537

[Original page](../../scans/p0562.png)

each term separately and adding the integrals. In a convergent infinite series of continuous functions the same procedure is permissible, provided that the series converges uniformly in the interval of integra-

[![Original typesetting, page 537](../scans/reflow-bands/p0562/b001-0.png)](../scans/reflow-bands/p0562/b001-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0562/b001-1.png" alt="Printed notation, page 537" width="285" height="52" style="width:3.353em;height:auto;vertical-align:-0.051em"> <em>numbers</em> <img class="inline-scan" src="../scans/reflow-bands/p0562/b001-2.png" alt="Printed notation, page 537" width="218" height="64" style="width:2.565em;height:auto;vertical-align:-0.039em"> <em>interval</em> <img class="inline-scan" src="../scans/reflow-bands/p0562/b001-3.png" alt="Printed notation, page 537" width="83" height="87" style="width:0.976em;height:auto;vertical-align:-0.298em"> <em>uniform convergence,</em> <img class="inline-scan" src="../scans/reflow-bands/p0562/b001-4.png" alt="Printed notation, page 537" width="104" height="64" style="width:1.224em;height:auto;vertical-align:-0.027em"> <em>series</em>

[![Original typesetting, page 537](../scans/reflow-bands/p0562/b001-5.png)](../scans/reflow-bands/p0562/b001-5.png)

To prove this we write as before

[![Original typesetting on page 537, passage 2](../../scans/p0562/b002.png)](../../scans/p0562/b002.png)

We have assumed that the separate terms of the series are continuous; hence by Section <img class="inline-scan" src="../../scans/p0562/i001.png" alt="Original inline notation, page 537" width="140" height="61" style="width:1.631em;height:auto;vertical-align:-0.035em"> the sum is also continuous and therefore integrable. Now if <img class="inline-scan" src="../scans/reflow-inline/p0562/i003-2.png" alt="Original printed text, page 537" width="31" height="83" style="width:0.361em;height:auto;vertical-align:-0.268em"> is any positive number, we can find a number <i>N</i> so large that for every <img class="inline-scan" src="../scans/reflow-bands/p0562/b003-0.png" alt="Printed notation, page 537" width="239" height="67" style="width:2.784em;height:auto;vertical-align:-0.074em"> the inequality <img class="inline-scan" src="../scans/reflow-bands/p0562/b003-1.png" alt="Printed notation, page 537" width="395" height="83" style="width:4.602em;height:auto;vertical-align:-0.214em"> holds for every value of <img class="inline-scan" src="../../scans/p0562/i006.png" alt="Original inline notation, page 537" width="40" height="39" style="width:0.466em;height:auto;vertical-align:0.000em"> in the interval. By the mean value theorem of the integral calculus we have

[![Original typesetting on page 537, passage 4](../../scans/p0562/b004.png)](../../scans/p0562/b004.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0562/i007-2.png" alt="Original inline notation, page 537" width="26" height="63" style="width:0.303em;height:auto;vertical-align:-0.035em"> is the length of the interval of integration. Since the integration of the finite sum <img class="inline-scan" src="../../scans/p0562/i008.png" alt="Original inline notation, page 537" width="174" height="85" style="width:2.027em;height:auto;vertical-align:-0.268em"> can be performed term by term, this gives us

[![Original typesetting on page 537, passage 5](../../scans/p0562/b005.png)](../../scans/p0562/b005.png)

But since <img class="inline-scan" src="../../scans/p0562/i009.png" alt="Original inline notation, page 537" width="60" height="61" style="width:0.699em;height:auto;vertical-align:-0.023em"> can be made as small as we please, this states that

[![Original typesetting on page 537, passage 6](../../scans/p0562/b006.png)](../../scans/p0562/b006.png)

which was to be proved.

[![Original typesetting on page 537, passage 7](../../scans/p0562/b007.png)](../../scans/p0562/b007.png)

<img class="inline-scan" src="../../scans/p0562/i010.png" alt="Original inline notation, page 537" width="20" height="29" style="width:0.279em;height:auto;vertical-align:0.279em"> Observe that in this theorem we must take *definite* integrals. Thus, for example,

[![Original typesetting on page 537, passage 8](../../scans/p0562/b008.png)](../../scans/p0562/b008.png)

<a id="page-563"></a>

## Page 538

[Original page](../../scans/p0563.png)

If, instead of infinite series, we wish to deal with sequences of functions, our result can be expressed in the following way:

<img class="inline-scan" src="../scans/reflow-bands/p0563/b001-0.png" alt="Printed notation, page 538" width="277" height="87" style="width:3.227em;height:auto;vertical-align:-0.273em"> <em>interval</em> <img class="inline-scan" src="../scans/reflow-bands/p0563/b001-1.png" alt="Printed notation, page 538" width="104" height="67" style="width:1.212em;height:auto;vertical-align:-0.051em"> <em>sequence</em> <img class="inline-scan" src="../scans/reflow-bands/p0563/b001-2.png" alt="Printed notation, page 538" width="414" height="87" style="width:4.823em;height:auto;vertical-align:-0.261em"> <em>flex),</em> <img class="inline-scan" src="../scans/reflow-bands/p0563/b001-3.png" alt="Printed notation, page 538" width="322" height="86" style="width:3.751em;height:auto;vertical-align:-0.273em"> <em>tends</em> <img class="inline-scan" src="../scans/reflow-bands/p0563/b001-4.png" alt="Printed notation, page 538" width="131" height="60" style="width:1.526em;height:auto;vertical-align:-0.028em"> <em>formly</em> <img class="inline-scan" src="../scans/reflow-bands/p0563/b001-5.png" alt="Printed notation, page 538" width="197" height="64" style="width:2.295em;height:auto;vertical-align:-0.050em"> <em>limit function</em> <img class="inline-scan" src="../scans/reflow-bands/p0563/b001-6.png" alt="Printed notation, page 538" width="174" height="89" style="width:2.027em;height:auto;vertical-align:-0.283em"> <em>then</em>

[![Original typesetting, page 538](../scans/reflow-bands/p0563/b001-7.png)](../scans/reflow-bands/p0563/b001-7.png)

*for every pair of numbers* <i>a</i> <i>and</i> <i>b</i> *lying in the interval;* in other words, <img class="inline-scan" src="../../scans/p0563/i003.png" alt="Original inline notation, page 538" width="88" height="42" style="width:1.025em;height:auto;vertical-align:-0.035em"> *can then interchange the order of the operations of integration and* *passing to the limit.*

This fact is not a triviality. From a naive point of view such as prevailed in the eighteenth century it is true that the interchangeability of the two processes is hardly to be doubted; but a glance at the examples in <img class="inline-scan" src="../../scans/p0563/i004.png" alt="Original inline notation, page 538" width="134" height="57" style="width:1.675em;height:auto;vertical-align:-0.025em"> shows us that in nonuniform convergence the preceding equation might not hold. We need only consider Example <img class="inline-scan" src="../../scans/p0563/i005.png" alt="Original inline notation, page 538" width="299" height="78" style="width:3.738em;height:auto;vertical-align:-0.288em"> in which the integral of the limit function is 0, whereas the integral of the function <img class="inline-scan" src="../../scans/p0563/i007.png" alt="Original inline notation, page 538" width="162" height="80" style="width:2.025em;height:auto;vertical-align:-0.300em"> over the interval <img class="inline-scan" src="../../scans/p0563/i008.png" alt="Original inline notation, page 538" width="371" height="69" style="width:4.638em;height:auto;vertical-align:-0.163em"> that is to say, the area of the triangle in Fig. <img class="inline-scan" src="../../scans/p0563/i009.png" alt="Original inline notation, page 538" width="114" height="66" style="width:1.425em;height:auto;vertical-align:-0.150em"> has the value

[![Original typesetting on page 538, passage 2](../../scans/p0563/b002.png)](../../scans/p0563/b002.png)

On the other hand, by considering values of <img class="inline-scan" src="../../scans/p0563/i010.png" alt="Original inline notation, page 538" width="37" height="32" style="width:0.463em;height:auto;vertical-align:0.050em"> such that <img class="inline-scan" src="../scans/reflow-inline/p0563/i011-1.png" alt="Original inline notation, page 538" width="363" height="69" style="width:4.538em;height:auto;vertical-align:-0.138em"> we

[![Original typesetting on page 538, passage 3](../../scans/p0563/b003.png)](../../scans/p0563/b003.png)

term between the limits 0 and 1, even though it does not converge uniformly. Thus, although uniformity of convergence is a *sufficient* condition for term- by-term integrability, it is by no means a *necessary* condition.

[![Original typesetting on page 538, passage 4](../../scans/p0563/b004.png)](../../scans/p0563/b004.png)

<img class="inline-scan" src="../../scans/p0563/i013.png" alt="Original inline notation, page 538" width="55" height="41" style="width:0.647em;height:auto;vertical-align:-0.024em"> *Differentiation of Infinite Series*

The behavior of uniformly convergent series or sequences with respect to differentiation is quite different from that with respect to

[![Original typesetting on page 538, passage 5](../../scans/p0563/b005.png)](../../scans/p0563/b005.png)

certainly converges uniformly to the limit function <img class="inline-scan" src="../../scans/p0563/i014.png" alt="Original inline notation, page 538" width="337" height="86" style="width:4.213em;height:auto;vertical-align:-0.263em"> but the

<a id="page-564"></a>

## Page 539

[Original page](../../scans/p0564.png)

[![Original typesetting on page 539, passage 1](../../scans/p0564/b001.png)](../../scans/p0564/b001.png)

to the derivative of the limit <img class="inline-scan" src="../../scans/p0564/i001.png" alt="Original inline notation, page 539" width="662" height="87" style="width:7.865em;height:auto;vertical-align:-0.273em"> as we see by considering <img class="inline-scan" src="../scans/reflow-inline/p0564/i002-1.png" alt="Original printed text, page 539" width="228" height="84" style="width:2.709em;height:auto;vertical-align:-0.297em"> <b>In</b> spite of the uniformity of the convergence, therefore, we cannot interchange the processes of differentiation and passage to the limit.

Corresponding statements of course hold for infinite series. For

[![Original typesetting on page 539, passage 2](../../scans/p0564/b002.png)](../../scans/p0564/b002.png)

is absolutely and uniformly convergent, for its terms are numerically not

[![Original typesetting on page 539, passage 3](../../scans/p0564/b003.png)](../../scans/p0564/b003.png)

If, however, we differentiate the series term by term, we obtain the series

[![Original typesetting, page 539](../scans/reflow-bands/p0564/b004-0.png)](../scans/reflow-bands/p0564/b004-0.png)

which plainly diverges at <img class="inline-scan" src="../../scans/p0564/i006.png" alt="Original inline notation, page 539" width="226" height="61" style="width:2.685em;height:auto;vertical-align:-0.024em">

The only useful criterion which assures us in special cases that term- by-term differentiation is permissible is given by the following theorem.

[![Original typesetting on page 539, passage 5](../../scans/p0564/b005.png)](../../scans/p0564/b005.png)

*by term, we obtain* <img class="inline-scan" src="../../scans/p0564/i007.png" alt="Original inline notation, page 539" width="40" height="40" style="width:0.490em;height:auto;vertical-align:-0.024em"> *uniformly convergent series of continuous terms*

[![Original typesetting on page 539, passage 6](../../scans/p0564/b006.png)](../../scans/p0564/b006.png)

This theorem therefore <img class="inline-scan" src="../../scans/p0564/i008.png" alt="Original inline notation, page 539" width="316" height="83" style="width:3.754em;height:auto;vertical-align:-0.273em"> requires that after differentiating the series term by term we must still investigate whether the result of the differentiation is a uniformly convergent series or not.

The proof of the theorem is almost trivial. For by the theorem in Section <img class="inline-scan" src="../scans/reflow-inline/p0564/i009-2.png" alt="Original inline notation, page 539" width="144" height="63" style="width:1.711em;height:auto;vertical-align:-0.012em"> we can integrate term by term the series obtained by differentiation. Recalling that <img class="inline-scan" src="../../scans/p0564/i010.png" alt="Original inline notation, page 539" width="501" height="87" style="width:5.952em;height:auto;vertical-align:-0.285em"> we obtain

[![Original typesetting on page 539, passage 7](../../scans/p0564/b007.png)](../../scans/p0564/b007.png)

This being true for every value of <img class="inline-scan" src="../../scans/p0564/i011.png" alt="Original inline notation, page 539" width="41" height="38" style="width:0.487em;height:auto;vertical-align:0.012em"> in the interval of uniform convergence, it follows that

[![Original typesetting on page 539, passage 8](../../scans/p0564/b008.png)](../../scans/p0564/b008.png)

which was to be proved.

<a id="page-565"></a>

## Page 540

[Original page](../../scans/p0565.png)

### 7.5 Power Series {#chapter-07-s5}

*Power series* occupy a most important position among infinite series. By a power series we mean a series of the type

[![Original typesetting on page 540, passage 1](../../scans/p0565/b001.png)](../../scans/p0565/b001.png)

("power series in <img class="inline-scan" src="../../scans/p0565/i001.png" alt="Original inline notation, page 540" width="133" height="78" style="width:1.628em;height:auto;vertical-align:-0.233em"> or more generally

[![Original typesetting on page 540, passage 2](../../scans/p0565/b002.png)](../../scans/p0565/b002.png)

In Chapter <img class="inline-scan" src="../../scans/p0565/i002.png" alt="Original inline notation, page 540" width="337" height="85" style="width:4.127em;height:auto;vertical-align:-0.294em"> we considered the approximate representation of functions by polynomials and were thus led to the expansion of functions in Taylor series, which are, in fact, power series. In this section we shall study power series in somewhat greater detail, and shall obtain the expansions of some of the most important functions in series more conveniently than before.

<img class="inline-scan" src="../../scans/p0565/i003.png" alt="Original inline notation, page 540" width="61" height="42" style="width:0.718em;height:auto;vertical-align:-0.047em"> *Convergence Properties of Power* <img class="inline-scan" src="../../scans/p0565/i004.png" alt="Original inline notation, page 540" width="564" height="62" style="width:6.635em;height:auto;vertical-align:-0.012em"> *of Convergence*

There are power series which converge for <img class="inline-scan" src="../../scans/p0565/i005.png" alt="Original inline notation, page 540" width="82" height="43" style="width:1.004em;height:auto;vertical-align:-0.024em"> value of <img class="inline-scan" src="../../scans/p0565/i006.png" alt="Original inline notation, page 540" width="42" height="40" style="width:0.514em;height:auto;vertical-align:0.037em"> except, of course, for <img class="inline-scan" src="../scans/reflow-inline/p0565/i007-2.png" alt="Original printed text, page 540" width="227" height="74" style="width:2.780em;height:auto;vertical-align:-0.184em"> as for example, the series

[![Original typesetting, page 540](../scans/reflow-bands/p0565/b003-0.png)](../scans/reflow-bands/p0565/b003-0.png)

For if <img class="inline-scan" src="../scans/reflow-bands/p0565/b003-1.png" alt="Printed notation, page 540" width="230" height="76" style="width:2.813em;height:auto;vertical-align:-0.213em"> we can find an integer <img class="inline-scan" src="../scans/reflow-bands/p0565/b003-2.png" alt="Printed notation, page 540" width="71" height="62" style="width:0.868em;height:auto;vertical-align:-0.029em"> such that <img class="inline-scan" src="../scans/reflow-bands/p0565/b003-3.png" alt="Printed notation, page 540" width="357" height="83" style="width:4.366em;height:auto;vertical-align:-0.225em"> Then all the terms <img class="inline-scan" src="../scans/reflow-bands/p0565/b003-4.png" alt="Printed notation, page 540" width="160" height="60" style="width:1.959em;height:auto;vertical-align:-0.078em"> for which <img class="inline-scan" src="../scans/reflow-bands/p0565/b003-5.png" alt="Printed notation, page 540" width="239" height="69" style="width:2.927em;height:auto;vertical-align:-0.140em"> will be greater than <img class="inline-scan" src="../scans/reflow-bands/p0565/b003-6.png" alt="Printed notation, page 540" width="25" height="62" style="width:0.306em;height:auto;vertical-align:-0.042em"> in absolute value, and, in fact, as <i>n</i> increases <img class="inline-scan" src="../scans/reflow-inline/p0565/i010-3.png" alt="Original inline notation, page 540" width="153" height="63" style="width:1.873em;height:auto;vertical-align:-0.049em"> will increase beyond all bounds, so that the series fails to converge.

On the other hand, there are series which converge for *every* value of <img class="inline-scan" src="../../scans/p0565/i011.png" alt="Original inline notation, page 540" width="70" height="56" style="width:0.857em;height:auto;vertical-align:-0.184em"> for example, the power series for the exponential function

[![Original typesetting on page 540, passage 4](../../scans/p0565/b004.png)](../../scans/p0565/b004.png)

whose convergence for every value of <img class="inline-scan" src="../../scans/p0565/i012.png" alt="Original inline notation, page 540" width="42" height="39" style="width:0.514em;height:auto;vertical-align:0.049em"> follows at once from the ratio test (criterion <img class="inline-scan" src="../scans/reflow-bands/p0565/b005-0.png" alt="Printed notation, page 540" width="937" height="87" style="width:11.473em;height:auto;vertical-align:-0.286em"> term divided by the <img class="inline-scan" src="../scans/reflow-bands/p0565/b005-1.png" alt="Printed notation, page 540" width="115" height="66" style="width:1.408em;height:auto;vertical-align:0.008em"> term gives <img class="inline-scan" src="../scans/reflow-bands/p0565/b005-2.png" alt="Printed notation, page 540" width="128" height="85" style="width:1.567em;height:auto;vertical-align:-0.286em"> and, whatever number <img class="inline-scan" src="../scans/reflow-bands/p0565/b005-3.png" alt="Printed notation, page 540" width="45" height="42" style="width:0.551em;height:auto;vertical-align:0.008em"> is chosen, this ratio tends to zero as <img class="inline-scan" src="../scans/reflow-bands/p0565/b005-4.png" alt="Printed notation, page 540" width="40" height="43" style="width:0.482em;height:auto;vertical-align:-0.052em"> increases.

<a id="page-566"></a>

## Page 541

[Original page](../../scans/p0566.png)

The behavior of power series with regard to convergence is expressed in the following fundamental theorem.

<img class="inline-scan" src="../scans/reflow-bands/p0566/b001-0.png" alt="Printed notation, page 541" width="131" height="86" style="width:1.588em;height:auto;vertical-align:-0.319em"> <em>power series</em> <img class="inline-scan" src="../scans/reflow-bands/p0566/b001-1.png" alt="Printed notation, page 541" width="134" height="60" style="width:1.624em;height:auto;vertical-align:-0.040em"> <em>converges</em> <img class="inline-scan" src="../scans/reflow-bands/p0566/b001-2.png" alt="Printed notation, page 541" width="188" height="86" style="width:2.279em;height:auto;vertical-align:-0.295em"> <em>value</em> <img class="inline-scan" src="../scans/reflow-bands/p0566/b001-3.png" alt="Printed notation, page 541" width="313" height="78" style="width:3.794em;height:auto;vertical-align:-0.174em"> <em>converges abso-</em> <img class="inline-scan" src="../scans/reflow-bands/p0566/b001-4.png" alt="Printed notation, page 541" width="310" height="86" style="width:3.758em;height:auto;vertical-align:-0.307em"> <em>every value</em> <img class="inline-scan" src="../scans/reflow-bands/p0566/b001-5.png" alt="Printed notation, page 541" width="44" height="41" style="width:0.533em;height:auto;vertical-align:0.020em"> <em>such that</em> <img class="inline-scan" src="../scans/reflow-bands/p0566/b001-6.png" alt="Printed notation, page 541" width="584" height="79" style="width:7.079em;height:auto;vertical-align:-0.198em"> <em>convergence</em> <img class="inline-scan" src="../scans/reflow-bands/p0566/b001-7.png" alt="Printed notation, page 541" width="55" height="59" style="width:0.667em;height:auto;vertical-align:-0.016em"> <em>uniform</em> <img class="inline-scan" src="../scans/reflow-bands/p0566/b001-8.png" alt="Printed notation, page 541" width="63" height="60" style="width:0.764em;height:auto;vertical-align:-0.040em"> <em>every</em> <img class="inline-scan" src="../scans/reflow-bands/p0566/b001-9.png" alt="Printed notation, page 541" width="568" height="80" style="width:6.885em;height:auto;vertical-align:-0.222em"> <em>where</em> <img class="inline-scan" src="../scans/reflow-bands/p0566/b001-10.png" alt="Printed notation, page 541" width="291" height="81" style="width:3.527em;height:auto;vertical-align:-0.271em"> <em>positive number less than</em> <img class="inline-scan" src="../scans/reflow-bands/p0566/b001-11.png" alt="Printed notation, page 541" width="101" height="80" style="width:1.224em;height:auto;vertical-align:-0.186em"> Here <img class="inline-scan" src="../scans/reflow-inline/p0566/i004-2.png" alt="Original inline notation, page 541" width="42" height="79" style="width:0.489em;height:auto;vertical-align:-0.233em"> may lie as near <img class="inline-scan" src="../scans/p0566/i005.png" alt="Original inline notation, page 541" width="74" height="76" style="width:0.862em;height:auto;vertical-align:-0.175em"> as we please.

[![Original typesetting on page 541, passage 2](../../scans/p0566/b002.png)](../../scans/p0566/b002.png)

zero as <img class="inline-scan" src="../scans/p0566/i006.png" alt="Original inline notation, page 541" width="40" height="41" style="width:0.466em;height:auto;vertical-align:-0.047em"> increases. From this follows the weaker statement that the terms all lie below a bound <img class="inline-scan" src="../scans/reflow-bands/p0566/b003-0.png" alt="Printed notation, page 541" width="86" height="61" style="width:1.002em;height:auto;vertical-align:-0.027em"> independent of'll, that is, <img class="inline-scan" src="../scans/reflow-bands/p0566/b003-1.png" alt="Printed notation, page 541" width="401" height="86" style="width:4.672em;height:auto;vertical-align:-0.272em"> If now <img class="inline-scan" src="../scans/reflow-bands/p0566/b003-2.png" alt="Printed notation, page 541" width="42" height="65" style="width:0.489em;height:auto;vertical-align:-0.307em"> is any number such that <img class="inline-scan" src="../scans/reflow-bands/p0566/b003-3.png" alt="Printed notation, page 541" width="390" height="85" style="width:4.544em;height:auto;vertical-align:-0.272em"> and if we restrict <img class="inline-scan" src="../scans/reflow-bands/p0566/b003-4.png" alt="Printed notation, page 541" width="44" height="40" style="width:0.513em;height:auto;vertical-align:0.031em"> to the

[![Original typesetting, page 541](../scans/reflow-bands/p0566/b003-5.png)](../scans/reflow-bands/p0566/b003-5.png)

than the terms of the convergent geometric series <img class="inline-scan" src="../../scans/p0566/i007.png" alt="Original inline notation, page 541" width="221" height="88" style="width:2.575em;height:auto;vertical-align:-0.280em"> Hence from the theorem on <img class="inline-scan" src="../scans/p0566/i008.png" alt="Original inline notation, page 541" width="224" height="83" style="width:2.610em;height:auto;vertical-align:-0.268em"> the absolute and uniform convergence of the series in the interval <img class="inline-scan" src="../scans/reflow-bands/p0566/b004-0.png" alt="Printed notation, page 541" width="651" height="88" style="width:7.584em;height:auto;vertical-align:-0.284em"> follows.

If a power series does not converge everywhere, that is, if there is a value <img class="inline-scan" src="../scans/reflow-inline/p0566/i009-2.png" alt="Original printed text, page 541" width="207" height="70" style="width:2.412em;height:auto;vertical-align:-0.117em"> for which it diverges, it must diverge for every value of <i>x</i> such that <img class="inline-scan" src="../../scans/p0566/i014.png" alt="Original inline notation, page 541" width="311" height="77" style="width:3.623em;height:auto;vertical-align:-0.186em"> For if it were convergent for such a value of <i>x</i>, by the theorem above it would have to converge for the numerically

[![Original typesetting on page 541, passage 5](../../scans/p0566/b005.png)](../../scans/p0566/b005.png)

From this we recognize that a power series which converges for at least one value of <img class="inline-scan" src="../../scans/p0566/i016.png" alt="Original inline notation, page 541" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.035em"> other than <img class="inline-scan" src="../../scans/p0566/i017.png" alt="Original inline notation, page 541" width="41" height="60" style="width:0.478em;height:auto;vertical-align:0.000em"> and which diverges for at least one value of <img class="inline-scan" src="../../scans/p0566/i018.png" alt="Original inline notation, page 541" width="40" height="39" style="width:0.466em;height:auto;vertical-align:0.012em"> has an *interval of convergence;* that is, a definite positive number <img class="inline-scan" src="../scans/reflow-bands/p0566/b006-0.png" alt="Printed notation, page 541" width="41" height="58" style="width:0.478em;height:auto;vertical-align:-0.248em"> exists such that for <img class="inline-scan" src="../scans/reflow-bands/p0566/b006-1.png" alt="Printed notation, page 541" width="253" height="81" style="width:2.948em;height:auto;vertical-align:-0.214em"> the series diverges and for <img class="inline-scan" src="../scans/reflow-bands/p0566/b006-2.png" alt="Printed notation, page 541" width="254" height="82" style="width:2.959em;height:auto;vertical-align:-0.260em"> the series converges. For <img class="inline-scan" src="../scans/reflow-bands/p0566/b006-3.png" alt="Printed notation, page 541" width="252" height="82" style="width:2.936em;height:auto;vertical-align:-0.237em"> no general statement can be made. Here <img class="inline-scan" src="../../scans/p0566/i019.png" alt="Original inline notation, page 541" width="41" height="56" style="width:0.478em;height:auto;vertical-align:-0.268em"> is just the *least upper bound* of the values <img class="inline-scan" src="../../scans/p0566/i020.png" alt="Original inline notation, page 541" width="43" height="38" style="width:0.501em;height:auto;vertical-align:0.035em"> for which the series converges (such a least upper bound exists by the theorem <img class="inline-scan" src="../scans/p0566/i021.png" alt="Original inline notation, page 541" width="321" height="82" style="width:3.740em;height:auto;vertical-align:-0.268em"> since the values <img class="inline-scan" src="../../scans/p0566/i022.png" alt="Original inline notation, page 541" width="40" height="39" style="width:0.466em;height:auto;vertical-align:0.035em"> for which the series converges form a bounded set). The limiting cases, those in which the series converges

[![Original typesetting on page 541, passage 7](../../scans/p0566/b007.png)](../../scans/p0566/b007.png)

<img class="inline-scan" src="../../scans/p0566/i024.png" alt="Original inline notation, page 541" width="22" height="30" style="width:0.307em;height:auto;vertical-align:0.293em"> It is possible to find this interval of convergence directly from the coefficients

[![Original typesetting on page 541, passage 8](../../scans/p0566/b008.png)](../../scans/p0566/b008.png)

For the general case, see Problem <img class="inline-scan" src="../../scans/p0566/i025.png" alt="Original inline notation, page 541" width="285" height="72" style="width:3.977em;height:auto;vertical-align:-0.279em">

<a id="page-567"></a>

## Page 542

[Original page](../../scans/p0567.png)

For example, for the geometric series <img class="inline-scan" src="../scans/p0567/i001.png" alt="Original inline notation, page 542" width="585" height="65" style="width:7.020em;height:auto;vertical-align:-0.084em"> we have <img class="inline-scan" src="../../scans/p0567/i002.png" alt="Original inline notation, page 542" width="213" height="72" style="width:2.556em;height:auto;vertical-align:-0.216em"> at the end points of the interval of convergence the series diverges. Similarly, for the series for the inverse tangent <img class="inline-scan" src="../../scans/p0567/i003.png" alt="Original inline notation, page 542" width="270" height="79" style="width:3.240em;height:auto;vertical-align:-0.288em">

[![Original typesetting on page 542, passage 1](../../scans/p0567/b001.png)](../../scans/p0567/b001.png)

we have <img class="inline-scan" src="../scans/reflow-inline/p0567/i004-2.png" alt="Original printed text, page 542" width="205" height="72" style="width:2.460em;height:auto;vertical-align:-0.192em"> and at both the end points <img class="inline-scan" src="../scans/reflow-inline/p0567/i006-2.png" alt="Original printed text, page 542" width="261" height="78" style="width:3.132em;height:auto;vertical-align:-0.264em"> of the interval of con- vergence the series converges, as we recognize at once from Leibnitz's test

[![Original typesetting on page 542, passage 2](../../scans/p0567/b002.png)](../../scans/p0567/b002.png)

From the uniform convergence we derive the important fact that within its interval of convergence (if such an interval exists) the power series represents a continuous function.

[![Original typesetting on page 542, passage 3](../../scans/p0567/b003.png)](../../scans/p0567/b003.png)

Because of the uniformity of convergence <img class="inline-scan" src="../../scans/p0567/i008.png" alt="Original inline notation, page 542" width="49" height="58" style="width:0.579em;height:auto;vertical-align:-0.035em"> *is always permissible to*

<i>integrate</i> <i>a</i> <i>power series</i>

[![Original typesetting on page 542, passage 4](../../scans/p0567/b004.png)](../../scans/p0567/b004.png)

*term by term* over any closed interval lying entirely within the interval of convergence. We thus obtain the function

[![Original typesetting on page 542, passage 5](../../scans/p0567/b005.png)](../../scans/p0567/b005.png)

<img class="inline-scan" src="../../scans/p0567/i010.png" alt="Original inline notation, page 542" width="104" height="58" style="width:1.224em;height:auto;vertical-align:-0.035em"> *may also differentiate* <img class="inline-scan" src="../../scans/p0567/i011.png" alt="Original inline notation, page 542" width="41" height="42" style="width:0.482em;height:auto;vertical-align:-0.012em"> *power series term by term within its* *interval of convergence, thus obtaining the equation*

[![Original typesetting on page 542, passage 6](../../scans/p0567/b006.png)](../../scans/p0567/b006.png)

In order to prove this statement we need only show that the series on the right converges uniformly if <img class="inline-scan" src="../../scans/p0567/i012.png" alt="Original inline notation, page 542" width="41" height="39" style="width:0.492em;height:auto;vertical-align:0.024em"> is restricted to an interval lying

[![Original typesetting, page 542](../scans/reflow-bands/p0567/b007-0.png)](../scans/reflow-bands/p0567/b007-0.png)

number such that <img class="inline-scan" src="../scans/reflow-bands/p0567/b007-1.png" alt="Printed notation, page 542" width="399" height="86" style="width:4.788em;height:auto;vertical-align:-0.269em"> if we restrict <img class="inline-scan" src="../scans/reflow-bands/p0567/b007-2.png" alt="Printed notation, page 542" width="43" height="41" style="width:0.516em;height:auto;vertical-align:0.007em"> to the <img class="inline-scan" src="../scans/reflow-bands/p0567/b007-3.png" alt="Printed notation, page 542" width="671" height="86" style="width:8.052em;height:auto;vertical-align:-0.245em">

<a id="page-568"></a>

## Page 543

[Original page](../../scans/p0568.png)

the terms of the infinite series <img class="inline-scan" src="../../scans/p0568/i001.png" alt="Original inline notation, page 543" width="134" height="80" style="width:1.592em;height:auto;vertical-align:-0.214em"> are not greater than those of

[![Original typesetting on page 543, passage 1](../../scans/p0568/b001.png)](../../scans/p0568/b001.png)

the series! <img class="inline-scan" src="../scans/p0568/i002.png" alt="Original inline notation, page 543" width="479" height="88" style="width:5.691em;height:auto;vertical-align:-0.309em"> and therefore less than those of the series

[![Original typesetting, page 543](../scans/reflow-bands/p0568/b002-0.png)](../scans/reflow-bands/p0568/b002-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0568/b002-1.png" alt="Printed notation, page 543" width="393" height="85" style="width:4.669em;height:auto;vertical-align:-0.326em"> it follows <img class="inline-scan" src="../scans/reflow-bands/p0568/b002-2.png" alt="Printed notation, page 543" width="509" height="81" style="width:6.048em;height:auto;vertical-align:-0.219em"> that this series converges. Hence the series obtained by differentiation converges uniformly, and by the theorem on <img class="inline-scan" src="../scans/p0568/i003.png" alt="Original inline notation, page 543" width="218" height="84" style="width:2.590em;height:auto;vertical-align:-0.297em"> represents the derivative <img class="inline-scan" src="../../scans/p0568/i004.png" alt="Original inline notation, page 543" width="173" height="87" style="width:2.055em;height:auto;vertical-align:-0.285em"> of the function <img class="inline-scan" src="../../scans/p0568/i005.png" alt="Original inline notation, page 543" width="172" height="87" style="width:2.044em;height:auto;vertical-align:-0.297em"> which proves our statement.

If we apply this result again to the power series

[![Original typesetting on page 543, passage 3](../../scans/p0568/b003.png)](../../scans/p0568/b003.png)

we find on differentiating term by term that

[![Original typesetting on page 543, passage 4](../../scans/p0568/b004.png)](../../scans/p0568/b004.png)

and, continuing the process, we arrive at the theorem: *Every function* *represented by* <img class="inline-scan" src="../../scans/p0568/i006.png" alt="Original inline notation, page 543" width="40" height="41" style="width:0.480em;height:auto;vertical-align:-0.024em"> *power series can be differentiated as often as we please* *within the interval of convergence, and the differentiation can be* <i>per-</i> *formed term by term.* <img class="inline-scan" src="../../scans/p0568/i008.png" alt="Original inline notation, page 543" width="23" height="36" style="width:0.276em;height:auto;vertical-align:0.312em">

<img class="inline-scan" src="../../scans/p0568/i009.png" alt="Original inline notation, page 543" width="54" height="42" style="width:0.648em;height:auto;vertical-align:-0.072em"> *Operations with Power Series*

<img class="inline-scan" src="../scans/reflow-bands/p0568/b005-0.png" alt="Printed notation, page 543" width="166" height="64" style="width:1.972em;height:auto;vertical-align:-0.075em"> preceding theorems on the behavior of power series are <img class="inline-scan" src="../scans/reflow-bands/p0568/b005-1.png" alt="Printed notation, page 543" width="123" height="64" style="width:1.461em;height:auto;vertical-align:-0.040em"> justification for operating in the same way with power series as with polynomials. It is obvious that two power series can be added or subtracted by adding or subtracting the corresponding coefficients (see <img class="inline-scan" src="../scans/p0568/i010.png" alt="Original inline notation, page 543" width="265" height="85" style="width:3.149em;height:auto;vertical-align:-0.333em"> It is also clear that a power series, like any other convergent series, can be multiplied by a constant factor by multiplying each term by that factor. On the other hand, the multiplication and division of two power series require somewhat more detailed study, for which we

[![Original typesetting on page 543, passage 6](../../scans/p0568/b006.png)](../../scans/p0568/b006.png)

<img class="inline-scan" src="../../scans/p0568/i015.png" alt="Original inline notation, page 543" width="21" height="29" style="width:0.296em;height:auto;vertical-align:0.254em"> As an explicit expression for the <img class="inline-scan" src="../../scans/p0568/i016.png" alt="Original inline notation, page 543" width="99" height="52" style="width:1.398em;height:auto;vertical-align:0.014em"> derivative we obtain

[![Original typesetting on page 543, passage 7](../../scans/p0568/b007.png)](../../scans/p0568/b007.png)

or in a slightly different form,

[![Original typesetting on page 543, passage 8](../../scans/p0568/b008.png)](../../scans/p0568/b008.png)

These two formulas are frequently useful.

<a id="page-569"></a>

## Page 544

[Original page](../../scans/p0569.png)

[![Original typesetting on page 544, passage 1](../../scans/p0569/b001.png)](../../scans/p0569/b001.png)

refer the reader to the Appendix <img class="inline-scan" src="../../scans/p0569/i001.png" alt="Original inline notation, page 544" width="298" height="84" style="width:3.649em;height:auto;vertical-align:-0.294em"> Here we merely mention without proof that two power series

[![Original typesetting on page 544, passage 2](../../scans/p0569/b002.png)](../../scans/p0569/b002.png)

can be multiplied together like polynomials. To be specific, we have the following theorems: *Throughout the common part of the intervals* *of convergence of these two series their product is given by the convergent*

[![Original typesetting on page 544, passage 3](../../scans/p0569/b003.png)](../../scans/p0569/b003.png)

<i>d</i>. <i>Uniqueness</i> <i>of Expansion</i>

In the theory of power series the following fact is of importance: if

[![Original typesetting on page 544, passage 4](../../scans/p0569/b004.png)](../../scans/p0569/b004.png)

series represent the same function <img class="inline-scan" src="../../scans/p0569/i004.png" alt="Original inline notation, page 544" width="171" height="88" style="width:2.094em;height:auto;vertical-align:-0.294em"> then they are identical, that is, the equation <img class="inline-scan" src="../scans/reflow-bands/p0569/b005-0.png" alt="Printed notation, page 544" width="281" height="81" style="width:3.441em;height:auto;vertical-align:-0.238em"> is true for every value of <img class="inline-scan" src="../scans/reflow-bands/p0569/b005-1.png" alt="Printed notation, page 544" width="60" height="43" style="width:0.735em;height:auto;vertical-align:-0.030em"> In other words:

[![Original typesetting, page 544](../scans/reflow-bands/p0569/b005-2.png)](../scans/reflow-bands/p0569/b005-2.png)

For the proof we need only notice that the difference <img class="inline-scan" src="../scans/p0569/i005.png" alt="Original inline notation, page 544" width="197" height="62" style="width:2.412em;height:auto;vertical-align:-0.012em"> two power

[![Original typesetting on page 544, passage 6](../../scans/p0569/b006.png)](../../scans/p0569/b006.png)

in the interval; that is, this last power series converges to the limit <img class="inline-scan" src="../../scans/p0569/i006.png" alt="Original inline notation, page 544" width="42" height="60" style="width:0.514em;height:auto;vertical-align:0.000em"> everywhere in the interval. For <img class="inline-scan" src="../../scans/p0569/i007.png" alt="Original inline notation, page 544" width="225" height="73" style="width:2.755em;height:auto;vertical-align:-0.159em"> in particular, the sum of the series must be 0; that is, <img class="inline-scan" src="../scans/reflow-inline/p0569/i009-2.png" alt="Original printed text, page 544" width="246" height="78" style="width:3.012em;height:auto;vertical-align:-0.208em"> so that <img class="inline-scan" src="../scans/reflow-inline/p0569/i010-2.png" alt="Original printed text, page 544" width="281" height="79" style="width:3.441em;height:auto;vertical-align:-0.208em"> We now differentiate

<a id="page-570"></a>

## Page 545

[Original page](../../scans/p0570.png)

[![Original typesetting, page 545](../scans/reflow-bands/p0570/b001-0.png)](../scans/reflow-bands/p0570/b001-0.png)

particular, we have <img class="inline-scan" src="../scans/reflow-bands/p0570/b001-1.png" alt="Printed notation, page 545" width="674" height="80" style="width:8.425em;height:auto;vertical-align:-0.229em"> Continuing this process of differentiating and then putting <img class="inline-scan" src="../../scans/p0570/i001.png" alt="Original inline notation, page 545" width="229" height="74" style="width:2.856em;height:auto;vertical-align:-0.175em"> we find successively that all the coefficients <img class="inline-scan" src="../scans/reflow-inline/p0570/i002-2.png" alt="Original inline notation, page 545" width="60" height="83" style="width:0.750em;height:auto;vertical-align:-0.275em"> are equal to zero, which proves the theorem.

In addition, we can draw the following conclusion from our discussion: if we take the <img class="inline-scan" src="../../scans/p0570/i003.png" alt="Original inline notation, page 545" width="107" height="63" style="width:1.330em;height:auto;vertical-align:-0.025em"> derivative of a series <img class="inline-scan" src="../../scans/p0570/i004.png" alt="Original inline notation, page 545" width="480" height="87" style="width:5.966em;height:auto;vertical-align:-0.286em"> and then put <img class="inline-scan" src="../scans/reflow-inline/p0570/i005-2.png" alt="Original inline notation, page 545" width="225" height="84" style="width:2.775em;height:auto;vertical-align:-0.284em"> we at once obtain

[![Original typesetting on page 545, passage 2](../../scans/p0570/b002.png)](../../scans/p0570/b002.png)

*Every power series which converges for points other than* <img class="inline-scan" src="../scans/reflow-inline/p0570/i006-1.png" alt="Original inline notation, page 545" width="208" height="63" style="width:2.600em;height:auto;vertical-align:0.000em"> <i>is the</i> *Taylor series of the function which it represents.*

The uniqueness of the expansion corresponds to the fact that the coefficients can be expressed in terms of the function itself.

[![Original typesetting on page 545, passage 3](../../scans/p0570/b003.png)](../../scans/p0570/b003.png)

For functions <img class="inline-scan" src="../../scans/p0570/i007.png" alt="Original inline notation, page 545" width="139" height="78" style="width:1.738em;height:auto;vertical-align:-0.275em"> which can be expressed by power series, the name "analytic functions" has been used since the importance of such functions was first recognized by Lagrange. Specifically, <img class="inline-scan" src="../../scans/p0570/i008.png" alt="Original inline notation, page 545" width="140" height="78" style="width:1.750em;height:auto;vertical-align:-0.275em"> is called *analytic* in the neighborhood of <img class="inline-scan" src="../../scans/p0570/i009.png" alt="Original inline notation, page 545" width="195" height="38" style="width:2.438em;height:auto;vertical-align:-0.025em"> if in this neighborhood an expansion of <img class="inline-scan" src="../scans/p0570/i010.png" alt="Original inline notation, page 545" width="313" height="80" style="width:3.913em;height:auto;vertical-align:-0.300em">

[![Original typesetting on page 545, passage 4](../../scans/p0570/b004.png)](../../scans/p0570/b004.png)

While functions which are not at all or not everywhere analytic do playa great role in analysis and applications (See Chapter <img class="inline-scan" src="../../scans/p0570/i011.png" alt="Original inline notation, page 545" width="79" height="68" style="width:0.988em;height:auto;vertical-align:-0.150em"> the analytic functions are particularly important, for they share with polynomials many simple

[![Original typesetting on page 545, passage 5](../../scans/p0570/b005.png)](../../scans/p0570/b005.png)

For example, an analytic function which does not vanish identically will have some nonvanishing derivative for <img class="inline-scan" src="../scans/reflow-inline/p0570/i013-2.png" alt="Original printed text, page 545" width="210" height="56" style="width:2.625em;height:auto;vertical-align:-0.025em"> Let <i>r</i> be the smallest number for which <img class="inline-scan" src="../scans/reflow-bands/p0570/b006-0.png" alt="Printed notation, page 545" width="396" height="80" style="width:4.950em;height:auto;vertical-align:-0.304em"> Then <img class="inline-scan" src="../scans/reflow-bands/p0570/b006-1.png" alt="Printed notation, page 545" width="54" height="81" style="width:0.675em;height:auto;vertical-align:-0.304em"> having a zero of order <img class="inline-scan" src="../scans/reflow-bands/p0570/b006-2.png" alt="Printed notation, page 545" width="31" height="39" style="width:0.388em;height:auto;vertical-align:-0.004em"> at a point <img class="inline-scan" src="../scans/reflow-bands/p0570/b006-3.png" alt="Printed notation, page 545" width="212" height="51" style="width:2.650em;height:auto;vertical-align:-0.142em"> can be represented as a product <img class="inline-scan" src="../scans/reflow-bands/p0570/b006-4.png" alt="Printed notation, page 545" width="670" height="81" style="width:8.375em;height:auto;vertical-align:-0.305em"> where <img class="inline-scan" src="../scans/reflow-bands/p0570/b006-5.png" alt="Printed notation, page 545" width="140" height="81" style="width:1.750em;height:auto;vertical-align:-0.305em"> is an

[![Original typesetting, page 545](../scans/reflow-bands/p0570/b006-6.png)](../scans/reflow-bands/p0570/b006-6.png)

Chapter <img class="inline-scan" src="../scans/reflow-bands/p0570/b006-7.png" alt="Printed notation, page 545" width="323" height="80" style="width:4.038em;height:auto;vertical-align:-0.280em"> Indeed, the possibility of factoring out the power <img class="inline-scan" src="../scans/reflow-bands/p0570/b006-8.png" alt="Printed notation, page 545" width="270" height="72" style="width:3.375em;height:auto;vertical-align:-0.143em"> follows immediately from the convergence of the respective power series.

Also, as is seen from the continuity of the convergent power series for <img class="inline-scan" src="../../scans/p0570/i015.png" alt="Original inline notation, page 545" width="157" height="79" style="width:1.963em;height:auto;vertical-align:-0.263em"> the factor <i>g</i>(<i>x</i>) cannot vanish in a suitably small neighborhood of <img class="inline-scan" src="../scans/reflow-inline/p0570/i019-2.png" alt="Original printed text, page 545" width="213" height="66" style="width:2.662em;height:auto;vertical-align:-0.100em"> or: <i>the zeros</i> <i>of f</i>(<i>x</i>) <i>are</i> <i>isolated</i> unless, of course, <i>f</i> vanishes identically.

Since the same is true of the function <img class="inline-scan" src="../../scans/p0570/i023.png" alt="Original inline notation, page 545" width="162" height="79" style="width:2.025em;height:auto;vertical-align:-0.300em"> it follows that in a finite interval an analytic function is piecewise monotone, that is, it cannot change its character of monotonicity infinitely often; thus the graph of <img class="inline-scan" src="../../scans/p0570/i024.png" alt="Original inline notation, page 545" width="282" height="80" style="width:3.525em;height:auto;vertical-align:-0.250em"> cannot have infinitely many intersections with a line <img class="inline-scan" src="../../scans/p0570/i025.png" alt="Original inline notation, page 545" width="128" height="50" style="width:1.600em;height:auto;vertical-align:-0.138em"> constant (or any straight line) in a finite interval.

<a id="page-571"></a>

## Page 546

[Original page](../../scans/p0571.png)

[![Original typesetting on page 546, passage 1](../../scans/p0571/b001.png)](../../scans/p0571/b001.png)

### 7.6 Expansion of Given Functions in Power Series. Method of Undetermined Coefficients. Examples {#chapter-07-s6}

Within its interval of convergence every power series represents a continuous function with continuous derivatives of all orders. We shall now discuss the converse problem of the expansion of a given function in a power series. In theory we can always do this by means of Taylor's theorem; in practice we often meet with difficulties in the actual calculation of the <img class="inline-scan" src="../scans/p0571/i001.png" alt="Original inline notation, page 546" width="114" height="61" style="width:1.354em;height:auto;vertical-align:-0.012em"> derivative and in the estimation of the remainder. But we can often reach our goal more simply by making use of the following device. We first write down tentatively <img class="inline-scan" src="../scans/p0571/i002.png" alt="Original inline notation, page 546" width="248" height="85" style="width:2.947em;height:auto;vertical-align:-0.261em">

[![Original typesetting on page 546, passage 2](../../scans/p0571/b002.png)](../../scans/p0571/b002.png)

some known property of the <img class="inline-scan" src="../../scans/p0571/i003.png" alt="Original inline notation, page 546" width="449" height="86" style="width:5.335em;height:auto;vertical-align:-0.285em"> we determine the coefficients, and then <img class="inline-scan" src="../scans/reflow-inline/p0571/i004-2.png" alt="Original printed text, page 546" width="198" height="90" style="width:2.353em;height:auto;vertical-align:-0.356em"> the convergence of the <img class="inline-scan" src="../scans/reflow-inline/p0571/i006-2.png" alt="Original printed text, page 546" width="231" height="82" style="width:2.745em;height:auto;vertical-align:-0.261em"> The series represents a function, and it only remains to prove that this function is identical <img class="inline-scan" src="../../scans/p0571/i008.png" alt="Original inline notation, page 546" width="321" height="85" style="width:3.814em;height:auto;vertical-align:-0.273em"> Because of the uniqueness of the expansion in power series we know that no other series than the one just found can be the <img class="inline-scan" src="../scans/reflow-inline/p0571/i013-2.png" alt="Original printed text, page 546" width="94" height="63" style="width:1.117em;height:auto;vertical-align:-0.012em"> quired expansion. Actually, we have earlier obtained the series for <img class="inline-scan" src="../scans/reflow-bands/p0571/b003-0.png" alt="Printed notation, page 546" width="862" height="88" style="width:10.242em;height:auto;vertical-align:-0.289em"> by a method related to the idea of this chapter. For we simply integrated term by term the series for the derivatives of these functions, which we knew to be geometric series. We shall

[![Original typesetting on page 546, passage 4](../scans/p0571/b004.png)](../scans/p0571/b004.png)

<i>a</i>. <i>The Exponential Function</i>

As we saw in Chapter 3, Section <img class="inline-scan" src="../scans/reflow-inline/p0571/i015-3.png" alt="Original inline notation, page 546" width="352" height="78" style="width:4.220em;height:auto;vertical-align:-0.276em"> the function <img class="inline-scan" src="../../scans/p0571/i016.png" alt="Original inline notation, page 546" width="217" height="67" style="width:2.602em;height:auto;vertical-align:-0.132em"> is completely characterized by the differential equation <img class="inline-scan" src="../../scans/p0571/i017.png" alt="Original inline notation, page 546" width="215" height="64" style="width:2.554em;height:auto;vertical-align:-0.154em"> and the initial condition <img class="inline-scan" src="../scans/reflow-inline/p0571/i018-2.png" alt="Original inline notation, page 546" width="184" height="69" style="width:2.186em;height:auto;vertical-align:-0.154em"> for <img class="inline-scan" src="../scans/reflow-inline/p0571/i018-4.png" alt="Original inline notation, page 546" width="212" height="69" style="width:2.519em;height:auto;vertical-align:-0.154em"> We can use these properties directly to find the power series for the exponential function. Our problem is to find a function <img class="inline-scan" src="../../scans/p0571/i019.png" alt="Original inline notation, page 546" width="142" height="81" style="width:1.687em;height:auto;vertical-align:-0.285em"> for which <img class="inline-scan" src="../scans/reflow-inline/p0571/i020-1.png" alt="Original inline notation, page 546" width="399" height="81" style="width:4.741em;height:auto;vertical-align:-0.285em"> and <img class="inline-scan" src="../scans/reflow-inline/p0571/i020-3.png" alt="Original inline notation, page 546" width="312" height="81" style="width:3.707em;height:auto;vertical-align:-0.285em"> If we write tentatively the series with undetermined coefficients

[![Original typesetting on page 546, passage 5](../../scans/p0571/b005.png)](../../scans/p0571/b005.png)

and differentiate it, we obtain

[![Original typesetting on page 546, passage 6](../../scans/p0571/b006.png)](../../scans/p0571/b006.png)

Since by hypothesis these two power series must be identical, we have the equation

[![Original typesetting on page 546, passage 7](../../scans/p0571/b007.png)](../../scans/p0571/b007.png)

<a id="page-572"></a>

## Page 547

[Original page](../../scans/p0572.png)

true for all values of <img class="inline-scan" src="../../scans/p0572/i001.png" alt="Original inline notation, page 547" width="214" height="73" style="width:2.732em;height:auto;vertical-align:-0.217em"> If we observe that because of the relation <img class="inline-scan" src="../scans/reflow-inline/p0572/i002-1.png" alt="Original printed text, page 547" width="288" height="79" style="width:3.676em;height:auto;vertical-align:-0.294em"> the coefficient <img class="inline-scan" src="../scans/reflow-inline/p0572/i003-2.png" alt="Original printed text, page 547" width="59" height="74" style="width:0.753em;height:auto;vertical-align:-0.230em"> must have the value 1, we can calculate all the coefficients successively, and obtain the power series

[![Original typesetting on page 547, passage 1](../../scans/p0572/b001.png)](../../scans/p0572/b001.png)

<img class="inline-scan" src="../scans/reflow-inline/p0572/i007-1.png" alt="Original printed text, page 547" width="105" height="77" style="width:1.341em;height:auto;vertical-align:-0.268em"> we easily see by the ratio test, this series converges for all values of <i>x</i> and therefore represents a function for which the relations <img class="inline-scan" src="../../scans/p0572/i012.png" alt="Original inline notation, page 547" width="429" height="82" style="width:5.477em;height:auto;vertical-align:-0.294em"> <img class="inline-scan" src="../../scans/p0572/i013.png" alt="Original inline notation, page 547" width="287" height="79" style="width:3.664em;height:auto;vertical-align:-0.281em"> are actually fulfilled. (Here we intentionally avoid making any use of what we have previously learned about the expansion of the exponential function.)

Since only the function <img class="inline-scan" src="../../scans/p0572/i014.png" alt="Original inline notation, page 547" width="63" height="54" style="width:0.804em;height:auto;vertical-align:-0.026em"> possesses these properties we readily deduce that the function <img class="inline-scan" src="../scans/reflow-bands/p0572/b003-0.png" alt="Printed notation, page 547" width="143" height="81" style="width:1.826em;height:auto;vertical-align:-0.323em"> is identical with <img class="inline-scan" src="../scans/reflow-bands/p0572/b003-1.png" alt="Printed notation, page 547" width="81" height="56" style="width:1.034em;height:auto;vertical-align:-0.068em">

[![Original typesetting, page 547](../scans/reflow-bands/p0572/b003-2.png)](../scans/reflow-bands/p0572/b003-2.png)

We can now return to the binomial series (Section <img class="inline-scan" src="../scans/reflow-inline/p0572/i015-1.png" alt="Original inline notation, page 547" width="447" height="79" style="width:5.707em;height:auto;vertical-align:-0.281em"> this time making use of the method of undetermined coefficients. We wish to expand the function <img class="inline-scan" src="../../scans/p0572/i016.png" alt="Original inline notation, page 547" width="527" height="80" style="width:6.728em;height:auto;vertical-align:-0.306em"> in a power series, and therefore write

[![Original typesetting, page 547](../scans/reflow-bands/p0572/b004-0.png)](../scans/reflow-bands/p0572/b004-0.png)

the coefficients <img class="inline-scan" src="../../scans/p0572/i017.png" alt="Original inline notation, page 547" width="59" height="56" style="width:0.753em;height:auto;vertical-align:-0.230em"> being undetermined. We now notice that our function obviously satisfies the relation

[![Original typesetting on page 547, passage 5](../../scans/p0572/b005.png)](../../scans/p0572/b005.png)

On the other hand, if we differentiate the series for <img class="inline-scan" src="../../scans/p0572/i018.png" alt="Original inline notation, page 547" width="140" height="79" style="width:1.787em;height:auto;vertical-align:-0.306em"> term by term and multiply by <img class="inline-scan" src="../../scans/p0572/i019.png" alt="Original inline notation, page 547" width="258" height="72" style="width:3.294em;height:auto;vertical-align:-0.179em"> we obtain

[![Original typesetting on page 547, passage 6](../../scans/p0572/b006.png)](../../scans/p0572/b006.png)

and since these two power series for <img class="inline-scan" src="../../scans/p0572/i020.png" alt="Original inline notation, page 547" width="392" height="80" style="width:5.004em;height:auto;vertical-align:-0.294em"> must be identical,

[![Original typesetting on page 547, passage 7](../../scans/p0572/b007.png)](../../scans/p0572/b007.png)

Now it is certain that <img class="inline-scan" src="../../scans/p0572/i021.png" alt="Original inline notation, page 547" width="228" height="72" style="width:2.911em;height:auto;vertical-align:-0.217em"> since our series must have the value 1 for <img class="inline-scan" src="../scans/reflow-inline/p0572/i022-3.png" alt="Original inline notation, page 547" width="212" height="70" style="width:2.706em;height:auto;vertical-align:-0.153em"> and so we obtain in succession the expressions

[![Original typesetting on page 547, passage 8](../../scans/p0572/b008.png)](../../scans/p0572/b008.png)

for the coefficients, and in general, as is easily established, we have

[![Original typesetting on page 547, passage 9](../../scans/p0572/b009.png)](../../scans/p0572/b009.png)

<a id="page-573"></a>

## Page 548

[Original page](../../scans/p0573.png)

[![Original typesetting on page 548, passage 1](../../scans/p0573/b001.png)](../../scans/p0573/b001.png)

we have yet to investigate the convergence of this series and to show that it actually represents <img class="inline-scan" src="../scans/reflow-bands/p0573/b002-0.png" alt="Printed notation, page 548" width="289" height="74" style="width:3.770em;height:auto;vertical-align:-0.200em">

By the ratio test we find that when <img class="inline-scan" src="../../scans/p0573/i001.png" alt="Original inline notation, page 548" width="36" height="32" style="width:0.470em;height:auto;vertical-align:0.052em"> is not a positive integer, the series converges if <img class="inline-scan" src="../../scans/p0573/i002.png" alt="Original inline notation, page 548" width="221" height="69" style="width:2.883em;height:auto;vertical-align:-0.143em"> and diverges if <img class="inline-scan" src="../../scans/p0573/i003.png" alt="Original inline notation, page 548" width="254" height="69" style="width:3.313em;height:auto;vertical-align:-0.143em"> for then the ratio of the <img class="inline-scan" src="../../scans/p0573/i004.png" alt="Original inline notation, page 548" width="306" height="70" style="width:3.991em;height:auto;vertical-align:-0.183em">

[![Original typesetting on page 548, passage 3](../../scans/p0573/b003.png)](../../scans/p0573/b003.png)

tends to <img class="inline-scan" src="../scans/p0573/i005.png" alt="Original inline notation, page 548" width="231" height="69" style="width:3.013em;height:auto;vertical-align:-0.157em"> increases beyond all <img class="inline-scan" src="../scans/p0573/i006.png" alt="Original inline notation, page 548" width="281" height="62" style="width:3.665em;height:auto;vertical-align:-0.013em"> Hence, if <img class="inline-scan" src="../../scans/p0573/i007.png" alt="Original inline notation, page 548" width="163" height="69" style="width:2.126em;height:auto;vertical-align:-0.170em"> lour series represents a <img class="inline-scan" src="../scans/reflow-bands/p0573/b004-0.png" alt="Printed notation, page 548" width="421" height="81" style="width:5.491em;height:auto;vertical-align:-0.318em"> which satisfies the condition <img class="inline-scan" src="../scans/reflow-bands/p0573/b004-1.png" alt="Printed notation, page 548" width="693" height="82" style="width:9.039em;height:auto;vertical-align:-0.344em"> as follows from the method <img class="inline-scan" src="../scans/p0573/i008.png" alt="Original inline notation, page 548" width="348" height="79" style="width:4.539em;height:auto;vertical-align:-0.300em"> the coefficients. Moreover, <i>f</i>(0) = 1. Together, these two conditions ensure that the <img class="inline-scan" src="../../scans/p0573/i010.png" alt="Original inline notation, page 548" width="419" height="79" style="width:5.465em;height:auto;vertical-align:-0.313em"> is identical with <img class="inline-scan" src="../scans/reflow-inline/p0573/i011-1.png" alt="Original printed text, page 548" width="288" height="71" style="width:3.686em;height:auto;vertical-align:-0.179em"> For on putting

[![Original typesetting on page 548, passage 5](../../scans/p0573/b005.png)](../../scans/p0573/b005.png)

we find that

[![Original typesetting on page 548, passage 6](../../scans/p0573/b006.png)](../../scans/p0573/b006.png)

<img class="inline-scan" src="../scans/reflow-inline/p0573/i013-1.png" alt="Original printed text, page 548" width="130" height="71" style="width:1.696em;height:auto;vertical-align:-0.157em"> is therefore a constant, and, in fact, is always equal to 1, since <img class="inline-scan" src="../scans/reflow-inline/p0573/i016-4.png" alt="Original printed text, page 548" width="300" height="71" style="width:3.913em;height:auto;vertical-align:-0.170em"> We have therefore proved that for <img class="inline-scan" src="../../scans/p0573/i017.png" alt="Original inline notation, page 548" width="220" height="68" style="width:2.870em;height:auto;vertical-align:-0.170em">

[![Original typesetting on page 548, passage 7](../../scans/p0573/b007.png)](../../scans/p0573/b007.png)

which is the binomial series.

Here we note the following special cases of the binomial series; the geometric series

[![Original typesetting on page 548, passage 8](../../scans/p0573/b008.png)](../../scans/p0573/b008.png)

the series

[![Original typesetting on page 548, passage 9](../../scans/p0573/b009.png)](../../scans/p0573/b009.png)

<img class="inline-scan" src="../../scans/p0573/i018.png" alt="Original inline notation, page 548" width="21" height="30" style="width:0.274em;height:auto;vertical-align:0.261em"> Here we state, without proof, the exact conditions under which this series converges. If the index <img class="inline-scan" src="../../scans/p0573/i019.png" alt="Original inline notation, page 548" width="36" height="33" style="width:0.470em;height:auto;vertical-align:-0.026em"> is an integer <img class="inline-scan" src="../../scans/p0573/i020.png" alt="Original inline notation, page 548" width="111" height="62" style="width:1.448em;height:auto;vertical-align:-0.143em"> the series terminates and is therefore valid for all values of <img class="inline-scan" src="../../scans/p0573/i021.png" alt="Original inline notation, page 548" width="36" height="32" style="width:0.470em;height:auto;vertical-align:0.013em"> (becoming the ordinary binomial theorem). For all other values of <img class="inline-scan" src="../scans/reflow-inline/p0573/i022-1.png" alt="Original inline notation, page 548" width="36" height="52" style="width:0.469em;height:auto;vertical-align:-0.026em"> the series is absolutely convergent for <img class="inline-scan" src="../scans/reflow-bands/p0573/b010-0.png" alt="Printed notation, page 548" width="205" height="71" style="width:2.674em;height:auto;vertical-align:-0.175em"> and divergent for <img class="inline-scan" src="../scans/reflow-bands/p0573/b010-1.png" alt="Printed notation, page 548" width="655" height="71" style="width:8.543em;height:auto;vertical-align:-0.162em"> the series converges absolutely if <img class="inline-scan" src="../scans/reflow-bands/p0573/b010-2.png" alt="Printed notation, page 548" width="197" height="64" style="width:2.570em;height:auto;vertical-align:-0.135em"> converges conditionally if <img class="inline-scan" src="../scans/reflow-bands/p0573/b010-3.png" alt="Printed notation, page 548" width="394" height="63" style="width:5.139em;height:auto;vertical-align:-0.109em"> and diverges if <img class="inline-scan" src="../scans/p0573/i023.png" alt="Original inline notation, page 548" width="263" height="61" style="width:3.430em;height:auto;vertical-align:-0.130em"> Finally, at <img class="inline-scan" src="../scans/p0573/i024.png" alt="Original inline notation, page 548" width="237" height="51" style="width:3.091em;height:auto;vertical-align:0.013em"> the series is absolutely convergent if <img class="inline-scan" src="../scans/p0573/i025.png" alt="Original inline notation, page 548" width="195" height="63" style="width:2.543em;height:auto;vertical-align:-0.117em"> divergent if <img class="inline-scan" src="../scans/reflow-bands/p0573/b011-0.png" alt="Printed notation, page 548" width="194" height="59" style="width:2.530em;height:auto;vertical-align:-0.070em">

<a id="page-574"></a>

## Page 549

[Original page](../../scans/p0574.png)

which may also be obtained from the geometric series by differentiation; and the series

[![Original typesetting on page 549, passage 1](../../scans/p0574/b001.png)](../../scans/p0574/b001.png)

the first two or three terms of which form useful approximations.

[![Original typesetting on page 549, passage 2](../../scans/p0574/b002.png)](../../scans/p0574/b002.png)

<i>c</i>. <i>The Series</i> <i>for</i> <img class="inline-scan" src="../scans/reflow-inline/p0574/i002-2.png" alt="Original printed text, page 549" width="306" height="78" style="width:3.600em;height:auto;vertical-align:-0.224em">

This series can be obtained very easily by expanding the expression <img class="inline-scan" src="../scans/reflow-inline/p0574/i003-1.png" alt="Original printed text, page 549" width="389" height="100" style="width:4.862em;height:auto;vertical-align:-0.288em"> according to the binomial series,

[![Original typesetting on page 549, passage 3](../../scans/p0574/b003.png)](../../scans/p0574/b003.png)

This series converges if <img class="inline-scan" src="../../scans/p0574/i005.png" alt="Original inline notation, page 549" width="234" height="69" style="width:2.925em;height:auto;vertical-align:-0.150em"> and so converges uniformly if <img class="inline-scan" src="../../scans/p0574/i006.png" alt="Original inline notation, page 549" width="385" height="81" style="width:4.813em;height:auto;vertical-align:-0.275em"> On integrating term by term between 0 and <i>x</i>, we obtain

[![Original typesetting on page 549, passage 4](../../scans/p0574/b004.png)](../../scans/p0574/b004.png)

by the ratio test we find that this converges if <img class="inline-scan" src="../../scans/p0574/i008.png" alt="Original inline notation, page 549" width="245" height="70" style="width:3.063em;height:auto;vertical-align:-0.175em"> and diverges if <img class="inline-scan" src="../../scans/p0574/i009.png" alt="Original inline notation, page 549" width="245" height="70" style="width:3.063em;height:auto;vertical-align:-0.163em">

The deduction of this series from Taylor's theorem would be decidedly less convenient, owing to the difficulty of estimating the remainder.

<img class="inline-scan" src="../scans/reflow-bands/p0574/b005-0.png" alt="Printed notation, page 549" width="237" height="64" style="width:2.788em;height:auto;vertical-align:-0.028em"> <em>Series</em> <img class="inline-scan" src="../scans/reflow-bands/p0574/b005-1.png" alt="Printed notation, page 549" width="1284" height="113" style="width:15.106em;height:auto;vertical-align:-0.275em">

We obtain this expansion by a similar method. Using the binomial theorem we write down the series for the derivative of <img class="inline-scan" src="../../scans/p0574/i010.png" alt="Original inline notation, page 549" width="297" height="69" style="width:3.713em;height:auto;vertical-align:-0.175em">

[![Original typesetting on page 549, passage 6](../../scans/p0574/b006.png)](../../scans/p0574/b006.png)

and then integrate term by term. We thus obtain the expansion

[![Original typesetting on page 549, passage 7](../../scans/p0574/b007.png)](../../scans/p0574/b007.png)

whose interval of convergence is <img class="inline-scan" src="../../scans/p0574/i011.png" alt="Original inline notation, page 549" width="410" height="60" style="width:5.125em;height:auto;vertical-align:-0.063em">

<a id="page-575"></a>

## Page 550

[Original page](../../scans/p0575.png)

<img class="inline-scan" src="../../scans/p0575/i001.png" alt="Original inline notation, page 550" width="54" height="41" style="width:0.648em;height:auto;vertical-align:-0.012em"> *Example of Multiplication of Series*

The expansion of the function

[![Original typesetting on page 550, passage 1](../../scans/p0575/b001.png)](../../scans/p0575/b001.png)

is a simple example of the application of the rule for the multiplication of power series. We have only to multiply the logarithmic series

[![Original typesetting on page 550, passage 2](../../scans/p0575/b002.png)](../../scans/p0575/b002.png)

by the geometric series

[![Original typesetting on page 550, passage 3](../../scans/p0575/b003.png)](../../scans/p0575/b003.png)

as the reader may verify for himself, we obtain the remarkable expansion

[![Original typesetting on page 550, passage 4](../../scans/p0575/b004.png)](../../scans/p0575/b004.png)

<img class="inline-scan" src="../../scans/p0575/i002.png" alt="Original inline notation, page 550" width="62" height="76" style="width:0.744em;height:auto;vertical-align:-0.168em"> *Example of* <img class="inline-scan" src="../../scans/p0575/i003.png" alt="Original inline notation, page 550" width="499" height="76" style="width:5.988em;height:auto;vertical-align:-0.204em"> *Integration (Elliptic Integral)*

In previous applications <img class="inline-scan" src="../../scans/p0575/i004.png" alt="Original inline notation, page 550" width="386" height="78" style="width:4.981em;height:auto;vertical-align:-0.284em"> we have met with the elliptic integral

[![Original typesetting on page 550, passage 5](../../scans/p0575/b005.png)](../../scans/p0575/b005.png)

<img class="inline-scan" src="../../scans/p0575/i005.png" alt="Original inline notation, page 550" width="121" height="68" style="width:1.561em;height:auto;vertical-align:-0.168em"> period of oscillation of a <img class="inline-scan" src="../scans/p0575/i006.png" alt="Original inline notation, page 550" width="368" height="79" style="width:4.748em;height:auto;vertical-align:-0.335em"> In order to evaluate the integral we can first expand the integrand by the binomial theorem, thus obtaining

[![Original typesetting on page 550, passage 6](../../scans/p0575/b006.png)](../../scans/p0575/b006.png)

Since <img class="inline-scan" src="../scans/reflow-inline/p0575/i007-2.png" alt="Original inline notation, page 550" width="272" height="73" style="width:3.510em;height:auto;vertical-align:-0.168em"> is never greater than <img class="inline-scan" src="../../scans/p0575/i008.png" alt="Original inline notation, page 550" width="67" height="61" style="width:0.865em;height:auto;vertical-align:-0.013em"> this series converges uniformly for all values of <img class="inline-scan" src="../../scans/p0575/i009.png" alt="Original inline notation, page 550" width="57" height="67" style="width:0.735em;height:auto;vertical-align:-0.168em"> and we may integrate term by term:

[![Original typesetting on page 550, passage 7](../../scans/p0575/b007.png)](../../scans/p0575/b007.png)

<a id="page-576"></a>

## Page 551

[Original page](../../scans/p0576.png)

The integrals occurring here have already been calculated <img class="inline-scan" src="../../scans/p0576/i001.png" alt="Original inline notation, page 551" width="440" height="81" style="width:5.228em;height:auto;vertical-align:-0.285em"> <img class="inline-scan" src="../../scans/p0576/i002.png" alt="Original inline notation, page 551" width="244" height="78" style="width:2.910em;height:auto;vertical-align:-0.286em"> If we substitute their values, we have

[![Original typesetting on page 551, passage 1](../../scans/p0576/b001.png)](../../scans/p0576/b001.png)

### 7.7 Power Series with Complex Terms {#chapter-07-s7}

<img class="inline-scan" src="../../scans/p0576/i003.png" alt="Original inline notation, page 551" width="59" height="42" style="width:0.694em;height:auto;vertical-align:-0.047em"> *Introduction of Complex Terms into Power Series.* *Complex Representations of the Trigonometric Functions*

The similarity between certain power series representing functions which are apparently unrelated led Euler to a purely formal connection between them by giving complex values, in particular, pure imaginary values, to the variable <img class="inline-scan" src="../../scans/p0576/i004.png" alt="Original inline notation, page 551" width="60" height="42" style="width:0.713em;height:auto;vertical-align:-0.036em"> We shall first describe Euler's formal, but most striking and fruitful discovery, unhindered by questions of rigor. We

[![Original typesetting on page 551, passage 2](../scans/p0576/b002.png)](../scans/p0576/b002.png)

The first relation of this sort is obtained if we replace the quantity <img class="inline-scan" src="../../scans/p0576/i005.png" alt="Original inline notation, page 551" width="42" height="39" style="width:0.499em;height:auto;vertical-align:0.036em"> in the series for <img class="inline-scan" src="../../scans/p0576/i006.png" alt="Original inline notation, page 551" width="66" height="54" style="width:0.784em;height:auto;vertical-align:0.000em"> by a pure imaginary <img class="inline-scan" src="../scans/reflow-inline/p0576/i007-1.png" alt="Original inline notation, page 551" width="89" height="85" style="width:1.057em;height:auto;vertical-align:-0.226em"> where <img class="inline-scan" src="../scans/reflow-inline/p0576/i007-3.png" alt="Original inline notation, page 551" width="48" height="85" style="width:0.570em;height:auto;vertical-align:-0.226em"> is a real number. If we recall the fundamental equation for the imaginary unit <img class="inline-scan" src="../../scans/p0576/i008.png" alt="Original inline notation, page 551" width="40" height="70" style="width:0.475em;height:auto;vertical-align:-0.154em"> that is, <img class="inline-scan" src="../scans/reflow-bands/p0576/b003-0.png" alt="Printed notation, page 551" width="322" height="76" style="width:3.826em;height:auto;vertical-align:-0.171em"> from which <img class="inline-scan" src="../scans/reflow-bands/p0576/b003-1.png" alt="Printed notation, page 551" width="993" height="77" style="width:11.798em;height:auto;vertical-align:-0.183em"> follows, then on separating the real and the imaginary terms of the series, we obtain

[![Original typesetting on page 551, passage 4](../../scans/p0576/b004.png)](../../scans/p0576/b004.png)

or in another form,

[![Original typesetting on page 551, passage 5](../../scans/p0576/b005.png)](../../scans/p0576/b005.png)

This is the well-known and important "Euler formula," a landmark in analysis; as yet it is purely <img class="inline-scan" src="../scans/p0576/i009.png" alt="Original inline notation, page 551" width="282" height="64" style="width:3.351em;height:auto;vertical-align:-0.024em"> It is consistent with <img class="inline-scan" src="../scans/p0576/i010.png" alt="Original inline notation, page 551" width="436" height="62" style="width:5.180em;height:auto;vertical-align:0.012em"> theorem <img class="inline-scan" src="../scans/reflow-bands/p0576/b006-0.png" alt="Printed notation, page 551" width="292" height="86" style="width:3.469em;height:auto;vertical-align:-0.290em"> which is expressed by the equation

[![Original typesetting, page 551](../scans/reflow-bands/p0576/b006-1.png)](../scans/reflow-bands/p0576/b006-1.png)

By virtue of Euler's formula this equation merely states that the

[![Original typesetting on page 551, passage 7](../../scans/p0576/b007.png)](../../scans/p0576/b007.png)

continues to hold for pure imaginary values <img class="inline-scan" src="../../scans/p0576/i011.png" alt="Original inline notation, page 551" width="544" height="84" style="width:6.463em;height:auto;vertical-align:-0.190em">

[![Original typesetting on page 551, passage 8](../../scans/p0576/b008.png)](../../scans/p0576/b008.png)

<img class="inline-scan" src="../scans/reflow-inline/p0576/i012-1.png" alt="Original printed text, page 551" width="167" height="71" style="width:2.330em;height:auto;vertical-align:-0.307em"> consequence for <img class="inline-scan" src="../scans/reflow-inline/p0576/i013-2.png" alt="Original printed text, page 551" width="189" height="68" style="width:2.637em;height:auto;vertical-align:-0.237em"> is the formula <img class="inline-scan" src="../scans/reflow-inline/p0576/i014-2.png" alt="Original printed text, page 551" width="314" height="80" style="width:4.381em;height:auto;vertical-align:-0.279em"> a striking relation between the three most important constants <img class="inline-scan" src="../scans/reflow-inline/p0576/i016-1.png" alt="Original inline notation, page 551" width="116" height="62" style="width:1.619em;height:auto;vertical-align:-0.140em"> and <i>i</i>.

<a id="page-577"></a>

## Page 552

[Original page](../../scans/p0577.png)

It should be stated that this Euler formula and the addition theorem <img class="inline-scan" src="../scans/reflow-inline/p0577/i001-1.png" alt="Original printed text, page 552" width="531" height="92" style="width:6.186em;height:auto;vertical-align:-0.338em"> may be used rigorously without further justification simply by <em>defining</em> <img class="inline-scan" src="../scans/reflow-bands/p0577/b001-0.png" alt="Printed notation, page 552" width="96" height="68" style="width:1.118em;height:auto;vertical-align:-0.028em"> as the complex number <img class="inline-scan" src="../scans/reflow-bands/p0577/b001-1.png" alt="Printed notation, page 552" width="558" height="89" style="width:6.501em;height:auto;vertical-align:-0.273em"> This definition is consistent with the ordinary rules for operating with exponentials. In particular, the ordinary rule for multiplying powers of <img class="inline-scan" src="../../scans/p0577/i004.png" alt="Original inline notation, page 552" width="35" height="42" style="width:0.408em;height:auto;vertical-align:-0.035em"> just furnishes simple concise expressions of the addition theorems of trigonometry as expressed by <img class="inline-scan" src="../scans/p0577/i005.png" alt="Original inline notation, page 552" width="419" height="63" style="width:4.882em;height:auto;vertical-align:-0.023em"> formula which in turn is of an entirely elementary character. Therefore we are on safe ground when we make use of Euler's relations without the benefit of a more general analysis of functions of a complex variable, as in the next section.

More generally we can define the exponential function for an arbitrary complex exponent <img class="inline-scan" src="../scans/reflow-bands/p0577/b003-0.png" alt="Printed notation, page 552" width="233" height="73" style="width:2.715em;height:auto;vertical-align:-0.179em"> (where <img class="inline-scan" src="../scans/reflow-bands/p0577/b003-1.png" alt="Printed notation, page 552" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.020em"> and yare real) by the formula

[![Original typesetting on page 552, passage 4](../../scans/p0577/b004.png)](../../scans/p0577/b004.png)

If we replace the variable <img class="inline-scan" src="../../scans/p0577/i006.png" alt="Original inline notation, page 552" width="42" height="38" style="width:0.489em;height:auto;vertical-align:0.012em"> in the power series for <img class="inline-scan" src="../../scans/p0577/i007.png" alt="Original inline notation, page 552" width="177" height="43" style="width:2.062em;height:auto;vertical-align:-0.023em"> by the pure imaginary <img class="inline-scan" src="../scans/reflow-inline/p0577/i008-2.png" alt="Original inline notation, page 552" width="64" height="84" style="width:0.746em;height:auto;vertical-align:-0.268em"> we at once obtain the series for <img class="inline-scan" src="../../scans/p0577/i009.png" alt="Original inline notation, page 552" width="251" height="74" style="width:2.924em;height:auto;vertical-align:-0.151em"> this relation can be expressed by the equation

[![Original typesetting on page 552, passage 5](../../scans/p0577/b005.png)](../../scans/p0577/b005.png)

In the same way we obtain

[![Original typesetting on page 552, passage 6](../../scans/p0577/b006.png)](../../scans/p0577/b006.png)

at the *exponential expressions for the trigonometric functions,*

[![Original typesetting on page 552, passage 7](../../scans/p0577/b007.png)](../../scans/p0577/b007.png)

These are exactly analogous to the exponential expressions for the hyperbolic functions and are, in fact, transformed into them by the

[![Original typesetting on page 552, passage 8](../../scans/p0577/b008.png)](../../scans/p0577/b008.png)

Corresponding formal relations can, of course, be obtained for the functions <img class="inline-scan" src="../scans/reflow-bands/p0577/b009-0.png" alt="Printed notation, page 552" width="719" height="78" style="width:8.377em;height:auto;vertical-align:-0.180em"> coth <img class="inline-scan" src="../scans/reflow-bands/p0577/b009-1.png" alt="Printed notation, page 552" width="62" height="53" style="width:0.722em;height:auto;vertical-align:-0.168em"> which are connected by the

[![Original typesetting, page 552](../scans/reflow-bands/p0577/b009-2.png)](../scans/reflow-bands/p0577/b009-2.png)

Finally, similar relations can also be found for the inverse trigonometric and hyperbolic functions. For example, from

[![Original typesetting on page 552, passage 10](../../scans/p0577/b010.png)](../../scans/p0577/b010.png)

<a id="page-578"></a>

## Page 553

[Original page](../../scans/p0578.png)

we immediately find that

[![Original typesetting on page 553, passage 1](../../scans/p0578/b001.png)](../../scans/p0578/b001.png)

If we take the logarithms of both sides of this equation and then write <img class="inline-scan" src="../../scans/p0578/i001.png" alt="Original inline notation, page 553" width="42" height="39" style="width:0.504em;height:auto;vertical-align:-0.024em"> instead of <i>y</i> and <img class="inline-scan" src="../scans/reflow-inline/p0578/i002-3.png" alt="Original inline notation, page 553" width="306" height="77" style="width:3.672em;height:auto;vertical-align:-0.228em"> instead of <img class="inline-scan" src="../../scans/p0578/i003.png" alt="Original inline notation, page 553" width="61" height="54" style="width:0.732em;height:auto;vertical-align:-0.156em"> we obtain the equation

[![Original typesetting on page 553, passage 2](../../scans/p0578/b002.png)](../../scans/p0578/b002.png)

which expresses a remarkable connection between the inverse tangent

[![Original typesetting, page 553](../scans/reflow-bands/p0578/b003-0.png)](../scans/reflow-bands/p0578/b003-0.png)

we replace <img class="inline-scan" src="../scans/reflow-bands/p0578/b003-1.png" alt="Printed notation, page 553" width="270" height="86" style="width:3.240em;height:auto;vertical-align:-0.316em"> we actually obtain the power series for <img class="inline-scan" src="../scans/reflow-bands/p0578/b003-2.png" alt="Printed notation, page 553" width="356" height="66" style="width:4.272em;height:auto;vertical-align:-0.172em">

[![Original typesetting, page 553](../scans/reflow-bands/p0578/b003-3.png)](../scans/reflow-bands/p0578/b003-3.png)

These relations are as yet of a purely formal character and naturally call for a more exact statement of the meaning they are intended to convey. We have, however, seen above that by using proper definitions these relations acquire a satisfactorily rigorous meaning.

<img class="inline-scan" src="../../scans/p0578/i004.png" alt="Original inline notation, page 553" width="195" height="62" style="width:2.340em;height:auto;vertical-align:-0.036em"> ***Glance at the General Theory of***

***Functions of*** <img class="inline-scan" src="../../scans/p0578/i005.png" alt="Original inline notation, page 553" width="41" height="41" style="width:0.492em;height:auto;vertical-align:-0.012em"> ***Complex Variable***

[![Original typesetting on page 553, passage 4](../../scans/p0578/b004.png)](../../scans/p0578/b004.png)

Although the purely formal point of view indicated in the last Section is in itself free from objection, it is still desirable to recognize in the preceding formulas something more than a mere formal connection. This goal leads to the *general theory of complex functions,* as (for the sake of brevity) we call the general theory of the so-called *analytic* *functions of* <img class="inline-scan" src="../../scans/p0578/i006.png" alt="Original inline notation, page 553" width="41" height="41" style="width:0.492em;height:auto;vertical-align:-0.012em"> *complex variable.* As our starting point we may use a general discussion of the theory of power series with complex variables and complex coefficients. The construction of such a theory of power series offers no difficulty once we define the concept of limit in the domain of complex numbers; in fact, it parallels the theory of real power series almost exactly. However, as we shall not make any use of these matters in what follows we shall content ourselves here by stating certain facts, omitting proofs. It is found that the following

<a id="page-579"></a>

## Page 554

[Original page](../../scans/p0579.png)

generalization of the theorem of Section <img class="inline-scan" src="../scans/p0579/i001.png" alt="Original inline notation, page 554" width="163" height="73" style="width:1.937em;height:auto;vertical-align:-0.154em"> holds for the complex

[![Original typesetting on page 554, passage 1](../scans/p0579/b001.png)](../scans/p0579/b001.png)

<img class="inline-scan" src="../scans/p0579/i002.png" alt="Original inline notation, page 554" width="122" height="84" style="width:1.509em;height:auto;vertical-align:-0.285em"> *power series converges for any complex value* <img class="inline-scan" src="../scans/p0579/i003.png" alt="Original inline notation, page 554" width="208" height="71" style="width:2.573em;height:auto;vertical-align:-0.111em"> *whatever, then* <img class="inline-scan" src="../scans/reflow-bands/p0579/b002-0.png" alt="Printed notation, page 554" width="51" height="60" style="width:0.631em;height:auto;vertical-align:-0.029em"> <em>converges absolutely</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b002-1.png" alt="Printed notation, page 554" width="120" height="86" style="width:1.485em;height:auto;vertical-align:-0.289em"> <em>every value</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b002-2.png" alt="Printed notation, page 554" width="164" height="86" style="width:2.029em;height:auto;vertical-align:-0.289em"> <em>which</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b002-3.png" alt="Printed notation, page 554" width="494" height="85" style="width:6.111em;height:auto;vertical-align:-0.276em"> <em>diverges</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b002-4.png" alt="Printed notation, page 554" width="182" height="85" style="width:2.252em;height:auto;vertical-align:-0.276em"> <em>value</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b002-5.png" alt="Printed notation, page 554" width="223" height="76" style="width:2.759em;height:auto;vertical-align:-0.152em"> <em>then</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b002-6.png" alt="Printed notation, page 554" width="470" height="86" style="width:5.814em;height:auto;vertical-align:-0.276em"> <em>every value</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b002-7.png" alt="Printed notation, page 554" width="172" height="86" style="width:2.128em;height:auto;vertical-align:-0.276em"> <em>which</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b002-8.png" alt="Printed notation, page 554" width="407" height="80" style="width:5.035em;height:auto;vertical-align:-0.202em"> *power series which does not converge everywhere, but does converge for* *some other point in addition to* <img class="inline-scan" src="../scans/reflow-inline/p0579/i004-1.png" alt="Original inline notation, page 554" width="226" height="83" style="width:2.796em;height:auto;vertical-align:-0.285em"> <i>possesses</i> <i>a</i> *circle of convergence,* <em>that</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b003-0.png" alt="Printed notation, page 554" width="73" height="71" style="width:0.903em;height:auto;vertical-align:-0.191em"> <em>there exists</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b003-1.png" alt="Printed notation, page 554" width="44" height="46" style="width:0.544em;height:auto;vertical-align:-0.030em"> <em>number</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b003-2.png" alt="Printed notation, page 554" width="210" height="83" style="width:2.598em;height:auto;vertical-align:-0.265em"> <em>such that</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b003-3.png" alt="Printed notation, page 554" width="104" height="63" style="width:1.287em;height:auto;vertical-align:-0.017em"> <em>series converges</em> <em>absolutely</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b003-4.png" alt="Printed notation, page 554" width="562" height="85" style="width:6.916em;height:auto;vertical-align:-0.262em"> <em>diverges</em> <img class="inline-scan" src="../scans/reflow-bands/p0579/b003-5.png" alt="Printed notation, page 554" width="421" height="86" style="width:5.181em;height:auto;vertical-align:-0.262em">

Having once established the concept of functions of a complex variable represented by power series, and having developed the rules for operating with such functions, we can think of the functions <img class="inline-scan" src="../scans/p0579/i005.png" alt="Original inline notation, page 554" width="86" height="69" style="width:1.022em;height:auto;vertical-align:-0.154em"> <img class="inline-scan" src="../scans/p0579/i006.png" alt="Original inline notation, page 554" width="758" height="75" style="width:9.006em;height:auto;vertical-align:-0.178em"> etc., of the *complex* variable <img class="inline-scan" src="../scans/p0579/i007.png" alt="Original inline notation, page 554" width="42" height="38" style="width:0.499em;height:auto;vertical-align:0.024em"> as simply *defined* by the power series which represent them for real values of <img class="inline-scan" src="../scans/p0579/i008.png" alt="Original inline notation, page 554" width="59" height="42" style="width:0.701em;height:auto;vertical-align:-0.012em">

We shall indicate by two examples how this introduction of complex variables illuminates the behavior of the elementary functions. The geometric series for <img class="inline-scan" src="../scans/reflow-bands/p0579/b004-0.png" alt="Printed notation, page 554" width="348" height="85" style="width:4.135em;height:auto;vertical-align:-0.231em"> ceases to converge when <img class="inline-scan" src="../scans/reflow-bands/p0579/b004-1.png" alt="Printed notation, page 554" width="43" height="41" style="width:0.511em;height:auto;vertical-align:0.019em"> leaves the interval <img class="inline-scan" src="../scans/p0579/i009.png" alt="Original inline notation, page 554" width="462" height="74" style="width:5.489em;height:auto;vertical-align:-0.178em"> and so does the series for <img class="inline-scan" src="../scans/reflow-inline/p0579/i010-1.png" alt="Original inline notation, page 554" width="323" height="85" style="width:3.837em;height:auto;vertical-align:-0.273em"> although there are no peculiarities in the behavior of these functions at the ends of the interval of convergence; in fact, they and all their derivatives are continuous for all real values of <img class="inline-scan" src="../scans/p0579/i011.png" alt="Original inline notation, page 554" width="60" height="42" style="width:0.713em;height:auto;vertical-align:-0.036em"> On the other hand, we can readily

[![Original typesetting, page 554](../scans/reflow-bands/p0579/b005-0.png)](../scans/reflow-bands/p0579/b005-0.png)

verge as <img class="inline-scan" src="../scans/reflow-bands/p0579/b005-1.png" alt="Printed notation, page 554" width="44" height="41" style="width:0.523em;height:auto;vertical-align:0.007em"> passes through the value <img class="inline-scan" src="../scans/reflow-bands/p0579/b005-2.png" alt="Printed notation, page 554" width="54" height="74" style="width:0.642em;height:auto;vertical-align:-0.171em"> since they become infinite there.

But the divergence of the series for the inverse tangent and the series

[![Original typesetting on page 554, passage 6](../scans/p0579/b006.png)](../scans/p0579/b006.png)

infinite and so cannot be represented by a convergent series. Hence by our theorem about the circle of convergence the series must diverge for all values of <img class="inline-scan" src="../scans/reflow-bands/p0579/b007-0.png" alt="Printed notation, page 554" width="44" height="40" style="width:0.523em;height:auto;vertical-align:0.020em"> such that <img class="inline-scan" src="../scans/reflow-bands/p0579/b007-1.png" alt="Printed notation, page 554" width="475" height="79" style="width:5.644em;height:auto;vertical-align:-0.206em"> in particular, for real

[![Original typesetting, page 554](../scans/reflow-bands/p0579/b007-2.png)](../scans/reflow-bands/p0579/b007-2.png)

<img class="inline-scan" src="../scans/reflow-inline/p0579/i016-1.png" alt="Original printed text, page 554" width="320" height="84" style="width:3.802em;height:auto;vertical-align:-0.273em"> (see <img class="inline-scan" src="../scans/reflow-inline/p0579/i016-3.png" alt="Original printed text, page 554" width="259" height="84" style="width:3.077em;height:auto;vertical-align:-0.273em"> which, in spite of its completely smooth behavior, cannot be expanded in a Taylor series. As a matter of fact, this function

[![Original typesetting on page 554, passage 8](../scans/p0579/b008.png)](../scans/p0579/b008.png)

beyond all bounds as <img class="inline-scan" src="../scans/p0579/i019.png" alt="Original inline notation, page 554" width="222" height="70" style="width:2.638em;height:auto;vertical-align:-0.107em"> It is therefore clear that no power series in <img class="inline-scan" src="../scans/p0579/i020.png" alt="Original inline notation, page 554" width="43" height="39" style="width:0.511em;height:auto;vertical-align:0.024em"> can represent this function for all complex values of <img class="inline-scan" src="../scans/p0579/i021.png" alt="Original inline notation, page 554" width="43" height="39" style="width:0.511em;height:auto;vertical-align:0.036em"> in a neighborhood of the origin, no matter how small a neighborhood we choose.

These remarks on the theory of functions and power series of a complex variable must suffice for us here.

<a id="page-580"></a>

## Page 555

[Original page](../../scans/p0580.png)

### Appendix {#chapter-07-s8}

### ∗ A.1 Multiplication and Division of Series {#chapter-07-s9}

<img class="inline-scan" src="../../scans/p0580/i001.png" alt="Original inline notation, page 555" width="63" height="41" style="width:0.741em;height:auto;vertical-align:-0.035em"> *Multiplication of Absolutely Convergent Series*

[![Original typesetting on page 555, passage 3](../../scans/p0580/b003.png)](../../scans/p0580/b003.png)

be two absolutely convergent series. Together with these we consider the corresponding convergent series of absolute values

[![Original typesetting on page 555, passage 4](../../scans/p0580/b004.png)](../../scans/p0580/b004.png)

We further put

[![Original typesetting on page 555, passage 5](../../scans/p0580/b005.png)](../../scans/p0580/b005.png)

To prove this, we write down the series

[![Original typesetting on page 555, passage 6](../../scans/p0580/b006.png)](../../scans/p0580/b006.png)

the <img class="inline-scan" src="../scans/reflow-inline/p0580/i002-2.png" alt="Original inline notation, page 555" width="131" height="62" style="width:1.672em;height:auto;vertical-align:-0.013em"> partial sum of which is <img class="inline-scan" src="../../scans/p0580/i003.png" alt="Original inline notation, page 555" width="189" height="68" style="width:2.413em;height:auto;vertical-align:-0.179em"> and we assert that it converges absolutely. For the partial sums of the corresponding series with absolute values increase monotonically; the <img class="inline-scan" src="../../scans/p0580/i004.png" alt="Original inline notation, page 555" width="130" height="61" style="width:1.660em;height:auto;vertical-align:-0.026em"> partial sum is equal to <img class="inline-scan" src="../scans/reflow-inline/p0580/i005-1.png" alt="Original inline notation, page 555" width="191" height="78" style="width:2.438em;height:auto;vertical-align:-0.191em"> which is less than <img class="inline-scan" src="../../scans/p0580/i006.png" alt="Original inline notation, page 555" width="107" height="63" style="width:1.366em;height:auto;vertical-align:-0.038em"> (and which tends to <img class="inline-scan" src="../../scans/p0580/i007.png" alt="Original inline notation, page 555" width="149" height="76" style="width:1.902em;height:auto;vertical-align:-0.191em"> The series with absolute values therefore converges, and the series written down above converges absolutely. The sum of the series is obviously <img class="inline-scan" src="../../scans/p0580/i008.png" alt="Original inline notation, page 555" width="124" height="67" style="width:1.583em;height:auto;vertical-align:-0.166em"> since its <img class="inline-scan" src="../../scans/p0580/i009.png" alt="Original inline notation, page 555" width="131" height="62" style="width:1.672em;height:auto;vertical-align:0.000em"> partial sum is <img class="inline-scan" src="../../scans/p0580/i010.png" alt="Original inline notation, page 555" width="188" height="67" style="width:2.400em;height:auto;vertical-align:-0.153em"> which tends to <img class="inline-scan" src="../scans/p0580/i011.png" alt="Original inline notation, page 555" width="472" height="54" style="width:6.026em;height:auto;vertical-align:-0.013em"> We now interchange the order of the terms, which is permissible for absolutely convergent series, and bracket successive terms together. In a convergent series we may bracket successive terms together in as many places as we desire without disturbing the convergence or altering the sum of the series, for if we bracket together, say, all the terms <img class="inline-scan" src="../scans/p0580/i012.png" alt="Original inline notation, page 555" width="881" height="79" style="width:11.247em;height:auto;vertical-align:-0.255em"> then when we form the partial sums we shall omit those partial sums that originally fell between <img class="inline-scan" src="../scans/reflow-inline/p0580/i013-1.png" alt="Original inline notation, page 555" width="63" height="70" style="width:0.804em;height:auto;vertical-align:-0.153em"> and <img class="inline-scan" src="../scans/reflow-inline/p0580/i013-3.png" alt="Original inline notation, page 555" width="98" height="70" style="width:1.251em;height:auto;vertical-align:-0.153em"> which does not affect the convergence or change the value of the limit. Also, if the series was absolutely convergent before the brackets were inserted, it <img class="inline-scan" src="../scans/reflow-inline/p0580/i018-2.png" alt="Original printed text, page 555" width="274" height="58" style="width:3.498em;height:auto;vertical-align:-0.013em">

<a id="page-581"></a>

## Page 556

[Original page](../../scans/p0581.png)

absolutely convergent. Since the series

[![Original typesetting on page 556, passage 1](../../scans/p0581/b001.png)](../../scans/p0581/b001.png)

is formed in this way from the series written down above, the required proof is complete.

<img class="inline-scan" src="../../scans/p0581/i001.png" alt="Original inline notation, page 556" width="96" height="61" style="width:1.129em;height:auto;vertical-align:-0.035em"> *Multiplication and Division of Power Series*

The principal use of our theorem is found in the theory of power series. The following assertion is an immediate consequence of it: The product of the two power series

[![Original typesetting on page 556, passage 2](../../scans/p0581/b002.png)](../../scans/p0581/b002.png)

is represented in the interval of convergence common to the two power

[![Original typesetting on page 556, passage 3](../../scans/p0581/b003.png)](../../scans/p0581/b003.png)

constant term in the denominator, does not vanish. (In the latter case such a representation is in general impossible; for it could not converge at <img class="inline-scan" src="../../scans/p0581/i002.png" alt="Original inline notation, page 556" width="194" height="55" style="width:2.477em;height:auto;vertical-align:-0.026em"> on account of the vanishing of the denominator, whereas on the other hand, every power series must converge at <img class="inline-scan" src="../scans/reflow-bands/p0581/b004-0.png" alt="Printed notation, page 556" width="241" height="70" style="width:3.077em;height:auto;vertical-align:-0.171em"> The coefficients of the power series

[![Original typesetting, page 556](../scans/reflow-bands/p0581/b004-1.png)](../scans/reflow-bands/p0581/b004-1.png)

the following equations must be true:

[![Original typesetting, page 556](../scans/reflow-bands/p0581/b005-0.png)](../scans/reflow-bands/p0581/b005-0.png)

From the first of these equations <img class="inline-scan" src="../scans/reflow-bands/p0581/b005-1.png" alt="Printed notation, page 556" width="65" height="62" style="width:0.830em;height:auto;vertical-align:-0.286em"> is readily found, from the second we find the value <img class="inline-scan" src="../../scans/p0581/i003.png" alt="Original inline notation, page 556" width="82" height="60" style="width:1.047em;height:auto;vertical-align:-0.268em"> from the third (by using the values of <img class="inline-scan" src="../scans/reflow-inline/p0581/i004-1.png" alt="Original inline notation, page 556" width="63" height="80" style="width:0.804em;height:auto;vertical-align:-0.281em"> and <img class="inline-scan" src="../scans/reflow-inline/p0581/i004-3.png" alt="Original inline notation, page 556" width="89" height="80" style="width:1.136em;height:auto;vertical-align:-0.281em"> we find the value <img class="inline-scan" src="../../scans/p0581/i005.png" alt="Original inline notation, page 556" width="80" height="60" style="width:1.021em;height:auto;vertical-align:-0.268em"> etc. In order to give strict justification for the expression of the quotient of two power series by the third power series <img class="inline-scan" src="../../scans/p0581/i006.png" alt="Original inline notation, page 556" width="88" height="40" style="width:1.123em;height:auto;vertical-align:-0.026em"> have to investigate the

[![Original typesetting on page 556, passage 6](../../scans/p0581/b006.png)](../../scans/p0581/b006.png)

<a id="page-582"></a>

## Page 557

[Original page](../../scans/p0582.png)

shall make no further use of the result and content ourselves with the statement that the series for the quotient does actually converge in some interval about the origin. The proof is omitted.

[![Original typesetting on page 557, passage 1](../../scans/p0582/b001.png)](../../scans/p0582/b001.png)

### A.2 Infinite Series and Improper Integrals {#chapter-07-s10}

The infinite series and the concepts developed in connection with them have simple applications and analogies in the theory of improper integrals <img class="inline-scan" src="../scans/reflow-bands/p0582/b002-0.png" alt="Printed notation, page 557" width="109" height="80" style="width:1.295em;height:auto;vertical-align:-0.231em"> Chapter <img class="inline-scan" src="../scans/reflow-bands/p0582/b002-1.png" alt="Printed notation, page 557" width="353" height="86" style="width:4.194em;height:auto;vertical-align:-0.302em"> We confine ourselves to the case of a convergent integral with an infinite interval of integration, <img class="inline-scan" src="../scans/p0582/i001.png" alt="Original inline notation, page 557" width="240" height="65" style="width:2.851em;height:auto;vertical-align:-0.297em">

[![Original typesetting on page 557, passage 3](../../scans/p0582/b003.png)](../../scans/p0582/b003.png)

by a sequence of numbers <img class="inline-scan" src="../../scans/p0582/i002.png" alt="Original inline notation, page 557" width="517" height="76" style="width:6.143em;height:auto;vertical-align:-0.178em"> tending monotonically to <img class="inline-scan" src="../scans/reflow-bands/p0582/b004-0.png" alt="Printed notation, page 557" width="174" height="68" style="width:2.067em;height:auto;vertical-align:-0.158em"> we can write the improper integral in the form

[![Original typesetting, page 557](../scans/reflow-bands/p0582/b004-1.png)](../scans/reflow-bands/p0582/b004-1.png)

where each term of our infinite series is an integral;

[![Original typesetting on page 557, passage 5](../../scans/p0582/b005.png)](../../scans/p0582/b005.png)

and so on. This is true no matter how we choose the points <img class="inline-scan" src="../scans/reflow-inline/p0582/i003-1.png" alt="Original inline notation, page 557" width="87" height="82" style="width:1.034em;height:auto;vertical-align:-0.285em"> We can therefore relate the idea of a convergent improper integral to that of an infinite series in many ways.

It is especially convenient to choose the points <img class="inline-scan" src="../../scans/p0582/i009.png" alt="Original inline notation, page 557" width="67" height="63" style="width:0.796em;height:auto;vertical-align:-0.261em"> in such a way that the integrand does not change sign within any individual subinterval. The

[![Original typesetting on page 557, passage 6](../../scans/p0582/b006.png)](../../scans/p0582/b006.png)

our function,

[![Original typesetting on page 557, passage 7](../../scans/p0582/b007.png)](../../scans/p0582/b007.png)

We are thus naturally led to the following concept: *an improper*

[![Original typesetting on page 557, passage 8](../../scans/p0582/b008.png)](../../scans/p0582/b008.png)

that it is *conditionally convergent.*

Some of the integrals considered earlier <img class="inline-scan" src="../scans/reflow-bands/p0582/b009-0.png" alt="Printed notation, page 557" width="569" height="88" style="width:6.760em;height:auto;vertical-align:-0.289em"> such as

[![Original typesetting, page 557](../scans/reflow-bands/p0582/b009-1.png)](../scans/reflow-bands/p0582/b009-1.png)

are absolutely convergent.

<a id="page-583"></a>

## Page 558

[Original page](../../scans/p0583.png)

On the other hand, the important "Dirichlet" integral

[![Original typesetting on page 558, passage 1](../../scans/p0583/b001.png)](../../scans/p0583/b001.png)

studied on <img class="inline-scan" src="../scans/p0583/i001.png" alt="Original inline notation, page 558" width="235" height="82" style="width:2.878em;height:auto;vertical-align:-0.282em"> is the typical example of a conditionally convergent integral. The simplest proof of convergence is by reduction to an

[![Original typesetting on page 558, passage 2](../../scans/p0583/b002.png)](../../scans/p0583/b002.png)

<img class="inline-scan" src="../../scans/p0583/i002.png" alt="Original inline notation, page 558" width="375" height="84" style="width:4.592em;height:auto;vertical-align:-0.233em"> and use integration by parts, transforming <img class="inline-scan" src="../../scans/p0583/i003.png" alt="Original inline notation, page 558" width="45" height="60" style="width:0.551em;height:auto;vertical-align:-0.024em"> into the absolutely convergent form

[![Original typesetting, page 558](../scans/reflow-bands/p0583/b003-0.png)](../scans/reflow-bands/p0583/b003-0.png)

(Note that the new integrand approaches continuously the limit <img class="inline-scan" src="../scans/reflow-bands/p0583/b003-1.png" alt="Printed notation, page 558" width="39" height="80" style="width:0.478em;height:auto;vertical-align:-0.225em"> for <img class="inline-scan" src="../../scans/p0583/i004.png" alt="Original inline notation, page 558" width="208" height="61" style="width:2.543em;height:auto;vertical-align:-0.024em"> and vanishes of the order <img class="inline-scan" src="../scans/reflow-inline/p0583/i005-1.png" alt="Original inline notation, page 558" width="108" height="79" style="width:1.321em;height:auto;vertical-align:-0.220em"> for <img class="inline-scan" src="../scans/reflow-inline/p0583/i005-3.png" alt="Original inline notation, page 558" width="296" height="79" style="width:3.619em;height:auto;vertical-align:-0.220em">

<img class="inline-scan" src="../scans/reflow-bands/p0583/b004-0.png" alt="Printed notation, page 558" width="102" height="63" style="width:1.249em;height:auto;vertical-align:-0.029em"> different proof of the convergence is obtained if we subdivide the interval from <img class="inline-scan" src="../scans/reflow-bands/p0583/b004-1.png" alt="Printed notation, page 558" width="220" height="63" style="width:2.694em;height:auto;vertical-align:-0.005em"> at the points <img class="inline-scan" src="../scans/reflow-bands/p0583/b004-2.png" alt="Printed notation, page 558" width="1050" height="86" style="width:12.857em;height:auto;vertical-align:-0.262em"> where <img class="inline-scan" src="../scans/reflow-bands/p0583/b004-3.png" alt="Printed notation, page 558" width="97" height="61" style="width:1.188em;height:auto;vertical-align:-0.262em"> is the largest possible integer <img class="inline-scan" src="../scans/reflow-bands/p0583/b004-4.png" alt="Printed notation, page 558" width="120" height="62" style="width:1.469em;height:auto;vertical-align:-0.005em"> which <img class="inline-scan" src="../scans/reflow-bands/p0583/b004-5.png" alt="Printed notation, page 558" width="350" height="81" style="width:4.286em;height:auto;vertical-align:-0.250em"> We therefore divide the integral into terms of the form

[![Original typesetting on page 558, passage 5](../../scans/p0583/b005.png)](../../scans/p0583/b005.png)

and a remainder <img class="inline-scan" src="../../scans/p0583/i006.png" alt="Original inline notation, page 558" width="102" height="79" style="width:1.248em;height:auto;vertical-align:-0.257em"> of the form

[![Original typesetting on page 558, passage 6](../../scans/p0583/b006.png)](../../scans/p0583/b006.png)

Obviously, the quantities <img class="inline-scan" src="../../scans/p0583/i007.png" alt="Original inline notation, page 558" width="67" height="66" style="width:0.820em;height:auto;vertical-align:-0.282em"> have alternating signs, since <img class="inline-scan" src="../scans/reflow-inline/p0583/i008-1.png" alt="Original inline notation, page 558" width="162" height="63" style="width:1.984em;height:auto;vertical-align:-0.024em"> is alternately positive and negative in consecutive intervals. Moreover,

[![Original typesetting on page 558, passage 7](../../scans/p0583/b007.png)](../../scans/p0583/b007.png)

Hence by Leibnitz's test we see that <img class="inline-scan" src="../../scans/p0583/i009.png" alt="Original inline notation, page 558" width="124" height="88" style="width:1.518em;height:auto;vertical-align:-0.269em"> converges. Moreover, the remainder <img class="inline-scan" src="../scans/reflow-inline/p0583/i010-2.png" alt="Original inline notation, page 558" width="99" height="81" style="width:1.212em;height:auto;vertical-align:-0.220em"> has the absolute value

[![Original typesetting on page 558, passage 8](../../scans/p0583/b008.png)](../../scans/p0583/b008.png)

<a id="page-584"></a>

## Page 559

[Original page](../../scans/p0584.png)

[![Original typesetting on page 559, passage 1](../../scans/p0584/b001.png)](../../scans/p0584/b001.png)

and this tends to <img class="inline-scan" src="../scans/p0584/i001.png" alt="Original inline notation, page 559" width="225" height="61" style="width:2.647em;height:auto;vertical-align:-0.035em"> increases. Thus, if we let <img class="inline-scan" src="../../scans/p0584/i002.png" alt="Original inline notation, page 559" width="55" height="60" style="width:0.647em;height:auto;vertical-align:-0.012em"> tend to <img class="inline-scan" src="../../scans/p0584/i003.png" alt="Original inline notation, page 559" width="69" height="42" style="width:0.812em;height:auto;vertical-align:0.000em"> in the

[![Original typesetting on page 559, passage 2](../../scans/p0584/b002.png)](../../scans/p0584/b002.png)

the right-hand side tends to <img class="inline-scan" src="../../scans/p0584/i004.png" alt="Original inline notation, page 559" width="123" height="87" style="width:1.447em;height:auto;vertical-align:-0.259em"> as a limit, and our integral is convergent. But the convergence is not absolute for

[![Original typesetting on page 559, passage 3](../../scans/p0584/b003.png)](../../scans/p0584/b003.png)

### ∗ A.3 Infinite Products {#chapter-07-s11}

[![Original typesetting on page 559, passage 5](../../scans/p0584/b005.png)](../../scans/p0584/b005.png)

In the introduction to this chapter <img class="inline-scan" src="../../scans/p0584/i005.png" alt="Original inline notation, page 559" width="295" height="85" style="width:3.471em;height:auto;vertical-align:-0.271em"> we stated that infinite series are only <i>one</i> way, although a particularly important one, of representing numbers or functions by infinite processes. As an example of another such process, we consider infinite products. No proofs will

[![Original typesetting on page 559, passage 6](../../scans/p0584/b006.png)](../../scans/p0584/b006.png)

in which the number <img class="inline-scan" src="../../scans/p0584/i007.png" alt="Original inline notation, page 559" width="117" height="85" style="width:1.376em;height:auto;vertical-align:-0.235em"> is expressed as an "infinite product." Generally speaking, by the value of the infinite product

[![Original typesetting on page 559, passage 7](../../scans/p0584/b007.png)](../../scans/p0584/b007.png)

we mean the limit of the sequence of "partial products"

[![Original typesetting on page 559, passage 8](../../scans/p0584/b008.png)](../../scans/p0584/b008.png)

provided it exists.

The factors <img class="inline-scan" src="../scans/p0584/i008.png" alt="Original inline notation, page 559" width="526" height="60" style="width:6.188em;height:auto;vertical-align:-0.188em"> of course, may also be functions of a variable <i>x</i>. An especially interesting example is the "infinite product" for the function <img class="inline-scan" src="../../scans/p0584/i010.png" alt="Original inline notation, page 559" width="181" height="74" style="width:2.129em;height:auto;vertical-align:-0.141em">

[![Original typesetting on page 559, passage 9](../../scans/p0584/b009.png)](../../scans/p0584/b009.png)

which we shall obtain in Section <img class="inline-scan" src="../../scans/p0584/i011.png" alt="Original inline notation, page 559" width="393" height="84" style="width:4.624em;height:auto;vertical-align:-0.271em">

The infinite product for the *zeta function* plays a very important role in the theory of numbers. In order to retain the notation usual in the theory of numbers we here denote the independent variable by <img class="inline-scan" src="../../scans/p0584/i012.png" alt="Original inline notation, page 559" width="47" height="50" style="width:0.553em;height:auto;vertical-align:-0.141em"> and we define the

<a id="page-585"></a>

## Page 560

[Original page](../../scans/p0585.png)

zeta function for <img class="inline-scan" src="../../scans/p0585/i001.png" alt="Original inline notation, page 560" width="201" height="67" style="width:2.461em;height:auto;vertical-align:-0.159em"> following Riemann, by the expression

[![Original typesetting on page 560, passage 1](../../scans/p0585/b001.png)](../../scans/p0585/b001.png)

We know (Section <img class="inline-scan" src="../../scans/p0585/i002.png" alt="Original inline notation, page 560" width="384" height="79" style="width:4.702em;height:auto;vertical-align:-0.269em"> that the series on the right converges if <img class="inline-scan" src="../../scans/p0585/i003.png" alt="Original inline notation, page 560" width="201" height="58" style="width:2.461em;height:auto;vertical-align:-0.073em"> If <img class="inline-scan" src="../scans/reflow-bands/p0585/b002-0.png" alt="Printed notation, page 560" width="54" height="64" style="width:0.661em;height:auto;vertical-align:-0.274em"> is any number greater than <img class="inline-scan" src="../scans/reflow-bands/p0585/b002-1.png" alt="Printed notation, page 560" width="55" height="75" style="width:0.673em;height:auto;vertical-align:-0.189em"> we obtain the equation

[![Original typesetting, page 560](../scans/reflow-bands/p0585/b002-2.png)](../scans/reflow-bands/p0585/b002-2.png)

by expanding the left-hand side in a geometric series with the quotient <img class="inline-scan" src="../../scans/p0585/i004.png" alt="Original inline notation, page 560" width="128" height="75" style="width:1.567em;height:auto;vertical-align:-0.282em"> If we imagine this series written down for all the prime numbers <img class="inline-scan" src="../../scans/p0585/i005.png" alt="Original inline notation, page 560" width="425" height="59" style="width:5.204em;height:auto;vertical-align:-0.245em"> <img class="inline-scan" src="../scans/p0585/i006.png" alt="Original inline notation, page 560" width="407" height="79" style="width:4.984em;height:auto;vertical-align:-0.245em"> order of magnitude, and all the equation!! thus formed multiplied <img class="inline-scan" src="../../scans/p0585/i007.png" alt="Original inline notation, page 560" width="281" height="82" style="width:3.441em;height:auto;vertical-align:-0.318em"> we obtain on the left a product of the form

[![Original typesetting on page 560, passage 3](../../scans/p0585/b003.png)](../../scans/p0585/b003.png)

Without stopping to justify the process, we multiply together the series on the right-hand sides of our equations; we obtain a sum of terms

[![Original typesetting, page 560](../scans/reflow-bands/p0585/b004-0.png)](../scans/reflow-bands/p0585/b004-0.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0585/b004-1.png" alt="Printed notation, page 560" width="432" height="83" style="width:5.290em;height:auto;vertical-align:-0.299em"> are any nonnegative integers: also we remember that by an elementary theorem each integer <img class="inline-scan" src="../../scans/p0585/i008.png" alt="Original inline notation, page 560" width="182" height="58" style="width:2.229em;height:auto;vertical-align:-0.049em"> can be expressed in one and only one <img class="inline-scan" src="../scans/reflow-bands/p0585/b005-0.png" alt="Printed notation, page 560" width="130" height="66" style="width:1.592em;height:auto;vertical-align:-0.359em"> as a product of powers of different prime <img class="inline-scan" src="../scans/reflow-bands/p0585/b005-1.png" alt="Printed notation, page 560" width="851" height="90" style="width:10.420em;height:auto;vertical-align:-0.335em"> Thus we <img class="inline-scan" src="../../scans/p0585/i009.png" alt="Original inline notation, page 560" width="128" height="69" style="width:1.567em;height:auto;vertical-align:-0.135em"> that the product on the right is again the function <img class="inline-scan" src="../../scans/p0585/i010.png" alt="Original inline notation, page 560" width="123" height="77" style="width:1.506em;height:auto;vertical-align:-0.269em"> and so we obtain the remarkable "product form" of Euler

[![Original typesetting on page 560, passage 6](../../scans/p0585/b006.png)](../../scans/p0585/b006.png)

This "product form," the derivation of which we have only briefly sketched here, is actually an expression of the zeta function as an infinite product, since the number of prime numbers is infinite.

In the general theory of infinite products one usually excludes the case where the product <img class="inline-scan" src="../../scans/p0585/i011.png" alt="Original inline notation, page 560" width="399" height="62" style="width:4.886em;height:auto;vertical-align:-0.294em"> has the limit zero. Hence it is specially <img class="inline-scan" src="../scans/reflow-bands/p0585/b007-0.png" alt="Printed notation, page 560" width="378" height="85" style="width:4.629em;height:auto;vertical-align:-0.273em"> that none of the factors <img class="inline-scan" src="../scans/reflow-bands/p0585/b007-1.png" alt="Printed notation, page 560" width="88" height="62" style="width:1.078em;height:auto;vertical-align:-0.261em"> should vanish.

[![Original typesetting, page 560](../scans/reflow-bands/p0585/b007-2.png)](../scans/reflow-bands/p0585/b007-2.png)

accordingly tend to <img class="inline-scan" src="../scans/p0585/i012.png" alt="Original inline notation, page 560" width="201" height="60" style="width:2.461em;height:auto;vertical-align:0.000em"> increases. Since we can if necessary omit a finite number of factors (this has no bearing on the question of convergence), we may assume <img class="inline-scan" src="../../scans/p0585/i013.png" alt="Original inline notation, page 560" width="260" height="78" style="width:3.184em;height:auto;vertical-align:-0.208em"> The following almost trivial theorem applies to this case:

A necessary and sufficient condition for the convergence of the

[![Original typesetting on page 560, passage 8](../../scans/p0585/b008.png)](../../scans/p0585/b008.png)

<a id="page-586"></a>

## Page 561

[Original page](../../scans/p0586.png)

to a definite limit if, and only if, the partial products <img class="inline-scan" src="../scans/reflow-inline/p0586/i001-1.png" alt="Original inline notation, page 561" width="372" height="69" style="width:4.650em;height:auto;vertical-align:-0.325em"> possess a positive limit, as a consequence of the continuity of the logarithm.

In studying convergence the following sufficient condition usually applies, where <img class="inline-scan" src="../scans/reflow-bands/p0586/b001-0.png" alt="Printed notation, page 561" width="457" height="85" style="width:5.679em;height:auto;vertical-align:-0.303em"> The product

[![Original typesetting, page 561](../scans/reflow-bands/p0586/b001-1.png)](../scans/reflow-bands/p0586/b001-1.png)

converges, if the series

[![Original typesetting on page 561, passage 2](../../scans/p0586/b002.png)](../../scans/p0586/b002.png)

after omission of a finite number of factors if necessary, that each

[![Original typesetting on page 561, passage 3](../../scans/p0586/b003.png)](../../scans/p0586/b003.png)

Therefore

[![Original typesetting on page 561, passage 4](../../scans/p0586/b004.png)](../../scans/p0586/b004.png)

From our criterion it follows that the infinite product <img class="inline-scan" src="../../scans/p0586/i002.png" alt="Original inline notation, page 561" width="124" height="72" style="width:1.550em;height:auto;vertical-align:-0.175em"> above for <img class="inline-scan" src="../../scans/p0586/i003.png" alt="Original inline notation, page 561" width="199" height="57" style="width:2.488em;height:auto;vertical-align:-0.013em"> converges for all values of <img class="inline-scan" src="../../scans/p0586/i004.png" alt="Original inline notation, page 561" width="40" height="35" style="width:0.500em;height:auto;vertical-align:0.013em"> except for <img class="inline-scan" src="../scans/reflow-inline/p0586/i005-1.png" alt="Original inline notation, page 561" width="715" height="68" style="width:8.938em;height:auto;vertical-align:-0.175em"> where factors of the product are zero. As to the Riemann <img class="inline-scan" src="../scans/reflow-inline/p0586/i006-1.png" alt="Original inline notation, page 561" width="345" height="79" style="width:4.312em;height:auto;vertical-align:-0.288em"> for <img class="inline-scan" src="../scans/reflow-inline/p0586/i006-3.png" alt="Original inline notation, page 561" width="201" height="79" style="width:2.512em;height:auto;vertical-align:-0.288em"> and <img class="inline-scan" src="../../scans/p0586/i007.png" alt="Original inline notation, page 561" width="177" height="58" style="width:2.213em;height:auto;vertical-align:-0.025em"> we readily find that

[![Original typesetting on page 561, passage 5](../../scans/p0586/b005.png)](../../scans/p0586/b005.png)

of the product in <img class="inline-scan" src="../scans/reflow-inline/p0586/i008-1.png" alt="Original inline notation, page 561" width="263" height="79" style="width:3.288em;height:auto;vertical-align:-0.275em"> for <img class="inline-scan" src="../scans/reflow-inline/p0586/i008-3.png" alt="Original inline notation, page 561" width="174" height="79" style="width:2.175em;height:auto;vertical-align:-0.275em"> is thus proved. From the fact that the series for <img class="inline-scan" src="../scans/reflow-inline/p0586/i009-1.png" alt="Original inline notation, page 561" width="105" height="70" style="width:1.313em;height:auto;vertical-align:-0.150em"> for <img class="inline-scan" src="../scans/reflow-inline/p0586/i009-3.png" alt="Original inline notation, page 561" width="176" height="70" style="width:2.200em;height:auto;vertical-align:-0.150em"> (that is, the harmonic series) diverges, we can draw the remarkable conclusion that the series of reciprocal prime numbers, that is, the series

[![Original typesetting on page 561, passage 6](../../scans/p0586/b006.png)](../../scans/p0586/b006.png)

diverges. (Incidentally, this shows that the number of primes is infinite.) Indeed, if the series of reciprocal primes were convergent, then also the series

<a id="page-587"></a>

## Page 562

[Original page](../../scans/p0587.png)

with terms

[![Original typesetting on page 562, passage 1](../../scans/p0587/b001.png)](../../scans/p0587/b001.png)

would be convergent, since <img class="inline-scan" src="../scans/reflow-inline/p0587/i001-1.png" alt="Original inline notation, page 562" width="232" height="78" style="width:2.993em;height:auto;vertical-align:-0.271em"> and

[![Original typesetting on page 562, passage 2](../../scans/p0587/b002.png)](../../scans/p0587/b002.png)

Then, by our test, also the infinite product

[![Original typesetting on page 562, passage 3](../../scans/p0587/b003.png)](../../scans/p0587/b003.png)

would be convergent; but then clearly the harmonic series would converge as well which is impossible.

### ∗ A.4 Series Involving Bernoulli Numbers {#chapter-07-s12}

So far we have given no expansions in power series for certain elementary functions, for example, <img class="inline-scan" src="../../scans/p0587/i002.png" alt="Original inline notation, page 562" width="180" height="49" style="width:2.323em;height:auto;vertical-align:-0.026em"> The reason is that the numerical coefficients which occur are not of any simple form. We can express these coefficients, and those in the series for a number of other functions, in terms of the so- called *Bernoulli numbers.* These are curious rational numbers, with a somewhat hidden law of formation, which occur in many parts of analysis.

[![Original typesetting on page 562, passage 5](../../scans/p0587/b005.png)](../../scans/p0587/b005.png)

in a formal power series of the form

[![Original typesetting on page 562, passage 6](../../scans/p0587/b006.png)](../../scans/p0587/b006.png)

If we write this equation in the form

[![Original typesetting on page 562, passage 7](../../scans/p0587/b007.png)](../../scans/p0587/b007.png)

a recurrence relation

[![Original typesetting on page 562, passage 8](../../scans/p0587/b008.png)](../../scans/p0587/b008.png)

<a id="page-588"></a>

## Page 563

[Original page](../../scans/p0588.png)

for <img class="inline-scan" src="../scans/reflow-inline/p0588/i001-2.png" alt="Original inline notation, page 563" width="503" height="81" style="width:6.491em;height:auto;vertical-align:-0.245em"> from which the <img class="inline-scan" src="../../scans/p0588/i002.png" alt="Original inline notation, page 563" width="111" height="78" style="width:1.432em;height:auto;vertical-align:-0.181em"> can easily be calculated successively. These rational numbers are called Bernoulli <img class="inline-scan" src="../scans/p0588/i003.png" alt="Original inline notation, page 563" width="329" height="62" style="width:4.245em;height:auto;vertical-align:-0.013em"> They are rational since in their formation only rational operations are concerned; as we easily recognize, they vanish for all odd indices other than <img class="inline-scan" src="../../scans/p0588/i004.png" alt="Original inline notation, page 563" width="205" height="58" style="width:2.645em;height:auto;vertical-align:-0.013em"> The first few are

[![Original typesetting on page 563, passage 1](../../scans/p0588/b001.png)](../../scans/p0588/b001.png)

We must content ourselves with a brief hint as to how these numbers are involved in the power series in question. First, by making use of the transformation

[![Original typesetting on page 563, passage 2](../../scans/p0588/b002.png)](../../scans/p0588/b002.png)

we obtain

[![Original typesetting on page 563, passage 3](../../scans/p0588/b003.png)](../../scans/p0588/b003.png)

even function of <img class="inline-scan" src="../scans/reflow-inline/p0588/i006-2.png" alt="Original printed text, page 563" width="84" height="69" style="width:1.084em;height:auto;vertical-align:-0.194em">

If we replace <i>x</i> by <img class="inline-scan" src="../scans/reflow-inline/p0588/i007-3.png" alt="Original inline notation, page 563" width="94" height="78" style="width:1.213em;height:auto;vertical-align:-0.310em"> we have the series

[![Original typesetting on page 563, passage 4](../../scans/p0588/b004.png)](../../scans/p0588/b004.png)

valid, as can be shown, for <img class="inline-scan" src="../../scans/p0588/i008.png" alt="Original inline notation, page 563" width="254" height="69" style="width:3.277em;height:auto;vertical-align:-0.168em"> from which, by replacing <i>x</i> by <img class="inline-scan" src="../scans/reflow-inline/p0588/i009-3.png" alt="Original inline notation, page 563" width="139" height="79" style="width:1.794em;height:auto;vertical-align:-0.258em"> we

[![Original typesetting, page 563](../scans/reflow-bands/p0588/b005-0.png)](../scans/reflow-bands/p0588/b005-0.png)

By means of the equation <img class="inline-scan" src="../scans/reflow-bands/p0588/b005-1.png" alt="Printed notation, page 563" width="826" height="59" style="width:10.658em;height:auto;vertical-align:-0.070em"> we now obtain the

[![Original typesetting, page 563](../scans/reflow-bands/p0588/b005-2.png)](../scans/reflow-bands/p0588/b005-2.png)

For further information we refer the reader to Chapter <img class="inline-scan" src="../../scans/p0588/i010.png" alt="Original inline notation, page 563" width="31" height="56" style="width:0.400em;height:auto;vertical-align:0.013em"> and to more

[![Original typesetting on page 563, passage 6](../../scans/p0588/b006.png)](../../scans/p0588/b006.png)

<img class="inline-scan" src="../../scans/p0588/i011.png" alt="Original inline notation, page 563" width="21" height="30" style="width:0.300em;height:auto;vertical-align:0.300em"> In a slightly different notation <img class="inline-scan" src="../../scans/p0588/i012.png" alt="Original inline notation, page 563" width="244" height="74" style="width:3.486em;height:auto;vertical-align:-0.329em"> the basic formula will be written

[![Original typesetting on page 563, passage 7](../../scans/p0588/b007.png)](../../scans/p0588/b007.png)

<img class="inline-scan" src="../../scans/p0588/i013.png" alt="Original inline notation, page 563" width="21" height="30" style="width:0.304em;height:auto;vertical-align:0.260em"> See, for example, <img class="inline-scan" src="../scans/p0588/i014.png" alt="Original inline notation, page 563" width="334" height="71" style="width:4.829em;height:auto;vertical-align:-0.318em"> *Theory and Application of Infinite Series,* <img class="inline-scan" src="../scans/p0588/i015.png" alt="Original inline notation, page 563" width="211" height="75" style="width:3.051em;height:auto;vertical-align:-0.246em"> Blackie <img class="inline-scan" src="../scans/reflow-bands/p0588/b008-0.png" alt="Printed notation, page 563" width="1085" height="74" style="width:15.593em;height:auto;vertical-align:-0.335em"> <em>Infinite Sequences</em> <img class="inline-scan" src="../scans/reflow-bands/p0588/b008-1.png" alt="Printed notation, page 563" width="113" height="56" style="width:1.624em;height:auto;vertical-align:-0.019em"> <em>Series,</em> Dover

[![Original typesetting, page 563](../scans/reflow-bands/p0588/b008-2.png)](../scans/reflow-bands/p0588/b008-2.png)

<a id="page-589"></a>

## Page 564

[Original page](../../scans/p0589.png)

[![Original typesetting on page 564, passage 1](../../scans/p0589/b001.png)](../../scans/p0589/b001.png)

### Problems {#chapter-07-s13}

[![Original typesetting on page 564, passage 3](../../scans/p0589/b003.png)](../../scans/p0589/b003.png)

<img class="inline-scan" src="../../scans/p0589/i001.png" alt="Original inline notation, page 564" width="58" height="56" style="width:0.773em;height:auto;vertical-align:-0.067em"> Use the result of Problem <img class="inline-scan" src="../../scans/p0589/i002.png" alt="Original inline notation, page 564" width="22" height="54" style="width:0.293em;height:auto;vertical-align:0.000em"> to obtain upper and lower bounds for

[![Original typesetting, page 564](../scans/reflow-bands/p0589/b004-0.png)](../scans/reflow-bands/p0589/b004-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0589/b004-1.png" alt="Printed notation, page 564" width="368" height="72" style="width:4.907em;height:auto;vertical-align:-0.245em"> is a monotonic increasing sequence with positive terms, when

[![Original typesetting, page 564](../scans/reflow-bands/p0589/b004-2.png)](../scans/reflow-bands/p0589/b004-2.png)

<img class="inline-scan" src="../../scans/p0589/i003.png" alt="Original inline notation, page 564" width="81" height="70" style="width:1.080em;height:auto;vertical-align:-0.240em"> Show that if decreasing sequences are allowed, then it is possible to

[![Original typesetting on page 564, passage 5](../../scans/p0589/b005.png)](../../scans/p0589/b005.png)

<a id="page-590"></a>

## Page 565

[Original page](../../scans/p0590.png)

[![Original typesetting on page 565, passage 1](../scans/p0590/b001.png)](../scans/p0590/b001.png)

<img class="inline-scan" src="../scans/p0590/i001.png" alt="Original inline notation, page 565" width="90" height="56" style="width:1.161em;height:auto;vertical-align:-0.013em"> Prove that if <img class="inline-scan" src="../scans/p0590/i002.png" alt="Original inline notation, page 565" width="113" height="73" style="width:1.458em;height:auto;vertical-align:-0.232em"> converges and if <img class="inline-scan" src="../scans/p0590/i003.png" alt="Original inline notation, page 565" width="411" height="73" style="width:5.303em;height:auto;vertical-align:-0.219em"> is a bounded monotonic sequence of numbers, then <img class="inline-scan" src="../scans/p0590/i004.png" alt="Original inline notation, page 565" width="176" height="75" style="width:2.271em;height:auto;vertical-align:-0.232em"> converges. Moreover, prove that if <img class="inline-scan" src="../scans/p0590/i005.png" alt="Original inline notation, page 565" width="128" height="55" style="width:1.652em;height:auto;vertical-align:-0.026em"> <img class="inline-scan" src="../scans/reflow-bands/p0590/b002-0.png" alt="Printed notation, page 565" width="178" height="76" style="width:2.297em;height:auto;vertical-align:-0.212em"> and if <img class="inline-scan" src="../scans/reflow-bands/p0590/b002-1.png" alt="Printed notation, page 565" width="323" height="76" style="width:4.168em;height:auto;vertical-align:-0.212em"> then <img class="inline-scan" src="../scans/reflow-bands/p0590/b002-2.png" alt="Printed notation, page 565" width="355" height="74" style="width:4.581em;height:auto;vertical-align:-0.199em">

<img class="inline-scan" src="../scans/p0590/i006.png" alt="Original inline notation, page 565" width="91" height="55" style="width:1.174em;height:auto;vertical-align:-0.013em"> A sequence <img class="inline-scan" src="../scans/p0590/i007.png" alt="Original inline notation, page 565" width="126" height="79" style="width:1.626em;height:auto;vertical-align:-0.232em"> is said to be of bounded variation if the series

[![Original typesetting on page 565, passage 3](../scans/p0590/b003.png)](../scans/p0590/b003.png)

<img class="inline-scan" src="../scans/p0590/i008.png" alt="Original inline notation, page 565" width="86" height="69" style="width:1.110em;height:auto;vertical-align:-0.155em"> Find a divergent infinite series <img class="inline-scan" src="../scans/p0590/i009.png" alt="Original inline notation, page 565" width="107" height="71" style="width:1.381em;height:auto;vertical-align:-0.206em"> whose elements <img class="inline-scan" src="../scans/p0590/i010.png" alt="Original inline notation, page 565" width="58" height="52" style="width:0.748em;height:auto;vertical-align:-0.194em"> constitute a sequence which is of bounded variation. <img class="inline-scan" src="../scans/p0590/i011.png" alt="Original inline notation, page 565" width="311" height="77" style="width:4.013em;height:auto;vertical-align:-0.271em"> the following generalization of Abel's convergence test (see page 515) due to Dedekind:

[![Original typesetting on page 565, passage 4](../scans/p0590/b004.png)](../scans/p0590/b004.png)

<img class="inline-scan" src="../scans/p0590/i013.png" alt="Original inline notation, page 565" width="95" height="68" style="width:1.226em;height:auto;vertical-align:-0.168em"> Prove the convergence of the following infinite series:

[![Original typesetting, page 565](../scans/reflow-bands/p0590/b005-0.png)](../scans/reflow-bands/p0590/b005-0.png)

for <img class="inline-scan" src="../scans/reflow-bands/p0590/b005-1.png" alt="Printed notation, page 565" width="42" height="37" style="width:0.542em;height:auto;vertical-align:0.021em"> any fixed real number.

<img class="inline-scan" src="../scans/p0590/i014.png" alt="Original inline notation, page 565" width="91" height="55" style="width:1.174em;height:auto;vertical-align:-0.052em"> Discuss the convergence or divergence of the following series:

[![Original typesetting on page 565, passage 6](../scans/p0590/b006.png)](../scans/p0590/b006.png)

<img class="inline-scan" src="../scans/p0590/i015.png" alt="Original inline notation, page 565" width="91" height="56" style="width:1.174em;height:auto;vertical-align:-0.026em"> Find the sums of the following derangements of the series

[![Original typesetting on page 565, passage 7](../scans/p0590/b007.png)](../scans/p0590/b007.png)

<a id="page-591"></a>

## Page 566

[Original page](../../scans/p0591.png)

[![Original typesetting, page 566](../scans/reflow-bands/p0591/b001-0.png)](../scans/reflow-bands/p0591/b001-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0591/b001-1.png" alt="Printed notation, page 566" width="59" height="58" style="width:0.770em;height:auto;vertical-align:-0.030em"> Prove that if <img class="inline-scan" src="../scans/reflow-bands/p0591/b001-2.png" alt="Printed notation, page 566" width="40" height="39" style="width:0.522em;height:auto;vertical-align:-0.017em"> is an arbitrary integer greater than <img class="inline-scan" src="../scans/reflow-bands/p0591/b001-3.png" alt="Printed notation, page 566" width="26" height="58" style="width:0.339em;height:auto;vertical-align:-0.043em">

[![Original typesetting, page 566](../scans/reflow-bands/p0591/b001-4.png)](../scans/reflow-bands/p0591/b001-4.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0591/i001-2.png" alt="Original inline notation, page 566" width="98" height="72" style="width:1.278em;height:auto;vertical-align:-0.235em"> is defined as follows:

[![Original typesetting on page 566, passage 2](../../scans/p0591/b002.png)](../../scans/p0591/b002.png)

and for every sufficiently large <img class="inline-scan" src="../../scans/p0591/i002.png" alt="Original inline notation, page 566" width="55" height="48" style="width:0.717em;height:auto;vertical-align:-0.157em"> the series <img class="inline-scan" src="../../scans/p0591/i003.png" alt="Original inline notation, page 566" width="112" height="74" style="width:1.461em;height:auto;vertical-align:-0.248em"> converges absolutely; if

[![Original typesetting, page 566](../scans/reflow-bands/p0591/b003-0.png)](../scans/reflow-bands/p0591/b003-0.png)

independent of <img class="inline-scan" src="../scans/reflow-bands/p0591/b003-1.png" alt="Printed notation, page 566" width="56" height="52" style="width:0.730em;height:auto;vertical-align:-0.188em"> the series <img class="inline-scan" src="../scans/reflow-bands/p0591/b003-2.png" alt="Printed notation, page 566" width="115" height="76" style="width:1.500em;height:auto;vertical-align:-0.253em"> does not converge absolutely.

[![Original typesetting, page 566](../scans/reflow-bands/p0591/b003-3.png)](../scans/reflow-bands/p0591/b003-3.png)

<img class="inline-scan" src="../scans/reflow-bands/p0591/b003-4.png" alt="Printed notation, page 566" width="58" height="58" style="width:0.757em;height:auto;vertical-align:-0.043em"> For what values of <img class="inline-scan" src="../scans/reflow-bands/p0591/b003-5.png" alt="Printed notation, page 566" width="40" height="35" style="width:0.522em;height:auto;vertical-align:0.009em"> do the following series converge?

[![Original typesetting, page 566](../scans/reflow-bands/p0591/b003-6.png)](../scans/reflow-bands/p0591/b003-6.png)

The series <img class="inline-scan" src="../scans/p0591/i004.png" alt="Original inline notation, page 566" width="169" height="74" style="width:2.204em;height:auto;vertical-align:-0.235em"> converges or diverges according as

[![Original typesetting on page 566, passage 4](../../scans/p0591/b004.png)](../../scans/p0591/b004.png)

<img class="inline-scan" src="../../scans/p0591/i005.png" alt="Original inline notation, page 566" width="90" height="56" style="width:1.174em;height:auto;vertical-align:-0.065em"> Derive the <img class="inline-scan" src="../../scans/p0591/i006.png" alt="Original inline notation, page 566" width="104" height="58" style="width:1.357em;height:auto;vertical-align:-0.039em"> root test from the test of Problem <img class="inline-scan" src="../../scans/p0591/i007.png" alt="Original inline notation, page 566" width="55" height="56" style="width:0.717em;height:auto;vertical-align:0.000em">

<img class="inline-scan" src="../scans/reflow-bands/p0591/b005-0.png" alt="Printed notation, page 566" width="93" height="57" style="width:1.213em;height:auto;vertical-align:-0.058em"> Prove the following comparison test: if the series <img class="inline-scan" src="../scans/reflow-bands/p0591/b005-1.png" alt="Printed notation, page 566" width="114" height="75" style="width:1.487em;height:auto;vertical-align:-0.227em"> of positive terms

[![Original typesetting, page 566](../scans/reflow-bands/p0591/b005-2.png)](../scans/reflow-bands/p0591/b005-2.png)

<a id="page-592"></a>

## Page 567

[Original page](../../scans/p0592.png)

from a certain term onward, the series <img class="inline-scan" src="../../scans/p0592/i001.png" alt="Original inline notation, page 567" width="113" height="74" style="width:1.443em;height:auto;vertical-align:-0.230em"> is absolutely convergent; if <img class="inline-scan" src="../../scans/p0592/i002.png" alt="Original inline notation, page 567" width="112" height="74" style="width:1.430em;height:auto;vertical-align:-0.230em"> diverges and

[![Original typesetting on page 567, passage 1](../../scans/p0592/b001.png)](../../scans/p0592/b001.png)

from a certain term onwards, the series <img class="inline-scan" src="../../scans/p0592/i003.png" alt="Original inline notation, page 567" width="114" height="74" style="width:1.455em;height:auto;vertical-align:-0.243em"> is not absolutely convergent.

[![Original typesetting on page 567, passage 2](../../scans/p0592/b002.png)](../../scans/p0592/b002.png)

The series <img class="inline-scan" src="../scans/p0592/i004.png" alt="Original inline notation, page 567" width="169" height="76" style="width:2.157em;height:auto;vertical-align:-0.243em"> converges or diverges according as

[![Original typesetting, page 567](../scans/reflow-bands/p0592/b003-0.png)](../scans/reflow-bands/p0592/b003-0.png)

some <img class="inline-scan" src="../scans/reflow-bands/p0592/b003-1.png" alt="Printed notation, page 567" width="182" height="60" style="width:2.323em;height:auto;vertical-align:-0.069em"> independent of <img class="inline-scan" src="../scans/reflow-bands/p0592/b003-2.png" alt="Printed notation, page 567" width="56" height="40" style="width:0.715em;height:auto;vertical-align:-0.044em">

[![Original typesetting, page 567](../scans/reflow-bands/p0592/b003-3.png)](../scans/reflow-bands/p0592/b003-3.png)

The series <img class="inline-scan" src="../../scans/p0592/i005.png" alt="Original inline notation, page 567" width="170" height="75" style="width:2.170em;height:auto;vertical-align:-0.230em"> converges or diverges according as

[![Original typesetting on page 567, passage 4](../../scans/p0592/b004.png)](../../scans/p0592/b004.png)

<b>14.</b> Prove Gauss's test:

[![Original typesetting, page 567](../scans/reflow-bands/p0592/b005-0.png)](../scans/reflow-bands/p0592/b005-0.png)

if <img class="inline-scan" src="../scans/reflow-bands/p0592/b005-1.png" alt="Printed notation, page 567" width="216" height="69" style="width:2.757em;height:auto;vertical-align:-0.133em"> diverges if <img class="inline-scan" src="../scans/reflow-bands/p0592/b005-2.png" alt="Printed notation, page 567" width="215" height="67" style="width:2.745em;height:auto;vertical-align:-0.146em">

[![Original typesetting, page 567](../scans/reflow-bands/p0592/b005-3.png)](../scans/reflow-bands/p0592/b005-3.png)

gence:

[![Original typesetting, page 567](../scans/reflow-bands/p0592/b005-4.png)](../scans/reflow-bands/p0592/b005-4.png)

<img class="inline-scan" src="../scans/reflow-bands/p0592/b005-5.png" alt="Printed notation, page 567" width="54" height="58" style="width:0.689em;height:auto;vertical-align:-0.004em"> The sequence <img class="inline-scan" src="../scans/reflow-bands/p0592/b005-6.png" alt="Printed notation, page 567" width="665" height="81" style="width:8.489em;height:auto;vertical-align:-0.298em"> is defined in the interval <img class="inline-scan" src="../scans/reflow-bands/p0592/b005-7.png" alt="Printed notation, page 567" width="340" height="65" style="width:4.340em;height:auto;vertical-align:-0.145em"> by the equations

[![Original typesetting on page 567, passage 6](../../scans/p0592/b006.png)](../../scans/p0592/b006.png)

<a id="page-593"></a>

## Page 568

[Original page](../../scans/p0593.png)

<img class="inline-scan" src="../scans/p0593/i001.png" alt="Original inline notation, page 568" width="89" height="70" style="width:1.148em;height:auto;vertical-align:-0.194em"> Prove that in the interval <img class="inline-scan" src="../scans/p0593/i002.png" alt="Original inline notation, page 568" width="339" height="64" style="width:4.374em;height:auto;vertical-align:-0.116em"> the sequence converges to a continuous limit.

<img class="inline-scan" src="../scans/p0593/i003.png" alt="Original inline notation, page 568" width="121" height="69" style="width:1.561em;height:auto;vertical-align:-0.194em"> Prove that the convergence is uniform. <img class="inline-scan" src="../scans/reflow-inline/p0593/i004-1.png" alt="Original inline notation, page 568" width="89" height="79" style="width:1.148em;height:auto;vertical-align:-0.310em"> Let <img class="inline-scan" src="../scans/reflow-inline/p0593/i004-3.png" alt="Original inline notation, page 568" width="155" height="79" style="width:2.000em;height:auto;vertical-align:-0.310em"> be continuous in the interval <img class="inline-scan" src="../scans/p0593/i005.png" alt="Original inline notation, page 568" width="363" height="63" style="width:4.684em;height:auto;vertical-align:-0.116em"> The sequence of functions <img class="inline-scan" src="../scans/reflow-inline/p0593/i006-2.png" alt="Original printed text, page 568" width="162" height="78" style="width:2.090em;height:auto;vertical-align:-0.297em"> is defined by

[![Original typesetting on page 568, passage 1](../../scans/p0593/b001.png)](../../scans/p0593/b001.png)

Prove that in any fixed interval <img class="inline-scan" src="../scans/p0593/i008.png" alt="Original inline notation, page 568" width="347" height="62" style="width:4.477em;height:auto;vertical-align:-0.129em"> the sequence converges uniformly

[![Original typesetting on page 568, passage 2](../../scans/p0593/b002.png)](../../scans/p0593/b002.png)

derivatives in the interval <img class="inline-scan" src="../scans/p0593/i009.png" alt="Original inline notation, page 568" width="363" height="65" style="width:4.684em;height:auto;vertical-align:-0.129em"> Prove that if <img class="inline-scan" src="../scans/p0593/i010.png" alt="Original inline notation, page 568" width="162" height="80" style="width:2.090em;height:auto;vertical-align:-0.310em"> converges at each point of the interval and the inequality <img class="inline-scan" src="../scans/reflow-bands/p0593/b003-0.png" alt="Printed notation, page 568" width="417" height="82" style="width:5.381em;height:auto;vertical-align:-0.315em"> (where <img class="inline-scan" src="../scans/reflow-bands/p0593/b003-1.png" alt="Printed notation, page 568" width="82" height="57" style="width:1.058em;height:auto;vertical-align:-0.018em"> is a constant) is satisfied for all values of <img class="inline-scan" src="../scans/reflow-bands/p0593/b003-2.png" alt="Printed notation, page 568" width="267" height="69" style="width:3.445em;height:auto;vertical-align:-0.185em"> then the convergence is uniform.

[![Original typesetting, page 568](../scans/reflow-bands/p0593/b003-3.png)](../scans/reflow-bands/p0593/b003-3.png)

<img class="inline-scan" src="../../scans/p0593/i011.png" alt="Original inline notation, page 568" width="181" height="59" style="width:2.335em;height:auto;vertical-align:-0.052em"> any fixed number.

[![Original typesetting on page 568, passage 4](../../scans/p0593/b004.png)](../../scans/p0593/b004.png)

<img class="inline-scan" src="../../scans/p0593/i012.png" alt="Original inline notation, page 568" width="58" height="56" style="width:0.748em;height:auto;vertical-align:-0.039em"> Find the regions in which the following series are convergent:

[![Original typesetting on page 568, passage 5](../../scans/p0593/b005.png)](../../scans/p0593/b005.png)

series converges, and for any smaller value of <img class="inline-scan" src="../../scans/p0593/i013.png" alt="Original inline notation, page 568" width="39" height="36" style="width:0.503em;height:auto;vertical-align:0.026em"> the series diverges.

[![Original typesetting on page 568, passage 6](../../scans/p0593/b006.png)](../../scans/p0593/b006.png)

<a id="page-594"></a>

## Page 569

[Original page](../../scans/p0594.png)

[![Original typesetting on page 569, passage 1](../scans/p0594/b001.png)](../scans/p0594/b001.png)

<img class="inline-scan" src="../scans/p0594/i001.png" alt="Original inline notation, page 569" width="53" height="56" style="width:0.691em;height:auto;vertical-align:-0.013em"> If the interval of convergence of the power series <img class="inline-scan" src="../scans/reflow-inline/p0594/i002-1.png" alt="Original inline notation, page 569" width="191" height="74" style="width:2.491em;height:auto;vertical-align:-0.222em"> is <img class="inline-scan" src="../scans/reflow-inline/p0594/i002-3.png" alt="Original inline notation, page 569" width="250" height="74" style="width:3.261em;height:auto;vertical-align:-0.222em"> and that of <img class="inline-scan" src="../scans/reflow-bands/p0594/b002-0.png" alt="Printed notation, page 569" width="574" height="74" style="width:7.487em;height:auto;vertical-align:-0.240em"> where <img class="inline-scan" src="../scans/reflow-bands/p0594/b002-1.png" alt="Printed notation, page 569" width="232" height="72" style="width:3.026em;height:auto;vertical-align:-0.240em"> what is the interval of convergence

[![Original typesetting, page 569](../scans/reflow-bands/p0594/b002-2.png)](../scans/reflow-bands/p0594/b002-2.png)

<img class="inline-scan" src="../scans/reflow-bands/p0594/b002-3.png" alt="Printed notation, page 569" width="685" height="77" style="width:8.887em;height:auto;vertical-align:-0.265em"> converges, then

[![Original typesetting, page 569](../scans/reflow-bands/p0594/b002-4.png)](../scans/reflow-bands/p0594/b002-4.png)

<img class="inline-scan" src="../scans/reflow-bands/p0594/b002-5.png" alt="Printed notation, page 569" width="685" height="77" style="width:8.839em;height:auto;vertical-align:-0.250em"> diverges,

[![Original typesetting, page 569](../scans/reflow-bands/p0594/b002-6.png)](../scans/reflow-bands/p0594/b002-6.png)

If <img class="inline-scan" src="../scans/reflow-inline/p0594/i003-2.png" alt="Original inline notation, page 569" width="207" height="73" style="width:2.700em;height:auto;vertical-align:-0.222em"> converges, then <img class="inline-scan" src="../scans/p0594/i004.png" alt="Original inline notation, page 569" width="179" height="73" style="width:2.335em;height:auto;vertical-align:-0.222em"> converges uniformly for <img class="inline-scan" src="../scans/p0594/i005.png" alt="Original inline notation, page 569" width="384" height="65" style="width:5.009em;height:auto;vertical-align:-0.117em">

[![Original typesetting on page 569, passage 3](../scans/p0594/b003.png)](../scans/p0594/b003.png)

<img class="inline-scan" src="../scans/p0594/i006.png" alt="Original inline notation, page 569" width="90" height="59" style="width:1.174em;height:auto;vertical-align:-0.026em"> By multiplication of power series prove that

[![Original typesetting on page 569, passage 4](../scans/p0594/b004.png)](../scans/p0594/b004.png)

<img class="inline-scan" src="../scans/p0594/i007.png" alt="Original inline notation, page 569" width="57" height="57" style="width:0.743em;height:auto;vertical-align:-0.052em"> Using the binomial series, calculate <img class="inline-scan" src="../scans/p0594/i008.png" alt="Original inline notation, page 569" width="101" height="74" style="width:1.317em;height:auto;vertical-align:0.000em"> to four decimal places. 8. Let <img class="inline-scan" src="../scans/reflow-inline/p0594/i009-3.png" alt="Original inline notation, page 569" width="71" height="68" style="width:0.926em;height:auto;vertical-align:-0.196em"> be any sequence of real numbers, and <img class="inline-scan" src="../scans/p0594/i010.png" alt="Original inline notation, page 569" width="47" height="55" style="width:0.613em;height:auto;vertical-align:-0.026em"> the set of all limit points

[![Original typesetting on page 569, passage 5](../scans/p0594/b005.png)](../scans/p0594/b005.png)

<img class="inline-scan" src="../scans/p0594/i011.png" alt="Original inline notation, page 569" width="58" height="54" style="width:0.757em;height:auto;vertical-align:-0.013em"> Prove that for every positive <img class="inline-scan" src="../scans/p0594/i012.png" alt="Original inline notation, page 569" width="26" height="30" style="width:0.339em;height:auto;vertical-align:0.026em"> there is a polynomial in <img class="inline-scan" src="../scans/p0594/i013.png" alt="Original inline notation, page 569" width="37" height="35" style="width:0.483em;height:auto;vertical-align:0.013em"> which represents <img class="inline-scan" src="../scans/p0594/i014.png" alt="Original printed text, page 569" width="395" height="88" style="width:5.152em;height:auto;vertical-align:-0.183em"> the interval <img class="inline-scan" src="../scans/reflow-inline/p0594/i015-2.png" alt="Original printed text, page 569" width="338" height="63" style="width:4.409em;height:auto;vertical-align:-0.104em"> with an error less than <img class="inline-scan" src="../scans/reflow-inline/p0594/i017-2.png" alt="Original printed text, page 569" width="44" height="57" style="width:0.574em;height:auto;vertical-align:-0.026em">

3. By setting <img class="inline-scan" src="../scans/reflow-inline/p0594/i018-3.png" alt="Original printed text, page 569" width="361" height="84" style="width:4.709em;height:auto;vertical-align:-0.287em"> in Problem 2. prove that for every positive <img class="inline-scan" src="../scans/reflow-inline/p0594/i021-2.png" alt="Original printed text, page 569" width="27" height="79" style="width:0.352em;height:auto;vertical-align:-0.287em"> there is a polynomial in <img class="inline-scan" src="../scans/p0594/i022.png" alt="Original inline notation, page 569" width="24" height="47" style="width:0.313em;height:auto;vertical-align:-0.026em"> which represents <img class="inline-scan" src="../scans/p0594/i023.png" alt="Original inline notation, page 569" width="55" height="73" style="width:0.717em;height:auto;vertical-align:-0.313em"> in the interval <img class="inline-scan" src="../scans/p0594/i024.png" alt="Original inline notation, page 569" width="384" height="64" style="width:5.009em;height:auto;vertical-align:-0.130em"> with an error less than <img class="inline-scan" src="../scans/reflow-inline/p0594/i025-2.png" alt="Original printed text, page 569" width="44" height="57" style="width:0.574em;height:auto;vertical-align:-0.026em">

<img class="inline-scan" src="../scans/p0594/i026.png" alt="Original inline notation, page 569" width="184" height="70" style="width:2.400em;height:auto;vertical-align:-0.170em"> Prove that if <img class="inline-scan" src="../scans/p0594/i027.png" alt="Original inline notation, page 569" width="140" height="79" style="width:1.826em;height:auto;vertical-align:-0.300em"> is continuous for <img class="inline-scan" src="../scans/p0594/i028.png" alt="Original inline notation, page 569" width="363" height="68" style="width:4.735em;height:auto;vertical-align:-0.157em"> then for every <img class="inline-scan" src="../scans/p0594/i029.png" alt="Original inline notation, page 569" width="181" height="58" style="width:2.361em;height:auto;vertical-align:-0.039em"> there exists a polygonal function <img class="inline-scan" src="../scans/p0594/i030.png" alt="Original inline notation, page 569" width="129" height="70" style="width:1.683em;height:auto;vertical-align:-0.183em"> (that is, a continuous function whose graph consists of a finite number of rectilinear segments meeting at comers)

[![Original typesetting on page 569, passage 6](../scans/p0594/b006.png)](../scans/p0594/b006.png)

<img class="inline-scan" src="../scans/p0594/i031.png" alt="Original inline notation, page 569" width="87" height="69" style="width:1.135em;height:auto;vertical-align:-0.170em"> Prove that every polygonal function <img class="inline-scan" src="../scans/p0594/i032.png" alt="Original inline notation, page 569" width="129" height="69" style="width:1.683em;height:auto;vertical-align:-0.170em"> can be represented by a sum <img class="inline-scan" src="../scans/reflow-bands/p0594/b007-0.png" alt="Printed notation, page 569" width="995" height="82" style="width:12.978em;height:auto;vertical-align:-0.318em"> where the <img class="inline-scan" src="../scans/reflow-bands/p0594/b007-1.png" alt="Printed notation, page 569" width="112" height="71" style="width:1.461em;height:auto;vertical-align:-0.188em"> are the abscissae of the comers.

[![Original typesetting on page 569, passage 8](../scans/p0594/b008.png)](../scans/p0594/b008.png)

<i>x</i> in the interval <img class="inline-scan" src="../scans/reflow-inline/p0594/i033-3.png" alt="Original printed text, page 569" width="363" height="64" style="width:4.735em;height:auto;vertical-align:-0.104em">

<em>Hint:</em> Approximate <img class="inline-scan" src="../scans/reflow-bands/p0594/b009-0.png" alt="Printed notation, page 569" width="143" height="82" style="width:1.865em;height:auto;vertical-align:-0.330em"> by linear combinations of the form <img class="inline-scan" src="../scans/reflow-bands/p0594/b009-1.png" alt="Printed notation, page 569" width="360" height="75" style="width:4.696em;height:auto;vertical-align:-0.213em">

[![Original typesetting, page 569](../scans/reflow-bands/p0594/b009-2.png)](../scans/reflow-bands/p0594/b009-2.png)

<a id="page-595"></a>

## Page 570

[Original page](../../scans/p0595.png)

<img class="inline-scan" src="../../scans/p0595/i001.png" alt="Original inline notation, page 570" width="56" height="56" style="width:0.723em;height:auto;vertical-align:-0.026em"> Prove that the following infinite products converge:

[![Original typesetting on page 570, passage 1](../../scans/p0595/b001.png)](../../scans/p0595/b001.png)

8. Prove the identity

[![Original typesetting, page 570](../scans/reflow-bands/p0595/b002-0.png)](../scans/reflow-bands/p0595/b002-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0595/b002-1.png" alt="Printed notation, page 570" width="114" height="60" style="width:1.471em;height:auto;vertical-align:-0.031em"> Consider all the natural numbers which represented in the decimal

[![Original typesetting, page 570](../scans/reflow-bands/p0595/b002-2.png)](../scans/reflow-bands/p0595/b002-2.png)

<img class="inline-scan" src="../scans/reflow-bands/p0595/b002-3.png" alt="Printed notation, page 570" width="221" height="71" style="width:2.852em;height:auto;vertical-align:-0.199em"> Prove that for <img class="inline-scan" src="../scans/reflow-bands/p0595/b002-4.png" alt="Printed notation, page 570" width="205" height="68" style="width:2.645em;height:auto;vertical-align:-0.173em">

[![Original typesetting, page 570](../scans/reflow-bands/p0595/b002-5.png)](../scans/reflow-bands/p0595/b002-5.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0595/b002-6.png" alt="Printed notation, page 570" width="108" height="72" style="width:1.394em;height:auto;vertical-align:-0.198em"> is the Zeta function defined on <img class="inline-scan" src="../scans/reflow-bands/p0595/b002-7.png" alt="Printed notation, page 570" width="221" height="79" style="width:2.852em;height:auto;vertical-align:-0.301em">

[![Original typesetting, page 570](../scans/reflow-bands/p0595/b002-8.png)](../scans/reflow-bands/p0595/b002-8.png)

<img class="inline-scan" src="../scans/p0595/i003.png" alt="Original inline notation, page 570" width="91" height="56" style="width:1.187em;height:auto;vertical-align:-0.039em"> *Integral test for convergence*

[![Original typesetting on page 570, passage 3](../../scans/p0595/b003.png)](../../scans/p0595/b003.png)

both diverge.

[![Original typesetting on page 570, passage 4](../../scans/p0595/b004.png)](../../scans/p0595/b004.png)
