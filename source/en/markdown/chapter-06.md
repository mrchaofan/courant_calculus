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

Although the existence of the integral of a (continuous) function is assured by the theory of Chapter <img class="inline-scan" src="../../scans/p0507/i001.png" alt="Original inline notation, page 482" width="59" height="74" style="width:0.708em;height:auto;vertical-align:-0.144em"> the evaluation of such an integral <img class="inline-scan" src="../scans/p0507/i002.png" alt="Original inline notation, page 482" width="608" height="87" style="width:7.296em;height:auto;vertical-align:-0.288em"> cannot be effected by elementary functions except in relatively rare cases. We must therefore devise methods for numerical

[![Original typesetting on page 482, passage 1](../../scans/p0507/b001.png)](../../scans/p0507/b001.png)

To compute approximately the integral

[![Original typesetting on page 482, passage 2](../../scans/p0507/b002.png)](../../scans/p0507/b002.png)

<img class="inline-scan" src="../scans/p0507/i003.png" alt="Original inline notation, page 482" width="402" height="75" style="width:4.824em;height:auto;vertical-align:-0.156em"> we subdivide the interval <img class="inline-scan" src="../scans/p0507/i004.png" alt="Original inline notation, page 482" width="587" height="75" style="width:7.044em;height:auto;vertical-align:-0.156em"> equal parts, each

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

Here (and throughout this chapter) the symbol <img class="inline-scan" src="../scans/p0508/i001.png" alt="Original inline notation, page 483" width="719" height="84" style="width:8.628em;height:auto;vertical-align:-0.300em"> mately equal."

To estimate the accuracy or "error" of this approximation, we <img class="inline-scan" src="../scans/p0508/i002.png" alt="Original inline notation, page 483" width="577" height="83" style="width:6.924em;height:auto;vertical-align:-0.276em"> is continuous with a uniformly bounded derivative on the interval <img class="inline-scan" src="../scans/p0508/i003.png" alt="Original inline notation, page 483" width="904" height="89" style="width:10.848em;height:auto;vertical-align:-0.276em"> Then it can be proved easily (see

[![Original typesetting on page 483, passage 1](../../scans/p0508/b001.png)](../../scans/p0508/b001.png)

Thus the accuracy of the approximation of the integral by the finite sum is of the order <img class="inline-scan" src="../../scans/p0508/i004.png" alt="Original inline notation, page 483" width="40" height="62" style="width:0.480em;height:auto;vertical-align:-0.012em"> of the "mesh width" in the terminology of Chapter

[![Original typesetting on page 483, passage 2](../../scans/p0508/b002.png)](../../scans/p0508/b002.png)

A better approximation is obtained with hardly more effort if we approximate the areas <img class="inline-scan" src="../../scans/p0508/i005.png" alt="Original inline notation, page 483" width="68" height="81" style="width:0.816em;height:auto;vertical-align:-0.264em"> not by rectangular strips but by the slender trapezoids, as in Fig. <img class="inline-scan" src="../../scans/p0508/i006.png" alt="Original inline notation, page 483" width="163" height="61" style="width:1.956em;height:auto;vertical-align:-0.024em"> The approximation formula (trapezoid formula) is then

[![Original typesetting on page 483, passage 3](../../scans/p0508/b003.png)](../../scans/p0508/b003.png)

since every function value except the first and the last appears twice.

An approximation which is generally slightly more precise than that of the trapezoid formula is that in which the <img class="inline-scan" src="../../scans/p0508/i007.png" alt="Original inline notation, page 483" width="106" height="62" style="width:1.272em;height:auto;vertical-align:-0.012em"> strip is approximated by a trapezoid bounded above by the tangent to the curve at the

[![Original typesetting on page 483, passage 4](../../scans/p0508/b004.png)](../../scans/p0508/b004.png)

trapezoid is simply

[![Original typesetting on page 483, passage 5](../../scans/p0508/b005.png)](../../scans/p0508/b005.png)

and we obtain by addition the *tangent formula,*

[![Original typesetting on page 483, passage 6](../../scans/p0508/b006.png)](../../scans/p0508/b006.png)

As we shall see on <img class="inline-scan" src="../scans/p0508/i008.png" alt="Original inline notation, page 483" width="229" height="83" style="width:2.748em;height:auto;vertical-align:-0.288em"> the accuracy of this approximation is of order

[![Original typesetting on page 483, passage 7](../../scans/p0508/b007.png)](../../scans/p0508/b007.png)

Finally, we mention the famous approximation of *Simpson,* which with little additional effort yields a much more accurate approximation

<a id="page-509"></a>

## Page 484

[Original page](../../scans/p0509.png)

[![Original typesetting on page 484, passage 1, including Figure 6.1](../../scans/p0509/b001.png)](../../scans/p0509/b001.png)

<a id="page-510"></a>

## Page 485

[Original page](../../scans/p0510.png)

[![Original typesetting on page 485, passage 1, including Figure 6.2](../../scans/p0510/b001.png)](../../scans/p0510/b001.png)

<img class="inline-scan" src="../scans/p0510/i001.png" alt="Original inline notation, page 485" width="292" height="79" style="width:3.435em;height:auto;vertical-align:-0.212em"> a constant. Simpson's formula for <img class="inline-scan" src="../scans/p0510/i002.png" alt="Original inline notation, page 485" width="358" height="62" style="width:4.212em;height:auto;vertical-align:-0.035em">

[![Original typesetting on page 485, passage 2](../../scans/p0510/b002.png)](../../scans/p0510/b002.png)

The formula is easily obtained if we approximate the region composed

[![Original typesetting on page 485, passage 3](../../scans/p0510/b003.png)](../../scans/p0510/b003.png)

<img class="inline-scan" src="../scans/p0510/i003.png" alt="Original printed text, page 485" width="481" height="84" style="width:5.659em;height:auto;vertical-align:-0.247em"> <img class="inline-scan" src="../scans/p0510/i004.png" alt="Original printed text, page 485" width="482" height="84" style="width:5.671em;height:auto;vertical-align:-0.259em"> <img class="inline-scan" src="../scans/p0510/i005.png" alt="Original printed text, page 485" width="559" height="84" style="width:6.576em;height:auto;vertical-align:-0.247em"> <img class="inline-scan" src="../scans/p0510/i006.png" alt="Original printed text, page 485" width="802" height="82" style="width:9.435em;height:auto;vertical-align:-0.235em">

[![Original typesetting on page 485, passage 4](../../scans/p0510/b004.png)](../../scans/p0510/b004.png)

hence we have the approximation

[![Original typesetting on page 485, passage 5](../../scans/p0510/b005.png)](../../scans/p0510/b005.png)

<a id="page-511"></a>

## Page 486

[Original page](../../scans/p0511.png)

The formula is now obtained for even <img class="inline-scan" src="../../scans/p0511/i001.png" alt="Original inline notation, page 486" width="268" height="60" style="width:3.122em;height:auto;vertical-align:-0.023em"> by adding all these

[![Original typesetting on page 486, passage 1](../../scans/p0511/b001.png)](../../scans/p0511/b001.png)

pairs of strips.

[![Original typesetting on page 486, passage 2](../../scans/p0511/b002.png)](../../scans/p0511/b002.png)

<img class="inline-scan" src="../scans/p0511/i002.png" alt="Original printed text, page 486" width="605" height="62" style="width:7.049em;height:auto;vertical-align:-0.023em"> <img class="inline-scan" src="../scans/p0511/i003.png" alt="Original printed text, page 486" width="549" height="62" style="width:6.396em;height:auto;vertical-align:-0.023em"> <img class="inline-scan" src="../scans/p0511/i004.png" alt="Original printed text, page 486" width="1190" height="85" style="width:13.864em;height:auto;vertical-align:-0.291em"> Each quadrature proceeds by approximating the <img class="inline-scan" src="../scans/p0511/i005.png" alt="Original inline notation, page 486" width="664" height="84" style="width:7.736em;height:auto;vertical-align:-0.280em"> interval by an easily integrated function <img class="inline-scan" src="../../scans/p0511/i006.png" alt="Original inline notation, page 486" width="143" height="80" style="width:1.666em;height:auto;vertical-align:-0.198em"> (a polynomial). An estimate for the error in the integration formula can thus be

[![Original typesetting on page 486, passage 3](../../scans/p0511/b003.png)](../../scans/p0511/b003.png)

<img class="inline-scan" src="../scans/p0511/i007.png" alt="Original printed text, page 486" width="733" height="84" style="width:8.540em;height:auto;vertical-align:-0.256em"> <img class="inline-scan" src="../scans/p0511/i008.png" alt="Original printed text, page 486" width="575" height="86" style="width:6.699em;height:auto;vertical-align:-0.268em"> <img class="inline-scan" src="../scans/p0511/i009.png" alt="Original printed text, page 486" width="828" height="64" style="width:9.647em;height:auto;vertical-align:-0.023em">

[![Original typesetting on page 486, passage 4](../../scans/p0511/b004.png)](../../scans/p0511/b004.png)

one strip is estimated by

[![Original typesetting on page 486, passage 5](../../scans/p0511/b005.png)](../../scans/p0511/b005.png)

For the total error in the tangent formula contributed by the various <img class="inline-scan" src="../scans/p0511/i010.png" alt="Original printed text, page 486" width="447" height="66" style="width:5.208em;height:auto;vertical-align:-0.035em"> <img class="inline-scan" src="../scans/p0511/i011.png" alt="Original printed text, page 486" width="448" height="62" style="width:5.219em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0511/i012.png" alt="Original printed text, page 486" width="456" height="85" style="width:5.313em;height:auto;vertical-align:-0.268em">

[![Original typesetting on page 486, passage 6](../../scans/p0511/b006.png)](../../scans/p0511/b006.png)

<img class="inline-scan" src="../../scans/p0511/i013.png" alt="Original inline notation, page 486" width="21" height="31" style="width:0.290em;height:auto;vertical-align:0.221em"> This is the total error inherent in using the approximating formula, the so-called truncation error; in practice, additional error arises because of round off in the computation. The total effect of round-off errors increases most likely with the number of steps taken, that is, with decreasing <img class="inline-scan" src="../../scans/p0511/i014.png" alt="Original inline notation, page 486" width="53" height="62" style="width:0.731em;height:auto;vertical-align:-0.138em"> whereas the truncation error

[![Original typesetting on page 486, passage 7](../../scans/p0511/b007.png)](../../scans/p0511/b007.png)

<a id="page-512"></a>

## Page 487

[Original page](../../scans/p0512.png)

[![Original typesetting on page 487, passage 1](../../scans/p0512/b001.png)](../../scans/p0512/b001.png)

We use this derivation as a model for estimating the error in the other quadrature formulas. In the trapezoidal rule <img class="inline-scan" src="../../scans/p0512/i001.png" alt="Original inline notation, page 487" width="95" height="79" style="width:1.175em;height:auto;vertical-align:-0.223em"> we approximate <img class="inline-scan" src="../scans/p0512/i002.png" alt="Original inline notation, page 487" width="245" height="85" style="width:3.031em;height:auto;vertical-align:-0.322em"> the interval <img class="inline-scan" src="../../scans/p0512/i003.png" alt="Original inline notation, page 487" width="296" height="85" style="width:3.662em;height:auto;vertical-align:-0.235em"> by the linear interpolation polynomial

[![Original typesetting on page 487, passage 2](../../scans/p0512/b002.png)](../../scans/p0512/b002.png)

From the error estimate for the remainder in the interpolation formula

[![Original typesetting on page 487, passage 3](../../scans/p0512/b003.png)](../../scans/p0512/b003.png)

<img class="inline-scan" src="../scans/p0512/i004.png" alt="Original printed text, page 487" width="408" height="71" style="width:5.047em;height:auto;vertical-align:-0.062em"> <img class="inline-scan" src="../scans/p0512/i005.png" alt="Original printed text, page 487" width="986" height="85" style="width:12.198em;height:auto;vertical-align:-0.247em"> <img class="inline-scan" src="../scans/p0512/i006.png" alt="Original printed text, page 487" width="425" height="62" style="width:5.258em;height:auto;vertical-align:0.000em"> <img class="inline-scan" src="../scans/p0512/i007.png" alt="Original printed text, page 487" width="614" height="63" style="width:7.596em;height:auto;vertical-align:-0.025em">

[![Original typesetting on page 487, passage 4](../../scans/p0512/b004.png)](../../scans/p0512/b004.png)

and the total error is then at most <img class="inline-scan" src="../../scans/p0512/i008.png" alt="Original inline notation, page 487" width="40" height="41" style="width:0.493em;height:auto;vertical-align:-0.025em"> times this quantity:

[![Original typesetting on page 487, passage 5](../../scans/p0512/b005.png)](../../scans/p0512/b005.png)

The same technique can be applied to Simpson's rule <img class="inline-scan" src="../../scans/p0512/i009.png" alt="Original inline notation, page 487" width="114" height="79" style="width:1.410em;height:auto;vertical-align:-0.223em"> taking for <img class="inline-scan" src="../scans/p0512/i010.png" alt="Original printed text, page 487" width="663" height="89" style="width:8.202em;height:auto;vertical-align:-0.235em"> <img class="inline-scan" src="../scans/p0512/i011.png" alt="Original printed text, page 487" width="730" height="85" style="width:9.031em;height:auto;vertical-align:-0.260em"> <img class="inline-scan" src="../scans/p0512/i012.png" alt="Original printed text, page 487" width="465" height="84" style="width:5.753em;height:auto;vertical-align:-0.260em"> <img class="inline-scan" src="../scans/p0512/i013.png" alt="Original printed text, page 487" width="536" height="84" style="width:6.631em;height:auto;vertical-align:-0.272em">

[![Original typesetting on page 487, passage 6](../../scans/p0512/b006.png)](../../scans/p0512/b006.png)

the error estimate can be improved by one order of magnitude by

[![Original typesetting on page 487, passage 7](../../scans/p0512/b007.png)](../../scans/p0512/b007.png)

in the interval <img class="inline-scan" src="../scans/p0512/i014.png" alt="Original inline notation, page 487" width="349" height="83" style="width:4.318em;height:auto;vertical-align:-0.260em"> than the quadratic one, and still has the same integral, thus leading to the same approximation formula <img class="inline-scan" src="../../scans/p0512/i015.png" alt="Original inline notation, page 487" width="92" height="79" style="width:1.138em;height:auto;vertical-align:-0.235em"> for the <img class="inline-scan" src="../scans/p0512/i016.png" alt="Original inline notation, page 487" width="358" height="84" style="width:4.429em;height:auto;vertical-align:-0.260em"> We simply use the interpolation polynomial which agrees

[![Original typesetting on page 487, passage 8](../../scans/p0512/b008.png)](../../scans/p0512/b008.png)

The last term

[![Original typesetting on page 487, passage 9](../../scans/p0512/b009.png)](../../scans/p0512/b009.png)

<a id="page-513"></a>

## Page 488

[Original page](../../scans/p0513.png)

<img class="inline-scan" src="../scans/p0513/i001.png" alt="Original printed text, page 488" width="428" height="63" style="width:5.085em;height:auto;vertical-align:-0.024em"> <img class="inline-scan" src="../scans/p0513/i002.png" alt="Original printed text, page 488" width="522" height="85" style="width:6.202em;height:auto;vertical-align:-0.273em"> <img class="inline-scan" src="../scans/p0513/i003.png" alt="Original printed text, page 488" width="455" height="84" style="width:5.406em;height:auto;vertical-align:-0.250em"> <img class="inline-scan" src="../scans/p0513/i004.png" alt="Original printed text, page 488" width="979" height="82" style="width:11.632em;height:auto;vertical-align:-0.238em">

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

Consider the linear approximation to a function <img class="inline-scan" src="../scans/p0515/i003.png" alt="Original inline notation, page 490" width="476" height="84" style="width:5.829em;height:auto;vertical-align:-0.269em">

[![Original typesetting on page 490, passage 1](../../scans/p0515/b001.png)](../../scans/p0515/b001.png)

not be more precisely known. If <img class="inline-scan" src="../../scans/p0515/i004.png" alt="Original inline notation, page 490" width="269" height="64" style="width:3.294em;height:auto;vertical-align:0.000em"> is small, we obtain the practical approximation

[![Original typesetting on page 490, passage 2](../../scans/p0515/b002.png)](../../scans/p0515/b002.png)

Thus we replace the difference quotient by the derivative to which it is approximately equal, and the increment of <img class="inline-scan" src="../../scans/p0515/i005.png" alt="Original inline notation, page 490" width="42" height="57" style="width:0.514em;height:auto;vertical-align:-0.196em"> by the approximately equal linear expression in <img class="inline-scan" src="../../scans/p0515/i006.png" alt="Original inline notation, page 490" width="61" height="64" style="width:0.747em;height:auto;vertical-align:-0.012em">

This simple fact is used for numerical purposes in the following way. Suppose two physical quantities <img class="inline-scan" src="../../scans/p0515/i007.png" alt="Original inline notation, page 490" width="42" height="39" style="width:0.514em;height:auto;vertical-align:0.024em"> and yare related by <img class="inline-scan" src="../scans/p0515/i008.png" alt="Original inline notation, page 490" width="502" height="85" style="width:6.147em;height:auto;vertical-align:-0.282em"> then ask what effect an inaccuracy in the measurement of <img class="inline-scan" src="../../scans/p0515/i009.png" alt="Original inline notation, page 490" width="42" height="40" style="width:0.513em;height:auto;vertical-align:0.012em"> has on the determination of <img class="inline-scan" src="../../scans/p0515/i010.png" alt="Original inline notation, page 490" width="61" height="58" style="width:0.746em;height:auto;vertical-align:-0.208em"> If instead of the "true" value <img class="inline-scan" src="../../scans/p0515/i011.png" alt="Original inline notation, page 490" width="43" height="39" style="width:0.526em;height:auto;vertical-align:0.012em"> we use the inaccurate value <img class="inline-scan" src="../../scans/p0515/i012.png" alt="Original inline notation, page 490" width="226" height="75" style="width:2.767em;height:auto;vertical-align:-0.171em"> then the corresponding value of <img class="inline-scan" src="../../scans/p0515/i013.png" alt="Original inline notation, page 490" width="42" height="57" style="width:0.514em;height:auto;vertical-align:-0.196em"> differs from

[![Original typesetting on page 490, passage 3](../../scans/p0515/b003.png)](../../scans/p0515/b003.png)

error is therefore given approximately by the above relation.

We illustrate the usefulness of such linear approximations by

[![Original typesetting on page 490, passage 4](../../scans/p0515/b004.png)](../../scans/p0515/b004.png)

<img class="inline-scan" src="../scans/p0515/i014.png" alt="Original inline notation, page 490" width="507" height="85" style="width:6.208em;height:auto;vertical-align:-0.269em"> In a triangle <img class="inline-scan" src="../scans/p0515/i015.png" alt="Original inline notation, page 490" width="629" height="85" style="width:7.702em;height:auto;vertical-align:-0.257em"> suppose that the sides <img class="inline-scan" src="../scans/p0515/i016.png" alt="Original inline notation, page 490" width="294" height="64" style="width:3.600em;height:auto;vertical-align:0.000em"> are measured accurately, whereas the angle <img class="inline-scan" src="../../scans/p0515/i017.png" alt="Original inline notation, page 490" width="208" height="42" style="width:2.547em;height:auto;vertical-align:0.012em"> is only measured to within an error <img class="inline-scan" src="../scans/p0515/i018.png" alt="Original inline notation, page 490" width="326" height="80" style="width:3.973em;height:auto;vertical-align:-0.158em"> What is the corresponding error

[![Original typesetting on page 490, passage 5](../../scans/p0515/b005.png)](../../scans/p0515/b005.png)

We have <img class="inline-scan" src="../../scans/p0515/i019.png" alt="Original inline notation, page 490" width="769" height="83" style="width:9.416em;height:auto;vertical-align:-0.208em"> the percentage error is therefore

[![Original typesetting on page 490, passage 6](../../scans/p0515/b006.png)](../../scans/p0515/b006.png)

<a id="page-516"></a>

## Page 491

[Original page](../../scans/p0516.png)

[![Original typesetting on page 491, passage 1, including Figure 6.3](../../scans/p0516/b001.png)](../../scans/p0516/b001.png)

<img class="inline-scan" src="../../scans/p0516/i001.png" alt="Original inline notation, page 491" width="94" height="79" style="width:1.095em;height:auto;vertical-align:-0.198em"> The following example illustrates the usefulness of the linearization for physical problems.

[![Original typesetting on page 491, passage 2](../../scans/p0516/b002.png)](../../scans/p0516/b002.png)

<img class="inline-scan" src="../scans/p0516/i003.png" alt="Original inline notation, page 491" width="283" height="62" style="width:3.297em;height:auto;vertical-align:-0.023em"> depends only on <img class="inline-scan" src="../scans/p0516/i004.png" alt="Original inline notation, page 491" width="51" height="68" style="width:0.594em;height:auto;vertical-align:-0.221em"> and the material of which the rod is composed. If now a pendulum clock keeps correct time at temperature <img class="inline-scan" src="../../scans/p0516/i005.png" alt="Original inline notation, page 491" width="72" height="68" style="width:0.839em;height:auto;vertical-align:-0.198em"> how many seconds will it lose per day if the temperature rises to <img class="inline-scan" src="../../scans/p0516/i006.png" alt="Original inline notation, page 491" width="100" height="76" style="width:1.165em;height:auto;vertical-align:-0.175em">

For the period <img class="inline-scan" src="../../scans/p0516/i007.png" alt="Original inline notation, page 491" width="129" height="80" style="width:1.503em;height:auto;vertical-align:-0.221em"> of oscillation we have (see <img class="inline-scan" src="../scans/p0516/i008.png" alt="Original inline notation, page 491" width="244" height="85" style="width:2.843em;height:auto;vertical-align:-0.280em">

[![Original typesetting on page 491, passage 3](../../scans/p0516/b003.png)](../../scans/p0516/b003.png)

If the change of length is <img class="inline-scan" src="../../scans/p0516/i009.png" alt="Original inline notation, page 491" width="99" height="79" style="width:1.153em;height:auto;vertical-align:-0.151em"> the corresponding change in the period of oscillation is

[![Original typesetting on page 491, passage 4](../../scans/p0516/b004.png)](../../scans/p0516/b004.png)

<a id="page-517"></a>

## Page 492

[Original page](../../scans/p0517.png)

[![Original typesetting on page 492, passage 1](../../scans/p0517/b001.png)](../../scans/p0517/b001.png)

In this case and in many other cases where the function under consideration is a product of several factors, we can simplify the calculation by taking the logarithms of both sides before differentiating. In this example we have

[![Original typesetting on page 492, passage 2](../../scans/p0517/b002.png)](../../scans/p0517/b002.png)

differentiating, we have

[![Original typesetting on page 492, passage 3](../../scans/p0517/b003.png)](../../scans/p0517/b003.png)

in agreement with the preceding result.

[![Original typesetting on page 492, passage 4](../../scans/p0517/b004.png)](../../scans/p0517/b004.png)

A different example, using special artificial devices, is classical, although perhaps made obsolete by modern computers.

[![Original typesetting on page 492, passage 5](../../scans/p0517/b005.png)](../../scans/p0517/b005.png)

<img class="inline-scan" src="../../scans/p0517/i001.png" alt="Original inline notation, page 492" width="259" height="79" style="width:3.171em;height:auto;vertical-align:-0.294em"> using the series for the inverse tangent, is not suitable for the calculation of <img class="inline-scan" src="../../scans/p0517/i002.png" alt="Original inline notation, page 492" width="58" height="45" style="width:0.710em;height:auto;vertical-align:-0.159em"> because of the extreme slowness of its convergence. We may, however, calculate <img class="inline-scan" src="../../scans/p0517/i003.png" alt="Original inline notation, page 492" width="40" height="30" style="width:0.490em;height:auto;vertical-align:0.024em"> with comparative ease by the following artifice. If, in the addition theorem for the tangent,

[![Original typesetting on page 492, passage 6](../../scans/p0517/b006.png)](../../scans/p0517/b006.png)

the formula

[![Original typesetting on page 492, passage 7](../../scans/p0517/b007.png)](../../scans/p0517/b007.png)

calculate the left-hand side by means of known series. If, for example, we

[![Original typesetting on page 492, passage 8](../../scans/p0517/b008.png)](../../scans/p0517/b008.png)

<a id="page-518"></a>

## Page 493

[Original page](../../scans/p0518.png)

[![Original typesetting on page 493, passage 1](../../scans/p0518/b001.png)](../../scans/p0518/b001.png)

This expansion is extremely useful for calculating <img class="inline-scan" src="../../scans/p0518/i001.png" alt="Original inline notation, page 493" width="41" height="30" style="width:0.492em;height:auto;vertical-align:0.012em"> by means of the series

[![Original typesetting on page 493, passage 2](../../scans/p0518/b002.png)](../../scans/p0518/b002.png)

terms diminish rapidly.

The reader who is not especially interested in these <img class="inline-scan" src="../scans/p0518/i002.png" alt="Original inline notation, page 493" width="219" height="70" style="width:2.628em;height:auto;vertical-align:-0.168em"> yet artificial manipulations, might be satisfied with an understanding of the principle.

<img class="inline-scan" src="../scans/p0518/i003.png" alt="Original printed text, page 493" width="532" height="62" style="width:6.259em;height:auto;vertical-align:-0.024em"> <img class="inline-scan" src="../scans/p0518/i004.png" alt="Original printed text, page 493" width="503" height="76" style="width:5.918em;height:auto;vertical-align:-0.200em">

[![Original typesetting on page 493, passage 3](../../scans/p0518/b003.png)](../../scans/p0518/b003.png)

<img class="inline-scan" src="../scans/p0518/i005.png" alt="Original inline notation, page 493" width="635" height="75" style="width:7.620em;height:auto;vertical-align:-0.144em"> by the substitution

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

[![Original typesetting on page 494, passage 2](../../scans/p0519/b002.png)](../../scans/p0519/b002.png)

<img class="inline-scan" src="../../scans/p0519/i003.png" alt="Original inline notation, page 494" width="158" height="79" style="width:1.896em;height:auto;vertical-align:-0.276em"> have already been found numerically), using the first four terms of the series. We have

[![Original typesetting on page 494, passage 3](../../scans/p0519/b003.png)](../../scans/p0519/b003.png)

Estimation of the error gives

[![Original typesetting on page 494, passage 4](../../scans/p0519/b004.png)](../../scans/p0519/b004.png)

However, we note that each of the four numbers which we have added is only given to within an error of <img class="inline-scan" src="../../scans/p0519/i004.png" alt="Original inline notation, page 494" width="308" height="73" style="width:3.696em;height:auto;vertical-align:-0.168em"> so that the last place in the computed value of <img class="inline-scan" src="../../scans/p0519/i005.png" alt="Original inline notation, page 494" width="156" height="78" style="width:1.872em;height:auto;vertical-align:-0.276em"> might be wrong by <img class="inline-scan" src="../../scans/p0519/i006.png" alt="Original inline notation, page 494" width="55" height="56" style="width:0.660em;height:auto;vertical-align:-0.012em"> As a matter of fact, however, the last place is also correct.

### 6.3 Numerical Solution of Equations {#chapter-06-s3}

We add some remarks about the numerical solution of the equation <img class="inline-scan" src="../scans/p0519/i007.png" alt="Original inline notation, page 494" width="752" height="86" style="width:9.024em;height:auto;vertical-align:-0.276em"> need not be a <img class="inline-scan" src="../scans/p0519/i008.png" alt="Original inline notation, page 494" width="447" height="86" style="width:5.364em;height:auto;vertical-align:-0.252em"> We start with some tentative first value <img class="inline-scan" src="../../scans/p0519/i009.png" alt="Original inline notation, page 494" width="68" height="57" style="width:0.816em;height:auto;vertical-align:-0.192em"> of one of the roots and then improve this approximation. How the first approximation for the root is chosen and how good that approximation is may be left open. We may, for example, take a rough guess, or better, obtain a first approximation from the

[![Original typesetting on page 494, passage 5](../../scans/p0519/b005.png)](../../scans/p0519/b005.png)

<a id="page-520"></a>

## Page 495

[Original page](../../scans/p0520.png)

graph of the function <img class="inline-scan" src="../../scans/p0520/i001.png" alt="Original inline notation, page 495" width="321" height="84" style="width:3.740em;height:auto;vertical-align:-0.268em"> whose intersection with the <img class="inline-scan" src="../scans/p0520/i002.png" alt="Original inline notation, page 495" width="204" height="62" style="width:2.377em;height:auto;vertical-align:-0.035em"> indicates the required root.

Then we try to improve the approximation by a process or mapping which takes the value <img class="inline-scan" src="../../scans/p0520/i003.png" alt="Original inline notation, page 495" width="69" height="58" style="width:0.804em;height:auto;vertical-align:-0.210em"> into a "second approximation," and repeat this process. Solving the <img class="inline-scan" src="../../scans/p0520/i004.png" alt="Original inline notation, page 495" width="632" height="86" style="width:7.363em;height:auto;vertical-align:-0.268em"> numerically consists in carrying out such successive approximations repeatedly (or as one says "iter- ating" the process) with the expectation that the iterated values <img class="inline-scan" src="../scans/p0520/i005.png" alt="Original inline notation, page 495" width="482" height="59" style="width:5.616em;height:auto;vertical-align:-0.210em"> converge satisfactorily to the root;. We shall consider various such procedures and briefly discuss their accuracy.

[![Original typesetting on page 495, passage 1](../../scans/p0520/b001.png)](../../scans/p0520/b001.png)

*Description of Method.* Newton's iterative procedure is based on the fundamental principle of the differential calculus-the replacing of a curve by a tangent in the immediate neighborhood of the point of con<img class="inline-scan" src="../scans/p0520/i006.png" alt="Original printed text, page 495" width="500" height="83" style="width:5.825em;height:auto;vertical-align:-0.280em"> <img class="inline-scan" src="../scans/p0520/i007.png" alt="Original printed text, page 495" width="904" height="84" style="width:10.532em;height:auto;vertical-align:-0.280em"> <img class="inline-scan" src="../scans/p0520/i008.png" alt="Original printed text, page 495" width="1027" height="79" style="width:11.965em;height:auto;vertical-align:-0.198em"> <img class="inline-scan" src="../scans/p0520/i009.png" alt="Original inline notation, page 495" width="643" height="85" style="width:7.491em;height:auto;vertical-align:-0.280em"> we consider the point on the graph of the function <img class="inline-scan" src="../scans/p0520/i010.png" alt="Original inline notation, page 495" width="303" height="83" style="width:3.530em;height:auto;vertical-align:-0.256em"> whose coordinates are <img class="inline-scan" src="../scans/p0520/i011.png" alt="Original inline notation, page 495" width="645" height="84" style="width:7.515em;height:auto;vertical-align:-0.256em"> To find a better approximation for the intersection <img class="inline-scan" src="../scans/p0520/i012.png" alt="Original inline notation, page 495" width="37" height="71" style="width:0.431em;height:auto;vertical-align:-0.151em"> of the curve with the <img class="inline-scan" src="../scans/p0520/i013.png" alt="Original inline notation, page 495" width="336" height="63" style="width:3.915em;height:auto;vertical-align:-0.035em"> determine the point <img class="inline-scan" src="../scans/p0520/i014.png" alt="Original inline notation, page 495" width="67" height="57" style="width:0.781em;height:auto;vertical-align:-0.186em"> where the tangent at the point <img class="inline-scan" src="../scans/p0520/i015.png" alt="Original inline notation, page 495" width="608" height="84" style="width:7.084em;height:auto;vertical-align:-0.245em"> intersects the <img class="inline-scan" src="../scans/p0520/i016.png" alt="Original inline notation, page 495" width="224" height="61" style="width:2.610em;height:auto;vertical-align:-0.023em"> The abscissa <img class="inline-scan" src="../scans/p0520/i017.png" alt="Original inline notation, page 495" width="68" height="56" style="width:0.792em;height:auto;vertical-align:-0.186em"> of this intersection represents a new and, under certain circumstances, a better approximation than <img class="inline-scan" src="../scans/p0520/i018.png" alt="Original inline notation, page 495" width="70" height="59" style="width:0.816em;height:auto;vertical-align:-0.198em"> to the required root; of the equation.

[![Original typesetting on page 495, passage 2, including Figure 6.4](../../scans/p0520/b002.png)](../../scans/p0520/b002.png)

hence the new approximation

[![Original typesetting on page 495, passage 3](../../scans/p0520/b003.png)](../../scans/p0520/b003.png)

Starting with <img class="inline-scan" src="../../scans/p0520/i019.png" alt="Original inline notation, page 495" width="68" height="57" style="width:0.792em;height:auto;vertical-align:-0.210em"> as an approximation, we repeat the process to find <img class="inline-scan" src="../scans/p0520/i020.png" alt="Original printed text, page 495" width="919" height="87" style="width:10.707em;height:auto;vertical-align:-0.233em"> <img class="inline-scan" src="../scans/p0520/i021.png" alt="Original printed text, page 495" width="206" height="43" style="width:2.400em;height:auto;vertical-align:0.023em">

The usefulness of this process depends essentially on the nature of the <img class="inline-scan" src="../scans/p0520/i022.png" alt="Original inline notation, page 495" width="551" height="84" style="width:6.419em;height:auto;vertical-align:-0.256em"> In the situation indicated in Fig. <img class="inline-scan" src="../../scans/p0520/i023.png" alt="Original inline notation, page 495" width="104" height="62" style="width:1.212em;height:auto;vertical-align:0.000em"> the successive

[![Original typesetting on page 495, passage 4](../../scans/p0520/b004.png)](../../scans/p0520/b004.png)

However, Fig. <img class="inline-scan" src="../../scans/p0520/i024.png" alt="Original inline notation, page 495" width="99" height="62" style="width:1.153em;height:auto;vertical-align:-0.023em"> shows that with a plausible choice of the original value <img class="inline-scan" src="../../scans/p0520/i025.png" alt="Original inline notation, page 495" width="88" height="60" style="width:1.025em;height:auto;vertical-align:-0.210em"> our construction need not converge to the required root at all. It is therefore necessary to examine in general the circumstances under which Newton's method furnishes useful approximations to the solution of the equation.

<a id="page-521"></a>

## Page 496

[Original page](../../scans/p0521.png)

[![Original typesetting on page 496, passage 1, including Figure 6.4, Figure 6.5](../../scans/p0521/b001.png)](../../scans/p0521/b001.png)

*Quadratic Convergence of Newton's Method*

Assuming that in a sufficiently wide interval about the root <img class="inline-scan" src="../scans/p0521/i001.png" alt="Original inline notation, page 496" width="186" height="72" style="width:2.167em;height:auto;vertical-align:-0.117em"> second derivative <img class="inline-scan" src="../../scans/p0521/i002.png" alt="Original inline notation, page 496" width="186" height="86" style="width:2.167em;height:auto;vertical-align:-0.256em"> is not "too large" and the first derivative <img class="inline-scan" src="../../scans/p0521/i003.png" alt="Original inline notation, page 496" width="179" height="87" style="width:2.085em;height:auto;vertical-align:-0.268em"> not "to small", the main fact concerning Newton's approximation is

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

[![Original typesetting on page 497, passage 4](../../scans/p0522/b004.png)](../../scans/p0522/b004.png)

To establish convergence we assume that <img class="inline-scan" src="../../scans/p0522/i006.png" alt="Original inline notation, page 497" width="77" height="68" style="width:0.924em;height:auto;vertical-align:-0.324em"> belongs already to a fixed

[![Original typesetting on page 497, passage 5](../../scans/p0522/b005.png)](../../scans/p0522/b005.png)

This inequality shows first of all that <img class="inline-scan" src="../../scans/p0522/i007.png" alt="Original inline notation, page 497" width="146" height="62" style="width:1.752em;height:auto;vertical-align:-0.252em"> belongs again to the same <img class="inline-scan" src="../scans/p0522/i008.png" alt="Original inline notation, page 497" width="732" height="85" style="width:8.784em;height:auto;vertical-align:-0.276em"> so that the argument can be repeated. Thus, if <img class="inline-scan" src="../scans/p0522/i009.png" alt="Original inline notation, page 497" width="254" height="82" style="width:3.048em;height:auto;vertical-align:-0.252em"> lies in the <img class="inline-scan" src="../scans/p0522/i010.png" alt="Original inline notation, page 497" width="753" height="84" style="width:9.036em;height:auto;vertical-align:-0.252em"> all subsequent <img class="inline-scan" src="../../scans/p0522/i011.png" alt="Original inline notation, page 497" width="77" height="59" style="width:0.924em;height:auto;vertical-align:-0.216em"> will do the same. From <img class="inline-scan" src="../../scans/p0522/i012.png" alt="Original inline notation, page 497" width="545" height="84" style="width:6.540em;height:auto;vertical-align:-0.228em"> it follows then that <img class="inline-scan" src="../scans/p0522/i013.png" alt="Original inline notation, page 497" width="725" height="86" style="width:8.700em;height:auto;vertical-align:-0.240em"> which implies that <img class="inline-scan" src="../../scans/p0522/i014.png" alt="Original inline notation, page 497" width="244" height="80" style="width:2.928em;height:auto;vertical-align:-0.252em"> or that <img class="inline-scan" src="../../scans/p0522/i015.png" alt="Original inline notation, page 497" width="272" height="78" style="width:3.264em;height:auto;vertical-align:-0.228em"> moreover, the quadratic law of decrease <img class="inline-scan" src="../../scans/p0522/i016.png" alt="Original inline notation, page 497" width="537" height="82" style="width:6.444em;height:auto;vertical-align:-0.228em"> will hold for the errors. It is clear then that Newton's method will provide us with a sequence <img class="inline-scan" src="../../scans/p0522/i017.png" alt="Original inline notation, page 497" width="77" height="59" style="width:0.924em;height:auto;vertical-align:-0.240em"> which certainly

[![Original typesetting on page 497, passage 6](../../scans/p0522/b006.png)](../../scans/p0522/b006.png)

<img class="inline-scan" src="../../scans/p0522/i020.png" alt="Original inline notation, page 497" width="158" height="71" style="width:1.896em;height:auto;vertical-align:-0.120em"> The quadratic character of the approximation is often a decided advantage of Newton's method over others (see <img class="inline-scan" src="../scans/p0522/i021.png" alt="Original inline notation, page 497" width="260" height="85" style="width:3.120em;height:auto;vertical-align:-0.288em">

[![Original typesetting on page 497, passage 7](../../scans/p0522/b007.png)](../../scans/p0522/b007.png)

<img class="inline-scan" src="../../scans/p0522/i022.png" alt="Original inline notation, page 497" width="97" height="62" style="width:1.141em;height:auto;vertical-align:0.000em"> *The Rule of False Position*

Newton's method is the limiting case of an older method, the "rule of false position," in which the secant appears in place of the tangent. Let us assume that we know two points <img class="inline-scan" src="../scans/p0522/i023.png" alt="Original inline notation, page 497" width="683" height="80" style="width:8.196em;height:auto;vertical-align:-0.192em"> in the neighborhood of the required intersection with the <img class="inline-scan" src="../scans/p0522/i024.png" alt="Original inline notation, page 497" width="223" height="62" style="width:2.676em;height:auto;vertical-align:-0.012em"> If we replace the curve by the secant joining these two points, the intersection of this

<a id="page-523"></a>

## Page 498

[Original page](../../scans/p0523.png)

[![Original typesetting on page 498, passage 1, including Figure 6.6](../../scans/p0523/b001.png)](../../scans/p0523/b001.png)

secant with the <img class="inline-scan" src="../scans/p0523/i001.png" alt="Original inline notation, page 498" width="203" height="63" style="width:2.483em;height:auto;vertical-align:-0.024em"> can be an improved approximation to the re<img class="inline-scan" src="../scans/p0523/i002.png" alt="Original printed text, page 498" width="540" height="88" style="width:6.606em;height:auto;vertical-align:-0.294em"> <img class="inline-scan" src="../scans/p0523/i003.png" alt="Original printed text, page 498" width="463" height="83" style="width:5.664em;height:auto;vertical-align:-0.281em"> <img class="inline-scan" src="../scans/p0523/i004.png" alt="Original printed text, page 498" width="752" height="70" style="width:9.200em;height:auto;vertical-align:-0.110em"> <img class="inline-scan" src="../scans/p0523/i005.png" alt="Original printed text, page 498" width="640" height="84" style="width:7.830em;height:auto;vertical-align:-0.281em"> section, we have (Fig. <img class="inline-scan" src="../../scans/p0523/i006.png" alt="Original inline notation, page 498" width="128" height="79" style="width:1.567em;height:auto;vertical-align:-0.208em">

[![Original typesetting on page 498, passage 2](../../scans/p0523/b002.png)](../../scans/p0523/b002.png)

which leads to

[![Original typesetting on page 498, passage 3](../../scans/p0523/b003.png)](../../scans/p0523/b003.png)

This formula, which determines the further approximation <img class="inline-scan" src="../scans/p0523/i007.png" alt="Original inline notation, page 498" width="345" height="81" style="width:4.224em;height:auto;vertical-align:-0.220em"> <img class="inline-scan" src="../scans/p0523/i008.png" alt="Original inline notation, page 498" width="238" height="76" style="width:2.914em;height:auto;vertical-align:-0.171em"> constitutes the rule of false position. It is useful if one value of the function is positive and the other negative, say as in Fig. <img class="inline-scan" src="../scans/p0523/i009.png" alt="Original inline notation, page 498" width="356" height="74" style="width:4.359em;height:auto;vertical-align:-0.147em">

[![Original typesetting on page 498, passage 4](../../scans/p0523/b004.png)](../../scans/p0523/b004.png)

<img class="inline-scan" src="../../scans/p0523/i010.png" alt="Original inline notation, page 498" width="20" height="29" style="width:0.273em;height:auto;vertical-align:0.259em"> This amounts essentially to linear interpolation applied to the inverse function.

<a id="page-524"></a>

## Page 499

[Original page](../../scans/p0524.png)

The approximation formula of Newton results as a limiting case for <img class="inline-scan" src="../../scans/p0524/i001.png" alt="Original inline notation, page 499" width="281" height="58" style="width:3.274em;height:auto;vertical-align:-0.163em"> for the denominator of the second term on the right-hand side of formula <img class="inline-scan" src="../../scans/p0524/i002.png" alt="Original inline notation, page 499" width="133" height="80" style="width:1.550em;height:auto;vertical-align:-0.186em"> tends to <img class="inline-scan" src="../scans/p0524/i003.png" alt="Original inline notation, page 499" width="406" height="86" style="width:4.730em;height:auto;vertical-align:-0.256em"> tends to <img class="inline-scan" src="../../scans/p0524/i004.png" alt="Original inline notation, page 499" width="87" height="59" style="width:1.014em;height:auto;vertical-align:-0.198em">

Although the rule of false position may be considered more elementary than Newton's method, the latter has the great convenience of requiring only one value of <img class="inline-scan" src="../../scans/p0524/i005.png" alt="Original inline notation, page 499" width="41" height="40" style="width:0.478em;height:auto;vertical-align:0.012em"> as initial approximation instead of two

[![Original typesetting on page 499, passage 1](../../scans/p0524/b001.png)](../../scans/p0524/b001.png)

<img class="inline-scan" src="../../scans/p0524/i006.png" alt="Original inline notation, page 499" width="55" height="42" style="width:0.647em;height:auto;vertical-align:-0.012em"> *The Method of Iteration*

*The Iteration Scheme.* We now turn to a far-reaching scheme for solving equations written in the form

[![Original typesetting on page 499, passage 2](../../scans/p0524/b002.png)](../../scans/p0524/b002.png)

<img class="inline-scan" src="../scans/p0524/i007.png" alt="Original inline notation, page 499" width="294" height="84" style="width:3.425em;height:auto;vertical-align:-0.221em"> is a continuous function with a continuous derivative. The solution of equations of the form <img class="inline-scan" src="../../scans/p0524/i008.png" alt="Original inline notation, page 499" width="318" height="84" style="width:3.705em;height:auto;vertical-align:-0.280em"> can be reduced to that of

[![Original typesetting on page 499, passage 3](../../scans/p0524/b003.png)](../../scans/p0524/b003.png)

different from zero.

In the particularly suggestive *method of iteration!* we begin again with a suitably chosen initial approximating value <img class="inline-scan" src="../../scans/p0524/i009.png" alt="Original inline notation, page 499" width="68" height="59" style="width:0.792em;height:auto;vertical-align:-0.210em"> and then determine a sequence <img class="inline-scan" src="../../scans/p0524/i010.png" alt="Original inline notation, page 499" width="445" height="57" style="width:5.184em;height:auto;vertical-align:-0.186em"> of values by the conditions

[![Original typesetting on page 499, passage 4](../../scans/p0524/b004.png)](../../scans/p0524/b004.png)

because of the continuity of the function <img class="inline-scan" src="../../scans/p0524/i011.png" alt="Original inline notation, page 499" width="67" height="90" style="width:0.781em;height:auto;vertical-align:-0.245em">

[![Original typesetting on page 499, passage 5](../../scans/p0524/b005.png)](../../scans/p0524/b005.png)

For supposing that <img class="inline-scan" src="../../scans/p0524/i013.png" alt="Original inline notation, page 499" width="68" height="59" style="width:0.792em;height:auto;vertical-align:-0.198em"> lies in <img class="inline-scan" src="../../scans/p0524/i014.png" alt="Original inline notation, page 499" width="61" height="73" style="width:0.711em;height:auto;vertical-align:-0.151em"> we have

[![Original typesetting on page 499, passage 6](../../scans/p0524/b006.png)](../../scans/p0524/b006.png)

<img class="inline-scan" src="../scans/p0524/i015.png" alt="Original inline notation, page 499" width="21" height="31" style="width:0.293em;height:auto;vertical-align:0.279em"> Sometimes called the method of successive approximation. The method is used in many different mathematical contexts for solving equations of one kind or other. <img class="inline-scan" src="../scans/p0524/i016.png" alt="Original printed text, page 499" width="465" height="75" style="width:6.488em;height:auto;vertical-align:-0.293em"> <img class="inline-scan" src="../scans/p0524/i017.png" alt="Original printed text, page 499" width="410" height="61" style="width:5.721em;height:auto;vertical-align:-0.140em"> <img class="inline-scan" src="../scans/p0524/i018.png" alt="Original printed text, page 499" width="444" height="74" style="width:6.195em;height:auto;vertical-align:-0.307em"> <img class="inline-scan" src="../scans/p0524/i019.png" alt="Original printed text, page 499" width="455" height="54" style="width:6.349em;height:auto;vertical-align:-0.028em"> <img class="inline-scan" src="../scans/p0524/i020.png" alt="Original printed text, page 499" width="603" height="76" style="width:8.414em;height:auto;vertical-align:-0.307em">

<a id="page-525"></a>

## Page 500

[Original page](../../scans/p0525.png)

By the mean value theorem, the right-hand side of this equation equals

[![Original typesetting on page 500, passage 1](../../scans/p0525/b001.png)](../../scans/p0525/b001.png)

so that <img class="inline-scan" src="../../scans/p0525/i001.png" alt="Original inline notation, page 500" width="70" height="58" style="width:0.808em;height:auto;vertical-align:-0.162em"> belongs to <img class="inline-scan" src="../../scans/p0525/i002.png" alt="Original inline notation, page 500" width="61" height="73" style="width:0.704em;height:auto;vertical-align:-0.150em"> and then also

[![Original typesetting on page 500, passage 2](../../scans/p0525/b002.png)](../../scans/p0525/b002.png)

In general, we obtain

[![Original typesetting on page 500, passage 3](../../scans/p0525/b003.png)](../../scans/p0525/b003.png)

<img class="inline-scan" src="../scans/p0525/i003.png" alt="Original inline notation, page 500" width="844" height="85" style="width:9.738em;height:auto;vertical-align:-0.265em"> our assertion is proved.

We see, moreover, from the preceding, that the iteration sequence

[![Original typesetting on page 500, passage 4](../../scans/p0525/b004.png)](../../scans/p0525/b004.png)

we cannot make a general statement.

*Attracting and Repelling Fixed Points*

It is useful to consider the iteration process in terms of a mapping or transformation. The function <img class="inline-scan" src="../../scans/p0525/i004.png" alt="Original inline notation, page 500" width="310" height="85" style="width:3.577em;height:auto;vertical-align:-0.254em"> represents a transformation which maps a point <img class="inline-scan" src="../../scans/p0525/i005.png" alt="Original inline notation, page 500" width="43" height="40" style="width:0.496em;height:auto;vertical-align:0.012em"> on the number axis into an image point <img class="inline-scan" src="../../scans/p0525/i006.png" alt="Original inline notation, page 500" width="43" height="58" style="width:0.496em;height:auto;vertical-align:-0.196em"> of this number axis (see <img class="inline-scan" src="../scans/p0525/i007.png" alt="Original inline notation, page 500" width="217" height="85" style="width:2.504em;height:auto;vertical-align:-0.265em"> The solution <img class="inline-scan" src="../../scans/p0525/i008.png" alt="Original inline notation, page 500" width="38" height="72" style="width:0.438em;height:auto;vertical-align:-0.127em"> is then a point not changed by the transformation <img class="inline-scan" src="../../scans/p0525/i009.png" alt="Original inline notation, page 500" width="68" height="85" style="width:0.785em;height:auto;vertical-align:-0.231em"> a so-called *fixed point,* and the problem is thus one of finding a fixed point of the mapping; this problem is solvable

[![Original typesetting on page 500, passage 5](../../scans/p0525/b005.png)](../../scans/p0525/b005.png)

The mapping <img class="inline-scan" src="../../scans/p0525/i010.png" alt="Original inline notation, page 500" width="311" height="85" style="width:3.588em;height:auto;vertical-align:-0.208em"> of the neighborhood of the root or fixed

[![Original typesetting on page 500, passage 6](../../scans/p0525/b006.png)](../../scans/p0525/b006.png)

that is, diminishing the distance of the original from the fixed point. Such fixed points of contracting mappings are called *attracting fixed* *points.* Their construction by iteration converges as the terms of a geometric series with the quotient <img class="inline-scan" src="../../scans/p0525/i011.png" alt="Original inline notation, page 500" width="58" height="65" style="width:0.669em;height:auto;vertical-align:-0.277em">

If the root <img class="inline-scan" src="../../scans/p0525/i012.png" alt="Original inline notation, page 500" width="56" height="75" style="width:0.646em;height:auto;vertical-align:-0.138em"> or the corresponding fixed point of our transformation

[![Original typesetting on page 500, passage 7](../../scans/p0525/b007.png)](../../scans/p0525/b007.png)

the *transformation is expanding,* the iteration process diverges, and the *fixed point* is called repelling.

If at the fixed point we have <img class="inline-scan" src="../../scans/p0525/i013.png" alt="Original inline notation, page 500" width="392" height="85" style="width:4.523em;height:auto;vertical-align:-0.208em"> no general statements concerning the convergence of the iterations can be made; such fixed points are sometimes called *indifferent.*

The following observation should be stressed: a fixed point <img class="inline-scan" src="../../scans/p0525/i014.png" alt="Original inline notation, page 500" width="37" height="71" style="width:0.427em;height:auto;vertical-align:-0.092em"> of the

[![Original typesetting on page 500, passage 8](../../scans/p0525/b008.png)](../../scans/p0525/b008.png)

attracting fixed point for this inverse mapping and it is possible to replace the originally divergent iteration scheme by a convergent one

<a id="page-526"></a>

## Page 501

[Original page](../../scans/p0526.png)

[![Original typesetting on page 501, passage 1, including Figure 6.7](../../scans/p0526/b001.png)](../../scans/p0526/b001.png)

for the inverse mapping. As an example we consider the equation

[![Original typesetting on page 501, passage 2](../../scans/p0526/b002.png)](../../scans/p0526/b002.png)

the equation in the inverse form (using the notation <img class="inline-scan" src="../../scans/p0526/i001.png" alt="Original inline notation, page 501" width="324" height="54" style="width:3.738em;height:auto;vertical-align:-0.012em"> for the

[![Original typesetting on page 501, passage 3](../../scans/p0526/b003.png)](../../scans/p0526/b003.png)

<a id="page-527"></a>

## Page 502

[Original page](../../scans/p0527.png)

<img class="inline-scan" src="../../scans/p0527/i001.png" alt="Original inline notation, page 502" width="59" height="60" style="width:0.715em;height:auto;vertical-align:-0.012em"> *Iterations* ***and*** *Newton's Procedure*

As mentioned before the solution of an equation of the form <img class="inline-scan" src="../scans/p0527/i002.png" alt="Original printed text, page 502" width="483" height="85" style="width:5.739em;height:auto;vertical-align:-0.261em"> <img class="inline-scan" src="../scans/p0527/i003.png" alt="Original printed text, page 502" width="506" height="63" style="width:6.012em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0527/i004.png" alt="Original printed text, page 502" width="1054" height="85" style="width:12.523em;height:auto;vertical-align:-0.238em"> <img class="inline-scan" src="../scans/p0527/i005.png" alt="Original printed text, page 502" width="369" height="63" style="width:4.384em;height:auto;vertical-align:-0.036em"> <img class="inline-scan" src="../scans/p0527/i006.png" alt="Original inline notation, page 502" width="187" height="85" style="width:2.222em;height:auto;vertical-align:-0.238em"> any expression of the form

[![Original typesetting on page 502, passage 1](../../scans/p0527/b001.png)](../../scans/p0527/b001.png)

<img class="inline-scan" src="../scans/p0527/i007.png" alt="Original inline notation, page 502" width="360" height="82" style="width:4.277em;height:auto;vertical-align:-0.226em"> is a nonvanishing function. If we want to solve the resulting <img class="inline-scan" src="../scans/p0527/i008.png" alt="Original inline notation, page 502" width="656" height="90" style="width:7.794em;height:auto;vertical-align:-0.297em"> by iteration we have to make sure by a suitable

[![Original typesetting on page 502, passage 2](../../scans/p0527/b002.png)](../../scans/p0527/b002.png)

The simplest choice is to take for <img class="inline-scan" src="../../scans/p0527/i009.png" alt="Original inline notation, page 502" width="128" height="79" style="width:1.521em;height:auto;vertical-align:-0.202em"> the expression <img class="inline-scan" src="../scans/p0527/i010.png" alt="Original inline notation, page 502" width="485" height="88" style="width:5.762em;height:auto;vertical-align:-0.297em">

[![Original typesetting on page 502, passage 3](../../scans/p0527/b003.png)](../../scans/p0527/b003.png)

sequence

[![Original typesetting on page 502, passage 4](../../scans/p0527/b004.png)](../../scans/p0527/b004.png)

which is just the sequence of approximations <img class="inline-scan" src="../../scans/p0527/i011.png" alt="Original inline notation, page 502" width="415" height="86" style="width:4.931em;height:auto;vertical-align:-0.297em"> in Newton's

[![Original typesetting on page 502, passage 5](../../scans/p0527/b005.png)](../../scans/p0527/b005.png)

order of <img class="inline-scan" src="../../scans/p0527/i012.png" alt="Original inline notation, page 502" width="99" height="79" style="width:1.176em;height:auto;vertical-align:-0.214em"> and thus confirm again the quadratic character of the approximation in Newton's method.

Another simple choice for <img class="inline-scan" src="../../scans/p0527/i013.png" alt="Original inline notation, page 502" width="128" height="81" style="width:1.521em;height:auto;vertical-align:-0.214em"> is to take the constant value <img class="inline-scan" src="../../scans/p0527/i014.png" alt="Original inline notation, page 502" width="267" height="86" style="width:3.172em;height:auto;vertical-align:-0.273em"> leading to the recursion formula

[![Original typesetting on page 502, passage 6](../../scans/p0527/b006.png)](../../scans/p0527/b006.png)

<a id="page-528"></a>

## Page 503

[Original page](../../scans/p0528.png)

[![Original typesetting on page 503, passage 1](../../scans/p0528/b001.png)](../../scans/p0528/b001.png)

This iteration sequence is somewhat simpler than the one used in Newton's method; however, convergence will be much slower, like that for a geometric progression, as is the case with most iteration

[![Original typesetting on page 503, passage 2](../../scans/p0528/b002.png)](../../scans/p0528/b002.png)

*Examples.* As an example we consider the cubic equation

[![Original typesetting on page 503, passage 3](../../scans/p0528/b003.png)](../../scans/p0528/b003.png)

the interval contains only one root. By Newton's method we find

[![Original typesetting on page 503, passage 4](../../scans/p0528/b004.png)](../../scans/p0528/b004.png)

<img class="inline-scan" src="../scans/p0528/i001.png" alt="Original printed text, page 503" width="1124" height="85" style="width:13.095em;height:auto;vertical-align:-0.256em">

[![Original typesetting on page 503, passage 5](../../scans/p0528/b005.png)](../../scans/p0528/b005.png)

cessively

[![Original typesetting on page 503, passage 6](../../scans/p0528/b006.png)](../../scans/p0528/b006.png)

If this degree of approximation is not sufficient, we obtain a further

[![Original typesetting on page 503, passage 7](../../scans/p0528/b007.png)](../../scans/p0528/b007.png)

<img class="inline-scan" src="../scans/p0528/i002.png" alt="Original inline notation, page 503" width="491" height="79" style="width:5.720em;height:auto;vertical-align:-0.198em"> must be larger than <img class="inline-scan" src="../../scans/p0528/i003.png" alt="Original inline notation, page 503" width="38" height="71" style="width:0.443em;height:auto;vertical-align:-0.105em"> as is obvious from the fact that <img class="inline-scan" src="../scans/p0528/i004.png" alt="Original inline notation, page 503" width="334" height="87" style="width:3.891em;height:auto;vertical-align:-0.245em"> are positive, which implies that

[![Original typesetting on page 503, passage 8](../../scans/p0528/b008.png)](../../scans/p0528/b008.png)

<img class="inline-scan" src="../../scans/p0528/i005.png" alt="Original inline notation, page 503" width="182" height="59" style="width:2.120em;height:auto;vertical-align:-0.198em"> we find for the intersection <img class="inline-scan" src="../../scans/p0528/i006.png" alt="Original inline notation, page 503" width="38" height="70" style="width:0.443em;height:auto;vertical-align:-0.093em"> with the <img class="inline-scan" src="../scans/p0528/i007.png" alt="Original inline notation, page 503" width="203" height="63" style="width:2.365em;height:auto;vertical-align:-0.047em"> of the secant joining

[![Original typesetting on page 503, passage 9](../../scans/p0528/b009.png)](../../scans/p0528/b009.png)

<a id="page-529"></a>

## Page 504

[Original page](../../scans/p0529.png)

<img class="inline-scan" src="../scans/p0529/i001.png" alt="Original printed text, page 504" width="560" height="63" style="width:6.462em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0529/i002.png" alt="Original printed text, page 504" width="441" height="63" style="width:5.088em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0529/i003.png" alt="Original printed text, page 504" width="520" height="63" style="width:6.000em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0529/i004.png" alt="Original printed text, page 504" width="467" height="83" style="width:5.388em;height:auto;vertical-align:-0.254em"> <img class="inline-scan" src="../scans/p0529/i005.png" alt="Original printed text, page 504" width="365" height="63" style="width:4.212em;height:auto;vertical-align:-0.023em"> above the curve and the approximation <img class="inline-scan" src="../../scans/p0529/i006.png" alt="Original inline notation, page 504" width="39" height="72" style="width:0.450em;height:auto;vertical-align:-0.104em"> must be less than the root <img class="inline-scan" src="../../scans/p0529/i007.png" alt="Original inline notation, page 504" width="56" height="72" style="width:0.646em;height:auto;vertical-align:-0.115em">

As a second example, let us solve the equation

[![Original typesetting on page 504, passage 1](../../scans/p0529/b001.png)](../../scans/p0529/b001.png)

a first approximation. Using ten-digit logarithmic tables we obtain the successive approximations

[![Original typesetting on page 504, passage 2](../../scans/p0529/b002.png)](../../scans/p0529/b002.png)

### [![Appendix](../../scans/p0529/b003.png)](../../scans/p0529/b003.png) {#chapter-06-s4}

### [![A.1 Stirling’s Formula](../../scans/p0529/b004.png)](../../scans/p0529/b004.png) {#chapter-06-s5}

In many applications, particularly in statistics and the theory of probability, we find it necessary to have a simple approximation to <img class="inline-scan" src="../scans/p0529/i008.png" alt="Original inline notation, page 504" width="164" height="62" style="width:1.892em;height:auto;vertical-align:0.012em"> an elementary function of <img class="inline-scan" src="../../scans/p0529/i009.png" alt="Original inline notation, page 504" width="60" height="42" style="width:0.692em;height:auto;vertical-align:-0.023em"> Such an expression is given by the following theorem, which bears the name of its discoverer, Stirling (see also

[![Original typesetting on page 504, passage 5](../../scans/p0529/b005.png)](../../scans/p0529/b005.png)

*more exactly,*

[![Original typesetting on page 504, passage 6](../../scans/p0529/b006.png)](../../scans/p0529/b006.png)

In other words, the expressions <img class="inline-scan" src="../scans/p0529/i010.png" alt="Original inline notation, page 504" width="744" height="100" style="width:8.585em;height:auto;vertical-align:-0.162em"> differ only by a small percentage when the value of <img class="inline-scan" src="../../scans/p0529/i011.png" alt="Original inline notation, page 504" width="40" height="41" style="width:0.462em;height:auto;vertical-align:-0.012em"> is large-as we say, the two expressions are *asymptotically equal-and* at the same time the factor

[![Original typesetting on page 504, passage 7](../../scans/p0529/b007.png)](../../scans/p0529/b007.png)

We are led to this remarkable formula if we attempt to evaluate <img class="inline-scan" src="../scans/p0529/i012.png" alt="Original printed text, page 504" width="515" height="64" style="width:5.942em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0529/i013.png" alt="Original printed text, page 504" width="856" height="86" style="width:9.877em;height:auto;vertical-align:-0.265em"> <img class="inline-scan" src="../scans/p0529/i014.png" alt="Original printed text, page 504" width="780" height="85" style="width:9.000em;height:auto;vertical-align:-0.254em"> <img class="inline-scan" src="../scans/p0529/i015.png" alt="Original printed text, page 504" width="297" height="63" style="width:3.427em;height:auto;vertical-align:0.012em"> <img class="inline-scan" src="../scans/p0529/i016.png" alt="Original printed text, page 504" width="476" height="79" style="width:5.492em;height:auto;vertical-align:-0.196em"> <img class="inline-scan" src="../scans/p0529/i017.png" alt="Original printed text, page 504" width="544" height="62" style="width:6.277em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0529/i018.png" alt="Original printed text, page 504" width="509" height="62" style="width:5.873em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0529/i019.png" alt="Original printed text, page 504" width="872" height="67" style="width:10.062em;height:auto;vertical-align:-0.012em">

[![Original typesetting on page 504, passage 8](../../scans/p0529/b008.png)](../../scans/p0529/b008.png)

<img class="inline-scan" src="../../scans/p0529/i020.png" alt="Original inline notation, page 504" width="22" height="31" style="width:0.300em;height:auto;vertical-align:0.286em"> The method used here is a special instance of the Euler <img class="inline-scan" src="../scans/p0529/i021.png" alt="Original inline notation, page 504" width="334" height="54" style="width:4.555em;height:auto;vertical-align:-0.027em"> formula which will be discussed in Chapter <img class="inline-scan" src="../../scans/p0529/i022.png" alt="Original inline notation, page 504" width="285" height="72" style="width:3.886em;height:auto;vertical-align:-0.273em">

<a id="page-530"></a>

## Page 505

[Original page](../../scans/p0530.png)

<img class="inline-scan" src="../scans/p0530/i001.png" alt="Original printed text, page 505" width="642" height="86" style="width:7.444em;height:auto;vertical-align:-0.278em">

[![Original typesetting on page 505, passage 1](../../scans/p0530/b001.png)](../../scans/p0530/b001.png)

If, however, we estimate the area by the trapezoid rule, erecting

[![Original typesetting on page 505, passage 2](../../scans/p0530/b002.png)](../../scans/p0530/b002.png)

approximate value <img class="inline-scan" src="../../scans/p0530/i002.png" alt="Original inline notation, page 505" width="84" height="78" style="width:0.969em;height:auto;vertical-align:-0.219em"> for the area <img class="inline-scan" src="../../scans/p0530/i003.png" alt="Original inline notation, page 505" width="526" height="87" style="width:6.069em;height:auto;vertical-align:-0.288em">

[![Original typesetting on page 505, passage 3](../../scans/p0530/b003.png)](../../scans/p0530/b003.png)

If we make the reasonable assumption that <img class="inline-scan" src="../scans/p0530/i004.png" alt="Original inline notation, page 505" width="357" height="81" style="width:4.119em;height:auto;vertical-align:-0.219em"> are of the same

[![Original typesetting on page 505, passage 4, including Figure 6.8](../../scans/p0530/b004.png)](../../scans/p0530/b004.png)

same order of magnitude, which is essentially what is stated in Stirling's

[![Original typesetting on page 505, passage 5](../../scans/p0530/b005.png)](../../scans/p0530/b005.png)

To make this argument precise, we first show that the difference

[![Original typesetting on page 505, passage 6](../../scans/p0530/b006.png)](../../scans/p0530/b006.png)

<img class="inline-scan" src="../scans/p0530/i005.png" alt="Original inline notation, page 505" width="455" height="85" style="width:5.250em;height:auto;vertical-align:-0.242em"> than the difference between the area under the tangent

<a id="page-531"></a>

## Page 506

[Original page](../../scans/p0531.png)

[![Original typesetting on page 506, passage 1, including Figure 6.9](../../scans/p0531/b001.png)](../../scans/p0531/b001.png)

equality

[![Original typesetting on page 506, passage 2](../../scans/p0531/b002.png)](../../scans/p0531/b002.png)

terms on the right-hand side except two will cancel out, and (since

[![Original typesetting on page 506, passage 3](../../scans/p0531/b003.png)](../../scans/p0531/b003.png)

<img class="inline-scan" src="../scans/p0531/i001.png" alt="Original inline notation, page 506" width="288" height="79" style="width:3.355em;height:auto;vertical-align:-0.221em"> is bounded, and in addition monotonic increasing it tends

[![Original typesetting on page 506, passage 4](../../scans/p0531/b004.png)](../../scans/p0531/b004.png)

The sequence <img class="inline-scan" src="../../scans/p0531/i002.png" alt="Original inline notation, page 506" width="78" height="56" style="width:0.909em;height:auto;vertical-align:-0.210em"> is monotonic *decreasing* and tends to the limit

[![Original typesetting on page 506, passage 5](../../scans/p0531/b005.png)](../../scans/p0531/b005.png)

<a id="page-532"></a>

## Page 507

[Original page](../../scans/p0532.png)

Hence we have

[![Original typesetting on page 507, passage 1](../../scans/p0532/b001.png)](../../scans/p0532/b001.png)

It only remains for us to find the actual value of the limit <img class="inline-scan" src="../scans/p0532/i001.png" alt="Original inline notation, page 507" width="292" height="62" style="width:3.402em;height:auto;vertical-align:-0.047em">

[![Original typesetting on page 507, passage 2](../scans/p0532/b002.png)](../scans/p0532/b002.png)

immediately obtain

[![Original typesetting on page 507, passage 3](../../scans/p0532/b003.png)](../../scans/p0532/b003.png)

from which <img class="inline-scan" src="../scans/p0532/i002.png" alt="Original inline notation, page 507" width="344" height="98" style="width:4.008em;height:auto;vertical-align:-0.117em"> The proof of Stirling's formula is thus complete.

In addition to its theoretical interest, Stirling's formula is a very useful tool for the numerical calculation of <img class="inline-scan" src="../scans/p0532/i003.png" alt="Original inline notation, page 507" width="348" height="62" style="width:4.054em;height:auto;vertical-align:-0.035em"> is large. Instead of multiplying together a large number of integers, we have merely to calculate Stirling's expression by means of logarithms which involves far fewer operations. Thus for <img class="inline-scan" src="../scans/p0532/i004.png" alt="Original inline notation, page 507" width="248" height="61" style="width:2.889em;height:auto;vertical-align:-0.023em"> we obtain the value <img class="inline-scan" src="../scans/p0532/i005.png" alt="Original inline notation, page 507" width="408" height="64" style="width:4.753em;height:auto;vertical-align:-0.035em"> Stirling's expression (using seven-figure tables), whereas the exact value <img class="inline-scan" src="../scans/p0532/i006.png" alt="Original inline notation, page 507" width="621" height="64" style="width:7.235em;height:auto;vertical-align:-0.012em"> The percentage error is barely <img class="inline-scan" src="../scans/p0532/i007.png" alt="Original inline notation, page 507" width="138" height="83" style="width:1.608em;height:auto;vertical-align:-0.198em">

### [![Problems](../scans/p0532/b004.png)](../scans/p0532/b004.png) {#chapter-06-s6}

[![Original typesetting on page 507, passage 5](../scans/p0532/b005.png)](../scans/p0532/b005.png)

<img class="inline-scan" src="../scans/p0532/i008.png" alt="Original inline notation, page 507" width="54" height="55" style="width:0.697em;height:auto;vertical-align:-0.013em"> Prove if <img class="inline-scan" src="../scans/p0532/i009.png" alt="Original inline notation, page 507" width="336" height="81" style="width:4.335em;height:auto;vertical-align:-0.297em"> that the trapezoid rule yields a greater value and the tangent rule a lesser value than the exact integral <img class="inline-scan" src="../scans/p0532/i010.png" alt="Original inline notation, page 507" width="132" height="80" style="width:1.703em;height:auto;vertical-align:-0.310em">

<img class="inline-scan" src="../scans/p0532/i011.png" alt="Original printed text, page 507" width="502" height="59" style="width:6.477em;height:auto;vertical-align:-0.026em"> <img class="inline-scan" src="../scans/p0532/i012.png" alt="Original printed text, page 507" width="897" height="73" style="width:11.574em;height:auto;vertical-align:-0.194em"> <img class="inline-scan" src="../scans/p0532/i013.png" alt="Original printed text, page 507" width="530" height="59" style="width:6.839em;height:auto;vertical-align:-0.026em"> <img class="inline-scan" src="../scans/p0532/i014.png" alt="Original printed text, page 507" width="427" height="79" style="width:5.510em;height:auto;vertical-align:-0.297em">

[![Original typesetting on page 507, passage 6](../scans/p0532/b006.png)](../scans/p0532/b006.png)

needed to calculate within an error <img class="inline-scan" src="../scans/p0532/i015.png" alt="Original inline notation, page 507" width="27" height="31" style="width:0.348em;height:auto;vertical-align:0.013em"> the elliptic integral

[![Original typesetting on page 507, passage 7](../../scans/p0532/b007.png)](../../scans/p0532/b007.png)

<img class="inline-scan" src="../scans/p0532/i016.png" alt="Original inline notation, page 507" width="356" height="79" style="width:4.594em;height:auto;vertical-align:-0.284em"> be a continuous function on the interval <img class="inline-scan" src="../scans/p0532/i017.png" alt="Original inline notation, page 507" width="687" height="67" style="width:8.865em;height:auto;vertical-align:-0.116em"> a uniformly bounded derivative: <img class="inline-scan" src="../scans/p0532/i018.png" alt="Original inline notation, page 507" width="683" height="82" style="width:8.813em;height:auto;vertical-align:-0.284em"> a constant. Prove

<a id="page-533"></a>

## Page 508

[Original page](../../scans/p0533.png)

that for any fixed point <img class="inline-scan" src="../scans/p0533/i001.png" alt="Original inline notation, page 508" width="614" height="69" style="width:7.838em;height:auto;vertical-align:-0.179em"> the estimate

[![Original typesetting on page 508, passage 1](../../scans/p0533/b001.png)](../../scans/p0533/b001.png)

<img class="inline-scan" src="../../scans/p0533/i002.png" alt="Original inline notation, page 508" width="53" height="55" style="width:0.677em;height:auto;vertical-align:-0.013em"> The period of a pendulum is given by

[![Original typesetting on page 508, passage 2](../../scans/p0533/b002.png)](../../scans/p0533/b002.png)

<img class="inline-scan" src="../scans/p0533/i003.png" alt="Original inline notation, page 508" width="240" height="57" style="width:3.064em;height:auto;vertical-align:-0.026em"> is the length of the pendulum. If the pendulum drives a clock which gains a minute per day determine the necessary correction in <img class="inline-scan" src="../scans/p0533/i004.png" alt="Original inline notation, page 508" width="36" height="58" style="width:0.460em;height:auto;vertical-align:-0.026em">

<img class="inline-scan" src="../scans/p0533/i005.png" alt="Original inline notation, page 508" width="55" height="55" style="width:0.702em;height:auto;vertical-align:-0.013em"> To measure the height of a hill, a tower <img class="inline-scan" src="../scans/p0533/i006.png" alt="Original inline notation, page 508" width="106" height="55" style="width:1.353em;height:auto;vertical-align:0.000em"> meters high on top of the hill is observed from the plain. The angle of elevation of the base of the tower is <img class="inline-scan" src="../scans/p0533/i007.png" alt="Original inline notation, page 508" width="104" height="55" style="width:1.328em;height:auto;vertical-align:-0.026em"> and the tower itself subtends an angle of <img class="inline-scan" src="../scans/p0533/i008.png" alt="Original inline notation, page 508" width="84" height="57" style="width:1.072em;height:auto;vertical-align:-0.038em"> What are the limits

[![Original typesetting on page 508, passage 3](../../scans/p0533/b003.png)](../../scans/p0533/b003.png)

<img class="inline-scan" src="../../scans/p0533/i009.png" alt="Original inline notation, page 508" width="180" height="70" style="width:2.298em;height:auto;vertical-align:-0.179em"> To solve the equation <img class="inline-scan" src="../../scans/p0533/i010.png" alt="Original inline notation, page 508" width="301" height="80" style="width:3.843em;height:auto;vertical-align:-0.294em"> show how best to choose the <img class="inline-scan" src="../scans/p0533/i011.png" alt="Original inline notation, page 508" width="339" height="50" style="width:4.328em;height:auto;vertical-align:-0.038em"> so that the iteration scheme

[![Original typesetting on page 508, passage 4](../../scans/p0533/b004.png)](../../scans/p0533/b004.png)

converges as rapidly as possible in the neighborhood of the solution.

<img class="inline-scan" src="../../scans/p0533/i012.png" alt="Original inline notation, page 508" width="85" height="69" style="width:1.085em;height:auto;vertical-align:-0.166em"> Apply this method to solve the equation for <img class="inline-scan" src="../../scans/p0533/i013.png" alt="Original inline notation, page 508" width="136" height="86" style="width:1.736em;height:auto;vertical-align:-0.153em">

[![Original typesetting on page 508, passage 5](../../scans/p0533/b005.png)](../../scans/p0533/b005.png)

<img class="inline-scan" src="../../scans/p0533/i014.png" alt="Original inline notation, page 508" width="81" height="69" style="width:1.034em;height:auto;vertical-align:-0.179em"> Show if <img class="inline-scan" src="../../scans/p0533/i015.png" alt="Original inline notation, page 508" width="199" height="63" style="width:2.540em;height:auto;vertical-align:-0.115em"> that the number of accurate decimal places is at least doubled at each step of the iteration scheme obtained in <img class="inline-scan" src="../../scans/p0533/i016.png" alt="Original inline notation, page 508" width="103" height="70" style="width:1.315em;height:auto;vertical-align:-0.191em">

<img class="inline-scan" src="../../scans/p0533/i017.png" alt="Original inline notation, page 508" width="183" height="70" style="width:2.336em;height:auto;vertical-align:-0.179em"> Show how best to choose a polynomial

[![Original typesetting on page 508, passage 6](../../scans/p0533/b006.png)](../../scans/p0533/b006.png)

converges most rapidly in the neighborhood of the solution.

[![Original typesetting on page 508, passage 7](../../scans/p0533/b007.png)](../../scans/p0533/b007.png)

<img class="inline-scan" src="../scans/p0533/i018.png" alt="Original inline notation, page 508" width="546" height="80" style="width:6.970em;height:auto;vertical-align:-0.306em"> which are of higher degree.

<a id="page-534"></a>

## Page 509

[Original page](../../scans/p0534.png)

<img class="inline-scan" src="../../scans/p0534/i001.png" alt="Original inline notation, page 509" width="56" height="56" style="width:0.707em;height:auto;vertical-align:0.000em"> Investigate suitable schemes of the type of Problems <img class="inline-scan" src="../scans/p0534/i002.png" alt="Original inline notation, page 509" width="256" height="58" style="width:3.234em;height:auto;vertical-align:-0.013em"> for the

[![Original typesetting on page 509, passage 1](../../scans/p0534/b001.png)](../../scans/p0534/b001.png)
