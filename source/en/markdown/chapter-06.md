# Chapter 6. Numerical Methods

<a id="page-506"></a>

## Page 481

[Original page](../../scans/p0506.png)

The task of solving an analytical problem always remains uncompleted. The proof of the existence and of some basic properties of the solution is usually considered satisfactory, but relevant questions always remain to be answered. Thus, when the solution is defined by a limit process, for example by an integral, the problem arises of actually finding approximations to this limit and of estimating the accuracy of these approximations. Not only are such questions of basic importance theoretically but they are also inevitable, if we wish to apply analysis to the description and control of natural phenomena which in principle can be described only in an approximate manner.

Accordingly it is a great challenge to carry the solution to the point where numerical answers and estimates of their accuracy come into reach.

Recently, with the advent of high-speed automatic computing machines, theoretical and practical aspects of “numerical analysis” have received a great stimulus; they are presented in a variety of textbooks.¹ For centuries, however, many of the foremost mathematicians, such as Newton, Euler, and, in particular, Gauss, have greatly contributed to numerical methods.

In this volume we cannot present numerical analysis in a comprehensive way, but at least we shall discuss some of the simple classical results.

¹ See for example, Hildebrand, *Introduction to Numerical Analysis*, McGraw-Hill Book Co., 1956; Householder, *Principles of Numerical Analysis*, McGraw-Hill Book Co., 1953; and Whittaker and Robinson, *The Calculus of Observations*, Blackie and Sons, Ltd., 1929.

<a id="page-507"></a>

## Page 482

[Original page](../../scans/p0507.png)

### 6.1 Computation of Integrals {#chapter-06-s1}

Although the existence of the integral of a (continuous) function is assured by the theory of Chapter <img class="inline-scan" src="../../scans/p0507/i001.png" alt="Original inline notation, page 482" width="59" height="74" style="width:0.708em;height:auto;vertical-align:-0.144em"> the evaluation of such an integral or <img class="inline-scan" src="../scans/reflow-inline/p0507/i002-2.png" alt="Original inline notation, page 482" width="504" height="87" style="width:6.048em;height:auto;vertical-align:-0.288em"> cannot be effected by elementary functions except in relatively rare cases. We must therefore devise methods for numerical integration and for estimating the accuracy of the numerical approximation.

To compute approximately the integral

[![Original typesetting on page 482, passage 2](../../scans/p0507/b002.png)](../../scans/p0507/b002.png)

with <img class="inline-scan" src="../scans/reflow-inline/p0507/i003-2.png" alt="Original inline notation, page 482" width="227" height="75" style="width:2.724em;height:auto;vertical-align:-0.156em"> we subdivide the interval <img class="inline-scan" src="../scans/reflow-inline/p0507/i004-1.png" alt="Original inline notation, page 482" width="370" height="75" style="width:4.440em;height:auto;vertical-align:-0.156em"> into <i>n</i> equal parts, each

[![Original typesetting on page 482, passage 3](../../scans/p0507/b003.png)](../../scans/p0507/b003.png)

the problem of computing the integral <img class="inline-scan" src="../../scans/p0507/i005.png" alt="Original inline notation, page 482" width="48" height="60" style="width:0.576em;height:auto;vertical-align:-0.012em"> is reduced to that of obtaining good approximations for the areas <img class="inline-scan" src="../../scans/p0507/i006.png" alt="Original inline notation, page 482" width="67" height="81" style="width:0.804em;height:auto;vertical-align:-0.264em"> of strips of width <img class="inline-scan" src="../../scans/p0507/i007.png" alt="Original inline notation, page 482" width="39" height="62" style="width:0.468em;height:auto;vertical-align:0.000em"> into which we have dissected the entire area, represented by <img class="inline-scan" src="../../scans/p0507/i008.png" alt="Original inline notation, page 482" width="60" height="60" style="width:0.720em;height:auto;vertical-align:0.000em">

[![Original typesetting on page 482, passage 4](../../scans/p0507/b004.png)](../../scans/p0507/b004.png)

The most direct approximation, paraphrasing the original definition of the integral, yields the relation

[![Original typesetting on page 482, passage 5](../../scans/p0507/b005.png)](../../scans/p0507/b005.png)

where for abbreviation we set

[![Original typesetting on page 482, passage 6](../../scans/p0507/b006.png)](../../scans/p0507/b006.png)

<img class="inline-scan" src="../../scans/p0507/i009.png" alt="Original inline notation, page 482" width="21" height="31" style="width:0.286em;height:auto;vertical-align:0.245em"> The word "quadrature" indicates the process of "squaring", that is, of measuring an area inside a curve by finding a square having the same area (as in the problem

[![Original typesetting on page 482, passage 7](../scans/p0507/b007.png)](../scans/p0507/b007.png)

<a id="page-508"></a>

## Page 483

[Original page](../../scans/p0508.png)

Here (and throughout this chapter) the symbol <img class="inline-scan" src="../scans/reflow-inline/p0508/i001-1.png" alt="Original inline notation, page 483" width="68" height="84" style="width:0.816em;height:auto;vertical-align:-0.300em"> means <img class="inline-scan" src="../scans/reflow-inline/p0508/i001-3.png" alt="Original inline notation, page 483" width="344" height="84" style="width:4.128em;height:auto;vertical-align:-0.300em"> mately equal."

To estimate the accuracy or "error" of this approximation, we assume that <i>f</i>(<i>x</i>) is continuous with a uniformly bounded derivative on the interval <img class="inline-scan" src="../scans/p0508/i003.png" alt="Original inline notation, page 483" width="904" height="89" style="width:10.848em;height:auto;vertical-align:-0.276em"> Then it can be proved easily (see Problem <img class="inline-scan" src="../scans/reflow-bands/p0508/b001-0.png" alt="Printed notation, page 483" width="478" height="86" style="width:5.706em;height:auto;vertical-align:-0.290em"> that

[![Original typesetting, page 483](../scans/reflow-bands/p0508/b001-1.png)](../scans/reflow-bands/p0508/b001-1.png)

Thus the accuracy of the approximation of the integral by the finite sum is of the order <img class="inline-scan" src="../../scans/p0508/i004.png" alt="Original inline notation, page 483" width="40" height="62" style="width:0.480em;height:auto;vertical-align:-0.012em"> of the "mesh width" in the terminology of Chapter

[![Original typesetting on page 483, passage 2](../../scans/p0508/b002.png)](../../scans/p0508/b002.png)

A better approximation is obtained with hardly more effort if we approximate the areas <img class="inline-scan" src="../../scans/p0508/i005.png" alt="Original inline notation, page 483" width="68" height="81" style="width:0.816em;height:auto;vertical-align:-0.264em"> not by rectangular strips but by the slender trapezoids, as in Fig. <img class="inline-scan" src="../../scans/p0508/i006.png" alt="Original inline notation, page 483" width="163" height="61" style="width:1.956em;height:auto;vertical-align:-0.024em"> The approximation formula (trapezoid formula) is then

[![Original typesetting on page 483, passage 3](../../scans/p0508/b003.png)](../../scans/p0508/b003.png)

since every function value except the first and the last appears twice.

An approximation which is generally slightly more precise than that of the trapezoid formula is that in which the <img class="inline-scan" src="../../scans/p0508/i007.png" alt="Original inline notation, page 483" width="106" height="62" style="width:1.272em;height:auto;vertical-align:-0.012em"> strip is approximated by a trapezoid bounded above by the tangent to the curve at the <img class="inline-scan" src="../scans/reflow-bands/p0508/b004-0.png" alt="Printed notation, page 483" width="733" height="87" style="width:8.796em;height:auto;vertical-align:-0.269em"> of the interval <img class="inline-scan" src="../scans/reflow-bands/p0508/b004-1.png" alt="Printed notation, page 483" width="519" height="83" style="width:6.228em;height:auto;vertical-align:-0.269em"> The area of this trapezoid is simply

[![Original typesetting on page 483, passage 5](../../scans/p0508/b005.png)](../../scans/p0508/b005.png)

and we obtain by addition the *tangent formula,*

[![Original typesetting on page 483, passage 6](../../scans/p0508/b006.png)](../../scans/p0508/b006.png)

As we shall see on <img class="inline-scan" src="../scans/p0508/i008.png" alt="Original inline notation, page 483" width="229" height="83" style="width:2.748em;height:auto;vertical-align:-0.288em"> the accuracy of this approximation is of order <img class="inline-scan" src="../scans/reflow-bands/p0508/b007-0.png" alt="Printed notation, page 483" width="70" height="65" style="width:0.840em;height:auto;vertical-align:-0.028em"> when the second derivative <img class="inline-scan" src="../scans/reflow-bands/p0508/b007-1.png" alt="Printed notation, page 483" width="187" height="86" style="width:2.244em;height:auto;vertical-align:-0.292em"> continuous in the interval <img class="inline-scan" src="../scans/reflow-bands/p0508/b007-2.png" alt="Printed notation, page 483" width="358" height="77" style="width:4.296em;height:auto;vertical-align:-0.160em"> and <img class="inline-scan" src="../scans/reflow-bands/p0508/b007-3.png" alt="Printed notation, page 483" width="461" height="93" style="width:5.532em;height:auto;vertical-align:-0.316em"> with some constant bound <img class="inline-scan" src="../scans/reflow-bands/p0508/b007-4.png" alt="Printed notation, page 483" width="128" height="76" style="width:1.536em;height:auto;vertical-align:-0.160em">

Finally, we mention the famous approximation of *Simpson,* which with little additional effort yields a much more accurate approximation

<a id="page-509"></a>

## Page 484

[Original page](../../scans/p0509.png)

[![Figure 6.1](../scans/reflow-figures/0509-001-01.png)](../scans/reflow-figures/0509-001-01.png)

**Figure 6.1** (*a*) The trapezoid formula. (*b*) The tangent formula.

<a id="page-510"></a>

## Page 485

[Original page](../../scans/p0510.png)

[![Figure 6.2](../scans/reflow-figures/0510-001-01.png)](../scans/reflow-figures/0510-001-01.png)

**Figure 6.2** Simpson’s rule.

if the fourth derivative of *f* exists and is uniformly bounded in the interval:

[![Original equation](../scans/reflow-figures/0510-001-02.png)](../scans/reflow-figures/0510-001-02.png)

with <img class="inline-scan" src="../scans/reflow-inline/p0510/i001-2.png" alt="Original inline notation, page 485" width="109" height="79" style="width:1.282em;height:auto;vertical-align:-0.212em"> a constant. Simpson's formula for <img class="inline-scan" src="../scans/reflow-inline/p0510/i002-1.png" alt="Original inline notation, page 485" width="275" height="62" style="width:3.235em;height:auto;vertical-align:-0.035em"> is

[![Original typesetting on page 485, passage 2](../../scans/p0510/b002.png)](../../scans/p0510/b002.png)

The formula is easily obtained if we approximate the region composed

[![Original typesetting on page 485, passage 3](../../scans/p0510/b003.png)](../../scans/p0510/b003.png)

the parabola which agrees with <i>f</i> at the three abscissae <img class="inline-scan" src="../scans/reflow-inline/p0510/i006-2.png" alt="Original printed text, page 485" width="157" height="82" style="width:1.847em;height:auto;vertical-align:-0.235em">

<img class="inline-scan" src="../scans/reflow-bands/p0510/b004-0.png" alt="Printed notation, page 485" width="1323" height="86" style="width:15.565em;height:auto;vertical-align:-0.239em"> (see Fig. <img class="inline-scan" src="../scans/reflow-bands/p0510/b004-1.png" alt="Printed notation, page 485" width="151" height="80" style="width:1.776em;height:auto;vertical-align:-0.180em"> Newton's interpolation formula <img class="inline-scan" src="../scans/reflow-bands/p0510/b004-2.png" alt="Printed notation, page 485" width="278" height="89" style="width:3.271em;height:auto;vertical-align:-0.288em"> yields the equation of this parabola:

[![Original typesetting, page 485](../scans/reflow-bands/p0510/b004-3.png)](../scans/reflow-bands/p0510/b004-3.png)

hence we have the approximation

[![Original typesetting on page 485, passage 5](../../scans/p0510/b005.png)](../../scans/p0510/b005.png)

<a id="page-511"></a>

## Page 486

[Original page](../../scans/p0511.png)

The formula is now obtained for even <img class="inline-scan" src="../../scans/p0511/i001.png" alt="Original inline notation, page 486" width="268" height="60" style="width:3.122em;height:auto;vertical-align:-0.023em"> by adding all these

[![Original typesetting on page 486, passage 1](../../scans/p0511/b001.png)](../../scans/p0511/b001.png)

pairs of strips.

[![Original typesetting on page 486, passage 2](../../scans/p0511/b002.png)](../../scans/p0511/b002.png)

It is not difficult to estimate the accuracy of our approximations. Each quadrature proceeds by approximating the <img class="inline-scan" src="../scans/p0511/i005.png" alt="Original inline notation, page 486" width="664" height="84" style="width:7.736em;height:auto;vertical-align:-0.280em"> interval by an easily integrated function <img class="inline-scan" src="../../scans/p0511/i006.png" alt="Original inline notation, page 486" width="143" height="80" style="width:1.666em;height:auto;vertical-align:-0.198em"> (a polynomial). An estimate for the error in the integration formula can thus be

[![Original typesetting, page 486](../scans/reflow-bands/p0511/b003-0.png)](../scans/reflow-bands/p0511/b003-0.png)

In the tangent formula <img class="inline-scan" src="../scans/reflow-bands/p0511/b003-1.png" alt="Printed notation, page 486" width="288" height="87" style="width:3.355em;height:auto;vertical-align:-0.308em"> we replaced <img class="inline-scan" src="../scans/reflow-bands/p0511/b003-2.png" alt="Printed notation, page 486" width="152" height="85" style="width:1.771em;height:auto;vertical-align:-0.284em"> in the interval

[![Original typesetting, page 486](../scans/reflow-bands/p0511/b003-3.png)](../scans/reflow-bands/p0511/b003-3.png)

By Taylor's theorem with Lagrange's form of the remainder

[![Original typesetting on page 486, passage 4](../../scans/p0511/b004.png)](../../scans/p0511/b004.png)

one strip is estimated by

[![Original typesetting on page 486, passage 5](../../scans/p0511/b005.png)](../../scans/p0511/b005.png)

For the total error in the tangent formula contributed by the various <img class="inline-scan" src="../scans/reflow-inline/p0511/i010-1.png" alt="Original printed text, page 486" width="324" height="66" style="width:3.775em;height:auto;vertical-align:-0.035em"> we find then the upper bound

[![Original typesetting on page 486, passage 6](../../scans/p0511/b006.png)](../../scans/p0511/b006.png)

<img class="inline-scan" src="../../scans/p0511/i013.png" alt="Original inline notation, page 486" width="21" height="31" style="width:0.290em;height:auto;vertical-align:0.221em"> This is the total error inherent in using the approximating formula, the so-called truncation error; in practice, additional error arises because of round off in the computation. The total effect of round-off errors increases most likely with the number of steps taken, that is, with decreasing <img class="inline-scan" src="../../scans/p0511/i014.png" alt="Original inline notation, page 486" width="53" height="62" style="width:0.731em;height:auto;vertical-align:-0.138em"> whereas the truncation error decreases.

<a id="page-512"></a>

## Page 487

[Original page](../../scans/p0512.png)

[![Original typesetting on page 487, passage 1](../../scans/p0512/b001.png)](../../scans/p0512/b001.png)

We use this derivation as a model for estimating the error in the other quadrature formulas. In the trapezoidal rule <img class="inline-scan" src="../../scans/p0512/i001.png" alt="Original inline notation, page 487" width="95" height="79" style="width:1.175em;height:auto;vertical-align:-0.223em"> we approximate <img class="inline-scan" src="../scans/p0512/i002.png" alt="Original inline notation, page 487" width="245" height="85" style="width:3.031em;height:auto;vertical-align:-0.322em"> the interval <img class="inline-scan" src="../../scans/p0512/i003.png" alt="Original inline notation, page 487" width="296" height="85" style="width:3.662em;height:auto;vertical-align:-0.235em"> by the linear interpolation polynomial

[![Original typesetting on page 487, passage 2](../../scans/p0512/b002.png)](../../scans/p0512/b002.png)

From the error estimate for the remainder in the interpolation formula

[![Original typesetting on page 487, passage 3](../../scans/p0512/b003.png)](../../scans/p0512/b003.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0512/i004-2.png" alt="Original printed text, page 487" width="37" height="71" style="width:0.458em;height:auto;vertical-align:-0.062em"> lies between <img class="inline-scan" src="../scans/reflow-inline/p0512/i005-2.png" alt="Original printed text, page 487" width="137" height="85" style="width:1.695em;height:auto;vertical-align:-0.247em"> and <img class="inline-scan" src="../scans/reflow-inline/p0512/i005-4.png" alt="Original printed text, page 487" width="86" height="85" style="width:1.064em;height:auto;vertical-align:-0.247em"> Hence the absolute value of the error

[![Original typesetting on page 487, passage 4](../../scans/p0512/b004.png)](../../scans/p0512/b004.png)

and the total error is then at most <img class="inline-scan" src="../../scans/p0512/i008.png" alt="Original inline notation, page 487" width="40" height="41" style="width:0.493em;height:auto;vertical-align:-0.025em"> times this quantity:

[![Original typesetting on page 487, passage 5](../../scans/p0512/b005.png)](../../scans/p0512/b005.png)

The same technique can be applied to Simpson's rule <img class="inline-scan" src="../../scans/p0512/i009.png" alt="Original inline notation, page 487" width="114" height="79" style="width:1.410em;height:auto;vertical-align:-0.223em"> taking for <img class="inline-scan" src="../scans/reflow-inline/p0512/i010-1.png" alt="Original printed text, page 487" width="143" height="89" style="width:1.769em;height:auto;vertical-align:-0.235em"> the quadratic polynomial agreeing with <img class="inline-scan" src="../scans/reflow-inline/p0512/i012-2.png" alt="Original printed text, page 487" width="58" height="84" style="width:0.718em;height:auto;vertical-align:-0.260em"> in the points <img class="inline-scan" src="../scans/reflow-inline/p0512/i013-2.png" alt="Original printed text, page 487" width="285" height="84" style="width:3.526em;height:auto;vertical-align:-0.272em"> <img class="inline-scan" src="../scans/reflow-bands/p0512/b006-0.png" alt="Printed notation, page 487" width="411" height="86" style="width:5.052em;height:auto;vertical-align:-0.251em"> to an error <img class="inline-scan" src="../scans/reflow-bands/p0512/b006-1.png" alt="Printed notation, page 487" width="404" height="84" style="width:4.966em;height:auto;vertical-align:-0.263em"> of the order <img class="inline-scan" src="../scans/reflow-bands/p0512/b006-2.png" alt="Printed notation, page 487" width="88" height="65" style="width:1.082em;height:auto;vertical-align:-0.030em"> Actually, however, the error estimate can be improved by one order of magnitude by

[![Original typesetting on page 487, passage 7](../../scans/p0512/b007.png)](../../scans/p0512/b007.png)

in the interval <img class="inline-scan" src="../scans/p0512/i014.png" alt="Original inline notation, page 487" width="349" height="83" style="width:4.318em;height:auto;vertical-align:-0.260em"> than the quadratic one, and still has the same integral, thus leading to the same approximation formula <img class="inline-scan" src="../../scans/p0512/i015.png" alt="Original inline notation, page 487" width="92" height="79" style="width:1.138em;height:auto;vertical-align:-0.235em"> for the integral <i>J</i>. We simply use the interpolation polynomial which agrees with <img class="inline-scan" src="../scans/reflow-bands/p0512/b008-0.png" alt="Printed notation, page 487" width="153" height="85" style="width:1.893em;height:auto;vertical-align:-0.215em"> at the points <img class="inline-scan" src="../scans/reflow-bands/p0512/b008-1.png" alt="Printed notation, page 487" width="441" height="65" style="width:5.456em;height:auto;vertical-align:-0.240em"> and for which <img class="inline-scan" src="../scans/reflow-bands/p0512/b008-2.png" alt="Printed notation, page 487" width="522" height="90" style="width:6.458em;height:auto;vertical-align:-0.265em"> it

[![Original typesetting, page 487](../scans/reflow-bands/p0512/b008-3.png)](../scans/reflow-bands/p0512/b008-3.png)

Here the first three terms represent the quadratic interpolation polynomial agreeing with <img class="inline-scan" src="../scans/reflow-bands/p0512/b008-4.png" alt="Printed notation, page 487" width="60" height="85" style="width:0.742em;height:auto;vertical-align:-0.240em"> at the three points <img class="inline-scan" src="../scans/reflow-bands/p0512/b008-5.png" alt="Printed notation, page 487" width="466" height="65" style="width:5.765em;height:auto;vertical-align:-0.253em"> The constant <img class="inline-scan" src="../scans/reflow-bands/p0512/b008-6.png" alt="Printed notation, page 487" width="89" height="80" style="width:1.101em;height:auto;vertical-align:-0.228em"> has to be determined from the condition <img class="inline-scan" src="../scans/reflow-bands/p0512/b008-7.png" alt="Printed notation, page 487" width="532" height="90" style="width:6.581em;height:auto;vertical-align:-0.290em">

The last term

[![Original typesetting on page 487, passage 9](../../scans/p0512/b009.png)](../../scans/p0512/b009.png)

<a id="page-513"></a>

## Page 488

[Original page](../../scans/p0513.png)

error in the approximation to <i>f</i> we then have the estimate <img class="inline-scan" src="../scans/reflow-inline/p0513/i004-2.png" alt="Original printed text, page 488" width="298" height="82" style="width:3.541em;height:auto;vertical-align:-0.238em">

[![Original typesetting on page 488, passage 1](../../scans/p0513/b001.png)](../../scans/p0513/b001.png)

This yields for the error in the computation of <img class="inline-scan" src="../../scans/p0513/i005.png" alt="Original inline notation, page 488" width="327" height="82" style="width:3.885em;height:auto;vertical-align:-0.214em"> the estimate

[![Original typesetting on page 488, passage 2](../../scans/p0513/b002.png)](../../scans/p0513/b002.png)

and hence for the total error the estimate

[![Original typesetting on page 488, passage 3](../../scans/p0513/b003.png)](../../scans/p0513/b003.png)

Naturally, we may attain higher accuracy by approximation of the <img class="inline-scan" src="../../scans/p0513/i006.png" alt="Original inline notation, page 488" width="453" height="84" style="width:5.382em;height:auto;vertical-align:-0.261em"> in a strip by a polynomial of a still higher order.

*Examples.* We apply these methods to the calculation of

[![Original typesetting on page 488, passage 4](../../scans/p0513/b004.png)](../../scans/p0513/b004.png)

using the trapezoidal rule <img class="inline-scan" src="../scans/p0513/i007.png" alt="Original inline notation, page 488" width="115" height="79" style="width:1.366em;height:auto;vertical-align:-0.214em"> we obtain

[![Original typesetting on page 488, passage 5](../../scans/p0513/b005.png)](../../scans/p0513/b005.png)

Since the graph of the integrand function has its convex side turned towards the <img class="inline-scan" src="../scans/p0513/i008.png" alt="Original inline notation, page 488" width="224" height="75" style="width:2.661em;height:auto;vertical-align:-0.166em"> this value is too large.

<a id="page-514"></a>

## Page 489

[Original page](../../scans/p0514.png)

Using the tangent rule <img class="inline-scan" src="../../scans/p0514/i001.png" alt="Original inline notation, page 489" width="93" height="79" style="width:1.139em;height:auto;vertical-align:-0.208em"> we have

[![Original typesetting on page 489, passage 1](../../scans/p0514/b001.png)](../../scans/p0514/b001.png)

which, owing to the convexity of the curve, is too small.

For the same subdivision we obtain a much more precise result using Simpson's rule <img class="inline-scan" src="../../scans/p0514/i002.png" alt="Original inline notation, page 489" width="115" height="86" style="width:1.408em;height:auto;vertical-align:-0.220em"> We have

[![Original typesetting on page 489, passage 2](../../scans/p0514/b002.png)](../../scans/p0514/b002.png)

In reality

[![Original typesetting on page 489, passage 3](../../scans/p0514/b003.png)](../../scans/p0514/b003.png)

<a id="page-515"></a>

## Page 490

[Original page](../../scans/p0515.png)

### 6.2 Other Examples of Numerical Methods {#chapter-06-s2}

<img class="inline-scan" src="../../scans/p0515/i001.png" alt="Original inline notation, page 490" width="60" height="42" style="width:0.706em;height:auto;vertical-align:-0.024em"> *The "Calculus of Errors"*

The "calculus of errors" is simply a numerical application of the basic fact of differential calculus: a <img class="inline-scan" src="../../scans/p0515/i002.png" alt="Original inline notation, page 490" width="451" height="85" style="width:5.522em;height:auto;vertical-align:-0.269em"> which is differentiable a sufficient number of times can be represented in the neighborhood of a point by a linear function with an error of higher than the first order, by a quadratic function with an error of higher than the second order, and so on.

Consider the linear approximation to a function <img class="inline-scan" src="../scans/reflow-inline/p0515/i003-1.png" alt="Original inline notation, page 490" width="321" height="84" style="width:3.931em;height:auto;vertical-align:-0.269em"> If <img class="inline-scan" src="../scans/reflow-bands/p0515/b001-0.png" alt="Printed notation, page 490" width="1205" height="90" style="width:14.755em;height:auto;vertical-align:-0.287em"> we have by Taylor's theorem

[![Original typesetting, page 490](../scans/reflow-bands/p0515/b001-1.png)](../scans/reflow-bands/p0515/b001-1.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0515/b001-2.png" alt="Printed notation, page 490" width="864" height="83" style="width:10.580em;height:auto;vertical-align:-0.213em"> is an intermediate value which need not be more precisely known. If <img class="inline-scan" src="../../scans/p0515/i004.png" alt="Original inline notation, page 490" width="269" height="64" style="width:3.294em;height:auto;vertical-align:0.000em"> is small, we obtain the practical approximation

[![Original typesetting on page 490, passage 2](../../scans/p0515/b002.png)](../../scans/p0515/b002.png)

Thus we replace the difference quotient by the derivative to which it is approximately equal, and the increment of <img class="inline-scan" src="../../scans/p0515/i005.png" alt="Original inline notation, page 490" width="42" height="57" style="width:0.514em;height:auto;vertical-align:-0.196em"> by the approximately equal linear expression in <img class="inline-scan" src="../../scans/p0515/i006.png" alt="Original inline notation, page 490" width="61" height="64" style="width:0.747em;height:auto;vertical-align:-0.012em">

This simple fact is used for numerical purposes in the following way. Suppose two physical quantities <img class="inline-scan" src="../../scans/p0515/i007.png" alt="Original inline notation, page 490" width="42" height="39" style="width:0.514em;height:auto;vertical-align:0.024em"> and yare related by <img class="inline-scan" src="../scans/reflow-inline/p0515/i008-1.png" alt="Original inline notation, page 490" width="323" height="85" style="width:3.955em;height:auto;vertical-align:-0.282em"> We then ask what effect an inaccuracy in the measurement of <img class="inline-scan" src="../../scans/p0515/i009.png" alt="Original inline notation, page 490" width="42" height="40" style="width:0.513em;height:auto;vertical-align:0.012em"> has on the determination of <img class="inline-scan" src="../../scans/p0515/i010.png" alt="Original inline notation, page 490" width="61" height="58" style="width:0.746em;height:auto;vertical-align:-0.208em"> If instead of the "true" value <img class="inline-scan" src="../../scans/p0515/i011.png" alt="Original inline notation, page 490" width="43" height="39" style="width:0.526em;height:auto;vertical-align:0.012em"> we use the inaccurate value <img class="inline-scan" src="../../scans/p0515/i012.png" alt="Original inline notation, page 490" width="226" height="75" style="width:2.767em;height:auto;vertical-align:-0.171em"> then the corresponding value of <img class="inline-scan" src="../../scans/p0515/i013.png" alt="Original inline notation, page 490" width="42" height="57" style="width:0.514em;height:auto;vertical-align:-0.196em"> differs from the true value <img class="inline-scan" src="../scans/reflow-bands/p0515/b003-0.png" alt="Printed notation, page 490" width="305" height="87" style="width:3.728em;height:auto;vertical-align:-0.298em"> by the amount <img class="inline-scan" src="../scans/reflow-bands/p0515/b003-1.png" alt="Printed notation, page 490" width="809" height="89" style="width:9.888em;height:auto;vertical-align:-0.298em"> The error is therefore given approximately by the above relation.

We illustrate the usefulness of such linear approximations by examples.

<i>Examples.</i> <img class="inline-scan" src="../scans/reflow-inline/p0515/i014-2.png" alt="Original inline notation, page 490" width="96" height="85" style="width:1.175em;height:auto;vertical-align:-0.269em"> In a triangle <img class="inline-scan" src="../scans/reflow-inline/p0515/i015-1.png" alt="Original inline notation, page 490" width="304" height="85" style="width:3.722em;height:auto;vertical-align:-0.257em"> Fig. <img class="inline-scan" src="../scans/reflow-inline/p0515/i015-3.png" alt="Original inline notation, page 490" width="129" height="85" style="width:1.580em;height:auto;vertical-align:-0.257em"> suppose that the sides band <img class="inline-scan" src="../scans/reflow-inline/p0515/i016-2.png" alt="Original inline notation, page 490" width="34" height="64" style="width:0.416em;height:auto;vertical-align:0.000em"> are measured accurately, whereas the angle <img class="inline-scan" src="../../scans/p0515/i017.png" alt="Original inline notation, page 490" width="208" height="42" style="width:2.547em;height:auto;vertical-align:0.012em"> is only measured to within an error <img class="inline-scan" src="../scans/p0515/i018.png" alt="Original inline notation, page 490" width="326" height="80" style="width:3.973em;height:auto;vertical-align:-0.158em"> What is the corresponding error

[![Original typesetting on page 490, passage 5](../../scans/p0515/b005.png)](../../scans/p0515/b005.png)

We have <img class="inline-scan" src="../../scans/p0515/i019.png" alt="Original inline notation, page 490" width="769" height="83" style="width:9.416em;height:auto;vertical-align:-0.208em"> the percentage error is therefore

[![Original typesetting on page 490, passage 6](../../scans/p0515/b006.png)](../../scans/p0515/b006.png)

<a id="page-516"></a>

## Page 491

[Original page](../../scans/p0516.png)

In the special case when *b* = 400 meters, *c* = 500 meters, and α = 60°, we have *y* = *a* = 458.2576 meters, so that

[![Original equation](../scans/reflow-figures/0516-001-01.png)](../scans/reflow-figures/0516-001-01.png)

If Δα can be measured to within 10 seconds of arc, that is, if

Δα = 10″ = 4846 × 10<sup>−8</sup> radians,

we find that at worst

Δ*a* ≈ 1.83 cm;

thus the error is at most about 0.004 %.

[![Figure 6.3](../scans/reflow-figures/0516-001-02.png)](../scans/reflow-figures/0516-001-02.png)

**Figure 6.3**

<img class="inline-scan" src="../../scans/p0516/i001.png" alt="Original inline notation, page 491" width="94" height="79" style="width:1.095em;height:auto;vertical-align:-0.198em"> The following example illustrates the usefulness of the linearization for physical problems.

It is known experimentally that if a metal rod has length <img class="inline-scan" src="../scans/reflow-bands/p0516/b002-0.png" alt="Printed notation, page 491" width="51" height="82" style="width:0.594em;height:auto;vertical-align:-0.214em"> at tem-

[![Original typesetting, page 491](../scans/reflow-bands/p0516/b002-1.png)](../scans/reflow-bands/p0516/b002-1.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0516/i003-2.png" alt="Original inline notation, page 491" width="42" height="62" style="width:0.489em;height:auto;vertical-align:-0.023em"> depends only on <img class="inline-scan" src="../scans/p0516/i004.png" alt="Original inline notation, page 491" width="51" height="68" style="width:0.594em;height:auto;vertical-align:-0.221em"> and the material of which the rod is composed. If now a pendulum clock keeps correct time at temperature <img class="inline-scan" src="../../scans/p0516/i005.png" alt="Original inline notation, page 491" width="72" height="68" style="width:0.839em;height:auto;vertical-align:-0.198em"> how many seconds will it lose per day if the temperature rises to <img class="inline-scan" src="../../scans/p0516/i006.png" alt="Original inline notation, page 491" width="100" height="76" style="width:1.165em;height:auto;vertical-align:-0.175em">

For the period <img class="inline-scan" src="../../scans/p0516/i007.png" alt="Original inline notation, page 491" width="129" height="80" style="width:1.503em;height:auto;vertical-align:-0.221em"> of oscillation we have (see <img class="inline-scan" src="../scans/p0516/i008.png" alt="Original inline notation, page 491" width="244" height="85" style="width:2.843em;height:auto;vertical-align:-0.280em">

[![Original typesetting on page 491, passage 3](../../scans/p0516/b003.png)](../../scans/p0516/b003.png)

If the change of length is <img class="inline-scan" src="../../scans/p0516/i009.png" alt="Original inline notation, page 491" width="99" height="79" style="width:1.153em;height:auto;vertical-align:-0.151em"> the corresponding change in the period of oscillation is

[![Original typesetting on page 491, passage 4](../../scans/p0516/b004.png)](../../scans/p0516/b004.png)

<a id="page-517"></a>

## Page 492

[Original page](../../scans/p0517.png)

[![Original typesetting, page 492](../scans/reflow-bands/p0517/b001-0.png)](../scans/reflow-bands/p0517/b001-0.png)

lost per oscillation. The time lost per second is <img class="inline-scan" src="../scans/reflow-bands/p0517/b001-1.png" alt="Printed notation, page 492" width="547" height="87" style="width:6.698em;height:auto;vertical-align:-0.262em"> hence

[![Original typesetting, page 492](../scans/reflow-bands/p0517/b001-2.png)](../scans/reflow-bands/p0517/b001-2.png)

In this case and in many other cases where the function under consideration is a product of several factors, we can simplify the calculation by taking the logarithms of both sides before differentiating. In this example we have

[![Original typesetting on page 492, passage 2](../../scans/p0517/b002.png)](../../scans/p0517/b002.png)

differentiating, we have

[![Original typesetting, page 492](../scans/reflow-bands/p0517/b003-0.png)](../scans/reflow-bands/p0517/b003-0.png)

Replacing <img class="inline-scan" src="../scans/reflow-bands/p0517/b003-1.png" alt="Printed notation, page 492" width="553" height="89" style="width:6.771em;height:auto;vertical-align:-0.299em"> gives

[![Original typesetting, page 492](../scans/reflow-bands/p0517/b003-2.png)](../scans/reflow-bands/p0517/b003-2.png)

in agreement with the preceding result.

<img class="inline-scan" src="../scans/reflow-bands/p0517/b004-0.png" alt="Printed notation, page 492" width="99" height="64" style="width:1.106em;height:auto;vertical-align:-0.037em"> <em>Calculation</em> <img class="inline-scan" src="../scans/reflow-bands/p0517/b004-1.png" alt="Printed notation, page 492" width="163" height="78" style="width:1.821em;height:auto;vertical-align:-0.205em">

A different example, using special artificial devices, is classical, although perhaps made obsolete by modern computers.

[![Original typesetting on page 492, passage 5](../../scans/p0517/b005.png)](../../scans/p0517/b005.png)

<img class="inline-scan" src="../../scans/p0517/i001.png" alt="Original inline notation, page 492" width="259" height="79" style="width:3.171em;height:auto;vertical-align:-0.294em"> using the series for the inverse tangent, is not suitable for the calculation of <img class="inline-scan" src="../../scans/p0517/i002.png" alt="Original inline notation, page 492" width="58" height="45" style="width:0.710em;height:auto;vertical-align:-0.159em"> because of the extreme slowness of its convergence. We may, however, calculate <img class="inline-scan" src="../../scans/p0517/i003.png" alt="Original inline notation, page 492" width="40" height="30" style="width:0.490em;height:auto;vertical-align:0.024em"> with comparative ease by the following artifice. If, in the addition theorem for the tangent,

[![Original typesetting, page 492](../scans/reflow-bands/p0517/b006-0.png)](../scans/reflow-bands/p0517/b006-0.png)

we introduce the inverse functions <img class="inline-scan" src="../scans/reflow-bands/p0517/b006-1.png" alt="Printed notation, page 492" width="950" height="72" style="width:11.633em;height:auto;vertical-align:-0.176em"> we obtain the formula

[![Original typesetting, page 492](../scans/reflow-bands/p0517/b007-0.png)](../scans/reflow-bands/p0517/b007-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0517/b007-1.png" alt="Printed notation, page 492" width="105" height="75" style="width:1.286em;height:auto;vertical-align:-0.201em"> on the right-hand side, and if <img class="inline-scan" src="../scans/reflow-bands/p0517/b007-2.png" alt="Printed notation, page 492" width="580" height="59" style="width:7.102em;height:auto;vertical-align:-0.042em"> numbers we can easily calculate the left-hand side by means of known series. If, for example, we put <img class="inline-scan" src="../scans/reflow-bands/p0517/b008-0.png" alt="Printed notation, page 492" width="442" height="80" style="width:5.412em;height:auto;vertical-align:-0.200em"> as Euler did, we obtain

[![Original typesetting, page 492](../scans/reflow-bands/p0517/b008-1.png)](../scans/reflow-bands/p0517/b008-1.png)

<a id="page-518"></a>

## Page 493

[Original page](../../scans/p0518.png)

we have <img class="inline-scan" src="../scans/reflow-bands/p0518/b001-0.png" alt="Printed notation, page 493" width="1114" height="85" style="width:13.472em;height:auto;vertical-align:-0.258em"> so that by <img class="inline-scan" src="../scans/reflow-bands/p0518/b001-1.png" alt="Printed notation, page 493" width="107" height="73" style="width:1.294em;height:auto;vertical-align:-0.197em">

[![Original typesetting, page 493](../scans/reflow-bands/p0518/b001-2.png)](../scans/reflow-bands/p0518/b001-2.png)

Using this formula, Vega calculated the number <img class="inline-scan" src="../scans/reflow-bands/p0518/b001-3.png" alt="Printed notation, page 493" width="271" height="58" style="width:3.252em;height:auto;vertical-align:-0.064em"> places.

[![Original typesetting, page 493](../scans/reflow-bands/p0518/b001-4.png)](../scans/reflow-bands/p0518/b001-4.png)

This expansion is extremely useful for calculating <img class="inline-scan" src="../../scans/p0518/i001.png" alt="Original inline notation, page 493" width="41" height="30" style="width:0.492em;height:auto;vertical-align:0.012em"> by means of the series <img class="inline-scan" src="../scans/reflow-bands/p0518/b002-0.png" alt="Printed notation, page 493" width="1198" height="78" style="width:14.376em;height:auto;vertical-align:-0.197em"> for if we substitute for <img class="inline-scan" src="../scans/reflow-bands/p0518/b002-1.png" alt="Printed notation, page 493" width="42" height="38" style="width:0.504em;height:auto;vertical-align:-0.005em"> the value to <img class="inline-scan" src="../scans/reflow-bands/p0518/b002-2.png" alt="Printed notation, page 493" width="240" height="84" style="width:2.880em;height:auto;vertical-align:-0.257em"> we obtain with but few terms a high degree of accuracy, since the terms diminish rapidly.

The reader who is not especially interested in these <img class="inline-scan" src="../scans/p0518/i002.png" alt="Original inline notation, page 493" width="219" height="70" style="width:2.628em;height:auto;vertical-align:-0.168em"> yet artificial manipulations, might be satisfied with an understanding of the principle.

<img class="inline-scan" src="../scans/reflow-inline/p0518/i003-1.png" alt="Original printed text, page 493" width="94" height="62" style="width:1.106em;height:auto;vertical-align:-0.024em"> <i>Calculation</i> <i>of Logarithms</i>

For the numerical calculation of logarithms we transform the logarithmic series <img class="inline-scan" src="../scans/reflow-bands/p0518/b003-0.png" alt="Printed notation, page 493" width="576" height="87" style="width:6.912em;height:auto;vertical-align:-0.304em">

[![Original typesetting, page 493](../scans/reflow-bands/p0518/b003-1.png)](../scans/reflow-bands/p0518/b003-1.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0518/i005-2.png" alt="Original inline notation, page 493" width="397" height="75" style="width:4.764em;height:auto;vertical-align:-0.144em"> by the substitution

[![Original typesetting on page 493, passage 4](../../scans/p0518/b004.png)](../../scans/p0518/b004.png)

into the series

[![Original typesetting on page 493, passage 5](../../scans/p0518/b005.png)](../../scans/p0518/b005.png)

resolved into smaller integral factors (for example, if <img class="inline-scan" src="../../scans/p0518/i006.png" alt="Original inline notation, page 493" width="207" height="82" style="width:2.484em;height:auto;vertical-align:-0.264em"> is even), this last series expresses the logarithm of <img class="inline-scan" src="../../scans/p0518/i007.png" alt="Original inline notation, page 493" width="50" height="62" style="width:0.600em;height:auto;vertical-align:-0.240em"> by the logarithms of smaller integers plus a series whose terms diminish very rapidly and whose sum can therefore be calculated accurately enough by use of only a few terms. From this series we can therefore calculate successively the logarithms of any prime number, and hence of any number, provided we have already calculated the value of <img class="inline-scan" src="../../scans/p0518/i008.png" alt="Original inline notation, page 493" width="175" height="82" style="width:2.100em;height:auto;vertical-align:-0.252em"> (for example, by its integral

[![Original typesetting on page 493, passage 6](../../scans/p0518/b006.png)](../../scans/p0518/b006.png)

<a id="page-519"></a>

## Page 494

[Original page](../../scans/p0519.png)

The accuracy of this determination of <img class="inline-scan" src="../../scans/p0519/i001.png" alt="Original inline notation, page 494" width="178" height="82" style="width:2.136em;height:auto;vertical-align:-0.276em"> can be estimated more easily by means of the geometric series than from the general formula for the remainder. For the remainder <img class="inline-scan" src="../../scans/p0519/i002.png" alt="Original inline notation, page 494" width="96" height="79" style="width:1.152em;height:auto;vertical-align:-0.264em"> of the series, that is, the sum

[![Original typesetting on page 494, passage 1](../../scans/p0519/b001.png)](../../scans/p0519/b001.png)

and this formula immediately gives the required estimate of the error.

Let us for example calculate <img class="inline-scan" src="../scans/reflow-bands/p0519/b002-0.png" alt="Printed notation, page 494" width="188" height="80" style="width:2.256em;height:auto;vertical-align:-0.305em"> (under the assumption that <img class="inline-scan" src="../scans/reflow-bands/p0519/b002-1.png" alt="Printed notation, page 494" width="168" height="80" style="width:2.016em;height:auto;vertical-align:-0.317em"> and <img class="inline-scan" src="../../scans/p0519/i003.png" alt="Original inline notation, page 494" width="158" height="79" style="width:1.896em;height:auto;vertical-align:-0.276em"> have already been found numerically), using the first four terms of the series. We have

[![Original typesetting, page 494](../scans/reflow-bands/p0519/b003-0.png)](../scans/reflow-bands/p0519/b003-0.png)

hence

[![Original typesetting, page 494](../scans/reflow-bands/p0519/b003-1.png)](../scans/reflow-bands/p0519/b003-1.png)

Estimation of the error gives

[![Original typesetting on page 494, passage 4](../../scans/p0519/b004.png)](../../scans/p0519/b004.png)

However, we note that each of the four numbers which we have added is only given to within an error of <img class="inline-scan" src="../../scans/p0519/i004.png" alt="Original inline notation, page 494" width="308" height="73" style="width:3.696em;height:auto;vertical-align:-0.168em"> so that the last place in the computed value of <img class="inline-scan" src="../../scans/p0519/i005.png" alt="Original inline notation, page 494" width="156" height="78" style="width:1.872em;height:auto;vertical-align:-0.276em"> might be wrong by <img class="inline-scan" src="../../scans/p0519/i006.png" alt="Original inline notation, page 494" width="55" height="56" style="width:0.660em;height:auto;vertical-align:-0.012em"> As a matter of fact, however, the last place is also correct.

### 6.3 Numerical Solution of Equations {#chapter-06-s3}

We add some remarks about the numerical solution of the equation <img class="inline-scan" src="../scans/reflow-inline/p0519/i007-1.png" alt="Original inline notation, page 494" width="338" height="86" style="width:4.056em;height:auto;vertical-align:-0.276em"> where <img class="inline-scan" src="../scans/reflow-inline/p0519/i007-3.png" alt="Original inline notation, page 494" width="150" height="86" style="width:1.800em;height:auto;vertical-align:-0.276em"> need not be a <img class="inline-scan" src="../scans/p0519/i008.png" alt="Original inline notation, page 494" width="447" height="86" style="width:5.364em;height:auto;vertical-align:-0.252em"> We start with some tentative first value <img class="inline-scan" src="../../scans/p0519/i009.png" alt="Original inline notation, page 494" width="68" height="57" style="width:0.816em;height:auto;vertical-align:-0.192em"> of one of the roots and then improve this approximation. How the first approximation for the root is chosen and how good that approximation is may be left open. We may, for example, take a rough guess, or better, obtain a first approximation from the

[![Original typesetting on page 494, passage 5](../../scans/p0519/b005.png)](../../scans/p0519/b005.png)

<a id="page-520"></a>

## Page 495

[Original page](../../scans/p0520.png)

graph of the function <img class="inline-scan" src="../../scans/p0520/i001.png" alt="Original inline notation, page 495" width="321" height="84" style="width:3.740em;height:auto;vertical-align:-0.268em"> whose intersection with the <img class="inline-scan" src="../scans/p0520/i002.png" alt="Original inline notation, page 495" width="204" height="62" style="width:2.377em;height:auto;vertical-align:-0.035em"> indicates the required root.

Then we try to improve the approximation by a process or mapping which takes the value <img class="inline-scan" src="../../scans/p0520/i003.png" alt="Original inline notation, page 495" width="69" height="58" style="width:0.804em;height:auto;vertical-align:-0.210em"> into a "second approximation," and repeat this process. Solving the <img class="inline-scan" src="../../scans/p0520/i004.png" alt="Original inline notation, page 495" width="632" height="86" style="width:7.363em;height:auto;vertical-align:-0.268em"> numerically consists in carrying out such successive approximations repeatedly (or as one says "iter- ating" the process) with the expectation that the iterated values <img class="inline-scan" src="../scans/p0520/i005.png" alt="Original inline notation, page 495" width="482" height="59" style="width:5.616em;height:auto;vertical-align:-0.210em"> converge satisfactorily to the root;. We shall consider various such procedures and briefly discuss their accuracy.

<img class="inline-scan" src="../scans/reflow-bands/p0520/b001-0.png" alt="Printed notation, page 495" width="64" height="44" style="width:0.753em;height:auto;vertical-align:-0.039em"> <em>Newton's Method</em>

*Description of Method.* Newton's iterative procedure is based on the fundamental principle of the differential calculus-the replacing of a curve by a tangent in the immediate neighborhood of the point of contact. Starting from a first approximate value <img class="inline-scan" src="../scans/reflow-inline/p0520/i008-2.png" alt="Original printed text, page 495" width="69" height="79" style="width:0.804em;height:auto;vertical-align:-0.198em"> for a root <img class="inline-scan" src="../scans/reflow-inline/p0520/i008-4.png" alt="Original printed text, page 495" width="37" height="79" style="width:0.431em;height:auto;vertical-align:-0.198em"> of the equation <img class="inline-scan" src="../scans/reflow-inline/p0520/i009-2.png" alt="Original inline notation, page 495" width="320" height="85" style="width:3.728em;height:auto;vertical-align:-0.280em"> we consider the point on the graph of the function <img class="inline-scan" src="../scans/p0520/i010.png" alt="Original inline notation, page 495" width="303" height="83" style="width:3.530em;height:auto;vertical-align:-0.256em"> whose coordinates are <img class="inline-scan" src="../scans/p0520/i011.png" alt="Original inline notation, page 495" width="645" height="84" style="width:7.515em;height:auto;vertical-align:-0.256em"> To find a better approximation for the intersection <img class="inline-scan" src="../scans/p0520/i012.png" alt="Original inline notation, page 495" width="37" height="71" style="width:0.431em;height:auto;vertical-align:-0.151em"> of the curve with the <img class="inline-scan" src="../scans/reflow-inline/p0520/i013-1.png" alt="Original inline notation, page 495" width="204" height="63" style="width:2.377em;height:auto;vertical-align:-0.035em"> we determine the point <img class="inline-scan" src="../scans/p0520/i014.png" alt="Original inline notation, page 495" width="67" height="57" style="width:0.781em;height:auto;vertical-align:-0.186em"> where the tangent at the point <img class="inline-scan" src="../scans/p0520/i015.png" alt="Original inline notation, page 495" width="608" height="84" style="width:7.084em;height:auto;vertical-align:-0.245em"> intersects the <img class="inline-scan" src="../scans/p0520/i016.png" alt="Original inline notation, page 495" width="224" height="61" style="width:2.610em;height:auto;vertical-align:-0.023em"> The abscissa <img class="inline-scan" src="../scans/p0520/i017.png" alt="Original inline notation, page 495" width="68" height="56" style="width:0.792em;height:auto;vertical-align:-0.186em"> of this intersection represents a new and, under certain circumstances, a better approximation than <img class="inline-scan" src="../scans/p0520/i018.png" alt="Original inline notation, page 495" width="70" height="59" style="width:0.816em;height:auto;vertical-align:-0.198em"> to the required root; of the equation.

Figure <img class="inline-scan" src="../scans/reflow-bands/p0520/b002-0.png" alt="Printed notation, page 495" width="106" height="63" style="width:1.235em;height:auto;vertical-align:-0.028em"> at once gives

[![Original typesetting, page 495](../scans/reflow-bands/p0520/b002-1.png)](../scans/reflow-bands/p0520/b002-1.png)

hence the new approximation

[![Original typesetting on page 495, passage 3](../../scans/p0520/b003.png)](../../scans/p0520/b003.png)

Starting with <img class="inline-scan" src="../../scans/p0520/i019.png" alt="Original inline notation, page 495" width="68" height="57" style="width:0.792em;height:auto;vertical-align:-0.210em"> as an approximation, we repeat the process to find <img class="inline-scan" src="../scans/reflow-inline/p0520/i020-1.png" alt="Original printed text, page 495" width="765" height="87" style="width:8.913em;height:auto;vertical-align:-0.233em"> and so <img class="inline-scan" src="../scans/reflow-inline/p0520/i021-2.png" alt="Original printed text, page 495" width="107" height="43" style="width:1.247em;height:auto;vertical-align:0.023em">

The usefulness of this process depends essentially on the nature of the curve <img class="inline-scan" src="../scans/reflow-inline/p0520/i022-2.png" alt="Original inline notation, page 495" width="321" height="84" style="width:3.740em;height:auto;vertical-align:-0.256em"> In the situation indicated in Fig. <img class="inline-scan" src="../../scans/p0520/i023.png" alt="Original inline notation, page 495" width="104" height="62" style="width:1.212em;height:auto;vertical-align:0.000em"> the successive

[![Original typesetting on page 495, passage 4](../../scans/p0520/b004.png)](../../scans/p0520/b004.png)

However, Fig. <img class="inline-scan" src="../../scans/p0520/i024.png" alt="Original inline notation, page 495" width="99" height="62" style="width:1.153em;height:auto;vertical-align:-0.023em"> shows that with a plausible choice of the original value <img class="inline-scan" src="../../scans/p0520/i025.png" alt="Original inline notation, page 495" width="88" height="60" style="width:1.025em;height:auto;vertical-align:-0.210em"> our construction need not converge to the required root at all. It is therefore necessary to examine in general the circumstances under which Newton's method furnishes useful approximations to the solution of the equation.

<a id="page-521"></a>

## Page 496

[Original page](../../scans/p0521.png)

[![Figure 6.4](../scans/reflow-figures/0521-001-01.png)](../scans/reflow-figures/0521-001-01.png)

**Figure 6.4** Newton’s method of approximation.

[![Figure 6.5](../scans/reflow-figures/0521-001-02.png)](../scans/reflow-figures/0521-001-02.png)

**Figure 6.5**

*Quadratic Convergence of Newton's Method*

Assuming that in a sufficiently wide interval about the root <img class="inline-scan" src="../scans/reflow-inline/p0521/i001-1.png" alt="Original inline notation, page 496" width="37" height="72" style="width:0.431em;height:auto;vertical-align:-0.117em"> the second derivative <img class="inline-scan" src="../../scans/p0521/i002.png" alt="Original inline notation, page 496" width="186" height="86" style="width:2.167em;height:auto;vertical-align:-0.256em"> is not "too large" and the first derivative <img class="inline-scan" src="../../scans/p0521/i003.png" alt="Original inline notation, page 496" width="179" height="87" style="width:2.085em;height:auto;vertical-align:-0.268em"> not "to small", the main fact concerning Newton's approximation is

[![Original typesetting on page 496, passage 2](../../scans/p0521/b002.png)](../../scans/p0521/b002.png)

<a id="page-522"></a>

## Page 497

[Original page](../../scans/p0522.png)

[![Original typesetting on page 497, passage 1](../../scans/p0522/b001.png)](../../scans/p0522/b001.png)

*converge to zero quadratically* in the sense that <img class="inline-scan" src="../../scans/p0522/i001.png" alt="Original inline notation, page 497" width="466" height="83" style="width:5.564em;height:auto;vertical-align:-0.239em"> with a fixed constant <img class="inline-scan" src="../../scans/p0522/i002.png" alt="Original inline notation, page 497" width="69" height="58" style="width:0.828em;height:auto;vertical-align:-0.240em"> This indicates an extremely rapid rate of convergence; if we write the <img class="inline-scan" src="../scans/p0522/i003.png" alt="Original inline notation, page 497" width="350" height="96" style="width:4.200em;height:auto;vertical-align:-0.264em"> in the form <img class="inline-scan" src="../../scans/p0522/i004.png" alt="Original inline notation, page 497" width="563" height="83" style="width:6.756em;height:auto;vertical-align:-0.228em"> it implies, for

[![Original typesetting on page 497, passage 2](../../scans/p0522/b002.png)](../../scans/p0522/b002.png)

the number of "significant digits" in <img class="inline-scan" src="../../scans/p0522/i005.png" alt="Original inline notation, page 497" width="128" height="61" style="width:1.536em;height:auto;vertical-align:-0.252em"> is doubled at each step.

The proof of the quadratic convergence is immediate. From the

[![Original typesetting on page 497, passage 3](../../scans/p0522/b003.png)](../../scans/p0522/b003.png)

By Taylor's formula

[![Original typesetting, page 497](../scans/reflow-bands/p0522/b004-0.png)](../scans/reflow-bands/p0522/b004-0.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0522/b004-1.png" alt="Printed notation, page 497" width="44" height="62" style="width:0.528em;height:auto;vertical-align:-0.257em"> lies between <img class="inline-scan" src="../scans/reflow-bands/p0522/b004-2.png" alt="Printed notation, page 497" width="309" height="83" style="width:3.708em;height:auto;vertical-align:-0.245em"> Hence

[![Original typesetting, page 497](../scans/reflow-bands/p0522/b004-3.png)](../scans/reflow-bands/p0522/b004-3.png)

To establish convergence we assume that <img class="inline-scan" src="../../scans/p0522/i006.png" alt="Original inline notation, page 497" width="77" height="68" style="width:0.924em;height:auto;vertical-align:-0.324em"> belongs already to a fixed

[![Original typesetting, page 497](../scans/reflow-bands/p0522/b005-0.png)](../scans/reflow-bands/p0522/b005-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0522/b005-1.png" alt="Printed notation, page 497" width="115" height="91" style="width:1.380em;height:auto;vertical-align:-0.269em"> the positive minimum value <img class="inline-scan" src="../scans/reflow-bands/p0522/b005-2.png" alt="Printed notation, page 497" width="112" height="58" style="width:1.344em;height:auto;vertical-align:-0.185em"> and for which <img class="inline-scan" src="../scans/reflow-bands/p0522/b005-3.png" alt="Printed notation, page 497" width="38" height="65" style="width:0.456em;height:auto;vertical-align:-0.005em"> is so small that <img class="inline-scan" src="../scans/reflow-bands/p0522/b005-4.png" alt="Printed notation, page 497" width="493" height="84" style="width:5.916em;height:auto;vertical-align:-0.173em"> Putting <img class="inline-scan" src="../scans/reflow-bands/p0522/b005-5.png" alt="Printed notation, page 497" width="445" height="85" style="width:5.340em;height:auto;vertical-align:-0.197em"> we have <img class="inline-scan" src="../scans/reflow-bands/p0522/b005-6.png" alt="Printed notation, page 497" width="250" height="84" style="width:3.000em;height:auto;vertical-align:-0.197em"> and

[![Original typesetting, page 497](../scans/reflow-bands/p0522/b005-7.png)](../scans/reflow-bands/p0522/b005-7.png)

This inequality shows first of all that <img class="inline-scan" src="../../scans/p0522/i007.png" alt="Original inline notation, page 497" width="146" height="62" style="width:1.752em;height:auto;vertical-align:-0.252em"> belongs again to the same <img class="inline-scan" src="../scans/reflow-inline/p0522/i008-1.png" alt="Original inline notation, page 497" width="558" height="85" style="width:6.696em;height:auto;vertical-align:-0.276em"> of <img class="inline-scan" src="../scans/reflow-inline/p0522/i008-3.png" alt="Original inline notation, page 497" width="37" height="85" style="width:0.444em;height:auto;vertical-align:-0.276em"> so that the argument can be repeated. Thus, if only <img class="inline-scan" src="../scans/reflow-inline/p0522/i009-2.png" alt="Original inline notation, page 497" width="68" height="82" style="width:0.816em;height:auto;vertical-align:-0.252em"> lies in the <img class="inline-scan" src="../scans/reflow-inline/p0522/i010-1.png" alt="Original inline notation, page 497" width="558" height="84" style="width:6.696em;height:auto;vertical-align:-0.252em"> of <img class="inline-scan" src="../scans/reflow-inline/p0522/i010-3.png" alt="Original inline notation, page 497" width="56" height="84" style="width:0.672em;height:auto;vertical-align:-0.252em"> all subsequent <img class="inline-scan" src="../../scans/p0522/i011.png" alt="Original inline notation, page 497" width="77" height="59" style="width:0.924em;height:auto;vertical-align:-0.216em"> will do the same. From <img class="inline-scan" src="../../scans/p0522/i012.png" alt="Original inline notation, page 497" width="545" height="84" style="width:6.540em;height:auto;vertical-align:-0.228em"> it follows then that <img class="inline-scan" src="../scans/p0522/i013.png" alt="Original inline notation, page 497" width="725" height="86" style="width:8.700em;height:auto;vertical-align:-0.240em"> which implies that <img class="inline-scan" src="../../scans/p0522/i014.png" alt="Original inline notation, page 497" width="244" height="80" style="width:2.928em;height:auto;vertical-align:-0.252em"> or that <img class="inline-scan" src="../../scans/p0522/i015.png" alt="Original inline notation, page 497" width="272" height="78" style="width:3.264em;height:auto;vertical-align:-0.228em"> moreover, the quadratic law of decrease <img class="inline-scan" src="../../scans/p0522/i016.png" alt="Original inline notation, page 497" width="537" height="82" style="width:6.444em;height:auto;vertical-align:-0.228em"> will hold for the errors. It is clear then that Newton's method will provide us with a sequence <img class="inline-scan" src="../../scans/p0522/i017.png" alt="Original inline notation, page 497" width="77" height="59" style="width:0.924em;height:auto;vertical-align:-0.240em"> which certainly converges toward the solution <img class="inline-scan" src="../scans/reflow-bands/p0522/b006-0.png" alt="Printed notation, page 497" width="40" height="73" style="width:0.480em;height:auto;vertical-align:-0.149em"> provided <img class="inline-scan" src="../scans/reflow-bands/p0522/b006-1.png" alt="Printed notation, page 497" width="345" height="89" style="width:4.140em;height:auto;vertical-align:-0.305em"> exist, and are continuous near <img class="inline-scan" src="../scans/reflow-bands/p0522/b006-2.png" alt="Printed notation, page 497" width="58" height="76" style="width:0.696em;height:auto;vertical-align:-0.161em"> that <img class="inline-scan" src="../scans/reflow-bands/p0522/b006-3.png" alt="Printed notation, page 497" width="361" height="89" style="width:4.332em;height:auto;vertical-align:-0.281em"> and that <img class="inline-scan" src="../scans/reflow-bands/p0522/b006-4.png" alt="Printed notation, page 497" width="71" height="60" style="width:0.852em;height:auto;vertical-align:-0.221em"> is already sufficiently close <img class="inline-scan" src="../../scans/p0522/i020.png" alt="Original inline notation, page 497" width="158" height="71" style="width:1.896em;height:auto;vertical-align:-0.120em"> The quadratic character of the approximation is often a decided advantage of Newton's method over others (see <img class="inline-scan" src="../scans/p0522/i021.png" alt="Original inline notation, page 497" width="260" height="85" style="width:3.120em;height:auto;vertical-align:-0.288em">

[![Original typesetting on page 497, passage 7](../../scans/p0522/b007.png)](../../scans/p0522/b007.png)

<img class="inline-scan" src="../../scans/p0522/i022.png" alt="Original inline notation, page 497" width="97" height="62" style="width:1.141em;height:auto;vertical-align:0.000em"> *The Rule of False Position*

Newton's method is the limiting case of an older method, the "rule of false position," in which the secant appears in place of the tangent. Let us assume that we know two points <img class="inline-scan" src="../scans/reflow-inline/p0522/i023-1.png" alt="Original inline notation, page 497" width="234" height="80" style="width:2.808em;height:auto;vertical-align:-0.192em"> and <img class="inline-scan" src="../scans/reflow-inline/p0522/i023-3.png" alt="Original inline notation, page 497" width="234" height="80" style="width:2.808em;height:auto;vertical-align:-0.192em"> in the neighborhood of the required intersection with the <img class="inline-scan" src="../scans/p0522/i024.png" alt="Original inline notation, page 497" width="223" height="62" style="width:2.676em;height:auto;vertical-align:-0.012em"> If we replace the curve by the secant joining these two points, the intersection of this

<a id="page-523"></a>

## Page 498

[Original page](../../scans/p0523.png)

[![Figure 6.6](../scans/reflow-figures/0523-001-01.png)](../scans/reflow-figures/0523-001-01.png)

**Figure 6.6** The rule of false position.

secant with the <img class="inline-scan" src="../scans/p0523/i001.png" alt="Original inline notation, page 498" width="203" height="63" style="width:2.483em;height:auto;vertical-align:-0.024em"> can be an improved approximation to the required <img class="inline-scan" src="../scans/reflow-inline/p0523/i002-2.png" alt="Original printed text, page 498" width="172" height="88" style="width:2.104em;height:auto;vertical-align:-0.294em"> of the equation. For the abscissa <img class="inline-scan" src="../scans/reflow-inline/p0523/i004-2.png" alt="Original printed text, page 498" width="37" height="70" style="width:0.453em;height:auto;vertical-align:-0.110em"> of the point of inter- section, we have (Fig. <img class="inline-scan" src="../../scans/p0523/i006.png" alt="Original inline notation, page 498" width="128" height="79" style="width:1.567em;height:auto;vertical-align:-0.208em">

[![Original typesetting on page 498, passage 2](../../scans/p0523/b002.png)](../../scans/p0523/b002.png)

which leads to

[![Original typesetting on page 498, passage 3](../../scans/p0523/b003.png)](../../scans/p0523/b003.png)

This formula, which determines the further approximation <img class="inline-scan" src="../scans/reflow-inline/p0523/i007-1.png" alt="Original inline notation, page 498" width="36" height="81" style="width:0.441em;height:auto;vertical-align:-0.220em"> from <img class="inline-scan" src="../scans/reflow-inline/p0523/i007-3.png" alt="Original inline notation, page 498" width="70" height="81" style="width:0.857em;height:auto;vertical-align:-0.220em"> and <img class="inline-scan" src="../scans/reflow-inline/p0523/i008-2.png" alt="Original inline notation, page 498" width="87" height="76" style="width:1.065em;height:auto;vertical-align:-0.171em"> constitutes the rule of false position. It is useful if one value of the function is positive and the other negative, say as in Fig. <img class="inline-scan" src="../scans/reflow-inline/p0523/i009-1.png" alt="Original inline notation, page 498" width="119" height="74" style="width:1.457em;height:auto;vertical-align:-0.147em"> where

[![Original typesetting on page 498, passage 4](../../scans/p0523/b004.png)](../../scans/p0523/b004.png)

<img class="inline-scan" src="../../scans/p0523/i010.png" alt="Original inline notation, page 498" width="20" height="29" style="width:0.273em;height:auto;vertical-align:0.259em"> This amounts essentially to linear interpolation applied to the inverse function.

<a id="page-524"></a>

## Page 499

[Original page](../../scans/p0524.png)

The approximation formula of Newton results as a limiting case for <img class="inline-scan" src="../../scans/p0524/i001.png" alt="Original inline notation, page 499" width="281" height="58" style="width:3.274em;height:auto;vertical-align:-0.163em"> for the denominator of the second term on the right-hand side of formula <img class="inline-scan" src="../../scans/p0524/i002.png" alt="Original inline notation, page 499" width="133" height="80" style="width:1.550em;height:auto;vertical-align:-0.186em"> tends to <img class="inline-scan" src="../scans/p0524/i003.png" alt="Original inline notation, page 499" width="406" height="86" style="width:4.730em;height:auto;vertical-align:-0.256em"> tends to <img class="inline-scan" src="../../scans/p0524/i004.png" alt="Original inline notation, page 499" width="87" height="59" style="width:1.014em;height:auto;vertical-align:-0.198em">

Although the rule of false position may be considered more elementary than Newton's method, the latter has the great convenience of requiring only one value of <img class="inline-scan" src="../../scans/p0524/i005.png" alt="Original inline notation, page 499" width="41" height="40" style="width:0.478em;height:auto;vertical-align:0.012em"> as initial approximation instead of two values.

<img class="inline-scan" src="../../scans/p0524/i006.png" alt="Original inline notation, page 499" width="55" height="42" style="width:0.647em;height:auto;vertical-align:-0.012em"> *The Method of Iteration*

*The Iteration Scheme.* We now turn to a far-reaching scheme for solving equations written in the form

[![Original typesetting on page 499, passage 2](../../scans/p0524/b002.png)](../../scans/p0524/b002.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0524/i007-2.png" alt="Original inline notation, page 499" width="48" height="84" style="width:0.559em;height:auto;vertical-align:-0.221em"> is a continuous function with a continuous derivative. The solution of equations of the form <img class="inline-scan" src="../../scans/p0524/i008.png" alt="Original inline notation, page 499" width="318" height="84" style="width:3.705em;height:auto;vertical-align:-0.280em"> can be reduced to that of

[![Original typesetting on page 499, passage 3](../../scans/p0524/b003.png)](../../scans/p0524/b003.png)

different from zero.

In the particularly suggestive *method of iteration!* we begin again with a suitably chosen initial approximating value <img class="inline-scan" src="../../scans/p0524/i009.png" alt="Original inline notation, page 499" width="68" height="59" style="width:0.792em;height:auto;vertical-align:-0.210em"> and then determine a sequence <img class="inline-scan" src="../../scans/p0524/i010.png" alt="Original inline notation, page 499" width="445" height="57" style="width:5.184em;height:auto;vertical-align:-0.186em"> of values by the conditions

[![Original typesetting, page 499](../scans/reflow-bands/p0524/b004-0.png)](../scans/reflow-bands/p0524/b004-0.png)

If this "iteration" sequence <img class="inline-scan" src="../scans/reflow-bands/p0524/b004-1.png" alt="Printed notation, page 499" width="79" height="61" style="width:0.920em;height:auto;vertical-align:-0.248em"> converges to a limit <img class="inline-scan" src="../scans/reflow-bands/p0524/b004-2.png" alt="Printed notation, page 499" width="59" height="77" style="width:0.687em;height:auto;vertical-align:-0.179em"> then <img class="inline-scan" src="../scans/reflow-bands/p0524/b004-3.png" alt="Printed notation, page 499" width="303" height="87" style="width:3.530em;height:auto;vertical-align:-0.248em"> is a

[![Original typesetting, page 499](../scans/reflow-bands/p0524/b004-4.png)](../scans/reflow-bands/p0524/b004-4.png)

because of the continuity of the function <img class="inline-scan" src="../../scans/p0524/i011.png" alt="Original inline notation, page 499" width="67" height="90" style="width:0.781em;height:auto;vertical-align:-0.245em">

[![Original typesetting, page 499](../scans/reflow-bands/p0524/b005-0.png)](../scans/reflow-bands/p0524/b005-0.png)

verges to a solution under a very general assumption: If the first ap-

[![Original typesetting, page 499](../scans/reflow-bands/p0524/b005-1.png)](../scans/reflow-bands/p0524/b005-1.png)

For supposing that <img class="inline-scan" src="../../scans/p0524/i013.png" alt="Original inline notation, page 499" width="68" height="59" style="width:0.792em;height:auto;vertical-align:-0.198em"> lies in <img class="inline-scan" src="../../scans/p0524/i014.png" alt="Original inline notation, page 499" width="61" height="73" style="width:0.711em;height:auto;vertical-align:-0.151em"> we have

[![Original typesetting on page 499, passage 6](../../scans/p0524/b006.png)](../../scans/p0524/b006.png)

<img class="inline-scan" src="../scans/p0524/i015.png" alt="Original inline notation, page 499" width="21" height="31" style="width:0.293em;height:auto;vertical-align:0.279em"> Sometimes called the method of successive approximation. The method is used in many different mathematical contexts for solving equations of one kind or other. <img class="inline-scan" src="../scans/reflow-inline/p0524/i016-1.png" alt="Original printed text, page 499" width="22" height="75" style="width:0.307em;height:auto;vertical-align:-0.293em"> Although <img class="inline-scan" src="../scans/reflow-inline/p0524/i016-3.png" alt="Original printed text, page 499" width="33" height="75" style="width:0.460em;height:auto;vertical-align:-0.293em"> is unknown, we can very often determine such an interval a <img class="inline-scan" src="../scans/reflow-inline/p0524/i020-2.png" alt="Original printed text, page 499" width="185" height="76" style="width:2.581em;height:auto;vertical-align:-0.307em">

<a id="page-525"></a>

## Page 500

[Original page](../../scans/p0525.png)

By the mean value theorem, the right-hand side of this equation equals

[![Original typesetting on page 500, passage 1](../../scans/p0525/b001.png)](../../scans/p0525/b001.png)

so that <img class="inline-scan" src="../../scans/p0525/i001.png" alt="Original inline notation, page 500" width="70" height="58" style="width:0.808em;height:auto;vertical-align:-0.162em"> belongs to <img class="inline-scan" src="../../scans/p0525/i002.png" alt="Original inline notation, page 500" width="61" height="73" style="width:0.704em;height:auto;vertical-align:-0.150em"> and then also

[![Original typesetting on page 500, passage 2](../../scans/p0525/b002.png)](../../scans/p0525/b002.png)

In general, we obtain

[![Original typesetting on page 500, passage 3](../../scans/p0525/b003.png)](../../scans/p0525/b003.png)

since <img class="inline-scan" src="../scans/reflow-inline/p0525/i003-2.png" alt="Original inline notation, page 500" width="244" height="85" style="width:2.815em;height:auto;vertical-align:-0.265em"> as <img class="inline-scan" src="../scans/reflow-inline/p0525/i003-4.png" alt="Original inline notation, page 500" width="268" height="85" style="width:3.092em;height:auto;vertical-align:-0.265em"> our assertion is proved.

We see, moreover, from the preceding, that the iteration sequence <img class="inline-scan" src="../scans/reflow-bands/p0525/b004-0.png" alt="Printed notation, page 500" width="79" height="65" style="width:0.912em;height:auto;vertical-align:-0.235em"> does not converge when <img class="inline-scan" src="../scans/reflow-bands/p0525/b004-1.png" alt="Printed notation, page 500" width="325" height="87" style="width:3.750em;height:auto;vertical-align:-0.235em"> in an interval about <img class="inline-scan" src="../scans/reflow-bands/p0525/b004-2.png" alt="Printed notation, page 500" width="500" height="88" style="width:5.769em;height:auto;vertical-align:-0.259em"> we cannot make a general statement.

*Attracting and Repelling Fixed Points*

It is useful to consider the iteration process in terms of a mapping or transformation. The function <img class="inline-scan" src="../../scans/p0525/i004.png" alt="Original inline notation, page 500" width="310" height="85" style="width:3.577em;height:auto;vertical-align:-0.254em"> represents a transformation which maps a point <img class="inline-scan" src="../../scans/p0525/i005.png" alt="Original inline notation, page 500" width="43" height="40" style="width:0.496em;height:auto;vertical-align:0.012em"> on the number axis into an image point <img class="inline-scan" src="../../scans/p0525/i006.png" alt="Original inline notation, page 500" width="43" height="58" style="width:0.496em;height:auto;vertical-align:-0.196em"> of this number axis (see <img class="inline-scan" src="../scans/p0525/i007.png" alt="Original inline notation, page 500" width="217" height="85" style="width:2.504em;height:auto;vertical-align:-0.265em"> The solution <img class="inline-scan" src="../../scans/p0525/i008.png" alt="Original inline notation, page 500" width="38" height="72" style="width:0.438em;height:auto;vertical-align:-0.127em"> is then a point not changed by the transformation <img class="inline-scan" src="../../scans/p0525/i009.png" alt="Original inline notation, page 500" width="68" height="85" style="width:0.785em;height:auto;vertical-align:-0.231em"> a so-called *fixed point,* and the problem is thus one of finding a fixed point of the mapping; this problem is solvable by iteration when <img class="inline-scan" src="../scans/reflow-bands/p0525/b005-0.png" alt="Printed notation, page 500" width="563" height="90" style="width:6.496em;height:auto;vertical-align:-0.246em"> as we have seen.

The mapping <img class="inline-scan" src="../../scans/p0525/i010.png" alt="Original inline notation, page 500" width="311" height="85" style="width:3.588em;height:auto;vertical-align:-0.208em"> of the neighborhood of the root or fixed point <img class="inline-scan" src="../scans/reflow-bands/p0525/b006-0.png" alt="Printed notation, page 500" width="42" height="74" style="width:0.485em;height:auto;vertical-align:-0.097em"> has, for <img class="inline-scan" src="../scans/reflow-bands/p0525/b006-1.png" alt="Printed notation, page 500" width="554" height="90" style="width:6.392em;height:auto;vertical-align:-0.259em"> the property of being <em>contracting,</em> that is, diminishing the distance of the original from the fixed point. Such fixed points of contracting mappings are called *attracting fixed* *points.* Their construction by iteration converges as the terms of a geometric series with the quotient <img class="inline-scan" src="../../scans/p0525/i011.png" alt="Original inline notation, page 500" width="58" height="65" style="width:0.669em;height:auto;vertical-align:-0.277em">

If the root <img class="inline-scan" src="../../scans/p0525/i012.png" alt="Original inline notation, page 500" width="56" height="75" style="width:0.646em;height:auto;vertical-align:-0.138em"> or the corresponding fixed point of our transformation

[![Original typesetting on page 500, passage 7](../../scans/p0525/b007.png)](../../scans/p0525/b007.png)

the *transformation is expanding,* the iteration process diverges, and the *fixed point* is called repelling.

If at the fixed point we have <img class="inline-scan" src="../../scans/p0525/i013.png" alt="Original inline notation, page 500" width="392" height="85" style="width:4.523em;height:auto;vertical-align:-0.208em"> no general statements concerning the convergence of the iterations can be made; such fixed points are sometimes called *indifferent.*

The following observation should be stressed: a fixed point <img class="inline-scan" src="../../scans/p0525/i014.png" alt="Original inline notation, page 500" width="37" height="71" style="width:0.427em;height:auto;vertical-align:-0.092em"> of the mapping <img class="inline-scan" src="../scans/reflow-bands/p0525/b008-0.png" alt="Printed notation, page 500" width="51" height="85" style="width:0.588em;height:auto;vertical-align:-0.212em"> is automatically also a fixed point for <img class="inline-scan" src="../scans/reflow-bands/p0525/b008-1.png" alt="Printed notation, page 500" width="70" height="62" style="width:0.808em;height:auto;vertical-align:-0.236em"> the inverse mapping

[![Original typesetting, page 500](../scans/reflow-bands/p0525/b008-2.png)](../scans/reflow-bands/p0525/b008-2.png)

<img class="inline-scan" src="../scans/reflow-bands/p0525/b008-3.png" alt="Printed notation, page 500" width="311" height="83" style="width:3.588em;height:auto;vertical-align:-0.211em"> is the inverse function of <img class="inline-scan" src="../scans/reflow-bands/p0525/b008-4.png" alt="Printed notation, page 500" width="69" height="86" style="width:0.796em;height:auto;vertical-align:-0.223em"> then <img class="inline-scan" src="../scans/reflow-bands/p0525/b008-5.png" alt="Printed notation, page 500" width="393" height="87" style="width:4.535em;height:auto;vertical-align:-0.223em"> Thus <img class="inline-scan" src="../scans/reflow-bands/p0525/b008-6.png" alt="Printed notation, page 500" width="38" height="73" style="width:0.438em;height:auto;vertical-align:-0.085em"> is an attracting fixed point for this inverse mapping and it is possible to replace the originally divergent iteration scheme by a convergent one

<a id="page-526"></a>

## Page 501

[Original page](../../scans/p0526.png)

[![Figure 6.7](../scans/reflow-figures/0526-001-01.png)](../scans/reflow-figures/0526-001-01.png)

**Figure 6.7** Intersection (ξ, ξ) of the curves *y* = tan *x* and *y* = *x*.

for the inverse mapping. As an example we consider the equation

[![Original typesetting on page 501, passage 2](../../scans/p0526/b002.png)](../../scans/p0526/b002.png)

the equation in the inverse form (using the notation <img class="inline-scan" src="../../scans/p0526/i001.png" alt="Original inline notation, page 501" width="324" height="54" style="width:3.738em;height:auto;vertical-align:-0.012em"> for the

[![Original typesetting, page 501](../scans/reflow-bands/p0526/b003-0.png)](../scans/reflow-bands/p0526/b003-0.png)

the sequence defined by <img class="inline-scan" src="../scans/reflow-bands/p0526/b003-1.png" alt="Printed notation, page 501" width="807" height="77" style="width:9.312em;height:auto;vertical-align:-0.235em"> and, say, <img class="inline-scan" src="../scans/reflow-bands/p0526/b003-2.png" alt="Printed notation, page 501" width="266" height="61" style="width:3.069em;height:auto;vertical-align:-0.188em"> converges to <img class="inline-scan" src="../scans/reflow-bands/p0526/b003-3.png" alt="Printed notation, page 501" width="57" height="74" style="width:0.658em;height:auto;vertical-align:-0.119em">

<a id="page-527"></a>

## Page 502

[Original page](../../scans/p0527.png)

<img class="inline-scan" src="../../scans/p0527/i001.png" alt="Original inline notation, page 502" width="59" height="60" style="width:0.715em;height:auto;vertical-align:-0.012em"> *Iterations* ***and*** *Newton's Procedure*

As mentioned before the solution of an equation of the form <img class="inline-scan" src="../scans/reflow-inline/p0527/i002-1.png" alt="Original printed text, page 502" width="322" height="85" style="width:3.826em;height:auto;vertical-align:-0.261em"> can be reduced to that of the form <img class="inline-scan" src="../scans/reflow-inline/p0527/i004-2.png" alt="Original printed text, page 502" width="310" height="85" style="width:3.683em;height:auto;vertical-align:-0.238em"> if we choose for <img class="inline-scan" src="../scans/reflow-inline/p0527/i006-2.png" alt="Original inline notation, page 502" width="48" height="85" style="width:0.570em;height:auto;vertical-align:-0.238em"> any expression of the form

[![Original typesetting on page 502, passage 1](../../scans/p0527/b001.png)](../../scans/p0527/b001.png)

where <i>c</i>(<i>x</i>) is a nonvanishing function. If we want to solve the resulting equation <img class="inline-scan" src="../scans/reflow-inline/p0527/i008-2.png" alt="Original inline notation, page 502" width="311" height="90" style="width:3.695em;height:auto;vertical-align:-0.297em"> by iteration we have to make sure by a suitable choice of <img class="inline-scan" src="../scans/reflow-bands/p0527/b002-0.png" alt="Printed notation, page 502" width="131" height="81" style="width:1.556em;height:auto;vertical-align:-0.206em"> that the fixed point <img class="inline-scan" src="../scans/reflow-bands/p0527/b002-1.png" alt="Printed notation, page 502" width="39" height="73" style="width:0.463em;height:auto;vertical-align:-0.111em"> of the mapping <img class="inline-scan" src="../scans/reflow-bands/p0527/b002-2.png" alt="Printed notation, page 502" width="51" height="87" style="width:0.606em;height:auto;vertical-align:-0.253em"> is "attractive", that is, that <img class="inline-scan" src="../scans/reflow-bands/p0527/b002-3.png" alt="Printed notation, page 502" width="395" height="87" style="width:4.693em;height:auto;vertical-align:-0.230em"> Now for the solution <img class="inline-scan" src="../scans/reflow-bands/p0527/b002-4.png" alt="Printed notation, page 502" width="466" height="87" style="width:5.537em;height:auto;vertical-align:-0.277em"> we have

[![Original typesetting, page 502](../scans/reflow-bands/p0527/b002-5.png)](../scans/reflow-bands/p0527/b002-5.png)

The simplest choice is to take for <img class="inline-scan" src="../../scans/p0527/i009.png" alt="Original inline notation, page 502" width="128" height="79" style="width:1.521em;height:auto;vertical-align:-0.202em"> the expression <img class="inline-scan" src="../scans/reflow-inline/p0527/i010-1.png" alt="Original inline notation, page 502" width="236" height="88" style="width:2.804em;height:auto;vertical-align:-0.297em"> Then

[![Original typesetting on page 502, passage 3](../../scans/p0527/b003.png)](../../scans/p0527/b003.png)

sequence

[![Original typesetting on page 502, passage 4](../../scans/p0527/b004.png)](../../scans/p0527/b004.png)

which is just the sequence of approximations <img class="inline-scan" src="../../scans/p0527/i011.png" alt="Original inline notation, page 502" width="415" height="86" style="width:4.931em;height:auto;vertical-align:-0.297em"> in Newton's method. For the error <img class="inline-scan" src="../scans/reflow-bands/p0527/b005-0.png" alt="Printed notation, page 502" width="450" height="81" style="width:5.347em;height:auto;vertical-align:-0.230em"> we have the estimate

[![Original typesetting, page 502](../scans/reflow-bands/p0527/b005-1.png)](../scans/reflow-bands/p0527/b005-1.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0527/b005-2.png" alt="Printed notation, page 502" width="42" height="65" style="width:0.499em;height:auto;vertical-align:-0.265em"> is the maximum of <img class="inline-scan" src="../scans/reflow-bands/p0527/b005-3.png" alt="Printed notation, page 502" width="202" height="86" style="width:2.400em;height:auto;vertical-align:-0.241em"> in the interval with end points <img class="inline-scan" src="../scans/reflow-bands/p0527/b005-4.png" alt="Printed notation, page 502" width="40" height="73" style="width:0.475em;height:auto;vertical-align:-0.146em"> and <img class="inline-scan" src="../scans/reflow-bands/p0527/b005-5.png" alt="Printed notation, page 502" width="100" height="61" style="width:1.188em;height:auto;vertical-align:-0.242em"> Since here

[![Original typesetting, page 502](../scans/reflow-bands/p0527/b005-6.png)](../scans/reflow-bands/p0527/b005-6.png)

order of <img class="inline-scan" src="../../scans/p0527/i012.png" alt="Original inline notation, page 502" width="99" height="79" style="width:1.176em;height:auto;vertical-align:-0.214em"> and thus confirm again the quadratic character of the approximation in Newton's method.

Another simple choice for <img class="inline-scan" src="../../scans/p0527/i013.png" alt="Original inline notation, page 502" width="128" height="81" style="width:1.521em;height:auto;vertical-align:-0.214em"> is to take the constant value <img class="inline-scan" src="../../scans/p0527/i014.png" alt="Original inline notation, page 502" width="267" height="86" style="width:3.172em;height:auto;vertical-align:-0.273em"> leading to the recursion formula

[![Original typesetting, page 502](../scans/reflow-bands/p0527/b006-0.png)](../scans/reflow-bands/p0527/b006-0.png)

Here <img class="inline-scan" src="../scans/reflow-bands/p0527/b006-1.png" alt="Printed notation, page 502" width="1069" height="91" style="width:12.701em;height:auto;vertical-align:-0.278em"> is continuous and different from zero, we will have an attractive fixed point <img class="inline-scan" src="../scans/reflow-bands/p0527/b006-2.png" alt="Printed notation, page 502" width="40" height="72" style="width:0.475em;height:auto;vertical-align:-0.100em"> if our initial approximation <img class="inline-scan" src="../scans/reflow-bands/p0527/b006-3.png" alt="Printed notation, page 502" width="72" height="61" style="width:0.855em;height:auto;vertical-align:-0.219em"> is already so close to the solution <img class="inline-scan" src="../scans/reflow-bands/p0527/b006-4.png" alt="Printed notation, page 502" width="221" height="73" style="width:2.626em;height:auto;vertical-align:-0.124em">

[![Original typesetting, page 502](../scans/reflow-bands/p0527/b006-5.png)](../scans/reflow-bands/p0527/b006-5.png)

<a id="page-528"></a>

## Page 503

[Original page](../../scans/p0528.png)

[![Original typesetting on page 503, passage 1](../../scans/p0528/b001.png)](../../scans/p0528/b001.png)

This iteration sequence is somewhat simpler than the one used in Newton's method; however, convergence will be much slower, like that for a geometric progression, as is the case with most iteration schemes.

*Examples.* As an example we consider the cubic equation

[![Original typesetting, page 503](../scans/reflow-bands/p0528/b003-0.png)](../scans/reflow-bands/p0528/b003-0.png)

Since <img class="inline-scan" src="../scans/reflow-bands/p0528/b003-1.png" alt="Printed notation, page 503" width="1156" height="87" style="width:13.468em;height:auto;vertical-align:-0.238em"> a root <img class="inline-scan" src="../scans/reflow-bands/p0528/b003-2.png" alt="Printed notation, page 503" width="40" height="74" style="width:0.466em;height:auto;vertical-align:-0.110em"> certainly exists in the

[![Original typesetting, page 503](../scans/reflow-bands/p0528/b003-3.png)](../scans/reflow-bands/p0528/b003-3.png)

the interval contains only one root. By Newton's method we find starting with the approximation <img class="inline-scan" src="../scans/reflow-bands/p0528/b004-0.png" alt="Printed notation, page 503" width="237" height="79" style="width:2.761em;height:auto;vertical-align:-0.226em"> successively

[![Original typesetting, page 503](../scans/reflow-bands/p0528/b004-1.png)](../scans/reflow-bands/p0528/b004-1.png)

Since <img class="inline-scan" src="../scans/reflow-bands/p0528/b004-2.png" alt="Printed notation, page 503" width="756" height="87" style="width:8.808em;height:auto;vertical-align:-0.248em"> the root <img class="inline-scan" src="../scans/reflow-bands/p0528/b004-3.png" alt="Printed notation, page 503" width="40" height="74" style="width:0.466em;height:auto;vertical-align:-0.120em"> lies between <img class="inline-scan" src="../scans/reflow-bands/p0528/b004-4.png" alt="Printed notation, page 503" width="349" height="65" style="width:4.066em;height:auto;vertical-align:-0.039em"> In the interval <img class="inline-scan" src="../scans/reflow-bands/p0528/b004-5.png" alt="Printed notation, page 503" width="524" height="80" style="width:6.105em;height:auto;vertical-align:-0.156em"> and a <img class="inline-scan" src="../scans/reflow-bands/p0528/b004-6.png" alt="Printed notation, page 503" width="255" height="65" style="width:2.971em;height:auto;vertical-align:-0.028em"> then in the interval <img class="inline-scan" src="../scans/reflow-bands/p0528/b004-7.png" alt="Printed notation, page 503" width="363" height="73" style="width:4.229em;height:auto;vertical-align:-0.145em"> <img class="inline-scan" src="../scans/reflow-bands/p0528/b004-8.png" alt="Printed notation, page 503" width="463" height="77" style="width:5.394em;height:auto;vertical-align:-0.145em"> we have the estimates

[![Original typesetting, page 503](../scans/reflow-bands/p0528/b004-9.png)](../scans/reflow-bands/p0528/b004-9.png)

It follows <img class="inline-scan" src="../scans/reflow-inline/p0528/i001-2.png" alt="Original printed text, page 503" width="582" height="85" style="width:6.781em;height:auto;vertical-align:-0.256em"> that

[![Original typesetting on page 503, passage 5](../../scans/p0528/b005.png)](../../scans/p0528/b005.png)

cessively

[![Original typesetting on page 503, passage 6](../../scans/p0528/b006.png)](../../scans/p0528/b006.png)

If this degree of approximation is not sufficient, we obtain a further approximation <img class="inline-scan" src="../scans/reflow-bands/p0528/b007-0.png" alt="Printed notation, page 503" width="71" height="59" style="width:0.827em;height:auto;vertical-align:-0.191em"> with an error <img class="inline-scan" src="../scans/reflow-bands/p0528/b007-1.png" alt="Printed notation, page 503" width="1368" height="86" style="width:15.938em;height:auto;vertical-align:-0.249em">

All <img class="inline-scan" src="../scans/reflow-inline/p0528/i002-2.png" alt="Original inline notation, page 503" width="77" height="79" style="width:0.897em;height:auto;vertical-align:-0.198em"> after <img class="inline-scan" src="../scans/reflow-inline/p0528/i002-4.png" alt="Original inline notation, page 503" width="70" height="79" style="width:0.815em;height:auto;vertical-align:-0.198em"> must be larger than <img class="inline-scan" src="../../scans/p0528/i003.png" alt="Original inline notation, page 503" width="38" height="71" style="width:0.443em;height:auto;vertical-align:-0.105em"> as is obvious from the fact that <img class="inline-scan" src="../scans/p0528/i004.png" alt="Original inline notation, page 503" width="334" height="87" style="width:3.891em;height:auto;vertical-align:-0.245em"> are positive, which implies that

[![Original typesetting, page 503](../scans/reflow-bands/p0528/b008-0.png)](../scans/reflow-bands/p0528/b008-0.png)

Applying instead the rule of false position <img class="inline-scan" src="../scans/reflow-bands/p0528/b008-1.png" alt="Printed notation, page 503" width="443" height="87" style="width:5.161em;height:auto;vertical-align:-0.319em"> to the values <img class="inline-scan" src="../../scans/p0528/i005.png" alt="Original inline notation, page 503" width="182" height="59" style="width:2.120em;height:auto;vertical-align:-0.198em"> we find for the intersection <img class="inline-scan" src="../../scans/p0528/i006.png" alt="Original inline notation, page 503" width="38" height="70" style="width:0.443em;height:auto;vertical-align:-0.093em"> with the <img class="inline-scan" src="../scans/p0528/i007.png" alt="Original inline notation, page 503" width="203" height="63" style="width:2.365em;height:auto;vertical-align:-0.047em"> of the secant joining the points <img class="inline-scan" src="../scans/reflow-bands/p0528/b009-0.png" alt="Printed notation, page 503" width="849" height="89" style="width:9.891em;height:auto;vertical-align:-0.250em">

[![Original typesetting, page 503](../scans/reflow-bands/p0528/b009-1.png)](../scans/reflow-bands/p0528/b009-1.png)

<a id="page-529"></a>

## Page 504

[Original page](../../scans/p0529.png)

Since the curve is convex in the interval in question, the secant lies above the curve and the approximation <img class="inline-scan" src="../../scans/p0529/i006.png" alt="Original inline notation, page 504" width="39" height="72" style="width:0.450em;height:auto;vertical-align:-0.104em"> must be less than the root <img class="inline-scan" src="../../scans/p0529/i007.png" alt="Original inline notation, page 504" width="56" height="72" style="width:0.646em;height:auto;vertical-align:-0.115em">

As a second example, let us solve the equation

[![Original typesetting on page 504, passage 1](../../scans/p0529/b001.png)](../../scans/p0529/b001.png)

a first approximation. Using ten-digit logarithmic tables we obtain the successive approximations

[![Original typesetting on page 504, passage 2](../../scans/p0529/b002.png)](../../scans/p0529/b002.png)

### Appendix {#chapter-06-s4}

### ∗ A.1 Stirling’s Formula {#chapter-06-s5}

In many applications, particularly in statistics and the theory of probability, we find it necessary to have a simple approximation to <img class="inline-scan" src="../scans/p0529/i008.png" alt="Original inline notation, page 504" width="164" height="62" style="width:1.892em;height:auto;vertical-align:0.012em"> an elementary function of <img class="inline-scan" src="../../scans/p0529/i009.png" alt="Original inline notation, page 504" width="60" height="42" style="width:0.692em;height:auto;vertical-align:-0.023em"> Such an expression is given by the following theorem, which bears the name of its discoverer, Stirling (see also

[![Original typesetting on page 504, passage 5](../../scans/p0529/b005.png)](../../scans/p0529/b005.png)

*more exactly,*

[![Original typesetting on page 504, passage 6](../../scans/p0529/b006.png)](../../scans/p0529/b006.png)

In other words, the expressions <img class="inline-scan" src="../scans/reflow-inline/p0529/i010-1.png" alt="Original inline notation, page 504" width="68" height="100" style="width:0.785em;height:auto;vertical-align:-0.162em"> and <img class="inline-scan" src="../scans/reflow-inline/p0529/i010-3.png" alt="Original inline notation, page 504" width="493" height="100" style="width:5.689em;height:auto;vertical-align:-0.162em"> differ only by a small percentage when the value of <img class="inline-scan" src="../../scans/p0529/i011.png" alt="Original inline notation, page 504" width="40" height="41" style="width:0.462em;height:auto;vertical-align:-0.012em"> is large-as we say, the two expressions are *asymptotically equal-and* at the same time the factor

[![Original typesetting, page 504](../scans/reflow-bands/p0529/b007-0.png)](../scans/reflow-bands/p0529/b007-0.png)

mation.

We are led to this remarkable formula if we attempt to evaluate the area under the curve <img class="inline-scan" src="../scans/reflow-inline/p0529/i013-2.png" alt="Original printed text, page 504" width="386" height="86" style="width:4.454em;height:auto;vertical-align:-0.265em"> By integration <img class="inline-scan" src="../scans/reflow-inline/p0529/i014-2.png" alt="Original printed text, page 504" width="262" height="85" style="width:3.023em;height:auto;vertical-align:-0.254em"> we find that <img class="inline-scan" src="../scans/reflow-inline/p0529/i016-1.png" alt="Original printed text, page 504" width="116" height="79" style="width:1.338em;height:auto;vertical-align:-0.196em"> the exact area under this curve between the ordinates <img class="inline-scan" src="../scans/reflow-inline/p0529/i019-2.png" alt="Original printed text, page 504" width="199" height="67" style="width:2.296em;height:auto;vertical-align:-0.012em"> and

[![Original typesetting on page 504, passage 8](../../scans/p0529/b008.png)](../../scans/p0529/b008.png)

<img class="inline-scan" src="../../scans/p0529/i020.png" alt="Original inline notation, page 504" width="22" height="31" style="width:0.300em;height:auto;vertical-align:0.286em"> The method used here is a special instance of the Euler <img class="inline-scan" src="../scans/p0529/i021.png" alt="Original inline notation, page 504" width="334" height="54" style="width:4.555em;height:auto;vertical-align:-0.027em"> formula which will be discussed in Chapter <img class="inline-scan" src="../../scans/p0529/i022.png" alt="Original inline notation, page 504" width="285" height="72" style="width:3.886em;height:auto;vertical-align:-0.273em">

<a id="page-530"></a>

## Page 505

[Original page](../../scans/p0530.png)

<img class="inline-scan" src="../scans/reflow-inline/p0530/i001-1.png" alt="Original printed text, page 505" width="229" height="86" style="width:2.655em;height:auto;vertical-align:-0.278em"> is given by

[![Original typesetting on page 505, passage 1](../../scans/p0530/b001.png)](../../scans/p0530/b001.png)

If, however, we estimate the area by the trapezoid rule, erecting ordinates at <img class="inline-scan" src="../scans/reflow-bands/p0530/b002-0.png" alt="Printed notation, page 505" width="946" height="77" style="width:10.915em;height:auto;vertical-align:-0.166em"> as in Fig. <img class="inline-scan" src="../scans/reflow-bands/p0530/b002-1.png" alt="Printed notation, page 505" width="123" height="79" style="width:1.419em;height:auto;vertical-align:-0.189em"> we obtain an approximate value <img class="inline-scan" src="../../scans/p0530/i002.png" alt="Original inline notation, page 505" width="84" height="78" style="width:0.969em;height:auto;vertical-align:-0.219em"> for the area <img class="inline-scan" src="../../scans/p0530/i003.png" alt="Original inline notation, page 505" width="526" height="87" style="width:6.069em;height:auto;vertical-align:-0.288em">

[![Original typesetting on page 505, passage 3](../../scans/p0530/b003.png)](../../scans/p0530/b003.png)

If we make the reasonable assumption that <img class="inline-scan" src="../scans/reflow-inline/p0530/i004-1.png" alt="Original inline notation, page 505" width="95" height="81" style="width:1.096em;height:auto;vertical-align:-0.219em"> and <img class="inline-scan" src="../scans/reflow-inline/p0530/i004-3.png" alt="Original inline notation, page 505" width="83" height="81" style="width:0.958em;height:auto;vertical-align:-0.219em"> are of the same order of magnitude, we find at once that *n*! and *n*<sup>*n*+½</sup>*e*<sup>−*n*</sup> are of the same order of magnitude, which is essentially what is stated in Stirling's

[![Figure 6.8](../scans/reflow-figures/0530-004-01.png)](../scans/reflow-figures/0530-004-01.png)

**Figure 6.8**

[![Original typesetting on page 505, passage 5](../../scans/p0530/b005.png)](../../scans/p0530/b005.png)

To make this argument precise, we first show that the difference

[![Original typesetting, page 505](../scans/reflow-bands/p0530/b006-0.png)](../scans/reflow-bands/p0530/b006-0.png)

and the area under the secant in the strip <img class="inline-scan" src="../scans/reflow-bands/p0530/b006-1.png" alt="Printed notation, page 505" width="570" height="73" style="width:6.577em;height:auto;vertical-align:-0.097em"> Since the

[![Original typesetting, page 505](../scans/reflow-bands/p0530/b006-2.png)](../scans/reflow-bands/p0530/b006-2.png)

<img class="inline-scan" src="../scans/reflow-inline/p0530/i005-1.png" alt="Original inline notation, page 505" width="108" height="85" style="width:1.246em;height:auto;vertical-align:-0.242em"> Fig. <img class="inline-scan" src="../scans/reflow-inline/p0530/i005-3.png" alt="Original inline notation, page 505" width="128" height="85" style="width:1.477em;height:auto;vertical-align:-0.242em"> than the difference between the area under the tangent

<a id="page-531"></a>

## Page 506

[Original page](../../scans/p0531.png)

[![Figure 6.9](../scans/reflow-figures/0531-001-01.png)](../scans/reflow-figures/0531-001-01.png)

**Figure 6.9**

at *x* = *k* + ½ and the area under the secant; hence we have the inequality

[![Original typesetting, page 506](../scans/reflow-bands/p0531/b002-0.png)](../scans/reflow-bands/p0531/b002-0.png)

Adding these inequalities for <img class="inline-scan" src="../scans/reflow-bands/p0531/b002-1.png" alt="Printed notation, page 506" width="728" height="76" style="width:8.482em;height:auto;vertical-align:-0.167em"> we find that all the terms on the right-hand side except two will cancel out, and (since

[![Original typesetting on page 506, passage 3](../../scans/p0531/b003.png)](../../scans/p0531/b003.png)

Since <img class="inline-scan" src="../scans/reflow-inline/p0531/i001-2.png" alt="Original inline notation, page 506" width="76" height="79" style="width:0.885em;height:auto;vertical-align:-0.221em"> is bounded, and in addition monotonic increasing it tends

[![Original typesetting on page 506, passage 4](../../scans/p0531/b004.png)](../../scans/p0531/b004.png)

The sequence <img class="inline-scan" src="../../scans/p0531/i002.png" alt="Original inline notation, page 506" width="78" height="56" style="width:0.909em;height:auto;vertical-align:-0.210em"> is monotonic *decreasing* and tends to the limit

[![Original typesetting on page 506, passage 5](../../scans/p0531/b005.png)](../../scans/p0531/b005.png)

<a id="page-532"></a>

## Page 507

[Original page](../../scans/p0532.png)

Hence we have

[![Original typesetting on page 507, passage 1](../../scans/p0532/b001.png)](../../scans/p0532/b001.png)

It only remains for us to find the actual value of the limit <i>a</i>. Here we make use of the formula <img class="inline-scan" src="../scans/reflow-bands/p0532/b002-0.png" alt="Printed notation, page 507" width="136" height="81" style="width:1.584em;height:auto;vertical-align:-0.214em"> of Chapter <img class="inline-scan" src="../scans/reflow-bands/p0532/b002-1.png" alt="Printed notation, page 507" width="330" height="85" style="width:3.845em;height:auto;vertical-align:-0.273em">

[![Original typesetting, page 507](../scans/reflow-bands/p0532/b002-2.png)](../scans/reflow-bands/p0532/b002-2.png)

immediately obtain

[![Original typesetting on page 507, passage 3](../../scans/p0532/b003.png)](../../scans/p0532/b003.png)

from which <img class="inline-scan" src="../scans/p0532/i002.png" alt="Original inline notation, page 507" width="344" height="98" style="width:4.008em;height:auto;vertical-align:-0.117em"> The proof of Stirling's formula is thus complete.

In addition to its theoretical interest, Stirling's formula is a very useful tool for the numerical calculation of <img class="inline-scan" src="../scans/reflow-inline/p0532/i003-1.png" alt="Original inline notation, page 507" width="70" height="62" style="width:0.815em;height:auto;vertical-align:-0.035em"> when <i>n</i> is large. Instead of multiplying together a large number of integers, we have merely to calculate Stirling's expression by means of logarithms which involves far fewer operations. Thus for <img class="inline-scan" src="../scans/p0532/i004.png" alt="Original inline notation, page 507" width="248" height="61" style="width:2.889em;height:auto;vertical-align:-0.023em"> we obtain the value <img class="inline-scan" src="../scans/reflow-inline/p0532/i005-1.png" alt="Original inline notation, page 507" width="281" height="64" style="width:3.274em;height:auto;vertical-align:-0.035em"> for Stirling's expression (using seven-figure tables), whereas the exact value of <img class="inline-scan" src="../scans/reflow-inline/p0532/i006-2.png" alt="Original inline notation, page 507" width="101" height="64" style="width:1.177em;height:auto;vertical-align:-0.012em"> is <img class="inline-scan" src="../scans/reflow-inline/p0532/i006-4.png" alt="Original inline notation, page 507" width="303" height="64" style="width:3.530em;height:auto;vertical-align:-0.012em"> The percentage error is barely <img class="inline-scan" src="../scans/p0532/i007.png" alt="Original inline notation, page 507" width="138" height="83" style="width:1.608em;height:auto;vertical-align:-0.198em">

### Problems {#chapter-06-s6}

[![Original typesetting on page 507, passage 5](../scans/p0532/b005.png)](../scans/p0532/b005.png)

<img class="inline-scan" src="../scans/p0532/i008.png" alt="Original inline notation, page 507" width="54" height="55" style="width:0.697em;height:auto;vertical-align:-0.013em"> Prove if <img class="inline-scan" src="../scans/p0532/i009.png" alt="Original inline notation, page 507" width="336" height="81" style="width:4.335em;height:auto;vertical-align:-0.297em"> that the trapezoid rule yields a greater value and the tangent rule a lesser value than the exact integral of <i>f</i>.

2. Estimate the value <img class="inline-scan" src="../scans/reflow-inline/p0532/i012-2.png" alt="Original printed text, page 507" width="458" height="73" style="width:5.910em;height:auto;vertical-align:-0.194em"> needed for a calculation by Simpson's rule accurate to <img class="inline-scan" src="../scans/reflow-bands/p0532/b006-0.png" alt="Printed notation, page 507" width="49" height="63" style="width:0.632em;height:auto;vertical-align:-0.315em"> decimal places of

[![Original typesetting, page 507](../scans/reflow-bands/p0532/b006-1.png)](../scans/reflow-bands/p0532/b006-1.png)

<img class="inline-scan" src="../scans/reflow-bands/p0532/b006-2.png" alt="Printed notation, page 507" width="59" height="58" style="width:0.761em;height:auto;vertical-align:-0.018em"> Estimate in terms of <img class="inline-scan" src="../scans/reflow-bands/p0532/b006-3.png" alt="Printed notation, page 507" width="899" height="73" style="width:11.600em;height:auto;vertical-align:-0.186em"> the number of points needed to calculate within an error <img class="inline-scan" src="../scans/p0532/i015.png" alt="Original inline notation, page 507" width="27" height="31" style="width:0.348em;height:auto;vertical-align:0.013em"> the elliptic integral

[![Original typesetting on page 507, passage 7](../../scans/p0532/b007.png)](../../scans/p0532/b007.png)

4. Let <img class="inline-scan" src="../scans/reflow-inline/p0532/i016-3.png" alt="Original inline notation, page 507" width="141" height="79" style="width:1.820em;height:auto;vertical-align:-0.284em"> be a continuous function on the interval <img class="inline-scan" src="../scans/reflow-inline/p0532/i017-1.png" alt="Original inline notation, page 507" width="515" height="67" style="width:6.646em;height:auto;vertical-align:-0.116em"> with a uniformly bounded derivative: <img class="inline-scan" src="../scans/reflow-inline/p0532/i018-1.png" alt="Original inline notation, page 507" width="412" height="82" style="width:5.316em;height:auto;vertical-align:-0.284em"> for <img class="inline-scan" src="../scans/reflow-inline/p0532/i018-3.png" alt="Original inline notation, page 507" width="104" height="82" style="width:1.342em;height:auto;vertical-align:-0.284em"> a constant. Prove

<a id="page-533"></a>

## Page 508

[Original page](../../scans/p0533.png)

that for any fixed point <img class="inline-scan" src="../scans/p0533/i001.png" alt="Original inline notation, page 508" width="614" height="69" style="width:7.838em;height:auto;vertical-align:-0.179em"> the estimate

[![Original typesetting on page 508, passage 1](../../scans/p0533/b001.png)](../../scans/p0533/b001.png)

<img class="inline-scan" src="../../scans/p0533/i002.png" alt="Original inline notation, page 508" width="53" height="55" style="width:0.677em;height:auto;vertical-align:-0.013em"> The period of a pendulum is given by

[![Original typesetting on page 508, passage 2](../../scans/p0533/b002.png)](../../scans/p0533/b002.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0533/i003-2.png" alt="Original inline notation, page 508" width="23" height="57" style="width:0.294em;height:auto;vertical-align:-0.026em"> is the length of the pendulum. If the pendulum drives a clock which gains a minute per day determine the necessary correction in <img class="inline-scan" src="../scans/p0533/i004.png" alt="Original inline notation, page 508" width="36" height="58" style="width:0.460em;height:auto;vertical-align:-0.026em">

<img class="inline-scan" src="../scans/p0533/i005.png" alt="Original inline notation, page 508" width="55" height="55" style="width:0.702em;height:auto;vertical-align:-0.013em"> To measure the height of a hill, a tower <img class="inline-scan" src="../scans/p0533/i006.png" alt="Original inline notation, page 508" width="106" height="55" style="width:1.353em;height:auto;vertical-align:0.000em"> meters high on top of the hill is observed from the plain. The angle of elevation of the base of the tower is <img class="inline-scan" src="../scans/p0533/i007.png" alt="Original inline notation, page 508" width="104" height="55" style="width:1.328em;height:auto;vertical-align:-0.026em"> and the tower itself subtends an angle of <img class="inline-scan" src="../scans/p0533/i008.png" alt="Original inline notation, page 508" width="84" height="57" style="width:1.072em;height:auto;vertical-align:-0.038em"> What are the limits

[![Original typesetting on page 508, passage 3](../../scans/p0533/b003.png)](../../scans/p0533/b003.png)

<img class="inline-scan" src="../../scans/p0533/i009.png" alt="Original inline notation, page 508" width="180" height="70" style="width:2.298em;height:auto;vertical-align:-0.179em"> To solve the equation <img class="inline-scan" src="../../scans/p0533/i010.png" alt="Original inline notation, page 508" width="301" height="80" style="width:3.843em;height:auto;vertical-align:-0.294em"> show how best to choose the constant <i>a</i> so that the iteration scheme

[![Original typesetting on page 508, passage 4](../../scans/p0533/b004.png)](../../scans/p0533/b004.png)

converges as rapidly as possible in the neighborhood of the solution.

<img class="inline-scan" src="../../scans/p0533/i012.png" alt="Original inline notation, page 508" width="85" height="69" style="width:1.085em;height:auto;vertical-align:-0.166em"> Apply this method to solve the equation for <img class="inline-scan" src="../../scans/p0533/i013.png" alt="Original inline notation, page 508" width="136" height="86" style="width:1.736em;height:auto;vertical-align:-0.153em">

[![Original typesetting on page 508, passage 5](../../scans/p0533/b005.png)](../../scans/p0533/b005.png)

<img class="inline-scan" src="../../scans/p0533/i014.png" alt="Original inline notation, page 508" width="81" height="69" style="width:1.034em;height:auto;vertical-align:-0.179em"> Show if <img class="inline-scan" src="../../scans/p0533/i015.png" alt="Original inline notation, page 508" width="199" height="63" style="width:2.540em;height:auto;vertical-align:-0.115em"> that the number of accurate decimal places is at least doubled at each step of the iteration scheme obtained in <img class="inline-scan" src="../../scans/p0533/i016.png" alt="Original inline notation, page 508" width="103" height="70" style="width:1.315em;height:auto;vertical-align:-0.191em">

<img class="inline-scan" src="../../scans/p0533/i017.png" alt="Original inline notation, page 508" width="183" height="70" style="width:2.336em;height:auto;vertical-align:-0.179em"> Show how best to choose a polynomial

[![Original typesetting, page 508](../scans/reflow-bands/p0533/b006-0.png)](../scans/reflow-bands/p0533/b006-0.png)

so that the iteration scheme for <img class="inline-scan" src="../scans/reflow-bands/p0533/b006-1.png" alt="Printed notation, page 508" width="137" height="90" style="width:1.749em;height:auto;vertical-align:-0.171em">

[![Original typesetting, page 508](../scans/reflow-bands/p0533/b006-2.png)](../scans/reflow-bands/p0533/b006-2.png)

converges most rapidly in the neighborhood of the solution.

<img class="inline-scan" src="../scans/reflow-bands/p0533/b007-0.png" alt="Printed notation, page 508" width="86" height="71" style="width:1.098em;height:auto;vertical-align:-0.197em"> Estimate the rapidity of convergence. <img class="inline-scan" src="../scans/reflow-bands/p0533/b007-1.png" alt="Printed notation, page 508" width="83" height="70" style="width:1.060em;height:auto;vertical-align:-0.196em"> Show how to further improve the convergence by suitable choices of polynomials <i>g</i>(<i>x</i>) which are of higher degree.

<a id="page-534"></a>

## Page 509

[Original page](../../scans/p0534.png)

<img class="inline-scan" src="../../scans/p0534/i001.png" alt="Original inline notation, page 509" width="56" height="56" style="width:0.707em;height:auto;vertical-align:0.000em"> Investigate suitable schemes of the type of Problems <img class="inline-scan" src="../scans/reflow-inline/p0534/i002-1.png" alt="Original inline notation, page 509" width="22" height="58" style="width:0.278em;height:auto;vertical-align:-0.013em"> and 2 for the

[![Original typesetting on page 509, passage 1](../../scans/p0534/b001.png)](../../scans/p0534/b001.png)
