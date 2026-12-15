# Chapter 8. Trigonometric Series

<a id="page-596"></a>

## Page 571

[Original page](../../scans/p0596.png)

The functions represented by power series, or as Lagrange called them, the “*analytic functions*,” play indeed a central role in analysis. But the class of analytic functions is too restricted in many instances. It was therefore an event of major importance for all of mathematics and for a great variety of applications when Fourier in his “Théorie analytique de la chaleur”¹ observed and illustrated by many examples the fact that convergent *trigonometric series* of the form

[![Equation (1). The trigonometric series with constant term a₀/2 and cosine and sine terms.](../../scans/openings/596-fourier.png)](../../scans/openings/596-fourier.png)

with constant coefficients <img class="inline-scan" src="../../scans/openings/596-coeff.png" alt="aν, bν" width="182" height="87" style="width:2.157em;height:auto;vertical-align:-0.295em"> are capable of representing a wide class of “arbitrary” functions <img class="inline-scan" src="../../scans/openings/596-function.png" alt="f(x)," width="178" height="87" style="width:2.110em;height:auto;vertical-align:-0.272em"> a class which includes essentially every function of specific interest, whether defined geometrically by mechanical means, or in any other way: even functions possessing jump discontinuities, or obeying different laws of formation in different intervals, can thus be expressed.

Soon after Fourier’s dramatic discovery the “Fourier series” were recognized not only as a most powerful tool for physics and mechanics, but just as much as a fruitful source of many beautiful purely mathematical results. Cauchy, and especially Dirichlet, in the years between 1820 and 1830, provided a solid basis for Fourier’s somewhat heuristic and incomplete reasoning, making the subject as accessible as it is important.

¹ See the translation: *The Analytical Theory of Heat*, by Joseph Fourier, republished, Dover Publications, 1955.

<a id="page-597"></a>

## Page 572

[Original page](../../scans/p0597.png)

In spite of the "arbitrariness" of the functions expressible by trigonometrical series they are inherently subjected to the condition of periodicity with the period <img class="inline-scan" src="../../scans/p0597/i001.png" alt="Original inline notation, page 572" width="111" height="73" style="width:1.293em;height:auto;vertical-align:-0.151em"> since each term of the series has this period. But, as we shall see, this restriction is inessential as soon as we consider a function merely in a finite interval from which we can easily extend it as a periodic function.

This chapter provides an elementary introduction to the theory of Fourier series, leaving aside more advanced refinements.

After some preliminary discussion of periodic functions we shall prove the main theorem establishing the validity of the trigonometric expansion for a wide class of functions.

In the subsequent sections we shall discuss somewhat more advanced supplementary topics such as uniform and absolute convergence of the Fourier series and polynomial approximation of arbitrary continuous functions. In the Appendix we shall discuss the theory of Bernoulli's polynomials and their applications.

[![Original typesetting on page 572, passage 1](../../scans/p0597/b001.png)](../../scans/p0597/b001.png)

### 8.1 Periodic Functions {#chapter-08-s1}

<img class="inline-scan" src="../../scans/p0597/i002.png" alt="Original inline notation, page 572" width="63" height="42" style="width:0.741em;height:auto;vertical-align:-0.035em"> *General Remarks. Periodic Extension*

<img class="inline-scan" src="../scans/reflow-bands/p0597/b002-0.png" alt="Printed notation, page 572" width="152" height="79" style="width:1.708em;height:auto;vertical-align:-0.218em"> <em>Function</em>

The functions <img class="inline-scan" src="../scans/reflow-inline/p0597/i003-1.png" alt="Original inline notation, page 572" width="201" height="64" style="width:2.342em;height:auto;vertical-align:-0.012em"> and <img class="inline-scan" src="../scans/reflow-inline/p0597/i003-3.png" alt="Original inline notation, page 572" width="218" height="64" style="width:2.540em;height:auto;vertical-align:-0.012em"> are periodic functions of <img class="inline-scan" src="../../scans/p0597/i004.png" alt="Original inline notation, page 572" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.023em"> with the common period <img class="inline-scan" src="../../scans/p0597/i005.png" alt="Original inline notation, page 572" width="118" height="73" style="width:1.375em;height:auto;vertical-align:-0.140em"> thus any finite or convergent infinite sum of the type (1) is also periodic with period <img class="inline-scan" src="../../scans/p0597/i007.png" alt="Original inline notation, page 572" width="108" height="62" style="width:1.258em;height:auto;vertical-align:-0.023em"> We now make some general observations concerning periodic functions, amplifying those of <img class="inline-scan" src="../scans/reflow-bands/p0597/b003-0.png" alt="Printed notation, page 572" width="217" height="86" style="width:2.528em;height:auto;vertical-align:-0.284em">

[![Original typesetting, page 572](../scans/reflow-bands/p0597/b003-1.png)](../scans/reflow-bands/p0597/b003-1.png)

Periodicity of a <img class="inline-scan" src="../../scans/p0597/i008.png" alt="Original inline notation, page 572" width="459" height="85" style="width:5.348em;height:auto;vertical-align:-0.268em"> with the period <img class="inline-scan" src="../../scans/p0597/i009.png" alt="Original inline notation, page 572" width="56" height="59" style="width:0.652em;height:auto;vertical-align:-0.012em"> is expressed by the equation

[![Original typesetting, page 572](../scans/reflow-bands/p0597/b004-0.png)](../scans/reflow-bands/p0597/b004-0.png)

valid for all values <img class="inline-scan" src="../scans/reflow-bands/p0597/b004-1.png" alt="Printed notation, page 572" width="181" height="65" style="width:2.109em;height:auto;vertical-align:-0.039em"> Having the period <img class="inline-scan" src="../scans/reflow-bands/p0597/b004-2.png" alt="Printed notation, page 572" width="637" height="88" style="width:7.421em;height:auto;vertical-align:-0.295em"> also has the periods <img class="inline-scan" src="../scans/reflow-bands/p0597/b004-3.png" alt="Printed notation, page 572" width="973" height="75" style="width:11.336em;height:auto;vertical-align:-0.157em"> and

[![Original typesetting, page 572](../scans/reflow-bands/p0597/b004-4.png)](../scans/reflow-bands/p0597/b004-4.png)

for all integers <img class="inline-scan" src="../scans/reflow-bands/p0597/b004-5.png" alt="Printed notation, page 572" width="85" height="44" style="width:0.990em;height:auto;vertical-align:-0.016em">

[![Original typesetting, page 572](../scans/reflow-bands/p0597/b004-6.png)](../scans/reflow-bands/p0597/b004-6.png)

For a function <img class="inline-scan" src="../../scans/p0597/i010.png" alt="Original inline notation, page 572" width="128" height="73" style="width:1.766em;height:auto;vertical-align:-0.290em"> with the period <img class="inline-scan" src="../../scans/p0597/i011.png" alt="Original inline notation, page 572" width="90" height="60" style="width:1.241em;height:auto;vertical-align:-0.152em"> we consider the angle <img class="inline-scan" src="../../scans/p0597/i012.png" alt="Original inline notation, page 572" width="36" height="32" style="width:0.497em;height:auto;vertical-align:0.041em"> at the center of a circle of unit radius, included between an arbitrary initial radius and the radius to a variable point on the circumference; then the periodicity <img class="inline-scan" src="../../scans/p0597/i013.png" alt="Original inline notation, page 572" width="194" height="72" style="width:2.676em;height:auto;vertical-align:-0.276em"> means that to each point on the circumference there corresponds just one value of the function, although

[![Original typesetting on page 572, passage 5](../../scans/p0597/b005.png)](../../scans/p0597/b005.png)

<a id="page-598"></a>

## Page 573

[Original page](../../scans/p0598.png)

In special <img class="inline-scan" src="../../scans/p0598/i001.png" alt="Original inline notation, page 573" width="339" height="84" style="width:4.151em;height:auto;vertical-align:-0.269em"> may also happen to have a shorter period. For example, the function <img class="inline-scan" src="../../scans/p0598/i002.png" alt="Original inline notation, page 573" width="370" height="83" style="width:4.531em;height:auto;vertical-align:-0.245em"> has the period <img class="inline-scan" src="../../scans/p0598/i003.png" alt="Original inline notation, page 573" width="141" height="59" style="width:1.727em;height:auto;vertical-align:-0.037em"> well as the smaller

[![Original typesetting on page 573, passage 1](../../scans/p0598/b001.png)](../../scans/p0598/b001.png)

As we saw already in Chapter <img class="inline-scan" src="../../scans/p0598/i004.png" alt="Original inline notation, page 573" width="327" height="83" style="width:4.004em;height:auto;vertical-align:-0.269em"> a function <img class="inline-scan" src="../../scans/p0598/i005.png" alt="Original inline notation, page 573" width="154" height="84" style="width:1.886em;height:auto;vertical-align:-0.282em"> defined in a closed interval <img class="inline-scan" src="../scans/reflow-bands/p0598/b002-0.png" alt="Printed notation, page 573" width="397" height="77" style="width:4.861em;height:auto;vertical-align:-0.201em"> can be extended as a periodic function with

[![Original typesetting, page 573](../scans/reflow-bands/p0598/b002-1.png)](../scans/reflow-bands/p0598/b002-1.png)

sive adjacent intervals of length <img class="inline-scan" src="../scans/reflow-bands/p0598/b002-2.png" alt="Printed notation, page 573" width="58" height="60" style="width:0.710em;height:auto;vertical-align:-0.017em"> outside the original interval <img class="inline-scan" src="../scans/reflow-bands/p0598/b002-3.png" alt="Printed notation, page 573" width="376" height="77" style="width:4.604em;height:auto;vertical-align:-0.213em"> by the periodicity relation

[![Original typesetting, page 573](../scans/reflow-bands/p0598/b002-4.png)](../scans/reflow-bands/p0598/b002-4.png)

The extended function is neither defined uniquely nor necessarily

[![Original typesetting, page 573](../scans/reflow-bands/p0598/b003-0.png)](../scans/reflow-bands/p0598/b003-0.png)

intervals of length <img class="inline-scan" src="../scans/reflow-bands/p0598/b003-1.png" alt="Printed notation, page 573" width="68" height="61" style="width:0.833em;height:auto;vertical-align:-0.028em"> We must admit functions <img class="inline-scan" src="../scans/reflow-bands/p0598/b003-2.png" alt="Printed notation, page 573" width="157" height="86" style="width:1.922em;height:auto;vertical-align:-0.298em"> with jump discontinuities at points <img class="inline-scan" src="../scans/reflow-bands/p0598/b003-3.png" alt="Printed notation, page 573" width="228" height="76" style="width:2.792em;height:auto;vertical-align:-0.189em"> which are continuous on either side of <img class="inline-scan" src="../scans/reflow-bands/p0598/b003-4.png" alt="Printed notation, page 573" width="39" height="73" style="width:0.478em;height:auto;vertical-align:-0.152em"> but not necessarily defined or continuous at the point <img class="inline-scan" src="../scans/reflow-bands/p0598/b003-5.png" alt="Printed notation, page 573" width="39" height="73" style="width:0.477em;height:auto;vertical-align:-0.139em"> itself.

Then the following notations and definition of <img class="inline-scan" src="../../scans/p0598/i009.png" alt="Original inline notation, page 573" width="152" height="85" style="width:1.861em;height:auto;vertical-align:-0.282em"> will be useful throughout this chapter: we denote the right-hand limit and the left-

[![Original typesetting, page 573](../scans/reflow-bands/p0598/b004-0.png)](../scans/reflow-bands/p0598/b004-0.png)

discontinuity <img class="inline-scan" src="../scans/reflow-bands/p0598/b004-1.png" alt="Printed notation, page 573" width="39" height="73" style="width:0.478em;height:auto;vertical-align:-0.140em"> itself the <em>mean value</em>

[![Original typesetting, page 573](../scans/reflow-bands/p0598/b004-2.png)](../scans/reflow-bands/p0598/b004-2.png)

disregarding whatever value <img class="inline-scan" src="../scans/reflow-bands/p0598/b004-3.png" alt="Printed notation, page 573" width="522" height="87" style="width:6.392em;height:auto;vertical-align:-0.299em"> had originally.

With this convention there is no restriction on extending our original function from a closed interval <img class="inline-scan" src="../../scans/p0598/i010.png" alt="Original inline notation, page 573" width="396" height="76" style="width:4.849em;height:auto;vertical-align:-0.196em"> periodically to all values of <img class="inline-scan" src="../../scans/p0598/i011.png" alt="Original inline notation, page 573" width="41" height="37" style="width:0.502em;height:auto;vertical-align:0.037em"> even in cases where <img class="inline-scan" src="../../scans/p0598/i012.png" alt="Original inline notation, page 573" width="437" height="85" style="width:5.351em;height:auto;vertical-align:-0.282em"> We need pay attention only to the values <img class="inline-scan" src="../../scans/p0598/i013.png" alt="Original inline notation, page 573" width="234" height="84" style="width:2.865em;height:auto;vertical-align:-0.294em"> at the jump discontinuities, arising in particular if the originally defined values <img class="inline-scan" src="../../scans/p0598/i014.png" alt="Original inline notation, page 573" width="541" height="84" style="width:6.625em;height:auto;vertical-align:-0.294em"> do not coincide; to define the periodic extension we have to use the mean value <img class="inline-scan" src="../scans/reflow-bands/p0598/b005-0.png" alt="Printed notation, page 573" width="510" height="88" style="width:6.245em;height:auto;vertical-align:-0.310em"> in

[![Original typesetting, page 573](../scans/reflow-bands/p0598/b005-1.png)](../scans/reflow-bands/p0598/b005-1.png)

The graph of a periodic <img class="inline-scan" src="../../scans/p0598/i015.png" alt="Original inline notation, page 573" width="461" height="84" style="width:5.645em;height:auto;vertical-align:-0.269em"> clearly has the same shape in any two consecutive intervals corresponding to a period. This implies the important fact that for a periodic <img class="inline-scan" src="../scans/reflow-bands/p0598/b006-0.png" alt="Printed notation, page 573" width="453" height="85" style="width:5.547em;height:auto;vertical-align:-0.299em"> of period <img class="inline-scan" src="../scans/reflow-bands/p0598/b006-1.png" alt="Printed notation, page 573" width="57" height="61" style="width:0.698em;height:auto;vertical-align:-0.030em"> and for

[![Original typesetting, page 573](../scans/reflow-bands/p0598/b006-2.png)](../scans/reflow-bands/p0598/b006-2.png)

<a id="page-599"></a>

## Page 574

[Original page](../../scans/p0599.png)

or in words: the integral of a periodic function over a period interval of length <img class="inline-scan" src="../../scans/p0599/i001.png" alt="Original inline notation, page 574" width="54" height="58" style="width:0.629em;height:auto;vertical-align:0.000em"> always has the same value no matter where the interval lies.

To prove this fact we need only notice that by virtue of the equation *f*(ξ − *T*) = *f*(ξ) the substitution *x* = ξ − *T* yields, for any α, β,

[![Original equation](../scans/reflow-figures/0599-001-01.png)](../scans/reflow-figures/0599-001-01.png)

[![Figure 8.1](../scans/reflow-figures/0599-001-02.png)](../scans/reflow-figures/0599-001-02.png)

**Figure 8.1** To illustrate the integral over a whole period.

In particular, for α = −*a* and β = 0

[![Original equation](../scans/reflow-figures/0599-001-03.png)](../scans/reflow-figures/0599-001-03.png)

and hence

[![Original typesetting on page 574, passage 2](../../scans/p0599/b002.png)](../../scans/p0599/b002.png)

as stated. Recalling the geometrical meaning of the integral, the statement is made obvious by Fig. <img class="inline-scan" src="../../scans/p0599/i002.png" alt="Original inline notation, page 574" width="123" height="64" style="width:1.433em;height:auto;vertical-align:-0.035em">

<img class="inline-scan" src="../scans/reflow-bands/p0599/b003-0.png" alt="Printed notation, page 574" width="56" height="44" style="width:0.652em;height:auto;vertical-align:-0.004em"> <em>Harmonic Vibrations</em>

The simplest periodic functions from which we shall construct the most general ones are the functions <img class="inline-scan" src="../scans/reflow-inline/p0599/i003-1.png" alt="Original inline notation, page 574" width="303" height="76" style="width:3.530em;height:auto;vertical-align:-0.163em"> and <img class="inline-scan" src="../scans/reflow-inline/p0599/i003-3.png" alt="Original inline notation, page 574" width="319" height="76" style="width:3.717em;height:auto;vertical-align:-0.163em"> or more

<a id="page-600"></a>

## Page 575

[Original page](../../scans/p0600.png)

[![Original typesetting on page 575, passage 1](../../scans/p0600/b001.png)](../../scans/p0600/b001.png)

and'; are constants. These functions represent *"sinusoidal vibrations"* or *simple harmonic vibrations* (or <img class="inline-scan" src="../../scans/p0600/i001.png" alt="Original inline notation, page 575" width="456" height="78" style="width:5.445em;height:auto;vertical-align:-0.215em"> The *period of vibra-* <i>tion</i> is <img class="inline-scan" src="../scans/reflow-inline/p0600/i002-2.png" alt="Original printed text, page 575" width="371" height="84" style="width:4.322em;height:auto;vertical-align:-0.210em"> The number <img class="inline-scan" src="../scans/reflow-inline/p0600/i003-2.png" alt="Original printed text, page 575" width="55" height="62" style="width:0.641em;height:auto;vertical-align:-0.012em"> is called the <i>circular</i> or <i>angular</i> <em>frequency</em> of the <img class="inline-scan" src="../scans/reflow-bands/p0600/b002-0.png" alt="Printed notation, page 575" width="409" height="77" style="width:4.765em;height:auto;vertical-align:-0.156em"> since <img class="inline-scan" src="../scans/reflow-bands/p0600/b002-1.png" alt="Printed notation, page 575" width="421" height="87" style="width:4.905em;height:auto;vertical-align:-0.238em"> is the number of

[![Figure 8.2](../scans/reflow-figures/0600-003-01.png)](../scans/reflow-figures/0600-003-01.png)

**Figure 8.2** Sinusoidal vibrations.

vibrations in unit time, or the frequency, <img class="inline-scan" src="../../scans/p0600/i006.png" alt="Original inline notation, page 575" width="55" height="40" style="width:0.641em;height:auto;vertical-align:-0.012em"> is the number of vibrations in the time <img class="inline-scan" src="../../scans/p0600/i007.png" alt="Original inline notation, page 575" width="109" height="60" style="width:1.270em;height:auto;vertical-align:0.000em"> The number <img class="inline-scan" src="../../scans/p0600/i008.png" alt="Original inline notation, page 575" width="40" height="45" style="width:0.466em;height:auto;vertical-align:0.000em"> is called the *amplitude* of the vibration; it represents the maximum value of the function *a* sin ω(*x* − ξ) or *a* cos ω(*x* − ξ), since both sine and cosine have the maximum value 1. The number ω(*x* − ξ) is called the *phase* and the number ωξ is called the phase displacement or *phase shift.*

[![Original typesetting on page 575, passage 4](../../scans/p0600/b004.png)](../../scans/p0600/b004.png)

the sine curve in the ratios <img class="inline-scan" src="../scans/p0600/i009.png" alt="Original inline notation, page 575" width="167" height="60" style="width:1.946em;height:auto;vertical-align:0.000em"> along the <img class="inline-scan" src="../scans/reflow-inline/p0600/i010-1.png" alt="Original inline notation, page 575" width="202" height="89" style="width:2.353em;height:auto;vertical-align:-0.326em"> and <img class="inline-scan" src="../scans/reflow-inline/p0600/i010-3.png" alt="Original inline notation, page 575" width="150" height="89" style="width:1.748em;height:auto;vertical-align:-0.326em"> along the <img class="inline-scan" src="../scans/p0600/i011.png" alt="Original inline notation, page 575" width="224" height="77" style="width:2.610em;height:auto;vertical-align:-0.186em"> and then translating the curve a distance <img class="inline-scan" src="../scans/p0600/i012.png" alt="Original inline notation, page 575" width="38" height="71" style="width:0.443em;height:auto;vertical-align:-0.128em"> in the positive direction along the <img class="inline-scan" src="../scans/reflow-inline/p0600/i013-1.png" alt="Original inline notation, page 575" width="339" height="84" style="width:3.950em;height:auto;vertical-align:-0.268em"> Fig. <img class="inline-scan" src="../scans/reflow-inline/p0600/i013-3.png" alt="Original inline notation, page 575" width="148" height="84" style="width:1.724em;height:auto;vertical-align:-0.268em">

By the addition formulas for the trigonometric functions we can also

[![Original typesetting on page 575, passage 5](../../scans/p0600/b005.png)](../../scans/p0600/b005.png)

<img class="inline-scan" src="../../scans/p0600/i014.png" alt="Original inline notation, page 575" width="21" height="31" style="width:0.286em;height:auto;vertical-align:0.286em"> Either of these formulas taken alone (for all values of <i>a</i> and <img class="inline-scan" src="../scans/reflow-inline/p0600/i015-3.png" alt="Original inline notation, page 575" width="54" height="64" style="width:0.736em;height:auto;vertical-align:-0.150em"> represents the set of

[![Original typesetting on page 575, passage 6](../../scans/p0600/b006.png)](../../scans/p0600/b006.png)

<img class="inline-scan" src="../../scans/p0600/i016.png" alt="Original inline notation, page 575" width="22" height="30" style="width:0.300em;height:auto;vertical-align:0.300em"> Notice that we distinguish between the *frequency* and the *circular frequency.*

<a id="page-601"></a>

## Page 576

[Original page](../../scans/p0601.png)

[![Original typesetting on page 576, passage 1](../../scans/p0601/b001.png)](../../scans/p0601/b001.png)

and the <i>phase</i> <i>displacement</i> <img class="inline-scan" src="../scans/reflow-inline/p0601/i002-2.png" alt="Original printed text, page 576" width="114" height="90" style="width:1.328em;height:auto;vertical-align:-0.256em"> given by the equations <img class="inline-scan" src="../scans/reflow-inline/p0601/i003-2.png" alt="Original printed text, page 576" width="553" height="85" style="width:6.443em;height:auto;vertical-align:-0.268em"> <img class="inline-scan" src="../scans/reflow-bands/p0601/b002-0.png" alt="Printed notation, page 576" width="481" height="86" style="width:5.604em;height:auto;vertical-align:-0.226em"> Using the expression <img class="inline-scan" src="../scans/reflow-bands/p0601/b002-1.png" alt="Printed notation, page 576" width="687" height="84" style="width:8.004em;height:auto;vertical-align:-0.226em"> we immediately can write the sum of two or more such <img class="inline-scan" src="../scans/p0601/i004.png" alt="Original inline notation, page 576" width="325" height="62" style="width:3.786em;height:auto;vertical-align:-0.023em"> with the same circular frequency <img class="inline-scan" src="../scans/reflow-inline/p0601/i005-2.png" alt="Original inline notation, page 576" width="55" height="85" style="width:0.641em;height:auto;vertical-align:-0.268em"> as another vibration with circular frequency <img class="inline-scan" src="../../scans/p0601/i006.png" alt="Original inline notation, page 576" width="74" height="41" style="width:0.862em;height:auto;vertical-align:-0.023em">

As seen earlier, periodic functions arise when we wish to represent closed curves parametrically. Naturally, they can be used to represent phenomena induced by circular motion, say a process repeated periodically in tune with a flywheel; moreover they are associated with all

[![Original typesetting on page 576, passage 3](../scans/p0601/b003.png)](../scans/p0601/b003.png)

### 8.2 Superposition of Harmonic Vibrations {#chapter-08-s2}

<i>a</i>. <i>Harmonics.</i> <i>Trigonometric Polynomials</i>

Although many vibrations are purely sinusoidal <img class="inline-scan" src="../scans/reflow-inline/p0601/i009-1.png" alt="Original inline notation, page 576" width="419" height="86" style="width:4.882em;height:auto;vertical-align:-0.268em"> most periodic motions have a more complicated character, being obtained by "superposition" of several sinusoidal vibrations. Mathematically, the motion of a point on a line with the coordinate <img class="inline-scan" src="../../scans/p0601/i010.png" alt="Original inline notation, page 576" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.012em"> as a function of the time may be given by a function that is the sum of a number of pure periodic functions of the above type. The harmonic components of the function are then superimposed (that is, their ordinates are added). In this superposition we assume that the circular frequencies (and, of course, the periods) of the superposed vibrations are all different, for the superposition of two sinusoidal vibrations with the same circular frequency yields another sinusoidal vibration with the same circular frequency as shown above.

For the superposition of two sinusoidal vibrations with the different circular frequencies <img class="inline-scan" src="../scans/reflow-inline/p0601/i013-1.png" alt="Original inline notation, page 576" width="84" height="77" style="width:0.979em;height:auto;vertical-align:-0.198em"> and <img class="inline-scan" src="../scans/reflow-inline/p0601/i013-3.png" alt="Original inline notation, page 576" width="102" height="77" style="width:1.188em;height:auto;vertical-align:-0.198em"> there are two fundamentally distinct possibilities, <img class="inline-scan" src="../scans/reflow-inline/p0601/i014-2.png" alt="Original inline notation, page 576" width="363" height="97" style="width:4.229em;height:auto;vertical-align:-0.268em"> on whether <img class="inline-scan" src="../../scans/p0601/i015.png" alt="Original inline notation, page 576" width="197" height="82" style="width:2.295em;height:auto;vertical-align:-0.210em"> is rational or not, or, as we said, whether the frequencies are *commensurable* or *incommensurable.*

As an example of the first case we assume that the second circular frequency is twice that of the first: <img class="inline-scan" src="../../scans/p0601/i016.png" alt="Original inline notation, page 576" width="354" height="86" style="width:4.124em;height:auto;vertical-align:-0.175em"> The period of the second vibration is then half that of the first, <img class="inline-scan" src="../../scans/p0601/i017.png" alt="Original inline notation, page 576" width="743" height="85" style="width:8.656em;height:auto;vertical-align:-0.198em"> and so it has not only the period <img class="inline-scan" src="../../scans/p0601/i018.png" alt="Original inline notation, page 576" width="74" height="74" style="width:0.862em;height:auto;vertical-align:-0.186em"> but also the doubled period <img class="inline-scan" src="../../scans/p0601/i019.png" alt="Original inline notation, page 576" width="95" height="75" style="width:1.107em;height:auto;vertical-align:-0.175em"> since the function repeats itself after this double period; the function formed by superposition must likewise have the period <img class="inline-scan" src="../scans/reflow-inline/p0601/i022-2.png" alt="Original printed text, page 576" width="94" height="84" style="width:1.095em;height:auto;vertical-align:-0.268em"> The second vibration, with twice the circular frequency and half the period of the first, is called <img class="inline-scan" src="../scans/reflow-inline/p0601/i024-2.png" alt="Original inline notation, page 576" width="202" height="85" style="width:2.353em;height:auto;vertical-align:-0.268em"> *harmonic* of the first vibration (the fundamental).

Corresponding statements are true if we introduce another vibration with circular frequency <img class="inline-scan" src="../../scans/p0601/i025.png" alt="Original inline notation, page 576" width="354" height="77" style="width:4.124em;height:auto;vertical-align:-0.198em"> Here again the function <img class="inline-scan" src="../../scans/p0601/i026.png" alt="Original inline notation, page 576" width="289" height="77" style="width:3.367em;height:auto;vertical-align:-0.163em"> necessarily repeats itself with the period <img class="inline-scan" src="../../scans/p0601/i027.png" alt="Original inline notation, page 576" width="430" height="84" style="width:5.010em;height:auto;vertical-align:-0.210em"> Such a vibration

<a id="page-602"></a>

## Page 577

[Original page](../../scans/p0602.png)

is called a *second harmonic* of the given vibration. Similarly, we can

[![Original typesetting, page 577](../scans/reflow-bands/p0602/b001-0.png)](../scans/reflow-bands/p0602/b001-0.png)

frequencies <img class="inline-scan" src="../scans/reflow-bands/p0602/b001-1.png" alt="Printed notation, page 577" width="1326" height="81" style="width:15.912em;height:auto;vertical-align:-0.220em"> and, moreover, with any phase displacements we wish. Every such harmonic necessarily repeats itself after the period <img class="inline-scan" src="../scans/reflow-bands/p0602/b002-0.png" alt="Printed notation, page 577" width="428" height="86" style="width:5.136em;height:auto;vertical-align:-0.256em"> and consequently every function obtained by superposing a number of vibrations, each of which is a harmonic of a given fundamental circular frequency <img class="inline-scan" src="../../scans/p0602/i001.png" alt="Original inline notation, page 577" width="104" height="56" style="width:1.248em;height:auto;vertical-align:-0.192em"> is itself a periodic function with the period <img class="inline-scan" src="../../scans/p0602/i002.png" alt="Original inline notation, page 577" width="430" height="83" style="width:5.160em;height:auto;vertical-align:-0.216em"> By superposing vibrations with circular frequencies ranging from that of the fundamental to

[![Original typesetting on page 577, passage 3](../../scans/p0602/b003.png)](../../scans/p0602/b003.png)

form of a *trigonometric polynomial*

[![Original typesetting on page 577, passage 4](../../scans/p0602/b004.png)](../../scans/p0602/b004.png)

(The constant <img class="inline-scan" src="../../scans/p0602/i003.png" alt="Original inline notation, page 577" width="137" height="84" style="width:1.644em;height:auto;vertical-align:-0.240em"> which does not affect the periodicity is affixed for later convenience.) Since this function contains <img class="inline-scan" src="../scans/reflow-bands/p0602/b005-0.png" alt="Printed notation, page 577" width="241" height="71" style="width:2.892em;height:auto;vertical-align:-0.101em"> arbitrary constants <img class="inline-scan" src="../scans/reflow-bands/p0602/b005-1.png" alt="Printed notation, page 577" width="92" height="66" style="width:1.104em;height:auto;vertical-align:-0.305em"> by, we are able to generate curves which may not at all resemble the original sine curves. Figures <img class="inline-scan" src="../scans/reflow-inline/p0602/i005-1.png" alt="Original inline notation, page 577" width="98" height="62" style="width:1.176em;height:auto;vertical-align:-0.012em"> to <img class="inline-scan" src="../scans/reflow-inline/p0602/i005-3.png" alt="Original inline notation, page 577" width="98" height="62" style="width:1.176em;height:auto;vertical-align:-0.012em"> are graphical illustrations.

The term "harmonic" alludes to <img class="inline-scan" src="../../scans/p0602/i006.png" alt="Original inline notation, page 577" width="361" height="74" style="width:4.332em;height:auto;vertical-align:-0.156em"> where a fundamental vibration with circular frequency <img class="inline-scan" src="../../scans/p0602/i007.png" alt="Original inline notation, page 577" width="54" height="39" style="width:0.648em;height:auto;vertical-align:0.012em"> corresponds to a tone of a certain pitch, and the first, second, third, etc., harmonics correspond to the sequence of harmonics of the fundamental, that is, to the octave plus fifth, double octave, etc.

In general, for the superposition of vibrations in which the circular frequencies have rational ratios, these circular frequencies can all be represented as integral multiples of a common fundamental frequency.

The superposition of two vibrations having incommensurable circular frequencies <img class="inline-scan" src="../scans/reflow-inline/p0602/i008-2.png" alt="Original inline notation, page 577" width="83" height="85" style="width:0.996em;height:auto;vertical-align:-0.300em"> and <img class="inline-scan" src="../scans/reflow-inline/p0602/i008-4.png" alt="Original inline notation, page 577" width="103" height="85" style="width:1.236em;height:auto;vertical-align:-0.300em"> however, represents a different phenomenon. Here the superposition of sinusoidal vibrations is no longer periodic. Without going into a detailed discussion, we remark that such functions have an "approximately periodic" character or, as we say, are *almost*

[![Original typesetting on page 577, passage 8](../../scans/p0602/b008.png)](../../scans/p0602/b008.png)

A final remark on the superposition of sinusoidal vibrations concerns the phenomenon of so-called *beats.* If we superpose two vibrations, each of unit amplitude but having different circular frequencies

[![Original typesetting on page 577, passage 9](../../scans/p0602/b009.png)](../../scans/p0602/b009.png)

<img class="inline-scan" src="../../scans/p0602/i009.png" alt="Original inline notation, page 577" width="22" height="31" style="width:0.300em;height:auto;vertical-align:0.314em"> In acoustics the term overtone is also used.

<a id="page-603"></a>

## Page 578

[Original page](../../scans/p0603.png)

[![Superposition of two sinusoidal vibrations, with both components and their sum.](../scans/reviewed/603-vibrations.png)](../scans/reviewed/603-vibrations.png)

**Figure 8.3** Combination of vibrations. (Proportions of the figure correspond to the assumption $\omega = 1$.)

<a id="page-604"></a>

## Page 579

[Original page](../../scans/p0604.png)

[![Four partial sums of sines, labeled I through IV.](../scans/reviewed/604-vibrations.png)](../scans/reviewed/604-vibrations.png)

**Figure 8.4** Combination of vibrations.

I: $\sin x$ $-\,(\sin 2x)/2$;

II: $\sin x$ $-\,(\sin 2x)/2$ $+\,(\sin 3x)/3$;

III: $\sin x$ $-\,(\sin 2x)/2$ $+\,(\sin 3x)/3$ $-\,(\sin 4x)/4$;

IV: $\sin x$ $-\,(\sin 2x)/2$ $+\,(\sin 3x)/3$ $-\,(\sin 4x)/4$ $+\,(\sin 5x)/5$ $-\,(\sin 6x)/6$ $+\,(\sin 7x)/7$.

<a id="page-605"></a>

## Page 580

[Original page](../../scans/p0605.png)

[![Curves for the four trigonometric polynomials.](../scans/reviewed/605-vibrations.png)](../scans/reviewed/605-vibrations.png)

**Figure 8.5** Combination of vibrations. The curves correspond to the trigonometrical polynomials obtained by taking 3, 5, 6, and 8 terms respectively of the series

<div class="equation-terms">$\displaystyle\frac{\sin x}{1}$ $\displaystyle +\,2\frac{\sin 2x}{2}$ $\displaystyle +\,\frac{\sin 3x}{3}$ $\displaystyle +\,\frac{\sin 5x}{5}$ $\displaystyle +\,2\frac{\sin 6x}{6}$ $\displaystyle +\,\frac{\sin 7x}{7}$ $\displaystyle +\,\frac{\sin 9x}{9}$ $\displaystyle +\,2\frac{\sin 10x}{10}$ $+\,\cdots.$</div>

<a id="page-606"></a>

## Page 581

[Original page](../../scans/p0606.png)

<img class="inline-scan" src="../scans/reflow-inline/p0606/i001-1.png" alt="Original printed text, page 581" width="83" height="78" style="width:0.967em;height:auto;vertical-align:-0.198em"> and <img class="inline-scan" src="../scans/reflow-inline/p0606/i001-3.png" alt="Original printed text, page 581" width="104" height="78" style="width:1.212em;height:auto;vertical-align:-0.198em"> and if for the sake of simplicity we take the same value of <img class="inline-scan" src="../scans/reflow-inline/p0606/i005-2.png" alt="Original printed text, page 581" width="38" height="70" style="width:0.443em;height:auto;vertical-align:-0.117em"> (see <img class="inline-scan" src="../scans/reflow-inline/p0606/i006-2.png" alt="Original inline notation, page 581" width="244" height="85" style="width:2.843em;height:auto;vertical-align:-0.268em"> for both (the generalization to arbitrary phase is left to the reader), then we are concerned with the function

[![Original typesetting on page 581, passage 1](../../scans/p0606/b001.png)](../../scans/p0606/b001.png)

By a well-known trigonometrical formula we have

[![Original typesetting on page 581, passage 2](../../scans/p0606/b002.png)](../../scans/p0606/b002.png)

This equation represents a phenomenon which we describe as follows:

we have a vibration with the circular frequency ½(ω₁ + ω₂) and the period <img class="inline-scan" src="../scans/reflow-inline/p0606/i007-2.png" alt="Original inline notation, page 581" width="489" height="87" style="width:5.697em;height:auto;vertical-align:-0.245em"> This vibration does not have a constant amplitude but a varying "amplitude" given by the expression

[![Figure 8.6](../scans/reflow-figures/0606-003-01.png)](../scans/reflow-figures/0606-003-01.png)

**Figure 8.6** Beats.

[![Original typesetting, page 581](../scans/reflow-bands/p0606/b004-0.png)](../scans/reflow-bands/p0606/b004-0.png)

which varies with a longer period <img class="inline-scan" src="../scans/reflow-bands/p0606/b004-1.png" alt="Printed notation, page 581" width="489" height="86" style="width:5.697em;height:auto;vertical-align:-0.248em"> This description is particularly useful when the two circular frequencies <img class="inline-scan" src="../scans/reflow-inline/p0606/i008-1.png" alt="Original inline notation, page 581" width="84" height="77" style="width:0.979em;height:auto;vertical-align:-0.198em"> and <img class="inline-scan" src="../scans/reflow-inline/p0606/i008-3.png" alt="Original inline notation, page 581" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.198em"> are

[![Original typesetting, page 581](../scans/reflow-bands/p0606/b005-0.png)](../scans/reflow-bands/p0606/b005-0.png)

period <img class="inline-scan" src="../scans/reflow-bands/p0606/b005-1.png" alt="Printed notation, page 581" width="472" height="87" style="width:5.499em;height:auto;vertical-align:-0.237em"> varies only slowly compared with the period of vibration, and this change of amplitude repeats itself periodically with

[![Original typesetting on page 581, passage 6](../../scans/p0606/b006.png)](../../scans/p0606/b006.png)

are called *beats.* Everyone is acquainted with this phenomenon in acoustics and electronics. In radio transmission the circular frequencies <img class="inline-scan" src="../scans/reflow-inline/p0606/i009-1.png" alt="Original inline notation, page 581" width="84" height="77" style="width:0.979em;height:auto;vertical-align:-0.163em"> and <img class="inline-scan" src="../scans/reflow-inline/p0606/i009-3.png" alt="Original inline notation, page 581" width="84" height="77" style="width:0.979em;height:auto;vertical-align:-0.163em"> are, as a rule, far above those which the <img class="inline-scan" src="../../scans/p0606/i010.png" alt="Original inline notation, page 581" width="108" height="44" style="width:1.258em;height:auto;vertical-align:-0.012em"> can detect,

[![Original typesetting on page 581, passage 7](../../scans/p0606/b007.png)](../../scans/p0606/b007.png)

beats then cause an audible tone, whereas the original vibrations remain imperceptible to the <img class="inline-scan" src="../../scans/p0606/i011.png" alt="Original inline notation, page 581" width="123" height="43" style="width:1.433em;height:auto;vertical-align:-0.012em">

An example of beats is illustrated graphically in Fig. <img class="inline-scan" src="../../scans/p0606/i012.png" alt="Original inline notation, page 581" width="121" height="63" style="width:1.410em;height:auto;vertical-align:-0.023em">

<a id="page-607"></a>

## Page 582

[Original page](../../scans/p0607.png)

### 8.3 Complex Notation {#chapter-08-s3}

<img class="inline-scan" src="../scans/reflow-bands/p0607/b001-0.png" alt="Printed notation, page 582" width="65" height="42" style="width:0.780em;height:auto;vertical-align:-0.016em"> <strong><em>General Remarks</em></strong>

Operation with trigonometric functions is often simplified by using complex numbers according to Euler's relation

[![Original typesetting on page 582, passage 2](../../scans/p0607/b002.png)](../../scans/p0607/b002.png)

(Compare Chapter <img class="inline-scan" src="../../scans/p0607/i001.png" alt="Original inline notation, page 582" width="364" height="84" style="width:4.368em;height:auto;vertical-align:-0.276em"> Accordingly, we can express sinusoidal vibrations in terms of the complex quantities <img class="inline-scan" src="../scans/reflow-bands/p0607/b003-0.png" alt="Printed notation, page 582" width="838" height="82" style="width:10.056em;height:auto;vertical-align:-0.221em"> <img class="inline-scan" src="../../scans/p0607/i002.png" alt="Original inline notation, page 582" width="329" height="64" style="width:3.948em;height:auto;vertical-align:-0.024em"> respectively, where <img class="inline-scan" src="../scans/reflow-inline/p0607/i003-1.png" alt="Original inline notation, page 582" width="186" height="74" style="width:2.232em;height:auto;vertical-align:-0.204em"> and <img class="inline-scan" src="../scans/reflow-inline/p0607/i003-3.png" alt="Original inline notation, page 582" width="99" height="74" style="width:1.188em;height:auto;vertical-align:-0.204em"> are amplitude, circular frequency, and phase displacement. Ultimately of course, real vibrations are obtained from the complex expression, simply by separating real and imaginary parts.

One of the conveniences of the complex notation is the fact that the derivatives with respect to the time <img class="inline-scan" src="../../scans/p0607/i004.png" alt="Original inline notation, page 582" width="42" height="39" style="width:0.504em;height:auto;vertical-align:0.012em"> are obtained by differentiating the complex exponential function as if <img class="inline-scan" src="../../scans/p0607/i005.png" alt="Original inline notation, page 582" width="24" height="58" style="width:0.288em;height:auto;vertical-align:-0.024em"> were a real constant; the formula

[![Original typesetting on page 582, passage 4](../../scans/p0607/b004.png)](../../scans/p0607/b004.png)

that follows from the formulas for the derivatives of the sine and cosine functions can be written in the concise form

[![Original typesetting, page 582](../scans/reflow-bands/p0607/b005-0.png)](../scans/reflow-bands/p0607/b005-0.png)

The integral <img class="inline-scan" src="../scans/reflow-bands/p0607/b005-1.png" alt="Printed notation, page 582" width="133" height="64" style="width:1.596em;height:auto;vertical-align:-0.040em"> complex-valued function <img class="inline-scan" src="../scans/reflow-bands/p0607/b005-2.png" alt="Printed notation, page 582" width="1018" height="90" style="width:12.216em;height:auto;vertical-align:-0.268em"> is naturally defined by

[![Original typesetting, page 582](../scans/reflow-bands/p0607/b006-0.png)](../scans/reflow-bands/p0607/b006-0.png)

Accordingly, for <img class="inline-scan" src="../scans/reflow-bands/p0607/b006-1.png" alt="Printed notation, page 582" width="211" height="75" style="width:2.532em;height:auto;vertical-align:-0.148em">

[![Original typesetting, page 582](../scans/reflow-bands/p0607/b006-2.png)](../scans/reflow-bands/p0607/b006-2.png)

<a id="page-608"></a>

## Page 583

[Original page](../../scans/p0608.png)

In particular, for any integer <img class="inline-scan" src="../../scans/p0608/i001.png" alt="Original inline notation, page 583" width="40" height="42" style="width:0.500em;height:auto;vertical-align:-0.038em"> we have

[![Original typesetting on page 583, passage 1](../../scans/p0608/b001.png)](../../scans/p0608/b001.png)

More generally, if we remember that <img class="inline-scan" src="../../scans/p0608/i002.png" alt="Original inline notation, page 583" width="732" height="78" style="width:9.149em;height:auto;vertical-align:-0.275em"> we have for any integers <img class="inline-scan" src="../scans/reflow-bands/p0608/b002-0.png" alt="Printed notation, page 583" width="161" height="56" style="width:2.007em;height:auto;vertical-align:-0.191em">

[![Original typesetting, page 583](../scans/reflow-bands/p0608/b002-1.png)](../scans/reflow-bands/p0608/b002-1.png)

These relations are merely concise expressions of the orthogonality relations between trigonometric functions (see <img class="inline-scan" src="../scans/p0608/i003.png" alt="Original inline notation, page 583" width="250" height="79" style="width:3.125em;height:auto;vertical-align:-0.238em">

<img class="inline-scan" src="../../scans/p0608/i004.png" alt="Original inline notation, page 583" width="122" height="61" style="width:1.479em;height:auto;vertical-align:0.012em"> *Application to Alternating Currents*

We insert an illustration of these ideas by an important example, denoting the independent variable, the time, by <img class="inline-scan" src="../../scans/p0608/i005.png" alt="Original inline notation, page 583" width="24" height="46" style="width:0.300em;height:auto;vertical-align:-0.025em"> instead of <img class="inline-scan" src="../../scans/p0608/i006.png" alt="Original inline notation, page 583" width="58" height="40" style="width:0.725em;height:auto;vertical-align:-0.038em">

We consider an electric circuit with resistance <img class="inline-scan" src="../../scans/p0608/i007.png" alt="Original inline notation, page 583" width="54" height="54" style="width:0.675em;height:auto;vertical-align:-0.038em"> and inductance <img class="inline-scan" src="../scans/p0608/i008.png" alt="Original inline notation, page 583" width="193" height="66" style="width:2.413em;height:auto;vertical-align:-0.175em"> which an external electromotive force (voltage) <img class="inline-scan" src="../../scans/p0608/i009.png" alt="Original inline notation, page 583" width="57" height="54" style="width:0.713em;height:auto;vertical-align:-0.025em"> is impressed. In direct current, the voltage <i>E</i> is constant, and the current <i>I</i> is given by Ohm's law, <img class="inline-scan" src="../../scans/p0608/i014.png" alt="Original inline notation, page 583" width="272" height="57" style="width:3.400em;height:auto;vertical-align:0.013em"> For an alternating current however, <img class="inline-scan" src="../../scans/p0608/i015.png" alt="Original inline notation, page 583" width="69" height="66" style="width:0.863em;height:auto;vertical-align:-0.163em"> and consequently <i>I</i>, is a function of the time <img class="inline-scan" src="../../scans/p0608/i017.png" alt="Original inline notation, page 583" width="40" height="59" style="width:0.500em;height:auto;vertical-align:-0.175em"> and *Ohm's law* takes the generalized form <img class="inline-scan" src="../../scans/p0608/i018.png" alt="Original inline notation, page 583" width="354" height="80" style="width:4.425em;height:auto;vertical-align:-0.288em">

[![Original typesetting on page 583, passage 3](../../scans/p0608/b003.png)](../../scans/p0608/b003.png)

We consider the external electromotive forces <img class="inline-scan" src="../../scans/p0608/i019.png" alt="Original inline notation, page 583" width="56" height="54" style="width:0.700em;height:auto;vertical-align:-0.025em"> which are sinusoidal with

[![Original typesetting on page 583, passage 4](../../scans/p0608/b004.png)](../../scans/p0608/b004.png)

possibilities formally in the complex form

[![Original typesetting on page 583, passage 5](../../scans/p0608/b005.png)](../../scans/p0608/b005.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0608/i020-2.png" alt="Original inline notation, page 583" width="27" height="56" style="width:0.337em;height:auto;vertical-align:-0.025em"> represents the amplitude. Often it is useful to admit *complex* values also for the *amplitude*

[![Original typesetting on page 583, passage 6](../../scans/p0608/b006.png)](../../scans/p0608/b006.png)

We may operate with this "complex voltage" <img class="inline-scan" src="../../scans/p0608/i021.png" alt="Original inline notation, page 583" width="58" height="54" style="width:0.725em;height:auto;vertical-align:0.013em"> and the corresponding complex current <i>I</i> as if <img class="inline-scan" src="../scans/reflow-inline/p0608/i023-2.png" alt="Original printed text, page 583" width="23" height="58" style="width:0.288em;height:auto;vertical-align:-0.038em"> were a real parameter. Then the significance of the complex relation between the complex quantities <i>E</i> and <i>I</i> is that the current corresponding to an electromotive force <img class="inline-scan" src="../../scans/p0608/i028.png" alt="Original inline notation, page 583" width="254" height="48" style="width:3.175em;height:auto;vertical-align:-0.025em"> is the real part of <i>I</i>, whereas the current corresponding to an electromotive force <img class="inline-scan" src="../../scans/p0608/i030.png" alt="Original inline notation, page 583" width="242" height="57" style="width:3.025em;height:auto;vertical-align:0.013em"> is the imaginary part of <img class="inline-scan" src="../../scans/p0608/i031.png" alt="Original inline notation, page 583" width="48" height="55" style="width:0.600em;height:auto;vertical-align:-0.025em"> The complex current is given by an expression of the form

[![Original typesetting on page 583, passage 7](../../scans/p0608/b007.png)](../../scans/p0608/b007.png)

<a id="page-609"></a>

## Page 584

[Original page](../../scans/p0609.png)

which is also sinusoidal with circular frequency <img class="inline-scan" src="../../scans/p0609/i001.png" alt="Original inline notation, page 584" width="68" height="39" style="width:0.850em;height:auto;vertical-align:-0.025em"> The derivative of <img class="inline-scan" src="../scans/reflow-inline/p0609/i002-1.png" alt="Original inline notation, page 584" width="37" height="58" style="width:0.462em;height:auto;vertical-align:-0.013em"> is then given formally by

[![Original typesetting on page 584, passage 1](../../scans/p0609/b001.png)](../../scans/p0609/b001.png)

Substituting these quantities in the *generalized* form of *Ohm's law* <img class="inline-scan" src="../../scans/p0609/i003.png" alt="Original inline notation, page 584" width="261" height="81" style="width:3.263em;height:auto;vertical-align:-0.288em"> and dividing by the factor <img class="inline-scan" src="../../scans/p0609/i004.png" alt="Original inline notation, page 584" width="143" height="72" style="width:1.788em;height:auto;vertical-align:-0.163em"> we obtain the equation

[![Original typesetting on page 584, passage 2](../../scans/p0609/b002.png)](../../scans/p0609/b002.png)

as well as

[![Original typesetting on page 584, passage 3](../../scans/p0609/b003.png)](../../scans/p0609/b003.png)

We may regard this last equation as *Ohm's law* for alternating currents in complex form if we call the quantity

[![Original typesetting on page 584, passage 4](../../scans/p0609/b004.png)](../../scans/p0609/b004.png)

the *complex resistance* of the circuit. Ohm's law is then the same as for direct current: the current is equal to the voltage divided by the resistance.

Writing the complex resistance <img class="inline-scan" src="../scans/reflow-bands/p0609/b005-0.png" alt="Printed notation, page 584" width="74" height="57" style="width:0.925em;height:auto;vertical-align:-0.029em"> with <img class="inline-scan" src="../scans/reflow-bands/p0609/b005-1.png" alt="Printed notation, page 584" width="285" height="73" style="width:3.563em;height:auto;vertical-align:-0.167em"> in the form

[![Original typesetting, page 584](../scans/reflow-bands/p0609/b005-2.png)](../scans/reflow-bands/p0609/b005-2.png)

where

[![Original typesetting, page 584](../scans/reflow-bands/p0609/b005-3.png)](../scans/reflow-bands/p0609/b005-3.png)

we obtain

[![Original typesetting on page 584, passage 6](../../scans/p0609/b006.png)](../../scans/p0609/b006.png)

According to this formula the current has the same period (and circular frequency) as the voltage; the amplitude <img class="inline-scan" src="../../scans/p0609/i005.png" alt="Original inline notation, page 584" width="36" height="33" style="width:0.450em;height:auto;vertical-align:0.013em"> of the current is related to the amplitude <img class="inline-scan" src="../scans/reflow-inline/p0609/i006-2.png" alt="Original inline notation, page 584" width="25" height="79" style="width:0.313em;height:auto;vertical-align:-0.288em"> of the electromotive force for real <img class="inline-scan" src="../scans/reflow-inline/p0609/i007-1.png" alt="Original inline notation, page 584" width="27" height="79" style="width:0.338em;height:auto;vertical-align:-0.288em"> by

[![Original typesetting on page 584, passage 7](../../scans/p0609/b007.png)](../../scans/p0609/b007.png)

and, in addition, there is a difference of phase between the current and the voltage. The current reaches its maximum, not at the same time as the voltage but at a time <img class="inline-scan" src="../../scans/p0609/i008.png" alt="Original inline notation, page 584" width="111" height="74" style="width:1.388em;height:auto;vertical-align:-0.188em"> later, and the same is, of course, true for the minimum. In electrical engineering the quantity <img class="inline-scan" src="../scans/reflow-bands/p0609/b008-0.png" alt="Printed notation, page 584" width="599" height="80" style="width:7.488em;height:auto;vertical-align:-0.068em"> is frequently called the <em>impedance</em> or <em>alternating current resistance</em> of the circuit for the circular frequency <img class="inline-scan" src="../../scans/p0609/i009.png" alt="Original inline notation, page 584" width="76" height="51" style="width:0.950em;height:auto;vertical-align:-0.163em"> the phase displacement, usually stated in degrees, is sometimes called the <img class="inline-scan" src="../../scans/p0609/i010.png" alt="Original inline notation, page 584" width="113" height="79" style="width:1.413em;height:auto;vertical-align:-0.275em">

If the amplitude <img class="inline-scan" src="../../scans/p0609/i011.png" alt="Original inline notation, page 584" width="27" height="31" style="width:0.338em;height:auto;vertical-align:0.013em"> is complex in the form

[![Original typesetting on page 584, passage 9](../../scans/p0609/b009.png)](../../scans/p0609/b009.png)

<a id="page-610"></a>

## Page 585

[Original page](../../scans/p0610.png)

then nothing essential is changed in the form of Ohm's law, except <img class="inline-scan" src="../scans/reflow-inline/p0610/i001-1.png" alt="Original inline notation, page 585" width="36" height="69" style="width:0.432em;height:auto;vertical-align:-0.168em"> is <img class="inline-scan" src="../scans/reflow-inline/p0610/i001-3.png" alt="Original inline notation, page 585" width="78" height="69" style="width:0.936em;height:auto;vertical-align:-0.168em"> additional phase shift and we have

[![Original typesetting on page 585, passage 1](../../scans/p0610/b001.png)](../../scans/p0610/b001.png)

<img class="inline-scan" src="../../scans/p0610/i002.png" alt="Original inline notation, page 585" width="56" height="42" style="width:0.665em;height:auto;vertical-align:0.000em"> ***Complex Notation for Trigonometrical Polynomials***

A compound vibration of the type

[![Original typesetting on page 585, passage 2](../../scans/p0610/b002.png)](../../scans/p0610/b002.png)

(for brevity we have taken <img class="inline-scan" src="../../scans/p0610/i003.png" alt="Original inline notation, page 585" width="248" height="83" style="width:2.976em;height:auto;vertical-align:-0.216em"> can be reduced to complex form by substituting

[![Original typesetting on page 585, passage 3](../../scans/p0610/b003.png)](../../scans/p0610/b003.png)

This expression then assumes the simpler form

[![Original typesetting on page 585, passage 4](../../scans/p0610/b004.png)](../../scans/p0610/b004.png)

where the complex numbers <img class="inline-scan" src="../../scans/p0610/i004.png" alt="Original inline notation, page 585" width="68" height="62" style="width:0.816em;height:auto;vertical-align:-0.288em"> are related to the real numbers <img class="inline-scan" src="../../scans/p0610/i005.png" alt="Original inline notation, page 585" width="86" height="58" style="width:1.032em;height:auto;vertical-align:-0.204em"> <img class="inline-scan" src="../../scans/p0610/i006.png" alt="Original inline notation, page 585" width="93" height="67" style="width:1.116em;height:auto;vertical-align:-0.264em"> and by by the equations

[![Original typesetting on page 585, passage 5](../../scans/p0610/b005.png)](../../scans/p0610/b005.png)

(The case'll <img class="inline-scan" src="../../scans/p0610/i007.png" alt="Original inline notation, page 585" width="135" height="60" style="width:1.620em;height:auto;vertical-align:0.000em"> is included.)

Conversely, we may regard any arbitrary expression of the form

[![Original typesetting on page 585, passage 6](../../scans/p0610/b006.png)](../../scans/p0610/b006.png)

as a function representing the superposition of vibrations written in complex form. The result of this" superposition is real if and only if

[![Original typesetting on page 585, passage 7](../../scans/p0610/b007.png)](../../scans/p0610/b007.png)

<a id="page-611"></a>

## Page 586

[Original page](../../scans/p0611.png)

[![Original typesetting on page 586, passage 1](../../scans/p0611/b001.png)](../../scans/p0611/b001.png)

As an application of the complex notation we prove the following identity:

[![Original typesetting, page 586](../scans/reflow-bands/p0611/b002-0.png)](../scans/reflow-bands/p0611/b002-0.png)

which is needed later on in this chapter. The formula makes sense only when <img class="inline-scan" src="../scans/reflow-inline/p0611/i001-2.png" alt="Original printed text, page 586" width="394" height="79" style="width:4.728em;height:auto;vertical-align:-0.204em"> that is, when <img class="inline-scan" src="../scans/reflow-inline/p0611/i002-2.png" alt="Original printed text, page 586" width="49" height="76" style="width:0.588em;height:auto;vertical-align:-0.156em"> does not have one of the values <img class="inline-scan" src="../scans/p0611/i005.png" alt="Original inline notation, page 586" width="708" height="74" style="width:8.496em;height:auto;vertical-align:-0.168em"> However, once the formula has been established for <img class="inline-scan" src="../scans/reflow-bands/p0611/b003-0.png" alt="Printed notation, page 586" width="393" height="79" style="width:4.716em;height:auto;vertical-align:-0.209em"> we conclude that the expression <img class="inline-scan" src="../scans/reflow-bands/p0611/b003-1.png" alt="Printed notation, page 586" width="827" height="84" style="width:9.924em;height:auto;vertical-align:-0.245em"> is a continuous function of <img class="inline-scan" src="../../scans/p0611/i006.png" alt="Original inline notation, page 586" width="40" height="39" style="width:0.480em;height:auto;vertical-align:-0.012em"> for all <img class="inline-scan" src="../../scans/p0611/i007.png" alt="Original inline notation, page 586" width="62" height="52" style="width:0.744em;height:auto;vertical-align:-0.168em"> if we define its value at the exceptional points as that of <img class="inline-scan" src="../../scans/p0611/i008.png" alt="Original inline notation, page 586" width="176" height="80" style="width:2.112em;height:auto;vertical-align:-0.216em"> that is, <img class="inline-scan" src="../../scans/p0611/i009.png" alt="Original inline notation, page 586" width="229" height="77" style="width:2.748em;height:auto;vertical-align:-0.216em">

For the proof we replace the cosine function by its exponential

[![Original typesetting on page 586, passage 4](../../scans/p0611/b004.png)](../../scans/p0611/b004.png)

On the right we have a geometric progression with the common ratio

[![Original typesetting on page 586, passage 5](../../scans/p0611/b005.png)](../../scans/p0611/b005.png)

<img class="inline-scan" src="../../scans/p0611/i010.png" alt="Original inline notation, page 586" width="762" height="74" style="width:9.144em;height:auto;vertical-align:-0.144em"> that is, if <img class="inline-scan" src="../../scans/p0611/i011.png" alt="Original inline notation, page 586" width="43" height="39" style="width:0.516em;height:auto;vertical-align:0.012em"> has one of the exceptional values <img class="inline-scan" src="../scans/reflow-bands/p0611/b006-0.png" alt="Printed notation, page 586" width="699" height="76" style="width:8.388em;height:auto;vertical-align:-0.160em"> For all other values <img class="inline-scan" src="../scans/reflow-bands/p0611/b006-1.png" alt="Printed notation, page 586" width="43" height="42" style="width:0.516em;height:auto;vertical-align:-0.016em"> the ordinary formula for the sum yields

[![Original typesetting on page 586, passage 7](../../scans/p0611/b007.png)](../../scans/p0611/b007.png)

On multiplying the numerator and denominator by <img class="inline-scan" src="../../scans/p0611/i012.png" alt="Original inline notation, page 586" width="176" height="69" style="width:2.112em;height:auto;vertical-align:-0.024em"> we obtain,

[![Original typesetting, page 586](../scans/reflow-bands/p0611/b008-0.png)](../scans/reflow-bands/p0611/b008-0.png)

independently of <img class="inline-scan" src="../scans/reflow-bands/p0611/b008-1.png" alt="Printed notation, page 586" width="42" height="43" style="width:0.497em;height:auto;vertical-align:-0.005em">

[![Original typesetting, page 586](../scans/reflow-bands/p0611/b008-2.png)](../scans/reflow-bands/p0611/b008-2.png)

since the integral of each term of the series vanishes.

<a id="page-612"></a>

## Page 587

[Original page](../../scans/p0612.png)

### 8.4 Fourier Series {#chapter-08-s4}

<img class="inline-scan" src="../scans/reflow-bands/p0612/b001-0.png" alt="Printed notation, page 587" width="63" height="44" style="width:0.764em;height:auto;vertical-align:-0.052em"> <em>Fourier Coefficients</em>

[![Original typesetting, page 587](../scans/reflow-bands/p0612/b001-1.png)](../scans/reflow-bands/p0612/b001-1.png)

of order <img class="inline-scan" src="../scans/reflow-bands/p0612/b001-2.png" alt="Printed notation, page 587" width="42" height="43" style="width:0.504em;height:auto;vertical-align:-0.040em"> depend on the <img class="inline-scan" src="../scans/reflow-bands/p0612/b001-3.png" alt="Printed notation, page 587" width="240" height="71" style="width:2.880em;height:auto;vertical-align:-0.112em"> coefficients <img class="inline-scan" src="../scans/reflow-bands/p0612/b001-4.png" alt="Printed notation, page 587" width="332" height="86" style="width:3.984em;height:auto;vertical-align:-0.292em"> It is remarkable that these *"Fourier coefficients"* can be expressed simply by the following

[![Original typesetting on page 587, passage 2](../../scans/p0612/b002.png)](../../scans/p0612/b002.png)

The proof follows if we multiply (16) by <img class="inline-scan" src="../scans/reflow-inline/p0612/i001-3.png" alt="Original inline notation, page 587" width="231" height="86" style="width:2.772em;height:auto;vertical-align:-0.288em"> or <img class="inline-scan" src="../scans/reflow-inline/p0612/i001-5.png" alt="Original inline notation, page 587" width="217" height="86" style="width:2.604em;height:auto;vertical-align:-0.288em"> and then integrate. The orthogonality relations (see <img class="inline-scan" src="../../scans/p0612/i002.png" alt="Original inline notation, page 587" width="241" height="82" style="width:2.892em;height:auto;vertical-align:-0.276em"> yield the expressions immediately, since only the terms with'll <img class="inline-scan" src="../../scans/p0612/i003.png" alt="Original inline notation, page 587" width="148" height="59" style="width:1.776em;height:auto;vertical-align:-0.264em"> make a nonvanishing contribution.

In the complex terminology

[![Original typesetting on page 587, passage 4](../../scans/p0612/b004.png)](../../scans/p0612/b004.png)

the corresponding expressions for the complex Fourier coefficients are

[![Original typesetting on page 587, passage 5](../../scans/p0612/b005.png)](../../scans/p0612/b005.png)

as is seen also on the basis of the complex orthogonality relations

[![Original typesetting on page 587, passage 6](../../scans/p0612/b006.png)](../../scans/p0612/b006.png)

Incidentally, the factor <img class="inline-scan" src="../../scans/p0612/i004.png" alt="Original inline notation, page 587" width="38" height="78" style="width:0.456em;height:auto;vertical-align:-0.168em"> in the notation for the constant term <img class="inline-scan" src="../../scans/p0612/i005.png" alt="Original inline notation, page 587" width="106" height="78" style="width:1.272em;height:auto;vertical-align:-0.180em"> of (16) serves merely to make the formula <img class="inline-scan" src="../../scans/p0612/i007.png" alt="Original inline notation, page 587" width="133" height="80" style="width:1.596em;height:auto;vertical-align:-0.216em"> valid for'll <img class="inline-scan" src="../../scans/p0612/i008.png" alt="Original inline notation, page 587" width="154" height="61" style="width:1.848em;height:auto;vertical-align:-0.012em">

Now we are led to the main theorem on Fourier series by the natural question of whether, by letting the degree <img class="inline-scan" src="../../scans/p0612/i009.png" alt="Original inline notation, page 587" width="40" height="42" style="width:0.480em;height:auto;vertical-align:-0.024em"> of the Fourier polynomial

<img class="inline-scan" src="../scans/reflow-bands/p0612/b007-0.png" alt="Printed notation, page 587" width="137" height="84" style="width:1.644em;height:auto;vertical-align:-0.257em"> tend to infinity, it becomes possible to represent <img class="inline-scan" src="../scans/reflow-bands/p0612/b007-1.png" alt="Printed notation, page 587" width="484" height="87" style="width:5.808em;height:auto;vertical-align:-0.293em"> which are periodic with the period <img class="inline-scan" src="../../scans/p0612/i010.png" alt="Original inline notation, page 587" width="90" height="61" style="width:1.080em;height:auto;vertical-align:0.000em"> but otherwise essentially arbitrary.

Our main result in the next articles will indeed be: *Any periodic* <i>function</i> <i>f</i>(<i>x</i>) *which is sectionally continuous and has sectionally continuous derivatives of first and second order can be represented by* <img class="inline-scan" src="../../scans/p0612/i012.png" alt="Original inline notation, page 587" width="80" height="46" style="width:0.970em;height:auto;vertical-align:0.012em"> *infinite "Fourier series"*

[![Original typesetting on page 587, passage 8](../../scans/p0612/b008.png)](../../scans/p0612/b008.png)

<a id="page-613"></a>

## Page 588

[Original page](../../scans/p0613.png)

[![Original typesetting on page 588, passage 1](../../scans/p0613/b001.png)](../../scans/p0613/b001.png)

or in complex notation

[![Original typesetting, page 588](../scans/reflow-bands/p0613/b002-0.png)](../scans/reflow-bands/p0613/b002-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0613/b002-1.png" alt="Printed notation, page 588" width="61" height="63" style="width:0.718em;height:auto;vertical-align:-0.039em"> <em>Basic Lemma</em>

We first recall the definition of a *piecewise* or *sectionally continuous* function in an interval, as a function which is continuous except for a finite number of jump discontinuities in the interval.

We further recall that the value of a periodic <img class="inline-scan" src="../../scans/p0613/i001.png" alt="Original inline notation, page 588" width="453" height="83" style="width:5.329em;height:auto;vertical-align:-0.271em"> is defined at a point of discontinuity as the mean of the limiting values from the two sides as agreed earlier <img class="inline-scan" src="../../scans/p0613/i002.png" alt="Original inline notation, page 588" width="578" height="84" style="width:6.800em;height:auto;vertical-align:-0.282em">

A function <img class="inline-scan" src="../../scans/p0613/i003.png" alt="Original inline notation, page 588" width="151" height="84" style="width:1.776em;height:auto;vertical-align:-0.259em"> is *sectionally continuous* and has sectionally continuous first and second derivatives, if we can divide the whole interval into a finite number of subintervals, such that <img class="inline-scan" src="../../scans/p0613/i004.png" alt="Original inline notation, page 588" width="264" height="87" style="width:3.106em;height:auto;vertical-align:-0.271em"> are continuous in each open subinterval and approach definite limits at the end points.

The key to the proof of the main theorem will be a simple fact.

<img class="inline-scan" src="../scans/reflow-bands/p0613/b003-0.png" alt="Printed notation, page 588" width="472" height="84" style="width:5.839em;height:auto;vertical-align:-0.290em"> <em>junction</em> <img class="inline-scan" src="../scans/reflow-bands/p0613/b003-1.png" alt="Printed notation, page 588" width="575" height="87" style="width:7.113em;height:auto;vertical-align:-0.314em"> <em>derivative</em> <img class="inline-scan" src="../scans/reflow-bands/p0613/b003-2.png" alt="Printed notation, page 588" width="298" height="85" style="width:3.687em;height:auto;vertical-align:-0.252em"> <em>sectionally</em>

[![Original typesetting, page 588](../scans/reflow-bands/p0613/b003-3.png)](../scans/reflow-bands/p0613/b003-3.png)

<img class="inline-scan" src="../scans/reflow-bands/p0613/b003-4.png" alt="Printed notation, page 588" width="232" height="48" style="width:2.729em;height:auto;vertical-align:-0.027em"> To prove this lemma we use integration by parts. Supposing that <img class="inline-scan" src="../scans/reflow-bands/p0613/b003-5.png" alt="Printed notation, page 588" width="301" height="67" style="width:3.541em;height:auto;vertical-align:-0.027em"> are continuous on <img class="inline-scan" src="../scans/reflow-bands/p0613/b003-6.png" alt="Printed notation, page 588" width="396" height="78" style="width:4.659em;height:auto;vertical-align:-0.180em"> we have

[![Original typesetting, page 588](../scans/reflow-bands/p0613/b003-7.png)](../scans/reflow-bands/p0613/b003-7.png)

<img class="inline-scan" src="../scans/p0613/i006.png" alt="Original inline notation, page 588" width="151" height="64" style="width:1.776em;height:auto;vertical-align:-0.024em"> increases, the right-hand side obviously tends to zero. If <img class="inline-scan" src="../../scans/p0613/i007.png" alt="Original inline notation, page 588" width="143" height="78" style="width:1.682em;height:auto;vertical-align:-0.188em"> or <img class="inline-scan" src="../scans/reflow-inline/p0613/i008-2.png" alt="Original inline notation, page 588" width="163" height="80" style="width:1.918em;height:auto;vertical-align:-0.200em"> have jump discontinuities <img class="inline-scan" src="../../scans/p0613/i009.png" alt="Original inline notation, page 588" width="36" height="71" style="width:0.424em;height:auto;vertical-align:-0.118em"> in the interval, then we subdivide it into parts by these points <img class="inline-scan" src="../../scans/p0613/i010.png" alt="Original inline notation, page 588" width="56" height="74" style="width:0.659em;height:auto;vertical-align:-0.141em"> apply our argument to the parts, and add the results.

Omitting the proof, we state that the lemma actually remains true without any assumption about existence of the derivative <img class="inline-scan" src="../../scans/p0613/i011.png" alt="Original inline notation, page 588" width="169" height="69" style="width:2.157em;height:auto;vertical-align:-0.153em"> merely using the sectional continuity of <img class="inline-scan" src="../../scans/p0613/i012.png" alt="Original inline notation, page 588" width="59" height="57" style="width:0.753em;height:auto;vertical-align:-0.026em"> The proof under these milder conditions relies on the fact that for <img class="inline-scan" src="../../scans/p0613/i013.png" alt="Original inline notation, page 588" width="188" height="79" style="width:2.400em;height:auto;vertical-align:-0.306em"> the function <img class="inline-scan" src="../../scans/p0613/i014.png" alt="Original inline notation, page 588" width="187" height="57" style="width:2.387em;height:auto;vertical-align:-0.013em"> is alternately positive and negative in successive intervals of length <img class="inline-scan" src="../../scans/p0613/i015.png" alt="Original inline notation, page 588" width="120" height="71" style="width:1.532em;height:auto;vertical-align:-0.166em"> For large values of <img class="inline-scan" src="../../scans/p0613/i016.png" alt="Original inline notation, page 588" width="34" height="53" style="width:0.434em;height:auto;vertical-align:0.051em"> the contributions to the integral from adjacent intervals almost cancel one another because of the continuity of <i>k</i>(<i>x</i>).

<a id="page-614"></a>

## Page 589

[Original page](../../scans/p0614.png)

[![Original typesetting on page 589, passage 1](../../scans/p0614/b001.png)](../../scans/p0614/b001.png)

As an application of the lemma we evaluate the integral

[![Original typesetting on page 589, passage 2](../../scans/p0614/b002.png)](../../scans/p0614/b002.png)

This improper integral is defined by the relation

[![Original typesetting on page 589, passage 3](../../scans/p0614/b003.png)](../../scans/p0614/b003.png)

The convergence of the improper integral <img class="inline-scan" src="../../scans/p0614/i001.png" alt="Original inline notation, page 589" width="50" height="72" style="width:0.594em;height:auto;vertical-align:-0.154em"> that is, the existence of the limit of <img class="inline-scan" src="../scans/reflow-inline/p0614/i002-2.png" alt="Original printed text, page 589" width="95" height="80" style="width:1.129em;height:auto;vertical-align:-0.238em"> for <img class="inline-scan" src="../scans/reflow-inline/p0614/i002-4.png" alt="Original printed text, page 589" width="285" height="80" style="width:3.386em;height:auto;vertical-align:-0.238em"> had been proved already on <img class="inline-scan" src="../scans/reflow-inline/p0614/i004-2.png" alt="Original printed text, page 589" width="239" height="84" style="width:2.840em;height:auto;vertical-align:-0.273em"> The convergence proof was based on integration by parts and may be

[![Original typesetting on page 589, passage 4](../../scans/p0614/b004.png)](../../scans/p0614/b004.png)

Since then <img class="inline-scan" src="../scans/reflow-inline/p0614/i005-2.png" alt="Original printed text, page 589" width="82" height="81" style="width:0.974em;height:auto;vertical-align:-0.226em"> and <img class="inline-scan" src="../scans/reflow-inline/p0614/i005-4.png" alt="Original printed text, page 589" width="98" height="81" style="width:1.164em;height:auto;vertical-align:-0.226em"> differ arbitrarily little if both <i>M</i> and <i>N</i> are

[![Original typesetting on page 589, passage 5](../../scans/p0614/b005.png)](../../scans/p0614/b005.png)

an estimate for the rate at which the <img class="inline-scan" src="../../scans/p0614/i008.png" alt="Original inline notation, page 589" width="97" height="78" style="width:1.152em;height:auto;vertical-align:-0.226em"> approach their limit <img class="inline-scan" src="../../scans/p0614/i009.png" alt="Original inline notation, page 589" width="57" height="58" style="width:0.677em;height:auto;vertical-align:-0.012em">

[![Original typesetting on page 589, passage 6](../../scans/p0614/b006.png)](../../scans/p0614/b006.png)

We can rewrite our expression <img class="inline-scan" src="../scans/reflow-inline/p0614/i012-1.png" alt="Original printed text, page 589" width="172" height="96" style="width:2.043em;height:auto;vertical-align:-0.416em"> in such a way that <i>I</i> appears as a limit of integrals over a fixed finite interval. Let <img class="inline-scan" src="../../scans/p0614/i014.png" alt="Original inline notation, page 589" width="51" height="63" style="width:0.606em;height:auto;vertical-align:-0.261em"> be an arbitrary positive number; for <img class="inline-scan" src="../../scans/p0614/i015.png" alt="Original inline notation, page 589" width="286" height="86" style="width:3.398em;height:auto;vertical-align:-0.261em"> the substitution <img class="inline-scan" src="../../scans/p0614/i016.png" alt="Original inline notation, page 589" width="666" height="76" style="width:7.913em;height:auto;vertical-align:-0.143em"> shows that

[![Original typesetting on page 589, passage 7](../../scans/p0614/b007.png)](../../scans/p0614/b007.png)

<a id="page-615"></a>

## Page 590

[Original page](../../scans/p0615.png)

Since <img class="inline-scan" src="../scans/reflow-inline/p0615/i001-2.png" alt="Original inline notation, page 590" width="284" height="86" style="width:3.514em;height:auto;vertical-align:-0.260em"> for <img class="inline-scan" src="../scans/reflow-inline/p0615/i001-4.png" alt="Original inline notation, page 590" width="241" height="86" style="width:2.982em;height:auto;vertical-align:-0.260em"> and fixed positive <img class="inline-scan" src="../scans/p0615/i002.png" alt="Original inline notation, page 590" width="71" height="63" style="width:0.878em;height:auto;vertical-align:-0.247em"> we clearly have

[![Original typesetting on page 590, passage 1](../../scans/p0615/b001.png)](../../scans/p0615/b001.png)

and more precisely from <img class="inline-scan" src="../scans/p0615/i003.png" alt="Original inline notation, page 590" width="174" height="79" style="width:2.148em;height:auto;vertical-align:-0.222em">

[![Original typesetting on page 590, passage 2](../../scans/p0615/b002.png)](../../scans/p0615/b002.png)

Thus for any positive <img class="inline-scan" src="../scans/p0615/i004.png" alt="Original inline notation, page 590" width="51" height="63" style="width:0.631em;height:auto;vertical-align:-0.285em"> the expressions

[![Original typesetting on page 590, passage 3](../../scans/p0615/b003.png)](../../scans/p0615/b003.png)

approach for <img class="inline-scan" src="../scans/p0615/i005.png" alt="Original inline notation, page 590" width="243" height="62" style="width:3.006em;height:auto;vertical-align:0.000em"> one and the same value <img class="inline-scan" src="../scans/p0615/i006.png" alt="Original inline notation, page 590" width="60" height="72" style="width:0.742em;height:auto;vertical-align:-0.161em"> moreover, the convergence is uniform in <img class="inline-scan" src="../scans/p0615/i007.png" alt="Original inline notation, page 590" width="52" height="63" style="width:0.643em;height:auto;vertical-align:-0.272em"> as long as we restrict <img class="inline-scan" src="../scans/p0615/i008.png" alt="Original inline notation, page 590" width="52" height="63" style="width:0.643em;height:auto;vertical-align:-0.272em"> to values above some fixed positive number <img class="inline-scan" src="../scans/p0615/i009.png" alt="Original inline notation, page 590" width="72" height="59" style="width:0.891em;height:auto;vertical-align:-0.025em"> Indeed, the difference between the integral and the limit <img class="inline-scan" src="../scans/reflow-bands/p0615/b004-0.png" alt="Printed notation, page 590" width="41" height="61" style="width:0.507em;height:auto;vertical-align:-0.030em"> is then less than <img class="inline-scan" src="../scans/reflow-bands/p0615/b004-1.png" alt="Printed notation, page 590" width="527" height="85" style="width:6.520em;height:auto;vertical-align:-0.252em">

We now apply our lemma of <img class="inline-scan" src="../scans/p0615/i010.png" alt="Original inline notation, page 590" width="213" height="82" style="width:2.635em;height:auto;vertical-align:-0.272em"> to the function

[![Original typesetting, page 590](../scans/reflow-bands/p0615/b005-0.png)](../scans/reflow-bands/p0615/b005-0.png)

If we define <img class="inline-scan" src="../scans/reflow-bands/p0615/b005-1.png" alt="Printed notation, page 590" width="328" height="81" style="width:4.058em;height:auto;vertical-align:-0.240em"> the function <img class="inline-scan" src="../scans/reflow-bands/p0615/b005-2.png" alt="Printed notation, page 590" width="143" height="81" style="width:1.769em;height:auto;vertical-align:-0.228em"> is continuous and has a continuous first derivative for <img class="inline-scan" src="../scans/reflow-bands/p0615/b005-3.png" alt="Printed notation, page 590" width="865" height="87" style="width:10.701em;height:auto;vertical-align:-0.314em"> Hence our lemma shows that

[![Original typesetting, page 590](../scans/reflow-bands/p0615/b006-0.png)](../scans/reflow-bands/p0615/b006-0.png)

tends to zero for <img class="inline-scan" src="../scans/reflow-bands/p0615/b006-1.png" alt="Printed notation, page 590" width="245" height="65" style="width:3.031em;height:auto;vertical-align:-0.004em"> as long as <img class="inline-scan" src="../scans/reflow-bands/p0615/b006-2.png" alt="Printed notation, page 590" width="445" height="84" style="width:5.505em;height:auto;vertical-align:-0.264em"> Moreover, by <img class="inline-scan" src="../scans/reflow-bands/p0615/b006-3.png" alt="Printed notation, page 590" width="134" height="79" style="width:1.658em;height:auto;vertical-align:-0.190em"> the

[![Original typesetting, page 590](../scans/reflow-bands/p0615/b006-4.png)](../scans/reflow-bands/p0615/b006-4.png)

bounded in the interval <img class="inline-scan" src="../scans/p0615/i014.png" alt="Original inline notation, page 590" width="400" height="73" style="width:4.948em;height:auto;vertical-align:-0.186em"> It follows from our previous result that for any <img class="inline-scan" src="../scans/reflow-bands/p0615/b007-0.png" alt="Printed notation, page 590" width="52" height="64" style="width:0.643em;height:auto;vertical-align:-0.277em"> in the interval <img class="inline-scan" src="../scans/reflow-bands/p0615/b007-1.png" alt="Printed notation, page 590" width="424" height="84" style="width:5.245em;height:auto;vertical-align:-0.265em">

[![Original typesetting, page 590](../scans/reflow-bands/p0615/b007-2.png)](../scans/reflow-bands/p0615/b007-2.png)

and also that the convergence is uniform in <i>p</i> for <img class="inline-scan" src="../scans/reflow-inline/p0615/i015-3.png" alt="Original inline notation, page 590" width="412" height="84" style="width:5.097em;height:auto;vertical-align:-0.272em"> where <i>P</i> is a fixed positive number.

Now for <img class="inline-scan" src="../scans/reflow-bands/p0615/b008-0.png" alt="Printed notation, page 590" width="826" height="87" style="width:10.219em;height:auto;vertical-align:-0.277em"> (where <img class="inline-scan" src="../scans/reflow-bands/p0615/b008-1.png" alt="Printed notation, page 590" width="41" height="43" style="width:0.507em;height:auto;vertical-align:-0.005em"> is an integer) we have evaluated this integral <img class="inline-scan" src="../scans/reflow-inline/p0615/i016-1.png" alt="Original inline notation, page 590" width="123" height="83" style="width:1.522em;height:auto;vertical-align:-0.272em"> formula <img class="inline-scan" src="../scans/reflow-inline/p0615/i016-3.png" alt="Original inline notation, page 590" width="405" height="83" style="width:5.010em;height:auto;vertical-align:-0.272em"> and found that it has the value <img class="inline-scan" src="../scans/reflow-inline/p0615/i017-2.png" alt="Original inline notation, page 590" width="116" height="82" style="width:1.435em;height:auto;vertical-align:-0.223em"> independently of <i>n</i>. Letting <img class="inline-scan" src="../scans/reflow-inline/p0615/i018-3.png" alt="Original inline notation, page 590" width="38" height="85" style="width:0.470em;height:auto;vertical-align:-0.260em"> tend to infinity through values of the form <img class="inline-scan" src="../scans/reflow-bands/p0615/b009-0.png" alt="Printed notation, page 590" width="392" height="81" style="width:4.849em;height:auto;vertical-align:-0.202em"> we find then for <img class="inline-scan" src="../scans/reflow-bands/p0615/b009-1.png" alt="Printed notation, page 590" width="40" height="61" style="width:0.495em;height:auto;vertical-align:-0.004em"> the value <img class="inline-scan" src="../scans/reflow-bands/p0615/b009-2.png" alt="Printed notation, page 590" width="145" height="85" style="width:1.794em;height:auto;vertical-align:-0.214em">

[![Original typesetting, page 590](../scans/reflow-bands/p0615/b009-3.png)](../scans/reflow-bands/p0615/b009-3.png)

<a id="page-616"></a>

## Page 591

[Original page](../../scans/p0616.png)

We have proved moreover that

[![Original typesetting on page 591, passage 1](../../scans/p0616/b001.png)](../../scans/p0616/b001.png)

where for a fixed positive <img class="inline-scan" src="../../scans/p0616/i001.png" alt="Original inline notation, page 591" width="55" height="59" style="width:0.673em;height:auto;vertical-align:0.012em"> the convergence is uniform for <img class="inline-scan" src="../../scans/p0616/i002.png" alt="Original inline notation, page 591" width="240" height="82" style="width:2.939em;height:auto;vertical-align:-0.306em"> and that

[![Original typesetting on page 591, passage 2](../../scans/p0616/b002.png)](../../scans/p0616/b002.png)

where the convergence is uniform for <img class="inline-scan" src="../../scans/p0616/i003.png" alt="Original inline notation, page 591" width="414" height="82" style="width:5.069em;height:auto;vertical-align:-0.269em">

<img class="inline-scan" src="../../scans/p0616/i004.png" alt="Original inline notation, page 591" width="59" height="61" style="width:0.722em;height:auto;vertical-align:0.000em"> *Fourier Expansion for the Function* <img class="inline-scan" src="../../scans/p0616/i005.png" alt="Original inline notation, page 591" width="311" height="84" style="width:3.808em;height:auto;vertical-align:-0.233em">

[![Figure 8.7](../scans/reflow-figures/0616-003-01.png)](../scans/reflow-figures/0616-003-01.png)

**Figure 8.7** The function φ(*x*).

Our last result leads directly to the Fourier expansion of two related sectionally linear periodic functions φ(*x*), χ(*x*) defined in the interval −π < *x* < π by

φ(*x*) = *x*

and

(22) <math><mrow><mi>χ</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><mo>{</mo><mtable><mtr><mtd><mi>π</mi><mo>−</mo><mi>x</mi></mtd><mtd><mtext>for </mtext><mi>x</mi><mo>&gt;</mo><mn>0</mn></mtd></mtr><mtr><mtd><mn>0</mn></mtd><mtd><mtext>for </mtext><mi>x</mi><mo>=</mo><mn>0</mn></mtd></mtr><mtr><mtd><mo>−</mo><mi>π</mi><mo>−</mo><mi>x</mi></mtd><mtd><mtext>for </mtext><mi>x</mi><mo>&lt;</mo><mn>0</mn></mtd></mtr></mtable></mrow></math> (See Figs. <img class="inline-scan" src="../scans/reflow-inline/p0616/i006-2.png" alt="Original printed text, page 591" width="99" height="83" style="width:1.212em;height:auto;vertical-align:-0.233em"> and <img class="inline-scan" src="../scans/reflow-inline/p0616/i006-4.png" alt="Original printed text, page 591" width="147" height="83" style="width:1.800em;height:auto;vertical-align:-0.233em">

The first function <img class="inline-scan" src="../../scans/p0616/i007.png" alt="Original inline notation, page 591" width="67" height="84" style="width:0.820em;height:auto;vertical-align:-0.208em"> periodically extended outside the interval <img class="inline-scan" src="../scans/reflow-bands/p0616/b004-0.png" alt="Printed notation, page 591" width="589" height="69" style="width:7.212em;height:auto;vertical-align:-0.152em"> has jump discontinuities at the end points, whereas

[![Original typesetting, page 591](../scans/reflow-bands/p0616/b004-1.png)](../scans/reflow-bands/p0616/b004-1.png)

periodically extended are related to each other by

[![Original typesetting on page 591, passage 5](../../scans/p0616/b005.png)](../../scans/p0616/b005.png)

<a id="page-617"></a>

## Page 592

[Original page](../../scans/p0617.png)

The Fourier expansion for <img class="inline-scan" src="../scans/reflow-bands/p0617/b001-0.png" alt="Printed notation, page 592" width="141" height="85" style="width:1.743em;height:auto;vertical-align:-0.277em"> follows immediately for <img class="inline-scan" src="../scans/reflow-bands/p0617/b001-1.png" alt="Printed notation, page 592" width="387" height="79" style="width:4.785em;height:auto;vertical-align:-0.265em">

[![Original typesetting, page 592](../scans/reflow-bands/p0617/b001-2.png)](../scans/reflow-bands/p0617/b001-2.png)

The same holds then also for <img class="inline-scan" src="../../scans/p0617/i001.png" alt="Original inline notation, page 592" width="474" height="73" style="width:5.856em;height:auto;vertical-align:-0.185em"> since both sides are odd functions of <img class="inline-scan" src="../../scans/p0617/i002.png" alt="Original inline notation, page 592" width="60" height="42" style="width:0.742em;height:auto;vertical-align:0.012em"> The series is uniformly convergent for <img class="inline-scan" src="../../scans/p0617/i003.png" alt="Original inline notation, page 592" width="441" height="76" style="width:5.456em;height:auto;vertical-align:-0.235em"> with any arbitrarily small, positive value of ε. At *x* = 0 all terms of the series are zero, hence also the sum, in agreement with the definition of

[![Figure 8.8](../scans/reflow-figures/0617-002-01.png)](../scans/reflow-figures/0617-002-01.png)

**Figure 8.8** The function χ(*x*).

[![Original typesetting on page 592, passage 3](../../scans/p0617/b003.png)](../../scans/p0617/b003.png)

That the coefficients of the expansion are indeed the Fourier coefficients defined by formula <img class="inline-scan" src="../../scans/p0617/i004.png" alt="Original inline notation, page 592" width="427" height="84" style="width:5.282em;height:auto;vertical-align:-0.285em"> is confirmed easily.

The Fourier expansion for <img class="inline-scan" src="../../scans/p0617/i005.png" alt="Original inline notation, page 592" width="144" height="83" style="width:1.781em;height:auto;vertical-align:-0.235em"> is now obtained directly from

[![Original typesetting on page 592, passage 4](../../scans/p0617/b004.png)](../../scans/p0617/b004.png)

Here the convergence is uniform as soon as the point <img class="inline-scan" src="../../scans/p0617/i006.png" alt="Original inline notation, page 592" width="41" height="39" style="width:0.507em;height:auto;vertical-align:0.025em"> is bounded away

[![Original typesetting on page 592, passage 5](../../scans/p0617/b005.png)](../../scans/p0617/b005.png)

For <img class="inline-scan" src="../scans/reflow-inline/p0617/i007-2.png" alt="Original inline notation, page 592" width="283" height="84" style="width:3.501em;height:auto;vertical-align:-0.223em"> we obtain again Leibnitz' series

[![Original typesetting on page 592, passage 6](../../scans/p0617/b006.png)](../../scans/p0617/b006.png)

It should be mentioned that the two series for <img class="inline-scan" src="../scans/reflow-inline/p0617/i008-1.png" alt="Original inline notation, page 592" width="43" height="84" style="width:0.532em;height:auto;vertical-align:-0.223em"> and <img class="inline-scan" src="../scans/reflow-inline/p0617/i008-3.png" alt="Original inline notation, page 592" width="48" height="84" style="width:0.594em;height:auto;vertical-align:-0.223em"> do not converge absolutely; indeed the absolute values for <img class="inline-scan" src="../../scans/p0617/i009.png" alt="Original inline notation, page 592" width="297" height="84" style="width:3.674em;height:auto;vertical-align:-0.223em"> form the

<a id="page-618"></a>

## Page 593

[Original page](../../scans/p0618.png)

[![Original typesetting on page 593, passage 1](../../scans/p0618/b001.png)](../../scans/p0618/b001.png)

Formula <img class="inline-scan" src="../scans/reflow-inline/p0618/i001-2.png" alt="Original inline notation, page 593" width="173" height="81" style="width:2.016em;height:auto;vertical-align:-0.233em"> is remarkable as an example of an infinite series of continuous functions which converges for all <img class="inline-scan" src="../../scans/p0618/i002.png" alt="Original inline notation, page 593" width="41" height="38" style="width:0.478em;height:auto;vertical-align:0.023em"> but has as sum a discontinuous function, namely, the piecewise linear function <img class="inline-scan" src="../scans/reflow-inline/p0618/i003-1.png" alt="Original inline notation, page 593" width="162" height="89" style="width:1.888em;height:auto;vertical-align:-0.221em"> Each partial sum of the series is continuous, since the sum of any finite number of continuous functions must again be continuous. Because a uniformly convergent infinite series of <img class="inline-scan" src="../scans/p0618/i004.png" alt="Original inline notation, page 593" width="387" height="62" style="width:4.509em;height:auto;vertical-align:-0.023em"> functions has <img class="inline-scan" src="../../scans/p0618/i005.png" alt="Original inline notation, page 593" width="40" height="53" style="width:0.466em;height:auto;vertical-align:-0.012em"> continuous sum, the Fourier series cannot converge uniformly in a neighborhood of a point <img class="inline-scan" src="../../scans/p0618/i006.png" alt="Original inline notation, page 593" width="43" height="38" style="width:0.501em;height:auto;vertical-align:0.012em"> at which <img class="inline-scan" src="../../scans/p0618/i007.png" alt="Original inline notation, page 593" width="48" height="84" style="width:0.559em;height:auto;vertical-align:-0.245em"> is discontinuous, that is, for <img class="inline-scan" src="../scans/reflow-bands/p0618/b002-0.png" alt="Printed notation, page 593" width="731" height="76" style="width:8.517em;height:auto;vertical-align:-0.190em"> Figure <img class="inline-scan" src="../scans/reflow-bands/p0618/b002-1.png" alt="Printed notation, page 593" width="377" height="86" style="width:4.392em;height:auto;vertical-align:-0.295em"> illustrates how the successive partial sums which are trigonometric polynomials and continuous functions approximate the sectionally linear function <img class="inline-scan" src="../scans/reflow-inline/p0618/i008-1.png" alt="Original inline notation, page 593" width="181" height="87" style="width:2.109em;height:auto;vertical-align:-0.245em"> uniformly in an interval of continuity, but that near the end point the functions change more and more rapidly.

<img class="inline-scan" src="../../scans/p0618/i009.png" alt="Original inline notation, page 593" width="56" height="41" style="width:0.679em;height:auto;vertical-align:-0.024em"> ***The Main Theorem on Fourier Expansion***

[![Original typesetting on page 593, passage 3](../../scans/p0618/b003.png)](../../scans/p0618/b003.png)

*The Fourier Coefficients.* After the preceding preparations, the possibility of expanding a large class of functions can be easily ascertained. The form of such an expansion for a function <img class="inline-scan" src="../../scans/p0618/i010.png" alt="Original inline notation, page 593" width="152" height="84" style="width:1.771em;height:auto;vertical-align:-0.256em"> with the

[![Original typesetting on page 593, passage 4](../../scans/p0618/b004.png)](../../scans/p0618/b004.png)

or in complex notation

[![Original typesetting on page 593, passage 5](../../scans/p0618/b005.png)](../../scans/p0618/b005.png)

We first assume that we have uniformly convergent expansions <img class="inline-scan" src="../scans/reflow-inline/p0618/i011-1.png" alt="Original inline notation, page 593" width="175" height="79" style="width:2.039em;height:auto;vertical-align:-0.210em"> or <img class="inline-scan" src="../../scans/p0618/i012.png" alt="Original inline notation, page 593" width="176" height="81" style="width:2.050em;height:auto;vertical-align:-0.245em"> for the <img class="inline-scan" src="../scans/p0618/i013.png" alt="Original inline notation, page 593" width="488" height="84" style="width:5.685em;height:auto;vertical-align:-0.268em"> We can then determine the coefficients <img class="inline-scan" src="../scans/reflow-inline/p0618/i014-1.png" alt="Original inline notation, page 593" width="209" height="84" style="width:2.435em;height:auto;vertical-align:-0.268em"> respectively, <img class="inline-scan" src="../scans/reflow-inline/p0618/i014-3.png" alt="Original inline notation, page 593" width="66" height="84" style="width:0.769em;height:auto;vertical-align:-0.268em"> in these expansions by multiplying by <img class="inline-scan" src="../../scans/p0618/i015.png" alt="Original inline notation, page 593" width="257" height="61" style="width:2.994em;height:auto;vertical-align:-0.210em"> <img class="inline-scan" src="../scans/reflow-bands/p0618/b006-0.png" alt="Printed notation, page 593" width="233" height="83" style="width:2.715em;height:auto;vertical-align:-0.261em"> respectively by <img class="inline-scan" src="../scans/reflow-bands/p0618/b006-1.png" alt="Printed notation, page 593" width="182" height="81" style="width:2.120em;height:auto;vertical-align:-0.180em"> and integrating from <img class="inline-scan" src="../scans/reflow-bands/p0618/b006-2.png" alt="Printed notation, page 593" width="326" height="68" style="width:3.798em;height:auto;vertical-align:-0.180em"> using the orthogonality relations (see <img class="inline-scan" src="../scans/reflow-inline/p0618/i016-1.png" alt="Original inline notation, page 593" width="262" height="93" style="width:3.053em;height:auto;vertical-align:-0.256em"> and 583)

[![Original typesetting on page 593, passage 7](../../scans/p0618/b007.png)](../../scans/p0618/b007.png)

<a id="page-619"></a>

## Page 594

[Original page](../../scans/p0619.png)

Writing <i>t</i> for the variable of integration, we at once obtain the formulas

[![Original typesetting on page 594, passage 1](../../scans/p0619/b001.png)](../../scans/p0619/b001.png)

Thus, if <img class="inline-scan" src="../scans/p0619/i002.png" alt="Original inline notation, page 594" width="155" height="85" style="width:1.860em;height:auto;vertical-align:-0.300em"> can be expanded at all into a uniformly convergent series <img class="inline-scan" src="../scans/reflow-inline/p0619/i003-2.png" alt="Original inline notation, page 594" width="175" height="79" style="width:2.100em;height:auto;vertical-align:-0.228em"> or <img class="inline-scan" src="../scans/reflow-inline/p0619/i003-4.png" alt="Original inline notation, page 594" width="194" height="79" style="width:2.328em;height:auto;vertical-align:-0.228em"> then the coefficients can only have the values determined by the formulas <img class="inline-scan" src="../scans/reflow-inline/p0619/i004-1.png" alt="Original inline notation, page 594" width="174" height="81" style="width:2.088em;height:auto;vertical-align:-0.228em"> and <img class="inline-scan" src="../scans/reflow-inline/p0619/i004-3.png" alt="Original inline notation, page 594" width="193" height="81" style="width:2.316em;height:auto;vertical-align:-0.228em"> But even without a justification for this very tentative procedure, these formulas <img class="inline-scan" src="../scans/reflow-inline/p0619/i005-1.png" alt="Original inline notation, page 594" width="175" height="79" style="width:2.100em;height:auto;vertical-align:-0.204em"> or <img class="inline-scan" src="../scans/reflow-inline/p0619/i005-3.png" alt="Original inline notation, page 594" width="174" height="79" style="width:2.088em;height:auto;vertical-align:-0.204em"> define sequences of numbers <img class="inline-scan" src="../scans/reflow-inline/p0619/i006-1.png" alt="Original inline notation, page 594" width="212" height="79" style="width:2.544em;height:auto;vertical-align:-0.216em"> and <img class="inline-scan" src="../scans/reflow-inline/p0619/i006-3.png" alt="Original inline notation, page 594" width="68" height="79" style="width:0.816em;height:auto;vertical-align:-0.216em"> called the *Fourier coefficients* for every function <img class="inline-scan" src="../scans/p0619/i007.png" alt="Original inline notation, page 594" width="154" height="84" style="width:1.848em;height:auto;vertical-align:-0.288em"> which is continuous or piecewise continuous in the interval <img class="inline-scan" src="../scans/p0619/i008.png" alt="Original inline notation, page 594" width="483" height="73" style="width:5.796em;height:auto;vertical-align:-0.192em">

For a given <img class="inline-scan" src="../scans/p0619/i009.png" alt="Original inline notation, page 594" width="476" height="85" style="width:5.712em;height:auto;vertical-align:-0.288em"> we form with the coefficients thus defined by <img class="inline-scan" src="../scans/reflow-inline/p0619/i010-2.png" alt="Original inline notation, page 594" width="257" height="84" style="width:3.244em;height:auto;vertical-align:-0.290em"> the *Fourier partial sums*

[![Original typesetting on page 594, passage 2](../../scans/p0619/b002.png)](../../scans/p0619/b002.png)

Our task is to prove that these Fourier sums actually converge for <img class="inline-scan" src="../../scans/p0619/i011.png" alt="Original inline notation, page 594" width="246" height="43" style="width:2.952em;height:auto;vertical-align:-0.012em"> and that the limit is the <img class="inline-scan" src="../../scans/p0619/i012.png" alt="Original inline notation, page 594" width="475" height="84" style="width:5.700em;height:auto;vertical-align:-0.264em">

We now state the

[![Original typesetting on page 594, passage 3](../../scans/p0619/b003.png)](../../scans/p0619/b003.png)

*formed with the Fourier coefficients* <img class="inline-scan" src="../../scans/p0619/i013.png" alt="Original inline notation, page 594" width="473" height="79" style="width:5.975em;height:auto;vertical-align:-0.240em"> *converges to the value* <i>f</i>(<i>x</i>) <i>for</i> *any sectionally continuous function* <img class="inline-scan" src="../../scans/p0619/i015.png" alt="Original inline notation, page 594" width="154" height="84" style="width:1.945em;height:auto;vertical-align:-0.265em"> *of period* <img class="inline-scan" src="../../scans/p0619/i016.png" alt="Original inline notation, page 594" width="110" height="73" style="width:1.389em;height:auto;vertical-align:-0.152em"> *which has* *sectionally continuous derivatives of first and second order.* <img class="inline-scan" src="../../scans/p0619/i017.png" alt="Original inline notation, page 594" width="24" height="38" style="width:0.303em;height:auto;vertical-align:0.303em"> *Here the*

[![Original typesetting on page 594, passage 4](../../scans/p0619/b004.png)](../../scans/p0619/b004.png)

<img class="inline-scan" src="../../scans/p0619/i018.png" alt="Original inline notation, page 594" width="20" height="30" style="width:0.279em;height:auto;vertical-align:0.279em"> We mention again that this theorem can be proved for much more general classes of functions (see, for example, Section <img class="inline-scan" src="../../scans/p0619/i019.png" alt="Original inline notation, page 594" width="125" height="62" style="width:1.744em;height:auto;vertical-align:-0.153em"> The result formulated here, however, amply suffices for most applications.

[![Original typesetting on page 594, passage 5](../../scans/p0619/b005.png)](../../scans/p0619/b005.png)

<a id="page-620"></a>

## Page 595

[Original page](../../scans/p0620.png)

[![Original typesetting on page 595, passage 1](../../scans/p0620/b001.png)](../../scans/p0620/b001.png)

the integral expressions <img class="inline-scan" src="../../scans/p0620/i001.png" alt="Original inline notation, page 595" width="174" height="79" style="width:2.131em;height:auto;vertical-align:-0.220em"> for the coefficients and then interchange the order of integration and summation; we obtain

[![Original typesetting on page 595, passage 2](../../scans/p0620/b002.png)](../../scans/p0620/b002.png)

or, using the addition theorem for the cosine,

[![Original typesetting on page 595, passage 3](../../scans/p0620/b003.png)](../../scans/p0620/b003.png)

By the summation formula (14) of <img class="inline-scan" src="../scans/reflow-inline/p0620/i002-3.png" alt="Original inline notation, page 595" width="215" height="84" style="width:2.633em;height:auto;vertical-align:-0.282em"> therefore,

[![Original typesetting on page 595, passage 4](../../scans/p0620/b004.png)](../../scans/p0620/b004.png)

shift the interval of integration by the quantity <i>x</i> (see <img class="inline-scan" src="../scans/reflow-inline/p0620/i003-3.png" alt="Original inline notation, page 595" width="259" height="85" style="width:3.171em;height:auto;vertical-align:-0.294em"> we obtain

[![Original typesetting on page 595, passage 5](../../scans/p0620/b005.png)](../../scans/p0620/b005.png)

where <i>x</i> is, of course, fixed.

We now prove that <img class="inline-scan" src="../../scans/p0620/i005.png" alt="Original inline notation, page 595" width="178" height="79" style="width:2.174em;height:auto;vertical-align:-0.232em"> tends for <img class="inline-scan" src="../scans/reflow-inline/p0620/i006-1.png" alt="Original inline notation, page 595" width="244" height="85" style="width:2.980em;height:auto;vertical-align:-0.281em"> to <i>f</i>(<i>x</i>); or

[![Original typesetting on page 595, passage 6](../../scans/p0620/b006.png)](../../scans/p0620/b006.png)

then by the substitutions given in <img class="inline-scan" src="../../scans/p0620/i007.png" alt="Original inline notation, page 595" width="517" height="75" style="width:7.299em;height:auto;vertical-align:-0.282em">

<a id="page-621"></a>

## Page 596

[Original page](../../scans/p0621.png)

If we can show now that the functions <img class="inline-scan" src="../scans/reflow-bands/p0621/b001-0.png" alt="Printed notation, page 596" width="1124" height="88" style="width:13.488em;height:auto;vertical-align:-0.269em"> and <img class="inline-scan" src="../scans/reflow-bands/p0621/b001-1.png" alt="Printed notation, page 596" width="1123" height="88" style="width:13.476em;height:auto;vertical-align:-0.292em"> of the variable <img class="inline-scan" src="../scans/reflow-bands/p0621/b001-2.png" alt="Printed notation, page 596" width="27" height="52" style="width:0.324em;height:auto;vertical-align:-0.016em"> are sectionally continuous together with their first derivatives in the intervals <img class="inline-scan" src="../scans/p0621/i001.png" alt="Original inline notation, page 596" width="360" height="73" style="width:4.320em;height:auto;vertical-align:-0.180em"> and <img class="inline-scan" src="../scans/reflow-inline/p0621/i002-2.png" alt="Original inline notation, page 596" width="443" height="76" style="width:5.316em;height:auto;vertical-align:-0.192em"> respectively, then by our basic lemma <img class="inline-scan" src="../scans/reflow-inline/p0621/i003-1.png" alt="Original inline notation, page 596" width="275" height="85" style="width:3.300em;height:auto;vertical-align:-0.288em"> both integrals on the right-hand side tend to zero for <img class="inline-scan" src="../scans/p0621/i004.png" alt="Original inline notation, page 596" width="246" height="44" style="width:2.952em;height:auto;vertical-align:-0.012em"> and formula

[![Original typesetting on page 596, passage 2](../../scans/p0621/b002.png)](../../scans/p0621/b002.png)

Thus the main theorem is proved if we can show that for a fixed <i>x</i> the function of <img class="inline-scan" src="../../scans/p0621/i006.png" alt="Original inline notation, page 596" width="26" height="52" style="width:0.312em;height:auto;vertical-align:-0.036em"> defined by

[![Original typesetting on page 596, passage 3](../../scans/p0621/b003.png)](../../scans/p0621/b003.png)

is sectionally continuous and has a sectionally continuous first derivative, provided <img class="inline-scan" src="../../scans/p0621/i007.png" alt="Original inline notation, page 596" width="268" height="88" style="width:3.216em;height:auto;vertical-align:-0.276em"> are sectionally continuous.

To ascertain that these conditions are satisfied for the quotient <img class="inline-scan" src="../../scans/p0621/i008.png" alt="Original inline notation, page 596" width="132" height="84" style="width:1.584em;height:auto;vertical-align:-0.216em"> we first observe that the denominator vanishes only for <img class="inline-scan" src="../../scans/p0621/i009.png" alt="Original inline notation, page 596" width="211" height="73" style="width:2.532em;height:auto;vertical-align:-0.144em"> and that therefore <img class="inline-scan" src="../scans/reflow-inline/p0621/i010-2.png" alt="Original inline notation, page 596" width="47" height="86" style="width:0.564em;height:auto;vertical-align:-0.264em"> and its first derivative are sectionally continuous except possibly near <img class="inline-scan" src="../../scans/p0621/i011.png" alt="Original inline notation, page 596" width="210" height="61" style="width:2.520em;height:auto;vertical-align:-0.024em"> Only at the singular point <img class="inline-scan" src="../../scans/p0621/i012.png" alt="Original inline notation, page 596" width="193" height="62" style="width:2.316em;height:auto;vertical-align:0.000em"> could a loss of differentiability occur. All we have to do, therefore, is to show that <img class="inline-scan" src="../../scans/p0621/i013.png" alt="Original inline notation, page 596" width="136" height="85" style="width:1.632em;height:auto;vertical-align:-0.252em"> and its derivative <img class="inline-scan" src="../../scans/p0621/i014.png" alt="Original inline notation, page 596" width="159" height="83" style="width:1.908em;height:auto;vertical-align:-0.252em"> approach limits if <img class="inline-scan" src="../../scans/p0621/i015.png" alt="Original inline notation, page 596" width="25" height="52" style="width:0.300em;height:auto;vertical-align:-0.024em"> tends to zero from positive or negative values respectively. We shall indeed show that these limits exist, and that they have the values

[![Original typesetting on page 596, passage 4](../../scans/p0621/b004.png)](../../scans/p0621/b004.png)

respectively

[![Original typesetting on page 596, passage 5](../../scans/p0621/b005.png)](../../scans/p0621/b005.png)

For the proof we introduce the function <img class="inline-scan" src="../scans/reflow-inline/p0621/i016-1.png" alt="Original inline notation, page 596" width="132" height="89" style="width:1.584em;height:auto;vertical-align:-0.264em"> by <img class="inline-scan" src="../scans/reflow-inline/p0621/i016-3.png" alt="Original inline notation, page 596" width="533" height="89" style="width:6.396em;height:auto;vertical-align:-0.264em">

[![Original typesetting on page 596, passage 6](../../scans/p0621/b006.png)](../../scans/p0621/b006.png)

We have (see Chapter <img class="inline-scan" src="../scans/p0621/i017.png" alt="Original inline notation, page 596" width="591" height="85" style="width:7.092em;height:auto;vertical-align:-0.300em"> a continuous function with a continuous derivative in the whole interval <img class="inline-scan" src="../scans/reflow-bands/p0621/b007-0.png" alt="Printed notation, page 596" width="454" height="74" style="width:5.448em;height:auto;vertical-align:-0.197em"> with <img class="inline-scan" src="../scans/reflow-bands/p0621/b007-1.png" alt="Printed notation, page 596" width="327" height="80" style="width:3.924em;height:auto;vertical-align:-0.173em"> <img class="inline-scan" src="../scans/p0621/i018.png" alt="Original inline notation, page 596" width="354" height="80" style="width:4.248em;height:auto;vertical-align:-0.192em"> therefore in the limit for <img class="inline-scan" src="../scans/p0621/i019.png" alt="Original inline notation, page 596" width="189" height="61" style="width:2.268em;height:auto;vertical-align:-0.024em"> the values of <img class="inline-scan" src="../scans/reflow-inline/p0621/i020-1.png" alt="Original inline notation, page 596" width="133" height="86" style="width:1.596em;height:auto;vertical-align:-0.240em"> and <img class="inline-scan" src="../scans/reflow-bands/p0621/b008-0.png" alt="Printed notation, page 596" width="130" height="86" style="width:1.560em;height:auto;vertical-align:-0.232em"> as well as those of <img class="inline-scan" src="../scans/reflow-bands/p0621/b008-1.png" alt="Printed notation, page 596" width="954" height="90" style="width:11.448em;height:auto;vertical-align:-0.292em"> coincide.

Now in the interval <img class="inline-scan" src="../scans/reflow-bands/p0621/b008-2.png" alt="Printed notation, page 596" width="373" height="72" style="width:4.476em;height:auto;vertical-align:-0.136em"> (see Chapter <img class="inline-scan" src="../scans/reflow-bands/p0621/b008-3.png" alt="Printed notation, page 596" width="328" height="85" style="width:3.936em;height:auto;vertical-align:-0.268em"> for general remarks about indeterminate expressions) by the mean value theorem

<a id="page-622"></a>

## Page 597

[Original page](../../scans/p0622.png)

of calculus

[![Original typesetting on page 597, passage 1](../../scans/p0622/b001.png)](../../scans/p0622/b001.png)

with an intermediate value <img class="inline-scan" src="../scans/reflow-inline/p0622/i001-1.png" alt="Original inline notation, page 597" width="38" height="76" style="width:0.443em;height:auto;vertical-align:-0.163em"> between 0 and <i>t</i>; hence for <img class="inline-scan" src="../../scans/p0622/i002.png" alt="Original inline notation, page 597" width="44" height="64" style="width:0.513em;height:auto;vertical-align:-0.163em"> and thus also <img class="inline-scan" src="../scans/reflow-inline/p0622/i003-2.png" alt="Original printed text, page 597" width="57" height="85" style="width:0.664em;height:auto;vertical-align:-0.268em"> tending to zero

[![Original typesetting on page 597, passage 2](../../scans/p0622/b002.png)](../../scans/p0622/b002.png)

For the derivative we obtain

[![Original typesetting on page 597, passage 3](../../scans/p0622/b003.png)](../../scans/p0622/b003.png)

again an expression where numerator and denominator both tend to zero for <img class="inline-scan" src="../scans/reflow-bands/p0622/b004-0.png" alt="Printed notation, page 597" width="193" height="64" style="width:2.249em;height:auto;vertical-align:-0.051em"> and have the derivatives <img class="inline-scan" src="../scans/reflow-bands/p0622/b004-1.png" alt="Printed notation, page 597" width="624" height="90" style="width:7.270em;height:auto;vertical-align:-0.296em"> respectively. To determine the limit for <img class="inline-scan" src="../../scans/p0622/i005.png" alt="Original inline notation, page 597" width="191" height="61" style="width:2.225em;height:auto;vertical-align:-0.012em"> we make use of the generalized mean value theorem <img class="inline-scan" src="../../scans/p0622/i006.png" alt="Original inline notation, page 597" width="382" height="85" style="width:4.450em;height:auto;vertical-align:-0.268em"> and find

[![Original typesetting, page 597](../scans/reflow-bands/p0622/b005-0.png)](../scans/reflow-bands/p0622/b005-0.png)

hence, as said before, <img class="inline-scan" src="../scans/reflow-bands/p0622/b005-1.png" alt="Printed notation, page 597" width="1158" height="90" style="width:13.491em;height:auto;vertical-align:-0.283em">

The same reasoning applies to negative values of <img class="inline-scan" src="../../scans/p0622/i007.png" alt="Original inline notation, page 597" width="42" height="52" style="width:0.489em;height:auto;vertical-align:-0.012em"> Consequently, our application of the lemma is justified and the main theorem established.

Again it may be stated that the result obtained is amply sufficient for all needs arising in calculus and its applications. Yet the theoretical interests of mathematicians, starting with the original work of Dirichlet, were frequently aimed at greater generality, that is, at trying to expand functions of a wider <img class="inline-scan" src="../scans/p0622/i008.png" alt="Original inline notation, page 597" width="209" height="63" style="width:2.435em;height:auto;vertical-align:-0.035em"> These efforts have stimulated a more refined analysis of the concepts of function and integral and have led to the development of advanced Fourier analysis as an attractive specialized field, which. however, must remain outside the scope of this book.

[![Original typesetting on page 597, passage 6](../../scans/p0622/b006.png)](../../scans/p0622/b006.png)

<img class="inline-scan" src="../../scans/p0622/i009.png" alt="Original inline notation, page 597" width="21" height="30" style="width:0.293em;height:auto;vertical-align:0.293em"> It might be noted that there are examples of continuous functions which are not <img class="inline-scan" src="../scans/p0622/i010.png" alt="Original inline notation, page 597" width="340" height="73" style="width:4.744em;height:auto;vertical-align:-0.321em"> in a Fourier series. In addition, there exist examples of functions <img class="inline-scan" src="../../scans/p0622/i011.png" alt="Original inline notation, page 597" width="129" height="73" style="width:1.800em;height:auto;vertical-align:-0.265em"> represented by a convergent trigonometrical series which, however, are not Fourier series having the expressions <img class="inline-scan" src="../../scans/p0622/i012.png" alt="Original inline notation, page 597" width="116" height="63" style="width:1.619em;height:auto;vertical-align:-0.167em"> as coefficients. Such examples show that for refined investigations a distinction between trigonometric series in general and Fourier series in particular is in order. For us moreover, they illustrate the fact that more restrictive conditions than that of continuity are indeed appropriate, even though the restrictions assumed in our main theorem and in an extension given in Section <img class="inline-scan" src="../scans/reflow-inline/p0622/i013-2.png" alt="Original inline notation, page 597" width="86" height="53" style="width:1.200em;height:auto;vertical-align:-0.028em"> are much more severe than really needed. (See for the general theory,

[![Original typesetting on page 597, passage 7](../../scans/p0622/b007.png)](../../scans/p0622/b007.png)

<a id="page-623"></a>

## Page 598

[Original page](../../scans/p0623.png)

### 8.5 Examples of Fourier Series {#chapter-08-s5}

[![Original typesetting on page 598, passage 2](../../scans/p0623/b002.png)](../../scans/p0623/b002.png)

We assume throughout that the period of our functions <i>f</i>(<i>x</i>) is <img class="inline-scan" src="../scans/reflow-inline/p0623/i001-3.png" alt="Original inline notation, page 598" width="109" height="85" style="width:1.295em;height:auto;vertical-align:-0.297em"> If <i>f</i>(<i>x</i>) is an even function <img class="inline-scan" src="../../scans/p0623/i003.png" alt="Original inline notation, page 598" width="363" height="84" style="width:4.313em;height:auto;vertical-align:-0.273em"> then clearly <img class="inline-scan" src="../../scans/p0623/i004.png" alt="Original inline notation, page 598" width="392" height="85" style="width:4.657em;height:auto;vertical-align:-0.285em"> is odd <img class="inline-scan" src="../scans/reflow-bands/p0623/b003-0.png" alt="Printed notation, page 598" width="531" height="86" style="width:6.309em;height:auto;vertical-align:-0.290em"> is even, so that

[![Original typesetting, page 598](../scans/reflow-bands/p0623/b003-1.png)](../scans/reflow-bands/p0623/b003-1.png)

and we obtain a "cosine series." If, on the other hand, the function <i>f</i>(<i>x</i>) is odd, then

[![Original typesetting on page 598, passage 4](../../scans/p0623/b004.png)](../../scans/p0623/b004.png)

<i>b</i>. <i>Expansion</i> <i>of the Function</i> <img class="inline-scan" src="../scans/reflow-inline/p0623/i007-2.png" alt="Original printed text, page 598" width="337" height="84" style="width:4.044em;height:auto;vertical-align:-0.252em">

For the even function <img class="inline-scan" src="../../scans/p0623/i008.png" alt="Original inline notation, page 598" width="88" height="74" style="width:1.046em;height:auto;vertical-align:-0.154em"> we have upon integrating twice by parts

[![Original typesetting on page 598, passage 5](../../scans/p0623/b005.png)](../../scans/p0623/b005.png)

so that we obtain the expansion

[![Original typesetting on page 598, passage 6](../../scans/p0623/b006.png)](../../scans/p0623/b006.png)

Differentiating this series term by term and dividing by <img class="inline-scan" src="../../scans/p0623/i009.png" alt="Original inline notation, page 598" width="59" height="72" style="width:0.701em;height:auto;vertical-align:-0.154em"> we formally recover the series <img class="inline-scan" src="../../scans/p0623/i010.png" alt="Original inline notation, page 598" width="459" height="84" style="width:5.453em;height:auto;vertical-align:-0.285em"> obtained previously for <img class="inline-scan" src="../../scans/p0623/i011.png" alt="Original inline notation, page 598" width="327" height="85" style="width:3.885em;height:auto;vertical-align:-0.250em">

<img class="inline-scan" src="../scans/reflow-bands/p0623/b007-0.png" alt="Printed notation, page 598" width="56" height="44" style="width:0.639em;height:auto;vertical-align:-0.039em"> <em>Expansion</em> <img class="inline-scan" src="../scans/reflow-bands/p0623/b007-1.png" alt="Printed notation, page 598" width="353" height="79" style="width:4.026em;height:auto;vertical-align:-0.233em">

(See Fig. <img class="inline-scan" src="../../scans/p0623/i012.png" alt="Original inline notation, page 598" width="149" height="76" style="width:1.770em;height:auto;vertical-align:-0.190em"> For this odd function we have

[![Original typesetting on page 598, passage 8](../../scans/p0623/b008.png)](../../scans/p0623/b008.png)

then we can extend it in the interval <img class="inline-scan" src="../../scans/p0623/i013.png" alt="Original inline notation, page 598" width="382" height="57" style="width:5.269em;height:auto;vertical-align:-0.083em"> either as an odd function or as an even function, and thus for the smaller interval <img class="inline-scan" src="../../scans/p0623/i014.png" alt="Original inline notation, page 598" width="322" height="57" style="width:4.441em;height:auto;vertical-align:-0.097em"> either a sine series or a cosine series is obtainable.

<a id="page-624"></a>

## Page 599

[Original page](../../scans/p0624.png)

[![Figure 8.9](../scans/reflow-figures/0624-001-01.png)](../scans/reflow-figures/0624-001-01.png)

**Figure 8.9**

Using the formula

[![Original typesetting on page 599, passage 2](../../scans/p0624/b002.png)](../../scans/p0624/b002.png)

We therefore obtain the series

[![Original typesetting on page 599, passage 3](../../scans/p0624/b003.png)](../../scans/p0624/b003.png)

Adding the series <img class="inline-scan" src="../../scans/p0624/i001.png" alt="Original inline notation, page 599" width="471" height="84" style="width:5.596em;height:auto;vertical-align:-0.285em"> found for <img class="inline-scan" src="../scans/reflow-inline/p0624/i002-1.png" alt="Original inline notation, page 599" width="312" height="88" style="width:3.707em;height:auto;vertical-align:-0.273em"> yields

[![Original typesetting on page 599, passage 4](../../scans/p0624/b004.png)](../../scans/p0624/b004.png)

When the function which is equal to <img class="inline-scan" src="../../scans/p0624/i003.png" alt="Original inline notation, page 599" width="241" height="43" style="width:2.863em;height:auto;vertical-align:0.012em"> in the interval <img class="inline-scan" src="../../scans/p0624/i004.png" alt="Original inline notation, page 599" width="454" height="63" style="width:5.394em;height:auto;vertical-align:-0.083em"> is extended periodically beyond this interval, the same discontinuities <img class="inline-scan" src="../scans/reflow-inline/p0624/i005-2.png" alt="Original inline notation, page 599" width="107" height="84" style="width:1.271em;height:auto;vertical-align:-0.261em"> Fig. <img class="inline-scan" src="../scans/reflow-inline/p0624/i005-4.png" alt="Original inline notation, page 599" width="132" height="84" style="width:1.568em;height:auto;vertical-align:-0.261em"> occur as exhibited by the function <img class="inline-scan" src="../scans/reflow-inline/p0624/i006-1.png" alt="Original inline notation, page 599" width="140" height="84" style="width:1.663em;height:auto;vertical-align:-0.226em"> considered earlier in Section <img class="inline-scan" src="../scans/reflow-bands/p0624/b005-0.png" alt="Printed notation, page 599" width="162" height="64" style="width:1.925em;height:auto;vertical-align:-0.028em"> On the other hand, the function <img class="inline-scan" src="../scans/reflow-bands/p0624/b005-1.png" alt="Printed notation, page 599" width="462" height="80" style="width:5.489em;height:auto;vertical-align:-0.194em">

<a id="page-625"></a>

## Page 600

[Original page](../../scans/p0625.png)

periodically extended, remains continuous at the end points of the intervals, and in fact its derivative also remains continuous, since the discontinuities are eliminated by the factor <img class="inline-scan" src="../../scans/p0625/i001.png" alt="Original inline notation, page 600" width="354" height="73" style="width:4.165em;height:auto;vertical-align:-0.153em"> which together with its derivative vanishes at the end points. This accounts for the fact that the series <img class="inline-scan" src="../scans/reflow-bands/p0625/b001-0.png" alt="Printed notation, page 600" width="135" height="81" style="width:1.588em;height:auto;vertical-align:-0.216em"> converges uniformly for all <img class="inline-scan" src="../scans/reflow-bands/p0625/b001-1.png" alt="Printed notation, page 600" width="62" height="57" style="width:0.729em;height:auto;vertical-align:-0.169em"> as is evident by

[![Original typesetting, page 600](../scans/reflow-bands/p0625/b001-2.png)](../scans/reflow-bands/p0625/b001-2.png)

Consequently,

[![Original typesetting, page 600](../scans/reflow-bands/p0625/b001-3.png)](../scans/reflow-bands/p0625/b001-3.png)

Putting <img class="inline-scan" src="../scans/reflow-inline/p0625/i002-2.png" alt="Original inline notation, page 600" width="228" height="84" style="width:2.682em;height:auto;vertical-align:-0.271em"> we obtain the remarkable formula

[![Original typesetting on page 600, passage 2](../../scans/p0625/b002.png)](../../scans/p0625/b002.png)

<img class="inline-scan" src="../../scans/p0625/i003.png" alt="Original inline notation, page 600" width="152" height="62" style="width:1.771em;height:auto;vertical-align:-0.035em"> *Piecewise Constant Function*

The function defined by the equations

[![Original typesetting on page 600, passage 3](../../scans/p0625/b003.png)](../../scans/p0625/b003.png)

as indicated in Fig. <img class="inline-scan" src="../scans/reflow-inline/p0625/i005-2.png" alt="Original printed text, page 600" width="379" height="84" style="width:4.459em;height:auto;vertical-align:-0.259em"> is odd. Hence <img class="inline-scan" src="../scans/reflow-inline/p0625/i006-2.png" alt="Original printed text, page 600" width="230" height="79" style="width:2.706em;height:auto;vertical-align:-0.200em"> and

[![Original typesetting on page 600, passage 4](../../scans/p0625/b004.png)](../../scans/p0625/b004.png)

<a id="page-626"></a>

## Page 601

[Original page](../../scans/p0626.png)

so that the Fourier series for this function is

[![Original equation](../scans/reflow-figures/0626-001-01.png)](../scans/reflow-figures/0626-001-01.png)

For *x* = ½π, in particular, this again yields Leibnitz’s series.

[![Figure 8.10](../scans/reflow-figures/0626-001-02.png)](../scans/reflow-figures/0626-001-02.png)

**Figure 8.10**

The series <img class="inline-scan" src="../../scans/p0626/i001.png" alt="Original inline notation, page 601" width="132" height="76" style="width:1.584em;height:auto;vertical-align:-0.180em"> can be formally derived from that for <img class="inline-scan" src="../../scans/p0626/i002.png" alt="Original inline notation, page 601" width="73" height="77" style="width:0.876em;height:auto;vertical-align:-0.204em"> given in <img class="inline-scan" src="../../scans/p0626/i003.png" alt="Original inline notation, page 601" width="154" height="77" style="width:1.848em;height:auto;vertical-align:-0.180em"> using term-by-term differentiation.

[![Original typesetting on page 601, passage 2](../../scans/p0626/b002.png)](../../scans/p0626/b002.png)

with the coefficients <img class="inline-scan" src="../../scans/p0626/i004.png" alt="Original inline notation, page 601" width="66" height="61" style="width:0.792em;height:auto;vertical-align:-0.216em"> given by the following calculations:

[![Original typesetting on page 601, passage 3](../../scans/p0626/b003.png)](../../scans/p0626/b003.png)

We thus obtain, writing <img class="inline-scan" src="../../scans/p0626/i005.png" alt="Original inline notation, page 601" width="75" height="61" style="width:0.900em;height:auto;vertical-align:-0.012em"> instead of <img class="inline-scan" src="../../scans/p0626/i006.png" alt="Original inline notation, page 601" width="53" height="52" style="width:0.636em;height:auto;vertical-align:-0.168em">

[![Original typesetting on page 601, passage 4](../../scans/p0626/b004.png)](../../scans/p0626/b004.png)

<a id="page-627"></a>

## Page 602

[Original page](../../scans/p0627.png)

<img class="inline-scan" src="../../scans/p0627/i001.png" alt="Original inline notation, page 602" width="66" height="58" style="width:0.776em;height:auto;vertical-align:-0.200em"> *Expansion of* <img class="inline-scan" src="../../scans/p0627/i002.png" alt="Original inline notation, page 602" width="249" height="65" style="width:2.929em;height:auto;vertical-align:-0.259em"> *Resolution of the Cotangent*

*into Partial Fractions. The Infinite Product for* *the Sine*

The function <img class="inline-scan" src="../scans/reflow-bands/p0627/b001-0.png" alt="Printed notation, page 602" width="1176" height="87" style="width:13.972em;height:auto;vertical-align:-0.253em"> where <img class="inline-scan" src="../scans/reflow-bands/p0627/b001-1.png" alt="Printed notation, page 602" width="51" height="61" style="width:0.606em;height:auto;vertical-align:-0.253em"> is not an integer, is even; hence <img class="inline-scan" src="../scans/reflow-inline/p0627/i003-1.png" alt="Original inline notation, page 602" width="252" height="79" style="width:2.994em;height:auto;vertical-align:-0.214em"> whereas

[![Original typesetting on page 602, passage 2](../../scans/p0627/b002.png)](../../scans/p0627/b002.png)

We thus have

[![Original typesetting on page 602, passage 3](../../scans/p0627/b003.png)](../../scans/p0627/b003.png)

This function extended periodically with period <img class="inline-scan" src="../../scans/p0627/i004.png" alt="Original inline notation, page 602" width="91" height="60" style="width:1.081em;height:auto;vertical-align:-0.024em"> from the interval

[![Original typesetting, page 602](../scans/reflow-bands/p0627/b004-0.png)](../scans/reflow-bands/p0627/b004-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0627/b004-1.png" alt="Printed notation, page 602" width="237" height="55" style="width:2.816em;height:auto;vertical-align:-0.171em"> dividing both sides of the equation by <img class="inline-scan" src="../scans/reflow-bands/p0627/b004-2.png" alt="Printed notation, page 602" width="241" height="82" style="width:2.863em;height:auto;vertical-align:-0.254em"> and writing <img class="inline-scan" src="../scans/reflow-bands/p0627/b004-3.png" alt="Printed notation, page 602" width="43" height="40" style="width:0.511em;height:auto;vertical-align:-0.005em"> instead of <img class="inline-scan" src="../../scans/p0627/i005.png" alt="Original inline notation, page 602" width="71" height="58" style="width:0.844em;height:auto;vertical-align:-0.214em"> we obtain the equation

[![Original typesetting on page 602, passage 5](../../scans/p0627/b005.png)](../../scans/p0627/b005.png)

This is the resolution of the cotangent into partial fractions (in analogy to the finite partial fraction resolutions of rational functions discussed in Chapter <img class="inline-scan" src="../../scans/p0627/i006.png" alt="Original inline notation, page 602" width="352" height="84" style="width:4.182em;height:auto;vertical-align:-0.285em"> a very important formula of analysis.

We write this series in the form

[![Original typesetting, page 602](../scans/reflow-bands/p0627/b006-0.png)](../scans/reflow-bands/p0627/b006-0.png)

If <img class="inline-scan" src="../scans/reflow-bands/p0627/b006-1.png" alt="Printed notation, page 602" width="44" height="40" style="width:0.523em;height:auto;vertical-align:0.019em"> lies in an interval <img class="inline-scan" src="../scans/reflow-bands/p0627/b006-2.png" alt="Printed notation, page 602" width="835" height="86" style="width:9.921em;height:auto;vertical-align:-0.266em"> term on the right is less

[![Original typesetting, page 602](../scans/reflow-bands/p0627/b006-3.png)](../scans/reflow-bands/p0627/b006-3.png)

uniformly in this interval and can be integrated term by term. Multiplying both sides by <img class="inline-scan" src="../../scans/p0627/i007.png" alt="Original inline notation, page 602" width="49" height="35" style="width:0.582em;height:auto;vertical-align:0.024em"> and integrating, we obtain

[![Original typesetting on page 602, passage 7](../../scans/p0627/b007.png)](../../scans/p0627/b007.png)

<a id="page-628"></a>

## Page 603

[Original page](../../scans/p0628.png)

on the left and

[![Original typesetting on page 603, passage 1](../../scans/p0628/b001.png)](../../scans/p0628/b001.png)

on the right. Thus

[![Original typesetting on page 603, passage 2](../../scans/p0628/b002.png)](../../scans/p0628/b002.png)

If we pass from the logarithm to the exponential function we have

[![Original typesetting on page 603, passage 3](../../scans/p0628/b003.png)](../../scans/p0628/b003.png)

We have thus obtained the famous expression for the sine as an infinite product. <img class="inline-scan" src="../scans/reflow-bands/p0628/b004-0.png" alt="Printed notation, page 603" width="26" height="38" style="width:0.312em;height:auto;vertical-align:0.283em">

From this result, by putting <img class="inline-scan" src="../scans/reflow-bands/p0628/b004-1.png" alt="Printed notation, page 603" width="229" height="80" style="width:2.748em;height:auto;vertical-align:-0.209em"> we obtain Wallis's product

[![Original typesetting, page 603](../scans/reflow-bands/p0628/b004-2.png)](../scans/reflow-bands/p0628/b004-2.png)

as derived before on <img class="inline-scan" src="../scans/p0628/i001.png" alt="Original inline notation, page 603" width="235" height="83" style="width:2.820em;height:auto;vertical-align:-0.264em">

[![Original typesetting on page 603, passage 5](../../scans/p0628/b005.png)](../../scans/p0628/b005.png)

By brief calculations similar to the preceding, we obtain further examples of expansions.

[![Original typesetting, page 603](../scans/reflow-bands/p0628/b006-0.png)](../scans/reflow-bands/p0628/b006-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0628/b006-1.png" alt="Printed notation, page 603" width="221" height="64" style="width:2.652em;height:auto;vertical-align:-0.112em"> can be expanded in the series

[![Original typesetting, page 603](../scans/reflow-bands/p0628/b006-2.png)](../scans/reflow-bands/p0628/b006-2.png)

Putting <img class="inline-scan" src="../scans/reflow-bands/p0628/b006-3.png" alt="Printed notation, page 603" width="258" height="79" style="width:3.096em;height:auto;vertical-align:-0.197em"> and using the relation <img class="inline-scan" src="../scans/reflow-bands/p0628/b006-4.png" alt="Printed notation, page 603" width="972" height="83" style="width:11.664em;height:auto;vertical-align:-0.245em"> yields the resolution of the secant, that is, of the function <img class="inline-scan" src="../../scans/p0628/i002.png" alt="Original inline notation, page 603" width="340" height="83" style="width:4.080em;height:auto;vertical-align:-0.252em"> into partial fractions; this expansion is

[![Original typesetting on page 603, passage 7](../../scans/p0628/b007.png)](../../scans/p0628/b007.png)

<img class="inline-scan" src="../../scans/p0628/i003.png" alt="Original inline notation, page 603" width="20" height="30" style="width:0.276em;height:auto;vertical-align:0.317em"> This formula is particularly interesting because it exhibits directly that the function <img class="inline-scan" src="../../scans/p0628/i004.png" alt="Original inline notation, page 603" width="175" height="52" style="width:2.414em;height:auto;vertical-align:0.000em"> vanishes at the points <img class="inline-scan" src="../scans/p0628/i005.png" alt="Original inline notation, page 603" width="635" height="63" style="width:8.759em;height:auto;vertical-align:-0.166em"> In this respect it corresponds to the factorization of a polynomial when its zeros are known.

<a id="page-629"></a>

## Page 604

[Original page](../../scans/p0629.png)

Series analogous to (35) and (37) for the hyperbolic functions <img class="inline-scan" src="../../scans/p0629/i002.png" alt="Original inline notation, page 604" width="273" height="83" style="width:3.181em;height:auto;vertical-align:-0.256em">

[![Original typesetting on page 604, passage 1](../../scans/p0629/b001.png)](../../scans/p0629/b001.png)

### 8.6 Further Discussion of Convergence {#chapter-08-s6}

[![Original typesetting on page 604, passage 2](../../scans/p0629/b002.png)](../../scans/p0629/b002.png)

A closer examination of the Fourier coefficients <img class="inline-scan" src="../../scans/p0629/i003.png" alt="Original inline notation, page 604" width="185" height="87" style="width:2.155em;height:auto;vertical-align:-0.291em"> leads easily to the following corollaries to the main theorem of Section <img class="inline-scan" src="../../scans/p0629/i004.png" alt="Original inline notation, page 604" width="427" height="84" style="width:4.975em;height:auto;vertical-align:-0.268em">

<img class="inline-scan" src="../../scans/p0629/i005.png" alt="Original inline notation, page 604" width="93" height="79" style="width:1.083em;height:auto;vertical-align:-0.221em"> The Fourier series <img class="inline-scan" src="../../scans/p0629/i006.png" alt="Original inline notation, page 604" width="426" height="85" style="width:4.963em;height:auto;vertical-align:-0.268em"> converge to <img class="inline-scan" src="../../scans/p0629/i007.png" alt="Original inline notation, page 604" width="151" height="85" style="width:1.759em;height:auto;vertical-align:-0.280em"> for all periodic functions under the relaxed condition that <img class="inline-scan" src="../../scans/p0629/i008.png" alt="Original inline notation, page 604" width="154" height="85" style="width:1.794em;height:auto;vertical-align:-0.256em"> and merely its *first* derivative <img class="inline-scan" src="../scans/reflow-inline/p0629/i009-2.png" alt="Original inline notation, page 604" width="177" height="87" style="width:2.062em;height:auto;vertical-align:-0.268em"> are sectionally continuous or, as we say, that the

[![Original typesetting on page 604, passage 3](../scans/p0629/b003.png)](../scans/p0629/b003.png)

<img class="inline-scan" src="../scans/p0629/i010.png" alt="Original inline notation, page 604" width="324" height="80" style="width:3.775em;height:auto;vertical-align:-0.233em"> periodic sectionally smooth <img class="inline-scan" src="../../scans/p0629/i011.png" alt="Original inline notation, page 604" width="455" height="84" style="width:5.301em;height:auto;vertical-align:-0.268em"> is continuous, the convergence is absolute and uniform.

<img class="inline-scan" src="../../scans/p0629/i012.png" alt="Original inline notation, page 604" width="90" height="80" style="width:1.049em;height:auto;vertical-align:-0.233em"> If the sectionally smooth function <img class="inline-scan" src="../../scans/p0629/i013.png" alt="Original inline notation, page 604" width="156" height="86" style="width:1.817em;height:auto;vertical-align:-0.268em"> suffers jump discontinuities, the convergence is uniform in each closed interval which does not contain a point of discontinuity.

[![Original typesetting on page 604, passage 4](../../scans/p0629/b004.png)](../../scans/p0629/b004.png)

The proof of <img class="inline-scan" src="../../scans/p0629/i014.png" alt="Original inline notation, page 604" width="93" height="80" style="width:1.083em;height:auto;vertical-align:-0.210em"> depends on a simple inequality of Bessel, whereas for the proof of <img class="inline-scan" src="../scans/reflow-inline/p0629/i015-1.png" alt="Original inline notation, page 604" width="94" height="80" style="width:1.095em;height:auto;vertical-align:-0.221em"> and <img class="inline-scan" src="../scans/reflow-inline/p0629/i015-3.png" alt="Original inline notation, page 604" width="90" height="80" style="width:1.049em;height:auto;vertical-align:-0.221em"> the results of Section <img class="inline-scan" src="../../scans/p0629/i016.png" alt="Original inline notation, page 604" width="436" height="84" style="width:5.080em;height:auto;vertical-align:-0.280em"> will be

[![Original typesetting, page 604](../scans/reflow-bands/p0629/b005-0.png)](../scans/reflow-bands/p0629/b005-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0629/b005-1.png" alt="Printed notation, page 604" width="63" height="64" style="width:0.734em;height:auto;vertical-align:-0.063em"> <em>Bessel's Inequality</em>

This inequality yields bounds for the Fourier coefficients of any piecewise continuous not necessarily differentiable function. It states

[![Original typesetting on page 604, passage 6](../../scans/p0629/b006.png)](../../scans/p0629/b006.png)

<img class="inline-scan" src="../../scans/p0629/i017.png" alt="Original inline notation, page 604" width="148" height="84" style="width:1.724em;height:auto;vertical-align:-0.280em"> and depends neither on the individual Fourier coefficients <img class="inline-scan" src="../../scans/p0629/i018.png" alt="Original inline notation, page 604" width="193" height="85" style="width:2.249em;height:auto;vertical-align:-0.256em"> nor the number <img class="inline-scan" src="../../scans/p0629/i019.png" alt="Original inline notation, page 604" width="59" height="42" style="width:0.687em;height:auto;vertical-align:0.000em"> With the complex Fourier coefficients at. <img class="inline-scan" src="../../scans/p0629/i020.png" alt="Original inline notation, page 604" width="374" height="78" style="width:4.357em;height:auto;vertical-align:-0.163em"> <img class="inline-scan" src="../scans/p0629/i021.png" alt="Original inline notation, page 604" width="233" height="85" style="width:2.715em;height:auto;vertical-align:-0.268em"> Bessel's inequality can be immediately written in the form

[![Original typesetting on page 604, passage 7](../../scans/p0629/b007.png)](../../scans/p0629/b007.png)

<a id="page-630"></a>

## Page 605

[Original page](../../scans/p0630.png)

The inequality is a direct consequence of the obvious fact that

[![Original typesetting on page 605, passage 1](../../scans/p0630/b001.png)](../../scans/p0630/b001.png)

We evaluate the integral by expanding the square under the integral sign and observing the orthogonality relations <img class="inline-scan" src="../../scans/p0630/i001.png" alt="Original inline notation, page 605" width="400" height="83" style="width:4.800em;height:auto;vertical-align:-0.264em"> as well as the definitions <img class="inline-scan" src="../scans/reflow-inline/p0630/i002-2.png" alt="Original inline notation, page 605" width="424" height="83" style="width:5.088em;height:auto;vertical-align:-0.288em"> of the Fourier coefficients: by integrating the individual terms we immediately obtain Bessel's inequality in the form

<img class="inline-scan" src="../scans/reflow-bands/p0630/b002-0.png" alt="Printed notation, page 605" width="135" height="79" style="width:1.620em;height:auto;vertical-align:-0.244em"> stated above.

Since the left-hand side of Bessel's inequality increases monotonically with <i>n</i> and the upper bound <img class="inline-scan" src="../../scans/p0630/i004.png" alt="Original inline notation, page 605" width="110" height="61" style="width:1.320em;height:auto;vertical-align:-0.012em"> is fixed, we can pass to the limit <img class="inline-scan" src="../../scans/p0630/i005.png" alt="Original inline notation, page 605" width="246" height="44" style="width:2.952em;height:auto;vertical-align:-0.036em"> and infer that the inequality

[![Original typesetting, page 605](../scans/reflow-bands/p0630/b003-0.png)](../scans/reflow-bands/p0630/b003-0.png)

is valid. The inequality <img class="inline-scan" src="../scans/reflow-bands/p0630/b003-1.png" alt="Printed notation, page 605" width="136" height="81" style="width:1.632em;height:auto;vertical-align:-0.232em"> holds for the Fourier coefficients of a piecewise continuous <img class="inline-scan" src="../scans/reflow-bands/p0630/b003-2.png" alt="Printed notation, page 605" width="441" height="88" style="width:5.292em;height:auto;vertical-align:-0.292em"> even <img class="inline-scan" src="../scans/reflow-bands/p0630/b003-3.png" alt="Printed notation, page 605" width="360" height="85" style="width:4.320em;height:auto;vertical-align:-0.280em"> not be represented by the series <img class="inline-scan" src="../scans/reflow-bands/p0630/b003-4.png" alt="Printed notation, page 605" width="515" height="81" style="width:6.177em;height:auto;vertical-align:-0.233em">

Incidentally, we shall show in Section <img class="inline-scan" src="../../scans/p0630/i007.png" alt="Original inline notation, page 605" width="145" height="62" style="width:1.740em;height:auto;vertical-align:-0.024em"> that Bessel's inequality <img class="inline-scan" src="../../scans/p0630/i008.png" alt="Original inline notation, page 605" width="133" height="78" style="width:1.596em;height:auto;vertical-align:-0.192em"> remains valid if we replace the inequality sign by that of equality.

<img class="inline-scan" src="../../scans/p0630/i009.png" alt="Original inline notation, page 605" width="91" height="57" style="width:1.110em;height:auto;vertical-align:-0.037em"> *Proof of Corollaries* <img class="inline-scan" src="../scans/reflow-inline/p0630/i010-1.png" alt="Original inline notation, page 605" width="286" height="75" style="width:3.490em;height:auto;vertical-align:-0.207em"> <i>and</i> <img class="inline-scan" src="../scans/reflow-inline/p0630/i010-3.png" alt="Original inline notation, page 605" width="101" height="75" style="width:1.232em;height:auto;vertical-align:-0.207em">

Assuming <img class="inline-scan" src="../scans/reflow-inline/p0630/i011-2.png" alt="Original inline notation, page 605" width="155" height="84" style="width:1.860em;height:auto;vertical-align:-0.252em"> itself to be continuous we apply Bessel's inequality to its piecewise continuous derivative <img class="inline-scan" src="../../scans/p0630/i012.png" alt="Original inline notation, page 605" width="421" height="85" style="width:5.052em;height:auto;vertical-align:-0.288em"> which has the Fourier coefficients <img class="inline-scan" src="../scans/reflow-bands/p0630/b004-0.png" alt="Printed notation, page 605" width="843" height="87" style="width:10.116em;height:auto;vertical-align:-0.292em"> as we find immediately using integration by parts (since the integrated terms cancel):

[![Original typesetting on page 605, passage 5](../../scans/p0630/b005.png)](../../scans/p0630/b005.png)

and similarly for <img class="inline-scan" src="../scans/p0630/i013.png" alt="Original inline notation, page 605" width="346" height="85" style="width:4.152em;height:auto;vertical-align:-0.276em"> we have made use of the continuity and periodicity of <img class="inline-scan" src="../../scans/p0630/i014.png" alt="Original inline notation, page 605" width="205" height="83" style="width:2.460em;height:auto;vertical-align:-0.252em"> We have therefore

[![Original typesetting on page 605, passage 6](../../scans/p0630/b006.png)](../../scans/p0630/b006.png)

This result allows us to construct for the Fourier series <img class="inline-scan" src="../../scans/p0630/i015.png" alt="Original inline notation, page 605" width="229" height="84" style="width:2.748em;height:auto;vertical-align:-0.276em"> a majorant with constant positive terms, which according to <img class="inline-scan" src="../scans/reflow-inline/p0630/i016-1.png" alt="Original inline notation, page 605" width="228" height="82" style="width:2.736em;height:auto;vertical-align:-0.276em"> assures absolute and uniform convergence as stated in <img class="inline-scan" src="../../scans/p0630/i017.png" alt="Original inline notation, page 605" width="112" height="77" style="width:1.344em;height:auto;vertical-align:-0.192em"> Indeed, we have

<a id="page-631"></a>

## Page 606

[Original page](../../scans/p0631.png)

first for the <img class="inline-scan" src="../scans/reflow-bands/p0631/b001-0.png" alt="Printed notation, page 606" width="107" height="64" style="width:1.247em;height:auto;vertical-align:-0.015em"> harmonic oscillation by the <img class="inline-scan" src="../scans/reflow-bands/p0631/b001-1.png" alt="Printed notation, page 606" width="585" height="86" style="width:6.816em;height:auto;vertical-align:-0.295em"> inequality

[![Original typesetting, page 606](../scans/reflow-bands/p0631/b001-2.png)](../scans/reflow-bands/p0631/b001-2.png)

then by using the inequality

[![Original typesetting on page 606, passage 2](../../scans/p0631/b002.png)](../../scans/p0631/b002.png)

for <img class="inline-scan" src="../scans/reflow-inline/p0631/i001-2.png" alt="Original printed text, page 606" width="962" height="113" style="width:11.207em;height:auto;vertical-align:-0.245em"> we have for all <img class="inline-scan" src="../scans/reflow-inline/p0631/i002-2.png" alt="Original printed text, page 606" width="54" height="75" style="width:0.629em;height:auto;vertical-align:-0.140em">

[![Original typesetting on page 606, passage 3](../../scans/p0631/b003.png)](../../scans/p0631/b003.png)

Since the sum over <img class="inline-scan" src="../../scans/p0631/i003.png" alt="Original inline notation, page 606" width="34" height="39" style="width:0.396em;height:auto;vertical-align:0.023em"> of the last expression is convergent, we have constructed a majorant. Therefore the Fourier series

[![Original typesetting on page 606, passage 4](../../scans/p0631/b004.png)](../../scans/p0631/b004.png)

converges uniformly. It then has a sum <img class="inline-scan" src="../../scans/p0631/i004.png" alt="Original inline notation, page 606" width="127" height="82" style="width:1.480em;height:auto;vertical-align:-0.221em"> which is a continuous function of <img class="inline-scan" src="../../scans/p0631/i005.png" alt="Original inline notation, page 606" width="61" height="41" style="width:0.711em;height:auto;vertical-align:0.000em"> To show that actually <img class="inline-scan" src="../../scans/p0631/i006.png" alt="Original inline notation, page 606" width="391" height="85" style="width:4.555em;height:auto;vertical-align:-0.268em"> we use an artifice by considering the integrated function

[![Original typesetting, page 606](../scans/reflow-bands/p0631/b005-0.png)](../scans/reflow-bands/p0631/b005-0.png)

Clearly, <img class="inline-scan" src="../scans/reflow-bands/p0631/b005-1.png" alt="Printed notation, page 606" width="147" height="80" style="width:1.713em;height:auto;vertical-align:-0.214em"> is continuous for <img class="inline-scan" src="../scans/reflow-bands/p0631/b005-2.png" alt="Printed notation, page 606" width="493" height="75" style="width:5.744em;height:auto;vertical-align:-0.191em"> moreover, <img class="inline-scan" src="../scans/reflow-bands/p0631/b005-3.png" alt="Printed notation, page 606" width="61" height="61" style="width:0.711em;height:auto;vertical-align:-0.028em"> has the

[![Original typesetting, page 606](../scans/reflow-bands/p0631/b005-4.png)](../scans/reflow-bands/p0631/b005-4.png)

Hence the periodic extension of <i>F</i> is continuous. Since also the first and second derivatives of <img class="inline-scan" src="../scans/p0631/i011.png" alt="Original inline notation, page 606" width="57" height="59" style="width:0.664em;height:auto;vertical-align:-0.023em"> are sectionally continuous, the function <img class="inline-scan" src="../scans/p0631/i012.png" alt="Original inline notation, page 606" width="56" height="59" style="width:0.652em;height:auto;vertical-align:-0.023em"> is represented by its Fourier series. By the same argument based on integration by parts as before the Fourier coefficients of Fare <img class="inline-scan" src="../scans/p0631/i013.png" alt="Original inline notation, page 606" width="297" height="87" style="width:3.460em;height:auto;vertical-align:-0.245em"> and <img class="inline-scan" src="../scans/reflow-inline/p0631/i014-2.png" alt="Original printed text, page 606" width="225" height="87" style="width:2.621em;height:auto;vertical-align:-0.256em"> for <img class="inline-scan" src="../scans/reflow-inline/p0631/i014-4.png" alt="Original printed text, page 606" width="222" height="87" style="width:2.586em;height:auto;vertical-align:-0.256em"> so that

[![Original typesetting on page 606, passage 6](../../scans/p0631/b006.png)](../../scans/p0631/b006.png)

with some constant coefficient <img class="inline-scan" src="../../scans/p0631/i015.png" alt="Original inline notation, page 606" width="104" height="76" style="width:1.212em;height:auto;vertical-align:-0.186em"> Now the series obtained by formal term-by-term differentiation is already known to converge uniformly.

<a id="page-632"></a>

## Page 607

[Original page](../../scans/p0632.png)

[![Original typesetting on page 607, passage 1](../../scans/p0632/b001.png)](../../scans/p0632/b001.png)

Consequently, formal term-by-term differentiation is legitimate (see <img class="inline-scan" src="../scans/p0632/i001.png" alt="Original inline notation, page 607" width="264" height="84" style="width:3.137em;height:auto;vertical-align:-0.273em"> and we obtain the desired relation

[![Original typesetting, page 607](../scans/reflow-bands/p0632/b002-0.png)](../scans/reflow-bands/p0632/b002-0.png)

To prove the remaining statements for <img class="inline-scan" src="../scans/reflow-bands/p0632/b002-1.png" alt="Printed notation, page 607" width="60" height="85" style="width:0.713em;height:auto;vertical-align:-0.265em"> sectionally continuous and periodic with a sectionally continuous <img class="inline-scan" src="../scans/reflow-bands/p0632/b002-2.png" alt="Printed notation, page 607" width="422" height="87" style="width:5.014em;height:auto;vertical-align:-0.277em"> we recall that by our previous result they are true for the periodic function <img class="inline-scan" src="../../scans/p0632/i002.png" alt="Original inline notation, page 607" width="137" height="80" style="width:1.628em;height:auto;vertical-align:-0.214em"> of Section

[![Original typesetting on page 607, passage 3](../../scans/p0632/b003.png)](../../scans/p0632/b003.png)

satisfies the conditions of <img class="inline-scan" src="../../scans/p0632/i003.png" alt="Original inline notation, page 607" width="92" height="77" style="width:1.093em;height:auto;vertical-align:-0.190em"> and hence possesses a uniformly convergent Fourier series, thus proving statement <img class="inline-scan" src="../scans/reflow-inline/p0632/i004-1.png" alt="Original inline notation, page 607" width="238" height="85" style="width:2.828em;height:auto;vertical-align:-0.285em"> for <i>f</i>(<i>x</i>).

<img class="inline-scan" src="../../scans/p0632/i005.png" alt="Original inline notation, page 607" width="61" height="60" style="width:0.739em;height:auto;vertical-align:-0.024em"> *Order of Magnitude of the Fourier Coefficients.*

*Differentiation of Fourier Series*

The preceding discussions of convergence illustrate a general fact: The Fourier coefficients <img class="inline-scan" src="../../scans/p0632/i006.png" alt="Original inline notation, page 607" width="178" height="83" style="width:2.115em;height:auto;vertical-align:-0.309em"> converge more rapidly to zero as <img class="inline-scan" src="../../scans/p0632/i007.png" alt="Original inline notation, page 607" width="265" height="56" style="width:3.149em;height:auto;vertical-align:-0.178em"> when <i>f</i>(<i>x</i>) is smoother, that is, when more derivatives of the periodic function <i>f</i>(<i>x</i>) are continuous. Correspondingly, the Fourier series converges better as the functions are smoother. We state precisely: If the periodic function <img class="inline-scan" src="../../scans/p0632/i010.png" alt="Original inline notation, page 607" width="149" height="84" style="width:1.770em;height:auto;vertical-align:-0.285em"> has continuous derivatives up to order <img class="inline-scan" src="../../scans/p0632/i011.png" alt="Original inline notation, page 607" width="44" height="62" style="width:0.523em;height:auto;vertical-align:-0.012em"> and a piecewise continuous derivative of order <img class="inline-scan" src="../scans/reflow-bands/p0632/b004-0.png" alt="Printed notation, page 607" width="233" height="75" style="width:2.768em;height:auto;vertical-align:-0.170em"> there exists a bound <i>B</i>, depending only on <i>f</i>(<i>x</i>) and <i>k</i>, such that

[![Original typesetting on page 607, passage 5](../../scans/p0632/b005.png)](../../scans/p0632/b005.png)

The proof is again (see above) almost immediate if we use integration by parts. For brevity we write in complex notation

[![Original typesetting on page 607, passage 6](../../scans/p0632/b006.png)](../../scans/p0632/b006.png)

and integrate successively by parts until in the integrand the factor <img class="inline-scan" src="../../scans/p0632/i014.png" alt="Original inline notation, page 607" width="301" height="86" style="width:3.576em;height:auto;vertical-align:-0.285em"> appears. Because of the periodicity and continuity of <img class="inline-scan" src="../../scans/p0632/i015.png" alt="Original inline notation, page 607" width="174" height="85" style="width:2.067em;height:auto;vertical-align:-0.261em"> <img class="inline-scan" src="../../scans/p0632/i016.png" alt="Original inline notation, page 607" width="198" height="86" style="width:2.352em;height:auto;vertical-align:-0.285em"> etc., the boundary terms cancel each other and,

[![Original typesetting on page 607, passage 7](../../scans/p0632/b007.png)](../../scans/p0632/b007.png)

<a id="page-633"></a>

## Page 608

[Original page](../../scans/p0633.png)

Hence if <img class="inline-scan" src="../scans/reflow-bands/p0633/b001-0.png" alt="Printed notation, page 608" width="94" height="79" style="width:1.139em;height:auto;vertical-align:-0.210em"> is an upper bound for <img class="inline-scan" src="../scans/reflow-bands/p0633/b001-1.png" alt="Printed notation, page 608" width="368" height="88" style="width:4.461em;height:auto;vertical-align:-0.271em"> then <img class="inline-scan" src="../scans/reflow-bands/p0633/b001-2.png" alt="Printed notation, page 608" width="514" height="91" style="width:6.230em;height:auto;vertical-align:-0.258em">

[![Original typesetting, page 608](../scans/reflow-bands/p0633/b001-3.png)](../scans/reflow-bands/p0633/b001-3.png)

A further remarkable result is that for <img class="inline-scan" src="../scans/reflow-bands/p0633/b001-4.png" alt="Printed notation, page 608" width="215" height="72" style="width:2.606em;height:auto;vertical-align:-0.113em"> the Fourier series can

[![Original typesetting, page 608](../scans/reflow-bands/p0633/b001-5.png)](../scans/reflow-bands/p0633/b001-5.png)

series for the differentiated function. For the proof we observe that

[![Original typesetting on page 608, passage 2](../../scans/p0633/b002.png)](../../scans/p0633/b002.png)

as majorant, hence converge absolutely and uniformly themselves <img class="inline-scan" src="../../scans/p0633/i001.png" alt="Original inline notation, page 608" width="112" height="78" style="width:1.358em;height:auto;vertical-align:-0.230em"> the criteria of Chapter <img class="inline-scan" src="../../scans/p0633/i002.png" alt="Original inline notation, page 608" width="350" height="84" style="width:4.242em;height:auto;vertical-align:-0.303em">

### ∗ 8.7 Approximation by Trigonometric and Rational Polynomials {#chapter-08-s7}

<img class="inline-scan" src="../../scans/p0633/i003.png" alt="Original inline notation, page 608" width="68" height="61" style="width:0.833em;height:auto;vertical-align:-0.037em"> *General Remark on Representations of Functions*

[![Original typesetting on page 608, passage 4](../../scans/p0633/b004.png)](../../scans/p0633/b004.png)

In what manner the concept of function should be restricted by demanding the possibility of "explicit expressions" has been a challenging question since the early times of calculus. Functions often are not given analytically, but rather by geometrical or mechanical <img class="inline-scan" src="../scans/p0633/i004.png" alt="Original inline notation, page 608" width="154" height="43" style="width:1.867em;height:auto;vertical-align:0.012em"> <img class="inline-scan" src="../scans/p0633/i005.png" alt="Original inline notation, page 608" width="340" height="62" style="width:4.121em;height:auto;vertical-align:-0.048em"> or by the *geometric* description of their graphs, which could be of a different nature in different intervals.

The discovery of Fourier series in the early nineteenth century was a most illuminating step towards answering the old question; it revealed that indeed "arbitrary" functions, certainly much less restricted than "analytic" ones, can be expressed by convergent Fourier series. Yet even the Fourier series do not cover all continuous functions: as we mentioned without proof, one can define continuous functions for which the Fourier series, formed with the Fourier coefficients, does not converge.

It is all the more remarkable that by giving up the principle of infinite series in which the approximation is achieved by addition of higher order <img class="inline-scan" src="../scans/p0633/i006.png" alt="Original inline notation, page 608" width="193" height="53" style="width:2.339em;height:auto;vertical-align:-0.048em"> only, we can for any continuous function <i>f</i>(<i>x</i>) con- struct approximating trigonometric or rational polynomials <img class="inline-scan" src="../scans/reflow-inline/p0633/i008-1.png" alt="Original inline notation, page 608" width="185" height="80" style="width:2.243em;height:auto;vertical-align:-0.170em"> of order <i>n</i> which converge for <img class="inline-scan" src="../../scans/p0633/i010.png" alt="Original inline notation, page 608" width="243" height="45" style="width:2.945em;height:auto;vertical-align:-0.036em"> in a closed interval uniformly to the given <img class="inline-scan" src="../scans/reflow-bands/p0633/b005-0.png" alt="Printed notation, page 608" width="479" height="86" style="width:5.806em;height:auto;vertical-align:-0.308em">

[![Original typesetting, page 608](../scans/reflow-bands/p0633/b005-1.png)](../scans/reflow-bands/p0633/b005-1.png)

We prove the following closely related theorems.

<img class="inline-scan" src="../scans/reflow-bands/p0633/b006-0.png" alt="Printed notation, page 608" width="362" height="86" style="width:4.388em;height:auto;vertical-align:-0.320em"> is a continuous function in a closed interval <img class="inline-scan" src="../scans/reflow-bands/p0633/b006-1.png" alt="Printed notation, page 608" width="52" height="73" style="width:0.630em;height:auto;vertical-align:-0.114em"> which is contained in the larger interval <img class="inline-scan" src="../scans/reflow-bands/p0633/b006-2.png" alt="Printed notation, page 608" width="483" height="67" style="width:5.855em;height:auto;vertical-align:-0.137em"> then <img class="inline-scan" src="../scans/reflow-bands/p0633/b006-3.png" alt="Printed notation, page 608" width="60" height="84" style="width:0.727em;height:auto;vertical-align:-0.234em"> can in <img class="inline-scan" src="../scans/reflow-bands/p0633/b006-4.png" alt="Printed notation, page 608" width="40" height="60" style="width:0.485em;height:auto;vertical-align:0.056em"> be uniformly approximated by a trigonometric polynomial of period <img class="inline-scan" src="../scans/reflow-bands/p0633/b006-5.png" alt="Printed notation, page 608" width="92" height="62" style="width:1.115em;height:auto;vertical-align:0.032em"> of sufficiently high order <i>n</i>.

<a id="page-634"></a>

## Page 609

[Original page](../../scans/p0634.png)

<img class="inline-scan" src="../scans/reflow-inline/p0634/i001-1.png" alt="Original printed text, page 609" width="93" height="85" style="width:1.094em;height:auto;vertical-align:-0.282em"> Any function <i>f</i>(<i>x</i>) which is continuous in a closed interval <i>I</i> can be uniformly approximated in <img class="inline-scan" src="../../scans/p0634/i004.png" alt="Original inline notation, page 609" width="39" height="59" style="width:0.459em;height:auto;vertical-align:-0.024em"> by a polynomial <img class="inline-scan" src="../scans/p0634/i005.png" alt="Original inline notation, page 609" width="328" height="77" style="width:3.859em;height:auto;vertical-align:-0.188em"> This statement due to Weierstrass, can be supplemented (see <img class="inline-scan" src="../scans/p0634/i006.png" alt="Original inline notation, page 609" width="259" height="85" style="width:3.047em;height:auto;vertical-align:-0.282em"> by the corollary:

[![Original typesetting, page 609](../scans/reflow-bands/p0634/b001-0.png)](../scans/reflow-bands/p0634/b001-0.png)

mating polynomials can be so chosen, that the derivative polynomials <img class="inline-scan" src="../scans/reflow-bands/p0634/b001-1.png" alt="Printed notation, page 609" width="213" height="84" style="width:2.506em;height:auto;vertical-align:-0.227em"> approximate the derivative <img class="inline-scan" src="../scans/reflow-bands/p0634/b001-2.png" alt="Printed notation, page 609" width="179" height="89" style="width:2.106em;height:auto;vertical-align:-0.286em"> uniformly.

The proof of <img class="inline-scan" src="../../scans/p0634/i007.png" alt="Original inline notation, page 609" width="93" height="80" style="width:1.094em;height:auto;vertical-align:-0.212em"> is quite direct. We first approximate <i>f</i>(<i>x</i>) by a piecewise linear function whose graph is a polygon <img class="inline-scan" src="../../scans/p0634/i009.png" alt="Original inline notation, page 609" width="185" height="80" style="width:2.176em;height:auto;vertical-align:-0.212em"> inscribed in the graph of <img class="inline-scan" src="../../scans/p0634/i010.png" alt="Original inline notation, page 609" width="154" height="84" style="width:1.812em;height:auto;vertical-align:-0.259em"> (see Fig. <img class="inline-scan" src="../scans/reflow-inline/p0634/i011-1.png" alt="Original inline notation, page 609" width="187" height="85" style="width:2.200em;height:auto;vertical-align:-0.259em"> Obviously, <img class="inline-scan" src="../scans/reflow-inline/p0634/i011-3.png" alt="Original inline notation, page 609" width="185" height="85" style="width:2.176em;height:auto;vertical-align:-0.259em"> differs from <img class="inline-scan" src="../../scans/p0634/i012.png" alt="Original inline notation, page 609" width="156" height="85" style="width:1.835em;height:auto;vertical-align:-0.259em"> absolutely, by less than an arbitrarily small chosen margin ε/2, if the vertices of the polygon are at equally spaced points <img class="inline-scan" src="../scans/reflow-inline/p0634/i013-1.png" alt="Original inline notation, page 609" width="496" height="79" style="width:5.835em;height:auto;vertical-align:-0.212em"> and

[![Figure 8.11](../scans/reflow-figures/0634-002-01.png)](../scans/reflow-figures/0634-002-01.png)

**Figure 8.11** Uniform approximation of continuous function by a polygon.

[![Original typesetting on page 609, passage 3](../../scans/p0634/b003.png)](../../scans/p0634/b003.png)

uniform continuity in <i>I</i> of the continuous function <img class="inline-scan" src="../scans/reflow-inline/p0634/i016-2.png" alt="Original printed text, page 609" width="470" height="85" style="width:5.529em;height:auto;vertical-align:-0.259em">

The next step is to join, as indicated in the figure, the end points <img class="inline-scan" src="../scans/reflow-inline/p0634/i017-1.png" alt="Original inline notation, page 609" width="123" height="62" style="width:1.447em;height:auto;vertical-align:-0.047em"> and <img class="inline-scan" src="../scans/reflow-inline/p0634/i017-3.png" alt="Original inline notation, page 609" width="49" height="62" style="width:0.576em;height:auto;vertical-align:-0.047em"> of the larger interval by straight lines, and thus extend <img class="inline-scan" src="../../scans/p0634/i018.png" alt="Original inline notation, page 609" width="187" height="80" style="width:2.200em;height:auto;vertical-align:-0.224em"> into a piecewise linear function, again called <img class="inline-scan" src="../../scans/p0634/i019.png" alt="Original inline notation, page 609" width="204" height="81" style="width:2.400em;height:auto;vertical-align:-0.212em"> within the closed interval <img class="inline-scan" src="../../scans/p0634/i020.png" alt="Original inline notation, page 609" width="492" height="72" style="width:5.788em;height:auto;vertical-align:-0.188em"> this function, being zero at both end points, can now be extended periodically and, according to Section <img class="inline-scan" src="../../scans/p0634/i021.png" alt="Original inline notation, page 609" width="160" height="73" style="width:1.882em;height:auto;vertical-align:-0.153em"> can be expanded in a uniformly convergent Fourier series whose polynomial section <img class="inline-scan" src="../../scans/p0634/i022.png" alt="Original inline notation, page 609" width="193" height="80" style="width:2.271em;height:auto;vertical-align:-0.212em"> differs from <img class="inline-scan" src="../../scans/p0634/i023.png" alt="Original inline notation, page 609" width="185" height="79" style="width:2.176em;height:auto;vertical-align:-0.188em"> absolutely by less than <img class="inline-scan" src="../scans/reflow-inline/p0634/i024-1.png" alt="Original inline notation, page 609" width="98" height="84" style="width:1.153em;height:auto;vertical-align:-0.212em"> if

[![Original typesetting on page 609, passage 4](../../scans/p0634/b004.png)](../../scans/p0634/b004.png)

To prove <img class="inline-scan" src="../../scans/p0634/i025.png" alt="Original inline notation, page 609" width="91" height="79" style="width:1.071em;height:auto;vertical-align:-0.224em"> we replace in each term of the finite sum <img class="inline-scan" src="../scans/reflow-inline/p0634/i026-1.png" alt="Original inline notation, page 609" width="191" height="86" style="width:2.247em;height:auto;vertical-align:-0.259em"> according to Section <img class="inline-scan" src="../../scans/p0634/i027.png" alt="Original inline notation, page 609" width="420" height="84" style="width:4.941em;height:auto;vertical-align:-0.282em"> the trigonometric functions <img class="inline-scan" src="../scans/reflow-inline/p0634/i028-1.png" alt="Original inline notation, page 609" width="212" height="84" style="width:2.494em;height:auto;vertical-align:-0.259em"> and <img class="inline-scan" src="../scans/reflow-inline/p0634/i028-3.png" alt="Original inline notation, page 609" width="195" height="84" style="width:2.294em;height:auto;vertical-align:-0.259em"> by

[![Original typesetting on page 609, passage 5](../../scans/p0634/b005.png)](../../scans/p0634/b005.png)

that <img class="inline-scan" src="../scans/reflow-inline/p0634/i029-2.png" alt="Original printed text, page 609" width="441" height="74" style="width:6.226em;height:auto;vertical-align:-0.311em"> Here we choose an approximating polygon <img class="inline-scan" src="../scans/reflow-inline/p0634/i032-2.png" alt="Original printed text, page 609" width="153" height="74" style="width:2.160em;height:auto;vertical-align:-0.282em"> as before, only choosing <img class="inline-scan" src="../scans/reflow-bands/p0634/b006-0.png" alt="Printed notation, page 609" width="1021" height="75" style="width:14.414em;height:auto;vertical-align:-0.301em">

<a id="page-635"></a>

## Page 610

[Original page](../../scans/p0635.png)

Taylor polynomials with a uniformly small remainder; hence, combining these last approximations, we construct a polynomial <img class="inline-scan" src="../scans/reflow-inline/p0635/i001-1.png" alt="Original inline notation, page 610" width="199" height="81" style="width:2.388em;height:auto;vertical-align:-0.228em"> for

[![Original typesetting on page 610, passage 1](../../scans/p0635/b001.png)](../../scans/p0635/b001.png)

to attain the accuracy <img class="inline-scan" src="../../scans/p0635/i002.png" alt="Original inline notation, page 610" width="120" height="82" style="width:1.440em;height:auto;vertical-align:-0.228em"> Combining, we have certainly in the smaller <img class="inline-scan" src="../scans/reflow-bands/p0635/b002-0.png" alt="Printed notation, page 610" width="1115" height="88" style="width:13.309em;height:auto;vertical-align:-0.279em"> chosen such that <img class="inline-scan" src="../scans/reflow-bands/p0635/b002-1.png" alt="Printed notation, page 610" width="749" height="88" style="width:8.940em;height:auto;vertical-align:-0.256em">

<img class="inline-scan" src="../../scans/p0635/i003.png" alt="Original inline notation, page 610" width="343" height="80" style="width:4.035em;height:auto;vertical-align:-0.247em"> *Trigonometric Approximation of Fourier*

*Polynomials by Arithmetical Means*

The theorem <img class="inline-scan" src="../../scans/p0635/i004.png" alt="Original inline notation, page 610" width="94" height="81" style="width:1.128em;height:auto;vertical-align:-0.240em"> of Section <img class="inline-scan" src="../../scans/p0635/i005.png" alt="Original inline notation, page 610" width="146" height="62" style="width:1.752em;height:auto;vertical-align:-0.036em"> can be proved very simply by a direct and rather explicit construction of the approximating polynomial, which is provided by the following remarkable theorem of <img class="inline-scan" src="../scans/reflow-bands/p0635/b003-0.png" alt="Printed notation, page 610" width="72" height="63" style="width:0.864em;height:auto;vertical-align:-0.017em"> Fejer.

<img class="inline-scan" src="../scans/reflow-bands/p0635/b003-1.png" alt="Printed notation, page 610" width="1067" height="87" style="width:13.478em;height:auto;vertical-align:-0.308em"> <em>Fourier polynomial</em> <img class="inline-scan" src="../scans/reflow-bands/p0635/b003-2.png" alt="Printed notation, page 610" width="152" height="85" style="width:1.920em;height:auto;vertical-align:-0.296em"> <em>periodic</em> <img class="inline-scan" src="../scans/reflow-bands/p0635/b003-3.png" alt="Printed notation, page 610" width="144" height="44" style="width:1.819em;height:auto;vertical-align:-0.030em"> <em>tinuous function</em> <img class="inline-scan" src="../scans/reflow-bands/p0635/b003-4.png" alt="Printed notation, page 610" width="173" height="87" style="width:2.185em;height:auto;vertical-align:-0.321em"> <em>then</em> <img class="inline-scan" src="../scans/reflow-bands/p0635/b003-5.png" alt="Printed notation, page 610" width="103" height="64" style="width:1.301em;height:auto;vertical-align:-0.030em"> <em>arithmetical mean</em>

[![Original typesetting, page 610](../scans/reflow-bands/p0635/b003-6.png)](../scans/reflow-bands/p0635/b003-6.png)

<em>converges uniformly</em> <img class="inline-scan" src="../scans/reflow-bands/p0635/b003-7.png" alt="Printed notation, page 610" width="659" height="87" style="width:8.324em;height:auto;vertical-align:-0.320em">

The theorem guarantees convergence by averaging out whatever disturbing oscillations might occur in the ordinary Fourier approximation.

[![Original typesetting on page 610, passage 4](../../scans/p0635/b004.png)](../../scans/p0635/b004.png)

occurring there is replaced here by the positive "Fejer kernel"

[![Original typesetting on page 610, passage 5](../../scans/p0635/b005.png)](../../scans/p0635/b005.png)

by using the addition formulas for the cosine. We thus obtain the formula

[![Original typesetting on page 610, passage 6](../../scans/p0635/b006.png)](../../scans/p0635/b006.png)

<a id="page-636"></a>

## Page 611

[Original page](../../scans/p0636.png)

[![Original typesetting on page 611, passage 1](../../scans/p0636/b001.png)](../../scans/p0636/b001.png)

it follows that

[![Original typesetting on page 611, passage 2](../../scans/p0636/b002.png)](../../scans/p0636/b002.png)

and hence

[![Original typesetting on page 611, passage 3](../../scans/p0636/b003.png)](../../scans/p0636/b003.png)

For any positive <img class="inline-scan" src="../scans/reflow-inline/p0636/i001-2.png" alt="Original printed text, page 611" width="37" height="86" style="width:0.440em;height:auto;vertical-align:-0.285em">

[![Original typesetting on page 611, passage 4](../../scans/p0636/b004.png)](../../scans/p0636/b004.png)

Now for <img class="inline-scan" src="../../scans/p0636/i002.png" alt="Original inline notation, page 611" width="151" height="85" style="width:1.794em;height:auto;vertical-align:-0.297em"> continuous the continuity is uniform and we can choose a <img class="inline-scan" src="../scans/reflow-bands/p0636/b005-0.png" alt="Printed notation, page 611" width="38" height="65" style="width:0.451em;height:auto;vertical-align:-0.041em"> such that <img class="inline-scan" src="../scans/reflow-bands/p0636/b005-1.png" alt="Printed notation, page 611" width="815" height="88" style="width:9.683em;height:auto;vertical-align:-0.302em"> for all <img class="inline-scan" src="../scans/reflow-bands/p0636/b005-2.png" alt="Printed notation, page 611" width="478" height="80" style="width:5.679em;height:auto;vertical-align:-0.183em"> and for <img class="inline-scan" src="../scans/reflow-bands/p0636/b005-3.png" alt="Printed notation, page 611" width="773" height="87" style="width:9.184em;height:auto;vertical-align:-0.278em"> bounded, say <img class="inline-scan" src="../scans/reflow-bands/p0636/b005-4.png" alt="Printed notation, page 611" width="333" height="87" style="width:3.956em;height:auto;vertical-align:-0.254em"> Since from its definition

[![Original typesetting, page 611](../scans/reflow-bands/p0636/b005-5.png)](../scans/reflow-bands/p0636/b005-5.png)

we find using <img class="inline-scan" src="../scans/reflow-bands/p0636/b005-6.png" alt="Printed notation, page 611" width="236" height="83" style="width:2.804em;height:auto;vertical-align:-0.231em"> that

[![Original typesetting, page 611](../scans/reflow-bands/p0636/b005-7.png)](../scans/reflow-bands/p0636/b005-7.png)

<a id="page-637"></a>

## Page 612

[Original page](../../scans/p0637.png)

Clearly,

[![Original typesetting, page 612](../scans/reflow-bands/p0637/b001-0.png)](../scans/reflow-bands/p0637/b001-0.png)

for <i>n</i> sufficiently large, and the theorem is proved.

<img class="inline-scan" src="../../scans/p0637/i002.png" alt="Original inline notation, page 612" width="97" height="62" style="width:1.141em;height:auto;vertical-align:-0.012em"> *Approximation in the Mean and Parseval's Relation*

The proximity of two functions <img class="inline-scan" src="../scans/reflow-bands/p0637/b002-0.png" alt="Printed notation, page 612" width="459" height="86" style="width:5.400em;height:auto;vertical-align:-0.274em"> in a closed interval <img class="inline-scan" src="../scans/reflow-bands/p0637/b002-1.png" alt="Printed notation, page 612" width="41" height="61" style="width:0.482em;height:auto;vertical-align:-0.027em"> in which they are continuous can be measured with a view to uniform convergence by the maximum value of <img class="inline-scan" src="../scans/reflow-inline/p0637/i005-2.png" alt="Original printed text, page 612" width="436" height="83" style="width:5.129em;height:auto;vertical-align:-0.259em"> Calling the maximum absolute value of a continuous function <img class="inline-scan" src="../scans/reflow-inline/p0637/i009-2.png" alt="Original printed text, page 612" width="142" height="84" style="width:1.671em;height:auto;vertical-align:-0.247em"> in <i>I</i> its <i>maximum norm,</i> we can express the uniform convergence of a sequence of functions <img class="inline-scan" src="../../scans/p0637/i011.png" alt="Original inline notation, page 612" width="79" height="84" style="width:0.929em;height:auto;vertical-align:-0.259em"> to a function <img class="inline-scan" src="../scans/reflow-inline/p0637/i012-2.png" alt="Original printed text, page 612" width="57" height="85" style="width:0.671em;height:auto;vertical-align:-0.282em"> as <img class="inline-scan" src="../scans/reflow-inline/p0637/i012-4.png" alt="Original printed text, page 612" width="245" height="85" style="width:2.882em;height:auto;vertical-align:-0.282em"> by saying that the maximum norm of the difference <img class="inline-scan" src="../scans/reflow-inline/p0637/i016-2.png" alt="Original printed text, page 612" width="232" height="85" style="width:2.729em;height:auto;vertical-align:-0.224em"> or also of <img class="inline-scan" src="../scans/reflow-inline/p0637/i017-2.png" alt="Original printed text, page 612" width="281" height="84" style="width:3.306em;height:auto;vertical-align:-0.224em"> tends to zero.

For Fourier approximations (as well as for other important mathematical theories outside the scope of this volume) it is natural to consider another measure or "norm" for the deviation between two functions, or what is sufficient, for the "distance" of a function <img class="inline-scan" src="../../scans/p0637/i019.png" alt="Original inline notation, page 612" width="142" height="83" style="width:1.671em;height:auto;vertical-align:-0.235em"> from the function identically zero. This is the "quadratic mean" or the *"mean square norm"* <img class="inline-scan" src="../../scans/p0637/i020.png" alt="Original inline notation, page 612" width="297" height="85" style="width:3.494em;height:auto;vertical-align:-0.212em"> defined by an average value

[![Original typesetting on page 612, passage 3](../../scans/p0637/b003.png)](../../scans/p0637/b003.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0637/i021-2.png" alt="Original inline notation, page 612" width="24" height="63" style="width:0.282em;height:auto;vertical-align:-0.035em"> is the length of the interval <img class="inline-scan" src="../../scans/p0637/i022.png" alt="Original inline notation, page 612" width="50" height="60" style="width:0.588em;height:auto;vertical-align:-0.035em"> It is a cruder measure than the maximum norm insofar as its smallness does not mean necessarily that the function is small everywhere.

As an example, the norm of <img class="inline-scan" src="../scans/p0637/i023.png" alt="Original inline notation, page 612" width="76" height="54" style="width:0.894em;height:auto;vertical-align:0.000em"> over the interval <img class="inline-scan" src="../scans/p0637/i024.png" alt="Original inline notation, page 612" width="454" height="75" style="width:5.341em;height:auto;vertical-align:-0.188em"> has the value <img class="inline-scan" src="../scans/reflow-bands/p0637/b004-0.png" alt="Printed notation, page 612" width="404" height="88" style="width:4.753em;height:auto;vertical-align:-0.240em"> which can be made arbitrarily small by choosing <img class="inline-scan" src="../scans/reflow-bands/p0637/b004-1.png" alt="Printed notation, page 612" width="42" height="43" style="width:0.494em;height:auto;vertical-align:-0.017em"> sufficiently large whereas the function <img class="inline-scan" src="../../scans/p0637/i025.png" alt="Original inline notation, page 612" width="75" height="54" style="width:0.882em;height:auto;vertical-align:0.012em"> is equal to 1 for <img class="inline-scan" src="../scans/reflow-inline/p0637/i026-3.png" alt="Original inline notation, page 612" width="225" height="61" style="width:2.647em;height:auto;vertical-align:-0.012em">

If the quadratic norm <img class="inline-scan" src="../scans/reflow-inline/p0637/i028-2.png" alt="Original printed text, page 612" width="315" height="85" style="width:3.706em;height:auto;vertical-align:-0.259em"> tends to zero as <img class="inline-scan" src="../scans/reflow-inline/p0637/i029-2.png" alt="Original printed text, page 612" width="267" height="75" style="width:3.141em;height:auto;vertical-align:-0.118em"> then we say that <img class="inline-scan" src="../scans/reflow-inline/p0637/i031-2.png" alt="Original printed text, page 612" width="79" height="84" style="width:0.929em;height:auto;vertical-align:-0.235em"> tends to <img class="inline-scan" src="../scans/reflow-inline/p0637/i032-2.png" alt="Original printed text, page 612" width="60" height="84" style="width:0.706em;height:auto;vertical-align:-0.235em"> in the quadratic mean.

The quadratic norm can be usefully denoted as "distance" because of the so-called triangle inequality, corresponding to that valid for numbers (see <img class="inline-scan" src="../scans/reflow-inline/p0637/i033-2.png" alt="Original inline notation, page 612" width="234" height="85" style="width:2.753em;height:auto;vertical-align:-0.235em"> This inequality <img class="inline-scan" src="../scans/p0637/i034.png" alt="Original inline notation, page 612" width="740" height="87" style="width:8.706em;height:auto;vertical-align:-0.247em"> for two functions <img class="inline-scan" src="../scans/reflow-bands/p0637/b005-0.png" alt="Printed notation, page 612" width="281" height="85" style="width:3.306em;height:auto;vertical-align:-0.275em"> follows immediately: applying the inequality <img class="inline-scan" src="../scans/reflow-bands/p0637/b005-1.png" alt="Printed notation, page 612" width="570" height="87" style="width:6.706em;height:auto;vertical-align:-0.264em">

[![Original typesetting, page 612](../scans/reflow-bands/p0637/b005-2.png)](../scans/reflow-bands/p0637/b005-2.png)

<a id="page-638"></a>

## Page 613

[Original page](../../scans/p0638.png)

[![Original typesetting on page 613, passage 1](../../scans/p0638/b001.png)](../../scans/p0638/b001.png)

With these concepts we may illuminate Bessel's inequality of Section <img class="inline-scan" src="../../scans/p0638/i001.png" alt="Original inline notation, page 613" width="166" height="62" style="width:1.992em;height:auto;vertical-align:0.000em"> We show first: The closest approximation in the mean to a given

[![Original typesetting on page 613, passage 2](../../scans/p0638/b002.png)](../../scans/p0638/b002.png)

freedom of the choice of the coefficients <img class="inline-scan" src="../../scans/p0638/i002.png" alt="Original inline notation, page 613" width="180" height="86" style="width:2.160em;height:auto;vertical-align:-0.276em"> is given by the Fourier

[![Original typesetting, page 613](../scans/reflow-bands/p0638/b003-0.png)](../scans/reflow-bands/p0638/b003-0.png)

mined from <img class="inline-scan" src="../scans/reflow-bands/p0638/b003-1.png" alt="Printed notation, page 613" width="61" height="85" style="width:0.732em;height:auto;vertical-align:-0.280em"> by the formulas <img class="inline-scan" src="../scans/reflow-bands/p0638/b003-2.png" alt="Printed notation, page 613" width="426" height="88" style="width:5.112em;height:auto;vertical-align:-0.292em"> respectively.

The proof, written in complex notation for brevity, is easily obtained using the orthogonality relations <img class="inline-scan" src="../../scans/p0638/i004.png" alt="Original inline notation, page 613" width="133" height="78" style="width:1.596em;height:auto;vertical-align:-0.204em"> in the interval <img class="inline-scan" src="../scans/reflow-inline/p0638/i005-1.png" alt="Original inline notation, page 613" width="434" height="78" style="width:5.208em;height:auto;vertical-align:-0.192em"> for the functions <img class="inline-scan" src="../scans/reflow-bands/p0638/b004-0.png" alt="Printed notation, page 613" width="148" height="66" style="width:1.776em;height:auto;vertical-align:-0.089em">

[![Original typesetting, page 613](../scans/reflow-bands/p0638/b004-1.png)](../scans/reflow-bands/p0638/b004-1.png)

<a id="page-639"></a>

## Page 614

[Original page](../../scans/p0639.png)

clearly, this last expression is minimized when the <img class="inline-scan" src="../../scans/p0639/i001.png" alt="Original inline notation, page 614" width="71" height="85" style="width:0.835em;height:auto;vertical-align:-0.282em"> are chosen as the Fourier coefficients at.; that is, for at. <img class="inline-scan" src="../../scans/p0639/i002.png" alt="Original inline notation, page 614" width="186" height="86" style="width:2.188em;height:auto;vertical-align:-0.282em"> or equivalently,

[![Original typesetting on page 614, passage 1](../../scans/p0639/b001.png)](../../scans/p0639/b001.png)

We can now prove *Parse val's theorem,* using the approximation results obtained above.

*Bessel's inequality*

[![Original typesetting on page 614, passage 2](../../scans/p0639/b002.png)](../../scans/p0639/b002.png)

However, according to our last result, the Fourier polynomial

[![Original typesetting on page 614, passage 3](../../scans/p0639/b003.png)](../../scans/p0639/b003.png)

On squaring the integrand as on <img class="inline-scan" src="../scans/p0639/i004.png" alt="Original inline notation, page 614" width="251" height="84" style="width:2.953em;height:auto;vertical-align:-0.294em"> we obtain the Parseval

[![Original typesetting on page 614, passage 4](../../scans/p0639/b004.png)](../../scans/p0639/b004.png)

Finally, we remark that Parseval's relation remains valid even if

[![Original typesetting on page 614, passage 5](../../scans/p0639/b005.png)](../../scans/p0639/b005.png)

### Appendix I {#chapter-08-s8}

### ∗ A.I.1 Stretching of the Period Interval. Fourier’s Integral Theorem {#chapter-08-s9}

The base interval <img class="inline-scan" src="../../scans/p0639/i005.png" alt="Original inline notation, page 614" width="463" height="72" style="width:5.447em;height:auto;vertical-align:-0.165em"> for our periodic functions could be

[![Original typesetting on page 614, passage 8](../../scans/p0639/b008.png)](../../scans/p0639/b008.png)

<a id="page-640"></a>

## Page 615

[Original page](../../scans/p0640.png)

<img class="inline-scan" src="../../scans/p0640/i001.png" alt="Original inline notation, page 615" width="345" height="83" style="width:4.019em;height:auto;vertical-align:-0.221em"> this interval of length <img class="inline-scan" src="../../scans/p0640/i002.png" alt="Original inline notation, page 615" width="97" height="60" style="width:1.130em;height:auto;vertical-align:0.000em"> is transformed into the interval <img class="inline-scan" src="../../scans/p0640/i003.png" alt="Original inline notation, page 615" width="485" height="73" style="width:5.650em;height:auto;vertical-align:-0.198em"> and a function <img class="inline-scan" src="../../scans/p0640/i004.png" alt="Original inline notation, page 615" width="154" height="85" style="width:1.794em;height:auto;vertical-align:-0.268em"> with the period <img class="inline-scan" src="../../scans/p0640/i005.png" alt="Original inline notation, page 615" width="96" height="61" style="width:1.118em;height:auto;vertical-align:-0.012em"> is transformed into a function <img class="inline-scan" src="../scans/reflow-bands/p0640/b001-0.png" alt="Printed notation, page 615" width="795" height="90" style="width:9.262em;height:auto;vertical-align:-0.272em"> with period <img class="inline-scan" src="../scans/reflow-bands/p0640/b001-1.png" alt="Printed notation, page 615" width="110" height="63" style="width:1.282em;height:auto;vertical-align:-0.015em"> The main theorem, written in the complex form <img class="inline-scan" src="../scans/reflow-bands/p0640/b001-2.png" alt="Printed notation, page 615" width="126" height="80" style="width:1.468em;height:auto;vertical-align:-0.225em"> formula <img class="inline-scan" src="../scans/reflow-bands/p0640/b001-3.png" alt="Printed notation, page 615" width="475" height="87" style="width:5.534em;height:auto;vertical-align:-0.295em"> implies

[![Original typesetting, page 615](../scans/reflow-bands/p0640/b001-4.png)](../scans/reflow-bands/p0640/b001-4.png)

and therefore by this transformation

[![Original typesetting on page 615, passage 2](../../scans/p0640/b002.png)](../../scans/p0640/b002.png)

where the variable of integration is replaced by <img class="inline-scan" src="../../scans/p0640/i006.png" alt="Original inline notation, page 615" width="334" height="85" style="width:3.891em;height:auto;vertical-align:-0.245em">

The relation <img class="inline-scan" src="../../scans/p0640/i007.png" alt="Original inline notation, page 615" width="134" height="81" style="width:1.561em;height:auto;vertical-align:-0.221em"> is valid for every function piecewise smooth in

[![Original typesetting on page 615, passage 3](../../scans/p0640/b003.png)](../../scans/p0640/b003.png)

This is Fourier's integral formula which will be proved rigorously in Volume <img class="inline-scan" src="../scans/reflow-inline/p0640/i008-2.png" alt="Original inline notation, page 615" width="62" height="62" style="width:0.722em;height:auto;vertical-align:-0.023em"> for a large class <img class="inline-scan" src="../scans/p0640/i009.png" alt="Original inline notation, page 615" width="489" height="84" style="width:5.697em;height:auto;vertical-align:-0.268em"> This formula can be written in a clearer symmetric form as a pair of reciprocal integral relations between a <img class="inline-scan" src="../../scans/p0640/i010.png" alt="Original inline notation, page 615" width="459" height="85" style="width:5.348em;height:auto;vertical-align:-0.291em"> and its "Fourier transform" <img class="inline-scan" src="../../scans/p0640/i011.png" alt="Original inline notation, page 615" width="177" height="79" style="width:2.062em;height:auto;vertical-align:-0.198em">

[![Original typesetting on page 615, passage 4](../../scans/p0640/b004.png)](../../scans/p0640/b004.png)

Fourier's integral formula <img class="inline-scan" src="../../scans/p0640/i012.png" alt="Original inline notation, page 615" width="133" height="81" style="width:1.550em;height:auto;vertical-align:-0.221em"> can be written in a form which does not involve the use of imaginary exponents. We only have to make use of the expressions

[![Original typesetting on page 615, passage 5](../../scans/p0640/b005.png)](../../scans/p0640/b005.png)

<a id="page-641"></a>

## Page 616

[Original page](../../scans/p0641.png)

[![Original typesetting on page 616, passage 1](../../scans/p0641/b001.png)](../../scans/p0641/b001.png)

term makes no contribution, whereas integrating the cosine term yields twice the value obtained from integrating from 0 to <img class="inline-scan" src="../scans/reflow-inline/p0641/i001-3.png" alt="Original inline notation, page 616" width="89" height="61" style="width:1.090em;height:auto;vertical-align:-0.049em"> Hence

[![Original typesetting on page 616, passage 2](../../scans/p0641/b002.png)](../../scans/p0641/b002.png)

### ∗ A.I.2 Gibb’s Phenomenon at Points of Discontinuity {#chapter-08-s10}

The nature of the convergence of the Fourier series in the vicinity of a jump discontinuity exhibits a remarkable feature which Gibbs discovered by examining the graphs of the Fourier polynomials

[![Original typesetting on page 616, passage 4](../../scans/p0641/b004.png)](../../scans/p0641/b004.png)

As already emphasized in Chapter <img class="inline-scan" src="../../scans/p0641/i002.png" alt="Original inline notation, page 616" width="288" height="83" style="width:3.527em;height:auto;vertical-align:-0.282em"> the nonuniform convergence of a convergent sequence in the vicinity of a discontinuity of the limit

[![Original typesetting on page 616, passage 5](../../scans/p0641/b005.png)](../../scans/p0641/b005.png)

function can be visualized by the way the continuous graphs of the approximating functions fail to approach the discontinuous graph of the limit function.

In Fourier expansions these graphs do not simply approach the graph <img class="inline-scan" src="../scans/reflow-bands/p0641/b006-0.png" alt="Printed notation, page 616" width="232" height="87" style="width:2.841em;height:auto;vertical-align:-0.299em"> supplemented by vertical connecting segments <img class="inline-scan" src="../scans/reflow-bands/p0641/b006-1.png" alt="Printed notation, page 616" width="210" height="72" style="width:2.571em;height:auto;vertical-align:-0.115em"> joining the two end points at the jump <img class="inline-scan" src="../scans/reflow-bands/p0641/b006-2.png" alt="Printed notation, page 616" width="368" height="86" style="width:4.506em;height:auto;vertical-align:-0.286em"> Instead, the graphs of <img class="inline-scan" src="../scans/reflow-bands/p0641/b006-3.png" alt="Printed notation, page 616" width="85" height="79" style="width:1.041em;height:auto;vertical-align:-0.237em">

[![Original typesetting, page 616](../scans/reflow-bands/p0641/b006-4.png)](../scans/reflow-bands/p0641/b006-4.png)

either side by about <img class="inline-scan" src="../../scans/p0641/i005.png" alt="Original inline notation, page 616" width="118" height="79" style="width:1.442em;height:auto;vertical-align:-0.232em"> of the total height of the jump. Thus the approximating graphs do approximate the graph <img class="inline-scan" src="../scans/reflow-bands/p0641/b007-0.png" alt="Printed notation, page 616" width="231" height="85" style="width:2.823em;height:auto;vertical-align:-0.273em"> augmented by a vertical line segment at <img class="inline-scan" src="../../scans/p0641/i006.png" alt="Original inline notation, page 616" width="226" height="74" style="width:2.767em;height:auto;vertical-align:-0.159em"> not only connecting the two points on the graph of <img class="inline-scan" src="../scans/reflow-inline/p0641/i007-2.png" alt="Original printed text, page 616" width="156" height="85" style="width:1.908em;height:auto;vertical-align:-0.306em"> but overshooting this connecting line <img class="inline-scan" src="../scans/reflow-inline/p0641/i010-2.png" alt="Original printed text, page 616" width="309" height="88" style="width:3.780em;height:auto;vertical-align:-0.281em"> at both ends; see Figs. <img class="inline-scan" src="../scans/reflow-bands/p0641/b008-0.png" alt="Printed notation, page 616" width="1043" height="87" style="width:12.698em;height:auto;vertical-align:-0.297em">

The mathematical analysis of this situation is simple and need be discussed only for the discontinuity of the function <img class="inline-scan" src="../../scans/p0641/i011.png" alt="Original inline notation, page 616" width="138" height="79" style="width:1.690em;height:auto;vertical-align:-0.220em"> of Section <img class="inline-scan" src="../../scans/p0641/i012.png" alt="Original inline notation, page 616" width="149" height="64" style="width:1.824em;height:auto;vertical-align:-0.012em"> to which all jump discontinuities were reduced on <img class="inline-scan" src="../scans/p0641/i013.png" alt="Original inline notation, page 616" width="236" height="84" style="width:2.890em;height:auto;vertical-align:-0.269em">

[![Original typesetting on page 616, passage 9](../../scans/p0641/b009.png)](../../scans/p0641/b009.png)

By integration of formula <img class="inline-scan" src="../../scans/p0641/i014.png" alt="Original inline notation, page 616" width="420" height="83" style="width:5.143em;height:auto;vertical-align:-0.269em"> we find that

[![Original typesetting on page 616, passage 10](../../scans/p0641/b010.png)](../../scans/p0641/b010.png)

<a id="page-642"></a>

## Page 617

[Original page](../../scans/p0642.png)

[![Original typesetting on page 617, passage 1](../../scans/p0642/b001.png)](../../scans/p0642/b001.png)

and has a sectionally continuous first derivative the lemma on <img class="inline-scan" src="../scans/p0642/i001.png" alt="Original inline notation, page 617" width="218" height="81" style="width:2.540em;height:auto;vertical-align:-0.245em"> implies that <img class="inline-scan" src="../scans/reflow-bands/p0642/b002-0.png" alt="Printed notation, page 617" width="588" height="83" style="width:6.850em;height:auto;vertical-align:-0.238em"> tends to zero uniformly for <img class="inline-scan" src="../scans/reflow-bands/p0642/b002-1.png" alt="Printed notation, page 617" width="406" height="72" style="width:4.730em;height:auto;vertical-align:-0.086em"> Moreover,

[![Original typesetting, page 617](../scans/reflow-bands/p0642/b002-2.png)](../scans/reflow-bands/p0642/b002-2.png)

convergence, however, is not uniform. Clearly, the derivative of

[![Original typesetting on page 617, passage 3](../../scans/p0642/b003.png)](../../scans/p0642/b003.png)

It is easily seen that more precisely <img class="inline-scan" src="../../scans/p0642/i002.png" alt="Original inline notation, page 617" width="174" height="79" style="width:2.027em;height:auto;vertical-align:-0.210em"> has minima at the points <img class="inline-scan" src="../../scans/p0642/i003.png" alt="Original inline notation, page 617" width="453" height="59" style="width:5.278em;height:auto;vertical-align:-0.186em"> and maxima at <img class="inline-scan" src="../../scans/p0642/i004.png" alt="Original inline notation, page 617" width="380" height="57" style="width:4.427em;height:auto;vertical-align:-0.163em"> Moreover, the values of <img class="inline-scan" src="../../scans/p0642/i005.png" alt="Original inline notation, page 617" width="80" height="60" style="width:0.932em;height:auto;vertical-align:-0.163em"> at the minimum points form an increasing sequence. Thus <img class="inline-scan" src="../../scans/p0642/i006.png" alt="Original inline notation, page 617" width="172" height="80" style="width:2.004em;height:auto;vertical-align:-0.198em"> has as its "absolute" minimum for positive <img class="inline-scan" src="../../scans/p0642/i007.png" alt="Original inline notation, page 617" width="41" height="39" style="width:0.478em;height:auto;vertical-align:-0.012em"> the value

[![Original typesetting on page 617, passage 4](../../scans/p0642/b004.png)](../../scans/p0642/b004.png)

For large <img class="inline-scan" src="../../scans/p0642/i008.png" alt="Original inline notation, page 617" width="40" height="41" style="width:0.466em;height:auto;vertical-align:0.012em"> the remainder <img class="inline-scan" src="../../scans/p0642/i009.png" alt="Original inline notation, page 617" width="66" height="58" style="width:0.769em;height:auto;vertical-align:-0.198em"> is approximately equal to <img class="inline-scan" src="../../scans/p0642/i010.png" alt="Original inline notation, page 617" width="97" height="60" style="width:1.130em;height:auto;vertical-align:-0.198em"> Hence for large <i>n</i> the approximating polynomial <img class="inline-scan" src="../../scans/p0642/i012.png" alt="Original inline notation, page 617" width="83" height="77" style="width:0.967em;height:auto;vertical-align:-0.198em"> exceeds the function <img class="inline-scan" src="../scans/reflow-inline/p0642/i013-1.png" alt="Original inline notation, page 617" width="46" height="84" style="width:0.536em;height:auto;vertical-align:-0.245em"> by about <img class="inline-scan" src="../scans/reflow-inline/p0642/i014-2.png" alt="Original inline notation, page 617" width="314" height="82" style="width:3.659em;height:auto;vertical-align:-0.221em"> that is, by about <img class="inline-scan" src="../../scans/p0642/i015.png" alt="Original inline notation, page 617" width="119" height="79" style="width:1.386em;height:auto;vertical-align:-0.221em"> of the difference of the limiting values of the function at the origin from the right and left. Thus the oscillating branches of the graph of <img class="inline-scan" src="../scans/p0642/i016.png" alt="Original inline notation, page 617" width="179" height="81" style="width:2.085em;height:auto;vertical-align:-0.210em"> indeed overshoot the height of the graph of <img class="inline-scan" src="../../scans/p0642/i017.png" alt="Original inline notation, page 617" width="140" height="82" style="width:1.631em;height:auto;vertical-align:-0.210em"> and exhibit the limit phenomenon described above.

It is easily seen that the Fejer mean values of the sums <img class="inline-scan" src="../../scans/p0642/i018.png" alt="Original inline notation, page 617" width="180" height="80" style="width:2.097em;height:auto;vertical-align:-0.210em"> are free from <img class="inline-scan" src="../scans/reflow-bands/p0642/b005-0.png" alt="Printed notation, page 617" width="234" height="66" style="width:2.726em;height:auto;vertical-align:-0.027em"> phenomenon.

<a id="page-643"></a>

## Page 618

[Original page](../../scans/p0643.png)

### ∗ A.I.3 Integration of Fourier Series {#chapter-08-s11}

In general, as we have seen <img class="inline-scan" src="../scans/p0643/i001.png" alt="Original inline notation, page 618" width="281" height="85" style="width:3.372em;height:auto;vertical-align:-0.276em"> an infinite series can be integrated term by term if it is uniformly convergent. However, for Fourier series, we have the remarkable result that termwise integration is always possible. We state: <img class="inline-scan" src="../scans/p0643/i002.png" alt="Original inline notation, page 618" width="362" height="84" style="width:4.338em;height:auto;vertical-align:-0.264em"> *sectionally continuous function in* <img class="inline-scan" src="../scans/p0643/i003.png" alt="Original inline notation, page 618" width="465" height="73" style="width:5.525em;height:auto;vertical-align:-0.202em"> *having the formal Fourier expansion*

[![Original typesetting on page 618, passage 2](../../scans/p0643/b002.png)](../../scans/p0643/b002.png)

<img class="inline-scan" src="../scans/p0643/i004.png" alt="Original inline notation, page 618" width="72" height="40" style="width:0.855em;height:auto;vertical-align:-0.012em"> *the Fourier series can be integrated termwise. Moreover, the series* <img class="inline-scan" src="../scans/p0643/i005.png" alt="Original inline notation, page 618" width="79" height="42" style="width:0.939em;height:auto;vertical-align:-0.024em"> *the right converges uniformly in* <img class="inline-scan" src="../../scans/p0643/i006.png" alt="Original inline notation, page 618" width="68" height="57" style="width:0.808em;height:auto;vertical-align:-0.214em"> *for fixed* <img class="inline-scan" src="../../scans/p0643/i007.png" alt="Original inline notation, page 618" width="89" height="57" style="width:1.057em;height:auto;vertical-align:-0.202em">

The remarkable part of this theorem is that not only do we not need to assume the uniform convergence of the series but also we do not even need to make use of its convergence.

To prove the theorem, define as on <img class="inline-scan" src="../scans/p0643/i008.png" alt="Original inline notation, page 618" width="221" height="83" style="width:2.652em;height:auto;vertical-align:-0.288em">

[![Original typesetting, page 618](../scans/reflow-bands/p0643/b003-0.png)](../scans/reflow-bands/p0643/b003-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0643/b003-1.png" alt="Printed notation, page 618" width="149" height="82" style="width:1.788em;height:auto;vertical-align:-0.257em"> is continuous and has a sectionally continuous derivative; moreover, it satisfies the condition <img class="inline-scan" src="../scans/reflow-bands/p0643/b003-2.png" alt="Printed notation, page 618" width="702" height="81" style="width:8.424em;height:auto;vertical-align:-0.221em"> so that it stays continuous when it is periodically extended. Thus the Fourier series

[![Original typesetting on page 618, passage 4](../../scans/p0643/b004.png)](../../scans/p0643/b004.png)

of <i>F</i>(<i>x</i>) converges uniformly to <img class="inline-scan" src="../../scans/p0643/i011.png" alt="Original inline notation, page 618" width="167" height="79" style="width:2.004em;height:auto;vertical-align:-0.216em"> Using integration by parts, we obtain for <img class="inline-scan" src="../scans/reflow-bands/p0643/b005-0.png" alt="Printed notation, page 618" width="221" height="76" style="width:2.652em;height:auto;vertical-align:-0.185em"> the values

[![Original typesetting, page 618](../scans/reflow-bands/p0643/b005-1.png)](../scans/reflow-bands/p0643/b005-1.png)

for the Fourier coefficients. Therefore the series

[![Original typesetting on page 618, passage 6](../../scans/p0643/b006.png)](../../scans/p0643/b006.png)

<a id="page-644"></a>

## Page 619

[Original page](../../scans/p0644.png)

[![Original typesetting on page 619, passage 1](../../scans/p0644/b001.png)](../../scans/p0644/b001.png)

as was asserted.

### Appendix II {#chapter-08-s12}

### ∗ A.II.1 Bernoulli Polynomials and Their Applications {#chapter-08-s13}

<img class="inline-scan" src="../../scans/p0644/i001.png" alt="Original inline notation, page 619" width="61" height="41" style="width:0.739em;height:auto;vertical-align:-0.012em"> *Definition and Fourier Expansion*

In the derivation of the Taylor series <img class="inline-scan" src="../../scans/p0644/i002.png" alt="Original inline notation, page 619" width="285" height="84" style="width:3.490em;height:auto;vertical-align:-0.282em"> the polynomials

[![Original typesetting on page 619, passage 4](../../scans/p0644/b004.png)](../../scans/p0644/b004.png)

sequence of these polynomials is characterized by the conditions that every polynomial <img class="inline-scan" src="../../scans/p0644/i003.png" alt="Original inline notation, page 619" width="159" height="80" style="width:1.947em;height:auto;vertical-align:-0.269em"> is a primitive function of <img class="inline-scan" src="../../scans/p0644/i004.png" alt="Original inline notation, page 619" width="109" height="76" style="width:1.335em;height:auto;vertical-align:-0.233em"> that is, <img class="inline-scan" src="../../scans/p0644/i005.png" alt="Original inline notation, page 619" width="351" height="86" style="width:4.298em;height:auto;vertical-align:-0.306em"> <img class="inline-scan" src="../scans/reflow-bands/p0644/b005-0.png" alt="Printed notation, page 619" width="208" height="81" style="width:2.538em;height:auto;vertical-align:-0.211em"> and moreover, <img class="inline-scan" src="../scans/reflow-bands/p0644/b005-1.png" alt="Printed notation, page 619" width="892" height="81" style="width:10.884em;height:auto;vertical-align:-0.224em">

We now construct another remarkable sequence of polynomials, by successive integration, the *Bernoulli polynomials,* which we shall then extend as periodic functions and expand in Fourier series.

The Bernoulli polynomials <img class="inline-scan" src="../scans/reflow-inline/p0644/i006-1.png" alt="Original inline notation, page 619" width="198" height="85" style="width:2.425em;height:auto;vertical-align:-0.257em"> for <img class="inline-scan" src="../scans/reflow-inline/p0644/i006-3.png" alt="Original inline notation, page 619" width="394" height="85" style="width:4.825em;height:auto;vertical-align:-0.257em"> are recursively defined by the following relations:

[![Original typesetting, page 619](../scans/reflow-bands/p0644/b006-0.png)](../scans/reflow-bands/p0644/b006-0.png)

For known <img class="inline-scan" src="../scans/reflow-bands/p0644/b006-1.png" alt="Printed notation, page 619" width="525" height="86" style="width:6.429em;height:auto;vertical-align:-0.212em"> condition <img class="inline-scan" src="../scans/reflow-bands/p0644/b006-2.png" alt="Printed notation, page 619" width="178" height="81" style="width:2.180em;height:auto;vertical-align:-0.188em"> determines <img class="inline-scan" src="../scans/reflow-bands/p0644/b006-3.png" alt="Printed notation, page 619" width="86" height="86" style="width:1.053em;height:auto;vertical-align:-0.212em"> within an arbitrary constant of integration; this constant is then completely fixed by the condition <img class="inline-scan" src="../../scans/p0644/i007.png" alt="Original inline notation, page 619" width="193" height="78" style="width:2.363em;height:auto;vertical-align:-0.220em"> We see immediately by induction that <img class="inline-scan" src="../../scans/p0644/i008.png" alt="Original inline notation, page 619" width="84" height="83" style="width:1.029em;height:auto;vertical-align:-0.220em"> is a polynomial of the <img class="inline-scan" src="../../scans/p0644/i009.png" alt="Original inline notation, page 619" width="112" height="62" style="width:1.371em;height:auto;vertical-align:-0.012em"> order with coefficients that are rational numbers. The first Bernoulli polynomials are easily calculated:

[![Original typesetting on page 619, passage 7](../../scans/p0644/b007.png)](../../scans/p0644/b007.png)

For <img class="inline-scan" src="../scans/reflow-inline/p0644/i010-2.png" alt="Original printed text, page 619" width="227" height="73" style="width:2.780em;height:auto;vertical-align:-0.147em"> we have by <img class="inline-scan" src="../scans/reflow-inline/p0644/i011-2.png" alt="Original printed text, page 619" width="259" height="84" style="width:3.171em;height:auto;vertical-align:-0.269em">

[![Original typesetting on page 619, passage 8](../../scans/p0644/b008.png)](../../scans/p0644/b008.png)

<a id="page-645"></a>

## Page 620

[Original page](../../scans/p0645.png)

Therefore the polynomials <img class="inline-scan" src="../../scans/p0645/i001.png" alt="Original inline notation, page 620" width="84" height="83" style="width:0.979em;height:auto;vertical-align:-0.198em"> may be extended from the basic interval <img class="inline-scan" src="../scans/reflow-bands/p0645/b001-0.png" alt="Printed notation, page 620" width="370" height="78" style="width:4.311em;height:auto;vertical-align:-0.226em"> to all <img class="inline-scan" src="../scans/reflow-bands/p0645/b001-1.png" alt="Printed notation, page 620" width="43" height="42" style="width:0.501em;height:auto;vertical-align:-0.005em"> as continuous periodic functions <img class="inline-scan" src="../scans/reflow-bands/p0645/b001-2.png" alt="Printed notation, page 620" width="182" height="83" style="width:2.120em;height:auto;vertical-align:-0.273em"> with the period 1, the so-called Bernoulli functions, whereas the function <img class="inline-scan" src="../../scans/p0645/i003.png" alt="Original inline notation, page 620" width="173" height="81" style="width:2.016em;height:auto;vertical-align:-0.233em">

[![Original typesetting on page 620, passage 2](../../scans/p0645/b002.png)](../../scans/p0645/b002.png)

By means of successive integration, we obtain then

[![Original typesetting on page 620, passage 3](../../scans/p0645/b003.png)](../../scans/p0645/b003.png)

In the original interval <img class="inline-scan" src="../../scans/p0645/i004.png" alt="Original inline notation, page 620" width="367" height="76" style="width:4.276em;height:auto;vertical-align:-0.175em"> the periodic functions <img class="inline-scan" src="../scans/reflow-inline/p0645/i005-1.png" alt="Original inline notation, page 620" width="167" height="82" style="width:1.946em;height:auto;vertical-align:-0.221em"> are identical with the Bernoulli polynomials <img class="inline-scan" src="../../scans/p0645/i006.png" alt="Original inline notation, page 620" width="186" height="85" style="width:2.167em;height:auto;vertical-align:-0.221em">

For <i>n</i>, even <img class="inline-scan" src="../scans/reflow-inline/p0645/i007-4.png" alt="Original inline notation, page 620" width="85" height="77" style="width:0.990em;height:auto;vertical-align:-0.198em"> is an even function, for <i>n</i> odd <img class="inline-scan" src="../scans/reflow-inline/p0645/i008-3.png" alt="Original inline notation, page 620" width="85" height="80" style="width:0.990em;height:auto;vertical-align:-0.198em"> is odd; equivalently

[![Original typesetting on page 620, passage 4](../../scans/p0645/b004.png)](../../scans/p0645/b004.png)

The constant terms in the successive Bernoulli polynomials form a noteworthy sequence of rational numbers

[![Original typesetting on page 620, passage 5](../../scans/p0645/b005.png)](../../scans/p0645/b005.png)

We obtain immediately from the Fourier expansion

[![Original typesetting, page 620](../scans/reflow-bands/p0645/b006-0.png)](../scans/reflow-bands/p0645/b006-0.png)

Furthermore, <img class="inline-scan" src="../scans/reflow-bands/p0645/b006-1.png" alt="Printed notation, page 620" width="379" height="85" style="width:4.416em;height:auto;vertical-align:-0.284em"> for even <img class="inline-scan" src="../scans/reflow-bands/p0645/b006-2.png" alt="Printed notation, page 620" width="293" height="75" style="width:3.414em;height:auto;vertical-align:-0.168em"> the signs of <img class="inline-scan" src="../scans/reflow-bands/p0645/b006-3.png" alt="Printed notation, page 620" width="119" height="80" style="width:1.386em;height:auto;vertical-align:-0.203em"> alternate.

In place of the numbers <img class="inline-scan" src="../../scans/p0645/i009.png" alt="Original inline notation, page 620" width="76" height="79" style="width:0.885em;height:auto;vertical-align:-0.210em"> which decrease rapidly with increasing <img class="inline-scan" src="../../scans/p0645/i010.png" alt="Original inline notation, page 620" width="62" height="54" style="width:0.722em;height:auto;vertical-align:-0.128em"> Jacob Bernoulli introduced the following somewhat more suitable numbers:

[![Original typesetting, page 620](../scans/reflow-bands/p0645/b007-0.png)](../scans/reflow-bands/p0645/b007-0.png)

which we call the <em>Bernoulli numbers.</em> (That the numbers <img class="inline-scan" src="../scans/reflow-bands/p0645/b007-1.png" alt="Printed notation, page 620" width="273" height="81" style="width:3.181em;height:auto;vertical-align:-0.179em"> <img class="inline-scan" src="../../scans/p0645/i011.png" alt="Original inline notation, page 620" width="397" height="79" style="width:4.625em;height:auto;vertical-align:-0.245em"> are identical with the Bernoulli numbers introduced on

<a id="page-646"></a>

## Page 621

[Original page](../../scans/p0646.png)

<img class="inline-scan" src="../scans/p0646/i001.png" alt="Original inline notation, page 621" width="219" height="83" style="width:2.628em;height:auto;vertical-align:-0.276em"> will become apparent later on.) In particular,

[![Original typesetting on page 621, passage 1](../../scans/p0646/b001.png)](../../scans/p0646/b001.png)

As a consequence of formula <img class="inline-scan" src="../../scans/p0646/i002.png" alt="Original inline notation, page 621" width="192" height="79" style="width:2.304em;height:auto;vertical-align:-0.216em"> we have in

[![Original typesetting on page 621, passage 2](../../scans/p0646/b002.png)](../../scans/p0646/b002.png)

an explicit representation of Riemann's <img class="inline-scan" src="../../scans/p0646/i003.png" alt="Original inline notation, page 621" width="525" height="87" style="width:6.300em;height:auto;vertical-align:-0.312em"> for integers <img class="inline-scan" src="../scans/reflow-inline/p0646/i004-1.png" alt="Original printed text, page 621" width="239" height="85" style="width:2.868em;height:auto;vertical-align:-0.276em"> (see <img class="inline-scan" src="../scans/reflow-inline/p0646/i004-3.png" alt="Original printed text, page 621" width="248" height="85" style="width:2.976em;height:auto;vertical-align:-0.276em"> by known numbers. For example, we obtain such striking formulas as

[![Original typesetting, page 621](../scans/reflow-bands/p0646/b003-0.png)](../scans/reflow-bands/p0646/b003-0.png)

As <img class="inline-scan" src="../scans/reflow-bands/p0646/b003-1.png" alt="Printed notation, page 621" width="270" height="58" style="width:3.240em;height:auto;vertical-align:-0.161em"> the numbers <img class="inline-scan" src="../scans/reflow-bands/p0646/b003-2.png" alt="Printed notation, page 621" width="377" height="82" style="width:4.524em;height:auto;vertical-align:-0.245em"> tend to zero and infinity, re-

[![Original typesetting, page 621](../scans/reflow-bands/p0646/b003-3.png)](../scans/reflow-bands/p0646/b003-3.png)

whereas <img class="inline-scan" src="../scans/reflow-bands/p0646/b003-4.png" alt="Printed notation, page 621" width="360" height="86" style="width:4.320em;height:auto;vertical-align:-0.268em"> Furthermore,

[![Original typesetting, page 621](../scans/reflow-bands/p0646/b003-5.png)](../scans/reflow-bands/p0646/b003-5.png)

as is seen easily, the right-hand side tends to infinity.

<img class="inline-scan" src="../../scans/p0646/i010.png" alt="Original inline notation, page 621" width="96" height="61" style="width:1.164em;height:auto;vertical-align:0.012em"> *Generating Function; the Taylor Series of*

*the Trigonometric and Hyperbolic Cotangent*

The Bernoulli numbers and polynomials lead in an elegant manner to the Taylor expansion of the cotangent and related functions. These expansions follow most easily by means of the so-called *generating*

<a id="page-647"></a>

## Page 622

[Original page](../../scans/p0647.png)

*function* of the Bernoulli functions, namely, the function

[![Original typesetting on page 622, passage 1](../../scans/p0647/b001.png)](../../scans/p0647/b001.png)

This is the power series in <img class="inline-scan" src="../../scans/p0647/i001.png" alt="Original inline notation, page 622" width="31" height="39" style="width:0.372em;height:auto;vertical-align:0.012em"> whose coefficients are the Bernoulli functions of the parameter <img class="inline-scan" src="../../scans/p0647/i002.png" alt="Original inline notation, page 622" width="42" height="50" style="width:0.504em;height:auto;vertical-align:-0.012em"> On the basis of the Fourier expansion of <img class="inline-scan" src="../scans/p0647/i003.png" alt="Original inline notation, page 622" width="195" height="83" style="width:2.340em;height:auto;vertical-align:-0.324em"> <img class="inline-scan" src="../../scans/p0647/i004.png" alt="Original inline notation, page 622" width="135" height="79" style="width:1.620em;height:auto;vertical-align:-0.228em"> we have the estimate

[![Original typesetting on page 622, passage 2](../../scans/p0647/b002.png)](../../scans/p0647/b002.png)

<img class="inline-scan" src="../scans/reflow-inline/p0647/i005-1.png" alt="Original inline notation, page 622" width="105" height="76" style="width:1.260em;height:auto;vertical-align:-0.168em"> all <i>t</i>, and <img class="inline-scan" src="../scans/reflow-inline/p0647/i005-5.png" alt="Original inline notation, page 622" width="237" height="76" style="width:2.844em;height:auto;vertical-align:-0.168em"> hence the absolute value of the <img class="inline-scan" src="../../scans/p0647/i006.png" alt="Original inline notation, page 622" width="115" height="63" style="width:1.380em;height:auto;vertical-align:-0.036em"> term of the series for <img class="inline-scan" src="../../scans/p0647/i007.png" alt="Original inline notation, page 622" width="209" height="81" style="width:2.508em;height:auto;vertical-align:-0.204em"> is less than <img class="inline-scan" src="../../scans/p0647/i008.png" alt="Original inline notation, page 622" width="369" height="84" style="width:4.428em;height:auto;vertical-align:-0.228em"> Thus for all <img class="inline-scan" src="../../scans/p0647/i009.png" alt="Original inline notation, page 622" width="24" height="50" style="width:0.288em;height:auto;vertical-align:-0.012em"> the radius of convergence of the power series in <img class="inline-scan" src="../../scans/p0647/i010.png" alt="Original inline notation, page 622" width="32" height="39" style="width:0.384em;height:auto;vertical-align:0.024em"> is at least <img class="inline-scan" src="../../scans/p0647/i011.png" alt="Original inline notation, page 622" width="110" height="73" style="width:1.320em;height:auto;vertical-align:-0.168em"> as one sees by comparison with the series

[![Original typesetting on page 622, passage 3](../../scans/p0647/b003.png)](../../scans/p0647/b003.png)

majorant series, independent of <img class="inline-scan" src="../../scans/p0647/i012.png" alt="Original inline notation, page 622" width="42" height="63" style="width:0.504em;height:auto;vertical-align:-0.168em"> it follows from the general theory (see <img class="inline-scan" src="../scans/reflow-inline/p0647/i013-2.png" alt="Original inline notation, page 622" width="242" height="85" style="width:2.904em;height:auto;vertical-align:-0.264em"> that the series converges uniformly for all <img class="inline-scan" src="../../scans/p0647/i014.png" alt="Original inline notation, page 622" width="42" height="51" style="width:0.504em;height:auto;vertical-align:-0.024em"> Thus it can be integrated termwise in this domain; it can also be differentiated termwise if the resulting series is also uniformly convergent. We use this fact to determine an explicit formula for <img class="inline-scan" src="../scans/reflow-bands/p0647/b004-0.png" alt="Printed notation, page 622" width="897" height="86" style="width:10.764em;height:auto;vertical-align:-0.292em"> wise differentiation with respect to <img class="inline-scan" src="../scans/reflow-bands/p0647/b004-1.png" alt="Printed notation, page 622" width="27" height="52" style="width:0.324em;height:auto;vertical-align:-0.016em"> yields formally for <img class="inline-scan" src="../scans/reflow-bands/p0647/b004-2.png" alt="Printed notation, page 622" width="356" height="72" style="width:4.272em;height:auto;vertical-align:-0.136em"> (for <img class="inline-scan" src="../scans/reflow-inline/p0647/i018-2.png" alt="Original inline notation, page 622" width="190" height="81" style="width:2.280em;height:auto;vertical-align:-0.216em"> or <img class="inline-scan" src="../scans/reflow-inline/p0647/i018-4.png" alt="Original inline notation, page 622" width="402" height="81" style="width:4.824em;height:auto;vertical-align:-0.216em"> has no derivative).

[![Original typesetting on page 622, passage 5](../../scans/p0647/b005.png)](../../scans/p0647/b005.png)

This series has the same form as the original and is certainly uniformly convergent, so that the termwise differentiation was justified. Hence for every fixed <img class="inline-scan" src="../scans/reflow-bands/p0647/b006-0.png" alt="Printed notation, page 622" width="32" height="41" style="width:0.384em;height:auto;vertical-align:0.032em"> with <img class="inline-scan" src="../scans/reflow-bands/p0647/b006-1.png" alt="Printed notation, page 622" width="290" height="79" style="width:3.480em;height:auto;vertical-align:-0.208em"> and for <img class="inline-scan" src="../scans/reflow-bands/p0647/b006-2.png" alt="Printed notation, page 622" width="381" height="75" style="width:4.572em;height:auto;vertical-align:-0.160em"> the generating function <img class="inline-scan" src="../scans/reflow-inline/p0647/i019-2.png" alt="Original inline notation, page 622" width="209" height="79" style="width:2.508em;height:auto;vertical-align:-0.204em"> obeys the differential equation <img class="inline-scan" src="../scans/reflow-inline/p0647/i020-1.png" alt="Original inline notation, page 622" width="571" height="82" style="width:6.852em;height:auto;vertical-align:-0.216em"> The general solution of this differentiated equation is <img class="inline-scan" src="../scans/reflow-inline/p0647/i021-1.png" alt="Original inline notation, page 622" width="320" height="78" style="width:3.840em;height:auto;vertical-align:-0.156em"> where <i>c</i> is

<a id="page-648"></a>

## Page 623

[Original page](../../scans/p0648.png)

a factor whose value depends on <img class="inline-scan" src="../../scans/p0648/i001.png" alt="Original inline notation, page 623" width="32" height="40" style="width:0.384em;height:auto;vertical-align:0.024em"> as parameter (see <img class="inline-scan" src="../scans/reflow-inline/p0648/i002-1.png" alt="Original inline notation, page 623" width="277" height="84" style="width:3.324em;height:auto;vertical-align:-0.276em"> To determine <img class="inline-scan" src="../scans/reflow-bands/p0648/b001-0.png" alt="Printed notation, page 623" width="55" height="56" style="width:0.660em;height:auto;vertical-align:-0.173em"> we integrate the series for <img class="inline-scan" src="../scans/reflow-bands/p0648/b001-1.png" alt="Printed notation, page 623" width="210" height="81" style="width:2.520em;height:auto;vertical-align:-0.221em"> with respect to <img class="inline-scan" src="../scans/reflow-bands/p0648/b001-2.png" alt="Printed notation, page 623" width="25" height="53" style="width:0.300em;height:auto;vertical-align:-0.041em"> between

[![Original typesetting, page 623](../scans/reflow-bands/p0648/b001-3.png)](../scans/reflow-bands/p0648/b001-3.png)

Letting <img class="inline-scan" src="../scans/reflow-inline/p0648/i003-2.png" alt="Original inline notation, page 623" width="190" height="85" style="width:2.280em;height:auto;vertical-align:-0.276em"> in this expression, we obtain the Taylor series for the

[![Original typesetting on page 623, passage 2](../../scans/p0648/b002.png)](../../scans/p0648/b002.png)

Since <img class="inline-scan" src="../scans/reflow-inline/p0648/i004-2.png" alt="Original printed text, page 623" width="336" height="85" style="width:4.032em;height:auto;vertical-align:-0.264em"> adding <img class="inline-scan" src="../scans/reflow-inline/p0648/i004-4.png" alt="Original printed text, page 623" width="72" height="85" style="width:0.864em;height:auto;vertical-align:-0.264em"> to both sides yields

[![Original typesetting on page 623, passage 3](../../scans/p0648/b003.png)](../../scans/p0648/b003.png)

Incidentally, this formula shows that the numbers <img class="inline-scan" src="../../scans/p0648/i006.png" alt="Original inline notation, page 623" width="432" height="81" style="width:5.184em;height:auto;vertical-align:-0.228em"> are the Bernoulli numbers introduced on <img class="inline-scan" src="../scans/reflow-bands/p0648/b004-0.png" alt="Printed notation, page 623" width="243" height="86" style="width:2.916em;height:auto;vertical-align:-0.293em"> Since <img class="inline-scan" src="../scans/reflow-bands/p0648/b004-1.png" alt="Printed notation, page 623" width="654" height="81" style="width:7.848em;height:auto;vertical-align:-0.233em"> for

[![Original typesetting, page 623](../scans/reflow-bands/p0648/b004-2.png)](../scans/reflow-bands/p0648/b004-2.png)

Thus we obtain the Taylor series for the hyperbolic cotangent already given on <img class="inline-scan" src="../scans/p0648/i007.png" alt="Original inline notation, page 623" width="266" height="83" style="width:3.192em;height:auto;vertical-align:-0.276em"> the Taylor coefficients are simply related to the Bernoulli numbers; we have proved now that the expansion holds for

[![Original typesetting on page 623, passage 5](../../scans/p0648/b005.png)](../../scans/p0648/b005.png)

<a id="page-649"></a>

## Page 624

[Original page](../../scans/p0649.png)

Similarly, we obtain the Taylor series for the ordinary <img class="inline-scan" src="../scans/reflow-bands/p0649/b001-0.png" alt="Printed notation, page 624" width="314" height="87" style="width:3.806em;height:auto;vertical-align:-0.320em"> metric) cotangent. We begin for <img class="inline-scan" src="../scans/reflow-bands/p0649/b001-1.png" alt="Printed notation, page 624" width="705" height="88" style="width:8.545em;height:auto;vertical-align:-0.271em"> with the generat-

[![Original typesetting, page 624](../scans/reflow-bands/p0649/b001-2.png)](../scans/reflow-bands/p0649/b001-2.png)

differentiating twice, we find that <img class="inline-scan" src="../../scans/p0649/i002.png" alt="Original inline notation, page 624" width="56" height="60" style="width:0.679em;height:auto;vertical-align:-0.012em"> satisfies the differential equation <img class="inline-scan" src="../scans/reflow-bands/p0649/b002-0.png" alt="Printed notation, page 624" width="683" height="86" style="width:8.279em;height:auto;vertical-align:-0.234em"> whose general solution is <img class="inline-scan" src="../scans/reflow-bands/p0649/b002-1.png" alt="Printed notation, page 624" width="916" height="84" style="width:11.103em;height:auto;vertical-align:-0.258em"> with <i>a</i> and <i>b</i> not depending on <img class="inline-scan" src="../../scans/p0649/i004.png" alt="Original inline notation, page 624" width="25" height="51" style="width:0.303em;height:auto;vertical-align:-0.036em"> but possibly on <img class="inline-scan" src="../../scans/p0649/i005.png" alt="Original inline notation, page 624" width="31" height="39" style="width:0.376em;height:auto;vertical-align:0.000em"> as a parameter. To

[![Original typesetting on page 624, passage 3](../../scans/p0649/b003.png)](../../scans/p0649/b003.png)

is found through termwise integration. The second,

[![Original typesetting, page 624](../scans/reflow-bands/p0649/b004-0.png)](../scans/reflow-bands/p0649/b004-0.png)

for all <img class="inline-scan" src="../scans/reflow-bands/p0649/b004-1.png" alt="Printed notation, page 624" width="53" height="56" style="width:0.642em;height:auto;vertical-align:-0.186em"> is found by termwise differentiation, in which we use the fact that for <img class="inline-scan" src="../scans/reflow-bands/p0649/b004-2.png" alt="Printed notation, page 624" width="230" height="75" style="width:2.756em;height:auto;vertical-align:-0.161em">

[![Original typesetting, page 624](../scans/reflow-bands/p0649/b004-3.png)](../scans/reflow-bands/p0649/b004-3.png)

These conditions imply

[![Original typesetting, page 624](../scans/reflow-bands/p0649/b005-0.png)](../scans/reflow-bands/p0649/b005-0.png)

so that for <img class="inline-scan" src="../scans/reflow-bands/p0649/b005-1.png" alt="Printed notation, page 624" width="689" height="79" style="width:8.352em;height:auto;vertical-align:-0.163em">

[![Original typesetting, page 624](../scans/reflow-bands/p0649/b005-2.png)](../scans/reflow-bands/p0649/b005-2.png)

We leave the details to the reader.

If we let <img class="inline-scan" src="../../scans/p0649/i006.png" alt="Original inline notation, page 624" width="193" height="61" style="width:2.339em;height:auto;vertical-align:-0.024em"> in this formula, we obtain the Taylor expansion of the

[![Original typesetting, page 624](../scans/reflow-bands/p0649/b006-0.png)](../scans/reflow-bands/p0649/b006-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0649/b006-1.png" alt="Printed notation, page 624" width="845" height="64" style="width:9.845em;height:auto;vertical-align:-0.015em"> <em>Summation Formula</em>

In Section <img class="inline-scan" src="../../scans/p0649/i007.png" alt="Original inline notation, page 624" width="146" height="63" style="width:1.770em;height:auto;vertical-align:-0.036em"> we derived Taylor's formula using successive integration by parts. In the following analogous derivation of a famous formula of Euler, the Bernoulli polynomials, or rather their periodic

[![Original typesetting, page 624](../scans/reflow-bands/p0649/b007-0.png)](../scans/reflow-bands/p0649/b007-0.png)

(We thus replace <img class="inline-scan" src="../scans/reflow-bands/p0649/b007-1.png" alt="Printed notation, page 624" width="285" height="65" style="width:3.455em;height:auto;vertical-align:-0.040em"> from <img class="inline-scan" src="../scans/reflow-bands/p0649/b007-2.png" alt="Printed notation, page 624" width="705" height="87" style="width:8.545em;height:auto;vertical-align:-0.307em"> which is always possible by means of the transformation of the variable <img class="inline-scan" src="../../scans/p0649/i008.png" alt="Original inline notation, page 624" width="24" height="50" style="width:0.291em;height:auto;vertical-align:0.012em"> into the

[![Original typesetting on page 624, passage 8](../../scans/p0649/b008.png)](../../scans/p0649/b008.png)

<a id="page-650"></a>

## Page 625

[Original page](../../scans/p0650.png)

Instead of beginning with the relation

[![Original typesetting on page 625, passage 1](../../scans/p0650/b001.png)](../../scans/p0650/b001.png)

which would correspond to our previous derivation of the Taylor formula, we begin with the relation

[![Original typesetting on page 625, passage 2](../../scans/p0650/b002.png)](../../scans/p0650/b002.png)

which leads to greater symmetry. Since

[![Original typesetting on page 625, passage 3](../../scans/p0650/b003.png)](../../scans/p0650/b003.png)

an explicit expression for the deviation of the sum on the left from the

[![Original typesetting on page 625, passage 4](../../scans/p0650/b004.png)](../../scans/p0650/b004.png)

Since a corresponding formula holds true for every interval between two successive integers due to the periodicity of <img class="inline-scan" src="../../scans/p0650/i001.png" alt="Original inline notation, page 625" width="182" height="82" style="width:2.184em;height:auto;vertical-align:-0.252em"> we immediately obtain

[![Original typesetting, page 625](../scans/reflow-bands/p0650/b005-0.png)](../scans/reflow-bands/p0650/b005-0.png)

or for any interval <img class="inline-scan" src="../scans/reflow-bands/p0650/b005-1.png" alt="Printed notation, page 625" width="393" height="78" style="width:4.716em;height:auto;vertical-align:-0.173em"> with <img class="inline-scan" src="../scans/reflow-bands/p0650/b005-2.png" alt="Printed notation, page 625" width="265" height="64" style="width:3.180em;height:auto;vertical-align:-0.005em"> integers,

[![Original typesetting, page 625](../scans/reflow-bands/p0650/b005-3.png)](../scans/reflow-bands/p0650/b005-3.png)

Thus we obtain an exact expression for the difference between the left- hand sum (the area of the inscribed rectangles in the case of an

<a id="page-651"></a>

## Page 626

[Original page](../../scans/p0651.png)

increasing function) and the first term on the right-hand side (the area underneath the curve); formula <img class="inline-scan" src="../../scans/p0651/i001.png" alt="Original inline notation, page 626" width="176" height="79" style="width:2.050em;height:auto;vertical-align:-0.210em"> is the simplest formulation of the <img class="inline-scan" src="../scans/reflow-bands/p0651/b001-0.png" alt="Printed notation, page 626" width="568" height="65" style="width:6.816em;height:auto;vertical-align:-0.041em"> <em>summation formula.</em>

It is natural to improve upon this result by repeating the integration

[![Original typesetting on page 626, passage 2](../../scans/p0651/b002.png)](../../scans/p0651/b002.png)

the first term takes the form

[![Original typesetting on page 626, passage 3](../../scans/p0651/b003.png)](../../scans/p0651/b003.png)

the second term can be again integrated by parts, yielding

[![Original typesetting on page 626, passage 4](../../scans/p0651/b004.png)](../../scans/p0651/b004.png)

Here, since <img class="inline-scan" src="../../scans/p0651/i002.png" alt="Original inline notation, page 626" width="254" height="79" style="width:2.959em;height:auto;vertical-align:-0.198em"> the first expression vanishes; we again integrate by parts, obtaining

[![Original typesetting on page 626, passage 5](../../scans/p0651/b005.png)](../../scans/p0651/b005.png)

Repeating this operation, until we reach <img class="inline-scan" src="../../scans/p0651/i003.png" alt="Original inline notation, page 626" width="125" height="59" style="width:1.456em;height:auto;vertical-align:-0.198em"> we obtain the *general form* of the *Euler summation formula*

[![Original typesetting on page 626, passage 6](../../scans/p0651/b006.png)](../../scans/p0651/b006.png)

where the remainder <img class="inline-scan" src="../../scans/p0651/i004.png" alt="Original inline notation, page 626" width="87" height="77" style="width:1.014em;height:auto;vertical-align:-0.221em"> may be written in one of the two forms

[![Original typesetting on page 626, passage 7](../../scans/p0651/b007.png)](../../scans/p0651/b007.png)

<i>d</i>. <i>Applications.</i> <i>Asymptotic Expressions</i>

<i>Convergent Expansions.</i> Euler's summation formula can be applied

[![Original typesetting, page 626](../scans/reflow-bands/p0651/b008-0.png)](../scans/reflow-bands/p0651/b008-0.png)

series

[![Original typesetting, page 626](../scans/reflow-bands/p0651/b008-1.png)](../scans/reflow-bands/p0651/b008-1.png)

<a id="page-652"></a>

## Page 627

[Original page](../../scans/p0652.png)

converges, and the formula gives an important means of expressing the sum of the corresponding series in closed form, or for expressing definite functions as series.

[![Original typesetting on page 627, passage 1](../scans/p0652/b001.png)](../scans/p0652/b001.png)

remainder <img class="inline-scan" src="../scans/reflow-inline/p0652/i001-2.png" alt="Original inline notation, page 627" width="88" height="79" style="width:1.056em;height:auto;vertical-align:-0.228em"> may not tend to zero as <img class="inline-scan" src="../../scans/p0652/i002.png" alt="Original inline notation, page 627" width="281" height="74" style="width:3.372em;height:auto;vertical-align:-0.156em"> the above series does not necessarily converge. Nevertheless it <img class="inline-scan" src="../scans/reflow-inline/p0652/i005-2.png" alt="Original printed text, page 627" width="165" height="84" style="width:1.980em;height:auto;vertical-align:-0.288em"> happen that at first the absolute values <img class="inline-scan" src="../../scans/p0652/i007.png" alt="Original inline notation, page 627" width="120" height="78" style="width:1.440em;height:auto;vertical-align:-0.216em"> decrease with increasing <img class="inline-scan" src="../../scans/p0652/i008.png" alt="Original inline notation, page 627" width="65" height="74" style="width:0.780em;height:auto;vertical-align:-0.132em"> and that <img class="inline-scan" src="../../scans/p0652/i009.png" alt="Original inline notation, page 627" width="122" height="79" style="width:1.464em;height:auto;vertical-align:-0.192em"> for suitably chosen values of <img class="inline-scan" src="../../scans/p0652/i010.png" alt="Original inline notation, page 627" width="46" height="62" style="width:0.552em;height:auto;vertical-align:-0.024em"> is very small, whereas <img class="inline-scan" src="../../scans/p0652/i011.png" alt="Original inline notation, page 627" width="122" height="77" style="width:1.464em;height:auto;vertical-align:-0.204em"> begins later (for large <img class="inline-scan" src="../../scans/p0652/i012.png" alt="Original inline notation, page 627" width="72" height="80" style="width:0.864em;height:auto;vertical-align:-0.240em"> to increase strongly. In this case the summation formula can be an important tool for numerical computations; although it is not possible to obtain arbitrarily high precision, as with convergent series, we can nevertheless compute the value of the left side to within an error which is at most equal to the least value <img class="inline-scan" src="../../scans/p0652/i013.png" alt="Original inline notation, page 627" width="146" height="77" style="width:1.752em;height:auto;vertical-align:-0.204em"> which is often a highly satisfactory precision. We shall examine examples of both these phenomena.

*Example. Exponential Functions.* We consider first the function <img class="inline-scan" src="../../scans/p0652/i014.png" alt="Original inline notation, page 627" width="381" height="84" style="width:4.572em;height:auto;vertical-align:-0.264em"> for some fixed <img class="inline-scan" src="../scans/reflow-inline/p0652/i015-1.png" alt="Original inline notation, page 627" width="519" height="74" style="width:6.228em;height:auto;vertical-align:-0.144em"> and <img class="inline-scan" src="../scans/reflow-inline/p0652/i015-3.png" alt="Original inline notation, page 627" width="228" height="74" style="width:2.736em;height:auto;vertical-align:-0.144em"> we obtain for any number <i>k</i>, the relation

[![Original typesetting, page 627](../scans/reflow-bands/p0652/b002-0.png)](../scans/reflow-bands/p0652/b002-0.png)

Consequently,

[![Original typesetting, page 627](../scans/reflow-bands/p0652/b002-1.png)](../scans/reflow-bands/p0652/b002-1.png)

Since <img class="inline-scan" src="../scans/reflow-bands/p0652/b002-2.png" alt="Printed notation, page 627" width="963" height="88" style="width:11.556em;height:auto;vertical-align:-0.304em"> it follows that

[![Original typesetting, page 627](../scans/reflow-bands/p0652/b002-3.png)](../scans/reflow-bands/p0652/b002-3.png)

or <img class="inline-scan" src="../scans/reflow-inline/p0652/i017-2.png" alt="Original inline notation, page 627" width="270" height="78" style="width:3.240em;height:auto;vertical-align:-0.216em"> at least for <img class="inline-scan" src="../../scans/p0652/i018.png" alt="Original inline notation, page 627" width="310" height="76" style="width:3.720em;height:auto;vertical-align:-0.180em"> Consequently, for these values of <i>z</i>, we can allow <img class="inline-scan" src="../../scans/p0652/i020.png" alt="Original inline notation, page 627" width="44" height="61" style="width:0.528em;height:auto;vertical-align:0.000em"> to grow beyond all bounds in the summation formula, obtaining

[![Original typesetting on page 627, passage 3](../../scans/p0652/b003.png)](../../scans/p0652/b003.png)

<a id="page-653"></a>

## Page 628

[Original page](../../scans/p0653.png)

[![Original typesetting, page 628](../scans/reflow-bands/p0653/b001-0.png)](../scans/reflow-bands/p0653/b001-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0653/b001-1.png" alt="Printed notation, page 628" width="297" height="87" style="width:3.600em;height:auto;vertical-align:-0.271em"> We note that the interval of convergence is again <img class="inline-scan" src="../scans/reflow-bands/p0653/b001-2.png" alt="Printed notation, page 628" width="309" height="79" style="width:3.745em;height:auto;vertical-align:-0.186em">

<img class="inline-scan" src="../scans/p0653/i001.png" alt="Original inline notation, page 628" width="56" height="41" style="width:0.693em;height:auto;vertical-align:-0.025em"> *Sums of Powers; Recursion Formula for Bernoulli Numbers*

An even simpler example of a convergent Euler summation formula occurs when the series on the right contains only finitely many terms, especially if <img class="inline-scan" src="../../scans/p0653/i002.png" alt="Original inline notation, page 628" width="152" height="85" style="width:1.842em;height:auto;vertical-align:-0.291em"> is a polynomial of <img class="inline-scan" src="../scans/p0653/i003.png" alt="Original inline notation, page 628" width="102" height="62" style="width:1.236em;height:auto;vertical-align:-0.012em"> degree with <img class="inline-scan" src="../scans/p0653/i004.png" alt="Original inline notation, page 628" width="216" height="74" style="width:2.618em;height:auto;vertical-align:-0.170em"> so that <img class="inline-scan" src="../scans/reflow-bands/p0653/b002-0.png" alt="Printed notation, page 628" width="263" height="89" style="width:3.188em;height:auto;vertical-align:-0.320em"> vanishes identically. We choose <img class="inline-scan" src="../scans/reflow-bands/p0653/b002-1.png" alt="Printed notation, page 628" width="901" height="88" style="width:10.921em;height:auto;vertical-align:-0.308em"> and <img class="inline-scan" src="../scans/reflow-bands/p0653/b002-2.png" alt="Printed notation, page 628" width="267" height="79" style="width:3.236em;height:auto;vertical-align:-0.198em"> For simplification we again introduce the sequence <img class="inline-scan" src="../scans/reflow-bands/p0653/b002-3.png" alt="Printed notation, page 628" width="134" height="81" style="width:1.624em;height:auto;vertical-align:-0.198em"> of Bernoulli numbers, defined previously <img class="inline-scan" src="../scans/reflow-bands/p0653/b002-4.png" alt="Printed notation, page 628" width="889" height="87" style="width:10.776em;height:auto;vertical-align:-0.296em"> for all

[![Original typesetting, page 628](../scans/reflow-bands/p0653/b002-5.png)](../scans/reflow-bands/p0653/b002-5.png)

we see that Euler's formula <img class="inline-scan" src="../../scans/p0653/i005.png" alt="Original inline notation, page 628" width="133" height="80" style="width:1.612em;height:auto;vertical-align:-0.230em"> takes the form

[![Original typesetting on page 628, passage 3](../../scans/p0653/b003.png)](../../scans/p0653/b003.png)

This formula can be written symbolically as

[![Original typesetting on page 628, passage 4](../../scans/p0653/b004.png)](../../scans/p0653/b004.png)

where the term within the parentheses is to be expanded formally by using the binomial theorem, and each of the "powers" <img class="inline-scan" src="../scans/reflow-inline/p0653/i006-1.png" alt="Original inline notation, page 628" width="129" height="65" style="width:1.564em;height:auto;vertical-align:-0.012em"> is to be replaced by the corresponding Bernoulli number <img class="inline-scan" src="../../scans/p0653/i007.png" alt="Original inline notation, page 628" width="145" height="78" style="width:1.758em;height:auto;vertical-align:-0.206em"> For example,

[![Original typesetting on page 628, passage 5](../../scans/p0653/b005.png)](../../scans/p0653/b005.png)

<a id="page-654"></a>

## Page 629

[Original page](../../scans/p0654.png)

[![Original typesetting on page 629, passage 1](../../scans/p0654/b001.png)](../../scans/p0654/b001.png)

<img class="inline-scan" src="../../scans/p0654/i001.png" alt="Original inline notation, page 629" width="63" height="76" style="width:0.788em;height:auto;vertical-align:-0.188em"> *Euler's Constant and Stirling's Series*

An example of an application of the <img class="inline-scan" src="../../scans/p0654/i002.png" alt="Original inline notation, page 629" width="579" height="62" style="width:6.948em;height:auto;vertical-align:-0.024em"> formula in the second case, that of divergence, is given by the function <img class="inline-scan" src="../scans/reflow-inline/p0654/i006-2.png" alt="Original printed text, page 629" width="386" height="86" style="width:4.632em;height:auto;vertical-align:-0.276em">

[![Original typesetting, page 629](../scans/reflow-bands/p0654/b002-0.png)](../scans/reflow-bands/p0654/b002-0.png)

For <img class="inline-scan" src="../scans/reflow-bands/p0654/b002-1.png" alt="Printed notation, page 629" width="247" height="46" style="width:2.964em;height:auto;vertical-align:-0.017em"> the integral on the right side converges, since <img class="inline-scan" src="../scans/reflow-bands/p0654/b002-2.png" alt="Printed notation, page 629" width="399" height="83" style="width:4.788em;height:auto;vertical-align:-0.233em"> for all <img class="inline-scan" src="../../scans/p0654/i007.png" alt="Original inline notation, page 629" width="70" height="56" style="width:0.840em;height:auto;vertical-align:-0.168em"> thus the absolute value of the integrand is always less than

[![Original typesetting on page 629, passage 3](../../scans/p0654/b003.png)](../../scans/p0654/b003.png)

a definite constant <img class="inline-scan" src="../../scans/p0654/i008.png" alt="Original inline notation, page 629" width="72" height="72" style="width:0.864em;height:auto;vertical-align:-0.180em"> the Euler constant, already introduced on <img class="inline-scan" src="../scans/p0654/i009.png" alt="Original inline notation, page 629" width="232" height="84" style="width:2.784em;height:auto;vertical-align:-0.276em">

We have then two results: The harmonic series is of the same order of growth as the logarithm, both diverging to infinity, and there is an explicit expression for the difference between the two

[![Original typesetting on page 629, passage 4](../../scans/p0654/b004.png)](../../scans/p0654/b004.png)

We note that <img class="inline-scan" src="../scans/p0654/i010.png" alt="Original inline notation, page 629" width="93" height="76" style="width:1.116em;height:auto;vertical-align:-0.216em"> vanishes for <img class="inline-scan" src="../scans/p0654/i011.png" alt="Original inline notation, page 629" width="245" height="44" style="width:2.940em;height:auto;vertical-align:-0.012em"> at least of first order.

We obtain a more important application when we <img class="inline-scan" src="../scans/reflow-inline/p0654/i014-2.png" alt="Original printed text, page 629" width="585" height="84" style="width:7.020em;height:auto;vertical-align:-0.252em"> <img class="inline-scan" src="../scans/p0654/i015.png" alt="Original printed text, page 629" width="562" height="75" style="width:6.744em;height:auto;vertical-align:-0.156em"> formula <img class="inline-scan" src="../scans/reflow-inline/p0654/i016-2.png" alt="Original printed text, page 629" width="419" height="85" style="width:5.028em;height:auto;vertical-align:-0.264em"> Then

[![Original typesetting on page 629, passage 5](../../scans/p0654/b005.png)](../../scans/p0654/b005.png)

<a id="page-655"></a>

## Page 630

[Original page](../../scans/p0655.png)

Adding <img class="inline-scan" src="../scans/reflow-inline/p0655/i001-2.png" alt="Original inline notation, page 630" width="171" height="83" style="width:2.032em;height:auto;vertical-align:-0.261em"> to both sides, we obtain

[![Original typesetting on page 630, passage 1](../../scans/p0655/b001.png)](../../scans/p0655/b001.png)

<img class="inline-scan" src="../../scans/p0655/i002.png" alt="Original inline notation, page 630" width="279" height="83" style="width:3.315em;height:auto;vertical-align:-0.238em"> are periodic, and hence bounded for all <i>x</i> (see <img class="inline-scan" src="../scans/reflow-inline/p0655/i003-3.png" alt="Original inline notation, page 630" width="255" height="84" style="width:3.030em;height:auto;vertical-align:-0.250em"> We can find the value of the constant <img class="inline-scan" src="../../scans/p0655/i004.png" alt="Original inline notation, page 630" width="64" height="60" style="width:0.760em;height:auto;vertical-align:-0.250em"> if we observe that by (65) for <img class="inline-scan" src="../scans/reflow-inline/p0655/i005-3.png" alt="Original inline notation, page 630" width="245" height="78" style="width:2.911em;height:auto;vertical-align:-0.202em">

[![Original typesetting on page 630, passage 2](../../scans/p0655/b002.png)](../../scans/p0655/b002.png)

We conclude then from Stirling's formula <img class="inline-scan" src="../../scans/p0655/i006.png" alt="Original inline notation, page 630" width="392" height="85" style="width:4.657em;height:auto;vertical-align:-0.273em"> (or directly from Wallis' product for <img class="inline-scan" src="../scans/reflow-bands/p0655/b003-0.png" alt="Printed notation, page 630" width="51" height="37" style="width:0.606em;height:auto;vertical-align:-0.016em"> as on <img class="inline-scan" src="../scans/reflow-bands/p0655/b003-1.png" alt="Printed notation, page 630" width="235" height="85" style="width:2.792em;height:auto;vertical-align:-0.301em"> that <img class="inline-scan" src="../scans/reflow-bands/p0655/b003-2.png" alt="Printed notation, page 630" width="511" height="107" style="width:6.071em;height:auto;vertical-align:-0.289em"> If we still express the Bernoulli numbers <i>b</i><sub>2<i>m</i></sub> as (−1)<sup><i>m</i>−1</sup><i>B</i><sub><i>m</i></sub>/(2<i>m</i>)! (see formula <img class="inline-scan" src="../../scans/p0655/i008.png" alt="Original inline notation, page 630" width="154" height="78" style="width:1.830em;height:auto;vertical-align:-0.214em"> <img class="inline-scan" src="../scans/p0655/i009.png" alt="Original inline notation, page 630" width="262" height="83" style="width:3.119em;height:auto;vertical-align:-0.262em"> we obtain the so-called *Stirling series*

[![Original typesetting on page 630, passage 4](../../scans/p0655/b004.png)](../../scans/p0655/b004.png)

This formula is a refinement of Stirling's formula. For any fixed positive integer <img class="inline-scan" src="../../scans/p0655/i010.png" alt="Original inline notation, page 630" width="45" height="62" style="width:0.535em;height:auto;vertical-align:-0.024em"> and large <img class="inline-scan" src="../../scans/p0655/i011.png" alt="Original inline notation, page 630" width="39" height="41" style="width:0.463em;height:auto;vertical-align:-0.024em"> the terms in the sum approach zero

[![Original typesetting, page 630](../scans/reflow-bands/p0655/b005-0.png)](../scans/reflow-bands/p0655/b005-0.png)

mainder term <img class="inline-scan" src="../scans/reflow-bands/p0655/b005-1.png" alt="Printed notation, page 630" width="155" height="82" style="width:1.842em;height:auto;vertical-align:-0.230em"> approaches zero like <img class="inline-scan" src="../scans/reflow-bands/p0655/b005-2.png" alt="Printed notation, page 630" width="180" height="86" style="width:2.139em;height:auto;vertical-align:-0.230em"> since <img class="inline-scan" src="../scans/reflow-bands/p0655/b005-3.png" alt="Printed notation, page 630" width="274" height="85" style="width:3.255em;height:auto;vertical-align:-0.253em"> is a bounded function. Thus for fixed <img class="inline-scan" src="../../scans/p0655/i014.png" alt="Original inline notation, page 630" width="46" height="63" style="width:0.547em;height:auto;vertical-align:-0.036em"> and very large <img class="inline-scan" src="../../scans/p0655/i015.png" alt="Original inline notation, page 630" width="39" height="40" style="width:0.463em;height:auto;vertical-align:-0.012em"> each term in the sum will be very large compared to the following terms, and the remainder will be smaller than all the terms in the sum. We thus obtain an approximation formula of the form

[![Original typesetting on page 630, passage 6](../../scans/p0655/b006.png)](../../scans/p0655/b006.png)

This expansion must, however, not be considered in the same light as a convergent infinite series. It is only *asymptotically* correct in the sense that if we break off the series after a fixed number of terms, say <i>k</i> terms, then the error <img class="inline-scan" src="../../scans/p0655/i017.png" alt="Original inline notation, page 630" width="60" height="58" style="width:0.713em;height:auto;vertical-align:-0.214em"> is small compared with all the terms kept provided <img class="inline-scan" src="../../scans/p0655/i018.png" alt="Original inline notation, page 630" width="39" height="40" style="width:0.463em;height:auto;vertical-align:0.000em"> is sufficiently large. We can never make the error

<a id="page-656"></a>

## Page 631

[Original page](../../scans/p0656.png)

arbitrarily small for a fixed <img class="inline-scan" src="../../scans/p0656/i001.png" alt="Original inline notation, page 631" width="40" height="41" style="width:0.500em;height:auto;vertical-align:-0.025em"> by taking more and more terms. As a matter of fact the infinite series <img class="inline-scan" src="../../scans/p0656/i002.png" alt="Original inline notation, page 631" width="133" height="80" style="width:1.663em;height:auto;vertical-align:-0.225em"> diverges, as we see immediately from the estimate on <img class="inline-scan" src="../scans/p0656/i003.png" alt="Original inline notation, page 631" width="218" height="81" style="width:2.725em;height:auto;vertical-align:-0.288em"> for the Bernoulli numbers. For a given large <i>n</i> there is an optimum number of terms of the series which one might use. Thus for moderately large <img class="inline-scan" src="../../scans/p0656/i005.png" alt="Original inline notation, page 631" width="39" height="41" style="width:0.487em;height:auto;vertical-align:-0.025em"> we have the approximation

[![Original typesetting on page 631, passage 1](../../scans/p0656/b001.png)](../../scans/p0656/b001.png)

for very large <img class="inline-scan" src="../../scans/p0656/i006.png" alt="Original inline notation, page 631" width="39" height="41" style="width:0.486em;height:auto;vertical-align:-0.025em"> the formula

[![Original typesetting on page 631, passage 2](../../scans/p0656/b002.png)](../../scans/p0656/b002.png)

gives a more accurate approximation, etc.

### Problems {#chapter-08-s14}

[![Original typesetting, page 631](../scans/reflow-bands/p0656/b004-0.png)](../scans/reflow-bands/p0656/b004-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0656/b004-1.png" alt="Printed notation, page 631" width="913" height="80" style="width:11.413em;height:auto;vertical-align:-0.293em"> of a periodic function <img class="inline-scan" src="../scans/reflow-bands/p0656/b004-2.png" alt="Printed notation, page 631" width="105" height="81" style="width:1.313em;height:auto;vertical-align:-0.305em"> defined as the greatest lower bound of the positive periods off. Prove:

<img class="inline-scan" src="../scans/reflow-inline/p0656/i007-1.png" alt="Original printed text, page 631" width="87" height="77" style="width:1.087em;height:auto;vertical-align:-0.288em"> If <img class="inline-scan" src="../scans/reflow-inline/p0656/i007-3.png" alt="Original printed text, page 631" width="214" height="77" style="width:2.675em;height:auto;vertical-align:-0.288em"> then <i>T</i> is a period. <img class="inline-scan" src="../scans/reflow-inline/p0656/i008-1.png" alt="Original printed text, page 631" width="87" height="69" style="width:1.088em;height:auto;vertical-align:-0.175em"> If <img class="inline-scan" src="../scans/reflow-inline/p0656/i008-3.png" alt="Original printed text, page 631" width="215" height="69" style="width:2.688em;height:auto;vertical-align:-0.175em"> then every other period is an integral multiple of <i>T</i>.

[![Original typesetting, page 631](../scans/reflow-bands/p0656/b005-0.png)](../scans/reflow-bands/p0656/b005-0.png)

function.

<img class="inline-scan" src="../scans/reflow-bands/p0656/b005-1.png" alt="Printed notation, page 631" width="60" height="56" style="width:0.750em;height:auto;vertical-align:-0.017em"> Show that <img class="inline-scan" src="../scans/reflow-bands/p0656/b005-2.png" alt="Printed notation, page 631" width="110" height="80" style="width:1.375em;height:auto;vertical-align:-0.292em"> has incommensurable periods <img class="inline-scan" src="../scans/reflow-bands/p0656/b005-3.png" alt="Printed notation, page 631" width="332" height="72" style="width:4.150em;height:auto;vertical-align:-0.217em"> then the <img class="inline-scan" src="../scans/reflow-bands/p0656/b005-4.png" alt="Printed notation, page 631" width="214" height="58" style="width:2.675em;height:auto;vertical-align:-0.042em"> mental period <img class="inline-scan" src="../scans/reflow-bands/p0656/b005-5.png" alt="Printed notation, page 631" width="52" height="55" style="width:0.650em;height:auto;vertical-align:-0.030em"> is zero. Give an example of a nonconstant function with incommensurable periods.

3. Let <i>f</i> and <i>g</i> have fundamental periods <i>a</i> and <i>b</i>, respectively. If <i>a</i> and <i>b</i> are commensurable, say <img class="inline-scan" src="../scans/reflow-inline/p0656/i017-1.png" alt="Original inline notation, page 631" width="328" height="81" style="width:4.100em;height:auto;vertical-align:-0.275em"> where <i>p</i> and <i>q</i> are relatively prime integers, then show by example that <img class="inline-scan" src="../scans/reflow-bands/p0656/b006-0.png" alt="Printed notation, page 631" width="197" height="80" style="width:2.463em;height:auto;vertical-align:-0.293em"> can have as its fundamental period any value <img class="inline-scan" src="../scans/reflow-bands/p0656/b006-1.png" alt="Printed notation, page 631" width="138" height="75" style="width:1.725em;height:auto;vertical-align:-0.218em"> where <img class="inline-scan" src="../scans/reflow-bands/p0656/b006-2.png" alt="Printed notation, page 631" width="647" height="80" style="width:8.088em;height:auto;vertical-align:-0.305em"> is any natural number.

[![Original typesetting, page 631](../scans/reflow-bands/p0656/b006-3.png)](../scans/reflow-bands/p0656/b006-3.png)

<img class="inline-scan" src="../../scans/p0656/i018.png" alt="Original inline notation, page 631" width="54" height="55" style="width:0.675em;height:auto;vertical-align:-0.013em"> Obtain the Fourier series for the function <img class="inline-scan" src="../../scans/p0656/i019.png" alt="Original inline notation, page 631" width="339" height="79" style="width:4.238em;height:auto;vertical-align:-0.288em"> on the interval <img class="inline-scan" src="../scans/reflow-bands/p0656/b007-0.png" alt="Printed notation, page 631" width="341" height="65" style="width:4.263em;height:auto;vertical-align:-0.118em"> as a pure sine series and as a pure cosine series.

<img class="inline-scan" src="../../scans/p0656/i020.png" alt="Original inline notation, page 631" width="56" height="55" style="width:0.700em;height:auto;vertical-align:-0.025em"> Show how to represent a function defined on an arbitrary bounded interval as a Fourier series.

<img class="inline-scan" src="../../scans/p0656/i021.png" alt="Original inline notation, page 631" width="55" height="55" style="width:0.688em;height:auto;vertical-align:0.000em"> Obtain the infinite product for the cosine from the relation

[![Original typesetting on page 631, passage 8](../../scans/p0656/b008.png)](../../scans/p0656/b008.png)

<img class="inline-scan" src="../../scans/p0656/i022.png" alt="Original inline notation, page 631" width="57" height="55" style="width:0.713em;height:auto;vertical-align:0.000em"> Using the infinite products for the sine and cosine, evaluate

[![Original typesetting, page 631](../scans/reflow-bands/p0656/b009-0.png)](../scans/reflow-bands/p0656/b009-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0656/b009-1.png" alt="Printed notation, page 631" width="58" height="58" style="width:0.725em;height:auto;vertical-align:-0.004em"> Express the hyperbolic cotangent in terms of partial fractions.

<a id="page-657"></a>

## Page 632

[Original page](../../scans/p0657.png)

<img class="inline-scan" src="../../scans/p0657/i001.png" alt="Original inline notation, page 632" width="57" height="55" style="width:0.713em;height:auto;vertical-align:-0.013em"> Determine the special properties of the coefficients of the Fourier

[![Original typesetting on page 632, passage 1](../../scans/p0657/b001.png)](../../scans/p0657/b001.png)

<img class="inline-scan" src="../../scans/p0657/i002.png" alt="Original inline notation, page 632" width="54" height="55" style="width:0.675em;height:auto;vertical-align:-0.038em"> Investigate the convergence of the Fourier expansion

[![Original typesetting on page 632, passage 2](../../scans/p0657/b002.png)](../../scans/p0657/b002.png)

may have a number of discontinuities.

[![Original typesetting, page 632](../scans/reflow-bands/p0657/b003-0.png)](../scans/reflow-bands/p0657/b003-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0657/b003-1.png" alt="Printed notation, page 632" width="58" height="57" style="width:0.725em;height:auto;vertical-align:-0.042em"> Prove that

[![Original typesetting, page 632](../scans/reflow-bands/p0657/b003-2.png)](../scans/reflow-bands/p0657/b003-2.png)

<img class="inline-scan" src="../../scans/p0657/i003.png" alt="Original inline notation, page 632" width="57" height="57" style="width:0.713em;height:auto;vertical-align:-0.025em"> Using the expression for the cotangent in partial fractions, expand <img class="inline-scan" src="../../scans/p0657/i004.png" alt="Original inline notation, page 632" width="305" height="49" style="width:3.813em;height:auto;vertical-align:-0.025em"> as a power series in <img class="inline-scan" src="../../scans/p0657/i005.png" alt="Original inline notation, page 632" width="56" height="40" style="width:0.700em;height:auto;vertical-align:-0.025em"> By comparing this with the series given on

[![Original typesetting on page 632, passage 4](../../scans/p0657/b004.png)](../../scans/p0657/b004.png)

<img class="inline-scan" src="../../scans/p0657/i006.png" alt="Original inline notation, page 632" width="56" height="55" style="width:0.700em;height:auto;vertical-align:-0.025em"> Using the infinite products for the sine and cosine, show that

[![Original typesetting on page 632, passage 5](../../scans/p0657/b005.png)](../../scans/p0657/b005.png)
